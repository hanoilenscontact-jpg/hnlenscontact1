"""Nguon du lieu chung khoan Viet Nam tu file tren may (vn_local).

Gia: <VN_DATA>/stocks_long/<MA>.csv va <VN_DATA>/VNINDEX.csv (date,open,high,low,close,volume),
dung bo du lieu trong repo hnlenscontact1 cua anh.

Bao cao / tin tuc / BCTC: <VN_REPORTS>/<MA>/<YYYY-MM-DD>_<loai>_<ten>.md (hoac .txt)
  - YYYY-MM-DD = NGAY CONG BO (khong phai ngay ky ket thuc ky bao cao).
  - loai: bctc (bao cao tai chinh), tin (tin tuc), ptcb (bao cao phan tich CTCK), khac.
  - Thu muc chung cho vi mo / thi truong: <VN_REPORTS>/_THI_TRUONG/.
Moi ham chi tra tai lieu co ngay cong bo <= ngay phan tich -> khong nhin truoc tuong lai.
"""

from __future__ import annotations

import os
import re
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

from tradingagents.dataflows.errors import NoMarketDataError

VN_DATA = os.environ.get("VN_DATA", "/home/claude/repo/data")
VN_REPORTS = os.environ.get("VN_REPORTS", os.path.expanduser("~/vn_reports"))
MAX_CHARS_PER_DOC = int(os.environ.get("VN_MAX_CHARS_PER_DOC", "6000"))
_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})_([a-z]+)_?(.*)\.(md|txt)$", re.I)


def _sym(symbol: str) -> str:
    s = symbol.upper().strip()
    for suf in (".VN", ".HM", ".HN", ".VNM"):
        if s.endswith(suf):
            s = s[: -len(suf)]
    return s


def _load(symbol: str) -> pd.DataFrame:
    s = _sym(symbol)
    f = Path(VN_DATA) / ("VNINDEX.csv" if s in ("VNINDEX", "^VNINDEX", "VN-INDEX") else f"stocks_long/{s}.csv")
    if not f.exists():
        raise NoMarketDataError(f"Khong co du lieu gia cho {s} ({f})")
    d = pd.read_csv(f, parse_dates=["date"]).sort_values("date")
    d = d[(d["close"] > 0)].drop_duplicates("date", keep="last")
    return d.set_index("date")


def get_stock(symbol: str, start_date: str, end_date: str) -> str:
    d = _load(symbol).loc[start_date:end_date]
    if d.empty:
        raise NoMarketDataError(f"{_sym(symbol)}: khong co phien nao tu {start_date} den {end_date}")
    d = d.assign(value_ty_dong=(d["close"] * d["volume"] / 1e9).round(2))
    head = (f"# Gia ngay {_sym(symbol)} (san Viet Nam, don vi gia: dong; value_ty_dong = gia tri giao dich, ty dong)\n"
            f"# Tu {start_date} den {end_date}, {len(d)} phien. Bien do tran/san: HOSE 7%, HNX 10%, UPCoM 15%.\n")
    return head + d.reset_index().to_csv(index=False)


SUPPORTED = ["close_50_sma", "close_200_sma", "close_10_ema", "macd", "macds", "macdh",
             "rsi", "boll", "boll_ub", "boll_lb", "atr", "vwma", "mfi"]


def get_indicator(symbol: str, indicator: str, as_of_date: str, look_back_days: int) -> str:
    from stockstats import wrap
    if indicator not in SUPPORTED:
        raise ValueError(f"Chi bao {indicator} chua ho tro. Chon trong: {SUPPORTED}")
    d = _load(symbol).loc[:as_of_date]                       # chi du lieu den ngay phan tich
    if d.empty:
        raise NoMarketDataError(f"{_sym(symbol)}: khong co du lieu den {as_of_date}")
    st = wrap(d.reset_index()[["date", "open", "high", "low", "close", "volume"]].copy())
    ser = st[indicator]
    ser.index = pd.DatetimeIndex(d.index)
    start = pd.Timestamp(as_of_date) - timedelta(days=look_back_days)
    ser = ser.loc[start:as_of_date]
    lines = "\n".join(f"{k.date()}: {v:.4f}" for k, v in ser.items())
    return f"## {indicator} cua {_sym(symbol)} tu {start.date()} den {as_of_date}:\n\n{lines}\n"


def _docs(folder: Path, as_of: str, kinds: set[str] | None, since: str | None = None, limit: int = 10) -> list[tuple]:
    if not folder.exists():
        return []
    out = []
    for f in folder.iterdir():
        m = _NAME.match(f.name)
        if not m:
            continue
        day, kind = m.group(1), m.group(2).lower()
        if day > as_of or (since and day < since) or (kinds and kind not in kinds):
            continue
        out.append((day, kind, f))
    out.sort(reverse=True)
    return out[:limit]


def _fmt(docs: list[tuple], title: str) -> str:
    if not docs:
        raise NoMarketDataError(f"Khong co tai lieu: {title}")
    parts = [f"# {title} ({len(docs)} tai lieu, moi nhat truoc; ngay = ngay cong bo)"]
    for day, kind, f in docs:
        txt = f.read_text(encoding="utf-8", errors="ignore")
        if len(txt) > MAX_CHARS_PER_DOC:
            txt = txt[:MAX_CHARS_PER_DOC] + "\n...[cat bot]"
        parts.append(f"\n## [{day}] ({kind}) {f.name}\n{txt}")
    return "\n".join(parts)


def get_fundamentals(ticker: str, as_of_date: str | None = None) -> str:
    as_of = as_of_date or datetime.now().strftime("%Y-%m-%d")
    s = _sym(ticker)
    return _fmt(_docs(Path(VN_REPORTS) / s, as_of, {"bctc", "ptcb"}, limit=4),
                f"Bao cao tai chinh va phan tich cua {s} cong bo den {as_of}")


def _statement(ticker: str, freq: str = "quarterly", as_of_date: str | None = None) -> str:
    as_of = as_of_date or datetime.now().strftime("%Y-%m-%d")
    s = _sym(ticker)
    return _fmt(_docs(Path(VN_REPORTS) / s, as_of, {"bctc"}, limit=2), f"BCTC {s} cong bo den {as_of}")


get_balance_sheet = get_cashflow = get_income_statement = _statement


def get_news(ticker: str, start_date: str, end_date: str) -> str:
    s = _sym(ticker)
    return _fmt(_docs(Path(VN_REPORTS) / s, end_date, {"tin", "ptcb", "khac"}, since=start_date, limit=15),
                f"Tin tuc {s} tu {start_date} den {end_date}")


def get_global_news(as_of_date: str, look_back_days: int | None = None, limit: int | None = None) -> str:
    since = (pd.Timestamp(as_of_date) - timedelta(days=look_back_days or 14)).strftime("%Y-%m-%d")
    return _fmt(_docs(Path(VN_REPORTS) / "_THI_TRUONG", as_of_date, None, since=since, limit=limit or 10),
                f"Tin vi mo / thi truong Viet Nam tu {since} den {as_of_date}")


def get_closes(symbol: str, start_date: str, end_date: str) -> pd.Series:
    return _load(symbol).loc[start_date:end_date, "close"]
