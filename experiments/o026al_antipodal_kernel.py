"""O026al -- THE KERNEL DESCRIPTION OF THE ANTIPODAL BRANCH (v(e1) < h/2), and its enumeration at h = 64.

DECOMPOSITION [M at h <= 64].  A member with v(e1(S)) = v = 2^J < n = h/2 is S = P u C with P = Pbar u (Pbar + n) its fibre
set and C its core, and the core is either
   (2)  the law pair {r, r+d}, v2(d) = J,   with |Pbar| even and  v(pbar) >= n - v   (pbar in the deep ideal (w^{n-v})), or
   (4)  the law pair u a quarter-turn pair {s, s + h/4},   with |Pbar| ODD (pbar a unit):  S = 2A u {odd law pair} with A a pair-host.
EQUATIONS [P].  With c1, c2, c3 = e_k(C) base-lifted in R_2n and bars = folds to R_n, the fibre formulas e1(P) = W pbar,
e2(P) = (1+W) F(pbar), e3(P) = W c(pbar) (W = 1 + x^n) give e3(S) = W c(pbar) + (1+W) F(p~) c1 + W p~ c2 + c3, so phase iff
   (fold)   F(pbar) c1bar = c3bar   in R_n,
   (carry)  c(pbar) + pbar c2bar + c3bar + wrap(F(p~) c1) + wrap(c3) = 0   in R_n   (wrap = W-component in R_2n).
For a bare pair the three exact Z[zeta] terms are e3(T) = (1-i)(sigma3(mu) - mu^3)/3 + i mu^2 kappa + (1+i) mu e2(C_eps),
kappa = e1(C_eps); the middle term has valuation 2v(mu) + v and is the unique minimum unless v(mu) >= n - v: the depth law.
ENUMERATION.  Both equations are polynomial in pbar (F: R_n -> R_2n is x -> x^2, a ring hom), so for each admissible core the
solutions pbar are found by w-digit lifting.  Under the decomposition hypothesis this enumerates the whole antipodal branch.
Run: python3 experiments/o026al_antipodal_kernel.py   (~10 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, dstar, superset_zeta
from o026ai_kernel_census import pmul, sig, c, dig, digs, wpow, kernel
from o026u_sign_operator import mul, add, sub, mono, sig as isig, esum
from collections import Counter
def ek(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
def comps(u, n): return (u & ((1 << n) - 1)) ^ (u >> n), u >> n
def frob_up(f, n):  # x -> x^2 : R_n -> R_2n  (Frobenius of the base lift)
    r = 0
    for t in range(n):
        if f >> t & 1: r ^= 1 << (2 * t)
    return r
def e3_lift(T, hh):
    r = [0] * hh
    for cc in itertools.combinations(T, 3):
        s = sum(cc); r[s % hh] += (-1) ** ((s // hh) % 2)
    return r
def equations(pbar, C, n):
    """(fold, carry) residuals for fibre reps pbar (bitmask over Z/n) and core C c Z/2n (list)."""
    h = 2 * n
    c1, c2, c3 = ek(C, 1, h), ek(C, 2, h), ek(C, 3, h)
    c1b, c2b, c3b = comps(c1, n)[0], comps(c2, n)[0], comps(c3, n)[0]
    fold = pmul(sig(pbar, 2, n), c1b, n) ^ c3b
    term = pmul(frob_up(pbar, n), c1, h)
    carry = c(pbar, n) ^ pmul(pbar, c2b, n) ^ c3b ^ comps(term, n)[1] ^ comps(c3, n)[1]
    return fold, carry
# ================================================================ A. verification on the census / families
m32 = phase_shadows(32); fam = families64(m32)
pools = {32: m32, 64: sorted({tuple(S) for F in fam.values() for S in F})}
for h, pool in pools.items():
    n = h // 2; stats = Counter()
    for S in pool:
        S = set(S); v = vw(ek(sorted(S), 1, h), h)
        if v >= n: continue
        J = v.bit_length() - 1
        fib = {t for t in S if (t + n) % h in S}; core = sorted(S - fib); P = sorted({t % n for t in fib}); pbar = ek(P, 1, n)
        fold, carry = equations(pbar, core, n)
        assert fold == 0 and carry == 0, (h, S)
        if len(core) == 2:
            r, r2 = core; d = (r2 - r) % h
            assert ((d & -d).bit_length() - 1) == J and len(P) % 2 == 0 and vw(pbar, n) >= n - v
            stats['size-2 core: law pair, |Pbar| even, v(pbar) >= n - v'] += 1
        else:
            assert len(core) == 4 and len(P) % 2 == 1
            pairs = [(a, b) for a, b in itertools.combinations(core, 2) if (b - a) % h == h // 4 or (a - b) % h == h // 4]
            law = [(a, b) for a, b in itertools.combinations(core, 2) if ((b - a) % h & -((b - a) % h)).bit_length() - 1 == J]
            assert len(pairs) == 1 and len(law) == 1 and not set(pairs[0]) & set(law[0]), (h, core)
            stats['size-4 core: law pair + quarter-turn pair, |Pbar| odd'] += 1
    print(f"h={h}: antipodal branch: fold and carry equations hold on all; {dict(stats)}")
# exact three-term Z[zeta] formula for bare-pair cores (h = 32, random lifts)
import random; random.seed(3); ok = 0
for S in m32:
    S = set(S); v = vw(ek(sorted(S), 1, 32), 32)
    if v >= 16: continue
    fib = {t for t in S if (t + 16) % 32 in S}; core = sorted(S - fib)
    if len(core) != 2: continue
    P = sorted({t % 16 for t in fib}); h = 32; n = 16
    for _ in range(3):
        k = {t: random.randrange(4) for t in P}; Tp = [(t + n * k[t]) % (2 * h) for t in P]
        eps = [random.randrange(2) for _ in core]; Ce = [(t + h * e) % (2 * h) for t, e in zip(core, eps)]
        T = sorted(Tp + [(t + n) % (2 * h) for t in Tp] + Ce)
        mu = esum([(t, 0) for t in Tp], h); iota = mono(n, h); one = mono(0, h)
        cm = sub(isig(mu, 3, h), mul(mul(mu, mu, h), mu, h)); assert all(z % 3 == 0 for z in cm)
        kappa = esum([(t, 0) for t in Ce], h); e2C = mono(sum(Ce), h, 1) if len(Ce) == 2 else None
        rhs = add(add(mul(sub(one, iota), [z // 3 for z in cm], h), mul(mul(iota, mul(mu, mu, h), h), kappa, h)), mul(mul(add(one, iota), mu, h), e2C, h))
        assert e3_lift(T, h) == rhs, (S, k, eps); ok += 1
print("bare-pair cores: e3(T) = (1-i)(sigma3(mu)-mu^3)/3 + i mu^2 kappa + (1+i) mu e2(C) over Z[zeta]:", ok, "lifts")
# ================================================================ B. enumeration of the antipodal branch at h = 64 by digit-lifting per core
def solve_pbar(C, n, unit, mindepth=0):
    """all pbar in R_n satisfying both equations, by w-digit lifting.  Digit k of the fold residual is determined by
    pbar mod w^{k/2+1} (F doubles positions); digit k of the carry residual by pbar mod w^{(n+k)/2+1} (the wrap of
    F(p~)c1 reads digits n+k of R_2n).  Digits below mindepth are forced to 0 (the depth law for bare-pair cores)."""
    h = 2 * n; W = [wpow(k, n) for k in range(n)]
    c1, c3 = ek(C, 1, h), ek(C, 3, h); c1b, c3b = comps(c1, n)[0], comps(c3, n)[0]
    out = []
    def extend(f, K):           # digits < K of f are fixed and consistent
        if K == n:
            fold, carry = equations(f, C, n)
            if fold == 0 and carry == 0: out.append(f)
            return
        for b in ((0,) if K < mindepth else (0, 1)):
            g = f ^ (W[K] if b else 0)
            fold = pmul(sig(g, 2, n), c1b, n) ^ c3b
            if any(dig(fold, n)[:min(n, 2 * K + 2)]): continue
            if 2 * K >= n:
                carry = equations(g, C, n)[1]
                if any(dig(carry, n)[:2 * K - n + 1]): continue
            extend(g, K + 1)
    extend(1 if unit else 0, 1)
    return out
def enumerate_branch(h):
    n = h // 2; members = {}
    t0 = time.time()
    for J in range(1, n.bit_length() - 1):
        v = 1 << J
        # size-2 cores {0, d} up to translation, v2(d) = J
        for d in range(v, h, 2 * v):
            for pbar in solve_pbar([0, d], n, unit=False, mindepth=n - v):
                P = [t for t in range(n) if pbar >> t & 1]
                if len(P) % 2 or vw(pbar, n) < n - v or len(P) == 0 and False: continue
                S0 = sorted(set(P) | {t + n for t in P} | {0, d})
                if len(S0) != 2 * len(P) + 2: continue                   # the pair must be disjoint from the fibres
                for sh in range(h):
                    S = tuple(sorted((t + sh) % h for t in S0)); members[S] = ('pair', J)
        # size-4 cores {0, d} u {s, s + h/4} up to translation
        for d in range(v, h, 2 * v):
            for s in range(h):
                C = sorted({0, d, s, (s + h // 4) % h})
                if len(C) < 4: continue
                for pbar in solve_pbar(C, n, unit=True):
                    P = [t for t in range(n) if pbar >> t & 1]
                    if len(P) % 2 == 0: continue
                    if any((t + n) % h in C for t in C): continue          # the core must be pair-free at scale n
                    S0 = sorted(set(P) | {t + n for t in P} | set(C))
                    if len(S0) != 2 * len(P) + 4: continue
                    for sh in range(h):
                        S = tuple(sorted((t + sh) % h for t in S0)); members[S] = ('pair+quarter', J)
    return members, time.time() - t0
for h in (32, 64):
    members, secs = enumerate_branch(h); n = h // 2
    # keep only genuine members: phase, pair-free automatically, v(e1) < n, mass >= 6
    good = {S: typ for S, typ in members.items() if len(S) >= 6 and ek(S, 3, h) == 0 and vw(ek(S, 1, h), h) < n}
    assert all(ek(S, 3, h) == 0 for S in members), "an enumerated set is not phase"
    spec = Counter(); byJ = Counter()
    for S, (typ, J) in good.items():
        d = dstar(list(S), h)[0]; mixed = any(t % 2 for t in S) and any(t % 2 == 0 for t in S)
        spec[(typ, 'mixed' if mixed else 'lift', d)] += 1; byJ[(typ, J)] += 1
    known = {S for S in pools[h] if vw(ek(S, 1, h), h) < n}
    print(f"h={h}: antipodal branch enumerated in {secs:.0f}s: {len(good)} members (by core type and J: {dict(sorted(byJ.items()))}); "
          f"known {len(known)}, newly found {len(set(good) - known)}, known but missed {len(known - set(good))}")
    print("   d* spectrum:", dict(sorted(spec.items())))
    if h == 32: assert set(good) == known
    else: assert known <= set(good)
    worst = max((d for (typ, par, d) in spec if par == 'mixed'), default=0); assert worst <= 5
    if h == 64:
        Kn = kernel(n); pf = sum(1 for f in Kn if bin(f).count('1') >= 3)
        print(f"   COMPLETE CENSUS AT h=64 under the decomposition hypothesis: {len(good)} antipodal-branch + {pf} pure-fibre = {len(good)+pf} members")
print("all assertions passed")
