import sys; sys.path.insert(0, "/home/claude/rr"); sys.path.insert(0, "/home/claude/z")
import runpy, io, contextlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
import test1_rr as t1
from test1_rr import Oa, Ha, La, Ca, cal, n, C, COST, at_floor, swing_low
account = g["account"]; t1g = g["t1"]
H, L = t1g.H, t1g.L
pct = C / H.rolling(250, min_periods=200).max(); VR = t1g.VR; clv = (C - L) / (H - L); ma = lambda k: C.rolling(k).mean()
base = (clv >= .65) & (clv <= .85) & (C > C.shift(1)) & (ma(5) > ma(20)) & (t1g.sc >= 2) & t1g.U & t1g.VNIup & t1g.gapok
cand = base & (VR >= 1.0) & (pct >= .88)
d0 = g["lst"](t1g.pick(cand), "ATO"); d0["nen"] = g["nen_ato"].reindex(d0.ngay).values
print("Ban 4:", len(d0))
EMA20 = C.ewm(span=20, adjust=False).mean().values
U3 = (t1g.U & t1g.gapok).values; Cf = C.ffill().values
pos = {d: i for i, d in enumerate(cal)}

def run(t, j, stype, k, maxd=121):
    e = t + 1; entry = Oa[e, j]
    stop = np.nan
    if stype == 'S2':
        s2 = EMA20[t, j] * 0.99
        if s2 < entry: stop = s2
    if np.isnan(stop): stop = swing_low(j, t, entry)
    if np.isnan(stop): return None
    R = entry - stop; tgt = entry + k * R
    breached = False; lastpx = entry; last_i = e
    for i in range(e, min(e + maxd, n)):
        if np.isnan(Ca[i, j]): continue
        lastpx = Ca[i, j]; last_i = i
        hit = La[i, j] <= stop
        if i < t + 3: breached |= hit; continue
        if breached or hit:
            if at_floor(j, i): breached = True; continue
            px = Oa[i, j] if (breached or Oa[i, j] <= stop) else stop
            return i, px / entry - 1 - COST, 'cat_lo'
        if Ha[i, j] >= tgt: return i, max(Oa[i, j], tgt) / entry - 1 - COST, 'chot_loi'
    return last_i, lastpx / entry - 1 - COST, 'het_han'

def basket(t, e, k):
    m = U3[t] & ~np.isnan(Oa[e])
    return np.nanmean(Cf[k, m] / Oa[e, m] - 1 - COST)

yrs = list(range(2013, 2027)); vni = pd.read_pickle('bang_chung_full.pkl')[1]
cg = lambda s: ((1 + s).prod() ** (1 / len(s)) - 1) * 100
def summarize(d, nm):
    d = d.copy(); d['x'] = d.r - d.nen
    ay, dd = account(d); ay = ay.reindex(yrs).fillna(0)
    gr = d.groupby('nam')
    tab = pd.DataFrame({'lenh': gr.size(), 'lai_TB': gr.r.mean() * 100, 'thang': gr.r.apply(lambda r: (r > 0).mean() * 100), 'hon_ro': gr.x.mean() * 100}).reindex(yrs)
    tab['TK'] = ay * 100; tab['VNI'] = vni.reindex(yrs).values
    # sụt vốn lớn nhất toàn kỳ: dựng lại từ account
    m = d.groupby(d.ngay.dt.to_period('M')).x.mean(); tt = m.mean() / m.std() * np.sqrt(len(m))
    row = (nm, len(d), d.r.mean() * 100, (d.r > 0).mean() * 100, d.giu.mean(), d.x.mean() * 100, tt,
           cg(ay), cg(ay.loc[2013:2019]), cg(ay.loc[2020:2026]), dd.min() * 100)
    return tab, row

rows, tabs = [], {}
d0['giu'] = 16; tab, row = summarize(d0, 'Ban 4 giu 15 phien'); tabs[row[0]] = tab; rows.append(row)
for stype in ('S1', 'S2'):
    for k in (1.5, 2.0):
        out = []
        for x in d0.itertuples():
            t = pos[x.ngay]; o = run(t, x.j, stype, k)
            if o is None: continue
            ri, r, why = o
            out.append(dict(ngay=x.ngay, ma=x.ma, vi=t + 1, ri=ri, j=x.j, gv=Oa[t + 1, x.j], r=r, nam=x.nam, nen=basket(t, t + 1, ri), giu=ri - t, why=why))
        d = pd.DataFrame(out)
        nm = f"{'Cat duoi day swing' if stype == 'S1' else 'Cat duoi EMA20'} | chot {k}R"
        tab, row = summarize(d, nm); tabs[nm] = tab; rows.append(row)
        print(nm, d.why.value_counts().to_dict(), flush=True)
R = pd.DataFrame(rows, columns=['bien_the', 'lenh', 'lai_TB', 'thang', 'giu', 'hon_ro', 't', 'TK', 'TK_13_19', 'TK_20_26', 'sut_nam_max'])
pd.set_option('display.width', 250); print(R.round(2).to_string(index=False))
pd.to_pickle((R, tabs), 't16.pkl')
