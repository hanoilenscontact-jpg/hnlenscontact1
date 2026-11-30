"""Phan A: Stochastic RSI cat 50 + cat lo duoi MA nhu chien luoc rieng (LUAT muc 2)."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_ssrn_dot2", "code"))
sys.path.insert(0, HERE)
import numpy as np, pandas as pd
from scipy.stats import norm
import common2 as C, engine as E
import stochrsi as SR

OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
N = 20


def indicators(M):
    K = SR.stoch_k(M.Cf)
    MA = {n: SR.sma(M.Cf, n) for n in (20, 50)}
    return K, MA


def target_path(M, K, MA, exit_k):
    T, S = M.C.shape
    Kp = np.vstack([np.full(S, np.nan), K[:-1]])
    up = (Kp <= 50) & (K > 50)
    dn = (Kp >= 50) & (K < 50)
    c = M.C
    below = np.isfinite(c) & (c < MA)
    above = np.isfinite(c) & (c > MA)
    tgt = np.zeros((T, S), bool)
    held = np.zeros(S, bool)
    for t in range(T):
        ex = held & (below[t] | (dn[t] if exit_k else False))
        held = held & ~ex
        cand = np.where(up[t] & above[t] & M.elig[t] & ~held)[0]
        room = N - held.sum()
        if room > 0 and len(cand):
            cand = cand[np.argsort(-np.nan_to_num(M.liq20[t, cand]), kind="stable")][:room]
            held[cand] = True
        tgt[t] = held
    return tgt


def to_plan(tgt):
    return {t + 1: tgt[t] for t in range(len(tgt) - 1)}


def random_matched(M, tgt, rng):
    """Moi doan nam giu (ma j tu ngay s den e) -> 1 ma ngau nhien trong ro, mua ngay s, giu den e."""
    T, S = tgt.shape
    prev = np.vstack([np.zeros(S, bool), tgt[:-1]])
    nxt = np.vstack([tgt[1:], np.zeros(S, bool)])
    starts = tgt & ~prev; ends = tgt & ~nxt
    out = np.zeros((T, S), bool); cur = np.zeros(S, bool)
    end_at = {}                                   # ma ngau nhien -> ngay ket thuc
    span_end = {}                                 # (j) -> ngay ket thuc doan dang mo cua ma that j
    for t in range(T):
        for j in np.where(starts[t])[0]:
            e = t
            while e + 1 < T and tgt[e + 1, j]: e += 1
            cand = np.where(M.elig[t] & ~cur)[0]
            if len(cand) == 0: continue
            k = rng.choice(cand); cur[k] = True; end_at[k] = e
        out[t] = cur
        for k in [k for k, e in end_at.items() if e == t]:
            cur[k] = False; del end_at[k]
    return out


if __name__ == "__main__":
    M, c = C.market()
    K, MA = indicators(M)
    vni = pd.read_csv(f"{C.DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"].pct_change().fillna(0)
    V = {}
    for n in (20, 50):
        for exk in (False, True):
            name = f"MA{n}_{'SL+K<50' if exk else 'SL'}"
            tgt = target_path(M, K, MA[n], exk)
            plan = to_plan(tgt)
            d = {}
            for cost in (0.0, 0.0015, 0.0025):
                r, ex, ntr, used = E.simulate(M, plan, cost=cost, full=True)
                d[cost] = r
                if cost == 0.0015: d["used"] = used; d["ntr"] = ntr
            rng = np.random.default_rng([20261129, n, int(exk)])
            d["rand"] = [E.simulate(M, to_plan(random_matched(M, tgt, rng)), cost=0.0015)[0] for _ in range(100)]
            hold = []                                    # so ngay giu moi lenh (theo muc tieu)
            for j in range(tgt.shape[1]):
                x = np.diff(np.r_[0, tgt[:, j].astype(int), 0]); s_ = np.where(x == 1)[0]; e_ = np.where(x == -1)[0]
                hold += list(e_ - s_)
            d["giu_TB"] = float(np.mean(hold)) if hold else np.nan
            V[name] = d
            print("xong", name, "lenh", d["ntr"], "giu TB", round(d["giu_TB"], 1), flush=True)
    pickle.dump(dict(V=V, days=M.days), open(f"{OUT}/raw_a.pkl", "wb"))

    cg = lambda r: E.stats(r)["cagr"]
    YEARS = range(2012, 2027)
    names = list(V)
    # walk-forward
    parts, rparts, pick = [], [], {}
    for y in YEARS:
        sc = {n: (lambda x: x.mean() / x.std() if x.std() > 0 else -np.inf)(V[n][0.0015][str(y - 3):str(y - 1)]) for n in names}
        b = max(sc, key=sc.get); pick[y] = b
        parts.append(V[b][0.0015][str(y)])
    wf = pd.concat(parts)
    wf5 = pd.concat([V[pick[y]][0.0025][str(y)] for y in YEARS])
    wfu = pd.concat([V[pick[y]]["used"][str(y)] for y in YEARS])
    rnd = [pd.concat([V[pick[y]]["rand"][k][str(y)] for y in YEARS]) for k in range(100)]
    rc = np.array([cg(x) for x in rnd]); c_ = cg(wf)
    z = (c_ - rc.mean()) / rc.std(ddof=1)
    yr = E.yearly(wf); ry = pd.concat([E.yearly(x) for x in rnd], axis=1); med = ry.median(axis=1)
    beat = int((yr > med).sum())
    st = E.stats(wf); vc = cg(vni["2012":"2026"])
    print("\nPHAN A — WALK-FORWARD 2012–2026, phi 0,3% ca vong")
    print(f"  lai/nam tong von {c_*100:.1f}% | von dung TB {wfu.mean()*100:.0f}% | lai/nam von thuc dung {c_/wfu.mean()*100:.1f}% | phi 0,5%: {cg(wf5)*100:.1f}% | sut max {st['mdd']*100:.1f}% | Sharpe {st['sharpe']:.2f}")
    print(f"  ngau nhien cung nhip TB {rc.mean()*100:.1f}% (p95 {np.quantile(rc,.95)*100:.1f}%) | z {z:.2f} | hon trung vi ngau nhien {beat}/15 nam | VN-Index {vc*100:.1f}%")
    print(f"  DAT: {'CO' if (z >= 2 and beat >= 10 and cg(wf5) > vc) else 'KHONG'}  (z>=2: {z>=2}, >=10/15 nam: {beat>=10}, phi 0,5% > VNI: {cg(wf5)>vc})")
    print("  chon:", pick)
    print("\nTUNG BIEN THE (co dinh, 2012–2026; chon bien the tot nhat o day la TRONG MAU, chi mo ta)")
    for n in names:
        r = V[n][0.0015]["2012":"2026"]; u = V[n]["used"]["2012":"2026"]
        rcn = np.array([cg(x["2012":"2026"]) for x in V[n]["rand"]])
        s = E.stats(r)
        print(f"  {n:12s} lai {s['cagr']*100:5.1f}% | von dung {u.mean()*100:3.0f}% -> {s['cagr']/u.mean()*100:5.1f}% | phi0 {cg(V[n][0.0]['2012':'2026'])*100:5.1f}% | sut {s['mdd']*100:6.1f}% | ngau nhien {rcn.mean()*100:5.1f}% z {(s['cagr']-rcn.mean())/rcn.std(ddof=1):5.2f} | lenh {V[n]['ntr']} | giu TB {V[n]['giu_TB']:.1f} phien")
    Y = pd.DataFrame({"WF": yr, "ngau_nhien_TV": med, "VNINDEX": E.yearly(vni)}).loc[2012:2026]
    Y["von_dung"] = wfu.groupby(wfu.index.year).mean()
    for n in names: Y[n] = E.yearly(V[n][0.0015])
    print("\nTHEO NAM (%)"); print((Y * 100).round(1).to_string())
    Y.to_csv(f"{OUT}/phan_a_theo_nam.csv")
