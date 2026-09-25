#!/usr/bin/env python3
r"""O026dq -- THE TWIST-PHASE SELECTION RULE, (Dark) RETRACTED, AND WHAT THE SURVEY SETTLED: the pinned stratum exists iff
the twist phase is congruent to the folded exponent mod M; the corpus's rung-5 line is the unlucky residue; second-prime
differences are gamma collisions only; random lines carry nothing   [P] + [T] + [X].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 57.  Runtime ~2 min (six engine runs at (32,16,5)).
Survey facts are asserted from the run "experiments/o026_survey_lines.py, results data/o026_survey_20260925.jsonl" (651
lines at the time of writing); the file is re-checked when present.

 (a) [P] THE RULE.  With s^w = e_0 + zeta^j e_{m'} the top row of the pinned stratum (deg K = 2M-2, deg G = m'-1, G monic)
     reads zeta^{e'} G_0 = zeta^j, i.e. G_0 = zeta^{j-e'}.  G_0 = +- prod of the m'-1 clique base points, a point of the
     horizon polygon mu_{n/M} up to sign, so the stratum is non-empty only if  j = e' (mod M)  (n/M even).  The rung-3 line
     (j = m' = 7, e' = 1) satisfies it mod 2 -- hence its (6,2) stratum; the corpus's rung-5 line (j = m' = 3, e' = 14)
     violates it mod 4 -- hence only the (3,2) stratum of section 50.3.
 (b) [T] (32,16,5), carrier {0,1,2}: e = 1 (e' = 2): j = 2, 6 give the (2,6) stratum with 27225, 82061 certificates
     (G_0 = zeta^(j-e') on every one), total 27838, 82871; j = 3, 4 give none (613, 567).  e = 7 (e' = 14): j = 14 -> 27838,
     j = 15 -> 613.  The number of bad gammas barely moves (31-46): gamma depends on G alone, and the pinned G's are few.
 (c) [X] (Dark) of section 49.4 ("off the clique family every certificate has a dark phase") is FALSE: the pinned strata
     -- (6,2) at rung 3 (pattern '76') and (2,6) at rung 5 (pattern 'LLLL') -- have every phase live.  What holds is the
     degree rule of section 56.3.
 (d) [T] SUB-PERIOD STRATA.  For j = 6 (e' = 2) there are also 188 + 9 certificates with no full mu_4-coset: six antipodal
     pairs plus a defect of one or two points (period 2 inside the period-4 line), phase pattern 'LHLL' (phase 1 hidden,
     not dark), gamma multiplicity 23.  Their pin involves the period-2 base and is not written here.
 (e) [T] SURVEY: of 24 lines run at both primes 1179649 and 268435649, all 24 have identical certificate counts and strata;
     16 have identical #Bad and 8 have FEWER distinct gammas at the smaller prime -- gamma collisions, never a change of the
     certificate set.  All 60 random general lines (no carrier) have 0 certificates.  No H1/H3/H4 violation on any line with
     the standard twist phase j = m' (the survey's checks used zeta^{m'} for the twist phase; on the open-ended random lines
     with j != m' its flags are artefacts, corrected in the script for future runs).

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, json, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import poly_from_roots, Q
from o026dj_octave_induction import polymul

def run(n, N, a, M, roots, e, j):
    D = n - N; Dp = D // M; mp = Dp - 1; g = ns.order_n_elt(n, Q); step = n // M
    fW = [ns.add(x_, ns.mulmono(n, y_, j)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    red = ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), g, Q)
    res, certs = ns.run(n, N, a, Q, [red], dump=True, g=g)
    C = [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]]
    c = poly_from_roots(roots, g); x = pow(g, (M // 2) * e, Q); zj = pow(g, j, Q); strata = Counter(); lab = Counter(); pin_ok = pin_n = 0
    for T, gm in C:
        S = T | set(roots); full = [b for b in range(step) if all((b + step * i) in S for i in range(M))]
        degK = len(S) + len(set(roots) & T) - M * len(full); strata[(len(full), degK)] += 1
        P = polymul(c, poly_from_roots(sorted(T), g)); Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
        l = ''
        for Qp in Qs:
            e0 = Qp[0]; em = Qp[mp] if len(Qp) > mp else 0; lhs = sum(cc * pow(x, i, Q) for i, cc in enumerate(Qp)) % Q
            l += 'D' if not any(Qp) else ('H' if (lhs == 0 and (e0 + zj * em) % Q == 0) else 'L')
        lab[l] += 1
        if degK == 2 * M - 2:
            Gz = [1]
            for b in full: Gz = polymul(Gz, [(-pow(g, M * b, Q)) % Q] + [0] * (M - 1) + [1])
            pin_n += 1; pin_ok += Gz[0] == pow(g, (j - (M // 2) * e) % n, Q)
    return res[0], dict(strata), dict(lab), pin_ok, pin_n

if __name__ == "__main__":
    t0 = time.time(); n, N, a, M, roots = 32, 16, 5, 4, [0, 1, 2]
    want = {(1, 2): (27838, 27225), (1, 6): (82871, 82061), (1, 3): (613, 0), (1, 4): (567, 0), (7, 14): (27838, 27225), (7, 15): (613, 0)}
    for (e, j), (wc, wp) in want.items():
        (nbad, ncert), strata, lab, pin_ok, pin_n = run(n, N, a, M, roots, e, j); ep = (M // 2) * e
        assert ncert == wc and strata.get((2, 6), 0) == wp and pin_ok == pin_n == wp, (e, j, ncert, strata, pin_ok, pin_n)
        assert (wp > 0) == ((j - ep) % M == 0), "(a) the selection rule"
        assert ('LLLL' in lab) == (wp > 0), "(c) the pinned stratum has every phase live"
        if (e, j) == (1, 6): assert strata[(0, 14)] == 188 and strata[(1, 10)] == 9 and lab['LHLL'] == 768, (strata, lab)
        print(f"e={e} (e'={ep}) j={j}, j-e' mod M = {(j - ep) % M}: certs {ncert}, #Bad {nbad}, (2,6) stratum {wp} with G_0 = zeta^(j-e') on all; patterns {lab}  [{time.time()-t0:.0f}s]")
    # (e) the survey facts
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "o026_survey_20260925.jsonl")
    if os.path.exists(f):
        rows = [json.loads(l) for l in open(f)]
        by = {}
        for r in rows: by.setdefault(json.dumps([r['n'], r['N'], r['a'], r['M'], r['roots'], r['fu'], r['fw']]), {})[r['q']] = r
        pairs = [(v[1179649], v[268435649]) for v in by.values() if 1179649 in v and 268435649 in v]
        assert len(pairs) >= 24 and all((p[0]['ncert'], p[0]['strata']) == (p[1]['ncert'], p[1]['strata']) for p in pairs) and all(p[0]['nbad'] <= p[1]['nbad'] for p in pairs)
        rnd = [r for r in rows if r['roots'] is None]; assert len(rnd) >= 60 and all(r['ncert'] == 0 for r in rnd)
        std = [r for r in rows if r['fw'][0] == 'twist' and r['fw'][2] == (r['n'] - r['N']) // r['M'] - 1]   # j = m': the checks were derived for this phase
        assert sum(r['h1_violations'] + r['h3_gamma_mismatch'] + r['h4_pin_fail'] + r['m2_pin_fail'] for r in std) == 0
        print(f"(e) survey ({len(rows)} lines): {len(pairs)} second-prime pairs, all with identical certificate sets and strata, {sum(1 for p in pairs if p[0]['nbad'] < p[1]['nbad'])} with gamma collisions at the smaller prime; {len(rnd)} random lines with 0 certificates; 0 violations on the {len(std)} lines with j = m'")
    else:
        print("(e) survey file absent; asserted from the named run: 24 pairs identical in certificates and strata, 8 with collisions; 60 random lines empty")
    print("OK -- the prize is not proved")
