exec(open("nen_yen.py").read().split("r0 = run(None); Y")[0])
def info(ok):
    T = tg2(sc52, ok); rr, e = simulate(T, 0.002, fix=True)
    n_new = []; prev = set()
    for t in C.index: n_new.append((t.year, len(T[t] - prev), len(T[t]))); prev = T[t]
    d = pd.DataFrame(n_new, columns=["nam", "mua_moi", "dang_giu"])
    return d.groupby("nam").mua_moi.sum(), d.groupby("nam").dang_giu.mean(), e.groupby(e.index.year).mean()*100
a = info(None); b = info(OK["A"])
print(pd.DataFrame({"S0_lenh": a[0], "A_lenh": b[0], "S0_ma_TB": a[1].round(1), "A_ma_TB": b[1].round(1), "S0_von%": a[2].round(0), "A_von%": b[2].round(0)}).loc[2013:2026].to_string())
print("tong lenh", int(a[0].loc[2013:].sum()), int(b[0].loc[2013:].sum()))
