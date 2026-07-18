#!/usr/bin/env python3
"""Mid-W MDS-coset census past annealed cutoff (Nt_attack A2 / bridging open band).

For e2=0, D = RS_k + <f2> is MDS [n,k+1,d=n-k]. Sample nontrivial cosets,
stratify by coset weight W, measure low-weight mass
    L := sum_{w <= d-2} B_w   (= N_{k+2} when Z empty / full domain)
and N_{k+1}, N_{k+2}. Prize question: is L <= poly(n) when A(k+2) << 1?

PREDICTIONS (pre-registered):
 M1 At toy (p=17,n=8,k=2): A(4)~4, A(5)~0.19; mid-W in {2,3,4}; L = O(n).
 M2 At larger q (p=97,n=8,k=2): A(4)<<1; max L over mid-W still O(n) or O(n^2).
 M3 No sampled mid-W coset has L >> n^3 (kill probe for poly envelope at this scale).
"""
from __future__ import annotations

import itertools
import math
import random
from collections import Counter, defaultdict

# (p, n, k, n_samples, seed) — prefer A(k+2) << 1 when feasible
CONFIGS = [
    (17, 8, 2, 200, 0),
    (97, 8, 2, 40, 1),   # A(4)=70/97≈0.72; A(5)=56/97²≈0.006
    (257, 8, 2, 20, 3),  # A(4)≪1; |D|=257³≈17M — few samples
    (17, 12, 3, 60, 2),
]


def rs_eval(coeffs: list[int], xs: list[int], p: int) -> list[int]:
    return [sum(c * pow(x, i, p) for i, c in enumerate(coeffs)) % p for x in xs]


def build_code(p: int, n: int, k: int) -> list[list[int]]:
    xs = list(range(n))  # affine domain; e2=0 MDS claim is domain-agnostic for D
    return [rs_eval(list(coeffs), xs, p) for coeffs in itertools.product(range(p), repeat=k)]


def agr(a: list[int], b: list[int]) -> int:
    return sum(1 for u, v in zip(a, b) if u == v)


def build_D(f2: list[int], C: list[list[int]], p: int, n: int) -> list[tuple[int, ...]]:
    return list(
        {
            tuple((c[i] + a * f2[i]) % p for i in range(n))
            for c in C
            for a in range(p)
        }
    )


def coset_weights(f1: list[int], D: list[tuple[int, ...]], p: int, n: int) -> Counter:
    bw: Counter = Counter()
    for dv in D:
        w = sum(1 for i in range(n) if (f1[i] + dv[i]) % p)
        bw[w] += 1
    return bw


def A(n: int, k: int, t: int, q: int) -> float:
    if t < 0 or t > n:
        return 0.0
    return math.comb(n, t) * (q ** (k + 1 - t))


def find_e2_zero(C: list[list[int]], p: int, n: int, k: int, rng: random.Random):
    for _ in range(2000):
        f2 = [rng.randrange(1, p) for _ in range(n)]
        if max(agr(f2, c) for c in C) == k:
            return f2
    raise RuntimeError("no e2=0 f2")


def plant_weight(W: int, p: int, n: int, rng: random.Random) -> list[int]:
    """Leader of exact Hamming weight W (nonzero on W coords)."""
    f1 = [0] * n
    pos = rng.sample(range(n), W)
    for i in pos:
        f1[i] = rng.randrange(1, p)
    return f1


def run_config(p: int, n: int, k: int, n_samples: int, seed: int) -> None:
    rng = random.Random(seed)
    d = n - k
    tau = (d - 1) // 2
    C = build_code(p, n, k)
    f2 = find_e2_zero(C, p, n, k, rng)
    D = build_D(f2, C, p, n)
    assert len(D) == p ** (k + 1)
    assert min(sum(1 for x in v if x) for v in D if any(v)) >= d

    A_kp1 = A(n, k, k + 1, p)
    A_kp2 = A(n, k, k + 2, p)
    print(f"\n=== p={p} n={n} k={k} d={d} tau={tau} |D|={len(D)} samples={n_samples} ===")
    print(f"  A(k+1)={A_kp1:.4g}  A(k+2)={A_kp2:.4g}  poly refs: n={n} n^2={n*n} n^3={n**3}")

    by_W: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
    # (L=sum B_w w<=d-2, N_{k+1}, N_{k+2})

    def record(f1: list[int]) -> None:
        bw = coset_weights(f1, D, p, n)
        W = min((w for w, c in bw.items() if c), default=n)
        if W == 0:
            return  # zero coset
        L = sum(bw[w] for w in range(0, d - 1))  # w <= d-2
        N1 = sum(bw[w] for w in range(0, n - (k + 1) + 1))
        N2 = sum(bw[w] for w in range(0, n - (k + 2) + 1))
        by_W[W].append((L, N1, N2))

    # Random coset leaders
    for _ in range(n_samples):
        f1 = [rng.randrange(p) for _ in range(n)]
        record(f1)

    # Plant mid-W leaders (may land in different W after +D min)
    for W0 in range(2, min(d - 1, n) + 1):
        for _ in range(max(8, n_samples // 20)):
            record(plant_weight(W0, p, n, rng))

    print("  W  #cosets  maxL  medL  maxN(k+1)  maxN(k+2)  note")
    mid = []
    for W in sorted(by_W):
        rows = by_W[W]
        Ls = sorted(r[0] for r in rows)
        N1s = [r[1] for r in rows]
        N2s = [r[2] for r in rows]
        note = ""
        if W == 1:
            note = "B16"
        elif W >= d - 1:
            note = "B17"
        elif W == d - 2:
            note = "B19"
        else:
            note = "MID"
            mid.extend(rows)
        print(
            f"  {W:2d}  {len(rows):6d}  {max(Ls):4d}  {Ls[len(Ls)//2]:4d}  "
            f"{max(N1s):8d}  {max(N2s):8d}  {note}"
        )

    if mid:
        maxL = max(r[0] for r in mid)
        maxN2 = max(r[2] for r in mid)
        print(f"  MID summary: #={len(mid)} maxL={maxL} maxN(k+2)={maxN2} "
              f"vs n^2={n*n} A(k+2)={A_kp2:.4g}")
        if maxL > n ** 3:
            print("  !! M3 FAIL: mid-W L > n^3 at this scale")
        else:
            print("  M3 ok: mid-W L <= n^3")
    else:
        print("  (no mid-W cosets sampled)")


def main() -> None:
    import sys
    print("Mid-W MDS coset census — predictions M1–M3 in docstring", flush=True)
    cfgs = CONFIGS
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        cfgs = [CONFIGS[0], CONFIGS[1]]
    for cfg in cfgs:
        run_config(*cfg)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
