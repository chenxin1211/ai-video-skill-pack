#!/usr/bin/env python3
"""保本 ROI 门禁 + 口播字速校验（纯标准库，零依赖）。

用法:
  python3 tools/roi_gate.py --price 59 --net-profit 20 --spend 200 --gmv 650
  python3 tools/roi_gate.py --script "口播台词..." --seconds 28
"""
import argparse, json, sys

def roi_gate(price, net_profit, spend=None, gmv=None):
    if price <= 0 or net_profit <= 0:
        raise ValueError("price 和 net-profit 必须为正")
    margin = net_profit / price
    breakeven = 1 / margin
    out = {"price": price, "net_profit": net_profit,
           "net_margin_pct": round(margin * 100, 1),
           "breakeven_roi": round(breakeven, 2)}
    if spend and gmv is not None:
        actual = gmv / spend
        out["actual_roi"] = round(actual, 2)
        out["verdict"] = ("过保本线：小步放量，裂变5变体(换3钩子+2角色,演示段不动)"
                          if actual >= breakeven else
                          "低于保本线：关停止损，换钩子/演示角度或换品")
    return out

def script_check(script, seconds):
    chars = len([c for c in script if not c.isspace()])
    rate = chars / seconds if seconds else 0
    return {"chars": chars, "seconds": seconds, "chars_per_sec": round(rate, 2),
            "ok": 5.5 <= rate <= 6.5,
            "target_chars": [round(seconds * 5.5), round(seconds * 6.5)]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--price", type=float); p.add_argument("--net-profit", type=float)
    p.add_argument("--spend", type=float); p.add_argument("--gmv", type=float)
    p.add_argument("--script"); p.add_argument("--seconds", type=float)
    a = p.parse_args(); result = {}
    if a.price and a.net_profit:
        result["roi"] = roi_gate(a.price, a.net_profit, a.spend, a.gmv)
    if a.script and a.seconds:
        result["script"] = script_check(a.script, a.seconds)
    if not result:
        p.print_help(); return 2
    print(json.dumps(result, ensure_ascii=False, indent=2)); return 0

if __name__ == "__main__":
    sys.exit(main())
