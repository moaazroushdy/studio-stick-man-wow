#!/usr/bin/env python3
"""check_skill_roots.py : fail when a skill exists in this repo and the library cannot see it.

The library reads three roots (`skills/library_roots.py`). That list was hard-won: 90 skills in
this repo were invisible to the manifest, the rules library and the index because they were
written into docs/ and agents/ and, in 45 cases, into skills/ itself without a manifest row. A
fourth root invented later would repeat the same blindness, and nothing would say so.

This guard does not know any root name. It walks the whole tree for a SKILL.md and compares what
it finds with the skills the manifest lists, so a skill directory anywhere in the repo is either
in the library or a failed check.

    python3 build/check_skill_roots.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "skills", "MANIFEST.md")
# Not skills, and expensive to walk: git's own objects, installed packages, render output.
SKIP = {".git", "node_modules", "__pycache__", "out", ".venv", "venv", "dist", ".mypy_cache"}


def on_disk():
    """Every directory in the repo that holds a SKILL.md, repo-relative."""
    found = set()
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP)
        if "SKILL.md" in filenames:
            found.add(os.path.relpath(dirpath, ROOT).replace(os.sep, "/"))
    return found


def in_manifest():
    """The skill directories the manifest lists, read off its own `## Skills` table."""
    try:
        with open(MANIFEST, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        sys.exit(f"check_skill_roots: cannot read {MANIFEST}: {e}")
    m = re.search(r"^## Skills \(\d+\)$(.*?)^## ", text, re.M | re.S)
    if not m:
        sys.exit("check_skill_roots: the manifest has no '## Skills (N)' table to compare against")
    return {row.strip() for row in re.findall(r"^\| [^|]+ \| `([^`]+)` \|", m.group(1), re.M)}


def main():
    disk = on_disk()
    listed = in_manifest()
    missing = sorted(disk - listed)
    stale = sorted(listed - disk)
    if stale:
        print("check_skill_roots: the manifest lists a skill directory that is not on disk:")
        for p in stale:
            print(f"  {p}")
        print("  Run: python3 build/regen.py   (from the repo root)")
    if missing:
        print("check_skill_roots: a skill in this repo is invisible to the library:")
        for p in missing:
            print(f"  {p}/SKILL.md")
        print("  The manifest, skills/rules.json and the index maps only read the roots named in")
        print("  skills/library_roots.py. Either add that root there, so the tool sees the skill, or")
        print("  move the skill into a root the library already reads. Do not leave it unseen.")
    if missing or stale:
        return 1
    print(f"check_skill_roots: all {len(disk)} skill directories in the repo are in the manifest")
    return 0


if __name__ == "__main__":
    sys.exit(main())
