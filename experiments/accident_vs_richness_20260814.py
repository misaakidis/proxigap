#!/usr/bin/env python3
r"""BRAINSTORM FOLLOW-UP: was q=97 -- the field this whole session's
CAT/skeleton-richness experiments (agreement_coset_20260814.py,
coset_shortening_20260814.py) were run on -- special because it happens to
be a (16,1) ACCIDENT PRIME (A(97) = 480, W(16,1,97) = 736 vs comb 256), not
because it was an arbitrary lucky pick?

There are exactly 21 primes p = 1 mod 16 up to 1200, but only 11 of them
are (16,1) accidents (max 881); the other 10 are genuine non-accident
controls INTERLEAVED with the accidents by size (e.g. 241 is an accident,
257 immediately after is not).  This gives a clean, magnitude-matched
comparison: does the "beyond-Johnson skeleton richness" measured all week
via monomial-pencil scans track accident status A(p), or just prime size?

Richness metric, reused verbatim from agreement_coset_20260814.py's
witness_sets/report machinery: for k=2 monomial pencils (mono(a), mono(b))
on the RS code RS[F_p, mu_16, k], count how many gamma achieve MAX
agreement >= L with SOME point of the pencil; sum over all (a,b) pencils.
This is exactly the "rich pencil" count that made q=97, L=5 the season's
productive cell.
"""
import numpy as np


def mr_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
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


def W1(p, M=16):
    w = pow(primitive_root(p), (p - 1) // M, p)
    x = np.array([pow(w, c, p) for c in range(M)], dtype=np.int64)

    def half(rows):
        S = np.zeros(1, dtype=np.int64)
        for r in rows:
            S = np.concatenate([(S + r) % p, (S - r) % p])
        return S

    lo = np.sort(half(x[:M // 2]))
    hi = (p - half(x[M // 2:])) % p
    return int((np.searchsorted(lo, hi, "right")
                - np.searchsorted(lo, hi, "left")).sum())


def richness(p, N=16, L=5):
    """Exact reuse of agreement_coset_20260814.py's witness_sets construction,
    summed over ALL k=2 monomial pencils 2 <= b < a < N: total (gamma, pencil)
    hits with max agreement >= L, and the number of DISTINCT witness
    agreement sets those hits produce (richness in two senses)."""
    w = pow(primitive_root(p), (p - 1) // N, p)
    dom = np.array([pow(w, i, p) for i in range(N)], dtype=np.int64)
    c0, c1 = np.meshgrid(np.arange(p), np.arange(p), indexing="ij")
    CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :])
          % p).astype(np.int64)
    mono = {a: np.array([pow(int(x), a, p) for x in dom], dtype=np.int64)
            for a in range(N)}
    gam = np.arange(p, dtype=np.int64)
    total_hits = 0
    witness_sets = set()
    for a in range(2, N):
        for b in range(2, a):
            f1, f2 = mono[a], mono[b]
            P = ((f1[None, :] + gam[:, None] * f2[None, :]) % p)
            agree = (CW[:, None, :] == P[None, :, :]).sum(axis=2)
            hits = np.nonzero(agree.max(axis=0) >= L)[0]
            total_hits += len(hits)
            for g_ in hits:
                for wI in np.nonzero(agree[:, g_] >= L)[0]:
                    witness_sets.add(frozenset(
                        np.nonzero(CW[wI] == P[g_])[0].tolist()))
    return total_hits, len(witness_sets)


def main():
    M = 16
    accidents = [17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881]
    all_primes = [p for p in range(17, 1200, 16)
                  if p % 16 == 1 and mr_prime(p)]
    controls = sorted(set(all_primes) - set(accidents))

    print("=" * 100)
    print("richness(p, L=5) vs accident status A(p) at M = 16, k = 2 monomial pencils")
    print("=" * 100)
    print(f"    {'p':>6} {'A(p)=W-256':>11} {'accident?':>10}"
          f" {'total hits':>11} {'#witness sets':>14}")
    rows = []
    for p in sorted(set(accidents) | set(controls)):
        if p > 260:   # the p^3*16-byte broadcast in richness() caps p here
            continue
        Ap = W1(p, M) - 256
        hits, nsets = richness(p, M, L=5)
        is_acc = p in accidents
        rows.append((p, Ap, is_acc, hits, nsets))
        print(f"    {p:>6} {Ap:>11,} {str(is_acc):>10} {hits:>11,} {nsets:>14,}")

    acc_rows = [r for r in rows if r[2]]
    ctl_rows = [r for r in rows if not r[2]]
    if acc_rows and ctl_rows:
        acc_hits = [r[3] for r in acc_rows]
        ctl_hits = [r[3] for r in ctl_rows]
        print(f"\n  mean total-hits, accident primes ({len(acc_rows)}):"
              f" {sum(acc_hits) / len(acc_hits):.1f}")
        print(f"  mean total-hits, control primes  ({len(ctl_rows)}):"
              f" {sum(ctl_hits) / len(ctl_hits):.1f}")

    # magnitude-matched pair(s): accident vs control, adjacent in size
    print("\n  magnitude-matched adjacent pairs (accident, next control):")
    for p_acc, p_ctl in [(241, 257)]:
        if p_ctl > 260:
            continue
        Aa = W1(p_acc, M) - 256
        Ac = W1(p_ctl, M) - 256
        ha, na = richness(p_acc, M, L=5)
        hc, nc = richness(p_ctl, M, L=5)
        print(f"    {p_acc} (A={Aa}, hits={ha}, sets={na})  vs  "
              f"{p_ctl} (A={Ac}, hits={hc}, sets={nc})")


if __name__ == "__main__":
    main()
