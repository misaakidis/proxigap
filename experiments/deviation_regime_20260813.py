#!/usr/bin/env python3
r"""THE FLAT-WEIGHT CELL IN THE LARGE-DEVIATION REGIME.

FLATWEIGHT sec 5 item 1.  Every previous measurement had main term >> 1.  The
prize lives where the annealed prediction is O(1) or below.  This script crosses
that line, exactly.

OBJECT.  Z(n,p) = #{eps in {+-1}^L : sum_{i<L} eps_i w^i = 0 in F_p}, L = n/2,
w of exact order n = 2^b.  There are NO char-0 solutions in this cell, so every
solution is an accidental: the count IS the deviation being tested.

ORBIT GRANULARITY [proved].  The negacyclic shift S(eps) = (-eps_{L-1}, eps_0,
..., eps_{L-2}) multiplies the sum by w, so it permutes solutions; S^L = -1, so
S has order n.  The action is FREE: a nontrivial stabiliser in the cyclic group
<S> of 2-power order must contain its unique involution S^L = -1, and
S^L eps = -eps != eps.  Hence n | Z always, and the natural unit is the ORBIT:
        obs := Z/n,      lambda := 2^L / (n p)      (annealed orbit count).
lambda = 1 at p = 2^L/n -- a small, reachable prime.  For n = 32 that is
p = 2048; for n = 64 it is p ~ 6.7e7.  BOTH are crossable.

COST.  Meet-in-the-middle: build the 2^{L/2} partial sums of each half by
repeated doubling, then match.  Cost is INDEPENDENT of p, so thousands of primes
are affordable and the whole crossing can be swept.

NULL.  The 2^L/n orbits each vanish with "probability" 1/p, so obs ~
Poisson(lambda).  Tested three ways: total mass (sum obs vs sum lambda), hit
rate (#primes with obs >= 1 vs sum (1 - e^-lambda)), and the count histogram.

HEIGHT CUTOFF (Theorem S).  A solution has ||d||^2 = L, and p | N(E(zeta_n))
with 0 < |N| <= L^{L/2}, so there are NO solutions once p > L^{L/2}
(= 2^32 for n = 32).  Both sweeps stay far below that, so what is measured here
is pure transversality, not the height obstruction.

PRE-REGISTERED: if transversality holds into the deviation regime, the ratios
are 1 within Poisson error.  I do NOT have a prediction for the sign of any
deviation -- last round the flat-weight error was far below square-root at large
main, which is evidence for, but not proof of, matching here.
"""
import math
import random
from collections import Counter


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w


def half_sums(ys, p):
    """All sums of +-y over ys, by doubling.  Returns a list of residues."""
    out = [0]
    for y in ys:
        out = [s + y for s in out] + [s - y for s in out]
    return [s % p for s in out]


def flat_Z(n, p, want_witnesses=False):
    """Exact Z by meet-in-the-middle; optionally return solution sign patterns."""
    w = gen(p, n)
    L = n // 2
    ys = [pow(w, i, p) for i in range(L)]
    h = L // 2
    lo = half_sums(ys[:h], p)
    hi = half_sums(ys[h:], p)
    tab = Counter(lo)
    Z = 0
    wits = []
    for mask, s in enumerate(hi):
        c = tab.get((-s) % p, 0)
        if c:
            Z += c
            if want_witnesses:
                for m2, s2 in enumerate(lo):
                    if s2 == (-s) % p:
                        wits.append((m2, mask))
    return (Z, wits) if want_witnesses else Z


