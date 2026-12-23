#!/usr/bin/env python3
"""hillclimb.py - climb one stage of the film pipeline against a frozen, measurable objective.

    python3 skills/hill-climbing/hillclimb.py freeze --stage idea --brief build/hills/road-film/brief.json
    python3 skills/hill-climbing/hillclimb.py round  --stage idea --candidates build/hills/road-film/cand/*.json
    python3 skills/hill-climbing/hillclimb.py step   --stage idea --candidate <file> --change "one bounded change"
    python3 skills/hill-climbing/hillclimb.py report --stage idea
    python3 skills/hill-climbing/hillclimb.py verify --stage idea
    python3 skills/hill-climbing/hillclimb.py selftest --stage idea

What this is: the search half of a gate. A gate measures an artifact once and refuses it. This
generates N artifacts, measures all of them with the same ruler, keeps the best, then changes one
thing at a time and keeps a change only when the number strictly goes up. The ruler is frozen with a
sha256 before the first candidate is scored, so the loop cannot move the hill it is climbing.

Exit codes: 0 pass, 1 refused, 2 cannot check.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

def _repo_root(start):
    """Walk up to the directory that holds skills/ and INDEX.json, so the harness runs from
    skills/hill-climbing/ or skills/bounded-hill-climbing/harness/ without a path edit."""
    for d in [start, *start.parents]:
        if (d / "skills").is_dir() and (d / "INDEX.json").exists():
            return d
    raise SystemExit(f"hillclimb.py: no repo root above {start}")


SKILL_DIR = Path(__file__).resolve().parent
ROOT = _repo_root(SKILL_DIR)
# rubrics sit beside the harness in skills/bounded-hill-climbing/rubrics/, or beside SKILL.md in
# skills/hill-climbing/rubrics/ - both layouts are supported so the same file runs in either repo.
RUBRICS = next((d for d in (SKILL_DIR / "rubrics", SKILL_DIR.parent / "rubrics") if d.is_dir()),
               SKILL_DIR / "rubrics")
HILLS = ROOT / "build" / "hills"


def die(code, msg):
    print(msg)
    sys.exit(code)


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


SKILL_ROOTS = ("skills", "docs", "agents")
_SKILL_NAMES = {}


def skill_names(root):
    """Every skill name in a repo, from any directory holding a SKILL.md under the three roots.

    A rule id is `<skill>/L<n>`, so resolving it means knowing the skill exists somewhere, not
    that it sits in skills/: newer skills are written into docs/ and agents/.
    """
    key = str(root)
    if key not in _SKILL_NAMES:
        names = set()
        for r in SKILL_ROOTS:
            base = Path(key) / r
            if base.is_dir():
                names.update(p.parent.name for p in base.rglob("SKILL.md"))
        _SKILL_NAMES[key] = names
    return _SKILL_NAMES[key]


def get(obj, path):
    """Dotted path read. A trailing [] means the value must be a list; missing returns None."""
    cur = obj
    for part in path.split("."):
        if part.endswith("[]"):
            part = part[:-2]
            cur = cur.get(part) if isinstance(cur, dict) else None
            if not isinstance(cur, list):
                return None
            continue
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def words(text):
    return [w for w in re.split(r"\s+", str(text).strip()) if w]


def check_one(check, cand, brief):
    """Return (ok, detail). A machine check is a hard gate: a failed one makes the candidate ineligible."""
    t, spec = check["type"], check.get("spec", {})
    path = spec.get("path")
    val = get(cand, path) if path else None
    if t == "brief_match":
        want = brief.get("id")
        ok = cand.get("brief") == want
        return ok, f"brief {cand.get('brief')!r} == {want!r}"
    if t == "nonempty":
        ok = bool(val) if not isinstance(val, str) else bool(val.strip())
        return ok, f"{path} {'set' if ok else 'empty'}"
    if t == "keys":
        ok = isinstance(val, dict) and all(str(val.get(k, "")).strip() for k in spec["keys"])
        missing = [k for k in spec["keys"] if not isinstance(val, dict) or not str(val.get(k, "")).strip()]
        return ok, f"{path} missing {missing}" if missing else f"{path} has {len(spec['keys'])} fields"
    if t == "word_max":
        n = len(words(val))
        return n <= spec["max"], f"{path} {n} words (max {spec['max']})"
    if t == "word_min":
        n = len(words(val))
        return n >= spec["min"], f"{path} {n} words (min {spec['min']})"
    if t == "count_max":
        try:
            n = int(val)
        except (TypeError, ValueError):
            return False, f"{path} is not a number"
        return n <= spec["max"], f"{path} {n} (max {spec['max']})"
    if t == "range":
        try:
            n = float(val)
        except (TypeError, ValueError):
            return False, f"{path} is not a number"
        lo, hi = spec.get("min", float("-inf")), spec.get("max", float("inf"))
        return lo <= n <= hi, f"{path} {n} in [{lo}, {hi}]"
    if t == "enum":
        return val in spec["allowed"], f"{path} {val!r} in allowed list"
    if t == "regex_all":
        if not isinstance(val, list) or not val:
            return False, f"{path} is not a non-empty list"
        bad = [v for v in val if not re.match(spec["pattern"], str(v))]
        return not bad, f"{path} {len(val)} ids, bad {bad[:3]}" if bad else f"{path} {len(val)} ids match"
    if t == "resolves":
        if not isinstance(val, list) or not val:
            return False, f"{path} is not a non-empty list"
        missing = []
        for rid in val:
            skill = str(rid).split("/")[0]
            if skill not in skill_names(ROOT):
                missing.append(rid)
        return not missing, f"{path} unresolved {missing[:3]}" if missing else f"{path} all {len(val)} ids resolve to a skill"
    if t == "numbers_sourced":
        sources = cand.get(spec.get("sources_path", "numbers")) or {}
        text = " ".join(str(get(cand, p) or "") for p in spec["paths"])
        nums = re.findall(r"\d[\d,.]*", text)
        if not nums:
            return True, "no numbers in the text"
        bad = [n for n in nums if n.strip(",.") not in {str(k).strip(",.") for k in sources}]
        return not bad, f"unsourced numbers {bad[:4]}" if bad else f"{len(nums)} numbers all sourced"
    if t == "distinct":
        a, b = get(cand, spec["a"]), get(cand, spec["b"])
        ok = bool(a) and bool(b) and str(a).strip().lower() != str(b).strip().lower()
        return ok, f"{spec['a']} differs from {spec['b']}"
    return False, f"unknown check type {t!r}"


def load_judge(cand_path, rubric):
    """Anchored scores supplied beside the candidate. Fail closed: every criterion needs a score and a reason."""
    side = Path(str(cand_path) + ".judge.json")
    if not side.exists():
        return None, f"{side.name} is missing (every criterion needs an anchored score and a one-line reason)"
    data = json.loads(side.read_text(encoding="utf-8"))
    scores = data.get("scores") or {}
    out, missing = {}, []
    for c in rubric["criteria"]:
        s = scores.get(c["id"])
        if not isinstance(s, dict) or not isinstance(s.get("score"), int) or not str(s.get("why", "")).strip():
            missing.append(c["id"])
        else:
            out[c["id"]] = {"score": max(0, min(2, s["score"])), "why": str(s["why"]).strip()}
    if missing:
        return None, f"judge sidecar missing score or reason for {missing}"
    return out, None


def score_candidate(hill, cand_path):
    rubric = hill["rubric"]
    cand = json.loads(Path(cand_path).read_text(encoding="utf-8"))
    brief = json.loads((ROOT / hill["brief"]).read_text(encoding="utf-8"))
    checks = []
    for chk in rubric.get("checks", []):
        ok, detail = check_one(chk, cand, brief)
        checks.append({"id": chk["id"], "ok": ok, "detail": detail})
    judge, err = load_judge(cand_path, rubric)
    total = None
    if judge is not None:
        total = round(sum(c["weight"] * judge[c["id"]]["score"] / 2.0 for c in rubric["criteria"]), 1)
    eligible = all(c["ok"] for c in checks) and judge is not None
    return {
        "candidate": str(Path(cand_path).name),
        "eligible": eligible,
        "total": total if eligible else None,
        "checks": checks,
        "judge": judge,
        "judge_error": err,
        "max": sum(c["weight"] for c in rubric["criteria"]),
    }


def resolve_hill(film, stage):
    """build/hills/<film>/<stage>/hill.json - one hill per film per stage.

    Three films a day means three idea hills, and a climb for one film must never be scored against
    another film's ruler. With one hill for the stage the film is inferred; with several, --film names it.
    """
    if film:
        d = HILLS / film / stage
        if not (d / "hill.json").exists():
            die(2, f"no frozen hill at {d} - run: freeze --stage {stage} --brief build/hills/{film}/brief.json")
        return d
    found = sorted(HILLS.glob(f"*/{stage}/hill.json"))
    if not found:
        die(2, f"no frozen hill for stage {stage!r} - run: freeze --stage {stage} --brief <brief.json>")
    if len(found) > 1:
        die(2, f"stage {stage!r} has hills for {[p.parent.parent.name for p in found]} - pass --film <name>")
    return found[0].parent


def load_hill(args):
    d = resolve_hill(getattr(args, "film", None), args.stage)
    return d, json.loads((d / "hill.json").read_text(encoding="utf-8"))


def cmd_freeze(args):
    stage = args.stage
    rubric_file = RUBRICS / f"{stage}.json"
    if not rubric_file.exists():
        die(2, f"no rubric at {rubric_file}")
    brief = Path(args.brief)
    if not brief.exists():
        die(2, f"no brief at {brief}")
    film = args.film or brief.parent.name
    d = HILLS / film / stage
    d.mkdir(parents=True, exist_ok=True)
    if (d / "hill.json").exists() and not args.force:
        die(1, f"hill already frozen at {d/'hill.json'} - a frozen ruler is not re-cut. Use --force to record a new version.")
    prev = []
    if (d / "hill.json").exists():
        prev = json.loads((d / "hill.json")).get("supersedes", []) + [sha256_file(d / "hill.json")]
    rubric = json.loads(rubric_file.read_text(encoding="utf-8"))
    hill = {
        "stage": stage,
        "brief": str(brief.relative_to(ROOT)) if brief.is_absolute() else str(brief),
        "brief_sha256": sha256_file(brief),
        "rubric_file": str(rubric_file.relative_to(ROOT)),
        "rubric_sha256": sha256_file(rubric_file),
        "frozen_at": now(),
        "supersedes": prev,
        "rubric": rubric,
    }
    (d / "hill.json").write_text(json.dumps(hill, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"frozen: {d/'hill.json'}")
    print(f"  film    {film}")
    print(f"  stage   {stage}")
    print(f"  brief   {hill['brief']} sha256 {hill['brief_sha256'][:12]}")
    print(f"  rubric  {hill['rubric_file']} sha256 {hill['rubric_sha256'][:12]}")
    print(f"  scale   0-{sum(c['weight'] for c in rubric['criteria'])} over {len(rubric['criteria'])} criteria, "
          f"{len(rubric.get('checks', []))} hard checks")
    return 0


def cmd_verify(args):
    d, hill = load_hill(args)
    problems = []
    if sha256_file(ROOT / hill["rubric_file"]) != hill["rubric_sha256"]:
        problems.append(f"{hill['rubric_file']} changed since it was frozen - the ruler moved")
    if sha256_file(ROOT / hill["brief"]) != hill["brief_sha256"]:
        problems.append(f"{hill['brief']} changed since it was frozen - the brief moved")
    if problems:
        for p in problems:
            print("FAIL " + p)
        return 1
    print(f"ok: rubric and brief are byte-identical to the frozen versions (rubric {hill['rubric_sha256'][:12]})")
    return 0


def cmd_score(args):
    d, hill = load_hill(args)
    res = score_candidate(hill, args.candidate)
    print(json.dumps(res, indent=1, ensure_ascii=False))
    return 0 if res["eligible"] else 1


def cmd_round(args):
    d, hill = load_hill(args)
    # a judge sidecar is not a candidate: it is the anchored scores beside one
    files = [c for c in args.candidates if not str(c).endswith(".judge.json")]
    skipped = [c for c in args.candidates if str(c).endswith(".judge.json")]
    if skipped:
        print(f"note: ignored {len(skipped)} judge sidecar(s) matched by the glob")
    if not files:
        die(2, "no candidates after dropping judge sidecars")
    args.candidates = files
    results = [score_candidate(hill, c) for c in args.candidates]
    ranked = sorted(results, key=lambda r: (r["total"] is not None, r["total"] or -1), reverse=True)
    rounds = d / "rounds"
    rounds.mkdir(exist_ok=True)
    n = len(list(rounds.glob("round-*.json"))) + 1
    payload = {"round": n, "at": now(), "rubric_sha256": hill["rubric_sha256"], "results": results,
               "winner": ranked[0]["candidate"] if ranked and ranked[0]["total"] is not None else None}
    (rounds / f"round-{n:02d}.json").write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"round {n}: {len(results)} candidates, rubric {hill['rubric_sha256'][:12]}")
    print(f"{'candidate':34s} {'total':>6s}  {'elig':>4s}  failing hard checks")
    for r in ranked:
        fails = [c["id"] for c in r["checks"] if not c["ok"]]
        print(f"{r['candidate'][:34]:34s} {('-' if r['total'] is None else r['total']):>6}  "
              f"{('yes' if r['eligible'] else 'no'):>4s}  {', '.join(fails)[:70]}")
    if payload["winner"]:
        win = ranked[0]
        (d / "incumbent.json").write_text(json.dumps(
            {"candidate": win["candidate"], "path": str(args.candidates[[r["candidate"] for r in results].index(win["candidate"])]),
             "total": win["total"], "round": n, "at": now()}, indent=1) + "\n", encoding="utf-8")
        print(f"incumbent: {win['candidate']} at {win['total']}/{win['max']}")
    else:
        print("no eligible candidate - nothing to climb from")
        return 1
    return 0


def append_log(d, row):
    with open(d / "climb.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def cmd_step(args):
    d, hill = load_hill(args)
    inc_path = d / "incumbent.json"
    if not inc_path.exists():
        die(2, "no incumbent - run a round first")
    inc = json.loads(inc_path.read_text(encoding="utf-8"))
    inc_score = score_candidate(hill, ROOT / inc["path"] if not Path(inc["path"]).is_absolute() else inc["path"])
    new = score_candidate(hill, args.candidate)
    base = inc_score["total"]
    better = new["total"] is not None and base is not None and new["total"] > base
    reason = ("eligible and strictly higher" if better else
              "not eligible (hard check failed or judge missing)" if new["total"] is None else
              f"not strictly higher ({new['total']} <= {base})")
    row = {"at": now(), "change": args.change, "candidate": new["candidate"], "score": new["total"],
           "incumbent_before": base, "delta": (None if new["total"] is None else round(new["total"] - base, 1)),
           "accepted": better, "reason": reason,
           "failed_checks": [c["id"] for c in new["checks"] if not c["ok"]]}
    append_log(d, row)
    if better:
        inc_path.write_text(json.dumps({"candidate": new["candidate"], "path": str(Path(args.candidate)),
                                        "total": new["total"], "round": inc.get("round"),
                                        "at": now()}, indent=1) + "\n", encoding="utf-8")
        print(f"ACCEPT {args.change}: {base} -> {new['total']} (+{row['delta']})")
        return 0
    print(f"REJECT {args.change}: {reason}. Kept {inc['candidate']} at {base}.")
    if row["failed_checks"]:
        print(f"  failed: {', '.join(row['failed_checks'])}")
    return 1


def cmd_report(args):
    d, hill = load_hill(args)
    log = []
    if (d / "climb.jsonl").exists():
        log = [json.loads(l) for l in (d / "climb.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    inc = json.loads((d / "incumbent.json").read_text(encoding="utf-8")) if (d / "incumbent.json").exists() else None
    rounds = sorted((d / "rounds").glob("round-*.json")) if (d / "rounds").exists() else []
    first = json.loads(rounds[0].read_text(encoding="utf-8")) if rounds else None
    lines = [f"# Climb log - {hill['stage']}", "",
             f"Rubric `{hill['rubric_file']}` sha256 `{hill['rubric_sha256']}` frozen {hill['frozen_at']}.",
             f"Brief `{hill['brief']}` sha256 `{hill['brief_sha256']}`.", ""]
    if first:
        lines += [f"## Round {first['round']} - best of {len(first['results'])}", "",
                  "| candidate | total | eligible | failing hard checks |", "| --- | --- | --- | --- |"]
        for r in sorted(first["results"], key=lambda r: (r["total"] is None, -(r["total"] or 0))):
            fails = ", ".join(c["id"] for c in r["checks"] if not c["ok"]) or "-"
            lines.append(f"| {r['candidate']} | {r['total'] if r['total'] is not None else 'ineligible'} | "
                         f"{'yes' if r['eligible'] else 'no'} | {fails} |")
        lines += ["", f"Winner: **{first['winner']}**.", ""]
    if log:
        lines += ["## Steps", "", "| # | change | score | delta | verdict |", "| --- | --- | --- | --- | --- |"]
        for i, row in enumerate(log, 1):
            lines.append(f"| {i} | {row['change']} | {row['score']} | {row['delta']} | "
                         f"{'accepted' if row['accepted'] else 'rejected: ' + row['reason']} |")
        acc = sum(1 for r in log if r["accepted"])
        lines += ["", f"{acc} of {len(log)} steps improved the number; the rest are kept in this log as evidence of what did not work.", ""]
    if inc:
        lines += [f"Incumbent: `{inc['candidate']}` at **{inc['total']}** (round {inc['round']}).", ""]
    out = d / "CLIMB.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"written: {out.relative_to(ROOT)}")
    return 0


def cmd_selftest(args):
    """The three ways a hill-climb loop lies, tested against this harness."""
    d, hill = load_hill(args)
    ok = True
    # 1. a strictly better candidate must be accepted, a worse one rejected
    a, b = args.good, args.bad
    ra, rb = score_candidate(hill, a), score_candidate(hill, b)
    if ra["total"] is None or rb["total"] is None:
        print("SKIP score comparison: one of the two test candidates is ineligible"); ok = False
    elif not ra["total"] > rb["total"]:
        print(f"FAIL the better candidate scored {ra['total']} and the worse {rb['total']} - the rubric does not separate them"); ok = False
    else:
        print(f"ok   separates a better candidate ({ra['total']}) from a worse one ({rb['total']})")
    # 2. the same candidate scored twice must give the same number
    again = score_candidate(hill, a)
    if again["total"] != ra["total"]:
        print(f"FAIL same candidate scored {ra['total']} then {again['total']}"); ok = False
    else:
        print("ok   deterministic: the same file scores the same twice")
    # 3. moving the ruler must be caught
    rp = ROOT / hill["rubric_file"]
    before = rp.read_bytes()
    try:
        rp.write_bytes(before + b"\n")
        moved = sha256_file(rp) != hill["rubric_sha256"]
        print("ok   a changed rubric is visible against the frozen hash" if moved else "FAIL rubric edit not detected")
        ok = ok and moved
    finally:
        rp.write_bytes(before)
    return 0 if ok else 1


def cmd_lint(args):
    """Structural check on every rubric: weights, anchors, ids, hard checks. Runs without a candidate."""
    files = sorted(RUBRICS.glob("*.json"))
    problems = []
    for f in files:
        r = json.loads(f.read_text(encoding="utf-8"))
        crit = r.get("criteria") or []
        w = sum(c.get("weight", 0) for c in crit)
        if w != 100:
            problems.append(f"{f.name}: criteria weights sum to {w}, not 100")
        ids = [c.get("id") for c in crit] + [c.get("id") for c in r.get("checks", [])]
        if len(ids) != len(set(ids)):
            problems.append(f"{f.name}: duplicate criterion ids")
        for c in crit:
            a = c.get("anchors") or {}
            if sorted(a) != ["0", "1", "2"] or not all(str(a[k]).strip() for k in ("0", "1", "2")):
                problems.append(f"{f.name}: {c.get('id')} needs anchors 0, 1 and 2 written as states")
            if not str(c.get("question", "")).strip():
                problems.append(f"{f.name}: {c.get('id')} has no question")
        if not r.get("checks"):
            problems.append(f"{f.name}: no hard checks - a rubric with no gate is an opinion")
    if problems:
        print(f"{len(problems)} problem(s) in {len(files)} rubrics")
        for p in problems:
            print("  " + p)
        return 1
    print(f"ok: {len(files)} rubrics - weights sum to 100, anchors 0/1/2 written out, ids unique, hard checks present")
    return 0


def main():
    ap = argparse.ArgumentParser(description="climb a pipeline stage against a frozen objective")
    sub = ap.add_subparsers(dest="cmd", required=True)
    def stage_args(sp):
        sp.add_argument("--stage", required=True)
        sp.add_argument("--film", default=None, help="film folder under build/hills/; inferred when only one hill exists")
        return sp

    p = stage_args(sub.add_parser("freeze")); p.add_argument("--brief", required=True)
    p.add_argument("--force", action="store_true"); p.set_defaults(fn=cmd_freeze)
    p = stage_args(sub.add_parser("verify")); p.set_defaults(fn=cmd_verify)
    p = stage_args(sub.add_parser("score")); p.add_argument("--candidate", required=True)
    p.set_defaults(fn=cmd_score)
    p = stage_args(sub.add_parser("round")); p.add_argument("--candidates", nargs="+", required=True)
    p.set_defaults(fn=cmd_round)
    p = stage_args(sub.add_parser("step")); p.add_argument("--candidate", required=True)
    p.add_argument("--change", required=True); p.set_defaults(fn=cmd_step)
    p = stage_args(sub.add_parser("report")); p.set_defaults(fn=cmd_report)
    p = stage_args(sub.add_parser("selftest")); p.add_argument("--good", required=True)
    p.add_argument("--bad", required=True); p.set_defaults(fn=cmd_selftest)
    p = sub.add_parser("lint"); p.set_defaults(fn=cmd_lint)
    args = ap.parse_args()
    sys.exit(args.fn(args))


if __name__ == "__main__":
    main()
