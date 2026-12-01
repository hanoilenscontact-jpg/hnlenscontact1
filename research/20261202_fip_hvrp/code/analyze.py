import pickle, numpy as np, pandas as pd, sys, os
sys.path.insert(0, '../../20261128_ssrn/code'); import engine as E
d = pickle.load(open('../out/kq.pkl', 'rb'))
yrs = list(range(2012, 2023))
yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
bk = d['basket']['2012':'2022']; vn = d['vni']['2012':'2022']; et = d['etf']['2016':'2022']
lines = []
for fam, o in d['out'].items():
    r = o['r']; R = o['rand']; u = o['used']
    Y = yr(r); YB = yr(bk); YV = yr(vn); YE = yr(et); YR = R.apply(yr)
    lines.append(f"\n## {fam} — chuỗi walk-forward 2012–2022 (sau phí 0,3% cả vòng)")
    lines.append("| Năm | Biến thể chọn (luyện 3 năm trước) | Chiến lược | TB ngẫu nhiên (30 lần) | Rổ đều | VN-Index | ETF VN30 |")
    lines.append("|---|---|---|---|---|---|---|")
    win = 0
    for y in yrs:
        rm = YR.loc[y].mean(); win += Y[y] > rm
        e = f"{YE[y]*100:.1f}%" if y in YE.index else "–"
        lines.append(f"| {y} | {o['chosen'][y]} | {Y[y]*100:.1f}% | {rm*100:.1f}% | {YB[y]*100:.1f}% | {YV[y]*100:.1f}% | {e} |")
    c = cg(r); cr = R.apply(cg); z = (c - cr.mean()) / cr.std()
    eq = (1 + r).cumprod(); mdd = (eq / eq.cummax() - 1).min()
    ub = u.mean()
    lines.append(f"\nCả giai đoạn 2012–2022: chiến lược {c*100:.1f}%/năm trên tổng vốn = {c/ub*100:.1f}%/năm trên vốn thực dùng (dùng TB {ub*100:.0f}%); TB ngẫu nhiên {cr.mean()*100:.1f}%/năm (z = {z:.2f}); rổ đều {cg(bk)*100:.1f}%/năm; VN-Index {cg(vn)*100:.1f}%/năm. Sụt vốn lớn nhất {mdd*100:.1f}%. Thắng TB ngẫu nhiên {win}/11 năm.")
    ok = (c > cg(bk)) and (c > cr.mean()) and win >= 7 and z >= 2
    lines.append(f"**Vòng 1: {'ĐẠT' if ok else 'TRƯỢT'}** (a: {c > cg(bk) and c > cr.mean()}, b: {win}/11 ≥ 7 → {win >= 7}, c: z {z:.2f} ≥ 2 → {z >= 2})")
open('../out/bang.md', 'w').write("\n".join(lines)); print("\n".join(lines))
