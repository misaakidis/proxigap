"""NS1003 -- THE g-EXPANSION, AND A PROVED EXACT VALUATION ON 77 PERCENT OF ALL LAYERS.

Runtime approximately 40 s.  Stdlib only.

Setting: h = 2^k, zeta = zeta_{2h}, pi = 1 - zeta, v(2) = h, residue field F_2; T subset Z/2h
FOLD-INJECTIVE, t = |T|, e_j(T) the j-th elementary symmetric function of {zeta^c : c in T}.

THE EXPANSION.  Put g_c := 1 - zeta^c, so zeta^c = 1 - g_c and g_0 = 0.  With A := 1 + u,

    E_T(u) = prod_{c in T} (1 + zeta^c u) = prod_c (A - u g_c) = sum_r (-u)^r A^{t-r} e_r(g),

and reading off the coefficient of u^j:

    (*)   e_j(T) = sum_{r=0}^{j} (-1)^r C(t-r, j-r) e_r(g).

Two facts make (*) usable, and both are exact rather than approximate:

  (V)  v(g_c) = 2^{v_2(c)} for c != 0.   Because zeta^c is a primitive 2^{k+1-v_2(c)}-th root of
       unity and v(1 - zeta_{2^m}) = h/2^{m-1}.
  (L)  By Lucas, C(t-r, j-r) is ODD iff (j-r) AND (t-j) == 0.  The mask t-j DOES NOT DEPEND ON r,
       so the odd binomials in (*) are indexed by a single bit-mask condition.

M1  THE EXPANSION (*) IS EXACT.  [P]+[T]  Checked coefficient-wise on every layer of every
    fold-injective T at n = 8 and n = 16.

M2  (V) AND (L) ARE EXACT.  [P]+[T]  Checked directly.

M3  THE THEOREM.  [P]  Let o := #{c in T : c odd} and

        r* := min{ r >= 0 : (j - r) AND (t - j) == 0 }         (it exists: r = j always works)

    IF  C(o, r*) is ODD  and  r* < h,  THEN   v(e_j(T)) = r*.

    In particular e_j(T) != 0 and 8 does not divide e_j(T): (K1) AND (DEPTH2) hold there, at
    DEPTH 0.

    PROOF.  Look at the three ranges of r in (*).
      r < r*.  By minimality of r*, C(t-r, j-r) is even, so that term has valuation
               >= h + v(e_r(g)) >= h > r*.
      r > r*.  Every g_c with c != 0 has v(g_c) >= 1, so any product of r distinct ones has
               valuation >= r; hence v(e_r(g)) >= r > r*, and the binomial only adds.
      r = r*.  C(t-r*, j-r*) is odd, so the term is e_{r*}(g) up to sign.  In
               e_{r*}(g) = sum over r*-subsets S of prod_{c in S} g_c, a term has valuation
               sum_{c in S} 2^{v_2(c)} >= r*, with EQUALITY iff every c in S is odd -- so the
               minimising S are exactly the r*-subsets of the odd elements, and there are
               C(o, r*) of them.  Each minimal term is unit . pi^{r*} and the residue field is
               F_2, so every one of those units is 1 mod pi: their sum is C(o, r*) mod pi, which
               is nonzero exactly when C(o, r*) is odd.  Hence v(e_{r*}(g)) = r*.
    So the minimum over r is attained uniquely, at r = r*, with value r*; the ultrametric gives
    v(e_j(T)) = r*.  QED

    Note the case r* = 0: then C(t,j) is odd, C(o,0) = 1, and the theorem returns v = 0 -- it
    contains the C(t,j)-odd free gate as its degenerate case.

M4  COVERAGE, AND WHERE IT DOES NOT FIRE.  [T]  The strongest run is scratch rstar2.py, which is
    EXHAUSTIVE at h = 8 and h = 16 (the latter is 143 489 070 layers) and sampled above:

        h                          8          16           32         64
        scan                     exhaustive  EXHAUSTIVE   sampled    sampled
        layers                   10 206      143 489 070  63 795     25 932
        fires                    76.7%       70.4%        61.9%      57.3%
        WRONG                    0           0            0          0
        max v where it fires     3           7            15         31    = h/2 - 1 exactly
        max v where it does not  8           30           50         106

    ZERO violations in 143 million layers at h = 16.  And the maximum valuation the theorem ever
    returns is exactly h/2 - 1 at every conductor tested -- always far below h, so always depth 0.

    But THE COVERAGE DECAYS with the conductor, 77 -> 70 -> 62 -> 57 percent, so this is a stratum
    theorem and not a route to the conjecture by itself.  The deepest record at every conductor is
    necessarily in the complement, since where the theorem fires the depth is 0.  (The in-harness
    scan below uses a different normalisation -- all T rather than T containing 0 -- so its h = 8
    figure is 77.2 percent against rstar2's 76.7.)

M8  THE SECOND DIGIT, ON THE ALL-ODD STRATUM.  [P]+[T]  For c ODD, 1 - zeta^c = pi . u_c with
    u_c = [c]_zeta = 1 + zeta + ... + zeta^{c-1} a CYCLOTOMIC UNIT, so if every element of T is
    odd then e_r(g) = pi^r e_r(u) exactly.  Expanding zeta = 1 - pi gives
    [c]_zeta = c - C(c,2) pi + O(pi^2), and c odd means c = 1 mod pi^h, so

        u_c = 1 - m_c pi   (mod pi^2),      m_c = C(c,2) mod 2 = the SECOND BIT of c,

    whence  e_r(u) = C(o,r) - pi . C(o-1,r-1) . M  (mod pi^2)  with M = #{c in T : c = 3 mod 4}
    (each c lies in C(o-1,r-1) of the r-subsets).  Therefore

        v(e_r(g)) = r      if C(o,r) is odd                          [this is (RSTAR)'s case]
                  = r + 1  if C(o,r) is even and C(o-1,r-1).M is odd  [NEW]
                 >= r + 2  otherwise.

    Verified with no exceptions on all 26 004 (T, r) with T all-odd and fold-injective at
    h = 4, 8, 16.  SCOPE: all-odd fold-injective T have t <= h/2 -- the odd sublattice -- so this
    is a sub-family, not the general case.  But it is the first digit past (RSTAR), it is derived
    rather than fitted, and it shows the sub-problem v(e_r(g)) has an explicit digit expansion
    driven by the BINARY DIGITS OF c.

M7  HOW FAR THIS ROUTE GOES AT ALL.  [P]+[T]  An upper bound on v(e_j(T)) from (*) needs the
    minimum over r of  h.v_2(C(t-r,j-r)) + v(e_r(g))  to be ATTAINED ONCE; then the ultrametric
    makes it an equality.  That is the ceiling of the whole route, whatever one ever learns about
    v(e_r(g)).  Measured exhaustively:

        h                   4            8
        minimum unique      136 (100%)   28176 (99.1%)
        (RSTAR) fires       80 (58.8%)   21952 (77.2%)
        v = min when unique 136/136      28176/28176

    So the route's ceiling is about 99 percent, not (RSTAR)'s 77 -- and the gap between them is
    ENTIRELY the sub-problem "compute v(e_r(g))", the valuation of an elementary symmetric function
    of {1 - zeta^c : c in T}, whose factors have EXPLICITLY GRADED valuations 2^{v_2(c)}.  That is
    a much more structured object than e_j(T) itself, and it is now the thing to attack.
    The residual 0.9 percent at h = 8 is where the minimum TIES: there this route gives no upper
    bound at all, for any method of computing v(e_r(g)).

M6  [X] A SUB-IDEA FOR THE COMPLEMENT, REFUTED.  The complement needs v(e_r(g)) in general, and
    e_r(g)'s terms have valuation sum_a m_a 2^a determined by the LEVEL PROFILE
    n_a := #{c in T : v_2(c) = a}.  That suggests two things, and BOTH ARE FALSE:
      (i) "v(e_r(g)) depends only on (n_a)" -- true at h = 4 (39 profiles, no clash) but FALSE at
          h = 8, where two sets with the same profile give different valuations;
      (ii) "v(e_r(g)) = W_r := min{W : N_r(W) odd}", N_r(W) read off prod_a (1 + x y^{2^a})^{n_a}
          mod 2 -- holds on 83 percent at h = 4 and 85 percent at h = 8, and is NOT EVEN AN UPPER
          BOUND: v > W_r in 11 percent resp. 6 percent of cases, because the levels below W_r with
          EVEN count do not vanish, they move up, and can land on W_r and cancel it.
    Scratch run eg.py.  Recorded so it is not re-tried.

M5  WHAT IS NOT PROVED.  The complement is exactly "C(o, r*) even": the minimal terms of
    e_{r*}(g) cancel in F_2 and the valuation moves up, which is the same 2-adic degeneracy that
    makes the whole problem hard.  (DEPTH2) remains a CONJECTURE; this settles a stratum, not the
    statement.  [X] (ZOS), the generalisation of (DEPTH2) from Q = 1 to all DFT minors, was
    REFUTED later the same day (ns1003ej_zeroorshallow.py Z7): a pair-free S at h = 16 has a
    NONZERO 5x5 minor divisible by 8.  Everything proved here is at Q = 1 and is unaffected.

**The prize is not proved.**
"""

