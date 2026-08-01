#!/usr/bin/env python3
"""Is the band energy H monotone under the fold?  NO -- and the reason is exact.

QUESTION.  SEVEN.PHENOMENA's B1 asserts "the second law is algebraic not statistical"
and records THE KILL-TEST WAS NOT FULLY RUN.  Separately the corpus carries
H(M) = sum_{r=1..q} |p_r(M)|^2 under the name "Hamiltonian" while
FOLD.CONTRACTION.IS.QUANTUM.COMPLETENESS proves only an l2-NORM bound.  Nobody had
checked whether H itself is monotone along the fold.  It matters for naming: an energy
is conserved, an entropy is monotone, and a thing that is neither should not be called
either.

THE MECHANISM, one line.  The fold is squaring on mu_n, so on the index side j |-> 2j,
and mu_n -> mu_{n/2}.  For the FUNCTION pushforward (Tf)(y) = f(x) + f(-x), y = x^2:

    p_r^{(n/2)}(Tf) = sum_y (Tf)(y) zeta_{n/2}^{r y} = sum_x f(x) zeta_n^{2 r x}
                    = p_{2r}^{(n)}(f)                                        (EXACT)

THE FOLD IS ROW DOUBLING.  Nothing is lost or gained in a single row; the rows are
relabelled r |-> 2r.  Three consequences, all verified below.

(1) H IS NOT MONOTONE, and it is not close.  H_q(Tf) = sum_{r=1..q} |p_{2r}(f)|^2, so
    folding DISCARDS every odd row of f and IMPORTS rows q+1..2q, which the observer
    could not see before.  H can therefore rise or fall, and both happen at n = 32,
    q = 4 with ratios spanning ~0 to ~4x.  H IS A BAND OBSERVABLE, NOT A STATE
    FUNCTION: it is indexed by the observer's budget q and changes because the budget
    covers different physics after a fold.  This is MEASUREMENT.IS.BAND.RESTRICTION
    showing up as a failure of monotonicity, not as an inconvenience.

(2) THE TOTAL SPECTRAL ENERGY *IS* MONOTONE, and it is exactly the banked norm bound.
    Summing over ALL rows, Parseval gives sum_{r=0}^{n-1} |p_r(f)|^2 = n ||f||^2, so
    total-energy monotonicity is LITERALLY foldT_l2Sq_le rescaled:

        Sum_all rows (Tf) = (n/2) ||Tf||^2 <= (n/2) * 2||f||^2 = Sum_all rows (f)

    with equality iff f is even, i.e. iff f already has depth >= 1.  SO B1's SECOND LAW
    SURVIVES -- for the TOTAL.  It fails for the OBSERVABLE.  That is the honest split
    and it is what the un-run kill test would have found.

(3) THE SUPPORT-SIZE MONOTONE.  On sets (as opposed to functions) the fold merges
    antipodal pairs, so |fold M| <= |M| with equality iff M ∩ (M + n/2) = empty.  The
    irreversibility is the MERGE, and support size is the combinatorial monotone behind
    the analytic one.  Verified exhaustively at n = 8, 16.

WHAT THIS SETTLES.  H should NOT be called a Hamiltonian on the evidence of dynamics --
it generates nothing and it is not conserved.  It is a q-indexed band observable.  The
quantity with the second-law behaviour is the total, and that theorem is already banked
under a different name.  This does NOT touch the separate collision in the handoff note
between R50.3's m_ell = 2^ell and band-energy mass; it removes one bad reason to think
they were the same kind of object.

BIT-GAIN ON harith: ZERO.
"""

import itertools

import numpy as np


def psum(f, n, r):
    """Row r of the function f on mu_n."""
    j = np.arange(n)
    return np.sum(f * np.exp(2j * np.pi * r * j / n))


def fold_fn(f, n):
    """(Tf)(y) = f(x) + f(-x) for y = x^2; on indices, j and j + n/2 land on j mod n/2."""
    h = n // 2
    return f[:h] + f[h:]


