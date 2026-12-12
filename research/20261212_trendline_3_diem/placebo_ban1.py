exec(open("/home/claude/repo/research/20261212_trendline_3_diem/chay.py").read().split("RES, YY = {}, {}")[0])
elig = EL_that; p = 616 / 8957; pl, sut, nb = [], [], []
for sd in range(50):
    x = simd(TL3[0.03], EL_that, "pl_ngay3", 0.03, rand_p=p, rng=np.random.default_rng(sd)); R = per(x)
    pl.append(R["bo2021"]); sut.append(R["sut"]); nb.append(x.attrs["st"]["ban"])
pl = np.array(pl); np.savetxt(OUT5 + "/placebo_ban1.csv", np.c_[pl, sut, nb], fmt="%.2f", delimiter=",")
print("placebo Ban 1: bo2021 TV", round(float(np.median(pl)), 2), "| Ban 1 that 20.72 hon", int((pl < 20.72).sum()), "/50 | sut TV", np.median(sut), "| so lan ban TV", np.median(nb), flush=True)
