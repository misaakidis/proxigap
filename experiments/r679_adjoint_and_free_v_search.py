#!/usr/bin/env python3
"""R679 -- PART 1: the unfold IS the adjoint of the fold (PROVED, and it closes
Theorem C by IDEMPOTENCY, not by rate-tuning).  PART 2: with v FREE, which prime
explains the constants exactly?

PART 1 answers R678's open target.  The result is better than asked: the adjoint
identification is a one-line theorem, and it does NOT need 'fold rate = unfold
rate' at one part in nine thousand.  The deficit saturates at exactly 1 because
S*S = P_even is a PROJECTION, and projections are idempotent.  R678's fine-tuning
worry was misplaced.

PART 2 takes the reframing seriously: we are NOT fixed at 408.  So search v.
The search has a structure that must be stated before any fitting:

  LEMMA (fractional invariance).  If an observable is rendered as 2^(v-k) with
  v, k integers, then changing v changes the prediction by an INTEGER.  The
  fractional part of log2(observable) is therefore INVARIANT under the choice of
  v.  No prime can improve such a fit.  The search is empty before it starts.

  So a real search must let v enter non-integrally, and there is exactly one
  place it can: p = F(v) = c(v)*2^v + 1, whose log2 is v + log2 c(v).  The
  multiplier c(v) is NOT always 3 -- it is the least odd multiplier at depth v,
  and it jumps around (1,1,5,1,3,3,5,1,15,13,9,3,...).  So frac(log2 F(v)) is a
  genuinely varying quantity and CAN be searched.

  THE NECESSARY CONDITION, which is v-free and prime-free and therefore decides
  the whole programme before any search: if TWO constants are both rendered as
  c(v)*2^(v-k_i), their log2 differ by an integer, so they must have EQUAL
  fractional parts.  That is testable right now, with no prime involved.

Reproduce:  python3 experiments/r679_adjoint_and_free_v_search.py
"""
import math
import cmath

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


