exec(open("b4.py").read().split("pl = []")[0])
P = []
for sd in range(50):
    rng = np.random.default_rng(sd); _, g = run(np.where(rng.random(len(d)) < frac, .5, 1.0)); P.append((g["sut"], g["sharpe"]))
P = np.array(P); print("ban chinh sut", Rk["sut"], "sharpe", Rk["sharpe"]); print("placebo sut tv", np.median(P[:, 0]), "ban chinh sut tot hon", int((P[:, 0] < Rk["sut"]).sum()), "/50")
print("placebo sharpe tv", np.median(P[:, 1]), "ban chinh sharpe cao hon", int((P[:, 1] < Rk["sharpe"]).sum()), "/50")
np.savetxt(f"{OUT}/placebo_b4_rui_ro.csv", P, fmt="%.3f")