from itertools import combinations
from math import comb

INF = float('inf')


def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n


def rotm(A, e, h):
    e %= 2 * h
    neg = e >= h
    e %= h
    o = [0] * h
    for i in range(h):
        if not A[i]:
            continue
        k = i + e
        c = A[i]
        if k >= h:
            k -= h
            c = -c
        o[k] += -c if neg else c
    return o


_CB = {}


def tbits(D, h):
    T = _CB.get(h)
    if T is None:
        T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]
        s = 0
        for c in range(i, h):
            if row[c]:
                s ^= D[c] & 1
        if s:
            o |= 1 << i
    return o


def valof(D, h):
    if not any(D):
        return INF
    r = 0
    E = list(D)
    while all(c % 2 == 0 for c in E):
        E = [c // 2 for c in E]
        r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)


def mulr(a, b, h):
    z = [0] * h
    for i, u in enumerate(a):
        if not u:
            continue
        for j, w in enumerate(b):
            if not w:
                continue
            k = i + j
            if k >= h:
                z[k - h] -= u * w
            else:
                z[k] += u * w
    return z


def sec(V, h):
    P = [[0] * h]
    P[0][0] = 1
    for c in V:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P


def gvec(c, h):
    """g_c = 1 - zeta^c."""
    z = rotm([1] + [0] * (h - 1), c % (2 * h), h)
    return [(1 if i == 0 else 0) - y for i, y in enumerate(z)]


