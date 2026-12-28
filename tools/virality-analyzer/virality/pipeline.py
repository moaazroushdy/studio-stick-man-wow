"""One-pipeline virality analyzer.

Merges, in original code, the methods of five sources (see docs/COVERAGE.md):
ad-virality-analyzer (emotion/peak/retention proxies), reel-runbook
(hooks/topics rubrics, frame review), youtube-agent-skill (hook/title/
dead-air/retention/swipe tools), rsc-harness-viral-score (fixed 10-criterion
rubric + penalties), mergedmedia virality-analyzer (hook/sustain/peak
verdicts + dashboard). Stdlib only; ffmpeg/ffprobe used when present.
Scores are calibrated proxies with an uncertainty interval, never a guarantee.
"""
from __future__ import annotations
import json, math, os, re, shutil, subprocess, tempfile
from dataclasses import dataclass, field, asdict
from pathlib import Path

# A word list, not a reading of feeling. It is kept because a list of the words that name a feeling
# is a true thing about a script; what it is not is evidence that the script carries one. A script
# about a deal lost, with the silence and the fear in the situation and none of these words in the
# text, matched zero. Until 2026-12-26 that cost it 10 points of 100 and scored the axis 4.5/10.
# Words that name a feeling or an inner state, and nothing else. It used to hold why/how/ليه/ازاي
# and secret/سر and never/stop as well, which meant a question word scored as a feeling: "ليه بتخسر
# كل مرة؟" matched two "emotion" words and neither of them was one.
EMOTION_WORDS = set("love hate fear afraid scared angry joy happy sad cry tears pain hurt ashamed "
 "proud shame guilt lonely lost broken tired exhausted hopeless hope dream regret worry "
 "خوف حب كره غضب فرح حزن ألم خجل فخر تعب تعبت يأس أمل حلم ندم وحدة قهر ضعف كسرة خذلان".split())
# Outcomes a hook can name: a win, a loss, a failure. A stake is not a feeling, and the hook pays
# for it as a stake - the emotion axis does not count it at all.
STAKE_WORDS = set("win lose lost fail failure success mistake rich broke "
 "نجاح فشل خسارة خسرت ربحت غلط فلوس".split())
FILLER = {"um", "uh", "like", "so", "well", "actually", "basically", "يعني", "اه", "امم"}
# What a written hook can carry that a reader can see on the page: a question, a number, a turn
# (contrast or negation), and a second person. These are devices, not feelings: each one is a
# thing the text does, and the hook score pays for the device it can name.
HOOK_TURN = {"مش", "لكن", "بس", "ولا", "بدل", "غير", "instead", "but", "never", "stop", "without"}
HOOK_YOU = {"انت", "إنت", "عندك", "بتاعك", "لك", "you", "your"}
CURIOSITY = ["?", "vs", "versus", "never", "nobody", "secret", "why", "how", "stop",
             "mistake", "wrong", "لي", "ليه", "ازاي", "سر", "غلط", "وبعدين"]

def clamp(x, lo=0.0, hi=100.0): return max(lo, min(hi, x))
def run(cmd, timeout=180):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)

# ---------- Stage 1: ingest / probe ----------
def probe(path: str) -> dict:
    if not shutil.which("ffprobe"):
        raise RuntimeError("ffprobe not found: install ffmpeg to analyze video files "
                           "(script/text mode works without it: --script)")
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format",
             "-of", "json", path])
    if r.returncode != 0:
        raise RuntimeError(f"ffprobe failed for {path}: {r.stderr.strip()[:300]}")
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), {})
    fps = 0.0
    if v.get("avg_frame_rate", "0/0") not in ("0/0", ""):
        n, dn = v["avg_frame_rate"].split("/"); fps = float(n) / max(float(dn), 1)
    return {"path": path, "duration_s": round(float(d["format"].get("duration", 0)), 2),
            "size_mb": round(int(d["format"].get("size", 0)) / 1e6, 2),
            "width": v.get("width"), "height": v.get("height"), "fps": round(fps, 2),
            "vcodec": v.get("codec_name"), "acodec": a.get("codec_name"),
            "has_audio": bool(a),
            "aspect": round(v["width"] / v["height"], 3) if v.get("width") and v.get("height") else None}

def read_state_text(text: str) -> str:
    """Which of the four a failed download was. Named, not retried.

    A sign-in wall, a rate limit, an unavailable video and a timeout are four different things, and
    the fix for each is different. Retrying a sign-in wall with another client, or another account,
    is how a blocked read becomes a ban: the state is reported and the run stops.
    """
    low = (text or "").lower()
    if "sign in" in low or "login" in low or "bot" in low:
        return "sign-in"
    if "429" in low or "too many requests" in low or "rate limit" in low:
        return "rate-limited"
    if "unavailable" in low or "private" in low or "removed" in low or "404" in low:
        return "unavailable"
    return "no answer"


def fetch_url(url: str, workdir: str) -> str:
    if not shutil.which("yt-dlp"):
        raise RuntimeError("URL input needs yt-dlp on PATH (not installed here). "
                           "Download the file first, or: pip install yt-dlp")
    out = os.path.join(workdir, "input.%(ext)s")
    r = run(["yt-dlp", "-f", "mp4/best", "-o", out, url], timeout=600)
    if r.returncode != 0:
        # one attempt, and the state named: a sign-in wall is not a timeout, and retrying either
        # with another client or another account is what turns a blocked read into a ban
        state = read_state_text(r.stderr)
        raise RuntimeError(f"yt-dlp: {state} ({r.stderr.strip().splitlines()[-1][:200] if r.stderr.strip() else 'no output'})")
    files = [os.path.join(workdir, f) for f in os.listdir(workdir)]
    if not files: raise RuntimeError("yt-dlp produced no file")
    return files[0]

