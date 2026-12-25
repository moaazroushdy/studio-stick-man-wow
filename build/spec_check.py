#!/usr/bin/env python3
"""spec_check.py - mandatory pre-render validation gate for studio film specs and build scripts.
Catches timeline dead air (including 0..3s and post-counter verdict windows), counter-to-diagram
desync, single-window rolling loopholes, symmetric rolling marks, missing verdict lamp dimming,
source-profile mismatches, and Python AST / API signature errors BEFORE rendering a single frame.
"""
import argparse
import ast
import datetime
import hashlib
import json
import os
import sys
from pathlib import Path

BUILD_DIR = Path(__file__).resolve().parent
STUDIO_DIR = BUILD_DIR.parent


def _sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def _studio_signatures():
    """Extract authored function/method parameter signatures from studio.py AST (before runtime wrappers)."""
    studio_py = BUILD_DIR / "studio.py"
    tree = ast.parse(studio_py.read_text(encoding="utf-8"), filename=str(studio_py))
    sigs = {}

    def _params(fn):
        pos = [a.arg for a in fn.args.posonlyargs + fn.args.args]
        kw = [a.arg for a in fn.args.kwonlyargs]
        return {"args": set(pos + kw), "has_varkw": fn.args.kwarg is not None}

    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            sigs[node.name] = _params(node)
        elif isinstance(node, ast.ClassDef) and node.name == "Canvas":
            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    sigs[f"Canvas.{item.name}"] = _params(item)
    return sigs


def _audit_script_ast(script_path):
    """Parse target build script and validate Canvas/studio call-site keyword arguments."""
    fails = []
    text = Path(script_path).read_text(encoding="utf-8")
    try:
        tree = ast.parse(text, filename=str(script_path))
    except SyntaxError as exc:
        return [f"script syntax error at line {exc.lineno}: {exc.msg}"]

    sigs = _studio_signatures()
    canvas_methods = {k.split(".", 1)[1]: v for k, v in sigs.items() if k.startswith("Canvas.")}
    top_funcs = {k: v for k, v in sigs.items() if "." not in k}

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        attr = node.func.attr
        target = None
        if isinstance(node.func.value, ast.Name):
            obj = node.func.value.id
            if obj in ("c", "canvas") and attr in canvas_methods:
                target = (f"Canvas.{attr}", canvas_methods[attr])
            elif obj in ("S", "studio") and attr in top_funcs:
                target = (f"studio.{attr}", top_funcs[attr])
        if target:
            label, sig = target
            if not sig["has_varkw"]:
                for kw in node.keywords:
                    if kw.arg and kw.arg not in sig["args"]:
                        fails.append(
                            f"{os.path.basename(script_path)}:{node.lineno} invalid kwarg "
                            f"{kw.arg!r} in {label}() (allowed: {sorted(sig['args'])})"
                        )
    return fails


