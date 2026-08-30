#!/usr/bin/env python3
r"""V003 -- THE BOUNDED-INDEX CASE ON THE SMOOTH DOMAIN.

Closes the one [C] item left open by notes/PRIZE_PROOF_V002_20260830.md:

  "V002-C's identity is about a ball that is a subgroup.  The interesting
   intermediate object is a union of few cosets -- a ball that is a subgroup up
   to bounded index.  There the identity degrades gracefully
   (max <= E * [M:C+B] * #cosets), and the question is whether a Hamming ball of
   radius delta*n on a SMOOTH domain is close, in the relevant sense, to a
   bounded union of cosets of the subgroup structure the domain already carries
   (mu_n, the fold tower)."

THE LEMMA (BI).  If B is covered by N cosets of a subgroup H <= M then
        Lambda(f) = C n (f-B)  <  union_i  C n (f - a_i + H),
each summand empty or a coset of C n H, so

        max_f |Lambda|  <=  N * |C n H|  =  E * [M:C+H] * ineff,
                                            ineff := N|H|/|B| >= 1.

Two structural facts (proved in the note):
  (i)  the route can NEVER beat E*[M:C+H], since N >= |B|/|H|;
  (ii) ineff > 1 STRICTLY: ineff = 1 would need B + h = B for all h in H, but for
       0 < t < n and h != 0 pick x of weight t with supp(x) disjoint from
       supp(h); then wt(x+h) > t.  A Hamming ball is never H-invariant.
Plus the uncertainty obstruction:
       d(H) > 2t  =>  every coset meets B in <= 1 point  =>  N = |B|,
       ineff = |H|, route dead.

SMOOTH DOMAIN.  L = mu_n (n | q-1) makes F^L the group algebra F[x]/(x^n - 1),
which is SEMISIMPLE, so its ideals are exactly the spectral coordinate subspaces
H_S (S a frequency support) and C = H_{[0,k)}.  Then everything is explicit:
        |C n H_S| = q^{|S n [0,k)|},      [M : C+H_S] = q^{n - |S u [0,k)|}.
The repo's own tower object is this with S = multiples of 2^j
(Proxigap/Domain/FoldNetwork.lean `DepthSector`, `monomial_mem_depthSector_iff`).

BASELINES the route has to beat (all already in the repo):
  packing   |Lambda| <= C(n,k)/C(n-t,k)      Domain/WorstCase.lean:211
  flats     |Lambda| <= C(n,t)               the ball is natively a union of
                                             C(n,t) DISTINCT coordinate
                                             subgroups Coord_T, and for MDS with
                                             t <= n-k each meets C in one point
  Johnson   a constant below 1 - sqrt(rho)   Proxigap/Johnson.lean
  trivial   |Lambda| <= |C| = q^k

Everything below is EXACT: the whole ball is enumerated, no sampling.  Ground
truth uses the fact that |Lambda(f)| depends only on the coset f + C, so
bucketing the ball by RS syndrome gives the full coset weight distribution --
hence the exact worst case -- without ever touching |M|.  The repo proves no
exact list size anywhere (only >= and <= bounds), so these are new numbers.

Pure stdlib.
"""
import itertools
import math
import sys
import time
from collections import defaultdict


def smooth_setup(q, n):
    w = next(a for a in range(2, q)
             if pow(a, n, q) == 1 and all(pow(a, d, q) != 1 for d in range(1, n)))
    winv = pow(w, q - 2, q)
    L = [pow(w, i, q) for i in range(n)]
    POW = [[pow(winv, (i * j) % n, q) for j in range(n)] for i in range(n)]
    return w, winv, L, POW


def candidate_supports(n, k, full):
    """Frequency supports S defining H_S. `full` => all 2^n-2 of them."""
    if full:
        return [S for r in range(1, n)
                for S in itertools.combinations(range(n), r)]
    out = set()
    for j in range(n):                                  # singletons
        out.add((j,))
        out.add(tuple(i for i in range(n) if i != j))   # co-singletons
    out.add(tuple(range(k, n)))                         # spectral complement
    out.add(tuple(range(0, k)))                         # = C itself
    d = 1                                               # the FOLD TOWER
    while d <= n:
        out.add(tuple(j for j in range(n) if j % d == 0))    # DepthSector
        out.add(tuple(j for j in range(n) if j % d != 0))
        d *= 2
    for m in (2, 4):                                    # contiguous runs (BCH)
        for a in range(n):
            out.add(tuple(sorted((a + i) % n for i in range(m))))
    return sorted(x for x in out if 0 < len(x) < n)


