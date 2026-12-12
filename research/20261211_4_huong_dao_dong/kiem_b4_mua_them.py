exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_b4.py").read())
d0 = trades(B4); J = np.array([syms.get_loc(m) for m in d0.ma]); I = d0.e.values - 1
d0["hv"] = DD60.values[I, J] >= 2.5; Ov_, Cv_ = Ov, Cv
src = open(HERE + "b4_run.py").read(); exec("def add_plan" + src.split("def add_plan")[1].split("H1 = {}")[0])
dp = add_plan(d0, .05, d0.hv.values); z = dp[dp.ka > 0].sample(3, random_state=1)
for r in z.itertuples():
    j = syms.get_loc(r.ma); cl = Cv_[r.e:r.x, j]; k = r.e + int(np.argmax(cl >= r.gia_vao*1.05))
    print(r.ma, "mua", days[r.e].date(), round(r.gia_vao, 1), "| dong cua dau tien >= +5%:", days[k].date(), round(Cv_[k, j], 1), round(Cv_[k, j]/r.gia_vao-1, 3),
          "| mua them", days[int(r.ka)].date(), "gia mo cua", round(r.pa, 1), "| ban", days[r.x].date())
n_hv = int(d0.hv.sum()); print("lenh dao dong manh (ca 2021):", n_hv, "| mua them:", int((dp.ka > 0).sum()))
