#!/usr/bin/env python3
r"""O026dw -- THE OPEN PIECE OF SECTION 60 CLOSES, NEGATIVELY: every M = 4 mirror certificate is periodic-plus-defect at
some sub-period (67 two-coset pinned sets + 8 six-antipodal-pair pinned sets per odd lift; 67 + 0 for the middle lift);
there is no pure reflection stratum at M = 4, and the pure reflection mechanism exists only at M = 2   [T] + [P] + [X].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 63.  Runtime ~1 min.

 (a) [T] (32,16,5), carrier {0,1,2}, lines j = m' e' (e = 1, j = 6; e = 3, j = 18).  Among the 715 mirror sets about kappa
     containing the hole pairs, the certificates decompose by (full mu_4-cosets, deg K):
         kappa = e + n/4, e + 3n/4 (odd lifts):  (2, 6): 67  and  (0, 14): 8     -- 75 in all;
         kappa = e + n/2:                          (2, 6): 67                       -- 67 in all.
     The (2,6) members are the pinned periodic stratum (two full cosets, G_0 = zeta^{j-e'}, section 57.1) whose six-point
     defect happens to be mirror-symmetric; the (0,14) members are six antipodal pairs plus one mirror pair -- the period-2
     pinned stratum of section 57.4.  No mirror certificate has fewer than four antipodal pairs.
 (b) [P] WHY.  At M = 2 the mirror identity leaves ONE live phase (the top), so hiding the other and the top's
     end-proportionality (both automatic, section 52.2) close the certificate with no condition left.  At M = 4 it leaves the
     swapped pair (0, 2), which agrees automatically when zeta^j = x^{m'}, AND the live self-paired phase 3: their agreement
     is one further condition, and on the mirror family it is satisfied only by the periodic sets.  At general M the
     reflection identity leaves M/2 - 1 such agreements.  So the pure reflection mechanism closes the certificate only at
     M = 2; at M >= 4 reflections appear only in combination with a rotation (a periodic block), and the combination's
     census is that of the periodic stratum.
 (c) [X] Section 60.3's "the reflection stratum at M = 4 is real" is withdrawn as stated: the 75 sets are the mirror family
     INTERSECTED with the two periodic pinned strata.  What section 60 proved -- the paired-phase identity, the hidden
     self-paired phase, the twist condition zeta^j = x^{m'} for the swapped pair -- stands; it is necessary, not sufficient.
 (d) [D] For the prize: the twist stratum (Step B's layer two) is a pure reflection mechanism and has now been shown to
     close only at M = 2; at the prize rung (M = 8192) the non-clique certificates of a carrier line would be periodic-plus-
     defect at some sub-period -- rotation strata with pins, C_1-shaped.  This is a statement about carrier lines at
     n = 32; it is the sharpest form so far of section 59.6's "whether layer two exists at the prize rung".

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, itertools, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import poly_from_roots, Q
from o026dj_octave_induction import polymul

n, N, a, M, roots = 32, 16, 5, 4, [0, 1, 2]; Dp = 4; mp = 3; g = ns.order_n_elt(n, Q); step = n // M; h = n // 2

if __name__ == "__main__":
    t0 = time.time()
    for e, j in ((1, 6), (3, 18)):
        ep = (M // 2) * e; assert (mp * ep) % n == j
        fW = [ns.add(x_, ns.mulmono(n, y_, j)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
        red = ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), g, Q)
        res, cc = ns.run(n, N, a, Q, [red], dump=True, g=g)
        Sset = {frozenset(i for i in range(n) if m >> i & 1) | set(roots) for m, gm in cc[0] if not (set(roots) & frozenset(i for i in range(n) if m >> i & 1))}
        for kappa, want in (((e + 8) % n, {(2, 6): 67, (0, 14): 8}), ((e + 24) % n, {(2, 6): 67, (0, 14): 8}), ((e + 16) % n, {(2, 6): 67})):
            pairs = list({frozenset({i, (kappa - i) % n}) for i in range(n)}); forced = [p for p in pairs if p & set(roots)]; others = [p for p in pairs if p not in forced]
            strata = Counter(); pin_ok = 0; anti_ok = 0
            for ch in itertools.combinations(others, 4):
                S = frozenset().union(*forced, *ch)
                if S not in Sset: continue
                full = [b for b in range(step) if all((b + step * i) in S for i in range(M))]; degK = len(S) - M * len(full); strata[(len(full), degK)] += 1
                anti = sum(1 for s in S if (s + h) % n in S) // 2
                if degK == 6:   # (a) the pin G_0 = zeta^{j - e'} on the two-coset base
                    G0 = 1
                    for b in full: G0 = G0 * (-pow(g, M * b, Q)) % Q
                    pin_ok += G0 == pow(g, (j - ep) % n, Q)
                else: anti_ok += (anti == 6)
                assert anti >= 4, "a mirror certificate with fewer than four antipodal pairs"
            assert dict(strata) == want and pin_ok == strata.get((2, 6), 0) and anti_ok == strata.get((0, 14), 0), (e, kappa, dict(strata), pin_ok, anti_ok)
            print(f"e={e} j={j} kappa={kappa}: mirror certificates {dict(strata)} -- (2,6) all pinned G_0 = zeta^(j-e'), (0,14) all six antipodal pairs + one mirror pair  [{time.time()-t0:.0f}s]")
    print("(b),(c) no pure reflection stratum at M = 4: every mirror certificate is periodic-plus-defect at period 4 or 2")
    print("OK -- the prize is not proved")
