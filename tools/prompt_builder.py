#!/usr/bin/env python3
"""Hard-parameterized AI video prompt builder.

Turns vague inputs (character anchors, scene, action, duration) into a
structured, measurable prompt: every adjective becomes a coordinate,
a percentage, or a number of seconds — plus a frame-level acceptance
checklist. Pure standard library, no dependencies.

Examples:
    python3 tools/prompt_builder.py --example
    python3 tools/prompt_builder.py \
        --character "25yo East Asian woman, long straight black hair, mole under left eye" \
        --wardrobe "black square-neck top, high-waist jeans" \
        --scene "bright living room, sofa and floor lamp behind" \
        --action "gesture dance, both hands trace a heart at chest height" \
        --duration 10
    python3 tools/prompt_builder.py --interactive
    python3 tools/prompt_builder.py --example --json
"""

import argparse
import json
import math
import sys

SEGMENT_MAX_SECONDS = 10  # single generation clip ceiling used by the pack

SHOT_PRESETS = {
    "full": {"face_height_pct": 18, "body_in_frame_pct": 92, "camera": "fixed, eye level"},
    "medium": {"face_height_pct": 35, "body_in_frame_pct": 60, "camera": "fixed, eye level"},
    "closeup": {"face_height_pct": 55, "body_in_frame_pct": 30, "camera": "fixed, slight high angle 15deg"},
}


def split_segments(duration: float) -> list:
    """Split total duration into <=10s generation segments (last frame chains)."""
    count = max(1, math.ceil(duration / SEGMENT_MAX_SECONDS))
    base = duration / count
    segments, start = [], 0.0
    for i in range(count):
        end = duration if i == count - 1 else round(start + base, 2)
        segments.append({"index": i + 1, "start_s": round(start, 2), "end_s": end,
                         "length_s": round(end - start, 2)})
        start = end
    return segments


def build(args) -> dict:
    shot = SHOT_PRESETS[args.shot]
    segments = split_segments(args.duration)
    grid_x = args.subject_x  # subject center on a 10% grid, from left
    grid_y = args.subject_y  # eye line on a 10% grid, from top

    prompt_lines = [
        f"Vertical {args.aspect}, {args.resolution}, {args.fps}fps, single continuous take per segment.",
        f"Character (locked anchors, identical in every frame): {args.character}.",
    ]
    if args.wardrobe:
        prompt_lines.append(f"Wardrobe (unchanged): {args.wardrobe}.")
    prompt_lines += [
        f"Scene: {args.scene}. Background static, no extra people, no text overlays.",
        f"Camera: {shot['camera']}, zero pan/tilt/zoom; subject center at "
        f"x={grid_x}% of frame width, eye line at y={grid_y}% of frame height.",
        f"Framing: face occupies {shot['face_height_pct']}% of frame height, "
        f"body in frame {shot['body_in_frame_pct']}%, headroom {max(0, grid_y - shot['face_height_pct'] // 2)}%.",
        f"Action: {args.action}. Motion amplitude within +/-{args.motion_pct}% of frame width; "
        f"feet stay inside x={grid_x - 20}%-{grid_x + 20}% ground band.",
        f"Micro-motion: blink every {args.blink_min}-{args.blink_max}s, "
        f"breathing cycle {args.breath_s}s, gaze locked to lens +/-{args.gaze_deg}deg.",
        f"Lighting: {args.lighting}, constant across segments, no flicker.",
    ]
    if args.negative:
        prompt_lines.append(f"Negative: {args.negative}.")

    segment_prompts = []
    for seg in segments:
        chain = ("start from the approved character master frame"
                 if seg["index"] == 1 else
                 f"start from last frame of segment {seg['index'] - 1} (tail-frame chaining)")
        segment_prompts.append({
            **seg,
            "prompt": (f"[Segment {seg['index']}/{len(segments)}, {seg['length_s']}s, {chain}] "
                       + " ".join(prompt_lines)),
        })

    checklist = [
        "Face matches character asset sheet (anchors visible, no drift) in first/middle/last frame",
        f"Subject center within x={grid_x - 5}%-{grid_x + 5}%, eye line y={grid_y - 5}%-{grid_y + 5}%",
        f"Face height {shot['face_height_pct'] - 5}%-{shot['face_height_pct'] + 5}% of frame height",
        "Hands: correct finger count, no merging with props or face",
        "Wardrobe and background identical across segments; tail frame chains cleanly",
        f"Blink interval {args.blink_min}-{args.blink_max}s; no frozen stare longer than {args.blink_max + 1}s",
        "No extra people, no garbled text, no watermark",
        "On publish: tick the AI-generated label, use platform-library music only",
    ]

    return {
        "inputs": {k: getattr(args, k) for k in
                   ("character", "wardrobe", "scene", "action", "duration", "shot")},
        "segments": segment_prompts,
        "acceptance_checklist": checklist,
    }


