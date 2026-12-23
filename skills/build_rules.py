#!/usr/bin/env python3
"""build_rules.py - regenerate skills/rules.json, the one machine-readable copy of the rules.
    python3 skills/build_rules.py
Sources:
  skills/gate_rules.src.json   authored thresholds with their reason and owning skill
  <root>/<name>/SKILL.md       every lesson under "## Lessons from teardowns", in file order,
                               for every skill directory under skills/, docs/ and agents/
                               (see library_roots.py)
Lesson ids are <skill>/L<n> in file order. They are positional: a new lesson is appended,
so an id never moves. Reordering a section changes ids, so do not reorder; append.
Run this after any lesson is added. gate.py and build/plan.py read only rules.json and
refuse to run when a rule they need is missing, so an un-regenerated library shows up as
a hard stop rather than a silent drift.
"""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import library_roots
SRC = os.path.join(ROOT, "gate_rules.src.json")
OUT = os.path.join(ROOT, "rules.json")
BAD_PREFIX = re.compile(r"^- \[[^\]]+\]\s+-\s*\[")
LESSON = re.compile(r"^- \[([^\]]+)\]\s+(.*?)\s+\(source:\s*([A-Za-z0-9_-]+),\s*([^)]+)\)\s*$")


EVIDENCE_LEGEND = {
    "source": "[مصدر]",
    "practice": "[ممارسة]",
    "untagged": "[غير مصنّف]",
}


def classify(rule):
    """The evidence mark a threshold carries, read off its own stated reason.

    Never invented: a rule whose reason names a standard is [مصدر] with that standard; a rule whose
    reason says it was measured here, or set by the owner, is [ممارسة]; anything else is left
    [غير مصنّف] and counted at build so the debt is visible instead of assumed away.
    See skills/studio-standard/references/evidence-tags.md.
    """
    why = rule.get("why", "") or ""
    m = re.search(r"WCAG[^.]*", why)
    if m:
        return EVIDENCE_LEGEND["source"], m.group(0).strip()
    if re.search(r"[Mm]easured|read from|read off|profiles/", why):
        return EVIDENCE_LEGEND["practice"], "measured here"
    if re.search(r"user's|his own|he rejected|user rejected|on 11 Dec|on 10 Dec|on 12 Dec", why):
        return EVIDENCE_LEGEND["practice"], "set by the owner"
    return EVIDENCE_LEGEND["untagged"], "no basis stated in its own reason"


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main():
    with open(SRC, "r", encoding="utf-8") as fh:
        src_text = fh.read()
    src = json.loads(src_text)
    rules = []
    for r in src["rules"]:
        r = dict(r)
        if "evidence" not in r:
            mark, note = classify(r)
            r["evidence"] = mark
            r["evidence_note"] = note
        rules.append(r)
    library = []
    lessons = 0
    for name, rel in library_roots.skill_dirs():
        p = os.path.join(library_roots.REPO, rel, "SKILL.md")
        with open(p, "r", encoding="utf-8") as fh:
            text = fh.read()
        # A repository-relative path, never an absolute one: an absolute path made rules.json a
        # different file on every machine that built it, so its digest changed with the builder's
        # filesystem instead of with the library (11 Dec).
        library.append({"skill": name, "path": f"{rel}/SKILL.md",
                        "sha256": sha(text), "lines": text.count("\n") + 1})
        if "## Lessons from teardowns" not in text:
            continue
        section = text.split("## Lessons from teardowns", 1)[1]
        # Guard: a lesson line that already carries a bracketed discipline and a parenthetical
        # source, or a doubled "- [x] - [x]" prefix, is refused rather than double-parsed.
        # A merge that re-runs this parser on already-parsed text produced six such lines on
        # 11 Dec and they entered rules.json with the prefix read as a title and two sources.
        bad = []
        for ln in section.split("\n"):
            t = ln.strip()
            if not t.startswith("- "):
                continue
            if BAD_PREFIX.match(t) or t.count("(source:") > 1:
                bad.append(f"{name}/SKILL.md: {t[:96]}")
        if bad:
            sys.exit(
                "build_rules: refusing to parse malformed lesson line(s):\n  "
                + "\n  ".join(bad)
                + "\n  One bracketed discipline and one (source: id, views) per line."
            )
        n = 0
        for ln in section.split("\n"):
            m = LESSON.match(ln.strip())
            if not m:
                continue
            n += 1
            lessons += 1
            rules.append({
                "id": f"{name}/L{n}",
                "value": None,
                "skill": name,
                "discipline": m.group(1),
                "text": m.group(2),
                "source": m.group(3),
                "views": m.group(4),
                "kind": "lesson",
                "evidence": EVIDENCE_LEGEND["practice"],
                "evidence_note": f"one observed film, source {m.group(3)}",
            })
    content = hashlib.sha256(json.dumps(rules, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    # What the file was built FROM, not when or where it was built: two machines building the same
    # library produce the same bytes and the same digest. A wall-clock stamp made every rebuild
    # differ, which is how the published numbers started churning (11 Dec).
    inputs = hashlib.sha256(
        "\n".join([f"gate_rules.src.json {sha(src_text)}"]
                  + [f"{e['path']} {e['sha256']}" for e in library]).encode("utf-8")
    ).hexdigest()
    out = {
        "content_sha256": content,
        "version": src["version"],
        "inputs_sha256": inputs,
        "note": "Generated by skills/build_rules.py from gate_rules.src.json and the SKILL.md files. Do not hand-edit: edit the source and re-run.",
        "library": library,
        "rules": rules,
    }
    body = json.dumps(out, ensure_ascii=False, indent=1)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(body + "\n")
    gate_rules = sum(1 for r in rules if r["id"].startswith("gate."))
    print(f"rules.json written: {len(rules)} rules ({gate_rules} gate thresholds, {lessons} lessons from {len(library)} skills)")
    counts = {}
    for r in rules:
        k = r.get("evidence", EVIDENCE_LEGEND["untagged"])
        counts[k] = counts.get(k, 0) + 1
    print("evidence marks: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    untagged = [r["id"] for r in rules if r.get("evidence") == EVIDENCE_LEGEND["untagged"]]
    print(f"untagged, and visible in rules.json: {len(untagged)}")
    for i in untagged:
        print("  " + i)
    with open(OUT, "rb") as fh:
        f_sha = hashlib.sha256(fh.read()).hexdigest()
    print(f"file sha256  {f_sha}")
    print(f"inputs sha256 {inputs}   <- the library's own sources; the same on any machine")
    print(f"rules content sha256 {content}   <- the stable one; plans and verdicts use this")


if __name__ == "__main__":
    main()