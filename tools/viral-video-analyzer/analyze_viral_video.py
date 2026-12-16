#!/usr/bin/env python3
"""Viral video analysis pipeline for reference research.

URL mode downloads through yt-dlp. Local-file mode passes an existing video
straight to ffmpeg and never invokes yt-dlp or contacts the video host. Both
modes extract keyframes, optionally transcribe speech with local Whisper, and
write metadata plus a fillable pattern-analysis template outside the checkout.

Usage:
  python analyze_viral_video.py <URL> [--fps 1] [--whisper-model turbo]
  python analyze_viral_video.py --local-file /path/to/video.mp4 [--fps 1]
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ANALYZER_ROOT = Path(__file__).resolve().parent
REPO_ROOT = ANALYZER_ROOT.parents[1]
ANALYSIS_ROOT = REPO_ROOT.parent / "analysis" / REPO_ROOT.name



def safe_id(s: str) -> str:
    """Make a filesystem-safe ID from a video title or URL."""
    s = re.sub(r"[^\w\-]", "_", s)
    return s[:60]


def download_video(url: str, work_dir: Path) -> dict:
    """Use yt-dlp to download video + metadata. Returns dict of info."""
    work_dir.mkdir(parents=True, exist_ok=True)

    info_path = work_dir / "info.json"
    video_path = work_dir / "video.mp4"

    cmd = [
        "yt-dlp",
        "--write-info-json",
        "--no-playlist",
        "--format", "bv*+ba/b",
        "--merge-output-format", "mp4",
        "-o", str(work_dir / "video.%(ext)s"),
        url,
    ]
    print(f"Running: {' '.join(cmd[:3])} ... {url}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"yt-dlp error: {result.stderr[-500:]}")
        sys.exit(1)

    # Find the .info.json file yt-dlp wrote
    info_files = list(work_dir.glob("*.info.json"))
    if info_files:
        with open(info_files[0]) as f:
            info = json.load(f)
        return info
    return {}


def extract_keyframes(video_path: Path, frames_dir: Path, fps: float = 1.0):
    """Extract one frame per second using ffmpeg and fail if none are produced."""
    frames_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-i", str(video_path),
        "-vf", f"fps={fps}", "-q:v", "3",
        str(frames_dir / "frame_%04d.jpg"),
    ]
    print(f"Extracting keyframes at {fps} fps...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg frame extraction failed: {result.stderr[-500:]}")
    count = len(list(frames_dir.glob("*.jpg")))
    if count == 0:
        raise RuntimeError("ffmpeg completed but produced no keyframes")
    print(f"  extracted {count} frames")
    return count


def extract_audio(video_path: Path, audio_path: Path):
    """Extract 16 kHz mono WAV audio for Whisper."""
    cmd = [
        "ffmpeg", "-y", "-i", str(video_path), "-vn",
        "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1",
        str(audio_path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0 or not audio_path.is_file():
        raise RuntimeError(f"ffmpeg audio extraction failed: {result.stderr[-500:]}")


def transcribe_with_whisper(audio_path: Path, work_dir: Path, model: str = "turbo") -> str:
    """Transcribe locally; return an explicit status when speech is absent."""
    print(f"Transcribing with Whisper ({model})...")
    try:
        import whisper
    except ImportError as exc:
        raise RuntimeError("Whisper is not installed. Run: pip install -r requirements.txt") from exc

    transcription_model = whisper.load_model(model)
    result = transcription_model.transcribe(str(audio_path), fp16=False)
    transcript_txt = work_dir / "transcript.txt"
    transcript_srt = work_dir / "transcript.srt"
    text = (result.get("text") or "").strip()
    segments = result.get("segments", [])

    if not text and not any((segment.get("text") or "").strip() for segment in segments):
        transcript_txt.write_text("", encoding="utf-8")
        transcript_srt.write_text("", encoding="utf-8")
        print("  Whisper returned no speech; transcript and SRT are empty, not a successful transcript.")
        return "no_speech_detected"

    transcript_txt.write_text(text, encoding="utf-8")
    srt_lines = []
    for i, segment in enumerate(segments, 1):
        segment_text = (segment.get("text") or "").strip()
        if not segment_text:
            continue
        srt_lines.extend([
            str(i),
            f"{format_srt_time(segment['start'])} --> {format_srt_time(segment['end'])}",
            segment_text,
            "",
        ])
    transcript_srt.write_text("\n".join(srt_lines), encoding="utf-8")
    print(f"  transcript: {transcript_txt}")
    print(f"  SRT:        {transcript_srt}")
    return "transcribed"


def format_srt_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds - int(seconds)) * 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def write_summary_template(work_dir: Path, info: dict):
    """Write the template and report transcript state explicitly."""
    summary = work_dir / "summary.md"
    source = info.get("webpage_url") or info.get("source_file", "unknown")
    status = info.get("transcript_status", "not_run")
    model = info.get("whisper_model") or "not used"
    if status == "transcribed":
        transcript_note = f"Transcript and SRT generated by Whisper ({model})."
    elif status == "no_speech_detected":
        transcript_note = f"Whisper ({model}) detected no speech; transcript and SRT files are empty. Do not infer spoken dialogue."
    elif status == "skipped":
        transcript_note = "Transcription skipped by request; no transcript was generated."
    else:
        transcript_note = "Transcription was not run."
    summary.write_text(f"""# Viral Video Analysis: {info.get('title', 'Unknown')}

**Source:** {source}
**Author:** {info.get('uploader', 'unknown')} ({info.get('uploader_url', '')})
**Duration:** {info.get('duration', '?')} seconds
**Views:** {info.get('view_count', '?')}
**Likes:** {info.get('like_count', '?')}
**Upload Date:** {info.get('upload_date', '?')}