def check_spec(spec_path, profile_path=None, script_path=None, write_badge=True, lane=None):
    spec_path = Path(spec_path)
    if not spec_path.exists():
        return False, [f"spec file missing: {spec_path}"], {}

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    fails = []
    checks = []

    def chk(name, ok, detail):
        checks.append({"check": name, "pass": bool(ok), "detail": detail})
        if not ok:
            fails.append(f"{name}: {detail}")

    # 1. Core metadata & Details Law
    dur = float(spec.get("duration_s") or 0.0)
    # The pre-render contract carries the same floor as the gate, so it has to know the same lane.
    # The lane comes from the plan the film is built against (the gate passes it in), then from the
    # spec, then push. Panel count is NOT a lane: film7 is a push film with two stacked panels, and
    # inferring the lane from the panel count gave it the comparison floor of 10 s while the gate
    # still refused anything under 15 s (11 Dec).
    _lane = lane or spec.get("lane")
    if not _lane:
        # the plan the film is built against is the authority on its lane: film11 is a 14 s
        # comparison film, and without this a stranger running step 4 of the README was refused
        # by the push floor of 15 s while the gate, which reads the plan, passed the same film.
        _stem = Path(spec_path).stem
        if _stem.endswith(".spec"):
            _stem = _stem[: -len(".spec")]
        _plan = Path("build/plans") / f"{_stem}.plan.json"
        if _plan.exists():
            try:
                _lane = json.loads(_plan.read_text(encoding="utf-8")).get("lane")
            except Exception:
                _lane = None
    _lane = str(_lane or "push").strip().lower()
    if _lane not in ("push", "comparison"):
        chk("lane is push or comparison", False, f"{_lane!r} is not a lane")
        _lane = "push"
    _lane_floor = 10.0 if _lane == "comparison" else 15.0
    chk(f"duration in {_lane_floor:g}..60s ({_lane} lane)", _lane_floor <= dur <= 60.0, f"{dur}s")
    chk("canvas 1080x1920", spec.get("canvas") == [1080, 1920], f"{spec.get('canvas')}")
    dl = spec.get("details_law") or {}
    missing_dl = [k for k in ("environmental_pressure", "micro_actions", "motif", "final_image")
                  if not str(dl.get(k, "")).strip() or "todo" in str(dl.get(k, "")).lower()]
    chk("Details Law & Final Image Rule", not missing_dl,
        f"missing/placeholder: {missing_dl}" if missing_dl else "all 4 concrete visual anchors present")
    # Every character the spec puts on screen has to exist in the font that draws it. Two films
    # shipped a tofu box in the encoded frame on 25 Dec 2026 - a long dash and an ellipsis, neither
    # of them in Noto Sans Arabic - and the code was right both times: the font could not draw the
    # character and nothing asked it. This is the question, asked before the render.
    try:
        import text_glyphs as _tg
        _bad = _tg.scan(spec)
        chk("every character has a glyph in the font that draws it", not _bad,
            "all characters draw" if not _bad else _tg.describe(_bad))
    except Exception as _e:                                        # noqa: BLE001
        chk("every character has a glyph in the font that draws it", False, f"could not check: {_e}")

    # 2. Resolve profile
    src_id = (spec.get("source_video") or {}).get("id")
    if not profile_path and src_id:
        cand = STUDIO_DIR / "profiles" / f"{src_id}.json"
        if cand.exists():
            profile_path = cand
    prof_sha = None
    if profile_path and Path(profile_path).exists():
        prof_raw = json.loads(Path(profile_path).read_text(encoding="utf-8"))
        prof_sha = _sha256_file(profile_path)
        prof = prof_raw.get("profile", prof_raw)
        chk("profile length parity", abs(dur - float(prof["length_s"])) <= 0.6,
            f"spec={dur}s vs source={prof['length_s']}s")
        if prof.get("hard_cuts") is not None:
            scuts = int(spec.get("hard_cuts", 0))
            pcuts = int(prof["hard_cuts"])
            ok_cuts = (scuts == 0) if pcuts == 0 else (abs(scuts - pcuts) <= 1)
            chk("hard cuts parity", ok_cuts, f"spec={scuts} vs source={pcuts}")
        if isinstance(prof.get("panels"), dict):
            sp = spec.get("panels") or {}
            pp = prof["panels"]
            chk("panel layout parity", sp.get("count") == pp.get("count") and sp.get("layout") == pp.get("layout"),
                f"spec={sp.get('count')}/{sp.get('layout')} vs source={pp.get('count')}/{pp.get('layout')}")
        verdict = spec.get("verdict") or {}
        if prof.get("payoff_pct") is not None and verdict.get("start_s") is not None:
            vpct = round(float(verdict["start_s"]) / max(0.1, dur) * 100.0, 1)
            chk("payoff timing parity", abs(vpct - float(prof["payoff_pct"])) <= 4.0,
                f"spec={vpct}% vs source={prof['payoff_pct']}%")
        if isinstance(prof.get("end_card"), dict):
            ec = spec.get("end_card") or {}
            chk("end card parity", bool(ec.get("present")) == bool(prof["end_card"].get("present")),
                f"spec={ec.get('present')} vs source={prof['end_card'].get('present')}")
            if ec.get("present") and prof["end_card"].get("start_pct"):
                epct = round(float(ec.get("start_s", 0.0)) / max(0.1, dur) * 100.0, 1)
                chk("end card start parity", abs(epct - float(prof["end_card"]["start_pct"])) <= 3.0,
                    f"spec={epct}% vs source={prof['end_card']['start_pct']}%")

    # 3. Per-panel motion carrier coverage (0..duration, including 0..3s and verdict window)
    regions = (spec.get("panels") or {}).get("regions") or ["main"]
    carriers = spec.get("motion_carriers") or []
    ec_start = float((spec.get("end_card") or {}).get("start_s") or dur)
    uncovered = []
    for reg in regions:
        rc = [c for c in carriers if c.get("panel") == reg]
        t_cur = 0.0
        while t_cur < ec_start - 0.05:
            covered = any(float(c.get("t0", 0)) <= t_cur + 1e-6 and float(c.get("t1", 0)) >= t_cur + 0.20 for c in rc)
            if not covered:
                uncovered.append((reg, round(t_cur, 2)))
                break
            t_cur += 0.25
    chk("per-panel continuous motion carriers", not uncovered,
        f"uncovered gaps at {uncovered}" if uncovered else f"100% coverage across {regions} for 0..{ec_start}s")

    # 4. Counter vs Diagram Synchronization (prevents counter freezing at 100 while board keeps ticking)
    ctr = spec.get("counter") or {}
    diag = spec.get("diagram_progression") or {}
    if ctr.get("present"):
        chk("counter visible at t=0", float(ctr.get("visible_from_s", 99.0)) <= 0.05,
            f"visible_from_s={ctr.get('visible_from_s')}")
        c_end = float(ctr.get("end_s", 0.0))
        if diag.get("present"):
            d_end = float(diag.get("end_s", 0.0))
            chk("counter-to-diagram sync", abs(c_end - d_end) <= 0.25,
                f"counter.end_s={c_end}s vs diagram.end_s={d_end}s (must finish together)")
            chk("diagram uses continuous strokes", bool(diag.get("continuous_stroke")),
                "continuous_stroke must be true so 0..9s never stalls between stages")
        if ec_start > c_end + 0.2:
            # Verify explicit reaction carriers cover [c_end, ec_start) in EVERY panel
            missing_post = []
            for reg in regions:
                has_post = any(
                    c.get("panel") == reg and float(c.get("t0", 99)) <= c_end + 0.1 and float(c.get("t1", 0)) >= ec_start - 0.1
                    for c in carriers
                )
                if not has_post:
                    missing_post.append(reg)
            chk("post-counter reaction carriers", not missing_post,
                f"no post-counter carrier in {missing_post} for {c_end}..{ec_start}s"
                if missing_post else f"all panels carry motion across {c_end}..{ec_start}s")

    # 5. Rolling prop validation (every 3s window >= 45 deg + asymmetric_marks)
    for rp in (spec.get("rolling_props") or []):
        pid = rp.get("id", "prop")
        r0, r1 = float(rp.get("roll_start_s", 0.0)), float(rp.get("roll_end_s", 0.0))
        d_min = float(rp.get("min_deg_per_3s", 0.0))
        tot_deg = float(rp.get("expected_total_deg", 0.0))
        chk(f"rolling prop {pid} asymmetric marks", bool(rp.get("asymmetric_marks")),
            "asymmetric_marks must be true (no 90-deg symmetry)")
        chk(f"rolling prop {pid} covers verdict", r1 >= ec_start - 0.1,
            f"roll_end_s={r1}s vs end_card_start={ec_start}s")
        chk(f"rolling prop {pid} 3s spin floor", d_min >= 45.0 and tot_deg >= 360.0,
            f"min_deg_per_3s={d_min}, expected_total_deg={tot_deg}")

    # 6. Verdict center lamp dimming check
    verdict = spec.get("verdict") or {}
    if verdict and (spec.get("panels") or {}).get("count") == 2:
        chk("center lamp dimmed under verdict", bool(verdict.get("lamp_dimmed")),
            "verdict.lamp_dimmed must be true so top verdict text has crisp contrast")

    # 7. Script AST & studio.py signature check
    script_sha = None
    if script_path and Path(script_path).exists():
        script_sha = _sha256_file(script_path)
        ast_fails = _audit_script_ast(script_path)
        chk("script syntax & studio API signatures", not ast_fails,
            "; ".join(ast_fails) if ast_fails else f"{Path(script_path).name} AST & kwargs clean")

    ok = len(fails) == 0
    report = {
        "film": spec.get("film"),
        "spec_path": str(spec_path),
        "spec_sha256": _sha256_file(spec_path),
        "script_path": str(script_path) if script_path else None,
        "script_sha256": script_sha,
        "profile_sha256": prof_sha,
        "passed": ok,
        "checks": checks,
        "checked_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    if write_badge and ok:
        badge = Path(str(spec_path) + ".checked.json")
        badge.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return ok, fails, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--profile", default=None)
    ap.add_argument("--script", default=None)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lane", default=None, choices=("push", "comparison"),
                    help="which lane the film is in; decides the length floor (default: the spec's lane, else push)")
    a = ap.parse_args()
    ok, fails, report = check_spec(a.spec, a.profile, a.script, write_badge=True, lane=a.lane)
    if a.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        print(f"\nspec_check  {a.spec}")
        for c in report.get("checks", []):
            print(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['check']:<40} {c['detail']}")
        print(f"\n  {'SPEC CHECK PASS' if ok else 'SPEC CHECK REFUSED'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()