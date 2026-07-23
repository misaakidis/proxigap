#!/usr/bin/env python3
"""Quantum Diamantane isometry existence check on the hydrogen domain (n=8, p=17).

Backs notes/quantum_diamantane.md §2.1: V:|M⟩ ↦ |E_w(M)⟩ is an isometry iff E_w is
injective on w-sparse supports. Enumerate all w-sparse M with nonzero values in F_p^×,
compute the first L power-sum syndromes, and report collisions.

Expected [MEASURED this session]:
  L < 2w  → collisions (not an isometry)
  L = 2w  → injective (isometry exists; = classical melting / Prony–Nyquist rate)
"""

from __future__ import annotations

from itertools import combinations, product
import math

P, N = 17, 8
MU = [pow(2, j, P) for j in range(N)]
VALS = list(range(1, P))


def power_sums(support_vals: list[tuple[int, int]], L: int) -> tuple[int, ...]:
    return tuple(
        sum((v * pow(om, k, P)) % P for om, v in support_vals) % P
        for k in range(1, L + 1)
    )


def audit(w: int, L: int) -> dict:
    seen: dict[tuple[int, ...], list[tuple[int, int]]] = {}
    collisions = 0
    first = None
    total = 0
    for positions in combinations(MU, w):
        for vs in product(VALS, repeat=w):
            M = list(zip(positions, vs))
            s = power_sums(M, L)
            total += 1
            if s in seen:
                collisions += 1
                if first is None:
                    first = (seen[s], M, s)
            else:
                seen[s] = M
    return {
        "w": w,
        "L": L,
        "total_M": total,
        "distinct": len(seen),
        "collisions": collisions,
        "injective": collisions == 0 and len(seen) == total,
        "source_bits": math.log2(total) if total else 0.0,
        "syndrome_bits": L * math.log2(P),
        "first_collision": first,
    }


def main() -> None:
    print(f"domain mu_{N} subset F_{P}^x")
    print("w  L   total     distinct  collisions  injective  H≈src  bits_syn  opacity")
    for w in (1, 2, 3):
        for L in (w, 2 * w - 1, 2 * w):
            r = audit(w, L)
            opacity = (
                r["syndrome_bits"] / r["source_bits"] if r["source_bits"] else float("nan")
            )
            print(
                f"{r['w']}  {r['L']:<3} {r['total_M']:<9} {r['distinct']:<9} "
                f"{r['collisions']:<11} {str(r['injective']):<10} "
                f"{r['source_bits']:.2f}  {r['syndrome_bits']:.2f}  {opacity:.3f}"
            )
            if r["first_collision"] and not r["injective"] and L == 2 * w - 1:
                M1, M2, s = r["first_collision"]
                print(f"   edge collision at L=2w-1: synd={s}")
                print(f"   M1={M1}")
                print(f"   M2={M2}")


if __name__ == "__main__":
    main()
