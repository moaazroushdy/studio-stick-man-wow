#!/usr/bin/env python3
"""build_index.py - render INDEX.md and INDEX.ar.md from INDEX.json.

    python3 docs/build_index.py            # write both files
    python3 docs/build_index.py --check    # fail if either file on disk differs

INDEX.json is the source of truth: one entry per skill, workflow, script and doc, with
what it does, its inputs, its outputs, when to use it and when not, whether it is
mandatory, the file that owns it, and who wins where two of them overlap. The two
markdown maps are generated. Editing them by hand is how a map starts lying.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills"))
import library_roots

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "INDEX.json")
EN = os.path.join(ROOT, "INDEX.md")
AR = os.path.join(ROOT, "INDEX.ar.md")

STATUS_EN = {"mandatory": "**mandatory**", "optional": "optional", "deprecated": "deprecated"}
STATUS_AR = {"mandatory": "**إلزامي**", "optional": "اختياري", "deprecated": "مهجور"}


def load():
    with open(SRC, encoding="utf-8") as fh:
        return json.load(fh)


ARABIC = re.compile(r"[\u0600-\u06FF]")


def desc_of(path):
    """(english, arabic) one-liners a skill states about itself, from its own frontmatter.

    A generated row may not invent what a skill is for: it repeats the description the skill
    carries. Arabic comes from `description_ar`, else the first Arabic line in the file, else the
    English description, so the Arabic map never shows an empty cell for a skill that exists.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return "", ""
    en = ""
    m = re.search(r"^description:\s*(.+)$", text[:3000], re.M)
    if m:
        en = m.group(1).strip().strip('"').strip("'")
    ar = ""
    m = re.search(r"^description_ar:\s*(.+)$", text[:3000], re.M)
    if m:
        ar = m.group(1).strip().strip('"').strip("'")
    if not ar:
        # A heading is a label, not a description, and a sentence that merely quotes an Arabic
        # line is still an English sentence: take the first line that is mostly Arabic letters.
        for line in text.splitlines():
            t = line.strip()
            if not t or t.startswith(("---", "```", "|", ">", "!", "[", "#")):
                continue
            t = t.lstrip("-*").strip()
            if not t:
                continue
            letters = [c for c in t if c.isalpha()]
            if not letters:
                continue
            arabic = sum(1 for c in letters if ARABIC.match(c))
            if arabic and arabic * 2 >= len(letters):
                ar = t
                break

    def tidy(t):
        t = re.sub(r"^(description_ar|description):\s*", "", t).strip()
        if len(t) > 240:
            t = t[:240].rsplit(" ", 1)[0] + "…"
        return t

    return tidy(en), tidy(ar or en)


def with_library_skills(idx):
    """Add every skill directory the library can see to the map, so the map cannot fall behind.

    The map claimed 192 paths while the repo held 237: 45 skills written into docs/ and agents/
    were invisible here, because the index only knew what a person had typed into INDEX.json.
    A skill the library hashes is a skill the map shows. A generated row repeats what the skill
    says about itself and stays thin (no inputs, outputs or overlap) until someone writes that
    detail into INDEX.json, where it wins over the generated row.
    """
    # A hand-written entry may name its skill as a directory, as SKILL.md, or as one of several
    # paths in one cell, so match on the directory the cell resolves to and not on the string.
    known_dirs = set()
    for e in idx["entries"]:
        for p in candidate_paths(e.get("file", "")):
            p = p.rstrip("/")
            known_dirs.add(p[:-len("/SKILL.md")] if p.endswith("/SKILL.md") else p)
    known_ids = {e["id"] for e in idx["entries"]}
    added = 0
    for name, rel in library_roots.skill_dirs():
        path = f"{rel}/SKILL.md"
        if rel in known_dirs or name in known_ids:
            continue
        en, ar = desc_of(os.path.join(ROOT, path))
        idx["entries"].append({
            "id": name,
            "stage": "crew" if rel.startswith("agents/") else "records",
            "kind": "skill",
            "status": "optional",
            "file": path,
            "auto": True,
            "en": {"what": en, "inputs": "", "outputs": "", "when": "", "not": ""},
            "ar": {"what": ar, "inputs": "", "outputs": "", "when": "", "not": ""},
        })
        added += 1
    if added:
        idx["entries"].sort(key=lambda e: (e["stage"], str(e["file"])))
    return idx


