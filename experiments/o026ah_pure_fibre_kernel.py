"""O026ah -- THE PURE-FIBRE BRANCH: quarter-spines, the Galois cubic of one unit, and the kernel of sigma3 - 3.

DICHOTOMY [P].  For a phase shadow S (mass 2 mod 4): v(e1(S)) = h/2 exactly iff S = Pbar u (Pbar + h/2) is a pure fibre set
(|Pbar| = |S|/2 odd); otherwise v(e1(S)) < h/2 (the antipodal-law regime).
QUARTER-SPINE [P].  A pair-free lift T of a pure fibre set is T = T' u iT' (i = zeta^{h/2}), T' = {t + (h/2) k_t} a section,
and with mu = e1(T') (a unit, |T'| odd):
     e1(T) = (1+i) mu,      e3(T) = (1-i) (sigma3(mu) - mu^3) / 3      (exact in Z[zeta]),
so  d(T) = v_pi(sigma3(mu) - mu^3) - h/2:  THE ESCAPE OF A PURE-FIBRE MEMBER IS THE GALOIS CUBIC OF ONE UNIT.
Mod 2 (R_h = R_n[W]/(W^2), W = 1 + x^n, n = h/2) with mu = pbar + W eps^:
     c(mu) = c(pbar) + W (F(pbar) eps^ + sigma3(eps^)),   c(pbar) = W gamma(pbar)   (pbar c-null at n),
so  phase  <=>  c(pbar) = 0 in R_n  <=>  pbar in K_n := ker(sigma3 - 3 : R_n^x -> R_n^x)   (sigma3(pbar) = pbar^3),
and d(T) = v'(gamma(pbar) + Lambda(eps^)), Lambda(eps^) = F(pbar) eps^ + sigma3(eps^);  d*(S) = max_eps.
THE KERNEL [P + M].  K_n contains the rotations x^t and the deep basis units 1 + w^{n - 2^i} = 1 + e1(2^i Z/n) (§39's
delta-calculus: candidate depth (k+1) 2^i = n), i.e. the sets {t0} xor (union of subgroups 2^i Z/n): these are the dense end
(complement of an antipodal pair) and the class-u-pair families of the corpus.  The rest of K_n are cancellation elements.
LEIBNIZ [P].  gamma(fg) = gamma(f) sigma3(g) + sigma3(f) gamma(g) modulo the lift ambiguity Im Lambda: the cocycle carry is a
sigma3-twisted derivation on K_n.  The born bound for the pure-fibre branch reads: gamma(pbar) not in Im Lambda mod w^6
for every pbar in K_n with |Pbar| >= 3.
Run: python3 experiments/o026ah_pure_fibre_kernel.py   (~3 min)"""
import sys, os, random, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, dstar, superset_zeta, val, lead_basis, reduce_t
from o026u_sign_operator import mul, add, sub, mono, sig as isig, esum
from collections import Counter, defaultdict
random.seed(5)
def pmul(u, v, n):
    r = 0
    for i in range(n):
        if u >> i & 1: r ^= ((v << i) | (v >> (n - i))) & ((1 << n) - 1)
    return r
def sig(u, k, n):
    r = 0
    for i in range(n):
        if u >> i & 1: r ^= 1 << ((k * i) % n)
    return r
def ek(S, k, n):
    r = 0
    for c_ in itertools.combinations(S, k): r ^= 1 << (sum(c_) % n)
    return r
def dig(u, n): return superset_zeta([u >> i & 1 for i in range(n)], n)
def vw(u, n):
    D = dig(u, n); return next((k for k in range(n) if D[k]), n)
def digits(u, n, top): return sum(b << k for k, b in enumerate(dig(u, n)[:top]))
def c(f, n): return pmul(pmul(f, f, n), f, n) ^ sig(f, 3, n)
def wpow(k, n):
    r = 1
    for _ in range(k): r = pmul(r, 0b11, n)
    return r
def comps(u, n):  # element of R_2n -> (fold to R_n, W-component)
    lo = u & ((1 << n) - 1); hi = u >> n
    return lo ^ hi, hi
mem32 = phase_shadows(32); fam = families64(mem32)
pools = {16: phase_shadows(16), 32: mem32, 64: [S for F in fam.values() for S in F]}
# ---------------------------------------------------------------- dichotomy and pure-fibre <=> c-null
for h, pool in pools.items():
    n = h // 2; cnt = Counter()
    for S in pool:
        v = vw(ek(S, 1, h), h); fib = all((s + n) % h in S for s in S)
        assert (v == n) == fib and v <= n, (h, S, v)
        if fib:
            P = sorted(set(s % n for s in S)); p = ek(P, 1, n)
            assert len(P) % 2 == 1 and c(p, n) == 0, (h, S)
        cnt['pure fibre' if fib else 'v < h/2'] += 1
    print(f"h={h}: dichotomy v(e1) = h/2 <=> pure fibre set, and pure fibre => pbar c-null: {dict(cnt)}")
