"""NS1003 -- ROUTE 1 SETTLED: no positive kernel can isolate the middle record.

Runtime approximately 20 s.  Stdlib only.  Every check is an identity or a structural count.

ns1003fi closed with two openings.  Route 1 was: find a measure mu >= 0 with
  INT prod_{t in T} cos(psi + pi t/H) d mu  provably nonzero under the quadrature-free hypothesis.
This harness settles route 1 NEGATIVELY, with two independent obstructions, and salvages the one
piece of positivity that does survive.

P1  THE FREQUENCY PICTURE.  With A = pi sigma(T)/H and z = e^{2 i psi},
        2^n P_T(psi) = e^{-iA} z^{-J} E_T(z),     P_T(psi) = prod_t cos(psi + pi t/H),
    so P_T has Fourier support on EVEN frequencies only, and
        hat P_T(2m) = 2^{-n} e^{-iA} e_{J+m}(T),   |m| <= J.

P2  THE ISOLATING KERNELS EXIST AND CAN BE POSITIVE.  K(psi) = 1 + cos psi is >= 0 and has
    hat K(2m) = delta_{m0}.  So the class of positive isolating kernels is NOT empty.

P3  BUT THEY ALL COMPUTE THE SAME NUMBER.  INT P_T K depends on K only through hat K(2m);
    isolating fixes those; so EVERY isolating kernel -- positive or not -- returns exactly
    M(T), the flat-measure value.  Positivity of the kernel buys nothing.

P4  AND POINTWISE POSITIVITY IS UNAVAILABLE.  For a fixed K >= 0 to force INT P_T K != 0 one
    needs P_T . K >= 0 pointwise.  But P_T has exactly 2n SIMPLE zeros per period, at
    psi = pi/2 - pi t/H (mod pi), distinct because the t are distinct mod H.  So P_T changes
    sign 2n times.  Worse for the route: that count is the SAME for fold-injective and
    non-fold-injective T -- the hypothesis is INVISIBLE to the sign structure.  A positivity
    argument here is hypothesis-blind, and by the acceptance test of THE_REPRESENTATION_DICTIONARY
    a hypothesis-blind instrument cannot prove (K1).

P5  WHAT SURVIVES: ALGEBRAIC POSITIVITY.  (Z/H)^* has no element of order 2 fixing e_J, so the h
    embeddings pair as a <-> -a and
        N_{K/Q}(e_J(T)) = prod_{a mod +-} |sigma_a(e_J(T))|^2   is a NON-NEGATIVE INTEGER.
    So (K1) is not "a number is nonzero" but "a non-negative integer is >= 1".

P6  AND ITS 2-ADIC SHADOW IS THE LUCAS GATE.  v_2(N(e_J)) = v(e_J), so N is ODD exactly when
    C(n,J) is odd -- the first-order gate, recovered.

(K1) AND THE PRIZE ARE NOT PROVED.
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


def galois(a, h, aa):
    """sigma_aa : zeta -> zeta^aa, aa odd."""
    out = zero(h)
    for i, c in enumerate(a):
        if c:
            out = radd(out, rscal(c, zpow(aa * i, h)))
    return out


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
        new = [zero(h) for _ in range(len(E) + 1)]
        for j, c in enumerate(E):
            new[j] = radd(new[j], c)
            new[j + 1] = radd(new[j + 1], rmul(c, z, h))
        E = new
    return E


def embed(a, h, aa=1):
    H = 2 * h
    return sum(c * cmath.exp(2j * cmath.pi * aa * i / H) for i, c in enumerate(a))


def P_T(psi, T, H):
    pr = 1.0
    for t in T:
        pr *= math.cos(psi + math.pi * t / H)
    return pr


CASES = []
for h, sets in ((4, ([0, 1, 2, 3], [0, 2, 5, 7], [1, 2, 3, 6], [0, 1, 5, 6])),
                (8, ([0, 1, 2, 3, 4, 5], [0, 3, 5, 6, 9, 12], [1, 4, 6, 7, 10, 11],
                     [0, 8, 1, 3, 5, 7], [2, 10, 4, 6, 9, 13],
                     [0, 1, 2, 3], [1, 4, 6, 11],
                     [0, 1, 4, 9], [0, 3, 5, 8]))):
    for T in sets:
        CASES.append((h, sorted(t % (2 * h) for t in T)))

STEPS = 120000

# ------------------------------------------------------------------ P1
print("=" * 78)
print("P1  hat P_T(2m) = 2^{-n} e^{-iA} e_{J+m}(T);  ODD frequencies are absent")
print("=" * 78)
ok_even = ok_coef = True
for h, T in CASES:
    n = len(T)
    if n % 2:
        continue
    H = 2 * h
    J = n // 2
    A = math.pi * sum(T) / H
    E = evec(T, h)
    for nu in range(-2 * J - 1, 2 * J + 2):
        acc = 0j
        for q in range(STEPS):
            psi = 2.0 * math.pi * q / STEPS
            acc += P_T(psi, T, H) * cmath.exp(-1j * nu * psi)
        acc /= STEPS
        if nu % 2:
            if abs(acc) > 1e-8:
                ok_even = False
        else:
            m = nu // 2
            want = (2.0 ** -n) * cmath.exp(-1j * A) * embed(E[J + m], h) if abs(m) <= J else 0j
            if abs(acc - want) > 1e-7:
                ok_coef = False
check("P1a", ok_even, "every ODD Fourier coefficient of P_T vanishes")
check("P1b", ok_coef, "hat P_T(2m) = 2^{-n} e^{-iA} e_{J+m}(T) for every |m| <= J")

# ------------------------------------------------------------------ P2 / P3
print()
print("=" * 78)
print("P2-P3  POSITIVE ISOLATING KERNELS EXIST -- AND ALL KERNELS GIVE THE SAME NUMBER")
print("=" * 78)

KERNELS = [
    ("1",                      lambda p: 1.0),
    ("1 + cos psi",            lambda p: 1.0 + math.cos(p)),
    ("1 + cos 3psi",           lambda p: 1.0 + math.cos(3 * p)),
    ("1 + .5cos psi + .5cos5psi",
     lambda p: 1.0 + 0.5 * math.cos(p) + 0.5 * math.cos(5 * p)),
    ("(1+cos psi)(1+cos 3psi)/2 - NOT isolating",
     lambda p: (1.0 + math.cos(p)) * (1.0 + math.cos(3 * p)) / 2.0),
]
ok_pos = True
for name, K in KERNELS:
    for q in range(4000):
        if K(2.0 * math.pi * q / 4000) < -1e-12:
            ok_pos = False
check("P2", ok_pos, "all five test kernels are pointwise >= 0 (the first four are isolating)")

ok_same = True
spread = 0.0
rows = []
for h, T in CASES[:4]:
    n = len(T)
    if n % 2:
        continue
    H = 2 * h
    vals = []
    for name, K in KERNELS:
        acc = 0.0
        for q in range(STEPS):
            psi = 2.0 * math.pi * q / STEPS
            acc += P_T(psi, T, H) * K(psi)
        vals.append(acc / STEPS)
    flat = vals[0]
    if max(abs(v - flat) for v in vals[:4]) > 1e-9:
        ok_same = False
    spread = max(spread, abs(vals[4] - flat))
    rows.append((h, T, vals))
check("P3", ok_same,
      "the four ISOLATING kernels all return M(T) exactly, positive or not: positivity of the"
      " kernel adds no information")
print("     (the fifth kernel, which is positive but NOT isolating, differs by up to %.3e --" % spread)
print("      it mixes in e_{J+-3}, i.e. it stops computing the object we wanted.)")
for h, T, vals in rows[:2]:
    print("     h=%d  T=%-22s  flat %+0.8f   1+cos %+0.8f   1+cos3 %+0.8f"
          % (h, str(T), vals[0], vals[1], vals[2]))

# ------------------------------------------------------------------ P4  sign changes
print()
print("=" * 78)
print("P4  P_T HAS 2n SIMPLE SIGN CHANGES -- AND THE HYPOTHESIS CANNOT SEE THEM")
print("=" * 78)
ok_count = True
ok_blind = True
tally = {}
for h, T in CASES:
    n = len(T)
    H = 2 * h
    STEPS4 = 400000
    first = P_T(1e-7, T, H)
    prev = first
    changes = 0
    for q in range(1, STEPS4 + 1):          # q = STEPS4 closes the period (wrap-around)
        psi = 2.0 * math.pi * q / STEPS4 + 1e-7
        cur = P_T(psi, T, H)
        if prev * cur < 0:
            changes += 1
        prev = cur
    pf = all(((x - y) % H) != h for x in T for y in T)
    if changes != 2 * n:
        ok_count = False
    tally.setdefault((h, n), {}).setdefault(pf, set()).add(changes)
    print("     h=%2d  T=%-22s %s   sign changes = %d   (2n = %d)"
          % (h, str(T), "pair-free " if pf else "HAS A PAIR", changes, 2 * n))
for key, d in tally.items():
    if True in d and False in d and d[True] != d[False]:
        ok_blind = False
check("P4a", ok_count,
      "exactly 2n sign changes per period on every case (the count must be even: closing the"
      " period across the wrap is what makes it so)")
print("     Zeros sit at psi = pi/2 - pi t/H (mod pi), simple and distinct because the t are")
print("     distinct mod H.  Adding an antipodal pair {t, t+h} contributes the phases alpha and")
print("     alpha + pi/2, still two distinct zeros each.")
pairs_compared = sum(1 for d in tally.values() if True in d and False in d)
check("P4b", ok_blind and pairs_compared >= 2,
      "at %d distinct (h, n) with BOTH kinds present, fold-injective and non-fold-injective sets"
      " have the SAME sign-change count: the hypothesis is invisible to the sign structure"
      % pairs_compared)
print("     So no fixed K >= 0 can make P_T.K pointwise non-negative, and any argument that")
print("     worked by sign would work equally for sets the hypothesis excludes -- which is the")
print("     acceptance test of THE_REPRESENTATION_DICTIONARY, failed.")

# ------------------------------------------------------------------ P5  algebraic positivity
print()
print("=" * 78)
print("P5  WHAT SURVIVES:  N_{K/Q}(e_J(T)) IS A NON-NEGATIVE INTEGER")
print("=" * 78)
ok_int = ok_nonneg = ok_pair = True
rows = []
for h, T in CASES:
    n = len(T)
    if n % 2 or h > 8:
        continue
    H = 2 * h
    J = n // 2
    E = evec(T, h)
    N = one(h)
    for aa in range(1, H, 2):
        N = rmul(N, galois(E[J], h, aa), h)
    if any(N[i] for i in range(1, h)):
        ok_int = False
    Nint = N[0]
    if Nint < 0:
        ok_nonneg = False
    # the pairing a <-> -a : no unit of Z/H is its own negative
    if any((2 * aa) % H == 0 for aa in range(1, H, 2)):
        ok_pair = False
    rows.append((h, T, Nint, val(E[J], h)))
check("P5a", ok_int, "the norm is a rational integer (all higher coefficients vanish)")
check("P5b", ok_nonneg, "and it is NON-NEGATIVE on every case")
check("P5c", ok_pair, "no unit a of Z/H satisfies 2a = 0, so the h embeddings pair a <-> -a")
print("     So N = prod over pairs of |sigma_a(e_J)|^2 >= 0, and")
print("     (K1)  <=>  N_{K/Q}(e_J(T)) >= 1  --  a non-negative integer is at least one.")
for h, T, Nint, v in rows[:6]:
    print("       h=%d  T=%-22s  N = %-12d  v(e_J) = %s" % (h, str(T), Nint, v))

# ------------------------------------------------------------------ P6
print()
print("=" * 78)
print("P6  v_2(N(e_J)) = v(e_J):  N is ODD exactly at the Lucas gate")
print("=" * 78)
ok = True
for h, T, Nint, v in rows:
    if Nint == 0:
        continue
    k2 = 0
    x = Nint
    while x % 2 == 0:
        x //= 2
        k2 += 1
    if k2 != v:
        ok = False
check("P6", ok, "v_2(N) = v(e_J) on every case, so N odd <=> C(n,J) odd (Kummer)")

# ------------------------------------------------------------------ verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  ROUTE 1 IS CLOSED.  Positive isolating kernels exist (P2), but every")
    print("isolating kernel returns the flat-measure value (P3), so positivity of the kernel is")
    print("free and empty; and pointwise positivity is unavailable because P_T has 2n simple sign")
    print("changes whose count the hypothesis does not change (P4) -- a sign argument is")
    print("hypothesis-blind and fails the acceptance test.  What survives is ALGEBRAIC positivity")
    print("(P5): N_{K/Q}(e_J(T)) is a non-negative integer, so (K1) reshapes from 'nonzero' to")
    print("'>= 1', with the Lucas gate as its 2-adic shadow (P6).")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
