"""
Ban 4 = V5 + gia >= 88% dinh 52 tuan + VR >= 1,0  (chot 03/12/2026, backtest 2013-2026: BAO_CAO_V5_ket_hop_52tuan.md)

Dieu kien mot ma la ung vien tai phien t (moi so lieu tinh den het phien t):
  1. San HOSE (theo data/universe_history.csv), co it nhat 200 phien du lieu.
  2. Gia tri giao dich TB 20 phien >= 3 ty dong.
  3. VN-Index dong cua > MA50 cua VN-Index.
  4. Dong cua nam trong 65%-85% bien do nen: (C-L)/(H-L) trong [0,65; 0,85].
  5. C > C hom truoc.
  6. MA5 > MA20 (gia dong cua).
  7. Diem >= 2. Diem = diem tang 60 phien + diem RSI:
       tang 60 phien (C/C[60 phien truoc]-1): 15%..40% -> +2; 10%..<15% -> +1; >40% -> -2; < -20% -> +1; con lai 0
       RSI Wilder 14: >80 -> +2; >75 -> +1; con lai 0
  8. VR = khoi luong phien t / TB khoi luong 20 phien (tinh ca phien t) >= 1,0.
  9. Gia dong cua / gia cao nhat 250 phien (tinh ca phien t) >= 0,88.
Chon ma: xep theo Diem giam dan, roi RSI giam dan, roi VR giam dan. Lay toi da 3 ma/ngay.
Bo ma da duoc chon trong 15 ngay LICH truoc do (cooldown), dua tren file log tin hieu cua chinh che do do.

Che do:
  --mode eod   : dung du lieu ngay (sau khi da cap nhat gia cuoi ngay). Danh sach dung cho lenh ATO sang hom sau.
                 Khi dat lenh ATO: neu gia mo cua >= dong cua phien t x 1,068 (sat tran) -> KHONG mua (ghi "bo_qua_tran").
  --mode 1420  : ghep them 1 dong "hom nay" tu file snapshot luc 14:20 (cot ma,open,high,low,price,volume; them dong
                 ma=VNINDEX de tinh dieu kien 3). Danh sach dung cho lenh ATC cung ngay. Bo ma co price >= dong cua hom
                 qua x 1,068 (sat tran, ATC kho khop).
Tham so: --data DATA_DIR --date YYYY-MM-DD --log FILE_LOG [--snapshot FILE] --out FILE_KET_QUA
File log: CSV cot date,ma (script tu them dong khi chay). Moi che do dung MOT file log rieng.
"""
import argparse, glob, os
import numpy as np, pandas as pd

