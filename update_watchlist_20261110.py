#!/usr/bin/env python3
"""Refresh watchlist.json with real-time 2026-11-10 quotes + updated analysis.
Prices/PE/PB/market_cap from westock quote; MA10 from kline; analysis/health/rating/score recomputed.
reprice.py will then recompute gap/entry_type/trailing (it only reads price+buy_low+health)."""
import json
from pathlib import Path

WEB = Path("/Users/apple/WorkBuddy/automation-2026-07-14-01-18-22/web")
F = WEB / "data" / "watchlist.json"

updates = {
    "sh600267": {
        "price": 13.22, "prev_close": 13.38, "change_pct": -1.20,
        "change_5d": 3.52, "change_20d": 14.76, "pe_ttm": 12.73, "pb": 1.64,
        "market_cap": 156.03, "ma10": 13.20, "above_ma10": True, "turnover_pct": 1.91,
        "health": "healthy", "rating": "推荐", "score": 73, "action": "watch",
        "analysis": {
            "fundamental": "老牌医药龙头。PE 12.73/PB 1.64双低，创新药+CRO+减肥药管线。医药为资金避险与配置方向，估值安全边际高。",
            "technical": "11-10收13.22(-1.20%)；涨离买点12.0达+10.17%(轻微踏空，临界15%警戒线)；5日+3.52%/20日+14.76%震荡上行；距止损10.5达+25.9%安全垫厚；MA10 13.20，价略高于均线。",
            "sector": "医药板块今日随大盘分化偏弱(化学制药-0.10%/中药+0.01%近乎平盘)，海正缩量微跌抗跌；创新药/CRO仍为中长期资金偏好方向。",
            "valuation": "PE 12.73倍历史低位，PB 1.64极低，估值安全边际高。"
        },
        "tags": ["创新药", "PE/PB双低", "医药", "逆势抗跌", "wait(+10.2%)"],
        "risks": ["医药板块波动", "短期涨离买点+10.2%逼近15%警戒", "系统性回踩风险", "近10日无涨停(纯估值/回调买点逻辑)"]
    },
    "sz000739": {
        "price": 20.67, "prev_close": 21.38, "change_pct": -3.32,
        "change_5d": 0.63, "change_20d": -16.52, "pe_ttm": 29.78, "pb": 3.74,
        "market_cap": 239.45, "ma10": 20.69, "above_ma10": False, "turnover_pct": 0.87,
        "health": "healthy", "rating": "备选", "score": 65, "action": "watch",
        "analysis": {
            "fundamental": "CDMO+原料药+创新药龙头，239.45亿市值。全球医药外包订单稳健，深度回调后性价比提升。",
            "technical": "11-10收20.67(-3.32%)；跌离买点21.0达-1.57%维持等回踩；5日+0.63%/20日-16.52%深度回调修复中；距止损19.0达+8.8%缓冲；MA10 20.69，价略低于均线。",
            "sector": "医药/CDMO；CXO与原料药资金中长期偏好方向，今日医药整体偏弱。",
            "valuation": "PE 29.78合理，PB 3.74中等；深度回调后估值性价比提升，现价低于买点具吸引力。"
        },
        "tags": ["CDMO龙头", "原料药", "深度回调", "等回踩买点21.0", "缓冲+8.8%"],
        "risks": ["距止损19.0仅+8.8%缓冲", "CDMO订单波动", "原料药价格周期", "回踩未到位则观望", "近10日无涨停"]
    },
    "sh600391": {
        "price": 42.08, "prev_close": 43.30, "change_pct": -2.82,
        "change_5d": 9.30, "change_20d": 8.51, "pe_ttm": 231.56, "pb": 7.67,
        "market_cap": 138.92, "ma10": 40.67, "above_ma10": True, "turnover_pct": 3.70,
        "health": "warning", "rating": "备选", "score": 69, "action": "watch",
        "analysis": {
            "fundamental": "2026H1归母净利同比-40.81%(未破-50%但偏弱)，Q2同比+161.69%环比改善。PE(TTM)231.56极高，估值透支明显。",
            "technical": "11-10收42.08(-2.82%)；涨离买点35.5达+18.54%(深度踏空)；5日+9.30%/20日+8.51%高位震荡；距止损35.6达+18.2%缓冲；MA10 40.67，价高于均线。",
            "sector": "航天装备Ⅱ(事件驱动，今日+3.61%领涨且5日/20日主力净流入双正+5.67/+6.09亿强持续)；军工今日整体走强，航发跟随。",
            "valuation": "PE 231.56极高，估值安全边际低；仅事件驱动逻辑。"
        },
        "tags": ["军工", "航空发动机", "warning-PE极高", "踏空放弃(+18.5%)", "移动止盈38.71"],
        "risks": ["PE 231.56极高", "净利同比-40.81%", "趋势走弱", "距止损35.6仅+18.2%缓冲", "建议移动止盈锁定利润"]
    },
    "sh603197": {
        "price": 27.41, "prev_close": 26.43, "change_pct": 3.71,
        "change_5d": 6.78, "change_20d": -6.80, "pe_ttm": 22.02, "pb": 1.83,
        "market_cap": 58.66, "ma10": 26.61, "above_ma10": True, "turnover_pct": 2.47,
        "health": "healthy", "rating": "推荐", "score": 78, "action": "watch",
        "analysis": {
            "fundamental": "汽车智能底盘龙头(TPMS全球领先，空气悬架/传感器放量)。2026H1归母净利+95.8%，Q2+386%，受益智能驾驶渗透与出口。PE 22.02倍合理。",
            "technical": "11-10收27.41(+3.71%)，脱离52周低点25.36并站回MA10(26.61)；跌离买点27.5达-0.33%维持等回踩；5日+6.78%/20日-6.80%回踩买点区反弹；距止损25.0达+9.6%缓冲，破位风险解除。",
            "sector": "汽车零部件(前强持续方向，今日+2.27%且5日/20日主力净流入双正+31.3/+8.8亿重新转强)；此前破位警戒随反弹解除。",
            "valuation": "PE 22.02倍(零部件中低位)，PB 1.83；+95.8%增速对应PEG<0.3，估值安全边际高。"
        },
        "tags": ["智能底盘", "TPMS龙头", "汽车零部件", "回踩买点27.5", "业绩高增+95.8%", "缓冲+9.6%距止损"],
        "risks": ["距止损25.0仅+9.6%缓冲", "汽车零部件价格竞争", "出口贸易摩擦", "板块momentum波动"]
    }
}

with open(F, "r", encoding="utf-8") as f:
    data = json.load(f)

for s in data:
    u = updates.get(s["code"])
    if not u:
        continue
    for k, v in u.items():
        s[k] = v

with open(F, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✓ watchlist.json 已刷新（2026-11-10 实时）")
for s in data:
    print(f"  {s['name']:6s} {s['price']:7.2f}  {s['change_pct']:+6.2f}%  health={s['health']}")
