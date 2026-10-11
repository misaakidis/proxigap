"""o026nw -- what causes the excess and the accidents, and the first turn by octaves: the radii are the parity cascade, the second Witt
digit relative to the closed form is Frobenius-compatible along octaves, the true certificate's Frobenius defect is deeper than its Lucas
lift's, the fold's carry on the coefficient side is explicit, and section 199's octave inequality is measured exactly at the ring level
(framework section 209).

Setting.  Psi_k(t) the integer halved certificate along the ray (o026ns), g-hat_k(t) the integer closed form of section 204 (the sum over
ordered four-tuples with integer coefficients), Psi = g-hat + 2 Psi_1.  delta f := (f(t^2) - f(t)^2)/2 (the Frobenius lift x -> x^2).

Claims.
  (1) [P] / [T] the excess, modulo 2.  The smaller radius of section 208 is a = ord q1-bar - (2N + 4), and q1-bar = sum over pairs of
          (eta_s + eta_t)^2 eta_rest has exactly one term of order 2^(b+1) + 2N per chord of depth 2^b.  So if the shallowest chord depth d
          carries an odd number of chords, a = 2d - 4 (proved by the leading terms); an even count cancels and leaves a residue, which is
          where the excess is born.  Five chiral points always have an even number of depth-4 chords, so the cascade starts at depth 8:
          with d* the shallowest depth carrying an odd count, a = 2 d* - 4 on most sets, and the exceptions are where the residue of an
          even cancellation at a shallower depth lands at or above the d* term (the same chord multiset can give different a); when every
          count is even, a is a pure residue (>= 20).
  (2) [P] the second digit along octaves.  Psi_1(2k) = Psi_1(k)^2 mod 2 (the substitution t -> t^2 commutes with the digit), and
          delta Psi = delta g-hat + Psi_1^2 mod 2 (delta(a + 2b) = delta a + b^2 mod 2).  [T] on the named sets ord delta g-hat = 2 ord Psi_1
          with the leading terms cancelling, so the true defect is deeper than the lift's; this is not general (a random set at 128 has
          168 against 188), and the orders are recorded.
  (3) [P] the fold on the coefficient side.  g_(2k)(pi) = g_k(2 pi + pi^2) gives c'_(j') = sum_j C(j, 2j - j') 2^(2j - j') c_j: the Frobenius
          c_j -> c'_(2j) plus the first carry 2 j c_j at position 2j - 1 and deeper carries.  Since j0 = 4 mod 8 is even, the leading
          coefficient makes no carry, every height-h point moves to twice its position, and new points sit at height >= 2: every zero's level
          doubles and no zero is created in own units (section 200 claim 3 from the coefficients).  Exact on the series of k and 2k.
  (4) [P] the top zero level is the carry ladder: with j_h the first coefficient of 2-adic valuation exactly h, the top zero level is
          max_h (j0 - j_h)/h (the lower convex hull); on the samples it is (j0 - j_1*) for most sets and (j0 - j_2*)/2 where the mod-4 point lies
          above the hull.  The accidents of section 205 are the sets with j0 - j_1* > n/2 (the H counterexample: 56; the orbit: 64).
  (5) [T] section 199's inequality at the ring level: with v the own-unit valuation at level n computed in Z[zeta_2n], the fold n -> n/2 keeps
          the excess iff v(delta Psi) > 2 v(Psi) - n.  Margins: positive on every collision-free sample (16 on the H counterexample, the fold
          128 -> 64 conserving 164), negative on the section-110 orbit's sign pattern at 64 (three quarter-turn pairs, a seed: the fold dies).
Runtime: about 3 min.
"""
import itertools
import random
import sys
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026nl_one_power_series as nl  # noqa: E402
import o026ns_chebyshev_line as ns  # noqa: E402
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


# ---------------------------------------------------------------- integer Laurent polynomials as dicts
def padd(f, g):
    r = dict(f)
    for e, c in g.items():
        r[e] = r.get(e, 0) + c
        if r[e] == 0:
            del r[e]
    return r


def pneg(f):
    return {e: -c for e, c in f.items()}


def pmul(f, g):
    r = {}
    for a, x in f.items():
        for b, y in g.items():
            r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v}


def ppow(f, k):
    r = {0: 1}
    for _ in range(k):
        r = pmul(r, f)
    return r


