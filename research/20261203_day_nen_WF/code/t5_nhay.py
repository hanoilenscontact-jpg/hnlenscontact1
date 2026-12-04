from engine import *
Hf, Lf, Vf = Hh.ffill(limit=5), L.ffill(limit=5), V.fillna(0)
V20 = Vf.shift(1).rolling(20).mean(); VR = V / V20
HI250 = Hf.shift(1).rolling(250, min_periods=250).max()
start = pd.Series(days >= pd.Timestamp('2013-01-01'), index=days)
for N in (20, 40, 60):
    BH = Hf.shift(1).rolling(N, min_periods=N-3).max(); BL = Lf.shift(1).rolling(N, min_periods=N-3).min()
    for w in (0.15, 0.25):
        for gn, g in (('day', BH/HI250 < 0.75), ('gan dinh', BH/HI250 >= 0.9)):
            s = ((C > BH) & (VR >= 1.5) & (BH/BL-1 <= w) & g).mul(VNI_UP, axis=0).mul(start, axis=0).astype(bool)
            t = pick(s, VR, 15, asc=False); eq = account(t); tab, t2 = year_table(t, 15, eq)
            m, tt = tstat(t2); cg, dd = cagr(eq)
            print(N, w, gn, len(t2), round(t2.ret.mean()*100,2), round(m,2), round(tt,2), round(cg,1), round(dd,1))
