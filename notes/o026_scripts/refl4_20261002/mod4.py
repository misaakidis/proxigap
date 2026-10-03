# Does Psi mod 4 depend only on the three low and five high (reciprocal) symmetric functions?  Truncate a, b to their first three
# 2-adic terms (a_t = e_{n1-1} + 2 e_{n1-3} + 4 e_{n1-5}, b_t = -(e_{n1} + 2 e_{n1-2} + 4 e_{n1-4})) and compare Psi_t with Psi exactly.
import random, sys
from psi import ring, esym
n = int(sys.argv[1]); n1 = int(sys.argv[2]); S = int(sys.argv[3])
R = ring(n); mul, add, mono, scal, tau, val = R
rng = random.Random(8); labels = [1 + 4 * j for j in range(n // 4)]
def pieces(ks, trunc):
    m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]; e = esym(ys, mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        if trunc and m - j >= 3: continue
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b); s21 = add(mul(e[1], e[2]), e[3], -1)
    num = add(mul(mul(s21, a), tau(Q1)), mul(tau(mul(s21, a)), Q1)); den = scal(mul(Q1, tau(Q1)), 2)
    return num, den
for _ in range(S):
    ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
    N1, D1 = pieces(ks, False); N2, D2 = pieces(ks, True)
    diff = add(mul(N1, D2), mul(N2, D1), -1)                      # (F+ - F+_t) * D1 D2
    vd = val(diff); v = None if vd is None else vd - val(D1) - val(D2)
    # also what truncating to TWO terms gives
    print(f"ks={ks}: v(F^+ - F^+_trunc) = {v}   (2n = {2*n})  ->  {'equal mod 4' if v is None or v >= 2*n else 'NOT equal mod 4'}")
