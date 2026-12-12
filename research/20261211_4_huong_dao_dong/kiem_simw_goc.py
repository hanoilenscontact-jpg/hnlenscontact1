src = open("/home/claude/repo/research/20261209_KC_chia_von/chia_s0a.py").read().split("t0 = time.time()")[0]
src = src.replace('OUT = os.path.abspath("out")', 'OUT = "/home/claude/repo/research/20261211_4_huong_dao_dong/out"')
exec(src); print("simw GOC (chia_s0a.py) w=1:", per(simw(TG, 0.002, lambda s, d: 1.0)), flush=True)
