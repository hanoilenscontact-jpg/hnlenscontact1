import os
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
OUT = "/home/claude/repo/research/20261210_chan_dd_dinh_moi/out"; os.makedirs(OUT, exist_ok=True)
r = C.ffill().pct_change(fill_method=None)
RK = r.rolling(60, min_periods=48).std().where(ELIG).rank(axis=1, pct=True)
H250 = H.rolling(250, min_periods=200).max(); NEW = (H >= H250)   # phien lap dinh 52 tuan moi
lastnew = {}
def recent(n):   # da lap dinh moi trong n phien gan nhat
    return NEW.astype(float).rolling(n, min_periods=1).max() > 0
REC = {n: recent(n) for n in (5, 10, 20)}
def blk(q, n): return (RK > 1 - q) & REC[n]
_, _, yb, Rb = res(B4); Rb["h2_bo2021"] = None
def full(M):
    d, eq, y, R_ = res(M); R_["h2_bo2021"] = stats(eq[eq.index >= "2020-01-01"], skip=2021)[0]; return y, R_
yb, Rb = full(B4); B0 = (B4 & blk(.2, 10)).values; M = B4 & ~blk(.2, 10); yk, Rk = full(M)
Rk["chan%_ung_vien"] = round(B0[start_i:].sum()/B4.values[start_i:].sum()*100, 1)
dd = (yk - yb).loc[2013:2026].drop(2021); Rk["thang_nam"] = f"{int((dd > 0).sum())}/13"
print("moc", Rb); print("chinh", Rk, flush=True)
B4v = B4.values; pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); Am = B4v.copy()
    for i in np.where(B0.any(1))[0]:
        js = np.where(B4v[i])[0]; k = int(B0[i].sum()); Am[i, rng.choice(js, size=k, replace=False)] = False
    pl.append(full(pd.DataFrame(Am, index=days, columns=syms))[1]["bo2021"])
pl = np.array(pl); np.savetxt(f"{OUT}/placebo_b4.csv", pl, fmt="%.3f"); Rk.update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < Rk['bo2021']).sum())}/50")
G = []
for q in (.1, .2, .3):
    for n in (5, 10, 20):
        _, g = full(B4 & ~blk(q, n)); g.update(top=q, phien=n); G.append(g)
G = pd.DataFrame(G); G.to_csv(f"{OUT}/b4_luoi.csv", index=False)
T = pd.DataFrame({"Ban 4 (moc)": Rb, "Ban chinh (top20%, dinh <=10 phien)": Rk}).T; T.to_csv(f"{OUT}/b4_tong.csv")
Y = pd.DataFrame({"Ban 4 (moc)": yb, "Ban chinh": yk}).loc[2013:2026]; Y.to_csv(f"{OUT}/b4_nam.csv")
print(T.to_string()); print(Y.round(1).to_string()); print(G.to_string()); print("luoi hon moc:", int((G.bo2021 > Rb["bo2021"]).sum()), "/9")
