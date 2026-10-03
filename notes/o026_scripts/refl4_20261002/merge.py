# Psi_{n1}(C) versus Psi_{n1-2}(C minus a pair) : v(Psi7 - Psi5^{(il)}) - v(sigma_i + sigma_l) for every pair
import sys, random
from psi import ring, esym

def psi_elem(n, ks, R):
    mul, add, mono, scal, tau, val = R
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]
    e = esym(ys, mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b); s21 = add(mul(e[1], e[2]), e[3], -1)
    num = add(mul(mul(s21, a), tau(Q1)), mul(tau(mul(s21, a)), Q1))      # 2 Q1 tQ1 F^+
    S1 = [0] * n; iS1 = [0] * n
    for k in ks: S1 = add(S1, mono(k)); iS1 = add(iS1, mono(-k))
    one = [1] + [0] * (n - 1)
    Lsig = add(mul(S1, iS1), one, -1)
    den = scal(mul(Q1, tau(Q1)), 2)
    return add(num, mul(Lsig, den), -1), den          # Psi = num'/den

n = int(sys.argv[1]); n1 = int(sys.argv[2]); samples = int(sys.argv[3])
R = ring(n); mul, add, mono, scal, tau, val = R
rng = random.Random(7); labels = [1 + 4 * j for j in range(n // 4)]
for _ in range(samples):
    ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
    N7, D7 = psi_elem(n, ks, R); v7 = val(N7) - val(D7)
    out = []
    for i in range(n1):
        for l in range(i + 1, n1):
            sub = [k for j, k in enumerate(ks) if j not in (i, l)]
            N5, D5 = psi_elem(n, sub, R); v5 = val(N5) - val(D5)
            diff = add(mul(N7, D5), mul(N5, D7), -1)          # (Psi7 - Psi5) * D7 D5
            vdiff = (val(diff) - val(D7) - val(D5)) if any(diff) else None
            vs = val(add(mono(ks[i]), mono(ks[l])))
            out.append((vs, v5, vdiff, (vdiff - vs) if vdiff is not None else None))
    out.sort(reverse=True)
    print(f"ks={ks} v(Psi{n1})={v7} | deepest pairs (v(s_i+s_l), v(Psi{n1-2} without pair), v(diff), v(diff)-v(s_i+s_l)): {out[:3]}")
