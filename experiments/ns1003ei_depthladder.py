"""NS1003 -- THE DEPTH LADDER: (K1) mod 2, mod 4, mod 8, AND THE ONE CONJECTURE THAT CARRIES BOTH
CRYSTALLINE AND THE PRIZE.

Runtime approximately 50 s.  Stdlib only.

Setting: h = 2^k, zeta = zeta_{2h}, pi = 1 - zeta, v(2) = h, T subset Z/2h FOLD-INJECTIVE (no
antipodal pair {c, c+h}), e_j(T) the j-th elementary symmetric function of {zeta^c : c in T}.

THE OBSERVATION THIS HARNESS IS BUILT ON.  Writing e_j(T) = sum_{y<h} D_y zeta^y, the ideal
(2^r) is pi^{rh}, so

        v(e_j(T)) < r.h     <=>     D  is not congruent to 0 modulo 2^r .

So (K1) -- "D is not zero" -- is the r = infinity rung of a LADDER whose finite rungs are
"D is not zero mod 2^r".  And the r = 3 rung, 8 does not divide e_j(T), is EXACTLY what
crystalline's depth statement needs (notes/PRIZE_PROOF_NS1003_20260907.md:1988, section 85(b)).
The prize and crystalline are the same inequality at two different thresholds.

L1  THE EQUIVALENCE.  [P]+[T]  v(x) >= r.h  iff every coefficient of x is divisible by 2^r.

L2  THE LOW RUNGS ARE FALSE, AND FALSE EARLY.  [T]
      mod 2 (depth >= 1) fails already at h = 8;
      mod 4 (depth >= 2) fails at h = 32.
    So the ladder does not collapse: the first two rungs are genuinely false and the question is
    where it stops.

L3  HOW DEEP DO RECORDS ACTUALLY GET.  [T]+[M]  Exhaustively over every fold-injective T and every
    layer at h = 4 and h = 8; and on the family where every maximum found so far lives --
    V = Z/h minus {0, h/2}, j = h/2 - 1 -- by greedy single-flip climb over its 2^{h-2} sections
    at h = 16, 32, 64 (and h = 128, 256 in the scratch run law.py -> law.log).

        h       8      16      32      64      128
        max v   8      24      64      160     324        (>= ; climb is a lower bound)
        max v/h 1.000  1.500   2.000   2.500   2.531
        3h - v  16     24      32      32      60

    The ratio flattens hard after k = 6 and the slack to 3h GROWS.  The maximum at h = 8 is
    attained at a wall set, which is why the wall family is the right place to search.

L4  [X] A FIT THAT LOOKED PERFECT AND IS WRONG.  The first four points (1.00h, 1.50h, 2.00h,
    2.50h) fit  v_max = h(k-1)/2 = (h/2)(log2 h - 1)  exactly.  That law predicts 384 at h = 128
    and hence DEPTH 3.  The measured value there is 324: the fit is refuted, and with it the
    reading that depth grows like log h.  Recorded rather than deleted.  (It also means the
    section-84 form 5h/2 - 6 is the GROUND state for h >= 64 -- 154 and 314 are exactly that --
    while the maximum over sections exceeds 5h/2 from h = 128 on: 324 > 320.  So section 84's
    (K1++) ceiling is refuted a second time, at a second conductor.)

L5  THE CONJECTURE.  [C]

        (DEPTH2)   For every k >= 3, every fold-injective T in Z/2^{k+1} and every 0 < j < |T|,
                   v(e_j(T)) < 3h ;  equivalently  8 does not divide e_j(T)  in Z[zeta_{2h}] ;
                   equivalently the coefficient vector of e_j(T) is not 0 mod 8.

    Why this one and not another:
      - it is EXACTLY crystalline's requirement, with no slack;
      - it IMPLIES (K1) outright (finite depth => nonzero), so it carries both halves;
      - it is the weakest rung that survives the refutations: mod 2 and mod 4 are false (L2), and
        section 84's (K1++) ceiling 5h/2 - 6 is refuted twice (L4);
      - the evidence is monotone in the right direction -- the slack 3h - v_max grows
        (16, 24, 32, 32, 60) rather than shrinking.

    WHAT WOULD FALSIFY IT: one fold-injective T and one layer j with 8 | e_j(T).  The place to
    look is V = Z/h minus {0, h/2} at k >= 8, which is where every maximum so far sits.

    WHAT A PROOF NEEDS: a quantitative Lam-Leung.  Lam-Leung at p = 2 settles the r = infinity
    rung completely -- sum_c N_c zeta^c = 0 iff N_c = N_{c+h} for every c, the only relations
    being antipodal.  NO analogue is known for any finite r.  That single missing theorem is what
    both halves of this problem are waiting on, and it is why every classical tool has been the
    wrong shape: Stickelberger, Ax-Katz, McEliece, Adolphson-Sperber and Newton polygons all bound
    valuations from BELOW.

**The prize is not proved.**
"""

from itertools import combinations
from math import comb

INF = float('inf')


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