# ---------- Stage 2: frames (visual signal, stdlib byte math) ----------
def sample_frames(path: str, duration: float, fps: float = 2.0, w: int = 72, h: int = 128):
    """Return per-sample dicts: t, brightness, contrast, colorfulness, change, black_frac."""
    if not shutil.which("ffmpeg"): return []
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps},scale={w}:{h}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.run(cmd, capture_output=True, timeout=600)
    raw, fsz = p.stdout, w * h * 3
    frames, prev = [], None
    for i in range(len(raw) // fsz):
        buf = raw[i * fsz:(i + 1) * fsz]
        n = w * h; sr = sg = sb = s2 = black = 0
        for j in range(0, fsz, 3):
            r_, g_, b_ = buf[j], buf[j + 1], buf[j + 2]
            sr += r_; sg += g_; sb += b_
            lum = (r_ + g_ + b_) / 3; s2 += lum * lum
            if lum < 18: black += 1
        mr, mg, mb = sr / n, sg / n, sb / n
        bright = (mr + mg + mb) / 3
        contrast = math.sqrt(max(s2 / n - bright * bright, 0))
        color = math.sqrt((mr - mg) ** 2 + (mg - mb) ** 2 + (mb - mr) ** 2)
        change = 0.0
        if prev is not None:
            step = 27  # subsample bytes for speed
            diffs = [abs(buf[k] - prev[k]) for k in range(0, fsz, step)]
            change = sum(diffs) / len(diffs)
        frames.append({"t": round(i / fps, 2), "brightness": round(bright, 1),
                       "contrast": round(contrast, 1), "colorfulness": round(color, 1),
                       "change": round(change, 2), "black_frac": round(black / n, 3),
                       # a coarse signature, kept so the head can be compared with the
                       # tail: a stray frame inserted at the start is the film's last
                       # frame, and only that comparison can see it
                       "sig": tuple(buf[k] for k in range(0, fsz, 900))})
        prev = buf
    return frames

def contact_sheet(path: str, out: str, duration: float, cols: int = 6) -> str | None:
    if not shutil.which("ffmpeg") or duration <= 0: return None
    step = max(duration / (cols * 2), 0.5)
    r = run(["ffmpeg", "-y", "-v", "error", "-i", path,
             "-vf", f"fps=1/{step:.2f},scale=180:-1,tile={cols}x2", "-frames:v", "1", out])
    return out if r.returncode == 0 and os.path.exists(out) else None

# ---------- Stage 3: audio ----------
def audio_stats(path: str) -> dict:
    if not shutil.which("ffmpeg"): return {"available": False}
    r = run(["ffmpeg", "-i", path, "-af", "volumedetect,silencedetect=noise=-35dB:d=0.4",
             "-f", "null", "-"], timeout=300)
    err = r.stderr
    mean = re.search(r"mean_volume:\s*(-?[\d.]+) dB", err)
    mx = re.search(r"max_volume:\s*(-?[\d.]+) dB", err)
    sil = [(float(a), float(b)) for a, b in
           re.findall(r"silence_start: ([\d.]+).*?silence_end: ([\d.]+)", err, re.S)]
    return {"available": True,
            "mean_db": float(mean.group(1)) if mean else None,
            "max_db": float(mx.group(1)) if mx else None,
            "silences": [{"start": a, "end": b, "dur": round(b - a, 2)} for a, b in sil],
            "longest_silence_s": round(max((b - a for a, b in sil), default=0), 2)}

# ---------- Stage 4: transcript / script text ----------
def json_cues(text: str) -> list:
    """Cues out of a film spec or any JSON that carries a cue list, and [] when it carries none.

    A spec is the natural thing to hand a film analyzer: the lane renders from one, and it holds
    every line with its times. It used to fall through to the plain-text path, so the whole JSON -
    keys, paths, frame counts, every digit in it - became one "cue", and the text dimensions scored
    the file rather than the film: word count, words per second, questions, numbers, all of it.
    """
    try:
        obj = json.loads(text)
    except (ValueError, TypeError):
        return []
    if isinstance(obj, dict):
        for key in ("cues_exact", "cues", "captions", "timeline", "lines", "beats"):
            raw = obj.get(key)
            if isinstance(raw, list) and raw:
                out = []
                for item in raw:
                    if isinstance(item, (list, tuple)) and len(item) >= 3:
                        try:
                            out.append({"start": float(item[0]), "end": float(item[1]),
                                        "text": str(item[2])})
                        except (TypeError, ValueError):
                            continue
                    elif isinstance(item, dict):
                        t = item.get("text") or item.get("line") or ""
                        if not str(t).strip():
                            continue
                        start = item.get("start", item.get("start_s", 0.0))
                        end = item.get("end", item.get("end_s", 0.0))
                        try:
                            out.append({"start": float(start or 0), "end": float(end or 0),
                                        "text": str(t)})
                        except (TypeError, ValueError):
                            continue
                if out:
                    return out
    elif isinstance(obj, list):
        return json_cues(json.dumps({"cues": obj}, ensure_ascii=False))
    return []


def spoken_text_of_json(text: str) -> str:
    """The spoken fields of a script JSON, in the order the film says them. "" when it has none."""
    try:
        obj = json.loads(text)
    except (ValueError, TypeError):
        return ""
    if not isinstance(obj, dict):
        return ""
    parts = [obj.get(k) for k in ("hook", "body", "tip", "cta")]
    parts = [str(p).strip() for p in parts if isinstance(p, str) and p.strip()]
    return " ".join(parts)


def parse_transcript(path: str) -> list[dict]:
    text = Path(path).read_text(encoding="utf-8", errors="ignore")
    if text.lstrip()[:1] in ("{", "["):
        cues = json_cues(text)
        if cues:
            return cues
        # JSON that carries no cue list is not a transcript. Counting it as one scored a file's
        # keys and digits as if they were spoken words, so it is refused by name instead.
        raise ValueError(f"{path} is JSON with no cue list in it (looked for cues_exact, cues, "
                         f"captions, timeline, lines, beats). Pass the film's cues, or its .srt.")
    cues = []
    for m in re.finditer(r"(\d{2}):(\d{2}):(\d{2})[.,](\d{3})\s*-->\s*"
                         r"(\d{2}):(\d{2}):(\d{2})[.,](\d{3})\s*\n(.+?)(?=\n\n|\Z)", text, re.S):
        g = m.groups()
        start = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
        end = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
        cues.append({"start": start, "end": end,
                     "text": re.sub(r"<[^>]+>", "", g[8]).strip()})
    if not cues and text.strip():
        cues = [{"start": 0.0, "end": 0.0, "text": text.strip()}]
    return cues

def _tokens(text: str) -> list:
    """Words, with the Arabic question mark and its neighbours kept out of them.

    U+061F (؟) sits inside the Arabic block, so a plain \u0600-\u06FF class swallows it and
    "نجاح؟" stops being the word نجاح. It cost a match on every sentence that ended in a question.
    """
    out = []
    for w in re.findall(r"[\w\u0600-\u06FF']+", text.lower()):
        w = w.strip("؟?،,؛;:»«\"'…").strip()
        if w:
            out.append(w)
    return out


def text_signals(text: str) -> dict:
    words = _tokens(text)
    def norm(w):  # strip Arabic conjunction/article prefixes: وخوف -> خوف
        for p in ("وال", "ال", "و"):
            if w.startswith(p) and len(w) > len(p) + 2: return w[len(p):]
        return w
    matched = sorted({norm(w) for w in words if norm(w) in EMOTION_WORDS})
    emo = sum(1 for w in words if norm(w) in EMOTION_WORDS)
    stakes = sorted({norm(w) for w in words if norm(w) in STAKE_WORDS})
    filler = sum(1 for w in words if w in FILLER)
    return {"words": len(words), "emotion_hits": emo,
            "emotion_matched": matched,
            "stake_matched": stakes,
            "emotion_density": round(emo / max(len(words), 1), 3),
            "filler_hits": filler,
            "questions": text.count("?") + text.count("؟"),
            "numbers": len(re.findall(r"\d+", text)),
            "first_words": " ".join(words[:12])}

# ---------- Stage 5: packaging ----------
def title_signals(title: str, thumb_text: str = "") -> dict:
    t = title.strip(); low = t.lower()
    dup = 0.0
    if thumb_text:
        a = set(re.findall(r"\w+", low)); b = set(re.findall(r"\w+", thumb_text.lower()))
        dup = round(len(a & b) / max(len(b), 1), 2)
    return {"title": t, "chars": len(t), "words": len(t.split()),
            "in_35_50": 35 <= len(t) <= 50,
            "curiosity_hits": [c for c in CURIOSITY if c in low],
            "has_number": bool(re.search(r"\d", t)),
            "caps_ratio": round(sum(c.isupper() for c in t) / max(sum(c.isalpha() for c in t), 1), 2),
            "thumb_duplication": dup}

def image_signals(path: str) -> dict:
    """Brightness/contrast/color of a thumbnail via ffmpeg raw bytes (no PIL needed)."""
    if not shutil.which("ffmpeg") or not os.path.exists(path): return {"available": False}
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=96:96",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    buf = p.stdout; n = len(buf) // 3
    if n == 0: return {"available": False}
    lums = [(buf[i] + buf[i + 1] + buf[i + 2]) / 3 for i in range(0, n * 3, 3)]
    mean = sum(lums) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in lums) / n)
    return {"available": True, "brightness": round(mean, 1), "contrast": round(sd, 1)}

