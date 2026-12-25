#!/usr/bin/env python3
"""UGC realism prompt linter (original to this pack, stdlib only).

Checks a video prompt against the six realism rules in skills/ugc-realism:
flags beauty-filter / performance language and missing imperfection blocks.
Usage:
  python3 tools/realism_linter.py --prompt "..."
  python3 tools/realism_linter.py --file prompt.txt --json
  echo "..." | python3 tools/realism_linter.py
Exit code 0 = pass, 1 = issues found.
"""
import argparse, json, re, sys

BEAUTY = ["flawless", "stunning", "perfect skin", "perfect features", "beautiful model",
          "绝美", "完美无瑕", "无瑕肌肤", "女神", "精致五官"]
PERFORM = ["presents the product", "presenting to camera", "holds up to the camera",
           "smiles at the camera", "influencer", "举起产品对镜头", "对镜头微笑", "展示给镜头"]
BLOCKS = {
    "camera_flaws(镜头毛病)": ["handheld", "micro-shake", "autofocus", "zoom overshoot",
                               "frame lags", "手持", "对焦", "变焦过冲", "慢半拍", "微晃"],
    "lived_in_background(生活化背景)": ["clutter", "leave the background alive", "charging cable",
                                        "杂物", "充电线", "背景保持生活气", "生活气"],
    "room_sound(房间声)": ["room tone", "ambient", "fridge hum", "环境声", "房间声", "背景声"],
    "no_performance(不表演)": ["never poses", "no posing", "not presenting", "不摆拍", "不对镜头表演", "没人表演"],
    "identity_lock(身份锁)": ["character sheet", "reference image", "角色表", "参考图", "锁脸"],
    "unfinished_ending(未完结尾)": ["mid-sentence", "unfinished", "recording stops", "半句话", "未完", "录制停"],
    "lived_in_appearance(生活痕外观)": ["pores", "flyaway", "worn", "毛孔", "碎发", "起球", "晕妆"],
}

def lint(text: str) -> dict:
    low = text.lower()
    issues = []
    for w in BEAUTY:
        if w.lower() in low:
            issues.append(f"beauty-filter word 美颜词: {w!r} — replace with specific lived-in detail")
    for w in PERFORM:
        if w.lower() in low:
            issues.append(f"performance phrase 表演词: {w!r} — subject must not perform for camera")
    missing = [name for name, keys in BLOCKS.items()
               if not any(k.lower() in low for k in keys)]
    for m in missing:
        issues.append(f"missing block 缺失: {m}")
    return {"pass": not issues, "issues": issues,
            "blocks_present": [n for n in BLOCKS if n not in missing],
            "blocks_missing": missing}

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prompt", help="prompt text")
    ap.add_argument("--file", help="read prompt from file")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = a.prompt or (open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read())
    if not text.strip():
        ap.error("empty prompt")
    r = lint(text)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print("PASS 通过" if r["pass"] else "FAIL 未通过")
        for i in r["issues"]:
            print(" -", i)
        print(f"blocks {len(r['blocks_present'])}/{len(BLOCKS)}: {', '.join(r['blocks_present'])}")
    return 0 if r["pass"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
