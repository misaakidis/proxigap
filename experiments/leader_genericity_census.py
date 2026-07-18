#!/usr/bin/env python3
"""Leader-genericity census: persistent lists on non-aligned Agr(f2,v) vs annealed.

Prize-focus half of the persistent sector (objects.md). Leaders found by
interpolating f2 on random k-subsets (local decoding), not by sampling
codewords (which miss agr>=k+2 at n/q ≪ 1).

PREDICTIONS (pre-registered):
 G1 Random f2 large-agr Z: almost none fiber-aligned.
 G2 On non-aligned Z, lists at annealed-edge theta stay O(1)·A_Z.
 G3 Planted fiber-aligned near-codeword: aligned Z + elevated list (sanity).
"""
from __future__ import annotations

import itertools
import math
import random
from collections import Counter

random.seed(91)

P, N, K = 97, 32, 4
M_FIBER = 2
THETAS = (6, 7, 8)
N_F2_RANDOM = 6
N_INTERP_TRIES = 2500  # random k-subsets to search for leaders
MAX_LEADERS = 10
N_RAND_WORDS = 8
MIN_AGR = K + 2  # 6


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


def interpolate_word(xs: list[int], ys: list[int], mu: list[int], p: int, k: int) -> list[int] | None:
    """Lagrange degree <k through (xs,ys); evaluate on mu."""
    assert len(xs) == k == len(ys)
    INV = [0] * p
    for a in range(1, p):
        INV[a] = pow(a, p - 2, p)
    wgt = []
    for i in range(k):
        den = 1
        for j in range(k):
            if j != i:
                den = den * (xs[i] - xs[j]) % p
        if den == 0:
            return None
        wgt.append(ys[i] * INV[den] % p)
    out = []
    for x in mu:
        tot = 0
        for i in range(k):
            num = 1
            for j in range(k):
                if j != i:
                    num = num * (x - xs[j]) % p
            tot = (tot + wgt[i] * num) % p
        out.append(tot)
    return out


def is_fiber_aligned(Z: list[int], mu: list[int], m: int, p: int) -> bool:
    if not Z:
        return True
    Zset = set(Z)
    images = {pow(x, m, p) for x in Z}
    for x in mu:
        if pow(x, m, p) in images and x not in Zset:
            return False
    return True


def A_Z(m: int, theta: int, p: int, k: int) -> float:
    if theta > m or theta < 0:
        return 0.0
    return math.comb(m, theta) * (p ** (k + 1 - theta))


def list_on_Z(Z: list[int], fvals: list[int], p: int, k: int) -> Counter:
    INV = [0] * p
    for a in range(1, p):
        INV[a] = pow(a, p - 2, p)
    m = len(Z)
    best: dict[tuple[int, ...], int] = {}
    theta_min = min(THETAS)
    for S in itertools.combinations(range(m), k):
        xs = [Z[i] for i in S]
        ys = [fvals[i] for i in S]
        wgt = []
        ok = True
        for i in range(k):
            den = 1
            for j in range(k):
                if j != i:
                    den = den * (xs[i] - xs[j]) % p
            if den == 0:
                ok = False
                break
            wgt.append(ys[i] * INV[den] % p)
        if not ok:
            continue
        ev = []
        agr = 0
        for t, x in enumerate(Z):
            tot = 0
            for i in range(k):
                num = 1
                for j in range(k):
                    if j != i:
                        num = num * (x - xs[j]) % p
                tot = (tot + wgt[i] * num) % p
            ev.append(tot)
            if tot == fvals[t]:
                agr += 1
        if agr >= theta_min:
            key = tuple(ev)
            if agr > best.get(key, 0):
                best[key] = agr
    ctr: Counter = Counter()
    for agr in best.values():
        for th in THETAS:
            if agr >= th:
                ctr[th] += 1
    return ctr


def find_leaders_by_interp(f2: list[int], mu: list[int], p: int, k: int, rng: random.Random,
                           extra: list[list[int]] | None = None):
    """Return unique words (as tuples) with agr(f2,·) >= MIN_AGR."""
    found: dict[tuple[int, ...], int] = {}
    n = len(mu)
    tries = list(range(N_INTERP_TRIES))
    for _ in tries:
        S = rng.sample(range(n), k)
        xs = [mu[i] for i in S]
        ys = [f2[i] for i in S]
        w = interpolate_word(xs, ys, mu, p, k)
        if w is None:
            continue
        a = sum(1 for i in range(n) if w[i] == f2[i])
        if a >= MIN_AGR:
            key = tuple(w)
            if a > found.get(key, 0):
                found[key] = a
    if extra:
        for w in extra:
            a = sum(1 for i in range(n) if w[i] == f2[i])
            if a >= MIN_AGR:
                key = tuple(w)
                if a > found.get(key, 0):
                    found[key] = a
    ranked = sorted(found.items(), key=lambda kv: -kv[1])
    return [(a, list(w)) for w, a in ranked[:MAX_LEADERS]]