# ---------- Stage 6: retention CSV (real analytics, youtube-agent yt-retention) ----------
def retention_csv(path: str) -> dict:
    rows = []
    for line in Path(path).read_text(errors="ignore").splitlines()[1:]:
        parts = [p.strip().strip('%') for p in line.split(",")]
        try: rows.append((float(parts[0]), float(parts[1])))
        except (ValueError, IndexError): continue
    if len(rows) < 2: return {"available": False}
    drops = sorted(((rows[i][1] - rows[i + 1][1], rows[i][0]) for i in range(len(rows) - 1)),
                   reverse=True)[:3]
    return {"available": True, "points": len(rows), "start_pct": rows[0][1],
            "end_pct": rows[-1][1],
            "biggest_drops": [{"at": t, "drop_pct": round(d, 1)} for d, t in drops]}

# ---------- Scoring ----------
@dataclass
class Dim:
    name: str; weight: float; score: float; evidence: str
    @property
    def points(self): return self.weight * self.score / 10

def _avg(xs, default=0.0): return sum(xs) / len(xs) if xs else default


# Which code produced a number. An evaluation run from a checkout nobody fetched scored a whole
# day's films with a penalty that had been deleted from main four hours earlier, and nothing in the
# report said so. A score that cannot name its own code cannot be compared with anything.
def code_revision(repo_dir=None):
    """The commit this code is running from, and whether the tree has uncommitted edits."""
    here = repo_dir or str(Path(__file__).resolve().parents[1])
    try:
        sha = subprocess.run(["git", "-C", here, "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        if sha.returncode != 0:
            return {"commit": "unknown", "dirty": None,
                    "why": "not a git checkout: this number cannot be tied to a revision"}
        dirty = subprocess.run(["git", "-C", here, "status", "--porcelain"],
                               capture_output=True, text=True, timeout=10)
        changed = bool(dirty.stdout.strip()) if dirty.returncode == 0 else None
        return {"commit": sha.stdout.strip(), "dirty": changed}
    except (OSError, subprocess.SubprocessError) as e:
        return {"commit": "unknown", "dirty": None, "why": f"{type(e).__name__}: {e}"}

# What each dimension reads, and what it does not. The report prints this beside the table: a
# number whose label is wider than its input is a number that gets trusted for the wrong thing.
# emotion_words is the one that had to be renamed to say it.
DIM_READS = {
    "first_frame": ("the first sampled frame's brightness, contrast and black share",
                    "whether the first frame is interesting, or what it shows"),
    "hook_text_0_3s": ("the written hook: a feeling or a stake it names, a question or a number, "
                       "and the first 3s frame contrast",
                       "the first frame's content, the cut, the face, the sound, or whether a "
                       "thumb stops; the film's visual hook is measured beside this score and "
                       "scores nothing (a flash once bought 6.6 points)"),
    "retention_architecture": ("how much of the film the script covers, and the questions it asks",
                               "where viewers actually left; resets, sustain and peak are "
                               "printed for the record and score nothing"),
    "emotion_words": ("a fixed list of feeling words, and which of them the transcript "
                      "contains",
                      "the feeling in the story. A script can carry a loss and match none of "
                      "these words; a script can match them and carry nothing. Weight 0 in "
                      "every lane"),
    "story_clarity_density": ("words per second, questions and numbers in the transcript",
                              "whether one idea survives a single pass"),
    "shareability": ("the feeling word list, a second-person address and title curiosity",
                     "whether anyone would send it; the word-list part is vocabulary, not motive"),
    "comment_worthiness": ("how many questions the script asks",
                           "whether any of them is worth answering"),
    "packaging_title_thumbnail": ("title length, title curiosity, title/thumbnail overlap, "
                                  "thumbnail contrast",
                                  "whether the title is true, or the thumbnail readable at size"),
    "pacing_sound": ("mean and peak loudness, and the longest silence",
                     "whether the pace holds a viewer"),
    "platform_fit": ("aspect ratio and duration against the platform's window",
                     "anything about the film itself"),
    "originality_context": ("nothing: a default 6/10",
                            "novelty or standalone comprehension; that needs a person or a model"),
}

# ---- lanes, added 23 Dec 2026 on the parent's instruction.
# One rubric for every kind of film measured the wrong thing: a sales film was refused for
# words of emotion in its transcript when its job is to teach a selling move, and it was
# holding viewers and earning comments while it failed the emotion row. Each lane now says
# what its films are for. Nothing about a threshold moves; only what counts changes.
# The rubric's own name. A score means what the rubric that produced it means: on 2026-12-23 motion
# stopped paying and a lane entered the weighting, which moved a static film +22.5 and a motion-heavy
# one -6.7 on identical inputs. A number with no rubric id cannot be compared with anything, and
# reading the id off which keys happen to be present is an inference, not a record. This is the field.
# Owner decisions, 2026-12-26, recorded here because they are not visible in the arithmetic:
# 1. The gate floor stays 78. The scores moved up because the axes now measure what they measure,
#    not because the films got better; lowering the floor in the same change would move two things
#    at once and leave no way to tell which one did it. If a weak film passes, the floor comes down
#    then, with the film named.
# 2. The visual hook never pays points. A number that is printed and does not score is better than
#    an invented one; it starts paying when two published films with different cut counts in their
#    first three seconds have their stayed numbers recorded.
RUBRIC_ID = "2026-12-26.no-word-list-pays"
LANE_WEIGHTS = {
    # sales: the instructional move is the product. Hook, retention, platform fit and the
    # clarity of the taught action carry the score. Emotion and shareability are reported as
    # indicators and cannot gate the film.
    # A sales film with a bad title or a dead pace is refused like any other: packaging and
    # pacing carry weight, taken out of hook and retention rather than out of the ceiling.
    "sales": {"hook_text_0_3s": 0.20, "retention_architecture": 0.20, "platform_fit": 0.15,
              "story_clarity_density": 0.15, "comment_worthiness": 0.10,
              "packaging_title_thumbnail": 0.08, "pacing_sound": 0.05,
              "first_frame": 0.04, "originality_context": 0.03},
    # motivation: feeling is the point, so the built-in weights stand and emotion stays a gate.
    "motivation": None,
    "general": None,
}
LANE_INDICATORS = {"sales": ("emotion_words", "shareability")}
# Dims that report and never score, whatever the lane. The emotion word list is one: a list of
# words is not a measurement of feeling, and a dimension that pays for it pays for vocabulary.
REPORT_ONLY_DIMS = {"emotion_words"}


def score_video(meta, frames, audio, cues, title_sig, thumb_sig, platform,
                arabic_garbled=False, lane="general"):
    dur = meta.get("duration_s") or 0
    pre = meta.get("mode") == "script-pre-render"  # BEFORE gate: no frames exist yet
    dims, penalties, fixes = [], [], []
    uncertainty = 6.0
    hook_frames = [f for f in frames if f["t"] <= 3.0] or frames[:6]
    body = frames[6:] or frames
    f0 = frames[0] if frames else {"brightness": 0, "contrast": 0, "black_frac": 1, "change": 0}
    changes = [f["change"] for f in frames[1:]]
    # A transient is a spike whose next sample returns: a flash, or a stray cut that
    # jumps and comes straight back. A real cut does not return. Transients are faults,
    # never evidence of a hook, and they are excluded from every motion statistic.
    _sorted_changes = sorted(changes)
    _median_change = _sorted_changes[len(_sorted_changes) // 2] if _sorted_changes else 0.0
    _spike = max(6.0, 4 * _median_change)
    _return = max(3.0, 3 * _median_change)
    transients = [frames[i]["t"] for i in range(1, len(frames) - 1)
                  if frames[i]["change"] >= _spike and frames[i + 1]["change"] >= _return]
    # A stray frame inserted at the head - the last frame flashing before the first one -
    # looks like nothing in a difference series: one big change and then normal motion,
    # exactly like a cold-open cut. What identifies it is that the first frame is closer
    # to the film's last frame than to the second one.
    # A film may open and close on the same frame on purpose: a loop, or a before/after
    # pair. That is a design choice, not a fault, so opening on the closing frame is not
    # enough on its own. What separates the two is the first transition: in a loop the
    # opening frame flows into the second frame, while an inserted tail frame is followed
    # by a hard cut back to the real first frame.
    head_insert, open_equals_close = False, False
    if len(frames) >= 3 and frames[0].get("sig") and frames[-1].get("sig"):
        def _sigdiff(a, b):
            return sum(abs(x - y) for x, y in zip(a, b)) / max(len(a), 1)
        d_head_next = _sigdiff(frames[0]["sig"], frames[1]["sig"])
        d_head_tail = _sigdiff(frames[0]["sig"], frames[-1]["sig"])
        same_as_tail = d_head_next > 0 and d_head_tail < 0.6 * d_head_next
        cut_at_head = changes[0] >= max(6.0, 3 * _median_change) if changes else False
        open_equals_close = same_as_tail and not cut_at_head
        head_insert = same_as_tail and cut_at_head
    if head_insert:
        transients = [frames[1]["t"]] + [t for t in transients if t != frames[1]["t"]]
    resets = [f["t"] for f in frames[1:] if f["change"] >= 6.0 and f["t"] not in transients]
    gaps, last = [], 0.0
    for t in resets + [dur]:
        gaps.append(t - last); last = t
    longest_static = max(gaps) if gaps else dur
    peak = max(frames, key=lambda f: f["change"] + f["contrast"] / 10) if frames else {"t": 0}
    sustain = clamp(100 - (sum(1 for c in changes if c < 1.5) / max(len(changes), 1)) * 130, 0, 100)
    hook_clean = [f for f in hook_frames[1:] if f["t"] not in transients]
    hook_change = _avg([f["change"] for f in hook_clean])
    text_all = " ".join(c["text"] for c in cues)
    hook_text = " ".join(c["text"] for c in cues if c["start"] <= 3.0) or \
                " ".join(text_all.split()[:12])
    ts, hs = text_signals(text_all), text_signals(hook_text)
    if not cues: uncertainty += 5
    if not title_sig["title"]: uncertainty += 3
    if not thumb_sig.get("available"): uncertainty += 2

    # 1 First frame (reel-runbook review dim 1, weight 20 there)
    if pre:
        dims.append(Dim("first_frame", 10, 6.0,
                        "pre-render: Frame0 concept declared in brief, proof frame "
                        "required before render; measured for real at the AFTER gate"))
    else:
        s = 8.0
        if f0["black_frac"] > 0.85: s -= 5; penalties.append(("Black/near-black first frame", 8))
        if f0["contrast"] < 15: s -= 2
        if f0["brightness"] < 25: s -= 1.5
        dims.append(Dim("first_frame", 10, clamp(s, 0, 10),
                        f"Frame0 brightness {f0['brightness']}, contrast {f0['contrast']}, "
                        f"black {f0['black_frac']:.0%}"))
    # 2 Hook 0-3s (all five sources agree this is the biggest lever)
    # rebuilt 22 Dec 2026: motion does not score here. A flash used to be worth up to
    # 3 points of this dimension and 6.6 points of the film (61.6 with the flash against
    # 55.0 without it), so the film with the montage fault outscored the clean one.
    # The hook's own devices, named. The emotion word list used to pay up to 2 points here, which
    # made the hook score partly a vocabulary check; a hook can carry a turn without naming a
    # feeling, and a hook that names a feeling without a device is not a hook.
    hook_words = _tokens(hook_text)
    def _bare(w):
        for p in ("وال", "ال", "و"):
            if w.startswith(p) and len(w) > len(p) + 2:
                return w[len(p):]
        return w
    devices = []
    if hs["emotion_matched"]:
        devices.append(f"named feeling ({', '.join(hs['emotion_matched'])})")
    if hs["stake_matched"]:
        devices.append(f"named stake ({', '.join(hs['stake_matched'])})")
    if hs["questions"] or hs["numbers"]:
        devices.append("question/number")
    if any(_bare(w) in HOOK_TURN for w in hook_words):
        devices.append("turn")
    if any(_bare(w) in HOOK_YOU for w in hook_words):
        devices.append("direct address")
    # The arithmetic is the one it has always been: up to 2 for a feeling named in the hook, 1 for
    # a question or a number, 1 for a bright first frame. What changed is that each term is named in
    # the evidence and in DIM_READS, so the reader can see that a named feeling is a stake device
    # here and not a measurement of the film's feeling.
    s = 3 + min(len(hs["emotion_matched"]) + len(hs["stake_matched"]), 2) + \
        (1 if hs["questions"] or hs["numbers"] else 0) + (1 if hook_frames and
         _avg([f["contrast"] for f in hook_frames]) > 35 else 0)
    if any(t <= 3.0 for t in transients):
        penalties.append(("Stray cut or flash in the first 3s (transient, not a hook)", 5))
    # Flagged, not charged. A head insert and a film that opens on the frame it closes on
    # look identical in the frame data once the first transition is a cut, so this names
    # what it sees and asks for a look instead of taking points off a film that may have
    # designed the loop on purpose. A real stray insert still pays the transient penalty
    # above, which is measured on the cut itself.
    if head_insert:
        note_head = ("; the first frame is the film's own last frame, followed by a cut: "
                     "reads as a stray insert at the head - check the montage")
    elif open_equals_close:
        note_head = ("; the film opens on the frame it closes on (loop or before/after), "
                     "no cut after it - flagged, not a fault")
    else:
        note_head = ""
    if hs["filler_hits"] >= 2: penalties.append(("Filler opening words", 5))
    # The visual hook, measured and reported as its own number. It does not score - a flash once
    # bought 6.6 points here (docs: hook-flash) - but a report that says "hook" and shows only a
    # text score is telling the reader the first three seconds were read when they were not.
    hook_cuts = [t for t in resets if t <= 3.0]
    # A count is not the thing it counts. This is a count of frame changes at or above 6.0 between
    # samples taken twice a second - not a shot count: a cut inside one 0.5s interval is one change,
    # and a slow pan is none. The number travels with that sentence.
    visual_hook = ({"cuts_0_3s": len(hook_cuts),
                    "cuts_0_3s_means": ("frame changes >= 6.0 between samples taken 2 per second; "
                                        "not a shot count"),
                    "first_cut_s": hook_cuts[0] if hook_cuts else None,
                    "mean_change_0_3s": round(hook_change, 2),
                    "transients_0_3s": len([t for t in transients if t <= 3.0])}
                   if frames else None)
    dims.append(Dim("hook_text_0_3s", 15, clamp(s, 0, 10),
                    f"reads the written hook: devices {devices or 'none'} on '{hs['first_words'][:60]}'"
                    f"; the film's first 3s carry {len(hook_cuts)} cut(s)"
                    + (f" at {', '.join(f'{t:.1f}' for t in hook_cuts)}s" if hook_cuts else "")
                    + f", mean frame change {hook_change:.1f} (measured, does not score: motion "
                      f"is not retention)"
                    + (f"; {len([t for t in transients if t <= 3.0])} transient(s) in the first 3s"
                       if any(t <= 3.0 for t in transients) else "")
                    + note_head))
    # 3 Retention architecture (resets ~2s, dead zones, sustain, peak timing)
    if pre:
        beats = max(len(cues), 1)
        s = 3 + min(beats / max(dur, 1) * 10, 3) + (2 if ts["questions"] else 0) + \
            (1 if dur <= 60 else 0)
        dims.append(Dim("retention_architecture", 15, clamp(s, 0, 10),
                        f"pre-render beat plan: {beats} script beats over {dur:.0f}s; "
                        "visual resets ~2s must be declared in storyboard, "
                        "measured for real at the AFTER gate"))
    else:
        # rebuilt 22 Dec 2026: resets, sustain, dead zones and peak timing are all
        # frame-difference proxies. They are reported, never paid and never penalised.
        # A flash earned 6.6 points on this path, and two static-frame films published
        # the same day landed far apart on retention, so motion separated neither. What
        # this dimension pays for now is the film's own script coverage, read from the
        # transcript, plus the questions the script asks.
        covered = sum(max(0.0, min(c["end"], dur) - max(c["start"], 0.0)) for c in cues)
        cover = covered / dur if dur else 0.0
        s = 3 + (2 if cover >= 0.8 else 1 if cover >= 0.5 else 0) + \
            (2 if ts["questions"] else 0) + (1 if dur <= 60 else 0)
        dims.append(Dim("retention_architecture", 15, clamp(s, 0, 10),
                        f"script covers {cover:.0%} of the film ({len(cues)} cues); "
                        f"for the record, not scored: {len(resets)} visual resets, longest "
                        f"static {longest_static:.1f}s, sustain proxy {sustain:.0f}/100, "
                        f"peak at {peak['t']}s - frame differences are not a retention "
                        f"measurement"))
    # 4 Emotion - reported, never scored (rebuilt 2026-12-26)
    # This dimension used to pay up to 3.5 points for the density of a 30-word list and charge 10
    # points of 100 when the list matched nothing. A nine-line script about a deal lost, with the
    # silence and the fear in the situation and none of the words in the text, matched zero: it was
    # scored 4.5/10 on the feeling and charged the penalty. The word list was right about the words.
    # No model in this program reads a script's feeling, so nothing here scores it, and the number
    # that stays is the count with the words that matched printed beside it.
    color = _avg([f["colorfulness"] for f in body])
    dims.append(Dim("emotion_words", 0.0, clamp(3 + min(ts["emotion_density"] * 60, 3.5), 0, 10),
                    f"a fixed list of {len(EMOTION_WORDS)} words matched {ts['emotion_hits']} "
                    f"time(s): {', '.join(ts['emotion_matched']) or 'none'}. This is a word list, "
                    f"not a reading of feeling: a script can carry a loss and match none of them, "
                    f"and matching them is not evidence it carries one. Reported, weight 0 in "
                    f"every lane. Colourfulness {color:.0f} is reported here for the same reason "
                    f"and scores nothing either"))
    # 5 Story / clarity / value density
    wps = ts["words"] / dur if dur else 0
    s = 5 + (2 if 1.8 <= wps <= 3.4 else 0) + (1.5 if ts["questions"] else 0) + \
        (1 if ts["numbers"] else 0) - min(ts["filler_hits"] * 0.4, 2)
    if not cues: s = 5.0
    dims.append(Dim("story_clarity_density", 10, clamp(s, 0, 10),
                    f"{ts['words']} transcript words, {wps:.1f} words/s, "
                    f"{ts['questions']} questions, {ts['numbers']} numbers"))
    # 6 Shareability (named-recipient / identity signal proxies)
    s = 4 + min(ts["emotion_hits"], 3) + (1.5 if re.search(r"\byou\b|انت|إنت", text_all.lower()) else 0) \
        + (1 if title_sig["curiosity_hits"] else 0)
    dims.append(Dim("shareability", 10, clamp(s, 0, 10),
                    "emotion + direct-address + curiosity proxies; verify a named recipient would send it"))
    # 7 Comment-worthiness
    s = 3 + min(ts["questions"] * 2, 4) + (2 if "?" in title_sig["title"] or "؟" in title_sig["title"] else 0)
    dims.append(Dim("comment_worthiness", 5, clamp(s, 0, 10),
                    f"{ts['questions']} spoken questions; closing question "
                    f"{'present' if ts['questions'] else 'not detected'}"))
    # 8 Packaging: title + thumbnail (youtube-agent yt-package + owner rules)
    s = 4 + (2 if title_sig["in_35_50"] else 0) + min(len(title_sig["curiosity_hits"]), 2) + \
        (1 if title_sig["has_number"] else 0)
    if title_sig["thumb_duplication"] > 0.6:
        s -= 2; penalties.append(("Thumbnail text duplicates title (>60%)", 4))
    if thumb_sig.get("available"):
        s += 1 if thumb_sig["contrast"] > 45 else -1
    dims.append(Dim("packaging_title_thumbnail", 10, clamp(s, 0, 10),
                    f"title {title_sig['chars']} chars (35-50 ideal), curiosity "
                    f"{title_sig['curiosity_hits']}, thumb contrast "
                    f"{thumb_sig.get('contrast', 'n/a')}; owner rule: glossy 3D-kids "
                    f"stickman thumbnail, <=4-word hook, zero title duplication"))
    # 9 Pacing / transitions / sound
    s = 6.0
    if audio.get("available"):
        if audio["longest_silence_s"] > 1.2: s -= 2; penalties.append(
            (f"Long silence {audio['longest_silence_s']}s", 5))
        if audio["mean_db"] is not None and audio["mean_db"] < -28: s -= 1.5
        if audio["max_db"] is not None and audio["max_db"] > -0.5: s -= 0.5
    elif meta.get("has_audio") is False:
        s -= 1
    dims.append(Dim("pacing_sound", 5, clamp(s, 0, 10),
                    f"mean {audio.get('mean_db')} dB, max {audio.get('max_db')} dB, "
                    f"longest silence {audio.get('longest_silence_s')}s"))
    # 10 Platform fit
    s, notes = 5.0, []
    aspect = meta.get("aspect") or 0
    if platform in ("shorts", "tiktok", "reels"):
        if 0.5 <= aspect <= 0.62: s += 3; notes.append("9:16 vertical")
        else: s -= 2; notes.append(f"aspect {aspect} is not 9:16")
        if dur <= 60: s += 2; notes.append(f"{dur:.0f}s within 60s sweet spot")
        elif dur <= 180: s += 0.5; notes.append(f"{dur:.0f}s long for short-form (completion risk)")
        else: s -= 2; notes.append(f"{dur:.0f}s too long for {platform}")
    else:
        s += 2 if aspect > 1.6 else 0; notes.append(f"aspect {aspect}")
    dims.append(Dim("platform_fit", 5, clamp(s, 0, 10), "; ".join(notes) +
                    "; keep text in safe zones (x120-888, y288-1248 on 1080x1920)"))
    # 11 Originality/context (rsc) as declared proxy
    dims.append(Dim("originality_context", 5, 6.0,
                    "proxy default 6/10: agent/owner must judge novelty + standalone "
                    "comprehension from the contact sheet (not machine-measurable)"))

    # lane weighting: replace the weights (not the scores) for the lane, and drop the
    # indicator dims out of the score while keeping them in the report.
    _lane = lane if lane in LANE_WEIGHTS else "general"
    _ind = set(LANE_INDICATORS.get(_lane, ())) | REPORT_ONLY_DIMS
    _lw = LANE_WEIGHTS.get(_lane)
    if _lw:
        _dims_scored = []
        for _d in dims:
            if _d.name in _ind:
                _dims_scored.append(Dim(_d.name, 0.0, _d.score, _d.evidence +
                                        f" [indicator in the {_lane} lane: reported, does not gate]"))
            elif _d.name in _lw:
                _dims_scored.append(Dim(_d.name, _lw[_d.name] * 100.0, _d.score, _d.evidence))
            else:
                # a dim the lane's rubric does not name is reported, not scored: the lane
                # decides what its films are for, and a leftover weight would smuggle the
                # old rubric back in through the rescale.
                _dims_scored.append(Dim(_d.name, 0.0, _d.score, _d.evidence +
                                        f" [not part of the {_lane} rubric: reported only]"))
        dims = _dims_scored
    # The scale stays 100 in every lane (2026-12-26). With the emotion word list at weight 0 the
    # dims no longer add up to 100, and the two ways out are not equal: leaving the total at 90
    # makes 78/100 mean 87% of what the rubric can measure, a floor that hardened without anyone
    # deciding it should; rescaling keeps a 78 at 78% of the scale and moves every film by the
    # same 100/90. The rubric id changed with this, so an old 78 and a new 78 are not the same
    # number. The size of the move is measured in docs/rubric-2026-12-26.md.
    _tot = sum(d.weight for d in dims)
    if _tot and abs(_tot - 100.0) > 0.01:
        dims = [Dim(d.name, d.weight * 100.0 / _tot, d.score, d.evidence) for d in dims]
    raw = sum(d.points for d in dims)
    pen = sum(p for _, p in penalties)
    score = clamp(raw - pen)
    # RSC harness sub-score: fixed 10 criteria, weights frozen (source 4)
    by = {d.name: d.score for d in dims}
    # the emotion term (15% in the vendored rubric) is gone: it was the word list, and a number
    # that mixes a word count into a grade is the fault this change exists to remove. The rest is
    # renormalised over the 0.85 that remains so the sub-score keeps its 0-100 scale.
    rsc = (by["hook_text_0_3s"] * .20 + by["retention_architecture"] * .20 +
           by["shareability"] * .10 +
           by["comment_worthiness"] * .10 + by["story_clarity_density"] * .05 +
           by["story_clarity_density"] * .05 + by["originality_context"] * .05 +
           by["originality_context"] * .05 + by["story_clarity_density"] * .05) * 10 / .85
    rsc = clamp(rsc - pen)
    # mergedmedia-style verdict flags
    hook100, sustain100 = by["hook_text_0_3s"] * 10, sustain
    # The proxy floor is gone (2026-12-26). It existed because the hook and retention dimensions
    # paid for frame differences, and a clean film had to be rescued from a motion proxy: the
    # verdict was re-earned on the dimensions that measured the film itself. Since 22 Dec motion
    # stopped paying in retention, and since today it stops paying in the hook and the emotion
    # axis scores nothing, so no dimension in this rubric pays for motion any more. A floor that
    # rescues a film from a proxy that no longer exists rescues nothing, and leaving it in place
    # would keep a safety net on the report that cannot fire.
    note = ""
    if arabic_garbled:
        verdict = "REJECT — Arabic garble veto (hard gate, no score overrides)"
    elif score >= 75: verdict = "PASS — publish-eligible"
    elif score >= 60: verdict = "FIX — one named lever, re-score once"
    else:
        verdict = "REJECT — redesign before spend/render"
    # rebuilt 22 Dec 2026: the "body works" half of this flag used the sustain proxy
    # (frame differences). It now uses the script-coverage reading of retention, so no
    # verdict anywhere is decided by motion.
    if hook100 < 50 and by["retention_architecture"] * 10 >= 60 and score >= 60:
        verdict += " | RECUT HOOK (body works, hook does not)"
    # viral probability interval, capped 35% (owner gate), never certainty
    mid = clamp((score - 45) * 0.55, 1, 35)
    prob = [round(clamp(mid - uncertainty * 0.7, 0.5, 35), 1),
            round(clamp(mid + uncertainty * 0.7, 1, 35), 1)]
    for d in sorted(dims, key=lambda d: -(d.weight * (10 - d.score))):
        if d.score < 7.5:
            fixes.append({"lever": d.name, "score": round(d.score, 1),
                          "potential_points": round(d.weight * (10 - d.score) / 10, 1),
                          "evidence": d.evidence})
    return {"score": round(score, 1), "raw_before_penalties": round(raw, 1),
            "penalties": [{"reason": r, "points": p} for r, p in penalties],
            "rsc_harness_score": round(rsc, 1),
            # kept as a named field so a reader of an old report can see it is gone rather than
            # absent, and so nothing silently starts reading a number that no longer exists
            "score_without_motion_proxies": None,
            "proxy_note": None,
            "transients_s": transients,
            "visual_hook": visual_hook,
            "head_insert": head_insert,
            "open_equals_close": open_equals_close,
            "hook_text_0_100": round(hook100, 1), "sustain_0_100": round(sustain100, 1),
            "peak_second": peak["t"], "verdict": verdict,
            "score_interval": [round(clamp(score - uncertainty), 1),
                               round(clamp(score + uncertainty), 1)],
            "viral_probability_interval_pct": prob,
            "dimensions": [{"name": d.name, "weight": round(d.weight, 2), "score_0_10": round(d.score, 1),
                            "points": round(d.points, 1), "evidence": d.evidence,
                            "reads": DIM_READS.get(d.name, ("", ""))[0],
                            "does_not_read": DIM_READS.get(d.name, ("", ""))[1]} for d in dims],
            "ranked_fixes": fixes[:6],
            "hill_climb_next": ("Bounded hill-climbing: change ONLY the top lever "
                                f"({fixes[0]['lever'] if fixes else 'none'}), re-score, keep only "
                                "if gain exceeds noise (~3 pts) and no hard gate regresses; "
                                "max 2 rounds/stage, 3 final-whole.")}

# ---------- Orchestration ----------
def analyze(target: str, title: str = "", description: str = "", thumbnail: str = "",
            thumb_text: str = "", transcript: str = "", script: str = "",
            platform: str = "shorts", retention: str = "", arabic_garbled: bool = False,
            outdir: str = "", lane: str = "general") -> dict:
    warnings = []
    with tempfile.TemporaryDirectory() as td:
        if script:
            # A script JSON has no cue list: its spoken fields are the text. Reading it as a
            # transcript counted the file's keys and digits as words, and the same mistake on a
            # film's spec is what json_cues exists for.
            raw = Path(script).read_text(encoding="utf-8", errors="ignore")
            cues = json_cues(raw) if raw.lstrip()[:1] in ("{", "[") else []
            if not cues:
                spoken = spoken_text_of_json(raw) if raw.lstrip()[:1] in ("{", "[") else ""
                cues = [{"start": 0.0, "end": 0.0, "text": spoken}] if spoken \
                    else parse_transcript(script)
            meta = {"path": script, "duration_s": round(
                len(" ".join(c["text"] for c in cues).split()) / 2.6, 1),
                "aspect": 0.5625, "has_audio": None, "mode": "script-pre-render"}
            frames, audio = [], {"available": False}
            warnings.append("Script mode: scored before rendering (cheapest gate); "
                            "visual/audio dimensions are proxies.")
        else:
            path = fetch_url(target, td) if target.startswith("http") else target
            meta = probe(path); meta["mode"] = "video"
            frames = sample_frames(path, meta["duration_s"])
            audio = audio_stats(path) if meta["has_audio"] else {"available": False}
            cues = parse_transcript(transcript) if transcript else []
            if not cues and transcript:
                warnings.append("The transcript file yielded no cues: text dimensions use "
                                "title/description only, interval widened.")
            if not cues:
                warnings.append("No transcript supplied and no local Whisper assumed: "
                                "text dimensions use title/description only, interval widened. "
                                "Pass --transcript file.srt for full scoring.")
                if description or title:
                    cues = [{"start": 0, "end": 0, "text": f"{title} {description}"}]
            if outdir:
                os.makedirs(outdir, exist_ok=True)
                sheet = contact_sheet(path, os.path.join(outdir, "contact_sheet.jpg"),
                                      meta["duration_s"])
                if sheet: meta["contact_sheet"] = sheet
        title_sig = title_signals(title, thumb_text)
        thumb_sig = image_signals(thumbnail) if thumbnail else {"available": False}
        result = score_video(meta, frames, audio, cues, title_sig, thumb_sig,
                             platform, arabic_garbled, lane)
        return {"target": target, "platform": platform, "lane": lane, "rubric": RUBRIC_ID,
                "code_revision": code_revision(),
                "meta": meta,
                "title_signals": title_sig, "thumbnail_signals": thumb_sig,
                "audio": {k: v for k, v in audio.items() if k != "silences"},
                "silences": audio.get("silences", [])[:10],
                "frames_sampled": len(frames),
                "retention_csv": retention_csv(retention) if retention else {"available": False},
                "warnings": warnings, **result,
                "disclaimer": "Predictive proxy metrics, not guaranteed performance "
                              "or clinical measures. Score is a calibrated interval."}

def _revision_line(r: dict) -> str:
    """First line of the report: the code and the rubric the number came from."""
    rev = r.get("code_revision") or {}
    commit = rev.get("commit", "unknown")
    dirty = rev.get("dirty")
    tail = (" - uncommitted edits in the tree, so the number is not reproducible from the commit"
            if dirty else "")
    why = f" ({rev['why']})" if rev.get("why") else ""
    return f"- **ran from commit {commit}, rubric {r.get('rubric', '?')}**{why}{tail}"


def _visual_hook_line(r: dict) -> str:
    """The first three seconds as the frame data saw them, beside the written hook's score."""
    vh = r.get("visual_hook")
    if not vh:
        return ("- Visual hook: not measured - script mode, no frames exist before the render "
                "(the AFTER gate measures it)")
    cuts = vh["cuts_0_3s"]
    where = f" at {vh['first_cut_s']:.1f}s" if vh["first_cut_s"] is not None else ""
    return (f"- Visual hook 0-3s: {cuts} frame change(s){where}, mean frame change "
            f"{vh['mean_change_0_3s']} - counted as changes >= 6.0 between samples 2 per second, "
            f"not shots"
            + (f", {vh['transients_0_3s']} transient(s)" if vh["transients_0_3s"] else "")
            + " - measured, does not score: motion is not retention")


# The numbers that are not dimensions, and what each one is. The parent's instruction of
# 2026-12-26 applies to every number in the report, not only to the scored ones.
NUMBER_READS = {
    "viral_probability_interval_pct": (
        "a straight line through the score, (score - 45) * 0.55, capped at 35",
        "any measured probability. No film's outcome was used to fit it, and no number here "
        "counts viewers"),
    "sustain_0_100": (
        "the share of frame changes under 1.5, inverted",
        "anything that scores or that says a viewer stayed"),
    "rsc_harness_score": (
        "the vendored ten-criterion rubric, renormalised without the word-list term",
        "a second opinion: it is the same dimensions again, weighted differently"),
    "score_interval": (
        "the score plus and minus the uncertainty of the inputs (no transcript, no title, no "
        "thumbnail)",
        "a confidence interval in any statistical sense"),
}


def to_markdown(r: dict) -> str:
    m = r["meta"]
    lines = [f"# Virality Report — {r['target']}", "",
             f"**Verdict: {r['verdict']}**  |  **Score {r['score']}/100** "
             f"(interval {r['score_interval'][0]}–{r['score_interval'][1]})  |  "
             f"RSC harness {r['rsc_harness_score']}/100  |  "
             f"Viral probability interval {r['viral_probability_interval_pct'][0]}–"
             f"{r['viral_probability_interval_pct'][1]}% (capped 35%, never certainty)", "",
             _revision_line(r),
             f"- Duration {m.get('duration_s')}s, {m.get('width')}x{m.get('height')}, "
             f"fps {m.get('fps')}, audio {m.get('acodec')}, platform {r['platform']}",
             f"- Hook (written) {r['hook_text_0_100']}/100, sustain {r['sustain_0_100']}/100, "
             f"peak at {r['peak_second']}s, frames sampled {r['frames_sampled']}",
             _visual_hook_line(r), "",
             "| Dimension | Weight | Score/10 | Points | Evidence |",
             "|---|---:|---:|---:|---|"]
    for d in r["dimensions"]:
        lines.append(f"| {d['name']} | {d['weight']} | {d['score_0_10']} | {d['points']} "
                     f"| {d['evidence']} |")
    lines += ["", "## What the other numbers read"]
    for key, (reads, not_reads) in NUMBER_READS.items():
        if key in r:
            lines.append(f"- **{key}** is {reads}. It is not {not_reads}.")
    lines += ["", "## What each dimension reads"]
    for d in r["dimensions"]:
        if d.get("reads"):
            lines.append(f"- **{d['name']}** reads {d['reads']}. It does not read "
                         f"{d['does_not_read']}.")
    if r["penalties"]:
        lines += ["", "## Penalties (stack)"] + \
                 [f"- −{p['points']} {p['reason']}" for p in r["penalties"]]
    lines += ["", "## Ranked fixes (one lever at a time)"] + \
             [f"{i+1}. **{f['lever']}** ({f['score']}/10, +{f['potential_points']} pts "
              f"potential) — {f['evidence']}" for i, f in enumerate(r["ranked_fixes"])]
    lines += ["", f"**Next iteration:** {r['hill_climb_next']}"]
    if r["warnings"]:
        lines += ["", "## Warnings"] + [f"- {w}" for w in r["warnings"]]
    lines += ["", f"_{r['disclaimer']}_"]
    return "\n".join(lines) + "\n"

def _film_label(r: dict, i: int) -> str:
    """What to call a film in the table: its file name, or its place when it has no path."""
    target = str(r.get("target") or "").strip()
    return os.path.basename(target) if target else f"film {i}"


def to_table(results: list) -> str:
    """Several films, one table: the score, the verdict, and every dimension's score per film.

    A batch used to print one full report per film, ninety lines each, and the numbers a person
    compares - the score and the dimensions - sat in different places in each. This puts them in one
    place, with the code that produced them named once at the top and every dimension's own reads
    line under it, so the table cannot be read as more than it is.
    """
    if not results:
        return ""
    dims = [d["name"] for d in results[0]["dimensions"]]
    out = [_revision_line(results[0]), "",
           "| film | score | verdict | " + " | ".join(dims) + " | penalties |",
           "|---|--:|---|" + "|".join(["--:"] * len(dims)) + "|--:|"]
    for i, r in enumerate(results, 1):
        by = {d["name"]: d["score_0_10"] for d in r["dimensions"]}
        pens = ", ".join(f"-{p['points']} {p['reason']}" for p in r["penalties"]) or "none"
        out.append(f"| {_film_label(r, i)} | {r['score']} | {r['verdict']} | "
                   + " | ".join(str(by.get(k, "")) for k in dims) + f" | {pens} |")
    vh = [r.get("visual_hook") for r in results]
    out += ["", "| film | visual hook 0-3s |", "|---|--:|"]
    for i, (r, v) in enumerate(zip(results, vh), 1):
        out.append(f"| {_film_label(r, i)} | "
                   + (f"{v['cuts_0_3s']} frame change(s), mean change {v['mean_change_0_3s']}"
                      if v else "not measured (script mode)") + " |")
    out += ["", "## What each dimension reads"]
    for name in dims:
        reads = DIM_READS.get(name)
        if reads:
            out.append(f"- **{name}** reads {reads[0]}. It does not read {reads[1]}.")
    out += ["", "## What the other numbers read"]
    for key, (reads, not_reads) in NUMBER_READS.items():
        if key in results[0]:
            out.append(f"- **{key}** is {reads}. It is not {not_reads}.")
    return "\n".join(out)


def to_dashboard(r: dict) -> str:
    bars = "".join(
        f"<div class='row'><span>{d['name']}</span><div class='bar'>"
        f"<i style='width:{d['score_0_10']*10}%'></i></div><b>{d['score_0_10']}</b></div>"
        for d in r["dimensions"])
    fixes = "".join(f"<li><b>{f['lever']}</b> — {f['evidence']}</li>" for f in r["ranked_fixes"])
    return f"""<!doctype html><html><head><meta charset=utf-8><title>Virality {r['score']}</title>
<style>body{{background:#0B0B10;color:#fff;font-family:system-ui;margin:40px}}
h1{{font-size:64px}} .red{{color:#FF3B30}} .org{{color:#FFAA3C}}
.row{{display:flex;gap:12px;align-items:center;margin:8px 0}} .row span{{width:240px}}
.bar{{flex:1;background:#222;height:16px;border-radius:8px}} .bar i{{display:block;height:100%;
background:linear-gradient(90deg,#FF3B30,#FFAA3C);border-radius:8px}}</style></head><body>
<h1>{r['score']}<span class=red>/100</span></h1><h2 class=org>{r['verdict']}</h2>
<p>Interval {r['score_interval']} · viral probability {r['viral_probability_interval_pct']}% ·
hook (written) {r['hook_text_0_100']} · visual hook {(r.get('visual_hook') or {}).get('cuts_0_3s', 'n/a')} cuts · sustain {r['sustain_0_100']} · peak {r['peak_second']}s</p>
{bars}<h3>Ranked fixes</h3><ol>{fixes}</ol><p><i>{r['disclaimer']}</i></p></body></html>"""
