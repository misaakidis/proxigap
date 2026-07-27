#!/usr/bin/env python3
"""What does `t`-block elimination buy, once the averaging step is proved?

`Proxigap/Domain/Averaging.lean` closes `G-AVERAGING`: for every `t <= B`,

    t*m < (w+1)*B    ==>    Lambda_max(m,w) <= C(B,t) * 2^((B-t)*d)

with `d = d0(w)` the least power of two exceeding `w` and `B = n/d`.  The
theorem is unconditional; this script answers what the theorem does not: how
good is the bound at the best admissible `t`, and against what?

Two baselines, both proved in the same directory:

    Lambda_max <= C(n, m)            Averaging.lambdaMax_le_choose
    Lambda_max <= B * 2^((B-1)d)     Elimination.lambdaMax_le_injectivity

and one floor, also proved:

    C(B,t) * 2^((B-t)d) >= 2^d0(w)   Averaging.two_pow_le_tblock   (for m > w)

The answer has two halves.  When `w` is comparable to `n/B` -- the corpus's
`B = 4` framing -- `t`-block wins, by a lot, and sits essentially ON the
`2^d0` floor.  When `w` is small, `B` is huge, the floor is low but
unreachable, and plain counting `C(n,m)` wins instead.  Neither half is
`poly(n)`: the floor `2^d0(w) > 2^w` is exponential whenever `w` is, which it
is throughout the open window (`w = 2*gamma*n`).

Rows with `min(m, n-m) <= w` are excluded throughout: there
`Ew_inj_of_card_le` (via `Duality.lambdaMax_compl`) already gives
`Lambda_max = 1`, so any bound "wins" vacuously.

Run:  python3 experiments/tblock_optimal_t.py
"""

from math import comb, log2


def d0(w):
    """Least power of two exceeding w."""
    d = 1
    while d <= w:
        d *= 2
    return d


def best_tblock(n, d, w, m):
    """(log2 bound, t) at the best admissible t, or None if none is admissible.

    Duality (Domain/Duality.lean) lets the occupancy hypothesis be tested at
    min(m, n-m); Averaging.lambdaMax_le_tblock_compl is that composition.
    """
    B = n // d
    mm = min(m, n - m)
    cands = []
    for t in range(0, B + 1):
        if t * mm >= (w + 1) * B:
            continue
        c = comb(B, t)
        if c == 0:
            continue
        cands.append((log2(c) + (B - t) * d, t))
    return min(cands) if cands else None


def sweep(n, ws, label):
    print(f"\n{label}   n = {n}")
    print(f"  {'w':>6} {'d0':>6} {'B':>5} {'m*':>6} {'t*':>4} "
          f"{'t-block':>9} {'floor 2^d0':>11} {'C(n,m)':>9} {'inject':>8} {'winner':>8}")
    for w in ws:
        d = d0(w)
        B = n // d
        if B < 2:
            continue
        rows = []
        for m in range(w + 1, n - w):
            if min(m, n - m) <= w:
                continue
            r = best_tblock(n, d, w, m)
            if r is None:
                continue
            b, t = r
            cnm = log2(comb(n, m))
            inj = (B - 1) * d + log2(B)
            rows.append((b - min(cnm, inj), b, t, m, cnm, inj))
        if not rows:
            continue
        _, b, t, m, cnm, inj = min(rows)
        winner = "t-block" if b < min(cnm, inj) else ("C(n,m)" if cnm <= inj else "inject")
        print(f"  {w:>6} {d:>6} {B:>5} {m:>6} {t:>4} "
              f"{b:>9.1f} {d:>11} {cnm:>9.1f} {inj:>8.1f} {winner:>8}")


def sweep_fixed_m(n, ws, frac):
    """The same comparison at a fixed, milestone-shaped agreement m = frac*n."""
    m = int(n * frac)
    print(f"\nfixed m = {m} (= {frac}*n)   n = {n}")
    print(f"  {'w':>6} {'d0':>6} {'B':>5} {'t*':>4} "
          f"{'t-block':>9} {'floor 2^d0':>11} {'C(n,m)':>9} {'inject':>8} {'winner':>8}")
    for w in ws:
        d = d0(w)
        B = n // d
        if B < 2 or min(m, n - m) <= w:
            continue
        r = best_tblock(n, d, w, m)
        if r is None:
            continue
        b, t = r
        cnm = log2(comb(n, m))
        inj = (B - 1) * d + log2(B)
        winner = "t-block" if b < min(cnm, inj) else ("C(n,m)" if cnm <= inj else "inject")
        print(f"  {w:>6} {d:>6} {B:>5} {t:>4} "
              f"{b:>9.1f} {d:>11} {cnm:>9.1f} {inj:>8.1f} {winner:>8}")


if __name__ == "__main__":
    for n in (256, 1024, 4096):
        # the corpus's regime: few blocks, so d0 ~ n/B and w is linear in n
        sweep(n, [n // B - 1 for B in (2, 4, 8, 16, 32)],
              "few blocks (the MILE.TBLOCK / B=4 regime)")
        # the milestone-shaped regime: w small, so d0 small and B huge
        sweep(n, [1, 3, 7, 15, 31], "many blocks (small w)")
    # optimising over m hides that the milestone-shaped point m = n/2 is the
    # hard one: there small w loses to plain counting outright.
    for n in (256, 1024, 4096):
        sweep_fixed_m(n, [1, 3, 7, 15, 31, 63, 127, n // 8 - 1, n // 4 - 1], 0.5)
