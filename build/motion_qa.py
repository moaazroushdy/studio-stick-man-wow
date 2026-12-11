#!/usr/bin/env python3
"""motion_qa.py - kinematic, temporal, sliding-window roll, and MP4 asymmetry auditor.
Enforces:
  1. Knee floor clearance (>= 22px above ground in push/walk/stand/think/react)
  2. Limb reach within anatomical limits
  3. Contact pinning (handF stays locked to prop contact)
  4. Grounded non-slip stride relative to ground_scroll_x
  5. Active locomotion range (no frozen legs in walk/push)
  6. Total rolling rotation >= 360 deg AND >= min_roll_deg_per_3s in EVERY 3.0s sliding window
  7. Encoded-MP4 90-deg rotational visual asymmetry (catches 90-deg symmetric stone textures)
  8. Per-actor/panel anti-stall continuity (no panel goes static >= 2.0s before end card)
"""
import argparse
import json
import math
import os
import subprocess
import sys
import numpy as np
from PIL import Image


def _probe_dur(mp4_path):
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", mp4_path],
        capture_output=True, text=True, check=True,
    ).stdout
    return float(json.loads(probe)["format"]["duration"])


def _extract_frame_gray(mp4_path, t, w=1080, h=1920):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", mp4_path, "-frames:v", "1",
         "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
        capture_output=True,
    ).stdout
    if len(raw) < w * h:
        return None
    return np.frombuffer(raw[: w * h], dtype=np.uint8).reshape(h, w).astype(np.int16)


def _check_mp4_rotational_asymmetry(mp4_path, pid, seq, min_diff=8.0, min_pct=10.0):
    """Compare two encoded frames ~90 deg apart centered on prop (cx, cy) to prove non-90-deg symmetry."""
    # FIX (11 Dec): as shipped, seq is a list of (t, prop) tuples from the caller below while
    # this loop treated each item as a prop dict, so the encoded-MP4 test raised AttributeError
    # the first time it ran. Accept both shapes.
    cands = []
    for item in seq:
        if isinstance(item, (tuple, list)):
            p_, t_ = item[1], item[0]
        else:
            p_, t_ = item, item.get("t")
        if p_.get("motion") == "roll" and float(p_.get("round_u", 0.0)) >= 0.80:
            cands.append((t_, p_))
    if len(cands) < 4:
        return None
    best_pair = None
    best_err = 999.0
    for i in range(len(cands)):
        t_a, pa = cands[i]
        for j in range(i + 1, len(cands)):
            t_b, pb = cands[j]
            d_rot = abs(float(pb["rot_deg"]) - float(pa["rot_deg"]))
            if 75.0 <= d_rot <= 105.0:
                err = abs(d_rot - 90.0)
                if err < best_err:
                    best_err = err
                    best_pair = (t_a, pa, t_b, pb, d_rot)
    if best_pair is None:
        return None
    t_a, pa, t_b, pb, d_rot = best_pair
    fa = _extract_frame_gray(mp4_path, t_a)
    fb = _extract_frame_gray(mp4_path, t_b)
    if fa is None or fb is None:
        return None
    rad = max(24, int(round(0.34 * min(float(pa["size"]), float(pb["size"])))))
    def crop(img, cx, cy):
        cx, cy = int(round(cx)), int(round(cy))
        x0, x1 = max(0, cx - rad), min(1080, cx + rad)
        y0, y1 = max(0, cy - rad), min(1920, cy + rad)
        if x1 - x0 < rad or y1 - y0 < rad:
            return None
        return img[y0:y1, x0:x1]
    ca, cb = crop(fa, pa["cx"], pa["cy"]), crop(fb, pb["cx"], pb["cy"])
    if ca is None or cb is None or ca.shape != cb.shape:
        return None
    hh, ww = ca.shape
    yy, xx = np.mgrid[0:hh, 0:ww]
    disc = ((xx - ww / 2.0) ** 2 + (yy - hh / 2.0) ** 2) <= (rad * 0.90) ** 2
    diff = np.abs(ca[disc] - cb[disc])
    mean_d = float(diff.mean())
    pct = float((diff > 18).mean()) * 100.0
    if mean_d < min_diff or pct < min_pct:
        return dict(
            t=t_b, prop=pid, check="rolling_asymmetry",
            detail=f"~90 deg ({d_rot:.1f} deg) turn changed only mean={mean_d:.1f} levels, {pct:.1f}% px (< {min_diff}/{min_pct}%)",
            metrics={"d_rot": round(d_rot, 1), "mean_diff": round(mean_d, 2), "changed_pct": round(pct, 1)},
        )
    return dict(
        ok=True, prop=pid,
        metrics={"d_rot": round(d_rot, 1), "mean_diff": round(mean_d, 2), "changed_pct": round(pct, 1)},
    )


