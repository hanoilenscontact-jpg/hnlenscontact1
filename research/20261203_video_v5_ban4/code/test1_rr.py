"""
PHEP THU 1 (ghi truoc khi chay, 03/12/2026): R:R theo cau truc gia thay cho giu 15 phien, tren lenh V5.

V5 (= V5-A2, dung lai dung cong thuc cac phien truoc; CHUA co bo loc "em" cua V6):
  ung vien: VR>=1.3; dong cua o 65-85% bien nen; C>C[-1]; MA5>MA20; diem>=2
            (diem: tang 60 phien 15-40% +2, 10-15% +1, >40% -2, < -20% +1; RSI>80 +2, RSI>75 +1)
  ro: HOSE, GTGD TB 20 phien >= 3 ty; VN-Index > MA50; gia mo cua hom sau < tran (+6,8%)
  top 3/ngay theo diem -> RSI -> VR; cooldown 15 ngay lich moi ma.
  Mua o gia mo cua phien t+1.

Cach thoat (bao cao tat ca, khong chon cai dep nhat):
  A  Giu 15 phien (goc): ban o gia dong cua phien t+16 (dung quy uoc cu).
  B  Cat lo duoi day swing gan nhat, khong chot loi, toi da 15 phien  -> tach rieng tac dong cua cat lo.
  C  Cat lo duoi day swing + chot loi 2R, khong gioi han thoi gian (toi da 120 phien).
  D  Cat lo duoi day swing + chot loi 3R, toi da 120 phien.
  E  Dung video: cat lo duoi day swing, chot o khang cu gan nhat (dinh swing cu gan nhat tren gia mua);
     BO lenh neu R:R < 2. Neu khong co khang cu (gia o dinh moi) thi doi cat lo len day swing moi
     (trailing) cho den khi bi cham. Toi da 120 phien.
Dinh nghia:
  day swing = L[j] thap nhat trong 5 phien j-2..j+2, chi dung khi da xac nhan (j <= t-2), trong 60 phien;
              lay day swing GAN NHAT nam DUOI gia mua. Khong co -> lenh do khong co cat lo (B..E bo lenh).
  dinh swing (khang cu) = H[j] cao nhat trong 11 phien j-5..j+5, da xac nhan, trong 250 phien; lay dinh THAP NHAT
              nam tren gia mua. R = gia mua - cat lo.
Khop lenh thuc te:
  T+2: mua phien t+1 thi som nhat ban phien t+3.
  Cat lo: neu gia da thung cat lo truoc ngay duoc ban -> ban o gia mo cua ngay duoc ban dau tien;
          neu thung trong ngay -> ban o min(gia mo, cat lo).
  Chot loi: lenh ban gioi han -> khop o max(gia mo, muc chot) khi H >= muc chot.
  Cung ngay cham ca 2: tinh cat lo (bat loi cho minh).
  San: neu gia mo va gia dong deu nam san thi khong ban duoc, thu lai phien sau (HOSE 7%).
  Phi 0,3% khu hoi (anh chot 26/11). Nam khoa 2016, 2018, 2024 KHONG dung.
"""
import pickle, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
k = pickle.load(open("panel.pkl", "rb")); P, idx, ex = k["P"], k["idx"], k["ex"]
O, H, L, C = P["open"], P["high"], P["low"], P["close"]
cal = C.index; n = len(cal)
COST, HELD = 0.003, (2016, 2018, 2024)
hose = ex.reindex(C.columns).eq("HOSE").values
val20 = P["value"].rolling(20, min_periods=20).mean()
d_ = C.diff(); g = d_.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); l = (-d_.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
RSI = 100 - 100/(1+g/l)
V = P["value"]/C  # khoi luong (ty le, chi dung VR)
VR = V/V.rolling(20).mean(); clv = (C-L)/(H-L); ma = lambda x: C.rolling(x).mean(); td = (C/C.shift(60)-1)*100
sc = pd.DataFrame(np.select([(td>=15)&(td<=40),(td>=10)&(td<15),td>40,td<-20],[2,1,-2,1],0)
                  + np.select([RSI>80,RSI>75],[2,1],0), index=cal, columns=C.columns)
vni = idx["close"]; VNIup = (vni > vni.rolling(50).mean()).values[:, None]
gapok = (O.shift(-1)/C - 1) < 0.068
U = (val20 >= 3e9) & C.notna() & hose & O.shift(-1).notna()
cand = (VR>=1.3)&(clv>=.65)&(clv<=.85)&(C>C.shift(1))&(ma(5)>ma(20))&(sc>=2)&U&VNIup&gapok

def pick(cand):
    st = cand.stack(); st = st[st].reset_index(); st.columns = ["ngay","ma","x"]
    kk = pd.MultiIndex.from_arrays([st.ngay, st.ma])
    for nm, X in [("sc",sc),("rsi",RSI),("vr",VR)]: st[nm] = X.stack().reindex(kk).values
    st = st.sort_values(["ngay","sc","rsi","vr"], ascending=[True,False,False,False])
    out, last = [], {}
    for d, gg in st.groupby("ngay"):
        m = 0
        for _, x in gg.iterrows():
            if m >= 3: break
            if x.ma in last and (d-last[x.ma]).days < 15: continue
            last[x.ma] = d; m += 1; out.append((d, x.ma))
    return pd.DataFrame(out, columns=["ngay","ma"])

# ---------- mo phong thoat lenh ----------
Oa, Ha, La, Ca = O.values, H.values, L.values, C.values
col = {s:i for i,s in enumerate(C.columns)}; pos = {d:i for i,d in enumerate(cal)}

def swing_low(j, t, entry):
    lo = La[max(0,t-62):t+1, j]
    for q in range(len(lo)-3, 1, -1):           # q = vi tri trong cua so; can q+2 <= t (da xac nhan)
        w = lo[q-2:q+3]
        if np.isnan(w).any(): continue
        if lo[q] == w.min() and lo[q] < entry: return lo[q]
    return np.nan

def resistance(j, t, entry):
    hi = Ha[max(0,t-255):t+1, j]; best = np.nan
    for q in range(5, len(hi)-5):
        w = hi[q-5:q+6]
        if np.isnan(w).any(): continue
        if hi[q] == w.max() and hi[q] > entry and (np.isnan(best) or hi[q] < best): best = hi[q]
    return best

def at_floor(j, i):
    pc = Ca[i-1, j]
    return Oa[i, j] <= pc*0.93*1.003 and Ca[i, j] <= pc*0.93*1.003

def run_exit(t, j, rule):
    e = t+1; entry = Oa[e, j]
    if np.isnan(entry): return None
    if rule == "A":
        x = min(t+16, n-1); px = pd.Series(Ca[e:x+1, j]).ffill().iloc[-1]
        return dict(r=px/entry-1-COST, days=x-e+1, why="het_han")
    stop = swing_low(j, t, entry)
    if np.isnan(stop): return dict(skip="khong_co_day")
    R = entry - stop
    if rule == "B": tgt, maxd = np.inf, 16
    elif rule == "C": tgt, maxd = entry+2*R, 121
    elif rule == "D": tgt, maxd = entry+3*R, 121
    else:
        res = resistance(j, t, entry); maxd = 121
        if not np.isnan(res):
            if (res-entry)/R < 2: return dict(skip="RR_duoi_2", rr=(res-entry)/R)
            tgt = res
        else: tgt = np.inf
    trail = (rule == "E" and np.isinf(tgt))
    breached = False; lastpx = entry
    for i in range(e, min(e+maxd, n)):
        if np.isnan(Ca[i, j]): continue
        lastpx = Ca[i, j]
        if trail and i-2 >= e:                       # day swing moi da xac nhan -> doi cat lo len
            w = La[i-4:i+1, j]
            if not np.isnan(w).any() and La[i-2, j] == w.min() and La[i-2, j] > stop: stop = La[i-2, j]
        can_sell = i >= t+3
        hit_stop = La[i, j] <= stop
        if not can_sell:
            breached |= hit_stop; continue
        if (breached or hit_stop):
            if at_floor(j, i): breached = True; continue
            px = Oa[i, j] if (breached or Oa[i, j] <= stop) else stop
            return dict(r=px/entry-1-COST, days=i-e+1, why="cat_lo")
        if Ha[i, j] >= tgt:
            return dict(r=max(Oa[i, j], tgt)/entry-1-COST, days=i-e+1, why="chot_loi")
    return dict(r=lastpx/entry-1-COST, days=min(maxd, n-e), why="het_han")

if __name__ == "__main__":
    tr = pick(cand)
    tr["nam"] = tr.ngay.dt.year
    tr = tr[~tr.nam.isin(HELD) & (tr.ngay >= "2013-01-01")].reset_index(drop=True)
    rows = []
    for _, x in tr.iterrows():
        t, j = pos[x.ngay], col[x.ma]
        for rule in "ABCDE":
            o = run_exit(t, j, rule)
            if o is None: continue
            rows.append(dict(ngay=x.ngay, ma=x.ma, nam=x.nam, rule=rule, **o))
    R = pd.DataFrame(rows); R.to_pickle("t1_rows.pkl"); tr.to_pickle("v5_trades.pkl")
    print("so lenh V5 (khong tinh nam khoa):", len(tr))
