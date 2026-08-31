#!/usr/bin/env python3
"""
Verification for notes/LITREVIEW_physics_20260831.md  (S lane, 2026-08-31).

Checks, all in F_2[y]/(y^h - 1) with z = 1+y, h = 2^kappa:

  (A) minimum weight of the ideal (z^D)  vs  the Castagnoli-Massey-Schoeller-
      von Seemann (1991) repeated-root formula, specialised to p=2:
          d_D = 2^{t+1}   for   h - 2^{k-t} < D <= h - 2^{k-t-1}
      and vs the corpus depth-weight bound h/(h-D).
  (B) divisibility: every nonzero weight in (z^D) is a multiple of d_D.
  (C) the SHARP depth-weight law   v_z(m_A) <= h - h/2^{v2(|A|)}   (exhaustive).
  (D) the jump law   depth((sigma_3 - 1) z^n) = n + 2^{v2(n)}   (= Lucas).
  (E) the Fredholm alternative as a permutation-module orbit count:
      #orbits of <3> on Z/h is 2k-1, with exactly three <-1>-fixed orbits
      ({0}, {h/2}, {h/4,3h/4}) and k-2 swapped pairs  =>  F2[C2]^{k-2} + F2^3.
  (F) equality in (C) iff A is a union of cosets of the order-2^{v2(|A|)} subgroup.

Runtime ~2 min.  Pure stdlib.
"""
import math
from math import log2
from itertools import combinations

# ---------------------------------------------------------------- ring helpers
def polmul(a, b, h):
    """multiply bitmasks over y^0..y^{h-1} modulo y^h - 1, over F2"""
    r = 0
    for i in range(h):
        if (a >> i) & 1:
            r ^= (((b << i) | (b >> (h - i))) & ((1 << h) - 1)) if i else b
    return r & ((1 << h) - 1)

def zpow(D, h):
    r, z = 1, 0b11          # z = 1 + y
    for _ in range(D):
        r = polmul(r, z, h)
    return r

def vz(m, h):
    """z-adic valuation: rewrite sum y^i as a polynomial in z=1+y via y=1+z."""
    coef = [0] * h
    for i in range(h):
        if (m >> i) & 1:
            for j in range(i + 1):
                if math.comb(i, j) % 2:
                    coef[j] ^= 1
    for j in range(h):
        if coef[j]:
            return j
    return h

def cmsvs(D, h):
    """CMSvS 1991 minimum distance of (z^D), specialised to p = 2."""
    k = int(log2(h))
    for t in range(k):
        if h - 2 ** (k - t) < D <= h - 2 ** (k - t - 1):
            return 2 ** (t + 1)
    return None

def weights_of_ideal(D, h):
    gen = zpow(D, h)
    basis = [polmul(gen, 1 << j, h) for j in range(h - D)]
    n, ws, cur = len(basis), set(), 0
    for i in range(1, 1 << n):
        cur ^= basis[(i & -i).bit_length() - 1]      # Gray code
        ws.add(bin(cur).count('1'))
    return ws

# ------------------------------------------------------------ (A) and (B)
def check_A_B():
    print("=== (A)+(B) min weight of (z^D): brute force vs CMSvS; divisibility ===")
    ok = True
    for h, lo in ((4, 1), (8, 1), (16, 1), (32, 12)):
        for D in range(lo, h):
            ws = weights_of_ideal(D, h)
            d, pred = min(ws), cmsvs(D, h)
            rounded = 2 ** math.ceil(log2(h / (h - D)))
            div = all(w % d == 0 for w in ws)
            good = (d == pred == rounded) and div
            ok &= good
            if not good:
                print(f"  MISMATCH h={h} D={D} d={d} cmsvs={pred} rounded={rounded} div={div}")
        print(f"  h={h:3d} D={lo}..{h-1}: CMSvS == brute force == ceil2(h/(h-D)), "
              f"all weights divisible by d_D  -> {ok}")
    return ok

# ------------------------------------------------------------------- (C)+(F)
def check_C_F():
    print("=== (C)+(F) sharp law v <= h - h/2^{v2(|A|)}, equality iff union of cosets ===")
    ok = True
    for h in (8, 16):
        for size in range(1, h + 1):
            a = (size & -size).bit_length() - 1          # v2(|A|)
            pred = h - h // (2 ** a)
            H = {(i * (h // 2 ** a)) % h for i in range(2 ** a)}
            attained = False
            for c in combinations(range(h), size):
                m = 0
                for i in c:
                    m |= 1 << i
                v = vz(m, h)
                S = set(c)
                is_union = all(((x + g) % h) in S for x in S for g in H)
                if v > pred or ((v == pred) != is_union):
                    ok = False
                    print(f"  MISMATCH h={h} A={c} v={v} pred={pred} union={is_union}")
                attained |= (v == pred)
            if not attained:
                ok = False
                print(f"  NOT ATTAINED h={h} |A|={size} pred={pred}")
        print(f"  h={h:3d}: bound + equality classification hold for all 2^{h} subsets -> {ok}")
    return ok

# ----------------------------------------------------------------------- (D)
def check_D():
    print("=== (D) jump law depth((sigma_3 - 1) z^n) = n + 2^{v2(n)} ===")
    h = 64
    def pmul(a, b):
        r = [0] * h
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj and i + j < h:
                        r[i + j] ^= 1
        return r
    ok = True
    base = [0] * h
    for e in (1, 2, 3):
        base[e] = 1                                   # sigma_3(z) = z + z^2 + z^3
    for n in range(1, 32):
        r = [0] * h; r[0] = 1
        for _ in range(n):
            r = pmul(r, base)
        if n < h:
            r[n] ^= 1                                 # subtract z^n
        d = next((i for i, c in enumerate(r) if c), h)
        if d != n + (n & -n):
            ok = False
            print(f"  MISMATCH n={n} depth={d} pred={n + (n & -n)}")
    print(f"  n=1..31 at h=64: depth = n + lowbit(n) -> {ok}")
    return ok

# ----------------------------------------------------------------------- (E)
def check_E():
    print("=== (E) <3>-orbits on Z/h and the residual <-1> action ===")
    ok = True
    for k in range(2, 9):
        h = 2 ** k
        seen, orbits = set(), []
        for x in range(h):
            if x in seen:
                continue
            o, y = set(), x
            while y not in o:
                o.add(y); y = (3 * y) % h
            seen |= o
            orbits.append(frozenset(o))
        fixed = [o for o in orbits if frozenset((-x) % h for x in o) == o]
        pairs = (len(orbits) - len(fixed)) // 2
        good = (len(orbits) == 2 * k - 1 and len(fixed) == 3 and pairs == k - 2)
        expect_fixed = {frozenset({0}), frozenset({h // 2}),
                        frozenset({h // 4, (3 * h // 4) % h})}
        good &= (set(fixed) == expect_fixed or k == 2)
        ok &= good
        print(f"  kappa={k} h={h:3d}: #orbits={len(orbits):2d} (=2k-1) "
              f"fixed={len(fixed)} pairs={pairs}  => F2[C2]^{pairs} (+) F2^3  -> {good}")
    return ok

if __name__ == "__main__":
    results = [check_A_B(), check_C_F(), check_D(), check_E()]
    print()
    print("ALL CHECKS PASS" if all(results) else "SOME CHECKS FAILED")