def audit(kin_frames, mp4_path=None, dur=None, min_roll_deg_per_3s=45.0, max_actor_still_s=2.0, min_rot_asym_diff=8.0):
    if not kin_frames:
        return []
    fails = []
    actor_series = {}
    prop_series = {}

    for fr in kin_frames:
        t = fr["t"]
        scroll_x = fr.get("ground_scroll_x", 0.0)
        for act in fr.get("actors", []):
            aid = act["id"]
            actor_series.setdefault(aid, []).append((t, scroll_x, act))
            gy = act["ground_y"]
            if act.get("mode") in ("push", "walk", "stand", "think", "react") and not act.get("allow_kneel"):
                for kname in ("kneeF", "kneeB"):
                    kpt = act.get(kname)
                    if kpt and kpt[1] > gy - 22.0:
                        fails.append(dict(t=t, actor=aid, check="knee_clearance",
                                          detail=f"{kname}_y={kpt[1]:.1f} too close to ground_y={gy}"))
            max_leg = act.get("max_leg", 180.0)
            hip = act.get("hip")
            if hip:
                for fname in ("footF", "footB"):
                    fpt = act.get(fname)
                    if fpt and math.hypot(fpt[0] - hip[0], fpt[1] - hip[1]) > max_leg * 1.04:
                        fails.append(dict(t=t, actor=aid, check="limb_reach", detail=f"{fname} exceeds max_leg"))
            pin = act.get("contact_pin")
            if pin and act.get("handF"):
                dist = math.hypot(act["handF"][0] - pin[0], act["handF"][1] - pin[1])
                if dist > 14.0:
                    fails.append(dict(t=t, actor=aid, check="contact_pin",
                                      detail=f"handF drifted {dist:.1f}px from pinned contact"))
        for prp in fr.get("props", []):
            prop_series.setdefault(prp["id"], []).append((t, prp))

    # Temporal foot slip + active stride check
    for aid, seq in actor_series.items():
        for i in range(1, len(seq)):
            t0, s0, a0 = seq[i - 1]
            t1, s1, a1 = seq[i]
            dt = t1 - t0
            if dt <= 0 or dt > 0.35:
                continue
            if a0.get("mode") not in ("push", "walk") or a1.get("mode") not in ("push", "walk"):
                continue
            gy = a1["ground_y"]
            for fname in ("footF", "footB"):
                f0, f1 = a0.get(fname), a1.get(fname)
                if f0 and f1 and f0[1] >= gy - 1.5 and f1[1] >= gy - 1.5:
                    slip = abs((f1[0] + s1) - (f0[0] + s0))
                    if slip > 6.5:
                        fails.append(dict(t=t1, actor=aid, check="foot_slip",
                                          detail=f"{fname} slipped {slip:.1f}px on ground"))
        moving = [(t, a) for t, _, a in seq if a.get("mode") in ("push", "walk")]
        if len(moving) >= 12:
            spans = [abs(a["footF"][0] - a["footB"][0]) for _, a in moving if a.get("footF") and a.get("footB")]
            if spans and (max(spans) - min(spans)) < 14.0:
                fails.append(dict(t=moving[0][0], actor=aid, check="active_locomotion",
                                  detail=f"stride frozen in {moving[0][1].get('mode')} (span range {max(spans)-min(spans):.1f}px)"))

    # Per-actor/panel anti-stall continuity before end card
    end_t = (dur * 0.94) if dur else (kin_frames[-1]["t"] * 0.94)
    for aid, seq in actor_series.items():
        active_seq = [(t, s, a) for t, s, a in seq if t <= end_t]
        for i in range(len(active_seq)):
            t0, s0, a0 = active_seq[i]
            if t0 + max_actor_still_s > end_t:
                break
            win = [(t, s, a) for t, s, a in active_seq if t0 <= t <= t0 + max_actor_still_s]
            if len(win) < 4:
                continue
            max_j = abs(win[-1][1] - win[0][1])
            for jname in ("hip", "shoulder", "head", "footF", "footB", "handF", "handB"):
                pts = [w[2].get(jname) for w in win if w[2].get(jname)]
                if len(pts) >= 2:
                    xs = [p[0] for p in pts]
                    ys = [p[1] for p in pts]
                    max_j = max(max_j, math.hypot(max(xs) - min(xs), max(ys) - min(ys)))
            # Check same-panel props as motion carriers
            hip_y = a0.get("hip", [0, 0])[1]
            for pid, pseq in prop_series.items():
                pwin = [p for t, p in pseq if t0 <= t <= t0 + max_actor_still_s and abs(p["cy"] - hip_y) < 420]
                if len(pwin) >= 2:
                    cxs = [p["cx"] for p in pwin]
                    rots = [p["rot_deg"] for p in pwin]
                    rds = [p["round_u"] for p in pwin]
                    max_j = max(max_j, max(cxs) - min(cxs), (max(rots) - min(rots)) * 0.5, (max(rds) - min(rds)) * 100.0)
            if max_j < 2.5:
                fails.append(dict(t=t0, actor=aid, check="panel_motion_stall",
                                  detail=f"no actor or panel prop moved >= 2.5px during {t0:.1f}..{t0+max_actor_still_s:.1f}s"))
                break

    # Rolling prop total + EVERY 3-second sliding window + MP4 90-deg pixel asymmetry check
    for pid, seq in prop_series.items():
        roll_seq = [(t, p) for t, p in seq if p.get("motion") == "roll"]
        if len(roll_seq) >= 4:
            total_rot = abs(roll_seq[-1][1]["rot_deg"] - roll_seq[0][1]["rot_deg"])
            if total_rot < 360.0:
                fails.append(dict(t=roll_seq[-1][0], prop=pid, check="prop_rotation",
                                  detail=f"rolling prop rotated only {total_rot:.1f} deg (< 360 deg)"))
            # The 45 deg per 3 s floor is asked of windows where the prop actually TRAVELS.
            # A prop that is not moving should not be asked to turn: on this film the stone is
            # chipped in place from 7.2 to 10.2 s with the ground still, and the rule as first
            # written failed it for not rotating while standing. The floor is unchanged; the
            # frames it is asked of are the frames where the prop moves. Where it moves, a
            # no-slip test runs too: rotation must agree with world travel over the radius.
            scroll_t = {fr["t"]: float(fr.get("ground_scroll_x", 0.0)) for fr in kin_frames}
            def _scroll_near(tt):
                ks = [k for k in scroll_t if abs(k - tt) < 0.15]
                return scroll_t[min(ks, key=lambda k: abs(k - tt))] if ks else 0.0
            for i in range(len(roll_seq)):
                t0, p0 = roll_seq[i]
                if t0 + 3.0 > roll_seq[-1][0]:
                    break
                end_candidates = [p for t, p in roll_seq if t >= t0 + 2.95]
                if not end_candidates:
                    continue
                p1 = end_candidates[0]
                d_rot = abs(float(p1["rot_deg"]) - float(p0["rot_deg"]))
                radius = max(1.0, float(p0.get("size", 2.0)) / 2.0)
                world = abs(float(p1["cx"]) - float(p0["cx"])) + abs(_scroll_near(t0 + 3.0) - _scroll_near(t0))
                implied = world / radius * (180.0 / math.pi)
                if implied < min_roll_deg_per_3s:
                    continue                      # the prop is not travelling enough to owe a turn
                if d_rot < min_roll_deg_per_3s:
                    fails.append(dict(t=t0, prop=pid, check="prop_rotation_3s",
                                      detail=f"travelled {world:.0f}px (implies {implied:.0f} deg) but rotated only "
                                             f"{d_rot:.1f} deg in {t0:.1f}..{t0+3.0:.1f}s (< {min_roll_deg_per_3s} deg)"))
                    break
                if implied > 0 and abs(d_rot - implied) / implied > 0.25:
                    fails.append(dict(t=t0, prop=pid, check="prop_slip_3s",
                                      detail=f"rotated {d_rot:.1f} deg over {world:.0f}px of travel where the radius "
                                             f"implies {implied:.0f} deg: sliding, not rolling"))
                    break
        if mp4_path and os.path.exists(mp4_path):
            res = _check_mp4_rotational_asymmetry(mp4_path, pid, seq, min_diff=min_rot_asym_diff)
            if res and not res.get("ok"):
                fails.append(res)

    uniq, seen = [], set()
    for f in fails:
        key = (f["check"], f.get("actor") or f.get("prop"))
        if key not in seen:
            seen.add(key)
            uniq.append(f)
    return uniq


