#!/usr/bin/env python3
"""Direction (b), round 10: is the crossover bump REAL, or an artefact of max()?

Round 9 found the one non-tautological signal in the whole program: a slack
overshoot localised at the diagonal/annealed crossover, growing with kappa/n
(eta = 0 for kappa/n <~ 0.5, up to 0.0176 at kappa/n = 1.25).  Since kappa/n
doubles every rung (note sec 11.2) and the prize regime starts at kappa/n =
Theta(1), that trend is the sharpest risk to (b) found so far.

BUT the envelope used throughout rounds 3-9 was
    envelope = max( D-ratio , annealed-ratio ),
and max() has a KINK exactly where the two branches cross.  A smooth two-term
model R ~ D + N has no kink.  So the bump may be pure bookkeeping.

THE TEST.  Replace the envelope by the smooth one:
    envelope_smooth = (D_0 + N_0) / (2^kappa (D_1 + N_1))
under which
    slack_smooth = rho / envelope_smooth
                 = ( R_0/(D_0+N_0) ) / ( R_1/(D_1+N_1) ).
So slack_smooth is just "how well R = D+N predicts the top" divided by the same
at the bottom.  If R ~ D+N holds at both levels, slack_smooth == 1 IDENTICALLY
and the round-9 bump was never arithmetic.

  D = exact permutation diagonal;  N_0 = n^{2k}/p^w,  N_1 = (n/2)^{2k}/p^{w/2}.
  rung: (w=2, mu_n) -> (w=1, mu_{n/2}).

PREDICTIONS (registered before running):
S1: slack_smooth is much closer to 1 than slack_max at the crossover -- predict
    the bump shrinks by at least 5x.  FALSIFIED IF slack_smooth keeps a bump of
    the same size (then the overshoot is REAL arithmetic, and sec 12.5's risk to
    (b) stands as stated).
S2: the residual |R/(D+N) - 1| is small at BOTH levels and largest at the
    crossover -- i.e. D+N slightly UNDER-counts there (both regimes contribute
    and the true count exceeds the naive sum, or falls short).  Report the
    signed residual at each level: this says WHICH level drives the bump.
S3: on the deep-diagonal side slack_smooth stays well below 1 (the genuinely
    favourable region of round 9 survives the change of envelope -- it is not
    an artefact).  FALSIFIED IF the favourable region also collapses to 1,
    which would mean rounds 3-9 measured only envelope choice, nothing else.
"""

import math
from collections import Counter

import numpy as np


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


_dc = {}


def perm_diagonal(kappa, N):
    if (kappa, N) in _dc:
        return _dc[(kappa, N)]
    total = 0

    def parts(rem, maxp, cur):
        nonlocal total
        if rem == 0:
            if len(cur) > N:
                return
            wv = math.perm(N, len(cur))
            for v in Counter(cur).values():
                wv //= math.factorial(v)
            mn = math.factorial(kappa)
            for m in cur:
                mn //= math.factorial(m)
            total += wv * mn * mn
            return
        for m in range(min(rem, maxp), 0, -1):
            parts(rem - m, m, cur + [m])

    parts(kappa, kappa, [])
    _dc[(kappa, N)] = total
    return total


