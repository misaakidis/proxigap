#!/usr/bin/env python3
r"""THE PRIMITIVE SOLVED COMPLETELY AT N = 16, D = {1} -- for every prime at once.

REDUCTION.  A (support, sign) pair for W is a ternary vector u in {0,+-1}^16 on
mu_16, and since y_{j+8} = -y_j the demand depends only on the DIFFERENCE
    w_j = u_j - u_{j+8} in {-2,...,2},   j = 0..7,
with multiplicity m(w_j) = 3, 2, 1 for |w_j| = 0, 1, 2.  So the total W-mass

    T(p) := sum_{S} W(S,{1}) = sum_{w : sum_j w_j y_j = 0 in F_p} prod_j m(w_j),

and w = 0 contributes exactly 3^8 = 6561: THE CRYSTAL (u antipodally symmetric).
Every other contribution needs p | alpha_w, alpha_w = sum_j w_j zeta_16^j, at the
prime of Z[zeta_16] chosen by the generator y.

CONSEQUENCES.
 * 1, zeta, ..., zeta^7 is a Z-basis, so alpha_w = 0 only for w = 0: there is NO
   char-0 accident.  Every accidental solution is a p-divisibility of a FIXED,
   FINITE catalogue of 5^8 = 390,625 algebraic integers of bounded height.
 * Hence a HEIGHT-THRESHOLD RIGIDITY THEOREM: for every prime p = 1 mod 16 with
   p > max_w |Norm(alpha_w)|, W(S,{1}) is EXACTLY the crystal count for every
   support S.  The threshold is computed below.
 * The accidental mass A(p) = T(p) - 6561 is therefore not a random variable at
   rate 1/p: it is the divisibility statistics of a fixed catalogue.  Measured
   against the annealed model (3^16 - 3^8)/p below.

CROSS-CHECK: T(97) and T(12289) must reproduce the totals from the independent
landscape run (443,841 and 7,073).
PRE-REGISTERED: the annealed ratio A(p)/annealed starts near 1 and DECAYS as p
grows past the supply of the catalogue -- large primes are carried less often
than 1/p because the norms are smooth, not random.
"""
import math
from collections import Counter

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def build_catalogue():
    """all w in {-2..2}^8, multiplicities, and |Norm(sum w_j zeta_16^j)|."""
    grid = np.array(np.meshgrid(*[np.arange(-2, 3)] * 8, indexing="ij"))
    W = grid.reshape(8, -1).T.astype(np.int64)            # 390625 x 8
    mult = np.prod(np.where(np.abs(W) == 0, 3,
                            np.where(np.abs(W) == 1, 2, 1)), axis=1)
    zj = np.exp(2j * np.pi * np.arange(8) / 16.0)          # zeta_16^j
    val = np.ones(len(W), dtype=complex)
    for t in range(1, 16, 2):                              # the 8 embeddings
        z = zj ** t
        val *= W @ z
    norms = np.abs(val)
    ni = np.rint(norms).astype(np.int64)
    err = np.max(np.abs(norms - ni))
    return W, mult, ni, err


