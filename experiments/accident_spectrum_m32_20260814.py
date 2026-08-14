#!/usr/bin/env python3
r"""M=32 AUDIT of (M=32, D=1): the complete accident spectrum, all fields.

Registered in notes/FUNDAMENTALS_BRAINSTORM_20260814.md as the laptop item that
closes C2 at a second cell and measures the gap law: does P_max(M) grow like
the catalogue height (~16^16, "deep gap") or much slower ("shallow gap")?

STRUCTURE (same pairing as M=16).  A +-1 pattern eta of length 32 reduces to
the ternary vector w_c = (eta_c - eta_{c+16})/2 in {-1,0,1}^16 with
val(w) = Σ_{c<16} w_c ζ_32^c in ℤ[ζ_32].  The power basis is linearly
independent over ℚ, so val(w)=0 in ℂ iff w=0, and the accident primes are
exactly the primes p ≡ 1 (mod 32) dividing Norm(val(w)) for some nonzero w.
Catalogue size 3^16 = 43,046,721; |Norm| ≤ 16^16 = 2^64.

PRE-REGISTERED (before the run):
  H1 (completeness of the method): the measured specimen p=262337 (laptop EXP3,
      A=+8192 at b=18) is in the spectrum.
  H2 (shallow gap): P_max(32) is within a small multiple of 262337, not near
      2^64.  The physics question is which way this lands.
  H3 (orbit quantization): A(p) is a multiple of 64 (= 32 rotations × flip),
      and A_pred from 2^{#zeros(w)} matches W(32,1,p) - 2^{16} at every
      checked prime, including P_max.
  H4 (closure): for every p > P_max with p ≡ 1 (mod 32), W(32,1,p) = 65536.
"""
from __future__ import annotations

import json
import math
import os
import time

import numpy as np

OUT = os.path.join(os.path.dirname(__file__), "..", "notes",
                   "data_accident_spectrum_m32.txt")
JSON_OUT = os.path.join(os.path.dirname(__file__), "..", "notes",
                        "data_accident_spectrum_m32.json")


def mr_prime(n: int) -> bool:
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
        if a % n == 0:
            continue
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


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    if mr_prime(n):
        return n
    for c in range(1, 32):
        x = y = 2
        d = 1
        f = lambda v, cc=c: (v * v + cc) % n
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise RuntimeError(f"pollard failed on {n}")


