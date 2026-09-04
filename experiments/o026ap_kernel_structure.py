"""O026ap -- THE STRUCTURE THEOREM FOR THE KERNEL: K_N = rotations x (1 + W . sigma3-invariants) -- a point plus full circles.

Let N = 2n, W = 1 + x^n in R_N (W^2 = 0), and R_n^{sigma3} the sigma3-invariant elements of R_n = the span of the <3>-orbit
sums (the FULL CIRCLES of §31).  For delta in R_n^{sigma3}:  (1 + W delta)^{sigma3 - 3} = 1 + W (sigma3(delta) + delta) = 1,
so  x^t (1 + W delta)  lies in K_N = ker(sigma3 - 3)  [P].  As a set, 1 + W delta = {0} xor D xor (D + n) with D = supp(delta)
a union of <3>-orbits of Z/n: ONE POINT PLUS FULL CIRCLES of Z/N, rotated.  Measured [M]: this is ALL of K_N at N = 16, 32, 64,
|K_N| = n 2^{#orbits(Z/n)} = n^3/2 (#orbits = 2 log2(n) - 1), and the parametrisation is 2-to-1 (x^{t+n} (1 + W delta) =
x^t (1 + W (1 + delta))).  Hence the fold K_N -> K_n has image exactly the rotations, and the representative set of every
pure-fibre member has a ONE-POINT CORE: the decomposition law of §31 with core bounded by 1, on the deep branch.
The inclusion "=" (every element of K_N has this form) is equivalent to "the fold K_N -> K_n has image the rotations", i.e.
to the qualitative born bound "no lift of a non-rotation kernel element is c-null"; a closed form for the carry of a circle
lift was attempted here and refuted by this harness (the base lift of 1 + W' delta is not the product of base lifts), so that
step stays [M].
Run: python3 experiments/o026ap_kernel_structure.py   (~1 min)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import kernel, pmul, sig, c, dig
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
def orbits_of(n):
    orb = []; seen = set()
    for t in range(n):
        if t in seen: continue
        o = {t}; u = (3 * t) % n
        while u not in o: o.add(u); u = (3 * u) % n
        seen |= o; orb.append(sum(1 << x for x in o))
    return orb
for N in (16, 32, 64):
    n = N // 2; K = set(kernel(N)); orb = orbits_of(n); W = 1 ^ (1 << n)
    assert len(orb) == 2 * (n.bit_length() - 1) - 1
    Kpred = set()
    for I in range(1 << len(orb)):
        delta = 0
        for i, o in enumerate(orb):
            if I >> i & 1: delta ^= o
        assert sig(delta, 3, n) == delta
        base = 1 ^ pmul(W, delta, N); assert c(base, N) == 0
        for t in range(n): Kpred.add(pmul(1 << t, base, N))
    assert Kpred == K and len(K) == n * 2 ** len(orb) == n ** 3 // 2
    folds = {f & ((1 << n) - 1) ^ (f >> n) for f in K}
    assert folds == {1 << t for t in range(n)}
    print(f"N={N}: K_N = {{x^t (1 + W delta)}} exactly, |K_N| = {n}*2^{len(orb)} = {len(K)}; fold image = the {n} rotations")
print("all assertions passed")
