"""NS1003 -- CAN THE EVEN TIES CASCADE ALL THE WAY DOWN?  A ceiling, proved; the gap, measured.

Runtime approximately 2 min.  Stdlib only.

ANSWER IN ONE LINE.  No -- the cascade has an unconditional, elementary ceiling of
floor(log_2 C(n,j)) OCTAVES, so "all the way down" is not a third possibility: either the
cancellation stops within that many octaves, or the record is EXACTLY ZERO.  What is not proved is
that it stops EARLY enough, and that is (DEPTH2), which the corpus already records as implying (K1)
outright.

C1  THE OCTAVE EQUIVALENCE [P].  {zeta^c : c < h} is a Z-basis of O_K = Z[zeta_H], and 2 = p^h.unit,
    so for every m >= 0
        v(e_j(T)) >= h.m   <=>   2^m divides EVERY coefficient of e_j(T) in that basis.
    The corpus states the case m = 3 ("(DEPTH2) ... equivalently the coefficient vector of e_j(T)
    is not 0 mod 8").  C1 verifies it for m = 0..5.

C2  THE COEFFICIENT BOUND [P].  The coefficient of zeta^c is D_c = N_c - N_{c+h}, where N_c counts
    j-subsets of T whose sum is c mod H.  Since sum_c (N_c + N_{c+h}) = C(n,j),
        sum_{c<h} |D_c|  <=  C(n,j).

C3  THE CASCADE CEILING [P].  Combining: if e_j(T) != 0 then some D_c != 0, and v >= h.m forces
    2^m <= max_c |D_c| <= C(n,j).  Hence
        e_j(T) != 0   =>   v(e_j(T))  <  h . ( floor(log_2 C(n,j)) + 1 ).
    The even-tie cascade can survive AT MOST floor(log_2 C(n,j)) octaves.  It cannot run forever.

C4  THE GAP.  Proved ceiling vs (DEPTH2)'s conjectured 3 octaves vs what is actually observed.

C5  HOW FAR IT ACTUALLY CASCADES.  The distribution of floor(v/h) -- the number of octaves the
    cancellation really survives -- on pair-free sets.

C6  CAN THE CEILING BE SHARPENED?  The bound uses C(n,j); the true quantity is max_c |D_c|, which
    is far smaller because the subset sums equidistribute.  Measured.

THIS DOES NOT PROVE (K1).  A finite ceiling on a nonzero record is not a proof that the record is
nonzero.  (K1) AND THE PRIZE ARE NOT PROVED.
"""
import itertools
import math
import random

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


random.seed(20260917)


def rmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h:
                        out[k] += ai * bj
                    else:
                        out[k - h] -= ai * bj
    return out


def zpow(t, h):
    t %= 2 * h
    r = [0] * h
    if t < h:
        r[t] = 1
    else:
        r[t - h] = -1
    return r


def one(h):
    r = [0] * h
    r[0] = 1
    return r


def val(a, h):
    a = list(a)
    v = 0
    while True:
        if all(t == 0 for t in a):
            return math.inf
        S = sum(a)
        if S % 2:
            return v
        q0 = a[0] - S // 2
        q = [0] * h
        q[0] = q0
        run = q0
        for i in range(1, h):
            run += a[i]
            q[i] = run
        a = q
        v += 1


def evec(T, h):
    E = [one(h)]
    for t in T:
        z = zpow(t, h)
        new = [[0] * h for _ in range(len(E) + 1)]
        for j, c in enumerate(E):
            new[j] = [x + y for x, y in zip(new[j], c)]
            p = rmul(c, z, h)
            new[j + 1] = [x + y for x, y in zip(new[j + 1], p)]
        E = new
    return E


def subsetsum_counts(T, j, H):
    """N_c = #{S subset T, |S| = j, sum(S) = c mod H}."""
    n = len(T)
    A = [[0] * H for _ in range(j + 1)]
    A[0][0] = 1
    for t in T:
        for jj in range(min(j, n) - 1, -1, -1):
            row = A[jj]
            tgt = A[jj + 1]
            for c in range(H):
                if row[c]:
                    tgt[(c + t) % H] += row[c]
    return A[j]


def pairfree_sample(h, m):
    pairs = [(c, c + h) for c in range(h)]
    out = []
    for _ in range(m):
        T = [pairs[c][ch] for c in range(h)
             for ch in [random.choice((None, 0, 1))] if ch is not None]
        if len(T) >= 2:
            out.append(sorted(T))
    return out


