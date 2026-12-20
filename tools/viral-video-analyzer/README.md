# Viral Video Analyzer

> **A zero-cost pipeline for reverse-engineering viral TikTok / Instagram Reels / YouTube Shorts.**
> Built for creators, marketers, and AI agents that need to extract patterns from video content at scale.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

## What it does

Give it any video URL — it gives you back:

- **The full speech transcript** (via OpenAI Whisper, runs locally on Apple Silicon Metal or CUDA)
- **Timestamped subtitles** (.srt) for scene-by-scene reference
- **Keyframes extracted at 1 fps** — every second becomes a JPEG you can analyze
- **Full metadata** — title, author, view count, hashtags, upload date
- **Pre-formatted summary template** — drop-in for a human or AI agent to fill in pattern analysis

You can then feed the frames + transcript to an LLM (Claude, GPT, Gemini) and ask:
*"What's the hook, the visual style, the story beats? What makes this go viral?"*

## Why this exists

Marketing platforms charge $30-200/month to do this. The whole stack is open source. This repo wires it together in one Python file.

## What you get back (folder structure)

```
<repo-parent>/analysis/<video_id>/
├── video.mp4           # original download
├── audio.wav           # extracted audio (16kHz mono)
├── transcript.txt      # plain text of speech
├── transcript.srt      # timestamped subtitles
├── frames/
│   ├── frame_0001.jpg  # 1 frame per second
│   ├── frame_0002.jpg
│   └── ...
├── video.info.json     # full metadata
└── summary.md          # template for pattern analysis
```

> **Note on output location:** This vendored copy writes results outside the checkout to
> `<repository-parent>/analysis/<repository-name>/<video_id>/`, so large media and frames
> do not become repository content.

## Installation

### Requirements

- **Python 3.10 or higher**
- **ffmpeg** (for video / audio processing)
- **Internet connection** (for downloads + first-time Whisper model download)

### Step 1 — Install ffmpeg

**macOS (Homebrew):**
```bash
brew install ffmpeg
```

**Ubuntu / Debian:**
```bash
sudo apt update && sudo apt install -y ffmpeg
```

**Windows:**
Download from https://ffmpeg.org/download.html and add to PATH.

### Step 2 — Clone and install Python dependencies

```bash
git clone https://github.com/udaysrinu/viral-video-analyzer.git
cd viral-video-analyzer

# Create isolated environment (recommended)
python3 -m venv venv
source venv/bin/activate          # macOS / Linux
# venv\Scripts\activate           # Windows

# Install Python packages
pip install -r requirements.txt
```

### Step 3 — Verify install

```bash
python analyze_viral_video.py --help
```

You should see the help text. If you do, you're ready.

## Usage

### Quick test

```bash
python analyze_viral_video.py "https://www.youtube.com/watch?v=E3UvlDqJppo"
```

### What you'll see

```
Working dir: /<absolute-path-to-repo-parent>/analysis/<video_id>/

Running: yt-dlp --write-info-json ...
Extracting keyframes at 1.0 fps...
  extracted 176 frames
Transcribing with Whisper (turbo)...
  transcript: .../analysis/<video_id>/transcript.txt
  SRT:        .../analysis/<video_id>/transcript.srt

============================================================
Analysis ready at: /<absolute-path-to-repo-parent>/analysis/<video_id>
============================================================
```

### Useful flags

| Flag | What it does | Default |
|---|---|---|
| `--fps 2` | Extract 2 frames per second instead of 1 | `1` |
| `--whisper-model turbo` | Whisper model: `tiny`, `base`, `small`, `medium`, `large`, `turbo` | `turbo` |
| `--skip-transcribe` | Skip transcription (faster, frames + metadata only) | off |

### Examples

**TikTok Reel:**
```bash
python analyze_viral_video.py "https://www.tiktok.com/@username/video/1234567890"
```

**Instagram Reel:**
```bash
python analyze_viral_video.py "https://www.instagram.com/reel/Cabc123def/"
```

**YouTube Short:**
```bash
python analyze_viral_video.py "https://www.youtube.com/shorts/abc123def"
```

**Higher frame density (2 fps) for fast-cut content:**
```bash
python analyze_viral_video.py "<URL>" --fps 2
```

**Skip transcription for silent / music-only videos:**
```bash
python analyze_viral_video.py "<URL>" --skip-transcribe
```

## How it works

```
URL
  │
  ▼
┌────────────────────────────────────────────────┐
│ yt-dlp                                         │  Downloads from 1000+ sites
│ (TikTok, IG, YouTube, X, Pinterest, etc.)      │  Pulls metadata as JSON
└────────────────┬───────────────────────────────┘
                 │
        ┌────────┴────────┐
        ▼                 ▼
┌──────────────┐  ┌──────────────────┐
│ ffmpeg       │  │ ffmpeg           │
│ extract      │  │ extract audio    │
│ keyframes    │  │ (16kHz WAV)      │
│ at 1 fps     │  │                  │
└──────┬───────┘  └────────┬─────────┘
       │                   │
       │                   ▼
       │          ┌──────────────────┐
       │          │ OpenAI Whisper   │  Speech-to-text with timestamps
       │          │ (Metal on Mac,   │  Outputs .txt + .srt
       │          │  CUDA on Linux)  │
       │          └────────┬─────────┘
       │                   │
       └──────────┬────────┘
                  ▼
       ┌────────────────────┐
       │ analysis/<id>/     │  Frames + transcript + metadata
       │   ready for        │  ready to feed to Claude / GPT / Gemini
       │   LLM analysis     │  for pattern extraction
       └────────────────────┘
```