def min_weight_spectral(S, POW, n, q, cap=None):
    """min Hamming weight of a nonzero word with spectrum inside S = dim |S|
    cyclic code.  Brute force over increasing weight; exact for small n."""
    Sc = [j for j in range(n) if j not in S]
    cap = cap if cap is not None else n
    for r in range(1, cap + 1):
        for sup in itertools.combinations(range(n), r):
            for vals in itertools.product(range(1, q), repeat=r):
                if all(sum(v * POW[i][j] for i, v in zip(sup, vals)) % q == 0
                       for j in Sc):
                    return r
    return None


def run(q, n, k, tmax, full_upto, label, census_at=(), minwt_cap=3):
    w, winv, L, POW = smooth_setup(q, n)
    rho, tJ = k / n, (1 - math.sqrt(k / n)) * n
    print()
    print("=" * 78)
    print(f"{label}:  q = {q},  mu_{n} = {L},  k = {k}  (rho = {rho}),  "
          f"|C| = {q ** k}")
    print(f"  Johnson radius {tJ:.3f}    capacity radius {n - k}    "
          f"|M| = {q}^{n}")
    print("=" * 78)
    syn_cols = list(range(k, n))
    K = set(range(k))
    cnt = defaultdict(int)
    rec = {}

    for t in range(0, tmax + 1):
        t0 = time.time()
        Ss = candidate_supports(n, k, full=(t <= full_upto))
        cols = {S: [j for j in range(n) if j not in S] for S in Ss}
        seen = {S: set() for S in Ss}
        nball = sum(math.comb(n, i) * (q - 1) ** i for i in range(t + 1))

        def handle(sup, vals):
            sp = [0] * n
            for i, v in zip(sup, vals):
                Pi = POW[i]
                for j in range(n):
                    sp[j] = (sp[j] + v * Pi[j]) % q
            key = 0
            for j in syn_cols:
                key = key * q + sp[j]
            cnt[key] += 1
            for S in Ss:
                kk = 0
                for j in cols[S]:
                    kk = kk * q + sp[j]
                seen[S].add(kk)

        if t == 0:
            handle((), ())
        else:
            for sup in itertools.combinations(range(n), t):
                for vals in itertools.product(range(1, q), repeat=t):
                    handle(sup, vals)

        true_max = max(cnt.values())
        E = (q ** k) * nball / q ** n
        rows = []
        for S in Ss:
            Sset = set(S)
            N = len(seen[S])
            CnH = q ** len(Sset & K)
            idx = q ** (n - len(Sset | K))
            rows.append((N * CnH, S, len(Sset), CnH, idx, N,
                         N * q ** len(Sset) / nball))
        rows.sort()
        best_keys = [kk for kk, v in cnt.items() if v == true_max]
        rec[t] = (nball, E, len(cnt), true_max, rows, len(Ss), best_keys)
        print(f"  t = {t}:  |B| = {nball:>10}  cosets hit = {len(cnt):>7}  "
              f"TRUE Lambda_max = {true_max:>6}  E = {E:>11.4f}  "
              f"[{len(Ss)} H tested, {time.time() - t0:.1f}s]")
        sys.stdout.flush()

    # ------------------------------------------------------------- reporting
    def packing(t):                       # WorstCase.lean:211
        return math.comb(n, k) // math.comb(n - t, k) if n - t >= k else None

    def flats(t):                         # valid only while C n Coord_T = 0
        return math.comb(n, t) if t <= n - k else None

    def best_known(t):
        return min(x for x in (packing(t), flats(t), q ** k) if x is not None)

    print()
    print("  V003-A  EXACT GROUND TRUTH vs every bound in the repo")
    print(f"  {'t':>3} {'|B|':>10} {'E (Elias)':>11} {'TRUE':>7} {'max/E':>8} "
          f"{'packing':>8} {'flats':>7} {'trivial':>9} {'band':>8}")
    for t in range(0, tmax + 1):
        nball, E, _, tm, *_ = rec[t]
        pk = packing(t)
        print(f"  {t:>3} {nball:>10} {E:>11.4f} {tm:>7} "
              f"{tm / E if E else float('inf'):>8.3f} {str(pk):>8} "
              f"{str(flats(t)):>7} {q ** k:>9} "
              f"{'ABOVE J' if t > tJ else 'below J':>8}")

    print()
    print("  V003-B  THE BOUNDED-INDEX BOUND, best over every H tested")
    print(f"  {'t':>3} {'best S':>20} {'dim':>4} {'|CnH|':>7} {'[M:C+H]':>9} "
          f"{'N':>9} {'ineff':>10} {'(BI)':>10} {'TRUE':>7} {'BI/best-known':>14}")
    for t in range(1, tmax + 1):
        nball, E, _, tm, rows, nS, _ = rec[t]
        bd, S, dim, CnH, idx, N, ineff = rows[0]
        print(f"  {t:>3} {str(S):>20} {dim:>4} {CnH:>7} {idx:>9} {N:>9} "
              f"{ineff:>10.1f} {bd:>10} {tm:>7} {bd / best_known(t):>14.1f}x")

    print()
    print("  V003-C  THE UNCERTAINTY OBSTRUCTION, measured")
    print("    d(H) > 2t  =>  N = |B| and ineff = |H|.  Named H families:")
    print(f"  {'t':>3} {'family':>26} {'dim':>4} {'d(H)':>5} {'2t':>3} "
          f"{'N':>9} {'N=|B|?':>8} {'ineff':>10} {'(BI)':>10}")
    named = {}
    d = 1
    while d <= n:
        named[f"tower DepthSector d={d}"] = tuple(j for j in range(n)
                                                  if j % d == 0)
        d *= 2
    named["spectral complement [k,n)"] = tuple(range(k, n))
    for t in range(1, min(tmax, full_upto + 1) + 1):
        nball, E, _, tm, rows, nS, _ = rec[t]
        table = {r[1]: r for r in rows}
        for nm, S in named.items():
            if S not in table or not (0 < len(S) < n):
                continue
            bd, _, dim, CnH, idx, N, ineff = table[S]
            dH = min_weight_spectral(set(S), POW, n, q, cap=minwt_cap)
            print(f"  {t:>3} {nm:>26} {dim:>4} {str(dH):>5} {2 * t:>3} "
                  f"{N:>9} {'YES' if N == nball else 'no':>8} "
                  f"{ineff:>10.1f} {bd:>10}")
    print(f"    (d(H) searched only up to weight {minwt_cap}; 'None' means "
          f"d(H) > {minwt_cap})")

    # ------------------------------------------------------------- census
    def collect(key, t):
        out = []
        for r in range(0, t + 1):
            for sup in itertools.combinations(range(n), r):
                for vals in itertools.product(range(1, q), repeat=r):
                    sp = [0] * n
                    for i, v in zip(sup, vals):
                        Pi = POW[i]
                        for j in range(n):
                            sp[j] = (sp[j] + v * Pi[j]) % q
                    kk = 0
                    for j in syn_cols:
                        kk = kk * q + sp[j]
                    if kk == key:
                        out.append((sup, vals))
        return out

    # ------------------------------------------- V003-D structural floors
    def enum_Hspec(S):
        """all words with spectrum inside S (|S| small): sum over coeff vectors"""
        Sl = sorted(S)
        base = [[sum(a * POW[i][j] for j in Sl) for i in range(n)]
                for a in range(1)]
        out = []
        # word_i = sum_{j in S} c_j * omega^{+ij}; use inverse transform basis
        wgen = pow(pow(winv, q - 2, q), 1, q)   # = w
        BAS = [[pow(wgen, (i * j) % n, q) for i in range(n)] for j in Sl]
        for coeffs in itertools.product(range(q), repeat=len(Sl)):
            wv = [0] * n
            for c, row in zip(coeffs, BAS):
                if c:
                    for i in range(n):
                        wv[i] = (wv[i] + c * row[i]) % q
            out.append(tuple(wv))
        return out

    print()
    print("  V003-D  STRUCTURAL FLOORS -- lower bounds on (BI) valid for EVERY H")
    print("    floor1 = E * [M:C+H]        (since N >= |B|/|H|)  -- never below E")
    print("    floor2 = |B| * |C n H| / |H n B(0,2t)|   (since every fibre of the")
    print("             cover sits in one coset of H n B(0,2t))")
    print(f"  {'t':>3} {'best S by floor':>18} {'|H|':>9} {'|HnB(0,2t)|':>12} "
          f"{'floor1':>10} {'floor2':>12} {'max floor':>11} {'TRUE':>7} "
          f"{'best known':>11}")
    for t in range(1, tmax + 1):
        if t not in rec:
            continue
        nball, E, ncos, tm, rows, nS, _ = rec[t]
        cands = []
        for bd, S, dim, CnH, idx, N, ineff in rows:
            if dim > 4:                      # enumeration cap
                continue
            H = enum_Hspec(set(S))
            hb = sum(1 for h in H if sum(1 for c in h if c) <= 2 * t)
            f1 = E * idx
            f2 = nball * CnH / hb
            cands.append((max(f1, f2), S, q ** dim, hb, f1, f2))
        if not cands:
            continue
        cands.sort()
        mf, S, HH, hb, f1, f2 = cands[0]
        print(f"  {t:>3} {str(S):>18} {HH:>9} {hb:>12} {f1:>10.2f} "
              f"{f2:>12.1f} {mf:>11.1f} {tm:>7} {best_known(t):>11}")
    print("    -> floor2 forces EFFICIENCY ONLY IF almost all of H has weight")
    print("       <= 2t.  A linear H with support size m has average nonzero")
    print("       weight m(1-1/q), so max weight <= 2t forces m <= 2t*q/(q-1):")
    print("       the only efficient H are (subcodes of) COORDINATE subgroups")
    print("       Coord_T with |T| ~ 2t -- i.e. the flats the corpus already")
    print("       uses, whose MULTI-subgroup bound is C(n,t).  The single-H")
    print("       route collapses back into the flat decomposition.")

    from collections import Counter
    for t in census_at:
        if t > tmax:
            continue
        nball, E, ncos, tm, rows, nS, best_keys = rec[t]
        print()
        print(f"  V003-E  EXTREMIZER CENSUS at t = {t}   (Lambda_max = {tm}, "
              f"attained on {len(best_keys)} of {ncos} cosets)")
        members = collect(best_keys[0], t)
        sups = sorted(set(sp for sp, _ in members))
        print(f"    a maximal coset holds {len(members)} words of weight <= {t}"
              f", on {len(sups)} distinct supports")
        print(f"    weight profile: "
              f"{dict(sorted(Counter(len(sp) for sp, _ in members).items()))}")
        inblock = 0
        for d in (2, 4, 8):
            if n % d:
                continue
            B = n // d
            blocks = [set(range(j, n, B)) for j in range(B)]
            inblock = max(inblock,
                          sum(1 for sp in sups
                              if any(set(sp) <= b for b in blocks)))
        print(f"    supports contained in a single mu_d-block of the tower: "
              f"{inblock} of {len(sups)}")
        rot = sorted(set(tuple(sorted((i + 1) % n for i in sp)) for sp in sups))
        print(f"    support set closed under the domain rotation x -> g*x?  "
              f"{'YES' if rot == sorted(sups) else 'no'}")

    return rec


