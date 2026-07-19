#!/usr/bin/env python3
"""Direction (b), round 9: THE CROSSOVER -- the only informative measurement.

Rounds 1-8 forced a realisation that reframes the whole measurement program:

    slack = 1 AUTOMATICALLY in BOTH extreme regimes.

  * Deep DIAGONAL (w >= kappa, or domain too small to host excess):
    R_top = D_top and R_bot = D_bot, so rho = D-ratio = envelope, slack = 1.
    This is round 1's "beautiful rho -> 1 that measured nothing".
  * Deep GAS (w fixed, kappa = Theta(n)):
    R_top = N_top and R_bot = N_bot, so
    rho = N_top/(2^k N_bot) = 2^k/p^{w/2} = envelope, slack = 1.
    This is round 8's "slack = 1.0000" at n=32,64 -- the SAME trap in mirror
    image, and I nearly reported it as evidence.

So every corner-value of slack is a tautology.  The entire empirical content of
the fold recursion lives in the CROSSOVER band, where the diagonal ratio and the
annealed ratio are comparable:

    D(kappa,n) / (2^kappa D(kappa,n/2))   ~   2^kappa / p^{w/2}

Round 7's single genuinely informative number was exactly there: at
(n=16 -> 8, p=97, kappa=8) the two branches were 2.574 vs 2.639 -- the crossover
-- and slack = 1.0187.  That 2% is, as far as this program has measured, THE
per-rung constant of (b).

AND THE PRIZE REGIME SITS AT THE CROSSOVER.  At fixed w, kappa = Theta(n) is
always deep gas and the crossover kappa ~ 2w is a fixed small number; the two
are incompatible.  They become compatible exactly when w = Theta(n) -- which is
the prize regime, and also precisely where tabulation costs p^{Theta(n)}.
That is the structural reason rounds 1-8 kept landing in trivial corners.

WHAT THIS ROUND DOES: stop sampling corners.  For each (n, p), scan kappa finely,
locate the crossover kappa* (where |log D-ratio - log annealed| is minimised),
and report slack THERE.  Vary n and p so the crossover moves, and ask the only
question that matters: does the crossover slack stay bounded, and does it drift
with n or p?

rung: (w=2, mu_n) -> (w=1, mu_{n/2}); annealed ratio 2^kappa/p; cost p^2.

PREDICTIONS (registered before running):
C1: at the crossover, slack > 1 (a genuine overshoot, not a tautology), and it
    is SMALL -- predict slack* in [1.00, 1.10].
    FALSIFIED IF slack* <= 1.0 everywhere (then there is no overshoot at all and
    the telescoping of note sec 11.3 is exactly true), or if slack* > 1.10.
C2: slack* does NOT grow with n at fixed shape.  This is the (b)-critical trend:
    the tower multiplies one crossover factor per rung, so slack* must be
    bounded by an absolute constant.  FALSIFIED IF slack* trends upward in n.
C3: slack* does not grow with p either (the crossover kappa* ~ log_2 p moves
    right as p grows; the overshoot should not track it).
C4: away from kappa*, slack -> 1 from BELOW on the diagonal side and equals 1 on
    the gas side -- i.e. the slack profile is a single bump at kappa*, with the
    diagonal side FAVOURABLE (slack < 1).  This shape is the real claim: the
    recursion pays a small price only in a narrow band.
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


def primes_mod(n, lo, hi):
    out = []
    p = n * (lo // n) + 1
    while p <= hi:
        if p > lo and is_prime(p):
            out.append(p)
        p += n
    return out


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


def profile(n, p, kmax=34):
    ks = list(range(2, kmax + 1))
    lt = logsums(n, p, 2, ks)
    lb = logsums(n // 2, p, 1, ks)
    rows = []
    for k in ks:
        lR0 = lt[k] - 2 * math.log(p)
        lR1 = lb[k] - math.log(p)
        lrho = lR0 - k * math.log(2) - lR1
        ldr = (math.log(perm_diagonal(k, n)) - k * math.log(2)
               - math.log(perm_diagonal(k, n // 2)))
        lann = k * math.log(2) - math.log(p)
        lenv = max(ldr, lann)
        rows.append(dict(k=k, slack=math.exp(lrho - lenv),
                         gap=abs(ldr - lann), ldr=ldr, lann=lann))
    return rows


def main():
    print("=" * 108)
    print("ROUND 9 -- THE CROSSOVER: the only non-tautological measurement")
    print("  rung (w=2, mu_n) -> (w=1, mu_{n/2});  crossover = |log D-ratio - log 2^k/p| minimal")
    print("=" * 108)

    cases = []
    for n in (16, 32, 64):
        for p in primes_mod(n, 3 * n, 5000)[:60]:
            if p < 100:
                continue
            cases.append((n, p))
    # thin to a spread of p per n
    sel = []
    for n in (16, 32, 64):
        ps = [p for (m, p) in cases if m == n]
        if not ps:
            continue
        pick = [ps[0]]
        for target in (400, 1200, 3000, 4800):
            best = min(ps, key=lambda q: abs(q - target))
            if best not in pick:
                pick.append(best)
        sel += [(n, p) for p in sorted(pick)]

    results = []
    for (n, p) in sel:
        rows = profile(n, p)
        star = min(rows, key=lambda r: r["gap"])
        diag_side = [r for r in rows if r["ldr"] > r["lann"]]
        gas_side = [r for r in rows if r["lann"] > r["ldr"]]
        mx = max(rows, key=lambda r: r["slack"])
        results.append((n, p, star, mx, diag_side, gas_side))
        print(f"\n--- n={n:>3} p={p:>5}  (crossover at kappa*={star['k']}) ---")
        print(f"{'kappa':>5} {'slack':>8} {'side':>6}   " * 3)
        line = []
        for r in rows:
            side = "diag" if r["ldr"] > r["lann"] else "gas"
            mark = "*" if r["k"] == star["k"] else " "
            line.append(f"{r['k']:>5}{mark}{r['slack']:>7.4f} {side:>6}")
        for i in range(0, len(line), 3):
            print("   ".join(line[i:i + 3]))
        print(f"  slack at crossover kappa*={star['k']}: {star['slack']:.4f}   "
              f"| max slack over all kappa: {mx['slack']:.4f} at kappa={mx['k']}")
        if diag_side:
            print(f"  diagonal side: slack in "
                  f"[{min(r['slack'] for r in diag_side):.4f}, "
                  f"{max(r['slack'] for r in diag_side):.4f}]")
        if gas_side:
            print(f"  gas side:      slack in "
                  f"[{min(r['slack'] for r in gas_side):.4f}, "
                  f"{max(r['slack'] for r in gas_side):.4f}]")

    print()
    print("=" * 108)
    print("VERDICT")
    print("=" * 108)
    print(f"{'n':>5} {'p':>6} {'kappa*':>7} {'slack*':>9} {'max slack':>10} "
          f"{'at kappa':>9}")
    for (n, p, star, mx, _, _) in results:
        print(f"{n:>5} {p:>6} {star['k']:>7} {star['slack']:>9.4f} "
              f"{mx['slack']:>10.4f} {mx['k']:>9}")
    stars = [r[2]["slack"] for r in results]
    maxs = [r[3]["slack"] for r in results]
    print()
    print(f"C1: slack* range = [{min(stars):.4f}, {max(stars):.4f}];  "
          f"overall max slack = {max(maxs):.4f}")
    print(f"    {'CONFIRMED' if 1.0 < max(maxs) <= 1.10 else 'see numbers'} "
          f"(predicted a genuine but small overshoot in [1.00, 1.10])")
    print("C2 (n-trend at comparable p):")
    for p_t in sorted({r[1] for r in results}):
        row = [(r[0], r[3]["slack"]) for r in results if r[1] == p_t]
        if len(row) > 1:
            print(f"    p={p_t}: " + ", ".join(f"n={a}:{b:.4f}" for a, b in row))
    print("C3 (p-trend at fixed n):")
    for n_t in sorted({r[0] for r in results}):
        row = [(r[1], r[3]["slack"]) for r in results if r[0] == n_t]
        print(f"    n={n_t}: " + ", ".join(f"p={a}:{b:.4f}" for a, b in row))
    print("C4: see the per-case 'diagonal side' / 'gas side' ranges above --")
    print("    claim is diagonal side < 1 (favourable), gas side = 1 (tautology),")
    print("    single bump at the crossover.")


if __name__ == "__main__":
    main()
