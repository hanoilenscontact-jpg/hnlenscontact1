"""Diem xep hang cho tung bien the da chot trong LUAT_CHOT_TRUOC.md (muc 3). Tat ca chi dung du lieu den ngay T."""
import numpy as np, pandas as pd


def _df(x): return pd.DataFrame(x)


def ret_L(M, L):
    return M.Cf / _df(M.Cf).shift(L).values - 1


def high52(M):
    hi = _df(M.H).rolling(250, min_periods=200).max().values
    return M.C / hi


def lowvol(M, L):
    return -_df(M.r).rolling(L, min_periods=int(L * 0.8)).std().values


def lowmax(M, L=20):
    return -_df(M.r).rolling(L, min_periods=15).max().values


def mom(M, L, skip=20):
    return _df(M.Cf).shift(skip).values / _df(M.Cf).shift(L).values - 1


def resmom(M, L, skip=20, beta_win=250):
    r = _df(M.r)
    m = r.where(_df(M.elig)).mean(axis=1)          # thi truong = TB deu cac ma du dieu kien
    cov = r.rolling(beta_win, min_periods=200).cov(m)
    var = m.rolling(beta_win, min_periods=200).var()
    beta = cov.div(var, axis=0)
    e = r - beta.mul(m, axis=0)                    # phan lai rieng (beta tinh den ngay T)
    s = e.shift(skip)
    w = L - skip
    num = s.rolling(w, min_periods=int(w * 0.8)).sum()
    den = s.rolling(w, min_periods=int(w * 0.8)).std()
    return (num / den).values


def abvol(M, pos=False):
    v = _df(M.V)
    x = (v.rolling(5, min_periods=4).mean() / v.rolling(60, min_periods=45).mean()).values
    if pos:
        x = np.where(ret_L(M, 5) > 0, x, np.nan)
    return x


def overnight(M, L=20):
    on = np.log(M.O / M.prevC)
    on[~np.isfinite(on)] = np.nan
    return _df(on).rolling(L, min_periods=int(L * 0.8)).sum().values


def season(M):
    """Lai cung thang lich, TB 1-5 nam truoc (can >=3 nam). Tinh o cuoi thang T cho thang T+1."""
    me = sorted(M.month_end)
    Cm = M.Cf[me]                                  # gia cuoi moi thang
    rm = Cm / np.vstack([np.full(Cm.shape[1], np.nan), Cm[:-1]]) - 1   # lai thang k (ket thuc o me[k])
    out = np.full(M.C.shape, np.nan)
    for k in range(len(me)):
        # tin hieu o cuoi thang k du bao thang k+1 -> lay lai thang k+1-12y
        lags = [k + 1 - 12 * y for y in range(1, 6)]
        lags = [l for l in lags if 1 <= l < len(me)]
        if len(lags) < 3: continue
        with np.errstate(all='ignore'):
            out[me[k]] = np.nanmean(rm[lags], axis=0)
        cnt = np.isfinite(rm[lags]).sum(axis=0)
        out[me[k]][cnt < 3] = np.nan
    return out
