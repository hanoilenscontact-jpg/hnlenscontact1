exec(open("nen_yen.py").read().split("r0 = run(None); Y")[0].replace('OK = {"A"', 'OK0 = {"A"'))
r0 = run(None); print("S0", cg(r0), cg(r0, b="2019-12-31")[0], cg(r0, "2020-01-01")[0], cg(r0, "2023-01-01")[0])
for h in (0.25, 0.30, 0.35):
    hotw = wk(P.pct_change(20, fill_method=None) > h).fillna(False).astype(bool)
    for b in (1.0, 1.1, 1.2, 1.3):
        ok = ~(hotw & ~(BDw <= b).fillna(True)); x = run(ok)
        y = yr(x).loc[2013:2026]
        print(f"nong>{h:.2f} BD>{b}: cagr {cg(x)[0]} sut {cg(x)[1]} 13-19 {cg(x, b='2019-12-31')[0]} 20-26 {cg(x, '2020-01-01')[0]} 23-26 {cg(x, '2023-01-01')[0]} nam>S0 {int((y > yr(r0).loc[2013:2026]).sum())}/14", flush=True)