def main():
    print("=" * 104)
    print("(A) THE CATALOGUE: 5^8 algebraic integers alpha_w = sum_j w_j zeta_16^j,"
          " w in {-2..2}^8")
    print("=" * 104)
    W, mult, norms, err = build_catalogue()
    zero = int((norms == 0).sum())
    print(f"  |catalogue| = {len(W):,};  rounding error in the norms:"
          f" {err:.2e};  norms equal to 0: {zero}"
          f"  ({'w = 0 only -- NO char-0 accident' if zero == 1 else 'UNEXPECTED'})")
    nz = norms[norms > 0]
    print(f"  norms: min {nz.min():,}  median {int(np.median(nz)):,}"
          f"  max {nz.max():,}  (= 2^{math.log2(nz.max()):.2f})")
    hist = Counter(int(math.log2(v)) for v in nz)
    print("  log2 norm histogram: "
          + "  ".join(f"{k}:{hist[k]:,}" for k in sorted(hist)))
    print(f"\n  >>> HEIGHT-THRESHOLD RIGIDITY: for every prime p = 1 mod 16 with"
          f" p > {nz.max():,},")
    print(f"      W(S,{{1}}) equals the crystal count for EVERY support S"
          f" (no accidental solution exists).")

    print("\n" + "=" * 104)
    print("(B) EXACT TOTAL MASS T(p) = sum_S W(S,{1}) for primes p = 1 mod 16")
    print("=" * 104)
    crystal = 3 ** 8
    total3 = 3 ** 16

    def exact_T(p):
        g = primitive_root(p)
        y = pow(g, (p - 1) // 16, p)
        assert pow(y, 8, p) == p - 1
        ys = np.array([pow(y, j, p) for j in range(8)], dtype=np.int64)
        v = (W @ ys) % p
        return int(mult[v == 0].sum())

    print(f"    {'p':>9} {'T(p) exact':>12} {'crystal':>9} {'accidental':>11}"
          f" {'annealed acc.':>14} {'acc/annealed':>13}")
    checks = {97: 443841, 12289: 7073}
    for p in (97, 193, 257, 353, 449, 577, 641, 769, 1153, 3329, 7681, 12289,
              40961, 65537, 786433):
        T = exact_T(p)
        acc = T - crystal
        ann = (total3 - crystal) / p
        flag = ""
        if p in checks:
            flag = "  <- matches the landscape run" if T == checks[p] \
                else f"  <- MISMATCH (landscape said {checks[p]})"
        print(f"    {p:>9,} {T:>12,} {crystal:>9,} {acc:>11,} {ann:>14,.1f}"
              f" {acc / ann:>13.4f}{flag}")

    print("\n" + "=" * 104)
    print("(C) THE ACCIDENTAL-MASS CURVE over ~all primes p = 1 mod 16 below 2*10^5")
    print("=" * 104)
    lim = 200000
    sieve = bytearray([1]) * (lim + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    primes = [q for q in range(17, lim + 1) if sieve[q] and q % 16 == 1]
    print(f"  {len(primes):,} primes; norm-divisibility estimator"
          f"  A_est(p) = (1/8) sum_{{p | Norm}} m(w)   (Galois splits the"
          f" divisibility evenly over the 8 embeddings)")
    nzmask = norms > 0
    nzn, nzm = norms[nzmask], mult[nzmask]
    rows = []
    for p in primes:
        hit = (nzn % p) == 0
        rows.append((p, float(nzm[hit].sum()) / 8.0, (total3 - crystal) / p))
    # validate the estimator against the exact computation
    print(f"    {'p':>9} {'A_exact':>10} {'A_est':>10} {'annealed':>11}"
          f" {'exact/ann':>10} {'est/ann':>9}")
    for p in (97, 641, 3329, 12289, 40961, 65537):
        if p > lim:
            continue
        ae = exact_T(p) - crystal
        est = float(nzm[(nzn % p) == 0].sum()) / 8.0
        ann = (total3 - crystal) / p
        print(f"    {p:>9,} {ae:>10,} {est:>10,.1f} {ann:>11,.1f}"
              f" {ae / ann:>10.4f} {est / ann:>9.4f}")
    print("\n  binned by size (geometric bins), ratio of accidental mass to annealed:")
    print(f"    {'p range':>21} {'#primes':>8} {'sum A_est':>12}"
          f" {'sum annealed':>13} {'ratio':>8}")
    edges = [16, 100, 300, 1000, 3000, 10000, 30000, 100000, 200001]
    for a, b in zip(edges, edges[1:]):
        sel = [r for r in rows if a <= r[0] < b]
        if not sel:
            continue
        sa = sum(r[1] for r in sel)
        sn = sum(r[2] for r in sel)
        print(f"    {f'{a:,}-{b - 1:,}':>21} {len(sel):>8,} {sa:>12,.1f}"
              f" {sn:>13,.1f} {sa / sn:>8.4f}")
    carried = sum(1 for r in rows if r[1] > 0)
    print(f"  primes carrying at least one accident: {carried:,}/{len(rows):,};"
          f" largest carrying prime below {lim:,}:"
          f" {max((r[0] for r in rows if r[1] > 0), default=0):,}")

    print("\n" + "=" * 104)
    print("(D) THE p = 12289 ACCIDENTAL FAMILY (the landscape's |S| = 11, W = 2 orbit)")
    print("=" * 104)
    p = 12289
    g = primitive_root(p)
    y = pow(g, (p - 1) // 16, p)
    ys = np.array([pow(y, j, p) for j in range(8)], dtype=np.int64)
    hit = ((W @ ys) % p) == 0
    hit[np.all(W == 0, axis=1)] = False
    ww = W[hit]
    print(f"  carrying w's: {len(ww)};  multiplicity sum = {int(mult[hit].sum())}"
          f"  (= the landscape's accidental mass 512)")
    print(f"  |w| profiles (sorted abs values):")
    for prof, cnt in Counter(tuple(sorted(np.abs(r))) for r in ww).most_common():
        print(f"    {prof}  x {cnt}")
    print(f"  norms of the carrying alpha_w: "
          f"{sorted(set(int(v) for v in norms[hit]))}"
          "   (= p exactly: alpha_w generates a prime above p)")

    print("\n" + "=" * 104)
    print("(E) WHY THE ANNEALED MODEL OVER-COUNTS: energy and entropy are"
          " anti-correlated inside the catalogue")
    print("=" * 104)
    nzm2 = norms > 0
    tot = float(mult[nzm2].sum())
    print(f"    {'log2|Norm|':>11} {'#catalogue':>12} {'mean mult':>11}"
          f" {'mult share':>12} {'share with Norm >= 2^b':>23}")
    for b in range(0, 20):
        sel = nzm2 & (norms >= 2 ** b) & (norms < 2 ** (b + 1))
        if not sel.any():
            continue
        elig = float(mult[nzm2 & (norms >= 2 ** b)].sum()) / tot
        print(f"    {b:>11} {int(sel.sum()):>12,} {float(mult[sel].mean()):>11.1f}"
              f" {100 * float(mult[sel].sum()) / tot:>11.3f}%"
              f" {100 * elig:>22.3f}%")
    c = float(np.corrcoef(np.log2(norms[nzm2]), np.log2(mult[nzm2]))[0, 1])
    print(f"\n  corr(log2 Norm, log2 multiplicity) = {c:.4f};"
          f" mean multiplicity {float(mult[nzm2].mean()):.1f}"
          f" overall vs {float(mult[nzm2 & (norms >= 2 ** 17)].mean()):.1f}"
          f" among the high-norm (>= 2^17) members.")
    print("  A prime p can only be carried by a catalogue member of norm >= p,"
          " and those members")
    print("  carry the LEAST combinatorial multiplicity -- energy up, entropy"
          " down.  That product,")
    print("  not the flat 1/p, is the true accident rate; it is what makes the"
          " annealed model conservative.")


if __name__ == "__main__":
    main()