def load(path):
    d = pd.read_csv(path, parse_dates=["date"]).sort_values("date").drop_duplicates("date").set_index("date")
    d = d[(d[["open", "high", "low", "close"]] > 0).all(axis=1)]
    r = d["close"].pct_change(); rn = r.shift(-1)
    d = d[~((r.abs() > 0.4) & (rn*r < 0) & (rn.abs() > 0.28))]
    return d

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True); ap.add_argument("--date", required=True)
    ap.add_argument("--mode", choices=["eod", "1420"], required=True)
    ap.add_argument("--log", required=True); ap.add_argument("--snapshot"); ap.add_argument("--out", required=True)
    a = ap.parse_args(); day = pd.Timestamp(a.date)
    uh = pd.read_csv(os.path.join(a.data, "universe_history.csv")).drop_duplicates("symbol", keep="last").set_index("symbol")
    hose = set(uh.index[uh.exchange == "HOSE"])
    vni = pd.read_csv(os.path.join(a.data, "VNINDEX.csv"), parse_dates=["date"]).set_index("date").sort_index()["close"]
    snap = None
    if a.mode == "1420":
        snap = pd.read_csv(a.snapshot).set_index("ma")
        if "VNINDEX" in snap.index: vni = pd.concat([vni[vni.index < day], pd.Series({day: snap.at["VNINDEX", "price"]})])
        else: raise SystemExit("snapshot thieu dong VNINDEX")
    vni = vni[vni.index <= day]
    if vni.index[-1] != day: raise SystemExit(f"VNINDEX chua co du lieu ngay {a.date}")
    vni_ok = vni.iloc[-1] > vni.iloc[-50:].mean()
    rows = []; co_du_lieu = 0
    for f in glob.glob(os.path.join(a.data, "stocks_long", "*.csv")):
        ma = os.path.basename(f)[:-4]
        if ma not in hose: continue
        d = load(f); d = d[d.index < day] if snap is not None else d[d.index <= day]
        if snap is not None:
            if ma not in snap.index: continue
            s = snap.loc[ma]
            d = pd.concat([d, pd.DataFrame({"open": [s.open], "high": [s.high], "low": [s.low], "close": [s.price], "volume": [s.volume]}, index=[day])])
        if len(d) and d.index[-1] == day: co_du_lieu += 1
        if len(d) < 200 or d.index[-1] != day: continue
        unit = 1000 if d["close"].max() < 1000 else 1
        C, H, L, V = d.close, d.high, d.low, d.volume.astype(float)
        val20 = (C*unit*V).iloc[-20:].mean()
        dlt = C.diff(); g = dlt.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); l = (-dlt.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
        rsi = (100-100/(1+g/l)).iloc[-1]
        td = (C.iloc[-1]/C.iloc[-61]-1)*100
        sc = (2 if 15 <= td <= 40 else 1 if 10 <= td < 15 else -2 if td > 40 else 1 if td < -20 else 0) + (2 if rsi > 80 else 1 if rsi > 75 else 0)
        rg = H.iloc[-1]-L.iloc[-1]; clv = (C.iloc[-1]-L.iloc[-1])/rg if rg > 0 else np.nan
        vr = V.iloc[-1]/V.iloc[-20:].mean()
        pct = C.iloc[-1]/H.iloc[-250:].max()
        ok = (val20 >= 3e9 and vni_ok and 0.65 <= clv <= 0.85 and C.iloc[-1] > C.iloc[-2]
              and C.iloc[-5:].mean() > C.iloc[-20:].mean() and sc >= 2 and vr >= 1.0 and pct >= 0.88)
        if snap is not None and C.iloc[-1] >= C.iloc[-2]*1.068: ok = False
        if ok: rows.append(dict(ma=ma, diem=sc, rsi=round(rsi, 2), vr=round(vr, 3), pct_dinh52=round(pct, 4),
                                gtgd20_ty=round(val20/1e9, 1), gia_dong_cua=C.iloc[-1]))
    if co_du_lieu < 100: raise SystemExit(f"LOI: chi {co_du_lieu} ma HOSE co du lieu ngay {a.date} -> chua cap nhat gia, khong chay")
    log = pd.read_csv(a.log, parse_dates=["date"]) if os.path.exists(a.log) else pd.DataFrame(columns=["date", "ma"])
    log = log[log.date < day]
    recent = set(log[log.date > day-pd.Timedelta(days=15)].ma)
    cand = pd.DataFrame(rows)
    pick = pd.DataFrame(columns=["ma"])
    if len(cand):
        cand = cand.sort_values(["diem", "rsi", "vr"], ascending=False)
        cand["bi_cooldown"] = cand.ma.isin(recent)
        pick = cand[~cand.bi_cooldown].head(3)
    pd.concat([log, pd.DataFrame({"date": day, "ma": list(pick.ma)})]).to_csv(a.log, index=False, date_format="%Y-%m-%d")
    out = pick.assign(ngay_tin_hieu=a.date, che_do=a.mode)
    out.to_csv(a.out, index=False)
    print(f"{a.date} {a.mode}: VNI>MA50={vni_ok}, ung vien={len(cand)}, chon={list(pick.ma)}")

if __name__ == "__main__":
    main()
