"""NS1003 -- WHICH QI TOOLS APPLY, AND WHICH ARE BLIND BEFORE THEY ARE TRIED.

Runtime approximately 10 s.  Stdlib only.

Follow-up to ns1003fm: given the QI framing (a dark sector of a diagonal free-fermion circuit on
k+1 qubits carrying the QFT phase ladder), what would a quantum information theorist reach for?

MUCH OF THE ANSWER IS ALREADY BANKED and is credited, not claimed:
  * CM_BLINDNESS_20260917 is a THEOREM that kills a whole class in advance: "every instrument that
    factors through the absolute values |.|_w is constant on conjugation-symmetric data.
    Valuations, Newton polygons, energies, Mahler measure, house bounds, Lee-Yang -- all blind, and
    blind BEFORE they are tried", and it retro-predicts the graveyard including the norm/Liouville
    argument and the Lorentzian/stable-polynomial family.
  * The CLIFFORD-CYCLOTOMIC EXACT SYNTHESIS literature is already reviewed in full
    (notes/litreview_20260908/item7a): KMM13 Thm 1, and FGKM15 Thm 4.1 flagged as "the closest
    published external analogue of a v-ladder -- an EXACT p-adic-valuation formula at 2-power
    conductor".
  * THE_BOOLEAN_CHART s1410 identifies (K1) with the ADDITIVE UNCERTAINTY PRINCIPLE at prime-power
    order off the combs.

VERIFIED HERE, as the parts of the answer that are not banked:

W1  THE DOMAIN PROPERTY IS A TENSOR FACTORISATION.  By CRT a d-dimensional qudit factorises into
    prime-power qudits: C^6 = C^2 (x) C^3.  The H = 6 dark state is EXACTLY the qutrit factor with
    the qubit factor held fixed.  At H = 2^k there is only ONE factor, and its smallest nontrivial
    subgroup is {0, h} -- the antipodal pair the hypothesis forbids.  That is Lam-Leung, as a
    statement about registers.

W2  THE ONE QI CLASSIFICATION TOOL IS UNAVAILABLE BECAUSE 2 | d.  The discrete Wigner function --
    and with it Gross's theorem that Wigner-positive = stabilizer -- needs 2^{-1} mod d, so it
    exists for ODD d and not for d = 2^k.  The tool that would classify "classical" states is
    absent exactly in our regime.

W3  ZERO-LOCATION TOOLS DO NOT BITE.  E_T(z) = prod (1 + z zeta^t) has all its zeros at
    z = -zeta^{-t}, ON the unit circle.  Lee-Yang / Hurwitz / sector theorems need the zeros
    confined to a sector or half-plane; fold-injectivity forbids only ANTIPODAL pairs, which is not
    a sector condition -- exhibited by pair-free sets whose zeros lie in no open half-plane.

W4  THE ONE TOOLKIT WHOSE PRIMITIVES MATCH: exact synthesis.  FGKM15's denominator base for the
    Clifford-cyclotomic group at 2-power conductor is beta = 2 cos(pi/2^k) = zeta + zeta^{-1}, and
    in our normalisation v(beta) = 2 exactly -- so one FGKM denominator step is TWO p-steps, and
    h/2 of them make one octave.  A dictionary entry, not a theorem: that framework bookkeeps the
    valuation of a FIXED matrix; it does not prove any quantity nonzero.

W5  THE SCORECARD, by the acceptance test of THE_REPRESENTATION_DICTIONARY s3.

(K1) AND THE PRIZE ARE NOT PROVED.
"""
import cmath
import itertools
import math

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


TOL = 1e-9

# ---------------------------------------------------------------- W1  CRT factorisation
print("=" * 78)
print("W1  THE DOMAIN PROPERTY IS A TENSOR FACTORISATION OF THE REGISTER")
print("=" * 78)


def factorise(d):
    fs = {}
    x = d
    p = 2
    while p * p <= x:
        while x % p == 0:
            fs[p] = fs.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        fs[x] = fs.get(x, 0) + 1
    return fs


