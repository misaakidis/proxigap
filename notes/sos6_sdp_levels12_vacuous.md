# The degree-6 character-truncation Lasserre count SDP: levels 1-2 validated-vacuous, level-3 pending

*2026-07-21, sos-experiment agent. Executes the single decisive open experiment of
`sos_status_narrowed.md` Sec 6 item 4 / `positivity_fourth_class_and_m_lens.md` Sec 1.2: the
degree-6 positivity relaxation of the commissioned cell. Experiment: `experiments/sos6_character_sdp.py`
(NEW). All `[MEASURED]` rows are its exact output this day (SCS/cvxpy). Companions:
`nonlocalisation_theorem.md` (the level-floor [THM] this calibrates against), `sos_level_probe.py`
(ground truth, conventions reused). `[DERIV]` unless marked.*

**One-line verdict.** The positivity apparatus is built and validated as a genuine relaxation;
levels 1 and 2 are exactly / effectively VACUOUS (value at or near the vacuous ceiling, death-blind),
reproducing the non-localisation floor -- and the enabling level 3, the only level that can decide
drop vs no-drop, is measured-pending (re-running after container restarts, restart-safe).

---

## 1. What was built, and why it is a genuine relaxation (the correctness gate)

Cell: n=16, mu_16 <= F_p^*, w=3 (power sums S_1,S_2,S_3), m=6, B=4, enabling level t=3
(moment degree 6, matrix 697). Argmax z from sos_level_probe.py: (0,3,0) at p=17 (Lambda_max=5),
(0,2,0) at p=97 (Lambda_max=3). S = {x in {0,1}^16 : sum x_i=6, S_j(x)=z_j (mod p)}, S_j LINEAR.
L(q)=sum_{x in S} q(x), L(1)=|S|. Variables y_T=L(x^T), |T|<=6. Every constraint proved valid for
the true L, so the optimum >= |S| BY CONSTRUCTION.

  C1  moment PSD:   M_3(L) >= 0,  M_3[a,b]=y_{a u b}.   c^T M c = L((sum c_a x^a)^2) >= 0.
  C1' anchor:       M_3(U) - M_3(L) >= 0,  U(x^T)=C(16-|T|,6-|T|).  U-L = counting measure on
                    slice\S, a genuine measure -> PSD.  Makes L(1) bounded, caps L(1) <= 8008.
  C2  slice:        sum_{i not in a} y_{a u i} = (6-|a|) y_a,  |a|<=5.  Every x in S has weight 6.
  C3  counts:       0 <= y_T <= U(x^T).  y_T is a count of fibre members >= T.
  C4  syndrome:     L(P_j x^a)=0,  P_j=prod_{v in V_j}(S_j-v),  V_j = residue-correct achievable
                    values of S_j on the slice,  |a| <= 6-|V_j|.  P_j vanishes on every weight-6 x
                    with S_j(x)=z_j (mod p), hence on all of S.  Brute-force verified.

The encoding fork resolved: C4 is NOT the vacuous "integrality encoding" (free real lift y_j) --
here the lift is pinned to the DISCRETE residue class, so P_j is a genuine arithmetic constraint,
blind neither to p nor to lift-merging. V_j is a TEMPLATE property (coeff multiset, z_j, slice
range), not the fibre partition. C4 = degree-<=6 vanishing ideal of the product box V_1 x V_2 x V_3
= <P_1,P_2,P_3> -- the strongest template-fair real degree-6 syndrome family. The three coordinates
couple ONLY through the PSD moment matrix; that coupling is the arithmetic work the experiment probes.

Pipeline validated on a brute-force toy (n=8, mu_8 in F_17, w=2, m=4, Lambda_max=2): ceiling =
C(8,4)=70 exactly; constrained >= true count at every level; drops 70->29.30 at level 2; value
stable to 5 sig figs across SCS 1e-6 / 1e-8 / CLARABEL. Ceiling=8008 at the real cell is analytic
(L=U optimal; M_3(U) PSD, rank 560).

## 2. Value table  [MEASURED, sos6_character_sdp.py]

