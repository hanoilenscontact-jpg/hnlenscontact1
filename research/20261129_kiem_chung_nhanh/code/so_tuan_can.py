"""B: can bao nhieu tuan du lieu song de ket luan (LUAT muc B). IC tuan 2019-2026, SPRT mo phong."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ["20261128_ssrn", "20261129_ssrn_dot2"]: sys.path.insert(0, os.path.join(HERE, "..", "..", p, "code"))
import numpy as np, pandas as pd
import common2 as C, signals2 as G2, engine as E

M, c = C.market()
hi = pd.DataFrame(M.C).rolling(250, min_periods=200).max().values
sc = M.C / hi                                     # gan dinh 52 tuan, moi ngay
fwd5 = pd.DataFrame(M.Cf).shift(-5).values / M.Cf - 1
ics, dts = [], []
for t in sorted(M.week_end):
    if M.days[t].year < 2019 or t + 5 >= len(M.days): continue
    e = M.elig[t] & np.isfinite(sc[t]) & np.isfinite(fwd5[t])
    if e.sum() < 60: continue
    ics.append(pd.Series(sc[t, e]).rank().corr(pd.Series(fwd5[t, e]).rank())); dts.append(M.days[t])
x = pd.Series(ics, index=dts)
mu, sd = x.mean(), x.std(); ac = x.autocorr(1)
print(f"IC tuan 2019–2026 (lai 5 phien toi): TB {mu:+.4f} | do lech chuan {sd:.4f} | tu tuong quan bac 1 {ac:+.2f} | so tuan {len(x)} | tuan IC>0: {(x>0).mean()*100:.0f}%")
neff = lambda n: n * (1 - ac) / (1 + ac) if ac > 0 else n
n_t2 = (2 * sd / mu) ** 2
print(f"So tuan can de IC TB co t >= 2 (neu IC that = {mu:.3f}): ~{n_t2:.0f} tuan (~{n_t2/52:.1f} nam); co tinh tu tuong quan: ~{n_t2*(1+max(ac,0))/(1-max(ac,0)):.0f} tuan")

# SPRT: H1 IC = mu, H0 IC = 0; sai lam 10%/10%
A, B = np.log(0.9 / 0.1), np.log(0.1 / 0.9)
def sprt(true_mu, rng, cap=520):
    s = 0.0
    for n in range(1, cap + 1):
        xi = rng.normal(true_mu, sd)
        s += (xi * mu - mu * mu / 2) / sd ** 2
        if s >= A: return n, "con song"
        if s <= B: return n, "da chet"
    return cap, "chua ro"
rng = np.random.default_rng(1)
for label, tm in [("IC that = TB 2019–2026", mu), ("IC that = 0 (da chet)", 0.0), ("IC that = mot nua", mu / 2), ("IC that am (= -TB)", -mu)]:
    out = [sprt(tm, rng) for _ in range(5000)]
    n = np.array([o[0] for o in out]); d = pd.Series([o[1] for o in out]).value_counts(normalize=True)
    print(f"  {label:24s}: trung vi {np.median(n):4.0f} tuan, 80% ket thuc trong {np.quantile(n,.8):4.0f} tuan | ket luan: {', '.join(f'{k} {v*100:.0f}%' for k,v in d.items())}")
# do tuong tu nhung dung lai 20 phien (thang) de so sanh
ME = sorted(M.month_end); fwd20 = pd.DataFrame(M.Cf).shift(-20).values / M.Cf - 1
icm = []
for t in ME:
    if M.days[t].year < 2019 or t + 20 >= len(M.days): continue
    e = M.elig[t] & np.isfinite(sc[t]) & np.isfinite(fwd20[t])
    if e.sum() >= 60: icm.append(pd.Series(sc[t, e]).rank().corr(pd.Series(fwd20[t, e]).rank()))
icm = np.array(icm)
print(f"So sanh: IC thang 2019–2026 TB {icm.mean():+.3f}, do lech chuan {icm.std():.3f} -> can ~{(2*icm.std()/icm.mean())**2:.0f} thang de t >= 2")
# lai lo danh muc: can bao lau de phan biet voi VN-Index
x.to_csv(os.path.join(HERE, "..", "out", "ic_tuan_2019_2026.csv"))
