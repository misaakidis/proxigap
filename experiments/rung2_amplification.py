#!/usr/bin/env python3
"""TWO MEASUREMENTS FOR THE R2 ATTACK (reuses fold_coupling_list.py /
antipodal_excess.py machinery: exact k-subset interpolation list-decoding,
even/odd antipodal fold).

(1) RUNG-2 BASE CASE (Proxigap/Domain/Ladder.lean). `IsRung F L k Lst delta`
says every received word has AT MOST `Lst` codewords within `delta`.
`st20Radius Lst n k = Lst/(Lst+1) * (n-k+1)/n` is [ST20]'s generalized
Singleton radius: generic RS codes attain rung `Lst` EXACTLY up to that
radius ([BGM]), so a genuine `Lst+1`-clump (here `Lst=2`, a TRIPLE: some
received word f with `|Lambda(f,a)| >= 3`) appearing at agreement `a` ABOVE
the corresponding `a_st20 = n*(1 - st20Radius(2,n,k))` would be a
mu_n-SPECIFIC excess over the generic prediction -- a genuine rung failure
worth lifting to n=2^20. `a_st20` is compared against the empirical maximum
`a` at which a triple is found (over a diverse word sample; NOT a certified
universal maximum, honestly flagged), and against the Johnson threshold
`a_johnson = n*sqrt((k-1)/n)` (float, irrational in general).

CAVEAT WORTH REPORTING ON ITS OWN: a DIFFERENT, stricter reading of "triple
pairwise agreeing at >=a" -- literal codeword-codeword agreement, not just
common membership in one word's list -- is capped by Singleton at
kappa_max = k-1 for ANY two DISTINCT degree-<k codewords, independent of any
genericity question. At n=16,k=8, kappa_max=7 < a_st20=10, so that stricter
reading is VACUOUSLY untestable here (three distinct codewords can never
pairwise-agree above 7, so they trivially can't reach a_st20=10). This
script reports that fact explicitly and uses the standard `IsRung`/list-size
reading (matching Ladder.lean's own formalization) as the meaningful test.

(2) RANDOMNESS AMPLIFICATION (leftover-hash direction). Fold STRUCTURED
received words at n=16 (KKH/coset, antipodally-symmetric, codeword+noise)
with EVERY gamma in F_17; compare the resulting list-size PROFILE
distribution (over gamma) at n=8 against the profile distribution of GENUINE
RANDOM n=8 received words (the exhaustive n=8 baseline). If folding with a
random gamma "washes out" the structure, the two distributions should be
statistically close (small total-variation distance); a persistent gap is a
measurable downstairs signature that amplification fails to erase.

Exact integer/rational arithmetic throughout (mod 17 or mod 97; TV distances
as exact Fractions from integer histogram counts). House conventions.
Run: python3 experiments/rung2_amplification.py
"""

import itertools
import math
import random
from fractions import Fraction

# ============================================================
# exact GF(p) + Lagrange machinery (shared with fold_coupling_list.py)
# ============================================================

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
    return gen


def make_inv(p: int):
    inv = [0] * p
    for y in range(1, p):
        inv[y] = pow(y, p - 2, p)
    return inv


def domain(gen: int, m: int, p: int):
    return [pow(gen, i, p) for i in range(m)]


def basis_entry(S, pts, r, p, inv):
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


def exhaustive_basis(pts, r, p, inv):
    m = len(pts)
    return [basis_entry(S, pts, r, p, inv) for S in itertools.combinations(range(m), r)]


def sampled_basis(m, r, p, inv, pts, num_samples, rng):
    seen, out = set(), []
    while len(out) < num_samples:
        S = tuple(sorted(rng.sample(range(m), r)))
        if S in seen:
            continue
        seen.add(S)
        out.append(basis_entry(S, pts, r, p, inv))
    return out


def list_decode(basis, f, p, r):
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


def counts_and_max(basis, f, p, r, thresholds):
    found = list_decode(basis, f, p, r)
    return {a: sum(1 for ag in found.values() if ag >= a) for a in thresholds}, found


# ============================================================
# words + fold (shared with fold_coupling_list.py / antipodal_excess.py)
# ============================================================

def random_word(m, p, rng):
    return [rng.randrange(p) for _ in range(m)]


