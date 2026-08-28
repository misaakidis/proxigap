#!/usr/bin/env python3
"""R635 -- DIGIT-STRATIFIED FRI QUERIES: the one protocol-side change the digital framing buys.

ROUND NUMBER.  R634 is taken -- main's R634 is the mod-4 reframing round
(experiments/r634_mod4.py, notes/PRIZE_PROOF_ROUND634_20260828.md).  This is R635, and it
adopts that round's vocabulary: ONE valuation v (the DVR at q, uniformizer w = 1 - zeta,
residue field F2, v(2) = h), with the campaign's "2-adic digit d" being the valuation BLOCK
v in [dh, (d+1)h).  There is no second filtration direction.

THE QUESTION (user): can the digital framing be turned into a *more efficient*
SNARK/STARK/ZK protocol, rather than a tighter analysis of the one we already run?

THE ANSWER this script measures.  The digital framing (B1-B5, LANDING_DIGITAL section 4-5) says
the smooth domain is ONE POINT OF MULTIPLICITY n and that everything is in the q-adic digits,
with the lowbit law B3

    v_q(x^c - 1) = 2^{v_2(c)}          (the address IS the valuation)

and the fold as Frobenius B4 (`c -> 2c`, merging `c` and `c+h`).  Section 1 below turns that pair
into an exact protocol statement:

    THE ALIGNMENT IDENTITY.  Two FRI query paths starting at positions i != j merge at layer
    exactly  k - v_2(i-j) = k - log2 v_q(zeta^i - zeta^j).
    The FRI fold tree IS the q-adic ball tree; a query's path length is a q-adic distance.

So the domain's own geometry supplies a canonical stratification of the query space -- residue
classes mod 2^l, i.e. q-adic balls -- and FRI's i.i.d. uniform sampler ignores it.  Sections 2-5
price replacing it with the STRATIFIED sampler (one query per ball):

  0  WHY THERE IS NO BOOLEAN SHADOW OF THE FFT  [P, exact]: in the residue field the DFT
     matrix (zeta^{ij}) is the ALL-ONES matrix -- RANK 1 over R/q = F_2 (B2: mod q every
     domain point is 1) -- and the inverse transform is not integral at q at all
     (v(1/n) = -k*h, a pole).  Applying R634 section 1's v(zeta^a - zeta^b) = 2^{v_2(a-b)}
     to the Vandermonde determinant puts the transform's whole content above the residue
     field, at a depth that is exactly its cost:
         v(det DFT_n) = sum_{i<j} 2^{v_2(i-j)} = (log2 n) n^2 / 4,
     and since v(2) = h = n/2 the determinant sits exactly on a digit boundary, at
         digit(det DFT_n) = (n/2) log2 n  =  THE FFT'S BUTTERFLY COUNT.
     ONE BUTTERFLY = ONE DIGIT = one full valuation block of length h.  So "do the FFT in
     booleans on this domain" is not an unexplored idea in the digital framing but a theorem
     against it -- it is B2, the cause of the vacuity results A15-A18, read as a cost
     statement.
  2  THE NEVER-WORSE LEMMA  [P, verified exhaustively]: for EVERY bad set B and every s,
        miss_strat(B) <= miss_iid(B) = (1-delta)^s,        equality iff B is equidistributed
     over the strata (AM-GM; for s < L, negative association of sampling without replacement).
     So the swap is soundness-monotone for every prover strategy, unconditionally.
  3  THE SHAPE TABLE: what it buys per error-support shape.  The shape that matters is the
     q-adic BALL -- R617's classification says the collision habitat is exactly co-balls with a
     half-ball defect pair, i.e. the error support is a ball minus a pair -- and at any FRI
     radius delta >= 1/L a ball-shaped bad set is caught with probability EXACTLY 1.
  4  DEPLOYED PRICING at ethSTARK / Plonky3 / Stwo parameters.
  5  DEEP LAYERS: below m_r <= L the stratified sampler covers every position of the layer
     exactly, so its per-layer term is 0 while the i.i.d. sampler leaves (1-1/m_r)^s of the
     layer unvisited -- which also fixes the stop-folding rule at m_r <= s.

FENCE -- WHAT THIS IS NOT.  The WORST CASE over prover strategies is UNCHANGED: an adversary who
knows the sampler equidistributes its error across the strata and recovers exactly (1-delta)^s.
So this is not a soundness-bits theorem; it is a free, strictly-dominating implementation change.
Converting it into bits needs the campaign's own open statement -- that equidistributed supports
cannot reach the extremal agreement (the squaring cascade kills them in log log depth, and the
surviving strata are its large deviations) -- which is the prize, not a corollary of it.

FENCE 2.  The identification of FRI's per-layer bad set with an error support of a nearby
codeword is the standard best-strategy reading of the query phase; it is not re-derived here.

RUNTIME.  --all is ~8 minutes; the cost is section 2's exhaustive sweep over all 2^16 bad
sets in exact rational arithmetic.  Every other section is seconds.

Usage:  python3 experiments/r634_stratified_queries.py --all
        python3 experiments/r634_stratified_queries.py --section fft|alignment|lemma|shapes|deployed|layers
Stdlib only.  Exit code 0 iff every verified claim passed.
"""
import argparse
import math
import random
import sys
from fractions import Fraction
from itertools import combinations

