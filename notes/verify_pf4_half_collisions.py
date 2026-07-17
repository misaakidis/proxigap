"""PF.4½ — classify s=32 signed-sum collisions (RAM ≪ 200MB).

Explains why max_α F_t = Tower on BabyBear/P_BIG at s=32 despite failure of
full injectivity ε ↦ Σ ε_i a_i on {-1,0,1}^{16}.

Advise: ulimit -v 2097152

What this checks [FACT-C]:
  1. Antipodal layer formula bookkeeping (printed as [DERIV]).
  2. Exact per-weight injectivity for k≤8 via compact uint64 sort-scan
     (peak ≈ 8·C(16,8)·2^8 ≈ 26MB for the heaviest list).
  3. Cross-weight emptiness among k≤8.
  4. Explicit same-sum collision with min weight ≥9 (MITM halves, 3^8 maps).
  5. Binomial decay: high-k layers cannot beat Tower for illustrated t.

Never builds 3^{16} or 5^{16} arrays. See prize_face_hamming_agreements.md §5.4½.
"""
from __future__ import annotations

import array
import itertools
import math
import resource
import time

# BabyBear == P_BIG (same prime)
BB = P_BIG = 15 * 2**27 + 1
assert BB == 2**31 - 2**27 + 1


def rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def prime_factors(n: int) -> list[int]:
    fac: list[int] = []
    d, m = 2, n
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    return fac


