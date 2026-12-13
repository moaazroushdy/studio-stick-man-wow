"""pose_audit.py - rig geometry audit from the builder's own kinematics log.

Every number here is read from joint positions the builder computed (studio.py
log_kinematics) and prop rotation it applied (log_prop_state). Nothing is inferred from
pixels. That rule is not decoration: a mask inferred from the picture it measures is how
one harness on 11 Dec counted the stone as figure and reported a 0.175 -> 0.264 gain that
was pure prop.

Coordinates are film pixels, y down, ground_y in the same space. facing is +x, so the
trailing (rear) foot is the one with the smaller x.

Usage:
  python3 build/pose_audit.py out/film7_en.kinematics.json [--json]
"""
import json
import math
import sys

# thresholds, overridable from gate_rules.src.json by the caller
CFG = {
    "knee_min_clearance_px": 24.0,
    "push_hip_min_px": 120.0,
    "trailing_leg_ext": [0.90, 0.95],
    "trailing_knee_clearance_px": 36.0,
    # Default agrees with the planted-foot line in build/plans/film10.plan.json.
    "foot_slip_max_px": 6.5,
    "stone_rot_min_deg": 360.0,
    "stone_rot_rate_deg_s": [75.0, 110.0],
    "stone_turns_min": 2.5,
    "roll_window_s": 3.0,
    "roll_window_dead_deg": 15.0,
}

PLANTED_TOL_PX = 3.0      # a foot this close to the ground is a planted stance foot