def cell(text):
    """One table cell: no pipes, no newlines."""
    if not text:
        return ""
    return " ".join(str(text).split()).replace("|", "/")


def in_out(e, lang):
    d = e.get(lang, {})
    i, o = cell(d.get("inputs")), cell(d.get("outputs"))
    if i and o:
        return f"{i} → {o}"
    return i or o or ""


def render_en(idx):
    L = []
    A = L.append
    A("# INDEX")
    A("")
    A("The map of this repository. One line per skill, workflow, script and doc: what it does, "
      "what it needs, what it gives you, when to use it and when not, and whether it is mandatory.")
    A("")
    A("Generated from [`INDEX.json`](INDEX.json) by `python3 docs/build_index.py`. "
      "Do not edit this file: edit the JSON and re-run. Arabic: [`INDEX.ar.md`](INDEX.ar.md). "
      "For a model, start at [`AGENTS.md`](AGENTS.md).")
    A("")
    A("**Mandatory** means a film that skips it is refused or is not a studio film. "
      "**Optional** means load it when the job calls for it. Where two entries overlap, the winner is named.")
    A("")
    A("## The shortest path")
    A("")
    A("```")
    A("python3 studio doctor                     # can this machine render and gate?")
    A("python3 studio demo                       # render the film that ships here and gate it")
    A("```")
    A("")
    A("Then, for your own film: `build/deconstruct.py` → `build/plan.py` → the spec → "
      "`build/spec_check.py` → `build/<film>.py` → `build/motion_qa.py` → `gate.py` → `build/score.py`. "
      "Each step is in stage 4 and 6 below with its command.")
    A("")
    A("## Stages")
    A("")
    A("| stage | entries |")
    A("| --- | --- |")
    for s in idx["stages"]:
        n = sum(1 for e in idx["entries"] if e["stage"] == s["id"])
        A(f"| {s['en']} | {n} |")
    A("")
    for s in idx["stages"]:
        rows = [e for e in idx["entries"] if e["stage"] == s["id"]]
        if not rows:
            continue
        A(f"## {s['en']}")
        A("")
        A("| file | what it does | inputs → outputs | when / when not | status |")
        A("| --- | --- | --- | --- | --- |")
        for e in rows:
            d = e.get("en", {})
            when = cell(d.get("when"))
            not_ = re.sub(r"^for ", "", cell(d.get("not")))
            w = when + (f". **Not** for: {not_}" if not_ else "")
            A(f"| [`{cell(e['file'])}`]({first_path(e['file'])}) | {cell(d.get('what'))} | {in_out(e,'en')} | {w} | {STATUS_EN.get(e['status'], e['status'])} |")
        A("")
    ov = [e for e in idx["entries"] if e.get("overlaps")]
    if ov:
        A("## Where two things overlap, and who wins")
        A("")
        A("| entry | also covers | winner | why |")
        A("| --- | --- | --- | --- |")
        for e in ov:
            for o in e["overlaps"]:
                A(f"| `{cell(e['file'])}` | {cell(o['with'])} | {cell(o['winner'])} | {cell(o['why'])} |")
        A("")
    if idx.get("gaps"):
        A("## Known gaps")
        A("")
        A("What the map found wrong, and what happened to it. `open` means it is still wrong in the repo.")
        A("")
        A("| # | gap | status |")
        A("| --- | --- | --- |")
        for i, g in enumerate(idx["gaps"], 1):
            A(f"| {i} | {cell(g['en'])} | {g.get('status', 'open')} |")
        A("")
    A("## How this file stays true")
    A("")
    A("`INDEX.json` is the source of the hand-written detail. `python3 docs/build_index.py` renders "
      "both maps; `--check` fails when a map on disk disagrees. Every directory holding a `SKILL.md` "
      "under a root the library reads (`skills/library_roots.py`) is listed even when nobody wrote it into the JSON: that "
      "row repeats the skill's own description and stays thin until someone writes the detail in.")
    A("")
    return "\n".join(L)