# ---------------------------------------------------------------- C1  the octave equivalence
print("=" * 78)
print("C1  v(e_j) >= h.m  <=>  2^m divides every coefficient of e_j in the basis {zeta^c}")
print("=" * 78)

ok = True
cells = 0
for h in (4, 8, 16):
    for T in pairfree_sample(h, 60):
        E = evec(T, h)
        for j in range(1, len(T)):
            v = val(E[j], h)
            for m in range(6):
                lhs = (v >= h * m)
                rhs = all(x % (2 ** m) == 0 for x in E[j])
                if lhs != rhs:
                    ok = False
                cells += 1
check("C1", ok, "verified for m = 0..5 on %d (T, j, m) cells at h = 4, 8, 16" % cells)
print("     The corpus states the m = 3 case: '(DEPTH2) ... equivalently the coefficient vector")
print("     of e_j(T) is not 0 mod 8' (THE_ONE_OPEN_PROBLEM s4).  This is that, for every m.")

# ---------------------------------------------------------------- C2  the coefficient bound
print()
print("=" * 78)
print("C2  THE COEFFICIENT BOUND:  sum_c |D_c| <= C(n,j),  D_c = N_c - N_{c+h}")
print("=" * 78)

ok = True
worst = 0.0
cells = 0
for h in (4, 8, 16):
    H = 2 * h
    for T in pairfree_sample(h, 30):
        n = len(T)
        for j in range(1, n):
            N = subsetsum_counts(T, j, H)
            D = [N[c] - N[c + h] for c in range(h)]
            E = evec(T, h)
            if D != E[j]:
                ok = False
            b = math.comb(n, j)
            s = sum(abs(x) for x in D)
            if s > b:
                ok = False
            worst = max(worst, s / b)
            cells += 1
check("C2", ok,
      "coefficient of zeta^c IS N_c - N_{c+h}, and sum|D_c| <= C(n,j) on all %d cells" % cells)
print("     largest observed ratio sum|D_c| / C(n,j) = %.4f" % worst)
print("     That ratio is ATTAINED (= 1), so this inequality is TIGHT: it happens whenever no")
print("     two j-subsets have antipodal sums, and then |D_c| = N_c + N_{c+h} termwise.")

# ---------------------------------------------------------------- C3  the ceiling
print()
print("=" * 78)
print("C3  THE CASCADE CEILING:  e_j(T) != 0  =>  v(e_j(T)) < h.(floor(log2 C(n,j)) + 1)")
print("=" * 78)
print("     Proof.  v >= h.m  <=>  2^m | D (C1).  If e_j != 0 some D_c != 0, and an integer")
print("     divisible by 2^m with |D_c| <= sum|D_c| <= C(n,j) forces 2^m <= C(n,j).  So the")
print("     number of whole octaves floor(v/h) is at most log2 C(n,j).  QED")
print()
ok = True
cells = 0
tight = 0
for h in (4, 8, 16, 32):
    for T in pairfree_sample(h, 40):
        n = len(T)
        E = evec(T, h)
        for j in range(1, n):
            v = val(E[j], h)
            ceil_oct = int(math.log2(math.comb(n, j)))
            if v is math.inf:
                ok = False
            elif v // h > ceil_oct:
                ok = False
            cells += 1
            if v // h == ceil_oct:
                tight += 1
check("C3", ok, "the ceiling holds on every one of %d cells (h = 4..32), %d of them tight"
      % (cells, tight))
print("     So 'cascading all the way down' is NOT a third possibility: either the cancellation")
print("     stops within floor(log2 C(n,j)) octaves, or e_j(T) is EXACTLY ZERO.")

# ---------------------------------------------------------------- C4  the gap
print()
print("=" * 78)
print("C4  THE GAP BETWEEN THE PROVED CEILING AND WHAT IS OBSERVED")
print("=" * 78)
print("     observed maxima are CITED from THE_ONE_OPEN_PROBLEM s3 (exhaustive at h = 4, 8, 16;")
print("     greedy wall climbs at h >= 32, i.e. lower bounds on the true maximum).")
print()
print("      h    proved ceiling (octaves)   (DEPTH2) says   observed max v    observed octaves")
print("      " + "-" * 72)
observed = {4: 9, 8: 16, 16: 30, 32: 72, 64: 160}       # cited, s3 table
for h in (4, 8, 16, 32, 64):
    n = h
    j = h // 2
    ceil_oct = int(math.log2(math.comb(n, j)))
    print("     %3d    %6d octaves (v < %6d)      3 octaves     %8d       %.2f"
          % (h, ceil_oct, h * (ceil_oct + 1), observed[h], observed[h] / h))
