#!/usr/bin/env python3
"""pull.py - pull the highest-quality file behind a page, with its provenance.

The page shows you a resized copy. The CDN usually still has the upload, and a
browser usually still has the video frame. This script walks the attempts in
order, measures every file it gets, keeps the biggest real one, and writes a
sidecar that says where it came from and who owns it.

Subcommands
  grab   one page or image URL -> best file + sidecar (this is the daily one)
  batch  a file of URLs, one per line -> one grab each
  frame  a video URL -> a full-resolution still at a chosen second (yt-dlp+ffmpeg)
  probe  a list of image URLs -> what each one really is (width, height, bytes)

Standard library only for grab/batch/probe (Pillow for the measurement).
frame needs yt-dlp and ffmpeg on PATH; when they are missing it says so and
exits 3 rather than pretending it got a frame.

  python3 skills/reference-image-pull/pull.py grab "https://www.youtube.com/shorts/KQ0ULu-5JX0" \
      --out ref/pulls --creator "STICK TO IT"
  python3 skills/reference-image-pull/pull.py batch urls.txt --out ref/pulls
  python3 skills/reference-image-pull/pull.py frame "https://youtu.be/abc123" --at 2.5 --out ref/pulls

Exit codes: 0 got the best available file, 1 nothing passed the measurement,
3 a tool it needs is missing.
"""

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
MAX_BYTES = 60_000_000
# YouTube answers a missing maxresdefault with a 120x90 grey placeholder, 200 OK.
PLACEHOLDER_MAX = (121, 91)


# ---------------------------------------------------------------- http

