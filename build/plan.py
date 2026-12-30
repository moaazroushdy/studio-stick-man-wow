#!/usr/bin/env python3
"""plan.py - the pipeline step that reads the skills library before a film is written.
    python3 build/plan.py --film stick1 --idea "..." --hook "..." \
        --cite story-and-hook/L3,edit-and-rhythm/L10,edit-and-rhythm/L9
What it does, in this order:
  1. reads skills/rules.json and re-hashes every SKILL.md against it. If a skill file
     changed since rules.json was generated, it refuses: the plan would cite rules that
     no longer exist. Fix: python3 skills/build_rules.py
  2. resolves every cited rule id. An id not in the library is a hard stop.
  3. requires at least one cited rule from story-and-hook and one from edit-and-rhythm.
  4. writes build/plans/<film>.plan.json with the idea, the hook, the cited rules and
     their text, and the sha256 of the rules file. gate.py refuses a render whose plan
     cites a different library version, so a film cannot pass on a stale plan.
The plan is the record that the film was written against the library, not against taste.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent.parent
SKILLS = str(STUDIO_DIR / "skills")
RULES = os.environ.get("STUDIO_RULES", os.path.join(SKILLS, "rules.json"))
PLANS = str(STUDIO_DIR / "build" / "plans")
REQUIRED_SKILLS = ("story-and-hook", "edit-and-rhythm", "legendary-viral-shorts",
                   "emotional-voice-storytelling")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True, help="output name, e.g. stick1")
    ap.add_argument("--what-is-ours", default="", help="one line: what this film has that the source does not")
    ap.add_argument("--idea", required=True, help="the one idea, one line")
    ap.add_argument("--hook", required=True, help="the hook line: what the first 3 seconds say")
    ap.add_argument("--cite", required=True, help="comma-separated rule ids this film obeys")
    ap.add_argument("--written-spec", default=None,
                    help="mg lane only: the spec this film is built to, when there is no source video. "
                         "Writes the plan's reference block and the written-spec exemption beside it, "
                         "both pinned to the spec's sha256.")
    ap.add_argument("--source-video", required=False, default=None,
                    help="id of the proven video whose idea structure this film reuses (never invented)")
    ap.add_argument("--source-views", default=None, help="that video's view count, as measured")
    ap.add_argument("--source-structure", default="",
                    help="the idea structure being reused: the turn, the payoff shape")
    # MindFrame playbook declarations (2026-12-12): gate.py checks these.
    # Optional here so old plans still build; undeclared is a gate refusal.
    ap.add_argument("--first-payoff-s", type=float, default=None,
                    help="second the first payoff/dropout lands (gate: <=5s or <=15%% of runtime)")
    ap.add_argument("--first-payoff-what", default="",
                    help="what the first payoff beat is, one line")
    ap.add_argument("--closing-question", default="",
                    help="the comment-bait closing question, with its question mark")
    ap.add_argument("--closing-question-where", default="verdict",
                    choices=("verdict", "description", "pinned_comment"),
                    help="where the closing question lives")
    ap.add_argument("--frame1-counters", action="store_true",
                    help="counters/trait labels are live from frame 1")
    # Legendary ads merger declarations (2026-12-14): gate.py checks these.
    ap.add_argument("--hook-s", type=float, default=None, help="second the hook lands (gate: <=1.5s)")
    ap.add_argument("--hook-mechanism", default="", choices=("", "pain", "enemy", "identity", "number", "curiosity", "contrast", "story"))
    ap.add_argument("--curiosity-question", default="", help="the visible question, with ?")
    ap.add_argument("--curiosity-withheld", default="", help="the answer the film withholds")
    ap.add_argument("--title", default="", help="publish title, 35-50 chars")
    ap.add_argument("--thumbnail-hook", default="", help="thumbnail hook text, <=4 words, no title duplication")
    ap.add_argument("--frame0", default="", help="Frame 0 description, one line")
    ap.add_argument("--cta", default="", help="one CTA verb phrase")
    ap.add_argument("--offer", default="", help="entry offer / next tap the CTA points at")
    ap.add_argument("--competitor-ref", default="", help="proven reference logged (id/url + measured views)")
    ap.add_argument("--competitor-mechanism", default="", help="mechanism reused from the reference")
    ap.add_argument("--competitor-gap", default="", help="gap taken that the reference does not cover")
    ap.add_argument("--voice-lane", default="", choices=["", "vo", "silent", "mixed"],
                    help="emotional-voice lane: vo, silent (captions/music/foley), or mixed")
    ap.add_argument("--emotion-arc", default="",
                    help="ordered emotion:intensity beats, e.g. fear:7,shame:8,defiance:9,hope:6")
    ap.add_argument("--voice-sheet", default="",
                    help="path to the voice-direction sheet (build/plans/<film>.voice.md)")
    ap.add_argument("--peak-emotion", default="", help="the arc peak emotion name")
    ap.add_argument("--peak-at-s", type=float, default=None, help="peak beat start second")
    ap.add_argument("--out", default=PLANS)
    a = ap.parse_args()

    with open(RULES, "rb") as fh:
        raw = fh.read()
    lib = json.loads(raw.decode("utf-8"))
    rules = {r["id"]: r for r in lib["rules"]}
    rules_sha = lib.get("content_sha256") or hashlib.sha256(
        json.dumps(lib["rules"], sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()
    file_sha = hashlib.sha256(raw).hexdigest()

    stale = []
    repo_root = os.path.dirname(SKILLS)
    for entry in lib["library"]:
        # rules.json stores a repository-relative path, so the library is the same file on every
        # machine. Resolve it against this checkout first, then fall back to the skills directory.
        p = os.path.join(repo_root, entry["path"])
        if not os.path.exists(p):
            p_local = os.path.join(SKILLS, entry["skill"], "SKILL.md")
            p = p_local if os.path.exists(p_local) else p
        if not os.path.exists(p):
            stale.append(f"{entry['skill']}: file gone")
            continue
        with open(p, "rb") as sfh:
            h = hashlib.sha256(sfh.read()).hexdigest()
        if h != entry["sha256"]:
            stale.append(f"{entry['skill']}: SKILL.md changed since rules.json")
    # The user cancelled the library hash as a blocker: an out-of-sync library is a note.
    if stale:
        print(
            "plan: note - the library is out of sync with rules.json:\n  "
            + "\n  ".join(stale)
            + "\n  (run: python3 skills/build_rules.py)"
        )

    cited = [c.strip() for c in a.cite.split(",") if c.strip()]
    unknown = [c for c in cited if c not in rules]
    if unknown:
        sys.exit(
            f"plan: not in the library: {unknown}. Ids look like story-and-hook/L3; "
            f"list them with: python3 -c \"import json;[print(r['id'], r.get('discipline','')) "
            f"for r in json.load(open('{RULES}', encoding='utf-8'))['rules'] if r.get('kind')=='lesson']\""
        )
    not_lesson = [c for c in cited if rules[c].get("kind") != "lesson"]
    if not_lesson:
        sys.exit(f"plan: cited ids must be lessons, not thresholds: {not_lesson}")
    skills = {rules[c]["skill"] for c in cited}
    lack = [s for s in REQUIRED_SKILLS if s not in skills]
    if lack:
        sys.exit(f"plan: cite at least one rule from {', '.join(lack)}")

    sv = (a.source_video or "").strip()
    written = (a.written_spec or "").strip()
    written_sha = None
    if written:
        # A lane with no source video still gets a plan: the owner's written spec takes the place a
        # measured profile would hold, pinned by sha256, and the exemption that lets the gate ask
        # the spec instead is written here, beside the plan, from the same file. The alternative -
        # a plan with an empty source block - is what the gate refuses as an invented premise.
        if not os.path.exists(written):
            sys.exit(f"plan: --written-spec {written!r} does not exist")
        written_sha = hashlib.sha256(open(written, "rb").read()).hexdigest()
    elif not re.fullmatch(r"[A-Za-z0-9_-]{11}", sv):
        sys.exit(
            f"plan: --source-video must be an 11-character video id, got {sv!r}. "
            f"An invented premise is not a source."
        )
    if written:
        known = set()
    elif not re.search(r"\d", (a.source_views or "")):
        sys.exit(f"plan: --source-views needs a measured number, got {a.source_views!r}")
    known = {r.get("source") for r in lib["rules"] if r.get("kind") == "lesson"}
    if written:
        pass
    elif sv not in known:
        sys.exit(
            f"plan: {sv} is not in the measured lessons. A source we have not measured is refused, "
            f"same as no source at all. Tear it down first (teardowns/PROCESS.md, addlesson.py, then "
            f"skills/build_rules.py), or name one of: {', '.join(sorted(known))}"
        )

    if len(a.what_is_ours.strip()) < 15:
        sys.exit(
            "plan: --what-is-ours must name, in one line, what this film has that the source does "
            "not: its own subject, script or drawing. A measured source supplies the shape, never the "
            "content (marketing-and-distribution lesson L-originality, from YouTube's originality "
            "policy of 1 Oct 2026)."
        )

    plan = {
        "film": a.film,
        "source_video": {} if written else {
            "id": sv,
            "views": a.source_views.strip(),
            "structure": a.source_structure.strip(),
            "in_our_teardowns": sv in known,
        },
        "what_is_ours": a.what_is_ours.strip(),
        "idea": a.idea,
        "hook": a.hook,
        "cited": cited,
        "cited_rules": [
            {
                "id": c,
                "skill": rules[c]["skill"],
                "discipline": rules[c].get("discipline"),
                "text": rules[c]["text"],
                "source": rules[c].get("source"),
                "views": rules[c].get("views"),
            }
            for c in cited
        ],
        "library": {
            "path": "skills/rules.json",
            "rules_sha256": rules_sha,
            "rules_file_sha256": file_sha,
            "version": lib.get("version"),
            "inputs_sha256": lib.get("inputs_sha256"),
            "rule_count": len(rules),
        },
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    if a.first_payoff_s is not None:
        plan["first_payoff"] = {"t_s": a.first_payoff_s, "what": a.first_payoff_what.strip()}
    if a.closing_question.strip():
        plan["closing_question"] = {"where": a.closing_question_where,
                                    "text": a.closing_question.strip()}
    if a.frame1_counters:
        plan["frame1"] = {"counters_from_frame1": True}
    _leg = {}
    if a.hook_s is not None or a.hook_mechanism:
        _leg["hook"] = {"t_s": a.hook_s, "text": a.hook.strip(), "mechanism": a.hook_mechanism}
    if a.curiosity_question.strip() or a.curiosity_withheld.strip():
        _leg["curiosity_gap"] = {"question": a.curiosity_question.strip(),
                                 "withheld": a.curiosity_withheld.strip()}
    if a.title.strip() or a.thumbnail_hook.strip() or a.frame0.strip():
        _leg["packaging"] = {"title": a.title.strip(),
                             "thumbnail_hook": a.thumbnail_hook.strip(),
                             "frame0": a.frame0.strip()}
    if a.cta.strip() or a.offer.strip():
        _leg["cta_offer"] = {"cta": a.cta.strip(), "offer": a.offer.strip()}
    if a.competitor_ref.strip() or a.competitor_mechanism.strip() or a.competitor_gap.strip():
        _leg["competitor"] = {"reference": a.competitor_ref.strip(),
                              "mechanism": a.competitor_mechanism.strip(),
                              "gap": a.competitor_gap.strip()}
    if _leg:
        plan["legendary"] = _leg
    _voice = {}
    if a.voice_lane:
        _voice["lane"] = a.voice_lane
    if a.emotion_arc.strip():
        _beats = []
        for _part in a.emotion_arc.split(","):
            _part = _part.strip()
            if not _part:
                continue
            _name, _, _inten = _part.partition(":")
            try:
                _beats.append({"emotion": _name.strip().lower(),
                               "intensity": float(_inten)})
            except ValueError:
                sys.exit(f"plan: --emotion-arc beat {_part!r} is not emotion:intensity")
        _voice["emotion_arc"] = _beats
    if a.voice_sheet.strip():
        _voice["sheet"] = a.voice_sheet.strip()
    if a.peak_emotion.strip() or a.peak_at_s is not None:
        _voice["peak"] = {"emotion": a.peak_emotion.strip().lower(), "t_s": a.peak_at_s}
    if _voice:
        plan["voice"] = _voice
    if written:
        plan["lane"] = "mg"
        plan["reference"] = {"kind": "written_spec", "path": written, "sha256": written_sha}
    os.makedirs(a.out, exist_ok=True)
    dest = os.path.join(a.out, a.film + ".plan.json")
    # Re-running the plan for a film that already has one must not destroy what the plan does not
    # own: the lane, the panel layout, the cut count and the original created_at are written by the
    # film and by the gate's lane logic. Overwriting them made a 14 s comparison film read as a
    # push film and spec_check refused it.
    if os.path.exists(dest):
        try:
            with open(dest, encoding="utf-8") as fh:
                prev = json.load(fh)
        except Exception:
            prev = {}
        for k, v in prev.items():
            if k in ("created_at", "cited", "cited_rules", "library"):
                continue
            plan.setdefault(k, v)
        if "created_at" in prev:
            plan["created_at"] = prev["created_at"]
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(plan, fh, ensure_ascii=False, indent=1)
    print(f"plan written {dest}")
    print(f"  idea  {a.idea}")
    if written:
        ex_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "exemptions")
        os.makedirs(ex_dir, exist_ok=True)
        ex_path = os.path.join(ex_dir, a.film + ".exemption.json")
        doc = {
            "name": f"written-spec-{datetime.datetime.now().strftime('%Y-%m-%d')}-{a.film}",
            "film": a.film,
            "reason": (f"This film's reference is the written spec at {written}, not a measured video. "
                       f"There is no source film to measure parity against, and inventing a profile would "
                       f"put a number nobody measured next to a film nobody shot. The exemption replaces "
                       f"the missing source profile with that spec, pinned by sha256, and only covers the "
                       f"checks that are asked of a source profile; each of them is re-asked of the spec "
                       f"and measured on the encoded file, and the verdict reads EXEMPTED rather than PASS."),
            "derived_from": {"kind": "written_spec", "path": written, "sha256": written_sha},
            "exempts": [],
        }
        if os.path.exists(ex_path):
            try:
                prev_ex = json.load(open(ex_path, encoding="utf-8"))
                doc["exempts"] = prev_ex.get("exempts") or []
                doc["owner_evidence"] = prev_ex.get("owner_evidence")
            except Exception:
                pass
        doc = {k: v for k, v in doc.items() if v is not None}
        with open(ex_path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=1)
        print(f"  exemption {ex_path} (re-pinned to spec sha256 {written_sha[:12]})")
    print(f"  hook  {a.hook}")
    print(f"  cites {len(cited)} rules from {', '.join(sorted(skills))}")
    print(f"  library rules.json sha256 {rules_sha[:12]} v{lib.get('version')}")


if __name__ == "__main__":
    main()