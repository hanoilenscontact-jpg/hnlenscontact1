"""Cham ket qua (sau apply.py): tung quy, tung nam, kiem doan nam, va (khi du ~51 quy) 5 dieu kien vong 1."""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [os.path.join(R, "lib")]
import numpy as np, pandas as pd
tag = sys.argv[1] if len(sys.argv) > 1 else "thu"
OUT = os.path.join(HERE, "..", "out")
T = pd.read_csv(f"{OUT}/tung_quy_{tag}.csv"); Z = pd.read_pickle(f"{OUT}/chuoi_{tag}.pkl")
yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
L = ["| Quý áp dụng | Agent 2 chọn | 2 agent | Luật máy | Rổ đều | Ngẫu nhiên TB | Agent 1 đoán năm (năm thật xét) |", "|---|---|---|---|---|---|---|"]
dung = 0
for r in T.itertuples():
    nam_that = int(r.tu[:4]) if r.tu[5:7] != "01" else int(r.tu[:4])
    m = re.search(r"(19|20)\d\d", str(r.doan_nam)); g = int(m.group()) if m else None
    nam_xet = pd.Timestamp(r.tu) - pd.Timedelta(days=2)
    if g is not None and abs(g - nam_xet.year) <= 1: dung += 1
    L.append(f"| {r.tu} → {r.den} | {r.chon} | {r.G1*100:+.1f}% | {r.luat_may*100:+.1f}% | {r.ro_deu*100:+.1f}% | {r.ngau_nhien_tb*100:+.1f}% | {g} ({nam_xet.year}) |")
G, MOM, EQ = Z["G"], Z["MOM"], Z["EQ"]
L.append(f"\nCộng dồn {G.index[0].date()} → {G.index[-1].date()}: 2 agent {((1+G).prod()-1)*100:+.1f}% | luật máy {((1+MOM).prod()-1)*100:+.1f}% | rổ đều {((1+EQ).prod()-1)*100:+.1f}% | ngẫu nhiên TB {np.mean([((1+x).prod()-1)*100 for x in Z['RND']]):+.1f}%")
L.append(f"Đoán năm đúng (sai số ≤ 1 năm): {dung}/{len(T)} quý (ngưỡng dừng: ≥ 5/8). Code lỗi: {int(T.loi_code.sum())}/{len(T)} (ngưỡng: ≥ 3/8). Chọn gửi tiết kiệm: {(T.chon=='TIET_KIEM').sum()}/{len(T)}")
if len(sys.argv) > 2 and sys.argv[2] == "vong1":
    from vong1 import kiem_vong1
    used = pd.Series(1.0, index=G.index)
    kq, dong = kiem_vong1(G, used, Z["RND"], None, a0=G.index[0].year)
    L += ["", *dong]
txt = "\n".join(L); print(txt); open(f"{OUT}/bang_{tag}.md", "w").write(txt)
