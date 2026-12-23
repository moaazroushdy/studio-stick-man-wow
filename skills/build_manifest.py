#!/usr/bin/env python3
"""build_manifest.py : regenerate MANIFEST.md, hashing EVERY file in the library.

A skill is any directory that holds a SKILL.md, under skills/, docs/ or agents/
(see library_roots.py): newer skills were written in docs/ and agents/ and the library
did not see them, so their content never reached the manifest, the rules or the gate.
Every file inside every skill directory is hashed (SKILL.md and any helper script),
plus the library-level files: rules.json, gate_rules.src.json, build_rules.py,
build_manifest.py, library_roots.py and CHANGELOG.md. Compiled artifacts
(__pycache__, *.pyc) are skipped and the skip is stated in the manifest.

The library digest is sha256 over the sorted "<path> <sha256>" lines, so one
number identifies the exact state of the library that a verdict was gated on.
"""
import hashlib, os, re, subprocess, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import library_roots

ROOT = os.path.dirname(os.path.abspath(__file__))   # skills/, where MANIFEST.md lives
REPO = library_roots.REPO                           # the repository root
SKILLS = library_roots.skill_dirs()                 # [(name, repo-relative dir)]
SKILL_RELS = {rel for _, rel in SKILLS}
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
TOP = ["skills/CHANGELOG.md", "skills/build_rules.py", "skills/build_manifest.py",
       "skills/library_roots.py", "skills/gate_rules.src.json", "skills/rules.json"]
SKIP_DIRS = library_roots.SKIP_DIRS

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

def git_dates():
    """path -> the date of the last commit that touched it, from one git log pass.

    The column used to be the file's mtime, which is the checkout time on any machine: every run of
    the repair rewrote all of it (876 changed rows on 23 Dec) while the library had not changed, so
    the history of the generated file said nothing. A commit date does not depend on when the tree
    was checked out. A file git does not know (an uncommitted one) still falls back to its mtime.
    """
    try:
        out = subprocess.run(
            ["git", "-C", REPO, "log", "--no-renames", "--name-only",
             "--pretty=format:%cd", "--date=format:%Y-%m-%d %H:%M"],
            capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    dates, cur = {}, None
    for line in out.splitlines():
        t = line.strip()
        if not t:
            continue
        if re.match(r"^\d{4}-\d\d-\d\d \d\d:\d\d$", t):
            cur = t
        elif cur and t not in dates:
            dates[t] = cur
    return dates


DATES = git_dates()


def mtime(path):
    rel = os.path.relpath(path, REPO).replace(os.sep, "/")
    if rel in DATES:
        return DATES[rel]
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
for _name, rel in SKILLS:
    for dirpath, dirnames, filenames in os.walk(os.path.join(REPO, rel)):
        rdir = os.path.relpath(dirpath, REPO).replace(os.sep, "/")
        # A skill nested inside another skill is its own entry, not part of the parent.
        dirnames[:] = sorted(d for d in dirnames
                             if d not in SKIP_DIRS and f"{rdir}/{d}" not in SKILL_RELS)
        for fn in sorted(filenames):
            if fn.endswith(".pyc"):
                continue
            files.append(f"{rdir}/{fn}")
for f in TOP:
    if os.path.isfile(os.path.join(REPO, f)):
        files.append(f)

files = sorted(set(files))
digest = hashlib.sha256("\n".join(f"{f} {sha(os.path.join(REPO, f))}" for f in files).encode()).hexdigest()
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
skills = SKILLS

out = []
out.append("# Skills library - one library, one standard")
out.append("")
out.append(f"Version: {VERSION}")
out.append("Changelog: `skills/CHANGELOG.md`")
out.append("")
out.append("Roots: " + ", ".join(f"`{r}/`" for r in library_roots.ROOTS) + ". A skill is any directory holding a `SKILL.md`, at any depth; a directory without one is not a skill.")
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
out.append("| skill | where | files | lines | skill sha256 | last changed | what it covers |")
out.append("| --- | --- | --- | --- | --- | --- | --- |")
for name, rel in skills:
    sf = [f for f in files if f.startswith(rel + "/")]
    tot = sum((lines(os.path.join(REPO, f)) or 0) for f in sf)
    main = os.path.join(REPO, rel, "SKILL.md")
    sh = sha(main)[:12] if os.path.isfile(main) else "-"
    last = max(mtime(os.path.join(REPO, f)) for f in sf)
    out.append(f"| {name} | `{rel}` | {len(sf)} | {tot} | `{sh}` | {last} | {cover(main)} |")
out.append("")
out.append("## Library-level files")
out.append("")
out.append("| file | lines | sha256 | last changed |")
out.append("| --- | --- | --- | --- |")
for f in TOP:
    p = os.path.join(REPO, f)
    if os.path.isfile(p):
        n = lines(p)
        out.append(f"| {f} | {n if n is not None else '-'} | `{sha(p)}` | {mtime(p)} |")
out.append("")
out.append("## Every file, with its hash")
out.append("")
out.append("| file | lines | bytes | sha256 | last changed |")
out.append("| --- | --- | --- | --- | --- |")
for f in files:
    p = os.path.join(REPO, f)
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
