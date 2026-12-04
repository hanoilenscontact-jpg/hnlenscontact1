import sys; sys.path.insert(0, "/home/claude/rr"); sys.path.insert(0, "/home/claude/z")
import runpy, io, contextlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
import test1_rr as t1
from test1_rr import Oa, Ha, La, Ca, cal, n, C, U, gapok, COST, at_floor, VR
account = g["account"]
Uv, Gv = (U & gapok).values, gapok.values
VNIup = t1.VNIup[:, 0]; VRv = VR.values
Cf = C.ffill().values

def swings(x, kind):
    """điểm swing 7 phiên, trả về mảng bool tại q (xác nhận ở q+3)"""
    s = pd.Series(x)
    w = s.rolling(7, center=True)
    m = (w.min() if kind == 'low' else w.max()).values
    return (x == m) & ~np.isnan(x)

def line_at(p1, v1, p2, v2, i): return v1 + (v2 - v1) * (i - p1) / (p2 - p1)

def bull(i, h, lo, c, o):
    rg = h[i] - lo[i]
    return c[i] > o[i] and c[i] > c[i - 1] and rg > 0 and (c[i] - lo[i]) / rg >= 0.5

def signals_up(j, confl):
    h, lo, c, o = Ha[:, j], La[:, j], Ca[:, j], Oa[:, j]
    SL, SH = swings(lo, 'low'), swings(h, 'high')
    out = []; lows = []; highs = []
    far = False; first = None; key = None
    for i in range(10, n - 2):
        q = i - 3
        if SL[q]: lows.append(q); far = False; first = None
        if SH[q]: highs.append(q)
        if len(lows) < 3 or np.isnan(c[i]): continue
        p1, p2 = lows[-2], lows[-1]
        if lo[p2] <= lo[p1]: continue
        # >=3 điểm chạm
        touches = [p for p in lows[:-2] if p2 - p <= 120 and abs(lo[p] / line_at(p1, lo[p1], p2, lo[p2], p) - 1) <= 0.02]
        if not touches: continue
        p0 = min(touches)
        if (key != (p1, p2)):
            key = (p1, p2)
            seg = np.arange(p0, i)
            ln = line_at(p1, lo[p1], p2, lo[p2], seg)
            broken = np.nanmin(c[seg] / ln) < 0.98
        if broken: continue
        L = line_at(p1, lo[p1], p2, lo[p2], i)
        if c[i] < L * 0.98: broken = True; continue
        zlo, zhi = L * 0.99, L * 1.01
        if confl:
            lev = [h[p] for p in highs if i - p <= 120 and p < i - 3 and np.nanmax(c[p + 1:i]) > h[p] and abs(h[p] / L - 1) <= 0.03]
            if not lev: continue
            R = max(lev)
            zlo, zhi = min(L, R) * 0.99, max(L, R) * 1.01
        was_far = far
        if c[i] >= L * 1.05: far = True
        if was_far and first is None and lo[i] <= zhi and c[i] >= zlo: first = i
        if first is not None:
            if c[i] < zlo or i > first + 3: first = None; far = False; continue
            if bull(i, h, lo, c, o) and c[i] >= zlo:
                if Uv[i, j]: out.append((i, j, lo[i] * 0.999, 'RR3'))
                first = None; far = False
    return out

def signals_c2(j):
    h, lo, c, o = Ha[:, j], La[:, j], Ca[:, j], Oa[:, j]
    SH = swings(h, 'high')
    out = []; highs = []; setup = None
    for i in range(10, n - 2):
        q = i - 3
        if SH[q]: highs.append(q)
        if np.isnan(c[i]) or np.isnan(c[i - 1]): continue
        if setup is not None:
            b, blo, bhi = setup
            if c[i] < blo or i > b + 15: setup = None
            elif lo[i] <= bhi and bull(i, h, lo, c, o) and (c[i] - o[i]) / (h[i] - lo[i]) >= 0.5:
                if Uv[i, j]: out.append((i, j, blo, 'SWING'))
                setup = None
            continue
        if len(highs) < 3: continue
        p1, p2 = highs[-2], highs[-1]
        if h[p2] >= h[p1]: continue
        touches = [p for p in highs[:-2] if p2 - p <= 120 and abs(h[p] / line_at(p1, h[p1], p2, h[p2], p) - 1) <= 0.02]
        if not touches: continue
        p0 = min(touches)
        seg = np.arange(p0, i)
        if np.nanmax(c[seg] / line_at(p1, h[p1], p2, h[p2], seg)) > 1.02: continue
        Lb, Lp = line_at(p1, h[p1], p2, h[p2], i), line_at(p1, h[p1], p2, h[p2], i - 1)
        if c[i] > Lb and c[i - 1] <= Lp and c[i] > o[i]:
            setup = (i, lo[i], h[i])
    return out

def swing_highs_above(j, t, px):
    hi = Ha[max(0, t - 255):t + 1, j]; lv = []
    for q in range(5, len(hi) - 5):
        w = hi[q - 5:q + 6]
        if np.isnan(w).any(): continue
        if hi[q] == w.max() and hi[q] > px: lv.append(hi[q])
    return sorted(lv)

