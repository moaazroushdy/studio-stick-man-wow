#!/usr/bin/env python3
"""Snapshot what a channel's public page says about each film, and report what changed.

Why: the feed's <updated> moves when anything on a video is edited, but it does not say
what was edited. This keeps the previous state so a later run can tell a cover swap
(expected on this channel, recorded and left alone) from a title or description change
(reported) and from a re-upload (reported at once).

Usage:
  public-snapshot.py --channel UCyzLZqOcqgUybgZBhXvBaSg --label closa [--limit 12] [--quiet]

State lives in /workspace/review-layer/state/<label>.json. Exit codes:
  0 nothing changed, 1 something changed (details on stdout), 2 could not run.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

STATE_DIR = "/workspace/review-layer/state"
FEED = "https://www.youtube.com/feeds/videos.xml?channel_id={ch}&cb={cb}"
THUMB = "https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) snapshot/1.0"}


def get(url, tries=3, timeout=20):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"fetch failed: {url}: {last}")


def parse_feed(xml):
    """Return [{id, published, updated, title, desc_sha}] newest first."""
    out = []
    for raw in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        vid = re.search(r"<yt:videoId>([\w-]+)</yt:videoId>", raw)
        if not vid:
            continue
        pub = re.search(r"<published>([^<]+)</published>", raw)
        upd = re.search(r"<updated>([^<]+)</updated>", raw)
        title = re.search(r"<title>(.*?)</title>", raw, re.S)
        desc = re.search(r"<media:description>(.*?)</media:description>", raw, re.S)
        out.append({
            "id": vid.group(1),
            "published": pub.group(1) if pub else None,
            "updated": upd.group(1) if upd else None,
            "title": (title.group(1).strip() if title else None),
            "desc_sha": hashlib.sha256((desc.group(1) if desc else "").encode()).hexdigest()[:16],
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--limit", type=int, default=12)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--check-live", type=int, default=0, metavar="N",
                    help="also ask YouTube's oembed endpoint whether the N newest stored films are still up, "
                         "and report any that answer 404 (a takedown leaves no trace in the feed)")
    a = ap.parse_args()

    os.makedirs(STATE_DIR, exist_ok=True)
    path = os.path.join(STATE_DIR, a.label + ".json")
    old = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = json.load(f).get("videos", {})

    try:
        xml = get(FEED.format(ch=a.channel, cb=time.time_ns())).decode("utf-8", "replace")
    except RuntimeError as e:
        print(f"could not run: {e}")
        return 2
    entries = parse_feed(xml)
    if not entries:
        print("could not run: feed parsed to zero entries")
        return 2

    # The state is cumulative: a video that has scrolled out of the fetched window stays
    # known. Overwriting the file with just this window (the behaviour until 27 Dec 2026)
    # made a later, wider read report old films as NEW - uv0YSWHDQ_M and RNfu82sTp6k on
    # 23 Dec were already in the ledger and came back as "NEW in this window".
    new = dict(old)
    changes = []
    for e in entries[: a.limit]:
        vid = e["id"]
        prev = old.get(vid)
        try:
            thumb = get(THUMB.format(vid=vid), tries=2, timeout=20)
            e["thumb_sha"] = hashlib.sha256(thumb).hexdigest()[:16]
            e["thumb_bytes"] = len(thumb)
        except RuntimeError:
            e["thumb_sha"] = prev.get("thumb_sha") if prev else None
            e["thumb_bytes"] = prev.get("thumb_bytes") if prev else None
            changes.append(f"{vid}: thumbnail could not be read this run")
        new[vid] = e
        if prev is None:
            changes.append(f"{vid}: NEW in this window (published {e['published']})")
            continue
        if prev.get("published") != e["published"]:
            changes.append(f"{vid}: PUBLISHED TIME CHANGED {prev.get('published')} -> {e['published']} (possible re-upload)")
        if prev.get("title") != e["title"]:
            changes.append(f"{vid}: TITLE CHANGED {prev.get('title')!r} -> {e['title']!r}")
        if prev.get("desc_sha") != e["desc_sha"]:
            changes.append(f"{vid}: DESCRIPTION CHANGED")
        if prev.get("thumb_sha") and e["thumb_sha"] and prev["thumb_sha"] != e["thumb_sha"]:
            changes.append(f"{vid}: COVER CHANGED ({prev['thumb_sha']} -> {e['thumb_sha']}) - expected on this channel, record and stay quiet")
        if prev.get("updated") != e["updated"] and prev.get("thumb_sha") == e["thumb_sha"] \
                and prev.get("title") == e["title"] and prev.get("desc_sha") == e["desc_sha"]:
            changes.append(f"{vid}: <updated> moved to {e['updated']} but title, description and cover are unchanged")

    if a.check_live:
        for e in entries[: a.check_live]:
            vid = e["id"]
            try:
                req = urllib.request.Request(
                    f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json",
                    headers=UA)
                with urllib.request.urlopen(req, timeout=15) as r:
                    r.read(1)
            except urllib.error.HTTPError as he:
                if he.code == 404:
                    changes.append(f"{vid}: TAKEN DOWN - the page answers 404 (published {e['published']})")
                else:
                    changes.append(f"{vid}: liveness check answered HTTP {he.code}, not a verdict")
            except Exception as ex:  # noqa: BLE001
                changes.append(f"{vid}: liveness check could not run ({ex.__class__.__name__}), not a verdict")

    with open(path, "w", encoding="utf-8") as f:
        json.dump({"channel": a.channel, "label": a.label,
                   "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                   "videos": new}, f, ensure_ascii=False, indent=1)

    if changes and not a.quiet:
        for c in changes:
            print(c)
    if not changes:
        print(f"{a.label}: no change across {len(new)} films (state {path})")
    return 1 if changes else 0


if __name__ == "__main__":
    sys.exit(main())
