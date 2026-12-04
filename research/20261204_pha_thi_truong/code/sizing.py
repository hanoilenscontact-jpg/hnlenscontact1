import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("audit2.py").read().split("# ---- nhieu do phan bo cho")[0])
def run(d, mode, cost=0.004):
    ev = {}
    for x in d.itertuples(): ev.setdefault(int(x.vi), []).append(x)
    eq = np.ones(n); cash = 1.0; op = []; size = 0.1
    for i in range(n):
        for x in ev.get(i, []):   # mua truoc
            if len(op) >= 10 or any(p["j"] == int(x.j) for p in op): continue
            tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(size*tot, cash)
            if amt <= 1e-9: continue
            op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), px=x.px)); cash -= amt
        keep = []
        for p in op:              # ban sau
            if i == p["ri"]:
                r = p["px"]/p["gv"]-1-cost; cash += p["amt"]*(1+r)
                if mode == "A": size = 0.1 if r > 0 else max(0.025, size*0.5)
                elif mode == "B": size = min(0.15, size*1.5) if r > 0 else max(0.025, size*0.5)
            else: keep.append(p)
        op = keep
        eq[i] = cash+sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
    s = pd.Series(eq, index=cal)
    y = s.resample("YE").last().pct_change()*100; y.index = y.index.year
    dd = s.groupby(s.index.year).apply(lambda z: (z/z.cummax()-1).min()*100)
    cg = ((s.iloc[-1]/s[s.index >= "2013-01-02"].iloc[0])**(1/((s.index[-1]-pd.Timestamp("2013-01-02")).days/365.25))-1)*100
    return y.reindex(YRS), dd.reindex(YRS), cg, ((s/s.cummax())-1).min()*100
dd_ = d9b.sort_values("ri"); rr_ = (dd_.px/dd_.gv-1-0.004 > 0).astype(int).values
print("tuong quan thang/thua lenh lien tiep (theo thu tu dong lenh):", round(np.corrcoef(rr_[:-1], rr_[1:])[0, 1], 3))
R = {m: run(d9b, m) for m in ["goc", "A", "B"]}
Y = pd.DataFrame({m: R[m][0] for m in R}); D = pd.DataFrame({m: R[m][1] for m in R})
pd.set_option("display.width", 200)
print(pd.concat({"lai": Y, "sut": D}, axis=1).round(1).to_string())
for m in ["A", "B"]:
    df = Y[m]-Y["goc"]
    print(m, "CAGR", round(R[m][2], 2), "vs", round(R["goc"][2], 2), "| sut max", round(R[m][3], 1), "vs", round(R["goc"][3], 1),
          "| nam >=", int((df >= -1e-9).sum()), "/14 nua1", int((df.loc[:2019] >= -1e-9).sum()), "nua2", int((df.loc[2020:] >= -1e-9).sum()),
          "tv chenh", round(df.median(), 2), "sut te nhat", round(D[m].min(), 1), "vs", round(D["goc"].min(), 1))
rng = np.random.default_rng(7); cg = {m: [] for m in R}
for k in range(100):
    keep = rng.random(len(d9b)) > 0.05; dk = d9b[keep]
    for m in R: cg[m].append(run(dk, m)[2])
print("nhieu 100 lan, trung vi CAGR:", {m: round(np.median(v), 2) for m, v in cg.items()}, "| p10-p90:", {m: (round(np.percentile(v, 10), 1), round(np.percentile(v, 90), 1)) for m, v in cg.items()})
Y.to_csv("sizing_lai.csv"); D.to_csv("sizing_sut.csv")
