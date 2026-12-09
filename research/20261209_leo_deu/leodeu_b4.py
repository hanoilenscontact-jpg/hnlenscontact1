import numpy as np, pandas as pd
src = open("f17.py").read(); exec(src.split("rows, placebo, port = [], {}, {}")[0])
exec("Cf = C.ffill().values" + src.split("Cf = C.ffill().values")[1].split("for pn in PAIRS:\n    for vn in")[0])
vni = idx["close"].reindex(days); VNIOK = (vni > vni.rolling(50).mean()).values[:, None]
clv = (C - L) / (H - L); td = (C / C.shift(60) - 1) * 100
sc = (np.where((td >= 15) & (td <= 40), 2, np.where((td >= 10) & (td < 15), 1, np.where(td > 40, -2, np.where(td < -20, 1, 0))))
      + np.where(RSI > 80, 2, np.where(RSI > 75, 1, 0)))
SC = pd.DataFrame(sc, index=days, columns=syms)
pct = C / H.rolling(250, min_periods=200).max()
B4 = ELIG & VNIOK & (clv >= .65) & (clv <= .85) & (C > C.shift(1)) & (C.rolling(5).mean() > C.rolling(20).mean()) & (SC >= 2) & (VR >= 1.0) & (pct >= .88)
GOC = (EM[20]/EM[20].shift(5) - 1) - (EM[50]/EM[50].shift(5) - 1)
TREN = EM[20] > EM[50]; CROSS = TREN & (EM[20].shift(1) <= EM[50].shift(1)); GOC_CAT = GOC.where(CROSS).ffill()
pos = (r > 0).astype(float).where(r.notna()).rolling(250, min_periods=200).mean()
neg = (r < 0).astype(float).where(r.notna()).rolling(250, min_periods=200).mean()
ID = np.sign(Pf/Pf.shift(250) - 1) * (neg - pos); med = ID.where(ELIG).median(axis=1)
L1 = ID.lt(med, axis=0)
ar = np.arange(N)[:, None] * np.ones((1, len(syms)))
lastc = pd.DataFrame(np.where(CROSS.values, ar, np.nan), index=days, columns=syms).ffill()
since = pd.DataFrame(ar, index=days, columns=syms) - lastc
L2 = TREN & (GOC_CAT < 0.0107) & (since >= 60)
def trades(M):
    A = M.values.copy(); A[:start_i] = False; last = {}; out = []
    Sv, Rv, Vv = SC.values, RSI.values, VR.values
    for i in range(start_i, N - 16):
        js = np.where(A[i])[0]
        js = [j for j in js if not (j in last and (days[i] - last[j]).days <= 15)]
        js = sorted(js, key=lambda j: (-Sv[i, j], -Rv[i, j], -Vv[i, j]))[:3]
        for j in js:
            last[j] = days[i]; e = i + 1
            if not np.isfinite(Ov[e, j]) or Ov[e, j] >= Cv[i, j] * 1.068: continue
            x = e + 15; px = Ov[x, j]
            if not np.isfinite(px):
                k = x
                while k > 0 and not np.isfinite(Cv[k, j]): k -= 1
                px, x = Cv[k, j], k
            out.append(dict(ngay=days[i], ma=syms[j], e=e, x=x, gia_vao=Ov[e, j], gia_ra=px, lai=net(Ov[e, j], px)))
    return pd.DataFrame(out)
def stats(eq, a=None, b=None, skip=None):
    rr = eq.pct_change().fillna(0)
    if a: rr = rr[a:b]
    if skip: rr = rr[rr.index.year != skip]
    e = (1 + rr).cumprod(); y = (rr.index[-1] - rr.index[0]).days/365.25 - (1 if skip else 0)
    return round((e.iloc[-1]**(1/y) - 1)*100, 2), round(((e/e.cummax()) - 1).min()*100, 1)
R, Y = {}, {}
for nm, M in [("Ban 4", B4), ("Ban 4 + L1 leo deu (ID)", B4 & L1), ("Ban 4 + L2 cat thoai >=60 phien", B4 & L2)]:
    d = trades(M); eq = account(d)
    yy = eq.groupby(eq.index.year).last(); Y[nm] = ((yy/yy.shift(1).fillna(1)) - 1)*100
    R[nm] = dict(thang_lon15=round((d.lai >= 0.15).mean()*100, 1), lenh=len(d), lai_lenh=round(d.lai.mean()*100, 2), thang=round((d.lai > 0).mean()*100, 1), ca_ky=stats(eq)[0], sut=stats(eq)[1],
                 n1319=stats(eq, "2013", "2019")[0], n2026=stats(eq, "2020", "2026")[0], n2326=stats(eq, "2023", "2026")[0], bo2021=stats(eq, skip=2021)[0])
    print(nm, R[nm], flush=True)
Y = pd.DataFrame(Y).loc[2013:2026]; T = pd.DataFrame(R).T
for nm in T.index[1:]: T.loc[nm, "nam_hon"] = f"{int((Y[nm] > Y['Ban 4']).sum())}/14"
print(Y.round(1).to_string()); print(T.to_string()); Y.to_csv("out17/leodeu_b4_nam.csv"); T.to_csv("out17/leodeu_b4_tong.csv")