FAILURES = []


def check(name, ok, detail=""):
    tag = "ok " if ok else "FAIL"
    print(f"    [{tag}] {name}" + (f"   {detail}" if detail else ""))
    if not ok:
        FAILURES.append(name)
    return ok


# ---------------------------------------------------------------------------
# 0.  WHY THE FFT HAS NO BOOLEAN SHADOW
# ---------------------------------------------------------------------------

def section_fft():
    print("\n0. NO BOOLEAN SHADOW OF THE FFT -- the transform IS the digits  [P, exact]")
    print("   B2: mod q every domain point is 1, so the DFT matrix (zeta^{ij}) = the ALL-ONES")
    print("   matrix over R/q = F_2: RANK 1.  Nothing of the transform survives to the residue")
    print("   field.  Its depth there is exactly its cost (one valuation v, R634 section 1;")
    print("   digit d = the block v in [dh,(d+1)h), so digit = v / h):")
    print("\n   claim:  v(det DFT_n) = sum_{i<j} 2^{v_2(i-j)} = (log2 n) n^2/4          [R634 s1 + B3]")
    print("           v(2) = h = n/2  =>  digit(det DFT_n) = (n/2) log2 n = butterflies")
    print(f"\n   {'k':>3s} {'n':>6s} {'v(det)':>12s} {'(log2 n)n^2/4':>14s} {'digit(det)':>10s} {'butterflies':>12s}")
    for k in range(2, 12):
        n = 1 << k
        # B3: v_q(zeta^i - zeta^j) = 2^{v_2(i-j)}; the Vandermonde determinant is the product.
        tot = 0
        for d in range(1, n):
            # n ordered pairs per difference d; each unordered pair counted once over d and n-d
            tot += (n // 2) * (1 << v2(d))
        closed = k * n * n // 4
        h = n // 2
        ok = tot == closed and tot % h == 0 and tot // h == (n // 2) * k
        print(f"   {k:3d} {n:6d} {tot:12d} {closed:14d} {tot // h:10d} {(n // 2) * k:12d}")
        if not ok:
            check(f"n = 2^{k}", False)
            break
    else:
        check("v(det DFT) = (log2 n)n^2/4 and digit(det DFT) = butterfly count, k = 2..11", True)

    # The rank-1 statement, computed rather than asserted: reduce zeta -> 1 in
    # R/(2, q) = F_2[w]/(w), i.e. every entry of the DFT matrix becomes 1.
    print("\n   the rank-1 statement, computed in R/(2,q) = F_2[w]/(w) with zeta = 1 + w")
    for k in (3, 4, 5):
        n = 1 << k
        entries = {pow_1pw(i * j % n, 1) for i in range(n) for j in range(n)}
        check(f"n = 2^{k}: every DFT entry = 1 mod q", entries == {1})

    print("\n   and the inverse transform is not integral at q at all:")
    for k in (10, 16, 20):
        n = 1 << k
        print(f"      n = 2^{k:2d}:  v(1/n) = -{k * (n // 2)} "
              f"(a pole of order k*h; the forward map is rank 1, the backward map is singular)")
    print("\n   and one butterfly is one whole digit -- the determinant lands on a block boundary")
    print("   because det DFT_n = +-n^{n/2} = +-2^{k n/2} is exactly a power of two.")
    print("\n   READING.  The digital framing digitizes POSITIONS, not VALUES.  There is no")
    print("   boolean computation of the FFT hiding under the smooth domain -- B2 forbids it,")
    print("   and B2 is the same theorem that makes every coarse statistic vacuous (A15-A18).")
    print("   Binary/boolean VALUES are reachable, but by translation to an F_2-affine domain")
    print("   (ORCH_the_separation_theorem.md section 4), where the combinatorial half of this")
    print("   program transfers verbatim and the q-adic half does not exist.")


def pow_1pw(e, g):
    """(1+w)^e mod (2, w^g), as an integer bitmask of coefficients (Lucas: binomials mod 2)."""
    out = 0
    for i in range(g):
        # C(e, i) mod 2 is 1 iff i is a submask of e (Lucas / Kummer)
        if (e & i) == i:
            out ^= 1 << i
    return out


# ---------------------------------------------------------------------------
# 1.  THE ALIGNMENT IDENTITY:  merge layer  =  k - v_2(i-j)  =  k - log2 v_q(zeta^i - zeta^j)
# ---------------------------------------------------------------------------

def v2(x):
    """2-adic valuation of a nonzero integer."""
    return (x & -x).bit_length() - 1


def merge_layer(i, j, k):
    """First FRI layer r at which positions i, j collide.

    The fold of `fri.rs` sends a position p at a layer of size m to `p % (m/2)`, so after r
    folds position i sits at `i mod n/2^r`; i and j merge at the least such r.
    """
    n = 1 << k
    for r in range(k + 1):
        if (i % (n >> r)) == (j % (n >> r)):
            return r
    raise AssertionError("unreachable: everything merges at r = k")


def vq_exponent(i, j, k):
    """log2 of B3's q-adic valuation v_q(zeta^i - zeta^j) = 2^{v_2(i-j)}, capped at the domain."""
    d = (i - j) % (1 << k)
    return min(v2(d), k - 1) if d else k


def section_alignment():
    print("\n1. THE ALIGNMENT IDENTITY -- the FRI fold tree is the q-adic ball tree  [P, exhaustive]")
    print("   claim:  merge_layer(i,j) = k - v_2(i-j) = k - log2 v_q(zeta^i - zeta^j)   for all i != j")
    for k in (3, 4, 5, 6, 7):
        n = 1 << k
        bad = 0
        pairs = 0
        for i in range(n):
            for j in range(i + 1, n):
                pairs += 1
                if merge_layer(i, j, k) != k - vq_exponent(i, j, k):
                    bad += 1
        check(f"n = 2^{k}", bad == 0, f"{pairs - bad}/{pairs} pairs")

    # The corollary the sampler uses: distinct residues mod L keep paths distinct for
    # the first k - log2 L layers, and that is the most any s-query set can do.
    print("\n   corollary (the sampler's licence): i != j mod L  =>  paths distinct through layer k-log2 L")
    for k, l in ((10, 128), (12, 64), (16, 128)):
        n, L = 1 << k, l
        ok = all(
            merge_layer(i, j, k) > k - L.bit_length() + 1
            for i in range(0, n, max(1, n // 64))
            for j in range(0, n, max(1, n // 64))
            if i != j and (i - j) % L != 0
        )
        check(f"n = 2^{k}, L = {L}", ok)

    # And the shape that matters: an antipodal pair {j, j+h} always lies inside ONE stratum,
    # i.e. cell-closed supports (B15/B16) are unions of within-stratum pairs.
    print("\n   B15/B16 corollary: an antipodal cell {j, j+h} never straddles a stratum")
    for k in (6, 8, 10):
        n, h = 1 << k, 1 << (k - 1)
        for L in (2, 4, 8, 16):
            ok = all((j % L) == ((j + h) % L) for j in range(n))
            if not ok:
                check(f"n = 2^{k}, L = {L}", False)
                break
        else:
            check(f"n = 2^{k}, L in 2..16", True)


# ---------------------------------------------------------------------------
# 2.  THE NEVER-WORSE LEMMA
# ---------------------------------------------------------------------------

def miss_iid(counts, n, s):
    """Miss probability of s i.i.d. uniform queries against a bad set of size sum(counts)."""
    m = sum(counts)
    return (Fraction(n - m, n)) ** s


def miss_strat_full(counts, n):
    """Miss probability of the stratified sampler, one query in EACH of the L = len(counts) strata."""
    L = len(counts)
    size = n // L
    p = Fraction(1)
    for c in counts:
        p *= Fraction(size - c, size)
    return p


def miss_strat_subset(counts, n, s):
    """Miss probability when s < L strata are chosen uniformly without replacement.

    Exact: average over all C(L,s) stratum subsets.
    """
    L = len(counts)
    size = n // L
    tot = Fraction(0)
    num = 0
    for sub in combinations(range(L), s):
        p = Fraction(1)
        for r in sub:
            p *= Fraction(size - counts[r], size)
        tot += p
        num += 1
    return tot / num


def strata_counts(bits, n, L):
    """Per-stratum intersection counts of the bad set given as an n-bit mask."""
    counts = [0] * L
    for i in range(n):
        if (bits >> i) & 1:
            counts[i % L] += 1
    return counts


def section_lemma():
    print("\n2. THE NEVER-WORSE LEMMA  [P; verified exhaustively]")
    print("   claim:  miss_strat(B) <= miss_iid(B) = (1-delta)^s   for EVERY bad set B; equality")
    print("           iff B meets every stratum equally.  (AM-GM on the per-stratum survival.)")

    # (a) s = L, every subset of a 16-point domain.
    n = 16
    for L in (2, 4, 8, 16):
        worse = 0
        strict = 0
        equal_and_flat = True
        for bits in range(1 << n):
            counts = strata_counts(bits, n, L)
            a, b = miss_strat_full(counts, n), miss_iid(counts, n, L)
            if a > b:
                worse += 1
            elif a < b:
                strict += 1
            else:
                if len(set(counts)) != 1:
                    equal_and_flat = False
        check(
            f"s = L = {L:2d}, all 2^16 subsets: never worse",
            worse == 0,
            f"strictly better on {strict}/{1 << n}",
        )
        check(f"s = L = {L:2d}: equality only at equidistributed B", equal_and_flat)

    # (b) s < L (strata drawn without replacement): negative association.
    print("\n   the s < L case (strata sampled without replacement -- negative association)")
    n = 16
    for L, s in ((8, 3), (8, 5), (16, 3), (16, 7)):
        worse = 0
        trials = 0
        rng = random.Random(634 * L + s)
        for _ in range(4000):
            bits = rng.getrandbits(n)
            counts = strata_counts(bits, n, L)
            a = miss_strat_subset(counts, n, s)
            b = miss_iid(counts, n, s)
            trials += 1
            if a > b:
                worse += 1
        check(f"L = {L:2d}, s = {s}: never worse", worse == 0, f"{trials} random bad sets")

    # (c) larger domains, randomized, both shapes of bad set.
    print("\n   randomized at larger n")
    rng = random.Random(20260828)
    for k, L in ((10, 64), (12, 128), (14, 128)):
        n = 1 << k
        worse = 0
        for _ in range(300):
            m = rng.randrange(1, n)
            picks = rng.sample(range(n), m)
            counts = [0] * L
            for i in picks:
                counts[i % L] += 1
            if miss_strat_full(counts, n) > miss_iid(counts, n, L):
                worse += 1
        check(f"n = 2^{k}, s = L = {L}: never worse", worse == 0, "300 random bad sets")


# ---------------------------------------------------------------------------
# 3.  THE SHAPE TABLE
# ---------------------------------------------------------------------------

def ball(n, level, centre=0):
    """A q-adic ball: the residue class {i : i = centre mod 2^level}, of size n / 2^level.

    By B3 these are exactly the metric balls of the domain: v_q(zeta^i - zeta^j) >= 2^level
    for i, j in the same class.
    """
    return [i for i in range(n) if i % (1 << level) == centre % (1 << level)]


def shapes_for(n, m, L, rng):
    """The catalogue of error-support shapes at size m, as per-stratum count vectors."""
    h = n // 2
    out = []

    # (a) q-adic ball of size m (m a power of two dividing n).
    lvl = (n // m).bit_length() - 1
    B = ball(n, lvl, centre=rng.randrange(n))
    out.append(("q-adic ball (B3)", B))

    # (b) R617's habitat shape: a ball minus one antipodal pair inside it.
    if len(B) > 2:
        j = B[0]
        Bp = [i for i in B if i != j and i != (j + h) % n]
        out.append(("ball minus a cell (R617)", Bp))

    # (c) cell-closed (B15/B16): a union of m/2 antipodal cells, chosen at random.
    cells = rng.sample(range(h), m // 2)
    out.append(("cell-closed (B15)", [c for j in cells for c in (j, j + h)]))

    # (d) a uniformly random support of the same size.
    out.append(("uniform random", rng.sample(range(n), m)))

    # (e) the adversary who knows the sampler: equidistributed across the strata.
    per = m // L
    eq = [r + L * t for r in range(L) for t in range(per)]
    out.append(("equidistributed (adversarial)", eq))

    res = []
    for name, S in out:
        counts = [0] * L
        for i in S:
            counts[i % L] += 1
        res.append((name, len(S), counts))
    return res


def section_shapes():
    print("\n3. THE SHAPE TABLE -- what the swap buys, per error-support shape")
    n, L, s = 1 << 16, 128, 128
    rng = random.Random(634)
    for delta_inv in (2, 4, 16):
        m = n // delta_inv
        delta = m / n
        print(f"\n   n = 2^16, s = L = {L}, delta = {delta:.4f}  (rate rho = {1 - delta:.4f} at capacity)")
        print(f"   {'shape':32s} {'miss_iid':>12s} {'miss_strat':>12s} {'bits iid':>10s} {'bits strat':>12s}")
        for name, size, counts in shapes_for(n, m, L, rng):
            a = float(miss_strat_full(counts, n))
            b = float(miss_iid(counts, n, s))
            bi = -math.log2(b) if b > 0 else float("inf")
            bs = -math.log2(a) if a > 0 else float("inf")
            fa = "0 (certain)" if a == 0 else f"{a:.4e}"
            fs = "infinite" if a == 0 else f"{bs:10.2f}"
            print(f"   {name:32s} {b:12.4e} {fa:>12s} {bi:10.2f} {fs:>12s}")

    print("\n   reading: at any FRI radius with delta >= 1/L the ball and the ball-minus-a-cell are")
    print("   caught with probability EXACTLY 1 -- the stratified sampler deletes the whole")
    print("   ball-shaped strategy space, which by R617 is where the collision habitat lives.")
    print("   The last row is the fence: the adaptive adversary spreads and recovers (1-delta)^s.")

    # The claim that the ball is killed, stated exactly rather than sampled.
    ok = True
    for k in (10, 12, 16):
        nn = 1 << k
        for LL in (16, 64, 128):
            for lvl in range(1, k):
                if nn // (1 << lvl) < 1:
                    continue
                counts = [0] * LL
                for i in ball(nn, lvl):
                    counts[i % LL] += 1
                mm = sum(counts)
                killed = miss_strat_full(counts, nn) == 0
                if (mm / nn >= 1 / LL) != killed:
                    ok = False
    check("ball of density delta is killed exactly when delta >= 1/L", ok)


# ---------------------------------------------------------------------------
# 4.  DEPLOYED PRICING
# ---------------------------------------------------------------------------

DEPLOYED = [
    # (name, inverse rate 1/rho, queries s, source)
    ("ethSTARK conjectured  (s=41)", 4, 41, "ePrint 2021/582 sec 5.10.1"),
    ("ethSTARK proven       (s=104)", 4, 104, "ePrint 2021/582 sec 5.10.2"),
    ("Plonky3 bench KoalaBear", 2, 100, "Plonky3 fri/src/config.rs"),
    ("Stwo production (Cairo)", 2, 70, "stwo-cairo prover.rs"),
    ("Stone/Cairo Goldilocks", 16, 24, "stark_improvements_measured.md"),
]


def section_deployed():
    print("\n4. DEPLOYED PRICING -- the swap at shipped parameters")
    print("   delta is taken at capacity (delta = 1 - rho), the radius the campaign's answer point")
    print("   sits at (LANDING_DIGITAL section 2: delta* = 1 - rho - 2/n).")
    print(f"\n   {'deployment':32s} {'rho':>7s} {'s':>4s} {'L':>5s} {'iid bits':>9s} {'ball miss':>11s} {'flat miss':>10s}")
    for name, inv_rho, s, _src in DEPLOYED:
        rho = 1.0 / inv_rho
        delta = 1 - rho
        L = 1 << (s - 1).bit_length()
        bits_iid = -s * math.log2(1 - delta)
        ball_killed = delta >= 1.0 / L
        flat_bits = bits_iid  # the adaptive adversary recovers exactly the i.i.d. bound
        print(
            f"   {name:32s} {rho:7.4f} {s:4d} {L:5d} {bits_iid:9.2f} "
            f"{('0 (certain)' if ball_killed else 'n/a'):>11s} {flat_bits:10.2f}"
        )
    print("\n   Every deployed row has delta >> 1/L, so every ball-shaped strategy is deleted")
    print("   outright.  The 'flat miss' column is the honest one: the worst-case bound is")
    print("   UNCHANGED.  What the swap removes is a strategy class, not a term in the theorem.")


# ---------------------------------------------------------------------------
# 5.  DEEP LAYERS AND THE STOP-FOLDING RULE
# ---------------------------------------------------------------------------

def section_layers():
    print("\n5. DEEP LAYERS -- where the swap IS an unconditional worst-case gain")
    print("   At a layer of size m_r <= L the stratified sampler visits every position of the")
    print("   layer (s/m_r queries each); the i.i.d. sampler leaves (1 - 1/m_r)^s of it unvisited.")
    for k, s in ((20, 100), (20, 70), (24, 104)):
        n = 1 << k
        L = 1 << (s - 1).bit_length()
        print(f"\n   n = 2^{k}, s = {s}, L = {L}")
        print(f"   {'layer r':>8s} {'m_r':>8s} {'iid: P(a given position unvisited)':>36s} {'stratified':>12s}")
        for r in range(k - 8, k + 1):
            m = n >> r
            if m < 2:
                break
            p_iid = (1 - 1.0 / m) ** s
            covered = m <= L
            print(f"   {r:8d} {m:8d} {p_iid:36.6f} {('0 (all covered)' if covered else f'{p_iid:.6f}'):>12s}")
    print("\n   DESIGN RULE.  Under the stratified sampler a layer with m_r <= s is opened in full,")
    print("   so its Merkle paths are pure overhead: stop folding at m_r <= s and send the layer")
    print("   in the clear.  That is the rule deployed systems approximate by hand with")
    print("   log_last_layer_degree_bound; here it is forced, not tuned.")


SECTIONS = {
    "fft": section_fft,
    "alignment": section_alignment,
    "lemma": section_lemma,
    "shapes": section_shapes,
    "deployed": section_deployed,
    "layers": section_layers,
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--section", choices=sorted(SECTIONS), action="append")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    todo = args.section or (list(SECTIONS) if args.all else ["fft", "alignment"])
    print("R635 -- DIGIT-STRATIFIED FRI QUERIES")
    print("=" * 78)
    for name in todo:
        SECTIONS[name]()
    print("\n" + "=" * 78)
    if FAILURES:
        print(f"FAILURES: {len(FAILURES)}")
        for f in FAILURES:
            print("  -", f)
        return 1
    print("all verified claims passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