def fetch(url, referer=None, timeout=30, max_bytes=MAX_BYTES):
    """Return (bytes, final_url, content_type). Raises on anything but 200."""
    headers = {
        "User-Agent": UA,
        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        ctype = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        data = r.read(max_bytes + 1)
        if len(data) > max_bytes:
            raise ValueError("file larger than %d bytes" % max_bytes)
        return data, r.geturl(), ctype


def fetch_html(url, timeout=30):
    try:
        data, final, ctype = fetch(url, timeout=timeout)
    except Exception as exc:  # noqa: BLE001 - the reason is the record
        return None, str(exc), url
    if "html" not in ctype and "json" not in ctype and "xml" not in ctype:
        return None, "not a page: %s" % ctype, url
    return data.decode("utf-8", "replace"), None, final


def measure(data):
    """(width, height, mime) measured from the bytes, never from the URL."""
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit("Pillow is required: pip install Pillow")
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception:  # noqa: BLE001 - a broken file is a failed candidate
        return None
    return im.width, im.height, (im.format or "").lower()


# ---------------------------------------------------------------- platform adapters

YT_ID = re.compile(r"(?:v=|/shorts/|/embed/|youtu\.be/|/live/)([A-Za-z0-9_-]{11})")


def yt_video_id(url):
    m = YT_ID.search(url)
    return m.group(1) if m else None


def candidates_youtube(url):
    """Ordered: the largest thumbnail YouTube keeps, then the fallbacks.

    maxresdefault and maxres2 are 1280x720 and do not exist for every upload.
    sddefault is 640x480, hqdefault 480x360, mq 320x180, default 120x90.
    hq720 is a 1280x720 jpg that some newer uploads carry instead.
    """
    vid = yt_video_id(url)
    if not vid:
        return []
    base = "https://i.ytimg.com/vi/%s/" % vid
    out = []
    for name in ("maxresdefault.jpg", "maxres2.jpg", "hq720.jpg",
                 "sddefault.jpg", "hqdefault.jpg", "mqdefault.jpg"):
        out.append({"url": base + name, "kind": "thumbnail",
                    "note": "YouTube keeps this size; the page shows hq/mq"})
    out.append({"url": "https://i.ytimg.com/vi/%s/maxresdefault.webp" % vid,
                "kind": "thumbnail", "note": "webp copy of maxres"})
    return out


def candidates_tiktok(url):
    """originCover is the upload-sized cover; cover is the cropped player one."""
    html, err, _ = fetch_html(url)
    if not html:
        return []
    out = []
    for key in ("originCover", "cover"):
        for m in re.finditer(r'"%s":"(https:[^"]+)"' % key, html):
            u = m.group(1).encode().decode("unicode_escape").replace("\\u002F", "/")
            out.append({"url": u, "kind": "cover",
                        "note": "tiktok %s (signed URL, expires)" % key})
    return out


def candidates_instagram(url):
    """The embed page is public and carries display_url at the largest copy."""
    out = []
    m = re.search(r"/(?:p|reel|tv)/([A-Za-z0-9_-]+)", url)
    if m:
        code = m.group(1)
        html, err, _ = fetch_html("https://www.instagram.com/p/%s/embed/captioned/" % code)
        if html:
            for mm in re.finditer(r'"display_url":"(https:[^"]+)"', html):
                u = mm.group(1).replace("\\u002F", "/").replace("\\/", "/")
                out.append({"url": u, "kind": "photo",
                            "note": "instagram embed display_url"})
            for mm in re.finditer(r'"src":"(https:[^"]+\.jpg[^"]*)"', html):
                u = mm.group(1).replace("\\u002F", "/").replace("\\/", "/")
                out.append({"url": u, "kind": "photo",
                            "note": "instagram embed src"})
    html, err, _ = fetch_html(url)
    if html:
        for mm in re.finditer(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', html):
            out.append({"url": mm.group(1).replace("&amp;", "&"), "kind": "photo",
                        "note": "og:image (often 640 or 1080)"})
        for mm in re.finditer(r'"display_url":"(https:[^"]+)"', html):
            u = mm.group(1).replace("\\u002F", "/").replace("\\/", "/")
            out.append({"url": u, "kind": "photo", "note": "page display_url"})
    return out


PIN_SIZES = re.compile(r"(https?://i\.pinimg\.com/)(?:originals|\d+x\d*|\d+x)/")


def pin_original(u):
    """Swap the width bucket for originals. The bucket is only the first segment."""
    m = PIN_SIZES.match(u)
    if not m:
        return None
    return m.group(1) + "originals/" + u[m.end():]


def candidates_pinterest(url):
    """The pin's own image first, then anything else on the page.

    A pin page carries related pins too. Scanning every pinimg URL and taking
    the biggest one hands you somebody else's image with this pin's provenance
    attached - the worst kind of quiet error. og:image is the pin you opened.
    """
    out = []
    html, err, _ = fetch_html(url)
    if html:
        own = []
        for m in re.finditer(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', html):
            own.append(m.group(1))
        for m in re.finditer(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image', html):
            own.append(m.group(1))
        urls = []
        for u in own:
            urls.append(u.replace("&amp;", "&"))
        others = set(re.findall(r"https?://i\.pinimg\.com/[^\"'\s\\)]+?\.(?:jpg|png|webp|gif)", html))
        others |= {x.replace("\\u002F", "/") for x in
                   re.findall(r"https?:\\u002F\\u002Fi\.pinimg\.com[^\"'\s]+?\.(?:jpg|png|webp|gif)", html)}
        urls += [u for u in others if u not in urls]
        for u in urls:
            o = pin_original(u)
            if o:
                out.append({"url": o, "kind": "photo", "note": "pinimg originals"})
            out.append({"url": u, "kind": "photo", "note": "pinimg as served"})
    if "pinimg.com" in url:
        o = pin_original(url)
        if o:
            for ext in (None, ".png", ".webp"):
                cand = o if ext is None else re.sub(r"\.[a-z]+$", ext, o)
                out.append({"url": cand, "kind": "photo",
                            "note": "originals, extension tried %s" % (ext or "as given")})
    return out


def candidates_twitter(url):
    """name=orig is the upload; small/medium/large are the sizes the timeline uses."""
    out = []
    html, err, _ = fetch_html(url)
    blob = html or ""
    ids = set(re.findall(r"pbs\.twimg\.com/media/([A-Za-z0-9_-]+)", blob))
    ids |= set(re.findall(r"pbs\.twimg\.com/media/([A-Za-z0-9_-]+)", url))
    for i in ids:
        for name in ("orig", "4096x4096", "large"):
            out.append({"url": "https://pbs.twimg.com/media/%s?name=%s" % (i, name),
                        "kind": "photo", "note": "twimg name=%s" % name})
    return out


def candidates_behance(url):
    """Behance blocks plain curl (403). The browser route in shot.mjs feeds this."""
    out = []
    html, err, _ = fetch_html(url)
    if not html:
        return []
    for m in re.finditer(r"https://mir-s3-cdn-cf\.behance\.net/project_modules/[^\"'\s]+?\.(?:jpg|png|gif)", html):
        u = m.group(1)
        out.append({"url": u, "kind": "photo", "note": "behance module as served"})
        for size in ("source", "fs", "max_1200", "1400_opt_1"):
            out.append({"url": re.sub(r"/project_modules/[^/]+/", "/project_modules/%s/" % size, u),
                        "kind": "photo", "note": "behance %s" % size})
    return out


def candidates_generic(url, html):
    """og:image, twitter:image, JSON-LD, srcset, plain <img>, CSS background."""
    out = []

    def add(u, kind, note):
        if not u:
            return
        u = u.replace("&amp;", "&").strip()
        if u.startswith("//"):
            u = "https:" + u
        if u.startswith("/"):
            u = urllib.parse.urljoin(url, u)
        if not u.startswith("http"):
            return
        if re.fullmatch(r"https?://[^/]+/\d+(?:\.\d+)?/?", u):
            return  # a bare srcset width that survived the split
        out.append({"url": u, "kind": kind, "note": note})

    for pat, note in (
        (r'<meta[^>]+property=["\']og:image(?::secure_url)?["\'][^>]+content=["\']([^"\']+)', "og:image"),
        (r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image', "og:image"),
        (r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)', "twitter:image"),
        (r'<link[^>]+rel=["\']image_src["\'][^>]+href=["\']([^"\']+)', "image_src"),
        (r'"image"\s*:\s*"(https:[^"]+\.(?:jpg|jpeg|png|webp))"', "JSON-LD image"),
        (r'"(?:contentUrl|thumbnailUrl)"\s*:\s*"(https:[^"]+)"', "JSON-LD media"),
    ):
        for m in re.finditer(pat, html, re.I):
            add(m.group(1), "page", note)

    # srcset: take every entry, largest descriptor first. This is where the
    # page itself names the big copy.
    for m in re.finditer(r'srcset=["\']([^"\']+)["\']', html, re.I):
        entries = []
        for part in m.group(1).split(","):
            bits = part.strip().split()
            if not bits:
                continue
            u = bits[0]
            w = 0
            if len(bits) > 1 and bits[1].endswith("w"):
                w = int(re.sub(r"\D", "", bits[1]) or 0)
            entries.append((w, u))
        for w, u in sorted(entries, reverse=True):
            add(u, "page", "srcset %s" % ("%dw" % w if w else "no width"))

    for m in re.finditer(r'background(?:-image)?\s*:\s*[^;{}]*url\(["\']?([^"\')]+)', html, re.I):
        add(m.group(1), "page", "css background")
    return out


def size_hints(url):
    """The same file at the largest size the CDN will give, without a page read."""
    out = []
    p = urllib.parse.urlparse(url)
    q = urllib.parse.parse_qs(p.query)
    host = p.netloc.lower()
    if "yt3.ggpht.com" in host or "yt3.googleusercontent.com" in host:
        base = re.sub(r"=s\d+.*$", "", url)
        for s in ("=s0", "=s1600", "=w1600"):
            out.append({"url": base + s, "kind": "avatar", "note": "google avatar %s" % s})
    if "twimg.com" in host:
        base = re.sub(r"[?&]name=[a-z0-9]+", "", url)
        for n in ("orig", "4096x4096"):
            out.append({"url": base + ("&" if "?" in base else "?") + "name=" + n,
                        "kind": "photo", "note": "twimg name=%s" % n})
    if "pinimg.com" in host:
        o = pin_original(url)
        if o:
            out.append({"url": o, "kind": "photo", "note": "pinimg originals"})
    if "res.cloudinary.com" in host and "upload/" in url:
        out.append({"url": re.sub(r"/upload/[^/]*/", "/upload/", url), "kind": "photo",
                    "note": "cloudinary: drop transform segment"})
        out.append({"url": url.replace("/upload/", "/upload/q_100/"), "kind": "photo",
                    "note": "cloudinary q_100"})
    if "images.unsplash.com" in host:
        base = url.split("?")[0]
        out.append({"url": base + "?w=4000&q=95&fm=jpg", "kind": "photo",
                    "note": "unsplash w=4000 q=95"})
    if "cdn.shopify.com" in host:
        out.append({"url": re.sub(r"_(\d+)x(\d*)(?=\.\w+$)", "", url), "kind": "photo",
                    "note": "shopify: strip _NxN"})
    if "media.licdn.com" in host:
        out.append({"url": re.sub(r"/(?:shrink|fit)[^/]*/", "/", url), "kind": "photo",
                    "note": "linkedin: strip shrink segment"})
    if "googleusercontent.com" in host and "=w" in url:
        out.append({"url": re.sub(r"=w\d+[^=]*$", "=w2400", url), "kind": "photo",
                    "note": "googleusercontent w2400"})
    return out


def build_candidates(url, html=None):
    host = urllib.parse.urlparse(url).netloc.lower()
    cands = []
    if "youtube.com" in host or "youtu.be" in host or "ytimg.com" in host:
        cands += candidates_youtube(url)
    if "tiktok.com" in host:
        cands += candidates_tiktok(url)
    if "instagram.com" in host or "cdninstagram.com" in host:
        cands += candidates_instagram(url)
    if "pinterest." in host or "pinimg.com" in host:
        cands += candidates_pinterest(url)
    if "twitter.com" in host or "x.com" in host or "twimg.com" in host:
        cands += candidates_twitter(url)
    if "behance.net" in host:
        cands += candidates_behance(url)
    if html:
        cands += candidates_generic(url, html)
    cands += size_hints(url)
    if re.search(r"\.(?:jpe?g|png|webp|gif|avif)(?:\?|$)", url, re.I):
        cands.append({"url": url, "kind": "direct", "note": "the URL as given"})
    # de-duplicate, keep the order
    seen, uniq = set(), []
    for c in cands:
        if c["url"] not in seen:
            seen.add(c["url"])
            uniq.append(c)
    return uniq


# ---------------------------------------------------------------- the pull

def page_name(html):
    """og:title first: a YouTube watch page's <title> is often just '- YouTube'."""
    import html as _html
    if not html:
        return ""
    for pat in (r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)',
                r'<meta[^>]+name=["\']twitter:title["\'][^>]+content=["\']([^"\']+)',
                r'<title[^>]*>(.*?)</title>'):
        m = re.search(pat, html, re.S | re.I)
        if m:
            t = _html.unescape(m.group(1))
            t = re.sub(r"\s+", " ", t).strip()
            t = re.sub(r"\s*-\s*YouTube$", "", t)
            if t:
                return t
    return ""


def slugify(text, limit=70):
    s = re.sub(r"[^A-Za-z0-9\u0600-\u06FF]+", "-", text or "").strip("-").lower()
    return (s[:limit] or "image")


def grab(url, out_dir, creator=None, name=None, page_title=None, rights="reference-only",
         verbose=True, screenshot_fallback=False, min_px=0):
    """Try every candidate, keep the largest real file, write file + sidecar."""
    html, page_err, final_url = fetch_html(url)
    cands = build_candidates(url, html)
    attempts = []
    best = None
    pending = list(cands)
    tried = set()
    while pending:
        c = pending.pop(0)
        if c["url"] in tried or not c["url"].startswith("http"):
            continue
        tried.add(c["url"])
        rec = {"url": c["url"], "note": c["note"], "kind": c["kind"]}
        try:
            data, got_url, ctype = fetch(c["url"], referer=url)
        except urllib.error.HTTPError as exc:
            rec["result"] = "http %s" % exc.code
            attempts.append(rec)
            # A Pinterest original keeps the upload's own type: a 403 on .jpg
            # usually means the file is .png. Ask before giving up on it.
            if "/originals/" in c["url"] and exc.code in (403, 404):
                for ext in (".png", ".webp", ".gif"):
                    alt = re.sub(r"\.[a-z]+$", ext, c["url"])
                    if alt not in tried:
                        pending.insert(0, {"url": alt, "kind": c["kind"],
                                           "note": "pinimg originals (%s)" % ext.lstrip(".")})
            continue
        except Exception as exc:  # noqa: BLE001
            rec["result"] = "error: %s" % exc
            attempts.append(rec)
            continue
        m = measure(data)
        if not m:
            rec["result"] = "not an image (%s)" % ctype
            attempts.append(rec)
            continue
        w, h, fmt = m
        rec.update({"result": "ok", "width": w, "height": h, "bytes": len(data),
                    "format": fmt, "final_url": got_url})
        attempts.append(rec)
        if w <= PLACEHOLDER_MAX[0] and h <= PLACEHOLDER_MAX[1]:
            rec["result"] = "placeholder size %dx%d - this size does not exist" % (w, h)
            continue
        if w * h < min_px:
            continue
        if best is None or w * h > best["width"] * best["height"]:
            best = {"data": data, "width": w, "height": h, "format": fmt,
                    "url": got_url, "note": c["note"], "kind": c["kind"]}
        # A real original: stop early only when nothing bigger can exist.
        if c["note"].endswith("originals") or c["note"] in ("the URL as given",):
            break
    if best is None:
        return {"ok": False, "page": url, "page_error": page_err, "attempts": attempts,
                "screenshot_fallback": screenshot_fallback}
    ext = {"jpeg": "jpg", "jpg": "jpg", "png": "png", "webp": "webp",
           "gif": "gif", "avif": "avif"}.get((best["format"] or "").lower(), "jpg")
    title = page_title or page_name(html)
    base = slugify(name or title or urllib.parse.urlparse(url).path or "image")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "%s.%s" % (base, ext))
    n = 2
    while os.path.exists(path):
        path = os.path.join(out_dir, "%s-%d.%s" % (base, n, ext))
        n += 1
    with open(path, "wb") as fh:
        fh.write(best["data"])
    sha = hashlib.sha256(best["data"]).hexdigest()
    naive = None
    for a in attempts:
        if a.get("result") == "ok" and a["url"] != best["url"]:
            naive = a if naive is None else max([naive, a], key=lambda r: r["width"] * r["height"])
    record = {
        "file": os.path.basename(path),
        "page": url,
        "page_final": final_url,
        "page_title": title,
        "creator": creator,
        "image_url": best["url"],
        "how": best["note"],
        "kind": best["kind"],
        "width": best["width"],
        "height": best["height"],
        "bytes": len(best["data"]),
        "format": best["format"],
        "sha256": sha,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "rights": {
            "status": rights,
            "owner": creator or "unknown - fill from the page before publishing",
            "note": ("Reference only. Do not ship this file in a published thumbnail, "
                     "film or post. Rebuild the idea in our own art. Attribution line "
                     "lives in SOURCES.md next to the pulls."),
        },
        "attempts": attempts,
    }
    sidecar = os.path.splitext(path)[0] + ".json"
    with open(sidecar, "w", encoding="utf-8") as fh:
        json.dump(record, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "SOURCES.md"), "a", encoding="utf-8") as fh:
        fh.write("- `%s` - %dx%d, %d KB - %s - %s - %s\n" % (
            os.path.basename(path), best["width"], best["height"],
            len(best["data"]) // 1024, creator or "unknown", url,
            time.strftime("%Y-%m-%d")))
    if verbose:
        print("%s  %dx%d  %.1f KB  <- %s" % (path, best["width"], best["height"],
                                             len(best["data"]) / 1024, best["note"]))
    record["path"] = path
    record["ok"] = True
    return record


def frame(url, at, out_dir, name=None, verbose=True, max_height=2160):
    """A still from the video itself, at the best resolution the source carries."""
    for tool in ("yt-dlp", "ffmpeg"):
        if not shutil.which(tool):
            print("missing %s - cannot take a frame" % tool, file=sys.stderr)
            return {"ok": False, "missing": tool}
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".work-%d.mp4" % os.getpid())
    fmt = "bv*[height<=%d]+ba/b[height<=%d]/b" % (max_height, max_height)
    cmd = ["yt-dlp", "-q", "--no-warnings", "-f", fmt, "--merge-output-format", "mp4",
           "-o", tmp, url]
    subprocess.run(cmd, check=False)
    if not os.path.exists(tmp):
        return {"ok": False, "why": "yt-dlp produced no video (see its output)"}
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=width,height", "-of", "csv=p=0", tmp],
                           capture_output=True, text=True)
    src = probe.stdout.strip()
    base = slugify(name or ("frame-" + (yt_video_id(url) or "clip")))
    path = os.path.join(out_dir, "%s-%s.png" % (base, str(at).replace(".", "p")))
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-i", tmp, "-frames:v", "1",
                    "-q:v", "1", "-y", path], check=False)
    os.remove(tmp)
    if not os.path.exists(path):
        return {"ok": False, "why": "ffmpeg produced no frame at %ss" % at}
    from PIL import Image
    with Image.open(path) as im:
        w, h = im.size
    if verbose:
        print("%s  %dx%d  (source stream %s)" % (path, w, h, src))
    return {"ok": True, "path": path, "width": w, "height": h, "source_stream": src,
            "at": at, "page": url}


