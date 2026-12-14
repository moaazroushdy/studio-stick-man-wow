#!/usr/bin/env python3
"""Viral video analyzer (our implementation).

Essence inspired by udaysrinu/viral-video-analyzer (MIT):
URL/file -> frames + audio + transcript + metadata -> pattern summary.
This code is written from scratch for ads-legendary / studio-stick-man-wow
and adds our rubric: frame-0 hook, named-recipient share, fingerprint,
state-change pacing, comment contest, loop.

Usage:
  python3 analyze.py <video.mp4|URL> [--fps 1] [--out DIR] [--skip-transcribe]
URL download needs yt-dlp on PATH. Transcription needs openai-whisper (optional).
"""
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-600:], file=sys.stderr)
    return r

def probe(video):
    r = run(["ffprobe","-v","quiet","-print_format","json",
             "-show_format","-show_streams",str(video)])
    return json.loads(r.stdout or "{}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source"); ap.add_argument("--fps",type=float,default=1.0)
    ap.add_argument("--out",default="analysis"); ap.add_argument("--skip-transcribe",action="store_true")
    ap.add_argument("--whisper-model",default="base")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    if re.match(r"https?://", a.source):
        if not shutil.which("yt-dlp"):
            sys.exit("yt-dlp not on PATH: pip install yt-dlp")
        run(["yt-dlp","--write-info-json","--no-playlist","-f","bv*+ba/b",
             "--merge-output-format","mp4","-o",str(out/"video.%(ext)s"),a.source])
        vids = [p for p in out.glob("video.*") if p.suffix in (".mp4",".mkv",".webm",".mov")]
        if not vids: sys.exit("download failed")
        video = vids[0]
    else:
        video = Path(a.source)
        if not video.exists(): sys.exit(f"not found: {video}")
    meta = probe(video)
    (out/"metadata.json").write_text(json.dumps(meta,indent=2))
    frames = out/"frames"; frames.mkdir(exist_ok=True)
    run(["ffmpeg","-y","-i",str(video),"-vf",f"fps={a.fps}","-q:v","3",str(frames/"frame_%04d.jpg")])
    n = len(list(frames.glob("*.jpg")))
    transcript = ""
    if not a.skip_transcribe:
        audio = out/"audio.wav"
        run(["ffmpeg","-y","-i",str(video),"-vn","-ac","1","-ar","16000",str(audio)])
        try:
            import whisper
            res = whisper.load_model(a.whisper_model).transcribe(str(audio), fp16=False)
            transcript = res["text"].strip()
            (out/"transcript.txt").write_text(transcript)
            srt=[]
            for i,s in enumerate(res.get("segments",[]),1):
                f=lambda t:f"{int(t//3600):02}:{int(t%3600//60):02}:{int(t%60):02},{int(t%1*1000):03}"
                srt += [str(i),f"{f(s['start'])} --> {f(s['end'])}",s["text"].strip(),""]
            (out/"transcript.srt").write_text("\n".join(srt))
        except ImportError:
            print("whisper not installed; frames+metadata only")
    dur = float(meta.get("format",{}).get("duration",0) or 0)
    (out/"summary.md").write_text(f"""# Viral Analysis — {video.name}
Source: {a.source} | Duration: {dur:.1f}s | Frames: {n} @ {a.fps}fps
Transcript: {transcript[:400] or '(none)'}

## Rubric (fill from frames + transcript, evidence per line)
| Factor | Score 0-2 | Evidence (frame/time) |
|---|---|---|
| Frame-0 hook readable <1s | | frame_0001 |
| Named-recipient share trigger | | |
| Recognizable fingerprint | | |
| Story But/Therefore beats | | |
| State change every 2-5s | | frame diffs |
| Centering / negative space / color | | |
| Comment contest / gate | | |
| Save-worthy checklist | | |
| Loop ending -> frame 0 | | last vs first frame |
| CTA clarity | | |

## Hook (0-3s) / Beats / Why it spreads / Steal for our film
- TBD by analyst agent reading frames/ + transcript.
""")
    print(f"done: {out} frames={n} duration={dur:.1f}s")

if __name__ == "__main__":
    main()
