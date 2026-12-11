#!/usr/bin/env python3
"""measure.py - what is actually in the encoded file.

Independent measurement pass. Written from scratch for the evaluator role; it does
not import or reuse the studio agent's loop code.

Every number this prints is computed from the encoded pixels or samples. Nothing
here is an opinion, a target, or a retention estimate.

    python3 measure.py film.mp4 [film2.mp4 ...]  ->  measure.json
"""
import json
import os
import subprocess
import sys

import numpy as np

W, H = 180, 320         # decode size: the size the source is measured at too. 64x114 was
                        # averaging nine times the pixels, so an absolute grey-level threshold
                        # meant something different here than in every comparison against the source.
FPS = 30.0
BANDS = 5               # horizontal bands, top -> bottom, for locating activity

def _iter_frames(path, w=None, h=None, fps=None, extra="", vf=None, rate_flag=False):
    """Yield grey frames one at a time. Constant memory: nothing is materialised.

    A 50 s film at 180x320 is 1500 frames; holding them as float32 costs 345 MB, and the clean pass
    at 270x480 costs another 777 MB, which is why the gate was OOM-killed on a 2 GB machine at about
    1.9 GB. Nothing here needs the whole sequence at once.
    """
    w = w or W
    h = h or H
    fps = fps or FPS
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    if vf:
        cmd += ["-vf", vf]
    else:
        cmd += ["-vf", f"fps={int(fps)},scale={w}:{h}:flags=area{extra},format=gray"]
    if rate_flag:
        cmd += ["-r", str(int(fps))]
    cmd += ["-f", "rawvideo", "-"]
    proc = subprocess.Popen(cmd,
        stdout=subprocess.PIPE, bufsize=w * h * 4)
    n = w * h
    try:
        while True:
            buf = proc.stdout.read(n)
            if len(buf) < n:
                break
            yield np.frombuffer(buf, dtype=np.uint8).reshape(h, w).astype(np.float32)
    finally:
        proc.stdout.close()
        proc.wait()



def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v.get("r_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    return {
        "duration_s": round(float(d["format"].get("duration", 0.0)), 3),
        "width": int(v.get("width") or 0),
        "height": int(v.get("height") or 0),
        "fps": round(fps, 3),
        "vcodec": v.get("codec_name"),
        "video_bitrate_kbps": round(int(v.get("bit_rate") or 0) / 1000, 1) if v.get("bit_rate") else None,
        "file_mb": round(os.path.getsize(path) / 1e6, 2),
        "audio": None if a is None else {
            "codec": a.get("codec_name"),
            "channels": a.get("channels"),
            "sample_rate": int(a.get("sample_rate") or 0),
            "bitrate_kbps": round(int(a.get("bit_rate") or 0) / 1000, 1) if a.get("bit_rate") else None,
        },
    }