def probe(urls, verbose=True):
    rows = []
    for u in urls:
        try:
            data, got, ctype = fetch(u)
            m = measure(data)
            rows.append({"url": u, "ok": bool(m), "width": m[0] if m else None,
                         "height": m[1] if m else None, "bytes": len(data),
                         "format": m[2] if m else None})
        except Exception as exc:  # noqa: BLE001
            rows.append({"url": u, "ok": False, "why": str(exc)})
        if verbose:
            r = rows[-1]
            print("%-9s %sx%s %8s B  %s" % ("ok" if r["ok"] else "FAIL",
                                            r.get("width"), r.get("height"),
                                            r.get("bytes"), u))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("grab", help="best file behind a page + sidecar")
    g.add_argument("url")
    g.add_argument("--out", default="ref/pulls")
    g.add_argument("--creator", default=None, help="whose work it is, for SOURCES.md")
    g.add_argument("--name", default=None, help="file stem; default from page title")
    g.add_argument("--title", default=None, help="page title, when the page has none")
    g.add_argument("--min-px", type=int, default=0, help="reject files under this pixel count")
    g.add_argument("--json", action="store_true")

    b = sub.add_parser("batch", help="a file of URLs, one per line")
    b.add_argument("file")
    b.add_argument("--out", default="ref/pulls")
    b.add_argument("--json", action="store_true")

    f = sub.add_parser("frame", help="a full-resolution still from a video")
    f.add_argument("url")
    f.add_argument("--at", type=float, default=1.0, help="seconds into the video")
    f.add_argument("--out", default="ref/pulls")
    f.add_argument("--name", default=None)
    f.add_argument("--max-height", type=int, default=2160)
    f.add_argument("--json", action="store_true")

    p = sub.add_parser("probe", help="measure image URLs")
    p.add_argument("urls", nargs="+")
    p.add_argument("--json", action="store_true")

    a = ap.parse_args(argv)
    if a.cmd == "grab":
        r = grab(a.url, a.out, creator=a.creator, name=a.name, page_title=a.title,
                 min_px=a.min_px, verbose=not a.json)
        if a.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0 if r["ok"] else 1
    if a.cmd == "batch":
        urls = [ln.strip() for ln in open(a.file, encoding="utf-8")
                if ln.strip() and not ln.startswith("#")]
        out = [grab(u, a.out, verbose=not a.json) for u in urls]
        if a.json:
            print(json.dumps(out, ensure_ascii=False, indent=2))
        ok = sum(1 for r in out if r.get("ok"))
        print("%d/%d pulled" % (ok, len(out)), file=sys.stderr)
        return 0 if ok == len(out) else 1
    if a.cmd == "frame":
        r = frame(a.url, a.at, a.out, name=a.name, max_height=a.max_height,
                  verbose=not a.json)
        if a.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0 if r["ok"] else (3 if r.get("missing") else 1)
    if a.cmd == "probe":
        rows = probe(a.urls, verbose=not a.json)
        if a.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0 if all(r["ok"] for r in rows) else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
