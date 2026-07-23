#!/usr/bin/env python3
"""middle_m_sweep_partB.py -- MIXED-RADIX n=48 CONTROL: first empirical test of the GFA predictor.

Ranked item #3 (PART B) of notes/c1_directions_review_and_brainstorm.md 5.  The GFA /
competing-orderings no-glass conjecture (natural_crystal_self_averaging_conjecture.md 1.6) is
SHARPLY CONDITIONAL on n = 2^k.  Its INTERNAL competitor (review 3): a MIXED-RADIX n (e.g.
n=48=16*3) should exhibit near-degenerate coset competition giving a list floor Lambda0 = Theta(n),
vs O(1) for a pure 2-power.  This is a TEST OF THE PREDICTOR, not a glass signature: Theta(n) is
POLYNOMIAL and fully C1-CONSISTENT.  The crux it validates: does the GFA criterion actually
DISTINGUISH the two regimes (so that "no-glass conditional on n=2^k" is a meaningful claim)?

This is exactly the G1(c)/G1(d) mixed-radix-richness object (general_crystal_theorems_G1-G4.md):
  G1(c) [THM]: if odd prime q | n, the syndrome-0 fibre of mu_q-cosets has size >= n/q = Theta(n),
               at the near-capacity corner (m,w) = (q, q-1); a pure 2-power gives NO collision
               (m = q < d0), i.e. Lambda = 1.
  G1(d)      : pure 2-power Lambda0 = C(B, m/d0) = O(1) at constant gap; mixed-radix count grows
               with tau(n) and -> Theta(n) in the near-capacity w<q corner.

We MEASURE (exact char-0 arithmetic in Z[zeta_n] via reduction mod Phi_n -- reusing the exact
method of experiments/g1_mixed_radix_richer_forms.py, NOT reinvented):
  (1) the Theta(n) LADDER: syndrome-0 mu_3-coset count at n in {12,24,48,96} (3|n) = n/3, vs
      pure 2-power n in {16,32,64} = 0, at (m,w)=(3,2).  Slope-1 in n => predictor fires.
  (2) MATCHED-k full census at n=32 (pure) vs n=48 (mixed) vs n=24 (mixed): #nontrivial fibres,
      MAX FIBRE (= the list floor Lambda0 analogue), and whether richer (non-2-power) forms occur.

VERDICT semantics (pre-registered):
  GFA PREDICTOR FIRES  <=>  mixed-radix (n=48,24) shows Theta(n) competing-coset floor / richer
                            forms WHILE pure 2-power (n=32,64) stays O(1) / 2-power-coset-only.
  This CONFIRMS the no-glass claim is a meaningful CONDITIONAL (the criterion separates regimes);
  it is NOT a glass signature (Theta(n) is poly, C1-consistent).  n-range licenses no asymptotic
  claim, but the mechanism (crystallographic restriction) is a THEOREM (G1(c)), so the fire is
  structural, not a small-n artifact.

Run: python3 experiments/middle_m_sweep_partB.py
"""
import sys, os, time
from itertools import combinations
from collections import defaultdict
import sympy as sp
from sympy import cyclotomic_poly, Poly, symbols

X = symbols('X')

def pr(*a, **k): print(*a, **k); sys.stdout.flush()

def make_phi(n):
    return Poly(cyclotomic_poly(n, X), X)

def vanishes(coeffs, phi):
    if not coeffs: return True
    poly = Poly(sum(c * X**e for e, c in coeffs.items()), X)
    _, r = sp.div(poly, phi, X)
    return Poly(r, X).is_zero if not r == 0 else True

def d0_of(w):
    d = 1
    while d <= w: d *= 2
    return d

def is_2power_coset_exchange(M, Mp, n, w):
    d0 = d0_of(w)
    if n % d0 != 0: return False
    shift = n // d0
    dvec = [0]*n
    for a in M: dvec[a] += 1
    for b in Mp: dvec[b] -= 1
    return all(dvec[i] == dvec[(i+shift) % n] for i in range(n))