def frames(path):
    """Decode to (n, H, W) float32 grey in 0..255."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path,
         "-vf", f"scale={W}:{H},format=gray", "-r", str(int(FPS)),
         "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[: n * W * H], dtype=np.uint8).reshape(n, H, W).astype(np.float32)


def _clean_pass(path, w=270, h=480, fps=10.0, noise_thr=None):
    """Grain-suppressed pass, streamed: per-frame histograms of the frame difference, no sequence held.

    Every number this used to compute from a materialised (n, h, w) array is derivable from per-frame
    diff histograms plus per-pixel first and second moments, which is about 3 MB instead of 777 MB.
    """
    BINS = 256
    n = 0
    prev = None
    pix_sum = np.zeros((h, w), dtype=np.float64)
    pix_sq = np.zeros((h, w), dtype=np.float64)
    hist_full, hist_top, hist_seam, hist_bot = [], [], [], []
    mean_diffs, mean_top, mean_seam, mean_bot = [], [], [], []
    y_top = int(h * 0.45); y_seam = int(h * 0.54); y_bot = int(h * 0.85)
    for fr in _iter_frames(path, w, h, fps, extra=",boxblur=1:1"):
        n += 1
        pix_sum += fr
        pix_sq += fr * fr
        if prev is not None:
            d = np.abs(fr - prev)
            mean_diffs.append(float(d.mean()))
            mean_top.append(float(d[:y_top].mean()))
            mean_seam.append(float(d[y_top:y_seam].mean()))
            mean_bot.append(float(d[y_seam:y_bot].mean()))
            for store, sl in ((hist_full, slice(0, h)), (hist_top, slice(0, y_top)),
                              (hist_seam, slice(y_top, y_seam)), (hist_bot, slice(y_seam, y_bot))):
                dd = d[sl]
                store.append(np.bincount(np.clip(dd, 0, BINS - 1).astype(np.uint8).ravel(),
                                         minlength=BINS))
        prev = fr
    if n < 3 or not mean_diffs:
        return {}
    dur = n / float(fps)
    sigma = float(np.median(np.sqrt(np.maximum(pix_sq / n - (pix_sum / n) ** 2, 0.0))))
    thr = float(noise_thr) if noise_thr else max(3.0 * sigma, 4.0)
    tvec = np.arange(len(mean_diffs)) / float(fps)

    def share(hist_list, k, total_px):
        hh = hist_list[k]
        return float(hh[int(thr) + 1:].sum()) / max(1, total_px)

    def excess(hist_list, k, total_px):
        hh = hist_list[k]
        idx = np.arange(len(hh))
        return float(((idx - thr).clip(min=0) * hh).sum()) / max(1, total_px)

    px_full = h * w; px_top = y_top * w; px_seam = (y_seam - y_top) * w; px_bot = (y_bot - y_seam) * w
    share_full = np.array([share(hist_full, k, px_full) for k in range(len(hist_full))])
    share_top = np.array([share(hist_top, k, px_top) for k in range(len(hist_top))])
    share_seam = np.array([share(hist_seam, k, px_seam) for k in range(len(hist_seam))])
    share_bot = np.array([share(hist_bot, k, px_bot) for k in range(len(hist_bot))])

    def _stats(share_arr, mean_arr, q_thr):
        pf = np.array(mean_arr)
        quiet = share_arr < 0.005
        runs, start = [], None
        for i, q in enumerate(quiet):
            if q and start is None:
                start = i
            elif not q and start is not None:
                runs.append((float(tvec[start]), float(tvec[i - 1]) + 1.0 / fps)); start = None
        if start is not None:
            runs.append((float(tvec[start]), float(tvec[-1]) + 1.0 / fps))
        longest = max(runs, key=lambda r: r[1] - r[0]) if runs else (0.0, 0.0)
        m_first3 = float(pf[tvec < 3.0].mean()) if (tvec < 3.0).any() else 0.0
        mv = (tvec >= 0.80 * dur) & (tvec < 0.96 * dur)
        m_verd = float(pf[mv].mean()) if mv.any() else 0.0
        return {
            "motion_energy": round(float(pf.mean()), 3),
            "longest_still_s": round(longest[1] - longest[0], 2),
            "longest_still_at_s": round(longest[0], 2),
            "first_3s_motion": round(m_first3, 3),
            "verdict_window_motion": round(m_verd, 3),
        }

    full = _stats(share_full, mean_diffs, 0.20)
    per_sec = []
    for sec in range(max(1, int(round(dur)))):
        m = (tvec >= sec) & (tvec < sec + 1)
        per_sec.append(round(float(np.array(mean_diffs)[m].mean()), 3) if m.any() else 0.0)
    full["per_sec_motion"] = per_sec
    full["panels"] = {
        "top": _stats(share_top, mean_top, 0.14),
        "seam": _stats(share_seam, mean_seam, 0.10),
        "bottom": _stats(share_bot, mean_bot, 0.14),
    }
    full["grain_sigma"] = round(sigma, 3)
    full["grain_thr"] = round(thr, 2)
    full["moving_share"] = round(float(share_full.mean()), 4)
    full["excess_energy"] = round(float(np.mean([excess(hist_full, k, px_full) for k in range(len(hist_full))])), 3)
    full["moving_share_panels"] = {
        "top": round(float(share_top.mean()), 4),
        "seam": round(float(share_seam.mean()), 4),
        "bottom": round(float(share_bot.mean()), 4),
    }
    sec_n = max(1, int(round(dur)))
    full["moving_share_per_sec"] = [
        round(float(share_full[int(s * fps):int((s + 1) * fps)].mean()), 4) if len(share_full[int(s * fps):int((s + 1) * fps)]) else 0.0
        for s in range(sec_n)
    ]
    return full


def visual(path, noise_thr=None):
    """Motion, change events and bands, streamed. Constant memory, same numbers.

    This used to decode the whole film into an (n, H, W) float32 array: 345 MB at 50 s, on top of the
    clean pass, which is what killed the gate on a 2 GB machine. Every figure below is derivable from
    per-frame differences, per-row accumulators and per-frame diff histograms.
    """
    BINS = 256
    n = 0
    prev = None
    pix_sum = np.zeros((H, W), dtype=np.float64)
    pix_sq = np.zeros((H, W), dtype=np.float64)
    per_frame, hists, lum = [], [], []
    row_diff_sum = np.zeros(H, dtype=np.float64)
    for fr in _iter_frames(path, W, H, FPS, vf=f"scale={W}:{H},format=gray", rate_flag=True):
        n += 1
        pix_sum += fr
        pix_sq += fr * fr
        lum.append(float(fr.mean()))
        if prev is not None:
            d = np.abs(fr - prev)
            per_frame.append(float(d.mean()))
            row_diff_sum += d.mean(axis=1)
            hists.append(np.bincount(np.clip(d, 0, BINS - 1).astype(np.uint8).ravel(), minlength=BINS))
        prev = fr
    if n < 3 or not per_frame:
        return {"frames": n}
    per_frame = np.array(per_frame)
    t = np.arange(len(per_frame)) / FPS
    sigma = float(np.median(np.sqrt(np.maximum(pix_sq / n - (pix_sum / n) ** 2, 0.0))))
    thr = float(noise_thr) if noise_thr else max(3.0 * sigma, 4.0)
    total_px = H * W
    share = np.array([float(hh[int(thr) + 1:].sum()) / total_px for hh in hists])

    thr_ev = max(3.0, float(np.percentile(per_frame, 92)))
    events = []
    for i in np.where(per_frame > thr_ev)[0]:
        ti = float(t[i])
        if not events or ti - events[-1] > 0.4:
            events.append(ti)

    quiet = share < 0.005
    runs, start_i = [], None
    for i, q in enumerate(quiet):
        if q and start_i is None:
            start_i = i
        elif not q and start_i is not None:
            runs.append((float(t[start_i]), float(t[i - 1]) + 1.0 / FPS)); start_i = None
    if start_i is not None:
        runs.append((float(t[start_i]), float(t[-1]) + 1.0 / FPS))
    runs.sort(key=lambda r: r[1] - r[0], reverse=True)
    longest = max(runs, key=lambda r: r[1] - r[0]) if runs else (0.0, 0.0)

    band_energy = row_diff_sum / max(1.0, len(per_frame))
    BANDS = 5
    rows = np.array_split(np.arange(H), BANDS)
    band_share = [round(float(band_energy[r].sum() / max(band_energy.sum(), 1e-6)), 3) for r in rows]
    text_band = int(np.argmax(band_share))
    band_only = [float(band_energy[r].mean()) for r in rows]
    lum_arr = np.array(lum)
    out = {
        "frames": n,
        "duration_s": round(n / FPS, 3),
        "motion_energy": round(float(per_frame.mean()), 3),
        "motion_energy_p95": round(float(np.percentile(per_frame, 95)), 3),
        "change_events": len(events),
        "change_rate_per_s": round(len(events) / (n / FPS), 3),
        "change_times": [round(x, 2) for x in events],
        "longest_still_s": round(longest[1] - longest[0], 2) if runs else 0.0,
        "still_definition": "moving area below 0.5% of the picture",
        "still_window_moving_share": round(float(share[max(0, int(longest[0] * FPS)):max(1, int(longest[1] * FPS))].mean()), 4) if runs else 0.0,
        "longest_still_at_s": round(longest[0], 2) if runs else 0.0,
        "stills_over_2s": [[round(a, 2), round(b, 2)] for a, b in runs if b - a > 2.0],
        "first_motion_s": round(float(t[np.argmax(per_frame > 1.0)]), 2) if (per_frame > 1.0).any() else None,
        "band_activity_share": band_share,
        "busiest_band": text_band,
        "band_energy": [round(x, 3) for x in band_only],
        "luma_mean": round(float(lum_arr.mean()), 1),
        "luma_swing": round(float(lum_arr.max() - lum_arr.min()), 1),
        "luma_std_over_time": round(float(lum_arr.std()), 2),
    }
    try:
        out["clean"] = _clean_pass(path, noise_thr=noise_thr)
    except Exception as e:
        out["clean_error"] = str(e)
    return out


def audio(path):
    if probe(path)["audio"] is None:
        return None
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vn",
         "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
        capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if x.size == 0:
        return None
    win = 160                                    # 20 ms
    n = x.size // win
    rms = np.sqrt((x[: n * win].reshape(n, win) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms + 1e-12)
    t = np.arange(n) * win / 8000.0
    silent = db < -45.0
    # longest silent run
    best, start, best_at = 0.0, None, 0.0
    for i, s in enumerate(silent):
        if s and start is None:
            start = i
        elif not s and start is not None:
            if t[i] - t[start] > best:
                best, best_at = float(t[i] - t[start]), float(t[start])
            start = None
    if start is not None and t[-1] - t[start] > best:
        best, best_at = float(t[-1] - t[start]), float(t[start])
    # audible onsets after a gap
    onsets = []
    prev_silent = True
    for i, s in enumerate(silent):
        if prev_silent and not s and db[i] > -35:
            onsets.append(round(float(t[i]), 2))
        prev_silent = s
    return {
        "silence_share": round(float(silent.mean()), 3),
        "longest_silence_s": round(best, 2),
        "longest_silence_at_s": round(best_at, 2),
        "first_sound_s": onsets[0] if onsets else None,
        "onset_count": len(onsets),
        "onset_times": onsets[:40],
        "peak_dbfs": round(float(db.max()), 1),
        "mean_dbfs": round(float(db[~silent].mean()) if (~silent).any() else -99, 1),
        "dynamic_range_db": round(float(np.percentile(db, 95) - np.percentile(db, 10)), 1),
        "clipped_share": round(float((np.abs(x) > 0.999).mean()), 5),
    }


def analyse(path, ref_profile=None):
    r = {"file": os.path.basename(path), "path": path, "probe": probe(path)}
    _thr = None
    if ref_profile:
        _cm = (ref_profile.get("profile") or ref_profile).get("calibrated_motion") or {}
        _thr = _cm.get("grain_thr")
    r["visual"] = visual(path, noise_thr=_thr)
    r["audio"] = audio(path)
    p = r["probe"]
    r["aspect"] = round(p["width"] / p["height"], 3) if p["height"] else None
    r["vertical_9x16"] = bool(p["height"] > p["width"])
    if ref_profile:
        prof = ref_profile.get("profile", ref_profile)
        cm = prof.get("calibrated_motion") or {}
        cl = r["visual"].get("clean") or {}
        if cm.get("motion_energy") and cl.get("motion_energy") is not None:
            ref_e = float(cm["motion_energy"])
            pn = cl.get("panels") or {}
            r["calibration"] = {
                "source_id": ref_profile.get("id"),
                "overall_ratio": round(cl["motion_energy"] / max(0.01, ref_e), 2),
                "top_panel_ratio": round((pn.get("top", {}).get("motion_energy") or 0.0) / max(0.01, ref_e), 2),
                "bottom_panel_ratio": round((pn.get("bottom", {}).get("motion_energy") or 0.0) / max(0.01, ref_e), 2),
                "first_3s_ratio": round(cl["first_3s_motion"] / max(0.01, float(cm.get("first_3s_motion", ref_e))), 2),
                "verdict_window_ratio": round(cl["verdict_window_motion"] / max(0.01, float(cm.get("verdict_window_motion", ref_e))), 2),
            }
    return r


def main(argv):
    out = [analyse(p) for p in argv[1:]]
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "measure.json")
    json.dump(out, open(dest, "w"), indent=1)
    for r in out:
        v, a = r["visual"], r["audio"] or {}
        print(f'{r["file"]}  {r["probe"]["width"]}x{r["probe"]["height"]} {r["probe"]["fps"]}fps '
              f'{r["probe"]["duration_s"]}s {r["probe"]["file_mb"]}MB  motion={v["motion_energy"]} '
              f'changes={v["change_events"]} ({v["change_rate_per_s"]}/s) still={v["longest_still_s"]}s@'
              f'{v["longest_still_at_s"]}s firstmotion={v["first_motion_s"]}s '
              f'silence={a.get("silence_share")} onsets={a.get("onset_count")}')
    print(f"\nwrote {dest}")


if __name__ == "__main__":
    main(sys.argv)
