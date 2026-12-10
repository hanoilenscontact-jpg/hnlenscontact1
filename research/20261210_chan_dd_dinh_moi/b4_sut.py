exec(open("b4.py").read().split("B4v = B4.values; pl = []")[0])
B4v = B4.values; P = []
for sd in range(50):
    rng = np.random.default_rng(sd); Am = B4v.copy()
    for i in np.where(B0.any(1))[0]:
        js = np.where(B4v[i])[0]; k = int(B0[i].sum()); Am[i, rng.choice(js, size=k, replace=False)] = False
    g = full(pd.DataFrame(Am, index=days, columns=syms))[1]; P.append(g["sut"])
P = np.array(P); np.savetxt(f"{OUT}/placebo_b4_sut.csv", P, fmt="%.2f")
print("ban chinh sut", Rk["sut"], "placebo tv", np.median(P), "min", P.min(), "max", P.max(), "ban chinh tot hon", int((P < Rk["sut"]).sum()), "/50")
