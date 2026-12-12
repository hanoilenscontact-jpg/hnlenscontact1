# Ngoai luat: S0+A — 50% co dinh khong mua them (de tach phan sut it hon do it von)
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
HVd = (DD60d >= 3.0); whv = lambda s, prev: 0.5 if HVd.at[prev, s] else 1.0
print("50% co dinh, khong mua them", per(simw(TG, wfun=whv)), flush=True)