def sweep(n, primes, label):
    L = n // 2
    lam_num = (1 << L) / n
    rows = []
    for p in primes:
        Z = flat_Z(n, p)
        assert Z % n == 0, f"orbit granularity failed at p={p}: Z={Z}"
        rows.append((p, Z // n, lam_num / p))
    print(f"\n  {label}:  n = {n}, L = {L}, lambda = 2^{L}/({n}p),"
          f" lambda = 1 at p = {(1 << L) // n}")
    print(f"  {'lambda band':>16} {'#primes':>8} {'sum lambda':>11} {'observed':>9}"
          f" {'obs/exp':>8} {'#p with hit':>12} {'exp hits':>9} {'hit ratio':>10}")
    bands = [(4.0, 1e9), (1.0, 4.0), (0.25, 1.0), (0.06, 0.25), (0.0, 0.06)]
    tot_o = tot_l = 0
    for lo_b, hi_b in bands:
        sel = [r for r in rows if lo_b <= r[2] < hi_b]
        if not sel:
            continue
        sl = sum(r[2] for r in sel)
        so = sum(r[1] for r in sel)
        hits = sum(1 for r in sel if r[1] > 0)
        ehits = sum(1 - math.exp(-r[2]) for r in sel)
        tot_o += so
        tot_l += sl
        nm = f"[{lo_b:g}, {hi_b:g})" if hi_b < 1e8 else f">= {lo_b:g}"
        print(f"  {nm:>16} {len(sel):>8} {sl:>11.2f} {so:>9} "
              f"{(so / sl if sl else float('nan')):>8.3f} {hits:>12} {ehits:>9.2f}"
              f" {(hits / ehits if ehits else float('nan')):>10.3f}")
    print(f"  {'TOTAL':>16} {len(rows):>8} {tot_l:>11.2f} {tot_o:>9}"
          f" {tot_o / tot_l:>8.3f}")
    # Poisson histogram over the deviation-regime primes only
    dev = [r for r in rows if r[2] < 1.0]
    if dev:
        hist = Counter(r[1] for r in dev)
        exp = Counter()
        for _, _, lam in dev:
            for k in range(0, 6):
                exp[k] += math.exp(-lam) * lam ** k / math.factorial(k)
        print(f"  deviation regime only (lambda < 1): {len(dev)} primes,"
              f" sum lambda = {sum(r[2] for r in dev):.2f}")
        print(f"    {'orbits k':>9} " + " ".join(f"{k:>9}" for k in range(5)))
        print(f"    {'observed':>9} " + " ".join(f"{hist.get(k, 0):>9}" for k in range(5)))
        print(f"    {'Poisson':>9} " + " ".join(f"{exp[k]:>9.2f}" for k in range(5)))
    return rows


def main():
    print("=" * 104)
    print("THE FLAT-WEIGHT CELL ACROSS THE DEVIATION THRESHOLD")
    print("=" * 104)

    # ---- n = 32: full sweep of every admissible prime across the crossing
    ps32 = [p for p in range(97, 300000, 32) if is_prime(p)]
    rows32 = sweep(32, ps32, "FULL SWEEP (every prime = 1 mod 32 up to 3e5)")

    # structure diagnostic on the deviation-regime solutions
    deep = [(p, o) for (p, o, lam) in rows32 if lam < 1.0 and o > 0]
    print(f"\n  Deviation-regime primes with a solution: {len(deep)}"
          f"  (largest p = {max(p for p, _ in deep) if deep else None})")
    pc = Counter()
    for p, _ in deep[:40]:
        _, wits = flat_Z(32, p, want_witnesses=True)
        for m2, mask in wits:
            pc[bin(m2).count('1') + bin(mask).count('1')] += 1
    tot = sum(pc.values())
    print(f"  popcount(eps) histogram over {tot} witness vectors (L = 16):")
    print(f"    {'popcount':>9} " + " ".join(f"{k:>6}" for k in range(4, 13)))
    print(f"    {'observed':>9} " + " ".join(f"{pc.get(k, 0):>6}" for k in range(4, 13)))
    print(f"    {'binomial':>9} " + " ".join(
        f"{tot * math.comb(16, k) / 2 ** 16:>6.1f}" for k in range(4, 13)))

    # ---- n = 64: sampled bands straddling lambda = 1 (p ~ 6.7e7)
    bands, want = [], [(int(2.2e7), 60), (int(6.7e7), 90), (int(3.0e8), 90)]
    for start, cnt in want:
        p, got = start - start % 64 + 1, 0
        while got < cnt:
            if is_prime(p):
                bands.append(p)
                got += 1
            p += 64
    sweep(64, bands, "SAMPLED BANDS (primes = 1 mod 64 straddling lambda = 1)")

    print("\n  obs/exp = observed orbits / annealed orbits;  hit ratio = primes with a")
    print("  solution / Poisson prediction.  Both = 1 means transversality holds INTO")
    print("  the large-deviation regime -- the regime the prize actually lives in.")


if __name__ == "__main__":
    main()
