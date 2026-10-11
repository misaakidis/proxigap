"""o026nx -- the whole mechanism as one binary number, and what the monomial basis does and does not see: in the series basis the depth is
min_j (n v2(c_j) + j) with c_j the binomial moments of the wound counts; Kummer's carries bound each term, but the constant term vanishes
exactly and the tropical bound is zero on every configuration, so in the monomial basis the entire depth, floor included, is cancellation;
the Lucas layer is organised by the chord basis and the Gram radii, the turns by the positions of the first coefficient of each 2-adic height,
and the fold shifts the binary point (framework section 210).

Setting.  Psi_k(t) = sum_e p_e t^e (integer coefficients, o026ns); after the unit shift t^S the exponents are >= 0.  At level n, with x = 1 + pi,
Psi = sum_j c_j pi^j with c_j = sum_e p_e C(e, j), and v(Psi) = min_j (n v2(c_j) + j) off ties (Theorem C in the series basis, o026nl).  Kummer:
v2(C(e, j)) = kappa(j, e - j), the number of carries when adding j and e - j in binary; Lucas: C(e, j) is odd iff the bits of j lie in those of e.

Claims.
  (1) [P] v2(c_j) >= h(j) := min over e of [v2(p_e) + kappa(j, e - j)], with equality whenever the minimum is attained by an odd number of
          terms; so v(Psi) >= min_j (n h(j) + j).  [T] the series formula is exact against Cyc.val on every configuration (N = 5, 7 at 64 and
          128) except at a tie of its minimum (two positions congruent modulo n at the same depth, a zero on the circle), where the true
          depth is strictly deeper: the orbit's sign pattern at 64, 228 against 196, the lift accident of section 200.  [T] the tropical bound
          min_j (n h(j) + j) is 0 on every configuration: c_0 = Psi(1) = 0 exactly (the collapse), so the minimal terms cancel completely.  In
          the monomial basis the depth is cancellation through and through; the carries bound terms, never the sum.
  (2) [T] the ladder's vertices realised.  At the Lucas order j0 the odd coefficient is an odd number of carry-free odd terms (Lucas); at the
          mod-4 vertex j1* the coefficient is 2 mod 4 while its minimal terms have height 0 (an even number of them cancel to leave one 2) on
          most sets, and height-1 terms (bit-plane 1 without carry, or bit-plane 0 with one Kummer carry) on the rest; the maximal
          cancellation below j0 is about 20 digits on every set (the collapse region).  The H counterexample's 56-cluster and the orbit's
          64-cluster are cancellations of exactly one digit at j1* = j0 - 56 and j0 - 64.
  (3) [P] the fold shifts the binary point: for the configuration 2k the coefficients are c'_(j') = sum_j C(j, 2j - j') 2^(2j - j') c_j
          (o026nw), so D = v(Psi) - n is the same integer at every level where the fold conserves, read as (row, column) = divmod(D, m) at
          level m: the top column bit becomes the lowest row bit (164 = 1.36 at 128 and 2.36 at 64; 92 = 0.92, 1.28, 2.28 down to 32).
Runtime: about 15 s.
"""
import itertools
import random
import sys
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026ns_chebyshev_line as ns  # noqa: E402
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def carries(a, b):
    """number of carries when adding a and b in binary = v2(C(a + b, a)) (Kummer): s_2(a) + s_2(b) - s_2(a + b)."""
    return a.bit_count() + b.bit_count() - (a + b).bit_count()


def psi_shifted(ks):
    coeffs, off = ns.psi_poly(ks)
    return coeffs  # coefficient of t^(i - off) is coeffs[i]; the shift t^off is a unit at every root of unity


def series_coeffs(p, M):
    """Taylor coefficients of sum_e p_e t^e at t = 1 (c_j = sum_e p_e C(e, j)) by repeated synthetic division by t - 1."""
    q = list(p)
    out = []
    for _ in range(M):
        r = 0
        for i in range(len(q) - 1, -1, -1):   # Horner: q = (t - 1) q' + r
            r += q[i]
            q[i] = r
        out.append(q[0])
        q = q[1:]
        if not q:
            break
    return out + [0] * (M - len(out))


def tropical(p, M):
    """h(j) = min_e [v2(p_e) + carries(j, e - j)] and the number of terms attaining it, for j < M."""
    h, cnt = [], []
    vp = [(e, v2(pe)) for e, pe in enumerate(p) if pe]
    for j in range(M):
        best, n_best = None, 0
        for e, ve in vp:
            if e >= j:
                val = ve + carries(j, e - j)
                if best is None or val < best:
                    best, n_best = val, 1
                elif val == best:
                    n_best += 1
        h.append(best)
        cnt.append(n_best)
    return h, cnt


