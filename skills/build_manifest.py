#!/usr/bin/env python3
"""build_manifest.py : regenerate MANIFEST.md, hashing EVERY file in the library.

Covers every file inside every skill directory (SKILL.md and any helper script),
plus the library-level files: rules.json, gate_rules.src.json, build_rules.py,
build_manifest.py and CHANGELOG.md. Compiled artifacts (__pycache__, *.pyc) are
skipped and the skip is stated in the manifest.

The library digest is sha256 over the sorted "<path> <sha256>" lines, so one
number identifies the exact state of the library that a verdict was gated on.
"""
import hashlib, os, re, sys, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
def library_version():
    """One number, taken from the top of the changelog. A hand-kept counter beside the changelog
    drifted (the manifest said 1.1.2 while the changelog said v1.1.12) and two people then disagree
    about what is deployed. The changelog is the only place the number is written."""
    try:
        with open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8") as fh:
            for line in fh:
                m = re.match(r"##\s*v?(\d+\.\d+\.\d+)", line.strip())
                if m:
                    return m.group(1)
    except Exception:
        pass
    return "unknown"


VERSION = library_version()
TOP = ["CHANGELOG.md", "build_rules.py", "build_manifest.py", "gate_rules.src.json", "rules.json"]
SKIP_DIRS = {"__pycache__"}

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()

def lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return sum(1 for _ in f)
    except UnicodeDecodeError:
        return None

def mtime(path):
    return datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d %H:%M")

def cover(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            head = f.read(1200)
        m = re.search(r"^description:\s*(.+)$", head, re.M)
        if m:
            return m.group(1).strip()[:150]
    except Exception:
        pass
    return ""

files = []
for name in sorted(os.listdir(ROOT)):
    d = os.path.join(ROOT, name)
    if not os.path.isdir(d) or name in SKIP_DIRS:
        continue
    for dirpath, dirnames, filenames in os.walk(d):
        dirnames[:] = sorted(x for x in dirnames if x not in SKIP_DIRS)
        for fn in sorted(filenames):
            if fn.endswith(".pyc"):
                continue
            files.append(os.path.relpath(os.path.join(dirpath, fn), ROOT))
for fn in TOP:
    p = os.path.join(ROOT, fn)
    if os.path.isfile(p):
        files.append(fn)

files = sorted(set(files))
digest = hashlib.sha256("\n".join(f"{f} {sha(os.path.join(ROOT, f))}" for f in files).encode()).hexdigest()
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
skills = sorted({f.split(os.sep)[0] for f in files if os.sep in f})

out = []
out.append("# Skills library - one library, one standard")
out.append("")
out.append(f"Version: {VERSION}")
out.append("Changelog: `skills/CHANGELOG.md`")
out.append("")
out.append("Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.")
out.append("Every lesson inside carries its source video id and view count. A rule with no source is not a rule.")
out.append("")
out.append(f"Manifest generated {now} in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.")
out.append("")
out.append(f"**Library digest: `{digest}`**")
out.append("")
out.append(f"Digest = sha256 over the sorted `<path> <sha256>` lines of the {len(files)} files below. "
           "It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.")
out.append("")
out.append("Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). "
           "Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.")
out.append("")
out.append(f"## Skills ({len(skills)})")
out.append("")
out.append("| skill | files | lines | skill sha256 | last changed | what it covers |")
out.append("| --- | --- | --- | --- | --- | --- |")
for s in skills:
    sf = [f for f in files if f.startswith(s + os.sep)]
    tot = sum((lines(os.path.join(ROOT, f)) or 0) for f in sf)
    main = os.path.join(ROOT, s, "SKILL.md")
    sh = sha(main)[:12] if os.path.isfile(main) else "-"
    last = max(mtime(os.path.join(ROOT, f)) for f in sf)
    out.append(f"| {s} | {len(sf)} | {tot} | `{sh}` | {last} | {cover(main)} |")
out.append("")
out.append("## Library-level files")
out.append("")
out.append("| file | lines | sha256 | last changed |")
out.append("| --- | --- | --- | --- |")
for f in TOP:
    p = os.path.join(ROOT, f)
    if os.path.isfile(p):
        n = lines(p)
        out.append(f"| {f} | {n if n is not None else '-'} | `{sha(p)}` | {mtime(p)} |")
out.append("")
out.append("## Every file, with its hash")
out.append("")
out.append("| file | lines | bytes | sha256 | last changed |")
out.append("| --- | --- | --- | --- | --- |")
for f in files:
    p = os.path.join(ROOT, f)
    n = lines(p)
    out.append(f"| {f} | {n if n is not None else '-'} | {os.path.getsize(p)} | `{sha(p)}` | {mtime(p)} |")
out.append("")
out.append("## Verify")
out.append("")
out.append("```")
out.append("cd skills && python3 build_manifest.py --check")
out.append("```")
out.append("")
out.append("`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.")
out.append("")

if "--check" in sys.argv:
    old = open(os.path.join(ROOT, "MANIFEST.md"), encoding="utf-8").read()
    m = re.search(r"Library digest: `([0-9a-f]{64})`", old)
    if not m:
        print("MANIFEST.md carries no digest"); sys.exit(1)
    if m.group(1) != digest:
        print(f"MISMATCH: manifest {m.group(1)[:12]} vs disk {digest[:12]}")
        print("The library changed and the generated files were not rebuilt with it.")
        print("Run: python3 build/regen.py   (from the repo root)")
        print("That runs rules -> manifest -> stats in order. Do not hand-edit the generated files.")
        sys.exit(1)
    print(f"OK: {len(files)} files match, digest {digest[:12]}")
    sys.exit(0)

open(os.path.join(ROOT, "MANIFEST.md"), "w", encoding="utf-8").write("\n".join(out))
print(f"MANIFEST.md written: {len(files)} files, {len(skills)} skills, version {VERSION}")
print(f"library digest {digest}")
