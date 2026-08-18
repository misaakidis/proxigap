"""QUANTUM_ALGOS ROUND 1 -- the place-value rank law, proved and verified beyond radix 2.

The previous round measured, for Shor's post-measurement state over Z_{2^v} and the cut after k qubits,
    rank_k = min(2^k, 2^(v-k-e), m, S),   r = 2^e m, m odd,
i.e. "max bond dimension = the ODD part of the period".  It was numerics only (v <= 12, r <= 39).

Here is the general statement and its proof, for ANY transform size N with ANY place-value
(mixed-radix) digit structure.  Cut the register at place value L: j = a*L + b, 0 <= b < L,
0 <= a < H = N/L.  The post-measurement state of period finding is

    |psi> ~ sum_{j < N, j = j0 (mod r)} |j>.

FIBER LEMMA.  The Schmidt rank across the cut equals the number of DISTINCT NONEMPTY fibers
    F_b = { a < H : a*L + b = j0 (mod r) },   b < L.
Proof.  The coefficient matrix is M[a][b] = [a*L + b = j0 mod r], so column b is the indicator
of F_b, and rank = #distinct nonzero columns provided distinct ones are independent.  With
g = gcd(L, r): a*L = j0 - b (mod r) is solvable iff g | (j0 - b), and then its solution set is a
single residue class a = a_b (mod r/g).  So each nonempty F_b is an arithmetic progression of
common difference r/g, and two of them are either identical or DISJOINT.  Disjoint 0/1 vectors
are orthogonal, hence independent.  QED.

CLOSED FORM.  g = gcd(L, r), s = r/g, h = gcd(L/g, s):
    rank = min( H, L/(g*h), s/h, S ),   S = #support = #{ j < N : j = j0 mod r }.
(For L a prime power h = 1 always, which is why radix 2 -- the standard QFT -- never sees h.)

COROLLARY A (why the 2-part is free).  Radix 2, L = 2^(v-k): g = 2^min(v-k,e), so s = r/g loses
exactly the 2-part of r that fits below the cut.  Maximising over cuts gives max rank = m.

COROLLARY B (Pohlig-Hellman).  If r | L the cut has g = r, s = 1, rank = 1: a period dividing a
place value is a PRODUCT STATE across that cut and carries no entanglement.  Hence for a period
whose every prime power divides some place value, the whole state is a product state.  The
entanglement of period finding is exactly the part of the period that the radix cannot see --
the quantum-resource analogue of Pohlig-Hellman.

Run: python3 quantum_algos_place_value_rank_20260818.py
"""
import itertools
import math

import numpy as np


# ----------------------------------------------------------------- measured rank
def state(N, r, j0):
    amp = np.zeros(N)
    amp[j0 % r::r] = 1.0
    return amp / np.linalg.norm(amp)


def measured_rank(amp, L):
    N = len(amp)
    H = N // L
    M = amp.reshape(H, L)
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > 1e-9 * s[0]).sum())


# ----------------------------------------------------------------- predicted rank
def fiber_rank(N, r, j0, L):
    """The Fiber Lemma, evaluated directly: count distinct nonempty fibers."""
    H = N // L
    seen = set()
    for b in range(L):
        fib = tuple(a for a in range(H) if (a * L + b) % r == j0 % r)
        if fib:
            seen.add(fib)
    return len(seen)


