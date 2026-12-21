#!/usr/bin/env python3
"""Keyword & outlier scoring — transparent formulas, no black box.

Usage:
  python3 keyword_score.py keywords.json [--titles]
  echo '[{"keyword":"تسويق","demand":80,"growth_pct":20,
          "competition":70,"niche_fit":95}]' | python3 keyword_score.py -

Input: JSON list of objects:
  keyword      (str, required)
  demand       0-100 approximate search demand   (or searches: monthly volume)
  searches     monthly search volume (converted log-scale to demand)
  growth_pct   % growth over comparison period   (default 0)
  competition  0-100 first-page strength          (default 50)
  niche_fit    0-100 fit to channel promise       (default 50)
  source       where the indicators came from (kept in output)

Score = 0.35*demand + 0.20*growth_score + 0.30*niche_fit
        + 0.15*(100-competition),  growth_score = clamp(50+growth_pct/4)
Scores are relative ranking estimates, not view promises.
"""
import json, math, sys

def clamp(v, lo=0.0, hi=100.0):
    return max(lo, min(hi, float(v)))

def demand_of(k):
    if k.get("demand") is not None:
        return clamp(k["demand"])
    if k.get("searches"):
        return clamp(math.log10(float(k["searches"]) + 1) / 6 * 100)
    return 50.0

def score(k):
    demand = demand_of(k)
    growth = clamp(50 + float(k.get("growth_pct", 0)) / 4)
    niche = clamp(k.get("niche_fit", 50))
    comp = clamp(k.get("competition", 50))
    total = 0.35 * demand + 0.20 * growth + 0.30 * niche + 0.15 * (100 - comp)
    return round(total, 1), demand, growth, niche, comp

def band(s):
    return ("أولوية إنتاج" if s >= 70 else "مرشح قوي" if s >= 55
            else "long-tail داعم" if s >= 40 else "أرشيف")

TITLE_TEMPLATES = [
    "إزاي {kw} من غير ما تخسر العميل؟",
    "{kw}: الغلطة اللي بتضيّع الصفقة",
    "ليه {kw} بيفرق؟ وبعدين؟",
    "3 أسرار في {kw} محدش بيقولها",
    "{kw} غلط ولا صح؟ الحقيقة بالأرقام",
]

def title_score(t, kw):
    s = 0
    words = t.replace("؟", " ").replace(":", " ").split()
    if kw.split()[0] in words[:4]:
        s += 25
    if 35 <= len(t) <= 60:
        s += 15
    if any(c.isdigit() for c in t):
        s += 15
    if "؟" in t or t.startswith(("ليه", "إزاي")):
        s += 15
    if any(w in t for w in ("غلطة", "تخسر", "بيفرق", "أسرار", "الحقيقة")):
        s += 15
    if "ولا" in t or "vs" in t:
        s += 10
    s += 5  # no thumbnail duplication assumed; verify at packaging
    return s

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    raw = sys.stdin.read() if (not args or args[0] == "-") else open(args[0], encoding="utf-8").read()
    data = json.loads(raw)
    rows = []
    for k in data:
        s, d, g, n, c = score(k)
        rows.append((s, k["keyword"], d, g, n, c, k.get("source", "—")))
    rows.sort(reverse=True)
    print("| # | كيورد | سكور | طلب | نمو | صلة نيتش | منافسة | حكم | مصدر |")
    print("|---|---|---|---|---|---|---|---|---|")
    for i, (s, kw, d, g, n, c, src) in enumerate(rows, 1):
        print(f"| {i} | {kw} | {s} | {d:.0f} | {g:.0f} | {n:.0f} | {c:.0f} | {band(s)} | {src} |")
    if "--titles" in sys.argv and rows:
        print("\nأفكار عناوين لأعلى 3 كيوردز (سكور هيورستك معلن):")
        for s, kw, *_ in rows[:3]:
            ideas = sorted(((title_score(t.format(kw=kw), kw), t.format(kw=kw))
                            for t in TITLE_TEMPLATES), reverse=True)
            for ts, t in ideas[:3]:
                print(f"- [{ts}] {t}")

if __name__ == "__main__":
    main()
