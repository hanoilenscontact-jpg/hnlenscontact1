"""Tham do (ghi ro KHONG phai ung vien): ghep 50/50 ho B (walk-forward) voi 52 tuan; so lai gop (phi 0) vs ngau nhien."""
import pickle, numpy as np, pandas as pd
import engine as E
import analyze as A   # chay lai walk-forward (in bang chinh)

res, rand = A.res, A.rand
rB, ch = A.wf("B_rui_ro_thap", 0.0015)
r52 = res[("HIGH52_ref", 0.0015)]["2012":]
mix = 0.5 * rB + 0.5 * r52.reindex(rB.index).fillna(0)     # can bang lai moi ngay (gan dung, bo qua phi can bang)
vni = A.vni["2012":]
print("\nTHAM DO 50/50 (2012-2026, phi 0,3% ca vong):")
for nm, s in [("B walk-forward", rB), ("52 tuan", r52), ("50/50", mix), ("VN-Index", vni)]:
    st = E.stats(s, "2012", "2026"); st3 = E.stats(s, "2023", "2026")
    print(f"  {nm:15s} lai/nam {st['cagr']*100:5.1f}  sut max {st['mdd']*100:6.1f}  Sharpe {st['sharpe']:.2f}  | 2023-2026 lai/nam {st3['cagr']*100:5.1f}")
print("  theo nam 50/50 (%):", (E.yearly(mix) * 100).round(1).to_dict())
# phi 0: chon ma that su hon ngau nhien bao nhieu
r0 = A.res
rc0 = np.array([E.stats(x, "2012", "2026")["cagr"] for x in rand["M0"]])
print("\nPHI 0% (2012-2026): ngau nhien thang trung vi", round(np.median(rc0) * 100, 1), "p95", round(np.quantile(rc0, .95) * 100, 1))
for n in ["LV60", "LV250", "MAX20", "MOM12_1", "RESMOM12", "REV_L20_H20", "ABVOL", "ON_H20", "SEASON", "HIGH52_ref"]:
    print(f"  {n:12s} phi 0: {E.stats(res[(n, 0.0)], '2012', '2026')['cagr']*100:5.1f}   phi 0,3 ca vong: {E.stats(res[(n, 0.0015)], '2012', '2026')['cagr']*100:5.1f}")
for n in ["TRAN_H1", "TRAN_H5", "SAN_H1", "SAN_H5", "REV_L5_H5"]:
    print(f"  {n:12s} phi 0: {E.stats(res[(n, 0.0)], '2012', '2026')['cagr']*100:5.1f}   phi 0,3 ca vong: {E.stats(res[(n, 0.0015)], '2012', '2026')['cagr']*100:5.1f}  (so voi ngau nhien khop su kien chi co o phi 0,3)")