def random_codeword(pts, k, p, rng):
    coeffs = [rng.randrange(p) for _ in range(k)]
    vals = []
    for x in pts:
        v = 0
        for c in reversed(coeffs):
            v = (v * x + c) % p
        vals.append(v)
    return vals


def add_noise(vals, e, p, rng):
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


def antipodal_coset_word(pts, k, T, p):
    t = len(T)
    alphas = [pow(pts[j], 2, p) for j in T]
    out = []
    for x in pts:
        x2 = pow(x, 2, p)
        prodT = 1
        for al in alphas:
            prodT = prodT * ((x2 - al) % p) % p
        term = (pow(x, 2 * t, p) - prodT) % p
        out.append((x + 1) % p * term % p)
    return out


def antipodal_head_word(pts, t, p):
    """Tower's ACTUAL received word f(x)=(x+1)*x^{2t} for the c=2 coset
    family at parameter t (degree (c-1)+tc=1+2t > k-1, so NOT itself a
    codeword -- unlike antipodal_coset_word, which returns a genuine
    low-degree family MEMBER whose own list-decode trivially collapses to
    itself at every threshold. Using a real codeword as a "received word" is
    a degenerate test; this is the meaningful one)."""
    out = []
    for x in pts:
        out.append((x + 1) % p * pow(x, 2 * t, p) % p)
    return out


def symmetric_word(m, p, rng):
    half = m // 2
    f = [0] * m
    for i in range(half):
        v = rng.randrange(p)
        f[i] = v
        f[i + half] = v
    return f


def fold_even_odd(f, pts_full, half, p):
    inv2 = pow(2, p - 2, p)
    fe, fo = [0] * half, [0] * half
    for i in range(half):
        x = pts_full[i]
        a, b = f[i], f[i + half]
        fe[i] = (a + b) * inv2 % p
        fo[i] = (a - b) % p * inv2 % p * pow(x, p - 2, p) % p
    return fe, fo


def fold_gamma(fe, fo, gamma, p):
    return [(fe[i] + gamma * fo[i]) % p for i in range(len(fe))]


# ============================================================
# ST20 / Johnson formulas (Ladder.lean)
# ============================================================

def st20_radius(Lst, n, k):
    return Fraction(Lst, Lst + 1) * Fraction(n - k + 1, n)


def st20_agreement_threshold(Lst, n, k):
    r = st20_radius(Lst, n, k)
    return n * (1 - r)   # exact Fraction


def johnson_agreement_threshold(n, k):
    """a_johnson = n*(1 - (1-sqrt((k-1)/n))) = n*sqrt((k-1)/n) (float; the
    classical Johnson radius 1-sqrt((k-1)/n) is irrational in general)."""
    return n * math.sqrt((k - 1) / n)


# ============================================================
# PART 1: rung-2 base case
# ============================================================

