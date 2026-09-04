"""O026aw -- G2 SPLIT: an odd-odd member's halves are proportional units; either both are kernel elements (CLOSED here) or
both sit at a common exceptional depth (open).  And G1's proportionality alone does not pin the core.

(a) ODD-ODD, KERNEL HALVES [P + M].  Both halves A, B of odd size are units with r(a) = y r(b) (§39).  If r(a) = 0 then r(b) = 0:
both are kernel elements A = x^s(1 + W'delta_A), B = x^t(1 + W'delta_B) (§46), and phase reduces to E = 0, i.e.
        e2(A) = x e2(B),   e2(A) = (1 + W') F(q~_A) + x^{2s} W' delta_A   (fibre formula one octave down, exact).
Mod W': x^{2s} F(delta_A) = x^{2t+1} F(delta_B) in R_{n/2}: even support = odd support, so both vanish, delta = (1 + x^{n/4}) eps;
the W'-part then reads x^{2s} Psi(eps_A) = x^{2t+1} Psi(eps_B), Psi(eps) = eps^2 + (1 + x^{n/4}) eps, whose even/odd split forces
eps to be n/8-periodic and reproduces the same equation one octave down -- so delta is the pull-back of a set from the bottom
ring, where the only solutions are single points: NO odd-odd member of mass >= 6 has kernel halves.  Exhaustive over K_n x K_n
for n = 8, 16, 32 (h = 16, 32, 64): the only pairs with e2(A) = x e2(B) are (point, point).
(b) G1, proportionality alone: in R_8 the pairs (c', c'') with v(c') = 1, v(c'') >= 2 and c'' c(c') = x c' c(c'') mod w^7 number
2048 (valuations (1,2):1024, (1,4):512, (1,5):256, ...), while the census cores are the (1,4) pairs of support (2,2): the carry
equation, not the proportionality, is what pins the core.
Run: python3 experiments/o026aw_odd_odd_kernel_halves.py   (~1 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import kernel, pmul, sig, c, dig, wpow
from collections import defaultdict, Counter
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n) if u else 99
def e2(f, n):
    P = [t for t in range(n) if f >> t & 1]; r = 0
    for a, b in itertools.combinations(P, 2): r ^= 1 << ((a + b) % n)
    return r
for n in (8, 16, 32):
    t0 = time.time(); K = kernel(n); E2 = {f: e2(f, n) for f in K}; byval = defaultdict(list)
    for f, v in E2.items(): byval[v].append(f)
    sols = Counter()
    for b in K:
        for a in byval.get(pmul(1 << 1, E2[b], n), []): sols[(bin(a).count('1'), bin(b).count('1'))] += 1
    assert set(sols) == {(1, 1)}, sols
    print(f"n={n} (h={2*n}): kernel pairs with e2(A) = x e2(B): {dict(sols)} -- single points only;  {time.time()-t0:.0f}s")
m = 8; W = [wpow(k, m) for k in range(m)]; out = []
for cp in [f for f in range(1 << m) if vw(f, m) == 1]:
    A = c(cp, m); B = pmul(1 << 1, cp, m)
    def E(cpp): return pmul(cpp, A, m) ^ pmul(B, c(cpp, m), m)
    def extend(f, k):
        if k == m:
            if not any(dig(E(f), m)[:m - 1]): out.append((cp, f))
            return
        for b in (0, 1):
            g = f ^ (W[k] if b else 0)
            if any(dig(E(g), m)[:min(k + 1, m - 1)]): continue
            extend(g, k + 1)
    extend(0, 2)
st = Counter((vw(a, m), vw(b, m)) for a, b in out)
assert len(out) == 2048 and st[(1, 4)] == 512
print(f"R_8: proportional pairs with v(c') = 1, v(c'') >= 2: {len(out)}, by valuations {dict(sorted(st.items()))} -- proportionality alone does not pin the core")
print("all assertions passed")