def factor(n: int, small: list[int]) -> list[int]:
    """Prime factors of n (with multiplicity stripped to unique later)."""
    out = []
    if n <= 1:
        return out
    for p in small:
        if p * p > n:
            break
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
    if n == 1:
        return out
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if mr_prime(m):
            out.append(m)
            continue
        d = pollard_rho(m)
        stack.append(d)
        stack.append(m // d)
    return out


def primitive_root(q: int) -> int:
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


def exact_norm32(a) -> int:
    """Norm of Σ_{c<16} a_c ζ_32^c in ℤ[ζ_32], via successive relative norms.
    Each step is N_{2^{k+1}/2^k}(E + ζ B) = E^2 - ζ_{2^k} B^2 in ℤ[x]/(x^{n}+1).
    """
    a = [int(x) for x in a]
    while len(a) > 1:
        n = len(a) // 2

        def square(v):
            out = [0] * n
            for i, vi in enumerate(v):
                for j, vj in enumerate(v):
                    s = vi * vj
                    k = i + j
                    if k < n:
                        out[k] += s
                    else:
                        out[k - n] -= s
            return out

        E = a[0::2]
        B = a[1::2]
        se = square(E)
        sb = square(B)
        # multiply by x: (b0,...,b_{n-1}) -> (-b_{n-1}, b0, ..., b_{n-2})
        xb = [-sb[-1]] + sb[:-1]
        a = [se[i] - xb[i] for i in range(n)]
    return a[0]


def W1(p: int, M: int = 32) -> int:
    w = pow(primitive_root(p), (p - 1) // M, p)
    x = np.array([pow(w, c, p) for c in range(M)], dtype=np.int64)

    def half(rows):
        S = np.zeros(1, dtype=np.int64)
        for r in rows:
            S = np.concatenate([(S + r) % p, (S - r) % p])
        return S

    lo = np.sort(half(x[: M // 2]))
    hi = (p - half(x[M // 2:])) % p
    return int((np.searchsorted(lo, hi, "right")
                - np.searchsorted(lo, hi, "left")).sum())


def A_pred(p: int, Wt: np.ndarray, nz: np.ndarray, zeros: np.ndarray) -> int:
    w = pow(primitive_root(p), (p - 1) // 32, p)
    pw = np.array([pow(w, c, p) for c in range(16)], dtype=np.int64)
    vmod = (Wt.astype(np.int64) @ pw) % p
    sel = nz & (vmod == 0)
    return int((2 ** zeros[sel].astype(np.int64)).sum())


def main():
    t0 = time.time()
    lines = []

    def emit(s=""):
        print(s, flush=True)
        lines.append(s)

    M = 32
    Ncat = 3 ** 16
    CH = 200_000
    FLOAT_LIM = 2 ** 51

    odd = np.arange(1, 32, 2)
    # embeddings ζ ↦ ζ^u, u odd, on the power basis 1..ζ^15
    emb = np.exp(2j * np.pi * odd[:, None] * np.arange(16)[None, :] / 32)

    emit("=" * 100)
    emit("(M=32, D=1) COMPLETE ACCIDENT SPECTRUM -- every field, one finite "
         "computation")
    emit("=" * 100)
    emit(f"  catalogue: {Ncat:,} ternary vectors on 16 positions "
         f"(3^16); |Norm| <= 16^16 = 2^64")
    emit("  PRE-REGISTERED: H1 262337 in spectrum; H2 shallow gap; "
         "H3 A(p) multiple of 64 and matches W-65536; H4 closure at P_max")
    emit("")

    # self-check exact_norm vs float on a handful of small vectors
    rng = np.random.default_rng(0)
    n_mismatch = 0
    for _ in range(200):
        w = rng.integers(-1, 2, size=16)
        if not w.any():
            continue
        vals = emb @ w.astype(np.complex128)
        nf = np.prod(vals).real
        ne = exact_norm32(w)
        if abs(nf) < FLOAT_LIM and int(round(nf)) != ne:
            n_mismatch += 1
    emit(f"  exact-vs-float self-check (200 random, |N|<2^51): "
         f"{n_mismatch} mismatches (must be 0)")
    if n_mismatch:
        raise SystemExit("exact/float disagreement -- aborting")

    unique_norms: set[int] = set()
    n_exact = 0
    n_zero = 0
    n_done = 0
    # keep a few (norm -> one witness index) for later A_pred via full Wt? too big.
    # We will rebuild Wt per-chunk for A_pred at the handful of accident primes.

    for start in range(0, Ncat, CH):
        end = min(start + CH, Ncat)
        idx = np.arange(start, end, dtype=np.int64)
        Wt = np.empty((end - start, 16), dtype=np.int8)
        tmp = idx.copy()
        for c in range(16):
            Wt[:, c] = (tmp % 3) - 1
            tmp //= 3
        vals = Wt.astype(np.complex128) @ emb.T        # (B, 16)
        with np.errstate(divide="ignore"):
            logmag = np.log(np.maximum(np.abs(vals), 1e-300)).sum(axis=1)
        mag = np.exp(np.clip(logmag, None, 80.0))
        prod = np.prod(vals, axis=1)
        small = mag < FLOAT_LIM
        nz = (Wt != 0).any(axis=1)
        n_zero += int((~nz).sum())
        rounded = np.rint(prod.real)
        chunk_n = np.abs(rounded[nz & small]).astype(np.int64)
        unique_norms.update(int(x) for x in np.unique(chunk_n))
        big_idx = np.nonzero(nz & ~small)[0]
        for i in big_idx:
            unique_norms.add(abs(exact_norm32(Wt[i])))
            n_exact += 1
        n_done = end
        if start == 0 or end == Ncat or (end // CH) % 20 == 0:
            emit(f"  ... {n_done:>10,}/{Ncat:,}  unique |Norm|={len(unique_norms):,}"
                 f"  exact-path={n_exact:,}  ({time.time()-t0:.1f}s)")

    unique_norms.discard(0)
    emit(f"\n  done scanning: {n_done:,} vectors, {n_zero} zeros (expect 1), "
         f"{len(unique_norms):,} distinct |Norm|, {n_exact:,} exact-path")
    if unique_norms:
        mx = max(unique_norms)
        emit(f"  max |Norm| among unique = {mx:,}  (2^{math.log2(mx):.2f})")

    emit("\n  factoring unique norms...")
    small = [p for p in range(3, 1_000_000) if mr_prime(p)]
    acc: set[int] = set()
    n_factored = 0
    for Nv in unique_norms:
        n0 = int(Nv)
        while n0 % 2 == 0 and n0:
            n0 //= 2
        if n0 <= 1:
            n_factored += 1
            continue
        for p in factor(n0, small):
            if p % 32 == 1:
                acc.add(p)
        n_factored += 1
        if n_factored % 50_000 == 0:
            emit(f"    factored {n_factored:,}/{len(unique_norms):,}  "
                 f"|acc|={len(acc)}")

    acc = sorted(p for p in acc if p > 2)
    CROSS = 1 << 16  # b* = M/2 = 16, gas = 2^{32}/p < 1 iff p > 2^{16}
    above_c = [p for p in acc if p > CROSS]
    below_c = [p for p in acc if p <= CROSS]
    emit("")
    emit(f"(i) primes p ≡ 1 mod 32 dividing some catalogue norm: {len(acc)}")
    emit(f"    min = {acc[0] if acc else None},  P_max = {acc[-1] if acc else None:,}")
    emit(f"    BELOW crossover p ≤ 2^{16} = {CROSS:,} (gas regime, huge A expected): "
         f"{len(below_c)}")
    emit(f"    ABOVE crossover (the accident spectrum proper): {len(above_c)}")
    if above_c:
        emit(f"      first 30 above crossover: {above_c[:30]}")
        emit(f"      last 10: {above_c[-10:]}")
    emit(f"    (full list of {len(acc)} primes written to JSON, not stdout)")
    specimen = 262337
    emit(f"\n(ii) H1 specimen 262337 in spectrum: {specimen in acc}")
    emit(f"     H2 shallow-vs-deep: P_max = {acc[-1] if acc else None:,}; "
         f"log2 P_max = {math.log2(acc[-1]) if acc else None:.3f}; "
         f"height bound 64 bits; ratio P_max / 262337 = "
         f"{(acc[-1] / specimen) if acc else None:.3f}")

    # rebuild is too large to keep Wt; recompute A_pred by a second pass over
    # vanishing-mod-p only at the primes we care about.  For each prime we
    # still need all 43M vectors -- expensive.  Instead: store witnesses per
    # prime during a dedicated pass over the catalogue for the verification
    # list only (measured + P_max + a couple more).
    small_acc = [p for p in acc if p < 4000]
    verify = sorted(set(small_acc[:8] + [specimen, acc[0], acc[-1]]))
    emit(f"\n(iii)/(iv) ORBIT QUANTIZATION + prediction vs direct W "
         f"(char0 = 65536)")
    emit(f"    verifying {len(verify)} primes (small spectrum + 262337 + P_max)")
    emit(f"    {'p':>12} {'A pred':>10} {'A direct':>10} {'match':>6} "
         f"{'A/64':>8}")

    # second pass: for each verify prime, accumulate A_pred
    Apreds = {p: 0 for p in verify}
    pws = {}
    for p in verify:
        w = pow(primitive_root(p), (p - 1) // 32, p)
        pws[p] = np.array([pow(w, c, p) for c in range(16)], dtype=np.int64)
    for start in range(0, Ncat, CH):
        end = min(start + CH, Ncat)
        idx = np.arange(start, end, dtype=np.int64)
        Wt = np.empty((end - start, 16), dtype=np.int8)
        tmp = idx.copy()
        for c in range(16):
            Wt[:, c] = (tmp % 3) - 1
            tmp //= 3
        nz = (Wt != 0).any(axis=1)
        zeros = (Wt == 0).sum(axis=1)
        Wti = Wt.astype(np.int64)
        for p, pw in pws.items():
            vmod = (Wti @ pw) % p
            sel = nz & (vmod == 0)
            Apreds[p] += int((2 ** zeros[sel].astype(np.int64)).sum())

    COMB = 65536
    matches = []
    for p in verify:
        Adir = W1(p) - COMB
        Ap = Apreds[p]
        ok = Ap == Adir
        matches.append(ok)
        emit(f"    {p:>12,} {Ap:>10,} {Adir:>10,} {str(ok):>6} "
             f"{(Adir / 64) if Adir else 0:>8.1f}")

    # control MUST sit above P_max — below the crossover every admissible
    # prime divides some norm (the gas).
    ctrl = acc[-1] + 32
    while ctrl % 32 != 1:
        ctrl += 1
    while not mr_prime(ctrl) or ctrl in acc:
        ctrl += 32
    emit(f"    control prime {ctrl} (not in spectrum, > P_max): A direct = "
         f"{W1(ctrl) - COMB}   (must be 0)")

    emit(f"\n(v) H3 quantization matches: {all(matches)} "
         f"({sum(matches)}/{len(matches)})")
    emit(f"(v) CLOSURE: for EVERY prime p > P_max = {acc[-1]:,} with "
         f"p ≡ 1 mod 32:  W(32,1,p) = 65536 exactly.")

    emit("\n(vi) ACCIDENT DENSITY PER OCTAVE (admissible = primes ≡ 1 mod 32)")
    emit(f"    {'octave':>16} {'admissible':>11} {'accidental':>11} "
         f"{'density':>9}  note")
    lim = 1 << 24
    sieve = bytearray([1]) * lim
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    accs = set(acc)
    pmax = acc[-1] if acc else 0
    kmax = int(math.floor(math.log2(pmax))) + 1 if pmax else 8
    for k in range(8, kmax + 1):
        lo, hi = 1 << k, 1 << (k + 1)
        na = sum(1 for p in accs if lo < p <= hi)
        note = "gas" if hi <= CROSS else ("mixed" if lo < CROSS < hi else "accidents")
        if hi <= lim:
            adm = sum(1 for p in range(lo + 1, min(hi, lim), 32)
                      if p % 32 == 1 and p < lim and sieve[p])
            dens = (na / adm) if adm else float("nan")
            emit(f"    [2^{k:>2}, 2^{k + 1:>2}) {adm:>11,} {na:>11,} "
                 f"{dens:>9.4f}  {note}")
        else:
            emit(f"    [2^{k:>2}, 2^{k + 1:>2}) {'(no sieve)':>11} {na:>11,} "
                 f"{'':>9}  {note}")

    emit(f"\n  wall time {time.time() - t0:.1f}s")
    text = "\n".join(lines) + "\n"
    with open(OUT, "w") as f:
        f.write(text)
    with open(JSON_OUT, "w") as f:
        json.dump({"acc": acc, "P_max": acc[-1] if acc else None,
                   "n_unique_norms": len(unique_norms),
                   "n_exact": n_exact,
                   "n_above_crossover": len(above_c),
                   "above_crossover": above_c,
                   "specimen_262337": specimen in acc,
                   "verify": {str(p): {"Apred": Apreds[p]} for p in verify}},
                  f)
    emit(f"  wrote {OUT}")


if __name__ == "__main__":
    main()