## Description
{info.get('description', 'no description')[:500]}

## Hashtags
{', '.join(info.get('tags', []) or [])}

---

## Pattern Analysis (fill after reviewing the evidence)

### The Hook (first 3 seconds)
TBD — inspect frames 1-3 and the matching transcript segment, if any

### Visual Style
- Camera: TBD
- Lighting: TBD
- Color palette: TBD
- Editing pace: TBD

### Audio / Voice / Music
- Transcript status: {transcript_note}
- Music style: TBD
- Voiceover style: TBD

### Caption / On-screen text
- TBD

### Story Structure
- Beat 1: TBD
- Beat 2: TBD
- Beat 3: TBD
- Beat 4 (CTA): TBD

### Why It Went Viral (hypothesis)
- TBD

### Transferable Patterns
- TBD
""", encoding="utf-8")


def local_video_info(video_path: Path) -> dict:
    """Return honest local-file metadata; no yt-dlp or network call is made."""
    info = {
        "title": video_path.stem or "local-video",
        "webpage_url": video_path.as_uri(),
        "source_file": str(video_path),
    }
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(video_path)],
            capture_output=True, text=True,
        )
        if result.returncode == 0 and result.stdout.strip():
            info["duration"] = round(float(result.stdout.strip()), 3)
    except (FileNotFoundError, ValueError):
        pass
    return info


def local_video_info(video_path: Path) -> dict:
    """Return honest local-file metadata; no yt-dlp or network call is made."""
    info = {
        "title": video_path.stem or "local-video",
        "webpage_url": video_path.as_uri(),
        "source_file": str(video_path),
    }
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(video_path)],
            capture_output=True, text=True,
        )
        if result.returncode == 0 and result.stdout.strip():
            info["duration"] = round(float(result.stdout.strip()), 3)
    except (FileNotFoundError, ValueError):
        pass
    return info


def local_video_info(video_path: Path) -> dict:
    """Return honest local-file metadata; no yt-dlp or network call is made."""
    info = {
        "title": video_path.stem or "local-video",
        "webpage_url": video_path.as_uri(),
        "source_file": str(video_path),
    }
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(video_path)],
            capture_output=True, text=True,
        )
        if result.returncode == 0 and result.stdout.strip():
            info["duration"] = round(float(result.stdout.strip()), 3)
    except (FileNotFoundError, ValueError):
        pass
    return info


def main():
    parser = argparse.ArgumentParser(description="Download or locally analyze a viral video")
    parser.add_argument("url", nargs="?", help="Video URL (TikTok / YouTube / Instagram / etc.)")
    parser.add_argument("--local-file", "--file", dest="local_file", type=Path,
                        help="Analyze an existing video file without invoking yt-dlp")
    parser.add_argument("--fps", type=float, default=1.0,
                        help="Keyframes per second (default 1)")
    parser.add_argument("--whisper-model", default="turbo",
                        choices=["tiny", "base", "small", "medium", "large", "turbo"],
                        help="Whisper model (turbo is fast + accurate)")
    parser.add_argument("--skip-transcribe", action="store_true",
                        help="Skip audio transcription")
    args = parser.parse_args()

    if bool(args.url) == bool(args.local_file):
        parser.error("provide exactly one video URL or --local-file PATH")

    if args.local_file:
        video_path = args.local_file.expanduser().resolve()
        if not video_path.is_file():
            parser.error(f"local video file does not exist: {video_path}")
        info = local_video_info(video_path)
        video_id = safe_id(video_path.stem) or "video"
    else:
        info = None
        video_path = None
        video_id = safe_id(args.url.split("/")[-1].split("?")[0]) or "video"

    work_dir = ANALYSIS_ROOT / video_id
    work_dir.mkdir(parents=True, exist_ok=True)
    print(f"Working dir: {work_dir}")
    print()

    try:
        if args.url:
            info = download_video(args.url, work_dir)
            video_files = sorted(work_dir.glob("video.*"))
            video_files = [p for p in video_files if p.suffix.lower() in (".mp4", ".mkv", ".webm", ".mov", ".m4v")]
            if not video_files:
                raise RuntimeError("No video file found after yt-dlp run")
            video_path = video_files[0]

        extract_keyframes(video_path, work_dir / "frames", fps=args.fps)

        if args.skip_transcribe:
            info["transcript_status"] = "skipped"
            info["whisper_model"] = None
        else:
            audio_path = work_dir / "audio.wav"
            extract_audio(video_path, audio_path)
            info["whisper_model"] = args.whisper_model
            info["transcript_status"] = transcribe_with_whisper(
                audio_path, work_dir, model=args.whisper_model
            )

        metadata_path = work_dir / "video.info.json"
        metadata_path.write_text(json.dumps(info or {}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        write_summary_template(work_dir, info or {})
    except RuntimeError as exc:
        print(f"Analysis failed: {exc}", file=sys.stderr)
        sys.exit(1)

    print()
    print("=" * 60)
    print(f"Analysis-ready package: {work_dir}")
    print("Evidence files: video.info.json, frames/, summary.md")
    if info.get("transcript_status") == "transcribed":
        print("Transcript files: transcript.txt, transcript.srt")
    elif info.get("transcript_status") == "no_speech_detected":
        print(f"Whisper status: no speech detected with {info.get('whisper_model')}; transcript/SRT are empty.")
    else:
        print("Whisper status: skipped; no transcript generated.")
    print("This tool prepares evidence and a template; it does not generate the pattern analysis itself.")
    print("=" * 60)


if __name__ == "__main__":
    main()
