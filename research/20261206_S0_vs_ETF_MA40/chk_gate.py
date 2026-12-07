exec(open("s0_exvin.py").read().split("\nR = {}\nfor nm")[0])
import pandas as pd
G = pd.DataFrame({"vni_ok": ok40_vni, "exvin_ok": ok40_ex})
print(G.groupby(G.index.year).mean().loc[2023:2026].round(2))
m = G.loc["2025-06-01":]; print(m[m.vni_ok != m.exvin_ok])
print(G.loc["2026-01-01":].resample("ME").mean().round(2))
