import numpy as np, pandas as pd
src = open("f17.py").read(); exec(src.split("rows, placebo, port = [], {}, {}")[0])
S = pd.read_csv("out17/tang_nong_lenh.csv", parse_dates=["ngay"])
SL = (EM[50].shift(5) / EM[50].shift(25) - 1)
S["doc_EMA50"] = SL.values[S.i.values, [syms.get_loc(m) for m in S.ma]]; S["nen_tot"] = S.doc_EMA50 >= 0
tt = lambda a, b: (a.mean()-b.mean())/np.sqrt(a.var()/len(a)+b.var()/len(b)) if len(a)>1 and len(b)>1 else float("nan")
for ky in ["18-22", "13-17", "23-26"]:
    X = S[S.ky == ky]; g, b = X[X.nen_tot], X[~X.nen_tot]
    print(ky, f"nen tot: {len(g)} lenh, lai TB {g.lai.mean()*100:.1f}%, trung vi {g.lai.median()*100:.1f}%, thua>=10%: {(g.lai<=-0.1).sum()} | "
          f"EMA50 doc xuong: {len(b)} lenh, lai TB {b.lai.mean()*100:.1f}%, trung vi {b.lai.median()*100:.1f}%, thua>=10%: {(b.lai<=-0.1).sum()} | t {tt(g.lai,b.lai):.2f}")
K = S[S.ky != "18-22"]; real = K.lai[K.nen_tot].mean() - K.lai[~K.nen_tot].mean(); rg = np.random.default_rng(1); n = int(K.nen_tot.sum()); pl = []
for _ in range(500):
    m = np.zeros(len(K), bool); m[rg.choice(len(K), n, replace=False)] = True; pl.append(K.lai[m].mean() - K.lai[~m].mean())
print(f"kiem gop: chenh {real*100:.1f} diem, t {tt(K.lai[K.nen_tot], K.lai[~K.nen_tot]):.2f}, hon ngau nhien {(real > np.array(pl)).mean()*100:.0f}%")
S.to_csv("out17/tang_nong_lenh.csv", index=False)
