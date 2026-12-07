exec(open("/home/claude/vn/research/20261206_S0_vs_ETF_MA40/b4_new.py").read().split("# top 20 S0")[0])
r_ = C.pct_change(fill_method=None)
BD = r_.shift(21).rolling(40, min_periods=30).std() / r_.shift(81).rolling(60, min_periods=45).std()
HOTA = (C.ffill().pct_change(20, fill_method=None) > 0.30) & (BD > 1.1)
def build(mask):
    pk = t1.pick(mask); pk["gap"] = [gap_next.at[x.ngay, x.ma] for x in pk.itertuples()]
    return floor_exit(trades(pk[pk.gap < 0.068][["ngay", "ma"]]))
rng = np.random.default_rng(7)
def jit(d, k=200):
    out = [acct(d[rng.random(len(d)) > 0.05].reset_index(drop=True)) for _ in range(k)]
    return pd.DataFrame([o[0] for o in out]).median(), np.median([o[1] for o in out]), np.median([o[2] for o in out]), np.median([o[3] for o in out])
d0 = build(B4R); dA = build(B4R & ~HOTA)
nb = (B4R & HOTA).groupby(cal.year).sum().sum(axis=1)
print("tin hieu Ban 4 bi chan theo nam:", nb.to_dict(), "/ tong", int(B4R.values.sum()))
g = d0.copy(); g["chan"] = [bool(HOTA.at[x.ngay, x.ma]) for x in g.itertuples()]
print("Lenh goc thuoc nhom bi chan: %d; lai TB %.2f%%, trung vi %.2f%%; con lai TB %.2f%%, tv %.2f%%" % (g.chan.sum(), g[g.chan].r.mean()*100, g[g.chan].r.median()*100, g[~g.chan].r.mean()*100, g[~g.chan].r.median()*100))
B = jit(d0); A = jit(dA)
print("Goc: CAGR %.2f, 23-26 %.2f, sut %.1f | lenh %d" % (B[1], B[2], B[3], len(d0)))
print("LocA: CAGR %.2f, 23-26 %.2f, sut %.1f | lenh %d" % (A[1], A[2], A[3], len(dA)))
print(pd.DataFrame({"goc": B[0], "locA": A[0]}).round(1).T.to_string())
pos = np.argwhere(B4R.values); yrs = cal.year[pos[:, 0]]
pl = []
for s_ in range(50):
    r2 = np.random.default_rng(2000+s_); M = B4R.values.copy()
    for y_, k_ in nb.items():
        if k_ == 0: continue
        ids = pos[yrs == y_]; pick_ = ids[r2.choice(len(ids), size=int(k_), replace=False)]
        M[pick_[:, 0], pick_[:, 1]] = False
    o = acct(build(pd.DataFrame(M, index=cal, columns=C.columns))); pl.append((o[1], o[2]))
pl = np.array(pl)
oA = acct(dA)
print("Ngau nhien (1 lan chay moi ban): CAGR tv %.2f (min %.2f max %.2f); LocA (1 lan) %.2f hon %d/50; 23-26 tv %.2f, LocA %.2f hon %d/50" % (np.median(pl[:,0]), pl[:,0].min(), pl[:,0].max(), oA[1], (pl[:,0] < oA[1]).sum(), np.median(pl[:,1]), oA[2], (pl[:,1] < oA[2]).sum()))