def check_row_doubling():
    print("CHECK 0: p_r(Tf) on mu_{n/2} equals p_{2r}(f) on mu_n  (EXACT, the mechanism)")
    worst = 0.0
    for n in (8, 16, 32, 64):
        for trial in range(8):
            rng = np.random.default_rng(1000 * n + trial)
            f = rng.normal(size=n) + 1j * rng.normal(size=n)
            Tf = fold_fn(f, n)
            for r in range(n // 2):
                worst = max(worst, abs(psum(Tf, n // 2, r) - psum(f, n, 2 * r)))
        print(f"   n={n:3d}: max |p_r(Tf) - p_{{2r}}(f)| over all r, 8 trials = {worst:.2e}")
    ok = worst < 1e-9
    print(f"   => row doubling holds exactly: {ok}")
    return ok


def check_band_not_monotone(n=32, q=4):
    print(f"\nCHECK 1: is H_q monotone under the fold?  (n={n}, q={q})")
    up = dn = 0
    ratios = []
    for trial in range(4000):
        rng = np.random.default_rng(trial)
        f = rng.normal(size=n) + 1j * rng.normal(size=n)
        Tf = fold_fn(f, n)
        Hf = sum(abs(psum(f, n, r)) ** 2 for r in range(1, q + 1))
        HTf = sum(abs(psum(Tf, n // 2, r)) ** 2 for r in range(1, q + 1))
        ratios.append(HTf / Hf)
        if HTf > Hf * (1 + 1e-9):
            up += 1
        elif HTf < Hf * (1 - 1e-9):
            dn += 1
    print(f"   H increased in {up}/4000 trials, decreased in {dn}/4000")
    print(f"   ratio H(Tf)/H(f):  min {min(ratios):.4f}   median "
          f"{np.median(ratios):.4f}   max {max(ratios):.4f}")
    print("   => H IS NOT MONOTONE in either direction.  It is a BAND OBSERVABLE:")
    print("      folding discards the odd rows and imports rows q+1..2q.")
    return up > 0 and dn > 0


def check_total_is_monotone():
    print("\nCHECK 2: the TOTAL spectral energy is monotone, and equals the norm bound")
    ok = True
    for n in (8, 16, 32, 64):
        worstgap, eqeven = 1e9, True
        for trial in range(200):
            rng = np.random.default_rng(7 * n + trial)
            f = rng.normal(size=n) + 1j * rng.normal(size=n)
            Tf = fold_fn(f, n)
            Ef = sum(abs(psum(f, n, r)) ** 2 for r in range(n))
            ETf = sum(abs(psum(Tf, n // 2, r)) ** 2 for r in range(n // 2))
            ok &= ETf <= Ef * (1 + 1e-9)
            worstgap = min(worstgap, Ef - ETf)
            # Parseval cross-check: total = n * ||f||^2
            assert abs(Ef - n * np.sum(np.abs(f) ** 2)) < 1e-7 * n
        # equality case: f even  <=>  f[:h] == f[h:]
        for trial in range(50):
            rng = np.random.default_rng(99 * n + trial)
            g = rng.normal(size=n // 2) + 1j * rng.normal(size=n // 2)
            f = np.concatenate([g, g])
            Tf = fold_fn(f, n)
            Ef = sum(abs(psum(f, n, r)) ** 2 for r in range(n))
            ETf = sum(abs(psum(Tf, n // 2, r)) ** 2 for r in range(n // 2))
            eqeven &= abs(Ef - ETf) < 1e-7 * n
        print(f"   n={n:3d}: total non-increasing: {ok};  equality on EVEN f: {eqeven};"
              f"  min slack over random f: {worstgap:.3f}")
        ok &= eqeven
    print("   => B1's second law SURVIVES for the total; this IS foldT_l2Sq_le rescaled.")
    return ok


def check_support_monotone():
    print("\nCHECK 3: support size is the combinatorial monotone (exhaustive)")
    ok = True
    for n in (8, 16):
        h = n // 2
        strict = 0
        total = 0
        for k in range(1, n + 1):
            for M in itertools.combinations(range(n), k):
                S = set(M)
                img = {j % h for j in S}
                total += 1
                if len(img) > len(S):
                    ok = False
                collides = any((j + h) % n in S for j in S)
                if len(img) < len(S):
                    strict += 1
                    if not collides:
                        ok = False
                elif collides:
                    ok = False
        print(f"   n={n:3d}: |fold M| <= |M| always: {ok};  strict on {strict}/{total}"
              f" configurations, exactly the antipodally-colliding ones")
    print("   => the irreversibility IS the antipodal merge.")
    return ok


if __name__ == "__main__":
    a = check_row_doubling()
    b = check_band_not_monotone()
    c = check_total_is_monotone()
    d = check_support_monotone()
    print(f"\nall four conclusive: {a and b and c and d}")
    print("VERDICT: H is a q-indexed BAND OBSERVABLE, not a Hamiltonian and not an")
    print("entropy.  The second-law monotone is the TOTAL (already banked as the l2")
    print("bound) and, combinatorially, the SUPPORT SIZE.  Rename accordingly.")
