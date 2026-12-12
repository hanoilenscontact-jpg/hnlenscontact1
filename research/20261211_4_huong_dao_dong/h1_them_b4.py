# Ngoai luat: tach phan "sut it hon" cua mua 2 lan — do mua them dung luc hay do it von?
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_b4.py").read())
d0 = trades(B4); J = np.array([syms.get_loc(m) for m in d0.ma]); I = d0.e.values - 1
d0["hv"] = DD60.values[I, J] >= 2.5; Ov_, Cv_ = Ov, Cv
src = open(HERE + "b4_run.py").read(); exec("def add_plan" + src.split("def add_plan")[1].split("H1 = {}")[0])
print("moc", summ(accx(prep(d0)))[1], flush=True)
q = prep(d0); q.loc[d0.hv.values, "w"] = 0.5; print("50% co dinh, khong mua them", summ(accx(q))[1], flush=True)
dp = add_plan(d0, .05, d0.hv.values); print("mua 2 lan X=5%", summ(accx(dp))[1], flush=True)
nadd = int((dp.ka > 0).sum()); hv_idx = np.where(d0.hv.values)[0]; S = []
for sd in range(50):
    rng = np.random.default_rng(sd); q = prep(d0); q.loc[d0.hv.values, "w"] = 0.5
    for ii in rng.choice(hv_idx, size=nadd, replace=False):
        r = q.loc[ii]; j = syms.get_loc(r.ma); cand = [m for m in range(r.e + 1, r.x) if np.isfinite(Ov_[m, j])]
        if cand: m = int(rng.choice(cand)); q.at[ii, "ka"] = m; q.at[ii, "pa"] = Ov_[m, j]
    R = summ(accx(q))[1]; S.append((R["bo2021"], R["sut"]))
S = np.array(S); np.savetxt(OUT + "/b4_h1_placebo_lai_sut.csv", S, fmt="%.2f", delimiter=",")
print("placebo mua them ngau nhien: bo2021 TV", np.median(S[:, 0]), "| sut TV", np.median(S[:, 1]), "| so lan placebo sut it hon -21.6:", int((S[:, 1] > -21.6).sum()), "/50", flush=True)