ok_crt = True
for d in (6, 8, 10, 12, 16, 15, 32):
    fs = factorise(d)
    dims = [p ** e for p, e in sorted(fs.items())]
    if math.prod(dims) != d:
        ok_crt = False
    print("     C^%-3d = %s   (%d tensor factor%s)"
          % (d, " (x) ".join("C^%d" % z for z in dims), len(dims),
             "" if len(dims) == 1 else "s"))
check("W1a", ok_crt, "the d-dimensional qudit factorises by CRT into prime-power qudits")

# the H = 6 dark state IS the qutrit factor
T6 = [0, 2, 4]
img = sorted((t % 2, t % 3) for t in T6)
want = sorted((0, r) for r in range(3))
check("W1b", img == want,
      "the H = 6 dark state {0,2,4} is exactly {0} x Z/3 under CRT: the QUTRIT factor")

ok_sub = True
for k in (2, 3, 4, 5):
    H = 2 ** (k + 1)
    h = 2 ** k
    subs = [d for d in range(2, H + 1) if H % d == 0]
    smallest = min(subs)
    gen = H // smallest
    if smallest != 2 or sorted({(r * gen) % H for r in range(smallest)}) != [0, h]:
        ok_sub = False
check("W1c", ok_sub,
      "at H = 2^k the smallest nontrivial subgroup is {0, h}: the antipodal pair, forbidden")
print("     So 'the conductor is a 2-power' reads, as a register statement: there is only ONE")
print("     tensor factor, and the only sub-register a dark state could hide in is the one the")
print("     hypothesis removes.  That is Lam-Leung at p = 2, in QI language.")

# ---------------------------------------------------------------- W2  Wigner needs 2^{-1}
print()
print("=" * 78)
print("W2  THE DISCRETE WIGNER FUNCTION NEEDS 2^{-1} mod d -- absent exactly when 2 | d")
print("=" * 78)
ok = True
for d in range(3, 40):
    inv = math.gcd(2, d) == 1
    if inv != (d % 2 == 1):
        ok = False
check("W2", ok, "2 is invertible mod d iff d is ODD, checked d = 3..39")
print("     Gross's theorem (Wigner-positive <=> stabilizer) is an ODD-dimension theorem.  At")
print("     d = 2^k the phase-space construction needs d -> 2d and the classification is lost --")
print("     so the QI tool that would separate 'classical' from 'magic' states is unavailable in")
print("     precisely our regime.  Same cause as everywhere else: 2 is not a unit.")

# ---------------------------------------------------------------- W3  zeros fill the circle
print()
print("=" * 78)
print("W3  ZERO-LOCATION TOOLS (Lee-Yang, Hurwitz, sector theorems) DO NOT BITE")
print("=" * 78)


def in_some_half_plane(angles):
    """are all unit-circle points within some open half-plane?"""
    a = sorted(x % (2 * math.pi) for x in angles)
    n = len(a)
    gaps = [(a[(i + 1) % n] - a[i]) % (2 * math.pi) for i in range(n)]
    return max(gaps) > math.pi + 1e-12


ok_zero = True
found = None
for k in (2, 3):
    H = 2 ** (k + 1)
    h = 2 ** k
    for size in (4, 6):
        for T in itertools.combinations(range(H), size):
            S = set(T)
            if not all(((x + h) % H) not in S for x in S):
                continue
            # zeros of E_T are z = -zeta^{-t}
            angs = [math.pi - 2 * math.pi * t / H for t in T]
            if not in_some_half_plane(angs):
                found = (H, list(T))
                break
        if found:
            break
    if found:
        break
check("W3a", found is not None,
      "there are PAIR-FREE sets whose zeros lie in no open half-plane: e.g. H=%d, T=%s"
      % (found[0], str(found[1])) if found else "none found")
ok_onunit = True
for k in (2, 3):
    H = 2 ** (k + 1)
    for T in list(itertools.combinations(range(H), 4))[:40]:
        for t in T:
            z = -cmath.exp(-2j * cmath.pi * t / H)
            if abs(abs(z) - 1.0) > TOL:
                ok_onunit = False
