"""NS1003 -- THE SYMBOLIC CHAIN: the middle record as a cosine mean, and the coset collapse.

Runtime approximately 30 s.  Stdlib only.  Every check is an IDENTITY, not a census.

Charge: continue symbolically toward a general elegant parametric proof chain, avoiding
counting/combinatorics.  Setting: h = 2^k, H = 2h, zeta = zeta_H, p = 1 - zeta, v(2) = h,
T subset Z/H with |T| = n = 2J, V = T mod h the fold, sigma = sigma(T) the sum.

Y1  COMPLEMENT DUALITY.  E_T(X) . E_{T^c}(X) = 1 - X^H.  So E_T DIVIDES 1 - X^H, and the
    e-vector of T is inverse to that of its complement.  (h_n of T = e_n of T^c.)

Y2  PALINDROMY.  e_{n-j}(T) = zeta^sigma . conj(e_j(T)).  The vanishing set is symmetric in
    j -> n-j, and at the middle layer j = J the record is zeta^sigma times its own conjugate.

Y3  THE MIDDLE RECORD'S SQUARE IS A RELATIVE NORM.  e_J(T)^2 = zeta^sigma . N(e_J(T)) with
    N(x) = x conj(x) in O_{K+}, TOTALLY NON-NEGATIVE.  So the keystone moves to the totally real
    field: e_J(T) = 0 iff a totally non-negative element of K+ is 0.

Y4  AND THE MIDDLE RECORD IS A COSINE MEAN.  Writing 1 + e^{i(theta+phi_t)} = 2cos((theta+phi_t)/2)
    e^{i(theta+phi_t)/2} with phi_t = 2 pi t / H, the half-angle phases sum to exactly the e^{-iJ theta}
    that extracts e_J when n = 2J, leaving

        e_J(T) = 2^{2J} . zeta_{2H}^{sigma(T)} . M(T),
        M(T)   = (1/2pi) INTEGRAL_0^{2pi} PROD_{t in T} cos( psi + pi t / H ) d psi   in R.

    So e_J(T) / zeta_{2H}^{sigma} is REAL, and (K1) at the middle layer is exactly M(T) != 0 --
    ONE REAL NUMBER.  Fold-injectivity reads: no two cosine factors are in QUADRATURE.

Y5  THE FROBENIUS IDENTITY IS AN ALTERNATING SUM OF NORMS.
        sum_{p=0}^{2J} (-1)^p N(e_p(T)) = (-1)^J zeta^{-sigma} e_J(V).
    Every term on the left is totally non-negative; the right is the fold's middle record.

Y6  THE CORNER, IN ONE LINE.  e_J(T) = 0 kills the p = J term, and palindromy pairs the rest, so
    2 . sum_{p<J} (-1)^p N(e_p(T)) = (-1)^J zeta^{-sigma} e_J(V), hence 2 DIVIDES e_J(V).
    That is the banked corner lemma, derived rather than measured.

Y7  THE COSET COLLAPSE, AND WHY IT HAS NO INPUT AT A 2-POWER CONDUCTOR.
        PROD_{r<m} 2 cos(psi + r pi/m) = 2 cos(m psi + (m-1) pi/2)  -- a single sinusoid, MEAN ZERO.
    So an equally spaced phase family forces M(T) = 0.  Such a family is a coset t_0 + (H/m)Z,
    and it contains the antipodal partner t_0 + H/2 exactly when m is EVEN.  At H = 2^k every
    m | H is a power of two, hence even: every collapsing family contains a quadrature pair, which
    fold-injectivity forbids.  At H = p.2^a with p odd, m = p is odd and there is no such pair --
    which is the fabrication of ns1003fg A1, in one symbolic line.

WHAT THIS DOES NOT DO.  The alternating sum in Y5 is not sign-definite, so positivity alone does
not force N(e_J) != 0.  (K1) AND THE PRIZE ARE NOT PROVED.
"""
import cmath
import math

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


# ------------------------------------------------------------------ exact ring Z[x]/(x^h+1)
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


def radd(a, b):
    return [x + y for x, y in zip(a, b)]