def admissible(ks, n):
    return len({k % n for k in ks}) == len(ks)


def sample(rng, N, n):
    while True:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if admissible(ks, n):
            return ks


def claim_1(rng):
    cases = [(64, [45, 69, 85, 89, 97, 113, 125]), (128, [25, 57, 137, 149, 173, 225, 233]), (128, [81, 101, 109, 161, 185, 205, 221]),
             (64, [1, 5, 9, 17, 97, 37, 49])]
    for N, n in ((5, 64), (7, 64), (7, 128)):
        for _ in range(2):
            cases.append((n, sample(rng, N, n)))
    out = []
    for n, ks in cases:
        N = len(ks)
        p = psi_shifted(ks)
        M = 4 * N + 5 * n // 2 + 200
        c = series_coeffs(p, M)
        j0 = next(j for j in range(M) if c[j] & 1)
        h, cnt = tropical(p, j0 + 8)
        for j in range(j0 + 8):
            if c[j]:
                assert v2(c[j]) >= h[j], (ks, j)
                if cnt[j] % 2 == 1:
                    assert v2(c[j]) == h[j], (ks, j)
        vals = [n * v2(c[j]) + j for j in range(M) if c[j]]
        v_series = min(vals)
        tie = vals.count(v_series) > 1                     # two positions j = j' mod n at the same depth: a zero on the circle
        v_trop = min(n * h[j] + j for j in range(j0 + 8) if h[j] is not None)
        C = Cyc(n)
        v_true = C.val(C.G([k % (2 * n) for k in ks])) - n
        assert (v_series == v_true) if not tie else (v_true > v_series), (ks, v_series, v_true, tie)
        assert v_trop == 0 and c[0] == 0 and c[1] == 0 and c[2] == 0                     # the collapse: the constant term cancels exactly
        out.append((n, N, v_true, "tie: lift accident" if tie else ""))
    print("claim 1: v(Psi) = min_j (n v2(c_j) + j) exact off ties; the tropical Kummer bound is 0 on every set (c_0 = c_1 = c_2 = 0); (n, N, v):", out)
    return cases


def claim_2(cases):
    print("claim 2: the hull vertices realised (n, ks): j0 [Lucas terms], j1* [how], cancellation profile at the vertices, max cancellation below j0")
    for n, ks in cases:
        if len(ks) > 9:
            continue
        p = psi_shifted(ks)
        M = 4 * len(ks) + 5 * n // 2 + 200
        c = series_coeffs(p, M)
        j0 = next(j for j in range(M) if c[j] & 1)
        h, cnt = tropical(p, j0 + 1)
        assert h[j0] == 0 and cnt[j0] % 2 == 1
        j1 = next((j for j in range(j0) if c[j] and v2(c[j]) == 1), None)
        how = None
        if j1 is not None:
            kinds = set()
            for e, pe in enumerate(p):
                if pe and e >= j1 and v2(pe) + carries(j1, e - j1) == 1:
                    kinds.add("bit-plane 1, no carry" if v2(pe) == 1 else "bit-plane 0, one Kummer carry")
            how = (h[j1], cnt[j1], sorted(kinds))
        gaps = [v2(c[j]) - h[j] for j in range(j0) if c[j]]
        print(f"    ({n}, {ks}): j0 = {j0} [{cnt[j0]} Lucas terms], j1* = {j1} {how}; cancellation at j1*: {None if j1 is None else v2(c[j1]) - h[j1]}; max cancellation below j0: {max(gaps) if gaps else 0}")


def claim_3(cases):
    rows = []
    for n, ks in cases:
        if n != 128 or len(ks) > 9:
            continue
        D = None
        chain = []
        for m in (128, 64, 32):
            C = Cyc(m)
            v = C.val(C.G([k % (2 * m) for k in ks]))
            if v is None:
                chain.append((m, None))
                break
            d = v - m
            chain.append((m, d, divmod(d, m)))
        conserved = len({t[1] for t in chain if t[1] is not None}) == 1
        rows.append((ks, chain, conserved))
    assert any(r[2] for r in rows)
    print("claim 3: D = v(G) - n along the chain 128 -> 64 -> 32 as (row, column) = divmod(D, m):")
    for r in rows:
        print("   ", r)


if __name__ == "__main__":
    rng = random.Random(210)
    cases = claim_1(rng)
    claim_2(cases)
    claim_3(cases)
    print("o026nx: all claims hold. The prize is not proved.")
