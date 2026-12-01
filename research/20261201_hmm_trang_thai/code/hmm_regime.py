"""HMM 2 trang thai cho VN-Index, walk-forward, xac suat LOC (forward) — theo ML4T ban 3 ch.9 (11_hmm_regimes).
Xuat out/hmm_loc_theo_ngay.csv: date, p_cang (xac suat trang thai cang thang), nam_hoc."""
import os, sys, warnings
import numpy as np, pandas as pd
from hmmlearn.hmm import GaussianHMM
from scipy.stats import multivariate_normal
from scipy.special import logsumexp
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "out")
DATA = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/repo/data"
N_INITS, N_ITER, VOLW = 10, 200, 21


def features(close):
    lr = np.log(close).diff()
    f = pd.DataFrame({"ret": lr, "vol": lr.rolling(VOLW).std()}).dropna()
    return f


def fit(X):
    best, bs = None, -np.inf
    for seed in range(N_INITS):
        try:
            m = GaussianHMM(n_components=2, covariance_type="full", n_iter=N_ITER, random_state=seed, tol=1e-4).fit(X)
            s = m.score(X)
        except (ValueError, np.linalg.LinAlgError):
            continue                       # diem khoi dau hong (hiep phuong sai suy bien): bo qua
        if s > bs: best, bs = m, s
    return best


def filtered(m, X):
    """Thuat toan forward: P(trang thai_t | quan sat <= t). Khong dung du lieu sau t."""
    logB = np.column_stack([multivariate_normal(m.means_[k], m.covars_[k]).logpdf(X) for k in range(2)])
    logA = np.log(m.transmat_); a = np.log(m.startprob_) + logB[0]; a -= logsumexp(a)
    out = np.empty((len(X), 2)); out[0] = np.exp(a)
    for t in range(1, len(X)):
        a = logsumexp(a[:, None] + logA, axis=0) + logB[t]; a -= logsumexp(a); out[t] = np.exp(a)
    return out


def run(close, years):
    F = features(close); rows = []
    for Y in years:
        tr = F[str(Y - 3):str(Y - 1)]
        mu, sd = tr.mean(), tr.std()          # chuan hoa bang so lieu CUA CUA SO HOC (khong nhin truoc)
        Z = lambda D: ((D - mu) / sd).values
        m = fit(Z(tr))
        cang = int(np.argmax([m.means_[k][1] for k in range(2)]))   # trang thai do dao dong cao
        seg = F[str(Y - 3):str(Y)]                                   # chay loc tu dau cua so hoc den het nam thi
        p = filtered(m, Z(seg))[:, cang]
        s = pd.Series(p, index=seg.index)[str(Y)]
        rows.append(pd.DataFrame({"p_cang": s, "nam_hoc": f"{Y-3}-{Y-1}",
                                  "mu_yen": (m.means_[1 - cang][0] * sd.ret + mu.ret) * 250, "mu_cang": (m.means_[cang][0] * sd.ret + mu.ret) * 250,
                                  "vol_yen": (m.means_[1 - cang][1] * sd.vol + mu.vol) * np.sqrt(250), "vol_cang": (m.means_[cang][1] * sd.vol + mu.vol) * np.sqrt(250)}))
    return pd.concat(rows)


if __name__ == "__main__":
    vni = pd.read_csv(f"{DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"]
    R = run(vni, range(2016, 2027))
    R.to_csv(f"{OUT}/hmm_loc_theo_ngay.csv")
    # kiem nhin truoc: cat du lieu o 3 ngay, xac suat phai trung
    for cut in ["2018-06-29", "2022-03-15", "2026-09-30"]:
        Y = int(cut[:4]); Rc = run(vni[:cut], [Y])
        d = (Rc["p_cang"] - R["p_cang"].reindex(Rc.index)).abs().max()
        print(f"kiem nhin truoc cat {cut}: lech max {d:.2e}")
    g = R.groupby(R.index.year).agg(p_cang_tb=("p_cang", "mean"), ty_le_ngay_cang=("p_cang", lambda x: (x >= 0.5).mean()),
                                    mu_yen=("mu_yen", "first"), mu_cang=("mu_cang", "first"), vol_yen=("vol_yen", "first"), vol_cang=("vol_cang", "first"))
    print((g * 100).round(1).to_string())