Unconstrained ceiling = 8008 = C(16,6) at every level [DERIV], solve-confirmed at levels 1-2.

  level  2t   p    ceiling   constrained    true   status
    1     2   17    8008       8008.00        5     optimal   VACUOUS (d_j>2t: no C4 fits)
    1     2   97    8008       8008.00        3     optimal   VACUOUS
    2     4   17    8008       6208.36        5     optimal   gas scale
    2     4   97    8008       7137.79        3     optimal   gas scale
    3     6   17    8008       PENDING        5     running   enabling level
    3     6   97    8008       PENDING        3     running   enabling level

Diagnostics: level 3 Nb=697, NY=14893, two 697x697 PSD cones, SCS ~2 s/iter; d_j=(3,5,3) at p=17,
(5,3,5) at p=97. Every completed value passes the gate value>=true count.

## 3. What the numbers say

- Level 1 exactly vacuous both primes (8008=ceiling): d_j>=3>2, no syndrome constraint fits.
  Concretely reproduces the non-localisation floor -- degree <2(B-1) sees nothing.
- Level 2 drops (6208, 7138) but stays ~1200-2400x the true count; DEATH-BLIND: p=97 (dead) drops
  LESS than p=17 (alive), the opposite of a death signature -- an artefact of which d_j fit
  (2 at p=17, 1 at p=97). Level 2 uninformative about the death, as predicted.
- Level 3 (enabling degree 6, first level all three P_j fit and PSD couples at full degree) is the
  only level that can show a positivity-based arithmetic bound. Measured value pending.

## 4. Verdict and ledger

INCONCLUSIVE-PENDING on drop/no-drop (level-3 values re-running after restarts). Settled: the
apparatus is a genuine relaxation (validated); levels 1-2 are validated-vacuous / death-blind,
matching non-localisation. Decision rule fixed in advance: DROP = p=97 -> O(1)/true-count scale
while p=17 stays gas scale (then n=32 re-run required); NO-DROP = both stay gas scale (then the
ORACLE bracket decides fundamental-vs-weak-constraints). Prior (not a result): level-2 evidence +
the joint-emptiness structure point to no-drop; must be measured.

  #  claim                                                                              tag
  1  SDP is a relaxation by construction; value >= true count on every completed solve  [DERIV]+[MEASURED]
  2  ceiling = 8008 = C(16,6) at every level (L=U optimal)                              [DERIV], solve-confirmed
  3  level 1 exactly vacuous both primes; reproduces non-localisation floor             [MEASURED]
  4  level 2 -> 6208(p17)/7138(p97), both gas scale, death-blind (p97 drops less)       [MEASURED]
  5  level 3 constrained values                                                         [PENDING]
  6  C4 = product-of-lifts (minimal-poly) encoding, distinct from vacuous integrality;  [DERIV]+[MEASURED]
     verified to vanish exactly on S

## 5. Caveats and the exact follow-up

- w=3 at n=16 is the degenerate corner. Any positive sighting REQUIRES an n=32 re-run (level-3
  matrix 1+32+496+4960=5489) before anyone leans on it. Not attempted here.
- Encoding scope: a null level-3 kills the product-box / minimal-poly channel -- the strongest
  template-fair REAL degree-6 family -- but not by itself the full complex character SDP, whose
  joint-frequency content does not truncate at degree 6 (exactly the non-localisation obstruction,
  making it a proof-only object). The ORACLE bracket (full ideal of S) quantifies the residual gap.
- z-dependence: p=97,113,193 each have 24 argmax fibres; primary run fixes z=(0,2,0). Check several.
- Solver: SCS first-order, slow at level 3 (~2 s/iter, two 697 PSD cones); eps=1e-8 dropped at
  level 3 as intractable in budget, eps=1e-4->1e-6 agreement used instead.
- Follow-up in priority order: (i) finish level-3 eps=1e-6 + ORACLE bracket for both primes;
  (ii) value-vs-p curve {17,97,113,193} (true Lambda_max 5,3,3,3); (iii) if drop, n=32 + multi-z;
  (iv) if null, record the complex Hermitian character SDP as the one untested realisation, noting
  it cannot truncate at degree 6 and is therefore proof-only.
