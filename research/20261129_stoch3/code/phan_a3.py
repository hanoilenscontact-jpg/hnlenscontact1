"""Phan A: chien luoc rieng (LUAT muc 3)."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_ssrn_dot2", "code"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_stochrsi", "code")); sys.path.insert(0, HERE)
import numpy as np, pandas as pd
import common2 as C, engine as E, ind3
from phan_a import to_plan, random_matched

OUT = os.path.join(HERE, "..", "out"); N = 20


def target_path(M, sig, S14, R, mode):
    T, S = M.C.shape
    tgt = np.zeros((T, S), bool); held = np.zeros(S, bool); age = np.zeros(S, int)
    broke = (np.nan_to_num(S14, nan=100) <= 50) | (np.nan_to_num(R, nan=100) <= 50)
    for t in range(T):
        age[held] += 1
        ex = held & ((age >= 15) if mode == "B1" else broke[t])
        held &= ~ex; age[ex] = 0
        cand = np.where(sig[t] & M.elig[t] & ~held)[0]
        room = N - held.sum()
        if room > 0 and len(cand):
            cand = cand[np.argsort(-np.nan_to_num(M.liq20[t, cand]), kind="stable")][:room]
            held[cand] = True; age[cand] = 0
        tgt[t] = held
    return tgt


if __name__ == "__main__":
    M, c = C.market()
    Hf = pd.DataFrame(M.H).ffill().values; Lf = pd.DataFrame(M.L).ffill().values
    S8, S14, R, sig = ind3.all_ind(Hf, Lf, M.Cf)
    vni = pd.read_csv(f"{C.DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"].pct_change().fillna(0)
    V = {}
    for mode in ("B1", "B2"):
        tgt = target_path(M, sig, S14, R, mode); plan = to_plan(tgt); d = {}
        for cost in (0.0, 0.0015, 0.0025):
            r, ex, ntr, used = E.simulate(M, plan, cost=cost, full=True); d[cost] = r
            if cost == 0.0015: d["used"] = used; d["ntr"] = ntr
        rng = np.random.default_rng([20261129, 3, 1 if mode == "B1" else 2])
        d["rand"] = [E.simulate(M, to_plan(random_matched(M, tgt, rng)), cost=0.0015)[0] for _ in range(100)]
        hold = []
        for j in range(tgt.shape[1]):
            x = np.diff(np.r_[0, tgt[:, j].astype(int), 0]); hold += list(np.where(x == -1)[0] - np.where(x == 1)[0])
        d["giu_TB"] = float(np.mean(hold)); V[mode] = d
        print("xong", mode, "lenh", d["ntr"], "giu TB", round(d["giu_TB"], 1), flush=True)
    pickle.dump(dict(V=V), open(f"{OUT}/raw_a3.pkl", "wb"))
    cg = lambda x: E.stats(x)["cagr"]; YEARS = range(2012, 2027); names = list(V)
    pick = {}
    for y in YEARS:
        sc = {n: (lambda x: x.mean() / x.std())(V[n][0.0015][str(y - 3):str(y - 1)]) for n in names}
        pick[y] = max(sc, key=sc.get)
    wf = pd.concat([V[pick[y]][0.0015][str(y)] for y in YEARS]); wf5 = pd.concat([V[pick[y]][0.0025][str(y)] for y in YEARS])
    wfu = pd.concat([V[pick[y]]["used"][str(y)] for y in YEARS])
    rnd = [pd.concat([V[pick[y]]["rand"][k][str(y)] for y in YEARS]) for k in range(100)]
    rc = np.array([cg(x) for x in rnd]); c_ = cg(wf); z = (c_ - rc.mean()) / rc.std(ddof=1)
    yr = E.yearly(wf); med = pd.concat([E.yearly(x) for x in rnd], axis=1).median(axis=1); beat = int((yr > med).sum())
    st = E.stats(wf); vc = cg(vni["2012":"2026"])
    print("\nPHAN A — WALK-FORWARD 2012–2026, phi 0,3% ca vong")
    print(f"  lai/nam tong von {c_*100:.1f}% | von dung TB {wfu.mean()*100:.0f}% -> von thuc dung {c_/wfu.mean()*100:.1f}% | phi 0,5% {cg(wf5)*100:.1f}% | sut max {st['mdd']*100:.1f}% | Sharpe {st['sharpe']:.2f}")
    print(f"  ngau nhien cung nhip TB {rc.mean()*100:.1f}% (p95 {np.quantile(rc,.95)*100:.1f}%) | z {z:.2f} | hon trung vi ngau nhien {beat}/15 nam | VN-Index {vc*100:.1f}%")
    print(f"  DAT: {'CO' if (z >= 2 and beat >= 10 and cg(wf5) > vc) else 'KHONG'} (z>=2 {z>=2}, >=10/15 {beat>=10}, phi0,5%>VNI {cg(wf5)>vc}) | chon: {pick}")
    print("\nTUNG CACH BAN (co dinh 2012–2026; chon cai tot nhat o day la TRONG MAU)")
    for n in names:
        x = V[n][0.0015]["2012":"2026"]; u = V[n]["used"]["2012":"2026"]; s = E.stats(x)
        rcn = np.array([cg(q["2012":"2026"]) for q in V[n]["rand"]])
        print(f"  {n}: lai {s['cagr']*100:.1f}% | von dung {u.mean()*100:.0f}% -> {s['cagr']/u.mean()*100:.1f}% | chua phi {cg(V[n][0.0]['2012':'2026'])*100:.1f}% | sut {s['mdd']*100:.1f}% | Sharpe {s['sharpe']:.2f} | ngau nhien {rcn.mean()*100:.1f}% z {(s['cagr']-rcn.mean())/rcn.std(ddof=1):.2f} | lenh {V[n]['ntr']} | giu TB {V[n]['giu_TB']:.1f} phien")
    Y = pd.DataFrame({"WF": yr, "ngau_nhien_TV": med, "VNINDEX": E.yearly(vni)}).loc[2012:2026]
    Y["von_dung"] = wfu.groupby(wfu.index.year).mean()
    for n in names: Y[n] = E.yearly(V[n][0.0015])
    print("\nTHEO NAM (%)"); print((Y * 100).round(1).to_string()); Y.to_csv(f"{OUT}/phan_a_theo_nam.csv")
