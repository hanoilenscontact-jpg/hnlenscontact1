"""Dung lai he so F(t) = gia that / gia da dieu chinh cho tung ma, tu su kien (co tuc tien, co tuc CP, CP thuong, quyen mua gia 10.000).
Gia that hom nay = gia dieu chinh (F = 1). Di nguoc thoi gian: qua moi ngay GDKHQ, F_truoc = F_sau*(1+r) (CP) hoac F_sau + D/gia_dc(ngay truoc) (tien)
hoac quyen mua: F_truoc = F_sau*(1+r)*Pc/(Pc + r*10000) voi Pc = gia that ngay truoc."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
D = "/home/claude/data_gop/stocks_long/"
E = pd.read_csv("/home/claude/repo/data/events_doanh_nghiep.csv", low_memory=False, parse_dates=["ngay_GDKHQ"])
E = E.dropna(subset=["ngay_GDKHQ"])
cp = E[(E.loai == "co_tuc_co_phieu") | ((E.loai == "phat_hanh_co_phieu") & E.tieu_de.str.contains("thưởng", case=False, na=False))]
cp = cp[cp.ty_le > 0].drop_duplicates(["ma", "ngay_GDKHQ", "ty_le"]); cp["kieu"] = "cp"
qm = E[(E.loai == "quyen_mua") & (E.ty_le > 0)].drop_duplicates(["ma", "ngay_GDKHQ", "ty_le"]).copy(); qm["kieu"] = "qm"
tm = E[E.loai == "co_tuc_tien"].copy(); tm["D"] = tm.gia_tri_tren_cp.fillna(tm.ty_le * 10000)
tm = tm[tm.D > 0].drop_duplicates(["ma", "ngay_GDKHQ", "D"]); tm["kieu"] = "tm"
EV = pd.concat([cp[["ma", "ngay_GDKHQ", "ty_le", "kieu"]], qm[["ma", "ngay_GDKHQ", "ty_le", "kieu"]], tm[["ma", "ngay_GDKHQ", "D", "kieu"]]])
EVg = {m: g.sort_values("ngay_GDKHQ", ascending=False) for m, g in EV.groupby("ma")}
def F_series(m, d):
    """d: khung gia (fl.load), tra ve Series F theo ngay."""
    unit = 1000 if d.close.max() < 1000 else 1; adj = d.close * unit; idx = d.index
    F = pd.Series(1.0, index=idx); f = 1.0; g = EVg.get(m)
    if g is None: return F, unit
    cuts = []
    for r in g.itertuples():
        e = r.ngay_GDKHQ
        pre = adj[idx < e]
        if not len(pre) or e > idx[-1]: continue
        a = pre.iloc[-1]
        if r.kieu == "cp": f = f * (1 + r.ty_le)
        elif r.kieu == "tm": f = f + r.D / a
        else:
            pc = a * f; f = f * (1 + r.ty_le) * pc / (pc + r.ty_le * 10000) if pc > 0 else f
        cuts.append((e, f))
    # F(t) = f cua su kien som nhat co ngay GDKHQ > t
    vals = np.ones(len(idx)); cuts = sorted(cuts)   # tang dan theo ngay
    for e, fv in reversed(cuts):   # tu muon den som: ap cho moi ngay < e
        vals[idx < e] = fv
    return pd.Series(vals, index=idx), unit
if __name__ == "__main__":
    K = pd.read_csv("out/gia_that_vs_dieu_chinh_2018.csv")
    rows = []
    for r in K.itertuples():
        f = D + r.ma + ".csv"
        if not os.path.exists(f): continue
        d = fl.load(f); F, unit = F_series(r.ma, d)
        z = F["2018-08-30":"2018-09-28"]
        if len(z): rows.append(dict(ma=r.ma, F_khoi_ngoai=r.ty_le_that_chia_dieu_chinh, F_dung_lai=float(z.median())))
    Z = pd.DataFrame(rows); Z["sai_lech"] = Z.F_dung_lai / Z.F_khoi_ngoai - 1
    print("so ma:", len(Z)); print(Z.sai_lech.describe(percentiles=[.1, .25, .5, .75, .9]).round(3))
    print("% ma sai lech trong +-10%:", round((Z.sai_lech.abs() <= .10).mean()*100, 1), "| trong +-20%:", round((Z.sai_lech.abs() <= .20).mean()*100, 1))
    print("tuong quan log:", round(np.corrcoef(np.log(Z.F_dung_lai), np.log(Z.F_khoi_ngoai))[0, 1], 3))
    print(Z[Z.ma.isin(["HPG", "VNM", "SSI", "MWG", "VIC", "FLC"])].round(2).to_string())
    Z.to_csv("out/kiem_dung_lai_F_2018.csv", index=False)