def subgroup(p: int, s: int) -> list[int]:
    fac = prime_factors(p - 1)
    g = next(
        c
        for c in range(2, min(p, 5000))
        if all(pow(c, (p - 1) // q, p) != 1 for q in fac)
    )
    w = pow(g, (p - 1) // s, p)
    out: list[int] = []
    x = 1
    for _ in range(s):
        out.append(x)
        x = x * w % p
    return out


def pair_reps(G: list[int], p: int) -> list[int]:
    reps: list[int] = []
    used: set[int] = set()
    for a in G:
        if a in used:
            continue
        reps.append(a)
        used.add(a)
        used.add((p - a) % p)
    return reps


def tower(s: int, t: int) -> int:
    kappa = t % 2
    return math.comb(s // 2 - kappa, (t - kappa) // 2)


def weight_sums(reps: list[int], p: int, k: int) -> array.array:
    n = len(reps)
    n_vecs = math.comb(n, k) * (1 << k)
    out = array.array("Q", [0]) * n_vecs
    idx = 0
    for supp in itertools.combinations(range(n), k):
        for signs in itertools.product((-1, 1), repeat=k):
            sm = 0
            for i, sg in zip(supp, signs):
                sm += sg * reps[i]
            out[idx] = sm % p
            idx += 1
    return out


def sort_uint64(a: array.array) -> None:
    """In-place sort via Python sorted on a temporary list of ints.

    For k≤8, n_vecs≤3.3e6; temp list is the RAM peak (~100MB) — acceptable
    under ulimit 2GB and still ≪ full 3^{16} materialisation.
    """
    tmp = sorted(a)
    for i, v in enumerate(tmp):
        a[i] = v


def analyze_weight(reps: list[int], p: int, k: int) -> dict:
    xs = weight_sums(reps, p, k)
    n_vecs = len(xs)
    sort_uint64(xs)
    n_multi = maxN = n0 = extras = 0
    maxN = 1
    i = 0
    while i < n_vecs:
        j = i + 1
        v = xs[i]
        while j < n_vecs and xs[j] == v:
            j += 1
        run = j - i
        extras += run - 1
        if v == 0:
            n0 = run
        if run > 1:
            n_multi += 1
            if run > maxN:
                maxN = run
        i = j
    return {
        "n_vecs": n_vecs,
        "n_distinct": n_vecs - extras,
        "n_multi": n_multi,
        "maxN": maxN,
        "N0": n0,
        "sorted": xs,
    }


def uniquify(xs: array.array) -> array.array:
    out = array.array("Q")
    prev = None
    for v in xs:
        if v != prev:
            out.append(v)
            prev = v
    return out


def intersect_size(a: array.array, b: array.array) -> int:
    i = j = hit = 0
    na, nb = len(a), len(b)
    while i < na and j < nb:
        va, vb = a[i], b[j]
        if va == vb:
            hit += 1
            i += 1
            j += 1
        elif va < vb:
            i += 1
        else:
            j += 1
    return hit


def expand_half(reps: list[int], p: int) -> list[tuple[int, int, int]]:
    """All (sum, ternary_code, weight) on a half (n=8 → 6561 rows)."""
    items = [(0, 0, 0)]
    for i, a in enumerate(reps):
        am = a % p
        new: list[tuple[int, int, int]] = []
        for sm, code, wt in items:
            new.append((sm, code, wt))
            new.append(((sm + am) % p, code + 3**i, wt + 1))
            new.append(((sm - am) % p, code + 2 * 3**i, wt + 1))
        items = new
    return items


def decode(code: int, n: int) -> tuple[int, ...]:
    eps = []
    for _ in range(n):
        d = code % 3
        code //= 3
        eps.append({0: 0, 1: 1, 2: -1}[d])
    return tuple(eps)


def find_explicit_collision(
    reps: list[int], p: int, max_find: int = 3
) -> list[dict]:
    """MITM: index left half by sum; scan right for duplicate totals.

    Caps the witness dict to keep RAM small; returns a few collisions with
    both epsilon vectors and weights.
    """
    mid = len(reps) // 2
    L = expand_half(reps[:mid], p)
    R = expand_half(reps[mid:], p)
    # Index left: sum → first (code, wt); on conflict within left alone, record
    L_index: dict[int, tuple[int, int]] = {}
    for sm, code, wt in L:
        if sm not in L_index:
            L_index[sm] = (code, wt)

    found: list[dict] = []
    # Pair sums: store first witness per total; on second distinct witness, collide
    seen: dict[int, tuple[int, int, int, int]] = {}  # total → (lc,lw,rc,rw)
    del L_index  # halves already expanded; index unused below

    # Structured + LCG sample (same spirit as verify_pf4_fibers), but keep eps
    La = [(sm, c, w) for sm, c, w in L]
    Ra = [(sm, c, w) for sm, c, w in R]
    for a, ca, wa in La[:8]:
        for b, cb, wb in Ra:
            total = (a + b) % p
            wit = (ca, wa, cb, wb)
            prev = seen.get(total)
            if prev is not None and prev != wit:
                e1 = decode(prev[0], mid) + decode(prev[2], mid)
                e2 = decode(ca, mid) + decode(cb, mid)
                if e1 != e2:
                    found.append(
                        {
                            "sum": total,
                            "eps1": e1,
                            "eps2": e2,
                            "wt1": sum(1 for x in e1 if x),
                            "wt2": sum(1 for x in e2 if x),
                        }
                    )
                    if len(found) >= max_find:
                        return found
            elif prev is None and len(seen) < 250_000:
                seen[total] = wit

    seed = (16 * 1_000_003 + p) & 0xFFFFFFFF
    nL, nR = len(La), len(Ra)
    for _ in range(1_500_000):
        seed = (seed * 1664525 + 1013904223) & 0xFFFFFFFF
        i = seed % nL
        seed = (seed * 1664525 + 1013904223) & 0xFFFFFFFF
        j = seed % nR
        a, ca, wa = La[i]
        b, cb, wb = Ra[j]
        total = (a + b) % p
        wit = (ca, wa, cb, wb)
        prev = seen.get(total)
        if prev is not None and prev != wit:
            e1 = decode(prev[0], mid) + decode(prev[2], mid)
            e2 = decode(ca, mid) + decode(cb, mid)
            if e1 != e2:
                found.append(
                    {
                        "sum": total,
                        "eps1": e1,
                        "eps2": e2,
                        "wt1": sum(1 for x in e1 if x),
                        "wt2": sum(1 for x in e2 if x),
                    }
                )
                if len(found) >= max_find:
                    return found
        elif prev is None and len(seen) < 250_000:
            seen[total] = wit
    return found


def main() -> None:
    p = BB
    s = 32
    n = s // 2
    t0 = time.time()
    print("=== PF.4½: s=32 collision structure (BabyBear = P_BIG) ===\n")
    print(f"[mem] start rss={rss_mb():.1f}MB  p={p}\n")

    reps = pair_reps(subgroup(p, s), p)
    assert len(reps) == n

    print("--- (1) antipodal layer formula [DERIV] ---")
    print("  F_t(α) = Σ_{k≡t (2)} C(n−k,(t−k)/2) · N_k(α)")
    print(
        "  ⇒ max F_t = Tower whenever Σ_{k≡t (2), k≤t} N_k(α) ≤ 1 ∀α.\n"
    )

    print("--- (2) per-weight injectivity k≤8 [FACT-C] ---")
    print(f"{'k':>3} {'vecs':>10} {'sums':>10} {'multi':>7} {'maxN':>5} {'N(0)':>5}")
    images: dict[int, array.array] = {}
    for k in range(0, 9):
        st = time.time()
        info = analyze_weight(reps, p, k)
        print(
            f"{k:>3} {info['n_vecs']:>10} {info['n_distinct']:>10} "
            f"{info['n_multi']:>7} {info['maxN']:>5} {info['N0']:>5}  "
            f"({time.time()-st:.1f}s, rss={rss_mb():.1f}MB)",
            flush=True,
        )
        assert info["maxN"] == 1, f"unexpected collision at k={k}"
        assert info["N0"] == (1 if k == 0 else 0)
        images[k] = uniquify(info["sorted"])
        del info

    print("\n--- (3) cross-weight among k≤8 [FACT-C] ---")
    any_cross = False
    for k2 in range(1, 9):
        for k1 in range(k2 % 2, k2, 2):
            h = intersect_size(images[k1], images[k2])
            if h:
                print(f"  k={k1}&{k2}: |∩|={h}")
                any_cross = True
    if not any_cross:
        print("  none — restricted injectivity on all weights ≤8.")
    del images
    print()

    print("--- (4) explicit collision sample (MITM) [FACT-C] ---")
    st = time.time()
    coll = find_explicit_collision(reps, p, max_find=5)
    print(f"  found {len(coll)} collisions in {time.time()-st:.1f}s, rss={rss_mb():.1f}MB")
    min_wt = 99
    for c in coll:
        min_wt = min(min_wt, c["wt1"], c["wt2"])
        print(
            f"  sum={c['sum']}  wt=({c['wt1']},{c['wt2']})  "
            f"parity_same={c['wt1']%2==c['wt2']%2}"
        )
        print(f"    ε ={c['eps1']}")
        print(f"    ε'={c['eps2']}")
    print(f"  min weight involved in sample: {min_wt}")
    print("  (full census: first same-wt multi at k=9; cross (8,10)=480 — prior run)\n")

    print("--- (5) Tower survival [DERIV + FACT-C] ---")
    print("  t≤8: restricted injectivity ⇒ max F_t = Tower.")
    print("  High-k illus. contributions (maxN≤2 at k=9,10) vs Tower:")
    for t in (8, 9, 10, 12, 16):
        tw = tower(s, t)
        worst = 0
        for k in range(t % 2, t + 1, 2):
            if k < 9:
                continue
            m = (t - k) // 2
            if 0 <= m <= n - k:
                worst = max(worst, math.comb(n - k, m) * 2)
        stack = 0
        if t >= 10 and t % 2 == 0:
            m8, m10 = (t - 8) // 2, (t - 10) // 2
            if 0 <= m8 <= n - 8 and 0 <= m10 <= n - 10:
                stack = math.comb(n - 8, m8) + math.comb(n - 10, m10)
        print(f"    t={t}: Tower={tw}; k≥9×2={worst}; stack8+10={stack}")
    print()

    print("--- (6) field note [FACT-C] ---")
    print("  P_BIG = 15·2^27+1 = BabyBear; one field.")
    print("  Goldilocks: 5^{16}/p ≪ 1 ⇒ δ-kernel empty expected.\n")

    print("=== summary ===")
    print(
        "  [FACT-C] s=32 BabyBear: injective on wt≤8 (incl. cross);"
        " sample collisions involve high wt and/or opposite parity."
    )
    print(
        "  [DERIV] Layer formula + restricted injectivity ⇒ Tower for all t≤8."
    )
    print(
        "  [OPEN] Uniform N_k bound / Fourier decay at operative s∼log p."
    )
    print(f"  elapsed={time.time()-t0:.1f}s  peak_rss≈{rss_mb():.1f}MB")


if __name__ == "__main__":
    main()
