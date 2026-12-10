import os
OUT = os.path.abspath("out"); exec(open("rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
rows = {}
for nm, M in [("Ban 4", B4), ("B1", B4 & ~(RS[10] <= RS[30])), ("B2", B4 & ~(RS[10] <= RS[60]))]:
    d = trades(M); d["nam"] = pd.to_datetime(d.ngay).dt.year
    g = d.groupby("nam").lai.agg(["count", "mean"]); rows[(nm, "so_lenh")] = g["count"]; rows[(nm, "lai_lenh%")] = (g["mean"]*100).round(2)
T = pd.DataFrame(rows).loc[2013:2026]; print(T.to_string()); T.to_csv(f"{OUT}/lenh_theo_nam.csv")
