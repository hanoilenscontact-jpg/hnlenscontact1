"""C1b PEAD dung LNST (LUAT_CHOT_TRUOC_C1b.md). Chi du lieu den 2022-12-31."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import khoa_va_so as K
import mo_de_thi as MD
import numpy as np, pandas as pd

LUAT = os.path.join(HERE, "..", "LUAT_CHOT_TRUOC_C1b.md")
OUT = os.path.join(HERE, "..", "out_dethi_c1b"); os.makedirs(OUT, exist_ok=True)
CUT = pd.Timestamp("2099-12-31"); START = pd.Timestamp("2023-01-01"); HOLD = 60; NMAX = 20; COST = 0.003
LIM = {"HOSE": 0.07, "HNX": 0.10, "UPCOM": 0.15, "UPCoM": 0.15}

d = pd.read_csv(os.path.join(K.DATA, "financials", "bctc_quy.csv"))
d["qi"] = d.ky.str[:4].astype(int) * 4 + d.ky.str[-1].astype(int) - 1
qe = pd.to_datetime(d.ky.str[:4] + "-" + (d.ky.str[-1].astype(int) * 3).astype(str) + "-01") + pd.offsets.MonthEnd(0)
dt_ = pd.to_datetime(d.ngay_tao, errors="coerce").fillna(pd.to_datetime(d.ngay_cong_bo, errors="coerce"))
d["ngay"] = dt_.where((dt_ - qe).dt.days >= 10)
d["eps"] = d.loi_nhuan_sau_thue
FY = set(pd.read_csv(os.path.join(K.DATA, "financials", "nam_tai_chinh_khac.csv")).ma)
b = pd.read_csv(os.path.join(K.DATA, "financials", "bctc_quy_truoc2018.csv"))
assert (b.don_vi == "ngan_VND").all()
b["qi"] = b.ky.str[:4].astype(int) * 4 + b.ky.str[-1].astype(int) - 1
b["eps"] = b.loi_nhuan_sau_thue * 1000
HIST = {m: dict(zip(g.qi, g.eps)) for m, g in b.groupby("ma")}
d = d[~d.ma.isin(FY)]
SEAM = set()
ev = []
for m, g in d.groupby("ma"):
    e = dict(HIST.get(m, {})); e.update(dict(zip(g.qi, g.eps))); nd = dict(zip(g.qi, g.ngay))
    q18 = 2018 * 4
    for q in g.qi:
        diffs = np.array([e.get(k, np.nan) - e.get(k - 4, np.nan) for k in range(q - 8, q)])
        cur = e.get(q, np.nan) - e.get(q - 4, np.nan)
        if np.isfinite(diffs).all() and np.isfinite(cur) and pd.notna(nd[q]):
            sd = diffs.std(ddof=1)
            if sd > 0:
                ev.append((m, q, nd[q], cur / sd))
                if q - 12 < q18: SEAM.add((m, q))
ev = pd.DataFrame(ev, columns=["ma", "qi", "ngay", "sue"])
ev = ev[ev.ngay <= CUT]
thr = ev.groupby("qi").sue.quantile(0.9); thr1 = ev.groupby("qi").sue.quantile(0.1)
ev["cut_hi"] = ev.qi.map(lambda q: thr.get(q - 1, np.nan)); ev["cut_lo"] = ev.qi.map(lambda q: thr1.get(q - 1, np.nan))

u = pd.read_csv(os.path.join(K.DATA, "universe_history.csv"))
exch = {r.symbol: str(r.exchange).strip() for r in u.itertuples()}
vni = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
vni = vni[vni.index <= CUT]
PX = {}


def px(m):
    if m not in PX:
        try: rows = MD.doc_gia_de_thi(m, tu="2017-01-01")
        except FileNotFoundError: PX[m] = None; return None
        if not rows: PX[m] = None; return None
        df = pd.DataFrame(rows)
        for c in ("open", "close", "volume"): df[c] = pd.to_numeric(df[c], errors="coerce")
        df["date"] = pd.to_datetime(df.date); df = df[(df.close > 0) & (df.open > 0)].set_index("date")
        df["liq"] = (df.close * df.volume).rolling(20, min_periods=15).mean(); df["n"] = np.arange(len(df)) + 1
        PX[m] = df
    return PX[m]


def trade(m, ngay):
    df = px(m)
    if df is None: return None
    after = df[df.index > ngay]
    if len(after) == 0: return None
    prev = df[df.index <= ngay]
    if len(prev) == 0 or not (prev.liq.iloc[-1] >= 1e9 and prev.n.iloc[-1] >= 250): return None
    lim = LIM.get(exch.get(m, "HOSE"), 0.07)
    for i in range(min(3, len(after))):                       # tran: thu toi da 3 phien
        ref = df.close[df.index < after.index[i]].iloc[-1]
        if after.open.iloc[i] < ref * (1 + lim) * 0.997: break
    else: return None
    seg = after.iloc[i:i + HOLD]
    buy, sell = seg.open.iloc[0], seg.close.iloc[-1]
    v0 = vni[vni.index < seg.index[0]].iloc[-1]; v1 = vni[vni.index <= seg.index[-1]].iloc[-1]
    return dict(ma=m, vao=seg.index[0], ra=seg.index[-1], n=len(seg), r=sell / buy - 1 - COST, rv=v1 / v0 - 1,
                cat_cuoi_du_lieu=len(seg) < HOLD, daily=(seg.close / seg.close.shift(1)).fillna(seg.close.iloc[0] / buy) - 1)


def run(sel, nmax=NMAX):
    """Danh muc toi da nmax ma; su kien moi khi da day thi bo."""
    sel = sel.sort_values("ngay"); trades = []; open_until = []
    for r in sel.itertuples():
        t = trade(r.ma, r.ngay)
        if t is None: continue
        open_until = [x for x in open_until if x >= t["vao"]]
        if len(open_until) >= nmax: continue
        open_until.append(t["ra"]); t["qi"] = r.qi; trades.append(t)
    return trades


def port(trades):
    idx = vni.index[vni.index >= START]
    R = pd.Series(0.0, index=idx); U = pd.Series(0.0, index=idx)
    for t in trades:
        dr = t["daily"].reindex(idx).dropna()
        R.loc[dr.index] += dr / NMAX; U.loc[dr.index] += 1 / NMAX
        R.loc[t["vao"]] -= 0.0015 / NMAX; R.loc[t["ra"]] -= 0.0015 / NMAX
    return R, U


hi = ev[(ev.sue >= ev.cut_hi) & (ev.ngay >= START)]; lo = ev[(ev.sue <= ev.cut_lo) & (ev.ngay >= START)]
T = run(hi); TL = run(lo, nmax=10 ** 6)
yrs = sorted(set(pd.Timestamp(t["vao"]).year for t in T))
L = [f"Sự kiện SUE tính được (≤2022): {len(ev)}; theo năm công bố: {ev.groupby(ev.ngay.dt.year).size().to_dict()}",
     f"Decile 10 (tin tốt): {len(hi)} sự kiện → {len(T)} lệnh vào được (đủ thanh khoản, không trần, còn chỗ trong 20 mã)", ""]
ex = lambda ts: np.array([t["r"] - t["rv"] for t in ts])
def tq(ts):
    q = pd.Series([t["r"] - t["rv"] for t in ts], index=[t["qi"] for t in ts]).groupby(level=0).mean()
    return len(q), q.mean(), q.mean() / (q.std(ddof=1) / len(q) ** .5) if len(q) > 1 else np.nan, (q > 0).sum()
nq, mq, tqv, pq = tq(T)
L.append(f"TIN TỐT: lãi vượt VN-Index TB mỗi lệnh sau phí {ex(T).mean()*100:.2f}% ({len(T)} lệnh); theo quý công bố: {nq} quý, TB {mq*100:.2f}%, t = {tqv:.2f}, quý dương {pq}/{nq}")
nl, ml, tl_, pl = tq(TL)
L.append(f"TIN XẤU (mô tả, không giao dịch): TB {ex(TL).mean()*100:.2f}%/sự kiện ({len(TL)}); theo quý: TB {ml*100:.2f}%, t = {tl_:.2f}")
L.append(f"Lệnh bị cắt ở ngày dữ liệu cuối (chưa đủ 60 phiên): {sum(t['cat_cuoi_du_lieu'] for t in T)}")
# ngau nhien: cung ngay mua, chon trong cac ma cong bo cung tuan (moi SUE)
rng = np.random.default_rng(20261202)
ev["tuan"] = ev.ngay.dt.to_period("W")
pool = ev.groupby("tuan").ma.apply(list).to_dict()
R0, U0 = port(T)
yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
rand_y, rand_c, rand_ex = [], [], []
for k in range(100):
    fake = []
    for t in T:
        w = pd.Timestamp(t["vao"]).to_period("W"); cand = pool.get(w, []) + pool.get(w - 1, [])
        cand = [c for c in cand if c != t["ma"]]
        for _ in range(5):
            if not cand: break
            c = cand[rng.integers(len(cand))]
            tt = trade(c, t["vao"] - pd.Timedelta(days=1))
            if tt: tt["qi"] = t["qi"]; fake.append(tt); break
    Rr, _ = port(fake); rand_y.append(yr(Rr)); rand_c.append(cg(Rr)); rand_ex.append(ex(fake).mean())
RY = pd.concat(rand_y, axis=1)
L += ["", "| Năm | PEAD (tổng vốn) | PEAD (vốn thực dùng) | Vốn dùng TB | TB ngẫu nhiên | VN-Index |", "|---|---|---|---|---|---|"]
Y0 = yr(R0); YV = yr(vni.pct_change().fillna(0)[vni.index >= START])
for y in Y0.index:
    ub = U0[str(y)].mean()
    L.append(f"| {y} | {Y0[y]*100:.1f}% | {Y0[y]/ub*100 if ub>0 else float('nan'):.1f}% | {ub*100:.0f}% | {RY.loc[y].mean()*100:.1f}% | {YV[y]*100:.1f}% |")
z = (cg(R0) - np.mean(rand_c)) / np.std(rand_c, ddof=1)
L.append(f"\nCả giai đoạn đề thi 2023–nay: PEAD {cg(R0)*100:.1f}%/năm, TB ngẫu nhiên {np.mean(rand_c)*100:.1f}%/năm, z = {z:.2f}; lãi vượt/lệnh: PEAD {ex(T).mean()*100:.2f}% vs ngẫu nhiên TB {np.mean(rand_ex)*100:.2f}%")
etf = pd.read_csv(os.path.join(K.DATA, "stocks_long", "E1VFVN30.csv"), parse_dates=["date"]).set_index("date")["close"]
etf = etf[etf.index >= START - pd.Timedelta(days=7)]
etf_r = etf.pct_change().reindex(R0.index).fillna(0)
YE = yr(etf_r)
L.append("\n| Năm | PEAD | ETF VN30 (mua giữ) |\n|---|---|---|")
for y in Y0.index: L.append(f"| {y} | {Y0[y]*100:.1f}% | {YE[y]*100:.1f}% |")
tot = (1 + R0).prod() - 1; tote = (1 + etf_r).prod() - 1
L.append(f"\nTổng cộng dồn {R0.index[0].date()} → {R0.index[-1].date()}: PEAD {tot*100:.1f}% vs ETF VN30 {tote*100:.1f}% (sau phí với PEAD; ETF chưa trừ phí mua bán 1 lần)")
y26 = R0.index[-1].year
c1 = tot > tote; c2 = Y0[y26] >= YE[y26]
L.append(f"**Vòng 2 (đề thi): {'QUA' if c1 and c2 else 'TRƯỢT'}** — tổng giai đoạn vượt ETF: {c1}; năm {y26} không thua ETF: {c2} (tiêu chí trong prompt nghiên cứu, chốt trước)")
txt = "\n".join(L); print(txt); open(os.path.join(OUT, "bang.md"), "w").write(txt)
pd.DataFrame([{k: v for k, v in t.items() if k != "daily"} for t in T]).to_csv(os.path.join(OUT, "lenh.csv"), index=False)
K.ghi_so("C1_PEAD", "C1b_DE_THI_2023_nay", LUAT, {"so_bien_the": 0}, {"z": round(float(z), 2)}, "mo de thi (khong tinh them lan thu)")