def render_text(result: dict) -> str:
    out = ["=== Structured prompt (per segment) ==="]
    for seg in result["segments"]:
        out.append(f"\n{seg['prompt']}")
    out.append("\n=== Acceptance checklist (check first/middle/last frame) ===")
    out += [f"[ ] {item}" for item in result["acceptance_checklist"]]
    return "\n".join(out)


def ask(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value or default


def interactive(args):
    print("Interactive mode — press Enter to keep defaults.\n")
    args.character = ask("Character anchors (age/look/hair/identifying marks)", args.character)
    args.wardrobe = ask("Wardrobe", args.wardrobe)
    args.scene = ask("Scene", args.scene)
    args.action = ask("Action", args.action)
    args.duration = float(ask("Duration seconds", str(args.duration)))
    args.shot = ask("Shot (full/medium/closeup)", args.shot)
    if args.shot not in SHOT_PRESETS:
        sys.exit(f"error: shot must be one of {list(SHOT_PRESETS)}")
    return args


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="Build a hard-parameterized AI video prompt "
                    "(coordinates / percentages / seconds) plus an acceptance checklist.",
        epilog="Example: python3 tools/prompt_builder.py --example")
    p.add_argument("--character", default="25yo East Asian woman, long straight black hair, "
                                          "small mole under left eye",
                   help="locked character anchors")
    p.add_argument("--wardrobe", default="black square-neck long-sleeve top, high-waist jeans")
    p.add_argument("--scene", default="bright living room, sofa and floor lamp in background")
    p.add_argument("--action", default="gesture dance, hands trace shapes at chest height, "
                                       "gentle hip sway on the beat")
    p.add_argument("--duration", type=float, default=10.0, help="total seconds (auto-split into <=10s segments)")
    p.add_argument("--shot", choices=list(SHOT_PRESETS), default="full")
    p.add_argument("--aspect", default="9:16")
    p.add_argument("--resolution", default="720x1280")
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--subject-x", type=int, default=50, help="subject center, %% of frame width")
    p.add_argument("--subject-y", type=int, default=30, help="eye line, %% of frame height from top")
    p.add_argument("--motion-pct", type=int, default=15, help="max motion amplitude, %% of frame width")
    p.add_argument("--blink-min", type=float, default=3.0)
    p.add_argument("--blink-max", type=float, default=4.0)
    p.add_argument("--breath-s", type=float, default=4.0, help="breathing cycle seconds")
    p.add_argument("--gaze-deg", type=int, default=5)
    p.add_argument("--lighting", default="soft daylight from camera-left, 5500K")
    p.add_argument("--negative", default="face drift, extra fingers, camera shake, text, watermark, other people")
    p.add_argument("--interactive", action="store_true", help="ask for inputs step by step")
    p.add_argument("--example", action="store_true", help="run the built-in gesture-dance example (30s, 3 segments)")
    p.add_argument("--json", action="store_true", help="output JSON instead of text")
    p.add_argument("--out", help="also write the result to this file")
    args = p.parse_args(argv)
    if args.example:
        args.duration = 30.0
    if args.duration <= 0:
        p.error("--duration must be positive")
    return args


def main(argv=None):
    args = parse_args(argv)
    if args.interactive:
        args = interactive(args)
    result = build(args)
    text = json.dumps(result, ensure_ascii=False, indent=2) if args.json else render_text(result)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"\nwritten to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
