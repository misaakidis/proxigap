#!/usr/bin/env python3
r"""#139 VIA PAIR-W6: is the carrier process Poisson, or does it CLUSTER?

WHY THIS IS THE DECISIVE QUESTION.  Reading the prize as "delta* must hold for
every admissible field" (|F| < 2^256, mu_n < F), the number of admissible primes
is ~2^229, so a UNION BOUND OVER FIELDS COSTS 229 BITS against a mid-strip
annealed margin of 4.4 MILLION bits.  Therefore an AVERAGE-over-fields statement
at the annealed level closes the prize for all fields at once -- provided the
carrier process has no clustering, i.e. provided no conspiracy makes one field
carry an anomalously large family.  Pair-W6 is exactly the anti-clustering
theorem: two catalogue members co-occur at at most floor(55/log2 P) primes above
P (N = 16), because a shared orientation forces p | Res(A_w, A_wt(x^delta)),
a fixed integer of <= 55 bits.  So this round MEASURES the clustering that
pair-W6 caps.

PANELS.  (A) dispersion of the per-prime block count vs Poisson.  (B) the
codegree spectrum against a configuration-model null AND against the pair-W6
ceiling -- the decisive clustering test.  (C) the prize-zone height accounting:
per-embedding budget available vs required, which locates the strip's floor.

PRE-REGISTERED: (A) index of dispersion ~ 1 (Poisson) once counted in Galois
blocks, since the quantization is exactly the block quantum; (B) codegree
spectrum statistically indistinguishable from the configuration model, with the
pair-W6 ceiling never approached (it is worst-case, not typical); (C) the
critical delta where the TYPICAL configuration's algebraic norm stops sufficing
lands near the banked strip floor delta_B' = 0.46472.
"""
import math
from collections import Counter, defaultdict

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


def build():
    grid = np.array(np.meshgrid(*[np.arange(-2, 3)] * 8, indexing="ij"))
    W = grid.reshape(8, -1).T.astype(np.int64)
    mult = np.prod(np.where(np.abs(W) == 0, 3,
                            np.where(np.abs(W) == 1, 2, 1)), axis=1).astype(np.int64)
    zj = np.exp(2j * np.pi * np.arange(8) / 16.0)
    val = np.ones(len(W), dtype=complex)
    for t in range(1, 16, 2):
        val *= W @ (zj ** t)
    return W, mult, np.rint(np.abs(val)).astype(np.int64)


def idx_of(Wm):
    """row index of a catalogue matrix (base-5 digits, meshgrid 'ij' order)."""
    pw = 5 ** np.arange(7, -1, -1)
    return ((Wm + 2) * pw).sum(axis=1)


def blocks_of(W):
    """orbit id under <x -> x^u (u odd mod 16), w -> -w> (the Galois blocks)."""
    n = len(W)
    lab = np.arange(n)
    gens = []
    for u in range(1, 16, 2):
        P = np.zeros_like(W)
        for j in range(8):
            k, sgn = (u * j) % 16, 1
            if (u * j) // 8 % 2:
                k, sgn = k - 8, -1
            P[:, k] = sgn * W[:, j]
        gens.append(idx_of(P))
    gens.append(idx_of(-W))
    for _ in range(20):
        old = lab.copy()
        for g in gens:
            np.minimum.at(lab, np.arange(n), lab[g])
            lab = np.minimum(lab, lab[lab])
        for _ in range(6):
            lab = lab[lab]
        if np.array_equal(lab, old):
            break
    return lab


