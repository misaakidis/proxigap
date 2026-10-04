#!/usr/bin/env python3
"""o026ga -- rigidity at every rung of the fold induction (rigidity lane, notes/lanes/drafts/DRAFT_refl4_rigidity_20261004.md).

Claims encoded (tags as in the note):
  R2.1 [P]  the merge rule telescopes exactly:  Phi(C) - Phi(C with r-1 pairs merged) = sum of the non-explicit terms; the explicit
            term has valuation V_S = sum_{pairs in S} M + 20 + 8(r-1) for the five-point subset S kept (checked as v(Phi_5(S)) law).
  R2.3 [T]  L14.2 (Lucas note) fails as stated: for [1,5,9,13,17] at horizon 32 the oriented first-order bound for the pair (1,9) kept at 1
            is 92 while v(Phi) = 84.
  R3.2 [T]  R~_5 := Phi_5 / prod (sigma_a + sigma_b) has valuation exactly 20 (ten +2's) at admissible, singly antipodal and double-wall five-point
            configurations at the rungs 8, 16, 32, 64 (dual-number wall coefficients), whenever the coefficient is not identically zero.
  R4.1 [P]/[T]  at a degenerate rung (q in {1,3}) with a unique minimum among the live explicit terms, e_m = k_0 = (5-q)/2 and
            v_m(Q) = min + 8(r-1) exactly; with a tie, e_m = k_0 and v_m(Q) >= min (rungs >= 16; strict on the whole census, equality
            occurs: a nine-point configuration at rung 16 in the random sample below); with every term dead, e_m > k_0.
  R4.2 [T]  exact-zero law: q_m >= 5  ==>  e_m = 0.
  R4.4 [P]  parity rule for ties (residue field F_2): with j minimal live terms, v_m(Q) = min + 8(r-1) iff j is odd (rungs >= 16).
  R5   [T]  five-point bounds min_S V_S <= v <= max_S V_S at every non-degenerate rung below the horizon, and at the horizon for every
            configuration except the two near-certificates at 64 (v = 212, 196 > 188).
  R6.1 [P]  the wall value R~_5(s1, -s1, f) specialised at k = (101; 37, 61, 89): 74 terms, coefficients {+-1: 29, +-2: 7, +-3: 1}, invariant
            under sigma_1 -> -sigma_1, not under a free point's sign flip.
  R5.1 [T]  on the lifts of the failing fold {1,17,33,49,5,37,9} at 64:  v > max_S V_S = 188  iff  v != w_0  (16 of the 128 lifts here;
            all 128 in the scratch run fold.py: 64 and 64).
Runs: the six configurations of the drafts at 64, a 1-in-8 subsample of the full 32-census (n1 = 7) and 1-in-16 (n1 = 5), 20 random
configurations at 64 (n1 = 7) and 8 (n1 = 9).  Runtime about 2 minutes.  The full census numbers quoted in the note come from the
scratch runs census.py census32 {5,7} and census.py sample ... (notes/o026_scripts/refl4_rigidity_20261004/*.json), not re-run here.
"""
import sys, os, itertools, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'notes', 'o026_scripts', 'refl4_rigidity_20261004'))
from rigid import (phi, val_rung, exact_order_and_cofactor, rung_data, leading_prediction, M, mn, vA_first, vA_second,
                   wall_coefficient, phi_signed)
from collections import Counter
from r5spec import R5wall

def V_S(ks, m, S):
    r = (len(ks) - 3) // 2
    return sum(mn(M(ks[a], ks[b]), m) + 2 for a, b in itertools.combinations(S, 2)) + 8 * (r - 1)
def five_bounds(ks, m, idxs):
    vals = [V_S(ks, m, S) for S in itertools.combinations(idxs, 5)]
    return min(vals), max(vals)
def klein(k, n): return min(k % n, (-k) % n)

def check_configuration(ks, n, stats, near_certificates):
    f = phi(ks); r = (len(ks) - 3) // 2
    m = 8
    while m <= n:
        rd = rung_data(ks, m); e, Q = exact_order_and_cofactor(f, m); vQ = val_rung(Q, m)
        if rd['q'] in (1, 3):
            k0, cands, pred, unique = leading_prediction(ks, m, rd)
            if pred is None:
                assert e > k0, (ks, m, e, k0); stats['dead'] += 1
            elif unique:
                assert e == k0 and vQ == pred, (ks, m, e, k0, vQ, pred); stats['unique'] += 1
            else:
                live = [c for c in cands if c is not None]; j = live.count(min(live))
                if m >= 16: assert e == k0 and (vQ == pred) == (j % 2 == 1), (ks, m, e, k0, vQ, pred, j)
                stats['tie'] += 1; stats['tie, odd'] += (j % 2 == 1)
        else:
            assert e == 0, (ks, m, e)
            lo, hi = five_bounds(ks, m, rd['free'] if m < n else list(range(len(ks))))
            v = vQ
            assert v >= lo, (ks, m, v, lo)
            if m < n or tuple(ks) not in near_certificates:
                assert v <= hi, (ks, m, v, hi)
            else:
                assert v > hi, (ks, m, v, hi); stats['near'] += 1
            stats['nondeg'] += 1
        m *= 2
    return val_rung(f, n)

