#!/usr/bin/env python3
"""Game-form persistent-sector probe: does every coset admit a representative
v whose Agr(f2, v) avoids fiber-aligned badness?

For fixed f2, supplier picks v in RS[F, mu_n, k]; Z_v = {x: f2(x)=v(x)}.
Structured branch (restriction prop) says fiber-aligned Z are bad for lists.
Open half: exists v with |Z_v| large and Z_v NOT fiber-aligned?

PREDICTIONS (pre-registered):
 G1 Structured f2 = x^{m r} (C.6-shaped): many large Z_v are fiber-aligned
    (pullbacks), but random v should mostly give NON-aligned Z_v of size ~n/q
    (tiny). Question is the LARGE-|Z_v| locus.
 G2 Among v achieving |Z_v| >= |Z|_target (= n/2), fraction fiber-aligned
    is high for structured f2 — possibly ALL (obstruction) or SOME escape
    (supplier wins).
 G3 Random f2: large |Z_v| rare; when they occur, fiber-alignment rate
    near chance level for that size.
"""
from __future__ import annotations

import itertools
import random
from collections import Counter

random.seed(71)

# Smaller field so we can enumerate / sample denser
P, N, K = 97, 32, 4
M_FIBER = 2  # psi(x)=x^2 : mu_32 -> mu_16
TARGET = N // 2  # |Z| = 16


def find_generator(p: int) -> int:
    factors = []
    x = p - 1
    d = 2
    while d * d <= x:
        while x % d == 0:
            factors.append(d)
            x //= d
        d += 1
    if x > 1:
        factors.append(x)
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in set(factors)):
        g += 1
    return g