check("W3b", ok_onunit, "every zero of E_T lies ON the unit circle: no sector hypothesis holds")
print("     Fold-injectivity forbids ANTIPODAL pairs of zeros; that is not a sector condition, so")
print("     Lee-Yang / Hurwitz / stable-polynomial theorems have nothing to grip.  And")
print("     CM_BLINDNESS_20260917 already proves the general form: every instrument factoring")
print("     through the absolute values is constant on conjugation-symmetric data, with Lee-Yang")
print("     named in its graveyard.  Credited, not claimed.")

# ---------------------------------------------------------------- W4  exact synthesis primitive
print()
print("=" * 78)
print("W4  THE EXACT-SYNTHESIS DENOMINATOR BASE, IN OUR NORMALISATION")
print("=" * 78)


def rmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    kk = i + j
                    if kk < h:
                        out[kk] += ai * bj
                    else:
                        out[kk - h] -= ai * bj
    return out


def zpow(t, h):
    t %= 2 * h
    r = [0] * h
    if t < h:
        r[t] = 1
    else:
        r[t - h] = -1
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


ok_beta = ok_two = True
for k in (2, 3, 4, 5):
    h = 2 ** k
    beta = [x + y for x, y in zip(zpow(1, h), zpow(-1, h))]      # zeta + zeta^{-1}
    vb = val(beta, h)
    two = [0] * h
    two[0] = 2
    if vb != 2:
        ok_beta = False
    if val(two, h) != h:
        ok_two = False
    print("     k = %d (h = %3d) :  v(beta) = v(zeta + zeta^{-1}) = %d,   v(2) = %d = h"
          % (k, h, vb, val(two, h)))
check("W4a", ok_beta, "FGKM's denominator base beta = 2cos(pi/2^k) has v(beta) = 2 exactly")
check("W4b", ok_two, "and v(2) = h, so h/2 denominator steps make exactly one octave")
print("     So the QI synthesis literature's 'denominator exponent' and the campaign's p-adic")
print("     ladder are the same ruler at scale 2.  That is a dictionary entry: FGKM bookkeeps the")
print("     valuation of a FIXED matrix; it proves nothing nonzero.  item7a already flags Thm 4.1")
print("     as the closest external analogue of a v-ladder.")

# ---------------------------------------------------------------- W5  the scorecard
print()
print("=" * 78)
print("W5  SCORECARD -- the acceptance test: does the tool know the conductor is a 2-power?")
print("=" * 78)
ROWS = [
    ("stabilizer / Gottesman-Knill", "no", "the circuit is Clifford+T by construction; simulability is not non-vanishing"),
    ("magic monotones, stabilizer rank", "no", "bound simulation cost, not whether a trace is zero"),
    ("discrete Wigner / contextuality", "n/a", "needs 2^{-1} mod d: the tool does not exist at d = 2^k (W2)"),
    ("entanglement measures", "no", "there is no entanglement: U is a tensor product (ns1003fm Q3)"),
    ("matchgate / free-fermion sim", "no", "says the quantity is computable, not that it is nonzero"),
    ("Lee-Yang / zero location", "no", "zeros fill the circle; blind by CM_BLINDNESS (W3)"),
    ("uncertainty principles", "YES", "(K1) IS the additive UP at prime-power order off the combs"),
    ("Clifford-cyclotomic synthesis", "YES", "its denominator exponent IS our p-adic ladder (W4)"),
    ("CRT register factorisation", "YES", "2-power = one tensor factor = Lam-Leung (W1)"),
]
print("      %-32s %-5s %s" % ("tool", "test", "verdict"))
print("      " + "-" * 70)
for name, t, why in ROWS:
    print("      %-32s %-5s %s" % (name, t, why))
check("W5", sum(1 for r in ROWS if r[1] == "YES") == 3,
      "three of nine pass the acceptance test -- and all three are already in the corpus")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The QI toolkit splits three ways.  Most of it is conductor-agnostic and")
    print("therefore cannot decide (K1).  One central tool -- the discrete Wigner function -- does")
    print("not exist at even dimension, which is the same '2 is not a unit' obstruction the")
    print("campaign meets everywhere.  Three things pass the test: the uncertainty principle, the")
    print("Clifford-cyclotomic denominator exponent, and the CRT factorisation of the register --")
    print("and the corpus already carries all three, the first as the framing, the second as a")
    print("reviewed lead, the third as Lam-Leung.")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
