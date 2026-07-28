#!/usr/bin/env python3
"""ANTIPODAL EXCESS: the decisive measurement for R1 (ROUTES.md R1, corpus
FOLDCOUPLING.IS.CRYSTALLINITY).

THE IDENTITY. For a received word f and a list-member codeword c on mu_n,
split the n/2 antipodal pairs {x,-x} by how f,c agree there:
    d = #{pairs where BOTH x and -x agree}      (= |Both(f,c)|)
    s = #{pairs with exactly one of x,-x agreeing}
    z = #{pairs where NEITHER agrees}
agr = 2d + s,  n/2 = d + s + z  =>  d = (agr - n/2) + z, i.e.

    X(f,c) := |Both(f,c)| - (agr(f,c) - n/2)  =  z  >= 0        (EXACT)

so the classical bound |Both| >= agr - n/2 (used by the fold-coupling route)
is tight (X=0) exactly when the agreement set leaves NO antipodal pair
completely disagreeing, and its slack X is exactly the count of fully-missed
pairs. X=0 is achievable at any agr (an explicit "spread" construction,
below); the maximum achievable X at a given agr is the "clustered"
construction X_max(n,agr) = n/2 - ceil(agr/2) (pack agreement into as few
whole pairs as possible). R1 needs REAL RS agreement sets to sit near
X_max (Theta(n), "crystalline"), not near the X=0 floor (generic/O(1)).

MEASUREMENT: n=16,k=8,p=17 exhaustive (C(16,8)=12870); n=8,k=4,p=17
exhaustive (C(8,4)=70) as a second point; n=32,k=16,p=97 SAMPLED (a random
subsample of 16-subsets, not the full C(32,16)=601,080,390 -- an explicit
"stretch" data point, not exhaustive). For each received word f (random;
codeword+noise at several distances; the antipodal-coset/KKH family;
antipodally-SYMMETRIC f(-x)=f(x); antipodally-ANTISYMMETRIC f(-x)=-f(x)) and
each list element c found at agreement >= a (a >= n/2, where the bound
bites), compute X(f,c), and compare against two explicit synthetic controls
built directly from antipodal-pair combinatorics (no polynomials involved):
'spread' (X=0 by construction) and 'clustered' (X=X_max by construction).

Exact integer arithmetic throughout (all mod p, p in {17,97}), stdlib only.
Run: python3 experiments/antipodal_excess.py
"""

import itertools
import random
from fractions import Fraction
from math import comb


# ------------------------------------------------------------ exact GF(p)

