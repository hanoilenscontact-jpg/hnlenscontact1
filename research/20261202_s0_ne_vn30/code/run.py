"""S0 (M0_C0, y nguyen phan_b.py) va S0 + luat ne A8. Du lieu cat 2022-12-31. Luat: ../LUAT_CHOT_TRUOC.md"""
import sys, os, csv, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
R0 = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(R0, "lib"))
import khoa_va_so as K
import factor_lab as fl
fl.END = K.NGAY_KHOA                                  # khoa de thi: moi lan load cat o 2022-12-31
import numpy as np, pandas as pd
import daily_exec as de, exit_rules as er
from vn_gate import swing_gate

N = 20
data = K.DATA
LUAT = os.path.join(HERE, "..", "LUAT_CHOT_TRUOC.md")
OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
rule = "W-FRI"
idx = pd.read_csv(f"{data}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:fl.END]
days = idx["2012-01-01":].index
assert days.max() <= pd.Timestamp(K.NGAY_KHOA)
wk_full = idx.resample(rule).last().dropna()
weeks = wk_full["2012-01-01":].index
C, HI, LIQ, TL = {}, {}, {}, {}
for f in os.listdir(f"{data}/stocks_long"):
    d = fl.load(f"{data}/stocks_long/{f}")
    if len(d) < 60: continue
    s = f[:-4]
    w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    C[s], HI[s] = w["close"], w["high"]
    LIQ[s] = d["value"].rolling(20).mean().resample(rule).last()
    TL[s] = swing_gate(w, k=2)
R = lambda D: pd.DataFrame(D).reindex(weeks)
C, HI, LIQ, TL = R(C), R(HI), R(LIQ), R(TL)
O, Cl = de.daily_panels([f"{data}/stocks_long"], days)
assert Cl.index.max() <= pd.Timestamp(K.NGAY_KHOA)
u = pd.read_csv(f"{data}/universe_history.csv")
lim = {r.symbol: de.LIMIT.get(str(r.exchange).strip(), 0.07) for r in u.itertuples()}
sc = C / HI.rolling(52, min_periods=52).max(); elig = (LIQ >= 1e9) & C.notna()
ok40 = (wk_full >= wk_full.rolling(40).mean()).reindex(weeks).fillna(True)


def tgG_shrink(k=2):
    cur, out, prev = set(), {}, set()
    for t in C.index:
        s = sc.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if ok40.loc[t]:
                if not cur:
                    cur = set(s.sort_values(ascending=False).index[:N])
                else:
                    cur -= set(s[list(cur)].nsmallest(k).index)
                    for x in s.sort_values(ascending=False).index:
                        if len(cur) >= N: break
                        cur.add(x)
            else:
                if cur: cur -= set(s[list(cur)].nsmallest(k).index)
        tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out


def fourth_monday(y, m):
    d = dt.date(y, m, 1)
    while d.weekday() != 0: d += dt.timedelta(days=1)
    return pd.Timestamp(d + dt.timedelta(days=21))


EV = []   # (ngay_cong_bo, ngay_hieu_luc, ma)
for row in csv.DictReader(open(f"{data}/vn30_thay_doi_ro.csv")):
    a = row["ngay_cong_bo"]
    if not a or row["do_tin_cay_ngay_cong_bo"].startswith("THIEU") or a > K.NGAY_KHOA: continue
    eff = pd.Timestamp(row["ngay_hieu_luc"]) if row["ngay_hieu_luc"] else fourth_monday(int(row["ky"][:4]), 1 if row["ky"].endswith("H1") else 7)
    for ma in row["bot"].split(): EV.append((pd.Timestamp(a), eff, ma))


def simulate(tgt_by_week, cost, ne=False, log=None):
    """Ban sao simulate cua phan_b.py (ma=None) + tuy chon luat ne A8."""
    Cf = Cl.ffill()
    last_day = Cl.apply(lambda s: s.last_valid_index())
    dser = pd.Series(days, index=days)
    day_list = list(days); pos = {d: i for i, d in enumerate(day_list)}
    exec_plan = {}
    for wk, tg in tgt_by_week.items():
        x = dser[(dser <= wk) & (dser > wk - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]] + 1 < len(day_list):
            exec_plan[day_list[pos[x.iloc[-1]] + 1]] = tg
    ann = {}
    for a, e, m in EV:
        ann.setdefault(a, []).append((m, e))
    block = {}
    held, pend_buy, pend_sell, stopped = set(), set(), set(), set()
    rets, expo = [0.0], [0.0]; n_trades = 0
    lim_of = lambda s: lim.get(s, 0.07)
    for i in range(1, len(day_list)):
        d, prev = day_list[i], day_list[i - 1]
        if d in exec_plan:
            tg = exec_plan[d]; stopped = set(); pend_sell = held - tg; pend_buy = tg - held
        if ne:
            pend_buy = {s for s in pend_buy if not (s in block and d <= block[s])}
        for s in list(held):
            if last_day[s] is not None and d > last_day[s]:
                held.discard(s); pend_sell.discard(s)
        r, trades, sold, bought = 0.0, 0, {}, {}
        h0 = len(held)
        for s in list(pend_sell):
            if s not in held: pend_sell.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref * (1 - lim_of(s)) * 1.003: continue
            sold[s] = px; held.discard(s); pend_sell.discard(s); trades += 1
        for s in list(pend_buy):
            if s in stopped: pend_buy.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref * (1 + lim_of(s)) * 0.997: continue
            bought[s] = px; pend_buy.discard(s); trades += 1
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c / cp - 1) / N
        for s, px in sold.items(): r += (px / Cf.at[prev, s] - 1) / N
        for s, px in bought.items(): r += (Cl.at[d, s] / px - 1) / N; held.add(s)
        r -= trades * cost / N; n_trades += trades
        rets.append(r); expo.append(max(h0, len(held)) / N)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            if c <= cp * (1 - lim_of(s)) * 1.003: pend_sell.add(s); stopped.add(s); pend_buy.discard(s)
        # luat ne: cuoi phien ngay cong bo
        for m, e in ann.get(d, []):
            if log is not None: log.append(dict(ngay=d.date(), ma=m, dang_giu=m in held, hieu_luc=e.date()))
            if ne:
                block[m] = e
                if m in held: pend_sell.add(m); stopped.add(m); pend_buy.discard(m)
                pend_buy.discard(m)
    return pd.Series(rets, index=days), pd.Series(expo, index=days), n_trades