# converse at h = 32: the c-null odd sets of R_16 of size >= 3 are exactly the pure-fibre members
n = 16
K = [f for f in range(1, 1 << n) if bin(f).count('1') % 2 and c(f, n) == 0]
pf32 = {tuple(sorted(set(s % n for s in S))) for S in mem32 if all((s + n) % 32 in S for s in S)}
Ksets = {tuple(i for i in range(n) if f >> i & 1) for f in K if bin(f).count('1') >= 3}
assert Ksets == pf32, (len(Ksets), len(pf32))
print(f"h=32: K_16 = ker(sigma3 - 3) on units has order {len(K)} = 16 rotations x {len(K)//16}; its {len(Ksets)} elements of size >= 3 are exactly the pure-fibre members")
# structure of K_16: rotations x subgroup-xor sets x the rest
H = [ek([j for j in range(n) if j % (1 << i) == 0], 1, n) for i in range(4)]   # e1(2^i Z/16), i = 0..3
subgroup_type = set()
for I in range(16):
    g = 1
    for i in range(4):
        if I >> i & 1: g ^= H[i]
    for t in range(n): subgroup_type.add(pmul(1 << t, g, n))
assert all(c(g, n) == 0 for g in subgroup_type)
rest = [f for f in K if f not in subgroup_type]
print(f"   subgroup-xor elements x^t (1 + sum_i e1(2^i Z/16)): {len(subgroup_type)} (all c-null); cancellation elements: {len(rest)}")
# ---------------------------------------------------------------- quarter-spine identities over Z[zeta]
def e3_lift(T, hh):  # e3 of the set T c Z/2hh in Z[x]/(x^hh + 1), integer coefficients
    r = [0] * hh
    for cc in itertools.combinations(T, 3):
        s = sum(cc); r[s % hh] += (-1) ** ((s // hh) % 2)
    return r
ok = 0
for h in (16, 32):
    n = h // 2
    for S in pools[h]:
        if not all((s + n) % h in S for s in S): continue
        P = sorted(set(s % n for s in S))
        for _ in range(4):
            k = {t: random.randrange(4) for t in P}
            Tp = [(t + n * k[t]) % (2 * h) for t in P]; T = sorted(Tp + [(t + n) % (2 * h) for t in Tp])
            assert len(set(t % h for t in T)) == len(T) and set(t % h for t in T) == set(S)   # a pair-free lift of S
            mu = esum([(t, 0) for t in Tp], h)                       # e1(T') in Z[x]/(x^h+1)
            iota = mono(n, h)                                        # i = zeta^{h/2}
            lhs = e3_lift(T, h)
            cm = sub(isig(mu, 3, h), mul(mul(mu, mu, h), mu, h))    # sigma3(mu) - mu^3
            assert all(v % 3 == 0 for v in cm)
            rhs = mul(sub(mono(0, h), iota), [v // 3 for v in cm], h)
            assert lhs == rhs and esum([(t, 0) for t in T], h) == mul(add(mono(0, h), iota), mu, h), (h, S, k)
            # escape depth = v(sigma3(mu) - mu^3) - h/2, and mod 2: d = v'(gamma + Lambda(eps))
            d = val(lhs, h) - h
            pbar = ek(P, 1, n); eps = sum(1 << t for t in P if k[t] % 2)
            base = ek(P, 1, 2 * n)                                   # base lift of pbar in R_2n
            gamma = comps(c(base, 2 * n), n)[1]
            Lam = pmul(sig(pbar, 2, n), eps, n) ^ sig(eps, 3, n)
            assert d == vw(gamma ^ Lam, n) or (d >= n and vw(gamma ^ Lam, n) >= n), (h, S, k, d, vw(gamma ^ Lam, n))
            ok += 1
        # d*(S) = max_eps v'(gamma + Lambda(eps)) via the lead basis of Im Lambda
        pbar = ek(P, 1, n); base = ek(P, 1, 2 * n); gamma = comps(c(base, 2 * n), n)[1]
        cols = [pmul(sig(pbar, 2, n), 1 << t, n) ^ sig(1 << t, 3, n) for t in P]
        B = lead_basis([digits(u, n, n) for u in cols]); dd = reduce_t(digits(gamma, n, n), B)
        assert (n if dd is None else dd) == min(dstar(S, h)[0], n), (h, S)
print("quarter-spine: e1(T) = (1+i) mu, e3(T) = (1-i)(sigma3(mu) - mu^3)/3 over Z[zeta]; d(T) = v'(gamma(pbar) + Lambda(eps)); d*(S) = max over eps:", ok, "lifts")
# ---------------------------------------------------------------- Leibniz for the cocycle carry on K_16 modulo Im Lambda
n = 16; okL = 0
def carry(f):  # gamma of the base lift of f (support in [0,n)) computed in R_2n
    return comps(c(f, 2 * n), n)[1]
for _ in range(300):
    f, g = random.choice(K), random.choice(K); fg = pmul(f, g, n)
    lhs = carry(fg); rhs = pmul(carry(f), sig(g, 3, n), n) ^ pmul(sig(f, 3, n), carry(g), n)
    # the two sides are lifts of the same fold: they differ by Lambda_{fg}(delta) for the lift difference delta
    prod_lift = pmul(f, g, 2 * n)                                  # lift of fg as the product of base lifts
    delta = comps(prod_lift, n)[1] ^ 0                             # W-component of that lift relative to the base lift
    Lam = pmul(sig(fg, 2, n), delta, n) ^ sig(delta, 3, n)
    assert lhs ^ rhs == Lam, "Leibniz"
    okL += 1
print("Leibniz: gamma(fg) = gamma(f) sigma3(g) + sigma3(f) gamma(g) + Lambda_{fg}(lift difference):", okL)
print("all assertions passed")