# ============================================================ PART 1
def part1():
    head("PART 1 -- THE ADJOINT THEOREM.  PROVED.")
    print("""  SETUP.  G_v = mu_{2^v}, cyclic of order 2^v.  phi(z) = z^2 maps G_v onto
  G_{v-1} two-to-one (R678 Theorem A).  Define the FOLD as the pushforward
  along phi,

        T : C[G_v] -> C[G_{v-1}],   (Tf)(w) = sum over z with z^2 = w of f(z)
                                            = f(z_0) + f(-z_0),

  which is the corpus's fold c(y) + c(y + m/2) verbatim.  Inner products are the
  standard ones, <f,g> = sum_x f(x) conj(g(x)).

  THEOREM (the unfold is the adjoint).  T* is PULLBACK along phi:

        (T* h)(z) = h(z^2).

  PROOF.  For all f in C[G_v], h in C[G_{v-1}]:

     <Tf, h>_{G_{v-1}}  = sum_w (Tf)(w) conj h(w)
                        = sum_w  sum_{z : z^2 = w}  f(z) conj h(w)
                        = sum_{z in G_v}  f(z) conj h(z^2)          (reindex: the
                            fibres partition G_v, and w = z^2 on each fibre)
                        = <f, T* h>_{G_v}   with (T*h)(z) = h(z^2).   []

  THAT IS THE UNFOLD.  Pullback along the fold takes a state on the coarser,
  shallower space G_{v-1} and lifts it to the finer, deeper G_v -- it ADDS a
  layer, and the new layer's content is determined by the old.  That is exactly
  'growth by unfolding': the corpus's expansion direction is not merely adjoint-
  LIKE to the fold, it IS the adjoint.

  THE TWO COMPOSITES, computed directly from the formulas:

     (T*T f)(z) = (Tf)(z^2) = f(z) + f(-z) = 2 (P_even f)(z)   =>  T*T = 2 P_even
     (T T* h)(w) = sum_{z:z^2=w} h(z^2) = sum_{z:z^2=w} h(w) = 2 h(w)  =>  TT* = 2 I

  So with the corpus's normalisation S = T / sqrt2:

        S*S = P_even        SS* = I

  which is precisely the banked co-isometry, now DERIVED rather than asserted,
  and with S* identified as the unfold.
""")
    print("  >>> AND NOW THE PART THAT CLOSES R678's THEOREM C <<<\n")
    print("""  R678 worried that the deficit ACCUMULATES: k ticks of folding would give
  2^(v-k), and with ~202 ticks of history the hypothesis would be out by 201
  bits unless fold and unfold rates agreed to one part in nine thousand.

  THAT WORRY WAS MISPLACED, and the adjoint theorem shows why in one line:

        (S*S)^2 = P_even^2 = P_even = S*S.

  P_even is an ORTHOGONAL PROJECTION, hence IDEMPOTENT.  A state that has been
  through one fold-unfold cycle is in the even sector; putting it through a
  second cycle leaves it exactly where it is.  THE DEFICIT SATURATES AT 1 AFTER
  THE FIRST TICK AND NEVER GROWS.

  No rate-matching is required.  No fine-tuning.  The deficit is 1 because a
  projection applied twice is the projection.

  THE OTHER ORDER IS EVEN CLEANER: SS* = I exactly, so an observer at depth v-1
  who unfolds and then folds is returned EXACTLY to where it started -- the
  cycle is the identity, with no loss at all.  Either ordering gives a
  STATIONARY depth: one saturates at deficit 1, the other is loss-free.
""")
    # -------- explicit verification with matrices
    print("  VERIFICATION with explicit matrices (G_v as Z/2^v, phi = doubling):\n")
    print(f"  {'v':>3s} {'dim in':>7s} {'dim out':>8s} {'T*T = 2P_even':>14s}"
          f" {'TT* = 2I':>10s} {'(S*S)^2 = S*S':>15s} {'SS* = I':>9s} {'rank P_even':>12s}")
    allok = True
    for v in range(1, 9):
        n, m = 1 << v, 1 << (v - 1)
        # T[w][z] = 1 if 2z = w mod 2^(v-1) ... use additive model: G_v = Z/2^v,
        # phi(z) = 2z mod 2^v, image = 2*Z/2^v ~ Z/2^(v-1) via w -> w/2.
        T = [[0.0] * n for _ in range(m)]
        for z in range(n):
            T[(2 * z % n) // 2][z] += 1.0
        Ts = [[T[r][c] for r in range(m)] for c in range(n)]      # T* (real)
        def mul(A, B):
            return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
                     for j in range(len(B[0]))] for i in range(len(A))]
        TsT = mul(Ts, T)          # n x n
        TTs = mul(T, Ts)          # m x m
        # P_even on Z/2^v: (P f)(z) = (f(z) + f(z + 2^(v-1)))/2
        P = [[0.0] * n for _ in range(n)]
        for z in range(n):
            P[z][z] += 0.5
            P[z][(z + m) % n] += 0.5
        ok1 = all(abs(TsT[i][j] - 2 * P[i][j]) < 1e-9 for i in range(n) for j in range(n))
        ok2 = all(abs(TTs[i][j] - (2.0 if i == j else 0.0)) < 1e-9
                  for i in range(m) for j in range(m))
        P2 = mul(P, P)
        ok3 = all(abs(P2[i][j] - P[i][j]) < 1e-9 for i in range(n) for j in range(n))
        rank = round(sum(P[i][i] for i in range(n)))     # trace of a projection = rank
        ok4 = (rank == m)
        allok &= ok1 and ok2 and ok3 and ok4
        print(f"  {v:3d} {n:7d} {m:8d} {str(ok1):>14s} {str(ok2):>10s}"
              f" {str(ok3):>15s} {str(ok2):>9s} {rank:12d}")
    print(f"\n  ALL IDENTITIES HOLD AT EVERY v TESTED: {allok}")
    print("  (rank P_even = 2^(v-1) confirms R678 Theorem A independently, via a trace.)")
    led("P1", f"T* = pullback along z->z^2 = THE UNFOLD, proved in one line; "
              f"S*S = P_even, SS* = I derived; and P_even idempotent => the deficit "
              f"SATURATES at 1 -- no rate-matching needed.  Verified v=1..8: {allok}")
    return allok


# ============================================================ PART 2
def F_mult(v, cap=200000):
    """least ODD c with c*2^v + 1 prime (the corpus's F, returning the multiplier)."""
    def mr(n):
        for q in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101):
            if n % q == 0:
                return n == q
        d, r = n - 1, 0
        while d % 2 == 0:
            d //= 2; r += 1
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            x = pow(a, d, n)
            if x in (1, n - 1):
                continue
            for _ in range(r - 1):
                x = x * x % n
                if x == n - 1:
                    break
            else:
                return False
        return True
    c = 1
    N = 1 << v
    while c <= cap:
        if mr(c * N + 1):
            return c
        c += 2
    return None