def build_mu(p: int, n: int) -> list[int]:
    g = find_generator(p)
    xi = pow(g, (p - 1) // n, p)
    mu = [pow(xi, i, p) for i in range(n)]
    assert len(set(mu)) == n
    return mu


def eval_poly(coeffs: list[int], x: int, p: int) -> int:
    acc = 0
    xp = 1
    for c in coeffs:
        acc = (acc + c * xp) % p
        xp = xp * x % p
    return acc


def rs_word(coeffs: list[int], mu: list[int], p: int) -> list[int]:
    return [eval_poly(coeffs, x, p) for x in mu]


def agr_set(f2: list[int], v: list[int], mu: list[int]) -> list[int]:
    return [mu[i] for i in range(len(mu)) if f2[i] == v[i]]


def is_fiber_aligned(Z: list[int], mu: list[int], m: int, p: int) -> bool:
    """Z is a union of psi-fibers (psi=x^m) iff it is saturated under psi."""
    if not Z:
        return True
    Zset = set(Z)
    images = {pow(x, m, p) for x in Z}
    # every mu-point mapping into images must lie in Z
    for x in mu:
        if pow(x, m, p) in images and x not in Zset:
            return False
    return True


def fiber_saturation_defect(Z: list[int], mu: list[int], m: int, p: int) -> int:
    """How many extra points needed to saturate Z to a fiber union."""
    Zset = set(Z)
    images = {pow(x, m, p) for x in Z}
    need = 0
    for x in mu:
        if pow(x, m, p) in images and x not in Zset:
            need += 1
    return need


def main() -> None:
    mu = build_mu(P, N)
    # structured C.6-shaped word: x^{8} on mu (m=2,r=4)
    f2_struct = [pow(x, 8, P) for x in mu]
    # random word
    rng = random.Random(71)
    f2_rand = [rng.randrange(P) for _ in mu]

    def survey(f2: list[int], label: str, n_samples: int) -> None:
        sizes = Counter()
        large_aligned = 0
        large_total = 0
        large_defects: list[int] = []
        escape_examples = 0
        # include zero codeword and a few low-degree structured v
        special = [
            [0] * K,
            [1] + [0] * (K - 1),
            [0, 1] + [0] * (K - 2),
            [0, 0, 1] + [0] * (K - 3),
            [0, 0, 0, 1],
        ]
        samples = list(special)
        for _ in range(n_samples):
            samples.append([rng.randrange(P) for _ in range(K)])

        for coeffs in samples:
            v = rs_word(coeffs, mu, P)
            Z = agr_set(f2, v, mu)
            sz = len(Z)
            sizes[sz] += 1
            if sz >= TARGET:
                large_total += 1
                aligned = is_fiber_aligned(Z, mu, M_FIBER, P)
                defect = fiber_saturation_defect(Z, mu, M_FIBER, P)
                large_defects.append(defect)
                if aligned:
                    large_aligned += 1
                else:
                    escape_examples += 1
                    if escape_examples <= 3:
                        print(
                            f"  ESCAPE {label}: |Z|={sz} defect={defect} "
                            f"aligned={aligned} coeffs={coeffs}"
                        )

        print(f"\n=== {label} ===")
        print(f"samples={len(samples)}")
        top = sizes.most_common(8)
        print(f"size hist (top): {top}")
        print(f"|Z|>= {TARGET}: {large_total}")
        if large_total:
            print(
                f"  fiber-aligned among large: {large_aligned}/{large_total}"
                f" ({100*large_aligned/large_total:.1f}%)"
            )
            print(
                f"  escape (non-aligned large): {escape_examples}/{large_total}"
            )
            print(
                f"  defect among large: min={min(large_defects)} "
                f"median={sorted(large_defects)[len(large_defects)//2]} "
                f"max={max(large_defects)}"
            )
        else:
            print("  (no large agreement sets in sample)")

    # Also: exhaustive search over v that match f2_struct on a FIXED
    # random 16-set — is that Z realizable, and must it be aligned?
    print("Realizability check: random Z of size 16 as Agr(f2_struct, v)?")
    Z_try = sorted(rng.sample(mu, TARGET))
    # v must equal f2 on all of Z_try; interpolate on K points, test rest
    xs = Z_try[:K]
    ys = [f2_struct[mu.index(x)] for x in xs]
    # Lagrange eval on mu
    inv = [0] * P
    for a in range(1, P):
        inv[a] = pow(a, P - 2, P)

    def lagrange_on(x: int) -> int:
        tot = 0
        for i in range(K):
            num, den = 1, 1
            for j in range(K):
                if j != i:
                    num = num * (x - xs[j]) % P
                    den = den * (xs[i] - xs[j]) % P
            tot = (tot + ys[i] * num * inv[den % P]) % P
        return tot

    matches = all(
        lagrange_on(x) == f2_struct[mu.index(x)] for x in Z_try
    )
    print(f"  random Z realizable as full Agr-containment via deg<{K}? {matches}")
    print(
        f"  that Z fiber-aligned? {is_fiber_aligned(Z_try, mu, M_FIBER, P)}"
    )

    # Same for an aligned Z
    images = sorted({pow(x, M_FIBER, P) for x in mu})[: TARGET // M_FIBER]
    Z_al = sorted(x for x in mu if pow(x, M_FIBER, P) in set(images))
    assert len(Z_al) == TARGET
    xs = Z_al[:K]
    ys = [f2_struct[mu.index(x)] for x in xs]

    def lagrange_on_al(x: int) -> int:
        tot = 0
        for i in range(K):
            num, den = 1, 1
            for j in range(K):
                if j != i:
                    num = num * (x - xs[j]) % P
                    den = den * (xs[i] - xs[j]) % P
            tot = (tot + ys[i] * num * inv[den % P]) % P
        return tot

    matches_al = all(
        lagrange_on_al(x) == f2_struct[mu.index(x)] for x in Z_al
    )
    print(f"  aligned Z realizable via deg<{K} match on Z? {matches_al}")

    survey(f2_struct, "structured f2=x^8", n_samples=4000)
    survey(f2_rand, "random f2", n_samples=4000)

    # Targeted: v closest to f2 in Hamming — unique decoding style
    # Brute: try all weight patterns? Skip — instead optimize by interpolating
    # f2 on random K-subsets and measuring Agr.
    print("\n=== interpolate-f2-on-K-subsets (candidate nearest codewords) ===")
    for label, f2 in [("struct", f2_struct), ("rand", f2_rand)]:
        best = 0
        best_aligned = None
        escapes = 0
        aligned_large = 0
        for _ in range(2000):
            idxs = rng.sample(range(N), K)
            xs = [mu[i] for i in idxs]
            ys = [f2[i] for i in idxs]

            def lag(x: int) -> int:
                tot = 0
                for i in range(K):
                    num, den = 1, 1
                    for j in range(K):
                        if j != i:
                            num = num * (x - xs[j]) % P
                            den = den * (xs[i] - xs[j]) % P
                    tot = (tot + ys[i] * num * inv[den % P]) % P
                return tot

            v = [lag(x) for x in mu]
            Z = agr_set(f2, v, mu)
            sz = len(Z)
            if sz > best:
                best = sz
                best_aligned = is_fiber_aligned(Z, mu, M_FIBER, P)
            if sz >= TARGET:
                if is_fiber_aligned(Z, mu, M_FIBER, P):
                    aligned_large += 1
                else:
                    escapes += 1
        print(
            f"  {label}: best|Z|={best} aligned={best_aligned}; "
            f"large aligned={aligned_large} escapes={escapes}"
        )


if __name__ == "__main__":
    main()
