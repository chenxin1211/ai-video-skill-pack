#!/usr/bin/env python3
"""Original gap/retake/filler linter for talking-head transcripts."""
import json, sys, difflib
FILLERS = ["嗯", "啊", "就是说", "那个", "然后呢", "对吧"]
def main(path):
    try:
        segs = json.load(open(path, encoding="utf-8"))
        assert isinstance(segs, list) and segs
        for s in segs: float(s["start"]); float(s["end"]); str(s["text"])
    except Exception as e:
        print(f"bad input: {e}"); return 2
    issues = []
    for a, b in zip(segs, segs[1:]):
        gap = b["start"] - a["end"]
        if gap >= 1.0: issues.append(f"gap {gap:.1f}s after {a['end']:.1f}s: {a['text'][:20]}")
        sim = difflib.SequenceMatcher(None, a["text"], b["text"]).ratio()
        if sim > 0.6 and len(a["text"]) >= 6: issues.append(f"possible retake sim={sim:.2f}: {a['text'][:24]} | {b['text'][:24]}")
    total = sum(len(s["text"]) for s in segs) or 1
    fill = sum(s["text"].count(f) for s in segs for f in FILLERS)
    if fill / total > 0.03: issues.append(f"filler density high: {fill}/{total} chars")
    print("\n".join(issues) if issues else "clean")
    return 1 if issues else 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else (print("usage: gap_lint.py segs.json"), 2)[1])