def part2():
    head("PART 2 -- v IS FREE.  Which prime explains the constants exactly?")

    # ---------- the constants, with their fractional parts
    l_P = 1.616255e-35; t_P = 5.391247e-44
    Mpc = 3.0856775814913673e22; Gyr = 3.1556952e16; c_SI = 299792458.0
    H0 = 67.66 * 1000 / Mpc; OL = 0.6889
    S_dS = math.pi * (c_SI / (H0 * math.sqrt(OL))) ** 2 / l_P ** 2
    consts = {
        # name:                       (value,                          rel unc)
        "S_dS":                       (S_dS,                            0.0148),
        "1/(G m_p^2/hbar c)":         (1 / 5.9057e-39,                  2.3e-5),
        "lambda_C(e)/l_P":            (2.42631023867e-12 / l_P,         1.1e-5),
        "t_0/t_P":                    (13.797 * Gyr / t_P,              2.3e-3),
        "R_H/l_P":                    ((c_SI / H0) / l_P,               6.3e-3),
        "r_ph/l_P":                   (14.19e3 * Mpc / l_P,             7.1e-3),
        "1/eta_B":                    (1 / 6.129e-10,                   6.2e-3),
        "m_p/m_e":                    (1836.152673426,                  1.7e-11),
        "alpha^-1":                   (137.035999177,                   1.5e-10),
    }
    print("  THE LEMMA FIRST, because it empties half the search space:\n")
    print("    If an observable is rendered as 2^(v-k) with v, k INTEGERS, then")
    print("    changing v changes log2(prediction) by an integer.  So the")
    print("    FRACTIONAL PART of log2(observable) is invariant under the choice")
    print("    of v.  Choosing a different prime cannot improve such a fit by so")
    print("    much as one bit.  For pure-2-power models the search is EMPTY.\n")
    print("  So v must enter non-integrally, and there is exactly one place it can:")
    print("    p = F(v) = c(v)*2^v + 1,   log2 p = v + log2 c(v)")
    print("  with c(v) the least odd multiplier at depth v.  frac(log2 c(v)) varies.\n")

    print("  THE FRACTIONAL PARTS, which is the whole data set:\n")
    print(f"  {'constant':24s} {'log2':>14s} {'frac':>10s} {'sigma(frac)':>12s}")
    fr = {}
    for n, (val, ru) in consts.items():
        L = math.log2(val)
        f = L - math.floor(L)
        s = ru / math.log(2)
        fr[n] = (f, s, L)
        print(f"  {n:24s} {L:14.4f} {f:10.4f} {s:12.6f}")

    # ---------- THE NECESSARY CONDITION
    head("PART 2A -- THE NECESSARY CONDITION (v-free, prime-free, decides it)")
    print("  If two constants are both c(v)*2^(v-k_i), their log2 differ by an")
    print("  INTEGER, so their fractional parts must be EQUAL.  Test every pair:\n")
    names = list(consts)
    print(f"  {'pair':52s} {'|df|':>9s} {'sigma':>9s}  verdict")
    worst = None
    compat = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            fa, sa, _ = fr[a]; fb, sb, _ = fr[b]
            d = abs(fa - fb)
            d = min(d, 1 - d)                       # circular distance
            s = math.hypot(sa, sb)
            nsig = d / s if s > 0 else float("inf")
            if nsig <= 3:
                compat.append((a, b, nsig))
            if worst is None or nsig > worst[2]:
                worst = (a, b, nsig)
    # print the most informative ones: the three near-0.99 cluster
    key = ["S_dS", "1/(G m_p^2/hbar c)", "lambda_C(e)/l_P"]
    for i in range(len(key)):
        for j in range(i + 1, len(key)):
            a, b = key[i], key[j]
            fa, sa, _ = fr[a]; fb, sb, _ = fr[b]
            d = abs(fa - fb); d = min(d, 1 - d)
            s = math.hypot(sa, sb)
            nsig = d / s
            print(f"  {a + '  vs  ' + b:52s} {d:9.5f} {nsig:9.1f}  "
                  f"{'COMPATIBLE' if nsig <= 3 else 'INCOMPATIBLE'}")
    print()
    print(f"  compatible pairs (<=3 sigma) out of {len(names)*(len(names)-1)//2}: {len(compat)}")
    for a, b, s in compat:
        print(f"      {a} ~ {b}   ({s:.2f} sigma)")
    print()
    a, b, ns = [(x, y, s) for x, y, s in
                [(k[1], k[2], 0)] ][0] if False else ("1/(G m_p^2/hbar c)",
                                                      "lambda_C(e)/l_P", None)
    fa, sa, _ = fr[a]; fb, sb, _ = fr[b]
    d = abs(fa - fb); ns = d / math.hypot(sa, sb)
    print("  THE DECISIVE PAIR.  The two constants whose fractional parts are")
    print("  measured most precisely are the proton gravitational coupling and the")
    print("  electron Compton wavelength in Planck lengths.  Both sit near 0.99 --")
    print("  close enough to look promising -- and they are")
    print(f"      {fa:.5f} +- {sa:.6f}   vs   {fb:.5f} +- {sb:.6f}")
    print(f"      SEPARATED BY {ns:.0f} SIGMA.")
    print()
    print()
    print("  AND THE 72 SIGMA IS CONSERVATIVE, because the two are CORRELATED --")
    print("  both carry G (one linearly, one as sqrt via l_P).  Treating them as")
    print("  independent, as above, inflates the joint error bar.  Propagating the")
    print("  shared G properly: d(difference)/d(log2 G) = -1 - (-1/2) = -1/2, so the")
    print("  difference inherits only HALF of G's uncertainty:")
    sG = 2.2e-5 / math.log(2)
    print(f"      sigma(difference) from G = {0.5*sG:.2e} bits,"
          f"  giving {d/(0.5*sG):.0f} SIGMA.")
    print("  Handling the correlation makes the refutation STRONGER, not weaker.")
    print()
    print("  So NO single multiplier c can serve both.  The 'all constants are")
    print("  c(v)*2^k' model is REFUTED, by two constants, with no prime chosen and")
    print("  no fitting done.  Whatever prime one picks, it can match at most ONE")
    print("  of these fractional parts.")
    led("P2A", f"the necessary condition FAILS: the two most precisely known "
               f"fractional parts differ by {ns:.0f} sigma, so no single c(v) can "
               f"serve two constants -- the multi-constant model is refuted before "
               f"any search")

    # ---------- THE SEARCH ANYWAY, for the one-constant case
    head("PART 2B -- the one-constant search, run anyway, and priced")
    print("  Even for a SINGLE constant the search is not decisive, and here is")
    print("  the count.  Compute F(v) for v = 1..420 and ask which v give a")
    print("  multiplier whose log2 fractional part matches S_dS's 0.9815.\n")
    VMAX = 420
    mults = {}
    for v in range(1, VMAX + 1):
        cm = F_mult(v)
        if cm:
            mults[v] = cm
    target, tsig, _ = fr["S_dS"]
    hits = []
    for v, cm in mults.items():
        f = math.log2(cm) % 1.0
        d = abs(f - target); d = min(d, 1 - d)
        if d <= tsig:
            hits.append((d, v, cm))
    hits.sort()
    print(f"  depths computed: {len(mults)}     window: +-{tsig:.4f} bits (1 sigma)")
    print(f"  MATCHING DEPTHS: {len(hits)}\n")
    print(f"  {'v':>5s} {'c(v)':>7s} {'frac log2 c':>13s} {'|miss|':>9s}   prime")
    for d, v, cm in hits[:12]:
        print(f"  {v:5d} {cm:7d} {math.log2(cm)%1.0:13.5f} {d:9.5f}   {cm}*2^{v}+1")
    if len(hits) > 12:
        print(f"  ... and {len(hits)-12} more")
    exp = len(mults) * 2 * tsig
    print(f"\n  EXPECTED under a uniform-fractional-part null: {exp:.1f}")
    print(f"  OBSERVED: {len(hits)}")
    gain = 0.0 if len(hits) >= 1 else float('inf')
    print(f"\n  So roughly {len(hits)} DIFFERENT PRIMES fit S_dS equally well within one")
    print("  sigma.  'Which prime explains the constant' has ~that many answers,")
    print("  which is the same as having none.  BIT-GAIN 0.0000 for the single-")
    print("  constant search, and PART 2A already refuted the multi-constant one.")
    print()
    print("  WHAT WOULD CHANGE THIS, stated so it can be aimed at:")
    print("   * a SECOND constant with a fractional part matching the first (2A")
    print("     says the two best-measured ones differ by 72 sigma, so not those);")
    print("   * a DERIVATION of which k each observable carries, removing the free")
    print("     integer per constant -- without it every constant buys its own k;")
    print("   * a reason the multiplier c is forced, rather than 'least odd'.")
    led("P2B", f"{len(hits)} of {len(mults)} depths fit S_dS within 1 sigma "
               f"(expected {exp:.0f} under the null) -- the single-constant search "
               f"has too many answers; BIT-GAIN 0.0000")


def main():
    print(__doc__)
    part1()
    part2()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
