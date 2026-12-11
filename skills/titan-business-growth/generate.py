#!/usr/bin/env python3
"""generate.py - turn a business brief into a marketing plan and the film plans that carry it.

    python3 skills/titan-business-growth/generate.py --brief brief.json --slug acme
    python3 skills/titan-business-growth/generate.py --brief brief.json --questions
    python3 skills/titan-business-growth/generate.py --brief brief.json --check
    python3 skills/titan-business-growth/generate.py --brief brief.json --film film7

What it writes, into build/plans/:
  <slug>.marketing.md    the plan a person reads, 5W + H with emoji signposts
  <slug>.marketing.json  the same facts, structured
  <film>.plan.json       one per video in the brief, written by build/plan.py itself

What it refuses, because the skill refuses them:
  a verified claim with no URL
  a price with no anchor
  a non-EGP price on an Egyptian business
  a cite id that is not a measured lesson in skills/rules.json
  a film whose source video is not in the measured library (build/plan.py refuses it too)
  a guarantee that is empty, and a roadmap with an empty phase

It never fills a gap with a number. A gap becomes one of at most five questions, each with a
suggested answer, printed by --questions and carried in the plan's "questions" block.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

import film_handoff

STUDIO = Path(__file__).resolve().parents[2]
SKILLS = STUDIO / "skills"
# The measured rule library. It lives beside the skill inside the studio, and can be pointed
# anywhere with TITAN_RULES or --rules, which is what lets this skill run outside the studio.
RULES = Path(os.environ.get("TITAN_RULES") or (SKILLS / "rules.json"))
PLANS = STUDIO / "build" / "plans"
PORTABLE_NOTE = ("rules.json not found: citation checks are skipped and every film gets a "
                 "portable brief instead of a gated plan")

LABELS = ("verified", "assumed", "hypothesis")
TIERS = ("entry", "core", "premium")
ROOTS = ("circumstance", "others", "self")
PHASES = ("d7", "d30", "d60", "d90")
REQUIRED_SKILLS = ("story-and-hook", "edit-and-rhythm")
MONEY = re.compile(r"(\d[\d,]*)\s*(EGP|جنيه|ج\.م|USD|\\$|SAR|ريال)", re.I)
PCT = re.compile(r"\d+\s*%")
MAX_QUESTIONS = 5


def get(d, path, default=None):
    cur = d
    for k in path.split("."):
        if not isinstance(cur, dict) or k not in cur:
            return default
        cur = cur[k]
    return cur


def money(amount, currency):
    if amount is None:
        return "missing"
    return f"{int(amount):,} {currency}"


class Brief:
    def __init__(self, path):
        self.path = path
        with open(path, "r", encoding="utf-8") as fh:
            self.d = json.load(fh)
        self.errors = []
        self.gaps = []
        self.library = self._library()

    def _library(self):
        if not RULES.is_file():
            return {"lessons": {}, "sources": set(), "version": "none", "sha": "none",
                    "portable": True}
        with open(RULES, "r", encoding="utf-8") as fh:
            lib = json.load(fh)
        lessons = {r["id"]: r for r in lib["rules"] if r.get("kind") == "lesson"}
        sources = {r.get("source") for r in lessons.values()}
        return {"lessons": lessons, "sources": sources, "version": lib.get("version"),
                "sha": lib.get("content_sha256"), "portable": False}

    # ---- validation -------------------------------------------------------
    def err(self, msg):
        self.errors.append(msg)

    def gap(self, key, question, suggestion):
        self.gaps.append({"key": key, "question": question, "suggestion": suggestion})

    def validate(self):
        d = self.d
        for field in ("business.name", "business.sells", "business.country",
                      "business.currency", "business.stage"):
            if not get(d, field):
                self.err(f"brief: missing {field}")
        stage = get(d, "business.stage")
        if stage and stage not in ("A", "B", "C", "D"):
            self.err(f"brief: business.stage must be A, B, C or D, got {stage!r}")
        for field in ("buyer.who", "buyer.problem", "buyer.do_instead"):
            if not get(d, field):
                self.err(f"brief: missing {field}")
        if not get(d, "bottleneck"):
            self.err("brief: missing bottleneck - one sentence, one bottleneck")

        self._check_evidence()
        self._check_offers()
        self._check_objections()
        self._check_hooks()
        self._check_platforms()
        self._check_roadmap()
        self._check_videos()
        self._collect_gaps()
        return not self.errors

    def _check_evidence(self):
        ev = self.d.get("evidence") or []
        if not ev:
            self.err("brief: evidence is empty - at least one labelled claim is needed "
                     "(a repo fact, a page you read, or the owner's own number as [assumed])")
        verified = 0
        for i, item in enumerate(ev, 1):
            label = item.get("label")
            claim = (item.get("claim") or "").strip()
            src = (item.get("source") or "").strip()
            if label not in LABELS:
                self.err(f"brief: evidence #{i} label must be one of {LABELS}, got {label!r}")
            if not claim:
                self.err(f"brief: evidence #{i} has no claim")
            if label == "verified":
                if not src.startswith("http"):
                    self.err(f"brief: evidence #{i} is labelled verified with no URL - "
                             f"downgrade it to assumed or supply the source")
                else:
                    verified += 1
        if ev and verified == 0:
            self.gap("verified-claim",
                     "Which single thing can you already show that worked?",
                     "one real job, one number you can point at, or one file - a URL is enough")

    def _check_offers(self):
        country = (get(self.d, "business.country") or "").upper()
        currency = get(self.d, "business.currency")
        if country in ("EG", "EGY", "EGYPT") and currency != "EGP":
            self.err(f"brief: Egyptian business must price in EGP, got {currency!r}")
        for tier in TIERS:
            o = get(self.d, f"offers.{tier}")
            if not isinstance(o, dict):
                self.err(f"brief: missing offers.{tier} - all three tiers are required")
                continue
            if not o.get("name"):
                self.err(f"brief: offers.{tier}.name is empty")
            price = o.get("price")
            if not isinstance(price, int) or price <= 0:
                self.err(f"brief: offers.{tier}.price must be a positive integer in "
                         f"{currency}, got {price!r}")
            if not (o.get("anchored_to") or "").strip():
                self.err(f"brief: offers.{tier}.anchored_to is empty - a price with no anchor "
                         f"is a number the buyer negotiates")
            if not (o.get("guarantee") or "").strip():
                self.err(f"brief: offers.{tier}.guarantee is empty - pick one the business "
                         f"can honour at capacity")
            if not o.get("deliverables"):
                self.err(f"brief: offers.{tier}.deliverables is empty")

    def _check_objections(self):
        objs = self.d.get("objections") or []
        if len(objs) < 3:
            self.err(f"brief: {len(objs)} objections, need at least 3 "
                     f"(too expensive, not now, I tried before are the usual three)")
        for i, o in enumerate(objs, 1):
            for field in ("said", "belief", "response"):
                if not (o.get(field) or "").strip():
                    self.err(f"brief: objection #{i} missing {field}")
            if o.get("root") not in ROOTS:
                self.err(f"brief: objection #{i} root must be one of {ROOTS}, got {o.get('root')!r}")

    def _check_hooks(self):
        hooks = self.d.get("hooks") or []
        if len(hooks) < 8:
            self.err(f"brief: {len(hooks)} hooks, need at least 8 to rank")
        for i, h in enumerate(hooks, 1):
            text = (h.get("text") or "").strip()
            if not text:
                self.err(f"brief: hook #{i} has no text")
            if not h.get("archetype"):
                self.err(f"brief: hook #{i} has no archetype")
            if (MONEY.search(text) or PCT.search(text)) and h.get("label") not in LABELS:
                self.err(f"brief: hook #{i} quotes a number with no label "
                         f"({text[:40]!r}) - label it verified, assumed or hypothesis")

    def _check_platforms(self):
        plats = self.d.get("platforms") or []
        if not plats:
            self.err("brief: platforms is empty - name the one channel to start with")
        for i, p in enumerate(plats, 1):
            for field in ("name", "format", "cadence", "route"):
                if not (p.get(field) or "").strip():
                    self.err(f"brief: platform #{i} missing {field}")

    def _check_roadmap(self):
        for ph in PHASES:
            if not (get(self.d, f"roadmap.{ph}") or []):
                self.err(f"brief: roadmap.{ph} is empty - all four phases are required")

    def _check_videos(self):
        videos = self.d.get("videos") or []
        if not videos:
            self.err("brief: videos is empty - the distribution layer ends in films, not ideas")
            return
        known = self.library["sources"]
        portable = self.library.get("portable")
        for i, v in enumerate(videos, 1):
            film = (v.get("film") or "").strip()
            if not film:
                self.err(f"brief: video #{i} has no film name")
            for field in ("idea", "hook"):
                if not (v.get(field) or "").strip():
                    self.err(f"brief: video #{i} ({film}) missing {field}")
            if len((v.get("what_is_ours") or "").strip()) < 15:
                self.err(f"brief: video #{i} ({film}) needs what_is_ours, one line naming what "
                         f"this film has that the source does not")
            sv = (v.get("source_video") or "").strip()
            if not re.fullmatch(r"[A-Za-z0-9_-]{11}", sv):
                self.err(f"brief: video #{i} ({film}) source_video must be an 11-character "
                         f"measured video id, got {sv!r}")
            elif portable:
                pass
            elif sv not in known:
                self.err(f"brief: video #{i} ({film}) source {sv} is not in the measured "
                         f"library - tear it down first, or use one of: "
                         f"{', '.join(sorted(x for x in known if x and len(x) == 11))}")
            if not re.search(r"\d", (v.get("source_views") or "")):
                self.err(f"brief: video #{i} ({film}) source_views needs a measured number")
            cite = v.get("cite") or []
            if portable:
                if not cite:
                    self.err(f"brief: video #{i} ({film}) cites no rules")
                continue
            unknown = [c for c in cite if c not in self.library["lessons"]]
            if unknown:
                self.err(f"brief: video #{i} ({film}) cites ids not in the library: {unknown}")
            skills = {self.library["lessons"][c]["skill"] for c in cite
                      if c in self.library["lessons"]}
            lack = [s for s in REQUIRED_SKILLS if s not in skills]
            if lack:
                self.err(f"brief: video #{i} ({film}) must cite at least one rule from "
                         f"{', '.join(lack)}")

    def _collect_gaps(self):
        if not get(self.d, "buyer.where_they_are"):
            self.gap("buyer.where_they_are",
                     "Where do these buyers already gather, and which two accounts do they follow?",
                     "one platform plus two account names")
        if not get(self.d, "numbers.delivery_cost"):
            self.gap("numbers.delivery_cost",
                     "What does one delivery cost you in cash and hours?",
                     "a number in EGP, even a rough one - it decides your floor price")
        if not (self.d.get("competitors") or []):
            self.gap("competitors",
                     "Which two competitors do you lose deals to, and what do they publish as a price?",
                     "two names; the plan will read their pages rather than guess")
        if not get(self.d, "numbers.capacity_per_month"):
            self.gap("numbers.capacity_per_month",
                     "How many of these can you deliver in a month without dropping quality?",
                     "a count - it sets the honest scarcity")
        if not get(self.d, "buyer.attempted"):
            self.gap("buyer.attempted",
                     "What have these buyers already tried that failed?",
                     "one or two attempts, in their words")
        self.gaps = self.gaps[:MAX_QUESTIONS]

    # ---- rendering --------------------------------------------------------
    def label_of(self, item):
        return f"[{item.get('label', 'assumed')}]"

    def render_markdown(self, slug):
        d = self.d
        name = get(d, "business.name", "the business")
        cur = get(d, "business.currency", "EGP")
        country = get(d, "business.country", "")
        lines = []
        a = lines.append

        a(f"# Marketing plan - {name}")
        a("")
        a(f"Generated by skills/titan-business-growth/generate.py from `{self.path}`.")
        a("")
        a("**Label legend.** Every factual claim carries one of these:")
        a("")
        a("```")
        a("[verified]    read from a source; the URL and the read date are on the line")
        a("[assumed]     a working number the owner gave, or a default standing in for one")
        a("[hypothesis]  a strategic bet; the plan says what would prove it")
        a("```")
        a("")
        a(f"Market: {country} - prices in {cur}. Framework output, not measurement: "
          f"no market size, competitor price or revenue projection appears here that was not read "
          f"from a source.")
        a("")

        # Who
        a("## 🎯 Who")
        a("")
        a(f"- **The buyer:** {get(d, 'buyer.who')}")
        a(f"- **Their job:** {get(d, 'buyer.job', 'missing')}")
        a(f"- **The problem in their words:** {get(d, 'buyer.problem')}")
        a(f"- **What they do instead today:** {get(d, 'buyer.do_instead')}")
        if get(d, "buyer.attempted"):
            a(f"- **Already tried:** {get(d, 'buyer.attempted')}")
        if get(d, "buyer.where_they_are"):
            a(f"- **Where they gather:** {', '.join(get(d, 'buyer.where_they_are'))}")
        a("")

        # What
        a("## 🧩 What - three tiers, and what each price is anchored to")
        a("")
        a("| tier | name | price | anchored to | guarantee |")
        a("| --- | --- | --- | --- | --- |")
        for tier in TIERS:
            o = get(d, f"offers.{tier}") or {}
            a(f"| {tier} | {o.get('name', 'missing')} | {money(o.get('price'), cur)} | "
              f"{o.get('anchored_to', 'missing')} | {o.get('guarantee', 'missing')} |")
        a("")
        for tier in TIERS:
            o = get(d, f"offers.{tier}") or {}
            a(f"**{tier.title()} - {o.get('name', '')}** ({money(o.get('price'), cur)})")
            a("")
            for item in o.get("deliverables") or []:
                a(f"- {item}")
            if o.get("not_included"):
                a(f"- _Not included:_ {o['not_included']}")
            if o.get("survives"):
                a(f"- _Built to survive:_ {o['survives']}")
            a("")

        # Why
        a("## ❓ Why")
        a("")
        a(f"- **The bottleneck, one sentence:** {get(d, 'bottleneck')}")
        if get(d, "moats"):
            a(f"- **Real moat:** {', '.join(get(d, 'moats'))}")
        a(f"- **Why this beats doing nothing:** {get(d, 'why_now', 'missing: the brief did not say')}")
        a("")
        comps = d.get("competitors") or []
        a("### Competitors, from their own pages")
        a("")
        if comps:
            a("| competitor | what they sell | published price | source | read on |")
            a("| --- | --- | --- | --- | --- |")
            for c in comps:
                a(f"| {c.get('name', '')} | {c.get('what', '')} | {c.get('price', '')} | "
                  f"{c.get('source', 'missing URL')} | {c.get('read_on', 'not recorded')} |")
        else:
            a("No verified competitor price in the brief. The plan therefore makes no price "
              "comparison; it anchors on the cost of the problem instead. Reading two competitor "
              "pages would replace this paragraph with a table.")
        a("")
        ev = d.get("evidence") or []
        if ev:
            a("### What the plan is allowed to assert")
            a("")
            for item in ev:
                src = item.get("source")
                tail = f" - {src}" if src else ""
                a(f"- {self.label_of(item)} {item.get('claim')}{tail}")
            a("")

        # Where
        a("## 📍 Where")
        a("")
        a("| platform | why the buyer is there | format | cadence | route to the sale |")
        a("| --- | --- | --- | --- | --- |")
        for p in d.get("platforms") or []:
            a(f"| {p.get('name')} | {p.get('why', '')} | {p.get('format')} | "
              f"{p.get('cadence')} | {p.get('route')} |")
        a("")
        if get(d, "route"):
            a(f"**The route, step by step:** {get(d, 'route')}")
            a("")

        # When
        a("## 🗓 When - 7 / 30 / 60 / 90")
        a("")
        for ph, label in zip(PHASES, ("Days 1-7 - the bottleneck only",
                                      "Days 8-30 - the system",
                                      "Days 31-60 - the proof and the price",
                                      "Days 61-90 - the repeat")):
            a(f"### {label}")
            a("")
            for item in get(d, f"roadmap.{ph}") or []:
                a(f"- {item}")
            a("")

        # How
        a("## ⚙️ How")
        a("")
        a("### The first three moves")
        a("")
        for i, item in enumerate((get(d, "first_moves") or [])[:3] or
                                 (get(d, "roadmap.d7") or [])[:3], 1):
            a(f"{i}. {item}")
        a("")
        hooks = sorted(d.get("hooks") or [], key=lambda h: h.get("rank", 99))
        a("### Hooks, ranked")
        a("")
        a("| # | hook | archetype | label |")
        a("| --- | --- | --- | --- |")
        for h in hooks:
            a(f"| {h.get('rank', '-')} | {h.get('text')} | {h.get('archetype')} | "
              f"{h.get('label') or 'no number quoted'} |")
        a("")
        a("### Objections and the words that answer them")
        a("")
        for o in d.get("objections") or []:
            a(f"**\"{o.get('said')}\"** - root: {o.get('root')}")
            a("")
            a(f"- belief underneath: {o.get('belief')}")
            if o.get("reframe"):
                a(f"- reframe: {o.get('reframe')}")
            a(f"- reply: {o.get('response')}")
            a("")

        # Video plan
        a("### The video plan")
        a("")
        a("| film | platform | angle | hook | measured source | cites | plan file |")
        a("| --- | --- | --- | --- | --- | --- | --- |")
        for v in d.get("videos") or []:
            film = v.get("film")
            planned = "build/plans/%s.plan.json" % film if not self.library.get("portable") \
                else "build/plans/%s.filmbrief.json" % film
            a(f"| {film} | {v.get('platform', '')} | {v.get('angle', '')} | {v.get('hook')} | "
              f"{v.get('source_video')}, {v.get('source_views')} | {', '.join(v.get('cite') or [])} | "
              f"{planned} |")
        a("")
        if self.library.get("portable"):
            a("No rule library was available, so these are portable film briefs: a measured "
              "source and a cite list, not a gated plan. Point `--rules` at a rules.json and "
              "re-run to have a pipeline write and gate them.")
        else:
            a("Each row is a film `build/plan.py` has already accepted: a measured source, a "
              "cite list from the library, and one line naming what is ours. `gate.py` refuses "
              "a render whose plan cites a different library version.")
        a("")

        # Decisions
        a("## 🧠 The three decisions")
        a("")
        decisions = d.get("decisions") or []
        if decisions:
            for i, item in enumerate(decisions[:3], 1):
                a(f"{i}. {item}")
        else:
            core = get(d, "offers.core") or {}
            a(f"1. **Which tier is the offer.** Recommend {core.get('name')} at "
              f"{money(core.get('price'), cur)}: the entry tier trains buyers to expect piecework, "
              f"the premium tier is capacity-limited.")
            a("2. **Which channel for 90 days.** The one in 📍, and no second one until it has "
              "produced a conversation that reached a price.")
            a("3. **Whether to raise the price now or after proof.** After three documented cases, "
              "with the founding price written as a deadline that exists.")
        a("")

        # Questions
        a("## 🚧 What is still open")
        a("")
        if self.gaps:
            for i, g in enumerate(self.gaps, 1):
                a(f"{i}. {g['question']} _Suggested: {g['suggestion']}_")
        else:
            a("Nothing the plan needs is missing from the brief.")
        a("")
        missing = d.get("missing") or []
        if missing:
            a(f"Named as missing and not filled with a guess: {', '.join(missing)}.")
            a("")

        # Sources
        a("## 🔍 Sources")
        a("")
        sources = [(e.get("claim"), e.get("source")) for e in (d.get("evidence") or [])
                   if e.get("label") == "verified" and e.get("source")]
        sources += [(f"competitor price - {c.get('name')}", c.get("source"))
                    for c in comps if (c.get("source") or "").startswith("http")]
        if sources:
            for claim, url in sources:
                a(f"- {claim} - {url}")
        else:
            a("No verified external source in this brief. Every claim in the plan is assumed or "
              "hypothesis, and the plan says so rather than dressing a guess as evidence.")
        a("")
        a("---")
        a("")
        if self.library.get("portable"):
            a("Library: none. This plan ran without a measured rule library, so no film here "
              "cites a measured rule and the video plan is a brief, not a gated plan.")
        else:
            a(f"Library: rules.json v{self.library['version']}, "
              f"content sha256 {str(self.library['sha'])[:12]}, "
              f"{len(self.library['lessons'])} measured lessons.")
        return "\n".join(lines) + "\n"

    def render_json(self, slug, film_plans):
        d = self.d
        cur = get(d, "business.currency", "EGP")
        return {
            "slug": slug,
            "generated_by": "skills/titan-business-growth/generate.py",
            "brief": str(self.path),
            "business": {"name": get(d, "business.name"),
                         "sells": get(d, "business.sells"),
                         "country": get(d, "business.country"),
                         "currency": cur,
                         "stage": get(d, "business.stage")},
            "buyer": d.get("buyer") or {},
            "bottleneck": get(d, "bottleneck"),
            "offers": [dict(get(d, f"offers.{t}") or {}, tier=t) for t in TIERS],
            "objections": d.get("objections") or [],
            "hooks": sorted(d.get("hooks") or [], key=lambda h: h.get("rank", 99)),
            "platforms": d.get("platforms") or [],
            "roadmap": d.get("roadmap") or {},
            "videos": film_plans,
            "evidence": d.get("evidence") or [],
            "questions": self.gaps,
            "missing": d.get("missing") or [],
            "library": {"version": self.library["version"],
                        "content_sha256": self.library["sha"],
                        "lessons": len(self.library["lessons"])},
        }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True, help="path to the brief JSON")
    ap.add_argument("--slug", default="", help="output name; default is the brief's file stem")
    ap.add_argument("--film", default="", help="studio handoff: name the marketing plan after this film")
    ap.add_argument("--questions", action="store_true", help="print the open questions and stop")
    ap.add_argument("--check", action="store_true", help="validate the brief and stop")
    ap.add_argument("--out", default=str(PLANS))
    ap.add_argument("--rules", default="", help="path to a rules.json (default: the studio's)")
    ap.add_argument("--planner", default="",
                    help="film planner that accepts the documented command line (default: "
                         "build/plan.py when it exists)")
    ap.add_argument("--no-planner", action="store_true",
                    help="write portable film briefs instead of calling a planner")
    a = ap.parse_args()

    global RULES
    if a.rules:
        RULES = Path(a.rules)

    brief = Brief(a.brief)
    ok = brief.validate()
    slug = a.film or a.slug or Path(a.brief).stem.replace(".brief", "")

    if a.questions:
        if brief.gaps:
            print(f"{len(brief.gaps)} question(s) the brief did not answer:")
            for i, g in enumerate(brief.gaps, 1):
                print(f"  {i}. {g['question']}")
                print(f"     suggested: {g['suggestion']}")
        else:
            print("no open questions: the brief answers everything the plan needs")
        if brief.errors:
            print(f"\nbut the brief also has {len(brief.errors)} defect(s):")
            for e in brief.errors:
                print(f"  - {e}")
        return 0 if ok else 1

    if not ok:
        print(f"generate: refused, {len(brief.errors)} defect(s) in the brief:", file=sys.stderr)
        for e in brief.errors:
            print(f"  - {e}", file=sys.stderr)
        if brief.gaps:
            print("questions the brief left open:", file=sys.stderr)
            for g in brief.gaps:
                print(f"  - {g['question']} (suggested: {g['suggestion']})", file=sys.stderr)
        return 1

    if a.check:
        print(f"generate: brief is valid ({Path(a.brief)})")
        for g in brief.gaps:
            print(f"  open: {g['question']}")
        return 0

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    planner = film_handoff.resolve_planner(a.planner or None, a.no_planner)
    if planner is None:
        print(f"generate: note - {PORTABLE_NOTE}")
    film_plans = film_handoff.plan_films(brief.d.get("videos") or [], out, planner)

    md_path = out / f"{slug}.marketing.md"
    js_path = out / f"{slug}.marketing.json"
    md_path.write_text(brief.render_markdown(slug), encoding="utf-8")
    js_path.write_text(json.dumps(brief.render_json(slug, film_plans), ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8")

    print(f"marketing plan  {md_path}")
    print(f"structured      {js_path}")
    print(f"films           {', '.join(p['film'] for p in film_plans)}")
    print(f"open questions  {len(brief.gaps)}")
    for g in brief.gaps:
        print(f"  - {g['question']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