def factor(n: int):
    fs, m, d = set(), n, 2
    while d * d <= m:
        if m % d == 0:
            fs.add(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def find_primitive_root(p: int) -> int:
    fs = factor(p - 1)
    for h in range(2, p):
        if all(pow(h, (p - 1) // f, p) != 1 for f in fs):
            return h


def order_n_generator(p: int, n: int) -> int:
    G = find_primitive_root(p)
    gen = pow(G, (p - 1) // n, p)
    assert pow(gen, n, p) == 1
    for pf in factor(n):
        assert pow(gen, n // pf, p) != 1
    return gen


def make_inv(p: int):
    inv = [0] * p
    for y in range(1, p):
        inv[y] = pow(y, p - 2, p)
    return inv


def domain(gen: int, m: int, p: int):
    return [pow(gen, i, p) for i in range(m)]


# ----------------------------------------------------- Lagrange machinery

def basis_entry(S, pts, r: int, p: int, inv):
    xs = [pts[i] for i in S]
    denom_inv = []
    for i in range(r):
        d = 1
        for j in range(r):
            if j != i:
                d = d * ((xs[i] - xs[j]) % p) % p
        denom_inv.append(inv[d])
    m = len(pts)
    complement = [q for q in range(m) if q not in S]
    per_pt = []
    for qi in complement:
        xq = pts[qi]
        diffs = [(xq - xs[i]) % p for i in range(r)]
        W = 1
        for d in diffs:
            W = W * d % p
        weights = tuple(inv[diffs[i]] * denom_inv[i] % p for i in range(r))
        per_pt.append((W, weights))
    return S, complement, per_pt


def exhaustive_basis(pts, r: int, p: int, inv):
    m = len(pts)
    return [basis_entry(S, pts, r, p, inv)
            for S in itertools.combinations(range(m), r)]


def sampled_basis(m: int, r: int, p: int, inv, pts, num_samples: int, rng):
    seen = set()
    out = []
    while len(out) < num_samples:
        S = tuple(sorted(rng.sample(range(m), r)))
        if S in seen:
            continue
        seen.add(S)
        out.append(basis_entry(S, pts, r, p, inv))
    return out


def list_decode(basis, f, p: int, r: int):
    m = len(f)
    found = {}
    for S, complement, per_pt in basis:
        full = [None] * m
        for i in S:
            full[i] = f[i]
        for qi, (W, weights) in zip(complement, per_pt):
            s = 0
            for j in range(r):
                s += f[S[j]] * weights[j]
            full[qi] = (W * (s % p)) % p
        agree = sum(1 for i in range(m) if full[i] == f[i])
        found[tuple(full)] = agree
    return found


# ---------------------------------------------------- antipodal excess X

def both_agr_x(f, c, n: int):
    half = n // 2
    both = sum(1 for i in range(half) if f[i] == c[i] and f[i + half] == c[i + half])
    agr = sum(1 for j in range(n) if f[j] == c[j])
    return agr, both, both - (agr - half)


def x_max(n: int, agr: int) -> int:
    half = n // 2
    return half - (agr + 1) // 2   # n/2 - ceil(agr/2)


def expected_x_uniform_random(n: int, agr: int) -> Fraction:
    """E[X] for a UNIFORMLY RANDOM agr-subset of the n domain points (exact
    rational, hypergeometric): for one fixed antipodal pair, P(both points in
    the subset) = agr(agr-1)/(n(n-1)); summing over n/2 pairs and using
    X=Both when agr<=n (the trivial agr<n/2 correction floors at 0 via max):
        E[X] = (n/2) * agr(agr-1)/(n(n-1)) - max(0, agr-n/2)
             = agr(agr-1)/(2(n-1)) - max(0, agr-n/2).
    This is the 'chance' baseline: real RS excess should be compared against
    THIS, not just against 0 -- a real list only shows genuine crystalline
    structure if X exceeds this baseline, not merely if X>0."""
    e_both = Fraction(agr * (agr - 1), 2 * (n - 1)) if agr >= 2 else Fraction(0)
    return e_both - max(0, agr - n // 2)


# --------------------------------------------------------------- words

def random_word(m: int, p: int, rng):
    return [rng.randrange(p) for _ in range(m)]


def random_codeword(pts, k: int, p: int, rng):
    coeffs = [rng.randrange(p) for _ in range(k)]
    vals = []
    for x in pts:
        v = 0
        for c in reversed(coeffs):
            v = (v * x + c) % p
        vals.append(v)
    return vals


def add_noise(vals, e: int, p: int, rng):
    n = len(vals)
    idxs = rng.sample(range(n), e)
    out = list(vals)
    for i in idxs:
        old = out[i]
        new = rng.randrange(p)
        while new == old:
            new = rng.randrange(p)
        out[i] = new
    return out


def antipodal_coset_word(pts, k: int, T, p: int):
    """Tower.lean coset family at c=2 (the antipodal family): codeword(x) =
    (x+1)*[x^{2t} - prod_{j in T}(x^2-(g^j)^2)], t=|T|."""
    t = len(T)
    alphas = [pow(pts[j], 2, p) for j in T]
    out = []
    for x in pts:
        x2 = pow(x, 2, p)
        prodT = 1
        for a in alphas:
            prodT = prodT * ((x2 - a) % p) % p
        term = (pow(x, 2 * t, p) - prodT) % p
        out.append((x + 1) % p * term % p)
    return out


def symmetric_word(m: int, p: int, rng):
    half = m // 2
    f = [0] * m
    for i in range(half):
        v = rng.randrange(p)
        f[i] = v
        f[i + half] = v
    return f


def antisymmetric_word(m: int, p: int, rng):
    half = m // 2
    f = [0] * m
    for i in range(half):
        v = rng.randrange(p)
        f[i] = v
        f[i + half] = (-v) % p
    return f


def build_words(pts, n: int, k: int, p: int, rng, n_random, e_list,
                noise_per_e, n_sym, n_anti, coset_T_list):
    words = []
    for _ in range(n_random):
        words.append(("random", random_word(n, p, rng)))
    for e in e_list:
        for _ in range(noise_per_e):
            words.append((f"codeword+noise e={e}",
                          add_noise(random_codeword(pts, k, p, rng), e, p, rng)))
    for T in coset_T_list:
        words.append(("antipodal_coset", antipodal_coset_word(pts, k, list(T), p)))
    for _ in range(n_sym):
        words.append(("symmetric", symmetric_word(n, p, rng)))
    for _ in range(n_anti):
        words.append(("antisymmetric", antisymmetric_word(n, p, rng)))
    return words


# --------------------------------------------------- synthetic controls

def synthetic_pattern(n: int, agr: int, mode: str):
    half = n // 2
    pat = [0] * n
    if mode == "spread":
        if agr <= half:
            for i in range(agr):
                pat[i] = 1
        else:
            for i in range(half):
                pat[i] = 1
            for i in range(agr - half):
                pat[i + half] = 1
    else:  # "clustered"
        full_pairs = agr // 2
        for i in range(full_pairs):
            pat[i] = 1
            pat[i + half] = 1
        if agr % 2 == 1:
            pat[full_pairs] = 1
    return pat


def pattern_both_agr_x(pat, n: int):
    half = n // 2
    both = sum(1 for i in range(half) if pat[i] == 1 and pat[i + half] == 1)
    agr = sum(pat)
    return agr, both, both - (agr - half)


def print_control_table(n: int):
    half = n // 2
    print(f"  n={n}: agr, spread(Both,X), clustered(Both,X), X_max(agr) "
          f"[all exact, from index-set combinatorics only]:")
    for agr in range(half, n + 1):
        _, bs, xs = pattern_both_agr_x(synthetic_pattern(n, agr, "spread"), n)
        _, bc, xc = pattern_both_agr_x(synthetic_pattern(n, agr, "clustered"), n)
        xm = x_max(n, agr)
        assert xs == 0 and xc == xm, "control construction sanity check failed"
        print(f"    agr={agr:>3}  spread: Both={bs:>3} X={xs:>3}   "
              f"clustered: Both={bc:>3} X={xc:>3}   X_max={xm:>3}")


# -------------------------------------------------------------- driver

def analyze_level(label, pts, n, k, basis, p, words, thresholds):
    """For every (f,c) with c in the list at agr>=min(thresholds), bucket X
    by (category, a) for every a in thresholds with agr(f,c)>=a."""
    rows = {}   # (category, a) -> list of (agr, both, x)
    for category, f in words:
        found = list_decode(basis, f, p, k)
        for c_tuple, agr in found.items():
            if agr < min(thresholds):
                continue
            agr2, both, x = both_agr_x(f, list(c_tuple), n)
            assert agr2 == agr
            for a in thresholds:
                if agr >= a:
                    rows.setdefault((category, a), []).append((agr, both, x))
    return rows


def print_level_table(name, rows, thresholds, n):
    cats = sorted(set(c for c, a in rows))
    print(f"\n--- {name} ---")
    hdr = f"{'category':<22}{'a':>4}{'#pairs':>8}{'mean agr':>10}{'mean X':>9}" \
          f"{'max X':>7}{'mean Xmax':>11}{'X/Xmax':>9}{'E[X]rand':>10}{'X/E[X]r':>9}"
    print(hdr)
    agg = {}
    for cat in cats:
        for a in thresholds:
            data = rows.get((cat, a), [])
            if not data:
                continue
            agrs = [d[0] for d in data]
            xs = [d[2] for d in data]
            xmaxs = [x_max(n, ag) for ag in agrs]
            exrands = [float(expected_x_uniform_random(n, ag)) for ag in agrs]
            mean_x = sum(xs) / len(xs)
            mean_xmax = sum(xmaxs) / len(xmaxs)
            mean_exrand = sum(exrands) / len(exrands)
            ratio = mean_x / mean_xmax if mean_xmax > 0 else float("nan")
            ratio_rand = mean_x / mean_exrand if mean_exrand > 0 else float("nan")
            agg[(cat, a)] = (len(data), sum(agrs) / len(agrs), mean_x, max(xs),
                             mean_xmax, ratio, mean_exrand, ratio_rand)
            print(f"{cat:<22}{a:>4}{len(data):>8}{sum(agrs) / len(agrs):>10.2f}"
                  f"{mean_x:>9.2f}{max(xs):>7}{mean_xmax:>11.2f}{ratio:>9.3f}"
                  f"{mean_exrand:>10.3f}{ratio_rand:>9.3f}")
    return agg


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    random.seed(20260728)
    rng = random.Random(20260728)

    print("=" * 92)
    print("EXPLICIT CONTROLS (pure antipodal-pair combinatorics, sanity check "
          "of the X identity and the floor/ceiling references):")
    print("=" * 92)
    for n in (8, 16, 32):
        print_control_table(n)

    # -------------------- level 1: n=16, k=8, p=17 (exhaustive) --------------------
    p16 = 17
    n16, k16 = 16, 8
    gen16 = order_n_generator(p16, n16)
    pts16 = domain(gen16, n16, p16)
    inv16 = make_inv(p16)
    basis16 = exhaustive_basis(pts16, k16, p16, inv16)
    half16 = n16 // 2
    T_all = list(itertools.combinations(range(1, half16), k16 // 2))
    words16 = build_words(pts16, n16, k16, p16, rng, n_random=20,
                          e_list=(4, 5, 6, 7, 8), noise_per_e=2,
                          n_sym=15, n_anti=15, coset_T_list=T_all)
    thresholds16 = [8, 9, 10, 11, 12]
    print(f"\n\nlevel A: n={n16} k={k16} p={p16}  generator g={gen16}  "
          f"({len(words16)} words, exhaustive list-decode over C(16,8)=12870)")
    rows16 = analyze_level("A", pts16, n16, k16, basis16, p16, words16, thresholds16)
    agg16 = print_level_table(f"n={n16} (exhaustive)", rows16, thresholds16, n16)

    # -------------------- level 2: n=8, k=4, p=17 (exhaustive) --------------------
    n8, k8 = 8, 4
    gen8 = pow(gen16, n16 // n8, p16)
    pts8 = domain(gen8, n8, p16)
    basis8 = exhaustive_basis(pts8, k8, p16, inv16)
    half8 = n8 // 2
    T_all8 = list(itertools.combinations(range(1, half8), k8 // 2))
    words8 = build_words(pts8, n8, k8, p16, rng, n_random=15,
                         e_list=(2, 3, 4), noise_per_e=2,
                         n_sym=10, n_anti=10, coset_T_list=T_all8)
    thresholds8 = [4, 5, 6]
    print(f"\n\nlevel B: n={n8} k={k8} p={p16}  generator g={gen8}  "
          f"({len(words8)} words, exhaustive list-decode over C(8,4)=70)")
    rows8 = analyze_level("B", pts8, n8, k8, basis8, p16, words8, thresholds8)
    agg8 = print_level_table(f"n={n8} (exhaustive)", rows8, thresholds8, n8)

    # -------------------- level 3: n=32, k=16, p=97 (SAMPLED, stretch) --------------------
    p32 = 97
    n32, k32 = 32, 16
    gen32 = order_n_generator(p32, n32)
    pts32 = domain(gen32, n32, p32)
    inv32 = make_inv(p32)
    NUM_SAMPLES = 40000
    print(f"\n\nlevel C (STRETCH, SAMPLED not exhaustive): n={n32} k={k32} "
          f"p={p32}  generator g={gen32}  ({NUM_SAMPLES} random 16-subsets "
          f"out of C(32,16)={comb(32, 16):,} -- a sample of the true list, "
          f"NOT complete)")
    basis32 = sampled_basis(n32, k32, p32, inv32, pts32, NUM_SAMPLES, rng)
    half32 = n32 // 2
    T_all32 = [tuple(sorted(rng.sample(range(1, half32), k32 // 2))) for _ in range(4)]
    words32 = build_words(pts32, n32, k32, p32, rng, n_random=5,
                          e_list=(4, 8), noise_per_e=2,
                          n_sym=5, n_anti=5, coset_T_list=T_all32)
    thresholds32 = [16, 18, 20]
    rows32 = analyze_level("C", pts32, n32, k32, basis32, p32, words32, thresholds32)
    agg32 = print_level_table(f"n={n32} (SAMPLED, stretch)", rows32, thresholds32, n32)

    # -------------------- cross-n scaling comparison --------------------
    print("\n" + "=" * 92)
    print("CROSS-n SCALING -- TWO anchors: a=n/2 (max data, agr=n/2 exactly, "
          "X=Both there) and a=n/2+2 (matches earlier fold-coupling grid)")
    print("=" * 92)
    anchor_sets = {
        "a=n/2":   [(8, 4, agg8), (16, 8, agg16), (32, 16, agg32)],
        "a=n/2+2": [(8, 6, agg8), (16, 10, agg16), (32, 18, agg32)],
    }
    for anchor_label, anchors in anchor_sets.items():
        print(f"\n### anchor {anchor_label} ###")
        for stratum_name, cats in [
                ("generic (random+codeword_noise+antipodal_coset)", None),
                ("symmetric", ["symmetric"]),
                ("antisymmetric", ["antisymmetric"])]:
            print(f"\n  stratum: {stratum_name}")
            for n_, a_, agg_ in anchors:
                if cats is None:
                    sel = [(cat, a) for (cat, a) in agg_ if a == a_
                          and cat not in ("symmetric", "antisymmetric")]
                else:
                    sel = [(cat, a) for (cat, a) in agg_ if a == a_ and cat in cats]
                if not sel:
                    print(f"    n={n_:<4} a={a_:<4} (no data)")
                    continue
                npairs = sum(agg_[k_][0] for k_ in sel)
                mean_x = sum(agg_[k_][0] * agg_[k_][2] for k_ in sel) / npairs
                mean_xmax = sum(agg_[k_][0] * agg_[k_][4] for k_ in sel) / npairs
                mean_exrand = sum(agg_[k_][0] * agg_[k_][6] for k_ in sel) / npairs
                ratio = mean_x / mean_xmax if mean_xmax > 0 else float("nan")
                ratio_rand = mean_x / mean_exrand if mean_exrand > 0 else float("nan")
                print(f"    n={n_:<4} a={a_:<4} #pairs={npairs:<8} mean_X={mean_x:<8.3f} "
                      f"mean_Xmax={mean_xmax:<8.3f} X/Xmax={ratio:<7.3f} "
                      f"E[X]_random={mean_exrand:<8.3f} X/E[X]_random={ratio_rand:<6.3f} "
                      f"mean_X/n={mean_x / n_:.4f}")

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    print("TWO different questions, read from different columns:")
    print("  (i)  is X = Theta(n) in raw magnitude?  -- read mean_X/n across n.")
    print("  (ii) is X = Theta(n) BEYOND what a uniformly random agreement set")
    print("       of the same size already gives 'for free'?  -- read")
    print("       X/E[X]_random: this is the actual crystallinity test, since")
    print("       E[X]_random = agr(agr-1)/(2(n-1)) - max(0,agr-n/2) is ITSELF")
    print("       Theta(n) whenever agr is a constant fraction of n (e.g. at")
    print("       a=n/2). A route that only recovers X~E[X]_random gets nothing")
    print("       an adversary couldn't already get from a coin flip.")
    print("  X/E[X]_random near 1 across ALL strata (including symmetric and")
    print("      antisymmetric f) => real RS lists are NOT more antipodally")
    print("      clustered than chance -- R1 dies (crystallinity absent).")
    print("  X/E[X]_random >> 1, growing with n, and/or specific to the")
    print("      symmetric/antisymmetric strata => genuine crystallinity")
    print("      present -- R1 alive, proof must consume it.")
    print("See the final report for the specific reading.")


if __name__ == "__main__":
    main()