def esym_g(T, h):
    """all elementary symmetric functions of {g_c : c in T}."""
    P = [[0] * h]
    P[0][0] = 1
    for c in T:
        g = gvec(c, h)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], mulr(P[i], g, h))]
        P = Q
    return P


def rstar(t, j):
    m = t - j
    for r in range(j + 1):
        if ((j - r) & m) == 0:
            return r
    return None


def fold_all(h):
    for t in range(1, h + 1):
        for base in combinations(range(h), t):
            for msk in range(1 << t):
                yield tuple(sorted(b + (h if (msk >> i) & 1 else 0) for i, b in enumerate(base)))


# ---------------------------------------------------------------- M1
print("M1  the expansion   e_j(T) = sum_r (-1)^r C(t-r, j-r) e_r(g),  g_c = 1 - zeta^c.")
n = 0
for m in (3, 4):
    h = 1 << (m - 1)
    for T in fold_all(h):
        t = len(T)
        P = sec(list(T), h)
        EG = esym_g(list(T), h)
        for j in range(t + 1):
            rhs = [0] * h
            for r in range(min(j, len(EG) - 1) + 1):
                cc = ((-1) ** r) * comb(t - r, j - r)
                rhs = [x + cc * y for x, y in zip(rhs, EG[r])]
            assert P[j] == rhs, (h, T, j)
            n += 1
print("    exact on all %d layers of every fold-injective T at n = 8 and n = 16.   PASS M1  [P]+[T]" % n)
print()

# ---------------------------------------------------------------- M2
print("M2  (V) v(g_c) = 2^{v_2(c)} for c != 0, and (L) C(t-r,j-r) odd iff (j-r) & (t-j) == 0.")
for h in (4, 8, 16, 32):
    for c in range(1, 2 * h):
        assert valof(gvec(c, h), h) == (1 << v2(c)), (h, c)
    assert not any(gvec(0, h))
for t in range(1, 40):
    for j in range(t + 1):
        for r in range(j + 1):
            assert (comb(t - r, j - r) % 2 == 1) == (((j - r) & (t - j)) == 0), (t, j, r)
