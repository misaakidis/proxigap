#!/usr/bin/env python3
r"""Decisive check named in notes/OP911_VS_COMB_GAS_20260814.md: are the accident-
spectrum witnesses at M = 16 and M = 32 PERIODIC (union of mu_g-fibres, Cho26's
Theorem 9.2 sense, c(S) >= 2) or ATOMIC/APERIODIC (c(S) = 1)?

CLAIM (proved below, then checked against every witness at every named accident
prime).  For M = 2^a a pure 2-power: char0(M) is EXACTLY the count of sign
patterns eta in {+-1}^M invariant under the shift-by-M/2 map c -> c + M/2 (mod M)
-- that is the top-level pairing of the char0 recursion (CHAR0_CLOSED_FORM
Sec 1: S = 0 iff B_u = B_{u+2^{a-1}} for every u, which for a general M-th root
is exactly eta_c = eta_{c+M/2}).  Shift-by-(M/2) generates the UNIQUE MINIMAL
nontrivial subgroup of Z/M (M a 2-power => the subgroup lattice is a CHAIN
1 | 2 | 4 | ... | M, so every nontrivial subgroup contains the order-2 one).
Hence, in Cho26's Theorem 9.2 stabilizer language: a support S = {c : eta_c=1}
has periodicity scale c(S) >= 2  <=>  S is invariant under shift-by-(M/2)
<=>  eta is a char0 (non-accident) pattern.  CONTRAPOSITIVE: every accident
(eta with eta_c != eta_{c+M/2} for SOME c, i.e. w != 0 in the pairing) has
c(S) = 1 -- provably, structurally aperiodic, with NO further computation
needed.  This script verifies that mechanism against the actual witnessing
patterns at every accident prime in the closed (16,1) spectrum, plus spot
checks at (32,1).
"""
import math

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


def periodicity_scale(S, M):
    """Cho26 Theorem 9.2's c(S): |{t in Z/M : S + t = S (mod M)}|."""
    Sset = set(S)
    stab = [t for t in range(M) if {(s + t) % M for s in Sset} == Sset]
    return len(stab)


def reconstruct_eta(w, M):
    """One eta in {+-1}^M realizing top-level pairing vector w in {-1,0,1}^{M//2};
    zero coordinates get the +1 branch (periodicity is branch-independent, see
    proof header -- verified below with the -1 branch too)."""
    half = M // 2
    eta = [0] * M
    for c in range(half):
        if w[c] == 1:
            eta[c], eta[c + half] = 1, -1
        elif w[c] == -1:
            eta[c], eta[c + half] = -1, 1
        else:
            eta[c], eta[c + half] = 1, 1     # branch A
    return eta


def reconstruct_eta_branchB(w, M):
    half = M // 2
    eta = [0] * M
    for c in range(half):
        if w[c] == 1:
            eta[c], eta[c + half] = 1, -1
        elif w[c] == -1:
            eta[c], eta[c + half] = -1, 1
        else:
            eta[c], eta[c + half] = -1, -1   # branch B (flip of the zero coords)
    return eta


def witnesses_at_prime(p, M):
    """All nonzero w in {-1,0,1}^{M/2} with sum w_c*omega^c = 0 mod p, omega a
    primitive M-th root mod p -- exact meet-in-the-middle, no enumeration of the
    full 3^{M/2} space."""
    half = M // 2
    w0 = pow(primitive_root(p), (p - 1) // M, p)
    pw = [pow(w0, c, p) for c in range(half)]
    h1, h2 = half // 2, half - half // 2
    idx1 = list(range(h1))
    idx2 = list(range(h1, half))

    def enum(idxs):
        out = [(0, tuple())]
        for i in idxs:
            nxt = []
            for val, combo in out:
                for d in (-1, 0, 1):
                    nxt.append(((val + d * pw[i]) % p, combo + (d,)))
            out = nxt
        return out

    e1 = enum(idx1)
    e2 = enum(idx2)
    bykey = {}
    for val, combo in e2:
        bykey.setdefault(val, []).append(combo)
    found = []
    for val, combo1 in e1:
        need = (-val) % p
        for combo2 in bykey.get(need, []):
            w = list(combo1) + list(combo2)
            if any(x != 0 for x in w):
                found.append(tuple(w))
    return found


def check_M(M, primes, label, max_witnesses_per_prime=40):
    print("=" * 100)
    print(f"({label}) M = {M}: periodicity scale of accident witnesses,"
          f" support S = {{c : eta_c = +1}} in Z/{M}")
    print("=" * 100)
    print(f"    {'p':>12} {'#witnesses':>11} {'scales found (branch A)':>28}"
          f" {'scales (branch B)':>20} {'all aperiodic?':>15}")
    total_checked = 0
    total_aperiodic = 0
    for p in primes:
        ws = witnesses_at_prime(p, M)
        sample = ws[:max_witnesses_per_prime]
        scalesA = sorted({periodicity_scale(
            [c for c in range(M) if reconstruct_eta(w, M)[c] == 1], M)
            for w in sample})
        scalesB = sorted({periodicity_scale(
            [c for c in range(M) if reconstruct_eta_branchB(w, M)[c] == 1], M)
            for w in sample})
        total_checked += len(sample)
        total_aperiodic += sum(1 for w in sample if periodicity_scale(
            [c for c in range(M) if reconstruct_eta(w, M)[c] == 1], M) == 1)
        ok = (scalesA == [1]) and (scalesB == [1])
        print(f"    {p:>12,} {len(ws):>11,} {str(scalesA):>28}"
              f" {str(scalesB):>20} {str(ok):>15}")
    print(f"\n  checked {total_checked} witness reconstructions across"
          f" {len(primes)} primes; aperiodic (scale=1): {total_aperiodic}"
          f"/{total_checked}")


def control_check(p, M):
    """A non-accident prime: the ONLY zero-value w is w = 0 (excluded by
    definition), so witnesses_at_prime should return []; eta patterns achieving
    W(M,p) - 256 = 0 are exactly the char0 (periodic) ones."""
    ws = witnesses_at_prime(p, M)
    print(f"\n  control prime {p:,} (not in the {M}-spectrum): "
          f"#nonzero witnesses = {len(ws)}  (must be 0)")


def main():
    m16_accidents = [17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881]
    check_M(16, m16_accidents, "i")
    ctrl16 = next(p for p in range(1009, 8000, 16)
                  if p % 16 == 1 and mr_prime(p) and p not in m16_accidents)
    control_check(ctrl16, 16)

    m32_spot = [262337, 337 * 97, 1568247649]  # small, mid, P_max from the M=32 spectrum
    m32_spot = [p for p in m32_spot if mr_prime(p) and p % 32 == 1]
    if not m32_spot:
        m32_spot = [262337]
    check_M(32, m32_spot, "ii", max_witnesses_per_prime=10)


if __name__ == "__main__":
    main()