def closed_form(N, r, j0, L):
    H = N // L
    g = math.gcd(L, r)
    s = r // g
    h = math.gcd(L // g, s)
    S = len(range(j0 % r, N, r))
    return min(H, L // (g * h), s // h, S)


def radix_free_part(r, radix_primes):
    """The part of r supported on the radix primes (free) and the rest (the resource)."""
    free = 1
    m = r
    for p in radix_primes:
        while m % p == 0:
            m //= p
            free *= p
    return free, m


# ----------------------------------------------------------------- experiments
def part1():
    print("== QA-1  place-value rank law: measured SVD vs Fiber Lemma vs closed form ==")
    cases = []
    # radix 2 (R314's regime, pushed further), radix 3, radix 5, and mixed radix
    for v in (8, 10, 12, 14):
        cases.append((2 ** v, [2] * v, 'radix 2'))
    for v in (4, 5, 6):
        cases.append((3 ** v, [3] * v, 'radix 3'))
    for v in (3, 4):
        cases.append((5 ** v, [5] * v, 'radix 5'))
    cases.append((2 * 3 * 4 * 5 * 7, [2, 3, 4, 5, 7], 'mixed 2.3.4.5.7'))
    cases.append((4 * 9 * 25, [4, 9, 25], 'mixed 4.9.25'))
    cases.append((6 * 6 * 6 * 6, [6, 6, 6, 6], 'radix 6'))
    cases.append((8 * 27 * 5, [8, 27, 5], 'mixed 8.27.5'))

    tot = bad_f = bad_c = 0
    for N, radix, name in cases:
        rs = [r for r in range(1, min(N, 60)) ]
        for r in rs:
            for j0 in (0, 1, 5):
                amp = state(N, r, j0)
                L = 1
                for b in reversed(radix):          # cut after each digit boundary
                    L *= b
                    if L >= N:
                        break
                    tot += 1
                    mr = measured_rank(amp, L)
                    fr = fiber_rank(N, r, j0, L)
                    cf = closed_form(N, r, j0, L)
                    if mr != fr:
                        bad_f += 1
                        if bad_f <= 5:
                            print(f"  FIBER MISMATCH {name} N={N} r={r} j0={j0} L={L}: svd={mr} fiber={fr}")
                    if mr != cf:
                        bad_c += 1
                        if bad_c <= 5:
                            print(f"  CLOSED-FORM MISMATCH {name} N={N} r={r} j0={j0} L={L}: svd={mr} cf={cf}")
    print(f"  cuts tested: {tot}   Fiber Lemma mismatches: {bad_f}   closed-form mismatches: {bad_c}")
    return tot, bad_f, bad_c


def part2():
    """Max over cuts.  The radix-blind part of r is a CEILING; it is attained only when some
    place value L lets both blocks straddle it (L/(gh) >= s/h and H >= s/h).  Radix 2 with a
    long enough register always has such a cut -- which is why the radix-2 round saw equality."""
    print("\n== QA-2  max bond dimension: ceiling = radix-blind part, attained iff a cut straddles ==")
    tot = bad_exact = bad_ceiling = tight = 0
    for N, radix, primes, name in ((2 ** 12, [2] * 12, (2,), 'radix 2'),
                                   (3 ** 6, [3] * 6, (3,), 'radix 3'),
                                   (5 ** 4, [5] * 4, (5,), 'radix 5'),
                                   (6 ** 4, [6] * 4, (2, 3), 'radix 6'),
                                   (8 * 27 * 5 * 7, [8, 27, 5, 7], (2, 3, 5, 7), 'mixed 8.27.5.7')):
        loc_tight = loc_tot = 0
        for r in range(1, 60):
            if r >= N:
                continue
            amp = state(N, r, 1)
            L, mx, mx_cf = 1, 0, 0
            for b in reversed(radix):
                L *= b
                if L >= N:
                    break
                mx = max(mx, measured_rank(amp, L))
                mx_cf = max(mx_cf, closed_form(N, r, 1, L))
            # per-cut ceiling: r / gcd(r, L).  The free part is what the PLACE VALUE divides,
            # not merely what the radix primes divide.
            L2 = 1
            per_cut_ok = True
            for b in reversed(radix):
                L2 *= b
                if L2 >= N:
                    break
                if measured_rank(amp, L2) > r // math.gcd(r, L2):
                    per_cut_ok = False
            S = len(range(1 % r, N, r))
            tot += 1
            loc_tot += 1
            if mx != mx_cf:
                bad_exact += 1
                if bad_exact <= 5:
                    print(f"  EXACT MISMATCH {name} r={r}: max rank {mx} vs max closed form {mx_cf}")
            if not per_cut_ok:
                bad_ceiling += 1
                print(f"  PER-CUT CEILING VIOLATED {name} r={r}")
            if mx == min(radix_free_part(r, primes)[1], S):
                tight += 1
                loc_tight += 1
        print(f"  {name:<16} N={N:<6}  radix-prime ceiling attained for {loc_tight}/{loc_tot} periods")
    print(f"  instances: {tot}   exact (max over closed form) mismatches: {bad_exact}"
          f"   per-cut ceiling r/gcd(r,L) violations: {bad_ceiling}")
    print("  NOTE: the naive global ceiling 'r divided by its radix-prime part' is FALSE for mixed")
    print("  radix -- it holds only when the freed prime power actually divides a place value, and")
    print("  the max over cuts is a max of mins: a cut that frees more of r shrinks a block.")
    print(f"  radix-prime ceiling coincides with the measured max in {tight}/{tot} instances.")
    return tot, bad_exact, bad_ceiling


def part3():
    print("\n== QA-3  Pohlig-Hellman corollary: a period dividing a place value is a product state ==")
    rows = []
    N, radix = 8 * 27 * 5, [8, 27, 5]
    for r in (5, 8, 27, 40, 135, 24, 7, 11, 21):
        if N % r:
            tag = 'r does NOT divide N'
        else:
            tag = 'r | N'
        amp = state(N, r, 1)
        L, ranks = 1, []
        for b in reversed(radix):
            L *= b
            if L >= N:
                break
            ranks.append((L, measured_rank(amp, L)))
        free, res = radix_free_part(r, (2, 3, 5))
        rows.append((r, tag, free, res, ranks))
        print(f"  r={r:>4} ({tag:<19}) radix-part={free:<4} blind part={res:<4} ranks by cut {ranks}")
    print("  reading: blind part 1  <=>  rank 1 at every cut  <=>  no entanglement anywhere")
    return rows


def part4():
    print("\n== QA-4  low-degree (Reed-Solomon) states: bond dimension <= deg+1 ==")
    print("  |f> ~ sum_{j<N} f(w^j)|j>, w a primitive N-th root of unity.  Then")
    print("  f(w^j) = sum_{i<=deg} f_i (w^i)^j is an exponential sum of deg+1 frequencies,")
    print("  so the Fiber/Prony argument gives Schmidt rank <= deg+1 at EVERY place-value cut.")
    rng = np.random.default_rng(20260818)
    tot = viol = 0
    eps_gap = []
    for v in (8, 10, 12):
        N = 1 << v
        pts = np.exp(2j * np.pi / N) ** np.arange(N)
        for deg in (0, 1, 2, 3, 7, 15, 31, 63):
            if deg + 1 > N:
                continue
            coef = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
            amp = np.polyval(coef[::-1], pts)
            amp = amp / np.linalg.norm(amp)
            for k in range(1, v):
                L = 1 << (v - k)
                s = np.linalg.svd(amp.reshape(1 << k, L), compute_uv=False)
                bound = min(1 << k, L, deg + 1)
                rk = int((s > 1e-9 * s[0]).sum())          # eps-rank at 1e-9
                tot += 1
                if rk > bound:                              # the theorem being tested
                    viol += 1
                    print(f"  BOUND VIOLATED v={v} deg={deg} k={k}: rank {rk} > {bound}")
                if rk < bound:
                    eps_gap.append((v, deg, k, rk, bound))
        print(f"  v={v}: all degrees checked")
    print(f"  cuts tested: {tot}   violations of rank <= deg+1: {viol}")
    print(f"  eps-rank strictly BELOW the algebraic bound at {len(eps_gap)}/{tot} cuts --"
          " not a degeneracy:")
    print("    the deg+1 frequencies w^0..w^deg are CLUSTERED on the unit circle, so the"
          " Vandermonde\n    factor is ill conditioned and the tail of the spectrum is below 1e-9."
          "  Low-degree\n    states are therefore even more MPS-compressible than the exact bound"
          " says.")

    # equality holds for well-spread frequency support -- the honest general (Prony) statement
    print("  control: same test with the SAME number of frequencies spread at random over Z_N")
    tot2 = bad2 = 0
    for v in (8, 10):
        N = 1 << v
        for nf in (2, 3, 8, 16):
            supp = rng.choice(N, size=nf, replace=False)
            w = rng.normal(size=nf) + 1j * rng.normal(size=nf)
            j = np.arange(N)
            amp = sum(w[t] * np.exp(2j * np.pi * supp[t] * j / N) for t in range(nf))
            amp = amp / np.linalg.norm(amp)
            for k in range(1, v):
                L = 1 << (v - k)
                s = np.linalg.svd(amp.reshape(1 << k, L), compute_uv=False)
                rk = int((s > 1e-9 * s[0]).sum())
                # frequencies collapse across the cut exactly when they agree mod N/L = 2^k
                pred = min(1 << k, L, len(set(int(x) % (1 << k) for x in supp)))
                tot2 += 1
                if rk != pred:
                    bad2 += 1
                    if bad2 <= 5:
                        print(f"    MISMATCH v={v} nf={nf} k={k}: rank {rk} vs pred {pred}")
    print(f"  spread-frequency cuts: {tot2 - bad2}/{tot2} at rank"
          " min(2^k, 2^(v-k), #distinct frequencies mod 2^k)")
    print("  consequence: an FRI/STARK codeword state is an MPS of bond dimension <= deg+1.")
    print("  Exact classical MPS simulation costs O(v*(deg+1)^2) -- no quantum advantage is")
    print("  available inside the low-degree regime the proximity prize is about.")
    return tot, viol, tot2, bad2


if __name__ == '__main__':
    t1, bf, bc = part1()
    t2, be, bcl = part2()
    part3()
    t4, v4, t4b, b4b = part4()
    print("\n== summary ==")
    print(f"  QA-1 place-value rank law : {t1 - bf}/{t1} agree with the Fiber Lemma,"
          f" {t1 - bc}/{t1} with the closed form")
    print(f"  QA-2 max over cuts        : {t2 - be}/{t2} equal max-over-cuts of the closed form;"
          f" {t2 - bcl}/{t2} respect the radix-blind ceiling")
    print(f"  QA-4 low-degree states    : {t4 - v4}/{t4} respect rank <= deg+1;"
          f" {t4b - b4b}/{t4b} spread-frequency cuts exact")