def build_words16(pts, n, k, p, rng, n_random=40):
    words = [("random", random_word(n, p, rng)) for _ in range(n_random)]
    for e in (2, 3, 4, 5):
        for _ in range(3):
            words.append((f"codeword+noise e={e}",
                          add_noise(random_codeword(pts, k, p, rng), e, p, rng)))
    half = n // 2
    for T in itertools.combinations(range(1, half), k // 2):
        words.append(("antipodal_coset(member as f)",
                      antipodal_coset_word(pts, k, list(T), p)))
    for _ in range(15):
        words.append(("symmetric", symmetric_word(n, p, rng)))
    return words


def part1_level(name, n, k, p, basis, words, thresholds, sampled):
    print(f"\n--- {name}: n={n} k={k} p={p} "
          f"({'SAMPLED basis, lower bound only' if sampled else 'EXHAUSTIVE basis'}) ---")
    a_st20 = st20_agreement_threshold(2, n, k)
    a_johnson = johnson_agreement_threshold(n, k)
    kappa_max = k - 1
    print(f"  st20Radius(2,{n},{k}) = {st20_radius(2, n, k)}  =>  "
          f"a_st20 (agreement) = {a_st20} = {float(a_st20):.3f}")
    print(f"  Johnson radius => a_johnson (agreement) ~= {a_johnson:.3f}")
    print(f"  kappa_max = k-1 = {kappa_max}  (Singleton cap on ANY pairwise "
          f"codeword-codeword agreement -- {'VACUOUS' if kappa_max < a_st20 else 'testable'} "
          f"for the strict pairwise reading of rung-2 here, since kappa_max "
          f"{'<' if kappa_max < a_st20 else '>='} a_st20)")

    best_a, best_f_label, best_L = -1, None, 0
    per_word_best = []
    for label, f in words:
        counts, found = counts_and_max(basis, f, p, k, thresholds)
        # largest threshold at which THIS f already has >=3 in its list
        a_here = max((a for a in thresholds if counts[a] >= 3), default=-1)
        per_word_best.append((label, a_here, max(counts.values())))
        if a_here > best_a:
            best_a, best_f_label, best_L = a_here, label, counts.get(a_here, 0)

    by_cat = {}
    for label, a_here, maxL in per_word_best:
        by_cat.setdefault(label, []).append(a_here)
    print(f"  {'category':<28}{'best a with |list|>=3':>24}{'n_words':>10}")
    for label, vals in sorted(by_cat.items()):
        print(f"  {label:<28}{max(vals):>24}{len(vals):>10}")

    print(f"\n  EMPIRICAL a_triple_max (largest a, over this word sample, with "
          f"some f having |Lambda(f,a)|>=3) = {best_a}   (witness category: "
          f"{best_f_label}, |list|={best_L})")
    verdict = ("EXCESS (a_triple_max > a_st20): mu_n-specific structure found"
              if best_a > a_st20 else
              "matches/below generic prediction (a_triple_max <= a_st20): "
              "genericity holds at this scale")
    print(f"  vs a_st20={float(a_st20):.3f}: {verdict}")
    return best_a, a_st20, a_johnson


# ============================================================
# PART 2: randomness amplification
# ============================================================

def tv_distance(counts_a, counts_b):
    """Exact total variation distance between two integer-valued empirical
    distributions given as {value: count} dicts (possibly different total
    counts -- normalized to probabilities as exact Fractions)."""
    na = sum(counts_a.values())
    nb = sum(counts_b.values())
    values = set(counts_a) | set(counts_b)
    total = Fraction(0)
    for v in values:
        pa = Fraction(counts_a.get(v, 0), na)
        pb = Fraction(counts_b.get(v, 0), nb)
        total += abs(pa - pb)
    return total / 2


def build_structured_words16(pts, n, k, p, rng):
    words = {}
    words["codeword+noise e=4"] = [add_noise(random_codeword(pts, k, p, rng), 4, p, rng)
                                   for _ in range(4)]
    words["symmetric"] = [symmetric_word(n, p, rng) for _ in range(4)]
    # Tower's ACTUAL received word (degree c-1+tc=1+2t > k-1, a genuine
    # decoding target, not itself a codeword) -- the meaningful KKH/coset
    # structured-f test:
    words["antipodal_coset_HEAD (Tower's f)"] = [antipodal_head_word(pts, t, p)
                                                 for t in (2, 3, 4)]
    # secondary/degenerate control: a genuine family MEMBER used directly as
    # f. Its own list-decode trivially collapses to itself at EVERY
    # threshold (agreement=n exactly, by construction) -- kept as an
    # explicit illustration of the maximal-signature extreme, not conflated
    # with the meaningful category above.
    half = n // 2
    all_T = list(itertools.combinations(range(1, half), k // 2))
    rng.shuffle(all_T)
    words["antipodal_coset_MEMBER (degenerate: f is itself a codeword)"] = [
        antipodal_coset_word(pts, k, list(T), p) for T in all_T[:4]]
    return words


def part2(n=16, k=8, p=17):
    print(f"\n{'='*92}\nPART 2: RANDOMNESS AMPLIFICATION (fold n={n}->n/2 with all gamma)\n{'='*92}")
    rng = random.Random(20260728)
    gen = order_n_generator(p, n)
    pts = domain(gen, n, p)
    inv = make_inv(p)
    basis_full = exhaustive_basis(pts, k, p, inv)

    half, k2 = n // 2, k // 2
    gen2 = pow(gen, 2, p)
    pts2 = domain(gen2, half, p)
    basis_half = exhaustive_basis(pts2, k2, p, inv)
    thresholds = list(range(k2, k2 + 5))    # a' = 4..8

    words = build_structured_words16(pts, n, k, p, rng)

    # random n=8 baseline: genuinely random received words, decoded natively
    n_random_baseline = 200
    baseline_profiles = {a: {} for a in thresholds}
    for _ in range(n_random_baseline):
        fw = random_word(half, p, rng)
        counts, _ = counts_and_max(basis_half, fw, p, k2, thresholds)
        for a in thresholds:
            baseline_profiles[a][counts[a]] = baseline_profiles[a].get(counts[a], 0) + 1

    print(f"\nrandom n={half} baseline: {n_random_baseline} words, thresholds a'={thresholds}")
    print(f"{'a`':>4}{'mean_random':>13}{'max_random':>12}")
    for a in thresholds:
        vals = [v for v, c in baseline_profiles[a].items() for _ in range(c)]
        print(f"{a:>4}{sum(vals)/len(vals):>13.3f}{max(vals):>12}")

    print(f"\nfolded structured words (all {p} gamma each):")
    hdr = (f"{'category':<24}{'a`':>4}{'mean_g':>9}{'max_g':>7}"
          f"{'mean_random':>13}{'max_random':>12}{'TV_dist':>10}")
    print(hdr)
    all_results = {}
    for label, flist in words.items():
        folded_profiles = {a: {} for a in thresholds}
        for f in flist:
            fe, fo = fold_even_odd(f, pts, half, p)
            for g in range(p):
                fg = fold_gamma(fe, fo, g, p)
                counts, _ = counts_and_max(basis_half, fg, p, k2, thresholds)
                for a in thresholds:
                    folded_profiles[a][counts[a]] = folded_profiles[a].get(counts[a], 0) + 1
        for a in thresholds:
            fvals = [v for v, c in folded_profiles[a].items() for _ in range(c)]
            rvals = [v for v, c in baseline_profiles[a].items() for _ in range(c)]
            tv = tv_distance(folded_profiles[a], baseline_profiles[a])
            print(f"{label:<24}{a:>4}{sum(fvals)/len(fvals):>9.3f}{max(fvals):>7}"
                  f"{sum(rvals)/len(rvals):>13.3f}{max(rvals):>12}{float(tv):>10.4f}")
            all_results[(label, a)] = tv
    return all_results


# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    print("=" * 92)
    print("PART 1: RUNG-2 BASE CASE")
    print("=" * 92)

    p16, n16, k16 = 17, 16, 8
    rng = random.Random(20260728)
    gen16 = order_n_generator(p16, n16)
    pts16 = domain(gen16, n16, p16)
    inv16 = make_inv(p16)
    basis16 = exhaustive_basis(pts16, k16, p16, inv16)
    words16 = build_words16(pts16, n16, k16, p16, rng, n_random=40)
    thresholds16 = list(range(8, 15))
    best16, ast20_16, aj_16 = part1_level("level A", n16, k16, p16, basis16,
                                          words16, thresholds16, sampled=False)

    p32, n32, k32 = 97, 32, 16
    gen32 = order_n_generator(p32, n32)
    pts32 = domain(gen32, n32, p32)
    inv32 = make_inv(p32)
    basis32 = sampled_basis(n32, k32, p32, inv32, pts32, 25000, rng)
    words32 = [("random", random_word(n32, p32, rng)) for _ in range(8)]
    words32 += [(f"codeword+noise e={e}",
                add_noise(random_codeword(pts32, k32, p32, rng), e, p32, rng))
               for e in (4, 8, 12) for _ in range(2)]
    half32 = n32 // 2
    for T in list(itertools.combinations(range(1, half32), k32 // 2))[:10]:
        words32.append(("antipodal_coset", antipodal_coset_word(pts32, k32, list(T), p32)))
    thresholds32 = list(range(16, 24))
    best32, ast20_32, aj_32 = part1_level("level B", n32, k32, p32, basis32,
                                          words32, thresholds32, sampled=True)

    part2()

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    print(f"n=16,k=8: a_triple_max={best16} vs a_st20={float(ast20_16):.3f} vs "
          f"a_johnson~={aj_16:.3f}  -> "
          f"{'EXCESS' if best16 > ast20_16 else 'genericity holds'}")
    print(f"n=32,k=16 (sampled, lower bound): a_triple_max>={best32} vs "
          f"a_st20={float(ast20_32):.3f} vs a_johnson~={aj_32:.3f}  -> "
          f"{'EXCESS (even as a lower bound!)' if best32 > ast20_32 else 'no excess found in sample (absence not certified, sampled)'}")
    print("See the final report for the pairwise-cap caveat and the "
          "amplification (Part 2) TV-distance reading.")


if __name__ == "__main__":
    main()