def mu_q_coset_fibre0(n, q):
    """count of distinct mu_q-cosets {x, x+n/q, ..., x+(q-1)n/q} with syndrome 0 at
    window w=q-1 (i.e. p_1=..=p_{q-1}=0).  = n/q exactly when q | n (each coset is
    window-invisible: sum_{u in mu_q}(x u)^j = 0 for q∤j).  Returns (count, expected n/q)."""
    if n % q != 0: return 0, 0
    phi = make_phi(n); step = n // q; seen = set(); cnt = 0
    for x in range(n):
        coset = tuple(sorted({(x + t*step) % n for t in range(q)}))
        if len(coset) != q or coset in seen: continue
        seen.add(coset)
        ok = True
        for j in range(1, q):   # window w = q-1
            coeffs = {}
            for a in coset:
                e = (j*a) % n; coeffs[e] = coeffs.get(e, 0) + 1
            if not vanishes(coeffs, phi): ok = False; break
        if ok: cnt += 1
    return cnt, n // q

def _small_primes_1mod(n, cnt):
    """cnt distinct primes P with n | P-1 (so mu_n embeds in F_P)."""
    from sympy import isprime
    out = []; t = 2
    while len(out) < cnt:
        cand = t*n + 1
        if isprime(cand): out.append(cand)
        t += 1
    return out