def run_pool(label: str, f2: list[int], mu: list[int], p: int, k: int, rng: random.Random,
             extra_leaders: list[list[int]] | None = None) -> dict:
    leaders = find_leaders_by_interp(f2, mu, p, k, rng, extra_leaders)
    stats = {
        "n_leaders": len(leaders),
        "aligned": 0,
        "non": 0,
        "max_ratio_non": 0.0,
        "elev_non": 0,
        "agr_max": leaders[0][0] if leaders else 0,
        "detail": [],
    }
    if not leaders:
        print(f"  [{label}] no leaders agr>={MIN_AGR}")
        return stats

    for agr0, v in leaders:
        idx = [i for i in range(len(mu)) if f2[i] == v[i]]
        Z = [mu[i] for i in idx]
        aligned = is_fiber_aligned(Z, mu, M_FIBER, p)
        if aligned:
            stats["aligned"] += 1
        else:
            stats["non"] += 1

        words = [[f2[i] for i in idx]]
        for _ in range(N_RAND_WORDS):
            w = rs_word([rng.randrange(p) for _ in range(k)], mu, p)
            words.append([w[i] for i in idx])
        for _ in range(N_RAND_WORDS):
            words.append([rng.randrange(p) for _ in Z])

        # max list / A over words, per theta
        ratios = {}
        for th in THETAS:
            Az = A_Z(len(Z), th, p, k)
            mx = 0
            for fvals in words:
                mx = max(mx, list_on_Z(Z, fvals, p, k)[th])
            ratio = (mx / Az) if Az > 0 else 0.0
            ratios[th] = (mx, Az, ratio)
            if not aligned and Az >= 1.0:
                stats["max_ratio_non"] = max(stats["max_ratio_non"], ratio)
                if mx > max(3.0 * Az, 3):
                    stats["elev_non"] += 1

        stats["detail"].append((agr0, len(Z), aligned, ratios))

    print(
        f"  [{label}] leaders={stats['n_leaders']} agr_max={stats['agr_max']} "
        f"aligned={stats['aligned']} non={stats['non']} "
        f"elev_non={stats['elev_non']} max_list/A_non={stats['max_ratio_non']:.2f}"
    )
    # print a few leader lines
    for agr0, mZ, al, ratios in stats["detail"][:3]:
        bits = " ".join(
            f"θ{th}:{ratios[th][0]}/{ratios[th][1]:.2g}" for th in THETAS
        )
        print(f"      agr={agr0} |Z|={mZ} aligned={al}  {bits}")
    return stats


def plant_aligned_near_code(mu: list[int], p: int, k: int, rng: random.Random):
    images = []
    for x in mu:
        y = pow(x, M_FIBER, p)
        if y not in images:
            images.append(y)
        if len(images) >= 8:
            break
    Zset = {x for x in mu if pow(x, M_FIBER, p) in set(images)}
    assert len(Zset) == 16
    coeffs = [rng.randrange(p) for _ in range(k)]
    v = rs_word(coeffs, mu, p)
    f2 = [v[i] if mu[i] in Zset else rng.randrange(p) for i in range(len(mu))]
    return f2, v, sorted(Zset)


def main() -> None:
    print("Leader-genericity census — predictions G1–G3")
    print(f"p={P} n={N} k={K} thetas={THETAS} min_agr={MIN_AGR}")
    for th in THETAS:
        bits = [f"A_{m}({th})={A_Z(m, th, P, K):.3g}" for m in (8, 10, 12, 16)]
        print("  " + "  ".join(bits))

    mu = build_mu(P, N)
    rng = random.Random(91)

    def accumulate(label_prefix: str, f2s: list[list[int]], extra=None):
        totals = Counter()
        max_ratio = 0.0
        for i, f2 in enumerate(f2s):
            st = run_pool(f"{label_prefix}{i}", f2, mu, P, K, rng, extra)
            totals["aligned"] += st["aligned"]
            totals["non"] += st["non"]
            totals["elev_non"] += st["elev_non"]
            max_ratio = max(max_ratio, st["max_ratio_non"])
        tot = totals["aligned"] + totals["non"]
        print(
            f"\n  {label_prefix.upper()} TOTAL aligned={totals['aligned']} non={totals['non']} "
            f"elev_non={totals['elev_non']} max_list/A_non={max_ratio:.2f}"
        )
        if tot:
            print(f"  G1-style frac_aligned={totals['aligned']/tot:.3f}")
        print(f"  G2-style elev_non={totals['elev_non']} max_ratio={max_ratio:.2f}")
        return totals, max_ratio

    print("\n-- random f2 (small |Z| leaders; A≪1 so list=1 is not blowup) --")
    accumulate("rand", [[rng.randrange(P) for _ in range(N)] for _ in range(N_F2_RANDOM)])

    print("\n-- near-codeword f2 = v + e errors (large |Z|, typically non-aligned) --")
    near = []
    for n_err in (4, 8, 12):
        for _ in range(2):
            v = rs_word([rng.randrange(P) for _ in range(K)], mu, P)
            f2 = v[:]
            for j in rng.sample(range(N), n_err):
                f2[j] = (f2[j] + 1 + rng.randrange(P - 1)) % P
            near.append(f2)
    accumulate("near", near)

    print("\n-- planted aligned near-code (G3) --")
    f2, v, Z = plant_aligned_near_code(mu, P, K, rng)
    assert is_fiber_aligned(Z, mu, M_FIBER, P)
    idx = [i for i in range(len(mu)) if mu[i] in set(Z)]
    fvals = [f2[i] for i in idx]
    ctr = list_on_Z(Z, fvals, P, K)
    print(
        "  planted |Z|=%d agr(f2,v*)=%d lists: " % (len(Z), sum(1 for i in range(N) if f2[i] == v[i]))
        + ", ".join(f"θ={th}:{ctr[th]} (A={A_Z(len(Z), th, P, K):.3g})" for th in THETAS)
    )
    run_pool("plant", f2, mu, P, K, rng, extra_leaders=[v])


if __name__ == "__main__":
    main()
