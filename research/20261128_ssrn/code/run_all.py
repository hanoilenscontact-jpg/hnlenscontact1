"""Chay toan bo 22 bien the + doi chung theo LUAT_CHOT_TRUOC.md. Ket qua -> ../out/"""
import sys, os, pickle, time
sys.path.insert(0, "../../lib")
import numpy as np, pandas as pd
import panel, engine as E, signals as G

OUT = "../out"; os.makedirs(OUT, exist_ok=True)
P = panel.get(); M = E.Mkt(P)
ME, WE = sorted(M.month_end), sorted(M.week_end)
FREQ = {5: WE, 20: ME}
COSTS = [0.0, 0.0015, 0.0025]   # moi chieu; 0,0015 = 0,3% ca vong mua+ban (anh chot 29/11), 0,0025 = 0,5% ca vong
NRAND = 100

V = {}   # ten -> (ho, kieu, tham so)
def add(fam, name, kind, **kw): V[name] = dict(fam=fam, kind=kind, **kw)
for L in (5, 20):
    for H in (5, 20):
        add("A_dao_chieu", f"REV_L{L}_H{H}", "rank", sc=lambda M, L=L: -G.ret_L(M, L), H=H)
add("B_rui_ro_thap", "LV60", "rank", sc=lambda M: G.lowvol(M, 60), H=20)
add("B_rui_ro_thap", "LV250", "rank", sc=lambda M: G.lowvol(M, 250), H=20)
add("B_rui_ro_thap", "MAX20", "rank", sc=lambda M: G.lowmax(M, 20), H=20)
add("C_da_tang", "MOM12_1", "rank", sc=lambda M: G.mom(M, 250), H=20)
add("C_da_tang", "MOM6_1", "rank", sc=lambda M: G.mom(M, 120), H=20)
add("D_da_tang_rieng", "RESMOM12", "rank", sc=lambda M: G.resmom(M, 250), H=20)
add("D_da_tang_rieng", "RESMOM6", "rank", sc=lambda M: G.resmom(M, 120), H=20)
for ev in ("tran", "san"):
    for H in (1, 5):
        add("E_tran_san", f"{ev.upper()}_H{H}", "event", ev=ev, H=H)
add("F_KL_bat_thuong", "ABVOL", "rank", sc=lambda M: G.abvol(M), H=20)
add("F_KL_bat_thuong", "ABVOL_POS", "rank", sc=lambda M: G.abvol(M, True), H=20)
add("G_qua_dem", "ON_H5", "rank", sc=lambda M: G.overnight(M), H=5)
add("G_qua_dem", "ON_H20", "rank", sc=lambda M: G.overnight(M), H=20)
add("H_mua_vu", "SEASON", "rank", sc=lambda M: G.season(M), H=20)
assert len(V) == 20  # + 2 bien the lich (ho I) o calendar.py = 22

res = {}   # (name, cost) -> daily returns
info = {}
t0 = time.time()
for name, v in V.items():
    if v["kind"] == "rank":
        plan = E.plan_rank(M, v["sc"](M), FREQ[v["H"]])
    else:
        evm = M.ceil_hit if v["ev"] == "tran" else M.floor_hit
        plan = E.plan_event(M, evm, v["H"])
    for c in COSTS:
        r, ex, ntr, us = E.simulate(M, plan, cost=c, full=True)
        res[(name, c)] = r
        if c == 0.0015: info[name] = dict(expo=ex, ntr=ntr, used=us)
    print(name, round(time.time() - t0), flush=True)

# doi chung 52 tuan (cung engine, xet cuoi thang)
plan52 = E.plan_rank(M, G.high52(M), ME)
for c in COSTS:
    r_, ex_, nt_, us_ = E.simulate(M, plan52, cost=c, full=True)
    res[("HIGH52_ref", c)] = r_
    if c == 0.0015: info["HIGH52_ref"] = dict(expo=ex_, ntr=nt_, used=us_)

# ngau nhien: thang, tuan, va khop so luong su kien cho tung bien the E
rng = np.random.default_rng(20261128)
rand = {"M": [], "W": [], "M0": []}
for k in range(NRAND):
    pm = E.plan_rank(M, None, ME, rng=rng)
    rand["M"].append(E.simulate(M, pm, cost=0.0015)[0])
    rand["M0"].append(E.simulate(M, pm, cost=0.0)[0])
    rand["W"].append(E.simulate(M, E.plan_rank(M, None, WE, rng=rng), cost=0.0015)[0])
print("rand M/W", round(time.time() - t0), flush=True)
for name, v in V.items():
    if v["kind"] != "event": continue
    evm = M.ceil_hit if v["ev"] == "tran" else M.floor_hit
    cnt = (evm & M.elig).sum(axis=1)
    rand[name] = []
    for k in range(NRAND // 2):
        fake = np.zeros_like(evm)
        for t in np.where(cnt > 0)[0]:
            idx = np.where(M.elig[t])[0]
            fake[t, rng.choice(idx, min(cnt[t], len(idx)), replace=False)] = True
        rand[name].append(E.simulate(M, E.plan_event(M, fake, v["H"]), cost=0.0015)[0])
    print("rand", name, round(time.time() - t0), flush=True)

pickle.dump(dict(res=res, info={k: dict(ntr=v["ntr"], expo=v["expo"], used=v["used"]) for k, v in info.items()},
                 rand=rand, V={k: dict(fam=v["fam"], H=v.get("H"), kind=v["kind"]) for k, v in V.items()}),
            open(f"{OUT}/raw.pkl", "wb"))
print("xong", round(time.time() - t0))
