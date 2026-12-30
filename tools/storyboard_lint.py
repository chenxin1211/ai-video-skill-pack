#!/usr/bin/env python3
"""Original storyboard checker for digital-human-koubo-lite. Stdlib only, offline."""
import argparse, json, re, sys

def norm(s): return re.sub(r"\s+", "", s or "")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("storyboard")
    p.add_argument("--script-file", required=True)
    a = p.parse_args()
    try:
        board = json.load(open(a.storyboard, encoding="utf-8"))
        script = open(a.script_file, encoding="utf-8").read()
        segs = board["segments"]
        assert isinstance(segs, list) and segs
    except Exception as e:
        print(f"BAD_INPUT: {e}"); return 2
    errors, warnings = [], []
    total = 0.0
    for i, s in enumerate(segs, 1):
        text, sec = s.get("text", ""), s.get("seconds")
        if not norm(text): errors.append(f"segment {i}: empty text")
        if not isinstance(sec, (int, float)) or not (4 <= sec <= 30):
            errors.append(f"segment {i}: seconds={sec!r} outside 4-30")
        else: total += sec
    joined = norm("".join(s.get("text", "") for s in segs))
    if joined != norm(script):
        errors.append("verbatim mismatch: segments joined != script (whitespace ignored)")
    want = 1 if total <= 30 else 2 if total <= 55 else 3 if total <= 80 else None
    if want and len(segs) > want:
        warnings.append(f"{len(segs)} segments for {total:.0f}s; fewer-seams default is {want}")
    for w in warnings: print(f"WARN: {w}")
    if errors:
        for e in errors: print(f"FAIL: {e}")
        return 1
    print(f"OK: {len(segs)} segment(s), {total:.0f}s total, verbatim match")
    return 0

if __name__ == "__main__":
    sys.exit(main())
