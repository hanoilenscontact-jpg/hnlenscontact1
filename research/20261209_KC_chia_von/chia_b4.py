import os
OUT0 = os.path.abspath("out"); os.makedirs(OUT0, exist_ok=True)
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
OUT = OUT0
Pp = C.ffill(); E10 = Pp.ewm(span=10, adjust=False, ignore_na=True).mean(); E200 = Pp.ewm(span=200, adjust=False, ignore_na=True, min_periods=200).mean()
KC = (E10/E200 - 1)*100; LO_, HI_ = 11.6, 27.8
def accw(df):
    df = df.sort_values(["e", "ma"]); ev = {}
    for t in df.itertuples(): ev.setdefault(t.e, []).append(t)
    cash, pos, eq = 1.0, {}, []
    for k in range(start_i, N):
        for key in list(pos):
            j, x, px, val = pos[key]
            if x == k:
                ref = Cf[k-1, j]; cash += val * (px / ref) * (1 - COST); pos.pop(key)
        for t in ev.get(k, []):
            if len(pos) >= 10: continue
            tot = cash + sum(v[3] for v in pos.values()); amt = min(tot / 10 * t.w, cash)
            if amt <= 0: continue
            j = syms.get_loc(t.ma); cash -= amt
            pos[(t.ma, k)] = [j, t.x, t.gia_ra, amt * (1 - COST) * Cf[k, j] / t.gia_vao]
        for key, v in pos.items():
            j = v[0]
            if key[1] != k: v[3] *= Cf[k, j] / Cf[k-1, j] if np.isfinite(Cf[k-1, j]) and np.isfinite(Cf[k, j]) else 1
        eq.append(cash + sum(v[3] for v in pos.values()))
    return pd.Series(eq, index=days[start_i:])
def summ(eq):
    yy = eq.groupby(eq.index.year).last(); y = ((yy/yy.shift(1).fillna(1)) - 1)*100
    return y, dict(cagr=stats(eq)[0], bo2021=stats(eq, skip=2021)[0], h1=stats(eq, "2013", "2019")[0], h2=stats(eq, "2020", "2026")[0], sut=stats(eq)[1])
d = trades(B4); kc = np.array([KC.at[a, m] for a, m in zip(d.ngay, d.ma)])
d1 = d.copy(); d1["w"] = 1.0; yb, Rb = summ(accw(d1)); print("Ban 4 (w=1)", Rb, flush=True)
d2 = d.copy(); d2["w"] = np.where(kc >= HI_, .5, np.where(kc <= LO_, 1.3, 1.0)); yk, Rk = summ(accw(d2))
px, pg = (d2.w == .5).mean(), (d2.w == 1.3).mean(); print("Ban 4 chia von KC", Rk, "xa/gan", round(px*100, 1), round(pg*100, 1), flush=True)
pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); u = rng.random(len(d)); d3 = d.copy()
    d3["w"] = np.where(u < px, .5, np.where(u < px + pg, 1.3, 1.0)); pl.append(summ(accw(d3))[1]["bo2021"])
pl = np.array(pl); np.savetxt(f"{OUT}/placebo_b4.csv", pl, fmt="%.3f")
Y = pd.DataFrame({"Ban 4": yb, "Ban 4 chia von KC": yk}).loc[2013:2026]; dd = (Y.iloc[:, 1] - Y.iloc[:, 0]).drop(2021)
Rk.update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < Rk['bo2021']).sum())}/50", ty_le_xa=round(px*100, 1), ty_le_gan=round(pg*100, 1), thang_nam=f"{int((dd > 0).sum())}/13")
T = pd.DataFrame({"Ban 4": Rb, "Ban 4 chia von KC": Rk}).T; print(T.to_string()); print(Y.round(1).to_string())
T.to_csv(f"{OUT}/b4_tong.csv"); Y.to_csv(f"{OUT}/b4_nam.csv")
