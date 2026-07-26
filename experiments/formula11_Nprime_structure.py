#!/usr/bin/env python3
"""Formula 11 lifts × Theorem N′: is the surviving ε-set F₂-structured?

Level-(n/2) object: unordered pairs of distinct 3-multisets {U, V} ⊂ μ_{n/2}
with Σ U = Σ V.  Each admits 2^6 sign-lifts to μ_n; a lift ε ∈ F₂⁶ survives
when the signed square-root sums match.

Automatic symmetry: global sign flip ε ↦ ε + 1⁶ preserves survival, so Surv is
always a union of cosets of ⟨1⁶⟩ (in particular even-sized).  The D1 question is
whether Surv is a *single* affine coset, and whether its dimension / direction
correlates with the Theorem N′ coordinate v_{(x+1)}(1_A − 1_B mod 2).

Usage:
  python3 experiments/formula11_Nprime_structure.py
  python3 experiments/formula11_Nprime_structure.py 32 20
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product

from excess_measure_fit import primes_in, subgroup


def sq_roots(mu: list[int], p: int) -> dict[int, list[int]]:
    half: dict[int, list[int]] = {}
    for x in mu:
        half.setdefault((x * x) % p, []).append(x)
    return half


def is_affine_coset(points: list[tuple[int, ...]], dim: int = 6) -> tuple[bool, int]:
    if len(points) <= 1:
        return True, 0
    pts = [tuple(p) for p in points]
    origin = pts[0]
    vecs: list[tuple[int, ...]] = []
    for q in pts[1:]:
        row = [(q[i] - origin[i]) % 2 for i in range(dim)]
        for b in vecs:
            piv = next((j for j, x in enumerate(b) if x), None)
            if piv is not None and row[piv]:
                row = [(row[j] + b[j]) % 2 for j in range(dim)]
        if any(row):
            vecs.append(tuple(row))
    span = {tuple([0] * dim)}
    for b in vecs:
        span |= {tuple((s[i] + b[i]) % 2 for i in range(dim)) for s in span}
    expected = {tuple((origin[i] + s[i]) % 2 for i in range(dim)) for s in span}
    return set(pts) == expected and len(pts) == len(span), len(vecs)


def v_x1(f: list[int]) -> int:
    """(x+1)-multiplicity of f in F₂[x] (degree < n), n = len(f)."""
    a = [c & 1 for c in f]
    n = len(a)
    if not any(a):
        return n
    v = 0
    while v < n:
        if sum(a) % 2:
            return v
        run = 0
        g = [0] * n
        for k in range(n):
            run ^= a[k]
            g[k] = run
        a = g
        v += 1
        if not any(a):
            return v
    return v


def v_x1_from_indices(A: tuple[int, ...], B: tuple[int, ...], n: int) -> int:
    f = [0] * n
    for a in A:
        f[a % n] ^= 1
    for b in B:
        f[b % n] ^= 1
    return v_x1(f)


def enumerate_at_prime(n: int, p: int) -> dict:
    mu = [int(x) for x in subgroup(n, p)]
    roots = sq_roots(mu, p)
    mu_half = sorted({(x * x) % p for x in mu})
    assert len(mu_half) == n // 2

    # Level-n collisions, bucketed by (e1,e2)
    buckets: dict[tuple[int, int], list[tuple[int, ...]]] = defaultdict(list)
    for i, j, k in combinations_with_replacement(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        buckets[(e1, e2)].append((i, j, k))

    branch_i = branch_ii = 0
    # Group branch-(ii) colliding pairs by their unordered square-multiset key
    w_surv: dict[tuple, list[tuple[int, ...]]] = {}
    w_meta: dict[tuple, tuple] = {}  # key -> (v, example A,B)

    for g in buckets.values():
        u = sorted(set(g))
        if len(u) < 2:
            continue
        for A, B in combinations(u, 2):
            As = tuple(sorted((mu[a] * mu[a]) % p for a in A))
            Bs = tuple(sorted((mu[b] * mu[b]) % p for b in B))
            if As == Bs:
                branch_i += 1
                continue
            branch_ii += 1
            key = tuple(sorted([As, Bs]))
            if key in w_surv:
                continue
            # Compute Surv once per w-collision
            wa, wb = As, Bs
            opts_a = [roots[y] for y in wa]
            opts_b = [roots[y] for y in wb]
            # Prefer roots that are actual lifts present? all roots in μ_n
            ref_a = [opts_a[t][0] for t in range(3)]
            ref_b = [opts_b[t][0] for t in range(3)]
            surv = []
            for sa in product(*opts_a):
                for sb in product(*opts_b):
                    if (sum(sa) - sum(sb)) % p != 0:
                        continue
                    eps = tuple(
                        [0 if sa[t] == ref_a[t] else 1 for t in range(3)]
                        + [0 if sb[t] == ref_b[t] else 1 for t in range(3)]
                    )
                    surv.append(eps)
            surv = list(set(surv))
            w_surv[key] = surv
            w_meta[key] = (v_x1_from_indices(A, B, n), A, B)

    classes: Counter[str] = Counter()
    sizes: Counter[int] = Counter()
    dims: Counter[int] = Counter()
    affine_yes = affine_no = 0
    by_v: dict[int, list[int]] = defaultdict(list)
    dir1: Counter[tuple[int, ...]] = Counter()
    has_all_one = 0
    total_w = len(w_surv)

    one = (1, 1, 1, 1, 1, 1)
    for key, surv in w_surv.items():
        ok, dim = is_affine_coset(surv)
        if ok:
            affine_yes += 1
            classes[f"affine_dim{dim}_size{len(surv)}"] += 1
        else:
            affine_no += 1
            classes[f"unstructured_size{len(surv)}"] += 1
        sizes[len(surv)] += 1
        dims[dim if ok else -1] += 1
        vv = w_meta[key][0]
        by_v[vv].append(len(surv))
        # closed under +1⁶?
        sset = set(surv)
        if all(tuple((e[i] + 1) % 2 for i in range(6)) in sset for e in surv):
            has_all_one += 1
        if ok and dim == 1 and len(surv) == 2:
            p0, p1 = sorted(surv)
            d = tuple((p1[i] - p0[i]) % 2 for i in range(6))
            dir1[d] += 1

    return dict(
        n=n,
        p=p,
        branch_i=branch_i,
        branch_ii_pairs=branch_ii,
        w_collisions=total_w,
        affine_yes=affine_yes,
        affine_no=affine_no,
        classes=dict(classes),
        sizes=dict(sizes),
        dims=dict(dims),
        closed_under_allone=has_all_one,
        mean_surv_by_v={v: sum(s) / len(s) for v, s in sorted(by_v.items())},
        count_by_v={v: len(s) for v, s in sorted(by_v.items())},
        dim1_directions=dict(dir1.most_common(8)),
        one_is_direction=dir1.get(one, 0),
    )


def main() -> None:
    args = [a for a in sys.argv[1:] if a.isdigit()]
    ns = [int(args[0])] if args else [16, 32, 64]
    budget = int(args[1]) if len(args) > 1 else (30 if max(ns) <= 32 else 15)

    print("Formula 11 × N′: Surv structure per level-(n/2) sum-collision")
    print("Automatic: Surv closed under +1⁶.  D1: is Surv a single affine coset?\n")

    gy = gn = 0
    for n in ns:
        ps = primes_in(n, budget)
        print(f"=== n={n}, {len(ps)} window primes ===")
        agg_c: Counter[str] = Counter()
        agg_s: Counter[int] = Counter()
        agg_d: Counter[int] = Counter()
        by_v: dict[int, list[float]] = defaultdict(list)
        dir_all: Counter[tuple[int, ...]] = Counter()
        bi = bii = wtot = closed = 0
        ay = an = 0
        for p in ps:
            r = enumerate_at_prime(n, p)
            if r["w_collisions"] == 0 and r["branch_i"] == 0:
                continue
            bi += r["branch_i"]
            bii += r["branch_ii_pairs"]
            wtot += r["w_collisions"]
            ay += r["affine_yes"]
            an += r["affine_no"]
            closed += r["closed_under_allone"]
            for k, v in r["classes"].items():
                agg_c[k] += v
            for k, v in r["sizes"].items():
                agg_s[k] += v
            for k, v in r["dims"].items():
                agg_d[k] += v
            for v, m in r["mean_surv_by_v"].items():
                by_v[v].append(m)
            for d, c in r["dim1_directions"].items():
                dir_all[d] += c
            print(
                f"  p={p}: (i)-pairs={r['branch_i']}  w-collisions={r['w_collisions']}  "
                f"affine={r['affine_yes']}/{r['affine_yes']+r['affine_no']}  "
                f"sizes={r['sizes']}  +1⁶-closed={r['closed_under_allone']}/"
                f"{r['w_collisions']}  dirs={r['dim1_directions']}"
            )
        gy += ay
        gn += an
        print(f"  TOTAL (i)-pairs={bi}  (ii)-pairs={bii}  distinct w={wtot}")
        print(f"  classes: {dict(agg_c)}")
        print(f"  sizes:   {dict(agg_s)}")
        print(f"  dims:    {dict(agg_d)}")
        print(
            "  mean|Surv| by v: "
            + (
                ", ".join(
                    f"v={v}: {sum(ms)/len(ms):.2f}(n={len(ms)})"
                    for v, ms in sorted(by_v.items())
                )
                or "(none)"
            )
        )
        print(f"  dim1 directions (top): {dict(dir_all.most_common(6))}")
        print()

    print(
        f"GLOBAL: {gy} affine / {gn} not "
        f"({100 * gy / max(1, gy + gn):.1f}% affine cosets)"
    )
    if gn == 0 and gy > 0:
        print("  -> Surv is always an affine coset in this sample.")
        print("  -> Full windows also admit |Surv|=6 (non-affine); see formula11_Surv_affine.md")
    elif gy == 0 and gn > 0:
        print("  -> Surv NEVER affine in this sample.")
    else:
        print("  -> MIXED affine / non-affine (size-6 = three <1^6>-orbits).")
    print("  Gate: prove |Surv|=O(1) (measured max 6), then bound #w at p>=4(n/2)^2.")


if __name__ == "__main__":
    main()