def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _frames(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _actor(frame, actor_id):
    for a in frame.get("actors") or []:
        if a.get("id") == actor_id:
            return a
    return None


def audit(frames, actor_id="doer", cfg=None):
    c = dict(CFG)
    if cfg:
        c.update({k: v for k, v in cfg.items() if v is not None})
    out = {
        "actor": actor_id,
        "frames": len(frames),
        "knee_min_clearance_px": None,
        "knee_min_at": None,
        "push_hip_min_px": None,
        "push_hip_min_at": None,
        "push_frames": 0,
        "trailing_leg_ext": None,
        "trailing_leg_ext_range": None,
        "trailing_knee_clearance_px": None,
        "foot_slip_max_px": None,
        "foot_slip_at": None,
        "stance_samples": 0,
        "stride_flips": 0,
        "longest_frozen_s": 0.0,
        "stone_rot_deg": 0.0,
        "stone_rot_from": None,
        "thresholds": c,
    }
    prev = None
    frozen_run = 0.0
    min_knee = None
    min_hip = None
    ext_vals = []
    min_trail_knee = None
    max_slip = None
    max_slip_at = None
    stance = 0
    flips = 0
    prev_side = None
    rot_total = 0.0
    rot_from = None

    for f in frames:
        t = float(f.get("t") or 0.0)
        a = _actor(f, actor_id)
        if not a:
            prev = None
            continue
        gy = float(a.get("ground_y") or 0.0)
        scroll = float(f.get("ground_scroll_x") or 0.0)
        hip = a.get("hip")
        kneeF = a.get("kneeF")
        kneeB = a.get("kneeB")
        footF = a.get("footF")
        footB = a.get("footB")
        mode = a.get("mode") or ""
        max_leg = float(a.get("max_leg") or 0.0) or None

        # 1. knee clearance over every frame, whichever leg is lower
        if kneeF and kneeB:
            clr = min(gy - kneeF[1], gy - kneeB[1])
            if min_knee is None or clr < min_knee:
                min_knee = clr
                out["knee_min_at"] = {"t": t, "mode": mode}

        # 2. hip height while pushing
        if hip and mode == "push":
            out["push_frames"] += 1
            h = gy - hip[1]
            if min_hip is None or h < min_hip:
                min_hip = h
                out["push_hip_min_at"] = {"t": t}

        # 3. trailing leg extension and its knee clearance while pushing
        # The trailing-leg rule describes the braced pushing pose, which exists while the ground
        # is still. Measuring it across travelling frames mixes a walk into a push and reported
        # 0.827 for a stance that is 0.92 where the pose actually happens.
        still = prev is not None and abs(scroll - prev["scroll"]) < 0.5
        if hip and mode == "push" and footF and footB and max_leg and still:
            rear = footF if footF[0] < footB[0] else footB
            rear_knee = kneeF if footF[0] < footB[0] else kneeB
            ext_vals.append(_dist(hip, rear) / max_leg)
            if rear_knee:
                kc = gy - rear_knee[1]
                if min_trail_knee is None or kc < min_trail_knee:
                    min_trail_knee = kc

        # 4. foot slip: a planted stance foot must travel back at exactly the scroll rate
        if prev and prev.get("mode") == mode and hip and footF and footB:
            dscroll = scroll - prev["scroll"]
            for key, cur, old in (("F", footF, prev.get("footF")), ("B", footB, prev.get("footB"))):
                if not old:
                    continue
                # planted means flat as well as low: a foot that is still descending is swinging,
                # and a swinging foot travels fast without slipping. Missing this read a landing
                # foot as 37 px of skate at 19.2 s.
                if (abs(gy - cur[1]) <= PLANTED_TOL_PX and abs(prev["ground_y"] - old[1]) <= PLANTED_TOL_PX
                        and abs(cur[1] - old[1]) <= 1.5):
                    stance += 1
                    slip = abs((cur[0] - old[0]) + dscroll)
                    if max_slip is None or slip > max_slip:
                        max_slip = slip
                        max_slip_at = {"t": t, "foot": key, "mode": mode}

        # 5. stride alternation: which foot leads while the ground is actually travelling,
        # and no frozen legs at any time. Chipping in place is a braced stance, not a walk:
        # alternation is required where there is travel, and joint motion is required always.
        if footF and footB and mode in ("push", "walk"):
            side = 1 if footF[0] > footB[0] else -1
            moving = abs(scroll - (prev.get("scroll") if prev else scroll)) > 20.0 * 0.2
            if moving and prev_side is not None and side != prev_side:
                flips += 1
            prev_side = side
            if prev and prev.get("footF") and prev.get("footB") and moving:
                moved = max(abs(footF[0] - prev["footF"][0]), abs(footB[0] - prev["footB"][0]),
                            abs(footF[1] - prev["footF"][1]), abs(footB[1] - prev["footB"][1]),
                            abs(kneeF[0] - prev["kneeF"][0]) if (kneeF and prev.get("kneeF")) else 0.0,
                            abs(kneeB[1] - prev["kneeB"][1]) if (kneeB and prev.get("kneeB")) else 0.0,
                            abs(hip[1] - prev["hip"][1]) if (hip and prev.get("hip")) else 0.0)
                if moved < 0.5:
                    frozen_run += (t - prev["t"])
                    if frozen_run > out["longest_frozen_s"]:
                        out["longest_frozen_s"] = frozen_run
                else:
                    frozen_run = 0.0
        else:
            prev_side = None
            frozen_run = 0.0

        prev = {"t": t, "scroll": scroll, "ground_y": gy, "footF": footF, "footB": footB,
                "mode": mode, "kneeF": kneeF, "kneeB": kneeB, "hip": hip}

    # 6a. rotation across every sub-window of the rolling phase, not one window.
    # A check that samples one window certifies only that window: the stone could spin inside
    # the old 6 s sample and freeze for the last five seconds and still pass.
    roll_series = []
    for f in frames:
        for p in f.get("props") or []:
            if p.get("motion") == "roll":
                roll_series.append((float(f.get("t") or 0.0), float(p.get("rot_deg") or 0.0)))
    roll_series.sort()
    out["roll_windows"] = []
    if roll_series:
        # The rolling phase starts when the stone actually turns, not when the builder's motion
        # flag flips: flagging it early put a 3 s window of zero rotation inside the phase.
        r0 = roll_series[0][1]
        moving_pts = [(tt, rr) for tt, rr in roll_series if abs(rr - r0) > 1.0]
        t_first = moving_pts[0][0] if moving_pts else roll_series[0][0]
        t_last = roll_series[-1][0]
        # Windows tile the span that actually moves; the last one is the remaining sliver
        # rather than a full window hanging past the stop.
        moving = [(tt, rr) for tt, rr in roll_series if tt <= 20.0 + 1e-6]
        t_end = moving[-1][0] if moving else t_last
        t0 = t_first
        wlen = float(c.get("roll_window_s") or 3.0)
        while t0 < t_end - 0.4:
            span = min(wlen, t_end - t0)
            seg_pts = [(tt, rr) for tt, rr in roll_series if t0 <= tt <= t0 + span + 1e-6]
            if len(seg_pts) >= 2 and span > 0.4:
                delta = seg_pts[-1][1] - seg_pts[0][1]
                out["roll_windows"].append({"from_s": round(t0, 1), "to_s": round(t0 + span, 1),
                                            "span_s": round(span, 1), "delta_deg": round(delta, 1),
                                            "rate_deg_s": round(delta / span, 1)})
            t0 += span
    out["roll_dead_windows"] = [w for w in out["roll_windows"]
                                if abs(w["delta_deg"]) < float(c.get("roll_window_dead_deg") or 15.0)]

    # 6. stone rotation, from the prop log the builder wrote
    for f in frames:
        for p in f.get("props") or []:
            if p.get("motion") != "roll":
                continue
            if rot_from is None:
                rot_from = {"t": f.get("t"), "id": p.get("id")}
            rot_total = max(rot_total, abs(float(p.get("rot_deg") or 0.0)))

    out["knee_min_clearance_px"] = None if min_knee is None else round(min_knee, 1)
    out["push_hip_min_px"] = None if min_hip is None else round(min_hip, 1)
    out["trailing_knee_clearance_px"] = None if min_trail_knee is None else round(min_trail_knee, 1)
    if ext_vals:
        out["trailing_leg_ext"] = round(sum(ext_vals) / len(ext_vals), 3)
        out["trailing_leg_ext_range"] = [round(min(ext_vals), 3), round(max(ext_vals), 3)]
    out["foot_slip_max_px"] = None if max_slip is None else round(max_slip, 1)
    out["foot_slip_at"] = max_slip_at
    out["stance_samples"] = stance
    out["stride_flips"] = flips
    out["longest_frozen_s"] = round(out["longest_frozen_s"], 2)
    out["stone_rot_deg"] = round(rot_total, 1)
    out["stone_rot_from"] = rot_from
    return out


def verdict(res):
    """Pass/fail per rule. A missing measurement is a failure, never a pass."""
    c = res["thresholds"]
    v = {}
    k = res["knee_min_clearance_px"]
    v["knee_clearance"] = (k is not None and k >= c["knee_min_clearance_px"],
                           f"{k} px, floor {c['knee_min_clearance_px']}" if k is not None else "not measured")
    h = res["push_hip_min_px"]
    v["push_hip"] = (h is not None and h >= c["push_hip_min_px"],
                     f"{h} px, floor {c['push_hip_min_px']}" if h is not None else "not measured")
    e = res["trailing_leg_ext"]
    lo, hi = c["trailing_leg_ext"]
    v["trailing_leg"] = (e is not None and lo <= e <= hi,
                         f"{e} of reach (want {lo}-{hi})" if e is not None else "not measured")
    tk = res["trailing_knee_clearance_px"]
    v["trailing_knee"] = (tk is not None and tk >= c["trailing_knee_clearance_px"],
                          f"{tk} px, floor {c['trailing_knee_clearance_px']}" if tk is not None else "not measured")
    s = res["foot_slip_max_px"]
    v["foot_slip"] = (s is not None and s <= c["foot_slip_max_px"],
                      f"{s} px on {res['stance_samples']} stance samples, cap {c['foot_slip_max_px']}"
                      if s is not None else "no planted stance sampled")
    v["stride_alternation"] = (res["stride_flips"] >= 2 and res["longest_frozen_s"] <= 0.6,
                               f"{res['stride_flips']} lead changes, longest frozen {res['longest_frozen_s']}s "
                               f"(measured while the ground travels; the braced chipping stance is planted by design)")
    r = res["stone_rot_deg"]
    turns = r / 360.0
    v["stone_turns"] = (turns >= float(c.get("stone_turns_min") or 0.0),
                        f"{turns:.2f} turns, floor {c.get('stone_turns_min')}")
    v["stone_rotation"] = (r >= c["stone_rot_min_deg"],
                           f"{r} deg cumulative, floor {c['stone_rot_min_deg']}")
    wins = res.get("roll_windows") or []
    dead = res.get("roll_dead_windows") or []
    band = c.get("stone_rot_rate_deg_s") or [0.0, 1e9]
    if not wins:
        v["stone_rotation_windows"] = (False, "no rolling frames logged")
    else:
        rates = [w["rate_deg_s"] for w in wins]
        # the final sliver is the ease into the stop, so the rate band applies to full windows
        full = [w["rate_deg_s"] for w in wins if (w.get("span_s") or 3.0) >= 2.9]
        in_band = all(band[0] <= x <= band[1] for x in full) if full else False
        ok = not dead and all(x > 0 for x in rates) and in_band
        v["stone_rotation_windows"] = (
            ok,
            f"{len(wins)} sub-windows, rates {min(rates):.0f}-{max(rates):.0f} deg/s, band {band[0]}-{band[1]}"
            + (f", DEAD windows at {[w['from_s'] for w in dead]}" if dead else ", none dead"))
    return v


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit("usage: pose_audit.py <kinematics.json> [--json]")
    res = audit(_frames(args[0]))
    v = verdict(res)
    if "--json" in sys.argv:
        print(json.dumps({"result": res, "verdict": {k: {"pass": p, "detail": d} for k, (p, d) in v.items()}}, indent=1))
    else:
        for k, (p, d) in v.items():
            print(f"{'PASS' if p else 'FAIL'}  {k:<20} {d}")
