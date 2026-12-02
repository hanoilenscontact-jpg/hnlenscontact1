"""Co xu huong G2 (luat LUAT_CHOT_TRUOC_G2.md): GIAM neu index < TB100 phien VA lai 63 phien < 0. Ghi vao thu muc agent."""
import sys, numpy as np
d = sys.argv[1]; x = np.load(f"{d}/data.npz", allow_pickle=True)["index"]
giam = x[-1] < x[-100:].mean() and x[-1] / x[-64] - 1 < 0
open(f"{d}/xu_huong.txt", "w").write("GIAM\n" if giam else "KHONG_GIAM\n"); print(d, "GIAM" if giam else "KHONG_GIAM")
