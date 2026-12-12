import time; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
import pandas as pd, numpy as np
# (d) suat de trong vi ma trong danh muc nhung cong trendline dong
cur, prev, rows = set(), set(), []
for t in C.index:
    s = sc52.loc[t][elig.loc[t]].dropna()
    if len(s) < 2 * N: cur = set()
    else:
        cur = {x for x in cur if x in s.index}
        if cur: cur -= set(s[list(cur)].nsmallest(2).index)
        if ok40.loc[t]:
            for x in s.sort_values(ascending=False).index:
                if len(cur) >= N: break
                if x in cur: continue
                if not bool(A.loc[t].get(x, False)): continue
                cur.add(x)
    tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
    if not ok40.loc[t]: o &= prev
    rows.append(dict(tuan=t, ok40=bool(ok40.loc[t]), trong_cur=len(cur), cong_dong=sum(1 for x in cur if tl.get(x, 0) != 1), giu=len(o))); prev = o
Z = pd.DataFrame(rows).set_index("tuan"); Z = Z[Z.index >= "2013-01-01"]; Z["nam"] = Z.index.year
print(Z.groupby("nam")[["trong_cur", "cong_dong", "giu"]].mean().round(1).to_string())
print("TB 2013-26: ma trong danh muc", round(Z.trong_cur.mean(), 1), "| cong dong (giu cho de tien)", round(Z.cong_dong.mean(), 1), "| dang giu", round(Z.giu.mean(), 1),
      "| tuan ok40 tat", round((~Z.ok40).mean()*100, 1), "%")
# (e) phan lai do tien nhan roi huong 4%/nam
base = simw(TG); e = base.attrs["expo"]; x0 = base - (1 - 0)*0  # base da gom lai tien
rr_no = base.copy()
print("von dung TB", round(e*100, 1), "% -> tien nhan roi TB", round((1-e)*100, 1), "% x 4%/nam ~", round((1-e)*4, 2), "diem %/nam")
