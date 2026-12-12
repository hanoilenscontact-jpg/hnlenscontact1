import json
P = json.load(open("tl_py.json")); J = json.load(open("tl_js.json"))
for kh in ("ngay", "tuan"):
    bad = []; nseg = 0; mmax = 0
    for s in P:
        a, b = P[s][kh], J[s][kh]; nseg += len(a)
        if P[s]["nb_" + kh] != J[s]["nb_" + kh]: bad.append((s, "so nen", P[s]["nb_" + kh], J[s]["nb_" + kh])); continue
        if len(a) != len(b): bad.append((s, "so doan", len(a), len(b))); continue
        for x, y in zip(a, b):
            if x[:7] != y[:7]: bad.append((s, "doan", x[:6], y[:6])); break
            mmax = max(mmax, abs(x[7] - y[7]))
    print(kh, "ma lech:", len(bad), "/", len(P), "| tong doan:", nseg, "| lech do doc lon nhat:", mmax); print(bad[:8])