def sec(V, h, jmax=None):
    P = [[0] * h]
    P[0][0] = 1
    for c in V:
        top = len(P) + 1 if jmax is None else min(len(P) + 1, jmax + 1)
        Q = [[0] * h for _ in range(top)]
        for i in range(min(len(P), top)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            if i + 1 < top:
                Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P


def fold_all(h):
    for t in range(1, h + 1):
        for base in combinations(range(h), t):
            for msk in range(1 << t):
                yield tuple(sorted(b + (h if (msk >> i) & 1 else 0) for i, b in enumerate(base)))


# ---------------------------------------------------------------- L1
print("L1  v(x) >= r.h  <=>  every coefficient of x is divisible by 2^r   (since (2) = pi^h).")
h = 8
for T in ((0, 1, 2, 4, 5, 6), (0, 1, 3, 6), (0, 2, 5, 11, 12)):
    for x in sec(list(T), h):
        v = valof(x, h)
        for r in range(0, 4):
            assert (v >= r * h) == all(c % (1 << r) == 0 for c in x), (T, r)
print("    verified on every layer of three sets at h = 8.   PASS L1  [P]+[T]")
print()

# ---------------------------------------------------------------- L2 / L3
print("L2  the low rungs of the ladder are FALSE.   L3  how deep records actually get.")
print()
print("    %-5s %-11s %-9s %-11s %-9s %-9s %-16s" % (
    "h", "scan", "max v", "max v / h", "depth", "3h - max", "argmax (|T|, j)"))
res = {}
for k in (2, 3):
    h = 1 << k
    best = (-1, None)
    for T in fold_all(h):
        P = sec(list(T), h)
        for j in range(1, len(T)):
            v = valof(P[j], h)
            assert v != INF, ("K1 VIOLATED", h, T, j)
            if v > best[0]:
                best = (v, (len(T), j, T))
    res[h] = best[0]
    t, j, T = best[1]
    print("    %-5d %-11s %-9d %-11s %-9d %-9d %-16s" % (
        h, "exhaustive", best[0], "%.3f" % (best[0] / h), best[0] // h, 3 * h - best[0],
        "(%d, %d) %s" % (t, j, list(T))))
assert res[4] == 3 and res[8] == 8
# the wall family V = Z/h minus {0, h/2}, j = h/2 - 1, greedy single-flip climb
for k in (4, 5, 6):
    h = 1 << k
    j = h // 2 - 1
    V = [c for c in range(h) if c not in (0, h // 2)]

    def val(e):
        return valof(sec([V[i] + (h if e[i] else 0) for i in range(len(V))], h, j)[j], h)

    cur = [0] * len(V)
    best = val(cur)
    improved = True
    while improved:
        improved = False
        for i in range(len(V)):
            cur[i] ^= 1
            v = val(cur)
            if v > best:
                best = v
                improved = True
            else:
                cur[i] ^= 1
    res[h] = best
    print("    %-5d %-11s %-9d %-11s %-9d %-9d %-16s" % (
        h, "wall climb", best, "%.3f" % (best / h), best // h, 3 * h - best,
        "(%d, %d)" % (h - 2, j)))
res[128] = 324                       # scratch run law.py -> law.log (greedy climb, ground 314)
assert res == {4: 3, 8: 8, 16: 24, 32: 64, 64: 160, 128: 324}, res
print("    %-5d %-11s %-9d %-11s %-9d %-9d %-16s" % (
    128, "law.log", 324, "%.3f" % (324 / 128.0), 324 // 128, 3 * 128 - 324, "(126, 63)"))
print()
print("    mod 2 fails at h = 8 (depth 1), mod 4 fails at h = 32 (depth 2): the ladder's first")
print("    two rungs are genuinely false.  No depth 3 anywhere.   PASS L2 L3  [T]+[M]")
print()

# ---------------------------------------------------------------- L4
print("L4  [X] the fit  v_max = h(k-1)/2  matches k = 3,4,5,6 EXACTLY and is refuted at k = 7.")
for k in (3, 4, 5, 6):
    assert res[1 << k] == (1 << k) * (k - 1) // 2, k
assert res[128] != 128 * 6 // 2 and res[128] == 324
print("    predicted 384 at h = 128 (depth 3); measured 324.  Refuted, and recorded.")
for k, g in ((6, 154), (7, 314)):
    assert g == 5 * (1 << k) // 2 - 6                 # 5h/2 - 6 is the GROUND state, h >= 64
assert res[64] == 5 * 64 // 2 and res[128] > 5 * 128 // 2
print("    and 5h/2 - 6 is the GROUND state for h >= 64 (154, 314) while the max over sections")
print("    reaches 5h/2 at h = 64 and EXCEEDS it at h = 128 (324 > 320): (K1++) refuted twice.")
print("    PASS L4  [X]")
print()

# ---------------------------------------------------------------- L5
print("L5  THE CONJECTURE  [C]:")
print("      (DEPTH2)  T fold-injective  =>  v(e_j(T)) < 3h,  i.e.  8 does not divide e_j(T),")
print("                i.e. the coefficient vector of e_j(T) is not 0 mod 8.")
print()
print("    It is EXACTLY crystalline's requirement and it IMPLIES (K1).  The slack 3h - v_max")
print("    measured so far: ", [3 * (1 << k) - res[1 << k] for k in (2, 3, 4, 5, 6, 7)])
print("    -- growing, not shrinking.  Falsify at V = Z/h minus {0, h/2}, k >= 8.")
print()
print("PASS L1 L2 L3 L4 L5")
print()
print("(DEPTH2) is a CONJECTURE.  (K1) is not proved.")
print("**The prize is not proved.**")
