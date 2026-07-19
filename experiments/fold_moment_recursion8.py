#!/usr/bin/env python3
"""Direction (b), round 8: PRIZE SCALING -- slack at fixed kappa/n as n grows,
   in the genuine boundary+gas corner.

Round 7 established composition over two rungs at ONE size (n=32, p=97).  The
prize needs Theta(log n) rungs at kappa/n = const, so the question that actually
matters is: does the per-rung constant stay bounded as n grows AT FIXED SHAPE
kappa/n?  Round 7 could not answer it (one size).

WHY THIS IS NOW REACHABLE (correcting sec 10.2 of the note):
sec 10.2 concluded "boundary+gas is computationally out of reach" -- but that was
computed for w=4 ONLY.  The crossover is kappa = 2w with finite-n threshold
n > (kappa!)^{1/(kappa-2w)}.  At w=2 the crossover is kappa=4, and at kappa=8
the threshold is 8!^{1/4} = 14.2, so n=16 already sits in gas AT BOUNDARY.
And the w=2 -> w=1 rung costs only p^2 (not p^4) to tabulate.

So the last rung of the tower -- which is also the rung where kappa/n is
LARGEST, i.e. the most stressed one -- is exactly the one we can scale.  That is
a lucky alignment and this round exploits it.

  rung:  (w=2, mu_n)  ->  (w=1, mu_{n/2})     [w=1 = additive energy = CLOSED]
  boundary shape: p ~ n^2 (smallest prime = 1 mod n with p >= n^2)
  n = 8, 16, 32, 64  with p = 73, 257, 1153, 4289

Ratios for this rung (from the general formula of round 7):
  annealed ratio = 2^kappa / p^{w/2} = 2^kappa / p
  diagonal ratio = D(kappa,n) / (2^kappa D(kappa,n/2))
  envelope = max(the two);  slack = rho / envelope.

PREDICTIONS (registered before running):
U1: boundary+gas IS reachable here -- some (n <= 64, kappa) shows N/D >= 1 at
    boundary shape, correcting sec 10.2's w=4-specific "unreachable".
    FALSIFIED IF N/D < 1 everywhere tested.
U2 [THE PRIZE-SCALING QUESTION]: at FIXED kappa/n, slack stays bounded as n
    grows 8 -> 64.  Predict slack <= 1.05 throughout and NO upward trend in n.
    FALSIFIED IF slack grows with n at fixed kappa/n -- that would say the
    per-rung constant is not absolute and (b)'s tower accumulates a growing
    factor, which is the one thing that kills it.
U3: slack <= 1 + eta with eta ~ 0.02 (round 7's crossover overshoot), including
    inside the genuine gas corner.  FALSIFIED IF eta must grow.
U4: the overshoot (slack > 1) localises at the diagonal/annealed CROSSOVER, i.e.
    where N/D ~ 1, and not in the deep-gas or deep-diagonal regions.  This would
    confirm round 7's reading that the ~2% is a crossover artefact rather than a
    systematic loss.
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


def boundary_prime(n):
    p = n * n
    p += (1 - p) % n
    while not is_prime(p):
        p += n
    return p


_dcache = {}


def perm_diagonal(kappa, N):
    if (kappa, N) in _dcache:
        return _dcache[(kappa, N)]
    total = 0

    def parts(rem, maxp, cur):
        nonlocal total
        if rem == 0:
            k = len(cur)
            if k > N:
                return
            ways_vals = math.perm(N, k)
            for v in Counter(cur).values():
                ways_vals //= math.factorial(v)
            multinom = math.factorial(kappa)
            for m in cur:
                multinom //= math.factorial(m)
            total += ways_vals * multinom * multinom
            return
        for m in range(min(rem, maxp), 0, -1):
            parts(rem - m, m, cur + [m])

    parts(kappa, kappa, [])
    _dcache[(kappa, N)] = total
    return total


def logsum_absP2_pow(n, p, w, kappas, chunk=2_000_000):
    """log( sum_t |P(t)|^{2 kappa} ) for each kappa, computed in log space to
    avoid overflow at large kappa.  Returns {kappa: log_sum}."""
    mu = subgroup(n, p)
    powmat = np.array([[pow(a, j, p) for a in mu] for j in range(1, w + 1)],
                      dtype=np.int64)
    ct = np.cos(2 * np.pi * np.arange(p) / p)
    st = np.sin(2 * np.pi * np.arange(p) / p)
    total = p ** w
    base = np.array([p ** (w - 1 - i) for i in range(w)], dtype=np.int64)
    # running max-normalised accumulation per kappa
    acc = {k: 0.0 for k in kappas}       # sum of exp(k*log|P|^2 - k*logmax)
    logmax = 2 * math.log(n)             # |P|^2 <= n^2 always
    for start in range(0, total, chunk):
        stop = min(start + chunk, total)
        idx = np.arange(start, stop, dtype=np.int64)
        t = (idx[:, None] // base[None, :]) % p
        ph = (t @ powmat) % p
        re = ct[ph].sum(axis=1)
        im = st[ph].sum(axis=1)
        a2 = re * re + im * im
        np.maximum(a2, 1e-300, out=a2)
        la2 = np.log(a2)
        for k in kappas:
            acc[k] += float(np.exp(k * (la2 - logmax)).sum())
    return {k: math.log(acc[k]) + k * logmax for k in kappas}


def main():
    print("=" * 122)
    print("ROUND 8 -- prize scaling of the LAST rung:  (w=2, mu_n) -> (w=1, mu_{n/2})")
    print("  boundary shape p ~ n^2;  slack at FIXED kappa/n as n grows")
    print("=" * 122)

    sizes = [(n, boundary_prime(n)) for n in (8, 16, 32, 64)]
    print("sizes: " + ", ".join(f"n={n} p={p} (n/sqrt p={n/math.sqrt(p):.3f})"
                                for n, p in sizes))
    print()

    alphas = (0.25, 0.5, 0.625, 1.0)
    table = {}
    any_gas = False
    for (n, p) in sizes:
        ks = sorted({max(2, int(round(a * n))) for a in alphas})
        ks = [k for k in ks if k <= 40]
        lg_top = logsum_absP2_pow(n, p, 2, ks)
        lg_bot = logsum_absP2_pow(n // 2, p, 1, ks)
        print(f"--- n={n:>3} p={p:>5} ---")
        print(f"{'kappa':>5} {'k/n':>5} {'log R_top':>11} {'log R_bot':>11} "
              f"{'rho':>11} {'D-ratio':>11} {'2^k/p':>10} {'envelope':>11} "
              f"{'slack':>8} {'N/D top':>10} {'regime':>9}")
        for k in ks:
            lR0 = lg_top[k] - 2 * math.log(p)
            lR1 = lg_bot[k] - math.log(p)
            lrho = lR0 - k * math.log(2) - lR1
            D0, D1 = perm_diagonal(k, n), perm_diagonal(k, n // 2)
            ldr = math.log(D0) - k * math.log(2) - math.log(D1)
            lann = k * math.log(2) - math.log(p)
            lenv = max(ldr, lann)
            slack = math.exp(lrho - lenv)
            lND = 2 * k * math.log(n) - 2 * math.log(p) - math.log(D0)
            ND = math.exp(lND) if lND > -700 else 0.0
            any_gas |= (ND >= 1.0)
            regime = ("gas" if lann > ldr + 0.1 else
                      "diag" if ldr > lann + 0.1 else "CROSSOVER")
            table[(n, k)] = (k / n, slack, ND, regime)
            print(f"{k:>5} {k/n:>5.3f} {lR0:>11.3f} {lR1:>11.3f} "
                  f"{math.exp(lrho) if lrho < 700 else float('inf'):>11.4g} "
                  f"{math.exp(ldr):>11.4g} {math.exp(lann):>10.4g} "
                  f"{math.exp(lenv):>11.4g} {slack:>8.4f} {ND:>10.3g} "
                  f"{regime:>9}")
        print()

    print("=" * 122)
    print("VERDICT")
    print("=" * 122)
    print(f"U1 (boundary+gas reachable at w=2): "
          f"{'CONFIRMED' if any_gas else 'REFUTED'}")
    print()
    print("U2 -- THE PRIZE-SCALING TEST: slack at FIXED kappa/n, as n grows")
    print(f"{'k/n target':>11} | " + " | ".join(f"n={n}" for n, _ in sizes))
    for a in alphas:
        row = f"{a:>11.3f} | "
        cells = []
        for (n, _) in sizes:
            k = max(2, int(round(a * n)))
            if (n, k) in table:
                cells.append(f"{table[(n,k)][1]:.4f}")
            else:
                cells.append("  --  ")
        row += " | ".join(f"{c:>6}" for c in cells)
        print(row)
    print()
    slacks = [v[1] for v in table.values()]
    print(f"U3: max slack = {max(slacks):.4f}, "
          f"eta = {max(0.0, max(slacks)-1):.4f} "
          f"({'CONFIRMED' if max(slacks) <= 1.05 else 'REFUTED'} vs 1.05)")
    over = [(nk, v) for nk, v in table.items() if v[1] > 1.0]
    print(f"U4: points with slack > 1: {len(over)}")
    for nk, v in sorted(over, key=lambda x: -x[1][1])[:8]:
        print(f"    n={nk[0]:>3} kappa={nk[1]:>3} k/n={v[0]:.3f} "
              f"slack={v[1]:.4f} N/D={v[2]:.3g} regime={v[3]}")
    if over:
        regs = Counter(v[3] for _, v in over)
        print(f"    regime breakdown of overshoots: {dict(regs)}")
        print("    U4 CONFIRMED if these concentrate at CROSSOVER, not deep gas/diag.")


if __name__ == "__main__":
    main()
