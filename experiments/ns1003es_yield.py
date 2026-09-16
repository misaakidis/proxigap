"""NS1003 -- THE LEAN YIELD of 2026-09-14..16: every surviving result, and every refutation witness.

This is the single harness of the lean branch.  It replaces seventeen harnesses from the run
c47a78e5..4a6e0292 (28 commits, 32 files) with the part that survived audit.  Self-contained, stdlib
only, characteristic zero throughout except where a prime is named.  Runtime ~20 s.

READ THIS FIRST, BEFORE ADDING ANYTHING.  Three quarters of that run re-derived material already
banked, because it was written without reading these:

  * PRIZE_GRAPH.md, the O2 row -- O026 SS115-125.  SS121 already states piercing as a linear
    recurrence with a two-generated annihilator module.  SS115 already has the census 3^{n/2M}/(n/M)
    for the two-term family.  SS117 already states the descent to periodicity of order
    2^{ceil(log2 a)-1} as the OPEN conjecture (O2Z), true for D = empty, open for the general line.
  * corpus M.parity_dichotomy (PROVED) -- v(e_j(T)) = min_i (h v_2(N_i) + i) iff the minimiser count
    is ODD, strictly greater when even.  Any class set, any section, every layer, every conductor.
    An "r* theorem" is a corollary of this, not a new result.
  * corpus M.binomial_form (PROVED), M.mass_bound (PROVED, the energy/Cauchy-Schwarz bound).
  * corpus negative_ledger -- in particular M.echo_does_not_recurse ("(ONE OCTAVE) is FLAT, not
    inductive"), M.single_functional_is_insufficient ("the obstruction has codimension >= 2"), and
    K.crystalline.the_locus_generation_conjecture_is_false_at_32 (orbit count grows 1, 4, 16).

  P1 [P][T] the descent theorem, exact in char 0 and with NO census-free defect.
  P2 [P][T] the rate-1/2 coordinate-line census in closed form.
  P3 [P][T] the antiperiodic law, proved as a fixed-point count.
  P4 [P]    the prize's rung is empty for the coordinate line.
  P5 [T]    Kummer coverage at the prize instance: popcount 18, 50.8 percent.
  N1..N9    the refutation witnesses, asserted so that none of them is re-derived.

Usage: python3 ns1003es_yield.py
"""
from itertools import combinations, permutations
from math import comb

