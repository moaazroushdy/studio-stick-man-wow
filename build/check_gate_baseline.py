#!/usr/bin/env python3
"""check_gate_baseline.py - a fresh gate must reproduce the committed rows.

    python3 build/check_gate_baseline.py \
        --baseline build/gates/mg1.gate.json    --fresh out/mg1.mp4.gate.json \
        --baseline build/gates/mg1.mg.gate.json --fresh out/mg1.mg.gate.json

A gate that only ever runs by hand is a gate nobody can regress. film7 has had a committed verdict
since it shipped; the motion-graphics lane, added 30 Dec 2026, was held by its written-spec
exemption alone, which pins the spec by sha256 and pins no row. This asks the fresh run to match
the record row for row.

What is compared: what each check claims (its name and whether it passed), the verdict, the
passed/total counts, and the sha256 of the exemption when the run carries one.
What is not compared: everything that legitimately differs between two machines - the absolute
path of the film, the size in bytes, the library path, the duration in seconds. A check that
fails on a checkout path fails on the runner and passes on the box that wrote it, which is the
same blindness it was meant to close.
"""
import argparse
import json
import re
import sys
from pathlib import Path


def rows(doc):
    out = {}
    for c in doc.get("checks") or []:
        out[c.get("check")] = bool(c.get("pass"))
    return out


def exemption_sha(doc):
    ex = doc.get("exemption")
    if not ex:
        return None
    m = re.search(r"[0-9a-f]{64}", json.dumps(ex, ensure_ascii=False))
    return m.group(0) if m else None


def compare(base_path, fresh_path):
    base = json.loads(Path(base_path).read_text(encoding="utf-8"))
    fresh = json.loads(Path(fresh_path).read_text(encoding="utf-8"))
    problems = []
    if base.get("verdict") != fresh.get("verdict"):
        problems.append(f"verdict {base.get('verdict')!r} -> {fresh.get('verdict')!r}")
    for k in ("passed", "total"):
        if base.get(k) != fresh.get(k):
            problems.append(f"{k} {base.get(k)} -> {fresh.get(k)}")
    b, f = rows(base), rows(fresh)
    for name, ok in b.items():
        if name not in f:
            problems.append(f"row disappeared: {name}")
        elif f[name] != ok:
            problems.append(f"row moved: {name} {ok} -> {f[name]}")
    for name, ok in f.items():
        if name not in b:
            problems.append(f"row appeared: {name} = {ok}")
    sb, sf = exemption_sha(base), exemption_sha(fresh)
    if sb != sf:
        problems.append(f"exemption sha {sb} -> {sf}")
    return len(b), problems


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", action="append", required=True, help="a committed gate record")
    ap.add_argument("--fresh", action="append", required=True, help="the run that just happened")
    a = ap.parse_args(argv)
    if len(a.baseline) != len(a.fresh):
        print("check_gate_baseline: give one --fresh for every --baseline")
        return 2
    bad = 0
    for base_path, fresh_path in zip(a.baseline, a.fresh):
        if not Path(fresh_path).exists():
            print(f"MISSING {fresh_path}: the run that should have written it did not")
            bad += 1
            continue
        n, problems = compare(base_path, fresh_path)
        if problems:
            bad += 1
            print(f"DRIFT {Path(fresh_path).name}: {n} rows pinned against {base_path}")
            for p in problems:
                print(f"  - {p}")
        else:
            print(f"OK    {Path(fresh_path).name}: {n} rows match {base_path}")
    if bad:
        print("\nA row that moves is a gate that moved. Commit the new record on purpose, "
              "together with the change that moved it.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