def render_ar(idx):
    L = []
    A = L.append
    A("# الفهرس")
    A("")
    A("خريطة الريبو. سطر واحد لكل مهارة ووركفلو وسكربت ومستند: بيعمل إيه، محتاج إيه، بيطلع إيه، "
      "إمتى تستخدمه وإمتى لأ، وهل هو إلزامي ولا اختياري.")
    A("")
    A("الملف ده متولّد من [`INDEX.json`](INDEX.json) بـ`python3 docs/build_index.py`. "
      "متعدّلهوش بإيدك: عدّل الـJSON وشغّل السكربت. النسخة الإنجليزية: [`INDEX.md`](INDEX.md). "
      "وللموديل: [`AGENTS.md`](AGENTS.md).")
    A("")
    A("**إلزامي** يعني فيلم بيتخطاه بيترفض أو مش فيلم استوديو. **اختياري** يعني حمّله لما الشغل يحتاجه. "
      "ولو اتنين بيتقاطعوا، الخريطة بتقول مين بيكسب.")
    A("")
    A("## أقصر طريق")
    A("")
    A("```")
    A("python3 studio doctor                     # الماكينة دي تقدر ترندر وتفحص؟")
    A("python3 studio demo                       # يرندر الفيلم المرفق ويحكم عليه")
    A("```")
    A("")
    A("وبعدها لفيلمك: `build/deconstruct.py` ← `build/plan.py` ← المواصفة ← `build/spec_check.py` "
      "← `build/<film>.py` ← `build/motion_qa.py` ← `gate.py` ← `build/score.py`. "
      "كل خطوة بأمرها فى المرحلتين ٤ و٦ تحت.")
    A("")
    A("## المراحل")
    A("")
    A("| المرحلة | عدد المداخل |")
    A("| --- | --- |")
    for s in idx["stages"]:
        n = sum(1 for e in idx["entries"] if e["stage"] == s["id"])
        A(f"| {s['ar']} | {n} |")
    A("")
    for s in idx["stages"]:
        rows = [e for e in idx["entries"] if e["stage"] == s["id"]]
        if not rows:
            continue
        A(f"## {s['ar']}")
        A("")
        A("| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |")
        A("| --- | --- | --- | --- | --- |")
        for e in rows:
            d = e.get("ar", {})
            when = cell(d.get("when"))
            not_ = re.sub(r"^لـ ", "", cell(d.get("not")))
            w = when + (f". **مش** لـ: {not_}" if not_ else "")
            A(f"| [`{cell(e['file'])}`]({first_path(e['file'])}) | {cell(d.get('what'))} | {in_out(e,'ar')} | {w} | {STATUS_AR.get(e['status'], e['status'])} |")
        A("")
    ov = [e for e in idx["entries"] if e.get("overlaps")]
    if ov:
        A("## التقاطعات ومين بيكسب")
        A("")
        A("| المدخل | بيتقاطع مع | مين بيكسب | ليه |")
        A("| --- | --- | --- | --- |")
        for e in ov:
            for o in e["overlaps"]:
                A(f"| `{cell(e['file'])}` | {cell(o['with'])} | {cell(o.get('winner_ar', o['winner']))} | {cell(o.get('why_ar', o['why']))} |")
        A("")
    if idx.get("gaps"):
        A("## ثغرات معروفة")
        A("")
        A("اللى الخريطة لقيته غلط، واللى حصل فيه. `مفتوحة` يعنى لسه غلط فى الريبو.")
        A("")
        A("| # | الثغرة | الحالة |")
        A("| --- | --- | --- |")
        for i, g in enumerate(idx["gaps"], 1):
            A(f"| {i} | {cell(g['ar'])} | {'اتقفلت' if g.get('status')=='resolved' else 'مفتوحة'} |")
        A("")
    A("## الملف ده بيفضل صح إزاى")
    A("")
    A("المصدر للتفاصيل المكتوبة بإيد هو `INDEX.json`. و`python3 docs/build_index.py` بيولّد الخريطتين، "
      "و`--check` بيفشل لو واحدة منهم على الديسك اتختلفت. أى مجلد فيه `SKILL.md` تحت أى جذر من "
      "جذور المكتبة (`skills/library_roots.py`) بيظهر هنا حتى لو محدش كتبه فى الـJSON: السطر ده بيكرر وصف المهارة نفسها، "
      "وبيفضل مختصر لحد ما حد يكتب تفاصيله فى الـJSON.")
    A("")
    return "\n".join(L)


