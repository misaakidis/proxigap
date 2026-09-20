r"""O026df -- THE NON-CLIQUE DIRECTRIX LINES, COUNTED BY INDUCTION ACROSS OCTAVES  [P + T].

Lane G, round 18 (G30).  The image doc's 25.3 leaves open a count of LINES: the distinct w-record vectors
W(T) = A_w V_T realised by non-clique certificates, with #Bad(l) <= 14 E_F + #{parameters on clique pencils}.
This harness carries that count across octaves.  Claims asserted below, in order:

 (A) NON-CLIQUE IS AN OCTAVE CONDITION [P].  With the fold T_{s+1} := {x^2 : x, -x in T_s},
        T contains a full mu_{2^s}-coset  <=>  T_s != empty,
     so at rung a = M+1, M = 2^m:  T is NON-CLIQUE  <=>  T_m = empty  <=>  the octave profile (q_0, q_1, ...)
     vanishes from level m on.  Exhaustive at n = 4, 8, 16 for every s.  This is what makes 25.3's open
     quantity an octave object rather than a set-theoretic one.

 (B) THE FREE RECURSION [P].  The locator factors octave-wise, V_T(X) = V_{Q_0}(X) V_{T_1}(X^2); per antipodal
     pair the roles are neither (1), one of the two (2x), both (x^2, and the label descends to T_1).  So with
     F_m(x;n) := sum over {T : T_m = empty} of x^{|T|},
        F_m(x;n) = (1+2x)^{n/2} F_{m-1}( x^2/(1+2x) ; n/2 ),   F_0 = 1,
        closed form  F_m(x;n) = prod_{s<m} (1+2 x_s)^{n/2^{s+1}},  x_0 = x,  x_{s+1} = x_s^2/(1+2 x_s).
     Checked coefficientwise against brute force at n = 4, 8, 16 for every m.  F_2(x;4) = 1+4x+6x^2+4x^3, total
     15 = 2^4 - 1, the one excluded set being the full coset.

 (C) WHAT IT BECOMES ON A CERTIFICATE [P].  G28's certificates are T = pi_mu^{-1}(T_2) \ {x_0}, a union of
     mu-fibres; the M-coset over y is the union of the two mu-fibres over z and -z, z^2 = y.  So T_m is exactly
     the antipodally closed part of T_2:
        T is non-clique  <=>  T_2 is PAIR-FREE.
     Hence layer one (T_2 antipodally closed) is precisely the maximally CLIQUE stratum, and the twists are
     mixed: a clique core plus mirror pairs.  In G28's role gf 1 + 3t + t^2 per mirror class, 'whole' (t^2) and
     'half, antipodal' (t) each put an antipodal pair into T_2; only 'unused' (1) and 'half, transversal' (2t)
     do not -- a mirror pair {z, -eta/z} is never antipodal, since -eta/z = -z would need eta = z^2 in mu_{n'}
     while eta is primitive of order 2n'.

 (D) THE CENSUS AND ITS OCTAVE RECURSION [P].  N(n') = [t^{m'}](1+2t)^h = 2^{m'} binom(h, m'), and at rate 1/2
     (m' = h-1) N(n') = n' 2^{n'/2 - 2}, obeying
        N(n') = 16 N(n'/2)^2 / n'
     -- the non-clique census SQUARES each octave, exactly as C_1 does, but from a base 2^{-h} lower.

 (E) THE VERDICT [D].  Every certificate on a clique pencil B_0(X)(X^M - c lambda) contains a full coset, hence
     IS clique; so #Bad(l) <= 14 E_F + #{clique certificates}.  G28's count splits as N = 2^69 against
     K - N ~ 2^142.91.  The side T3(e) DOES bound carries 2^-73.9 of the mass: the entire 16-bit excess sits in
     the clique term, which 25.3 exempts by construction.  Counting non-clique directrix lines was never going
     to reach G28's twists, at the answer point or at any octave above it, because N/C_1 ~ 2^{-h} drives the
     fraction to zero doubly fast.  What needs bounding is the number of split members on CLIQUE pencils.

 (F) A CORROBORATION [T].  At n' = 256 (rung 4096) the non-clique side ALONE gives 14 N = 2^137.81 > B.  Rung
     4097 is already banked as false (PRIZE_GRAPH 1, O026 115, via the two-term lines).  This route reaches the
     same verdict through an entirely different family.

FENCE.  (A)-(D) count SETS, not gamma, and are independent of G28's distinctness conjecture.  N is an UPPER
bound on the non-clique twist certificates: G28's genericity condition sum_j w_j != 0 can only remove members.
Conversely E_F >= N'/14 is the only direction available on E_F itself -- an upper bound on E_F would need all
certificates on non-clique lines, including clique ones sitting there, which is circular with #Bad; (E) does not
depend on that, since it argues from the clique term.  Conductor of verification: exhaustive at n <= 16, closed
forms symbolic, nothing at 64 or 128.  Not done: the rotation/comb analogue, still owed from G29.
THE PRIZE IS NOT PROVED.

Run: python3 experiments/o026df_nonclique_octaves.py   (~5 s, stdlib only)"""
from itertools import combinations
from math import comb, log2
from fractions import Fraction

# ---------- (A) non-clique is an octave condition ----------

def fold(S, n):
    h = n // 2
    return frozenset(x % h for x in S if (x + h) % n in S), h

def Ts(S, n, s):
    for _ in range(s):
        S, n = fold(S, n)
    return S

def has_full_coset(S, n, s):
    step = n >> s
    return any(all(((r + j * step) % n) in S for j in range(1 << s)) for r in range(step))

