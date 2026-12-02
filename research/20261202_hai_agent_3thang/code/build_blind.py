"""Dung du lieu CHE cho tung quy (luat: ../LUAT_CHOT_TRUOC.md). Gia <= 2022.
Thu muc agent: /home/claude/mu/qNN/ (15 thang den ngay xet). Du lieu tuong lai (cung cach che): /home/claude/an_hidden/qNN.npz."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [os.path.join(R, "lib"), os.path.join(R, "20261128_ssrn", "code"), os.path.join(R, "20261129_ssrn_dot2", "code")]
import khoa_va_so as K
os.environ["VN_DATA"] = K.DATA; os.environ["VN_CACHE"] = "/home/claude/cache/panel_long.npz"
import numpy as np, pandas as pd
import panel, engine as E
np.seterr(all="ignore")
MU = "/home/claude/mu"; AN = "/home/claude/an_hidden"; LB = 314


def cut(P):
    k = pd.DatetimeIndex(P["days"]) <= pd.Timestamp(K.NGAY_KHOA)
    return {key: (v if key == "syms" else v[k]) for key, v in P.items()}


P = cut(panel.get()); M = E.Mkt(P); days = pd.DatetimeIndex(M.days)
me_all = np.array(sorted(M.month_end))
qe = [t for t in me_all if days[t].month in (3, 6, 9, 12) and pd.Timestamp("2010-03-01") <= days[t] <= pd.Timestamp("2022-09-30")]


def build(q, t0):
    s = t0 - LB
    nxt = [t for t in me_all if t > t0][:3]
    t1 = nxt[-1] if len(nxt) == 3 else len(days) - 1
    C = M.C[s:t1 + 1]
    cols = np.where(np.isfinite(M.C[s:t0 + 1]).any(axis=0))[0]
    rng = np.random.default_rng(1000 + q); cols = rng.permutation(cols)
    Cw = C[:, cols]
    first = np.array([Cw[np.where(np.isfinite(Cw[:t0 - s + 1, j]))[0][0], j] for j in range(len(cols))])
    sc = 100.0 / first
    V = M.V[s:t1 + 1]
    EL = M.elig[s:t1 + 1]
    med = np.array([np.nanmedian(np.where(EL[i], V[i], np.nan)) for i in range(len(V))])
    liq = V[:, cols] / med[:, None]
    el = EL[:, cols]
    rr = np.where(el[:-1], Cw[1:] / Cw[:-1] - 1, np.nan)
    idx = 100 * np.concatenate([[1.0], np.cumprod(1 + np.nan_to_num(np.nanmean(rr, axis=1)))])
    mend = np.isin(np.arange(s, t1 + 1), me_all)
    full = dict(close=Cw * sc, high=M.H[s:t1 + 1][:, cols] * sc, low=M.L[s:t1 + 1][:, cols] * sc, liq=liq, elig=el,
                month_end=mend, index=idx, names=np.array([f"X{i+1:04d}" for i in range(len(cols))]))
    n0 = t0 - s + 1
    agent = {k: (v if k == "names" else v[:n0]) for k, v in full.items()}
    agent["index"] = agent["index"] / agent["index"][0] * 100
    d = f"{MU}/q{q:02d}"; os.makedirs(d, exist_ok=True)
    np.savez_compressed(f"{d}/data.npz", **agent)
    for f in ("sim.py", "mom.py", "vi_du_chien_luoc.py"): shutil.copy(os.path.join(HERE, f), d)
    os.makedirs(AN, exist_ok=True)
    np.savez_compressed(f"{AN}/q{q:02d}.npz", **full, dates=np.array(days[s:t1 + 1].astype(str)), t0_local=n0 - 1,
                        syms=np.array([P["syms"][c] for c in cols]))
    return days[t0].date(), len(cols), int(el[n0 - 1].sum())


if __name__ == "__main__":
    qs = range(len(qe)) if len(sys.argv) < 2 else [int(x) for x in sys.argv[1].split(",")]
    for q in qs:
        print(q, *build(q, qe[q]))
    print("tong so quy", len(qe))