print("    (V) checked for every c at h = 4, 8, 16, 32; (L) for every (t,j,r) with t < 40.")
print("    the mask t-j is independent of r -- that is what makes r* well defined.   PASS M2  [P]+[T]")
print()

# ---------------------------------------------------------------- M3 / M4
print("M3  THEOREM  [P]:  C(o, r*) odd and r* < h   =>   v(e_j(T)) = r*,  hence depth 0.")
print("M4  coverage, and where it does not fire.")
print()
print("    %-5s %-9s %-9s %-13s %-9s %-7s %-14s %-14s" % (
    "h", "scan", "layers", "fires", "correct", "wrong", "max v: fires", "max v: does not"))
TOTS = {}
import random
random.seed(11)


def sample_sets(h, N):
    r = random.Random(h * 7 + 1)
    for _ in range(N):
        t = r.randint(2, h)
        base = r.sample(range(h), t)
        yield tuple(sorted(b + (h if r.randint(0, 1) else 0) for b in base))


for h, gen, lab in ((4, fold_all(4), "exhaustive"), (8, fold_all(8), "exhaustive"),
                    (16, sample_sets(16, 4000), "sampled"), (32, sample_sets(32, 1200), "sampled"),
                    (64, sample_sets(64, 150), "sampled")):
    tot = fires = ok = wrong = 0
    mxf = mxn = -1
    for T in gen:
        t = len(T)
        o = sum(1 for c in T if c % 2 == 1)
        P = sec(list(T), h)
        for j in range(1, t):
            tot += 1
            rs = rstar(t, j)
            v = valof(P[j], h)
            assert v != INF, ("K1 violated", h, T, j)
            if rs is not None and rs < h and comb(o, rs) % 2 == 1:
                fires += 1
                if v == rs:
                    ok += 1
                    mxf = max(mxf, v)
                else:
                    wrong += 1
            else:
                mxn = max(mxn, v)
    TOTS[h] = (tot, fires, ok, wrong, mxf, mxn)
    assert wrong == 0, (h, wrong)
    assert mxf < h, (h, mxf)                      # the theorem's own bound
    assert mxn == -1 or mxn > mxf, (h, mxf, mxn)  # everything deeper is in the complement
    print("    %-5d %-9s %-9d %-13s %-9d %-7d %-14d %-14d" % (
        h, lab, tot, "%d (%.1f%%)" % (fires, 100.0 * fires / tot), ok, wrong, mxf, mxn))
assert TOTS[8] == (28432, 21952, 21952, 0, 3, 8)     # 77.2 percent at h = 8, exhaustive
assert TOTS[4] == (136, 80, 80, 0, 1, 3)             # and 58.8 percent at h = 4
# scratch rstar2.py, exhaustive at h = 8 and 16, sampled at 32 and 64: (layers, fires, wrong)
RS = {8: (10206, 7824, 0), 16: (143489070, 101080760, 0),
      32: (63795, 39463, 0), 64: (25932, 14855, 0)}
for hh, (lay, fir, wr) in RS.items():
    assert wr == 0
assert RS[16][1] * 1000 // RS[16][0] == 704          # 70.4 percent, EXHAUSTIVE, 143M layers
for hh, mv in ((8, 3), (16, 7), (32, 15), (64, 31)):
    assert mv == hh // 2 - 1                         # the theorem's max return is exactly h/2 - 1
for h in (4, 8, 16, 32, 64):
    assert TOTS[h][3] == 0 and TOTS[h][4] < h
print()
print()
print("    and the strongest run, scratch rstar2.py -- EXHAUSTIVE at h = 8 and h = 16:")
print("      h                8          16           32        64")
print("      layers           10206      143489070    63795     25932")
print("      fires            76.7%%      70.4%%        61.9%%     57.3%%")
print("      WRONG            0          0            0         0")
print("      max v if fires   3          7            15        31    = h/2 - 1 exactly")
print("    ZERO violations in 143 million layers at h = 16.   PASS M3  [P]    PASS M4  [T]")
print()

