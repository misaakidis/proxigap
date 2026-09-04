"""O026as -- THE PAIR + QUARTER-TURN FAMILY: fibre representatives in the kernel, and an AFFINE carry equation.

§42's second core shape is C = {r, r+d} u {s, s + h/4} (v2(d) = J, v = 2^J < n = h/2) with |Pbar| odd, pbar a unit.  On every
such member at h = 32 the fibre representative is a kernel element of §45: pbar = x^t (1 + W' delta'), delta' in R_{n/2}^{sigma3}.
With that ansatz  c(pbar) = 0  and  F(pbar) = x^{2t},  so
   (fold)   x^{2t} (x^r A + x^s B) = x^{2r+d+s} B + x^{r+2s+n/2} A,   A = 1 + x^d, B = 1 + x^{n/2}     -- on (r, d, s, t) only,
   (carry)  pbar c2-bar + c3-bar + wrap(F(p~) c1) + wrap(c3) = 0                                          -- AFFINE-LINEAR in delta'
(p~ the base lift of the SET Pbar = {t} triangle (t + D u (D + n/2)), an affine function of delta').  So for each admissible
(r, d, s, t) the members are an affine subspace of R_{n/2}^{sigma3}, found by linear algebra.
MEASURED [M]: at h = 32 the solutions are exactly the census's 256 pair + quarter members; at h = 64 the 2,048 members with
J = 1, 2 (§42's J = 3 = m-2 members, v = n/4, are NOT of this form and are the one exception, see §48); at h = 128 and 256 the
solutions have J <= m-3.  The rule: 2t = d (mod n), s = t +- n/4 (mod n); and the solution set is
   delta' in 1_{O'_{m-3}} + <1_{0}> + <1_{O+_k} + 1_{O-_k} : k <= J-2> (+ <1_{O+_0}, 1_{O-_0}> when J >= 4),
where O'_{m-3} = {n/8, 3n/8} is the size-2 top orbit of Z/(n/2) and O+-_k the two orbits at level k: the fixed circle {n/8, 3n/8}
(the quarter-turn pair's own fibre), plus PAIRED circles -- both orbits of a level or neither -- up to level J-2.
Mixed members have d* in {0, 5}, lifts 0, 10 (h <= 128): the born bound holds on the family as far as it is enumerated.
Run: python3 experiments/o026as_pair_quarter_affine.py [128]   (~1 min; with 128 about 4 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, c, dig, digs, wpow
from o026_radial_escape import dstar, phase_shadows
from collections import Counter, defaultdict
def orbits_of(n):
    seen = set(); out = []
    for j in range(n):
        if j in seen: continue
        O = []; k = j
        while k not in seen: seen.add(k); O.append(k); k = 3 * k % n
        out.append(tuple(sorted(O)))
    return out
def ek(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
def comps(u, n): return (u & ((1 << n) - 1)) ^ (u >> n), u >> n
def residual(P, C, n):
    h = 2 * n; pbar = sum(1 << t for t in P)
    c1, c2, c3 = ek(C, 1, h), ek(C, 2, h), ek(C, 3, h)
    c1b, c2b, c3b = comps(c1, n)[0], comps(c2, n)[0], comps(c3, n)[0]
    Fp = sum(1 << (2 * t % h) for t in P)
    fold = pmul(sig(pbar, 2, n), c1b, n) ^ c3b
    carry = c(pbar, n) ^ pmul(pbar, c2b, n) ^ c3b ^ comps(pmul(Fp, c1, h), n)[1] ^ comps(c3, n)[1]
    return fold, carry
def solve_affine(f0, cols):
    basis = {}; comb = {}; K = []
    for i, col in enumerate(cols):
        x, cb = col, 1 << i
        while x:
            d = (x & -x).bit_length() - 1
            if d in basis: x ^= basis[d]; cb ^= comb[d]
            else: basis[d] = x; comb[d] = cb; break
        else: K.append(cb)
    x, cb = f0, 0
    while x:
        d = (x & -x).bit_length() - 1
        if d in basis: x ^= basis[d]; cb ^= comb[d]
        else: return []
    sols = {cb}
    for b in K: sols |= {s ^ b for s in sols}
    return sorted(sols)
def family(n):
    h = 2 * n; half = n // 2; orbs = orbits_of(half); out = {}
    for J in range(1, n.bit_length() - 1):
        v = 1 << J
        for d in range(v, h, 2 * v):
            for s in range(h):
                C = sorted({0, d, s, (s + h // 4) % h})
                if len(C) < 4 or any((a + n) % h in C for a in C): continue
                for t in range(n):
                    f0, r0 = residual([t], C, n)
                    if f0: continue
                    cols = []
                    for O in orbs:
                        Dt = set()
                        for u in O: Dt |= {(u + t) % n, (u + half + t) % n}
                        cols.append(r0 ^ residual(sorted({t} ^ Dt), C, n)[1])
                    for a in solve_affine(r0, cols):
                        Dt = set()
                        for i, O in enumerate(orbs):
                            if a >> i & 1:
                                for u in O: Dt |= {(u + t) % n, (u + half + t) % n}
                        P = sorted({t} ^ Dt)
                        if any(x_ % n in P for x_ in C): continue
                        S = sorted(set(P) | {x_ + n for x_ in P} | set(C))
                        if len(S) != 2 * len(P) + 4: continue
                        assert ek(S, 3, h) == 0
                        out[tuple(S)] = (J, d, s, t, a)
    return out, orbs
def predicted(J, n, orbs):
    """the affine solution set (as a set of orbit masks) predicted above, without the {0} toggle"""
    m = n.bit_length() - 1; half = n // 2
    def lvl(O): return (O[0] & -O[0]).bit_length() - 1
    idx = {O: i for i, O in enumerate(orbs)}
    top = next(O for O in orbs if O == (n // 8, 3 * n // 8)); base = 1 << idx[top]
    gens = []
    for k in range(0, J - 1):
        pair = [O for O in orbs if O[0] and lvl(O) == k and len(O) > 1 and O != top] if k < m - 1 - 3 else []
        if len(pair) == 2: gens.append((1 << idx[pair[0]]) | (1 << idx[pair[1]]))
        if k == 0 and J >= 4 and len(pair) == 2: gens += [1 << idx[pair[0]], 1 << idx[pair[1]]]
    sols = {base}
    for g in gens: sols |= {s ^ g for s in sols}
    return sols
ns = [16, 32, 64] + ([128] if '128' in sys.argv else [])
for n in ns:
    h = 2 * n; t0 = time.time(); out, orbs = family(n); m = n.bit_length() - 1
    zero = 1 << orbs.index((0,))
    byJ = Counter(v[0] for v in out.values())
    allm = set()
    for S in out:
        for r in range(h): allm.add(tuple(sorted((x + r) % h for x in S)))
    # the (d, s, t) rule and the solution structure
    per = defaultdict(set)
    for S, (J, d, s, t, a) in out.items():
        assert (2 * t - d) % n == 0 and (s - t) % n in (n // 4, 3 * n // 4), (n, J, d, s, t)
        per[(J, d, s, t)].add(a & ~zero)
    for (J, d, s, t), sols in per.items():
        assert sols == predicted(J, n, orbs), (n, J, d, s, t, sorted(sols), sorted(predicted(J, n, orbs)))
    assert max(byJ) <= max(1, m - 3), (n, byJ)
    spec = Counter()
    if n <= 64:
        for S in out:
            mixed = any(x % 2 for x in S) and any(x % 2 == 0 for x in S)
            spec[('mixed' if mixed else 'lift', dstar(list(S), h)[0])] += 1
        assert all(d_ <= 5 for (par, d_) in spec if par == 'mixed')
    print(f"n={n} (h={h}): {len(out)} kernel-form members with the law pair at 0, {len(allm)} with rotations, by J {dict(sorted(byJ.items()))}; "
          f"rule 2t = d, s = t +- n/4; solution sets = predicted affine spaces; spectrum {dict(sorted(spec.items()))};  {time.time()-t0:.0f}s")
    if n == 16:
        pq = {S for S in phase_shadows(32) if len([x for x in S if (x + 16) % 32 not in S]) == 4}
        assert allm == pq; print("   = the 256 pair + quarter members of the h = 32 census")
    if n == 32: assert byJ == {1: 32, 2: 32} and len(allm) == 2048
print("all assertions passed")
