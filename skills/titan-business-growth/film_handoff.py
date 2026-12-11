#!/usr/bin/env python3
"""film_handoff.py - the one interface between this skill and a film pipeline.

This file is the only place in skills/titan-business-growth that knows a film pipeline
exists. Nothing else in the skill imports from build/ or calls a studio script. That is
what lets the skill be lifted into its own repository whole: delete this file's planner
argument and the skill still produces a complete marketing plan plus a portable film brief.

THE INTERFACE
-------------
Input: a list of video dicts, each with these keys (the brief's own shape):

    film            str   output name, e.g. "shorts-service-1"
    platform        str   where it is published
    angle           str   mechanism | objection | case | comparison
    idea            str   the one thing the film argues, one line
    hook            str   what the first 3 seconds say
    source_video    str   an 11-character id of a MEASURED video
    source_views    str   that video's view count, as measured
    source_structure str  the idea structure being reused
    what_is_ours    str   one line naming what this film has that the source does not
    cite            list  rule ids from the measured library, e.g. story-and-hook/L1

Output, per video, one of two things:

  1. a film plan written by a planner that accepts this command line:
         <planner> --film NAME --idea TEXT --hook TEXT --cite id,id --source-video ID
                   --source-views VIEWS --source-structure TEXT --what-is-ours TEXT --out DIR
     and exits non-zero with a reason when it refuses. The studio's build/plan.py is exactly
     that contract, and it stays the only writer of build/plans/<film>.plan.json, so the
     studio's gate keeps reading plans it already understands.

  2. with no planner available, a portable brief at <out>/<film>.filmbrief.json carrying the
     same fields plus "planned_by": "none". A pipeline can consume that file directly, and
     nothing in it claims to be a gated plan.

Nothing here invents a source. A video whose source_video is not in the measured library is
refused before this function is called (see generate.py's validation), and the planner
refuses it again on its own.
"""
import json
import subprocess
import sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[2]
DEFAULT_PLANNER = STUDIO / "build" / "plan.py"

PLANNER_ARGS = ("film", "idea", "hook", "cite", "source_video", "source_views",
                "source_structure", "what_is_ours")


def resolve_planner(explicit=None, disabled=False):
    """Return the planner path, or None when the skill is running without a pipeline."""
    if disabled:
        return None
    if explicit:
        p = Path(explicit)
        if not p.is_file():
            sys.exit(f"film_handoff: no planner at {p}")
        return p
    return DEFAULT_PLANNER if DEFAULT_PLANNER.is_file() else None


def plan_one(video, out_dir, planner):
    """Turn one video dict into a plan file (or a portable brief). Returns the record."""
    film = video["film"]
    if planner is None:
        portable = dict(video, planned_by="none",
                        note="portable film brief: no pipeline was available to gate it")
        path = Path(out_dir) / f"{film}.filmbrief.json"
        path.write_text(json.dumps(portable, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
        return {"film": film, "plan_file": None, "brief_file": str(path),
                "planned_by": "none", **{k: video.get(k) for k in PLANNER_ARGS}}

    cmd = [sys.executable, str(planner)]
    for key in PLANNER_ARGS:
        value = video.get(key)
        if key == "cite":
            value = ",".join(value or [])
        cmd += [f"--{key.replace('_', '-')}", value or ""]
    cmd += ["--out", str(out_dir)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit(f"film_handoff: the planner refused {film}:\n{proc.stdout}{proc.stderr}")
    if proc.stdout.strip():
        print(proc.stdout.strip())
    return {"film": film, "plan_file": f"{Path(out_dir).name}/{film}.plan.json",
            "planned_by": str(planner), **{k: video.get(k) for k in PLANNER_ARGS}}


def plan_films(videos, out_dir, planner=None):
    """The whole handoff: every video in, one plan per video out, in order."""
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    records = []
    for video in videos or []:
        record = plan_one(video, out_dir, planner)
        print(f"film plan  {record['film']}  ({record['planned_by']})")
        records.append(record)
    return records