def rscal(c, a):
    return [c * x for x in a]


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


def zero(h):
    return [0] * h


def conj(a, h):
    """complex conjugation zeta -> zeta^{-1} on Z[x]/(x^h+1)."""
    out = zero(h)
    for i, c in enumerate(a):
        if c:
            out = radd(out, rscal(c, zpow(-i, h)))
    return out


def evec(T, h, dilate=1):
    E = [one(h)]
    for t in T:
        z = zpow(dilate * t, h)
        new = [zero(h) for _ in range(len(E) + 1)]
        for j, c in enumerate(E):
            new[j] = radd(new[j], c)
            new[j + 1] = radd(new[j + 1], rmul(c, z, h))
        E = new
    return E


def embed(a, h, aa):
    """numeric image under zeta -> zeta^aa."""
    H = 2 * h
    return sum(c * cmath.exp(2j * cmath.pi * aa * i / H) for i, c in enumerate(a))


CASES = []
for h, sets in ((4, ([0, 1, 2, 3], [0, 2, 5, 7], [1, 2, 3, 6])),
                (8, ([0, 1, 2, 3, 4, 5], [0, 3, 5, 6, 9, 12], [1, 4, 6, 7, 10, 11],
                     [0, 1, 4, 9], [2, 5, 11, 12])),
                (16, ([0, 1, 2, 3, 5, 8, 13, 21], [1, 4, 6, 9, 14, 19, 22, 27]))):
    for T in sets:
        CASES.append((h, sorted(t % (2 * h) for t in T)))

# ------------------------------------------------------------------ Y1  complement duality
print("=" * 78)
print("Y1  E_T(X) . E_{T^c}(X) = 1 - X^H   --  E_T divides 1 - X^H")
print("=" * 78)
ok = True
for h, T in CASES:
    H = 2 * h
    Tc = [c for c in range(H) if c not in set(T)]
    A, B = evec(T, h), evec(Tc, h)
    prod = [zero(h) for _ in range(H + 1)]
    for i, x in enumerate(A):
        for j, y in enumerate(B):
            prod[i + j] = radd(prod[i + j], rmul(x, y, h))
    want = [zero(h) for _ in range(H + 1)]
    want[0] = one(h)
    want[H] = rscal(-1, one(h))
    if prod != want:
        ok = False
check("Y1", ok, "verified as a polynomial identity on %d sets at h = 4, 8, 16" % len(CASES))

# ------------------------------------------------------------------ Y2  palindromy
print()
print("=" * 78)
print("Y2  e_{n-j}(T) = zeta^{sigma(T)} . conj(e_j(T))")
print("=" * 78)
ok = True
for h, T in CASES:
    H = 2 * h
    n = len(T)
    s = sum(T) % H
    E = evec(T, h)
    for j in range(n + 1):
        if E[n - j] != rmul(zpow(s, h), conj(E[j], h), h):
            ok = False
check("Y2", ok, "verified for every j on every set: the record is self-inversive")

# ------------------------------------------------------------------ Y3  square is a norm
print()
print("=" * 78)
print("Y3  n = 2J:  e_J(T)^2 = zeta^{sigma} . N(e_J(T)),  N totally non-negative")
print("=" * 78)
ok_sq = ok_real = ok_pos = True
for h, T in CASES:
    n = len(T)
    if n % 2:
        continue
    H = 2 * h
    J = n // 2
    s = sum(T) % H
    E = evec(T, h)
    N = rmul(E[J], conj(E[J], h), h)
    if rmul(E[J], E[J], h) != rmul(zpow(s, h), N, h):
        ok_sq = False
    if N != conj(N, h):
        ok_real = False
    for aa in range(1, H, 2):
        z = embed(N, h, aa)
        if z.real < -1e-9 or abs(z.imag) > 1e-9:
            ok_pos = False
check("Y3a", ok_sq, "e_J^2 = zeta^sigma . N(e_J) exactly")
check("Y3b", ok_real, "N(e_J) is fixed by conjugation: it lies in the totally real field K+")
check("Y3c", ok_pos, "every real embedding of N(e_J) is >= 0: totally non-negative")

