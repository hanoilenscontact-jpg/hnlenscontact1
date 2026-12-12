# Kiem DOC LAP tung doan trendline (ket qua JS) theo dac ta v2.1 — viet rieng, khong dung code tl_v2
import json, numpy as np, pandas as pd
exec(open("tl_ref.py").read().split("def segs_out")[0].replace("from tl_v2 import support_v2", ""))
J = json.load(open("tl_js.json")); err = {}; n = {"ngay": 0, "tuan": 0}
def E(kh, msg, s): err.setdefault((kh, msg), []).append(s)
for s, d in stocks():
    for kh, x, tol, nb, span, stale in (("ngay", d, 0.02, 2, 20, 120), ("tuan", d.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna(), 0.03, 1, 10, 52)):
        Lg, Cg = np.log(x.low.values), np.log(x.close.values); N = len(Cg)
        piv = lambda t: t >= 2 and t + 2 < N and Lg[t] <= Lg[t - 2:t + 3].min()
        prev_end, prev_last = -1, -1
        for a, b, c, st, en, hh, tch, m in J[s][kh]:
            n[kh] += 1; line = lambda i: Lg[a] + m * (i - a)
            if not (piv(a) and piv(b) and piv(c)): E(kh, "1 diem neo khong phai day", s)
            if not (Lg[b] > Lg[a]): E(kh, "3 day sau khong cao hon", s)
            if c - a < span: E(kh, "13 khoang cach a-c ngan", s)
            if c != st - 2: E(kh, "xac nhan khong dung luc day 3 vua xac nhan", s)
            if abs(Lg[c] - line(c)) > tol + 1e-12: E(kh, "4 day 3 khong cham", s)
            if (Cg[a:st + 1] < np.array([line(i) for i in range(a, st + 1)]) - tol - 1e-12).any(): E(kh, "5 dong cua xuyen duong truoc xac nhan", s)
            if Cg[st] < line(st) - 1e-12: E(kh, "5a nen xac nhan dong cua duoi duong", s)
            if a <= prev_end or a <= prev_last: E(kh, "9 dung day cu truoc diem gay/het han", s)
            last = max(tch)
            for p in tch[3:]:
                if not (piv(p) and abs(Lg[p] - line(p)) <= tol + 1e-12 and st - 2 < p): E(kh, "7 lan cham them sai", s)
            stop = en if en is not None else N - 1
            # khong gay som hon
            run = 0
            for i in range(st, stop + 1):
                below = Cg[i] < line(i); run = run + 1 if below else 0
                if i < stop and run >= nb: E(kh, "8 le ra da gay som hon", s); break
            if en is not None and hh is None and run < nb: E(kh, "8 diem gay sai", s)
            if hh is not None and not (hh - last > stale): E(kh, "12 het han sai", s)
            if hh is None and en is None and (N - 1) - last > stale: E(kh, "12 le ra het han", s)
            prev_end = en if en is not None else 10**9; prev_last = last if hh is not None else -1
            if hh is not None: prev_end = -1
print("so doan da kiem:", n); print("LOI:", {k: (len(v), v[:3]) for k, v in err.items()} or "khong co")