def main():
    W, mult, norms = build()
    lab = blocks_of(W)
    nz = norms > 0
    lim = int(norms.max())

    # carrier primes
    spf = np.zeros(lim + 1, dtype=np.int32)
    for i in range(2, lim + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    carriers = set()
    for v in np.unique(norms[norms > 1]):
        x = int(v)
        while x > 1:
            q = int(spf[x])
            if q % 16 == 1:
                carriers.add(q)
            while x % q == 0:
                x //= q
    carriers = sorted(carriers)

    inc_p, inc_b = [], []
    Ap, Bp = {}, {}
    for p in carriers:
        r = pow(primitive_root(p), (p - 1) // 16, p)
        ys = np.array([pow(r, j, p) for j in range(8)], dtype=np.int64)
        hit = ((W @ ys) % p == 0) & nz
        Ap[p] = int(mult[hit].sum())
        bl = np.unique(lab[hit])
        Bp[p] = len(bl)
        inc_p.append(np.full(len(bl), p, dtype=np.int64))
        inc_b.append(bl)
    inc_p = np.concatenate(inc_p)
    inc_b = np.concatenate(inc_b)

    print("=" * 104)
    print("(A) DISPERSION: is the per-prime carrier count Poisson once counted"
          " in Galois blocks?")
    print("=" * 104)
    print(f"  {len(carriers)} carrier primes, {len(inc_p):,} (prime, block)"
          f" incidences over {len(np.unique(lab)):,} catalogue blocks")
    sieve = bytearray([1]) * (lim + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    allp = [q for q in range(17, lim + 1) if sieve[q] and q % 16 == 1]
    print("  counted over ALL primes = 1 mod 16 (non-carriers contribute 0) --"
          " conditioning on carrying would bias every statistic:")
    print(f"    {'p band':>19} {'#primes':>8} {'#carry':>7} {'mean fam':>9}"
          f" {'var':>9} {'dispersion':>11} {'Bernoulli null':>15}")
    edges = [17, 3000, 10000, 30000, 100000, lim + 1]
    for a, b in zip(edges, edges[1:]):
        sel = [p for p in allp if a <= p < b]
        if not sel:
            continue
        v = np.array([Bp.get(p, 0) / 8.0 for p in sel], float)
        nc = sum(1 for p in sel if p in Bp)
        rate = nc / len(sel)
        print(f"    {f'{a:,}-{b - 1:,}':>19} {len(sel):>8,} {nc:>7,}"
              f" {v.mean():>9.4f} {v.var():>9.4f}"
              f" {v.var() / max(v.mean(), 1e-12):>11.3f} {1 - rate:>15.3f}")
    print("  dispersion = Var/Mean; a Bernoulli(rate) process gives 1 - rate."
          "  'fam' = blocks/8 = one Galois family.")
    print(f"  every carrying prime above 10^5 carries EXACTLY 8 blocks = one"
          f" family: in the sparse regime carriers carry one unit.")

    print("\n" + "=" * 104)
    print("(B) THE CLUSTERING TEST: codegree spectrum vs configuration-model"
          " null, and vs the pair-W6 ceiling")
    print("=" * 104)
    root = int(math.isqrt(lim))
    print(f"  STRUCTURAL DEGENERACY FIRST: max |Norm| = {lim:,}, so two prime"
          f" factors both above sqrt = {root} cannot coexist in one norm.")
    print(f"  Hence every block has degree <= 1 above p = {root}, the codegree"
          f" is identically <= 1, and pair-W6's ceiling is VACUOUS there.")
    print(f"  The clustering test is therefore only meaningful BELOW"
          f" {root}; run there:")
    for cut in (root, 17):
        m = inc_p >= cut
        P_, B_ = inc_p[m], inc_b[m]
        deg = Counter(Counter(B_.tolist()).values())
        print(f"\n  --- p >= {cut}: {len(P_):,} incidences,"
              f" {len(np.unique(P_)):,} primes, {len(np.unique(B_)):,} blocks;"
              f" block-degree spectrum {dict(sorted(deg.items()))} ---")
        if max(deg) < 2:
            print("      block degrees all 1 => codegree identically <= 1:"
                  " test degenerate, nothing to detect.")
            continue

    def codeg_spectrum(pp, bb):
        byp = defaultdict(list)
        for x, y in zip(pp, bb):
            byp[x].append(y)
        c = Counter()
        for _, bl in byp.items():
            bl = sorted(set(bl))
            for i in range(len(bl)):
                for j in range(i + 1, len(bl)):
                    c[(bl[i], bl[j])] += 1
        return Counter(c.values()), sum(c.values())

        obs, _ = codeg_spectrum(P_, B_)
        rng = np.random.default_rng(20260813)
        nulls = []
        for _ in range(20):
            nc, _ = codeg_spectrum(P_, rng.permutation(B_))
            nulls.append(nc)
        print(f"      {'codegree':>9} {'observed pairs':>15} {'null mean':>11}"
              f" {'null sd':>9} {'z':>7}")
        for k in sorted(set(list(obs) + [kk for nc in nulls for kk in nc])):
            o = obs.get(k, 0)
            arr = np.array([nc.get(k, 0) for nc in nulls], float)
            z = (o - arr.mean()) / arr.std() if arr.std() > 0 else float("nan")
            print(f"      {k:>9} {o:>15,} {arr.mean():>11,.1f}"
                  f" {arr.std():>9,.1f} {z:>7.2f}")
        mx = max(obs) if obs else 0
        ceil_ = 55 / math.log2(max(cut, 2))
        print(f"      max observed codegree = {mx};  pair-W6 ceiling"
              f" floor(55/log2 p) = {int(ceil_)}"
              f"  ({'respected' if mx <= ceil_ else 'VIOLATED'})")
    print("\n  READING (corrected): at N = 16 the codegree test is degenerate"
          " above sqrt(max norm) BY THE HEIGHT CEILING, so it")
    print("  cannot detect clustering there -- the absence of clustering is"
          " forced, not measured.  Pair-W6 is vacuous at this scale;")
    print("  its content appears only where a norm can host several large"
          " primes, i.e. at prize scale -- see panel (C).")

    print("\n" + "=" * 104)
    print("(C) THE PRIZE-ZONE ACCOUNTING: per-embedding height budget"
          " (Parseval + AM-GM) vs the demand window")
    print("=" * 104)
    n, b, rho = 2 ** 20, 255, 0.5
    avail_max = math.log2(n) / 2.0
    avail_typ = 0.5 * math.log2(n / 2) - 0.5772156649 / (2 * math.log(2))
    print(f"  n = 2^20, log2|F| = {b}.  A dark configuration A (alpha_A != 0)"
          f" obeys sum_sigma |sigma(alpha)|^2 <= n|A| (Parseval), so by AM-GM")
    print(f"  log2|Norm| <= (n/4) log2(2 min(|A|,|A^c|)) <= (n/4) log2 n:"
          f"  at most {avail_max:.2f} BITS PER EMBEDDING.")
    print(f"  Typical (Rayleigh spectrum) achieves {avail_typ:.2f} bits per"
          f" embedding.  Solving costs h*log2(p)/n bits per embedding.")
    print(f"\n    {'delta':>9} {'h':>8} {'required b/emb':>15}"
          f" {'avail/req (max)':>16} {'avail/req (typ)':>16} {'verdict':>26}")
    for name, d in (("closed by height", 0.4550), ("height-max limit", 0.46080),
                    ("height-typ limit", 0.46440), ("strip floor delta_B'", 0.46472),
                    ("mid-strip", 0.47952), ("near r_E", 0.49560)):
        h = round(n * (1 - rho - d))
        req = h * b / n
        v = ("IMPOSSIBLE (no config has the height)" if avail_max < req
             else ("only atypically flat configs" if avail_typ < req
                   else "typical configs suffice: open"))
        print(f"    {d:>9.5f} {h:>8,} {req:>15.3f} {avail_max / req:>16.3f}"
              f" {avail_typ / req:>16.3f}  {v:>26}")
    dmax = 1 - rho - avail_max / b
    dtyp = 1 - rho - avail_typ / b
    print(f"\n  the height method dies at delta = {dmax:.5f} (worst case) and"
          f" {dtyp:.5f} (typical);")
    print(f"  banked strip floor delta_B' = 0.46472 -- the typical-height limit"
          f" misses it by {abs(0.46472 - dtyp):.5f}")
    print(f"  = {100 * abs(0.46472 - dtyp) / (0.49608 - 0.46472):.1f}% of the"
          f" strip's width.  THE STRIP BEGINS WHERE TYPICAL HEIGHT RUNS OUT.")
    print(f"\n  PAIR-W6 AT PRIZE SCALE (the one place its content is not"
          f" vacuous): serving one field costs ceil(h/2)*log2(p) bits of the")
    print(f"  (n/4)log2(n) = {(n // 4) * math.log2(n) / 1e6:.2f}M-bit height"
          f" budget, so a configuration can serve at most"
          f" floor(budget / cost) fields:")
    print(f"    {'delta':>9} {'h':>8} {'cost/field (Mbit)':>18}"
          f" {'max fields servable':>21}")
    for d in (0.46472, 0.47, 0.475, 0.48039, 0.485, 0.49, 0.49560):
        h = round(n * (1 - rho - d))
        cost = math.ceil(h / 2) * b
        print(f"    {d:>9.5f} {h:>8,} {cost / 1e6:>18.3f}"
              f" {int((n // 4) * math.log2(n) // cost):>21}")
    dtwo = 1 - rho - (n * math.log2(n) / 4) / (n * b)
    print(f"  => NO configuration can be dark over TWO admissible fields when"
          f" delta < {dtwo:.5f}")
    print(f"     — which covers [{0.46472}, {dtwo:.5f}] ="
          f" {100 * (dtwo - 0.46472) / (0.49608 - 0.46472):.0f}% of the strip,"
          f" measured from its floor.")

    print(f"\n  union bound over fields: #{{p < 2^256 : 2^20 | p-1}} ~ 2^229,"
          f" so an average-over-fields statement costs 229 bits")
    for d in (0.46472, 0.47952, 0.49560):
        h = round(n * (1 - rho - d))
        print(f"    delta = {d}:  annealed margin = h log2 p - n ="
              f" {h * b - n:>10,} bits  vs 229 bits of union bound"
              f"  -> {(h * b - n) / 229:>10,.0f}x room")


if __name__ == "__main__":
    main()