def first_path(field):
    """The first real path in a file field, for the link target."""
    for part in str(field).split(","):
        p = part.strip().split(" ")[0].strip("`")
        if p and ".." not in p:
            return p
    return "."


SEPARATORS = re.compile(r"\s*[,+]\s*|\s+/\s+")


def candidate_paths(text):
    """Every path a field names, with the shorthands this index uses expanded.

    The field is a sentence about files, not a list: `INDEX.md / INDEX.ar.md`,
    `agents/README.md + agents/<role>/`, `build/specs/, build/plans/` and
    `docs/infographic.svg/.png/.gif` all appear. A placeholder (`<role>`), a
    range (`film1..7`) or a URL is not a path on disk and is not checked.
    """
    paths = []
    prev_dir = ""
    for part in SEPARATORS.split(str(text)):
        token = part.strip().strip("`").strip()
        if not token or token.startswith(("http://", "https://", "www.")):
            continue
        if "/" in token:
            prev_dir = os.path.dirname(token.rstrip("/"))
        if any(ch in token for ch in "<>*()"):
            continue
        if ".." in token:
            continue  # a range: film1..7 says nothing about one file
        if re.fullmatch(r"\d+(\.\w+)?", token):
            continue  # the 10, 11 of film1..7,10,11
        if "/." in token:
            head, _, rest = token.partition("/.")
            stem, _, first = head.rpartition(".")
            if not stem:
                paths.append(token)
                continue
            for ext in [first] + [x for x in rest.split("/.") if x]:
                paths.append(f"{stem}.{ext}")
            continue
        token = token.rstrip("/")
        if "/" not in token and prev_dir:
            # `workflows/studio-pipeline/PIPELINE.md, pipeline.json` names the
            # second file beside the first, not at the repo root.
            beside = os.path.join(prev_dir, token)
            if os.path.exists(os.path.join(ROOT, beside)):
                paths.append(beside)
                continue
        paths.append(token)
    return [p for p in paths if p]


def index_paths(idx):
    """(entry id, field, path) for every path the index claims is in this repo."""
    for e in idx["entries"]:
        for path in candidate_paths(e.get("file", "")):
            yield e["id"], "file", path
        for overlap in (e.get("overlaps") or []):
            with_ = str(overlap.get("with", ""))
            if "/" in with_ or with_.endswith((".md", ".py", ".json", ".html")):
                for path in candidate_paths(with_):
                    yield e["id"], "overlaps.with", path


def main():
    idx = with_library_skills(load())
    check = "--check" in sys.argv
    out = {EN: render_en(idx), AR: render_ar(idx)}
    bad = 0
    for path, text in out.items():
        now = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if check:
            if now != text:
                print(f"DRIFT: {os.path.relpath(path, ROOT)} does not match INDEX.json plus the skill directories")
                bad += 1
        else:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {os.path.relpath(path, ROOT)}")
    # Every path any field names must be on disk. A field that names several
    # paths used to be skipped whole, so one wrong path in a list of six passed
    # in silence for good - the same hole as a wrong single path, only quieter.
    missing = []
    checked = 0
    for entry_id, field, path in index_paths(idx):
        checked += 1
        if not os.path.exists(os.path.join(ROOT, path)):
            missing.append((entry_id, field, path))
    for entry_id, field, path in missing:
        print(f"WARN: INDEX.json names a file that does not exist: {path} "
              f"(entry {entry_id}, {field})")
    if check and (bad or missing):
        sys.exit(1)
    if check:
        print(f"{checked} path(s) checked in INDEX.json")
        print("INDEX.md and INDEX.ar.md match INDEX.json")


if __name__ == "__main__":
    main()
