#!/usr/bin/env python3
"""2026-11-18 盘中实时价刷新 + 破止损剔除。落实10-14教训：reprice前先刷新真实价。"""
import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "watchlist.json"

# 实时 quote (2026-11-18 盘中14:40快照)
LIVE = {
    "sh600267": dict(price=12.72, prev_close=12.85, change_pct=-1.01, change_5d=-5.0,
                     change_20d=-8.82, change_60d=-9.47, pe_ttm=12.25, pb=1.58,
                     market_cap=150.13, turnover_pct=1.59, volume=187985.0,
                     health="healthy", above_ma10=False,
                     analysis=dict(
                         fundamental="老牌医药龙头。PE 12.25/PB 1.58双低，创新药+CRO+减肥药管线。医药为资金避险与配置方向，估值安全边际高。",
                         technical="11-18盘中12.72(-1.01%)随大盘缩量回落，仍处MA10(13.2)下方短线偏弱；涨离买点12.0仅+6.0%(维持wait未超15%警戒)；近5日-5.0%/近20日-8.82%区间震荡；距止损10.5达+21.1%安全垫厚，为持仓中最稳健。",
                         sector="医药板块今日随大盘普跌；海正抗跌属性一般但估值底仍在；创新药/CRO仍为中长期资金偏好方向。",
                         valuation="PE 12.25倍历史低位，PB 1.58极低，估值安全边际高。"),
                     tags=["创新药", "PE/PB双低", "医药", "wait(+6.0%)", "距止损+21%安全垫厚"],
                     risks=["医药板块波动", "近10日无涨停(纯估值/回调买点逻辑)", "系统性回踩风险", "跌破MA10短线偏弱"],
                     buf=21.14),
    "sz000739": dict(price=19.48, prev_close=19.82, change_pct=-1.72, change_5d=-4.13,
                     change_20d=-8.03, change_60d=-12.47, pe_ttm=28.06, pb=3.52,
                     market_cap=225.66, turnover_pct=0.48, volume=56049.0,
                     health="warning", above_ma10=False,
                     analysis=dict(
                         fundamental="CDMO+原料药+创新药龙头，226亿市值。全球医药外包订单稳健，深度回调后性价比提升。",
                         technical="11-18盘中19.48(-1.72%)继续下行；跌离买点21.0达-7.2%维持等回踩；近5日-4.13%/近20日-8.03%深度回调；距止损19.0仅+2.5%(高危警戒)，破止损即触发剔除评审。",
                         sector="医药/CDMO；CXO与原料药资金中长期偏好方向，今日医药整体偏弱，普洛跟跌。",
                         valuation="PE 28.06合理，PB 3.52中等；深度回调后估值性价比提升，现价低于买点具吸引力但逼近止损。"),
                     tags=["CDMO龙头", "原料药", "深度回调", "等回踩买点21.0", "高危-距止损+2.5%"],
                     risks=["距止损19.0仅+2.5%缓冲(高危，逼近止损)", "CDMO订单波动", "原料药价格周期", "近10日无涨停"],
                     buf=2.53),
    "sh603197": dict(price=25.15, prev_close=25.77, change_pct=-2.41, change_5d=-12.22,
                     change_20d=-15.89, change_60d=-30.94, pe_ttm=20.2, pb=1.68,
                     market_cap=53.82, turnover_pct=1.84, volume=38824.0,
                     health="warning", above_ma10=False,
                     analysis=dict(
                         fundamental="汽车智能底盘龙头(TPMS全球领先，空气悬架/传感器放量)。2026H1归母净利+95.8%，Q2+386%，受益智能驾驶渗透与出口。PE 20.2倍合理。",
                         technical="11-18盘中25.15(-2.41%)加速下行，盘中最低24.92已逼近止损；跌离买点27.5达-8.6%维持等回踩；近5日-12.22%/近20日-15.89%深度回调；距止损25.0仅+0.6%(极度高危，明日破25.0即剔除评审)，已失守MA10(26.61)。",
                         sector="汽车零部件(板块今日分化，5日净流入边际走弱)；智能驾驶主线仍具中期逻辑，但板块持续性降温<70。",
                         valuation="PE 20.2倍(零部件中低位)，PB 1.68；+95.8%增速对应PEG<0.3，估值安全边际高。"),
                     tags=["智能底盘", "TPMS龙头", "汽车零部件", "业绩高增+95.8%", "极危-距止损+0.6%"],
                     risks=["距止损25.0仅+0.6%缓冲(极危，明日破位即剔除)", "已失守MA10", "汽车零部件价格竞争", "板块momentum走弱"],
                     buf=0.6),
}

stocks = json.loads(DATA.read_text(encoding="utf-8"))
out = []
removed = []
for s in stocks:
    code = s["code"]
    if code == "sh600391":
        removed.append(f"{s['name']}({code}) 现价32.80 < 止损35.6，今日跌停-9.99%破止损出局")
        continue
    if code in LIVE:
        d = LIVE[code]
        for k in ["price", "prev_close", "change_pct", "change_5d", "change_20d", "change_60d",
                  "pe_ttm", "pb", "market_cap", "turnover_pct", "volume", "health", "above_ma10"]:
            s[k] = d[k]
        s["analysis"] = d["analysis"]
        s["tags"] = d["tags"]
        s["risks"] = d["risks"]
        s["_buf"] = d["buf"]
    out.append(s)

DATA.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("刷新完成，剩余持仓:", len(out))
for s in out:
    print(f"  {s['name']:6s} price={s['price']:7.2f} stop={s['stop_loss']:6.2f} buf={s['_buf']:+.2f}% health={s['health']}")
print("剔除:", removed)
