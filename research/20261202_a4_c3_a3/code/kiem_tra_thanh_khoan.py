"""KIEM TRA (mo ta, khong phai luat moi): chon top 20 theo thanh khoan co tu no lech so voi ngau nhien khong?
Neu co, ket qua A4/C3/A3 (deu chon top 20 thanh khoan trong tap tin hieu) bi lan voi hieu ung thanh khoan."""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run.py")).read().split("yr = lambda")[0]
__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run.py"); exec(src)
yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
ALL = {t: set(syms[j] for j in np.where(M.elig[t])[0]) for t in ME}
NO_A4 = {t: ALL[t] - A4.get(t, set()) for t in ME}
L = []
for name, sets, a0 in [("MOTA_top20_thanh_khoan_toan_ro", ALL, 2010), ("MOTA_top20_thanh_khoan_KHONG_phat_hanh", NO_A4, 2010), ("MOTA_top20_thanh_khoan_toan_ro_2019", ALL, 2019)]:
    pl = C2.plan_rank2(M, score_liq(sets), ME, n=N, nmin=1)
    r = E.simulate(M, pl, cost=COST, n=N)[0][str(a0):"2022"]; Y = yr(r)
    rng = np.random.default_rng(20261202); RR = [E.simulate(M, C2.plan_random_matched(M, pl, rng, n=N), cost=COST, n=N)[0][str(a0):"2022"] for _ in range(NRAND)]
    RY = pd.concat(RR, axis=1).apply(yr); cr = [cg(x) for x in RR]
    z = (cg(r) - np.mean(cr)) / np.std(cr, ddof=1); win = sum(Y[y] > RY.loc[y].mean() for y in Y.index)
    L.append(f"{name} ({a0}–2022): {cg(r)*100:.1f}%/năm; ngẫu nhiên cùng vòng quay {np.mean(cr)*100:.1f}%/năm; z = {z:.2f}; thắng {win}/{len(Y)} năm | " + ", ".join(f"{y}: {Y[y]*100:.0f}%" for y in Y.index))
txt = "\n".join(L); print(txt); open(os.path.join(OUT, "kiem_tra_thanh_khoan.md"), "w").write(txt)
