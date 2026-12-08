"""
PHEP THU 2 (ghi truoc khi chay, 03/12/2026): tin hieu "pha khang cu roi test lai" (video 1).

Ro: giong V5 (HOSE, GTGD TB 20 phien >= 3 ty), du lieu gom ca ma da huy. Nam khoa 2016/2018/2024 KHONG dung.
1. Khang cu = dinh swing gan nhat (H cao nhat trong 11 phien j-5..j+5), da xac nhan, trong 250 phien.
2. Pha vo ngay b: dong cua vuot khang cu (C[b] > muc, C[b-1] <= muc) va MA20 > MA50 (di cung xu huong).
3. Test lai trong phien b+2..b+20: gia thap nhat ve gan muc (L <= muc*1,02) ma dong cua van >= muc*0,97.
   Neu truoc khi co tin hieu ma dong cua < muc*0,97 -> setup hong, bo.
4. Nen xac nhan (trong ngay cham dau tien hoac 3 phien sau): nen tang (C>O), C > C[-1], dong cua o nua tren nen,
   dong cua >= muc. Mua o gia mo cua phien sau (khong mua neu mo cua sat tran).
5. Thoat theo video: cat lo = gia thap nhat cua nhip test lai; chot loi = khang cu ke tiep (dinh swing thap nhat
   tren gia mua). Bo lenh neu R:R < 2. Khong co khang cu -> doi cat lo theo day swing moi. Toi da 120 phien.
   Khop lenh: T+2, san, cat lo/chot loi nhu phep thu 1. Phi 0,3% khu hoi.
Bao cao: (a) thoat theo video, (b) giu 15 phien khong cat lo (de do rieng suc manh cua tin hieu).
So voi "nen" = lai TB cua moi ma trong ro mua cung ngay, giu 15 phien.
Bien the phu (ghi truoc): them cong VN-Index > MA50.
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
from test1_rr import Oa, Ha, La, Ca, cal, n, C, U, gapok, COST, HELD, resistance, at_floor

MA20, MA50 = C.rolling(20).mean().values, C.rolling(50).mean().values
Uv, Gv = U.values, gapok.values
VNIup = t1.VNIup[:, 0]

def signals():
    out = []
    for j in range(C.shape[1]):
        if not Uv[:, j].any(): continue
        h, lo, c, o = Ha[:, j], La[:, j], Ca[:, j], Oa[:, j]
        piv = np.zeros(n, bool)
        for q in range(5, n-5):
            w = h[q-5:q+6]
            if not np.isnan(w).any() and h[q] == w.max(): piv[q] = True
        lastpiv = np.full(n, np.nan); cur, curj = np.nan, -10**9
        for i in range(n):
            q = i-5
            if q >= 0 and piv[q]: cur, curj = h[q], q
            lastpiv[i] = cur if i-curj <= 250 else np.nan
        i = 51
        while i < n-2:
            lv = lastpiv[i-1]
            if not (Uv[i, j] and not np.isnan(lv) and c[i] > lv and c[i-1] <= lv and MA20[i, j] > MA50[i, j]):
                i += 1; continue
            b, lv = i, lv; first = None; done = False
            for s in range(b+1, min(b+21, n-1)):
                if np.isnan(c[s]): continue
                if c[s] < lv*0.97: break
                if s >= b+2 and first is None and lo[s] <= lv*1.02: first = s
                if first is not None:
                    if s > first+3: break
                    rng_ = h[s]-lo[s]
                    if c[s] > o[s] and c[s] > c[s-1] and rng_ > 0 and (c[s]-lo[s])/rng_ >= 0.5 and c[s] >= lv:
                        if Uv[s, j] and Gv[s, j]:
                            out.append(dict(t=s, j=j, lv=lv, stop=np.nanmin(lo[first:s+1]), b=b))
                        done = True; break
            i = (s+1) if done else b+1
    return pd.DataFrame(out)

def exit_video(t, j, stop):
    e = t+1; entry = Oa[e, j]
    if np.isnan(entry) or stop >= entry: return dict(skip="cat_lo_tren_gia_mua")
    R = entry-stop; res = resistance(j, t, entry)
    if not np.isnan(res):
        if (res-entry)/R < 2: return dict(skip="RR_duoi_2")
        tgt = res
    else: tgt = np.inf
    trail = np.isinf(tgt); breached = False; lastpx = entry
    for i in range(e, min(e+121, n)):
        if np.isnan(Ca[i, j]): continue
        lastpx = Ca[i, j]
        if trail and i-2 >= e:
            w = La[i-4:i+1, j]
            if not np.isnan(w).any() and La[i-2, j] == w.min() and La[i-2, j] > stop: stop = La[i-2, j]
        hit = La[i, j] <= stop
        if i < t+3: breached |= hit; continue
        if breached or hit:
            if at_floor(j, i): breached = True; continue
            px = Oa[i, j] if (breached or Oa[i, j] <= stop) else stop
            return dict(r=px/entry-1-COST, days=i-e+1, why="cat_lo")
        if Ha[i, j] >= tgt: return dict(r=max(Oa[i, j], tgt)/entry-1-COST, days=i-e+1, why="chot_loi")
    return dict(r=lastpx/entry-1-COST, days=min(121, n-e), why="het_han")

def hold15(t, j):
    e = t+1; x = min(t+16, n-1); entry = Oa[e, j]
    px = pd.Series(Ca[e:x+1, j]).ffill().iloc[-1]
    return px/entry-1-COST

if __name__ == "__main__":
    S = signals()
    S["ngay"] = cal[S.t.values]; S["nam"] = S.ngay.dt.year; S["ma"] = C.columns[S.j.values]
    S = S[~S.nam.isin(HELD) & (S.ngay >= "2013-01-01")].reset_index(drop=True)
    S["vni_up"] = VNIup[S.t.values]
    # nen: lai 15 phien TB cua moi ma trong ro, cung ngay
    e = np.arange(n);
    Cf = C.ffill(); O_ = t1.O
    r15 = (Cf.shift(-16)/O_.shift(-1)-1-COST).where(U & gapok)
    bm = r15.mean(axis=1).values
    S["r15"] = [hold15(t, j) for t, j in zip(S.t, S.j)]
    S["bm"] = bm[S.t.values]; S["hon_nen"] = S.r15-S.bm
    V = [exit_video(t, j, st) for t, j, st in zip(S.t, S.j, S.stop)]
    S = pd.concat([S, pd.DataFrame(V)], axis=1)
    S.to_pickle("t2_rows.pkl"); print("so tin hieu:", len(S))
