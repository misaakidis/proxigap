#!/usr/bin/env python3
r"""HEIGHT-BOUNDED FINITE-FIELD METHOD, verified in full at M = 8.

Claim (the Liouville mechanism, notes/MECHANISMS_NOT_PIGEONHOLE Sec 1):
the deviation set {p : W(M,1,p) != char0(M)} is EXACTLY the set of primes
p = 1 mod M dividing the norm of some nonzero ternary pairing value
sum w_c zeta_M^c -- finite because the archimedean height of every value
is bounded (|value| <= M/2 in every embedding => |Norm| <= (M/2)^{phi(M)/2}),
so a p-adically-zero nonzero value forces p <= (M/2)^{phi(M)/2}.  No
pigeonhole: structure from Lam-Leung (char-0 sector = comb), finiteness
from Liouville, counting from the orbit theorem.

At M = 8 the catalogue is 3^4 = 81 vectors and the norm bound is
4^4 = 256, so the claim is verifiable IN FULL: compute the predicted
spectrum from norms, then check W(8,1,p) against char0(8) = 2^4 = 16 for
EVERY admissible prime up to 20,000 -- both inclusions, no sampling.
Also anchors P_max(8) for the P_max(M) scaling table.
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


def W1(p, M):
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


def main():
    M, half = 8, 4
    # predicted spectrum from norms of the 3^4 ternary pairing values
    grid = np.array(np.meshgrid(*[np.arange(-1, 2)] * half, indexing="ij"))
    Wt = grid.reshape(half, -1).T.astype(np.int64)          # (81, 4)
    emb = np.array([[np.exp(2j * np.pi * u * c / M) for c in range(half)]
                    for u in range(1, M, 2)])               # 4 odd embeddings
    vals = Wt @ emb.T
    norms = np.rint(np.prod(vals, axis=1).real).astype(np.int64)
    nz = (Wt != 0).any(axis=1)
    assert (norms[nz] != 0).all()
    spec = set()
    for Nv in sorted(set(abs(int(v)) for v in norms[nz])):
        n0 = Nv
        while n0 % 2 == 0:
            n0 //= 2
        d = 3
        while d * d <= n0:
            while n0 % d == 0:
                if d % M == 1:
                    spec.add(d)
                n0 //= d
            d += 2
        if n0 > 1 and n0 % M == 1:
            spec.add(n0)
    spec = sorted(spec)
    print("=" * 100)
    print(f"M = 8: predicted deviation spectrum from norms"
          f" (bound (M/2)^(phi/2) = {4 ** 4})")
    print("=" * 100)
    uniq = sorted(set(abs(int(v)) for v in norms[nz]))
    print(f"  distinct nonzero |Norm| values: {uniq}")
    pm8 = max(spec) if spec else 1
    print(f"  predicted spectrum: {spec if spec else 'EMPTY'}"
          f"   P_max(8) = {pm8}"
          f"{'  (no admissible prime divides any norm!)' if not spec else ''}")

    # exhaustive check: BOTH inclusions, every admissible prime <= 20000
    char0 = 1 << half
    errs, hits = [], []
    for p in range(M + 1, 20000, M):
        if p % M != 1 or not mr_prime(p):
            continue
        A = W1(p, M) - char0
        in_spec = p in spec
        if (A > 0) != in_spec:
            errs.append((p, A, in_spec))
        if A > 0:
            hits.append((p, A))
    print(f"\n  exhaustive verification over all primes = 1 mod 8 below"
          f" 20,000:")
    print(f"    deviating primes found: {[p for p, _ in hits]}")
    print(f"    A(p) at each:           {[a for _, a in hits]}")
    print(f"    mismatches with predicted spectrum: {len(errs)}"
          f"  (must be 0)   {errs if errs else ''}")
    print(f"    orbit-theorem check: all A divisible by M = 8:"
          f" {all(a % M == 0 for _, a in hits)}")

    # P_max scaling table
    print("\n  P_max(M) scaling (with M = 16, 32 from the closed spectra):")
    hdr = (f"    {'M':>4} {'P_max':>16} {'log2 P_max':>11}"
           f" {'norm-bound bits':>16} {'P_max as bound^x':>17}")
    print(hdr)
    import math
    for Mv, Pm, nb in ((8, pm8, 8.0), (16, 881, 24.0),
                       (32, 1568247649, 64.0)):
        lg = math.log2(Pm)
        print(f"    {Mv:>4} {Pm:>16,} {lg:>11.2f} {nb:>16.0f}"
              f" {lg / nb:>17.3f}")
    print("  FORK: exponent x stabilizing near 1/2 supports the"
          " sqrt-of-max-norm law; drifting x refutes it (need M=64 sample"
          " to decide -- laptop exp candidate, not run here).")


if __name__ == "__main__":
    main()
