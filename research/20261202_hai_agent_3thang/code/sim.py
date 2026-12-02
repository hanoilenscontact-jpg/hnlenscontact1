"""Bo mo phong chuan (chep vao thu muc cua agent). Chay: python3 sim.py <file_chien_luoc.py>
Chay ham select tren 3 THANG CUOI cua data.npz. Ham select chi nhan du lieu den phien t (cat san, khong nhin truoc duoc)."""
import sys, os, importlib.util
import numpy as np

PHI = 0.0015          # moi chieu
N_MAX = 20


def load(path="data.npz"):
    z = np.load(path, allow_pickle=True)
    return {k: z[k] for k in z.files}


def cat(D, t):
    return {k: (v if k == "names" else v[: t + 1]) for k, v in D.items()}


def chon(select, D, t):
    """Goi select voi du lieu den t; tra ve mang chi so hop le (<=20, elig, khong trung). Loi -> None."""
    try:
        s = select(cat(D, t), t)
    except Exception as e:
        return None
    out = []
    for j in list(s)[: N_MAX * 3]:
        try:
            j = int(j)
        except Exception:
            continue
        if 0 <= j < D["close"].shape[1] and bool(D["elig"][t, j]) and j not in out:
            out.append(j)
        if len(out) >= N_MAX:
            break
    return np.array(out, dtype=int)


def giu(D, picks, a, b, w_cu):
    """Giu deu cac ma tu sau phien a den het phien b. Tra (lai ngay mang b-a, trong so moi, phi da tru o ngay dau)."""
    C = D["close"]; S = C.shape[1]
    w = np.zeros(S)
    if len(picks): w[picks] = 1.0 / len(picks)
    phi = PHI * np.abs(w - w_cu).sum()
    r = []
    for t in range(a + 1, b + 1):
        rt = C[t] / C[t - 1] - 1
        rt = np.where(np.isfinite(rt), rt, 0.0)
        r.append(float((w * rt).sum()))
    if r: r[0] -= phi
    return np.array(r), w


def chay(select, D, diem_xet, cuoi):
    """Xet lai danh muc o moi phien trong diem_xet, giu den phien xet ke tiep (phien cuoi = cuoi). Tra lai ngay va lai tung thang."""
    w = np.zeros(D["close"].shape[1]); R = []; thang = []
    mocs = list(diem_xet) + [cuoi]
    for a, b in zip(mocs[:-1], mocs[1:]):
        p = chon(select, D, a)
        if p is None:
            return None, None
        r, w = giu(D, p, a, b, w)
        R.append(r); thang.append(float(np.prod(1 + r) - 1))
    return np.concatenate(R) if R else np.array([]), thang


def nap(path):
    spec = importlib.util.spec_from_file_location("cl", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.select


if __name__ == "__main__":
    D = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.npz"))
    me = np.where(D["month_end"])[0]
    diem, cuoi = me[-4:-1], me[-1]
    sel = nap(sys.argv[1])
    r, thang = chay(sel, D, diem, cuoi)
    if r is None:
        print("LOI: ham select bi loi khi chay"); sys.exit(1)
    idx = D["index"]
    ti = [float(idx[b] / idx[a] - 1) for a, b in zip(list(diem), list(diem[1:]) + [cuoi])]
    print("Lai tung thang (chien luoc, sau phi):", " ".join(f"{x*100:+.2f}%" for x in thang))
    print("Lai tung thang (ro deu):           ", " ".join(f"{x*100:+.2f}%" for x in ti))
    print(f"Tong 3 thang: chien luoc {(np.prod([1+x for x in thang])-1)*100:+.2f}% | ro deu {(np.prod([1+x for x in ti])-1)*100:+.2f}%")