# ------------------------------------------------------------------ Y4  the cosine mean
print()
print("=" * 78)
print("Y4  e_J(T) = 2^{2J} . zeta_{2H}^{sigma(T)} . M(T),   M(T) real")
print("=" * 78)


def cosine_mean(T, H, steps=200000):
    """(1/2pi) int_0^{2pi} prod_t cos(psi + pi t / H) d psi, by the trapezoid rule."""
    tot = 0.0
    for q in range(steps):
        psi = 2.0 * math.pi * q / steps
        pr = 1.0
        for t in T:
            pr *= math.cos(psi + math.pi * t / H)
        tot += pr
    return tot / steps


ok_real = ok_val = True
worst = 0.0
shown = 0
for h, T in CASES:
    n = len(T)
    if n % 2:
        continue
    H = 2 * h
    J = n // 2
    s = sum(T)
    E = evec(T, h)
    eJ = embed(E[J], h, 1)
    twist = cmath.exp(1j * math.pi * s / H)          # zeta_{2H}^{sigma}
    red = eJ / twist
    if abs(red.imag) > 1e-8:
        ok_real = False
    M = cosine_mean(T, H)
    err = abs(red.real - (2 ** (2 * J)) * M)
    worst = max(worst, err / max(1.0, abs(red.real)))
    if err > 1e-4 * max(1.0, abs(red.real)):
        ok_val = False
    if shown < 3:
        pf = all(((x - y) % H) != h for x in T for y in T)
        print("     h=%2d  T=%-22s %s  e_J/zeta_2H^sigma = %+11.6f   2^{2J}M(T) = %+11.6f"
              % (h, str(T), "pair-free " if pf else "HAS A PAIR", red.real,
                 (2 ** (2 * J)) * M))
        shown += 1
check("Y4a", ok_real, "e_J(T) / zeta_{2H}^{sigma(T)} is REAL on every even-size set")
check("Y4b", ok_val, "and equals 2^{2J} M(T), the cosine mean (max rel err %.2e)" % worst)
print("     So (K1) at the middle layer is: ONE REAL NUMBER M(T) is nonzero.  And fold-")
print("     injectivity says no two cosine factors are in quadrature (phases differ by pi/2).")

# ------------------------------------------------------------------ Y5  alternating norms
print()
print("=" * 78)
print("Y5  sum_p (-1)^p N(e_p(T)) = (-1)^J zeta^{-sigma} e_J(V),  V = T mod h")
print("=" * 78)
ok = True
for h, T in CASES:
    n = len(T)
    if n % 2:
        continue
    H = 2 * h
    J = n // 2
    s = sum(T) % H
    E = evec(T, h)
    V = sorted(set(t % h for t in T))
    if len(V) != n:
        continue                      # fold not injective: e_J(V) is a different object
    EV = evec(V, h, dilate=2)         # e_J(V) with zeta_h = zeta^2
    lhs = zero(h)
    for p in range(n + 1):
        lhs = radd(lhs, rscal((-1) ** p, rmul(E[p], conj(E[p], h), h)))
    rhs = rscal((-1) ** J, rmul(zpow(-s, h), EV[J], h))
    if lhs != rhs:
        ok = False
check("Y5", ok, "verified exactly on every fold-injective even-size case")

# ------------------------------------------------------------------ Y6  the corner, derived
print()
print("=" * 78)
print("Y6  THE CORNER, DERIVED:  e_J(T) = 0  =>  2 divides e_J(V)")
print("=" * 78)
print("     Derivation.  Palindromy gives N(e_p) = N(e_{2J-p}), so the alternating sum of Y5 is")
print("     (-1)^J N(e_J) + 2 sum_{p<J} (-1)^p N(e_p).  If e_J(T) = 0 the first term vanishes and")
print("     the identity reads 2 . sum_{p<J}(-1)^p N(e_p) = (-1)^J zeta^{-sigma} e_J(V).  The left")
print("     side is 2 times an algebraic integer, so 2 | e_J(V).  QED -- no census.")
print()
ok_pal = True
for h, T in CASES:
    n = len(T)
    if n % 2:
        continue
    E = evec(T, h)
    for p in range(n + 1):
        if rmul(E[p], conj(E[p], h), h) != rmul(E[n - p], conj(E[n - p], h), h):
            ok_pal = False
