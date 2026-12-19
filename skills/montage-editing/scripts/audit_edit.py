#!/usr/bin/env python3
"""Montage QC audit on an encoded file: loudness, silences (audio holes),
black/freeze frames, scene-cut list + shot-length curve stats.
Usage: audit_edit.py <file.mp4> [--json]"""
import json, re, subprocess, sys

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stderr

def main():
    path = sys.argv[1]
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,size:stream=codec_type,width,height,r_frame_rate",
         "-of", "json", path], capture_output=True, text=True)
    info = json.loads(probe.stdout or "{}")
    dur = float(info.get("format", {}).get("duration", 0))

    loud = run(["ffmpeg", "-i", path, "-vn", "-af",
                "loudnorm=print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", loud, re.S)
    loudness = json.loads(m.group(0)) if m else {}

    sil = run(["ffmpeg", "-i", path, "-vn", "-af",
               "silencedetect=noise=-45dB:d=0.35", "-f", "null", "-"])
    silences = []
    starts = re.findall(r"silence_start: ([\d.]+)", sil)
    ends = re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", sil)
    for s, (e, d) in zip(starts, ends):
        silences.append({"start": float(s), "end": float(e), "dur": float(d)})

    blk = run(["ffmpeg", "-i", path, "-vf", "blackdetect=d=0.2:pix_th=0.10",
               "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", blk)

    frz = run(["ffmpeg", "-i", path, "-vf", "freezedetect=n=-50dB:d=3",
               "-an", "-f", "null", "-"])
    freezes = re.findall(r"freeze_start: ([\d.]+)", frz)

    scn = run(["ffmpeg", "-i", path, "-vf",
               "select='gt(scene,0.35)',showinfo", "-an", "-f", "null", "-"])
    cuts = sorted(float(x) for x in re.findall(r"pts_time:([\d.]+)", scn))
    bounds = [0.0] + cuts + [dur]
    shots = [round(b - a, 2) for a, b in zip(bounds, bounds[1:]) if b - a > 0.05]
    equal3 = any(abs(shots[i] - shots[i+1]) < 0.05 and
                 abs(shots[i+1] - shots[i+2]) < 0.05
                 for i in range(len(shots) - 2))

    report = {
        "file": path, "duration_s": round(dur, 2),
        "loudness_lufs": loudness.get("input_i"),
        "true_peak_dbtp": loudness.get("input_tp"),
        "silences_over_0.35s": silences,
        "black_segments": blacks, "freeze_starts_over_3s": freezes,
        "scene_cuts_s": cuts, "shot_lengths_s": shots,
        "three_equal_shots_in_row": equal3,
        "gates": {
            "loudness_-14±1": loudness.get("input_i") is not None and
                abs(float(loudness["input_i"]) + 14) <= 1.0,
            "true_peak_<=-1.5": loudness.get("input_tp") is not None and
                float(loudness["input_tp"]) <= -1.5,
            "no_black": not blacks, "no_freeze_over_3s": not freezes,
            "no_3_equal_shots": not equal3,
            "silences_review_needed": bool(silences),
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