def logsums(n, p, w, kappas, chunk=2_000_000):
    mu = subgroup(n, p)
    powmat = np.array([[pow(a, j, p) for a in mu] for j in range(1, w + 1)],
                      dtype=np.int64)
    ct = np.cos(2 * np.pi * np.arange(p) / p)
    st = np.sin(2 * np.pi * np.arange(p) / p)
    total = p ** w
    base = np.array([p ** (w - 1 - i) for i in range(w)], dtype=np.int64)
    acc = {k: 0.0 for k in kappas}
    lmax = 2 * math.log(n)
    for s0 in range(0, total, chunk):
        s1 = min(s0 + chunk, total)
        idx = np.arange(s0, s1, dtype=np.int64)
        t = (idx[:, None] // base[None, :]) % p
        ph = (t @ powmat) % p
        a2 = ct[ph].sum(axis=1) ** 2 + st[ph].sum(axis=1) ** 2
        np.maximum(a2, 1e-300, out=a2)
        la = np.log(a2)
        for k in kappas:
            acc[k] += float(np.exp(k * (la - lmax)).sum())
    return {k: math.log(acc[k]) + k * lmax for k in kappas}


def lse(a, b):
    m = max(a, b)
    return m + math.log(math.exp(a - m) + math.exp(b - m))


def main():
    print("=" * 122)
    print("ROUND 10 -- is the crossover bump REAL, or a max() artefact?")
    print("  slack_max    = rho / max(D-ratio, annealed)      [rounds 3-9]")
    print("  slack_smooth = (R_0/(D_0+N_0)) / (R_1/(D_1+N_1)) [two-term model]")
    print("=" * 122)

    cases = [(16, 401), (16, 1201), (16, 3041), (16, 3697), (32, 1217)]
    worst_max, worst_smooth = 0.0, 0.0
    for (n, p) in cases:
        ks = list(range(2, 35))
        lt = logsums(n, p, 2, ks)
        lb = logsums(n // 2, p, 1, ks)
        print(f"\n--- n={n} p={p} ---")
        print(f"{'kappa':>5} {'k/n':>5} {'slack_max':>10} {'slack_smth':>11} "
              f"{'R0/(D0+N0)':>11} {'R1/(D1+N1)':>11} {'side':>10}")
        for k in ks:
            lR0 = lt[k] - 2 * math.log(p)
            lR1 = lb[k] - math.log(p)
            lrho = lR0 - k * math.log(2) - lR1
            lD0, lD1 = math.log(perm_diagonal(k, n)), math.log(perm_diagonal(k, n // 2))
            lN0 = 2 * k * math.log(n) - 2 * math.log(p)
            lN1 = 2 * k * math.log(n // 2) - math.log(p)
            ldr = lD0 - k * math.log(2) - lD1
            lann = k * math.log(2) - math.log(p)
            lenv_max = max(ldr, lann)
            lenv_sm = lse(lD0, lN0) - k * math.log(2) - lse(lD1, lN1)
            s_max = math.exp(lrho - lenv_max)
            s_sm = math.exp(lrho - lenv_sm)
            r0 = math.exp(lR0 - lse(lD0, lN0))
            r1 = math.exp(lR1 - lse(lD1, lN1))
            side = ("diag" if ldr > lann + 0.1 else
                    "gas" if lann > ldr + 0.1 else "CROSSOVER")
            if s_max > worst_max:
                worst_max = s_max
            if s_sm > worst_smooth:
                worst_smooth = s_sm
            if side == "CROSSOVER" or abs(s_max - 1) > 0.002 or k % 6 == 0:
                print(f"{k:>5} {k/n:>5.2f} {s_max:>10.4f} {s_sm:>11.4f} "
                      f"{r0:>11.4f} {r1:>11.4f} {side:>10}")

    print()
    print("=" * 122)
    print("VERDICT")
    print("=" * 122)
    print(f"max slack_max    over all tested = {worst_max:.4f}  "
          f"(bump = {worst_max-1:+.4f})")
    print(f"max slack_smooth over all tested = {worst_smooth:.4f}  "
          f"(bump = {worst_smooth-1:+.4f})")
    if worst_max - 1 > 0:
        shrink = (worst_max - 1) / max(1e-9, abs(worst_smooth - 1))
        print(f"S1: bump shrinks by {shrink:.1f}x under the smooth envelope "
              f"({'CONFIRMED' if shrink >= 5 else 'REFUTED'} vs predicted >=5x)")
    print("S2: read the R0/(D0+N0) and R1/(D1+N1) columns -- whichever departs")
    print("    from 1.0 at the crossover is the level driving the bump.")
    print("S3: check that slack_smooth stays << 1 on the 'diag' rows (the")
    print("    favourable region must survive the change of envelope).")


if __name__ == "__main__":
    main()
