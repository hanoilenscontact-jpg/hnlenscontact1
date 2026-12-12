import pandas as pd, numpy as np
rows = []
for nm, f, hi, W, L in [("S0+A", "out/lenh_lenh_S0A.csv", 3.0, .30, -.15), ("Ban 4", "out/lenh_lenh_Ban4.csv", 2.5, .15, -.10)]:
    F = pd.read_csv(f)
    for mau, Z in [("dao dong manh", F[F.DD60 >= hi]), ("tat ca", F)]:
        for k in ["RSI<50", "RSI<40"]:
            c = Z["con_" + k]; hit = c.notna()
            new = np.where(hit, (1 + Z.lai) / (1 + c.fillna(0)) - 1, Z.lai)   # lai neu ban ngay sau su kien
            for g, m in [("thua lon", Z.lai <= L), ("thang lon", Z.lai >= W), ("con lai", (Z.lai > L) & (Z.lai < W))]:
                h = hit & m
                rows.append(dict(cl=nm, mau=mau, su_kien=k, nhom=g, n_nhom=int(m.sum()), n_cham=int(h.sum()),
                    lai_cu_TB=round(Z.lai[h].mean()*100, 2), lai_moi_TB=round(new[h.values].mean()*100, 2)))
            rows.append(dict(cl=nm, mau=mau, su_kien=k, nhom="TAT CA LENH", n_nhom=len(Z), n_cham=int(hit.sum()),
                lai_cu_TB=round(Z.lai.mean()*100, 2), lai_moi_TB=round(new.mean()*100, 2)))
R = pd.DataFrame(rows); R.to_csv("out/thoat_rsi.csv", index=False); pd.set_option("display.width", 200); print(R.to_string())
