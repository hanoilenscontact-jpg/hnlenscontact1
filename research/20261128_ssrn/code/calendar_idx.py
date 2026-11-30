"""Ho I: hieu ung lich tren diem VN-Index (2012-2026), tru 0,15%/chieu (0,3% ca vong) moi lan vao/ra.
I1 Cuoi/dau thang: chi cam phien cuoi thang + 3 phien dau thang sau.
I2 Truoc Tet: chi cam 5 phien truoc ky nghi Tet (khoang trong >= 5 ngay lich giua 2 phien, thang 1-2)."""
import numpy as np, pandas as pd
import engine as E

idx = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"]
r = idx.pct_change().fillna(0)
d = idx.index
per = d.to_period("M")
pos_in_m = pd.Series(1, index=d).groupby(per).cumsum().values
n_in_m = pd.Series(1, index=d).groupby(per).transform("count").values
tom = (pos_in_m == n_in_m) | (pos_in_m <= 3)
gap = pd.Series(d[1:] - d[:-1], index=d[:-1]).reindex(d).fillna(pd.Timedelta(0))
tet_last = (gap >= pd.Timedelta(days=5)) & np.isin(d.month, [1, 2])
pre = np.zeros(len(d), bool)
for i in np.where(tet_last)[0]:
    pre[max(0, i - 4): i + 1] = True


def strat(mask, cost=0.0015):
    m = pd.Series(mask, index=d)
    entries = (m & ~m.shift(1, fill_value=False)).astype(int)
    exits = (m & ~m.shift(-1, fill_value=False)).astype(int)
    return r.where(m, 0.0) - (entries + exits) * cost


out = []
for name, mask in [("I1_cuoi_dau_thang", tom), ("I2_truoc_Tet", pre), ("VNINDEX_giu_ca", np.ones(len(d), bool))]:
    s = strat(mask) if name != "VNINDEX_giu_ca" else r
    st = E.stats(s, "2012", "2026"); y = E.yearly(s)
    days_in = mask.sum()
    avg_in = r[mask].mean() * 100; avg_out = r[~mask].mean() * 100 if (~mask).any() else np.nan
    out.append(dict(ten=name, so_phien_cam=int(days_in), lai_TB_ngay_cam_pct=round(avg_in, 3), lai_TB_ngay_khac_pct=round(avg_out, 3),
                    cagr_2012_2026=round(st["cagr"] * 100, 1), sut_max=round(st["mdd"] * 100, 1),
                    nam_duong=int((y > 0).sum()), so_nam=len(y)))
    print(name, "theo nam:", (y * 100).round(1).to_dict())
print(pd.DataFrame(out).to_string(index=False))
print("so ky Tet tim thay:", int(tet_last.sum()), list(d[tet_last].strftime("%Y-%m-%d")))
