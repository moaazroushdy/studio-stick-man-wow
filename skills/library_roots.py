#!/usr/bin/env python3
"""library_roots.py - where a skill may live.

A skill is any directory that holds a SKILL.md. Three roots are read, because newer skills
land where they were written rather than where the first ones lived:

    skills/     the original library
    docs/       skills written beside the docs (docs/skills/<author>/<skill>/ counts too)
    agents/     one working skill per crew role
    tools/      a tool shipped with its own SKILL.md (tools/virality-analyzer/)
    workflows/  a pipeline shipped with its own SKILL.md

The list is explicit so a directory only enters the library on purpose, and
build/check_skill_roots.py fails the build when a SKILL.md appears anywhere in the repo that
this list does not reach: an implicit "walk everything" would make that guard unable to fail.

Depth does not matter, and a directory without a SKILL.md is not a skill, so a plain
document under docs/ never enters the library. The directory name is the prefix of every
lesson id, so two skills may not share one: a collision is refused here rather than
silently merging two skills' rules under one name.
"""
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOTS = ("skills", "docs", "agents", "tools", "workflows")
SKIP_DIRS = {"__pycache__"}


def skill_dirs():
    """[(name, repo-relative dir)] for every directory holding a SKILL.md, sorted by path."""
    found = []
    for root in ROOTS:
        base = os.path.join(REPO, root)
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            if "SKILL.md" in filenames:
                rel = os.path.relpath(dirpath, REPO).replace(os.sep, "/")
                found.append((os.path.basename(dirpath), rel))
    found.sort(key=lambda t: t[1])
    seen = {}
    for name, rel in found:
        if name in seen:
            raise SystemExit(
                f"library_roots: two skills share the name {name!r}: {seen[name]} and {rel}.\n"
                "  The name prefixes every lesson id, so a duplicate would merge two skills' rules."
            )
        seen[name] = rel
    return found