## What to do with the output

The pipeline saves everything; you (or your AI agent) do the analysis. Suggested prompts to feed an LLM along with the frames + transcript:

```
Analyze this viral video using the frames in ./analysis/<id>/frames/ and the
transcript at ./analysis/<id>/transcript.txt. Extract:

1. THE HOOK — what happens in the first 3 seconds visually + verbally
2. VISUAL STYLE — camera, lighting, color, editing pace, on-screen text style
3. AUDIO PROFILE — voice tone, music, pacing
4. STORY STRUCTURE — beat-by-beat breakdown
5. CALL TO ACTION — explicit + implicit
6. WHY IT GOES VIRAL — your hypothesis
7. TRANSFERABLE PATTERNS — what could be replicated for our content
```

The pre-formatted `summary.md` already contains this structure as a fillable template.

## Performance

Tested on Apple M4 (48GB unified memory), May 2026:

| Step | Time for 3-min video |
|---|---|
| Download | 5-10 sec |
| Frame extraction (180 frames) | 2-3 sec |
| Whisper transcription (`turbo` model, 809M params) | 8-12 sec |
| **Total** | **~20-30 sec** |

On older hardware (Intel Mac, mid-range Windows) expect 2-3× longer.

## Troubleshooting

**`yt-dlp` returns "Sign in to confirm you're not a bot" on YouTube**

YouTube sometimes blocks unauthenticated downloads. Pass cookies from your browser:
```bash
yt-dlp --cookies-from-browser chrome <URL>
```

**`whisper` model download is slow / stalled**

The first run downloads the model (~1.5 GB for `turbo`). Use a faster model first:
```bash
python analyze_viral_video.py "<URL>" --whisper-model base
```

**Whisper runs on CPU instead of GPU on Apple Silicon**

That's expected with the standard `openai-whisper` package — it falls back to CPU on MPS. For Metal-accelerated Whisper, install [whisper.cpp](https://github.com/ggerganov/whisper.cpp) separately. The pipeline still works fine on CPU; just slower.

**TikTok / Instagram fails with "Unable to extract video formats"**

Update yt-dlp — it gets patched constantly:
```bash
pip install -U yt-dlp
```

## Privacy & Legal

- **All processing happens locally on your machine.** No data is sent to third-party servers (except the original video host).
- **Respect platform terms of service.** Some platforms restrict downloading; this tool gives you the capability — using it is your responsibility.
- **Respect copyright.** This tool is for analysis and learning, not redistribution.
- **Public videos only.** This won't bypass private/login-walled content without your own session cookies.

## Roadmap

- [ ] **Auto-LLM-summary** — optional flag to call Claude / GPT / local Llama and fill in `summary.md` automatically
- [ ] **Batch mode** — analyze a list of URLs in parallel
- [ ] **Pattern miner** — cluster patterns across N analyzed videos
- [ ] **Vision-LLM frame analysis** — Qwen2.5-VL-7B integration for visual pattern extraction
- [ ] **MCP server wrapper** — expose as a tool to Claude Code / Cursor / other MCP clients

## Contributing

PRs welcome. Open an issue first for bigger changes.

## License

MIT — see [LICENSE](LICENSE) for full text.

## Credits

Built on top of:
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — universal video downloader
- [OpenAI Whisper](https://github.com/openai/whisper) — speech-to-text
- [ffmpeg](https://ffmpeg.org/) — video / audio processing

---

If this saves you time, [give the repo a star](https://github.com/udaysrinu/viral-video-analyzer) — that's how others find it.


## Analyze a local video file

When a reference video is already on disk, use local-file mode. It passes the existing file directly to ffmpeg and does not invoke yt-dlp or contact the video host:

```bash
python3 tools/viral-video-analyzer/analyze_viral_video.py --local-file /path/to/video.mp4
```

The `--file` spelling is also accepted. Add `--skip-transcribe` only when a transcript is not needed. Otherwise install the requirements and ffmpeg, then use `--whisper-model tiny` for a smaller first-run model or keep the default `turbo` for higher accuracy. The first Whisper run downloads its model. Output is written outside the checkout under the sibling `analysis/<repository-name>/<video-id>/` directory so frames and audio do not get committed with the tool. Local-file mode records only metadata it can establish from the file; views, uploader and upload date remain unknown. The output contains source evidence and a fillable analysis template, not an automatically generated explanation of why a video went viral. If Whisper returns no words, the command prints an explicit no-speech status and records it in the metadata and summary; it does not treat empty transcript files as a transcript.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