def main():
    stats = Counter()
    # --- R3.2: R~_5 at antipodal and double-wall configurations
    rng = random.Random(1)
    for m in (8, 16, 32, 64):
        labels = list(range(1, 2 * m, 4)); seen = 0
        for _ in range(12):
            ks = [rng.choice(labels) for _ in range(5)]
            if all((ks[a] - ks[b]) % (2 * m) != m for a, b in itertools.combinations((0, 2, 3, 4), 2)):
                D = wall_coefficient([(ks[0], 1), (ks[0], -1), (ks[2], 1), (ks[3], 1), (ks[4], 1)], [1]); vD = val_rung(D, m)
                pred = vA_first(ks, m, 0, [2, 3, 4])
                if pred is not None:
                    assert vD == 2 + pred, (m, ks, vD, pred); seen += 1
            if all((ks[a] - ks[b]) % (2 * m) != m for a, b in itertools.combinations((0, 2, 4), 2)):
                D = wall_coefficient([(ks[0], 1), (ks[0], -1), (ks[2], 1), (ks[2], -1), (ks[4], 1)], [1, 3]); vD = val_rung(D, m)
                pred = vA_second(ks, m, 0, 2, 4)
                if pred is not None:
                    assert vD == 4 + pred, (m, ks, vD, pred); seen += 1
        stats['R5 rung %d' % m] = seen
    # --- R6.1: the wall value of R~_5 by specialisation
    R0 = R5wall(101, 1, (37, 61, 89))
    assert len(R0) == 74 and dict(Counter(abs(c) for c in R0.values())) == {1: 58, 2: 14, 3: 2}, (len(R0), Counter(R0.values()))
    assert R5wall(101, -1, (37, 61, 89)) == R0 and R5wall(101, 1, (37, 61, 89), (-1, 1, 1)) != R0
    stats['R5 wall'] = 1
    # --- R2.3: the L14.2 counterexample
    ks = [1, 5, 9, 13, 17]; n = 32
    v = val_rung(phi(ks), n); assert v == 84 == sum(M(a, b) for a, b in itertools.combinations(ks, 2)) + 20
    bound = M(1, 9) + 2 * (M(5, 1) + M(13, 1) + M(17, 1)) + (M(5, 13) + M(5, 17) + M(13, 17)) + 20
    assert bound == 92 > v
    # --- the drafts' six configurations at 64 and the two near-certificates
    near = {(-63, -59, -55, -47, -31, -27, 49), (-63, -59, -55, -31, -27, -15, 17)}
    fixed = [[1, 5, 9, 13, 17, 21, 25], [1, 33, 5, 9, 13, 21, 25], [45, 61, 29, 9, 33, -23, -63],
             [-63, -59, -55, -47, -31, -27, 49], [-63, -59, -55, -31, -27, -15, 17], [33, -19, 21, 49, 57, 41, -3]]
    vals = [check_configuration(c, 64, stats, near) for c in fixed]
    assert vals[3] == 212 and vals[4] == 196 and vals[0] == 108
    assert stats['near'] == 2
    # --- subsample of the 32-census
    n = 32
    for n1, step, expect_v in ((7, 8, {108}), (5, 16, {84, 92, 100})):
        confs = [c for c in itertools.combinations(range(1, 2 * n, 4), n1) if len({klein(k, n) for k in c}) == n1]
        vs = {check_configuration(list(c), n, stats, near) for c in confs[::step]}
        assert vs <= expect_v, vs
        # horizon 32: v = max_S V_S for every configuration (R5)
        for c in confs[::step]:
            assert val_rung(phi(c), n) == five_bounds(list(c), n, list(range(n1)))[1]
    # --- random configurations at 64
    rng = random.Random(11); labels = list(range(1, 64, 4))
    for n1, N in ((7, 20), (9, 8)):
        for _ in range(N):
            ks = [l + 64 * rng.randint(0, 1) for l in rng.sample(labels, n1)]
            check_configuration(ks, 64, stats, near)
    # --- R5.1: the failing fold, every eighth lift
    base = [1, 17, 33, 49, 5, 37, 9]; dich = Counter()
    for lift in list(itertools.product((0, 1), repeat=7))[::8]:
        ks = [k + 64 * l for k, l in zip(base, lift)]
        f = phi(ks); v = val_rung(f, 64)
        lo = min(f); odd = [e - lo for e, g in f.items() if g % 2]
        w0 = next(j for j in range(max(odd) + 1) if sum(1 for E in odd if E & j == j) % 2)
        hi = five_bounds(ks, 64, list(range(7)))[1]
        assert hi == 188 and ((v > hi) == (v != w0)), (ks, v, w0, hi)
        dich[v != w0] += 1
    assert dich[True] == dich[False] == 8, dich
    stats['fold lifts'] = 16
    print("o026ga OK:", dict(stats))

if __name__ == "__main__":
    main()
