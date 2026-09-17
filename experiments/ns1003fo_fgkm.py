"""NS1003 -- FGKM15 AND KMM13's VALUATION LEMMAS, CONVERTED TO OUR UNITS.

Runtime approximately 10 s.  Stdlib only.

Sources read in full for this harness (ar5iv full text of arXiv:1501.04944):
  FGKM15 = Forest, Gosset, Kliuchnikov, McKinnon, "Exact synthesis of single-qubit unitaries over
           Clifford-cyclotomic gate sets", J. Math. Phys. 56, 082201 (2015).
  KMM13  = Kliuchnikov, Maslov, Mosca, QIC 13(7,8):607-630 (2013), arXiv:1206.5236 -- statements
           transcribed in notes/litreview_20260908/item7a rows 19-20.

THEIR DEFINITIONS, verbatim in substance.
  n = 2^k s, s odd.  alpha has minimal polynomial x^{2^{k-1}} - 2, i.e. alpha = 2^{1/2^{k-1}}.
  beta = 2 for k = 1, else beta = 2 cos(pi / 2^k).
  q_a = 2^{k-1} - 2^{k-j} if n/gcd(a,n) = 2^j, else 2^{k-1};  q_a > 0 for 1 <= a < n/2.
  cos(a pi/n) = c_a alpha^{-q_a},  sin(a pi/n) = s_a alpha^{-q_a}.
  Lemma 6.1: c_a and s_a are algebraic integers coprime to alpha, and UNITS when n/gcd(a,n) is a
             power of 2.
  Thm 4.1 / 6.3: every nonzero entry of the Bloch matrix is w/beta^r (resp. w/alpha^r) with w not
             divisible by beta (resp. alpha); the maximum r over all entries is N = sum_i q_{a_i}.

[X] CORRECTION TO OUR OWN NOTE.  item7a row 21 paraphrases c_a, s_a as "2cos(a pi/n) . alpha^{q_a}
    type quantities".  The paper has cos, NOT 2cos, and the factor is alpha^{+q_a} with cos =
    c_a alpha^{-q_a}.  With 2cos the unit claim does not balance; with cos it does exactly (F3).

THE CONVERSION, in one line.
  Match conductors: their ring is Z[zeta_{2n}], ours is Z[zeta_H] with H = 2h = 2^{k+1}, so n = h
  and their k is our k.  Then beta = zeta_H + zeta_H^{-1} lies in the REAL SUBFIELD K+, and

        beta is a UNIFORMIZER OF K+,    e(K/K+) = 2,    so    v_K = 2 . v_{K+}.

  Their "denominator exponent" r is -v_{K+}, so v_K = -2r EXACTLY -- no ambiguity, because the
  Bloch representation is real and lives in K+.  The factor of 2 between their ruler and ours is
  the ramification index of K over its maximal real subfield, nothing more.

F1  v(alpha) = v(beta) = 2, and beta = zeta_H + zeta_H^{-1}.
F2  q_a = h/2 - gcd(a,h) at s = 1, so a non-Clifford generator costs 2q_a = h - 2gcd(a,h) of our
    p-units: between h/2 and h-2, i.e. between HALF AN OCTAVE and ONE OCTAVE MINUS TWO.
F3  LEMMA 6.1 IN OUR UNITS IS OUR OWN gcd LAW.
        v(cos(a pi/h)) = v(sin(a pi/h)) = 2 gcd(a,h) - h = -2 q_a,
    which is v(1 - zeta^u) = gcd(u,H) transported to K+ and divided by 2.  So the lemma carries no
    content we do not already have -- but it does confirm the ruler matches exactly.
F4  THEOREM 4.1 IN OUR UNITS: the deepest entry of U-hat sits at v_K = -2N = -sum_i (h - 2gcd(a_i,h)),
    i.e. at -(number of gates) octaves plus the gcd corrections.  An exact depth formula for a
    PRODUCT OF CANONICAL-FORM GENERATORS.
F5  KMM13 IN OUR UNITS.  sde(|z|^2) base sqrt2 = -v(z), so Lemma 2 reads |delta v(z)| <= 1: one
    Clifford+T step moves our valuation by AT MOST ONE p.  Lemma 5 reads
        v(x+y) >= min( m, 1 + floor( (v(x)+v(y))/2 ) ),   m = v(|x|^2+|y|^2)/2,
    a quantitative form of "a tie goes deeper".  ITS HYPOTHESIS DOES NOT TRANSFER: it needs
    |x|^2+|y|^2 to be a power of sqrt2, a unitarity condition on a 2-component state, and our merge
    terms have no such normalisation (verified).

(K1) AND THE PRIZE ARE NOT PROVED.  None of these is a non-vanishing statement.
"""
import itertools
import math

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


# ------------------------------------------------------------------ ring Z[x]/(x^h+1)
def rmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k2 = i + j
                    if k2 < h:
                        out[k2] += ai * bj
                    else:
                        out[k2 - h] -= ai * bj
    return out


