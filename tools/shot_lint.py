#!/usr/bin/env python3
"""原创分镜表自检：查六项是否齐全。缺项 exit 1，齐全 exit 0，坏参 exit 2。"""
import sys, pathlib

CHECKS = [
    ("真实素材", ["真实截图", "真实UI", "真实界面", "素材抓取", "页面抓取"]),
    ("视觉方向", ["视觉方向", "品牌色", "风格锁"]),
    ("镜头能量", ["能量", "energy"]),
    ("卡点声音", ["卡点", "节拍", "BGM", "音效"]),
    ("逐帧QA", ["逐帧", "抽帧", "QA", "末帧"]),
    ("许可证", ["许可证", "license", "商用"]),
]

def main(argv):
    if len(argv) != 2:
        print("usage: shot_lint.py <分镜表.md>", file=sys.stderr); return 2
    p = pathlib.Path(argv[1])
    if not p.is_file():
        print(f"not a file: {p}", file=sys.stderr); return 2
    text = p.read_text(encoding="utf-8", errors="replace").lower()
    missing = [name for name, keys in CHECKS if not any(k.lower() in text for k in keys)]
    if missing:
        for m in missing: print(f"MISSING {m}")
        return 1
    print("OK 六项齐全"); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
