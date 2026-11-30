"""Dung bang gia ngay (T x S) cho moi ma trong data/stocks_long, luu cache npz.
Dung lai factor_lab.load (bo phien gia 0, bo gai du lieu 1 ngay, tinh GTGD)."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "lib"))
import factor_lab as fl

DATA = os.environ.get("VN_DATA", "/home/claude/repo/data")
CACHE = os.environ.get("VN_CACHE", "/home/claude/cache/panel_ssrn.npz")


def limit_series(exch, days):
    """Bien do theo thoi ky (gia dinh, ghi trong KET_LUAN): HOSE 5% truoc 15/01/2013 roi 7%;
    HNX 7% truoc 15/01/2013 roi 10%; UPCoM 10% truoc 01/07/2016 roi 15%; khong ro -> nhu HOSE."""
    d = pd.DatetimeIndex(days)
    if exch == "HNX":
        return np.where(d < "2013-01-15", 0.07, 0.10)
    if exch == "UPCOM":
        return np.where(d < "2016-07-01", 0.10, 0.15)
    return np.where(d < "2013-01-15", 0.05, 0.07)


def build():
    O, H, L, C, V = {}, {}, {}, {}, {}
    for f in sorted(os.listdir(f"{DATA}/stocks_long")):
        d = fl.load(f"{DATA}/stocks_long/{f}")
        if len(d) < 60:
            continue
        s = f[:-4]
        O[s], H[s], L[s], C[s], V[s] = d["open"], d["high"], d["low"], d["close"], d["value"]
    C = pd.DataFrame(C)
    cnt = C.notna().sum(axis=1)
    days = cnt[(cnt >= 30) & (cnt.index >= "2008-06-01")].index
    syms = list(C.columns)
    mk = lambda D: pd.DataFrame(D).reindex(index=days, columns=syms).values.astype(np.float64)
    u = pd.read_csv(f"{DATA}/universe_history.csv")
    ex = {r.symbol: str(r.exchange).strip().upper() for r in u.itertuples()}
    LIM = np.column_stack([limit_series(ex.get(s, "HOSE"), days) for s in syms])
    np.savez_compressed(CACHE, O=mk(O), H=mk(H), L=mk(L), C=C.reindex(days).values, V=mk(V),
                        LIM=LIM, days=np.array(days.values), syms=np.array(syms))
    print("saved", CACHE, len(days), len(syms))


def get():
    if not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        build()
    z = np.load(CACHE, allow_pickle=True)
    return {k: z[k] for k in z.files}


if __name__ == "__main__":
    build()
