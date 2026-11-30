"""Mo ta (khong phai phep thu chien luoc): tuong quan thu hang cheo giua cac chi bao ky thuat pho bien,
cuoi moi thang 2012-2026, ro GTGD >= 1 ty. Va kha nang du bao lai 20 phien toi (IC = tuong quan thu hang)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ["20261129_ssrn_dot2", "20261129_stoch3", "20261129_stochrsi"]: sys.path.insert(0, os.path.join(HERE, "..", "..", p, "code"))
import numpy as np, pandas as pd
import common2 as C, ind3, stochrsi as SR, signals2 as G2
M, c = C.market()
Hf = pd.DataFrame(M.H).ffill().values; Lf = pd.DataFrame(M.L).ffill().values; Cf = M.Cf
P = pd.DataFrame(Cf)
ema = lambda n: P.ewm(span=n, adjust=False, min_periods=n).mean()
macd = (ema(12) - ema(26)); hist = (macd - macd.ewm(span=9, adjust=False).mean()) / P
bb = (P - P.rolling(20).mean()) / P.rolling(20).std()
I = {"Stoch(14,3,3)": ind3.stoch_slow(Hf, Lf, Cf, 14), "Stoch(8,3,3)": ind3.stoch_slow(Hf, Lf, Cf, 8),
     "RSI14": SR.rsi_wilder(Cf, 14).values, "StochRSI": SR.stoch_k(Cf),
     "Gia/MA20": (P / P.rolling(20).mean()).values, "Gia/MA50": (P / P.rolling(50).mean()).values,
     "MACD hist": hist.values, "Bollinger %": bb.values, "Gan dinh 52 tuan": G2.SIGNALS["High52"](c)}
fwd = P.shift(-20).values / Cf - 1
names = list(I); rows = []; ic = {n: [] for n in names}
for t in c.ME:
    if M.days[t].year < 2012 or t + 20 >= len(M.days): continue
    e = M.elig[t] & np.all([np.isfinite(I[n][t]) for n in names], axis=0) & np.isfinite(fwd[t])
    if e.sum() < 50: continue
    R = pd.DataFrame({n: I[n][t, e] for n in names}).rank()
    rows.append(R.corr().values)
    f = pd.Series(fwd[t, e]).rank()
    for n in names: ic[n].append(np.corrcoef(R[n], f)[0, 1])
Cm = pd.DataFrame(np.mean(rows, axis=0), index=names, columns=names)
pd.set_option("display.width", 250)
print("TUONG QUAN THU HANG TB (cuoi thang 2012–2026):"); print(Cm.round(2).to_string())
print("\nKHA NANG DU BAO LAI 20 PHIEN TOI (IC TB; >0 = diem cao lai cao), ty le thang IC>0, t-thong ke:")
for n in names:
    x = np.array(ic[n]); print(f"  {n:18s} IC {x.mean():+.3f} | IC>0 {np.mean(x>0)*100:3.0f}% thang | t {x.mean()/x.std()*np.sqrt(len(x)):+.1f}")