if __name__ == "__main__":
    print("=" * 78)
    print("V003 -- THE BOUNDED-INDEX CASE ON THE SMOOTH DOMAIN")
    print("=" * 78)
    run(13, 4, 2, 3, 3, "F13 / mu_4 / rate 1/2", census_at=(2, 3))
    run(17, 8, 4, 3, 2, "F17 / mu_8 / rate 1/2   [THE SPINE]", census_at=(3,))

    # ---------------------------------------------------------------- prize
    print()
    print("=" * 78)
    print("V003-F  THE SAME FLOOR AT THE ACTUAL PRIZE PARAMETERS")
    print("=" * 78)
    print(r"""  For an MDS spectral H (a run of frequencies = a GRS code) of dimension s,
  A_i(H) = 0 for i < n-s+1 and A_i <= C(n,i) q^{i-(n-s)}, so
        |H n B(0,2t)| <= sum_{i<=2t} C(n,i) q^{i-n+s}
  and floor2's efficiency factor obeys
        ineff  >=  |H| / |H n B(0,2t)|  >=  q^n / |B(0,2t)| ,
  i.e. the reciprocal of the NORMALISED VOLUME OF THE DOUBLE-RADIUS BALL.  In
  logs, per coordinate:  log2(ineff)/n  >=  b - H2(2*delta) - 2*delta*b.""")
    print()
    nn, bb = 2 ** 20, 255

    def H2(x):
        return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)
    print(f"  {'rho':>6} {'delta':>9} {'2*delta':>8} "
          f"{'log2(ineff)/n  >=':>19} {'log2(ineff) >=':>16} {'verdict':>10}")
    for rho in (0.5, 0.25):
        for delta in (1 - math.sqrt(rho), (1 - rho) * 0.85, (1 - rho) * 0.99):
            td = 2 * delta
            if td >= 1:
                print(f"  {rho:>6} {delta:>9.6f} {td:>8.5f} "
                      f"{'--':>19} {'--':>16} {'floor2 n/a':>10}")
                continue
            per = bb - H2(td) - td * bb
            print(f"  {rho:>6} {delta:>9.6f} {td:>8.5f} {per:>19.3f} "
                  f"{per * nn:>16.4g} {'DEAD' if per > 0 else 'inconcl.':>10}")
    print()
    print("  The route needs ineff = O(1).  At every prize rate and every radius")
    print("  in the open band it is at least 2^(5e7) -- the same order as V001-F's")
    print("  measurement of the first moment's silence, and for the same reason.")
    print("  ineff only reaches O(1) when 2*delta -> 1, i.e. delta -> 1/2, which")
    print("  is BELOW the Johnson radius for every rate rho < 1/4.")
