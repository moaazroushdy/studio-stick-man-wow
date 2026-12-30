#!/usr/bin/env python3
"""build/regen.py : regenerate every file that is generated from the library, in order.

There are three generators and they have an order:

    python3 skills/build_rules.py          -> skills/rules.json
    python3 build_manifest.py (in skills/) -> skills/MANIFEST.md
    python3 build/make_stats.py            -> site/stats.json and the README block
    python3 docs/build_index.py            -> INDEX.md and INDEX.ar.md

skills/rules.json lives inside skills/, so build_manifest.py hashes it and must run
after it; site/stats.json records the digests both of them produce, so it runs last.
Running the manifest first, or only the rules, leaves the other generated files stale
and CI red at "Rule library manifest".

This script decides nothing. It runs those three commands in that order, stops at the
first failure so a broken step never leaves a half-regenerated tree behind, and prints
the totals before and after. If a run moves a total, the library changed: that is the
content moving the number, not the generator choosing one.

Usage, from the repo root:

    python3 build/regen.py
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEPS = [
    ("rules.json", [sys.executable, os.path.join("skills", "build_rules.py")], ROOT),
    ("MANIFEST.md", [sys.executable, "build_manifest.py"], os.path.join(ROOT, "skills")),
    # Named, not discovered: until 30 Dec 2026 the only verdict in build/gates was the shipped
    # film's, so make_stats could take "the one file there". The motion-graphics lane keeps its
    # own records beside it (mg1.gate.json, mg1.mg.gate.json), and the numbers in site/stats.json
    # are the shipped film's: studio demo --lang en. Naming it here keeps the stats block about
    # that film instead of about whichever file sorts first.
    ("site/stats.json", [sys.executable, os.path.join("build", "make_stats.py"),
                         "--gate-json", os.path.join("build", "gates", "film7_en.gate.json")], ROOT),
    ("INDEX.md", [sys.executable, os.path.join("docs", "build_index.py")], ROOT),
]


def read_json(rel):
    try:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return None


def totals():
    """The numbers a reader cares about, read back from the generated files."""
    out = {}
    rules = read_json(os.path.join("skills", "rules.json"))
    if isinstance(rules, dict):
        rows = rules.get("rules") or []
        out["rules"] = len(rows)
        out["lessons"] = sum(1 for r in rows if isinstance(r, dict) and r.get("kind") == "lesson")
        lib = rules.get("library")
        if isinstance(lib, list):
            out["skills in rules"] = len(lib)
    stats = read_json(os.path.join("site", "stats.json"))
    if isinstance(stats, dict):
        block = stats.get("rules") if isinstance(stats.get("rules"), dict) else {}
        for key in ("skills", "thresholds"):
            if key in block:
                out[key] = block[key]
        if stats.get("manifest_digest"):
            out["manifest digest"] = stats["manifest_digest"][:12]
    return out


def report(before, after):
    print("")
    print("WHAT MOVED")
    if before == after:
        print("  nothing: the generated files already matched the library.")
        return
    for key in sorted(set(before) | set(after)):
        b, a = before.get(key), after.get(key)
        if b == a:
            print(f"  {key}: {a} (unchanged)")
        else:
            print(f"  {key}: {b} -> {a}")


def main():
    print(f"build/regen.py: rules -> manifest -> stats -> index maps, from {ROOT}", flush=True)
    before = totals()
    for i, (label, cmd, cwd) in enumerate(STEPS, start=1):
        shown = " ".join(os.path.relpath(c, ROOT) if os.path.isabs(c) else c for c in cmd[1:])
        where = os.path.relpath(cwd, ROOT) or "."
        print("")
        print(f"[{i}/{len(STEPS)}] {label}: python3 {shown}   (in {where}/)", flush=True)
        rc = subprocess.run(cmd, cwd=cwd).returncode
        if rc != 0:
            print("")
            print(f"STOPPED: {label} failed with exit {rc}. Nothing after it ran, so the tree is", flush=True)
            print("not half-regenerated past this point. Fix the cause above and run this again.")
            return rc
    after = totals()
    report(before, after)
    print("")
    print("All four generated files are current. Commit them together with the library change")
    print("that moved them; CI checks the manifest, the library fields, the numbers and the index drift.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
