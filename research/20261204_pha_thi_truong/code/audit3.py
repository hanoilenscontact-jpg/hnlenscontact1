import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("audit2.py").read().split("# ---- nhieu do phan bo cho")[0])
def eq_series(d, cost=COST, buy_first=False, no_dup=False, cash_rate=0.0):
    ev = {}
    for x in d.itertuples(): ev.setdefault(int(x.vi), []).append(x)
    eq = np.ones(n); cash = 1.0; op = []; dr = (1+cash_rate)**(1/250)-1
    for i in range(n):
        if i > 0: cash *= (1+dr)
        def do_close():
            nonlocal cash, op
            keep = []
            for p in op:
                if i == p["ri"]: cash += p["amt"]*(p["px"]/p["gv"]-cost)
                else: keep.append(p)
            op = keep
        def do_open():
            nonlocal cash
            for x in ev.get(i, []):
                if len(op) >= 10: continue
                if no_dup and any(p["j"] == int(x.j) for p in op): continue
                tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(0.1*tot, cash)
                if amt <= 1e-12: continue
                op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), px=x.px)); cash -= amt
        if buy_first: do_open(); do_close()
        else: do_close(); do_open()
        eq[i] = cash+sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
    return pd.Series(eq, index=cal)
def cagr(s, a, b=None):
    s = s[s.index >= a]; s = s if b is None else s[s.index <= b]
    yrs = (s.index[-1]-s.index[0]).days/365.25; return ((s.iloc[-1]/s.iloc[0])**(1/yrs)-1)*100
def maxdd(s, a):
    s = s[s.index >= a]; return ((s/s.cummax())-1).min()*100
etf = pd.read_csv(f"{D}/stocks_long/E1VFVN30.csv", parse_dates=["date"]).set_index("date")["close"].reindex(cal).ffill()
vn = t1.idx["close"]
runs = {"Ban 4 goc": eq_series(d0),
        "Ban 4 thuc te hon (9b)": eq_series(d9b, cost=0.004, buy_first=True, no_dup=True),
        "9b + lai tien nham roi 4%/nam (minh hoa)": eq_series(d9b, cost=0.004, buy_first=True, no_dup=True, cash_rate=0.04),
        "ETF VN30": etf, "VN-Index (khong co tuc)": vn}
rows = []
for k, s in runs.items():
    rows.append(dict(chuoi=k, CAGR_2013_2026=round(cagr(s, "2013-01-02"), 2) if s[s.index>="2013-01-02"].notna().all() else None,
                     CAGR_2017_2026=round(cagr(s, "2017-01-03"), 2), sut_max_2017_2026=round(maxdd(s, "2017-01-03"), 1),
                     CAGR_2023_2026=round(cagr(s, "2023-01-03"), 2)))
print(pd.DataFrame(rows).to_string(index=False))
y = {k: (s.resample("YE").last().pct_change()*100) for k, s in runs.items()}
Y = pd.DataFrame({k: v.set_axis(v.index.year) for k, v in y.items()}).loc[2013:2026]
print(Y.round(1).to_string())
Y.to_csv("audit3_so_sanh.csv")