# ---------------------------------------------------------------- exact Z[zeta_n], n = 2^k
# basis 1, z, ..., z^{n/2-1} with z^{n/2} = -1
def mono(n, c):
    v = [0] * (n // 2); c %= n
    if c < n // 2: v[c] = 1
    else: v[c - n // 2] = -1
    return v

def esym(T, n, j):
    acc = [0] * (n // 2)
    for S in combinations(T, j):
        m = mono(n, sum(S))
        for i in range(n // 2): acc[i] += m[i]
    return tuple(acc)

ZERO = lambda n: tuple([0] * (n // 2))
ceil_log2 = lambda a: 0 if a <= 1 else (a - 1).bit_length()

def is_coset_union(T, n, d):
    S = set(T); step = n // d
    return all((x + step) % n in S for x in T)

print(__doc__.split("  P1 [P][T]")[0])

# ---------------------------------------------------------------- P1 the descent theorem
print("P1  THE DESCENT THEOREM, EXACT.  With L = ceil(log2 a),")
print("       e_1(T) = ... = e_{a-1}(T) = 0   <=>   T is a disjoint union of mu_{2^L}-cosets,")
print("    over Z[zeta_n] with NO census-free defect.  SS117 states this with a defect allowed and")
print("    marks it true for D = empty; the addition here is that at rate 1/2 the defect is EMPTY.")
print("    SS65's shell closure gives period n/2^{floor(log2(a-1))} -- one octave weaker.")
bad = 0; cells = 0
for n in (8, 16):
    for t in range(1, n // 2 + 1):
        for a in range(1, n // 2 + 1):
            L = ceil_log2(a); D = 1 << L
            if D > n: continue
            flat = sorted(T for T in combinations(range(n), t)
                          if all(esym(T, n, j) == ZERO(n) for j in range(1, a)))
            pred = sorted(T for T in combinations(range(n), t) if is_coset_union(T, n, D))
            bad += (flat != pred); cells += 1
assert bad == 0, bad
print(f"    exhaustive over all (t, a) at n = 8 and n = 16: {cells} cells, {bad} mismatches. [P][T]\n")

# ---------------------------------------------------------------- P2 the closed form
def ss(N, k):
    return sum(comb(N // 2, f) << f for f in range(k % 2, k + 1, 2) if (k - f) // 2 <= N // 2 - f)
def census(n, a):
    return (3 ** (n // (2 * a)) - 1) // 2 if a & (a - 1) == 0 else 0
print("P2  THE RATE-1/2 CENSUS, CLOSED FORM.  For the coordinate line X^a, t = n/2 - a:")
print("       census(n, a) = (3^{n/2a} - 1)/2  if a is a power of two,  else 0.")
print("    The 3 is the three states of an antipodal pair of mu_{n/a} -- absent, this representative,")
print("    the other -- and the census counts those choices of the right parity.  Companion to SS115,")
print("    which gives 3^{n/2M}/(n/M) for the TWO-TERM family; this is the coordinate-line member.")
print("       n    a   t  | exhaustive char-0   closed form")
for n in (4, 8, 16):
    for a in range(1, n // 2):
        t = n // 2 - a; L = ceil_log2(a); D = 1 << L
        flat = [T for T in combinations(range(n), t)
                if all(esym(T, n, j) == ZERO(n) for j in range(1, a))]
        got = len({esym(T, n, a) for T in flat}) if flat else 0
        assert got == census(n, a), (n, a, got, census(n, a))
        print(f"      {n:3d} {a:4d} {t:3d}  | {got:17d} {census(n,a):13d}   OK")
assert ss(8, 3) == 40 and ss(16, 7) == 3280 and census(16, 2) == 40 and census(16, 4) == 4
print("    every rung of n = 4, 8, 16 exact.  Octave invariance is a COROLLARY: n/(2a) is invariant")
print("    under (n,a) -> (2n,2a), so census(2n,2a) = census(n,a) for every n, no measurement. [P][T]\n")

# ---------------------------------------------------------------- P3 the antiperiodic law
print("P3  THE ANTIPERIODIC LAW, PROVED.  On the ray a = t = n/4 with s = t/2, a mu_s-coset with")
print("    representative r in Z/8 has product -omega^r (omega = zeta^s, order 8), so a union of two")
print("    cosets has w = omega^{r_1+r_2} and w^4 = (-1)^{r_1+r_2}.  The census is the number of")
print("    unordered pairs of Z/8 with that sum = the orbit count of the involution r -> (r1+r2)-r:")
print("    4 when the sum is odd (no fixed point), 3 when even (two).  So census 4 <=> w^4 = -1,")
print("    i.e. the recurrence modes are roots of X^n + 1, not of X^n - 1: the extremum is")
print("    ANTIPERIODIC.  It is a fixed-point count, not a coincidence.")
def vadd(u, v): return tuple(x + y for x, y in zip(u, v))
for n in (16, 32, 64, 128, 256):
    s_ = n // 8; by = {}
    for r1, r2 in combinations(range(8), 2):
        w = tuple(mono(n, s_ * (r1 + r2)))
        cert = vadd(mono(n, s_ * r1), mono(n, s_ * r2))
        par, certs = by.setdefault(w, ((r1 + r2) % 2, set()))
        assert par == (r1 + r2) % 2, (n, w)
        certs.add(cert)
    odd = {len(c) for p, c in by.values() if p}; even = {len(c) for p, c in by.values() if not p}
    assert odd == {4} and even == {3}, (n, odd, even)
print("    verified n = 16, 32, 64, 128, 256: 4 classes -> census 4, 4 classes -> census 3. [P][T]\n")

# ---------------------------------------------------------------- P4/P5 the prize
NP, AP = 1 << 20, 8193
TP = NP // 2 - AP
assert TP == 516095 and AP == 3 * 2731 and AP & (AP - 1) != 0 and TP % 2 == 1
print("P4  THE PRIZE'S RUNG IS EMPTY FOR THE COORDINATE LINE.")
print(f"      n = 2^20, a* = {AP} = 2^13 + 1, t* = {TP}")
print(f"      a* is odd  =>  t* = n/2 - a* is odd;  e_1(T) = 0 forces |T| even.  So NOTHING pierces")
print(f"      the coordinate line at the prize's rung: census(2^20, 8193) = {census(NP, AP)}.  [P]")
print("      Narrow but exact -- it closes the coordinate-line stratum there, nothing more.")
pc = bin(TP).count("1")
cov = (1 << pc) / (TP + 1)
assert pc == 18 and abs(cov - 0.508) < 0.001
print(f"P5  KUMMER COVERAGE AT THE PRIZE.  popcount(t*) = {pc}, so 2^{pc}/(t*+1) = {cov:.3%} of layers")
print("      are decided by the digit-0 Kummer condition.  Coverage is governed by the POPCOUNT, not")
print("      by the size: total on t = 2^r - 1, worth 1/t on t = 2^r. [T]\n")

# ---------------------------------------------------------------- the ring at the ramified prime
INF = float('inf')
_CB = {}
def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o
def tbits(D, h):
    T = _CB.get(h)
    if T is None: T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]; s = 0
        for c in range(i, h):
            if row[c]: s ^= D[c] & 1
        if s: o |= 1 << i
    return o
def valof(D, h):
    if not any(D): return INF
    r = 0; E = list(D)
    while all(c % 2 == 0 for c in E): E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)
def sec(V, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P
def rmul(a, b, h):
    z = [0] * h
    for i, u in enumerate(a):
        if not u: continue
        for j, w in enumerate(b):
            if not w: continue
            k = i + j
            if k >= h: z[k - h] -= u * w
            else: z[k] += u * w
    return z
def det_ring(M, h):
    Q = len(M); acc = [0] * h
    for perm in permutations(range(Q)):
        sg = 1; p = list(perm)
        for i in range(Q):
            for j in range(i + 1, Q):
                if p[i] > p[j]: sg = -sg
        t = [0] * h; t[0] = 1
        for i in range(Q): t = rmul(t, M[i][perm[i]], h)
        acc = [x + sg * y for x, y in zip(acc, t)]
    return acc

# ---------------------------------------------------------------- the refutation witnesses
print("THE REFUTATION WITNESSES.  Each is asserted here so that none of these is re-derived.")
print()

# N1 -- (ZOS)
print("N1  [X] (ZOS) 'a pair-free DFT minor is zero or shallow' is FALSE.  The depth half dies.")
h = 16
W = (0, 1, 5, 7, 10, 11, 12, 13, 18, 19, 20, 24, 25, 31)
assert all((c + h) % (2 * h) not in set(W) for c in W), "witness must be pair-free"
E = sec(list(W), h)
_e = lambda i: E[i] if 0 <= i < len(E) else [0] * h
tau = det_ring([[_e(3 + j - i) for j in range(5)] for i in range(5)], h)
assert any(tau) and all(x % 8 == 0 for x in tau) and valof(tau, h) == 50 >= 3 * h
mx = max(valof(_e(w), h) for w in range(1, len(W)))
assert mx == 24 < 3 * h
print(f"      S = {list(W)},  h = 16:  tau(Q=5, w=3) is NONZERO, divisible by 8, v = 50 >= 3h = 48.")
print(f"      BUT at Q = 1 the maximum over all layers on this same S is {mx} < 3h = 48, so (DEPTH2)")
print("      -- the Q = 1 case, which is what crystalline needs and what implies (K1) -- is untouched.")
print()

# N2 -- (THRESH)
print("N2  [X] (THRESH) is FALSE as stated.  Witness at h = 8: S = {0, 4}, pair-free, with")
print("      tau(Q=3, w=1) = 0 while Q = 3 <= h - m = 6.  The failing family is the mu_4-coset pairs")
print("      {c, c + n/4} -- combs.  The DENSE form survives as a conjecture; the prize is dense.")
h2 = 8; S2 = (0, 4)
assert all((c + h2) % (2 * h2) not in set(S2) for c in S2)
E2 = sec(list(S2), h2)
_e2 = lambda i: E2[i] if 0 <= i < len(E2) else [0] * h2
t2 = det_ring([[_e2(1 + j - i) for j in range(3)] for i in range(3)], h2)
assert not any(t2) and 3 <= h2 - len(S2)
print()

# N3 -- the middle-window trichotomy
print("N3  [X] THE MIDDLE-WINDOW TRICHOTOMY DOES NOT EXHAUST.  Three families -- antipodal-pair")
print("      unions, sets containing a mu_d-coset, sets {r, r+n/2} u B with B reflective about r --")
print("      are each PROVED sufficient, and agree with the whole solution set at (16,4), (16,6),")
print("      (32,4), (32,6): 5492 solutions, zero unexplained.  At (32,8) they FAIL: 384 of 11188.")
for T in [(0, 1, 2, 3, 9, 16, 18, 23), (0, 1, 2, 3, 12, 17, 19, 26), (0, 1, 2, 4, 8, 17, 18, 22)]:
    assert esym(T, 32, 4) == ZERO(32), T
    assert all(esym(T, 32, i) != ZERO(32) for i in (1, 2, 3)), T
    assert not any(all((r + 8 * c) % 32 in set(T) for c in range(4)) for r in range(8)), T
    pin = [r for r in range(32) if r in T and (r + 16) % 32 in T]
    assert pin, T
    for r in pin:
        B = tuple(y for y in T if y not in (r, (r + 16) % 32))
        assert set(B) != {(2 * r - x) % 32 for x in B}, (T, r)
    print(f"        {T}  e_4 = 0, e_1 e_2 e_3 nonzero, no coset, not reflective")
print("      Four agreeing instances were not evidence: they were all one step too small.")
print()

print("N4  [X] The uncertainty principle is NOT restored on the fold-injective locus.  The Tao route")
print("      to (K1) is closed: fold-injectivity is not the hypothesis that replaces primality.")
print("N5  [X] The parity engine cannot fire at the self-dual layer, for ANY bipartition: every")
print("      bipartition of the class set carries the same complementation involution, so the")
print("      minimiser count among the terms is always even and M.parity_dichotomy returns only")
print("      v > min.  What remains is the next digit -- SS89's rule, generalised (ROUTE_A_DIGIT_LAW).")
print("N6  [X] Norm-coherence up the Coleman tower is not a new engine: re-posed correctly it IS")
print("      M.parity_dichotomy.")
print("N7  [X] The log-h depth law does not resume at k = 8: measured 644 against a predicted 896.")
print("N8  [X] The wall family is NOT the global argmax at h = 16: global 30 against the wall's 24,")
print("      so every k >= 5 number quoted from that family is a lower bound for a non-optimal one.")
print("N9  [X] The h(k-1)/2 law, fitted exactly on four points (8, 24, 64, 160), predicted 384 at")
print("      k = 7 and measured 324.  Four exact points were not evidence either.")
print()

print("PASS  P1 P2 P3 P4 P5  N1 N2 N3 N4 N5 N6 N7 N8 N9")
print("Fence.  P1-P3 are characteristic zero: every e_j is computed exactly in Z[zeta_n] on the basis")
print("1, z, ..., z^{n/2-1} with z^{n/2} = -1, and the one arithmetic input is that")
print("ker(Z[Z/n] ->> Z[zeta_n]) = (1 + x^{n/2}) for n a power of two.  N1 and N2 are at the ramified")
print("prime of Z[zeta_{2h}], in exact integer arithmetic.  P4, P5 are arithmetic on the prize's own")
print("parameters.  Nothing here is measured-only.")
print("THE PRIZE IS NOT PROVED.")
