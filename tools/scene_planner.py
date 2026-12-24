#!/usr/bin/env python3
"""Scene planner for animated short films (original to ai-video-skill-pack).

Duration + aspect ratio -> scene count, N+1 keyframes, aspect-lock prompt
line and a per-stage checklist. Stdlib only, no network.

Examples:
  python3 tools/scene_planner.py --duration 60 --aspect 9:16
  python3 tools/scene_planner.py --duration 45 --aspect 16:9 --json
"""
import argparse
import json
import math
import sys

CLIP_SECONDS = 10


def plan(duration: float, aspect: str) -> dict:
    if duration <= 0:
        raise ValueError("duration must be positive")
    if aspect not in ("16:9", "9:16", "1:1"):
        raise ValueError("aspect must be 16:9, 9:16 or 1:1")
    scenes = math.ceil(duration / CLIP_SECONDS)
    keyframes = scenes + 1
    orientation = {"16:9": "landscape", "9:16": "vertical", "1:1": "square"}[aspect]
    lock = (
        f"STRICT ASPECT RATIO LOCK: final output MUST be {aspect} {orientation}. "
        "All reference images (character sheets, set sheets, keyframes, first/last "
        "frames) MUST share this exact ratio; regenerate or crop any mismatched "
        "reference before use. Never mix aspect ratios in one project."
    )
    checklist = [
        f"Lock: {scenes} scenes x ~{CLIP_SECONDS}s, {keyframes} keyframes K1..K{keyframes}",
        "Character sheets in locked aspect; feed sheet into every asset",
        "STORY.md: logline, verbatim character lock, style lock, continuity, per-scene beat/dialogue/music",
        "Keyframes: scene i ends on K(i+1), scene i+1 starts from it (match cut)",
        "Per-scene mega prompt: character lock + aspect lock + camera/motion caps + negatives",
        "Generate per scene; sample first/middle/last frames vs character sheet; redo only failed scene",
        "Voice-over: one fixed voice, dialogue speed checked, no voice cloning",
        "Assemble with ffmpeg, subtitles, licensed music; ffprobe aspect/duration; label AI-generated on publish",
    ]
    return {
        "duration_seconds": duration,
        "aspect": aspect,
        "orientation": orientation,
        "clip_seconds": CLIP_SECONDS,
        "scenes": scenes,
        "keyframes": keyframes,
        "aspect_lock_prompt": lock,
        "checklist": checklist,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--duration", type=float, required=True, help="target seconds, e.g. 60")
    ap.add_argument("--aspect", default="9:16", choices=["16:9", "9:16", "1:1"])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    try:
        result = plan(args.duration, args.aspect)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{result['duration_seconds']:g}s {result['aspect']} -> "
              f"{result['scenes']} scenes, {result['keyframes']} keyframes")
        print(result["aspect_lock_prompt"])
        for i, item in enumerate(result["checklist"], 1):
            print(f"{i}. {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
