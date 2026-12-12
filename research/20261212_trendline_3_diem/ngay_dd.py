exec(open("/home/claude/repo/research/20261211_RSI_BB_sau_mua/ema_cat.py").read().split("PA = [")[0])
from scipy import stats as st
b1 = pd.read_csv("out/lenh_ban1.csv", parse_dates=["ngay_mua", "ngay_ban"]); b2 = pd.read_csv("out/lenh_ban2.csv", parse_dates=["ngay_mua", "ngay_ban"])
def dd60(m, b):
    try: d = px(m)
    except Exception: return np.nan
    r = d.close.pct_change()*100; z = r[r.index < b].tail(60)
    return z.std() if len(z) >= 50 else np.nan
x = b1[(b1.ly_do == "thung duong ngay") & (b1.nam != 2021)].copy()
x["DD60"] = [dd60(m, b) for m, b in zip(x.ma, x.ngay_mua)]
m = x.merge(b2[["ma", "ngay_mua", "lai", "ngay_ban"]], on=["ma", "ngay_mua"], suffixes=("_b1", "_b2"))
print("lenh bi ban do thung duong ngay (bo 2021):", len(x), "| ghep duoc voi Ban 2:", len(m))
rows = []
for g, z in [("dao dong manh (DD60>=3)", m[m.DD60 >= 3.0]), ("con lai", m[m.DD60 < 3.0]), ("tat ca", m)]:
    o = dict(nhom=g, n=len(z), lai_TB_neu_giu=round(z.lai_b2.mean()*100, 2), lai_TB_ban_som=round(z.lai_b1.mean()*100, 2), t=round(st.ttest_1samp(z.lai_b1 - z.lai_b2, 0).statistic, 2))
    for k, mm in [("se_thua_lon", z.lai_b2 <= -.15), ("se_thua", (z.lai_b2 < 0) & (z.lai_b2 > -.15)), ("se_thang", (z.lai_b2 >= 0) & (z.lai_b2 < .30)), ("se_thang_lon", z.lai_b2 >= .30)]:
        zz = z[mm]; o[k] = f"{len(zz)}: {zz.lai_b2.mean()*100:+.1f} -> {zz.lai_b1.mean()*100:+.1f}" if len(zz) else "0"
    rows.append(o)
pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 40); D = pd.DataFrame(rows); print(D.to_string()); D.to_csv("out/thung_ngay_dao_dong.csv", index=False)
z = m[m.DD60 >= 3.0]; print("tong thay doi (cong % tung lenh) dao dong manh:", round((z.lai_b1 - z.lai_b2).sum()*100), "| con lai:", round((m[m.DD60 < 3].lai_b1 - m[m.DD60 < 3].lai_b2).sum()*100))