def exit_v(t, j, stop, kind):
    e = t + 1; entry = Oa[e, j]
    if np.isnan(entry) or stop >= entry: return None
    R = entry - stop
    if kind == 'RR3': t1_, t2_ = entry + 3 * R, None
    else:
        lv = swing_highs_above(j, t, entry)
        t1_ = lv[0] if len(lv) >= 1 else entry + 2 * R
        t2_ = lv[1] if len(lv) >= 2 else max(entry + 4 * R, t1_ * 1.02)
    half_done = False; realized = 0.0; breached = False; lastpx = entry; last_i = e
    for i in range(e, min(e + 60, n)):
        if np.isnan(Ca[i, j]): continue
        lastpx = Ca[i, j]; last_i = i
        hit = La[i, j] <= stop
        if i < t + 3: breached |= hit; continue
        if breached or hit:
            if at_floor(j, i): breached = True; continue
            px = Oa[i, j] if (breached or Oa[i, j] <= stop) else stop
            rem = px / entry - 1
            r = (0.5 * realized + 0.5 * rem) if half_done else rem
            return i, r - COST
        if kind == 'RR3':
            if Ha[i, j] >= t1_: return i, max(Oa[i, j], t1_) / entry - 1 - COST
        else:
            if not half_done and Ha[i, j] >= t1_:
                half_done = True; realized = max(Oa[i, j], t1_) / entry - 1; stop = entry
            if half_done and Ha[i, j] >= t2_:
                return i, 0.5 * realized + 0.5 * (max(Oa[i, j], t2_) / entry - 1) - COST
    rem = lastpx / entry - 1
    return last_i, ((0.5 * realized + 0.5 * rem) if half_done else rem) - COST

def build(rows):
    S = pd.DataFrame(rows, columns=['t', 'j', 'stop', 'kind'])
    S = S[S.t >= np.searchsorted(cal, pd.Timestamp('2013-01-01'))]
    S['vr'] = VRv[S.t.values, S.j.values]
    S = S.sort_values(['t', 'vr'], ascending=[True, False])
    keep, last, cnt = [], {}, {}
    for x in S.itertuples():
        if cnt.get(x.t, 0) >= 3: continue
        if x.j in last and x.t - last[x.j] < 15: continue
        if not Gv[x.t, x.j]: continue
        keep.append(x.Index); last[x.j] = x.t; cnt[x.t] = cnt.get(x.t, 0) + 1
    return S.loc[keep].reset_index(drop=True)

def basket(t, e, k):
    m = Uv[t] & ~np.isnan(Oa[e])
    return np.nanmean(Cf[k, m] / Oa[e, m] - 1 - COST)

def trades(S, mode, vfilter):
    out = []
    for x in S.itertuples():
        if vfilter and not VNIup[x.t]: continue
        e = x.t + 1; gv = Oa[e, x.j]
        if mode == 'G15':
            ri = x.t + 16
            if ri >= n or np.isnan(gv): continue
            r = Cf[ri, x.j] / gv - 1 - COST
        else:
            o = exit_v(x.t, x.j, x.stop, x.kind)
            if o is None: continue
            ri, r = o
        out.append(dict(ngay=cal[x.t], ma=C.columns[x.j], vi=e, ri=ri, j=x.j, gv=gv, r=r, nen=basket(x.t, e, ri), giu=ri - e + 1))
    d = pd.DataFrame(out); d['nam'] = d.ngay.dt.year; d['x'] = d.r - d.nen
    return d

def tm(d, lo=2013, hi=2026):
    z = d[(d.nam >= lo) & (d.nam <= hi)]
    m = z.groupby(z.ngay.dt.to_period('M')).x.mean()
    return m.mean() * 100, m.mean() / m.std() * np.sqrt(len(m)) if len(m) > 3 else np.nan

if __name__ == '__main__':
    raw = {'T1': [], 'C1': [], 'C2': []}
    for j in range(C.shape[1]):
        if not Uv[:, j].any(): continue
        raw['T1'] += signals_up(j, False); raw['C1'] += signals_up(j, True); raw['C2'] += signals_c2(j)
    print({k: len(v) for k, v in raw.items()}, flush=True)
    vni = pd.read_pickle('bang_chung_full.pkl')[1]
    yrs = list(range(2013, 2027)); rows = []; tabs = {}
    cg = lambda s: ((1 + s).prod() ** (1 / len(s)) - 1) * 100
    for k, rw in raw.items():
        S = build(rw)
        for mode in ('G15', 'V'):
            for vf in (False, True):
                d = trades(S, mode, vf)
                ay, dd = account(d); ay = ay.reindex(yrs).fillna(0)
                gr = d.groupby('nam')
                tab = pd.DataFrame({'lenh': gr.size(), 'lai_TB': gr.r.mean() * 100, 'thang': gr.r.apply(lambda r: (r > 0).mean() * 100),
                                    'hon_ro': gr.x.mean() * 100}).reindex(yrs)
                tab['lenh'] = tab.lenh.fillna(0).astype(int); tab['TK'] = ay * 100; tab['VNI'] = vni.reindex(yrs).values
                m, tt = tm(d); m1, t1_ = tm(d, 2013, 2019); m2, t2_ = tm(d, 2020, 2026)
                nm = f"{k} | {mode} | {'VNI>MA50' if vf else 'khong loc'}"; tabs[nm] = tab
                rows.append((nm, len(d), d.r.mean() * 100, (d.r > 0).mean() * 100, d.giu.mean(), m, tt, m1, t1_, m2, t2_,
                             cg(ay), cg(ay.loc[2013:2019]), cg(ay.loc[2020:2026])))
                print(nm, flush=True)
    R = pd.DataFrame(rows, columns=['bien_the', 'lenh', 'lai_TB', 'thang', 'giu', 'hon_ro', 't', 'hr_13_19', 't_13_19', 'hr_20_26', 't_20_26', 'TK', 'TK_13_19', 'TK_20_26'])
    pd.set_option('display.width', 250); print(R.round(2).to_string(index=False))
    print('VNI 2013-26 %.1f' % cg(vni.reindex(yrs) / 100))
    pd.to_pickle((R, tabs, raw), 't15.pkl')
