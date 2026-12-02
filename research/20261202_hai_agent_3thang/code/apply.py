"""Ap dung quyet dinh cua agent 2 cho quy tiep theo tren du lieu tuong lai (agent khong thay). Luat: ../LUAT_CHOT_TRUOC.md.
Tra ve chuoi lai ngay theo ngay that cho: G1 (2 agent), luat may (mom), ro deu, ngau nhien (30 lan)."""
import os, sys, glob
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sim as S
MU = "/home/claude/mu"; AN = "/home/claude/an_hidden"; TK = 0.07


def ap_quy(q, select, dung_khi_lo=True, rng=None):
    D = dict(np.load(f"{AN}/q{q:02d}.npz", allow_pickle=True))
    dates = pd.to_datetime(D.pop("dates")); t0 = int(D.pop("t0_local")); D.pop("syms")
    me = [t for t in np.where(D["month_end"])[0] if t > t0][:3]
    mocs = [t0] + me
    out = np.zeros(len(dates) - t0 - 1); w = np.zeros(D["close"].shape[1]); pos = 0; dung = False; loi = False
    for k, (a, b) in enumerate(zip(mocs[:-1], mocs[1:])):
        n = b - a
        if dung or loi:
            out[pos:pos + n] = (1 + TK) ** (1 / 250) - 1; pos += n; continue
        p = select(D, a) if rng is not None else S.chon(select, D, a)
        if p is None:
            loi = True; r = np.full(n, (1 + TK) ** (1 / 250) - 1)
            if w.sum() > 0: r[0] -= S.PHI * w.sum(); w = np.zeros_like(w)
        else:
            r, w = S.giu(D, p, a, b, w)
        out[pos:pos + n] = r; pos += n
        if k == 0 and dung_khi_lo and np.prod(1 + r) - 1 <= 0:
            dung = True
            if w.sum() > 0 and len(me) > 1: out[pos - 1] -= S.PHI * w.sum(); w = np.zeros_like(w)
    end = mocs[-1]
    return pd.Series(out[: end - t0], index=dates[t0 + 1: end + 1]), loi


def ro_deu(D, t):
    return np.where(D["elig"][t])[0]


def ngau_nhien(rng):
    def f(D, t):
        ok = np.where(D["elig"][t])[0]
        return rng.choice(ok, min(20, len(ok)), replace=False)
    return f


def quyet_dinh(q):
    p = f"{MU}/q{q:02d}/quyet_dinh.txt"
    if not os.path.exists(p): return None
    d = open(p).read().strip().splitlines()[0].strip()
    return d


if __name__ == "__main__":
    qs = [int(x) for x in sys.argv[1].split(",")]
    rows = []; G, MOM, EQ = [], [], []; RND = [[] for _ in range(30)]
    for q in qs:
        d = quyet_dinh(q)
        if d is None or d.upper().startswith("TIET_KIEM") or not os.path.exists(f"{MU}/q{q:02d}/{d}"):
            sel = lambda D, t: []; ten = "TIET_KIEM" if d and d.upper().startswith("TIET_KIEM") else f"KHONG_HOP_LE:{d}"
            g, loi = ap_quy(q, sel); g[:] = (1 + TK) ** (1 / 250) - 1
        else:
            ten = d; sys.path.insert(0, f"{MU}/q{q:02d}"); sys.modules.pop("cl_1", None); sys.modules.pop("cl_2", None); sys.modules.pop("cl_3", None)
            g, loi = ap_quy(q, S.nap(f"{MU}/q{q:02d}/{d}")); sys.path.pop(0)
        m, _ = ap_quy(q, S.nap(os.path.join(HERE, "mom.py")))
        e, _ = ap_quy(q, ro_deu, dung_khi_lo=False)
        for i in range(30):
            rng = np.random.default_rng(q * 100 + i)
            r_, _ = ap_quy(q, ngau_nhien(rng), dung_khi_lo=False, rng=rng); RND[i].append(r_)
        G.append(g); MOM.append(m); EQ.append(e)
        gy = open(f"{MU}/q{q:02d}/doan_nam.txt").read().strip() if os.path.exists(f"{MU}/q{q:02d}/doan_nam.txt") else ""
        rows.append(dict(q=q, tu=str(g.index[0].date()), den=str(g.index[-1].date()), chon=ten, loi_code=loi,
                         G1=(1 + g).prod() - 1, luat_may=(1 + m).prod() - 1, ro_deu=(1 + e).prod() - 1,
                         ngau_nhien_tb=np.mean([(1 + RND[i][-1]).prod() - 1 for i in range(30)]), doan_nam=gy[:80]))
    T = pd.DataFrame(rows)
    os.makedirs(os.path.join(HERE, "..", "out"), exist_ok=True)
    tag = sys.argv[2] if len(sys.argv) > 2 else "thu"
    T.to_csv(os.path.join(HERE, "..", "out", f"tung_quy_{tag}.csv"), index=False)
    pd.to_pickle(dict(G=pd.concat(G), MOM=pd.concat(MOM), EQ=pd.concat(EQ), RND=[pd.concat(x) for x in RND]),
                 os.path.join(HERE, "..", "out", f"chuoi_{tag}.pkl"))
    pd.set_option("display.width", 200)
    print(T.round(4).to_string())