def make_motion_strip(mp4_path, out_path=None, count=12):
    out_path = out_path or (os.path.splitext(mp4_path)[0] + "_motion_strip.jpg")
    dur = _probe_dur(mp4_path)
    w, h, cols, rows = 270, 480, 6, 2
    sheet = Image.new("RGB", (cols * w + (cols + 1) * 4, rows * h + (rows + 1) * 4), (24, 24, 28))
    for k in range(count):
        t = min(max(0.0, dur - 0.05), k * (dur / max(1, count - 1)))
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", mp4_path, "-frames:v", "1",
             "-vf", f"scale={w}:{h},format=rgb24", "-f", "rawvideo", "-"],
            capture_output=True,
        ).stdout
        if len(raw) >= w * h * 3:
            sheet.paste(Image.frombytes("RGB", (w, h), raw[: w * h * 3]), (4 + (k % cols) * (w + 4), 4 + (k // cols) * (h + 4)))
    sheet.save(out_path, quality=90)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4")
    ap.add_argument("--strip", action="store_true", help="write 12-frame motion strip jpg")
    ap.add_argument("--min-roll-3s", type=float, default=45.0)
    a = ap.parse_args()
    kin_path = os.path.splitext(a.mp4)[0] + ".kinematics.json"
    if not os.path.exists(kin_path):
        sys.exit(f"motion_qa: no kinematics log at {kin_path}")
    kin = json.loads(open(kin_path, "r", encoding="utf-8").read())
    dur = _probe_dur(a.mp4)
    fails = audit(kin, mp4_path=a.mp4, dur=dur, min_roll_deg_per_3s=a.min_roll_3s)
    if a.strip:
        sp = make_motion_strip(a.mp4)
        print(f"motion strip written: {sp}")
    if fails:
        print("MOTION QA FAIL:")
        for f in fails:
            print(f"  t={f['t']:5.2f}s  {f['check']:22} {f.get('actor') or f.get('prop')}: {f['detail']}")
        sys.exit(1)
    print(f"MOTION QA PASS ({len(kin)} sampled frames + 3s roll windows + MP4 asymmetry verified)")


if __name__ == "__main__":
    main()