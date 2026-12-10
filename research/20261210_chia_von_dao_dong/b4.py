import os
OUT = "/home/claude/repo/research/20261210_chia_von_dao_dong/out"; os.makedirs(OUT, exist_ok=True)
s = open("/home/claude/repo/research/20261209_KC_chia_von/chia_b4.py").read()
s = s.split("d = trades(B4); kc =")[0].replace("OUT = OUT0", "")
exec(s); OUT = "/home/claude/repo/research/20261210_chia_von_dao_dong/out"
r = C.ffill().pct_change(fill_method=None)
RK = {n: r.rolling(n, min_periods=int(n*0.8)).std().where(ELIG).rank(axis=1, pct=True) for n in (30, 60, 90)}
d = trades(B4)
def w_of(n, q, w):
    v = np.array([RK[n].at[a, m] for a, m in zip(d.ngay, d.ma)]); return np.where(np.isfinite(v) & (v > 1 - q), w, 1.0)
def sharpe(eq):
    rr = eq.pct_change().fillna(0); rr = rr[rr.index.year != 2021]; return round(rr.mean()/rr.std()*np.sqrt(250), 2)
def summ2(eq):
    y, R = summ(eq); R["h2_bo2021"] = stats(eq[eq.index >= "2020-01-01"], skip=2021)[0]; R["sharpe"] = sharpe(eq); return y, R
def run(wv):
    dd = d.copy(); dd["w"] = wv; return summ2(accw(dd))
yb, Rb = run(np.ones(len(d))); w0 = w_of(60, .2, .5); yk, Rk = run(w0); frac = (w0 < 1).mean(); Rk["ty_le_lenh_giam"] = round(frac*100, 1)
print("moc", Rb); print("chinh", Rk, flush=True)
pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); pl.append(run(np.where(rng.random(len(d)) < frac, .5, 1.0))[1]["bo2021"])
pl = np.array(pl); np.savetxt(f"{OUT}/placebo_b4.csv", pl, fmt="%.3f"); Rk.update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < Rk['bo2021']).sum())}/50")
G = []
for n in (30, 60, 90):
    for q in (.1, .2, .3):
        for w in (.3, .5, .7):
            _, g = run(w_of(n, q, w)); g.update(cua_so=n, top=q, ty_trong=w); G.append(g)
G = pd.DataFrame(G); G.to_csv(f"{OUT}/b4_luoi.csv", index=False)
T = pd.DataFrame({"Ban 4 (moc)": Rb, "Ban chinh DD60 top20% x50%": Rk}).T; T.to_csv(f"{OUT}/b4_tong.csv")
Y = pd.DataFrame({"Ban 4 (moc)": yb, "Ban chinh": yk}).loc[2013:2026]; Y.to_csv(f"{OUT}/b4_nam.csv")
print(T.to_string()); print(Y.round(1).to_string()); print(G.to_string()); print("luoi hon moc (bo2021):", int((G.bo2021 > Rb["bo2021"]).sum()), "/27")
