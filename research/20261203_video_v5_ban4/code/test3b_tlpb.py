"""
PHEP THU 3 (ghi truoc khi chay, 03/12/2026): "Trendline Pullback" (video 2), chi chieu mua.

Ro, khop lenh, phi, nam khoa: giong phep thu 1 va 2.
Diem swing (nen ngay): day = L thap nhat trong 7 phien j-3..j+3; dinh = H cao nhat trong 7 phien; xac nhan sau 3 phien.
1. Xu huong tang manh: 2 dinh swing gan nhat di len (dinh sau cao hon) va 2 day swing gan nhat di len (day sau cao hon).
2. Trendline: noi 2 day swing gan nhat (di len). Gia tri duong o ngay i = keo dai thang 2 day nay.
3. Khong duoi gia: sau day thu 2, gia da tung dong cua cach duong >= 5% (co nhip tang roi moi quay lai).
   Pullback: L <= duong*1,01 va dong cua >= duong*0,99.
4. Khung tuan ung ho: dong cua tuan truoc van tren trendline tuan cua chinh no (cong k=2 dang dung o chien luoc 52 tuan).
5. Nen xac nhan (ngay cham dau tien hoac 3 phien sau): C>O, C>C[-1], dong cua nua tren nen, dong cua >= duong.
   Mua o gia mo cua phien sau.
6. Thoat theo video: cat lo = day nhip pullback (thap nhat tu ngay cham den ngay tin hieu);
   chot loi = khang cu ke tiep (dinh swing thap nhat tren gia mua, 11 phien, 250 phien);
   R:R < 2 thi bo lenh ("du khoang trong toi muc tieu"); khong co khang cu -> doi cat lo theo day swing moi. Toi da 120 phien.
Bao cao: (a) giu 15 phien, so voi nen; (b) thoat theo video. Bien the phu ghi truoc: them cong VN-Index > MA50.
SUA SAU KIEM TRA TAY (03/12): (1) nhip cach xa >=5% phai co tu truoc ngay cham;
(2) cat lo = thap hon giua day nhip pullback va day swing gan nhat (dung video).
"""
import sys; sys.path.insert(0, "/home/claude/rr"); sys.path.insert(0, "/home/claude/z")
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
from test1_rr import Oa, Ha, La, Ca, cal, n, C, U, gapok, COST, HELD
from test2_retest import exit_video, hold15
from vn_gate import swing_gate

Uv, Gv = U.values, gapok.values
VNIup = t1.VNIup[:, 0]
P = t1.P

def weekly_ok(s):
    d = pd.DataFrame({"high": P["high"][s], "low": P["low"][s], "close": P["close"][s]}).dropna()
    if len(d) < 60: return np.zeros(n, bool)
    w = d.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    g = swing_gate(w, k=2)
    g.index = g.index + pd.Timedelta(days=1)          # chi dung tuan da dong cua truoc ngay i
    return g.reindex(cal, method="ffill").fillna(0).values.astype(bool)

def signals():
    out = []
    for j in range(C.shape[1]):
        if not Uv[:, j].any(): continue
        h, lo, c, o = Ha[:, j], La[:, j], Ca[:, j], Oa[:, j]
        wk = weekly_ok(C.columns[j])
        lows, highs = [], []
        far = False; first = None; i = 10
        while i < n-2:
            q = i-3                                   # diem swing tai q xac nhan o ngay i
            wl, wh = lo[q-3:q+4], h[q-3:q+4]
            if not np.isnan(wl).any() and lo[q] == wl.min():
                lows.append(q); far = False; first = None
            if not np.isnan(wh).any() and h[q] == wh.max(): highs.append(q)
            ok = len(lows) >= 2 and len(highs) >= 2 and lo[lows[-1]] > lo[lows[-2]] and h[highs[-1]] > h[highs[-2]]
            if not ok or np.isnan(c[i]): i += 1; continue
            p1, p2 = lows[-2], lows[-1]
            line = lo[p1] + (lo[p2]-lo[p1])*(i-p1)/(p2-p1)
            was_far = far                              # SUA 1: phai cach xa tu TRUOC ngay cham
            if c[i] >= line*1.05: far = True
            if was_far and first is None and lo[i] <= line*1.01 and c[i] >= line*0.99: first = i
            if first is not None:
                if c[i] < line*0.99 or i > first+3: first = None; far = False; i += 1; continue
                rg = h[i]-lo[i]
                if c[i] > o[i] and c[i] > c[i-1] and rg > 0 and (c[i]-lo[i])/rg >= 0.5 and c[i] >= line:
                    if Uv[i, j] and Gv[i, j] and wk[i]:
                        out.append(dict(t=i, j=j, stop=min(np.nanmin(lo[first:i+1]), lo[p2])))
                    first = None; far = False
            i += 1
    return pd.DataFrame(out)

if __name__ == "__main__":
    S = signals()
    S["ngay"] = cal[S.t.values]; S["nam"] = S.ngay.dt.year; S["ma"] = C.columns[S.j.values]
    S = S[~S.nam.isin(HELD) & (S.ngay >= "2013-01-01")].reset_index(drop=True)
    S["vni_up"] = VNIup[S.t.values]
    r15 = (C.ffill().shift(-16)/t1.O.shift(-1)-1-COST).where(U & gapok)
    bm = r15.mean(axis=1).values
    S["r15"] = [hold15(t, j) for t, j in zip(S.t, S.j)]
    S["bm"] = bm[S.t.values]; S["hon_nen"] = S.r15-S.bm
    V = [exit_video(t, j, st) for t, j, st in zip(S.t, S.j, S.stop)]
    S = pd.concat([S, pd.DataFrame(V)], axis=1)
    S.to_pickle("t3b_rows.pkl"); print("so tin hieu:", len(S))
