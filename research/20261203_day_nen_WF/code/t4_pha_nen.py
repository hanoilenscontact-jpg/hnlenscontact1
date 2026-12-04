from engine import *
N = 40
Hf, Lf, Vf = Hh.ffill(limit=5), L.ffill(limit=5), V.fillna(0)
BH = Hf.shift(1).rolling(N, min_periods=N - 5).max()
BL = Lf.shift(1).rolling(N, min_periods=N - 5).min()
W = BH / BL - 1
W10 = Hf.shift(1).rolling(10).max() / Lf.shift(1).rolling(10).min() - 1
V10 = Vf.shift(1).rolling(10).mean(); V40 = Vf.shift(1).rolling(N).mean(); V20 = Vf.shift(1).rolling(20).mean()
HI250 = Hf.shift(1).rolling(250, min_periods=250).max()
VR = V / V20
POS = BH / HI250
brk = (C > BH) & (VR >= 1.5) & (W <= 0.20)
full = brk & (W10 <= 0.6 * W) & (V10 < V40)
start = pd.Series(days >= pd.Timestamp('2013-01-01'), index=days)
grp = {'day': POS < 0.75, 'giua': (POS >= 0.75) & (POS < 0.90), 'gan dinh': POS >= 0.90}
rows, tabs, trades = [], {}, {}
def run(name, s, key, asc):
    s = s.mul(start, axis=0).astype(bool)
    t = pick(s, key, 15, asc=asc); eq = account(t); tab, t2 = year_table(t, 15, eq)
    m, tt = tstat(t2); m1, t1 = tstat(t2, 2013, 2018); m2, t2b = tstat(t2, 2019, 2026); cg, dd = cagr(eq)
    rows.append((name, len(t2), t2.ret.mean() * 100, (t2.ret > 0).mean() * 100, m, tt, m1, t1, m2, t2b, cg, dd))
    tabs[name] = tab; trades[name] = t2; print(name, flush=True)
for bn, b in (('co ban', brk), ('du', full)):
    for gn, g in grp.items():
        for fn in ('khong loc', 'VNI>MA50'):
            s = b & g
            if fn != 'khong loc': s = s.mul(VNI_UP, axis=0).astype(bool)
            run(f'{bn} | {gn} | {fn}', s, VR, False)
ctrl = ((C / HI250 >= 0.88) & (C > Hh.shift(1))).mul(VNI_UP, axis=0).astype(bool)
run('DOI CHUNG gan dinh 88% | VNI>MA50', ctrl, -(C / HI250), True)
S = pd.DataFrame(rows, columns=['bien_the', 'lenh', 'lai_TB', 'thang%', 'hon_ro', 't', 'hr13_18', 't13_18', 'hr19_26', 't19_26', 'TK_nam', 'sut_max'])
pd.set_option('display.width', 250); print(S.round(2).to_string())
S.to_csv('out_t4_tong.csv', index=False); pd.to_pickle((tabs, trades), 'out_t4.pkl')
# câu hỏi phụ: lệnh đối chứng có/không có phá nền cùng ngày
t = trades['DOI CHUNG gan dinh 88% | VNI>MA50']
for nm, b in (('co ban', brk), ('du', full)):
    f = np.array([bool(b.at[r.sig, r.sym]) for r in t.itertuples()])
    for lab, mk in (('co pha nen', f), ('khong', ~f)):
        x = t[mk]; mon = x.groupby(x.sig.dt.to_period('M')).ex_r.mean()
        print('doi chung', nm, lab, len(x), round(x.ret.mean()*100, 2), round(x.ex_r.mean()*100, 2), round(mon.mean()/mon.std()*np.sqrt(len(mon)), 2))