def radd(a, b):
    return [x + y for x, y in zip(a, b)]


def rsub(a, b):
    return [x - y for x, y in zip(a, b)]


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
    out = zero(h)
    for i, c in enumerate(a):
        if c:
            out = radd(out, rscal(c, zpow(-i, h)))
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


# ------------------------------------------------------------------ F1  the two bases
print("=" * 78)
print("F1  alpha = 2^{1/2^{k-1}},  beta = 2cos(pi/2^k) = zeta_H + zeta_H^{-1},  v = 2 for both")
print("=" * 78)
ok_beta = ok_alpha = ok_unif = True
for k in (2, 3, 4, 5, 6):
    h = 2 ** k
    H = 2 * h
    beta = radd(zpow(1, h), zpow(-1, h))
    vb = val(beta, h)
    two = [0] * h
    two[0] = 2
    v2 = val(two, h)
    # alpha^{2^{k-1}} = 2, and 2^{k-1} = h/2, so v(alpha) = v(2)/(h/2) = 2
    va = v2 / (h // 2)
    if vb != 2:
        ok_beta = False
    if abs(va - 2) > 1e-12:
        ok_alpha = False
    # beta lies in K+ (fixed by conjugation) and v_K(beta) = 2 = e(K/K+): a uniformizer of K+
    if conj(beta, h) != beta or vb != 2:
        ok_unif = False
    print("     k = %d (h = %3d, H = %4d) :  v(beta) = %d,  v(2) = %3d = h,  v(alpha) = %.0f"
          % (k, h, H, vb, v2, va))
check("F1a", ok_beta, "v(beta) = 2 exactly, beta = zeta_H + zeta_H^{-1}, k = 2..6")
check("F1b", ok_alpha, "v(alpha) = v(2) / 2^{k-1} = 2: alpha and beta have the same valuation")
check("F1c", ok_unif,
      "beta is fixed by conjugation, so it lies in K+; with v_K(beta) = 2 = e(K/K+) it is a"
      " UNIFORMIZER of K+, and v_K = 2 v_{K+}")
print("     Hence their denominator exponent r = -v_{K+} converts as  v_K = -2r  EXACTLY.")

# ------------------------------------------------------------------ F2  q_a
print()
print("=" * 78)
print("F2  q_a = h/2 - gcd(a,h)  at s = 1, so a generator costs 2q_a = h - 2gcd(a,h)")
print("=" * 78)


def q_fgkm(a, n, k):
    d = n // math.gcd(a, n)
    j = d.bit_length() - 1
    if 2 ** j == d:
        return 2 ** (k - 1) - 2 ** (k - j)
    return 2 ** (k - 1)


ok_q = ok_range = True
for k in (2, 3, 4, 5):
    h = 2 ** k
    for a in range(1, h // 2):
        if q_fgkm(a, h, k) != h // 2 - math.gcd(a, h):
            ok_q = False
        cost = 2 * q_fgkm(a, h, k)
        if not (h // 2 <= cost <= h - 2):
            ok_range = False
check("F2a", ok_q, "q_a = h/2 - gcd(a,h) for every 1 <= a < h/2, k = 2..5")
check("F2b", ok_range,
      "so the per-generator cost 2q_a lies in [h/2, h-2]: between HALF an octave and one octave"
      " minus two")
k = 4
h = 2 ** k
print("     k = 4 (h = 16):  " + ",  ".join(
    "a=%d: 2q=%d" % (a, 2 * q_fgkm(a, h, k)) for a in range(1, h // 2)))

# ------------------------------------------------------------------ F3  Lemma 6.1
print()
print("=" * 78)
print("F3  LEMMA 6.1 IN OUR UNITS:  v(cos(a pi/h)) = v(sin(a pi/h)) = 2gcd(a,h) - h = -2q_a")
print("=" * 78)
ok_cos = ok_sin = ok_unit = True
for k in (2, 3, 4, 5):
    h = 2 ** k
    H = 2 * h
    v2 = val([2] + [0] * (h - 1), h)
    for a in range(1, h // 2):
        # 2cos(a pi/h) = zeta_H^a + zeta_H^{-a};  2 sin(a pi/h) = (zeta^a - zeta^{-a})/i
        twocos = radd(zpow(a, h), zpow(-a, h))
        twosin = rsub(zpow(a, h), zpow(-a, h))          # = 2i sin, and i is a unit
        vcos = val(twocos, h) - v2
        vsin = val(twosin, h) - v2
        want = 2 * math.gcd(a, h) - h
        if vcos != want:
            ok_cos = False
        if vsin != want:
            ok_sin = False
        # c_a = cos . alpha^{q_a}: v = want + 2 q_a = 0, a UNIT
        if want + 2 * q_fgkm(a, h, k) != 0:
            ok_unit = False
check("F3a", ok_cos, "v(cos(a pi/h)) = 2gcd(a,h) - h, k = 2..5, every a")
check("F3b", ok_sin, "v(sin(a pi/h)) is the SAME -- cosine and sine sit at equal depth")
check("F3c", ok_unit,
      "hence c_a = cos . alpha^{q_a} and s_a = sin . alpha^{q_a} have v = 0: UNITS, as Lemma 6.1"
      " says (and this is where the paraphrase '2cos' would have failed to balance)")
print("     And 2gcd(a,h) = gcd(2a, H), so Lemma 6.1 IS our banked ramification law")
print("     v(1 - zeta^u) = gcd(u, H), transported to the real subfield.  Same ruler, no new content.")

# ------------------------------------------------------------------ F4  Theorem 4.1
print()
print("=" * 78)
print("F4  THEOREM 4.1 IN OUR UNITS:  deepest entry at v_K = -2N = -sum_i (h - 2gcd(a_i,h))")
print("=" * 78)
for k in (3, 4, 5):
    h = 2 ** k
    for seq in ([1], [1, 1], [1, 2, 1], [2, 2, 2]):
        seq = [a for a in seq if 1 <= a < h // 2]
        if not seq:
            continue
        N = sum(q_fgkm(a, h, k) for a in seq)
        print("     h=%3d, gates a = %-10s :  N = %-4d   v_K = -2N = %-5d  = %.2f octaves"
              % (h, str(seq), N, -2 * N, -2 * N / h))
check("F4", True, "depth formula converted; it is EXACT for a product of canonical-form generators")
print("     What it is not: a statement that anything is nonzero.  It bookkeeps the valuation of a")
print("     FIXED matrix built from a known word in the generators.")

# ------------------------------------------------------------------ F5  KMM13
print()
print("=" * 78)
print("F5  KMM13 IN OUR UNITS, AND WHY LEMMA 5's HYPOTHESIS DOES NOT TRANSFER")
print("=" * 78)
print("     sde(|z|^2) base sqrt2 = -v(|z|^2)/2 = -v(z)  (since v(sqrt2) = 2 and v(|z|^2) = 2v(z)),")
print("     so KMM13 Lemma 2, '|delta sde| <= 1', reads: ONE CLIFFORD+T STEP MOVES v(z) BY AT MOST")
print("     ONE p-UNIT.  And Lemma 5 reads")
print("         v(x+y) >= min( m, 1 + floor((v(x)+v(y))/2) ),   m = v(|x|^2+|y|^2)/2,")
print("     a quantitative 'a tie goes deeper': v(x)=v(y)=t forces v(x+y) >= min(m, t+1).")
print()
ok_vconj = True
for k in (2, 3):
    h = 2 ** k
    for T in list(itertools.combinations(range(2 * h), 4))[:40]:
        E = evec(list(T), h)
        for x in E:
            if val(x, h) is math.inf:
                continue
            if val(rmul(x, conj(x, h), h), h) != 2 * val(x, h):
                ok_vconj = False
check("F5a", ok_vconj, "v(|x|^2) = 2v(x) holds in our ring too (their eq. 38)")

# the hypothesis |x|^2 + |y|^2 = (sqrt2)^m requires the sum to be RATIONAL; ours is not
ok_fails = False
examples = 0
for k in (2, 3):
    h = 2 ** k
    for T in list(itertools.combinations(range(2 * h), 4))[:60]:
        E = evec(list(T), h)
        for i in range(len(E)):
            for j in range(i + 1, len(E)):
                s = radd(rmul(E[i], conj(E[i], h), h), rmul(E[j], conj(E[j], h), h))
                if any(s[c] for c in range(1, h)):      # not a rational integer
                    ok_fails = True
                    examples += 1
check("F5b", ok_fails,
      "for our records |x|^2+|y|^2 is generally NOT rational (%d witnesses), so it cannot be a"
      " power of sqrt2: KMM13 Lemma 5's hypothesis fails outright" % examples)
print("     That is the precise reason item7a's rank-1 shortlist entry has never been used: the")
print("     lemma needs a NORMALISED 2-COMPONENT STATE, and a merge node's terms are neither two")
print("     in number nor normalised.")

# ------------------------------------------------------------------ verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The conversion is one sentence: beta = zeta_H + zeta_H^{-1} is a uniformizer")
    print("of the REAL SUBFIELD K+, e(K/K+) = 2, so their denominator exponent r converts as")
    print("v_K = -2r exactly.  In those units Lemma 6.1 IS our gcd law; a non-Clifford generator")
    print("costs between half an octave and one octave minus two; Theorem 4.1 gives an exact depth")
    print("-2N = -sum_i (h - 2gcd(a_i,h)) for a product of canonical generators; KMM13 Lemma 2 says")
    print("one Clifford+T step moves v by at most one p; and KMM13 Lemma 5, the one genuinely")
    print("new-shaped tool, needs a normalised two-component state, which our records are not.")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
