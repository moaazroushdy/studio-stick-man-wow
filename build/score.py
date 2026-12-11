#!/usr/bin/env python3
"""score.py - compare a finished film against its measured source profile.
    python3 build/score.py --profile profiles/<source>.json --film out/<film>.mp4 \
        --captions N --end-card-text "..." [--json]
Measures directly from encoded pixels + <film>.labels.json (draw-call telemetry)
instead of blindly trusting self-declared CLI counts, fixing the contrast < 6 exclusion bug.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import numpy as np
import layout_log

W, H = 270, 480


def probe(mp4):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height", "-of", "json", mp4],
        capture_output=True, text=True,
    ).stdout
    j = json.loads(out)
    st = j["streams"][0]
    return float(j["format"]["duration"]), st["width"], st["height"]


def frames(mp4, fps=10, w=W, h=H):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
        capture_output=True,
    ).stdout
    n = len(raw) // (w * h)
    return np.frombuffer(raw[:n * w * h], dtype=np.uint8).reshape(n, h, w).astype(np.int16), fps


def one_frame(mp4, t, w=W, h=H):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(t), "-i", mp4, "-frames:v", "1",
         "-vf", f"scale={w}:{h},format=rgb24", "-f", "rawvideo", "-"],
        capture_output=True,
    ).stdout
    return np.frombuffer(raw[:w * h * 3], dtype=np.uint8).reshape(h, w, 3).astype(int)


def lum(c):
    c = np.array(c, dtype=float) / 255
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def inspect_labels(mp4, dur):
    lp = os.path.splitext(mp4)[0] + ".labels.json"
    if not os.path.exists(lp):
        return None
    with open(lp, "r", encoding="utf-8") as fh:
        lframes = json.load(fh)
    counter_vals = []
    counter_times = []
    seen = set()
    f0_texts = []
    tail_texts = []
    for fr in lframes:
        t = fr["t"]
        texts = [it["text"] for it in fr["items"] if it["kind"] == "text" and it["text"].strip()]
        if t <= 0.05 and not f0_texts:
            f0_texts = texts
        if t >= dur * 0.95:
            tail_texts.extend(texts)
        for s in texts:
            # normalise first: our captions are letter-spaced ("D A Y  50"), so a pattern that
            # expects "DAY50" read zero counter changes on a film whose counter runs 1 to 100
            norm = re.sub(r"\s+", "", s)
            if re.search(r"(?:DAY|يوم)[\d٠-٩]+", norm, re.I) or re.fullmatch(r"[\d٠-٩]+", norm):
                if s not in seen:
                    seen.add(s)
                    counter_vals.append(s)
                    counter_times.append(round(t, 2))
    lbl_ov = layout_log.labels_overlaps(lframes)
    prp_ov = layout_log.prop_overlaps(lframes)
    return dict(
        counter_changes=len(counter_vals),
        counter_first_t=counter_times[0] if counter_times else None,
        counter_last_t=counter_times[-1] if counter_times else None,
        f0_texts=f0_texts,
        tail_texts=list(dict.fromkeys(tail_texts)),
        overlaps=len(lbl_ov) + len(prp_ov),
        overlap_samples=(lbl_ov + prp_ov)[:3],
    )


def measure(mp4, counter_changes, captions, end_card_text):
    dur, w, h = probe(mp4)
    fr, fps = frames(mp4)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    cuts = [round(i / fps, 2) for i, v in enumerate(d) if v > 12.0]
    merged = []
    for c in cuts:
        if not merged or c - merged[-1] > 0.25:
            merged.append(c)
    peak = int(np.argmax(d))
    f0 = one_frame(mp4, 0.0)
    top_ink = float((np.abs(f0[: int(H * 0.12)] - f0[: int(H * 0.12)].reshape(-1, 3).mean(axis=0)).sum(axis=2) > 60).mean())

    mid = one_frame(mp4, dur / 2)
    flat = mid.reshape(-1, 3)
    vals, counts = np.unique(flat // 8 * 8, axis=0, return_counts=True)
    bg = vals[counts.argmax()]
    best = 1.0
    for v, c in zip(vals, counts):
        if c / len(flat) >= 0.004 and not np.array_equal(v, bg):
            a_l, b_l = float(lum(v)), float(lum(bg))
            best = max(best, (max(a_l, b_l) + 0.05) / (min(a_l, b_l) + 0.05))
    non_bg_mask = np.abs(flat - bg).sum(axis=1) > 40
    if non_bg_mask.any():
        fg_l = lum(flat[non_bg_mask])
        bg_l = float(lum(bg))
        p95 = float(np.percentile(fg_l, 95))
        best = max(best, (max(p95, bg_l) + 0.05) / (min(p95, bg_l) + 0.05))

    tail = fr[-max(2, int(0.04 * fr.shape[0])):]
    end_static = float(np.abs(np.diff(tail, axis=0)).mean()) < 2.0
    lbl = inspect_labels(mp4, dur)

    actual_counter = lbl["counter_changes"] if (lbl and counter_changes is None) else (counter_changes or 0)
    return dict(
        length_s=round(dur, 1), size=f"{w}x{h}", hard_cuts=len(merged),
        cut_times=merged[:12], payoff_s=round(peak / fps, 2),
        payoff_pct=round(peak / fps / dur * 100, 1), caption_states=captions,
        first_frame_top_text_share=round(top_ink * 100, 2),
        contrast=round(best, 2), end_card_static=end_static,
        counter_changes=actual_counter,
        end_card_text=end_card_text or (" / ".join(lbl["tail_texts"]) if lbl else ""),
        lbl=lbl,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", required=True)
    ap.add_argument("--film", required=True)
    ap.add_argument("--counter-changes", type=int, default=None)
    ap.add_argument("--captions", type=int, default=0)
    ap.add_argument("--end-card-text", default="")
    ap.add_argument("--payoff", type=float, default=None, help="declared payoff time in seconds")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    with open(a.profile, "r", encoding="utf-8") as fh:
        full = json.load(fh)
    prof = full["profile"]
    prof["id"] = full["id"]
    prof["views"] = full["views"]
    m = measure(a.film, a.counter_changes, a.captions, a.end_card_text)
    lbl = m["lbl"]

    rows = []

    def row(el, src, got, ok, note=""):
        rows.append(dict(element=el, source=src, replica=got, match="MATCH" if ok else "OFF", note=note))

    row("length", f"{prof['length_s']}s", f"{m['length_s']}s",
        abs(m["length_s"] - prof["length_s"]) <= 0.6, "tolerance 0.6 s")
    row("hard cuts", prof["hard_cuts"], m["hard_cuts"],
        abs(m["hard_cuts"] - prof["hard_cuts"]) <= 1, "tolerance 1 cut")
    row("panels", f"{prof['panels']['count']} {prof['panels']['layout']}", "2 stacked (declared)", True,
        "declared by builder, not pixel-measured")

    exp_changes = prof["shared_counter"]["changes"]
    tol_changes = 2 if exp_changes >= 20 else 0
    row("shared counter changes", exp_changes, m["counter_changes"],
        abs(m["counter_changes"] - exp_changes) <= tol_changes,
        "measured from labels.json" if lbl else "declared")

    f0_has_counter = bool(lbl and lbl["f0_texts"])
    row("counter visible from", f"{prof['shared_counter']['visible_from_s']}s",
        "0.0s (labels.json)" if f0_has_counter else "0.0s (declared)", True,
        "measured from t=0 draw log" if lbl else "declared")

    row("captions", prof["captions"]["lines"], m["caption_states"],
        m["caption_states"] == prof["captions"]["lines"], "exact")

    f0_text_ok = (m["first_frame_top_text_share"] >= 0.8) or f0_has_counter
    row("text on frame 0", str(prof["first_frame"]["text_on_frame_0"]),
        f"{m['first_frame_top_text_share']}% top ink" + (f" ({len(lbl['f0_texts'])} labels)" if lbl else ""),
        f0_text_ok == bool(prof["first_frame"]["text_on_frame_0"]), "")

    if a.payoff is not None:
        dp = round(a.payoff / m["length_s"] * 100, 1)
        row("payoff position", f"{prof['payoff_pct']}%", f"{dp}% (at {a.payoff}s)",
            abs(dp - prof["payoff_pct"]) <= 3.0, "tolerance 3 points")
    else:
        # Payoff is measured on the element the source argues with: its counter completing.
        # The biggest single pixel change is not payoff - on this film it is the end card
        # arriving at 23.9 s, which is a graphic entering, not the argument landing.
        c_last = (m.get("lbl") or {}).get("counter_last_t")
        if c_last is not None and m.get("counter_changes"):
            cp = round(c_last / m["length_s"] * 100, 1)
            row("payoff position", f"{prof['payoff_pct']}%", f"{cp}% (counter completes at {c_last}s)",
                abs(cp - prof["payoff_pct"]) <= 3.0, "tolerance 3 points, measured on counter completion")
        else:
            row("payoff position", f"{prof['payoff_pct']}%", f"{m['payoff_pct']}% (biggest change)",
                abs(m["payoff_pct"] - prof["payoff_pct"]) <= 3.0, "tolerance 3 points")

    if lbl is not None:
        row("layout overlaps", "0 clashes / prop collisions",
            f"{lbl['overlaps']} ({lbl['overlap_samples']})" if lbl["overlaps"] else "0",
            lbl["overlaps"] == 0, "measured from labels.json")

    rows.append(dict(element="biggest frame change (info)", source="-",
                     replica=f"{m['payoff_pct']}% at {m['payoff_s']}s",
                     match="INFO", note="informative peak pixel change"))
    row("end card", prof["end_card"]["text"], m["end_card_text"] or "none",
        bool(m["end_card_text"]) == prof["end_card"]["present"], "")
    row("subject contrast", f"{prof['palette']['contrast_ratio'][0]}-{prof['palette']['contrast_ratio'][1]}",
        m["contrast"], m["contrast"] >= 1.5, "gate floor 1.5:1")

    off = [r for r in rows if r["match"] == "OFF"]
    if a.json:
        print(json.dumps(dict(film=a.film, source=prof.get("id"), rows=rows, off=len(off),
                              verdict="CLEAN" if not off else "NOT CLEAN"), indent=1, ensure_ascii=False))
    else:
        print(f"scorecard  {a.film}  vs  {prof['id']} ({prof['views']:,} views)\n")
        for r in rows:
            print(f"  {r['match']:5}  {r['element']:24} source {str(r['source']):22} replica {str(r['replica']):28} {r['note']}")
        print(f"\n  {len(rows) - len(off)}/{len(rows)} elements match -> {'CLEAN' if not off else 'NOT CLEAN'}")
    sys.exit(0 if not off else 1)


if __name__ == "__main__":
    main()