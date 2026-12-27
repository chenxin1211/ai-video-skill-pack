#!/usr/bin/env python3
"""Brand gate for 7-second launch hook videos (original tool, stdlib only).

Checks a brand sheet before rendering: identity fields present, colour is a
valid hex, screenshots counted, rights/flashing/audio declarations made.
Exit codes: 0 = ready to render, 1 = fix warnings, 2 = blocked.
"""
import argparse
import json
import re
import sys


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--name", default="", help="product name as it should land on screen")
    p.add_argument("--logo", default="", help="path or URL of the logo asset")
    p.add_argument("--color", default="", help="brand colour, #RRGGBB")
    p.add_argument("--headline", default="", help="one-hook headline from your own copy")
    p.add_argument("--screenshots", type=int, default=0, help="real screenshots available")
    p.add_argument("--rights-owned", action="store_true",
                   help="you own or are hired by the product (logo/fonts/screens are yours to use)")
    p.add_argument("--flashing-warning", action="store_true",
                   help="post will carry a flashing-light warning (fast light/dark cuts)")
    p.add_argument("--silent", action="store_true", help="film ships silent (default-safe)")
    p.add_argument("--audio-rights", action="store_true",
                   help="added audio is licensed / platform library")
    p.add_argument("--aspect", choices=["16:9", "9:16"], default="16:9")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    if a.screenshots < 0:
        p.error("--screenshots must be >= 0")

    blocked, warnings = [], []
    if not a.name.strip():
        blocked.append("name missing: the final landing frame has nothing to land")
    if not a.logo.strip():
        blocked.append("logo missing: the centre anchor is the whole format")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", a.color or ""):
        blocked.append("color must be #RRGGBB (brand colour + black/white only)")
    if not a.rights_owned:
        blocked.append("rights not declared: only make films for products you own or work for")
    if not a.headline.strip():
        warnings.append("headline empty: 7 seconds still needs one hook, from your own copy")
    elif len(a.headline) > 40:
        warnings.append("headline over 40 chars: one word-group per screen, shorten it")
    if a.screenshots < 2:
        warnings.append("fewer than 2 real screenshots: scene cuts will repeat or fake UI")
    if not a.flashing_warning:
        warnings.append("no flashing warning declared for fast light/dark cuts")
    if not a.silent and not a.audio_rights:
        warnings.append("audio neither silent nor rights-declared: use licensed/platform audio")
    if a.aspect == "9:16":
        warnings.append("9:16: move logo anchor to upper third, stack cards vertically, clear platform UI")

    verdict = "blocked" if blocked else ("fix-warnings" if warnings else "ready")
    result = {"verdict": verdict, "blocked": blocked, "warnings": warnings,
              "aspect": a.aspect, "name": a.name}
    if a.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"verdict: {verdict}")
        for b in blocked:
            print(f"  BLOCKED: {b}")
        for w in warnings:
            print(f"  warn: {w}")
        if verdict == "ready":
            print("  brand sheet complete; render, then check every scene on a contact sheet")
    return 2 if blocked else (1 if warnings else 0)


if __name__ == "__main__":
    sys.exit(main())
