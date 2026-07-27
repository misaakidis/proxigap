#!/usr/bin/env python3
"""How much does the seed sandwich actually lose?

`Proxigap/Domain/Sandwich.lean` proves the upper half of `MILE.SEED.SANDWICH`:

    Lambda_max(m, w)  <=  sum_{J subset of range B} Psi(d, m - |J|d, w)
                      <=  2^B * Psi_max(d, w)

with Psi(d, s, w) = max_z #{ block-free S subset mu_n : |S| = s, E_w(S) = z }
and Psi_max the sup of Psi over seed sizes s <= n.

The Lean theorem says the inequality holds.  It says nothing about whether the
corpus's reading of it -- "the milestone reduces to Psi <= poly(n), losing only
the constant 2^B" -- is a *useful* reduction.  That is a question about slack,
and slack is measurable.

Run:  python3 experiments/seed_sandwich_slack.py
"""

from itertools import combinations
from math import comb

# ---------------------------------------------------------------- domain


def primitive_root_of_order(p, n):
    """A primitive n-th root of unity in F_p (n | p-1)."""
    assert (p - 1) % n == 0
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if all(pow(h, n // q, p) != 1 for q in prime_factors(n)):
            return h
    raise ValueError("no primitive root found")


def prime_factors(n):
    fs, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d)
            n //= d
        d += 1
    if n > 1:
        fs.add(n)
    return fs


def syndrome(idxs, powers, w, p):
    """E_w of the subset given by domain indices, as a tuple of w residues."""
    return tuple(sum(powers[r][i] for i in idxs) % p for r in range(1, w + 1))


# ---------------------------------------------------------------- census


def analyse(p, v, w):
    n = 2 ** v
    g = primitive_root_of_order(p, n)
    pts = [pow(g, i, p) for i in range(n)]
    powers = {r: [pow(a, r, p) for a in pts] for r in range(1, w + 1)}

    # d0(w) = least power of two exceeding w; B = n / d0
    d = 1
    while d <= w:
        d *= 2
    B = n // d
    # block j = { g^(j + B*i) : i < d } -- domain indices j + B*i
    blocks = [frozenset(j + B * i for i in range(d)) for j in range(B)]

    # full census over every subset, bucketed by (size, syndrome)
    lam = {}          # (m, z) -> count           all subsets
    psi = {}          # (s, z) -> count           block-free subsets only
    for mask in range(1 << n):
        idxs = [i for i in range(n) if mask >> i & 1]
        m = len(idxs)
        z = syndrome(idxs, powers, w, p)
        lam[(m, z)] = lam.get((m, z), 0) + 1
        s = frozenset(idxs)
        if not any(b <= s for b in blocks):
            psi[(m, z)] = psi.get((m, z), 0) + 1

    lam_max = {}
    for (m, z), c in lam.items():
        lam_max[m] = max(lam_max.get(m, 0), c)
    psi_at = {}
    for (s, z), c in psi.items():
        psi_at[s] = max(psi_at.get(s, 0), c)
    psi_max = max(psi_at.values())

    # the corpus's EXACT formula, for checking:
    #   Lambda_max(m) = max_z sum over block-free S with syn(S) = z
    #                          of C(B - t(S), (m - |S|)/d)
    # with t(S) the number of blocks S MEETS.  Rebuild the block-free
    # inventory keyed by (size, syndrome, blocks-met).
    inv = {}
    for mask in range(1 << n):
        s_idx = frozenset(i for i in range(n) if mask >> i & 1)
        if any(b <= s_idx for b in blocks):
            continue
        z = syndrome(sorted(s_idx), powers, w, p)
        t = sum(1 for b in blocks if b & s_idx)
        inv.setdefault(z, []).append((len(s_idx), t))

    exact = {}
    for m in range(n + 1):
        best = 0
        for z, entries in inv.items():
            tot = 0
            for size, t in entries:
                rest = m - size
                if rest < 0 or rest % d:
                    continue
                tot += comb(B - t, rest // d)
            best = max(best, tot)
        exact[m] = best

    return dict(n=n, d=d, B=B, g=g, lam_max=lam_max, psi_at=psi_at,
                psi_max=psi_max, exact=exact)


def report(p, v, w):
    r = analyse(p, v, w)
    n, d, B = r["n"], r["d"], r["B"]
    print(f"\np = {p}, n = {n}, w = {w}, g = {r['g']}   "
          f"d0 = {d}, B = {B}, 2^B = {2 ** B}")
    print(f"  Psi(d, s, w) by seed size s: "
          + ", ".join(f"{s}:{r['psi_at'][s]}" for s in sorted(r['psi_at'])))
    print(f"  Psi_max = {r['psi_max']}   ->   crude bound 2^B * Psi_max = "
          f"{2 ** B * r['psi_max']}")
    def psi_on_class(res):
        """max Psi(d, s, w) over seed sizes s = res (mod d) -- Sandwich.seedMaxOn."""
        return max((v for k, v in r["psi_at"].items() if k % d == res), default=0)

    print(f"  {'m':>3} {'Lam_max':>8} {'exact?':>7} {'sharp':>8} {'crude':>8} "
          f"{'1-size':>7} {'onCls':>6} {'dual':>6} {'sharp/Lam':>10} {'crude/Lam':>10}")
    bad_exact, bad_1size = [], []
    for m in range(1, n + 1):
        lm = r["lam_max"].get(m, 0)
        # sharp bound: sum over J subset of range B of Psi(d, m - |J|d, w)
        sharp = sum(comb(B, t) * r["psi_at"].get(m - t * d, 0)
                    for t in range(B + 1) if m - t * d >= 0)
        crude = 2 ** B * r["psi_max"]
        # the corpus's single-size reading: 2^B * Psi(d, m mod d, w)
        one = 2 ** B * r["psi_at"].get(m % d, 0)
        ok = "yes" if r["exact"][m] == lm else f"NO({r['exact'][m]})"
        if r["exact"][m] != lm:
            bad_exact.append(m)
        if one < lm:
            bad_1size.append(m)
        if lm == 0:
            continue
        # Sandwich.lambdaMax_le_seedMaxOn vs DualSweep.lambdaMax_le_seedMaxOn_compl
        oncls = 2 ** B * psi_on_class(m % d)
        dual = 2 ** B * psi_on_class((n - m) % d)
        print(f"  {m:>3} {lm:>8} {ok:>7} {sharp:>8} {crude:>8} {one:>7} "
              f"{oncls:>6} {dual:>6} {sharp / lm:>10.2f} {crude / lm:>10.2f}")
    wins = [m for m in range(1, n + 1)
            if r["lam_max"].get(m, 0)
            and 2 ** B * psi_on_class((n - m) % d) < 2 ** B * psi_on_class(m % d)]
    print(f"  exact formula fails at m in {bad_exact or 'none'}; "
          f"single-size 2^B*Psi(m mod d) violated at m in {bad_1size or 'none'}")
    print(f"  duality (DualSweep.lambdaMax_le_seedMaxOn_compl) strictly wins at "
          f"m in {wins or 'none'}")


if __name__ == "__main__":
    # w = 2, d0 = 4, B = 4 -- the corpus's B = 4 framing, at the two primes
    # where the aligned condensate sweep found the largest excess.
    for p in (97, 113, 193):
        report(p, 4, 2)
    # w = 4, d0 = 8, B = 2 at n = 16: fewer blocks, so a much smaller constant
    report(97, 4, 4)
