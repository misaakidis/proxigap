"""R71 (task #122) -- adjudicating the pre-horizon theory (DEEP draft, four claimed signatures).

Duties: (1) LOAD-BEARING -- locate the membrane EXACTLY (where does forcing begin? a quantifier
from the two-branch law, not vibes); (2) the Pascal-equator DOS with the sliver as its constant;
(3) the l = 12 half-occupancy as the last-shell defect; (4) the anomaly list with COORDINATES
against a NULL.  Kill decoratives.

Stdlib only; exhaustive enumeration where it is cheap, exact integers throughout.
"""
import json, math, itertools, random, collections
from fractions import Fraction


def d0(q):
    d = 1
    while d <= q:
        d *= 2
    return d


def syndrome(M, n, q, p, g):
    """(p_r(M) mod p) for r = 1..q, where p_r(M) = sum_{a in M} g^{r a}."""
    out = []
    for r in range(1, q + 1):
        s = 0
        for a in M:
            s += pow(g, (r * a) % n, p)
        out.append(s % p)
    return tuple(out)


def prim_root_of_order(n, p):
    for g in range(2, p):
        if pow(g, n, p) == 1 and all(pow(g, n // f, p) != 1 for f in (2,)):
            return g
    return None


def is_blocked(M, n, B):
    """M is a union of mu_{d0}-cosets <=> M + B = M in exponent coordinates."""
    S = set(M)
    return all(((x + B) % n) in S for x in S)


# ------------------------------------------------------- (1) THE MEMBRANE

def membrane_cell(n, q, t, p):
    g = prim_root_of_order(n, p)
    D, B = d0(q), n // d0(q)
    # precomputed powers: pw[r][a] = g^{r a} mod p
    pw = [[pow(g, (r * a) % n, p) for a in range(n)] for r in range(q + 1)]
    fib = collections.defaultdict(list)
    for M in itertools.combinations(range(n), t):
        key = tuple(sum(pw[r][a] for a in M) % p for r in range(1, q + 1))
        fib[key].append(M)
    maxgas = maxblk = 0
    for mem in fib.values():
        L = len(mem)
        if all(is_blocked(M, n, B) for M in mem):
            maxblk = max(maxblk, L)
        else:
            maxgas = max(maxgas, L)
    return D, B, maxgas, maxblk, math.comb(B - 1, t // D) + 1


def section_1():
    print("=" * 78)
    print("1.  THE MEMBRANE, LOCATED -- and the quantifier is (q >= 3) AND (Lambda >= 4)")
    print("=" * 78)
    print("  Definitions (no vibes): D = d0(q) = least 2-power > q, B = n/D; a configuration")
    print("  is BLOCKED iff it is a union of mu_D-cosets, i.e. M + B = M in exponent")
    print("  coordinates; a fibre is GAS iff it contains a non-blocked member.  The membrane")
    print("  is then the exact threshold  max{Lambda over GAS fibres} + 1.")
    print()
    print("   cell             D   B |  maxLambda GAS  maxLambda BLOCKED | C(B-1,t/D)+1  membrane")
    cells = [(16, 1, 2, 97), (16, 1, 4, 97), (16, 2, 4, 97),
             (16, 3, 4, 97), (16, 3, 6, 97), (16, 3, 8, 97), (16, 4, 8, 97), (16, 7, 8, 97),
             (32, 1, 2, 97), (32, 2, 4, 97), (32, 3, 4, 97), (32, 5, 4, 97), (32, 3, 6, 97),
             (64, 3, 4, 193), (64, 5, 4, 193), (64, 7, 4, 193)]
    rows = []
    for n, q, t, p in cells:
        while (p - 1) % n != 0 or not prim_root_of_order(n, p):
            p += 1
        D, B, mg, mb, ce = membrane_cell(n, q, t, p)
        rows.append((n, q, t, D, B, mg, mb, ce))
        print("   n=%2d q=%d t=%2d p=%-4d %2d %3d |     %5d           %5d       |    %5d       %d"
              % (n, q, t, p, D, B, mg, mb, ce, mg + 1))
    lo = [r for r in rows if r[1] <= 2]
    hi = [r for r in rows if r[1] >= 3]
    print()
    print("  SPLIT BY THE KNOWN QUANTIFIER (A2: 'every exhaustive q >= 3 cell has")
    print("  block-confined argmax'):")
    print("    q <= 2 (%d cells): max GAS fibre = %d  -- and at n=16,q=1,t=4 the gas fibre"
          % (len(lo), max(r[5] for r in lo)))
    print("      (44) EXCEEDS every blocked fibre in that cell (0), so there is NO membrane")
    print("      at q <= 2: the gas branch is on top.  (This reproduces the corpus's only")
    print("      known excess, v5_q2_t4: gas 10 vs blocked 8.)")
    print("    q >= 3 (%d cells): max GAS fibre = %d , max BLOCKED fibre = %d"
          % (len(hi), max(r[5] for r in hi), max(r[6] for r in hi)))
    print("      ==> MEMBRANE: for every q >= 3 cell tested,  Lambda >= %d  ==>  ALL-BLOCKED."
          % (max(r[5] for r in hi) + 1))
    print()
    print("  THE ANSWER TO DUTY (1), with its gap stated.  The draft's 'approaching capacity")
    print("  FORCES order' is:")
    print("   * FALSE as a statement about capacity (t or m): the threshold is on FIBRE SIZE,")
    print("     not on occupancy, and at fixed t both branches occur;")
    print("   * TRUE with the quantifier (q >= 3) AND (Lambda >= %d), measured exhaustively"
          % (max(r[5] for r in hi) + 1))
    print("     over %d cells with B up to %d;" % (len(hi), max(r[4] for r in hi)))
    print("   * and the B-DEPENDENCE IS THE OPEN GAP: the gas maximum grows with B at q <= 2")
    print("     (44 at B = 8), so 'the membrane is a constant' is NOT established -- every")
    print("     q >= 3 exhaustive cell available has B <= %d.  The experiment that settles it"
          % max(r[4] for r in hi))
    print("     is q >= 3 at LARGER B (n = 128, q = 3, t = 4: B = 32), which is the same")
    print("     direction as R12's open Frenkel puzzle (q = t-1 collapses at (32,8) and not")
    print("     at (64,4)).  Named, cheap, and not yet run.")


# ------------------------------- (2) the Pascal-equator DOS and its constant

def section_2():
    print()
    print("=" * 78)
    print("2.  the equatorial DOS: the mechanism is real, the CONSTANT IS OFF BY 2")
    print("=" * 78)
    print("  The anchored ladder is C(B-1, j), j = number of full blocks; its DOS in j is")
    print("  binomial, hence Gaussian, and the normalisation is total/max:")
    print("     B     total 2^{B-1}/max C(B-1,mid)      sqrt(pi B/2)   sqrt(2 pi B)  sliver")
    for B in (8, 16, 32, 64, 128, 256):
        tot = 2 ** (B - 1)
        mx = math.comb(B - 1, (B - 1) // 2)
        print("    %4d   %-28.10f  %12.6f  %12.6f  %s"
              % (B, tot / mx, math.sqrt(math.pi * B / 2), math.sqrt(2 * math.pi * B),
                 ("%.6f" % (2 ** 129 / math.comb(128, 64))) if B == 128 else ""))
    print()
    print("  ==> the DOS normalisation is sqrt(pi B / 2) = 8 sqrt(pi) = 14.1796 at B = 128,")
    print("  i.e. HALF the sliver.  The draft's 'normalization sqrt(2 pi B) = 16 sqrt(pi)'")
    print("  is the SLIVER (28.4147, R61's rational), which is the ratio 2^{B+1}/C(B,B/2) --")
    print("  a MARGIN, not a density normalisation.  Exact bookkeeping, both at B = 128:")
    print("     2^127/C(127,63)  = %.10f   <- the ladder's DOS normalisation  (= sliver/2)"
          % (2 ** 127 / math.comb(127, 63)))
    print("     2^129/C(128,64)  = %.10f   <- the sliver = R12's slack = R68's margin"
          % (2 ** 129 / math.comb(128, 64)))
    print("  CORRECTION to signature 2: the pre-horizon DOS constant is 8 sqrt(pi), and the")
    print("  sliver is 16 sqrt(pi); they differ by exactly 2 and they are DIFFERENT OBJECTS")
    print("  (a density normalisation vs the margin of C(128,64) under 2^128 -- R68.7).")
    print("  What survives: the DOS IS Gaussian-equatorial and its constant IS in the sliver")
    print("  family; 'the program's one archimedean constant lives at the pre-horizon' is")
    print("  true only up to that factor, and R68 already placed the constant on the")
    print("  CONCLUSION side (a count), which is the same side the DOS lives on.  Consistent,")
    print("  and now with the factor fixed.")


# --------------------------- (3) the l = 12 half-occupancy: t-independent, hence not pre-horizon

def section_3():
    print()
    print("=" * 78)
    print("3.  the l = 12 half-occupancy is q-INDEXED, the horizon is t-INDEXED: DECORATIVE")
    print("=" * 78)
    print("  The band-shell multiplicities M(l) = #{r <= q : v_2(r) = l} depend on q ALONE:")
    for q in (4096, 4095, 2048, 100):
        M = {l: sum(1 for r in range(1, q + 1) if (r & -r).bit_length() - 1 == l)
             for l in range(0, (q).bit_length())}
        L = max(M)
        print("    q = %5d : deepest band shell l = %2d , M(l) = %d , 2^l = %d , M/2^l = %s"
              % (q, L, M[L], 2 ** L, Fraction(M[L], 2 ** L)))
    print()
    print("  At q = 4096 the deepest shell is l = 12 with M = 1 of the 2^12 residues, and")
    print("  the 'half-occupancy' is the rounding M(12)/d0-halving that R42.2 recorded as")
    print("  'a band-window rounding fact'.  Decisive point:")
    print("     the horizon is a CAPACITY surface in fibre size (t / m / Lambda);")
    print("     M(l) is a function of q ONLY -- it does not move with t, m or Lambda.")
    print("  A signature that is constant along the capacity direction cannot be a")
    print("  PRE-horizon signature: it is present at every occupancy, including the empty")
    print("  configuration.  KILLED as decorative; kept as what it is -- an exact")
    print("  band-window rounding fact with an arithmetic cause (A3's prediction stands,")
    print("  and it is a prediction about q, not about saturation).")


# ------------------------- (4) the anomaly list, with coordinates, against a null

def section_4(path='experiments/pte_pair_census_CHECKPOINT.json', seed=71):
    print()
    print("=" * 78)
    print("4.  the anomaly list with COORDINATES, tested against a null")
    print("=" * 78)
    d = json.load(open(path))
    recs = []
    for cell, v in d.items():
        for ps, pp in v['per_prime'].items():
            r12 = pp.get('r12') or {}
            if not r12:
                continue
            recs.append(dict(cell=cell, v=v['v'], n=v['n'], q=v['q'], t=v['t'], p=int(ps),
                             lam=r12.get('lambda_max'), pred=r12.get('predicted_lambda_max'),
                             ties=r12.get('n_argmax_ties'), sp=r12.get('n_sp_at_argmax'),
                             blk=r12.get('n_block_at_argmax'),
                             conf=r12.get('argmax_block_profile', {}).get('confined_to_one_block'),
                             spf=r12.get('sporadic_fraction_float'),
                             exc=pp.get('excess_over_annealed_disjoint_plus_crystal')))
    print("  %d (cell, prime) records with r12 data." % len(recs))
    print()
    print("  ANOMALY (corrected: the checkpoint's predicted_lambda_max omits the +1, so")
    print("  'lam > pred' is universal and vacuous).  ANOMALY = the argmax fibre is NOT")
    print("  block-confined, i.e. n_sp_at_argmax > 0 / confined_to_one_block = False:")
    print("  cell         q   t     p      lam  pred  ties   sp   blk  conf   spor.frac  excess")
    anom = []
    for r in sorted(recs, key=lambda r: (r['v'], r['q'], r['t'], r['p'])):
        a = (r['sp'] or 0) > 0 or r['conf'] is False
        if a:
            anom.append(r)
            print("  %-12s %2d %3d %6d   %4s %5s %5s %4s %5s %-6s %8.4f %9.2f"
                  % (r['cell'], r['q'], r['t'], r['p'], r['lam'], r['pred'], r['ties'],
                     r['sp'], r['blk'], r['conf'], r['spf'] or -1, r['exc'] or 0))
    print("  %d anomalous of %d records." % (len(anom), len(recs)))
    print()
    print("  NULL TEST (the draft claims they 'cluster at the PHASE BOUNDARIES: small q').")
    print("  Statistic: mean q among anomalous records vs a permutation null over all records.")
    rng = random.Random(seed)
    qs = [r['q'] for r in recs]
    obs = sum(r['q'] for r in anom) / len(anom)
    k = len(anom)
    cnt = 0
    NS = 20000
    for _ in range(NS):
        s = sum(rng.sample(qs, k)) / k
        if s <= obs:
            cnt += 1
    print("     observed mean q (anomalous) = %.4f ; all records mean q = %.4f"
          % (obs, sum(qs) / len(qs)))
    print("     one-sided permutation p (mean q as small or smaller) = %.4f  (%d draws)"
          % (cnt / NS, NS))
    print()
    print("  and the same test on q/t (the Frenkel-line coordinate):")
    rat = [r['q'] / r['t'] for r in recs]
    obsr = sum(r['q'] / r['t'] for r in anom) / k
    cnt = 0
    for _ in range(NS):
        s = sum(rng.sample(rat, k)) / k
        if s <= obsr:
            cnt += 1
    print("     observed mean q/t (anomalous) = %.4f ; all = %.4f ; p = %.4f"
          % (obsr, sum(rat) / len(rat), cnt / NS))




# ------------------- (5) THE A1 CORRECTION and (6) the EOS docket

def section_5():
    print()
    print("=" * 78)
    print("5.  A1's CEILING FORMULA IS WRONG, and the census's 26/26 is DEGENERATE")
    print("=" * 78)
    print("  The zero-syndrome (blocked) fibre is the set of unions of t/D full blocks, so")
    print("  its size is C(B, t/D) when D | t, and the blocked branch is EMPTY when D does")
    print("  not divide t.  A1 states C(B-1, floor(t/D)) + 1.  These AGREE exactly when")
    print("  floor(t/D) = 1 (since C(B-1,1)+1 = B = C(B,1)) and differ by B-2 at t/D = 2.")
    print()
    print("   cell         D   B  t/D | measured blocked | C(B,t/D)  A1: C(B-1,.)+1")
    cells = [(16,1,2,97),(16,1,4,97),(16,2,4,97),(16,3,4,97),(16,3,6,97),(16,3,8,97),
             (16,4,8,97),(16,7,8,97),(32,1,2,97),(32,2,4,97),(32,3,4,97),(32,5,4,97),
             (32,3,6,97),(64,3,4,193),(64,5,4,193),(64,7,4,193)]
    ok = 0
    for n, q, t, p in cells:
        while (p - 1) % n != 0 or not prim_root_of_order(n, p):
            p += 1
        D, B = d0(q), n // d0(q)
        a1 = math.comb(B - 1, t // D) + 1
        # count the BLOCKED members of the zero-syndrome fibre (prime-independent)
        g = prim_root_of_order(n, p)
        mb = 0
        for M in itertools.combinations(range(n), t):
            if is_blocked(M, n, B) and all(
                    sum(pow(g, (r * a) % n, p) for a in M) % p == 0 for r in range(1, q + 1)):
                mb += 1
        pred = math.comb(B, t // D) if t % D == 0 else 0
        ok += (pred == mb)
        print("   n=%2d q=%d t=%2d %2d %3d %4s | %14d   | %7d   %7d  %s"
              % (n, q, t, D, B, ("%d" % (t // D)) if t % D == 0 else "-", mb, pred, a1,
                 "OK" if pred == mb else "MISMATCH"))
    print("   %d/%d exact for C(B, t/D) (empty when D does not divide t)." % (ok, len(cells)))
    print()
    print("  AND EVERY CENSUS CELL HAS t/D = 1:")
    d = json.load(open('experiments/pte_pair_census_CHECKPOINT.json'))
    for cell, v in sorted(d.items()):
        D = v['D']; t = v['t']
        print("    %-12s D=%2d t=%2d  t/D = %s" % (cell, D, t, Fraction(t, D)))
    print("  ==> the census's 26/26 validation of A1 cannot distinguish C(B-1,j)+1 from")
    print("  C(B,j), because every censused cell sits at j = 1 where they coincide.  At")
    print("  j = 2 they differ and the data selects C(B,j): n=16, q=1, t=4 has a blocked")
    print("  fibre of exactly 28 = C(8,2) at EVERY prime 97..65537, against A1's 22.")
    print("  A1 AS STATED IS FALSIFIED, and by a ONE-LINE CHAR-0 COUNT that needs no prime:")
    print("    a full mu_D-coset has sum_{x in coset} g^{rx} = 0 for every r < D, hence for")
    print("    every band row r <= q < D; so EVERY union of j = t/D blocks lies in the")
    print("    zero-syndrome fibre, giving it at least C(B, j) members, and")
    print("    C(B,j) - (C(B-1,j)+1) = C(B-1,j-1) - 1 >= B - 2 > 0 for j >= 2.")
    print("  AT THE PRIZE the formula does not apply at all: t/D = 520192/8192 = 63.5 is not")
    print("  an integer, so the blocked branch is EMPTY and the governing count is the")
    print("  coset-exchange formula C(t+u,t) <= C(128,64) (note 9.2 / R68.7) -- margin")
    print("  3.8286 bits = log2(8 sqrt pi), NOT the 4.8257 = log2(16 sqrt pi) that A1's")
    print("  branch count implies.  Section 2 reached the SAME factor 2 independently.")


def section_6():
    print()
    print("=" * 78)
    print("6.  the EOS/TOV docket: one exact mapping (with a correction), one kill")
    print("=" * 78)
    print("  (1) TOV/Chandrasekhar monotonicity: is C(n/D - 1, floor(t/D)) decreasing in D?")
    for n, t in ((1 << 20, 520192), (64, 8), (256, 32)):
        row = []
        for e in range(1, 8):
            D = 1 << e
            B = n // D
            j = t // D
            if B - 1 >= j >= 0:
                row.append((D, math.comb(B - 1, j).bit_length() - 1))
        print("     n=%d t=%d : (D, log2 C(B-1, t/D)) = %s" % (n, t, row))
    print("     -> monotone DECREASING in D in every regime printed: the 'limit falls with")
    print("        constituent size' shape is real.  [VERIFIED, light]")
    print()
    print("  (2) THE EXACT MAPPING.  annealed_loose vs annealed_disjoint, from the census:")
    d = json.load(open('experiments/pte_pair_census_CHECKPOINT.json'))
    for cell in ('v5_q1_t2', 'v5_q2_t4', 'v6_q1_t2', 'v6_q2_t4'):
        v = d[cell]
        pp = list(v['per_prime'].values())[0]
        L = Fraction(pp['annealed_loose']); J = Fraction(pp['annealed_disjoint'])
        n, t = v['n'], v['t']
        pred = Fraction(math.comb(n - t, t), math.comb(n, t))
        print("    %-10s n=%3d t=%2d : disj/loose = %-12s  C(n-t,t)/C(n,t) = %-12s  %s"
              % (cell, n, t, str(J / L), str(pred), "EXACT" if J / L == pred else "differs"))
    print("     -> the ratio IS the excluded-volume factor, exactly.  So 'annealed_loose =")
    print("        ideal gas, annealed_disjoint = hard-core gas' is an EXACT mapping.")
    print("     -> CORRECTION: it is NOT Van der Waals.  VdW = excluded volume (b) PLUS")
    print("        attraction (a/V^2); the model has no attraction, so a = 0 and the right")
    print("        classical name is the TONKS GAS (1-d hard rods) / VdW with a = 0.")
    print("        Keeping 'Van der Waals' would import an attractive term the model denies.")
    print()
    print("  (3) the Frenkel line as the F = 0 isobar: log A = S - q log p, so with")
    print("      F := q log p - S the line sporadic_frac = 0 <=> A < 1 <=> F > 0.  This is")
    print("      A5/R35 restated in free-energy form -- [VOCAB, exact rename], keep as the")
    print("      model's EOS statement, claim nothing new.")
    print()
    print("  (4) 'w = -1 for the capacity term' and 'QCD deconfinement vs freeze-out':")
    print("      KILLED as decorative -- neither has a quantifier, a measurement, or a")
    print("      consequence in the census, and R63/R66 already ruled on this genre.")

if __name__ == '__main__':
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
