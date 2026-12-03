#!/usr/bin/env python3
"""Paper trade "Ban 4" — 2 tai khoan giay tach biet: B4_ATO (mua ATO sang hom sau) va B4_ATC (mua ATC cung ngay).

Chay sau khi da co gia cuoi ngay trong data/VNINDEX.csv va data/stocks_long/:
  --job 0600 --date YYYY-MM-DD   : chot so phien truoc (D-1), chay tin hieu eod cua D-1 cho ATO hom nay,
                                    ghi equity, so khop 14:20, tao tin nhan.
  --job 1420 --date YYYY-MM-DD   : chup bang gia luc chay (VCI price_board), chay tin hieu 1420 cho ATC hom nay,
                                    tao tin nhan. (Chay trong phien: date = hom nay)
Quy tac (khong tu sua):
  - Von 1 ty/tai khoan; moi lenh 10% gia tri tai khoan luc mua, lot 100 cp; toi da 10 lenh cung luc.
  - Phi 0,15% moi chieu. Khong cat lo.
  - Mua: gia khop >= dong cua phien tin hieu truoc x 1,068 -> bo_qua_tran (khong mua).
  - Ban: ATC dung 15 phien sau phien mua; neu phien do dong cua o gia san -> thu lai ATC phien sau.
Dung: --repo /tmp/ghexport/repo (mac dinh), ghi vao <repo>/paper_ban4/.
"""
import argparse, os, json, time
from pathlib import Path
import numpy as np
import pandas as pd

CAP = 1_000_000_000
ALLOC = 0.10
FEE = 0.0015
MAXPOS = 10
HOLD = 15
CEIL_EPS = 1.068
BAND = 0.07

F_ORD = ["ngay_tin_hieu", "ma", "diem", "rsi", "vr", "pct_dinh52", "gtgd20_ty", "gia_dong_cua",
         "trang_thai", "ngay_khop", "gia_khop", "so_cp", "phi_mua", "han_ban", "ngay_ban", "gia_ban",
         "phi_ban", "lai_lo_rong"]


def rd(p, cols=F_ORD):
    p = Path(p)
    if p.exists() and p.stat().st_size > 0:
        return pd.read_csv(p, dtype={"ma": str})
    return pd.DataFrame(columns=cols)


