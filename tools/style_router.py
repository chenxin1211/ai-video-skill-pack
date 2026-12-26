#!/usr/bin/env python3
"""Explainer style router (original, stdlib only).
Pick a deterministic code-video style family by topic, emit a gated checklist.
Usage: python3 tools/style_router.py --topic math --aspect 9:16 --duration 60 [--json]
Topics: math news science crime engineering product scale
"""
import argparse, json, sys
STYLES = {
 "math": ("3Blue1Brown-like", "dark bg, geometric transforms, formula terms appear one by one"),
 "news": ("Vox-like", "halftone, relief map, annotation lines, archival paper"),
 "science": ("Kurzgesagt-like", "flat vector, rounded characters, big color fields, scale contrasts"),
 "crime": ("Fern/LEMMiNO-like", "isometric 3D room, dark dossier, evidence lights up piece by piece"),
 "engineering": ("cutaway", "3D section view, exploded parts, flow arrows"),
 "product": ("launch-film", "frosted glass, UI camera tour, kinetic type, logo reveal"),
 "scale": ("scale-comparison", "one reference object grows step by step"),
}
def main():
    p = argparse.ArgumentParser(); p.add_argument("--topic", required=True, choices=sorted(STYLES))
    p.add_argument("--aspect", default="9:16", choices=["9:16","16:9","1:1"])
    p.add_argument("--duration", type=int, default=60); p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if a.duration <= 0: sys.exit("duration must be > 0")
    style, lang = STYLES[a.topic]
    beats = max(1, round(a.duration / 6))  # ~6s per concept beat
    plan = {"topic": a.topic, "style_family": style, "visual_language": lang,
            "aspect": a.aspect, "duration_s": a.duration, "concept_beats": beats,
            "route": "code-render (Three.js/Canvas/Remotion/Manim), not AI video generation",
            "gates": ["script sentences numbered, numbers/names source-checked",
                      "one concept per shot, <=5 main elements, text layer typeset in code",
                      "keyframe check: overlap, safe margins (12% top/bottom for 9:16), contrast",
                      "voiceover duration drives shot duration; licensed/platform music only",
                      "ffprobe verify duration/resolution/audio; fix by parameter, re-render one shot"]}
    if a.json: print(json.dumps(plan, ensure_ascii=False, indent=2)); return
    print(f"style: {style} | {lang}\nroute: {plan['route']}\n{a.aspect} {a.duration}s -> {beats} concept beats (~6s each)")
    for i, g in enumerate(plan["gates"], 1): print(f"gate {i}: {g}")
if __name__ == "__main__": main()
