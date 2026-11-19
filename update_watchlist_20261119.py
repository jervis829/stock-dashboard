#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-11-19 盘中14:45实时价刷新 + 破止损剔除。"""
import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "watchlist.json"

# 实时 quote (2026-11-19 14:45)
LIVE = {
    "sh600267": dict(price=12.58, prev_close=12.67, change_pct=-0.71,
                     pe_ttm=12.12, pb=1.56, market_cap=148.48,
                     volume=151229.0, turnover_pct=1.28,
                     chg_5d=-5.7, chg_20d=-7.91, chg_60d=-8.77, ma10=13.1),
    "sz000739": dict(price=19.42, prev_close=19.48, change_pct=-0.31,
                     pe_ttm=27.98, pb=3.51, market_cap=224.97,
                     volume=51782.0, turnover_pct=0.45,
                     chg_5d=-4.85, chg_20d=-6.99, chg_60d=15.06, ma10=20.5),
    "sh603197": dict(price=24.60, prev_close=25.22, change_pct=-2.46,
                     pe_ttm=19.76, pb=1.65, market_cap=52.64,
                     volume=27572.0, turnover_pct=1.31,
                     chg_5d=-11.55, chg_20d=-16.44, chg_60d=-32.45, ma10=26.2),
}

with open(DATA, "r", encoding="utf-8") as f:
    stocks = json.load(f)

removed = []
kept = []
for s in stocks:
    code = s["code"]
    if code not in LIVE:
        kept.append(s)
        continue
    lv = LIVE[code]
    s.update(lv)
    s["above_ma10"] = s["price"] >= s["ma10"]
    # 剔除判定：收盘（盘中14:45近似）< 止损价
    if s["price"] < s["stop_loss"]:
        removed.append(s)
        continue
    kept.append(s)

# 更新保留标的的 analysis / tags / risks 至 11-19 口径
for s in kept:
    if s["code"] == "sh600267":
        s["analysis"]["technical"] = (
            "11-19盘中12.58(-0.71%)随大盘缩量微跌，仍处MA10(13.1)下方短线偏弱；"
            "涨离买点12.0仅+4.8%(维持wait未超15%警戒)；近5日-5.7%/近20日-7.91%区间震荡；"
            "距止损10.5达+19.8%安全垫厚，为持仓中最稳健。")
        s["analysis"]["sector"] = (
            "医药生物板块今日随大盘普跌(化学制药-1.11%/医疗服务-1.46%)；"
            "海正估值底仍在，创新药/CRO仍为中长期资金偏好方向。")
        s["tags"] = ["创新药", "PE/PB双低", "医药", "wait(+4.8%)", "距止损+19.8%安全垫厚"]
    elif s["code"] == "sz000739":
        s["health"] = "warning"
        s["analysis"]["technical"] = (
            "11-19盘中19.42(-0.31%)低位窄幅震荡；跌离买点21.0达-7.5%维持等回踩；"
            "近5日-4.85%/近20日-6.99%深度回调；距止损19.0仅+2.2%(高危警戒)，"
            "破19.0即触发剔除评审。")
        s["analysis"]["sector"] = (
            "医药/CDMO；CXO与原料药资金中长期偏好方向，今日医药整体偏弱，普洛低位抗跌。")
        s["tags"] = ["CDMO龙头", "原料药", "深度回调", "等回踩买点21.0", "高危-距止损+2.2%"]
        s["risks"] = ["距止损19.0仅+2.2%缓冲(高危，逼近止损)", "CDMO订单波动",
                      "原料药价格周期", "近10日无涨停"]

with open(DATA, "w", encoding="utf-8") as f:
    json.dump(kept, f, ensure_ascii=False, indent=2)

print("=== 剔除（破止损）===")
for s in removed:
    buf = (s["price"] - s["stop_loss"]) / s["stop_loss"] * 100
    print(f"  {s['name']}({s['code']}): 现价{s['price']} < 止损{s['stop_loss']} ({buf:+.2f}%)")
print("=== 保留 ===")
for s in kept:
    buf = (s["price"] - s["stop_loss"]) / s["stop_loss"] * 100
    print(f"  {s['name']}({s['code']}): 现价{s['price']} 距止损{buf:+.2f}%")
