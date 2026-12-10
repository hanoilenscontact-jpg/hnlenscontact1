"""Bo sung 10/12 22:25 (sau khi chay, tra loi cau hoi 'vi sao quan sat va backtest khac nhau'):
lai TB cua dung nhom 'dao dong manh (nguong co dinh DD60) + dinh 52 tuan lap trong <= 10 phien' tren danh sach lenh."""
import pandas as pd, numpy as np
D = "/home/claude/repo/research/20261210_dao_dong_so_dinh/out/"
for nm, f, hi, W, Ls in [("S0+A","lenh_S0A.csv",3.0,.30,-.15),("Ban 4","lenh_Ban4.csv",2.5,.15,-.10)]:
    T = pd.read_csv(D + f); T["g"] = np.where((T.DD60>=hi)&(T.phien_tu_dinh52<=9),"manh+dinh moi",np.where(T.DD60>=hi,"manh, dinh cu","con lai"))
    for g, Z in T.groupby("g"):
        print(nm, g, len(Z), "laiTB %.2f" % (Z.lai.mean()*100), "WR %.1f" % ((Z.lai>0).mean()*100), "thang lon %.1f" % ((Z.lai>=W).mean()*100), "thua lon %.1f" % ((Z.lai<=Ls).mean()*100))