def wr(df, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(p, index=False)


def bars(repo, ma):
    f = Path(repo) / "data" / "stocks_long" / f"{ma}.csv"
    if not f.exists():
        return None
    d = pd.read_csv(f, parse_dates=["date"]).sort_values("date").drop_duplicates("date").set_index("date")
    return d[(d[["open", "high", "low", "close"]] > 0).all(axis=1)]


def sessions(repo):
    v = pd.read_csv(Path(repo) / "data" / "VNINDEX.csv", parse_dates=["date"]).sort_values("date")
    return list(v.date)


def px(ma, day, repo, col="close"):
    d = bars(repo, ma)
    if d is None or day not in d.index:
        return np.nan
    return float(d.at[day, col])


def account_state(ordf, day, repo):
    """cash + gia tri vi the tai dong cua `day` (chi tinh lenh da khop va chua ban)."""
    cash = CAP
    pos_val = 0.0
    for _, r in ordf.iterrows():
        if r.trang_thai in ("khop", "da_ban") and pd.notna(r.gia_khop):
            cash -= float(r.gia_khop) * float(r.so_cp) + float(r.phi_mua or 0)
        if r.trang_thai == "da_ban" and pd.notna(r.gia_ban):
            cash += float(r.gia_ban) * float(r.so_cp) - float(r.phi_ban or 0)
        if r.trang_thai == "khop":
            c = px(r.ma, day, repo)
            if not np.isnan(c):
                pos_val += c * float(r.so_cp)
    return cash, pos_val


def settle(acct, mode, prev, repo, msg):
    """Chot so buys/sells da den han (fill day <= prev) cho 1 tai khoan."""
    p = Path(repo) / "paper_ban4" / f"orders_{acct}.csv"
    o = rd(p)
    if len(o) == 0:
        return o
    sess = sessions(repo)
    # --- mua ---
    for i, r in o.iterrows():
        if r.trang_thai != "cho_khop":
            continue
        sig_day = pd.Timestamp(r.ngay_tin_hieu)
        if sig_day not in sess:
            continue
        j = sess.index(sig_day)
        fill_day = sig_day if mode == "ATC" else (sess[j + 1] if j + 1 < len(sess) else pd.NaT)
        if pd.isna(fill_day) or fill_day > prev:
            continue
        fill = px(r.ma, fill_day, repo, "close" if mode == "ATC" else "open")
        if np.isnan(fill):
            msg.append(f"⚠️ {acct} {r.ma}: khong co gia {fill_day.date()} de khop - giu cho_khop")
            continue
        if fill >= float(r.gia_dong_cua) * CEIL_EPS:
            o.at[i, "trang_thai"] = "bo_qua_tran"
            msg.append(f"➖ {acct} {r.ma}: bo qua (gia {fill:,.0f} ngay {fill_day.date()} sat tran)")
            continue
        cash, pos_val = account_state(o, fill_day, repo)
        nav = cash + pos_val
        so_cp = int((nav * ALLOC) // (fill * 100)) * 100
        if so_cp <= 0:
            o.at[i, "trang_thai"] = "bo_qua_tien"
            continue
        o.at[i, "trang_thai"] = "khop"
        o.at[i, "ngay_khop"] = fill_day.strftime("%Y-%m-%d")
        o.at[i, "gia_khop"] = fill
        o.at[i, "so_cp"] = so_cp
        o.at[i, "phi_mua"] = round(fill * so_cp * FEE, 0)
        jj = sess.index(fill_day)
        o.at[i, "han_ban"] = sess[min(jj + HOLD, len(sess) - 1)].strftime("%Y-%m-%d")
        msg.append(f"✅ {acct} MUA {r.ma}: {so_cp:,} cp @ {fill:,.0f} (phien {fill_day.date()}) | bán hạn {o.at[i,'han_ban']}")
    # --- ban ---
    for i, r in o.iterrows():
        if r.trang_thai != "khop" or pd.isna(r.han_ban):
            continue
        j = sess.index(pd.Timestamp(r.han_ban))
        sell_day, c = None, np.nan
        while j < len(sess) and sess[j] <= prev:
            d = sess[j]
            cc = px(r.ma, d, repo)
            pc = px(r.ma, sess[j - 1], repo) if j > 0 else np.nan
            if np.isnan(cc):
                j += 1
                continue
            if not np.isnan(pc) and cc <= pc * (1 - BAND) * 1.005:
                j += 1
                continue
            sell_day, c = d, cc
            break
        if sell_day is None:
            if j < len(sess):
                o.at[i, "han_ban"] = sess[j].strftime("%Y-%m-%d")
            msg.append(f"⚠️ {acct} {r.ma}: chua ban duoc (khong co gia / dong cua gia san den {prev.date()}) - thu lai {o.at[i,'han_ban']}")
            continue
        gv = float(r.gia_khop) * float(r.so_cp) + float(r.phi_mua or 0)
        bv = c * float(r.so_cp)
        fee = bv * FEE
        pnl = bv - fee - gv
        o.at[i, "trang_thai"] = "da_ban"
        o.at[i, "ngay_ban"] = sell_day.strftime("%Y-%m-%d")
        o.at[i, "gia_ban"] = c
        o.at[i, "phi_ban"] = round(fee, 0)
        o.at[i, "lai_lo_rong"] = round(pnl, 0)
        msg.append(f"🔴 {acct} BAN {r.ma}: {int(r.so_cp):,} cp @ {c:,.0f} ngày {sell_day.date()} | lãi/lỗ ròng {pnl:+,.0f}")
    wr(o, p)
    # trades
    tp = Path(repo) / "paper_ban4" / f"trades_{acct}.csv"
    closed = o[o.trang_thai == "da_ban"][["ma", "ngay_khop", "gia_khop", "so_cp", "ngay_ban", "gia_ban", "phi_mua", "phi_ban", "lai_lo_rong"]]
    wr(closed, tp)
    return o


def run_signal(repo, day, mode, acct, logp, outp, snap=None):
    import subprocess
    cmd = ["/data/trading-venv/bin/python", str(Path(repo) / "research" / "lib" / "ban4.py"),
           "--data", str(Path(repo) / "data"), "--date", day.strftime("%Y-%m-%d"), "--mode", mode,
           "--log", str(logp), "--out", str(outp)]
    if snap:
        cmd += ["--snapshot", str(snap)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        raise SystemExit(f"LOI ban4.py {mode} {day.date()}: {(r.stderr or r.stdout).strip()[-400:]}")
    return rd(outp, cols=["ma", "diem", "rsi", "vr", "pct_dinh52", "gtgd20_ty", "gia_dong_cua"])


def open_positions(o):
    return int((o.trang_thai == "khop").sum()) if len(o) else 0


def add_orders(acct, sig, repo, day, mode, msg):
    p = Path(repo) / "paper_ban4" / f"orders_{acct}.csv"
    o = rd(p)
    if len(sig) == 0:
        msg.append(f"ℹ️ {acct}: hom nay khong co tin hieu.")
        return o
    for _, s in sig.iterrows():
        if open_positions(o) >= MAXPOS:
            o = pd.concat([o, pd.DataFrame([{**s.to_dict(), "ngay_tin_hieu": day.strftime("%Y-%m-%d"), "trang_thai": "bo_qua_du10"}])], ignore_index=True)
            continue
        o = pd.concat([o, pd.DataFrame([{**s.to_dict(), "ngay_tin_hieu": day.strftime("%Y-%m-%d"), "trang_thai": "cho_khop"}])], ignore_index=True)
    wr(o.reindex(columns=F_ORD), p)
    return o


def equity_row(repo, day):
    row = {"date": day.strftime("%Y-%m-%d")}
    for acct, tag in (("B4_ATO", "ATO"), ("B4_ATC", "ATC")):
        o = rd(Path(repo) / "paper_ban4" / f"orders_{tag}.csv")
        cash, pos_val = account_state(o, day, repo) if len(o) else (CAP, 0.0)
        row[acct] = round(cash + pos_val, 0)
    v = pd.read_csv(Path(repo) / "data" / "VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"]
    row["VNINDEX"] = float(v.asof(day)) if len(v) else np.nan
    p = Path(repo) / "paper_ban4" / "equity.csv"
    e = rd(p, cols=["date", "B4_ATO", "B4_ATC", "VNINDEX"])
    e = e[e.date != row["date"]]
    wr(pd.concat([e, pd.DataFrame([row])], ignore_index=True).sort_values("date"), p)


def job0600(repo, day):
    repo = Path(repo)
    sess = sessions(repo)
    prev = max([s for s in sess if s < day])
    o_ato = rd(repo / "paper_ban4" / "orders_ATO.csv")
    o_atc = rd(repo / "paper_ban4" / "orders_ATC.csv")
    msg = [f"📋 BẢN 4 — chốt sổ phiên {prev.date()}, lệnh cho hôm nay {day.date()}"]
    settle("ATO", "ATO", prev, repo, msg)
    settle("ATC", "ATC", prev, repo, msg)
    # tin hieu eod cua phien truoc -> lenh ATO hom nay (bo qua neu da tinh - idempotent)
    sig_f = repo / "paper_ban4" / f"tin_hieu_ATO_{prev.date()}.csv"
    if sig_f.exists():
        sig = rd(sig_f, ["ma"])
        msg.append(f"\nℹ️ Tín hiệu ATO phiên {prev.date()} đã tính trước đó — không tạo lại.")
    else:
        sig = run_signal(repo, prev, "eod", "ATO", repo / "paper_ban4" / "log_ATO.csv", sig_f)
        if len(sig):
            msg.append("\n🎯 TÍN HIỆU MUA ATO hôm nay (khớp ở mở cửa):")
            for _, s in sig.iterrows():
                msg.append(f"   {s.ma}: điểm {s.diem}, RSI {s.rsi}, VR {s.vr}, %đỉnh52 {s.pct_dinh52}, "
                           f"GTGD20 {s.gtgd20_ty} tỷ, đóng cửa {float(s.gia_dong_cua):,.0f}")
        else:
            msg.append("\n🎯 TÍN HIỆU MUA ATO hôm nay: không có mã nào.")
        add_orders("ATO", sig, repo, prev, "eod", msg)
    # lenh ban den han hom nay
    for acct, o in (("B4_ATO", rd(repo / "paper_ban4" / "orders_ATO.csv")), ("B4_ATC", rd(repo / "paper_ban4" / "orders_ATC.csv"))):
        if len(o):
            due = o[(o.trang_thai == "khop") & (o.han_ban == day.strftime("%Y-%m-%d"))]
            if len(due):
                msg.append(f"\n🔔 {acct} bán ATC hôm nay (đủ 15 phiên): " + ", ".join(due.ma))
    equity_row(repo, prev)
    # so khop 14:20 vs cuoi ngay cua phien truoc
    f14 = repo / "paper_ban4" / f"tin_hieu_ATC_{prev.date()}.csv"
    fend = repo / "paper_ban4" / f"tin_hieu_ATO_{prev.date()}.csv"
    if f14.exists() and fend.exists():
        a, b = rd(f14, ["ma"]), rd(fend, ["ma"])
        ma14, maend = list(a.ma) if len(a) else [], list(b.ma) if len(b) else []
        p = repo / "paper_ban4" / "so_khop_1420.csv"
        s = rd(p, ["ngay", "ma_1420", "ma_cuoi_ngay", "so_ma_trung"])
        s = s[s.ngay != prev.strftime("%Y-%m-%d")]
        s = pd.concat([s, pd.DataFrame([{"ngay": prev.strftime("%Y-%m-%d"), "ma_1420": ",".join(ma14),
                                         "ma_cuoi_ngay": ",".join(maend),
                                         "so_ma_trung": len(set(ma14) & set(maend))}])], ignore_index=True)
        wr(s, p)
    # bao cao tuan vao thu 6 (hoac phien cuoi tuan)
    nxt = [s for s in sess if s <= day]
    if prev.weekday() == 4 or (len(nxt) and nxt[-1].weekday() >= 4 and prev == nxt[-1]):
        e = rd(repo / "paper_ban4" / "equity.csv", ["date", "B4_ATO", "B4_ATC", "VNINDEX"])
        if len(e):
            r = e.iloc[-1]
            body = [f"📊 BÁO CÁO TUẦN — phiên {prev.date()}",
                    f"B4_ATO: {float(r.B4_ATO):,.0f} đ ({(float(r.B4_ATO)/CAP-1)*100:+.2f}%)",
                    f"B4_ATC: {float(r.B4_ATC):,.0f} đ ({(float(r.B4_ATC)/CAP-1)*100:+.2f}%)",
                    f"VN-Index: {float(r.VNINDEX):,.2f}",
                    "Đang giữ: " + f"ATO {open_positions(rd(repo/'paper_ban4'/'orders_ATO.csv'))} lệnh, "
                    + f"ATC {open_positions(rd(repo/'paper_ban4'/'orders_ATC.csv'))} lệnh"]
            s = rd(repo / "paper_ban4" / "so_khop_1420.csv", ["ngay", "ma_1420", "ma_cuoi_ngay", "so_ma_trung"])
            if len(s):
                body.append(f"Khớp 14:20 tích lũy: {int((s.so_ma_trung>0).sum())}/{len(s)} ngày có tín hiệu trùng")
            txt = "\n".join(body)
            (repo / "paper_ban4" / "messages").mkdir(parents=True, exist_ok=True)
            (repo / "paper_ban4" / "messages" / f"bao_cao_ngay_{prev.date()}.txt").write_text(txt + "\n")
            msg.append("\n" + txt)
    return "\n".join(msg)


def job1420(repo, day):
    import requests, time as _t
    repo = Path(repo)
    uh = pd.read_csv(repo / "data" / "universe_history.csv").drop_duplicates("symbol", keep="last").set_index("symbol")
    syms = [s for s in uh.index[uh.exchange == "HOSE"] if (repo / "data" / "stocks_long" / f"{s}.csv").exists()]
    H = {"User-Agent": "Mozilla/5.0", "Referer": "https://trading.vietcap.com.vn/"}
    U = "https://trading.vietcap.com.vn/api/price/symbols/getList"
    rows = []
    for i in range(0, len(syms), 100):
        part = syms[i:i + 100]
        try:
            r = requests.post(U, headers=H, json={"symbols": part}, timeout=25)
            for it in r.json():
                mp = it.get("matchPrice") or {}
                ma = (it.get("listingInfo") or {}).get("symbol")
                p = float(mp.get("matchPrice") or 0) or float(mp.get("avgMatchPrice") or 0)
                v = float(mp.get("accumulatedVolume") or 0)
                o = float(mp.get("openPrice") or 0)
                h = float(mp.get("highest") or 0)
                l = float(mp.get("lowest") or 0)
                if ma and p > 0 and v > 0 and o > 0:
                    rows.append({"ma": ma, "open": o, "high": h, "low": l, "price": p, "volume": v})
        except Exception as e:
            print("chunk fail", i, str(e)[:80])
        _t.sleep(0.5)
    # VNINDEX: nen 1 phut moi nhat (don vi diem chi so, KHONG nhan 1000)
    try:
        rr = requests.post("https://trading.vietcap.com.vn/api/chart/OHLCChart/gap-chart", headers=H,
                           json={"timeFrame": "ONE_MINUTE", "symbols": ["VNINDEX"],
                                 "to": int(_t.time()) + 86400, "countBack": 1}, timeout=25)
        d = rr.json()[0]
        vni = float(d["c"][-1])
        bar_day = pd.Timestamp(int(d["t"][-1]), unit="s").date()
        if bar_day != day.date():
            raise SystemExit(f"BO_QUA: hom nay khong phai phien giao dich (nen VNINDEX moi nhat la {bar_day})")
        rows.append({"ma": "VNINDEX", "open": np.nan, "high": np.nan, "low": np.nan, "price": vni, "volume": np.nan})
    except SystemExit:
        raise
    except Exception as e:
        raise SystemExit(f"LOI: khong lay duoc VNINDEX intraday: {str(e)[:120]}")
    if len(rows) < 100:
        raise SystemExit(f"LOI: chi {len(rows)} ma co gia luc chay -> bang gia loi, khong chay")
    snap = repo / "paper_ban4" / "snapshot_1420.csv"
    pd.DataFrame(rows).to_csv(snap, index=False)
    msg = [f"📋 BẢN 4 — tín hiệu ATC {day.date()} (giá 14:20)"]
    sig = run_signal(repo, day, "1420", "ATC", repo / "paper_ban4" / "log_ATC.csv",
                     repo / "paper_ban4" / f"tin_hieu_ATC_{day.date()}.csv", snap=snap)
    if len(sig):
        msg.append("🎯 TÍN HIỆU MUA ATC hôm nay (khớp ATC):")
        for _, s in sig.iterrows():
            msg.append(f"   {s.ma}: điểm {s.diem}, RSI {s.rsi}, VR {s.vr}, %đỉnh52 {s.pct_dinh52}, "
                       f"GTGD20 {s.gtgd20_ty} tỷ, giá 14:20 {float(s.gia_dong_cua):,.0f}")
    else:
        msg.append("🎯 TÍN HIỆU MUA ATC hôm nay: không có mã nào.")
    add_orders("ATC", sig, repo, day, "1420", msg)
    return "\n".join(msg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", choices=["0600", "1420"], required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--repo", default="/tmp/ghexport/repo")
    a = ap.parse_args()
    day = pd.Timestamp(a.date)
    (Path(a.repo) / "paper_ban4" / "messages").mkdir(parents=True, exist_ok=True)
    out = job0600(a.repo, day) if a.job == "0600" else job1420(a.repo, day)
    mp = Path(a.repo) / "paper_ban4" / "messages"
    mp.mkdir(parents=True, exist_ok=True)
    f = mp / f"{day.date()}_tin_nhan_{a.job}.txt"
    f.write_text(out + "\n")
    print(out)


if __name__ == "__main__":
    main()