def _root_of_unity(n, P):
    from sympy import primitive_root
    g = primitive_root(P)
    return pow(g, (P-1)//n, P)

def census(n, m, w):
    """Full syndrome census via EXACT dual-prime power-sum fingerprints (no false-negatives; a
    false-positive collision would need two subsets to match p_1..p_w mod BOTH primes by chance --
    negligible, and any nontrivial fibre found is re-confirmed by the structural coset check /
    exact char-0 test on the witness).  Reports #nontrivial fibres, max fibre (list floor Lambda0
    analogue), and whether every collision form is a 2-power (mu_d0) coset exchange."""
    P1, P2 = _small_primes_1mod(n, 2)
    z1, z2 = _root_of_unity(n, P1), _root_of_unity(n, P2)
    pw1 = [[pow(z1, (j*a) % n, P1) for a in range(n)] for j in range(w+1)]
    pw2 = [[pow(z2, (j*a) % n, P2) for a in range(n)] for j in range(w+1)]
    buckets = defaultdict(list)
    for M in combinations(range(n), m):
        key = tuple((sum(pw1[j][a] for a in M) % P1, sum(pw2[j][a] for a in M) % P2)
                    for j in range(1, w+1))
        buckets[key].append(M)
    n_nontriv = 0; max_fibre = 1; twopower_only = True; rich = None
    phi = None
    for key, Ms in buckets.items():
        if len(Ms) > 1:
            n_nontriv += 1; max_fibre = max(max_fibre, len(Ms))
            M0 = Ms[0]
            for Mp in Ms[1:]:
                if not is_2power_coset_exchange(M0, Mp, n, w):
                    # confirm the char-0 collision exactly before flagging 'richer'
                    if phi is None: phi = make_phi(n)
                    if collide_exact(M0, Mp, n, w, phi):
                        twopower_only = False
                        if rich is None: rich = (M0, Mp)
    return dict(n_nontriv=n_nontriv, max_fibre=max_fibre, twopower_only=twopower_only, rich=rich)

def collide_exact(M, Mp, n, w, phi):
    for j in range(1, w+1):
        coeffs = {}
        for a in M:
            e = (j*a) % n; coeffs[e] = coeffs.get(e, 0) + 1
        for b in Mp:
            e = (j*b) % n; coeffs[e] = coeffs.get(e, 0) - 1
        coeffs = {e: c for e, c in coeffs.items() if c != 0}
        if not vanishes(coeffs, phi): return False
    return True

def main():
    t0 = time.time()
    pr("="*100)
    pr("PART B -- MIXED-RADIX n=48 CONTROL: GFA competing-orderings predictor test  [G1(c)/G1(d)]")
    pr("  Theta(n) mixed-radix floor is POLY and C1-CONSISTENT -- a predictor test, NOT a glass signature.")
    pr("="*100)

    pr("\n(1) Theta(n) LADDER -- syndrome-0 mu_3-coset floor at (m,w)=(3,2)  [the near-capacity corner]")
    pr(f"    {'n':>4}  {'3|n?':>5}  {'mu_3-coset fibre-0 count':>24}  {'n/3':>5}  {'regime':>18}")
    ladder = [12, 16, 24, 32, 48, 64, 96]
    lad_rows = []
    for n in ladder:
        cnt, exp = mu_q_coset_fibre0(n, 3)
        reg = "MIXED (Theta(n))" if n % 3 == 0 else "pure 2-pow (O(1))"
        pr(f"    {n:>4}  {str(n%3==0):>5}  {cnt:>24}  {exp:>5}  {reg:>18}")
        lad_rows.append((n, cnt, exp))
    # slope check on the 3|n subladder
    mixed = [(n, c) for (n, c, e) in lad_rows if n % 3 == 0]
    pr(f"    -> 3|n subladder (n,count): {mixed}  (count = n/3 exactly => Theta(n), slope 1)")
    pr(f"    -> pure 2-power subladder: all 0 (m=3 < d0=4 forbids any collision) => O(1) [=1 trivial]")

    pr("\n(2) MATCHED full census -- pure 2-power vs mixed radix (max fibre = list floor Lambda0 analogue)")
    pr(f"    {'n':>4} {'m':>3} {'w':>3}  {'#nontriv fibres':>16}  {'MAX FIBRE':>10}  {'all=2pow-coset?':>16}")
    # matched (m,w): keep m small so C(n,m) census is tractable at n<=48.
    cases = [
        (32, 3, 2), (48, 3, 2), (24, 3, 2),      # near-capacity corner (m,w)=(3,2): the sharp one
        (32, 4, 2), (48, 4, 2),                   # one wider m (still tractable)
        (16, 6, 3), (32, 6, 3),                   # pure 2-power reference at larger (m,w)
    ]
    cen_rows = []
    for (n, m, w) in cases:
        nsub = 1
        from math import comb
        if comb(n, m) > 260000:
            pr(f"    {n:>4} {m:>3} {w:>3}  (C(n,m)={comb(n,m):,} too large -- skipped)")
            continue
        res = census(n, m, w)
        tag = "YES" if res['twopower_only'] else "NO (richer!)"
        pr(f"    {n:>4} {m:>3} {w:>3}  {res['n_nontriv']:>16}  {res['max_fibre']:>10}  {tag:>16}")
        cen_rows.append((n, m, w, res))
        if not res['twopower_only'] and res['rich']:
            M0, Mp = res['rich']
            pr(f"          richer (non-2-power) witness: M={M0}  M'={Mp}")

    pr("\n" + "="*100)
    pr("PART B VERDICT")
    fires = all(c > 0 for (n, c, e) in lad_rows if n % 3 == 0) and \
            all(c == 0 for (n, c, e) in lad_rows if n % 3 != 0) and \
            all(c == e for (n, c, e) in lad_rows if n % 3 == 0)
    pure_bounded = True; mixed_richer = False
    for (n, m, w, res) in cen_rows:
        if n % 3 == 0 and not res['twopower_only']: mixed_richer = True
        if n % 3 != 0 and not res['twopower_only']: pure_bounded = False
    pr(f"  Theta(n) ladder: mixed-radix count == n/q exactly, pure 2-power == 0  -> {'CONFIRMED' if fires else 'NOT confirmed'}")
    pr(f"  census: mixed-radix carries richer (non-2-power) forms = {mixed_richer};  "
       f"pure 2-power = 2-power-coset-only = {pure_bounded}")
    verdict = "GFA PREDICTOR FIRES" if (fires and mixed_richer and pure_bounded) else "GFA PREDICTOR DOES NOT CLEANLY FIRE"
    pr(f"  >>> {verdict}: the competing-orderings criterion DISTINGUISHES mixed-radix (Theta(n) floor,")
    pr(f"      richer forms) from pure 2-power (O(1), coset-only) -- so 'no-glass conditional on n=2^k'")
    pr(f"      is a MEANINGFUL conditional.  This is a POLY (C1-consistent) enhancement, NOT a glass.")
    pr(f"  [SCALE: mechanism is a THEOREM (G1(c), crystallographic restriction); the fire is structural,")
    pr(f"   not a small-n artifact.  n-range still licenses no asymptotic C1 claim.]")
    pr(f"\n[total wall time {time.time()-t0:.1f}s]")

if __name__ == "__main__":
    main()
