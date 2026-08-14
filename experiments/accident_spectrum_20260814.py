#!/usr/bin/env python3
r"""E1: THE COMPLETE ACCIDENT SPECTRUM AT M = 16 -- closing 'almost all' to
'all fields above an explicit threshold' by finite audit.

STRUCTURE.  For M = 16, a +-1 pattern eta reduces to the ternary vector
w_c = (eta_c - eta_{c+8})/2 in {-1,0,1}^8 with value 2*val(w), so the accident
primes of (16,1) are EXACTLY the primes p = 1 mod 16 dividing Norm(val(w)) for
some nonzero ternary w -- the program's old accident-prime catalogue, met
again from the EXP3 side.  The catalogue is FINITE (3^8 = 6561 values, norms
<= 8^8), so the exceptional-field set is finite and fully computable:

  (i)   list ALL accident primes of (16,1), for every field at once;
  (ii)  verify the six measured accidents (337, 353, 401, 433, 577, 881);
  (iii) verify the ORBIT QUANTIZATION A(p) = 32 * #orbits (rotation x flip);
  (iv)  predict A(p) from the catalogue and check against direct W counts,
        including at the LARGEST accident prime;
  (v)   the closure statement: for every p > P_max, W(16,1,p) = 256 exactly --
        the first fully unconditional all-fields two-sided closure at a cell;
  (vi)  the accident DENSITY per octave (the 'Lifshitz tail' of the impurity
        band): fraction of admissible primes per octave that are accidental.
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


def main():
    M = 16
    # ternary catalogue on the power basis: values at the 8 embeddings
    grid = np.array(np.meshgrid(*[np.arange(-1, 2)] * 8, indexing="ij"))
    Wt = grid.reshape(8, -1).T.astype(np.int64)          # (6561, 8)
    emb = np.array([[np.exp(2j * np.pi * u * c / 16) for c in range(8)]
                    for u in range(1, 16, 2)])
    vals = Wt @ emb.T                                     # (6561, 8)
    norms = np.rint(np.prod(vals, axis=1).real).astype(np.int64)
    nz = (Wt != 0).any(axis=1)
    assert (norms[nz] != 0).all(), "nonzero ternary with zero value?!"

    # factor every nonzero norm; collect admissible prime divisors
    small = [p for p in range(3, 4096) if mr_prime(p)]
    acc = set()
    for Nv in np.abs(norms[nz]):
        n0 = int(Nv)
        while n0 % 2 == 0:
            n0 //= 2
        for sp in small:
            if sp * sp > n0:
                break
            while n0 % sp == 0:
                if sp % 16 == 1:
                    acc.add(sp)
                n0 //= sp
        if n0 > 1:                                       # prime leftover
            if n0 % 16 == 1:
                acc.add(n0)
    acc = sorted(acc)
    print("=" * 100)
    print("(i) THE COMPLETE ACCIDENT SPECTRUM OF (M=16, D=1) -- every field,"
          " one finite computation")
    print("=" * 100)
    print(f"  catalogue: 6,560 nonzero ternary values, |Norm| <= 8^8 ="
          f" {8 ** 8:,}")
    print(f"  ALL accident primes (p = 1 mod 16 dividing some norm):"
          f" {len(acc)} primes")
    print(f"    min = {acc[0]},  max = P_max = {acc[-1]:,}")
    print(f"    first 20: {acc[:20]}")
    meas = [337, 353, 401, 433, 577, 881]
    print(f"\n(ii) the six measured accidents in the spectrum:"
          f" {[p in acc for p in meas]}")
    inwin = [p for p in acc if 256 < p < 8192]
    extra = sorted(set(inwin) - set(meas))
    print(f"     spectrum predicts in the measured window (256, 8192):"
          f" {len(inwin)} accident primes;")
    print(f"     beyond the six with A > 0 at D=1, also listed: {extra}")
    print(f"     (a listed prime can have A = 0 at the standard cell only if"
          f" its norms come from other Galois orbits --")
    print(f"      the direct checks below decide)")

    # (iii)+(iv): predict A(p) from the catalogue and verify
    print("\n(iii)/(iv) ORBIT QUANTIZATION + prediction vs direct count")
    print(f"    {'p':>10} {'A pred':>8} {'A direct':>9} {'match':>6}"
          f" {'A/32':>6}")
    zeros = (Wt == 0).sum(axis=1)
    for p in meas + [acc[-1], acc[-2]]:
        w = pow(primitive_root(p), (p - 1) // 16, p)
        pw = np.array([pow(w, c, p) for c in range(8)], dtype=np.int64)
        vmod = (Wt @ pw) % p
        sel = nz & (vmod == 0)
        Apred = int((2 ** zeros[sel].astype(np.int64)).sum())
        Adir = W1(p) - 256
        print(f"    {p:>10,} {Apred:>8,} {Adir:>9,}"
              f" {str(Apred == Adir):>6} {Adir / 32:>6.1f}")
    # a control prime not in the spectrum
    ctrl = next(p for p in range(1009, 8000, 16)
                if p % 16 == 1 and mr_prime(p) and p not in acc)
    print(f"    control prime {ctrl} (not in spectrum): A direct ="
          f" {W1(ctrl) - 256}   (must be 0)")

    print("\n(v) CLOSURE: for EVERY prime p > P_max ="
          f" {acc[-1]:,} with p = 1 mod 16:  W(16,1,p) = 256 exactly.")
    print("    The model cell (16,1) is now two-sidedly resolved for ALL"
          " fields: comb for p > P_max, comb + listed")
    print("    accidents otherwise.  'Almost all' became 'all', by a finite"
          " audit that terminates because norms are bounded.")

    # (vi) density per octave
    print("\n(vi) ACCIDENT DENSITY PER OCTAVE (the impurity band's tail)")
    print(f"    {'octave':>16} {'admissible':>11} {'accidental':>11}"
          f" {'density':>9}")
    lim = 1 << 24
    sieve = bytearray([1]) * lim
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    accs = set(acc)
    for k in range(8, 24):
        lo, hi = 1 << k, 1 << (k + 1)
        adm = sum(1 for p in range(lo + 1, min(hi, lim), 16)
                  if p % 16 == 1 and sieve[p]) if lo < lim else 0
        na = sum(1 for p in accs if lo < p <= hi)
        if adm:
            print(f"    [2^{k:>2}, 2^{k + 1:>2}) {adm:>11,} {na:>11,}"
                  f" {na / adm:>9.4f}")


if __name__ == "__main__":
    main()