tg = tgG_shrink(2)
lg = []
r0, e0, n0 = simulate(tg, 0.0015, ne=False, log=lg)
r1, e1, n1 = simulate(tg, 0.0015, ne=True)
yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
mdd = lambda r: ((1 + r).cumprod() / (1 + r).cumprod().cummax() - 1).min()
L = ["## Các lần luật kích hoạt (S0 đang giữ mã khi HOSE công bố loại khỏi VN30)"]
trig = [x for x in lg if x["dang_giu"]]
L.append(f"Tổng sự kiện mã bị loại có ngày công bố: {len(lg)}; S0 đang giữ: **{len(trig)}**")
for x in trig:
    s = x["ma"]; dd = pd.Timestamp(x["ngay"])
    after = Cl[s][Cl.index > dd].dropna()
    p0 = after.iloc[0] if len(after) else np.nan
    eff = pd.Timestamp(x["hieu_luc"]); post = Cl[s][Cl.index >= eff].dropna()
    p1 = post.iloc[min(10, len(post) - 1)] if len(post) else np.nan
    L.append(f"- {x['ngay']} {s}: lãi của mã từ phiên sau công bố đến hiệu lực +10 phiên = {(p1 / p0 - 1) * 100:.1f}% (âm = luật né được lỗ)")
L.append("\n## Từng năm (phí 0,3% cả vòng)\n| Năm | S0 | S0 + né VN30 | Chênh |\n|---|---|---|---|")
y0, y1 = yr(r0), yr(r1)
for y in range(2013, 2023):
    L.append(f"| {y} | {y0[y]*100:.1f}% | {y1[y]*100:.1f}% | {(y1[y]-y0[y])*100:+.2f} điểm % |")
a, b = r0["2013":"2022"], r1["2013":"2022"]
L.append(f"\n2013–2022: S0 {cg(a)*100:.2f}%/năm (vốn dùng TB {e0['2013':'2022'].mean()*100:.0f}% → {cg(a)/e0['2013':'2022'].mean()*100:.1f}% trên vốn thực dùng), sụt {mdd(a)*100:.1f}% | S0 + né {cg(b)*100:.2f}%/năm (vốn dùng {e1['2013':'2022'].mean()*100:.0f}% → {cg(b)/e1['2013':'2022'].mean()*100:.1f}%), sụt {mdd(b)*100:.1f}%. Số lệnh {n0} → {n1}.")
txt = "\n".join(L); print(txt)
open(os.path.join(OUT, "bang.md"), "w").write(txt)
K.ghi_so("A8_ne_VN30", "S0_ban_ma_bi_loai_VN30", LUAT, {"so_bien_the": 1}, {"kich_hoat": len(trig)}, "ghep vao S0, du lieu <=2022")
