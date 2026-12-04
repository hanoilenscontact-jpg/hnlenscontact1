from engine import *
Hf, Lf, Vf = Hh.ffill(limit=5), L.ffill(limit=5), V.fillna(0)
N = 40
BH = Hf.shift(1).rolling(N, min_periods=N - 5).max(); BL = Lf.shift(1).rolling(N, min_periods=N - 5).min()
V20 = Vf.shift(1).rolling(20).mean(); VR = V / V20
HI250 = Hf.shift(1).rolling(250, min_periods=250).max()
L20 = Lf.shift(1).rolling(20).min()
MA20 = Cf.rolling(20).mean()
start = pd.Series(days >= pd.Timestamp('2013-01-01'), index=days)
nen = ((C > BH) & (VR >= 1.5) & (BH / BL - 1 <= 0.20) & (BH / HI250 >= 0.9)).mul(start, axis=0).astype(bool)
ctrl = ((C / HI250 >= 0.88) & (C > Hh.shift(1))).mul(start, axis=0).mul(VNI_UP, axis=0).astype(bool)
SIGS = {'A nen gan dinh VNI>MA50': (nen.mul(VNI_UP, axis=0).astype(bool) & LIQ, VR, False, BL),
        'B nen gan dinh khong loc': (nen & LIQ, VR, False, BL),
        'C doi chung gan dinh 88%': (ctrl & LIQ, -(C / HI250), False, L20)}
cols = list(C.columns); Cv, MAv, Ov, FLv, CLv = Cf.values, MA20.values, O_fill.values, floor_lock.values, ceil_lock.values
O1 = O.values; lastpos = {k: days.get_loc(last_valid[c]) if pd.notna(last_valid[c]) and last_valid[c] in days else nD for k, c in enumerate(cols)}

def exit_idx(c, ie, mode, pe, floor_px):
    """trả về (j bán, giá, lý do). ie = chỉ số ngày mua."""
    if mode == 'G15':
        j = ie + 15
    else:
        stop = floor_px if mode == 'M1' else pe * 0.92
        j = None
        for k in range(ie, min(ie + 120, nD - 1)):
            if k > lastpos[c]: j = k; break
            cl = Cv[k, c]
            if np.isnan(cl): continue
            if cl < stop or cl < MAv[k, c]:
                j = k + 1; break
        if j is None: j = ie + 120
    while j < nD and FLv[j, c]: j += 1
    while j < nD and np.isnan(Ov[j, c]) and j <= lastpos[c]: j += 1
    if j >= nD: return None, None
    if j > lastpos[c]: return j, Cv[lastpos[c], c]
    return j, Ov[j, c]

Ovv = O.values; LIQv = LIQ.values
def basket_ret(i_sig, ie, j):
    m = LIQv[i_sig] & ~np.isnan(Ovv[ie])
    r = Ov[j, m] / Ovv[ie, m] - 1 - FEE
    return np.nanmean(r)

def run(sig, key, asc, flo, mode):
    sv, kv, fv = sig.values, key.values, flo.values
    busy = {}; rows = []
    for i in range(nD - 1):
        cand = np.where(sv[i])[0]
        if not len(cand): continue
        k = kv[i, cand]; order = cand[np.argsort(-k if not asc else k, kind='stable')]
        n = 0
        for c in order:
            if busy.get(c, -1) >= i: continue
            pe = O1[i + 1, c]
            if np.isnan(pe) or CLv[i + 1, c]: continue
            j, px = exit_idx(c, i + 1, mode, pe, fv[i, c])
            if j is None: continue
            busy[c] = j
            rows.append((days[i], cols[c], days[i + 1], pe, days[j], px, j - (i + 1), basket_ret(i, i + 1, j)))
            n += 1
            if n >= 3: break
    t = pd.DataFrame(rows, columns=['sig', 'sym', 'ent', 'pe', 'ex', 'px', 'giu', 'bk'])
    t['ret'] = t.px / t.pe - 1 - FEE; t['ex_r'] = t.ret - t.bk; t['yr'] = t.sig.dt.year
    return t

rows, tabs = [], {}
vy = vni.groupby(vni.index.year).last(); vr = (vy / vy.shift(1) - 1) * 100
for name, (sig, key, asc, flo) in SIGS.items():
    for mode in ('G15', 'M1', 'M2'):
        t = run(sig, key, asc, flo, mode); eq = account(t)
        ey = eq.groupby(eq.index.year).last(); acc = (ey / ey.shift(1) - 1) * 100
        g = t.groupby('yr')
        tab = pd.DataFrame({'lenh': g.size(), 'lai_TB': g.ret.mean() * 100, 'thang': g.ret.apply(lambda x: (x > 0).mean() * 100),
                            'hon_ro': g.ex_r.mean() * 100, 'giu': g.giu.mean()}).reindex(range(2013, 2027))
        tab['lenh'] = tab.lenh.fillna(0).astype(int); tab['TK'] = acc.reindex(tab.index); tab['VNI'] = vr.reindex(tab.index)
        m, tt = tstat(t); m1, t1 = tstat(t, 2013, 2018); m2, t2 = tstat(t, 2019, 2026); cg, dd = cagr(eq)
        w, l = t[t.ret > 0].ret.mean() * 100, t[t.ret <= 0].ret.mean() * 100
        v = f'{name} | {mode}'; tabs[v] = tab
        rows.append((v, len(t), t.ret.mean() * 100, (t.ret > 0).mean() * 100, t.giu.mean(), w, l, m, tt, m1, m2, cg, dd))
        print(v, flush=True)
S = pd.DataFrame(rows, columns=['bien_the', 'lenh', 'lai_TB', 'thang%', 'giu', 'TB_thang', 'TB_thua', 'hon_ro', 't', 'hr13_18', 'hr19_26', 'TK_nam', 'sut_max'])
pd.set_option('display.width', 250); print(S.round(2).to_string())
S.to_csv('out_t6_tong.csv', index=False); pd.to_pickle(tabs, 'out_t6_tabs.pkl')

if __name__ == '__main__':
    sig, key, asc, flo = SIGS['A nen gan dinh VNI>MA50']
    t = run(sig, key, asc, flo, 'M1')
    for r in t.sample(3, random_state=3).itertuples():
        ie = days.get_loc(r.ent); j = days.get_loc(r.ex); c = cols.index(r.sym)
        seg = pd.DataFrame({'close': Cf[r.sym].iloc[ie:j], 'MA20': MA20[r.sym].iloc[ie:j]}).round(0)
        print(r.sym, r.ent.date(), r.pe, 'day nen', round(BL.at[r.sig, r.sym]), '-> ban', r.ex.date(), r.px, 'giu', r.giu)
        print(seg.tail(3).to_string())