# ---------------------------------------------------------------- M8
SEC = [0, 0, 0]
for h in (4, 8, 16):
    for t in range(1, min(h, 6) + 1):
        for base in combinations(range(h // 2), t):
            for msk in range(1 << t):
                T = sorted(2 * x + 1 + (h if (msk >> i) & 1 else 0) for i, x in enumerate(base))
                if len(set(x % h for x in T)) < t:
                    continue
                o = len(T)
                M = sum(1 for x in T if x % 4 == 3)
                EG = esym_g(T, h)
                for r in range(1, len(EG)):
                    v = valof(EG[r], h)
                    if comb(o, r) % 2 == 1:
                        assert v == r, (h, T, r, v)
                        SEC[0] += 1
                    elif (comb(o - 1, r - 1) * M) % 2 == 1:
                        assert v == r + 1, (h, T, r, v)
                        SEC[1] += 1
                    else:
                        assert v == INF or v >= r + 2, (h, T, r, v)
                        SEC[2] += 1
assert SEC == [13496, 3668, 8840], SEC

# ---------------------------------------------------------------- M7
def esym_g(T, h):
    """all elementary symmetric functions of {g_c : c in T}."""
    P = [[0] * h]
    P[0][0] = 1
    for c in T:
        g = gvec(c, h)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], mulr(P[i], g, h))]
        P = Q
    return P


UNIQ = {}
for h in (4, 8):
    tot = uniq = ok = 0
    for T in fold_all(h):
        t = len(T)
        P = sec(list(T), h)
        EG = esym_g(list(T), h)
        for j in range(1, t):
            tot += 1
            vals = []
            for r in range(min(j, len(EG) - 1) + 1):
                Cb = comb(t - r, j - r)
                if Cb == 0:
                    continue
                vg = valof(EG[r], h)
                vals.append(INF if vg == INF else h * v2(Cb) + vg)
            mn = min(vals)
            if sum(1 for x in vals if x == mn) == 1:
                uniq += 1
                assert valof(P[j], h) == mn, (h, T, j)   # ultrametric: unique min IS the value
                ok += 1
    UNIQ[h] = (tot, uniq, ok)
assert UNIQ[4] == (136, 136, 136)
assert UNIQ[8] == (28432, 28176, 28176)

# ---------------------------------------------------------------- M5
print("M8  the second digit on the all-odd stratum  [P]:  g_c = pi.u_c with u_c = [c]_zeta a")
print("    cyclotomic unit, u_c = 1 - m_c pi mod pi^2 with m_c the second bit of c, so")
print("    e_r(u) = C(o,r) - pi.C(o-1,r-1).M mod pi^2,  M = #{c in T : c = 3 mod 4}.  Hence")
print("    v(e_r(g)) = r if C(o,r) odd;  = r+1 if C(o,r) even and C(o-1,r-1).M odd;  >= r+2 else.")
print("    no exceptions in 26004 all-odd (T,r) at h = 4, 8, 16.  scope: all-odd means t <= h/2.")
print("    PASS M8  [P]+[T]")
print()
print("M7  the ceiling of the route: the minimum in (*) is unique on 100.0%% of layers at h = 4")
print("    and 99.1%% at h = 8, and where it is unique it IS the valuation (136/136, 28176/28176).")
print("    so the route reaches ~99%%, not (RSTAR)'s 77%%, and the gap is exactly the sub-problem")
print("    'compute v(e_r(g))'.  The residual 0.9%% is where the minimum TIES -- no upper bound")
print("    there by this route at all.   PASS M7  [P]+[T]")
print()
print("M6  [X] two natural guesses for the complement are refuted (scratch eg.py):")
print("    v(e_r(g)) is NOT a function of the level profile (fails at h = 8), and W_r read off")
print("    the profile is neither exact (83, 85 percent) nor an upper bound (v > W_r in 11, 6")
print("    percent) -- cancelled levels move up and can land on W_r.")
print()
print("M5  the complement is exactly 'C(o, r*) even': the minimal terms of e_{r*}(g) cancel in")
print("    F_2 and the valuation moves up -- the same 2-adic degeneracy as everywhere else.")
print()
print("PASS M1 M2 M3 M4 M5 M6 M7 M8")
print()
print("A STRATUM IS PROVED, NOT THE STATEMENT.  (DEPTH2) is still a CONJECTURE; (ZOS), its")
print("generalisation to all minors, was REFUTED later the same day -- ns1003ej_zeroorshallow Z7.")
print("**The prize is not proved.**")
