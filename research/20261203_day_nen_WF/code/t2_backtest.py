from engine import *
import sys
START = days >= pd.Timestamp('2013-01-01')
startmask = pd.Series(START, index=days)
D1 = (DIST <= 1.05)
D2 = D1.rolling(5, min_periods=1).max().astype(bool) & (C > Hh.shift(1))
R1 = RSI14 < 30
R2 = (RSI2 < 10) & (C > MA200)
SIG = {'D1 gan day 52T': (D1, DIST), 'D2 gan day + bat': (D2, DIST),
       'R1 RSI14<30': (R1, RSI14), 'R2 RSI2<10 tren MA200': (R2, RSI2)}
rows, tabs = [], {}
for name, (sig, key) in SIG.items():
    for H in (5, 15):
        for filt in ('khong loc', 'VNI>MA50'):
            s = sig.copy()
            s = s.mul(startmask, axis=0).astype(bool)
            if filt != 'khong loc': s = s.mul(VNI_UP.astype(bool), axis=0).astype(bool)
            t = pick(s, key, H)
            eq = account(t)
            tab, t2 = year_table(t, H, eq)
            m, tt = tstat(t2)
            m1, t1 = tstat(t2, 2013, 2018); m2, t2b = tstat(t2, 2019, 2026)
            cg, dd = cagr(eq)
            v = f'{name} | H{H} | {filt}'
            tabs[v] = tab
            rows.append((v, len(t2), t2.ret.mean() * 100, (t2.ret > 0).mean() * 100, m, tt, m1, t1, m2, t2b, cg, dd))
            print(v, flush=True)
S = pd.DataFrame(rows, columns=['bien_the', 'lenh', 'lai_TB', 'thang%', 'hon_ro', 't', 'hr13_18', 't13_18', 'hr19_26', 't19_26', 'TK_nam', 'sut_max'])
vc, _ = cagr(pd.Series(vni.values, index=days))
pd.set_option('display.width', 250)
print(S.round(2).to_string()); print('VNI/nam 2013-', round(vc, 2))
S.to_csv('out_t2_tong.csv', index=False)
pd.to_pickle(tabs, 'out_t2_tabs.pkl')
