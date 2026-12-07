import io, contextlib, os
src = open("s0_upgrade.py").read().split("R = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import pandas as pd, numpy as np
old = {f[:-4] for f in os.listdir("/home/claude/vn/data/stocks_long")}
T = tg(False)
rows = []
wl = list(C.index)
for i, t in enumerate(wl[:-1]):
    for s in T[t]:
        if s in old: continue
        r = C.at[wl[i+1], s] / C.at[t, s] - 1 if pd.notna(C.at[wl[i+1], s]) else np.nan
        rows.append((t.year, s, r))
D = pd.DataFrame(rows, columns=["nam", "ma", "r"])
print("so tuan-ma moi:", len(D), "so ma moi:", D.ma.nunique())
g = D.groupby(["nam", "ma"]).r.apply(lambda x: ((1+x.fillna(0)).prod()-1)*100).round(0)
c = (D.groupby(["nam","ma"]).r.sum()/20*100).round(1).rename("gop_diem")
X = pd.concat([g.rename("lai_khi_giu%"), c, D.groupby(["nam","ma"]).size().rename("tuan")], axis=1)
print(X.sort_values("gop_diem", ascending=False).head(15).to_string())
print(X.groupby("nam").gop_diem.sum().round(1).to_string())
u = pd.read_csv(f"{data}/universe_history.csv").set_index("symbol")
print(u.reindex(X.sort_values("gop_diem", ascending=False).head(12).index.get_level_values(1))[["exchange","first_date","last_date","status","reason"]].to_string())