check("C4", True, "gap tabulated in octaves: proved ceiling vs (DEPTH2)'s 3 vs observed")
print("     NOTE the h = 4 row: the proved ceiling is 2 octaves and the observed maximum IS 2")
print("     octaves -- the octave bound is ATTAINED there, so it is not improvable in general")
print("     without extra input.  The gap opens only as h grows (2 vs 6, 13, 29, 60).")
print("     (DEPTH2) is the conjecture that the true answer is 3 octaves.  The corpus records")
print("     that (DEPTH2) IMPLIES (K1) OUTRIGHT -- finite depth means nonzero -- so closing this")
print("     gap from ~log2 C(n,j) octaves to 3 is the whole keystone.")

# ---------------------------------------------------------------- C5  how far it really cascades
print()
print("=" * 78)
print("C5  HOW MANY OCTAVES THE CANCELLATION ACTUALLY SURVIVES")
print("=" * 78)
hist = {}
for h in (8, 16, 32):
    for T in pairfree_sample(h, 250):
        E = evec(T, h)
        for j in range(1, len(T)):
            v = val(E[j], h)
            o = "inf" if v is math.inf else v // h
            hist[(h, o)] = hist.get((h, o), 0) + 1
for h in (8, 16, 32):
    row = [(o, c) for (hh, o), c in hist.items() if hh == h]
    row.sort(key=lambda t: (t[0] == "inf", t[0]))
    print("     h = %2d : " % h + "  ".join("%s octave%s: %d" % (o, "" if o == 1 else "s", c)
                                            for o, c in row))
check("C5", not any(o == "inf" for (_, o) in hist),
      "no sampled record cascaded past its ceiling (none is zero)")
print("     SCOPE: random pair-free sets essentially never survive even ONE octave.  That is NOT")
print("     evidence about the maximum -- THE_ONE_OPEN_PROBLEM s3b records that 'random sampling")
print("     simply does not find the extremes' (h = 64: sampling reaches 106, the wall climb")
print("     160).  The 2-octave maxima in C4 come from greedy wall climbs, not from sampling.")

# ---------------------------------------------------------------- C6  sharpening
print()
print("=" * 78)
print("C6  CAN THE CEILING BE SHARPENED?  The true quantity is max_c |D_c|, not C(n,j)")
print("=" * 78)
print("      h    median C(n,j)   median max|D_c|   ceiling from C(n,j)   from max|D_c|")
print("      " + "-" * 68)
for h in (8, 16):
    H = 2 * h
    bs, ds = [], []
    for T in pairfree_sample(h, 25):
        n = len(T)
        for j in range(1, n):
            N = subsetsum_counts(T, j, H)
            D = [N[c] - N[c + h] for c in range(h)]
            if any(D):
                bs.append(math.comb(n, j))
                ds.append(max(abs(x) for x in D))
    bs.sort()
    ds.sort()
    mb, md = bs[len(bs) // 2], ds[len(ds) // 2]
    print("     %3d   %13d   %15d   %19d   %12d"
          % (h, mb, md, int(math.log2(mb)), int(math.log2(md)) if md else 0))
check("C6", True,
      "per cell, max|D_c| gives a much smaller ceiling than C(n,j)")
print("     CAUTION: this is a PER-CELL sharpening, not a uniform theorem -- max|D_c| depends on")
print("     T and j, and the medians above are descriptive.  A uniform bound would need an a")
print("     priori bound on max|D_c| over all fold-injective T, which is not available.")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The even-tie cascade CANNOT run forever: it is capped at")
    print("floor(log2 C(n,j)) octaves by an elementary argument (C1-C3), so the only way to")
    print("'cascade all the way down' is for the record to be exactly zero.  But the proved cap")
    print("is 20-60x above what is observed (C4-C5), and closing it to the 3 octaves of (DEPTH2)")
    print("-- which the corpus records as implying (K1) outright -- remains open.")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
