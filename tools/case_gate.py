#!/usr/bin/env python3
"""Evidence gate for reusing a viral AI-video prompt case (original, stdlib only).
Score a candidate case before copying its template: source, retest, pitfalls.
Usage:
  python3 tools/case_gate.py --source-url URL --model "Seedance 2.5" \
      --retests 2 --pitfalls 3 --slots 4 [--json]
Verdict: >=80 adopt template / 50-79 small-sample test first / <50 inspiration only.
Exit code 0 adopt, 1 test-first, 2 inspiration-only (usable as a pipeline gate).
"""
import argparse, json, sys

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source-url", default="", help="original post URL (traced source)")
    p.add_argument("--model", default="", help="model + version the case was made with")
    p.add_argument("--retests", type=int, default=0, help="cross-model / rerun retest count")
    p.add_argument("--pitfalls", type=int, default=0, help="documented failure modes")
    p.add_argument("--slots", type=int, default=0, help="bracketed replaceable slots in template")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if min(a.retests, a.pitfalls, a.slots) < 0:
        sys.exit("counts must be >= 0")
    parts = {
        "source_traced": 30 if a.source_url.startswith(("http://", "https://")) else 0,
        "model_known": 15 if a.model.strip() else 0,
        "retests": min(a.retests, 3) * 10,          # up to 30
        "pitfalls_documented": min(a.pitfalls, 3) * 5,  # up to 15
        "slots_replaceable": 10 if a.slots >= 1 else 0,
    }
    score = sum(parts.values())
    if score >= 80:
        verdict, code = "adopt template: change slots only, one variable class at a time", 0
    elif score >= 50:
        verdict, code = "test first: small sample, log where it breaks, then decide", 1
    else:
        verdict, code = "inspiration only: no source/retest evidence, do not build on it", 2
    out = {"score": score, "parts": parts, "verdict": verdict,
           "reminders": ["stable = original prompt reruns stable; your edited version is untested",
                         "after filling slots run measurable-prompt + character-lock/ugc-realism",
                         "log your own first-run result back onto the case card"]}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"score {score}/100 -> {verdict}")
        for k, v in parts.items():
            print(f"  {k}: {v}")
        for r in out["reminders"]:
            print(f"  note: {r}")
    sys.exit(code)

if __name__ == "__main__":
    main()
