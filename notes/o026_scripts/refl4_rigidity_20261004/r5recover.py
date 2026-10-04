# Recover R~_5(wall) as a 4-variable Laurent polynomial from one specialisation sigma = t^{101^i} (balanced base 101), then test:
# invariance under sigma_1 -> 1/sigma_1 and -sigma_1 (dependence through c_1), symmetry in the free points, sigma_f -> 1/sigma_f,
# and write it in the variables c_1, y_f, w_f where possible.
import sys, os, itertools, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5spec import R5wall
from collections import Counter
B = 101; ks = [1, B, B**2, B**3]          # sigma_1 = t, free = t^B, t^B^2, t^B^3 ; all = 1 mod 4
R = R5wall(ks[0], 1, tuple(ks[1:]))
def decomp(e):
    out = []
    for i in range(4):
        r = e % B
        if r > B // 2: r -= B
        out.append(r); e = (e - r) // B
    assert e == 0; return tuple(out)
P = {decomp(e): c for e, c in R.items()}
print("terms", len(P), "| exponent ranges per variable:", [(min(m[i] for m in P), max(m[i] for m in P)) for i in range(4)])
print("sigma_1 exponents:", sorted({m[0] for m in P}))
inv1 = all(P.get((-m[0],) + m[1:], 0) == c for m, c in P.items()); neg1 = all(m[0] % 2 == 0 for m in P)
print("sigma_1 -> 1/sigma_1 invariant:", inv1, "| sigma_1 -> -sigma_1 invariant:", neg1)
print("symmetric in free points:", all(P.get((m[0],) + tuple(sorted(m[1:])), 0) == c for m, c in P.items()) and all(P.get((m[0], m[2], m[1], m[3]), 0) == c for m, c in P.items()))
print("sigma_f -> 1/sigma_f (all three) invariant:", all(P.get((m[0], -m[1], -m[2], -m[3]), 0) == c for m, c in P.items()))
print("sigma_f -> 1/sigma_f (one) invariant:", all(P.get((m[0], -m[1], m[2], m[3]), 0) == c for m, c in P.items()))
print("free exponent parity classes:", Counter(tuple(x % 2 for x in m[1:]) for m in P))
print("total free degree (sum of |exp|) histogram:", Counter(sum(abs(x) for x in m[1:]) for m in P))
pickle.dump(P, open('R5wall_poly.pkl', 'wb'))
# print the polynomial grouped by sigma_1 exponent
for d in sorted({m[0] for m in P}):
    part = {m[1:]: c for m, c in P.items() if m[0] == d}
    print(f"sigma_1^{d}:", " + ".join(f"{c}*s3^{a}s4^{b}s5^{e}" for (a, b, e), c in sorted(part.items())))