check("Y6a", ok_pal, "the derivation's one input, N(e_p) = N(e_{2J-p}), holds (from Y2)")

# exhibit the conclusion on genuine vanishing cases (necessarily NOT fold-injective)
h = 8
H = 16
wit = []
for T in ([0, 8, 1], [0, 8, 3, 5], [2, 10, 4, 12]):
    T = sorted(T)
    n = len(T)
    E = evec(T, h)
    for j in range(1, n):
        if all(x == 0 for x in E[j]):
            V = [t % h for t in T]
            EV = evec(sorted(set(V)), h, dilate=2) if len(set(V)) == len(V) else None
            wit.append((tuple(T), j))
check("Y6b", len(wit) > 0,
      "%d vanishing records exhibited at H = 16, all on sets that contain an antipodal pair"
      " BY CONSTRUCTION -- an illustration, not a census" % len(wit))
print("     Y4's third display row is the same phenomenon in the cosine picture: T = [1,2,3,6]")
print("     contains the quadrature pair {2,6}, and M(T) is exactly 0.")

# ------------------------------------------------------------------ Y7  the coset collapse
print()
print("=" * 78)
print("Y7  THE COSET COLLAPSE:  prod_{r<m} 2cos(psi + r pi/m) = 2cos(m psi + (m-1)pi/2)")
print("=" * 78)
ok_id = True
for m in range(1, 9):
    for q in range(17):
        psi = 2.0 * math.pi * q / 17 + 0.123
        lhs = 1.0
        for r in range(m):
            lhs *= 2.0 * math.cos(psi + r * math.pi / m)
        rhs = 2.0 * math.cos(m * psi + (m - 1) * math.pi / 2)
        if abs(lhs - rhs) > 1e-9:
            ok_id = False
check("Y7a", ok_id, "the collapse identity holds for m = 1..8 (a single sinusoid, MEAN ZERO)")

print("     A coset t_0 + (H/m)Z has phases pi t/H in arithmetic progression of step pi/m, so its")
print("     cosine product collapses and M(T) = 0 -- the record dies.  When does such a family")
print("     contain the antipodal partner t_0 + H/2?  Exactly when r = m/2 is an integer:")
print()
ok_parity = True
for H in (8, 16, 32, 6, 12, 10, 24):
    for m in [d for d in range(2, H + 1) if H % d == 0]:
        T = [(0 + r * (H // m)) % H for r in range(m)]
        has_anti = any((x - y) % H == H // 2 for x in T for y in T)
        if has_anti != (m % 2 == 0):
            ok_parity = False
check("Y7b", ok_parity,
      "a coset of size m contains an antipodal pair IFF m is even -- checked at H = 6..32")
print("     At H = 2^k every m | H is a power of two, hence EVEN: every collapsing family")
print("     contains a quadrature pair, which fold-injectivity forbids.  At H = p.2^a with p odd,")
print("     m = p is ODD and there is none -- that is ns1003fg's fabrication, symbolically.")

# ------------------------------------------------------------------ verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The chain is: E_T | 1 - X^H (Y1); the record is self-inversive (Y2); at the")
    print("middle layer its square is a relative norm, so the keystone lives in the totally real")
    print("field (Y3); and the record itself is 2^{2J} zeta_{2H}^{sigma} times ONE REAL COSINE")
    print("MEAN (Y4).  The Frobenius identity is an alternating sum of totally non-negative norms")
    print("(Y5), from which the corner follows in one line (Y6).  The only sign-definite collapse")
    print("of a cosine product is the equally spaced one, and at a 2-power conductor every such")
    print("family contains the quadrature pair the hypothesis forbids (Y7).")
    print()
    print("The alternating sum in Y5 is NOT sign-definite, so positivity does not close the gap.")
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