def subst_t2(f):
    return {2 * e: c for e, c in f.items()}


def half(f):
    assert all(c % 2 == 0 for c in f.values())
    return {e: c // 2 for e, c in f.items()}


def mod2(f):
    return frozenset(e for e, c in f.items() if c % 2)


def ord_mod2(f):
    bits = [e for e, c in f.items() if c % 2]
    if not bits:
        return None
    off = -min(bits)
    v = 0
    for e in bits:
        v |= 1 << (e + off)
    o = 0
    while True:
        if bin(v).count("1") % 2:
            return o
        g, x = 0, v
        while x:
            x >>= 1
            g ^= x
        v, o = g, o + 1


def psi_poly(ks):
    coeffs, off = ns.psi_poly(ks)
    return {i - off: c for i, c in enumerate(coeffs) if c}


def ghat(ks):
    N = len(ks)
    eta = [{k: 1, -k: 1} for k in ks]
    e2, e3, e4 = [ppow(h, 2) for h in eta], [ppow(h, 3) for h in eta], [ppow(h, 4) for h in eta]
    total = {}
    for a in range(N):
        base = pmul({-ks[a]: 1}, e2[a])
        for c in range(N):
            if c == a:
                continue
            for d in range(N):
                if d in (a, c):
                    continue
                core = pmul(base, pmul(e3[c], e4[d]))
                rest = [e for e in range(N) if e not in (a, c, d)]
                for b in rest:
                    term = core
                    for e in rest:
                        if e != b:
                            term = pmul(term, e2[e])
                    total = padd(total, term)
    return total


def admissible(ks, n):
    return len({k % n for k in ks}) == len(ks)


def sample(rng, N, n):
    while True:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if admissible(ks, n):
            return ks


# ---------------------------------------------------------------- claims
def claim_1(rng):
    from o026nv_digit_mechanism import scaled_rows, xor_sum, clmul, elementary_divisors
    from collections import Counter
    tally = Counter()
    for n in (64, 128):
        for _ in range(40):
            ks = sample(rng, 5, n)
            R = scaled_rows(ks)
            G = [[xor_sum(clmul(r[i], r[j]) for r in R) for j in range(5)] for i in range(5)]
            m = [xor_sum(r[i] for r in R) for i in range(5)]
            A = [[G[i][j] ^ clmul(m[i], m[j]) for j in range(5)] for i in range(5)]
            a = elementary_divisors(A)[0] - 8
            depths = sorted(2 ** v2(x - y) for x, y in itertools.combinations(ks, 2))
            counts = Counter(depths)
            assert counts[4] % 2 == 0                      # five chiral points: p(5 - p) chords of depth 4, always even
            dstar = next((d for d in sorted(counts) if counts[d] % 2), None)
            assert a >= 12, (ks, a)
            if dstar is None:
                tally["all counts even: residue"] += 1
                assert a >= 20, (ks, a)
            elif a == 2 * dstar - 4:
                tally["a = 2 d* - 4"] += 1
            else:
                tally["a != 2 d* - 4 (a residue of an even cancellation interferes)"] += 1
    assert tally["a = 2 d* - 4"] > tally["a != 2 d* - 4 (a residue of an even cancellation interferes)"]
    print("claim 1: the smaller radius and the parity cascade on 80 five-point sets:", dict(tally))


def claim_2(rng, cases):
    rows = []
    for n, ks in cases:
        P, G = psi_poly(ks), ghat(ks)
        D = padd(P, pneg(G))
        assert all(c % 2 == 0 for c in D.values())
        P1 = half(D)
        P2, G2 = psi_poly([2 * k for k in ks]), subst_t2(G)
        P1_2 = half(padd(P2, pneg(G2)))
        assert mod2(P1_2) == mod2(pmul(P1, P1)), ks                           # Psi_1(2k) = Psi_1(k)^2 mod 2
        dG = half(padd(subst_t2(G), pneg(pmul(G, G))))
        dP = half(padd(subst_t2(P), pneg(pmul(P, P))))
        assert mod2(dP) == mod2(padd(dG, pmul(P1, P1))), ks                   # delta Psi = delta g-hat + Psi_1^2 mod 2
        j1 = ord_mod2(P1)
        assert ord_mod2(dP) >= min(ord_mod2(dG), 2 * j1)
        rows.append((n, ks, ord_mod2(dG), 2 * j1, ord_mod2(dP)))
    print("claim 2: Psi_1(2k) = Psi_1(k)^2 and delta Psi = delta g-hat + Psi_1^2 mod 2 on every case; (n, ks, ord delta g-hat, 2 ord Psi_1, ord delta Psi):")
    for r in rows:
        print("   ", r)


def claim_3(cases):
    for n, ks in cases:
        M = 4 * len(ks) + 5 * n // 2 + 150
        c = nl.series(ks, M)
        c2 = nl.series([2 * k for k in ks], M)
        for jp in range(M):
            pred = sum(comb(j, 2 * j - jp) * 2 ** (2 * j - jp) * c[j] for j in range((jp + 1) // 2, min(jp, M - 1) + 1))
            assert pred == c2[jp], (ks, jp)
        j0 = next(j for j, x in enumerate(c) if x & 1)
        assert j0 % 8 == 4
        # heights: the first coefficient of valuation exactly h moves to 2 j_h with the same height; new points have height >= 2
        for h in (1, 2):
            jh = next((j for j, x in enumerate(c) if x and v2(x) == h), None)
            if jh is not None and jh < j0:
                assert v2(c2[2 * jh]) == h
    print("claim 3: c'(j') = sum_j C(j, 2j - j') 2^(2j - j') c_j exactly; j0 = 4 mod 8; height-h points double their position")


def claim_4(cases):
    out = []
    for n, ks in cases:
        M = 4 * len(ks) + 5 * n // 2 + 150
        c = nl.series(ks, M)
        j0 = next(j for j, x in enumerate(c) if x & 1)
        jh = {}
        for h in range(1, 6):
            jh[h] = next((j for j in range(j0) if c[j] and v2(c[j]) == h), None)
        ladder = max((j0 - jh[h]) / h for h in jh if jh[h] is not None)
        _, _, segs = nl.polygon(c)
        top = max(1 / s for L, s in segs if s)
        assert ladder == top, (ks, ladder, top)
        out.append((n, ks, j0, jh[1], jh[2], top))
    print("claim 4: top zero level = max_h (j0 - j_h)/h on every case; (n, ks, j0, j1*, j2*, top):")
    for row in out:
        print("   ", row)


def claim_5(cases):
    out = []
    for n, ks in cases:
        C = Cyc(n)
        N = len(ks)
        G = C.G([k % (2 * n) for k in ks])
        G2 = C.G([2 * k % (2 * n) for k in ks])          # the folded configuration X^2, as an element of Z[zeta_2n]
        iN = C.mono((-N * (n // 2)) % (2 * n))            # i^-N
        Psi = [x // 2 for x in C.mul(G, iN)]
        Psi2 = [x // 2 for x in C.mul(G2, iN)]
        assert all(x % 2 == 0 for x in C.mul(G, iN)) and all(x % 2 == 0 for x in C.mul(G2, iN))
        dPsi = C.sub(Psi2, C.mul(Psi, Psi))
        assert all(x % 2 == 0 for x in dPsi)
        dPsi = [x // 2 for x in dPsi]
        v, vd, v2n = C.val(Psi), C.val(dPsi), C.val(Psi2)
        margin = vd - (2 * v - n)
        conserved = (v2n == 2 * v)                        # v_(n/2)(Psi(X^2)) in level-n units is 2 v  <=>  own-unit depth conserved
        out.append((n, ks, v, vd, margin, conserved))
        assert conserved == (margin > 0), (ks, v, vd, margin, conserved)
    print("claim 5: fold conserves iff v(delta Psi) > 2 v(Psi) - n; (n, ks, v(Psi), v(delta Psi), margin, conserved):")
    for row in out:
        print("   ", row)


if __name__ == "__main__":
    rng = random.Random(209)
    cases = [(64, [45, 69, 85, 89, 97, 113, 125]), (128, [25, 57, 137, 149, 173, 225, 233]), (128, [81, 101, 109, 161, 185, 205, 221]),
             (64, [1, 5, 9, 17, 97, 37, 49]), (128, [117, 141, 197, 217, 221, 229, 237])]
    for _ in range(3):
        cases.append((128, sample(rng, 7, 128)))
    claim_1(rng)
    claim_2(rng, cases)
    claim_3(cases)
    claim_4(cases)
    claim_5(cases)
    print("o026nw: all claims hold. The prize is not proved.")
