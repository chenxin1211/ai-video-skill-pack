#!/usr/bin/env python3
"""Original stickman-video engine router: Model Engine (A) vs Code Engine (B). Stdlib only."""
import argparse, json, sys

def route(duration, has_credits, daily, fluid):
    reasons = []
    score_a = 0
    if has_credits: score_a += 2; reasons.append("有视频模型额度")
    else: reasons.append("无视频额度→B零视频额度本地渲染")
    if duration <= 60: score_a += 1; reasons.append("时长<=60秒，A成本可控")
    else: reasons.append("时长>60秒，A成本随秒数涨")
    if daily: score_a -= 2; reasons.append("日更→B资产复用更稳")
    if fluid: score_a += 2; reasons.append("要流畅动作/电影感→A")
    engine = "A-model" if score_a >= 3 else "B-code"
    return {
        "engine": engine,
        "reasons": reasons,
        "gates": ["大纲/脚本批准", "20秒带配音样片或低清测一条批准", "人物锚点锁死", "字幕对字+音画同步自检", "AI生成标识+音乐授权确认"],
        "warnings": ["商标风格名商用改通用描述", "音效/音乐素材授权自查", "不承诺平台变现"],
    }

def main():
    p = argparse.ArgumentParser(description="Stickman video engine router")
    p.add_argument("--duration", type=int, required=True, help="seconds")
    p.add_argument("--has-credits", action="store_true")
    p.add_argument("--daily", action="store_true")
    p.add_argument("--fluid", action="store_true")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if a.duration <= 0:
        print("duration must be > 0", file=sys.stderr); return 2
    r = route(a.duration, a.has_credits, a.daily, a.fluid)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(f"推荐引擎: {r['engine']}")
        for x in r["reasons"]: print(f"- {x}")
        print("批准门: " + " → ".join(r["gates"]))
        print("警告: " + "；".join(r["warnings"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