def check_A():
    for n in (4, 8, 16):
        for s in range(1, n.bit_length()):
            for size in range(n + 1):
                for S in combinations(range(n), size):
                    S = frozenset(S)
                    assert (len(Ts(S, n, s)) > 0) == has_full_coset(S, n, s), \
                        f"(A) T_s != empty <=> full mu_{{2^{s}}}-coset, n={n}"
    print("  (A) non-clique <=> T_m = empty: exhaustive at n = 4, 8, 16, every s -- OK")

# ---------- (B) the free recursion ----------

def polymul(a, b, cap):
    r = [0] * min(len(a) + len(b) - 1, cap + 1)
    for i, x in enumerate(a):
        if not x or i > cap:
            continue
        for j, y in enumerate(b):
            if i + j > cap:
                break
            r[i + j] += x * y
    return r

def polypow(p, e, cap):
    r = [1]; b = p[:]
    while e:
        if e & 1:
            r = polymul(r, b, cap)
        b = polymul(b, b, cap); e >>= 1
    return r

def F(m, n, cap):
    """F_m(x;n) = (1+2x)^{n/2} F_{m-1}(x^2/(1+2x); n/2), expanded to x^cap."""
    if m == 0:
        return [1]
    inner = F(m - 1, n // 2, cap)
    out = [0] * (cap + 1)
    for k, c in enumerate(inner):
        if not c or 2 * k > cap or n // 2 - k < 0:
            continue
        for i, v in enumerate(polypow([1, 2], n // 2 - k, cap - 2 * k)):
            out[2 * k + i] += c * v
    return out

def check_B():
    for n in (4, 8, 16):
        for m in range(1, n.bit_length()):
            brute = [0] * (n + 1)
            for size in range(n + 1):
                for S in combinations(range(n), size):
                    if not Ts(frozenset(S), n, m):
                        brute[size] += 1
            assert (F(m, n, n) + [0] * (n + 1))[:n + 1] == brute, f"(B) recursion at n={n}, m={m}"
    assert F(2, 4, 4) == [1, 4, 6, 4, 0] and sum(F(2, 4, 4)) == 15, "(B) F_2(x;4) = 1+4x+6x^2+4x^3, total 2^4-1"
    print("  (B) F_m(x;n) = (1+2x)^{n/2} F_{m-1}(x^2/(1+2x); n/2): matches brute force, n = 4, 8, 16, every m -- OK")

# ---------- (C), (D), (E), (F) ----------

def K(nprime, mprime):
    """G28 item 5: the twist KEY count."""
    h = nprime // 2; cap = mprime
    return (Fraction(polypow([1, 3, 1], h, cap)[mprime], 4)
            - Fraction(polypow([1, -1, 1], h, cap)[mprime], 4)
            - h * polypow([1, 1, 1], h - 1, cap)[mprime - 1])

def N(nprime, mprime):
    """(C)/(D): non-clique roles are 'unused' (1) and 'half, transversal' (2t) only."""
    return polypow([1, 2], nprime // 2, mprime)[mprime]

def main():
    check_A()
    check_B()

    B = 126.86
    print("  (D) the census across octaves, rate 1/2, against B = eps* |F| = 2^126.86:")
    print(f"      {'n_prime':>8} {'rung a':>8} {'log2 N':>8} {'log2 14N':>9} {'log2 C_1':>9} {'log2 K':>8} "
          f"{'N/C_1':>10} {'14N vs B':>9}")
    prev = None
    for j in (8, 7, 6, 5):
        np_, h = 2 ** j, 2 ** (j - 1)
        mp = h - 1                                     # rate 1/2
        n_, c, k = N(np_, mp), comb(np_ - 1, mp - 1), float(K(np_, mp))
        assert n_ == comb(h, mp) * 2 ** mp == np_ * 2 ** (np_ // 2 - 2), "(D) closed form N = n' 2^{n'/2-2}"
        if prev is not None:
            assert prev == 16 * n_ * n_ // (2 * np_), "(D) octave recursion N(n') = 16 N(n'/2)^2 / n'"
        prev = n_
        print(f"      {np_:>8} {2**20//np_:>8} {log2(n_):>8.2f} {log2(14*n_):>9.2f} {log2(c):>9.2f} "
              f"{log2(k):>8.2f} {n_/c:>10.2e} {'OVER' if log2(14*n_) > B else 'under':>9}")
    print("      octave recursion N(n') = 16 N(n'/2)^2 / n' verified at n' = 256, 128, 64, 32")

    # (E) the verdict at the answer point
    np_, mp = 128, 63
    n_, k = N(np_, mp), float(K(np_, mp))
    assert abs(log2(n_) - 69.00) < 0.01 and abs(log2(14 * n_) - 72.81) < 0.01
    assert log2(14 * n_) < B, "(E) the non-clique term is negligible at the answer point"
    assert log2(k) > B, "(E) ... while the clique term alone is over budget"
    print(f"  (E) at n' = 128: non-clique 14N = 2^{log2(14*n_):.2f} << B, clique term ~ 2^{log2(k-n_):.2f} > B; "
          f"non-clique share of the mass = 2^{log2(n_/k):.1f}")

    # (F) corroboration at rung 4096
    n256 = N(256, 127)
    assert log2(14 * n256) > B, "(F) at n' = 256 the non-clique side alone breaks the budget"
    print(f"  (F) at n' = 256 (rung 4096): 14N = 2^{log2(14*n256):.2f} > B -- rung 4097 is already banked false, "
          f"reached here by a different family")

    print("\n  25.3's reduction cannot save the mirror pencil: the side T3(e) bounds carries 2^-73.9 of the mass.")
    print("  What needs bounding is the number of split members on CLIQUE pencils.  THE PRIZE IS NOT PROVED.")


if __name__ == "__main__":
    main()
