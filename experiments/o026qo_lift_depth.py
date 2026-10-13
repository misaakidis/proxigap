"""o026qo -- the lift depth: the orientation term u = excess - skeleton as a flag of affine subspaces of lift bits, its window, and
three tests of it (entanglement, block-spin step, Walsh spectrum).

Conventions of o026gi / o026lz (imported): x_j = zeta^(k_j), zeta = zeta_(2n), chiral k = 1 mod 4, a lift is k -> k + n (x -> -x);
lift word L in F2^N (bit i lifts point i); floor = 4N + n + E_min; excess(L) = v(G(L)) - floor (ticks, v(pi) = 1, v(2) = n);
S1 = sum over five-point committees of Vand(eta_S), eta = x + 1/x; skeleton = v(S1) - 20 - E_min; u = excess - skeleton.
Flag: V_e = {L : excess(L) >= e}.  "rel depth" of an element = its valuation minus floor.

Claims.
  (1) [P] Global flip: G(L + 1) = G(L) (G(-x) = G(x), section 162), so every V_e is a union of cosets of <1>, and a strictly decreasing
      chain of affine subspaces V_e has at most N - 1 strict steps.  Checked on every lift of the two named sets.
  (2) [P] Window lemma.  Let V = L0 + W be affine with excess >= e on V, and let every second difference
      D2_(h,k) G(L) = G(L+h+k) - G(L+h) - G(L+k) + G(L) (L in V, h, k in W) have rel depth > e.  Then L -> digit_e G(L) is an affine F2-function
      on V, so V_(e+1) n V is V, empty, or an affine hyperplane of V.  Proof: all G(L), L in V, lie in pi^(floor+e) O, and on that lattice the
      digit map to pi^(floor+e) O / pi^(floor+e+1) O = F2 is additive, so D_h D_k digit_e = digit_e D2_(h,k) = 0.  Conversely the digit is affine
      only if those digits vanish.  Corollaries [P]: inside the window the flag is a chain of affine subspaces with codimension-one steps,
      at most N - 1 of them by (1); and every lift off the deepest level V_max has excess equal to the rel depth of a lift difference
      G(L) - G(L*), L* in V_max (a step's depth is a first-difference depth).  The window says nothing about V_max itself.
  (3) [T] Named flags at level 64 (all lifts; window with second differences over a basis of each level's direction space):
      (1,9,17,49,69,97,101): 48 -> 80 -> 96 -> 104 -> 112, dims 7,6,5,4,3; forms (minimal weight, classes mod 64): {1,17,33,49} (top-quad sign),
        {1,17}, {1,49}, {5,37}; in-level D2 rel depth 80, 112, 128, 160, 192 (margin >= 32 = n/2 over the level).
      (65,5,73,13,17,85,25,37,113,117,57): 48 -> 72 -> 80 -> 96 -> 104 -> 112 -> 120 -> 128 -> 136 -> 144 -> 184, dims 11 down to 1 (a full flag,
        N - 1 = 10 steps, steps 24,8,16,8,8,8,8,8,8,40); skeleton 44 on every lift tested, so u runs 4 -> 140 (> n + 4: section 162's (U) value
        is not a bound at N = 11); first forms the octagon {5,21,37,53} and the two-pair quad {17,25,49,57}; in-level D2 rel depth
        104,112,112,136,144,144,168,168,200,208 (margin >= 32).
  (4) [T] Census (harness part, seed 3): 40 random seeds (>= 2 quarter-turn pairs) of seven points at level 64 and nine named lift-dependent
      seven-point seeds at level 128 (section 131): every superlevel set is affine; steps are multiples of 8 between 8 and 48.  Scratch run
      census.py: 150 + 100 + 16 + 3 seeds at N = 7, 9, 11, 13 (level 64), all affine; N = 9 never lift-dependent; level-128 named margins >= 80.
  (5) [P] The lift twist.  -eta_a - eta_b = -(eta_a - eta_b)(1 + t_ab), t_ab = 2 eta_b / (eta_a - eta_b), rel order v(t_ab) = n - E_ab >= n/2
      (E_ab = 2^v2(k_a - k_b) <= n/2 for non-antipodal points): a lift twists each chord of the point by a factor one turn minus the chord
      from 1, the analogue of the direction twist 1 + E^2/pi (o026qm (a)-(b)).  [T] Pairing: at the deepest lift of the seven-point set,
      lifting one octagon point costs down to rel 48, lifting a whole quarter-turn pair only to 80, and the third pair (5,37) moves G at
      144 alone against 104 for one of its points: the linear twists of a pair cancel in F2 and the surviving bit is the pair's orientation,
      exactly as the cherry pairing leaves eta*eta'.  This is why every form in (3) is an XOR of two or four lift bits.
  (6) [T] / [X] Entanglement test (25 sampled three-term relations per lift).  Committee terms p_S = G_5(S) prod_(k not in S) w_k, w_k = x_k^-2 - x_k^2 (section 58).  The Vandermonde
      minors satisfy the three-term Plucker relations exactly; the p_S do not: the defect (relation minus nothing, relative to its smallest
      term) has relative depth 48 = 3n/4 at level 64 (both named sets, every lift sampled, and the excess-0 set (29,37,49,61,89,109,117)) and
      96 = 3n/4 at 128 (the dilated seven-point set).  It is lift-independent, so it does not carry u.  And at N = 11 the committee expansion
      itself has remainder at rel 112 < 184: the deepest lifts sit below what the committee sum can see.  So "u obeys the skeleton's
      octahedron recursion" is [X] in the committee form.  [D] The weights are a Slater state to 3n/4, the height of the largest
      skeleton (3n/4 - 4, section 131); u lives above it.
  (7) [T] Block-spin step (dilation k -> 2k - 1, level 64 -> 128).  The flag collapses: seven-point lifts with excess 48 / 80 / 96 / 104 / 112
      go to 104 / 96 / 96 / 96 / 96 (counts 64, 32, 16, 8, 8); eleven-point lifts with excess 48 go to 104, all deeper ones to 96.  Skeleton
      44 -> 92 (the sine bit).  So u(2J) is in {4, 12}: there is no recursion u(2J) = 2u(J) + O(1); the deep flag is a birth transient, only
      its first form survives the fold, with the deep side exchanged.  (v(G_dil) = 2v(G) - 4N, section 113, fails on these lifts.)
  (8) [T] Walsh spectrum G(L) = sum_A (-1)^(A.L) G_A: only even |A| (claim 1); rel depth of the lift average G_0 is 168 (seven points, deeper
      than every lift) and 160 (eleven points); pair couplings are shallow (rel -48, -24) and cancel at every lift.
  (9) [D] Reading for CORE2.  On every lift S1 is the same to the skeleton's depth, and the top level V_0 minus V_1 has excess
      skeleton + pad; S1 != 0 gives exactly that level and nothing about V_max.  The flag reduces "G != 0 on every lift" to "G != 0 on V_max",
      which is the original statement for dim V_max = 1 (the eleven-point set).  What the flag does give: u = pad + (sum of at most N - 1 steps),
      each step a first-difference (odd-part) depth inside the window.  A bound on u needs (W) the window margin (in-level D2 deeper than the
      level; measured >= n/2) and (S) a step bound s; with both, u <= 4 + (N - 1) s.  Both are [C].
  (10) [T] The deepest level explicitly.  Seven points: V_max = 8 lifts (dim 3) = all four octagon bits equal, the pair (5,37) bits equal,
      the single 9 free; the given tuple (lift 0) is in it.  Eleven points: V_max = {lift 0, its global flip}.
  (11) [X] The factorisation hypothesis "on V_max, G = pair factor x G_(N-2) x unit".  The one-pair values h0 = -(2 - eta_a^2)^2 G_(N-2)(rest)
      (section 116, partner moved to the antipode) have rel depths 16, 16, 72 (seven points, pairs (1,33), (17,49), (5,37)) and 16, 40, 16, 40
      (eleven points), the same on every lift.  G is strictly deeper than the octagon pairs' values on every lift (and than the third pair's
      value off the top level, where excess 48 < 72), and than all four values at eleven points: every lift is a cancelling seed
      (section 173, o026lz (2)), so the cancelling set is the whole class set, not V_max.  The two-pair values (two pairs made antipodal) are
      at rel 16 to 64 at eleven points; on V_max G lies 120 below the deepest of them.  At V_max no one- or two-pair value dominates.
      [T] (side fact) on the top level of the eleven-point set (excess 48) the two-pair value of the quad {17,25,49,57} agrees with G to rel 64.
  (12) [T] What G(V_max) is: a near-root of the pair polynomial.  Along a quarter-turn pair, G = w^-4 sum_(j<=8) u^j h_j with w the partner's
      position on the hole square and u = w - 1, v(u) = n/2 (section 117).  The term depths v(u^j h_j) are the same on every lift tested:
      octagon pair of the seven-point set 16, 16, 40, 72, 96, 140, 164, 196, 216; octagon pair of the eleven-point set 16, 16, 40, 76, 96, 140,
      164, 200, 216.  The excess counts how many orders cancel: 48 lies past orders 0-2, 80 past 0-3, 96-112 past 0-4 (seven points), and
      184 past orders 0-6 (eleven points).  So the deep orientation u0 is close to a root of the degree-8 polynomial sum u^j h_j, and
      v(G(u0)) = v(h_8) + sum over its roots of v(u0 - r); this is the rotation-zero picture of sections 150 and 163.
  (13) [D] So G != 0 on V_max is exactly "u0 is not a root of the pair polynomial": the deepest-level lemma is CORE2 itself, located on one
      pair and one root.  The flag's levels are the successive Taylor orders of that pair that cancel.  The prize is not proved.
  (14) [T] / [X] Gram (Coulomb-gas) forms of G.  The cheapest tiers are 4 committees (seven points, E_min 88) and 84 (eleven points,
      E_min 64): even, so the initial F2 Gram matrix of tropical Cauchy-Binet is singular (over F2 a Gram determinant is the square of the
      sum of initial minors), which is the tier law and is lift-blind.  The two natural Gram determinants, the I/Q moment determinant
      sum_S Vand(eta_S) Vand(xi_S) (section 94) and the beta = 2 gas Z = sum_S Vand(eta_S)^2 prod_(k not in S) w_k, have excess 88 = 2 x skeleton
      on every lift tested of both sets (all 64 lift classes at seven points, every 23rd at eleven), against excess 48 ... 184 of G.  So the
      Gram/Coulomb-gas side carries the skeleton and none of u; G is not such a determinant with lift-blind weights, and a lift-weighted
      measure reproducing the flag would have to be built from the five-point units themselves.  [D] Tropical Cauchy-Binet decides
      excess 0 versus > 0 (one F2 rank) and cannot see V_max.
  (15) [P] given (12) / [T] One root decides.  With v(u0) = n/2 = 32, write the term depths of (12) as v(h_j) = d_j - 32j (rel).  Seven and
      eleven points give the same lower Newton polygon of P(u) = sum h_j u^j: vertices (0, 16), (1, -16), (2, -24), (4, -32), (8, -40), slopes
      -32, -8, -4, -2 with lengths 1, 1, 2, 4.  So P has exactly one root r1 of valuation n/2; it is simple, hence lies in K (Newton polygon,
      Hensel), and the other seven roots have valuations 8, 4, 4, 2, 2, 2, 2, all < n/2, so v(u0 - r) = v(r) for them.  Hence
      v(G(u0)) = v(h_8) + 24 + v(u0 - r1), i.e. excess = v(u0 - r1) - 16 on every lift.  Consequences:
      - the coordinator's "slope -n/2 segment" has length 1, not the number of cancelled orders; the cancelled orders are the polygon above u0;
      - the two orientations u0, u0' of the pair differ by v(u0 - u0') = v(2i) = n, so (ultrametric) at most one is closer than n to r1 and
        the other has excess exactly n - 16 = 48: flipping one octagon-pair orientation from any lift with excess > 48 lands at 48, and
        min(excess(L), excess(L + e)) = 48 for every lift (checked: all 128 lifts at seven points for both octagon pairs, 64 at eleven);
      - G != 0  <=>  r1 != u0, a single element of K against a single root of unity minus 1.  r1 has degree 1 over K, so no degree or
        minimal-polynomial argument separates it from u0 [D]: the deepest-level lemma is a global (arithmetic) statement about one number.
  (16) [P] / [X] No selection rule separates u0 from r1.  Let sigma = sigma_(1+n/2) (zeta -> zeta^(1+n/2), the quarter turn of every chiral point,
      x -> ix), tau = sigma^2 = sigma_(1+n) (the global flip, x -> -x) and kappa complex conjugation (x -> 1/x).
      - sigma(G) = -G (G(ix) = -G(x), section 147), tau(G) = G, kappa(G) = G (certificates are real).  Hence, applying them to
        F(w) = G(x_a, -x_a w, rest) = sum_e c_e w^e: sigma(c_e) = -c_e, tau(c_e) = c_e, kappa(c_(-e)) = c_e; so sigma(h_j) = -h_j, tau(h_j) = h_j.
      - u0 = w0 - 1 with w0 = zeta^m0, m0 = 0 mod 4 (chiral differences, n = 0 mod 4), so sigma(u0) = tau(u0) = u0.
      - P^sigma = -P, so sigma permutes the roots of P preserving valuations; r1 is the only root of valuation n/2, so sigma(r1) = r1.  Likewise
        kappa followed by w -> 1/w (u -> -u/(1+u)) maps roots to roots, fixes r1, and fixes u0 (w0 is a root of unity).
      So u0 and r1 lie in the same eigen-channel of every symmetry available (the cyclic group <sigma> of order 4 containing the global flip,
      and the conjugation-inversion): the quarter-turn channel lemma cannot exclude r1 = u0.  It gives only the congruence
      v(u0 - r1) = 0 mod 4 (u0 - r1 lies in the fixed field of <sigma>, index 4, totally ramified); the data have excess + 16 = 0 mod 8.
      [X] the reading "sigma maps u0 to the other orientation": sigma fixes u0; the other orientation is kappa(u0) (w -> conj(w)), and the
      dichotomy of (15) is the ultrametric statement v(u0 - kappa(u0)) = v(2i) = n, not a selection rule.
      [T] First order: v(u0 + h0/h1) = 56 on both the deepest lift (excess 112) and a top-level lift (48) of the seven-point octagon pair, and
      r1 + h0/h1 has order >= 56 too (next Newton term h2 r1^2/h1: -24 + 64 + 16).  So the closed-form ratio h0/h1 (h0 = -(2 - eta^2)^2 G_(N-2))
      agrees with u0 only to 56 on every lift and cannot see the excess; r1 to depth excess + 16 needs every order of P.
  (17) The resonance route (u0 driving, r1 natural frequency, excess = v(u0 - r1) - 16 the small divisor); no product formula used.
      [P] Frequency pulling.  r1 = A + g(r1), A = -h0/h1, g(u) = sum_(j>=2) B_j u^j, B_j = -h_j/h1, so by Lagrange inversion
      r1 = sum over (m_2..m_8) c(m) A^(M-k+1) prod B_j^(m_j), M = sum j m_j, k = sum m_j, c(m) = M! / ((M-k+1)! prod m_j!) (Catalan for h2 alone).
      With d_j = v(u^j h_j) - floor from (12) a term has depth 32 + sum m_j (d_j - 16) + n v2(c(m)).  Seven-point octagon pair: h0/h1 at 32;
      h2 at 56; h3 at 88; h2^3 at 104 (c = 5); h4 and h2 h3 at 112; then 136 (h2^2 h3), 144 (h3^2, and h2^2 whose Catalan 2 pushes it from 80
      to 144), ...  Even Lagrange coefficients cost a full turn: 2-adic Lucas parity enters the pulling series.
      [T] Each depth class of the series decides one flag step.  v(u0 - partial sum) on one lift of each flag level, adding the terms in order
      h0/h1, h2, h3, h2^3, h4, h2h3:
        excess  48: 56, 64, 64, 64, 64, 64       excess  80: 56, 88, 96, 96, 96, 96       excess 96: 56, 88, 104, 112, 124, 112
        excess 104: 56, 88, 104, 128, 112, 120   excess 112: 56, 88, 104, 120, 112, 128.
      After the terms through depth 112 the agreement is exactly excess + 16 on every level (the next term is at 136).  The h2 term splits
      48 from the rest, h3 splits 80, h2^3 splits 96, the depth-112 pair {h4, h2 h3} (taken together) splits 104 from 112: the flag levels
      are D + 8 for the series depths D = 56, 88, 104, 112 [T, seven points].  At V_max u0 - s_(<=112) sits at 128, below the next term
      (136): resonance would need u0 to keep matching every further term of the series.
      [P] Unitary symmetry.  kappa(c_-e) = c_e (16) makes F conjugate-reciprocal: its roots are closed under w -> 1/kappa(w), and that map
      preserves the valuation of u = w - 1; r1 is the unique root of valuation n/2, so 1 + r1 = 1/kappa(1 + r1): the natural frequency lies on
      the norm-one torus of K/K^kappa, like an eigenvalue of a unitary operator.  [C]/open: no operator with characteristic polynomial P was
      found (not searched beyond this symmetry).
      [P] Commensurability is the same small divisor.  1 + r1 = w0(1 + delta) with v(delta) = v(r1 - u0) = excess + 16; distinct roots of unity
      differ by valuation <= n, so for excess > 48 w0 is the unique root of unity within n of 1 + r1, and each squaring adds n while
      v > n: v((1 + r1)^(2n) - 1) = excess + 16 + n log2(2n).  1 + r1 is near a root of unity only through u0.
      [T] Resonance curve over the lifts (seven points): v(u0(L) - r1(L)) = 64, 96, 112, 120, 128 on 64, 32, 16, 8, 8 lifts; u0(L) takes two
      values (the pair's orientation), r1(L) moves with the other bits, each bit of the flag pulling r1 one series class closer.
      [P]/[D] Damping.  v(G) = v(P'(r1)) + v(u0 - r1) with v(P'(r1)) = v(h_8) + 24 fixed by the class set: the "width" (spacing of r1 from the
      other roots, all at valuation <= 8) sets the response scale and gives no bound on v(u0 - r1); Krasner's lemma imposes nothing here.
  (18) [T] Zoom cost per flag step, eleven points (octagon pair (5,37), the same pulling series as (17), all terms of depth <= 216).
      Series depth classes D: 56 (h2), 92 (h3), 104 (h2^3), 112 (h4), 116 (h2 h3), 140 (h2^2 h3), 144 (h2^2, Catalan 2 pushes it from 80),
      152 (h3^2), 156 (h5), 172 (h3 h4), 180 (h6, h2 h5), 192 (h2^4, Catalan 14 pushes it from 128), 200, 208, 212, 216.
      After all of them, v(u0 - partial sum) = excess + 16 on one lift of every flag level (64, 88, 96, 112, 120, 128, 136, 144, 152, 160, 200).
      The class at which a level's partial sums first leave the deepest lift's: 48 -> 56, 72 -> 56, 80 -> 92, 96 -> 104, 104 -> 116,
      112 -> 116, 120 -> 116, 128 -> 140, 136 -> 144, 144 -> 156; the deepest lift reaches 192 at class 172 and 200 only at class 192.
      [X] "one series class per flag step" (seven points, (17)) is not a law: at eleven points class 56 decides two steps and class 116 three.
      Gaps (zoom cost) 24, 8, 16, 8, 8, 8, 8, 8, 8, 40: the first is d_2 - 16 = 24; every gap is <= n/2 = 32 except the last, 40 > n/2 (all
      < n).  The last step is paid partly by the Catalan-pushed h2^4 term (192 -> 200): an even Lagrange coefficient that moves a term down
      a turn lands it inside the final gap.  So the bound that holds on the data is gap <= 40 = n/2 + 8, not n/2.
      [T] Tree levels of the steps (minimal-weight representatives of each step's new form; level = v2 of the class difference mod n, 5 =
      quarter turn): seven points 80: {1,17,33,49} (4,5); 96: {1,17} (4); 104: {1,33} or {17,49} (5); 112: {5,37} (5).  Eleven points
      72: octagon {5,21,37,53} (4,5); 80: {17,25,49,57} (3,5); 96: {21,37} (4); 104: {17,49} (5); 112: four-sets with levels (2,3,4);
      120: {9,13} (2); 128: (3,4); 136: any of levels 2-5; 144: level 2; 184: levels 2-4 (the octagon block against the singles).
      So the steps start on the deepest cherries (quarter- and eighth-turn pairs) and end on the shallow levels: the trend is the climb from
      the deepest cherries toward the root, but it is not monotone (104 returns to level 5 after 96 at level 4, 128 returns to 3-4 after
      120 at 2).  [X] "a step's cost is read from its tree level": 7-pt costs 32, 16, 8, 8 against levels 5, 4, 5, 5; 11-pt 8 at level 2 (120)
      and 8 at level 5 (104).  (c) not attempted.
  (19) The step bound (W)/(S) attempted symbolically; it does not close.
      [P] Gap identity.  With t_i = e_i + 16 the agreement of the levels and u0 fixed (same pair orientation), for L in V_(i+1) minus
      V_(i+2) and L* in V_max: v(r1(L) - r1(L*)) = t_(i+1) (ultrametric, since u0 - r1(L*) is deeper).  So a step's cost is the depth by
      which the next-form flip moves the natural frequency; equivalently (window lemma) the depth of the flip difference
      G(L + h) - G(L) on V_(i+1).  A bound on the cost is an upper bound on the depth of a nonzero odd part: a nonvanishing statement of
      the same kind as CORE2, which the window lemma (affine structure) and the channel congruences (mod 8) cannot give, since both are
      lower-bound statements.  [X] route (i) as a proof.
      [X] First-order induction.  h0 = -(2 - eta_a^2)^2 G_(N-2)(rest), so a flip moves r1 at first order by dh0/h1, an (N-2)-point flip
      difference.  It does not track the step: on the eleven-point set at excess 144 the agreement is 160 while v(dh0) - v(h1) = 96 (and
      seven points, excess 80: 96 against 64); the shifts of h0, h1, h2, ... cancel among themselves before r1 moves.
      [P] Kummer for the pulling series: the pure-h2 term m has coefficient Catalan C_m with v2(C_m) = s2(m + 1) - 1 (binary digit sum),
      so it sits at 32 + m(d_2 - 16) + n(s2(m + 1) - 1): only m = 2^k - 1 stay at their raw depth.
      [X] route (ii).  The flag gaps are not bounded by the gaps of the series depth set: at eleven points the classes 172, 180, 192 lie
      strictly inside the final flag gap (160, 200) (class gaps <= 12 there) while the flag gap is 40; and the series set itself has a gap of
      36 > n/2 (56 -> 92).  The Lagrange set describes where agreement can be gained, not which lift gains it.
      [C] (S_flip), the precise extra hypothesis: for every level V_i other than V_max there is a flip h of the next form (2 or 4 bits) with
      v(G(L + h) - G(L)) <= floor + e_i + n/2 + 8 for L in V_(i+1); for a pair-orientation step this is v(2 b'_p) <= floor + e_i + n/2 + 8 with
      b'_p the odd part of the hole-square identity (section 117).  With (W) it gives u <= pad + (N - 1)(n/2 + 8).  Holds on all data (gaps
      <= 40 at level 64).
  (20) The orientation flip of a quarter-turn pair is a smaller certificate, in depth.
      [P] Orientation-flip lemma.  For a quarter-turn pair p = (a, a'), the two orientations are u0, u0' = kappa(u0) with u0 - u0' = +-2i
      (valuation n) and v(u0) = v(u0') = n/2, so G - G^flip = P(u0) - P(u0') = sum_(j>=1) h_j (u0^j - u0'^j), and
      u0^j - u0'^j = (u0 - u0') sum_a u0^a u0'^(j-1-a) has valuation >= n + (j-1) n/2 (= n for j = 1).  Hence, with d_j = v(u0^j h_j):
      if d_1 < d_j for all j >= 2, then v(G - G^flip) = d_1 + n/2 exactly.  If moreover the pair is tied (d_0 = d_1, the cancelling-seed
      condition of section 117), then since h0 = -(2 - eta_a^2)^2 G_(N-2)(rest) (section 116) and v((2 - eta_a^2)^2) = 8:
            v(G - G^flip) = v(G_(N-2)(rest)) + n/2 + 8,
      i.e. the flip lands at excess  lambda_p = excess_(N-2)(rest) + (E_min(rest) - E_min) + n/2  (E_min(rest) >= E_min).
      [P] Half nonvanishing, by induction on N: if G_(N-2)(rest) != 0 and p satisfies the two polygon conditions, then G - G^flip != 0, so
      the two orientations are not both zero and min(excess(L), excess(L + o_p)) <= lambda_p, with equality when the depths differ.
      [T] The depth law holds on every lift with constant offset 40 = n/2 + 8 for the octagon pairs of both sets and the pair (17,49) of the
      eleven-point set (lambda = 0 + 16 + 32 = 48 and 40 + 0 + 32 = 72: these are flag levels), and for the pair (5,37) of the seven-point set
      on its tied lifts (0 + 72 + 32 = 104, the step 104 -> 112), with offset 16 on the untied top level (d_1 < d_0).  Near-identity:
      u0 (G - G^flip) = +-(u0 - u0')(2 - eta_a^2)^2 G_(N-2)(rest) (1 + O(pi^c)), relative c = 24 for the octagon pairs on every lift of both
      sets, 8 or 16 for (17,49).  So the flip difference is (1 + i) (2 - eta_a^2)^2 G_(N-2)(rest) times a unit, not an exact identity.
      [X] the N - 1 reduction (pair replaced by the eighth-turn midpoint): offsets 140, 116, 172/196, not a single chord constant.
      Still missing for the induction: (a) the polygon conditions (tie, d_1 < d_j) as theorems; (b) the deep orientation itself, i.e.
      V_max (the lemma bounds the shallower of the two orientations only); (c) steps whose form is not a single pair orientation (the quad
      parities and cross pairs such as {1,17}, {9,13}).
  (21) [T] (S_carry): step cost <= n - 2^(v2(a - b)) + 8, with a, b the class exponents mod n of the flipped points (k = 1 mod 4, so the
      quarter-turn pair has carry n - n/2 = n/2 and an eighth-turn pair 3n/4) and, for a 4-bit form, the shallowest chord among them.
      Using the minimal-weight form of each step (claim 3): seven points, costs 32, 16, 8, 8 against carries 48, 48, 48, 32;
      eleven points, costs 24, 8, 16, 8, 8, 8, 8, 8, 8, 40 against carries 48, 56, 48, 32, 60, 60, 56, 56, 60, 60.  It holds on all 14 steps
      with room; the tight cases are the level-5 (quarter-turn) steps, cost 8 against 32 + 8.  It is implied by the data bound cost <= 40
      because every carry is >= n/2, so it does not sharpen (S) on these sets.  [P] reading: in the orientation-flip lemma (20) the shift
      n/2 is v(u0 - u0') - v(u0) = n - n/2, the fold carry of the flipped quarter-turn chord (x_a + x_b = (x_a - x_b) + 2x_b); this is the
      only place the carry is proved to enter.  [C] a proof of (S_carry) for multi-bit forms is not available.
  (22) [T] Walsh-Fourier spectrum over the lift cube (G(L) = sum_A Ghat(A) chi_A(L), depths relative to the floor).
      - Support: exactly the even-weight characters, all of them (64 of 64 at seven points, 1024 of 1024 at eleven): the global flip tau is
        the only selection rule; no restriction to unions of tree pairs or quads.
      - By weight (seven points): |A| = 0: 168; |A| = 2: -48 (x8), 8 (x4), 80 (x4), 112 (x2), 120, 136 (x2); |A| = 4: from 0; |A| = 6: from 72.
        Eleven points: |A| = 2 from -24, |A| = 4 from 24, 6 from 88, 8 from 256, 10 from 344.
      - [X] a closed form by chord level or fold carry: the eight shallowest pair coefficients (-48) are the level-2 pairs {5 or 37} x octagon,
        while the level-2 pairs {9, 5}, {9, 37} sit at 112; the quarter-turn pairs are the deepest pairs (136, 136, 120; 152 at eleven points).
      - [X] steps from the shallowest odd characters: the shallowest pair coefficients lie 96 (seven points) and 72 (eleven) below the
        smallest excess, so G and every flip difference are massive cancellations of characters; e.g. flipping 33 has an odd character
        giving 2 Ghat at 16 while the flip difference is at 48.
      - Cancellation profile (seven points), partial sums over depth groups in order: on a top-level lift the eight characters at -48
        already sum to the excess 48; at the deepest lift the partial sums are 64, 80, 88, 112 after the groups at -48, 0, 8, 24 and stay at
        112 through every deeper group (56 ... 304), each of which cancels internally at that lift.  So the excess is where the character
        sum stops cancelling, but there is no single shallowest surviving character to serve as a certificate [X]; the agreement
        v(u0 - r1) = 128 is the same number seen through the pair polynomial.
      - [D] The polygon conditions (tie d_0 = d_1, gradient d_1 < d_j) are statements about the Taylor coefficients in the continuous
        partner variable w; the Walsh expansion sees only w = +-i (G_+ +- G_- = 2a, 2b'), so they are not Walsh statements and are not proved.
  (23) The orientation-flip lemma assembled: a trichotomy per quarter-turn pair, the quad flip, and what is left.
      (1) Closed forms for h_j beyond h0 = F(1) = -(2 - eta_a^2)^2 G_(N-2)(rest) (section 116) were not obtained; the h_j are the Hasse
      derivatives of F at the antipode w = 1 and I found no (N-1)- or (N-2)-point certificate formula for j >= 1.
      [P] Trichotomy (P(u0) = sum h_j u0^j, d_j = v(u0^j h_j), v(u0) = n/2, both orientations have the same d_j):
        (A) d0 < d_j for all j >= 1 (a one-pair value dominates): both orientations have v(G) = d0 = v(G_(N-2)(rest)) + 8, so
            G != 0 given G_(N-2)(rest) != 0, and excess_N = excess_(N-2)(rest) + (E_min(rest) - E_min).
        (C) d1 < d0 and d1 < d_j (j >= 2): both orientations have v(G) = d1 < d0: G != 0 and excess below the (A) value.
        (B) d0 = d1 < d_j (j >= 2), the tie: by (20) the two orientations are not both zero, and the shallower has excess
            <= lambda_p = excess_(N-2)(rest) + (E_min(rest) - E_min) + n/2.  The deeper orientation is not controlled.
      [T] Survey (scratch polysurvey.py, 60 random two- and three-pair seven-point seeds at 64, one random lift each, 151 pairs): (A) 43
      (37 with the gradient condition, 6 with d1 = d2 > d0, still (A)), (C) 60, (B) 48; every tie satisfied the gradient condition; no other
      pattern occurred.  Harness: 10 seeds, the regime statements checked on every pair.
      (2) Untied lifts: on the seven-point pair (5,37) the tie fails exactly on the top flag level (excess 48), where d = (72, 48, ...):
      regime (C), both orientations at excess 48, flip difference at d1 + n/2 = 80 (the offset-16 rows of (20)).
      (3) [T] Quad flip (two pair orientations at once, second difference): seven points, octagon pair with octagon pair at rel 136 and
      octagon pair with (5,37) at 80 on every lift, with no G_(N-4) to compare (three points: G_3 = 0 identically, section 116);
      eleven points: v(D2) - v(G_(N-4)(rest)) = 80 = 2(n/2 + 8) on every lift for the two octagon pairs (5,37), (21,53) (the lemma applied
      twice), 104 = 80 + 24 for the mixed pairs, and 104 or 120 for (17,49), (25,57).  So the quad-flip analogue holds in depth for the
      octagon (offset exactly twice the pair offset) and with a 24 to 40 defect otherwise, the 24 being the near-identity precision of (20).
      (4) [D] The induction.  Hypothesis H(N - 2): every admissible (N - 2)-point configuration has G != 0 and excess <= B(N - 2).  Then at N,
      for every configuration with a quarter-turn pair p: in regimes (A) and (C) G != 0 with excess <= B(N - 2) + (E_min(rest) - E_min); in
      regime (B) at least one orientation of p is nonzero with excess <= B(N - 2) + (E_min(rest) - E_min) + n/2.  Left open: the regime
      conditions themselves as theorems (they are read from the d_j), the deeper orientation in regime (B) (V_max lives there: every deep lift
      of both named sets is a regime-(B) orientation of the octagon pairs), and configurations without a quarter-turn pair (the octave rule,
      section 166).
  (24) The excess freeze is Weierstrass preparation of one fixed polynomial (framework section 22's Iwasawa picture, made explicit).
      [P] G = i B_J(x) with B_J in Z[x, 1/x] fixed by the integer exponents J: in section 60's series the forms F_j (j odd) and K_m (m even,
      degree m + 3) are all of odd degree, so the imaginary-alphabet Pell coordinates are i times integer polynomials, and G = q2 p1 + p2 q1
      + 2(N - 1) q1 p1 is i times one.  [T] built formally in Z[x, 1/x][I]/(I^2 + 1) (mod 2^20): the real part vanishes on every case.
      Hence v(G at level n) = v(B_J(zeta_2n)) for one polynomial, and with B_J(1 + pi) = sum c_j pi^j, Newton N_n(j) = n v2(c_j) + j and
      Theorem A of o026qp: v = min_j N_n(j) whenever the minimiser is unique.  E_min is fixed in ticks for fixed J (differences < 2n).
      [T] Content and invariants: v2 of the content of B_J is 1 and mu = min v2(c_j) = 1 on every case (seven-point lifts, the eleven- and
      nine-point sets): no odd Taylor coefficient.  With lambda = least j with v2(c_j) = 1:
            frozen excess = lambda - 4N - E_min   (mu = 1, so no n-dependence),
      and the excess is frozen at level n iff (s - 1) n > lambda - j_s for every s >= 2, j_s the least j with v2(c_j) = s.
      Integer lifts k -> k + 64 bit (not reduced mod 128).  Data (relative to 4N + E_min): seven points lift 0: lambda 80, j_2 = 16, j_3 = 0, j_4 = -48, j_5 = -64, so the binding condition is
      n > 80 - 16 = 64: at n = 64 the v2 = 2 term at 16 ties the lambda term (N = n + 80 + ...) and the true level-64 value (112) is their
      cancellation; frozen 80 from n = 128 on.  Eleven points: lambda 80, j_2 = 16: the same tie at 64 (true value 184), frozen 80 from 128.
      Nine points: lambda 72, j_2 = 48: frozen already at 64.  Seven-point lifts (k + 64 bit): frozen values 48, 96, 104, 128, 136, 80 with
      level-64 values 48, 80, 80, 80, 80, 96/104/112 (the coordinator's table); the level-64 minimiser on every non-generic lift is the
      v2 = 2 term at j_2 = 16, worth n + 16 + (n - ...) = excess 80 at 64 and 144 at 128.
      [P] Consequence: if B_J / 2 is not 0 mod 2 (a characteristic-2 statement: lambda < infinity), then G != 0 at every level
      n > n*(J) = max_(s>=2) (lambda - j_s)/(s - 1), with excess exactly lambda - 4N - E_min there.  So for each integer exponent chain
      CORE2 reduces to (i) the characteristic-2 model B_J / 2 mod 2 being nonzero, with order lambda, and (ii) the finitely many levels below n*.
      [C] "Freeze by the second level" (n* < 2 n0) needs lambda - j_2 < 2 n0, i.e. a bound on the frozen excess in terms of j_2: the
      floor and Proposition B give j_2 >= floor - O(n0), which only proves it for frozen excess < n0; not proved.
      [D] Relation to (O) of section 166: a level-2n configuration with exponents J folds (x -> x^2) to the level-n configuration with the
      same exponents mod 2n, so the integer chain is one preimage chain of the fold.  Above n* the freeze is the octave rule with equality
      along it (no seed is met), and it gives (O)'s nonvanishing direction ("a nonzero fold has a nonzero preimage") along that chain once
      lambda is finite; below n* (the seeds' birth levels) the fold can raise the excess (80 -> 112), the exception (O) allows.
  (25) The characteristic-2 statement for G: B_J / 2 mod 2 is never zero, by its top coefficient; its order lambda is not a sigma5-type order.
      [P] Content 2 and the char-2 model.  Write q_j for the real Pell coordinates (alphabet eta = x + 1/x) and p_j = i P_j for the imaginary
      ones (alphabet i(x - 1/x)); P_j has the same recursion with signs from i^2 = -1, and x - 1/x = x + 1/x mod 2, so P_j = q_j + 2 R_j with
      R_j integral.  Then B = q2 P1 + P2 q1 + 2(N - 1) q1 P1 = 2 q1 q2 + 2(q2 R1 + q1 R2) + 4(...), so B = 0 mod 2 and, N being odd,
            B / 2 = q1 q2 + q2 R1 + q1 R2   (mod 2).
      [T] exact on the seven-point lifts tested; but the three terms have orders 28, 26, 26 (relative to 4N + E_min) against lambda = 48 ... 128:
      the char-2 model is itself a deep cancellation, with no single leading term.
      [T] Not a sigma5-type function: the char-2 skeleton of S1 (ord S1 mod 2 - 20 - E_min) is 44 on every integer lift of the seven-point set,
      and so is the spectator-weighted committee sum sum_S Vand(eta_S) prod_(k not in S) w_k mod 2, while lambda - 4N - E_min is 48 ... 128;
      B/2 mod 2 is not equal to that committee sum (the five-point units are not 1 mod 2; B_5/2 is not divisible by Vand mod 2).  So
      lambda = skeleton + u_frozen with u_frozen = 4, 36, 52, 60, 84 here, and the uniform law for sigma5 does not bound lambda by itself.
      [T] Top-coefficient law.  With k_1 < ... < k_N, the highest power of x in B_J is x^D, D = 2 sum k + 2 k_N + k_(N-1) - 2 k_1 - k_2, with
      coefficient 2 (-1)^((N-5)/2), and the lowest is x^-D with coefficient of the same size (B_J(1/x) = -B_J(x), reality): on the three named
      sets, 200 random sets with N in {5, 7, 9} and exponents < 1024, and 20 random sets with N = 5 ... 15 (harness: 12 sets, N = 5 ... 13).
      [C] Proof sketch: the heaviest monomial of q2 p1 + p2 q1 (the product of the leading Pell monomials y_N^2 y_(N-1) ... y_2 of F_N and
      y_N^2 y_(N-1)^2 y_(N-2)^2 y_(N-3) ... y_2 of K_(N-1)) cancels because its two contributions carry i^N (1 + i^2) = 0; the survivors at the
      next weight D carry i^a (1 - i^2) = 2 i^a.  Not written out for general N.
      [P] Consequences, given the top-coefficient law: B_J / 2 mod 2 != 0 for every J, so lambda(J) <= 2D(J) < infinity, and for every level
      n > lambda(J) the Newton minimum n + lambda is unique (odd coefficients: none; v2 >= 2: >= 2n), so G != 0 with excess
      lambda - 4N - E_min at every level n > n*(J), n*(J) <= lambda(J) <= 2D(J).  What remains is exactly the finitely many levels below n*(J),
      which contain the birth levels of the seeds: the trivial bound n* <= 2D(J) (about 4 sum k) is far above the level where J lives, and
      "freeze by the second level" (claim 24) is still [C].
  (26) The 2-adic Newton polygon of B_J(1 + T) (points (j, v2(c_j)), lower hull; v(2) = 1, v(zeta_2n - 1) = 1/n).
      [T] Segments (j0, j1, -slope): seven points lift 0: (6,12,1/2) (12,20,3/8) (20,52,1/4) (52,68,1/16) (68,132,1/32) (132,196,1/64);
      eleven points: (12,68,1/4) (68,76,1/8) (76,92,1/16) (92,124,1/32) (124,188,1/64); nine points: (10,12,1/2) (12,60,1/4) (60,92,1/16)
      (92,116,1/24) (116,180,1/32).  The right endpoint of the last segment is at height mu = 1 and abscissa lambda (196, 188, 180).
      [P] Cluster criterion (standard Newton polygon theory over Q2):
        - a segment of slope -s of length L is a factor of B_J(1 + T) over Q2 of degree L whose roots all have valuation s; since the product
          of those roots has integral valuation, L s is an integer, so L is a multiple of the denominator of s (checked: all segments);
        - B_J(zeta_2n) = 0 iff Phi_2n(x) divides B_J (Phi_2n is irreducible over Q), which needs n roots of valuation 1/n: a segment of
          slope exactly -1/n of length >= n;
        - at level n the Newton function n v2(c_j) + j is n times the supporting line of slope -1/n; its minimum is attained once (Theorem A
          of o026qp, v(G) read off the polygon) iff no segment has slope -1/n.  Levels with such a segment are the kink levels (seven
          points: 2, 4, 16, 32, 64; eleven points: 4, 8, 16, 32, 64; nine points: 2, 4, 16, 32);
        - above the last kink (n > 1/(smallest slope)) the line touches only the endpoint (lambda, 1): the freeze of (24), from 128 for seven
          and eleven points and from 64 for nine;
        - at a kink level the true value is the polygon value plus the cluster's closeness:
            v(G) = polygon value + sum over the cluster's roots r of (n v(zeta_2n - 1 - r) - 1) ticks, and by Galois symmetry
            v(Res(B_J, Phi_2n)) = n v(B_J(zeta_2n)).  This is the general form of the r1 / u0 resonance of (15) to (17).
      [T] At n = 64 the cluster is the segment of slope -1/64 and length exactly 64 = n on both named sets; polygon excess 80, true excess 112
      (seven points, closeness 32) and 184 (eleven points, closeness 104).  Every other level tested (2 ... 256) behaves as stated.
      [P] Digits (Lucas): c_j / 2 = sum_m (b_m / 2) C(m, j), so with x^D B_J / 2 mod 2 = sum_(m in M) x^m (all m >= 0 after the shift, which
      Theorem A allows): lambda = min{ j : #{m in M : j is a binary submask of m} is odd }.  Checked on the seven-point set.  The next layer
      (v2(c_j) = 2, the tie at j_2 that makes 64 a kink) is a mod-8 binomial statistic (Davis-Webb / Granville) of the same exponents and is
      not characterised here [C].
  (27) The top-coefficient law: a characteristic-2 Wronskian, proved for N <= 11; kinks at the birth level.
      [P] Mod-4 reduction.  B = q2(eta) q1^-(eta') + q2^-(eta') q1(eta) + 2(N - 1) q1(eta) q1^-(eta'), eta_j = x^k + x^-k, eta'_j = x^k - x^-k,
      where q^- = sum_d (-1)^((d-1)/2) q^(d) over the homogeneous parts (all of odd degree d, N odd; (25)).  The parts are q1^(d) = 2^((N-d)/2) F_d
      and q2^(d) = 2^((N+2-d)/2) K_(d-3) (section 60); a pair (d, d') carries 2^((N-d')/2 + (N+2-d)/2) times (s_d' X(eta, eta') + s_d X(eta', eta)).
      Only (d, d') = (N + 2, N) has power 2^0, and there s_(N+2) = -s_N; the pairs with power 2^1, (N + 2, N - 2) and (N, N), have equal signs,
      so they are 2 (X + X) = 4 X + 2 (X(eta, eta') - X(eta', eta)) = 0 mod 4 (eta - eta' = 2 x^-k); the last term is 0 mod 4 (N - 1 even).  Hence
          B = s_N [A(eta) C(eta') - A(eta') C(eta)] = 2 s_N sum_j x^(-k_j) (C d_j A - A d_j C)(eta)   (mod 4),
      A = K_(N-1) = e3 e_(N-1) - e2 e_N, C = F_N = e1 e_(N-1) - e_N, s_N = (-1)^((N-1)/2), and over F2
          B_J / 2 = sum_j x^(-k_j) d/d eta_j (K_(N-1) F_N)(eta)   (mod 2),
      a Wronskian of the two leading Pell forms along the quarter-turn direction (section 60's D).  [T] exact on 15 random sets (N = 5, 7, 9).
      [P] for N = 5, 7, 9, 11 (finite verification in independent variables y_j = x^(k_j)): over F2, K_(N-1) F_N = sum of eta^g,
      g = 2 + 1_T + 1_i - 1_l - 1_l' (|T| = 3, l not in T, i != l'); expanding W = sum_j y_j^-1 d_j(K F)(y + 1/y) mod 2, the support (1920, 53760,
      774144, 8110080 vectors; N = 11 by the scratch run topproof.py, about 6 minutes, the harness redoes N = 5, 7, 9) contains e* = (0, 1, 2, ..., 2, 3, 4) with coefficient 1 (unique decomposition T = {2, N-1, N}, l = l' = 1, i = N,
      j = 2), and every support vector has all tail sums sum_(l>=m) f_l <= those of e*.  Since w(f) = sum_m (k_m - k_(m-1)) tail_m(f) (k_0 = 0)
      for 0 < k_1 < ... < k_N, e* is the unique heaviest monomial: the top power of x in B_J/2 mod 2 is x^D, D = w(e*) = 2 sum k + 2 k_N
      + k_(N-1) - 2 k_1 - k_2, with odd coefficient.  So B_J / 2 != 0 mod 2 for every admissible J with N <= 11 (exponents taken positive
      and distinct, which representatives allow).  [C] for general N: the heavier candidates (e.g. (-1, 1, 2, ..., 3, 3, 4), heavier by
      k_(N-2) - k_1) must cancel in pairs; verified only through N = 11.  [T] the exact value 2(-1)^((N-5)/2).
      [T] Kinks at the birth level (integer lifts at n = 64): a kink occurs exactly when two lattice points lie on the supporting line, (j_2, 2)
      and (lambda, 1); the cluster is then one height unit long, so its length is exactly n [P: slope -1/n, height drop 1].  Seven points:
      no kink on the 48 lifts with excess 48 / 80; kink on the other 16, true excess 96 / 104 / 112 against polygon 80 (closeness 16, 24, 32).
      Eleven points (every 16th lift): closeness 16, 24, 40, 104.  80 random two- and three-pair seeds of seven and nine points at 64: no kink
      at their birth level, true excess = frozen excess on all.  [C] not done: the distance of the cluster factor from Phi_2n(1 + T)
      (Eisenstein comparison) and the mod-8 digit characterisation of when (j_2, 2) lies on the line.
  (28) [P] The top law for every odd N >= 5: B_J / 2 is not 0 mod 2, so G != 0 at every level above n*(J).
      Work over F2 with y_j = x^(k_j), 0 < k_1 < ... < k_N (admissible exponents are distinct and may be taken in [0, 2n)), eta_j = y_j + 1/y_j,
      rho_j = 1/eta_j (a series with top y_j^-1), e_k = e_k(eta), eps = sum_j rho_j, S = sum_j y_j^-1, and the derivation D = sum_j y_j^-1 d/d eta_j
      (so D eta_j = y_j^-1, D rho_j = y_j^-1 rho_j^2, D(eps^2) = 0).  By (27), B_J / 2 = D(K_(N-1) F_N) mod 2.
      Step 1 (reciprocal form).  e_(N-1) = e_N eps, so K_(N-1) = e_N (e3 eps + e2) and F_N = e_N (e1 eps + 1) mod 2, and since D(e_N^2) = 2(...) = 0,
          B_J / 2 = e_N^2 D(Q),   Q = e1 e3 eps^2 + (e3 + e1 e2) eps + e2,
          D(Q) = R + D(e3 + e1 e2) eps + D(e2),   R = eps^2 D(e1 e3) + (e3 + e1 e2) D(eps).
      Step 2 (pairing; this is the cancellation of the naive top).  Using e2 = e2^(a) + eta_a e1^(a), e3 = e3^(a) + eta_a e2^(a) (superscript (a):
      without point a) and S + y_a^-1 = S^(a):
          R = sum_a [ rho_a^2 S^(a) e3  +  rho_a^2 e1 sum_(j != a) y_j^-1 e2^(j)  +  y_a^-1 rho_a e1 e1^(a) ].
      The two tops of eps^2 D(e1 e3) and (e3 + e1 e2) D(eps), both -3.1_1 + 1_(N-1) + 2.1_N, are the j = a terms that this rewriting removes.
      Step 3 (dominance).  Order exponent vectors by tail sums (f <= g iff sum_(l>=m) f_l <= sum_(l>=m) g_l for all m); then
      w(f) = sum_m (k_m - k_(m-1)) tail_m(f) is strictly larger for the dominant vector, and a product of factors with tail-dominant tops of
      coefficient 1 has the sum of the tops as tail-dominant top, coefficient 1.  Tops: eta_j -> 1_j, rho_j -> -1_j, e_k -> 1 on the top k
      indices, S^(a) -> -1 at the least index != a, sum_(j != a) y_j^-1 e2^(j) -> the term with j the least index != a.  With
      f* = -2.1_1 - 1_2 + 1_(N-1) + 2.1_N (tails 2, 3, ..., 3, 2, 0 from m = N down to m = 1):
        - the term rho_1^2 e1 y_2^-1 e2^(2) has top exactly f*, coefficient 1;
        - every other term of R has top strictly below f*: rho_1^2 S^(1) e3 (f* minus it is 1_N - 1_(N-2)); for a >= 2, rho_a^2 S^(a) e3
          (difference -1_1 - 1_2 + 2.1_a + 1_N - 1_(N-2)) and rho_a^2 e1 sum y_j^-1 e2^(j) (difference -1_1 - 1_2 + 2.1_a); the last term
          (difference -2.1_1 - 1_2 + 1_(N-1) + 2.1_a, or -2.1_1 - 1_2 + 3.1_N for a = N); all differences have nonnegative tails, not all 0;
        - D(e3 + e1 e2) eps is dominated by -2.1_1 + 2.1_N and D(e2) by -1_1 + 1_N, both strictly below f*.
      So D(Q) has the unique heaviest monomial y^(f*) with coefficient 1, and B_J / 2 = e_N^2 D(Q) has the unique heaviest monomial
      y^(e*), e* = 2.1 + f* = (0, 1, 2, ..., 2, 3, 4), coefficient 1: the top power of x in B_J / 2 mod 2 is x^D, D = 2 sum k + 2 k_N + k_(N-1)
      - 2 k_1 - k_2.  Hence for every admissible J (odd N >= 5), B_J / 2 != 0 mod 2, lambda(J) <= 2D(J), and by (24) G != 0 with excess
      lambda - 4N - E_min at every level n > n*(J).  The step from (27)'s identity uses the section 60 degree structure, checked on 15 sets.
      [T] The top bit of B_J / 2 mod 2 sits at x^D on random sets with N = 13, 15, 17, 19, 21 (harness), besides (25) and (27).
      Not done: the cluster factor at a kink (factoring the degree-n segment over Q2 and comparing with Phi_2n(1 + T)).  What remains for CORE2
      is the levels below n*(J), in particular the kink levels where a slope -1/n segment of length n sits on the supporting line.
  (29) The negacyclic (antiperiodic transfer) matrix: its Smith form, zone folding, and Fox congruences carry no information beyond v(G).
      Setup: beta = B_J mod (x^n + 1) and C the n x n negacyclic matrix of multiplication by beta on Z[x]/(x^n + 1) = Z[zeta_2n]; its
      eigenvalues are B_J at the primitive 2n-th roots, v2(det C) = v2 N(B_J(zeta)) = v(G) (ticks; residue degree 1), and |det C| = |Res(B_J, Phi_2n)|.
      [P] Smith form.  Over Z2, coker C = Z2[zeta]/(beta) = Z2[zeta]/pi^v with v = v(G) (Z2[zeta] is a DVR, beta = pi^v unit), and with
      Z2[zeta] = sum_i Z2 pi^i (i < n), pi^n = 2 unit, this is (Z/2^(q+1))^r + (Z/2^q)^(n - r), v = qn + r.  So the elementary divisors are spread
      evenly and are a function of v(G) alone: no cluster of large divisors, no Bockstein pairs.  [T] exact SNF mod 2^(q+3) at n = 64: seven
      points lifts 0 / 1 / 8 (v = 292, 228, 228: divisors 2^5 x 36 + 2^4 x 28, 2^4 x 36 + 2^3 x 28), eleven points (v = 356: 2^6 x 36 + 2^5 x 28).
      [P] Zone folding.  Every exponent of B_J is 2 mod 4 ([T] on all cases; it is the sigma-oddness of G), so B_J = x^2 h(x^4): the polyphase
      coupling B_o is exactly 0, and v_n(G) = v_n(h(zeta_2n^4)) = 4 v_(n/4)(h(zeta_(n/2))), the level-n certificate is level-n/4 data of h with no
      gap term (the "lives two rungs down" of section 25, and v(G) = 0 mod 4).  The next split, h = h_e(z^2) + z h_o(z^2), i.e. the exponents
      2 and 6 mod 8 (the two eigen-channels of the eighth turn sigma_(1+n/4), eigenvalues +-i): [T] both channels sit at exactly v(G) - 4 on
      all four cases, so the coupling is as deep as the diagonal and they tie, G gaining exactly the half byte 4 (the channel lemma's
      0 / 4 mod 8).  The Feshbach/Schur reduction therefore gives no depth recursion: the coupling is not deep.  [X] for this route.
      [P] Fox congruences.  Res(f, Phi_2n) = N(f(zeta)) has 2-adic valuation v_pi(f(zeta)) (totally ramified), so a congruence for Res mod
      2^m only decides whether v(f(zeta)) < m; at a kink level v(G) is at least the polygon value, so any congruence below that precision
      is satisfied by Res = 0 as well.  No congruence mod 4 or 8 (on B_J/2 or on the cluster factor) can obstruct Phi_2n | B_J; an
      obstruction must reach precision v(G) itself.  [X] for this route as an obstruction.
  (30) The Hilbert-symbol / square-class test of the half-byte channel: negative.
      [P] Characters through the norm are trivial.  G = i zeta^2 h(zeta^4) (claim 29) lies in mu * L, L = Q2(zeta_(n/2)) of index 4, and the
      Galois group of K/L acts on G by +-1; so N_(K/Q2)(G) and N_(K+/Q2)(G) are +- fourth powers of norms from L, and for the leading unit
      eps_G = G / pi^v every Hilbert symbol (eps_G, a)_K = (N eps_G, a)_Q2 with a in Q2^x carries only a sign.  [T] N_K(eps_G) = 1 mod 8 and
      N_(K+)(eps_G) = 1 mod 8 (determinants of the multiplication matrices on Z[zeta] and Z[zeta + 1/zeta]) on 120 random seeds at level 32
      and 140 at 64 (nine of them misaligned; scratch runs hilb.py, hilb2.py).
      [P] The K-digits of eps_G below pi^n are square-class blind: O/pi^k = F2[pi]/pi^k for k <= n, units mod squares are read from the
      odd-position digits (u = A^2 + pi B^2, invariant B/A), and these vanish on every case [T] (100 seeds at 32, 80 at 64), as they must
      for an element of mu * L up to a unit power (scratch hilb3.py; the harness re-checks 32 seven-point lifts).
      [T] / [X] In the adapted field (h at zeta_(n/2), uniformizer zeta_(n/2) - 1, v(G) = 4 v(h), v(h) odd), the first three odd invariants
      chi_1, chi_3, chi_5 vary freely (scratch hilb4.py, hilb5.py): on random seeds at 64 and 128 both values occur for aligned and misaligned skeletons; on the named
      sets they are not functions of the flag level (seven points, excess 96: (1,0,0) and (1,1,1); eleven points, excess 72: (1,0,0) and
      (1,1,1); 96: (0,0,0) and (0,1,0)).  So no quadratic character of the leading unit predicts the channel (aligned against half-byte),
      the flag level or the excess mod 16 on these data: the half byte is not a reciprocity / square-class phenomenon at this precision.
  (31) Is the excess computed by a finite automaton reading the exponents' binary digits?  (Framework section 0 and o026gp read.)
      [P] The accident predicate is regular for each fixed N.  G = sum_alpha w_alpha zeta^(alpha.k + s_alpha n/2) over the finitely many monomials
      alpha of Phi_N (exponents in [-4, 4], o026gp (5); i written as the shift n/2), and G = 0 at level n iff the wound counts are antipodally
      balanced, u_e = u_(e+n) for all e (o026gp (2)).  That balance is a function of the collision pattern: for each difference
      delta = alpha - alpha' (entries in [-8, 8]) and shift, whether delta.k = c n/2 mod 2n.  Reading the digits of k_1 ... k_N least-significant
      first, each delta.k is produced with a carry bounded by sum |delta_j| <= 8N, and "delta.k = c n/2 mod 2^(M+1)" is decided at the end
      of the word (length M + 1, level n = 2^M) by "all digits below M - 1 zero, then the two digits of c".  So {admissible digit strings with
      an accident at their own level} is a finite Boolean combination of regular languages, hence regular; for each fixed N the question
      "does some admissible configuration at some level have G = 0" is the emptiness of a regular language: decidable, by one finite
      computation valid at every level, birth levels included.  The automaton is astronomically large (states: cells of the arrangement
      {delta.x in Z} on the torus [0,1)^N plus zero flags, over all differences of the monomials of Phi_N; 8602 monomials already at N = 5),
      so this is a decidability statement, not a computation.  [P] the carries are bounded (above); what grows is elsewhere:
      [P] / [T] The excess itself is not a finite-state output: its range grows with the level, N = 7 maximal excess 16 at 32 (all 1024
      configurations, one lift-row, excess 16 everywhere), 112 at 64 (section 115, exhaustive), 144 at 128 (section 131); N = 5 has excess 0
      identically (the five-point lemma; [T] 440 configurations at 32 and 64), the trivial one-state automaton, while v(G_5) - n - 20 = E(S)
      = sum of 2^v2(k_a - k_b) is 2-regular (state: the partition of the points by agreement of their low digits, the cherry tree).  The
      growing quantity is the Newton / Lucas data (lambda, j_2, the order ord of o026gp (4) over a level-dependent position set), not the
      carries.  [C] Whether "excess >= e" for fixed e, or "excess >= c n", is regular is open: its precision grows with n and E_min.  The
      Myhill-Nerode count across levels was not measured (the level-128 census at N = 7 is out of reach here).
  (32) Deciding N = 7 at every level: what the reductions give and what blocks.
      [P] The accident levels of each N form an ultimately periodic set of exponents M (n = 2^M): the lengths of the words of a regular
      language (claim 31) are ultimately periodic, with threshold and period bounded by the number of states.  That number is the
      obstruction (cells of the arrangement {delta.x in Z} over all monomial differences of Phi_7, times zero flags), so no usable threshold.
      [P] The window of (24)-(28) is not a reduction for a configuration's own level: a level-n configuration is an integer set J with
      exponents < 2n, and the window statement "G != 0 for n' > n*(J)" concerns the same integers at higher levels; at its own level an
      accident needs lambda(J) >= n (the F2 shadow: (x + 1)^n | B_J/2 mod 2), which is no restriction, because lambda >= 4N + E_min and E_min is
      comparable to n.  [P] Necessary condition at level n, usable as a filter: B_J/2 mod 2 folded mod x^n + 1 vanishes (every residue mod n is
      hit an even number of times by the F2 Wronskian of (27)), i.e. v(G) >= 2n.
      [X] The collision pattern is not a function of the cherry tree.  {1, 5, 9, 13} and {1, 5, 9, 29} have the same tree (pairwise
      v2 of differences equal), but at level 32 the parallelogram relation 1 + 13 = 5 + 9 holds in the first (difference delta = (1, -1, -1, 1)
      collides) and fails in the second (1 + 29 - 5 - 9 = 16, not 0 mod 64).  So an automaton over tree shapes plus bounded digits cannot see
      the collisions of Phi_7's monomials; the state must carry the linear relations among the exponents (the arrangement cells), which is
      why the state count is not bounded by the tree count.  (Section 164's octagon tie is such a parallelogram.)
      [T] Status of N = 7 by direct computation: no accident at level 32 (all 1024 configurations, excess 16), level 64 (all 11,440 class sets
      x 128 lifts, section 115), and at 128 on every seed with all lifts and every non-seed with five lifts (section 131).  [D] Cost of the
      next finite checks: level 128 with all lifts is 105,183 Galois necklaces x 64 lift patterns = 6.7 M certificates, about 7 ms each in
      this Python model, about 3.3 hours on 4 cores (feasible, not run here); level 256 is about 9.7 M necklaces x 128 lifts, about 10^7 core
      seconds (not feasible).  So N = 7 at every level is not decided: what blocks is the unbounded level, for which no proved reduction to
      finitely many levels exists (the octave rule (O) of section 166 would give one; it is [T]).
  (33) The octave rule (O) of section 166 in the language of B_J: it holds off kinks.
      Fold: X at level n with integer exponents J (k < 2n) folds to X^2 at level n/2 with the same integers, so G(X) = i B_J(zeta_2n) and
      G(X^2) = i B_J(zeta_n): one polynomial read at consecutive fold points, the integer chain read downward (claim 24's remark).
      [P] Monotone polygon.  phi(m) := min_j (m (v2(c_j) - 1) + j) is nondecreasing in m, because the 2-content of B_J is 2 (claim 25) so every
      v2(c_j) >= 1 and every line has slope >= 0.  For every level m, v_m(G) - m >= phi(m) (ultrametric), with equality unless m is a kink of
      B_J (claim 26).  For a collision-free fold (no quarter-turn pair at level n), E_min is the same in ticks at n and n/2, so
          excess_(n/2)(X^2) = phi(n/2) - 4N - E_min  <=  phi(n) - 4N - E_min  <=  excess_n(X)      whenever n/2 is not a kink,
      and G(X) != 0 whenever n is not a kink (Theorem A).  So (O) in its safe form (the fold does not increase the excess, and a nonzero
      fold has a nonzero preimage) holds at every collision-free fold whose two levels are not kinks of B_J; it holds with equality (the
      freeze) when lambda is the minimiser at both levels.  This is the "off ties the fold never gains" of section 200, now with the
      nonvanishing direction attached.
      What remains of (O) is exactly the kinks: a fold that lands on a kink can raise the excess (seven points, level 128 -> 64: 80 -> 112, the
      seed birth), and nonvanishing at a kink level is the cluster question of (26).  So (O) reduces to "every kink of B_J along the chain is
      a seed birth or a bounded transient, and the cluster there is not Phi_2n": the (B) and (D) obligations of section 178, nothing new.
      [T] 60 random seven- and nine-point integer sets at 64 (scratch octave.py): 17 collision-free folds off kinks, all non-increasing;
      nine points: no kink at 64, the fold 128 -> 64 keeps 72.  Harness: the named chains.
      [P] Propagating the F2 filter across a lift.  Over F2, a lift y_a -> y_a x^n gives f(y_a x^n) = f + (x^n + 1) y_a d_a f + (x^n + 1)^2 (...), so
      B_J'/2 = B_J/2 mod (2, x^n + 1) (the lift is invisible to the level-n filter) and B_J'/2 = B_J/2 + (x^n + 1) sum_(a lifted) y_a d_a (B_J/2)
      mod (2, (x^n + 1)^2): the level-2n filter for J' ((x^n + 1)^2 | B_J'/2) holds iff (x^n + 1) | B_J/2 and (x^n + 1) divides
      B_J/2 / (x^n + 1) + sum_a y_a d_a(B_J/2).  The sign flips are invisible at the first digit and enter at one turn, as a derivative.
  (34) The kink cluster against Phi_2n: a half-turn parity lemma.
      Setting: level n = 2^M, tau = zeta_2n - 1 (v(tau) = 1 tick), P(T) = x^D B_J at x = 1 + T, c_j its Taylor coefficients, N(j) = n v2(c_j) + j,
      and a kink: the minimum N_tie of N is attained exactly at j_2 (v2 = 2) and lambda = j_2 + n (v2 = 1).  Offsets o_j = N(j) - N_tie.
      [P] tau^n = -2 w with w = 1 + sum_(0<i<n) (C(n,i)/2) tau^i, and v(w - 1) = n/2 exactly (C(n,n/2)/2 is the only odd one, by Kummer).
      [P] Two terms at the same offset have j' = j + d n (heights differing by d); their sum is tau^j 2^h ((u_j +- u_j') - (+-) u_j' (w^d - 1)), so it
      cancels to at least n/2 deeper, exactly n/2 deeper when d is odd.  Groups of equal offset with odd size keep their depth (residue field F2).
      Hence the kink pair (j_2, lambda), d = 1, cancels by exactly n/2: v(c_j2 tau^j2 + c_lambda tau^lambda) = N_tie + n/2.
      [P] Half-turn parity lemma.  Let o* be the least offset o <= n/2 whose count is odd, where at o = n/2 the kink pair's residual counts
      once.  If o* exists, then G != 0 at the kink and v(G) = N_tie + o*: the closeness (true minus polygon excess) is o* <= n/2.  If every
      offset <= n/2 has even count, the closeness is > n/2 and is decided one layer down (the residuals of the cancelling pairs at o + n/2).
      [T] Integer lifts at n = 64: all 16 seven-point kink lifts are covered (closeness 16, 24, 32, each equal to o*); eleven points
      (every 4th lift, 31 kinks): 28 covered (closeness 16, 24, 32 = o*), 3 not covered, closeness 40, 48 and 104 (the deepest lift), where
      all offsets <= 32 have even count.  (Scratch cluster.py.)
      So a kink can be an accident only if every offset up to the half turn cancels in pairs; the remaining kinks are the doubly
      cancelling ones, where the question repeats one half turn deeper.  This is the class (W*) of section 178 bounds by n/2 past the
      fully open piece: the lemma proves (W*)'s inequality on the covered class.  An exact-divisibility obstruction for the doubly
      cancelling class is not found: Phi_2n | B_J there would need the second layer (pair residuals plus the terms at offsets in
      (n/2, n)) to cancel as well, and so on, one half turn at a time.
  (35) Iterating the half-turn lemma: the second layer decides 40 and 48, the descent is exact evaluation, and it does not terminate in an
      obstruction.
      [T] Second layer, computed exactly (scratch layer2.py; harness: three eleven-point lifts).  Group the terms c_j tau^j by offset, sum each group
      exactly in Z[zeta], and record the residual offset of each group sum.  On the doubly cancelling kinks the least residual offset with
      odd count is 40, 40 and 48 where the true closeness is 40, 40 and 48 (lifts 172 and 444 among them), but it is 80 on the deepest lift,
      where the closeness is 104: there the residuals at equal offsets cancel again (third layer).  In every case the kink pair's residual
      (offset 0, two terms -> 32) meets the residual of the three-term group at offset 32 (-> 32), and these two cancel: that is what
      "doubly cancelling" means concretely.
      [P] Why layer 1 has a horizon and layer 2 has none.  In layer 1 the summands are monomials c_j tau^j, and equal offsets force
      j' - j = 0 mod n, so a cancelling pair goes at least n/2 deeper (claim 34).  From layer 2 on the summands are group sums, general
      elements of Z[zeta]; two of them at equal valuation can cancel by a single tick, so "least odd offset" is not protected by any horizon.
      It held at 40 and 48 here, but it is not a law [X].
      [P] / [X] Termination as an obstruction.  The hierarchical grouping is exactly the evaluation of P(tau) = B_J(zeta_2n) (it ends at the
      reduced representative mod Phi_2n(1 + T), whose valuation has no ties since its exponents are distinct mod n).  G = 0 is the case where
      every layer cancels, and nothing in the descent forces some layer to have an odd count: the multiset of summands does not shrink
      (each residual is a new element, and the reduction tau^n = -2w spawns new terms).  So the iteration decides each given kink, but it does
      not prove that no kink is an accident; (O) is not completed by it.  What would complete it is a structural reason why some layer is odd,
      for example a proof that the kink pair's residual and the offset-n/2 group cannot both be present with equal leading digits.
  (36) The doubly cancelling kinks and the exact zeros below them (R1).
      [T] Seeds carry their lower-level exact zeros as cyclotomic factors.  Over Z (division checked modulo two primes near 2^26):
      eleven points, every lift tested: B_J = (x^32+1)(x^16+1)(x^8+1)(x^4+1)^14 (x^2+1)^3 (x+1)^3 Q;  seven points: B_J = (x^32+1)^2 (x^16+1)
      (x^4+1)^8 (x^2+1)^3 (x+1)^3 Q.  These are the exact zeros of the folds (section 116: antipodal pairs factor out, G_3 = 0), i.e. the seed
      is a square root of an exact zero, here in B_J's own factorisation.  [P] Since v(zeta_2n^m + 1) = m ticks for m < n, each factor x^m + 1
      contributes m ticks, so v(G) = 121 + v(Q(zeta_128)) on both sets at level 64.
      [X] Factoring out the exact-zero shadow does not remove the double cancellation: Q has the same kink at 64, the half-turn lemma
      applied to Q decides exactly the same lifts as on B_J (eleven points 4, 80, 1, 12, 160, 276, 432; seven points 0, 5, 2: predictions
      equal to the true values) and leaves the same three (172, 444, 0) doubly cancelling.
      [T] / [D] The coincidence is a parity, not a pairing.  The kink pair's residual R1 and the offset-n/2 group sum R2 both start at the half
      turn whenever the group has an odd number of terms (3 on the doubly cancelling lifts and on lifts 1, 12), and then they always cancel at
      the first digit, since the residue field is F2 (any two units agree there): R1 + R2 lands at exactly one more half turn (64) or
      beyond (80).  When the group has two terms, R2 cancels internally (64 or deeper) and R1 decides.  So "doubly cancelling" is
      "the offset-n/2 group has odd size and every smaller offset even size", and what remains is the depth of R1 + R2 (64 or 80 above
      the tie) against the other second-layer residuals: on 172 and 444 another residual at 40 or 48 is odd and decides, on the deepest
      lift (0) everything below 104 cancels.  No symmetry (kappa, sigma, tau, the hole-square identity) was found to force the size or the
      depth; this was not tested beyond the parity count.
      [T] All lifts examined are seeds (four quarter-turn pairs at eleven points, three at seven), and among them both covered and doubly
      cancelling kinks occur: being a seed is not sufficient for double cancellation; necessity is untested (kinks at non-seed births did
      not occur in the samples).
  (37) The 2-power cyclotomic part of B_J: the antipodal-pair law (AP), and what is left of CORE2.
      G at level m is i B_J(zeta_2m), so G = 0 at level m iff x^m + 1 = Phi_2m divides B_J; e_m := its multiplicity.
      [P] "If" direction with multiplicity.  Let the fold of J to level m have no coincident points, p antipodal pairs and s = N - 2p singles.
      Iterating section 116, G_N = +- prod_pairs (2 - eta_a^2)^2 G_s(singles) identically on the antipodal locus, and G_1 = G_3 = 0 identically,
      so s in {1, 3} gives B_J(zeta_2m) = 0, e_m >= 1.  For s = 1, breaking any one pair leaves s' = 3 singles, so G vanishes on each of the p
      hypersurfaces where only one pair is broken; the derivative along the curve x -> x^k (every pair broken to first order) is the sum of
      those partial derivatives, hence 0: e_m >= 2.  In general e_m >= (5 - s)/2 for s <= 3.
      [T] Exact law (scratch apsurvey.py, cyclo.py; 120 random sets of 7, 9, 11 points with exponents < 256, half of them built with
      quarter-turn pairs, all levels m = 1 ... 256 without coincidences: 358 cases): e_m = 2 if s = 1, e_m = 1 if s = 3, e_m = 0 if s >= 5,
      without exception (s = 5: 40 cases, s > 5: 282).  Named sets: seven points e_32 = 2 (three pairs and a single), nine points e_32 = 2,
      eleven points e_32 = 1 (four pairs, three singles).  At levels with coincident points other factors appear (e.g. (x^4 + 1)^14 at eleven
      points, (x^16 + 1)^4 for a seven-point set with a double pair); they are not admissible levels.
      [D] So (AP) holds on the data in the sharp form "x^m + 1 | B_J iff the fold to level m has at most three singles", with the
      multiplicity (5 - s)/2; the "only if" direction at s >= 5 is exactly CORE2 for s points (G_s(rest) != 0 times the explicit factor), and
      at the configuration's own level (p = 0, s = N) it is CORE2 itself.  What remains: Q = B_J / (2-power cyclotomic part) has no factor
      x^n + 1 at an admissible level.
      [P] The F2 handle on Q: each x^m + 1 is (1 + x)^m mod 2 and monic, so Q has top coefficient +-2 and ord_(x=1)(Q/2 mod 2) = lambda(J) - sum_m m e_m;
      x^n + 1 | Q forces ord_(x=1)(Q/2 mod 2) >= n.  [T] This is not restrictive: seven points (lift 0) give 196 - 121 = 75 >= 64.  A Kronecker
      or Mahler-measure argument gives nothing here either (cyclotomic factors do not change the Mahler measure).  So the "only if" stays open.
  (38) The doubly cancelling kinks as an avoided crossing: no symmetry labels separate the two modes, and the coupling is the half-turn
      partner structure, not a second-order eigenvalue shift.
      [T] Labels.  R1 (kink pair) and R2 (offset-n/2 group) have no exact eigenvalues under sigma, tau or kappa, and their approximate labels are
      identical on lifts 172, 444 and 0 (relative depths of R - g(R): sigma 124, tau 190, kappa 4; of R + sigma(R): 64): both are sigma-even to
      depth 124, tau-even to 190, kappa-asymmetric at 4.  So no symmetry label distinguishes them: the non-crossing heuristic predicts no
      protected crossing, but it does not forbid one.  [X] "different labels" does not occur.
      [T] / [X] The splitting.  R1 + R2 lands 64 above the tie on lifts 172 and 444 and 80 on lift 0.  The problem is a sum of residuals, not a
      matrix, so there is no Schur complement and no coupling^2/gap formula; [X] for the second-order reading.  What mediates is the
      half-turn partner structure: at layer 2 a residual at offset o comes from an odd group at o itself or from a cancelling pair one
      height step apart at o - n/2 (claim 34).  Lift 0 pairs every odd group at o in {32, 40, 44, 52} with the cancelling pair at o - 32, so every
      count is even and the sum stays at 80 and below until 84 ... 104; on 172 and 444 the odd group at 40 (resp. the residual at 48) has
      no partner and decides.  So the layer-2 parity rule reads: count(o) = [group at o has odd size] + #(cancelling pairs at o - n/2 with odd
      height step); a crossing needs every count even, i.e. a perfect partner matching.  A factor x^(n/2) + 1 = Phi_n produces exactly such a
      matching (each term of the cofactor yields the two terms (j, h + 1), (j + n/2, h)), which is why the seeds' exact-zero factors
      (claims 36-37) look like crossings; but dividing them out leaves the same three lifts doubly cancelling (36).
      [D] No proof route to the only-if of (37) from this picture: the matching question at each layer is again a statement about the
      coefficients, of the same kind as G != 0.
  (39) Toward the exact multiplicities of (37): the first derivative at an s = 3 fold is a sum of five-point derivatives.
      Setting: J folded to level m with p antipodal pairs (a, a'), Delta_a = k_a' - k_a = m * odd, and s singles; f_b = 2 - eta_b^2; along the curve
      x = zeta_2m (1 + eps) each pair's partner ratio is w_a = (1 + eps)^Delta_a.
      [P] For s = 3, G vanishes identically on the antipodal locus (section 116 iterated, G_3 = 0), so its derivative along the curve is
      Sum_a Delta_a d/dw_a G = Sum_a Delta_a prod_(b != a) (-f_b^2) D_a,   D_a = d/dw G_5(z_a, -z_a w, singles) at w = 1,
      and i x B_J'(x) at zeta_2m equals this sum.  [T] exact on a nine-point set (the difference vanishes to working precision).
      [P] Parity criterion: if the least valuation among the p terms is attained an odd number of times (in particular once), the
      derivative is nonzero and e_m = 1 exactly (residue field F2).
      [T] 13 s = 3 folds (the eleven-point set at m = 32 and twelve random seven- and nine-point sets at m = 32): the least term is unique on
      7 (derivative = that term) and doubled on 6 (derivative 16 to 32 deeper but nonzero): e_m = 1 on all, as in (37).
      [T] / [C] The five-point derivative: v(D_a) = 2 E_4 + m + 4 on the majority of random four-point data at m = 16, 32, 64 (E_4 the chord
      energy of z_a and the three singles), and 8, 16 or 32 less on the rest; no closed form yet, so the parity criterion is not yet reduced to
      energies.
      [P] (sketch) For s = 1 the first derivative vanishes and the second is Sum_(a != a') Delta_a Delta_a' prod_(b != a, a') (-f_b^2) D_(a a'), with
      D_(a a') the mixed derivative of the five-point certificate of two near-antipodal pairs and the single: the pure second derivatives
      vanish because breaking one pair leaves three singles (G_3 = 0).  The same parity criterion over pairs of pairs gives e_m = 2.  Not
      computed here.
      [D] Consequence, conditional on the two parity criteria holding (or on the ties never cancelling completely): the 2-power cyclotomic
      part of B_J at levels without coincident points is exactly prod_(folds with s <= 3) (x^m + 1)^((5 - s)/2), and CORE2 is precisely: the
      cofactor Q has no further factor x^m + 1 at an admissible level.
  (40) The five-point derivative lemma, and the s = 3 parity criterion in energies.
      [T] For a point z_a and three singles s_1, s_2, s_3 at level m (distinct classes mod m), D_a = d/dw G_5(z_a, -z_a w, s_1, s_2, s_3) at w = 1 has
            v(D_a) = m + 20 + E_ss + 2 E_as,
      E_ss the chord energy among the singles and E_as = sum_s 2^v2(k_s - k_a) the energy from z_a to the singles: the five-point lemma's value
      for the committee {z_a, -z_a, singles} with the pair chord removed (the partner -z_a has the same chords to the singles as z_a).  Exact
      on 45 random cases at m = 16, 32, 64 (scratch dform3.py).  The earlier fit 2 E_4 + m + 4 agrees with it exactly when E_ss = 16; that is
      the source of the 8, 16 and 32 "exceptions" of (39).
      [P] (sketch) For w = zeta^d with d = 0 mod 4 and v2(d) = t above every v2(k_s - k_a), the configuration is admissible and the five-point
      lemma gives v(G_5(w)) = m + 20 + E_ss + 2 E_as + 2^t, while v(w - 1) = 2^t; with G_5 = sum_(j>=1) h_j (w - 1)^j (h_0 = 0, section 116),
      this is the claimed value of v(h_1) = v(D_a) as soon as the linear term dominates in that range.  The dominance step is not proved.
      [P] given the lemma: in the derivative of (39) every term has valuation v(Delta_a) + 8(p - 1) + m + 20 + E_ss + 2 E_as(a), and v(Delta_a) = m log2 m
      and E_ss do not depend on the pair.  So the s = 3 parity criterion reads: if the least E_as(a) over the antipodal pairs is attained
      by an odd number of pairs, then e_m = 1 exactly.  [T] The predicted term valuations 292, 300, 276 match the exact ones on the
      nine-point example; in the 6 doubled cases of (39) two pairs tie in E_as and the derivative still survives 16 to 32 deeper: the tie
      is split at the next order, which is not controlled here.
  (41) [P] (Tw-formal) of o026qp is a theorem: the twist is the Euler derivative of sigma5 along the curve, and a derivative of a
      function of x + 1/x never lowers the order in characteristic 2.
      Notation of o026qp: over F2, x = 1 + T, y_k = Box_k(x) = (x^k + 1) x^(-(k-1)/2) / (x + 1) (k = 1 mod 4), sigma5 = sum_B a_B with a_B = prod_(a<b in B)
      (y_a + y_b), mu_m = (x + ... + x^(m-1))/(1 + ... + x^(m-1)) so that 1/(x^m + 1) = (1 + mu_m)/(x + 1), tau' = (x + 1) tau = sum_B a_B sum_(a<b in B) mu_((k_a+k_b)/2)
      (o026qp claims 35, 36, 40), and (Tw-formal) is ord tau >= ord sigma5 (o026qp claims 34-41, 65).
      (i) Pair identity.  With q = (k - 1)/2 (even): x y_k' = x^(1-q) ((x^q + 1)/(x + 1))^2 (char 2, k odd, q even), and
          y_p + y_r = (x^q + x^q') x^(-q-q') (x^m + 1)/(x + 1),   x (y_p' + y_r') = x (x^q + x^q')(1 + x^(-q-q'))/(x + 1)^2,   m = (p + r)/2 = q + q' + 1,
      so x (y_p' + y_r')/(y_p + y_r) = x (x^(m-1) + 1)/((x + 1)(x^m + 1)) = mu_m / (x + 1):  the pair weight of the twist is the logarithmic
      Euler derivative of the pair's chord.  Summing over committees (d/dx log a_B = sum over pairs):
          (x + 1) x d sigma5/dx = sum_B a_B sum_pairs mu_m = tau',   i.e.   tau = x d sigma5/dx.
      (ii) Order.  Box_k is palindromic, so every y_k, hence sigma5, lies in F2[u], u = x + 1/x = T^2/(1 + T) (ord_T u = 2); for f in F2[[u]],
      df/dx = (df/du)(x + 1)^2/x^2, so ord_T f' = 2 ord_u(df/du) + 2 >= 2(ord_u f - 1) + 2 = ord_T f, with equality iff ord_u f is odd.
      Hence ord tau = ord sigma5' >= ord sigma5 for every configuration: (Tw-formal) holds, sharp exactly when ord_T sigma5 = 2 mod 4, and
      otherwise ord tau - ord sigma5 = 2(i - r), r = ord_u sigma5 (even) and i the least odd exponent of sigma5 in u: the values 2, 6, 10, ...
      of o026qp claim 41.  So the "residue field of the fold" of o026qp claim 64 is the Euler field along the curve, and the parity of
      ord_u sigma5 (the sine bit in the u-coordinate) is the whole content.
      [T] tau' = T x sigma5' exactly on 300 random configurations (N = 5, 7, 9, classes j < 32); sharp on 9, all with ord sigma5 = 2 mod 4,
      and not sharp on the 291 with ord sigma5 = 0 mod 4; the pair identity on 50 random pairs.  (Scratch twproof.py; the harness uses
      o026qp's own F2 series.)  With claims 34-58 of o026qp, link (C) then needs only (F') above 3n/4 and T''s Newton deficit < n.
  (42) The kink clusters on the fold tree (Berkovich line around zeta): root distances, closeness, and why "doubly cancelling" is not tree
      agreement.
      [P] The cluster is one Galois orbit: a Newton segment of slope -1/n and length n has residual polynomial of degree n / n = 1, so the cluster
      factor of B_J(1 + T) is irreducible over Q2, totally ramified of degree n, like Phi_2n(1 + T).  An accident is equality of the two.
      [P] Recentring: the Newton polygon of the Hasse derivatives H_j = sum_e C(e, j) b_e zeta^(e - j) of x^D B_J at x = zeta lists the distances
      v(beta - zeta) of the roots beta of B_J (slopes, in ticks) with multiplicities (lengths).  The Galois tree seen from zeta: the other
      primitive 2n-th roots sit at 2, 4, 8, ..., n ticks with multiplicities n/2, n/4, ..., 1.
      [T] Eleven points at n = 64 (j <= 200): lift 0 (closeness 104): 32 roots at 2 ticks and 32 at 13/4; lift 172 (closeness 40): 64 roots at
      13/8; lift 4 (closeness 24): 64 roots at 11/8; in each case further 124 roots at 1 tick (the cyclotomic factors of claim 36).
      [P] Closeness = sum over the n cluster roots of (distance - 1) ticks (Newton, the polygon value being the case "all at 1"): 32 + 32 * 9/4 = 104,
      64 * 5/8 = 40, 64 * 3/8 = 24, matching claims 34-35.  So the cluster leaves the Galois tree at once on 172 and 4 (all roots at less than
      the first branching distance 2), and on lift 0 it follows the first branching (32 roots at exactly 2) and then leaves (13/4 against 4).
      [X] "Doubly cancelling = the trees agree through the second branching": lift 172 is doubly cancelling but its cluster never reaches the
      first branching.  [P] Fractional distances (13/4, 13/8, 11/8 ticks) put those cluster roots outside Q2(zeta_2n), and none is within one
      turn of zeta (Krasner would then force Q2(beta) = Q2(zeta_2n)).  An accident needs a root at infinite distance, i.e. the cluster tree
      to be the Galois tree; no structural reason for the separation was found beyond computing it.
      [P] B_J(1/x) = -B_J(x), so B_J/2 mod 2 is palindromic and lies in F2[u], u = x + 1/x (as sigma5 does, claim 41): lambda = ord_T(B_J/2 mod 2)
      = 2 ord_u is even (196, 188, 180 on the named sets).  Whether the squeeze becomes a u-order comparison decided by parity is not tested.
  (43) The squeeze d(J) >= 0 in u-orders: a correction, a square root, and the alignment law as the parity of ord_u sigma5.
      Over F2, u = x + 1/x, B_J/2 = e_N^2 D(Q) (claims 27-28), ord_u e_N^2 = 2N, lambda = 2 ord_u(B_J/2) (claim 42).
      [P] Correction: S mod 2 = x^-10 (1 + x)^20 sigma5(y)^2 gives ord_T S = 20 + 2 ord_T sigma5 = 20 + 4 ord_u sigma5 (not 8 ord_u), so with
      d(J) = lambda - ord_T S - (4N - 20) (the frozen orientation term u when no carry intervenes):
            d(J) = ord_T D(Q) - 2 ord_T sigma5,   d >= 0  <=>  ord_u D(Q) >= 2 ord_u sigma5.
      [T] d = 36, 36, 0 on the seven-, eleven- and nine-point named sets (= frozen excess minus skeleton: 80 - 44, 80 - 44, 72 - 72) and 0 on ten
      random sets (scratch squeeze*.py).
      [T] D(Q) is a perfect square in F2[[T]] on all 13: D(Q) = R^2, so the squeeze reads ord_T R >= ord_T sigma5.  Aligned sets: ord R = ord sigma5
      and R = sigma5 at the leading digit; misaligned named sets: R deeper by 18 (ord sigma5 = 66, 54; ord R = 84, 72).
      [P] Misaligned <=> ord_u sigma5 odd <=> (Tw-formal) sharp (claim 41).  The skeleton is ord_T S - 20 - E_min = 2 ord_T sigma5 - E_min (no carry),
      and E_min = 0 mod 8: in a five-point committee with a even and 5 - a odd class indices j, the chords of energy exactly 4 number
      a(5 - a) in {0, 4, 6}, all other chords have energy = 0 mod 8.  So skeleton = 4 mod 8  <=>  ord_T sigma5 = 2 mod 4  <=>  ord_u sigma5 odd.
      The alignment law of section 113 (u = 0 iff aligned) is therefore: d = 0 iff ord_u sigma5 is even, and the misaligned case is exactly
      the case where the Euler derivative of sigma5 keeps its order.
      [X] / [D] "D(Q) = dF/du for a palindromic F" carries no information: every element of F2[[u^2]] is a u-derivative (of u times itself), and
      D(Q) = R^2 is one.  No identity R = unit x (sigma5 + x sigma5') holds (the ratio varies; on the misaligned sets R is 4 and 12 deeper than
      sigma5 + x sigma5', which itself cancels there to leading order).  So the squeeze is not proved; what is proved is that its sharp
      case and the alignment law are the same parity bit as (Tw-formal)'s sharp case.
  (44) Why D(Q) is a square, and its root in closed form: R = (x + 1)^2 d/dx Q(Box).
      Over F2, eta_k = x^k + x^-k and y_k = Box_k; Q(eta) = (e3 eps + e2)(e1 eps + 1), eps = sum 1/eta (claim 28), B_J/2 = e_N^2 D(Q), D = sum_j x^(-k_j) d/d eta_j.
      [P] eta_k = u y_k^2 with u = x + 1/x = (x + 1)^2/x (Box_k^2 (x + 1)^2 = x^(1-k) (x^k + 1)^2).  Q is homogeneous of degree 2, so d_j Q is homogeneous of
      degree 1 and (d_j Q)(u y^2) = u ((d_j Q)(y))^2 (Frobenius, coefficients in F2).  Hence
            D(Q) = sum_j u x^(-k_j) (d_j Q(y))^2 = [ (x + 1) sum_j x^(-(k_j+1)/2) d_j Q(y) ]^2,
      because u x^(-k) = ((x + 1) x^(-(k+1)/2))^2 (k odd): a sum of squares.  So R = (x + 1) sum_j x^(-(k_j+1)/2) (d_j Q)(y) exactly, and x^(-(k+1)/2) is
      x^(-1/2) times the conjugate root of o026qp claim 36: R is the conjugate-root field applied to Q at the Box points.
      [T] R^2 = D(Q) through 700 bits on 13 sets (scratch rform2.py, series precision raised to 900), and R = (x + 1)^2 Q(y)' exactly through 200 bits
      on all 13 (rform3.py): the conjugate-root field acts on Q(y) as the curve derivative, as it acts on sigma5 (claim 41); consistent with this,
      the translation field kills Q(y) (D_0 Q(y) = 0 on all 13, [T]) and the Euler field kills it (degree 2, [P]).
      So the squeeze is  ord_T Q(y)' >= ord_T sigma5 - 2  (Q(y) = the claim-28 quotient read at the Box points, palindromic, in F2((u))).
      [T] Equality on the 11 aligned sets, Q(y)' deeper by 18 on the two misaligned named sets.  Q(y) is not a committee sum and no identity
      tying Q(y)' to sigma5 was found (R / sigma5 varies), so the squeeze is not proved.  By the parity fact, ord Q(y)' >= ord Q(y), but ord Q(y) lies
      far below ord sigma5 (16 ... 56 against 32 ... 72), so that bound is useless here.
  (45) Q(y)' against sigma5: the root R lives on the geometric side, sigma5 on the Box side; the squeeze is a (Gamma)-type statement.
      Variables over GF(2^31): xi_k independent, y_k = c (xi_k + 1/xi_k) (the Box points, o026qp claim 36), and D_conj = sum_k xi_k^-1 d/dy_k, so that
      R = (x + 1) x^(-1/2) D_conj Q (claim 44) and, since D_1 kills the degree-12 form K F, D_conj(K F) = sum_k xi_k d_k(K F) up to D_1.
      [T] N = 5: D_conj(K F) vanishes on the geometric diagonal xi_a = xi_b (8 of 8) and not on the reflected branch xi_a = 1/xi_b (0 of 8), although
      both make y_a = y_b and kill sigma5 = Vand(y).  So D_conj(K F) carries geometric chords xi_a + xi_b, not Box chords y_a + y_b = c (xi_a + xi_b)(1 + 1/(xi_a xi_b)).
      For N = 7, 9 neither branch kills it (other committees survive, as for sigma5).
      [X] Q(y)' = sigma5 F with a universal or simple factor F: R / sigma5 varies from set to set on the curve (claims 43-44), so (x + 1)^-2, u^-1 and other
      fixed factors are excluded; the ratio D_conj(K F) / sigma5^geo(xi) (the geometric committee sum) is not invariant under xi_0 -> 1/xi_0 (0 of 8 for
      N = 5, 7, 9), so R is not a multiple of the geometric committee sum either.  The e_k-expansion of sigma5 for general N was not done.
      [D] Reading: the squeeze ord R >= ord sigma5 compares a geometric-side object with the Box-side sigma5, the two sides differing by the chord twist
      1 + 1/(xi_a xi_b) (o026qm's direction twist).  That is the shape of the Kummer note's (Gamma): geometric order >= Box order, with equality iff
      no odd-led direction is used, which is [P] only in the one-lone-point model under (H1) and [C] in general (o026qm claims 12d-12f).  The data
      match that reading: equality on aligned sets (ord_u sigma5 even, no odd-led direction), strictly deeper on the misaligned ones (claim 43).
      So the squeeze d(J) >= 0 is (Gamma) for the Wronskian quotient, not proved here.
  (46) Removing the reflected chords: the geometric committee sum is not the root R.
      In the half-angle variable s = x^(1/2) = 1 + t (so T = x - 1 = t^2), xi_k = s^k and the Box chord is y_a + y_b = c (xi_a + xi_b)(1 + 1/(xi_a xi_b)),
      c = s/(s^2 + 1), so a_B = c^10 V_xi(B) prod_(a<b in B)(1 + s^-(k_a+k_b)): the Box committee sum is the geometric committee sum
      sum_B V_xi(B) reweighted by the reflected-chord products (ord_t c = -2 and ord_t(1 + s^-(k_a+k_b)) = 2 since k_a + k_b = 2 mod 4, so each committee
      keeps its order).
      [T] (scratch geo.py, the 13 sets of claims 43-45, orders in t):
          aligned sets (11): ord sigma5^Box = ord sigma5^geo = ord R;
          misaligned named sets: ord sigma5^Box = 132, 108; ord sigma5^geo = 136, 112 (4 deeper: the odd-led extra of (Gamma), the reflected chords
          kill the deciding pair once); ord R = 168, 144 (36 deeper).
      [X] So R is not the unweighted geometric committee sum (task: R = sum_B a_B prod (1 + 1/(xi_a xi_b))^-1 w_B with w_B = 1 fails on the misaligned
      sets, where R lies 32 deeper than the geometric sum); an explicit per-committee weight w_B reproducing R was not found.  The tier
      comparison by the cherry-swap law therefore explains the first 4 of the 36 (the geometric sum's odd-led extra), not the rest; the
      one-lone-point reproduction of (Gamma) was not attempted.
  (47) [X] R1 as stated: "at a seed birth the offset-n/2 group is never odd while every smaller offset is even" (the half-turn partner
      matching is never perfect at the first fold).  Eleven points at level 64 is a seed birth (G = 0 at 32: four antipodal pairs and three
      singles, x^32 + 1 | B_J, claims 36-37), and in the integer convention of claims 34-35 its lifts 0, 172, 444 have every offset <= n/2 of
      even count with the kink pair's residual counted at n/2, closeness 104, 40, 48 > n/2.  The covered lift 4 (closeness 24) has the same
      tie (j2, lambda) = (124, 188).
  (48) [P] Palindromic Eisenstein lemma.  psi_n(u) = D_(n/2)(u + 2), the minimal polynomial of u0 = zeta_2n + 1/zeta_2n - 2 (v(u0) = 2 ticks),
      is u^(n/2) + sum_(0<k<n/2) a_k u^k + 2 with 4 | a_k, 8 | a_k for k < n/4, and a_(n/4) = 4 mod 8 (n >= 8).  Proof: psi_2n(u) = psi_n(u^2 + 4u),
      psi_8 = u^4 + 8u^3 + 20u^2 + 16u + 2, and the coefficient of u^k' in (u^2 + 4u)^k is C(k, 2k - k') 4^(2k - k'); the three properties pass
      to psi_2n term by term (for k' < n/2 every contribution has 8 | a_k or a factor 4^r with r >= 1 on top of 4 | a_k; at k' = n/2 only
      k = n/4, r = 0 survives mod 8).  Hence u0^(n/2) = -2 w0 with v(w0 - 1) = 3n/2 exactly.  Equivalently (x - 1)^n + 2 x^(n/2) = x^n + 1 mod 4,
      while T^n + 2 differs from x^n + 1 by 2(x^(n/2) + 1) mod 4: that difference is the half turn of claim 34 (C(n, n/2)/2 odd).
      Checked n = 8 ... 2048.
  (49) [P] Kummer comparison.  Write B_J = (x - 1/x) F(u), F = sum f_i u^i in Z[u] (B_J is antisymmetric), N_min = min(n v2 f_i + 2i).  Let varpi
      be a root of u^(n/2) + 2 (v(varpi) = 2 ticks) and Phi(sum_(r<n/2) c_r varpi^r) = sum c_r u0^r, an isometry of Z2-modules.  Then
      F(u0) = Phi(F(varpi)) + E with v(E) >= N_min + 3n/2, and v(E) = N_min + 3n/2 exactly at a two-point kink (the tie (i2, i2 + n/2) has
      t = floor(2i/n) of opposite parities, so its share t f_i (-2)^t (w0 - 1) u0^r is odd at the first digit).  F(varpi) is the explicit fold
      rho_r = sum_t (-2)^t f_(r + t n/2).  With closeness c = v(F(u0)) - N_min and Kummer closeness kappa = v(F(varpi)) - N_min:
      c = kappa when kappa < 3n/2 (no kink needed); at a two-point kink c = 3n/2 when kappa > 3n/2 and c > 3n/2 when kappa = 3n/2.  So an
      accident at a kink needs kappa = 3n/2 exactly.  Second order [P]: F(u0) = Phi(F(varpi) + W F1(varpi)) + O(N_min + 3n), W = sum (a_k/2) varpi^k,
      F1(varpi) = sum floor(2i/n) f_i varpi^i (Phi is multiplicative up to the factor w0 on wrapped terms).  The mod-2 shadow below a full turn is
      a parity rule: c < n is the least u-offset of odd count (pairs at equal offset sit at i, i + d n/2 and cancel by a full turn); the
      T-form of claim 34 is the same comparison against T^n + 2, whose error sits at n/2.
      [T] Eleven points, all 2048 lift words with exponents in [0, 128): 256 two-point kinks, closeness 16 + 8j on 2^(7-j) words (j = 0..6)
      and 104 on 2; c = kappa on all but the 2 deepest, which have kappa = 96 = 3n/2 and second-order value 104 = c.  The 32 words with
      c > n/2 (the half-turn "doubly cancelling" ones, lifts 172 and 444 among them) are decided by the Kummer fold; only c >= 3n/2 needs
      the second order.  Theorem A on every non-kink word.
  (50) [X] Routes (i) and (ii) of the R1 brief.  Over F2, x^m + 1 = (x + 1)^m, so "(x^m + 1)^2 | B_J/2 mod 2" means lambda >= 2m, and ord_u = lambda/2
      (claim 42): both are functions of lambda, while claim 47's four words share (j2, lambda) and have closeness 24, 40, 48, 104.  The order-2
      Galois elements (zeta -> -zeta, 1/zeta, -1/zeta) act on the cluster through B_J(-x) = B_J(x) and B_J(1/x) = -B_J(x) and preserve every
      count; the half-turn matching is the Eisenstein relation tau^n = -2w, not a group action, and it disappears in the palindromic
      coordinate (claim 49).  Doubly cancelling lift 172 has a cluster without halves (64 roots at 13/8 ticks, claim 42).
  (51) [T] Census from the horizon (scratch cen.py, palindromic coordinate, exponents in [0, 2n), all 2^N lift words, Theorem A asserted
      on every non-kink word): seven points at 32 (8 class sets, 1,024 words): no kink.  Seven points at 64, every seed birth class set
      (s <= 3: 5,040 sets, 645,120 words): 512 kinks, all on the 16 class sets of one Galois orbit (that of {1,5,9,17,33,37,49}, p = 3, s = 1),
      32 per set with closeness 16, 24, 32 (16, 8, 8), each = Kummer closeness <= n/2; no doubly cancelling kink, no zero.  Nine points at 64,
      p = 4, s = 1 (560 sets, 286,720 words): no kink.  p = 3, s = 3 (4,480 sets, 2,293,760 words): no kink.  So the half-turn doubly cancelling kinks first appear among the
      named seeds at eleven points (claim 49); seven and nine points have none at their level-64 seed births, and level 128 was not run.
      Scratch galinv.py: the 16 Galois conjugates (k -> 5k) of the eleven-point class set have identical kink data (256 kinks, the same
      closeness histogram), as the 16 seven-point kink sets do; scratch flag11.py: the eleven-point kink words form an affine subspace of
      codimension 3 in F2^11 and closeness 16 + 8j is a full affine flag inside it (one XOR condition per step), ending in the global-flip
      pair at 104.  The harness re-checks the horizon at 32, the seven-point orbit, and 24 sampled seed class sets.
      [C] R1, sharpened by claim 49: at a two-point kink of a seed birth, kappa != 3n/2, or else the second-order Kummer value lies below
      N_min + 3n (closeness < 3n).  The first alternative fails on the eleven-point top pair; the second holds there (104).
  (52) [P] / [T] Leaves.  The tournament of o026qr claim 11 is the reduction of claim 29: the leaves are the coefficients d_r of B_J mod
      (x^n + 1), and v(G) = n l_min + ord_(x+1)(sum_(r in S) x^r mod 2), S the minimal leaves, the order read by Lucas.
      [P] (a) Consecutive levels share one digit.  B mod (x^n + 1) = fold_n(B mod (x^2n + 1)) + 2 fold_n(B div (x^2n + 1)), because
      x^2n + 1 = 2 mod (x^n + 1); the ideal (x^n + 1, x^2n + 1) is (x^n + 1, 2), so beyond that digit the leaf vectors at n and 2n are
      independent (every pair with the congruence is realised).  There is no leaf recursion across the birth window beyond the octave
      digit of claim 33.
      [P] (b) Closeness is remainder against quotient.  With x^D B_J = d + (x^n + 1) q and Gauss values on the circle of zeta_2n
      (Gauss(x^n + 1) = n): at a kink N_tie = n + Gauss(q) < v(G) = Gauss(d), so closeness = v(G) - n - Gauss(q).  The leaves fix v(G);
      the kink and its depth need the quotient.
      [P] (c) Pairing from the exact zero.  If B_J = (x^(n/2) + 1) Q (e_(n/2) = 1), the leaves pair as dB_r = dQ_r - dQ_(r+n/2),
      dB_(r+n/2) = dQ_r + dQ_(r+n/2), v(G) = n/2 + v(Q(zeta)), and the minimal-leaf set of B_J is invariant under r -> r + n/2 (the "perfect
      half-turn matching", tau >= n/2) iff tau_Q < n/2, which is the generic case.  For e = 2, (1 + x^(n/2))^2 = 2 x^(n/2) mod (x^n + 1)
      forces nothing.
      [T] Eleven points (e = 1), one word per closeness class: the covered kinks (16, 24, 32) have l_Q = 3 and tau_Q = 44, 52, 60 >= 32,
      with an asymmetric minimal set; the doubly cancelling ones (40, 48, 56, 64) have l_Q = 4 and tau_Q = 4, 12, 20, 28, with a symmetric
      one; the top pair (104) has l_Q = 5 and tau_Q = 4.  So R1's matching is the generic shadow of the exact zero at n/2, and in Q's leaves
      "doubly cancelling" reads "every diameter difference of Q is = 0 mod 16".  Seven points (e = 2) have no kink beyond n/2 (claim 51).
  (53) [T] / [X] The sharpened R1 against the derivative lemma.  At an e = 1 seed birth, Q = B_J / (x^(n/2) + 1) has Q(zeta_n) =
      B_J'(zeta_n) / ((n/2) zeta_n^(n/2 - 1)), so the derivative lemma (claims 39-40) controls Q one fold down.
      [T] That value is blind to the lift word: v(x B_J'(zeta_64)) = 316 (level-32 ticks) on eleven-point kink words of closeness 16, 40,
      64 and 104 alike (lifting k -> k + n leaves x^k at zeta_n fixed and changes k x^k by a multiple of n).  The closeness, including the
      kappa = 3n/2 second order, is lift data, so [X] the second-order term cannot be expressed through B_J'(zeta_n) or the E_as data;
      dividing by the factor changes nothing either (kappa(B_J) = kappa(Q), closeness(B_J) = closeness(Q)).
      [T] Census at 64 on Galois-orbit representatives (scratch cen2.py; orbit invariance of kink data is [T], claim 51): eleven points,
      161 seed orbits, all 2048 words each: kinks on 4 orbits, all p = 4, s = 3 (e = 1); the only kappa = 3n/2 kinks are the top pair of
      the named orbit, with second-order value 104 < N_min + 3n = N_min + 192.  Thirteen points, 35 orbits x 8192 words: one kink orbit,
      p = 6, s = 1 (e = 2), closeness 8, 16, 24, 32, 40, 56 = kappa (128, 64, 32, 16, 12, 4 words), so e = 2 kinks do pass n/2 but stay at
      first Kummer order; no kappa = 3n/2 at e = 2 anywhere.
      [T] "kappa = 3n/2 => odd attainment" fails on its only instance: the least E_as of the named eleven-point orbit (16, at the pairs
      (5, 37) and (21, 53)) is attained twice, as on all four e = 1 kink orbits.  The data point the other way: among s = 3 seed orbits at
      64, none of the 240 with odd attainment (176 nine-point, 64 eleven-point) has a kink; the 180 with even attainment include the 4 kink
      orbits.  [C] (DK): at an s = 3 seed birth with the least E_as attained an odd number of times, level n is not a kink, so G != 0 on
      every lift word by Theorem A.
  (54) [P] / [T] / [C] Fold-down freeze: (DK) reduced to one char-2 inequality and one no-near-root condition.  At an e = 1 seed birth
      write B_J = (x^(n/2) + 1) Q, so lambda_B = lambda_Q + n/2 (mod 2, x^(n/2) + 1 = (x + 1)^(n/2)), and the segments of Q's polygon
      are those of B_J minus the one of slope -2/n, length n/2.
      [P] (a) Lemma.  If Q has no root beta (in T = x - 1) with 0 < v(beta) < 2/n, i.e. Q's polygon has no segment shallower than -2/n,
      then level n is not a kink and v(G) = n + lambda_B, the frozen value.  Proof: every point (j, h >= 2) of Q satisfies
      (n/2) h + j >= lambda_Q + n/2, hence n h + j >= lambda_Q + 3n/2 > n + lambda_Q; Theorem A at level n gives v(Q(zeta_2n)) = n +
      lambda_Q, and v(G) = n/2 + v(Q(zeta_2n)).  Conversely a kink puts n roots of Q at v = 1/n.
      [P] (b) Root-sum identity.  Q(1 + T) = c prod (T - beta) with v2(c) = 1 (the top law's content) and exactly lambda_Q roots in the
      open disc, so with tau' = zeta_n - 1:  v(Q(zeta_n)) = lambda_B - Def + Sur  (level-n/2 ticks), where
      Def = sum over roots with v(beta) < 2/n of (n/2)(2/n - v(beta)) and Sur = sum over roots with v(beta) = 2/n of (n/2)(v(tau' - beta) - 2/n).
      A kink contributes Def = n/2 exactly (n roots at 1/n).  So Def = 0 is (a)'s hypothesis, and with the derivative lemma's value
      v(Q(zeta_n)) = D* = n/2 + 20 + 8(p - 1) + E_ss + 2 E_as(min) (claims 39-40, odd attainment):
          Def = (lambda_B - D*) + Sur,  so  (DK) <= (lambda') lambda_B <= D*  and  (NR) Sur < n/2.
      (lambda') is a characteristic-2 statement (the Wronskian of claim 27 has a nonzero T-coefficient at order <= D*), the char-2 shadow
      of the derivative lemma; (NR) says B_J has no further roots crowding its exact zeros zeta_n^a within a full turn (no near-double
      zero one fold down).  The derivative's value alone cannot replace either: it is a value at one point, the kink is a root count.
      [T] Every odd-attainment orbit at 64 (176 nine-point, 64 eleven-point; two lift words each, scratch dk.py): Def = Sur = 0, Q's
      level-n/2 minimum only at (lambda_Q, 1), v(Q(zeta_n)) = D* = lambda_B, and v(G) = n + lambda_B, i.e.
          v(G) = 3n/2 + 20 + 8(p - 1) + E_ss + 2 E_as(min)  on every lift word,
      a closed form for the certificate at these seed births (D* = 116, 124, 132).  Eleven-point kink words: v(Q(zeta_n)) = lambda_B - n/2
      (Def = n/2, Sur = 0).  The smallest failure of "value pins the vertex" without odd attainment: nine points {1,5,9,13,17,25,37,41,45},
      Q's level-n/2 minimum 148 = lambda_B tied at (84, 2) and (116, 1) (32 roots at exactly 2/n), v(Q(zeta_n)) = 172, Sur = 24 (no kink).
      [C] (lambda') and (NR) under odd attainment; together they prove (DK).
  (55) [P] / [T] / [C] The characteristic-2 derivative lemma: (lambda') is a Pauli count over the broken pairs.  s = 3 seed birth at level
      n, W := B_J/2 mod 2 in F2[x, 1/x], ord = order at x = 1.  For a set A of pairs let W^A be W with the pairs in A at their true
      exponents and every other pair made coincident (k_b' := k_b).
      [P] (a) Coincidence factorisation.  W(y_b' = y_b) = eta_b^4 W_(N-2): claim 37's identity G_N = +-(2 - eta_b^2)^2 G_(N-2) on X_b' = -X_b,
      reduced mod 2 (where -X_b = X_b).  Hence W^() = prod eta_b^4 W_3 = 0, and with one pair a broken
          W^(a) = prod_(b != a) eta_b^4 * Vand(y_(S_a)) R5(S_a),   S_a = {a, a', s1, s2, s3}   (claims 30a-b),
      of order exactly  D*(a) = n/2 + 20 + 8(p - 1) + E_ss + 2 E_as(a):  ord eta_b = 2, ord R5 = 20, the pair chord y_a + y_a' has order
      2^(v2(k_a' - k_a)) = n/2, and a, a' see each single at the same chord 2^(v2(k_s - k_a)) (a single is never = a mod n/2).
      [P] (b) Moebius over the pairs.  Over F2, W = W^(all) = sum_A c_A with c_A = sum_(B subset A) W^B; c_() = 0, c_(a) = W^(a), and for
      |A| >= 2, c_A = prod_(b not in A) eta_b^4 * (iterated difference of W_(3+2|A|) in each y_a' between y_a and its true value), so
      c_A is divisible by prod_(a in A) (y_a' + y_a):  ord c_A >= |A| n/2 + 8(p - |A|).
      [P] (c) Pauli count.  Each nonzero c_(a) has leading coefficient 1, so sum_a c_(a) has order D*_min when the least E_as is attained an
      odd number of times and order > D*_min otherwise.  Hence, given (M2) ord c_A > D*_min for |A| >= 2:
          odd attainment => lambda_B = D*_min;  even attainment => lambda_B > D*_min.
      (M2) holds by (b) whenever n/2 > 28 + E_ss + 2 E_as(min) (then |A| n/2 + 8(p - |A|) > D*_min), so (lambda') is proved in that
      regime.  [T] At 64, where the regime does not apply, (M2) holds on all 240 odd-attainment orbits (176 nine-point, 64 eleven-point;
      scratch mixed.py) with margin >= 16 (16 on 64 orbits, 24 on 176), and lambda_B = D*_min on all of them; the harness re-checks the
      factorisation, the orders, the Moebius sum and the dichotomy on three nine-point orbits.
      [D] Why (M2) should hold: a committee meeting two pairs pays a second n/2 (a pair chord, an orbit difference, or a spectator
      eta_b'^2 - eta_b^2 of order n + 4) and loses at most one chord (<= n/4) to the difference quotient.
      [X] / [D] (NR) is not reachable this way.  Sur > 0 needs a point (lambda_Q - (n/2)k, 1 + k) of Q's polygon, a second-digit (mod 8)
      condition, while (a) is a mod-2 identity: antipodal and coincident agree only mod 2, and at x = 1, where the polygon lives,
      x^(n/2) = 1 + (n/2) T + ... is not -1.  With (lambda') and the derivative lemma, claim 54 gives Def = Sur, so (DK) is now
      exactly (M2) + (NR) + the five-point derivative lemma.  [T] (NR) holds on every odd-attainment orbit (Sur = 0, claim 54).
  (56) [P] / [T] / [X] / [C] Fold-time: (M2) from a decoupling law, and (NR) one fold back, not forward.
      [P] (a) Root-level gluing.  For a root beta of Q (a unit; all its roots lie in v(T) >= 0) put t = v2(beta^(n/2) + 1).  From
      beta^n + 1 = (beta^(n/2) + 1)^2 - 2 beta^(n/2) (2cos 2theta = (2cos theta)^2 - 2):  v2(beta^n + 1) = 2t for t < 1/2, = 1 for t > 1/2,
      >= 1 for t = 1/2.  By Galois invariance v2 Q(zeta_2n) = v2(c) + (1/n) sum_beta v2(beta^n + 1) and v2 Q(zeta_n) = v2(c) +
      (2/n) sum_beta v2(beta^(n/2) + 1).  Kink roots (v(T) = 1/n) sit exactly at the tie t = 1/2; surplus roots (crowding zeta_n^a, t > 1)
      enter level n only through the carry, v2(beta^n + 1) = 1 whatever t is.  So a surplus at level n/2 is invisible one fold later, and
      [X] (NR) is not implied by the next level's non-accident.  [T] Witnesses: nine points {1,5,9,13,21,33,41,53,61} with Sur = 64 and the
      named eleven-point class set with Sur = 48 (even attainment), both with Def = 0, no kink and v(G) = n + lambda_B at level n; in all
      840 scratch words (dk.py) Sur reaches 64 while level n stays frozen.
      [P] (b) (NR) is R1 for Q one fold back: by claim 54(b), Gauss_(n/2)(Q) = lambda_B - Def, so Sur = v(Q(zeta_n)) - Gauss_(n/2)(Q) is Q's own
      closeness at level n/2, and (NR) says Q is decided within a full turn there (claim 49 at level n/2).  The induction runs backwards
      in fold-time.  [T] Def and Sur are never both positive (840 words); with Def = Sur (claims 54-55 and the derivative lemma) that
      exclusion (EX) would give Def = Sur = 0, i.e. (DK).
      [P] (c) All D*(a) of one configuration agree mod 8 (each E_as is a sum of three powers 2^v with v >= 2), so any strict (M2) margin is >= 8.
      [T] (d) Decoupling of broken pairs, on all 240 odd-attainment orbits (scratch mixed_all.py, logs mixed9b/mixed11b): ord c_ab -
      max(D*(a), D*(b)) is 0, 8, 16 or 24 when D*(a) != D*(b), and 24, 48, 56 or 64 when they are equal; |A| = 3 lies >= 48 above the
      max, |A| = 4 >= 136.  The (M2) margin (>= 16) is set either by a pair (D*_min, D*_min + 8) with c_ab = max + 8, or by a tie
      (D*_min, D*_min) with +24, or by a pair (D*_min, D*_min + 24) with c_ab = max.  [D] Committee reading: Delta_a W^(.b) and W^(a) share
      the leading committee S_a (spectators eta_b^4 against eta_b^2 eta_b'^2, apart by n + 4), and the committees meeting pair b cancel
      in b-orbits.  [C] (M2'') ord c_ab >= max(D*(a), D*(b)), strictly on ties: it gives (M2) at every level with margin >= 8 by (c).
  (57) [P] / [T] / [D] The descent through exact zeros, and where it stops.
      [P] (a) Root sums at every exact zero.  Write B_J = prod_(m' >= m) (x^m' + 1)^(e_m') Q_m for an exact-zero level m.  Mod 2,
      x^m' + 1 = (x + 1)^m', so lambda(Q_m) = lambda_B - sum m' e_m', and claim 54(b) at level m reads
          v_m(Q_m(zeta_2m)) = lambda_B - sum_(m' >= m) m' e_m' + m - Def_m + Sur_m,
      with Def_m, Sur_m taken against the circle v(T) = 1/m.  A vertex kink at level n > m (n roots of Q_m at v(T) = 1/n) contributes
      exactly n - m to Def_m: the slack a surplus would have to repay grows from one turn at m = n/2 to n/m - 1 turns further down.
      [P] (b) One vertex tie per configuration.  A tie at (lambda, 1) at level n means the final Newton segment has slope -1/n, so for
      fixed integers J at most one level ties at the final vertex; every other level is decided by Theorem A or the freeze, or ties
      only between points of height >= 2 (the lower cyclotomic clusters).
      [T] Eleven points, three lift words, levels 32, 16, 8 (e = 1 each): kink words (closeness 104 and 16) have Def_m = 32, 48, 56 =
      n - m and Sur_m = 0; the values at 16 and 8 (108, 84) are the same on all three words (lift-blind: the fold reduces mod 2m),
      while at 32 they are 156 (kink words) and 204 (the non-kink word with Sur_32 = 48).  Its 32 surplus roots sit on the circle 1/32
      and reappear as Def_16 = 16, Def_8 = 24; its vertex tie is at the exact zero 32 (a length-64 segment: 32 exact zeros plus the
      32 surplus roots), the kink words' at 64.  So the final segment is placed either at the seed level (a kink) or one fold down
      (absorbed into the exact zero as surplus), never both on these words.
      [D] / [X] Closure and base.  Q is not a certificate: only its value at zeta_n is (the derivative lemma's pair sum, claim 39).  The
      chain of exact zeros continues (x^16 + 1, x^8 + 1 | Q at eleven points) but those folds are coincidence folds (mod 32 the four
      pairs collide: 5 = 37, 17 = 49, 21 = 53, 25 = 57), so the e = 1 seed structure and the derivative lemma do not recur.  Downward
      there is no size base: lambda(Q_m) drops by m e_m while m halves (eleven points: 156, 140, 132 against 32, 16, 8).  The base is at
      infinity: the freeze for n > lambda, and (b) leaves one level per configuration.
      [C] The induction this gives: for fixed J, G != 0 at every level above lambda (freeze) and at every level without a vertex tie
      (Theorem A, (b)); at the single vertex-tie level, if the fold below is an e = 1 seed with odd attainment, G != 0 rests on one lemma,
          (F) the final Newton segment of Q = B_J / (x^(n/2) + 1) is steeper than -2/n,
      which claims 54-56 reduce to (M2'') + (NR) + the five-point derivative lemma.
  (58) [P] / [T] Lemma (F) from a Pauli count at the Gauss level: the derivative lemma and (NR) are not needed.  e = 1 seed birth at
      level n, Q = B_J / (x^(n/2) + 1); Gauss_(n/2)(f) := min_j ((n/2) v2 c_j(f) + j) is the Gauss valuation of the circle v(T) = 2/n
      (multiplicative and ultrametric; its residual polynomials multiply).
      [P] (a) Integer Moebius around the antipodal locus.  Let W^A be B_J with the pairs in A at their true exponents and every other pair
      put on the antipodal locus, X_b' = -X_b (signed monomials, exact over Z).  Claim 37's identity gives W^() = prod (2 - eta_b^2)^2 G_3 = 0
      and W^(a) = prod_(b != a) (2 - eta_b^2)^2 B_5(S_a), S_a = {a, a', s1, s2, s3}.  With c_A = sum_(B subset A) (-1)^|A - B| W^B, B_J = sum_A c_A,
      and each c_A is divisible by prod_(a in A) (x^(k_a') + x^(k_a)), hence by (x^(n/2) + 1)^|A| (k_a' - k_a = (n/2) odd).  So
          Q = sum_a prod_(b != a) (2 - eta_b^2)^2 Q_5(S_a) + sum_(|A| >= 2) (x^(n/2) + 1)^(|A| - 1) M_A,   Q_5 := B_5 / (x^(n/2) + 1),
      M_A := c_A / (x^(n/2) + 1)^|A| in Z[x, 1/x].
      [P] (b) (2 - eta_b^2)^2 = (2 + eta_b'^2)^2 has Gauss 8 at a single vertex (the T^4 term of eta_b'^2), and x^(n/2) + 1 has Gauss n/2.
      [P] (c) The count.  Assume (F5): Q_5(S_a) has Gauss n/2 + 20 + E_ss + 2 E_as(a) attained only at its final vertex (height 1);
      and (M2-G): Gauss((x^(n/2) + 1)^(|A| - 1) M_A) > D*_min for |A| >= 2.  Then every term with D*(a) = D*_min has the same monomial
      residual (the vertex (D*_min - n/2, 1), coefficient 1 in F2), the others are deeper, so under odd attainment Gauss(Q) = D*_min
      with Q's support only at (D*_min - n/2, 1) = (lambda_Q, 1): that is (F), with (lambda') as its height-1 shadow; under even
      attainment the equal residuals cancel.  No value at a point enters, so neither the five-point derivative lemma nor (NR) is used.
      [P] (d) Late fold-time.  B_5 and every iterated difference have content 2, so Gauss >= n/2 for their height-2 part; (F5) holds when
      n/2 > 20 + E_ss + 2 E_as(a), and (M2-G) when n/2 > 28 + E_ss + 2 E_as(min) (Gauss(M_A) >= 8(p - |A|) + n/2).  So (F) is proved in
      that regime.
      [T] At the birth level n = 64: (F5) on every five-point one-pair seed (140 Galois orbits x 32 lift words, 4,480 words, scratch
      f5.py); (M2-G) on all 240 odd-attainment orbits with margin >= 16 (16 on 64, 24 on 176; zdec_all.py); the single terms carry
      monomial residuals at (D*(a) - n/2, 1) and Q's support is exactly (lambda_Q, 1) on all 240.  The harness re-checks the identity
      W^(a) = prod (2 - eta_b^2)^2 B_5(S_a), the divisibility of c_A, the residuals and (F) / the even cancellation on three orbits.
      [C] So (F), and with claim 57 the vertex-tie level of every e = 1 odd-attainment seed, rests on two birth-level statements:
      (F5), the five-point one-pair base case of (F), and (M2-G), whose smallest instance is |A| = 2:
          Gauss_(n/2)(c_ab / (x^(n/2) + 1)) > D*_min,  c_ab = W^(ab) - W^(a) - W^(b)  (two pairs and three singles, spectators factored).
  (59) [P] / [T] / [D] / [C] The two birth-level inputs of (F): what the five-point object gives, and where it stops.
      [P] (a) Pair-break expansion of (F5).  Over Z, B_5 vanishes on X_a' = -X_a (claim 37, G_3 = 0), so B_5 = (X_a' + X_a) K with K the
      divided difference in X_a'.  At a point of the circle v(T) = 2/n put eps = X_a' + X_a = X_a (x^((n/2)o) + 1): Gauss_(n/2)(eps) = n/2,
      one full turn of that level, and K = sum_(r >= 1) eps^(r - 1) H_r with H_r the r-th Hasse derivative of B_5 in X_a' on the
      antipodal locus (convergent: v(eps / X_a) = 1).  Mod 2, H_1 / 2 = R5 prod_(chords != pair)(y_i + y_j), of order
      lambda_K = 20 + E_ss + 2 E_as(a) (claims 30, 55), and every H_r has content >= 2.  So (F5) holds whenever lambda_K < n/2 (claim 58(d)),
      and in general (F5) <= [H_1 is supported only at its height-1 vertex on the circle] and [Gauss(H_r) > lambda_K - (r - 2) n/2 for
      r >= 2]: the higher Hasse terms each cost a full turn and have to be beaten by the chord energy.
      [T] (b) At n = 32, 64, 128 the late regime never applies: over all one-pair seeds lambda_K ranges over 68, 68-116 and 68-212,
      always above n/2 (from n = 256 on, small-chord seeds enter it), so there (F5) is a genuine second-digit statement.  It holds on
      every one-pair five-point seed at 32 (4 Galois orbits x 32 words) and 64 (140 x 32 = 4,480 words, claim 58), and on 250 sampled
      orbits at 128 (8,000 words; scratch f5lev.py): no exception.
      [T] (c) Gauss-level decoupling (the (M2-G) terms (x^(n/2) + 1)^(|A| - 1) M_A against the single terms), all 240 odd-attainment
      orbits at 64 (scratch zdec_dec.py): Gauss - max_(a in A) D*(a) is 0, 8, 16 or 24 when the D*(a) differ, 24, 48 or 56 on ties
      (|A| = 2), and >= 48 for |A| = 3, 4: the same pattern as in characteristic 2 (claim 56(d)).  [C] (M2-G'') Gauss((x^(n/2)+1)^(|A|-1) M_A)
      >= max_(a in A) D*(a), strictly on ties; with claim 56(c) it gives (M2-G) with margin >= 8.
      [D] (d) No recursion in |A| from this: M_ab = c_ab / (x^(n/2) + 1)^2 is the mixed Hasse coefficient of the seven-point certificate of two
      pairs and three singles on its doubly antipodal locus, not a certificate of fewer points, and peeling pair b turns it into
      Hasse derivatives H_r of the five-point objects of pair a with b's spectator (2 - eta_b^2)^2: the same higher-Hasse obstruction as
      (F5).  Both inputs of (F) therefore rest on one five-point statement: the higher Hasse derivatives of B_5 on the antipodal locus
      stay below the chord energy, Gauss(H_r) > lambda_K - (r - 2) n/2 (with H_1 vertex-supported), which the data support at every level
      tested and which no structural argument here reaches.
  (60) [P] / [T] / [C] The antipodal derivative of the five-point certificate in closed form: the first half of the five-point statement
      at every level n >= 64.  Pair a (partner X_b), singles X_1, X_2, X_3.
      [P] (a) Pair sums.  The Pell steps commute (each is N - eta with N^2 = 2), so prod_j (sqrt2 - eta_j) = P(sqrt2), P(z) = prod (z - eta_j),
      and the pair enters only through sigma = eta_a + eta_b and sigma' = eta'_a + eta'_b:  P_pair(sqrt2) = (2 - eta_a^2) - sigma (sqrt2 - eta_a),
      and on the imaginary side (2 - nu^2) - i sigma' (sqrt2 - nu) with nu = i eta'_a.  The q's are quadratic in P's coefficients, so
      G_5 = q2 p1 + p2 q1 + 8 q1 p1 has degree <= 2 in sigma and in sigma' separately.  On the antipodal locus (sigma = sigma' = 0)
          G_5 = (2 - eta_a^2)(2 - nu^2) [G_3 + (4 - eta_a^2 - nu^2) q1 p1](singles) = 0,
      because G_3 = 0 and eta^2 + nu^2 = eta^2 - eta'^2 = (x + 1/x)^2 - (x - 1/x)^2 = 4: the -2 glue of 2cos 2theta = (2cos theta)^2 - 2.
      [P] (b) Exact factorisation (computer algebra over Z; the harness re-checks it on six specialisations):
          H_1 := dB_5/dX_b at X_b = -X_a = 2 prod_(i<j) (X_i + X_j) prod_s (X_s - X_a)(X_s + X_a) (X_a^4 + 1) Psi / (X_1^4 X_2^4 X_3^4 X_a^8),
      with Psi a 50-term integer polynomial of degree <= 4 in each variable (table _PSI).  Mod 2, H_1/2 = R5 prod_(chords != pair) (claims
      30a, 55), so ord_(x=1)(Psi mod 2) = 20 - 4 = 16 by ord R5 = 20 (claim 30b, which holds at a coincident pair).
      [P] (c) On the circle v(T) = 2/n with n >= 64 every factor is supported at a single point: 2 at (0, 1); a chord x^d -+ 1 with
      d = 2^v odd, 2^v <= n/4 (singles and a are never congruent mod n/2), at (2^v, 0), every lower point having height >= 1 and value
      >= n/2; X_a^4 + 1 at (4, 0); Psi at (16, 0) because n/2 > 16.  Gauss valuations and supports add, so H_1 has Gauss n/2 + lambda_K,
      lambda_K = 20 + E_ss + 2 E_as, at a single point of height 1.  That is the first half of claim 59's five-point statement, now at every
      level n >= 64 (at n = 32 Psi's support can tie with a height-1 point).
      [T] (d) The rest.  With c1 = 1 - 1/(X_a X_b), c2 = 1 + 1/(X_a X_b), sigma = eps c1, sigma' = eps c2, the finite exact expansion
      B_5/eps = sum_(r=1..4) eps^(r-1) Rt_r, Rt_r = sum_(i+j=r) c1^i c2^j F_ij, on every one-pair seed at 64 (140 orbits x 32 words, scratch
      pairmargins.py): eps Rt_1 carries the target with support (vertex) x (segment of x^(n/2) + 1), and r = 2, 3, 4 lie >= 8 above
      (margins 8, 16, 24, 32, 40 on 1,024, 896, 1,792, 512, 256 words).  The single terms F_10 sigma and F_01 sigma' lie 32 below the target
      and cancel (real side against imaginary side, the c2 - c1 = 2/(X_a X_b) glue); the higher Hasse coefficients do not factor into
      chords (computer algebra), so their margins are not explained by (b)-type factorisations.
      [C] The second half: the higher pair terms stay above n/2 + lambda_K at every level.  With it, (F5), and through claims 57-58 the
      vertex-tie level of every e = 1 odd-attainment seed, would be proved given (M2-G).
  (61) [P] / [T] / [D] The five-point certificate is divisible by all ten antipodal chords: (F5) at every level n >= 64, without
      the higher Hasse terms.  Points X_0..X_4 (one pair a, b and three singles at a seed), B_5 = Im G_5 as before.
      [P] (a) Ten-chord divisibility.  B_5 is symmetric in its five points and vanishes on every hyperplane X_j = -X_i (claim 37:
      G_5 = +-(2 - eta_i^2)^2 G_3 there, and G_3 = 0).  The ten linear forms X_i + X_j are pairwise non-associate primes of
      Z[X_0^(+-1), .., X_4^(+-1)], a UFD, so
          B_5 = prod_(i<j) (X_i + X_j) M,   M in Z[X^(+-1)].
      Computer algebra over Z (scratch symVand.py, about 3 min) confirms the exact division with M = 2 M_1 / (X_0 .. X_4)^8: M_1 has 452
      terms, is symmetric, of degree <= 8 in each variable.  By Gauss's lemma (prod (X_i + X_j) is primitive) content(M) = content(B_5)
      = 2, so M_1 is primitive.  Mod 2, B_5 / 2 = R5 prod_(i<j) (y_i + y_j) (claim 30a), so M_1 = R5 mod 2 up to a monomial, and
      ord_(x=1)(M_1 mod 2) = 20 at every specialisation X_i = x^(k_i) with all k_i = 1 mod 4 (claim 30b; b = a + n/2 is again 1 mod 4).
      [P] (b) (F5) at every n >= 64.  On the circle v(T) = 2/n (level n/2) every factor of
          Q_5 = B_5 / (x^(n/2) + 1) = [(x^(k_a) + x^(k_b)) / (x^(n/2) + 1)] prod_(chords != pair) (x^(k_i) + x^(k_j)) 2 M_1
      is supported at a single point: the pair quotient is x^(min) (sum_r (-x^(n/2))^r), value 1 at x = 1, at (0, 0); a non-pair chord
      x^(k_i)(1 + x^d), d = 2^v odd with 2^v <= n/4 (two classes of a seed differ neither by 0 nor by n/2 mod n), at (2^v, 0), all lower
      points having height >= 1; 2 at (0, 1); M_1 at (20, 0) because n/2 > 20, all lower points having height >= 1.  Gauss valuations
      and single supports multiply, so Q_5 has Gauss n/2 + lambda_K at the single point (lambda_K, 1), with
          lambda_K = 20 + sum_(non-pair chords) 2^(v_2(k_i - k_j)) = 20 + E_ss + 2 E_as      (the b-s chords have the v_2 of the a-s chords).
      This is (F5), the five-point base case of lemma (F), at every level n >= 64.  It supersedes the route of claims 59(a) and 60(d):
      the pair-break expansion in eps = X_a + X_b and the higher Hasse terms H_r (r >= 2) are not needed, because the pair chord is
      one of ten and the whole certificate, not its expansion, factors.  Claim 60(b) is the derivative of (a) on X_b = -X_a.  The
      harness re-checks the division, the content, the order 20 and the single support on 5 seeds x 32 lift words at 64 and 128.
      [T] (c) At n = 32, M_1's point (20, 0) lies above a height-1 point (n/2 = 16), and (F5) stays the computed statement of claim 59(b).
      [T] (d) The pair-sum coefficients (claim 60(d)), asked whether they lie in the chord ideal: every F_ij (i, j <= 2) of
      B_5 = sum F_ij sigma^i sigma'^j vanishes on X_i = -X_j for the singles and on X_s = -X_a, never on X_s = X_a; H_1 vanishes on all of
      them (its factor X_s^2 - X_a^2).  So F_20, F_11, F_02 each lie in the ideal of the six chords of (a) not involving b, but the margins
      of the individual terms are not explained that way; (a) makes them unnecessary.
      [D] (e) Why (M2-G) does not follow the same way.  The divisibility is special to five points: on X_j = -X_i the N-point certificate
      equals (2 - eta_i^2)^2 G_(N-2), which is zero only for N - 2 = 3.  The mixed term c_ab of two pairs and three singles restricts on
      X_t = -X_s (two singles) to (2 - eta_s^2)^2 B_5(a, a', b, b', u) != 0, so c_ab is not divisible by the single chords and (M2-G)
      stays [C] (claim 59(c)).  With (b) and claims 57-58, lemma (F) for every e = 1 odd-attainment seed rests on (M2-G) alone.
      The prize is not proved.
  (62) [P] / [T] / [X] / [D] / [C] (M2-G) is a cancellation, not a factorisation: the first digit of the interaction is the char-2 (M2),
      its leading term is the mixed Hasse derivative at the doubly antipodal locus, and that term gets its depth from a real-imaginary glue
      that gains one full turn.  Two pairs a (a'), b (b'), singles s, t, u; c_ab = W^(ab) - W^(a) - W^(b); eps_a = X_a + X_a';
      m = n/2; tgt := D*_min - m = 28 + E_ss + 2 min(E_as(a), E_as(b)), so that (M2-G) reads Gauss_m(K) > tgt for
      K := c_ab / ((x^(d_a) + 1)(x^(d_b) + 1)) (the pair chords divided out; the quotients by x^(n/2) + 1 are units).
      Mechanism, in one line: K has content 2, so its first digit (height 1) is claim 55's (M2) and every later digit costs a second turn;
      K is its leading term H_11 plus terms one turn higher; and H_11's four Pell-side terms each sit below the target but agree real
      against imaginary to within a turn, so their sum gains exactly one turn, m = n/2, more than the deficit (<= 20 at 64, <= 44 at 128).
      [P] (a) No factorisation.  On a single-single chord X_t = -X_s both W^(a) and W^(b) keep two antipodal pairs, so they vanish (claim 37
      twice, G_3 = 0), and c_ab = W^(ab) = +-(2 - eta_s^2)^2 B_5(a, a', b, b', u): a two-pair five-point certificate, divisible by all ten
      chords (claim 61), with Gauss m + 28 + 4 E_ab + 2 E_au + 2 E_bu at a single point once the two pair chords are divided out.  It is
      non-zero, so c_ab is divisible by no single-single chord; [T] over F_p (random points) c_ab vanishes on no hypersurface
      X_j = +-X_i^(+-1), +-i X_i^(+-1) other than eps_a = 0, eps_b = 0, and H_11 (below) on none.  Claim 61's route stops here.
      [P] (b) Digit split.  Every W has content 2, so K has content >= 2 (Gauss's lemma), and Gauss_m(K) = min_(h >= 1) (h m + ord_h K),
      where ord_h is the first Taylor index at x = 1 of valuation <= h.  Mod 2 antipodal = coincident, and the height-1 condition
      m + ord(K/2 mod 2) > tgt is exactly claim 55's (M2) for |A| = 2 (ord of y_a + y_a' is m).  Every h >= 2 term is >= 2m.  So
          (M2-G) <=> (M2)   whenever tgt < 2m  (D*_min < 3n/2),
      which, with claims 55 and 58(d) ([P] for tgt < m), leaves (M2-G) depending only on the char-2 (M2) in the window m <= tgt < 2m.
      Every chord is >= 4, so tgt >= 28 + 12 + 24 = 64: at n = 64 the window is empty (tgt >= 2m always), at 128 it holds 573 of 600
      sampled seeds, at 256 126 of 150 are already late (tgt < m) and the other 24 lie in the window.
      [P] (c) The leading Hasse term (angle (2) of the brief).  With X_a' = -X_a + eps_a, X_b' = -X_b + eps_b, c_ab = sum_(r, s >= 1)
      eps_a^r eps_b^s H_rs in Z_2[[T]] (convergent: v(eps) = m), every H_rs has content >= 2 and Gauss(eps) = m, so
          K = H_11 + R,   Gauss_m(R) >= 2m:
      the correction to the antipodal-locus term is pinned one turn above the content by the circle v(T) = 2/n.  Hence in the window
      tgt < 2m, (M2-G) <=> Gauss_m(H_11) > tgt, a statement about one five-variable polynomial (X_a, X_b, s, t, u).
      [T] (d) The glue.  Carrying the two X-derivatives through the Pell sides splits H_11 into four terms, q11p00, q00p11 (both derivatives
      on the real side q, or both on the imaginary side p) and q10p01, q01p10 (one each).  On 150 sampled seeds at 64 and 40 at 128
      (scratch gl62.py): the real and imaginary terms of each pair have equal Gauss and agree to depth >= m beyond it (32-60 at 64,
      64-100 at 128), so each pair sums to twice a term plus deeper terms and gains at least one turn; the lowest single term lies below the target by up to 20
      at 64 and 44 at 128 (on 141 of 150 and 38 of 40 seeds it is at or below the target), and the turn pays it: Gauss(H_11) =
      Gauss(K) on every sample, and Gauss(R) - Gauss(H_11) >= 24 on the 40 at 128.  [D] Reading: the imaginary side of a point is the real side of its
      quarter turn, nu(X) = eta(iX), and i = 1 mod (1 + i), so the two sides agree modulo the uniformiser of Z[i]; after taking the
      imaginary part (B = G / i) the agreement is modulo 2, one turn at level n/2.  This is claim 60(d)'s F_10/F_01 cancellation
      (the c2 - c1 = 2/(X_a X_b) glue) at second order.
      [X] (e) Backward descent (angle (1)) cannot give a lower bound.  zeta_n lies on the circle v(T) = 2/n, and there eps_a = eps_b = 0
      exactly, so K(zeta_n) = H_11 at the doubly antipodal configuration of level n/2, and v(K(zeta_n)) >= Gauss_m(K), with equality iff the
      residual polynomial does not vanish there.  The value one fold down bounds the Gauss valuation from above, never from below.
      [T] Sur(K) = v(K(zeta_n)) - Gauss_m(K) = 0 on all 204 single-support words of 216 sampled at 64, and 8-48 on the 12 two-point
      ones (scratch fold.py).  H_11 is not chord-divisible either ((a)), so reading the interaction one fold down does not turn it into a
      certificate of fewer points.
      [T] (f) Census (scratch cen62.py, random two-pair seven-point seeds with all lift bits): (M2-G) and the char-2 (M2) hold on all of
      600 at 64 (margins 16-56; the first digit decides on 530, the second on 70), 600 at 128 (margins >= 16; first digit on 583)
      and 150 at 256 (margins >= 32): no exception.  The harness re-checks (a) on two seeds, (b) on 24 seeds at 64 and 12 at 128, and
      (c)-(d) on three seeds at 64 and one at 128.
      [C] What is left of (M2-G), |A| = 2: the char-2 (M2) when m <= tgt (claim 55's open middle), and for tgt >= 2m (all of n = 64)
      the digits above the first, which the glue (d) controls on the data but no argument here proves; |A| >= 3 is untouched.  So
      lemma (F) for e = 1 odd-attainment seeds is still conditional on (M2-G).  The prize is not proved.
  (63) [P] / [T] / [X] / [C] The glue of claim 62(d) is the trace of the quarter turn: H_11 = 2 pi_0(psi), exactly one turn above
      one Pell-side half psi.  Notation of claim 62; F(u, v) = u2 v1 + v2 u1 + 2(N - 1) u1 v1 (symmetric), Q(Y) = (q1, q2) of the real
      roots eta(Y_j) = Y_j + 1/Y_j.  Mechanism: the imaginary root of a point is the real root of its quarter turn, nu(X) = i(X - 1/X) =
      eta(iX), so G(X) = F(Q(X), Q(iX)).  The automorphism sigma: X -> iX (all points at once; i = zeta_n^(n/4) at the evaluation point)
      exchanges the two Pell sides, and the four terms of H_11 are two sigma-orbits.
      [P] (a) Symmetries.  For odd N, Q(-Y) = -Q(Y): negating every real root gives P~(z) = -P(-z), so a~ = a, b~ = -b, e~_k = (-1)^k e_k,
      and q~1 = -q1, q~2 = -q2.  Hence G(iX) = F(Q(iX), Q(-X)) = -G(X), so every monomial of G has total degree = 2 mod 4 (with all
      k_j = 1 mod 4: claim 29's G = i zeta^2 h(zeta^4), now formal), and complex conjugation of coefficients gives G-bar = F(Q(X), Q(-iX)) =
      -G, so G = iB with B in Z[X^(+-1)].  Differentiating Q(-Y) = -Q(Y): Q_10, Q_01 (one derivative) are even, Q_11 is odd.
      [P] (b) The pairing.  With p-side derivatives carrying the chain factor i, q11p00 = F(Q_11(X), Q(iX)), q00p11 = -F(Q(X), Q_11(iX)),
      q10p01 = i F(Q_10(X), Q_01(iX)), q01p10 = i F(Q_01(X), Q_10(iX)), all at the doubly antipodal locus (which sigma preserves).  So
          q00p11 = sigma(q11p00),   q01p10 = sigma(q10p01),
      each term is purely imaginary (conjugation sends it to minus itself) and of even total degree (X -> -X fixes it).  Put
      psi := Im(q11p00 + q10p01) in Z[X^(+-1)] (the a'-derivative on the real side) and split psi = pi_0 psi + pi_2 psi by total degree
      mod 4.  Then psi(iX) = pi_0 psi - pi_2 psi and
          H_11 = psi + psi^sigma = 2 pi_0(psi),      q11p00 - q00p11 + q10p01 - q01p10 = 2i pi_2(psi):
      on the module of even-degree polynomials 1 + sigma = 2 pi_0, so the gain is exactly v(2), one turn: Gauss_m(H_11) = m +
      Gauss_m(pi_0 psi), with pi_0 psi primitive (the terms have odd coefficients) [T].  Since all k_j = 1 mod 4, total degree r mod 4 is
      x-exponent r mod 4, and mod 2 the class-0 part is a fourth power (Frobenius): H_11 / 2 = f_0(x)^4 mod 2, so ord(H_11/2 mod 2) = 0
      mod 4.  The harness checks the swap, the purity, the degree classes, H_11 = 2 pi_0 psi and the fourth power on three seeds at 64
      and 128.
      [T] (c) Relative to the terms the gain is one turn plus Gauss(pi_0 psi) - Gauss(psi) in {4, 12, 28, 60} (no cancellation between
      the two degree classes) on 40 seeds at 64 and 40 at 128 (scratch ex63.py), and each term (q11p00, q10p01) has Gauss >= tgt - m + 12
      (64) and >= tgt - m + 20 (128).  So the per-term bound of the brief holds on the data, with room.
      [P] (d) What H_11 is on the single chords.  On X_t = -X_s, H_11 = +-(2 - eta_s^2)^2 H_11(B_5(a, a', b, b', u)), and by claim 61 the
      mixed derivative of the two-pair five-point certificate at its doubly antipodal locus is (only the two pair chords are hit)
          2 (X_a^2 - X_b^2)^2 (X_u^2 - X_a^2)(X_u^2 - X_b^2) M_1(X_a, -X_a, X_b, -X_b, X_u) / monomial,
      at a single point with Gauss m + 20 + 4 E_ab + 2 E_au + 2 E_bu (harness: exact identity and support on two seeds).  So H_11 is a
      Hasse coefficient of a two-pair B_5 only on the three single-chord hyperplanes, not in general.
      [X] (e) The per-term bound by chord divisibility.  [T] Over F_p, q10p01 vanishes on no hypersurface X_j = +-X_i^(+-1), +-i X_i^(+-1),
      and q11p00 only on X_s + X_t = 0 and X_s X_t = 1; H_11 on none (claim 62(a)).  Claim 61's divisibility does not reach the terms,
      and a per-term bound would in any case also need Gauss(pi_0 psi) >= Gauss(psi) ((c), not proved).
      [P] / [C] (f) What is left.  By (b) and claim 62(b, c), in the window m <= tgt < 2m
          (M2-G) <=> (M2) <=> ord_(x=1)(f_0^4) > tgt - m,   i.e.  D(J) := tgt - ord(H_11/2 mod 2) < n/2,
      and D(J) is level-free (H_11 lives on the doubly coincident locus mod 2, where only the chord valuations enter); [T] D <= 16 at 64,
      D <= 32 at 128 on the samples of (c).  For lemma (F) at e = 1 odd-attainment seed births (claims 57, 58) what remains of R1 is: (i) D(J) < n/2 for |A| = 2
      in the window (a statement in F2[x] about one fourth power); (ii) for tgt >= 2m, the digits of K = H_11 + R above the first (n = 64
      is covered by claim 58's exhaustive census; at 128, 27 of 600 sampled seeds); (iii) |A| >= 3 at the Gauss level.  Outside (F):
      even attainment (claim 58(c): the equal residuals cancel and (F) is replaced by a deeper statement), e = 2 seeds and coincidence
      folds are not addressed here.  Lemma (F) is not proved in general.  The prize is not proved.
  (64) [P] / [T] / [D] / [C] The char-2 interaction is a square over two cubes: (M2), and (M2-G) for |A| = 2, hold whenever tgt < n.
      Notation of claims 62-63; Phi := H_11 / 2 mod 2 = pi_0(psi) mod 2 in F2[y_a, y_b, y_s, y_t, y_u] (Laurent), the doubly coincident
      locus; P_a := prod_s (y_a + y_s), P_b := prod_s (y_b + y_s) over the three singles; E_min = min(E_as(a), E_as(b)).
      Mechanism: Phi = (1 + y_a)^4 (1 + y_b)^4 W^2 with W = P_a X + P_b Y, and X, Y have order >= 14 at every admissible point, so
      ord Phi >= 8 + 2(E_min + 14) = 36 + 2 E_min; the singles' own chord energy E_ss never has to be paid by Phi, because at a seed
      E_ss <= n/2 is paid by the turn m = n/2.
      [P] (a) Phi formally.  psi mod 2 is computed exactly in Z[i]/2 [y^(+-1)] with dual numbers (800-term class-0 part; the harness
      recomputes it and matches it against the integer H_11 / 2 mod 2 on a seed at 64 and one at 128).
      [P] (b) Structure (exact computer algebra over F2, re-checked by the harness): (1 + y_a)^4 (1 + y_b)^4 divides Phi, the cofactor
      has only even exponents, so Phi = (1 + y_a)^4 (1 + y_b)^4 W^2; W = (y_a + y_b) C with C a 320-term symmetric palindromic polynomial
      of degree <= 4 in each variable and odd total degree 5-15 (C vanishes on the full diagonal to order 3, on four-point diagonals
      to order 1, on no chord); and W lies in the ideal (P_a, P_b): dividing W by P_a in y_a leaves a remainder exactly divisible by P_b,
          W = P_a X + P_b Y.
      (C itself is not in (P_a, P_b); the factor y_a + y_b is needed.)
      [P] (c) The order bound.  With all k_j = 1 mod 4 put y_j = x w_j, w_j = x^(k_j - 1) in 1 + T^4 F2[[T]] (T = x + 1).  For a polynomial
      F = sum_d F_d (F_d of total degree d), F(x w) = sum_i T^i F^(i)(w), F^(i) = sum_d binom(d, i) F_d, and ord F^(i)(w) >= 4 mu(F^(i)),
      mu the multiplicity at (1, ..., 1).  For X and Y, min_i (i + 4 mu(X^(i))) = 14 (attained at i = 10: mu = 1), the same for Y; so
      ord X, ord Y >= 14 at every point, ord W >= min(E_as(a) + 14, E_as(b) + 14), and
          ord_(x=1)(H_11/2 mod 2) >= 36 + 2 E_min,     ord(H_11/2 mod 2) = 0 mod 4 (claim 63).
      [T] The bound is attained: on 5,339 distinct chord-valuation matrices (random exponent sets in [1, 4096), scratch treefn.py) ord Phi
      depends only on the matrix and ord Phi - 2 E_min takes 36, 44, 52, ..., minimum 36.
      [P] (d) Closing the window.  At a seed the singles are pairwise neither congruent nor quarter-turn partners mod n, so each single
      chord is <= n/4, and by the ultrametric property two of the three are equal and at most half the third: E_ss <= 2 (n/4) = m.
      Hence m + ord Phi >= m + 36 + 2 E_min > 28 + E_ss + 2 E_min = tgt, at every level.  Since K/2 = Phi + R/2 with ord(R/2 mod 2) >= m
      (claim 62(c); each eps has order m mod 2), m + ord(K/2 mod 2) >= min(m + ord Phi, 2m) > tgt whenever tgt < 2m:
          (M2) holds for |A| = 2 whenever tgt < n, and by claim 62(b) so does (M2-G).
      With claims 55 and 58(d) (tgt < m), (M2-G) for |A| = 2 is proved at every level except the deep regime tgt >= n.
      D(J) = tgt - ord Phi <= E_ss - 8 <= n/2 - 8.  [T] D <= n/4 is false: the seed (105, 233 | 117, 245 | 189, 157, 93) at 256 with
      lift word as in scratch ex256.py has tgt = 180, ord Phi = 68, D = 112 > 64, and Gauss(K) - tgt = 16 = m - D exactly; level-free,
      max D = 2 E_max - 16 for E_max >= 32 on the 5,339 matrices.
      [D] (e) |A| >= 3.  The quarter-turn pairing of claim 63 is general: for the r-fold mixed coefficient at the r-fold antipodal locus,
      with alpha + beta the split of the r derivatives between the real and imaginary sides, sigma(term_(alpha, beta)) =
      (-1)^(|beta| + 1) i^(|beta| - |alpha|) term_(beta, alpha) (Q(-Y) = -Q(Y) for odd N), and the total has total degree 2 - r mod 4, so it
      is again twice one degree class of one half, a full turn, and mod 2 it is x^c times a fourth power.  [C] The analogue of (b)-(c)
      (a 6-variable computation over F2 for r = 3) is not done, so (M2-G) for |A| >= 3 is not proved.
      [C] What remains of R1 for e = 1 odd-attainment seed births: (M2-G) for |A| = 2 in the deep regime tgt >= n (the second digit of
      H_11 and the remainder R; at n = 64 every seed is deep and claim 58's census covers it); (M2-G) for |A| >= 3; and outside (F): even
      attainment, e = 2 seeds, coincidence folds.  The prize is not proved.
  (65) [P] / [T] / [C] |A| >= 3: the quarter-turn trace in general, H_111 and H_1111 vanish mod 4, and (M2-G) for |A| >= 4 at every
      level n >= 128.  Notation of claims 62-64; r = |A|; H_(1^r) the r-fold mixed first Hasse coefficient of the (2r + 3)-point
      certificate at the r-fold antipodal locus; K_r := c_A / prod_(x in A) eps_x = H_(1^r) + R_r.
      Mechanism: the pairing of claim 63 holds for every r, so H_(1^r) is twice one degree class of one Pell-side half; for r = 3, 4 that
      class vanishes mod 2, so H_(1^r) has content 4, K_r has Gauss >= 2m, and the r - 1 extra pair chords pay for the rest.
      [P] (a) Pairing for every r.  With term_(alpha, beta) = i^|beta| F(Q_alpha(X), Q_beta(iX)) (alpha, beta the derivatives on the real
      and imaginary side, alpha + beta = A) and Q_gamma(-Y) = (-1)^(|gamma| + 1) Q_gamma(Y):
          term_(beta, alpha) = -i^r sigma(term_(alpha, beta)),
      every term is purely imaginary and has total degree = r mod 2, and summing over the 2^(r - 1) sigma-orbits,
          H_(1^r) = 2 pi_((2 - r) mod 4)(psi_r),   psi_r = Im (sum of one term per orbit)
      (on the class d the orbit sum carries 1 - i^(r + d), which is 2 on d = 2 - r and 0 on d = -r mod 4).  r = 2 is claim 63; the harness
      checks r = 3 (two seeds) and r = 4 (one seed) at 64.
      [P] (b) Content 4.  The class (2 - r) part of psi_r vanishes identically mod 2 for r = 3 (formal computation over F2 in the six
      variables y_a, y_b, y_c, s, t, u, re-run by the harness in about 3 s) and for r = 4 (seven variables, scratch f2r.py, 97 s).  So
      H_111 = H_1111 = 0 mod 4, against content 2 for H_11.  [T] On sampled seeds at 64 the contents are 2, 4, 4, 8 for r = 2, 3, 4, 5.
      [P] (c) The count.  Every extra Hasse order costs a factor eps (Gauss m) on top of content 2, so Gauss(R_r) >= 2m, and with (b)
      Gauss(K_r) >= 2m for r = 3, 4 (>= m for every r).  Gauss(c_A / (x^(n/2) + 1)) = (r - 1) m + Gauss(K_r) + 8(p - r).  At a seed
      E_ss <= m (claim 64(d)) and E_as(x) <= m for every pair point x: x and the singles are distinct mod n and no single is x + n/2, so
      each chord is <= n/4, and at most one single sits at n/4 from x (two would be n/2 apart).  So D*_min <= 4m + 12 + 8p, and
          |A| = 3:  (M2-G) holds whenever 3m > 36 + E_ss + 2 E_min;
          |A| = 4:  (M2-G) holds whenever m > 44, i.e. n >= 128;
          |A| = 5:  (from content 2 alone) whenever m > 52, i.e. n >= 128;
          |A| >= 6: always (2m > 60).
      n = 64 is covered for every |A| by claim 58's exhaustive census (all 240 odd-attainment orbits).
      [C] (d) What remains of (M2-G).  For |A| = 2 the deep regime tgt >= n, and for |A| = 3 the regime 3m <= 36 + E_ss + 2 E_min, both at
      n >= 128.  In both the first digit already holds (claim 64(d): n/2 + ord(H_11/2 mod 2) > tgt always), so a failure would need a
      layer one turn up (the second digit of pi_0 psi, or the eps H_21 terms) to fall below the target; [T] it never does on the 27 deep
      seeds of 600 at 128 (claim 62(f), margins >= 40).  These layers are mod-4 objects (the second digit is not read off a mod-2
      reduction), so the F2 machinery of claims 64-65 does not reach them as it stands.  So (F) for e = 1 odd-attainment seed births
      is proved at n >= 128 outside these two deep regimes, and at n = 64 by census; even attainment, e = 2 seeds and coincidence folds
      are not addressed.  The prize is not proved.
  (66) [P] / [T] / [C] The second layer peels like the first: (M2-G) for every |A| at every level n >= 128, so lemma (F) for e = 1
      odd-attainment seed births is proved at n >= 128 (and holds at n = 64 by claim 58's census).  Notation of claims 62-65.
      Mechanism (the "glue across mods" in its plainest form): subtract from H_11/2 a product lift of its mod-2 factorisation, so that the
      next digit is again a mod-2 object; that object and the first digit of the next Hasse layer factor exactly like claim 64's W.
      The deep regime only ever needs this one extra digit, because at a seed the target stays below three turns.
      [P] (a) The lift.  Phi~ := y^lo (1 + y_a^4)(1 + y_b^4)(P_a X~ + P_b Y~)^2 over Z (X~, Y~ the 0/1 lifts of claim 64's X, Y) reduces to
      Phi mod 2, and Gauss is multiplicative: Gauss(1 + x^(4k)) = 4, Gauss(P_x) = E_as(x), Gauss(X~) >= min(ord(X mod 2), m) >= 14, so
      Gauss(Phi~) >= 36 + 2 E_min.  Put Psi_2 := (H_11/2 - Phi~)/2 in Z[y^(+-1)]; then Gauss(H_11) >= min(m + 36 + 2 E_min,
      2m + ord(Psi_2 mod 2), 3m).  The remainder: K - H_11 = eps_a H_21 + eps_b H_12 + (terms with Gauss >= 3m), and H_21 has content 2,
      so Gauss(eps_a H_21) >= min(2m + ord(H_21/2 mod 2), 3m).  Hence
          Gauss(K) >= min(m + 36 + 2 E_min,  2m + ord L  (L = Psi_2, H_21/2, H_12/2),  3m).
      [P] (b) The layers (formal computation of the Hasse coefficients in Z/4 and Z/8, re-run by the harness): each L is
      (1 + y_a^4)(1 + y_b^4) U with (y_a + y_b) U = P_a X_L + P_b Y_L, and the bound of claim 64(c) gives ord X_L, ord Y_L >= 40.  So
          ord L >= 8 + E_min + 40 - E_ab = 48 + E_min - E_ab.
      H_12 is H_21 with the pairs exchanged (checked).  [T] The layers have 10,336 (Psi_2) and 2,512 (H_21, H_12) terms mod 2.
      [P] (c) Two chord sums at a seed.  E_ss + 2 E_min and E_ss + E_min + E_ab are nondecreasing in the node values of the labelled
      2-adic tree on {a, b, s, t, u}.  The tree has at most four internal nodes, so the node values are at most n/4, n/8, n/16, n/32, all
      >= 4 when n >= 128.  Every such tree is realised by five classes mod 64 at scale m = 64, and the harness enumerates them:
          E_ss + 2 E_min <= 9m/4,     E_ss + E_min + E_ab <= 15m/8     (n >= 128; both attained).
      So tgt = 28 + E_ss + 2 E_min <= 28 + 9m/4 < 3m at n >= 128.
      [P] (d) The count.
      - Three-turn terms: 3m > tgt.
      - First digit (claim 64): m + 36 + 2 E_min > tgt.
      - Second digit: 2m + 48 + E_min - E_ab > 28 + E_ss + 2 E_min = tgt, because E_ss + E_min + E_ab <= 15m/8 < 2m + 20.
      So (M2-G) holds for |A| = 2 at every n >= 128, with no regime split.  For |A| = 3, claim 65's condition 3m > 36 + E_ss + 2 E_min
      follows from 9m/4 once m > 48.  With claim 65, (M2-G) holds for every |A| at n >= 128.
      [T] On the 1,500-seed samples at 128 and 256 the deep seeds satisfy the layer bounds; tgt < 3m on every sampled seed.
      [P]/[T] Status of (F).  For e = 1 odd-attainment seed births, by claims 57-58:
      - (F) is proved at every n >= 128 from (F5) (claim 61) and (M2-G) (claims 64-66).
      - At n = 64 it holds by claim 58's census.
      [C] R1's other cases are not addressed here: even attainment (where the equal residuals cancel and (F) is replaced by a deeper
      statement), e = 2 seeds, and coincidence folds.  The prize is not proved.
Runtime: about 210 s at load about 1.5 (claims 47-66 about 115 s).  The prize is not proved.
"""
import itertools
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026lz_nine_points_and_seed_step import excess as lz_excess  # noqa: E402

import numpy as np  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
SEVEN = [1, 9, 17, 49, 69, 97, 101]
ELEVEN = [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57]
_BM = {}


def bval(n, rows, kb=24):
    """exact pi-adic valuations of many elements (None for 0); c_j mod 2^kb suffices below kb turns."""
    if n not in _BM:
        _BM[n] = np.array([[comb(i, j) % (1 << kb) for j in range(n)] for i in range(n)], dtype=np.int64)
    A = np.array([[x % (1 << kb) for x in r] for r in rows], dtype=np.int64)
    Cm = (A @ _BM[n]) % (1 << kb)
    out = []
    for row in Cm:
        best = None
        for j, c in enumerate(row):
            c = int(c)
            if c:
                vv = n * v2(c) + j
                best = vv if best is None else min(best, vv)
        out.append(best)
    return out


def emin(n, ks):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))


def lifted(cs, L, n):
    return [(c + n * ((L >> i) & 1)) % (2 * n) for i, c in enumerate(cs)]


def S1(C, ks):
    et = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    tot = [0] * C.n
    for S in itertools.combinations(range(len(ks)), 5):
        p = C.mono(0)
        for i, j in itertools.combinations(S, 2):
            p = C.mul(p, C.sub(et[i], et[j]))
        tot = C.add(tot, p)
    return tot


def rref(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            if v ^ b < v:
                v ^= b
        if v:
            basis.append(v)
    return basis


def min_form(ann_new):
    return min(ann_new, key=lambda l: (bin(l).count("1"), l))


class Flag:
    def __init__(self, n, cs, window=True):
        self.n, self.cs, self.N = n, cs, len(cs)
        C = self.C = Cyc(n)
        self.floor = 4 * self.N + n + emin(n, cs)
        self.G = {L: C.G(lifted(cs, L, n)) for L in range(2 ** self.N)}
        vals = bval(n, [self.G[L] for L in range(2 ** self.N)])
        assert None not in vals
        self.ex = {L: vals[L] - self.floor for L in range(2 ** self.N)}
        self.levels = sorted(set(self.ex.values()))
        self.rows = []
        prev_ann = set()
        for e in self.levels:
            V = [L for L in self.ex if self.ex[L] >= e]
            a0 = V[0]
            Wb = rref([a ^ a0 for a in V])
            affine = 2 ** len(Wb) == len(V)
            ann = [l for l in range(1, 2 ** self.N) if all(bin(l & w).count("1") % 2 == 0 for w in Wb)] if self.N <= 11 else []
            new = [l for l in ann if l not in prev_ann]
            prev_ann = set(ann)
            m2 = None
            if window and len(Wb) >= 2:
                diffs = [C.sub(C.add(self.G[L ^ h ^ k], self.G[L]), C.add(self.G[L ^ h], self.G[L ^ k]))
                         for L in V for h, k in itertools.combinations(Wb, 2)]
                vs = [v for v in bval(n, diffs) if v is not None]
                m2 = min(vs) - self.floor if vs else None
            self.rows.append(dict(e=e, size=len(V), dim=len(Wb), affine=affine, form=min_form(new) if new else None, m2=m2))

    def form_classes(self, l):
        return {self.cs[i] % self.n for i in range(self.N) if (l >> i) & 1}


def part1_2_3():
    t = time.time()
    n = 64
    F7 = Flag(n, SEVEN)
    C = F7.C
    # (1) global flip
    for F in (F7,):
        full = 2 ** F.N - 1
        assert all(F.G[L] == F.G[L ^ full] for L in F.G)
    E7 = emin(n, SEVEN)
    sk7 = C.val(S1(C, SEVEN)) - 20 - E7
    assert sk7 == 44
    assert lz_excess(C, SEVEN) == 112
    assert [r["e"] for r in F7.rows] == [48, 80, 96, 104, 112]
    assert [r["dim"] for r in F7.rows] == [7, 6, 5, 4, 3] and all(r["affine"] for r in F7.rows)
    assert [F7.form_classes(r["form"]) for r in F7.rows[1:]] == [{1, 17, 33, 49}, {1, 17}, {1, 49}, {5, 37}]
    assert [r["m2"] for r in F7.rows] == [80, 112, 128, 160, 192]
    assert all(r["m2"] - r["e"] >= 32 for r in F7.rows)
    print(f"(1)-(3) seven points: flag 48>80>96>104>112, dims 7..3, forms quad/{{1,17}}/{{1,49}}/{{5,37}}, window margins >= 32 "
          f"[{time.time() - t:.0f} s]")
    t = time.time()
    F11 = Flag(n, ELEVEN)
    full = 2 ** 11 - 1
    assert all(F11.G[L] == F11.G[L ^ full] for L in range(0, 2 ** 11, 7))
    assert [r["e"] for r in F11.rows] == [48, 72, 80, 96, 104, 112, 120, 128, 136, 144, 184]
    assert [r["dim"] for r in F11.rows] == list(range(11, 0, -1)) and all(r["affine"] for r in F11.rows)
    assert F11.form_classes(F11.rows[1]["form"]) == {5, 21, 37, 53}
    assert F11.form_classes(F11.rows[2]["form"]) == {17, 25, 49, 57}
    assert [r["m2"] for r in F11.rows[:-1]] == [104, 112, 112, 136, 144, 144, 168, 168, 200, 208]
    assert all(r["m2"] - r["e"] >= 32 for r in F11.rows[:-1])
    E11 = emin(n, ELEVEN)
    C = F11.C
    for L in (0, 1, 6):
        assert C.val(S1(C, lifted(ELEVEN, L, n))) - 20 - E11 == 44
    print(f"(3) eleven points: full flag of 10 steps 48 -> 184, u 4 -> 140, skeleton 44 on lifts 0, 1, 6, margins >= 32 "
          f"[{time.time() - t:.0f} s]")
    return F7, F11


def part4():
    t = time.time()
    rng = random.Random(3)
    n, N = 64, 7
    C = Cyc(n)
    classes = list(range(1, n, 4))
    steps, dep, done = set(), 0, 0
    while done < 40:
        npairs = rng.randint(2, 3)
        base = rng.sample([c for c in classes if c < n // 2], npairs)
        S = set(base) | {c + n // 2 for c in base}
        rest = [c for c in classes if c not in S and (c + n // 2) % n not in S]
        while len(S) < N:
            c = rng.choice(rest)
            S.add(c)
            rest = [r for r in rest if r != c and r != (c + n // 2) % n]
        cs = sorted(S)
        floor = 4 * N + n + emin(n, cs)
        vals = bval(n, [C.G(lifted(cs, L, n)) for L in range(2 ** (N - 1))])
        assert None not in vals
        ex = {L: v - floor for L, v in enumerate(vals)}
        lev = sorted(set(ex.values()))
        for e in lev:
            V = [L for L in ex if ex[L] >= e]
            assert 2 ** len(rref([a ^ V[0] for a in V])) == len(V), (cs, e)
        dep += len(lev) > 1
        steps |= {b - a for a, b in zip(lev, lev[1:])}
        done += 1
    assert steps and all(s % 8 == 0 and 8 <= s <= 48 for s in steps)
    print(f"(4) census: 40 seven-point seeds at 64, {dep} lift-dependent, all flags affine, steps {sorted(steps)} [{time.time() - t:.0f} s]")
    t = time.time()
    named = {(1, 5, 17, 41, 49, 97, 101): (112, 136), (1, 5, 9, 33, 37, 49, 81): (112, 128), (1, 17, 21, 25, 29, 65, 81): (112, 120),
             (1, 17, 21, 25, 61, 65, 81): (112, 136), (1, 5, 17, 33, 61, 65, 97): (96, 144), (1, 9, 17, 25, 33, 65, 97): (96, 104),
             (1, 5, 9, 25, 29, 73, 89): (112, 136), (1, 5, 29, 69, 81, 93, 113): (120, 136), (1, 5, 9, 37, 53, 65, 73): (120, 136)}
    for cs, lev in named.items():
        F = Flag(128, list(cs))
        assert tuple(r["e"] for r in F.rows) == lev and all(r["affine"] for r in F.rows), cs
        assert F.rows[0]["m2"] - F.rows[0]["e"] >= 80, cs
        assert bin(F.rows[1]["form"]).count("1") in (2, 4), cs
    print(f"(4) level 128: nine named lift-dependent seeds, one step each (8..48), form an XOR of 2 or 4 bits, margin >= 80 "
          f"[{time.time() - t:.0f} s]")


def part5(F7):
    t = time.time()
    n = 64
    C = F7.C
    # [P] twist identity, checked exactly
    for a, b in itertools.permutations(range(7), 2):
        ka, kb = SEVEN[a], SEVEN[b]
        ea, eb = C.add(C.mono(ka), C.mono(-ka)), C.add(C.mono(kb), C.mono(-kb))
        lhs = C.sub(C.scal(-1, ea), eb)
        rhs = C.scal(-1, C.add(C.sub(ea, eb), C.scal(2, eb)))
        assert lhs == rhs
        Eab = 2 ** v2((ka - kb) % (2 * n))
        assert C.val(C.scal(2, eb)) - C.val(C.sub(ea, eb)) == n - Eab
    g0 = F7.G[0]
    idx = {c % n: i for i, c in enumerate(SEVEN)}

    def d(classes):
        h = sum(1 << idx[c] for c in classes)
        return C.val(C.sub(F7.G[h], g0)) - F7.floor
    assert [d([c]) for c in (1, 17, 33, 49)] == [48] * 4
    assert d([1, 33]) == d([17, 49]) == 80
    assert d([5]) == d([37]) == 104 and d([5, 37]) == 144
    assert d([9]) == 128
    print(f"(5) lift twist one turn minus the chord; pairing: single 48 / pair 80, (5,37): 104 / 144 [{time.time() - t:.0f} s]")


def perm_sign(t):
    s = 1
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            if t[i] > t[j]:
                s = -s
    return s


def part6():
    t = time.time()
    rng = random.Random(5)

    def run(n, cs, lifts, nrel):
        C = Cyc(n)
        N = len(cs)
        floor = 4 * N + n + emin(n, cs)
        out = []
        for L in lifts:
            ks = lifted(cs, L, n)
            w = [C.sub(C.mono(-2 * k), C.mono(2 * k)) for k in ks]
            et = [C.add(C.mono(k), C.mono(-k)) for k in ks]
            pG, pV = {}, {}
            for S in itertools.combinations(range(N), 5):
                tv = C.mono(0)
                for i, j in itertools.combinations(S, 2):
                    tv = C.mul(tv, C.sub(et[i], et[j]))
                pV[S] = tv
                tg = C.G([ks[i] for i in S])
                for k in range(N):
                    if k not in S:
                        tg = C.mul(tg, w[k])
                pG[S] = tg
            rels = [(R, Q) for R in itertools.combinations(range(N), 3)
                    for Q in itertools.combinations([x for x in range(N) if x not in R], 4)]
            rels = rng.sample(rels, min(nrel, len(rels)))
            defs = []
            for p, exact in ((pV, True), (pG, False)):
                tots, terms = [], []
                for R, (i, j, k, l) in rels:
                    def P(a, b):
                        tt = R + (a, b)
                        return C.scal(perm_sign(tt), p[tuple(sorted(tt))])
                    ts = [C.mul(P(i, j), P(k, l)), C.scal(-1, C.mul(P(i, k), P(j, l))), C.mul(P(i, l), P(j, k))]
                    tots.append(C.add(C.add(ts[0], ts[1]), ts[2]))
                    terms += ts
                if exact:
                    assert not any(any(x) for x in tots)
                else:
                    tv = bval(n, terms)
                    vv = bval(n, tots)
                    defs = [v - min(tv[3 * q:3 * q + 3]) for q, v in enumerate(vv) if v is not None]
            tot = [0] * n
            for x in pG.values():
                tot = C.add(tot, x)
            g = C.G(ks)
            out.append((C.val(g) - floor, min(defs), C.val(C.sub(g, tot)) - floor))
        return out
    r7 = run(64, SEVEN, [0, 9, 18], 25)
    assert [x[0] for x in r7] == [112, 80, 104] and all(x[1] == 48 for x in r7) and all(x[2] == 128 for x in r7)
    r11 = run(64, ELEVEN, [0, 97], 25)
    assert [x[0] for x in r11] == [184, 48] and all(x[1] == 48 for x in r11) and all(x[2] == 112 for x in r11)
    rg = run(64, [29, 37, 49, 61, 89, 109, 117], [0], 25)
    assert rg[0][0] == 0 and rg[0][1] == 48
    rd = run(128, [1, 17, 33, 97, 137, 193, 201], [0, 21], 25)
    assert all(x[0] == 96 and x[1] == 96 for x in rd)
    print(f"(6) Plucker defect rel 3n/4 (48 at 64, 96 at 128), lift-independent; N = 11 committee remainder rel 112 < 184 "
          f"[{time.time() - t:.0f} s]")


def part7():
    t = time.time()
    n = 64

    def dil(cs, step):
        N = len(cs)
        C1, C2 = Cyc(n), Cyc(2 * n)
        E1 = emin(n, cs)
        dcs = [2 * c - 1 for c in cs]
        E2 = emin(2 * n, dcs)
        assert E2 == 2 * E1
        sk = (C1.val(S1(C1, cs)) - 20 - E1, C2.val(S1(C2, dcs)) - 20 - E2)
        pairs = set()
        for L in range(0, 2 ** N, step):
            k1 = lifted(cs, L, n)
            e1 = C1.val(C1.G(k1)) - (4 * N + n + E1)
            e2 = C2.val(C2.G([(2 * k - 1) % (4 * n) for k in k1])) - (4 * N + 2 * n + E2)
            pairs.add((e1, e2))
        return sk, pairs
    sk, p7 = dil(SEVEN, 1)
    assert sk == (44, 92) and p7 == {(48, 104), (80, 96), (96, 96), (104, 96), (112, 96)}
    sk, p11 = dil(ELEVEN, 9)
    assert sk == (44, 92) and all(e2 == (104 if e1 == 48 else 96) for e1, e2 in p11) and max(e1 for e1, _ in p11) >= 136
    print(f"(7) block-spin step: flags collapse to excess {{96, 104}} at 128 (u in {{4, 12}}), skeleton 44 -> 92 [{time.time() - t:.0f} s]")


def part8(F7, F11):
    t = time.time()
    out = []
    for F in (F7, F11):
        N, n = F.N, F.n
        A = [list(F.G[L]) for L in range(2 ** N)]
        h = 1
        while h < 2 ** N:
            for i in range(0, 2 ** N, 2 * h):
                for j in range(i, i + h):
                    a, b = A[j], A[j + h]
                    A[j], A[j + h] = [x + y for x, y in zip(a, b)], [x - y for x, y in zip(a, b)]
            h *= 2
        assert all(x % 2 ** N == 0 for r in A for x in r)
        W = [[x // 2 ** N for x in r] for r in A]
        vals = bval(n, W)
        assert all(vals[S] is None for S in range(2 ** N) if bin(S).count("1") % 2)
        pair = min(vals[S] for S in range(2 ** N) if bin(S).count("1") == 2 and vals[S] is not None) - F.floor
        out.append((vals[0] - F.floor, pair))
    assert out == [(168, -48), (160, -24)]
    print(f"(8) Walsh: odd |A| vanish; lift average rel 168 / 160, pair couplings rel -48 / -24 [{time.time() - t:.0f} s]")


def part10_13(F7):
    t = time.time()
    n = 64

    def pairs_of(cs):
        cls = [c % n for c in cs]
        return [(i, j) for i in range(len(cs)) for j in range(len(cs)) if cls[j] == (cls[i] + n // 2) % n and cls[i] < n // 2]

    # (10)
    deep = [L for L in F7.ex if F7.ex[L] == 112]
    idx = {c % n: i for i, c in enumerate(SEVEN)}
    bit = lambda L, c: (L >> idx[c]) & 1
    assert len(deep) == 8 and 0 in deep
    assert all(bit(L, 1) == bit(L, 17) == bit(L, 33) == bit(L, 49) and bit(L, 5) == bit(L, 37) for L in deep)
    C = F7.C
    # (11) one-pair values, seven points, every lift
    for L in range(2 ** 7):
        ks = lifted(SEVEN, L, n)
        g = F7.G[L]
        for (i, j), vh in zip(pairs_of(SEVEN), (16, 16, 72)):
            k2 = list(ks)
            k2[j] = (ks[i] + n) % (2 * n)
            assert C.val(C.G(k2)) - F7.floor == vh
            assert (F7.ex[L] > vh) == (vh == 16 or F7.ex[L] > 48)
    C11 = Cyc(n)
    floor11 = 4 * 11 + n + emin(n, ELEVEN)
    for L in list(range(0, 2 ** 10, 37)) + [0]:
        ks = lifted(ELEVEN, L, n)
        ex = C11.val(C11.G(ks)) - floor11
        for (i, j), vh in zip(pairs_of(ELEVEN), (16, 40, 16, 40)):
            k2 = list(ks)
            k2[j] = (ks[i] + n) % (2 * n)
            assert C11.val(C11.G(k2)) - floor11 == vh and ex > vh
        tp = []
        for (i, j), (k, l) in itertools.combinations(pairs_of(ELEVEN), 2):
            k2 = list(ks)
            k2[j] = (ks[i] + n) % (2 * n)
            k2[l] = (ks[k] + n) % (2 * n)
            tp.append(C11.val(C11.G(k2)) - floor11)
        assert max(tp) <= 64 and (L != 0 or ex - max(tp) == 120)
    print(f"(10)-(11) V_max explicit; cancelling on every lift, 120 below every two-pair value at V_max "
          f"[{time.time() - t:.0f} s]")
    t = time.time()

    # (12) pair polynomial
    def hasse(Cy, ks, i, j, floor):
        tot = {e: [0] * n for e in range(-4, 5)}
        for m in range(2 * n):
            k2 = list(ks)
            k2[j] = (ks[i] + n + m) % (2 * n)
            F = Cy.G(k2)
            for e in tot:
                tot[e] = Cy.add(tot[e], Cy.mul(F, Cy.mono(-m * e)))
        c = {}
        for e in tot:
            assert all(x % (2 * n) == 0 for x in tot[e])
            c[e] = [x // (2 * n) for x in tot[e]]
        m0 = (ks[j] - ks[i] - n) % (2 * n)
        vu = Cy.val(Cy.sub(Cy.mono(m0), Cy.mono(0)))
        assert vu == n // 2
        out = []
        for jj in range(9):
            h = [0] * n
            for e in c:
                h = Cy.add(h, Cy.scal(comb(e + 4, jj), c[e]))
            out.append(Cy.val(h) + jj * vu - floor)
        return out
    i, j = pairs_of(SEVEN)[0]
    for L in (0, 1):
        assert hasse(C, lifted(SEVEN, L, n), i, j, F7.floor) == [16, 16, 40, 72, 96, 140, 164, 196, 216]
    i, j = pairs_of(ELEVEN)[0]
    d11 = hasse(C11, lifted(ELEVEN, 0, n), i, j, floor11)
    assert d11 == [16, 16, 40, 76, 96, 140, 164, 200, 216] and d11[6] < 184 < d11[7]
    print(f"(12) pair polynomial term depths lift-independent; the excess counts cancelled orders (184 past orders 0-6) "
          f"[{time.time() - t:.0f} s]")


def part14():
    t = time.time()
    n = 64
    for cs, E0, cnt, lifts in ((SEVEN, 88, 4, range(0, 64, 9)), (ELEVEN, 64, 84, (0, 6))):
        N = len(cs)
        C = Cyc(n)
        E = emin(n, cs)
        assert E == E0
        tiers = sorted(sum(2 ** v2((cs[a] - cs[b]) % (2 * n)) for a, b in itertools.combinations(S, 2))
                       for S in itertools.combinations(range(N), 5))
        assert tiers.count(E) == cnt
        for L in lifts:
            ks = lifted(cs, L, n)
            et = [C.add(C.mono(k), C.mono(-k)) for k in ks]
            xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
            w = [C.sub(C.mono(-2 * k), C.mono(2 * k)) for k in ks]
            D, Z = [0] * n, [0] * n
            for S in itertools.combinations(range(N), 5):
                a, b = C.mono(0), C.mono(0)
                for i, j in itertools.combinations(S, 2):
                    a, b = C.mul(a, C.sub(et[i], et[j])), C.mul(b, C.sub(xi[i], xi[j]))
                D = C.add(D, C.mul(a, b))
                z = C.mul(a, a)
                for k in range(N):
                    if k not in S:
                        z = C.mul(z, w[k])
                Z = C.add(Z, z)
            assert C.val(D) - 2 * (20 + E) == 88 and C.val(Z) - 2 * (20 + E) - 4 * (N - 5) == 88
    print(f"(14) even cheapest tiers (4, 84); moment determinant and Coulomb-gas Z at excess 88 = 2 x skeleton on every lift [{time.time() - t:.0f} s]")


def part15(F7):
    t = time.time()

    def lower_hull(pts):
        hull = []
        for p in pts:
            while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
                hull.pop()
            hull.append(p)
        return hull
    for d in ([16, 16, 40, 72, 96, 140, 164, 196, 216], [16, 16, 40, 76, 96, 140, 164, 200, 216]):
        pts = [(j, d[j] - 32 * j) for j in range(9)]
        hull = lower_hull(pts)
        assert hull == [(0, 16), (1, -16), (2, -24), (4, -32), (8, -40)]
        roots = []
        for (a, va), (b, vb) in zip(hull, hull[1:]):
            roots += [(va - vb) // (b - a)] * (b - a)
        assert roots == [32, 8, 4, 4, 2, 2, 2, 2] and sum(r for r in roots if r < 32) == 24
    n = 64
    idx = {c % n: i for i, c in enumerate(SEVEN)}
    for c in (33, 49, 1, 17):
        e = 1 << idx[c]
        for L in range(128):
            a, b = F7.ex[L], F7.ex[L ^ e]
            assert min(a, b) == 48 and (a == 48 or b == 48)
    C = Cyc(n)
    floor = 4 * 11 + n + emin(n, ELEVEN)
    i37 = [k % n for k in ELEVEN].index(37)
    for L in range(0, 2 ** 11, 32):
        a = C.val(C.G(lifted(ELEVEN, L, n))) - floor
        b = C.val(C.G(lifted(ELEVEN, L ^ (1 << i37), n))) - floor
        assert min(a, b) == 48 and (a == 48 or b == 48)
    print(f"(15) one root r1 of valuation n/2; excess = v(u0 - r1) - 16; an orientation flip of an octagon pair always meets 48 "
          f"[{time.time() - t:.0f} s]")


def part16():
    t = time.time()
    n = 64
    C = Cyc(n)
    floor = 4 * 7 + n + emin(n, SEVEN)

    def aut(a, c):
        out = [0] * n
        for i, x in enumerate(a):
            if x:
                out = C.add(out, C.scal(x, C.mono(i * c)))
        return out
    sig, tau, kap = 1 + n // 2, 1 + n, -1
    for L in (0, 1):
        ks = lifted(SEVEN, L, n)
        i, j = 0, 5
        g = C.G(ks)
        assert aut(g, sig) == C.scal(-1, g) and aut(g, tau) == g and aut(g, kap) == g
        tot = {e: [0] * n for e in range(-4, 5)}
        for m in range(2 * n):
            k2 = list(ks)
            k2[j] = (ks[i] + n + m) % (2 * n)
            F = C.G(k2)
            for e in tot:
                tot[e] = C.add(tot[e], C.mul(F, C.mono(-m * e)))
        c = {e: [x // (2 * n) for x in tot[e]] for e in tot}
        assert all(aut(c[e], sig) == C.scal(-1, c[e]) and aut(c[e], tau) == c[e] and aut(c[-e], kap) == c[e] for e in c)
        h = []
        for jj in range(3):
            x = [0] * n
            for e in c:
                x = C.add(x, C.scal(comb(e + 4, jj), c[e]))
            h.append(x)
        m0 = (ks[j] - ks[i] - n) % (2 * n)
        assert m0 % 4 == 0
        u0 = C.sub(C.mono(m0), C.mono(0))
        assert aut(u0, sig) == u0 and aut(u0, tau) == u0 and C.val(C.sub(u0, aut(u0, kap))) == n
        lin = C.add(h[0], C.mul(u0, h[1]))
        assert C.val(lin) - C.val(h[1]) == 56
        assert C.val(h[2]) + 2 * (n // 2) - C.val(h[1]) == 56
        assert C.val(g) - floor == (112 if L == 0 else 48)
    print(f"(16) sigma, tau, kappa fix u0 and r1 (G sigma-odd); first order h0/h1 meets u0 only at 56 on every lift [{time.time() - t:.0f} s]")


def part17(F7):
    t = time.time()
    from math import factorial as fa, prod
    d = {2: 40, 3: 72, 4: 96, 5: 140, 6: 164, 7: 196, 8: 216}
    tab = {}
    for ms in itertools.product(range(5), range(3), range(2), range(2)):
        m = {j: x for j, x in zip((2, 3, 4, 5), ms) if x}
        if not m:
            continue
        M = sum(j * x for j, x in m.items())
        k = sum(m.values())
        c = fa(M) // (fa(M - k + 1) * prod(fa(x) for x in m.values()))
        tab[tuple(sorted(m.items()))] = 32 + sum(x * (d[j] - 16) for j, x in m.items()) + 64 * v2(c)
    assert tab[((2, 1),)] == 56 and tab[((3, 1),)] == 88 and tab[((2, 3),)] == 104
    assert tab[((4, 1),)] == tab[((2, 1), (3, 1))] == 112 and tab[((2, 2),)] == 144
    assert min(v for key, v in tab.items() if key not in (((2, 1),), ((3, 1),), ((2, 3),), ((4, 1),), ((2, 1), (3, 1)))) == 136
    n = 64
    C = F7.C

    def pw(a, k):
        r = C.mono(0)
        for _ in range(k):
            r = C.mul(r, a)
        return r
    terms = [{}, {2: 1}, {3: 1}, {2: 3}, {4: 1}, {2: 1, 3: 1}]
    expect = {48: [56, 64, 64, 64, 64, 64], 80: [56, 88, 96, 96, 96, 96], 96: [56, 88, 104, 112, 124, 112],
              104: [56, 88, 104, 128, 112, 120], 112: [56, 88, 104, 120, 112, 128]}
    seen = set()
    for L in range(64):
        ex = F7.ex[L]
        if ex in seen:
            continue
        seen.add(ex)
        ks = lifted(SEVEN, L, n)
        tot = {e: [0] * n for e in range(-4, 5)}
        for m in range(2 * n):
            k2 = list(ks)
            k2[5] = (ks[0] + n + m) % (2 * n)
            F = C.G(k2)
            for e in tot:
                tot[e] = C.add(tot[e], C.mul(F, C.mono(-m * e)))
        c = {e: [x // (2 * n) for x in tot[e]] for e in tot}
        h = []
        for jj in range(5):
            x = [0] * n
            for e in c:
                x = C.add(x, C.scal(comb(e + 4, jj), c[e]))
            h.append(x)
        u0 = C.sub(C.mono((ks[5] - ks[0] - n) % (2 * n)), C.mono(0))
        D = 7
        acc = C.mul(u0, pw(h[1], D))
        out = []
        for m in terms:
            M = sum(j * x for j, x in m.items())
            k = sum(m.values())
            coef = fa(M) // (fa(M - k + 1) * prod(fa(x) for x in m.values())) if m else 1
            tt = C.scal(coef * (-1) ** (M + 1), pw(h[0], M - k + 1))
            for j, x in m.items():
                tt = C.mul(tt, pw(h[j], x))
            acc = C.sub(acc, C.mul(tt, pw(h[1], D - (M + 1))))
            out.append(C.val(acc) - D * C.val(h[1]))
        assert out == expect[ex] and out[-1] == ex + 16, (ex, out)
    assert seen == set(expect)
    cnt = {e: sum(1 for L in F7.ex if F7.ex[L] == e) for e in expect}
    assert cnt == {48: 64, 80: 32, 96: 16, 104: 8, 112: 8}
    print(f"(17) Lagrange pulling series: one series depth class per flag step (56, 88, 104, 112 -> levels 64 ... 120), "
          f"agreement excess + 16 [{time.time() - t:.0f} s]")


def part18(F11):
    t = time.time()
    from math import factorial as fa, prod
    from itertools import groupby
    n = 64
    C = F11.C
    I, J = 1, 7
    levels = {}
    for L in range(2 ** 10):
        levels.setdefault(F11.ex[L], L)
    assert sorted(levels) == [48, 72, 80, 96, 104, 112, 120, 128, 136, 144, 184]
    seqs = {}
    for ex, L in levels.items():
        ks = lifted(ELEVEN, L, n)
        tot = {e: [0] * n for e in range(-4, 5)}
        for m in range(2 * n):
            k2 = list(ks)
            k2[J] = (ks[I] + n + m) % (2 * n)
            F = C.G(k2)
            for e in tot:
                tot[e] = C.add(tot[e], C.mul(F, C.mono(-m * e)))
        c = {e: [x // (2 * n) for x in tot[e]] for e in tot}
        h = []
        for jj in range(9):
            x = [0] * n
            for e in c:
                x = C.add(x, C.scal(comb(e + 4, jj), c[e]))
            h.append(x)
        u0 = C.sub(C.mono((ks[J] - ks[I] - n) % (2 * n)), C.mono(0))
        d = [C.val(x) + j * (n // 2) - F11.floor for j, x in enumerate(h)]
        assert d == [16, 16, 40, 76, 96, 140, 164, 200, 216]
        T = []
        for ms in itertools.product(range(9), range(5), range(4), range(3), range(2), range(2), range(2)):
            m = {j: x for j, x in zip(range(2, 9), ms) if x}
            if not m:
                continue
            M = sum(j * x for j, x in m.items())
            k = sum(m.values())
            cf = fa(M) // (fa(M - k + 1) * prod(fa(x) for x in m.values()))
            dep = 32 + sum(x * (d[j] - 16) for j, x in m.items()) + n * v2(cf)
            if dep <= 216:
                T.append((dep, m, cf, M, k))
        T.sort(key=lambda z: z[0])
        D = max(z[3] for z in T) + 1
        pw = {}

        def P(j, e):
            if (j, e) not in pw:
                r = C.mono(0)
                for _ in range(e):
                    r = C.mul(r, h[j])
                pw[(j, e)] = r
            return pw[(j, e)]
        vh1 = C.val(h[1])
        acc = C.add(C.mul(u0, P(1, D)), C.mul(P(0, 1), P(1, D - 1)))
        seq = [(32, C.val(acc) - D * vh1)]
        for dep, grp in groupby(T, key=lambda z: z[0]):
            for _, m, cf, M, k in grp:
                tt = C.scal(cf * (-1) ** (M + 1), P(0, M - k + 1))
                for j, x in m.items():
                    tt = C.mul(tt, P(j, x))
                acc = C.sub(acc, C.mul(tt, P(1, D - (M + 1))))
            seq.append((dep, C.val(acc) - D * vh1))
        assert seq[-1][1] == ex + 16, (ex, seq)
        seqs[ex] = seq
    deep = seqs[184]
    leave = {}
    for ex, sq in seqs.items():
        if ex == 184:
            continue
        leave[ex] = next(a[0] for a, b in zip(sq, deep) if a[1] != b[1])
    assert leave == {48: 56, 72: 56, 80: 92, 96: 104, 104: 116, 112: 116, 120: 116, 128: 140, 136: 144, 144: 156}
    dd = dict(deep)
    assert dd[172] == 192 and dd[180] == 192 and dd[192] == 200
    lv = sorted(levels)
    gaps = [b - a for a, b in zip(lv, lv[1:])]
    assert gaps == [24, 8, 16, 8, 8, 8, 8, 8, 8, 40] and max(gaps[:-1]) <= n // 2 < gaps[-1] < n
    forms = [F11.form_classes(r["form"]) for r in F11.rows[1:]]
    assert forms[0] == {5, 21, 37, 53} and forms[1] == {17, 25, 49, 57} and forms[5] == {9, 13}
    print(f"(18) eleven-point pulling series reaches excess + 16 on all 11 levels; steps leave at classes 56,56,92,104,116,116,116,140,144,156; "
          f"gaps <= 32 except the last 40 [{time.time() - t:.0f} s]")


def part19(F11):
    t = time.time()
    from math import factorial as fa
    for m in range(1, 65):
        cat = fa(2 * m) // (fa(m + 1) * fa(m))
        assert v2(cat) == bin(m + 1).count("1") - 1
    n = 64
    C = F11.C
    I, J = 1, 7
    floor = F11.floor
    Lm = 0
    assert F11.ex[Lm] == 184

    def h0(L):
        ks = lifted(ELEVEN, L, n)
        ks[J] = (ks[I] + n) % (2 * n)
        return C.G(ks)
    H0 = h0(Lm)
    vh1 = floor - 16
    ori = lambda L: ((L >> I) ^ (L >> J)) & 1
    found = {}
    for L in range(2 ** 11):
        if ori(L) == ori(Lm) and F11.ex[L] in (144, 72):
            d0 = C.val(C.sub(h0(L), H0))
            found.setdefault(F11.ex[L], set()).add(None if d0 is None else d0 - vh1)
            if len(found.get(144, ())) and len(found.get(72, ())) >= 3:
                break
    assert found[144] == {96} and 88 in found[72]
    classes = [172, 180, 192]
    assert all(160 < c < 200 for c in classes)
    print(f"(19) step = natural-frequency shift; first-order dh0 shift 96 against agreement 160; Catalan v2 = s2(m+1) - 1; "
          f"series classes inside the last flag gap [{time.time() - t:.0f} s]")


def part20(F7, F11):
    t = time.time()
    n = 64

    def table(F, cs, pi, step=1):
        C = F.C
        N = len(cs)
        cl = [c % n for c in cs]
        i, j = cl.index(pi[0]), cl.index(pi[1])
        rest = [x for x in range(N) if x not in (i, j)]
        Er = emin(n, [cs[x] for x in rest])
        floorR = 4 * (N - 2) + n + Er
        out = set()
        for L in range(0, 2 ** N, step):
            if (L >> j) & 1:
                continue
            dG = C.val(C.sub(F.G[L], F.G[L ^ (1 << j)])) - F.floor
            exR = C.val(C.G([lifted(cs, L, n)[x] for x in rest])) - floorR
            out.add((dG, exR, Er - emin(n, cs), min(F.ex[L], F.ex[L ^ (1 << j)])))
        return out
    t7 = table(F7, SEVEN, (1, 33))
    assert t7 == {(48, 0, 16, 48)}
    t7b = table(F7, SEVEN, (5, 37))
    assert {r[0] - (r[1] + r[2]) for r in t7b} == {8, 32} and any(r[0] == 104 for r in t7b)
    t11 = table(F11, ELEVEN, (17, 49), 3)
    assert {r[:3] for r in t11} == {(72, 40, 0)} and all(r[3] <= 72 for r in t11)
    assert 72 in [r["e"] for r in F11.rows] and 104 in [r["e"] for r in F7.rows]
    C = F7.C
    for L in range(0, 128, 2):
        ks = lifted(SEVEN, L, n)
        i, j = 0, 5
        if (L >> j) & 1:
            continue
        ks2 = list(ks)
        ks2[j] = (ks[j] + n) % (2 * n)
        dG = C.sub(F7.G[L], F7.G[L ^ (1 << j)])
        eta = C.add(C.mono(ks[i]), C.mono(-ks[i]))
        sq = C.sub(C.scal(2, C.mono(0)), C.mul(eta, eta))
        red = C.mul(C.mul(sq, sq), C.G([ks[x] for x in range(7) if x not in (i, j)]))
        w0 = (ks[j] - ks[i] - n) % (2 * n)
        u0, u0p = C.sub(C.mono(w0), C.mono(0)), C.sub(C.mono(-w0), C.mono(0))
        lhs, rhs = C.mul(u0, dG), C.mul(C.sub(u0, u0p), red)
        assert max(C.val(C.sub(lhs, rhs)), C.val(C.add(lhs, rhs))) - C.val(lhs) == 24
    print(f"(20) orientation flip = G_(N-2)(rest) + n/2 + 8 in depth (48, 72, 104 are pair levels); near-identity to relative 24 "
          f"[{time.time() - t:.0f} s]")


def part21(F7, F11):
    n = 64
    out = []
    for F in (F7, F11):
        rows = F.rows
        for a, b in zip(rows, rows[1:]):
            pts = sorted(F.form_classes(b["form"]))
            depth = min(2 ** v2((x - y) % n) for x in pts for y in pts if x < y)
            carry = n - depth
            out.append((b["e"] - a["e"], carry))
            assert b["e"] - a["e"] <= carry + 8
    assert [c for c, _ in out] == [32, 16, 8, 8, 24, 8, 16, 8, 8, 8, 8, 8, 8, 40]
    print(f"(21) S_carry holds on all 14 steps: (cost, carry) {out}")


def part22(F7, F11):
    t = time.time()
    n = 64
    from itertools import groupby
    res = []
    for F in (F7, F11):
        N = F.N
        A = [list(F.G[L]) for L in range(2 ** N)]
        h = 1
        while h < 2 ** N:
            for i in range(0, 2 ** N, 2 * h):
                for j in range(i, i + h):
                    a, b = A[j], A[j + h]
                    A[j], A[j + h] = [x + y for x, y in zip(a, b)], [x - y for x, y in zip(a, b)]
            h *= 2
        W = [[x // 2 ** N for x in r] for r in A]
        vals = bval(n, W)
        sp = {S: vals[S] - F.floor for S in range(2 ** N) if vals[S] is not None}
        assert set(sp) == {S for S in range(2 ** N) if bin(S).count("1") % 2 == 0}
        res.append((F, W, sp))
    F, W, sp = res[0]
    cl = [c % n for c in SEVEN]
    pair = {frozenset((cl[a], cl[b])): sp[(1 << a) | (1 << b)] for a in range(7) for b in range(a + 1, 7)}
    assert sorted(v for k, v in pair.items() if v == -48 for _ in [0]) == [-48] * 8
    assert all(pair[frozenset((x, y))] == -48 for x in (5, 37) for y in (1, 17, 33, 49))
    assert pair[frozenset((9, 5))] == pair[frozenset((9, 37))] == 112
    assert (pair[frozenset((1, 33))], pair[frozenset((17, 49))], pair[frozenset((5, 37))]) == (136, 136, 120)
    C = F.C
    order = sorted((v, S) for S, v in sp.items())
    prof = {}
    for L in (0, 1):
        acc = [0] * n
        out = []
        for v, grp in groupby(order, key=lambda z: z[0]):
            for _, S in grp:
                acc = C.add(acc, C.scal(-1 if bin(S & L).count("1") % 2 else 1, W[S]))
            out.append(C.val(acc) - F.floor)
        prof[L] = out
    assert prof[1] == [48] * len(prof[1]) and prof[0][:4] == [64, 80, 88, 112] and set(prof[0][4:]) == {112}
    F, W, sp = res[1]
    assert min(sp[S] for S in sp if bin(S).count("1") == 2) == -24
    print(f"(22) Walsh support = all even characters; pair coefficients from -48 / -24, no carry closed form; "
          f"deepest-lift partial sums 64, 80, 88, 112 then stable [{time.time() - t:.0f} s]")


def part23():
    t = time.time()
    n, N = 64, 7
    C = Cyc(n)
    rng = random.Random(7)
    classes = list(range(1, n, 4))

    def dlist(ks, i, j, floor):
        tot = {e: [0] * n for e in range(-4, 5)}
        for m in range(2 * n):
            k2 = list(ks)
            k2[j] = (ks[i] + n + m) % (2 * n)
            F = C.G(k2)
            for e in tot:
                tot[e] = C.add(tot[e], C.mul(F, C.mono(-m * e)))
        c = {e: [x // (2 * n) for x in tot[e]] for e in tot}
        out = []
        for jj in range(9):
            x = [0] * n
            for e in c:
                x = C.add(x, C.scal(comb(e + 4, jj), c[e]))
            v = C.val(x) if any(x) else None
            out.append(None if v is None else v + jj * (n // 2) - floor)
        return out
    regimes = {"A": 0, "B": 0, "C": 0}
    for _ in range(10):
        npairs = rng.randint(2, 3)
        base = rng.sample([c for c in classes if c < n // 2], npairs)
        S = set(base) | {c + n // 2 for c in base}
        rest = [c for c in classes if c not in S and (c + n // 2) % n not in S]
        while len(S) < N:
            c = rng.choice(rest)
            S.add(c)
            rest = [r for r in rest if r != c and r != (c + n // 2) % n]
        cs = sorted(S)
        E = emin(n, cs)
        floor = 4 * N + n + E
        L = rng.randrange(64)
        ks = lifted(cs, L, n)
        for i in range(N):
            for j in range(N):
                if cs[j] != cs[i] + n // 2:
                    continue
                d = [x if x is not None else 10 ** 6 for x in dlist(ks, i, j, floor)]
                ks2 = list(ks)
                ks2[j] = (ks[j] + n) % (2 * n)
                e1, e2 = C.val(C.G(ks)) - floor, C.val(C.G(ks2)) - floor
                restk = [ks[x] for x in range(N) if x not in (i, j)]
                Er = emin(n, restk)
                exr = C.val(C.G(restk)) - (4 * (N - 2) + n + Er)
                if d[0] < min(d[1:]):
                    regimes["A"] += 1
                    assert e1 == e2 == d[0] == exr + (Er - E)
                elif d[1] < d[0] and d[1] < min(d[2:]):
                    regimes["C"] += 1
                    assert e1 == e2 == d[1]
                else:
                    assert d[0] == d[1] < min(d[2:])
                    regimes["B"] += 1
                    assert min(e1, e2) <= exr + (Er - E) + n // 2
    assert all(regimes.values())
    # quad flip on the eleven-point octagon pairs
    cs = ELEVEN
    cl = [c % n for c in cs]
    j1, j2 = cl.index(37), cl.index(53)
    rest = [x for x in range(11) if cl[x] not in (5, 37, 21, 53)]
    for L in range(0, 2 ** 11, 97):
        L &= ~((1 << j1) | (1 << j2))
        g = lambda LL: C.G(lifted(cs, LL, n))
        d2 = C.add(C.sub(g(L), g(L ^ (1 << j1))), C.sub(g(L ^ (1 << j1) ^ (1 << j2)), g(L ^ (1 << j2))))
        assert C.val(d2) - C.val(C.G([lifted(cs, L, n)[x] for x in rest])) == 80
    print(f"(23) trichotomy on 10 seeds {regimes}; eleven-point octagon quad flip = G_(N-4) + 2(n/2 + 8) [{time.time() - t:.0f} s]")


class _LP:
    MOD = 1 << 20

    def __init__(self, arr, off):
        self.a = np.asarray(arr, dtype=np.int64) % self.MOD
        self.off = off

    def __add__(s, o):
        lo = min(s.off, o.off)
        hi = max(s.off + len(s.a), o.off + len(o.a))
        r = np.zeros(hi - lo, dtype=np.int64)
        r[s.off - lo:s.off - lo + len(s.a)] += s.a
        r[o.off - lo:o.off - lo + len(o.a)] += o.a
        return _LP(r, lo)

    def __sub__(s, o):
        return s + _LP(-o.a, o.off)

    def scal(s, c):
        return _LP(s.a * (c % s.MOD), s.off)

    def __mul__(s, o):
        return _LP(np.convolve(s.a, o.a) % s.MOD, s.off + o.off)


class _E:
    def __init__(s, A, B):
        s.A, s.B = A, B

    def __add__(s, o):
        return _E(s.A + o.A, s.B + o.B)

    def __sub__(s, o):
        return _E(s.A - o.A, s.B - o.B)

    def scal(s, c):
        return _E(s.A.scal(c), s.B.scal(c))

    def __mul__(s, o):
        return _E(s.A * o.A - s.B * o.B, s.A * o.B + s.B * o.A)


def formal_G(ks):
    Z = _LP([0], 0)
    mono = lambda k: _E(_LP([1], k), Z)
    I = _E(Z, _LP([1], 0))
    X, Xi = [mono(k) for k in ks], [mono(-k) for k in ks]

    def esym(vs, m):
        e = [mono(0)] + [_E(Z, Z) for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = e[r] + v * e[r - 1]
        return e

    def qs(vs):
        a, b = _E(Z, Z), mono(0)
        for eta in vs:
            a, b = b - eta * a, a.scal(2) - eta * b
        e = esym(vs, 3)
        return e[1] * a + b, e[3] * a + e[2] * b
    q1, q2 = qs([p + q for p, q in zip(X, Xi)])
    p1, p2 = qs([I * (p - q) for p, q in zip(X, Xi)])
    return q2 * p1 + p2 * q1 + (q1 * p1).scal(2 * (len(ks) - 1))


def taylor_v2(lp, jm=640):
    L = len(lp.a)
    B = np.zeros((L, jm), dtype=np.int64)
    row = np.zeros(jm, dtype=np.int64)
    row[0] = 1
    for i in range(L):
        B[i] = row
        nxt = row.copy()
        nxt[1:] = (row[1:] + row[:-1]) % _LP.MOD
        row = nxt
    c = (lp.a @ B) % _LP.MOD
    return [None if x == 0 else v2(int(x)) for x in c]


def part24():
    t = time.time()
    n0 = 64
    ilift = lambda cs, L: [c + n0 * ((L >> i) & 1) for i, c in enumerate(cs)]  # integer lifts, not reduced

    def invariants(ks, E, N):
        g = formal_G(ks)
        assert not g.A.a.any()
        assert min(v2(int(x)) for x in g.B.a if x) == 1
        vs = taylor_v2(g.B)
        mu = min(v for v in vs if v is not None)
        lam = vs.index(mu)
        js = {}
        for j, v in enumerate(vs):
            if v is not None and v not in js:
                js[v] = j
        return vs, mu, lam - 4 * N - E, {sv: j - 4 * N - E for sv, j in js.items()}

    def nmin(vs, n):
        best = min(n * v + j for j, v in enumerate(vs) if v is not None)
        return best, sum(1 for j, v in enumerate(vs) if v is not None and n * v + j == best)
    E7 = emin(n0, SEVEN)
    vs, mu, lam, js = invariants(SEVEN, E7, 7)
    assert mu == 1 and lam == 80 and js[2] == 16 and js[3] == 0 and 1 not in [v for v in vs[:lam + 4 * 7 + E7]]
    assert nmin(vs, 64)[1] == 2
    C2, C4 = Cyc(128), Cyc(256)
    for L, frozen in ((0, 80), (1, 48)):
        ks = ilift(SEVEN, L)
        vsL, muL, lamL, _ = invariants(ks, E7, 7)
        assert muL == 1 and lamL == frozen
        for Cn, n in ((C2, 128), (C4, 256)):
            assert Cn.val(Cn.G(ks)) - (4 * 7 + n + E7) == frozen
            b, cnt = nmin(vsL, n)
            assert cnt == 1 and b - (4 * 7 + n + E7) == frozen
    frozen_set = set()
    for L in range(0, 64, 4):
        ks = ilift(SEVEN, L)
        _, muL, lamL, jsL = invariants(ks, E7, 7)
        assert muL == 1
        frozen_set.add(lamL)
        assert all((sv - 1) * 128 > lamL - j for sv, j in jsL.items() if sv >= 2)
    assert frozen_set <= {48, 80, 96, 104, 128, 136} and {48, 80} <= frozen_set
    E11 = emin(n0, ELEVEN)
    _, mu, lam, js = invariants(ELEVEN, E11, 11)
    assert mu == 1 and lam == 80 and js[2] == 16
    NINE = [1, 5, 17, 21, 25, 33, 37, 49, 53]
    E9 = emin(n0, NINE)
    _, mu, lam, js = invariants(NINE, E9, 9)
    assert mu == 1 and lam == 72 and js[2] == 48
    print(f"(24) G = i B_J, content 2, mu = 1; frozen excess = lambda - 4N - E_min (80, 80, 72); level-64 tie of the v2 = 2 term at 16 "
          f"[{time.time() - t:.0f} s]")


def part25():
    t = time.time()
    MOD = _LP.MOD
    signed = lambda c: (int(c) % MOD) - MOD if (int(c) % MOD) > MOD // 2 else int(c) % MOD
    rng = random.Random(4)
    for N in (5, 5, 7, 7, 9, 9, 11, 11, 13, 13):
        ks = sorted(rng.sample(range(1, 256, 4), N))
        g = formal_G(ks)
        a = g.B.a
        nz = [i for i, c in enumerate(a) if int(c) % MOD]
        D = 2 * sum(ks) + 2 * ks[-1] + ks[-2] - 2 * ks[0] - ks[1]
        assert g.B.off + nz[-1] == D and g.B.off + nz[0] == -D
        assert signed(a[nz[-1]]) == 2 * (-1) ** ((N - 5) // 2) and abs(signed(a[nz[0]])) == 2
    for ks in (SEVEN, ELEVEN, [1, 5, 17, 21, 25, 33, 37, 49, 53]):
        g = formal_G(ks)
        a = g.B.a
        nz = [i for i, c in enumerate(a) if int(c) % MOD]
        k = sorted(ks)
        assert g.B.off + nz[-1] == 2 * sum(k) + 2 * k[-1] + k[-2] - 2 * k[0] - k[1] and abs(signed(a[nz[-1]])) == 2
    # the char-2 identity B/2 = q1 q2 + q2 R1 + q1 R2 mod 2 on two seven-point integer lifts
    for L in (0, 1):
        ks = [c + 64 * ((L >> i) & 1) for i, c in enumerate(SEVEN)]
        Z = _LP([0], 0)
        mono = lambda k: _E(_LP([1], k), Z)
        I = _E(Z, _LP([1], 0))
        X, Xi = [mono(k) for k in ks], [mono(-k) for k in ks]

        def esym(vs, m):
            e = [mono(0)] + [_E(Z, Z) for _ in range(m)]
            for v in vs:
                for r in range(m, 0, -1):
                    e[r] = e[r] + v * e[r - 1]
            return e

        def qs(vs):
            a, b = _E(Z, Z), mono(0)
            for eta in vs:
                a, b = b - eta * a, a.scal(2) - eta * b
            e = esym(vs, 3)
            return e[1] * a + b, e[3] * a + e[2] * b
        q1, q2 = qs([p + q for p, q in zip(X, Xi)])
        p1, p2 = qs([I * (p - q) for p, q in zip(X, Xi)])
        Q1, Q2, P1, P2 = q1.A, q2.A, p1.B, p2.B
        assert not q1.B.a.any() and not p1.A.a.any()
        d1, d2 = P1 - Q1, P2 - Q2
        assert not (d1.a & 1).any() and not (d2.a & 1).any()
        R1, R2 = _LP(d1.a // 2, d1.off), _LP(d2.a // 2, d2.off)
        model = Q1 * Q2 + Q2 * R1 + Q1 * R2
        B = formal_G(ks).B
        diff = _LP(B.a // 2, B.off) - model
        assert not (diff.a & 1).any()
    print(f"(25) top coefficient of B_J = 2(-1)^((N-5)/2) at x^D on 12 sets, so B_J/2 != 0 mod 2; char-2 identity B/2 = q1q2 + q2R1 + q1R2 "
          f"[{time.time() - t:.0f} s]")


def part26():
    t = time.time()
    from fractions import Fraction as Fr

    def hull(vs):
        pts = [(j, v) for j, v in enumerate(vs) if v is not None]
        h = []
        for p_ in pts:
            while len(h) >= 2 and (h[-1][1] - h[-2][1]) * (p_[0] - h[-2][0]) >= (p_[1] - h[-2][1]) * (h[-1][0] - h[-2][0]):
                h.pop()
            h.append(p_)
        return [(a[0], b[0], Fr(a[1] - b[1], b[0] - a[0])) for a, b in zip(h, h[1:]) if a[1] > b[1]]
    expect = {7: [(6, 12, Fr(1, 2)), (12, 20, Fr(3, 8)), (20, 52, Fr(1, 4)), (52, 68, Fr(1, 16)), (68, 132, Fr(1, 32)), (132, 196, Fr(1, 64))],
              11: [(12, 68, Fr(1, 4)), (68, 76, Fr(1, 8)), (76, 92, Fr(1, 16)), (92, 124, Fr(1, 32)), (124, 188, Fr(1, 64))],
              9: [(10, 12, Fr(1, 2)), (12, 60, Fr(1, 4)), (60, 92, Fr(1, 16)), (92, 116, Fr(1, 24)), (116, 180, Fr(1, 32))]}
    true64 = {7: 112, 11: 184}
    for ks in (SEVEN, ELEVEN, [1, 5, 17, 21, 25, 33, 37, 49, 53]):
        N = len(ks)
        g = formal_G(ks)
        vs = taylor_v2(g.B)
        segs = hull(vs)
        assert segs == expect[N]
        assert all((b - a) % sl.denominator == 0 for a, b, sl in segs)
        lam = segs[-1][1]
        assert vs[lam] == 1 and all(v is None or v >= 1 for v in vs)
        E = emin(64, ks)
        for n in (2, 4, 8, 16, 32, 64, 128, 256):
            vals = [n * v + j for j, v in enumerate(vs) if v is not None]
            mn = min(vals)
            kink = any(sl == Fr(1, n) for _, _, sl in segs)
            assert (vals.count(mn) >= 2) == kink, (N, n)
            if n == 64 and N in true64:
                assert kink and mn - (4 * N + n + E) == 80
                Cy = Cyc(64)
                assert Cy.val(Cy.G(ks)) - (4 * N + n + E) == true64[N]
            if n > max(sl.denominator for _, _, sl in segs if sl.numerator == 1):
                assert vals.count(mn) == 1 and mn == n + lam
    # Lucas formula for lambda on the seven-point set
    g = formal_G(SEVEN)
    MOD = _LP.MOD
    M = [i for i, c in enumerate(g.B.a) if (int(c) % MOD >> 1) & 1]
    lamL = next(j for j in range(2000) if sum(1 for m in M if m & j == j) % 2)
    assert lamL == 196
    print(f"(26) Newton polygons as stated; kinks exactly at segment slopes -1/n; cluster at 64 of length 64 with closeness 32 / 104; "
          f"Lucas lambda = 196 [{time.time() - t:.0f} s]")


def part27():
    t = time.time()
    from collections import Counter as _Ct
    from fractions import Fraction as Fr

    def f2(lp):
        bits = 0
        for i, c in enumerate(lp.a):
            if int(c) & 1:
                bits |= 1 << i
        return bits, lp.off

    def f2half(lp):
        bits = 0
        for i, c in enumerate(lp.a):
            if (int(c) >> 1) & 1:
                bits |= 1 << i
        return bits, lp.off

    def mul(a, b):
        x, ox = a
        y, oy = b
        r = 0
        while y:
            if y & 1:
                r ^= x
            x <<= 1
            y >>= 1
        return r, ox + oy

    def add(a, b):
        x, ox = a
        y, oy = b
        o = min(ox, oy)
        return (x << (ox - o)) ^ (y << (oy - o)), o
    mono = lambda k: (1, k)

    def nrm(z):
        b, o = z
        if b == 0:
            return (0, 0)
        tz = (b & -b).bit_length() - 1
        return (b >> tz, o + tz)

    def esyms(vals, m):
        e = [mono(0)] + [(0, 0)] * m
        for v in vals:
            for r in range(m, 0, -1):
                e[r] = add(e[r], mul(v, e[r - 1]))
        return e

    def wronskian(ks):
        N = len(ks)
        eta = [add(mono(k), mono(-k)) for k in ks]
        E = esyms(eta, N)
        A = add(mul(E[3], E[N - 1]), mul(E[2], E[N]))
        Cc = add(mul(E[1], E[N - 1]), E[N])
        W = (0, 0)
        for j in range(N):
            Ej = esyms(eta[:j] + eta[j + 1:], N - 1)
            d = lambda k: Ej[k - 1] if k >= 1 else (0, 0)
            dA = add(add(mul(d(3), E[N - 1]), mul(E[3], d(N - 1))), add(mul(d(2), E[N]), mul(E[2], d(N))))
            dC = add(add(mul(d(1), E[N - 1]), mul(E[1], d(N - 1))), d(N))
            W = add(W, mul(mono(-ks[j]), add(mul(Cc, dA), mul(A, dC))))
        return W
    rng = random.Random(3)
    for N in (5, 7, 9):
        for _ in range(2):
            ks = sorted(rng.sample(range(1, 200, 4), N))
            assert nrm(f2half(formal_G(ks).B)) == nrm(wronskian(ks))
    assert nrm(f2half(formal_G(SEVEN).B)) == nrm(wronskian(SEVEN))
    # generic top-monomial verification
    for N in (5, 7, 9):
        P = _Ct()
        for T in itertools.combinations(range(N), 3):
            for l in range(N):
                if l in T:
                    continue
                for i in range(N):
                    for l2 in range(N):
                        if i == l2:
                            continue
                        g = [2] * N
                        for x_ in T:
                            g[x_] += 1
                        g[i] += 1
                        g[l] -= 1
                        g[l2] -= 1
                        P[tuple(g)] ^= 1
        W = _Ct()
        for g, cg in P.items():
            if not cg:
                continue
            for j in range(N):
                if g[j] % 2 == 0:
                    continue
                h = list(g)
                h[j] -= 1
                opts = [[h[l] - 2 * s_ for s_ in range(h[l] + 1) if (s_ & h[l]) == s_] for l in range(N)]
                for f in itertools.product(*opts):
                    f = list(f)
                    f[j] -= 1
                    W[tuple(f)] ^= 1
        S = [f for f, c in W.items() if c]
        est = tuple([0, 1] + [2] * (N - 4) + [3, 4])
        tails = lambda f: [sum(f[m:]) for m in range(N)]
        te = tails(est)
        assert est in S and all(all(a <= b for a, b in zip(tails(f), te)) for f in S)
        assert len(S) == {5: 1920, 7: 53760, 9: 774144}[N]
    # kinks at the birth level, seven-point integer lifts
    n = 64
    E7 = emin(n, SEVEN)
    Cy = Cyc(n)
    rows = _Ct()
    for L in range(0, 64, 2):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(SEVEN)]
        vs = taylor_v2(formal_G(ks).B)
        vals = [n * v + j for j, v in enumerate(vs) if v is not None]
        mn = min(vals)
        on = [j for j, v in enumerate(vs) if v is not None and n * v + j == mn]
        ex = Cy.val(Cy.G(ks)) - (4 * 7 + n + E7)
        rows[(len(on), on[-1] - on[0] if len(on) == 2 else 0, mn - (4 * 7 + n + E7), ex)] += 1
    for (cnt_on, length, poly, ex), c in rows.items():
        assert (cnt_on == 2) == (ex != poly) and (cnt_on == 1 or (length == n and poly == 80 and ex in (96, 104, 112)))
    print(f"(27) B/2 = sum_j x^-k_j d_j(K F)(eta) mod 2; e* heaviest in the generic support for N = 5, 7, 9; birth-level kinks are the "
          f"two-point lines, cluster length n [{time.time() - t:.0f} s]")


def part28():
    t = time.time()
    rng = random.Random(11)
    MOD = _LP.MOD
    for N in (13, 15, 17, 19, 21):
        ks = sorted(rng.sample(range(1, 400, 4), N))
        B = formal_G(ks).B
        nz = [i for i, c in enumerate(B.a) if (int(c) % MOD >> 1) & 1]
        D = 2 * sum(ks) + 2 * ks[-1] + ks[-2] - 2 * ks[0] - ks[1]
        assert B.off + nz[-1] == D
    print(f"(28) top law at N = 13 ... 21: the top bit of B_J/2 mod 2 is x^D [{time.time() - t:.0f} s]")


def part29():
    t = time.time()
    n = 64
    Cy = Cyc(n)
    MOD = _LP.MOD
    sg = lambda c: (int(c) % MOD) - MOD if int(c) % MOD > MOD // 2 else int(c) % MOD
    cases = [([c + 64 * ((L >> i) & 1) for i, c in enumerate(SEVEN)]) for L in (0, 1)] + [ELEVEN]
    for kk in cases:
        B = formal_G(kk).B
        exps = [B.off + i for i, c in enumerate(B.a) if int(c) % MOD]
        assert {e % 4 for e in exps} == {2}
        beta = [0] * n
        for i, c in enumerate(B.a):
            c = sg(c)
            if c:
                qq, r = divmod(B.off + i, n)
                beta[r] += c if qq % 2 == 0 else -c
        vG = Cy.val(beta)
        assert vG == Cy.val(Cy.G(kk))
        be = [b if r % 8 == 2 else 0 for r, b in enumerate(beta)]
        bo = [b if r % 8 == 6 else 0 for r, b in enumerate(beta)]
        assert Cy.val(be) == Cy.val(bo) == vG - 4
        q, r = divmod(vG, n)
        K = q + 3
        Mm = 1 << K
        Mat = [[0] * n for _ in range(n)]
        for col in range(n):
            for r_, c in enumerate(beta):
                tt = r_ + col
                Mat[tt % n][col] = (c if tt < n else -c) % Mm
        divs = []
        for step in range(n):
            best = None
            for i in range(step, n):
                for j in range(step, n):
                    x_ = Mat[i][j]
                    if x_ and (best is None or v2(x_) < best[0]):
                        best = (v2(x_), i, j)
            if best is None:
                divs += [K] * (n - step)
                break
            vv, i, j = best
            Mat[step], Mat[i] = Mat[i], Mat[step]
            for row in Mat:
                row[step], row[j] = row[j], row[step]
            uinv = pow(Mat[step][step] >> vv, -1, Mm)
            for i2 in range(step + 1, n):
                x_ = Mat[i2][step]
                if x_:
                    f = ((x_ >> vv) * uinv) % Mm
                    Mat[i2] = [(a - f * b) % Mm for a, b in zip(Mat[i2], Mat[step])]
            for j2 in range(step + 1, n):
                x_ = Mat[step][j2]
                if x_:
                    f = ((x_ >> vv) * uinv) % Mm
                    for row in Mat:
                        row[j2] = (row[j2] - f * row[step]) % Mm
            divs.append(vv)
        assert sorted(divs) == sorted([q + 1] * r + [q] * (n - r))
    print(f"(29) SNF = (Z/2^(q+1))^r + (Z/2^q)^(n-r) from v(G) alone; B_J = x^2 h(x^4); the two eighth-turn channels tie at v(G) - 4 "
          f"[{time.time() - t:.0f} s]")


def part30():
    t = time.time()
    from math import comb as _cb
    n, m = 64, 16
    Cn, Cm = Cyc(n), Cyc(m)
    MOD = _LP.MOD
    sg = lambda c: (int(c) % MOD) - MOD if int(c) % MOD > MOD // 2 else int(c) % MOD

    def h_at(ks):
        B = formal_G(ks).B
        out = [0] * m
        for i, c in enumerate(B.a):
            c = sg(c)
            if c:
                e = B.off + i
                assert e % 4 == 2
                out = Cm.add(out, Cm.scal(c, Cm.mono((e - 2) // 4)))
        return out

    def unit_bits(a, nn, v, k):
        c = [sum(a[i] * _cb(i, j) for i in range(j, nn)) for j in range(nn)]
        for _ in range(v):
            assert c[0] % 2 == 0
            hh = c[0] // 2
            new = c[1:] + [0]
            new[nn - 1] -= hh
            for j in range(1, nn):
                new[j - 1] -= hh * _cb(nn, j)
            c = new
        assert c[0] % 2 == 1
        return [x & 1 for x in c[:k]]

    def odd_inv(bits, k):
        A = [bits[2 * i] for i in range((k + 1) // 2)]
        r = [bits[2 * i + 1] for i in range(k // 2)]
        q = []
        for i in range(len(r)):
            q.append(r[i])
            if r[i]:
                for j in range(len(A)):
                    if i + j < len(r):
                        r[i + j] ^= A[j]
        return tuple(q)
    # K-digits trivial, adapted-field characters on the seven-point lifts
    E7 = emin(n, SEVEN)
    table = {}
    for L in range(0, 64, 2):
        ks = lifted(SEVEN, L, n)
        g = Cn.G(ks)
        vG = Cn.val(g)
        assert odd_inv(unit_bits(g, n, vG, 16), 16) == (0,) * 8
        hv = h_at(ks)
        vh = Cm.val(hv)
        assert vG == 4 * vh and vh % 2 == 1
        table.setdefault(vG - (4 * 7 + n + E7), set()).add(odd_inv(unit_bits(hv, m, vh, 16), 16)[:3])
    assert len(table[96]) == 2 and any(len(set(x[0] for x in v)) == 1 for v in table.values())
    assert len(set().union(*table.values())) >= 3
    print(f"(30) K-digits of eps_G square-class blind; adapted characters not a function of the flag level: "
          f"{ {k: sorted(v) for k, v in sorted(table.items())} } [{time.time() - t:.0f} s]")


def part31():
    t = time.time()
    n = 32
    C = Cyc(n)
    vals = set()
    for cls in itertools.combinations(range(1, n, 4), 7):
        for L in range(0, 128, 5):
            ks = lifted(list(cls), L, n)
            vals.add(C.val(C.G(ks)) - (4 * 7 + n + emin(n, ks)))
    assert vals == {16}
    for n in (32, 64):
        C = Cyc(n)
        for cls in list(itertools.combinations(range(1, n, 4), 5))[:12]:
            for L in (0, 7, 19):
                ks = lifted(list(cls), L, n)
                assert C.val(C.G(ks)) == 4 * 5 + n + emin(n, ks)
    print(f"(31) N = 7 at level 32: excess 16 everywhere; N = 5: excess 0 (five-point lemma) [{time.time() - t:.0f} s]")


def part32():
    n = 32
    a, b = [1, 5, 9, 13], [1, 5, 9, 29]
    tree = lambda ks: sorted(v2((x - y) % (2 * n)) for x, y in itertools.combinations(ks, 2))
    assert tree(a) == tree(b)
    assert (a[0] - a[1] - a[2] + a[3]) % (2 * n) == 0 and (b[0] - b[1] - b[2] + b[3]) % (2 * n) == 16
    print("(32) same cherry tree, different collision pattern: {1,5,9,13} vs {1,5,9,29} at level 32")


def part33():
    t = time.time()
    for ks, n, folded_up in ((SEVEN, 128, True), ([1, 5, 17, 21, 25, 33, 37, 49, 53], 128, False)):
        vs = taylor_v2(formal_G(ks).B)
        phi = lambda m: min(m * (v - 1) + j for j, v in enumerate(vs) if v is not None)
        assert phi(16) <= phi(32) <= phi(64) <= phi(128) <= phi(256)
        N = len(ks)
        ex = {}
        for m in (64, 128):
            Cm_ = Cyc(m)
            red = [k % (2 * m) for k in ks]
            ex[m] = Cm_.val(Cm_.G(red)) - (4 * N + m + emin(m, red))
        if folded_up:
            assert (ex[64], ex[128]) == (112, 80)
        else:
            assert ex[64] == ex[128] == 72
    print(f"(33) polygon phi monotone; fold 128 -> 64: seven points 80 -> 112 at a kink, nine points 72 -> 72 off kinks [{time.time() - t:.0f} s]")


def part34():
    t = time.time()
    n = 64
    Cy = Cyc(n)
    E7 = emin(n, SEVEN)
    seen = []
    for L in range(64):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(SEVEN)]
        vs = taylor_v2(formal_G(ks).B)
        Nf = {j: n * v + j for j, v in enumerate(vs) if v is not None}
        mn = min(Nf.values())
        on = [j for j in Nf if Nf[j] == mn]
        if len(on) != 2:
            continue
        j2, lam = on
        assert vs[j2] == 2 and vs[lam] == 1 and lam - j2 == n
        offs = {}
        for j, N_ in Nf.items():
            if j not in on and N_ - mn <= n // 2:
                offs[N_ - mn] = offs.get(N_ - mn, 0) + 1
        offs[n // 2] = offs.get(n // 2, 0) + 1
        ostar = min((o for o, c in offs.items() if c % 2), default=None)
        clos = Cy.val(Cy.G(ks)) - mn
        assert ostar is not None and clos == ostar
        seen.append(clos)
    assert len(seen) == 16 and set(seen) == {16, 24, 32}
    print(f"(34) half-turn parity lemma: all 16 seven-point kink lifts have closeness = first odd offset (16, 24, 32) [{time.time() - t:.0f} s]")


def part35():
    t = time.time()
    n = 64
    Cy = Cyc(n)
    MOD = _LP.MOD
    sg = lambda x: x - MOD if x > MOD // 2 else x
    from collections import defaultdict
    res = {}
    for L in (172, 444, 0):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(ELEVEN)]
        B = formal_G(ks).B
        Lb = len(B.a)
        Bm = np.zeros((Lb, 400), dtype=np.int64)
        row = np.zeros(400, dtype=np.int64)
        row[0] = 1
        for i in range(Lb):
            Bm[i] = row
            nxt = row.copy()
            nxt[1:] = (row[1:] + row[:-1]) % MOD
            row = nxt
        c = [int(x) for x in (B.a @ Bm) % MOD]
        Nf = {j: n * v2(cj) + j for j, cj in enumerate(c) if cj}
        mn = min(Nf.values())
        tau = Cy.sub(Cy.mono(1), Cy.mono(0))
        pw = [Cy.mono(0)]
        for j in range(1, 400):
            pw.append(Cy.mul(pw[-1], tau))
        groups = defaultdict(list)
        for j, N_ in Nf.items():
            if N_ - mn < 2 * n:
                groups[N_ - mn].append(j)
        cnt = {}
        for o, js in groups.items():
            sm = [0] * n
            for j in js:
                sm = Cy.add(sm, Cy.scal(sg(c[j]), pw[j]))
            r = Cy.val(sm)
            if r is not None:
                cnt[r - mn] = cnt.get(r - mn, 0) + 1
        pred = min((o for o, k in cnt.items() if k % 2), default=None)
        clos = Cy.val(Cy.G(ks)) - mn
        res[L] = (clos, pred)
    assert res == {172: (40, 40), 444: (48, 48), 0: (104, 80)}
    print(f"(35) second layer: closeness 40, 48 predicted; the deepest lift (104) needs a third layer [{time.time() - t:.0f} s]")


def part36():
    t = time.time()
    P_ = [67108859, 67108837]
    old = _LP.MOD

    def divide(a, m, p):
        a = [int(x) % p for x in a]
        q = [0] * max(0, len(a) - m)
        for i in range(len(a) - 1, m - 1, -1):
            c = a[i]
            if c:
                q[i - m] = c
                a[i] = 0
                a[i - m] = (a[i - m] - c) % p
        return q, not any(a[:m])
    expect = {7: [(32, 2), (16, 1), (4, 8), (2, 3), (1, 3)], 11: [(32, 1), (16, 1), (8, 1), (4, 14), (2, 3), (1, 3)]}
    for cs in (SEVEN, ELEVEN):
        polys = {}
        for p_ in P_:
            _LP.MOD = p_
            polys[p_] = list(formal_G(cs).B.a)
        _LP.MOD = old
        mult = []
        for m in (32, 16, 8, 4, 2, 1):
            k = 0
            while True:
                outs = {p_: divide(polys[p_], m, p_) for p_ in P_}
                if all(o[1] for o in outs.values()):
                    for p_ in P_:
                        polys[p_] = outs[p_][0]
                    k += 1
                else:
                    break
            if k:
                mult.append((m, k))
        assert mult == expect[len(cs)]
        assert sum(m * k for m, k in mult) == 121
    _LP.MOD = old
    print(f"(36) seeds carry their exact zeros as cyclotomic factors of B_J (121 ticks at level 64 on both sets) [{time.time() - t:.0f} s]")


def part37():
    t = time.time()
    P_ = [67108859, 67108837]
    old = _LP.MOD

    def divide(a, m, p):
        a = [int(x) % p for x in a]
        q = [0] * max(0, len(a) - m)
        for i in range(len(a) - 1, m - 1, -1):
            c = a[i]
            if c:
                q[i - m] = c
                a[i] = 0
                a[i - m] = (a[i - m] - c) % p
        return q, not any(a[:m])

    def cyclo(ks, ms):
        polys = {}
        for p_ in P_:
            _LP.MOD = p_
            polys[p_] = list(formal_G(ks).B.a)
        _LP.MOD = old
        e = {}
        for m in ms:
            k = 0
            while True:
                outs = {p_: divide(polys[p_], m, p_) for p_ in P_}
                if all(o[1] for o in outs.values()):
                    for p_ in P_:
                        polys[p_] = outs[p_][0]
                    k += 1
                else:
                    break
            e[m] = k
        return e
    ms = [256, 128, 64, 32, 16, 8, 4, 2, 1]
    rng = random.Random(3)
    cases = 0
    for _ in range(30):
        N = rng.choice([7, 9, 11])
        hi = 256
        m0 = rng.choice([16, 32, 64])
        p = rng.randint(1, (N - 1) // 2)
        pts = set()
        for b in rng.sample(range(1, 2 * m0, 4), p):
            pts.add(b + 2 * m0 * rng.randrange(hi // (2 * m0)))
            pts.add(b + m0 + 2 * m0 * rng.randrange(hi // (2 * m0)))
        while len(pts) < N:
            pts.add(rng.randrange(1, hi, 4))
        ks = sorted(pts)[:N]
        e = cyclo(ks, ms)
        for m in ms:
            res = [k % (2 * m) for k in ks]
            if len(set(res)) < N:
                continue
            from collections import Counter as _C
            cls = _C(r % m for r in res)
            pp = sum(1 for v in cls.values() if v == 2)
            s_ = N - 2 * pp
            assert e[m] == ((5 - s_) // 2 if s_ <= 3 else 0), (ks, m, s_, e[m])
            cases += 1
    _LP.MOD = old
    print(f"(37) antipodal-pair law e_m = 2, 1, 0 for s = 1, 3, >= 5 on {cases} (set, level) cases [{time.time() - t:.0f} s]")


def part38():
    t = time.time()
    n = 64
    Cy = Cyc(n)
    MOD = _LP.MOD
    sg = lambda x: x - MOD if x > MOD // 2 else x
    from collections import defaultdict

    def aut(a, c_):
        out = [0] * n
        for i, x in enumerate(a):
            if x:
                out = Cy.add(out, Cy.scal(x, Cy.mono(i * c_)))
        return out
    tau = Cy.sub(Cy.mono(1), Cy.mono(0))
    pw = [Cy.mono(0)]
    for j in range(1, 400):
        pw.append(Cy.mul(pw[-1], tau))
    for L, rr in ((172, 64), (0, 80)):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(ELEVEN)]
        B = formal_G(ks).B
        Lb = len(B.a)
        Bm = np.zeros((Lb, 400), dtype=np.int64)
        row = np.zeros(400, dtype=np.int64)
        row[0] = 1
        for i in range(Lb):
            Bm[i] = row
            nxt = row.copy()
            nxt[1:] = (row[1:] + row[:-1]) % MOD
            row = nxt
        c = [int(x) for x in (B.a @ Bm) % MOD]
        Nf = {j: n * v2(cj) + j for j, cj in enumerate(c) if cj}
        mn = min(Nf.values())
        groups = defaultdict(list)
        for j, N_ in Nf.items():
            if N_ - mn < 2 * n:
                groups[N_ - mn].append(j)

        def gsum(js):
            sm = [0] * n
            for j in js:
                sm = Cy.add(sm, Cy.scal(sg(c[j]), pw[j]))
            return sm
        R1, R2 = gsum(groups[0]), gsum(groups[n // 2])
        labs = []
        for R in (R1, R2):
            v = Cy.val(R)
            labs.append((v - mn, Cy.val(Cy.add(R, aut(R, 1 + n // 2))) - v, Cy.val(Cy.sub(R, aut(R, 1 + n // 2))) - v,
                         Cy.val(Cy.sub(R, aut(R, -1))) - v, Cy.val(Cy.sub(R, aut(R, 1 + n))) - v))
        assert labs[0] == labs[1] == (32, 64, 124, 4, 190)
        assert Cy.val(Cy.add(R1, R2)) - mn == rr
    print(f"(38) R1 and R2 carry identical approximate labels; R1 + R2 lands at 64 / 80 above the tie [{time.time() - t:.0f} s]")


def part39():
    t = time.time()
    m = 32
    Cy = Cyc(m)
    ks = [1, 33, 5, 37, 9, 41, 13, 17, 21]
    pairs = [(0, 1), (2, 3), (4, 5)]
    sing = [13, 17, 21]
    MOD = _LP.MOD
    B = formal_G(ks).B
    acc = [0] * m
    for i, c in enumerate(B.a):
        c = int(c) % MOD
        if c:
            e = B.off + i
            acc = Cy.add(acc, Cy.scal(c * e, Cy.mono(e)))
    tot = [0] * m
    for a, b in pairs:
        prod = Cy.mono(0)
        for c_, d_ in pairs:
            if (c_, d_) == (a, b):
                continue
            eta = Cy.add(Cy.mono(ks[c_]), Cy.mono(-ks[c_]))
            f = Cy.sub(Cy.scal(2, Cy.mono(0)), Cy.mul(eta, eta))
            prod = Cy.mul(prod, Cy.scal(-1, Cy.mul(f, f)))
        terms = {e: [0] * m for e in range(-4, 5)}
        for tt in range(2 * m):
            F = Cy.G([ks[a], (ks[a] + m + tt) % (2 * m)] + sing)
            for e in terms:
                terms[e] = Cy.add(terms[e], Cy.mul(F, Cy.mono(-tt * e)))
        D = [0] * m
        for e in terms:
            D = Cy.add(D, Cy.scal(e, [x // (2 * m) for x in terms[e]]))
        tot = Cy.add(tot, Cy.scal(ks[b] - ks[a], Cy.mul(prod, D)))
    diff = Cy.sub(Cy.mul(Cy.mono(m // 2), acc), tot)
    assert Cy.val(diff) is None or Cy.val(diff) >= 600
    assert Cy.val(tot) == 276
    print(f"(39) derivative of B_J at an s = 3 fold = sum of five-point derivatives (exact; valuation 276) [{time.time() - t:.0f} s]")


def part40():
    t = time.time()
    rng = random.Random(8)
    for m in (16, 32):
        Cy = Cyc(m)
        for _ in range(4):
            cls = rng.sample(range(1, m, 4), 4)
            pts = [c + m * rng.randrange(2) for c in cls]
            za, sing = pts[0], pts[1:]
            terms = {e: [0] * m for e in range(-4, 5)}
            for tt in range(2 * m):
                F = Cy.G([za, (za + m + tt) % (2 * m)] + sing)
                for e in terms:
                    terms[e] = Cy.add(terms[e], Cy.mul(F, Cy.mono(-tt * e)))
            D = [0] * m
            for e in terms:
                D = Cy.add(D, Cy.scal(e, [x // (2 * m) for x in terms[e]]))
            E = lambda a, b: 2 ** v2((a - b) % (2 * m))
            Ess = sum(E(a, b) for a, b in itertools.combinations(sing, 2))
            Eas = sum(E(za, s_) for s_ in sing)
            assert Cy.val(D) == m + 20 + Ess + 2 * Eas
    m, mu = 32, 5
    sing = [13, 17, 21]
    E = lambda a, b: 2 ** v2((a - b) % (2 * m))
    Ess = sum(E(a, b) for a, b in itertools.combinations(sing, 2))
    pred = [m * mu + 16 + m + 20 + Ess + 2 * sum(E(a, s_) for s_ in sing) for a in (1, 5, 9)]
    assert pred == [292, 300, 276]
    print(f"(40) v(D_a) = m + 20 + E_ss + 2 E_as on 8 random cases; pair terms 292 / 300 / 276 from energies [{time.time() - t:.0f} s]")


def part41():
    t = time.time()
    import o026qp_no_carry as qp
    odd_bits = int("10" * (qp.FR // 2), 2)
    deriv = lambda f: ((f & odd_bits) >> 1) & qp.FMASK
    X, T = 0b11, 0b10
    rng = random.Random(4)
    sharp = 0
    for _ in range(60):
        N = rng.choice([5, 7, 9])
        js = sorted(rng.sample(range(32), N))
        ks = [1 + 4 * j for j in js]
        D = qp.fdata(ks)
        sig = tp = 0
        for a, M in D.values():
            sig ^= a
            tp ^= qp.fmul(a, M)
        assert tp == qp.fmul(qp.fmul(T, X), deriv(sig))
        os_, ot = qp.ford(sig), qp.ford(tp) - 1
        assert ot >= os_ and (ot == os_) == (os_ % 4 == 2)
        sharp += ot == os_

    def y(k):
        return qp.fmul(qp.fxpow(-((k - 1) // 2)), qp.fgeo(k))
    for _ in range(20):
        p_, r_ = [1 + 4 * j for j in rng.sample(range(64), 2)]
        num = qp.fmul(qp.fmul(T, X), deriv(y(p_)) ^ deriv(y(r_)))
        m = (p_ + r_) // 2
        mu = qp.fmul(qp.fgeo(m) ^ 1, qp.finv(qp.fgeo(m)))
        assert (qp.fmul(mu, y(p_) ^ y(r_)) ^ num) & ((1 << 250) - 1) == 0
    print(f"(41) tau = x dsigma5/dx exactly on 60 configurations ({sharp} sharp, all with ord sigma5 = 2 mod 4); pair identity on 20 pairs "
          f"[{time.time() - t:.0f} s]")


def part42():
    t = time.time()
    from math import comb as _cb
    n = 64
    Cy = Cyc(n)
    MOD = _LP.MOD

    def hasse(ks, jmax):
        B = formal_G(ks).B
        terms = [(B.off + i, int(c) % MOD) for i, c in enumerate(B.a) if int(c) % MOD]
        sh = -min(e for e, _ in terms)
        out = []
        for j in range(jmax + 1):
            acc = [0] * n
            for e, c in terms:
                ee = e + sh
                if ee < j:
                    continue
                cf = _cb(ee, j) * c % MOD
                if cf:
                    r = (ee - j) % (2 * n)
                    if r < n:
                        acc[r] += cf
                    else:
                        acc[r - n] -= cf
            out.append(Cy.val(acc))
        return out
    for L, first, second in ((0, 252, 188), (172, None, 188)):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(ELEVEN)]
        vals = hasse(ks, 64)
        pts = [(j, v) for j, v in enumerate(vals) if v is not None]
        h = []
        for p_ in pts:
            while len(h) >= 2 and (h[-1][1] - h[-2][1]) * (p_[0] - h[-2][0]) >= (p_[1] - h[-2][1]) * (h[-1][0] - h[-2][0]):
                h.pop()
            h.append(p_)
        if first is not None:
            assert h[:3] == [(0, 356), (32, first), (64, second)]
            clos = (356 - first) - 32 + (first - second) - 32
            assert clos == 104
        else:
            assert h[:2] == [(0, 292), (64, second)]
            assert (292 - second) - 64 == 40
    print(f"(42) recentred polygons: lift 0 = 32 roots at 2 + 32 at 13/4 ticks (closeness 104), lift 172 = 64 at 13/8 (closeness 40) "
          f"[{time.time() - t:.0f} s]")


def part43():
    t = time.time()
    import o026qp_no_carry as qp
    fm, fi, fo = qp.fmul, qp.finv, qp.ford
    MOD = _LP.MOD
    EVEN = int("01" * (qp.FR // 2), 2)

    def W_series(ks):
        B = formal_G(ks).B
        w = 0
        for i, c in enumerate(B.a):
            if (int(c) % MOD >> 1) & 1:
                w ^= qp.fxpow(B.off + i)
        return w & qp.FMASK

    def esym(vals, m):
        e = [1] + [0] * m
        for v in vals:
            for r in range(m, 0, -1):
                e[r] ^= fm(v, e[r - 1])
        return e
    for ks, dd in ((SEVEN, 36), (ELEVEN, 36), ([1, 5, 17, 21, 25, 33, 37, 49, 53], 0), ([1, 9, 13, 21, 45], 0), ([1, 5, 9, 21, 29, 45, 61], 0)):
        N = len(ks)
        eta = [qp.fxpow(k) ^ qp.fxpow(-k) for k in ks]
        E = esym(eta, N)
        eN2 = fm(E[N], E[N])
        W = W_series(ks)
        oe = fo(eN2)
        DQ = fm(W >> oe, fi(eN2 >> oe))
        assert (DQ & ~EVEN & qp.FMASK) == 0          # a perfect square
        sig = 0
        for a, M in qp.fdata(ks).values():
            sig ^= a
        d = (fo(W) - oe) - 2 * fo(sig)
        assert d == dd, (ks, d)
        assert (d > 0) == (fo(sig) % 4 == 2)
    print(f"(43) d = ord D(Q) - 2 ord sigma5 = 36, 36, 0, 0, 0; D(Q) a square; d > 0 exactly when ord sigma5 = 2 mod 4 [{time.time() - t:.0f} s]")


def part44():
    t = time.time()
    import o026qp_no_carry as qp
    oldFR, oldM = qp.FR, qp.FMASK
    qp.FR, qp.FMASK = 900, (1 << 900) - 1
    qp._fx.clear()
    fm, fi, fo = qp.fmul, qp.finv, qp.ford
    MOD = _LP.MOD
    odd_bits = int("10" * 450, 2)
    deriv = lambda f: ((f & odd_bits) >> 1) & qp.FMASK
    T = 0b10

    def esym(vals, m):
        e = [1] + [0] * m
        for v in vals:
            for r in range(m, 0, -1):
                e[r] ^= fm(v, e[r - 1])
        return e

    def ybox(k):
        return fm(qp.fxpow(-((k - 1) // 2)), qp.fgeo(k))
    try:
        for ks in (SEVEN, [1, 9, 13, 21, 45]):
            N = len(ks)
            y = [ybox(k) for k in ks]
            E = esym(y, N)
            inv = [fi(v) for v in y]
            eps = 0
            for v in inv:
                eps ^= v
            Kf, Ff = fm(E[3], eps) ^ E[2], fm(E[1], eps) ^ 1
            Q = fm(Kf, Ff)
            R = 0
            for j in range(N):
                Ej = esym(y[:j] + y[j + 1:], N - 1)
                d = lambda k: Ej[k - 1] if k >= 1 else 0
                deps = fm(inv[j], inv[j])
                dQ = fm(fm(d(3), eps) ^ fm(E[3], deps) ^ d(2), Ff) ^ fm(Kf, fm(d(1), eps) ^ fm(E[1], deps))
                R ^= fm(qp.fxpow(-((ks[j] + 1) // 2)), dQ)
            R = fm(T, R)
            # D(Q) = W / e_N^2 from the certificate
            B = formal_G(ks).B
            W = 0
            for i, c in enumerate(B.a):
                if (int(c) % MOD >> 1) & 1:
                    W ^= qp.fxpow(B.off + i)
            W &= qp.FMASK
            eta = [qp.fxpow(k) ^ qp.fxpow(-k) for k in ks]
            Ee = esym(eta, N)
            eN2 = fm(Ee[N], Ee[N])
            oe = fo(eN2)
            DQ = fm(W >> oe, fi(eN2 >> oe))
            prec = qp.FR - fo(W) - 8
            assert (fm(R, R) ^ DQ) & ((1 << prec) - 1) == 0 and prec > 2 * fo(R) + 100
            assert (R ^ fm(fm(T, T), deriv(Q))) & ((1 << 200) - 1) == 0
    finally:
        qp.FR, qp.FMASK = oldFR, oldM
        qp._fx.clear()
    print(f"(44) D(Q) = R^2 with R = (x + 1) sum x^(-(k+1)/2) dQ/deta(Box) = (x + 1)^2 Q(Box)' [{time.time() - t:.0f} s]")


def part45():
    t = time.time()
    import o026qp_no_carry as qp
    gm, gi = qp.gmul, qp.ginv
    rng = random.Random(1)

    def esym(vals, m):
        e = [1] + [0] * m
        for v in vals:
            for r in range(m, 0, -1):
                e[r] ^= gm(v, e[r - 1])
        return e

    def KF(y):
        N = len(y)
        E = esym(y, N)
        return gm(gm(E[3], E[N - 1]) ^ gm(E[2], E[N]), gm(E[1], E[N - 1]) ^ E[N])

    def partial(y, k):
        pts = [rng.randrange(1, 1 << 31) for _ in range(5)]
        vals = []
        for p_ in pts:
            yy = list(y)
            yy[k] = p_
            vals.append(KF(yy))
        coeffs = [0] * 5
        for i in range(5):
            num, den = [1], 1
            for j in range(5):
                if j == i:
                    continue
                num = [(num[q - 1] if q > 0 else 0) ^ (gm(num[q], pts[j]) if q < len(num) else 0) for q in range(len(num) + 1)]
                den = gm(den, pts[i] ^ pts[j])
            sc = gm(vals[i], gi(den))
            for q in range(len(num)):
                coeffs[q] ^= gm(num[q], sc)
        d = 0
        for q in (1, 3):
            pw = 1
            for _ in range(q - 1):
                pw = gm(pw, y[k])
            d ^= gm(coeffs[q], pw)
        return d
    res = [0, 0]
    for tt in range(8):
        c = rng.randrange(1, 1 << 31)
        xi = [rng.randrange(1, 1 << 31) for _ in range(5)]
        xi[1] = xi[0] if tt % 2 == 0 else gi(xi[0])
        y = [gm(c, x_ ^ gi(x_)) for x_ in xi]
        d = 0
        for k in range(5):
            d ^= gm(xi[k], partial(y, k))
        res[tt % 2] += d == 0
    assert res == [4, 0]
    print(f"(45) N = 5: D_conj(K F) vanishes on xi_a = xi_b (4 of 4), not on xi_a = 1/xi_b (0 of 4): geometric, not Box [{time.time() - t:.0f} s]")


def part46():
    t = time.time()
    import o026qp_no_carry as qp
    fm, fo = qp.fmul, qp.ford
    for ks, delta in ((SEVEN, 4), ([1, 9, 13, 21, 45], 0)):
        geo = 0
        box = 0
        for a, M in qp.fdata(ks).values():
            box ^= a
        for B in itertools.combinations(ks, 5):
            p_ = 1
            for a_, b_ in itertools.combinations(B, 2):
                p_ = fm(p_, qp.fxpow(a_) ^ qp.fxpow(b_))
            geo ^= p_
        assert fo(geo) - 2 * fo(box) == delta
    print(f"(46) geometric committee sum: equal order on an aligned set, 4 deeper (in t) on the misaligned seven-point set [{time.time() - t:.0f} s]")


# ---- claims 47-51: R1 (doubly cancelling kinks) in the palindromic coordinate ----

_UK = 1 << 16


class _UCtx:
    """B_J = (x - 1/x) F(u), u = x + 1/x - 2: F mod (2^16, u^J) for a batch of lift words, by the certificate's own recursion with
    eta_k = D_k(u + 2) and i(x^k - x^-k) = (I eps) V_k(u + 2), (I eps)^2 = -u(u + 4)."""

    def __init__(s, n, J):
        s.n, s.J = n, J
        s2 = np.zeros(J, dtype=np.int64)
        s2[0], s2[1] = 2, 1
        mp = lambda a, b: np.convolve(a, b)[:J] % _UK
        D = [np.eye(1, J, 0, dtype=np.int64)[0] * 2, s2.copy()]
        V = [np.zeros(J, dtype=np.int64), np.eye(1, J, 0, dtype=np.int64)[0]]
        for _ in range(2, 2 * n + 1):
            D.append((mp(s2, D[-1]) - D[-2]) % _UK)
            V.append((mp(s2, V[-1]) - V[-2]) % _UK)
        s.D, s.V = D, V
        s.om = np.zeros(J, dtype=np.int64)
        s.om[1], s.om[2] = 4, 1
        s.psi = psi_u(n)
        s.L2 = 1 << int(np.ceil(np.log2(2 * J)))

    def mul(s, a, b):
        fa = np.fft.rfft(a.astype(np.float64), s.L2, axis=-1)
        fb = np.fft.rfft(b.astype(np.float64), s.L2, axis=-1)
        return np.rint(np.fft.irfft(fa * fb, s.L2, axis=-1)[..., :s.J]).astype(np.int64) % _UK

    def pmul(s, X, Y):
        BD = s.mul(X[1], Y[1])
        return ((s.mul(X[0], Y[0]) - s.mul(BD, np.broadcast_to(s.om, BD.shape))) % _UK, (s.mul(X[0], Y[1]) + s.mul(X[1], Y[0])) % _UK)

    def F(s, cls, lifts):
        n, J = s.n, s.J
        L, N = lifts.shape
        ks = np.array(cls)[None, :] + n * lifts
        one = np.zeros((L, J), dtype=np.int64)
        one[:, 0] = 1
        zero = np.zeros((L, J), dtype=np.int64)
        add = lambda X, Y: ((X[0] + Y[0]) % _UK, (X[1] + Y[1]) % _UK)
        a, b, e = zero, one, [one, zero, zero, zero]
        pa, pb, pe = (zero, zero), (one, zero), [(one, zero), (zero, zero), (zero, zero), (zero, zero)]
        for j in range(N):
            eta = np.stack([s.D[k] for k in ks[:, j]])
            a, b = (b - s.mul(eta, a)) % _UK, (2 * a - s.mul(eta, b)) % _UK
            et = (zero, np.stack([s.V[k] for k in ks[:, j]]))
            m1, m2 = s.pmul(et, pa), s.pmul(et, pb)
            pa, pb = ((pb[0] - m1[0]) % _UK, (pb[1] - m1[1]) % _UK), ((2 * pa[0] - m2[0]) % _UK, (2 * pa[1] - m2[1]) % _UK)
            for r in (3, 2, 1):
                e[r] = (e[r] + s.mul(eta, e[r - 1])) % _UK
                pe[r] = add(pe[r], s.pmul(et, pe[r - 1]))
        q1, q2 = (s.mul(e[1], a) + b) % _UK, (s.mul(e[3], a) + s.mul(e[2], b)) % _UK
        p1, p2 = add(s.pmul(pe[1], pa), pb), add(s.pmul(pe[3], pa), s.pmul(pe[2], pb))
        real = (s.mul(q2, p1[0]) + s.mul(q1, p2[0]) + 2 * (N - 1) * s.mul(q1, p1[0])) % _UK
        assert not real.any()
        return (s.mul(q2, p1[1]) + s.mul(q1, p2[1]) + 2 * (N - 1) * s.mul(q1, p1[1])) % _UK


def psi_u(n):
    """psi_n(u) = D_(n/2)(u + 2), the minimal polynomial of u0 = zeta_2n + 1/zeta_2n - 2, via psi_2n(u) = psi_n(u^2 + 4u)."""
    p = [2, 1]
    m = 2
    while m < n:
        sq = [0] * (2 * len(p))
        q = [0] * (2 * len(p) - 1)
        base = [1]
        for c in p:
            for i, b in enumerate(base):
                q[i] += c * b
            nb = [0] * (len(base) + 2)
            for i, b in enumerate(base):
                nb[i + 1] += 4 * b
                nb[i + 2] += b
            base = nb
        p = q
        while p and p[-1] == 0:
            p.pop()
        m *= 2
    return p


def _v2a(a):
    low = a & -a
    out = np.full(a.shape, 99, dtype=np.int64)
    nz = low != 0
    out[nz] = np.rint(np.log2(low[nz].astype(np.float64))).astype(np.int64)
    return out


def _rowmin(a, n):
    """min over columns r of n v2(a[:, r]) + 2r, per row."""
    v = _v2a(a)
    val = np.where(v < 99, n * v + 2 * np.arange(a.shape[1])[None, :], 10 ** 9)
    return val.min(axis=1)


def u_data(C, F):
    """Per row: N_min + 2 (u-polygon), tie count, v(G) = 2 + v(F(u0)) (reduction mod psi_n, valid below n + 2J),
    Kummer value 2 + v(F(varpi)) (varpi^(n/2) = -2: rho_r = sum_t (-2)^t f_(r + t n/2))."""
    n, m = C.n, C.n // 2
    poly = _rowmin(F, n)
    v = _v2a(F)
    Nf = np.where(v < 99, n * v + 2 * np.arange(F.shape[1])[None, :], 10 ** 9)
    ties = (Nf == poly[:, None]).sum(axis=1)
    a = F.copy()
    psi = np.array([x % _UK for x in C.psi], dtype=np.int64)
    for i in range(a.shape[1] - 1, m - 1, -1):
        a[:, i - m:i + 1] = (a[:, i - m:i + 1] - a[:, i:i + 1] * psi[None, :]) % _UK
    vg = _rowmin(a[:, :m], n)
    T = -(-F.shape[1] // m)
    P = np.zeros((F.shape[0], T * m), dtype=np.int64)
    P[:, :F.shape[1]] = F
    wts = np.array([pow(-2, t, _UK) for t in range(T)], dtype=np.int64)
    rho = (P.reshape(F.shape[0], T, m) * wts[None, :, None]).sum(axis=1) % _UK
    kap = _rowmin(rho, n)
    assert (vg < n + 2 * C.J).all() and (vg < 10 ** 9).all()
    return poly + 2, ties, vg + 2, kap + 2, Nf


def part47():
    t = time.time()
    n = 64
    Cy, C32 = Cyc(n), Cyc(32)
    res = {}
    for L in (0, 172, 444, 4):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(ELEVEN)]
        assert C32.val(C32.G(ks)) is None
        vs = taylor_v2(formal_G(ks).B, 400)
        Nf = {j: n * v + j for j, v in enumerate(vs) if v is not None}
        mn = min(Nf.values())
        on = [j for j in Nf if Nf[j] == mn]
        assert on == [124, 188] and (vs[124], vs[188]) == (2, 1)
        cnt = {n // 2: 1}
        for j, N_ in Nf.items():
            if j not in on and N_ - mn <= n // 2:
                cnt[N_ - mn] = cnt.get(N_ - mn, 0) + 1
        odd = [o for o, c in cnt.items() if c % 2]
        res[L] = (Cy.val(Cy.G(ks)) - mn, min(odd) if odd else None)
    assert res == {0: (104, None), 172: (40, None), 444: (48, None), 4: (24, 24)}
    print(f"(47) [X] R1 at the first fold: eleven points at its seed birth 64 (G = 0 at 32), lifts 0, 172, 444 have every offset <= n/2 even "
          f"(closeness 104, 40, 48), with the same (j2, lambda) = (124, 188) as the covered lift 4 [{time.time() - t:.0f} s]")


def part48():
    t = time.time()
    for M in range(3, 12):
        n = 1 << M
        p = psi_u(n)
        assert len(p) == n // 2 + 1 and p[-1] == 1 and p[0] == 2
        for k in range(1, n // 2):
            assert p[k] % 4 == 0 and (k >= n // 4 or p[k] % 8 == 0)
        assert p[n // 4] % 8 == 4
        assert min(n * (v2(p[k]) - 1) + 2 * k for k in range(1, n // 2) if p[k]) == 3 * n // 2
        # (x - 1)^n + 2 x^(n/2) = x^n + 1 mod 4, while T^n + 2 = (x - 1)^n + 2 differs from x^n + 1 by 2(x^(n/2) + 1) mod 4
        tk = [(-1) ** (n - i) * comb(n, i) for i in range(n + 1)]
        tk[n // 2] += 2
        assert all((c - (1 if i in (0, n) else 0)) % 4 == 0 for i, c in enumerate(tk))
        tk[n // 2] -= 2
        tk[0] += 2
        assert all((c - (1 if i in (0, n) else 0) - (2 if i in (0, n // 2) else 0)) % 4 == 0 for i, c in enumerate(tk))
    print(f"(48) palindromic Eisenstein lemma for n = 8 ... 2048: 4 | a_k, 8 | a_k below n/4, a_(n/4) = 4 mod 8, so v(w - 1) = 3n/2 [{time.time() - t:.0f} s]")


def part49():
    t = time.time()
    n = 64
    C = _UCtx(n, 192)
    S = sorted(k % n for k in ELEVEN)
    lifts = np.array(list(itertools.product((0, 1), repeat=11)), dtype=np.int64)
    F = C.F(S, lifts)
    Nt, ties, vg, kap, Nf = u_data(C, F)
    hist = {}
    for r in range(len(lifts)):
        if ties[r] == 1:
            assert vg[r] == Nt[r]
            continue
        on = np.nonzero(Nf[r] == Nt[r] - 2)[0]
        assert len(on) == 2 and on[1] - on[0] == n // 2 and [v2(int(F[r][i])) for i in on] == [2, 1]
        cl, kp = int(vg[r] - Nt[r]), int(kap[r] - Nt[r])
        assert cl == kp if kp < 3 * n // 2 else (cl > 3 * n // 2 if kp == 3 * n // 2 else cl == 3 * n // 2)
        if cl < n:
            cnt = {}
            for o in (Nf[r][Nf[r] < Nt[r] - 2 + n] - Nt[r] + 2).tolist():
                cnt[o] = cnt.get(o, 0) + 1
            assert cl == min(o for o, c in cnt.items() if c % 2)
        hist[(cl, kp)] = hist.get((cl, kp), 0) + 1
    assert hist == {(16, 16): 128, (24, 24): 64, (32, 32): 32, (40, 40): 16, (48, 48): 8, (56, 56): 4, (64, 64): 2, (104, 96): 2}
    # second order: F(u0) = Phi(F(varpi) + W F1(varpi)) + O(N_min + 3n) decides the two deepest words
    m = n // 2
    W = [0] + [C.psi[k] // 2 for k in range(1, m)]
    deep = [r for r in range(len(lifts)) if vg[r] - Nt[r] == 104]
    for r in deep:
        f = [int(c) for c in F[r]]
        fold = lambda cs: [sum(c * (-2) ** (i // m) for i, c in enumerate(cs) if i % m == q) % _UK for q in range(m)]
        k1, F1 = fold(f), fold([(i // m) * c for i, c in enumerate(f)])
        prod = [0] * (2 * m)
        for i, x in enumerate(W):
            for j, y in enumerate(F1):
                prod[i + j] += x * y
        k2 = [(a + b) % _UK for a, b in zip(k1, fold(prod))]
        assert int(_rowmin(np.array([k2]), n)[0]) + 2 - Nt[r] == 104
    print(f"(49) Kummer comparison on all 2048 eleven-point lift words: closeness = Kummer closeness below 3n/2 = 96 (254 kinks, 16 + 8j on "
          f"2^(7-j)); the 2 deepest have Kummer closeness exactly 96, closeness 104, and the second-order Kummer value 104 [{time.time() - t:.0f} s]")


def part51a():
    t = time.time()
    n = 32
    C = _UCtx(n, 3 * n)
    lifts = np.array(list(itertools.product((0, 1), repeat=7)), dtype=np.int64)
    kinks = 0
    for S in itertools.combinations(range(1, n, 4), 7):
        Nt, ties, vg, kap, _ = u_data(C, C.F(list(S), lifts))
        kinks += int((ties > 1).sum())
        assert (vg == Nt).all()
    assert kinks == 0
    n = 64
    C = _UCtx(n, 3 * n)
    lifts = np.array(list(itertools.product((0, 1), repeat=7)), dtype=np.int64)
    Nt, ties, vg, kap, _ = u_data(C, C.F([1, 5, 9, 17, 33, 37, 49], lifts))
    hist = {}
    for r in np.nonzero(ties > 1)[0]:
        cl = int(vg[r] - Nt[r])
        assert cl == kap[r] - Nt[r]
        hist[cl] = hist.get(cl, 0) + 1
    assert hist == {16: 16, 24: 8, 32: 8}
    print(f"(51a) horizon: seven points at 32, all 8 class sets x 128 words, no kink; the seven-point seed class set at 64: 32 kinks, "
          f"closeness 16, 24, 32 = Kummer closeness [{time.time() - t:.0f} s]")


def part51b():
    t = time.time()
    n = 64
    C = _UCtx(n, 3 * n)
    lifts = np.array(list(itertools.product((0, 1), repeat=7)), dtype=np.int64)
    orbit = sorted({tuple(sorted(pow(5, a, n) * c % n for c in (1, 5, 9, 17, 33, 37, 49))) for a in range(16)})
    assert len(orbit) == 16
    for S in orbit:
        Nt, ties, vg, kap, _ = u_data(C, C.F(list(S), lifts))
        kk = np.nonzero(ties > 1)[0]
        assert (vg[ties == 1] == Nt[ties == 1]).all() and (vg[kk] - Nt[kk] == kap[kk] - Nt[kk]).all()
        h = {}
        for c in (vg[kk] - Nt[kk]).tolist():
            h[c] = h.get(c, 0) + 1
        assert h == {16: 16, 24: 8, 32: 8}
    half = n // 2
    seeds = [S for S in itertools.combinations(range(1, n, 4), 7) if 7 - 2 * sum(1 for c in S if c < half and c + half in S) <= 3]
    assert len(seeds) == 5040
    rng = random.Random(47)
    for S in rng.sample([S for S in seeds if S not in orbit], 24):
        Nt, ties, vg, kap, _ = u_data(C, C.F(list(S), lifts))
        assert (ties == 1).all() and (vg == Nt).all()
    print(f"(51b) seven points at 64: the 16 class sets of the seven-point orbit carry 32 kinks each (closeness 16, 24, 32 = Kummer), "
          f"24 sampled other seed class sets none (full census: scratch cen.py) [{time.time() - t:.0f} s]")


def _lucas_ord(S):
    j = 0
    while sum(1 for r in S if r & j == j) % 2 == 0:
        j += 1
    return j


def part52():
    t = time.time()
    rng = random.Random(52)
    # (a) consecutive levels share one digit: B mod (x^n + 1) = fold(B mod (x^2n + 1)) + 2 fold(B div (x^2n + 1))
    for n in (8, 16, 32):
        B = [rng.randrange(-50, 51) for _ in range(5 * n)]
        def divmod_(P, m):
            q, r = [0] * max(1, len(P) - m), P[:]
            for i in range(len(P) - 1, m - 1, -1):
                q[i - m] += r[i]
                r[i - m] -= r[i]
                r[i] = 0
            return q, r[:m]
        q2, d2 = divmod_(B, 2 * n)
        _, d1 = divmod_(B, n)
        fold = lambda P: divmod_(P + [0] * (2 * n), n)[1]
        assert d1 == [a + 2 * b for a, b in zip(fold(d2), fold(q2))]
    # (b), (c) on one eleven-point word per closeness class (canonical exponents)
    n, h = 64, 32
    Cy = Cyc(n)
    S0 = (1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57)
    words = {16: [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1], 24: [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0], 32: [0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0],
             40: [0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1], 48: [0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1], 56: [0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1],
             64: [0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0], 104: [0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1]}
    table = {}
    for cl, L in words.items():
        ks = [c + n * b for c, b in zip(S0, L)]
        dB = Cy.G(ks)
        ls = {r: v2(c) for r, c in enumerate(dB) if c}
        lB = min(ls.values())
        SB = [r for r in ls if ls[r] == lB]
        assert all(r % 4 == 2 for r in ls) and Cy.val(dB) == n * lB + _lucas_ord(SB)
        # (b) closeness = v(remainder) - n - Gauss(quotient), quotient = x^D B_J div (x^n + 1)
        a = [int(c) for c in formal_G(ks).B.a]
        a = [c - _LP.MOD if c > _LP.MOD // 2 else c for c in a]
        q = [0] * (len(a) - n)
        for i in range(len(a) - 1, n - 1, -1):
            q[i - n] += a[i]
            a[i - n] -= a[i]
            a[i] = 0
        gq = min(n * v + j for j, v in enumerate(taylor_v2(_LP(q, 0), 900)) if v is not None)
        gB = min(n * v + j for j, v in enumerate(taylor_v2(formal_G(ks).B, 900)) if v is not None)
        assert gB == n + gq == 252 and Cy.val(dB) - gB == cl
        # (c) the factor x^h + 1 (e = 1): Q-leaves (dB_r + dB_(r+h))/2-type, half-turn symmetry of S_B iff tau_Q < h
        num = [dB[r] - (dB[r - h] if r >= h else -dB[r + h]) for r in range(n)]
        assert all(c % 2 == 0 for c in num)
        dQ = [c // 2 for c in num]
        lq = {r: v2(c) for r, c in enumerate(dQ) if c}
        lQ = min(lq.values())
        tQ = _lucas_ord([r for r in lq if lq[r] == lQ])
        assert Cy.val(dB) == Cy.val(dQ) + h == n * lQ + tQ + h
        sym = set(SB) == {(r + h) % n for r in SB}
        assert sym == (tQ < h) == (cl > h)
        table[cl] = (lB, lQ, tQ)
    assert table == {16: (4, 3, 44), 24: (4, 3, 52), 32: (4, 3, 60), 40: (4, 4, 4), 48: (4, 4, 12), 56: (4, 4, 20), 64: (4, 4, 28),
                     104: (5, 5, 4)}
    print(f"(52) leaves: one shared digit per fold; closeness = remainder value - n - quotient Gauss value; at the eleven-point seed "
          f"the min-leaf set is half-turn symmetric iff tau(Q) < n/2, i.e. exactly on the doubly cancelling words [{time.time() - t:.0f} s]")


def part53():
    t = time.time()
    n, m = 64, 32
    # (a) the one-fold-down derivative is blind to the lift word: v(x B_J'(zeta_64)) at level 32 on kink words of closeness 16 ... 104
    S0 = (1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57)
    words = {16: [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1], 40: [0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1], 64: [0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0],
             104: [0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1]}
    Bm = [[comb(i, j) for j in range(m)] for i in range(m)]
    for cl, L in words.items():
        B = formal_G([c + n * b for c, b in zip(S0, L)]).B
        d = [0] * m
        for i, c in enumerate(B.a):
            c = int(c) - _LP.MOD if int(c) > _LP.MOD // 2 else int(c)
            e = i + B.off
            if c:
                r = e % (2 * m)
                d[r % m] += e * c * (1 if r < m else -1)
        vd = min(m * v2(cj) + j for j in range(m) for cj in [sum(d[i] * Bm[i][j] for i in range(j, m))] if cj)
        assert vd == 316
    # (b) the derivative lemma's hypothesis against the kink orbits (s = 3 seed births at 64, Galois-orbit representatives)
    def odd_least(S):
        pairs = [a for a in S if a < m and a + m in S]
        sing = [k for k in S if not ((k < m and k + m in S) or (k >= m and k - m in S))]
        E = [sum(2 ** v2((s - a) % n) for s in sing) for a in pairs]
        return E.count(min(E)) % 2
    kink_orbits = [(1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57), (1, 5, 9, 13, 17, 25, 29, 41, 45, 49, 61),
                   (1, 5, 9, 13, 17, 21, 29, 33, 37, 49, 61), (1, 5, 9, 13, 17, 29, 33, 37, 49, 53, 61)]
    assert all(odd_least(S) == 0 for S in kink_orbits)
    for N, want in ((9, (176, 104)), (11, (64, 76))):
        cnt = [0, 0]
        for S in itertools.combinations(range(1, n, 4), N):
            if N - 2 * sum(1 for c in S if c < m and c + m in S) != 3:
                continue
            if S != min(tuple(sorted(pow(5, a, n) * c % n for c in S)) for a in range(16)):
                continue
            cnt[1 - odd_least(S)] += 1
        assert tuple(cnt) == want
    print(f"(53) the derivative at the exact zero is lift-blind (316 on closeness 16 ... 104); every e = 1 kink orbit at 64 has its "
          f"least E_as attained twice, and no odd-attainment orbit (176 nine-point, 64 eleven-point) has a kink [{time.time() - t:.0f} s]")


def _q_data(ks, n=64):
    """B_J = (x^(n/2) + 1) Q: Q's polygon at levels n and n/2, lambda_B, lambda_Q, v(Q(zeta_n)) (level n/2), v(G)."""
    m = n // 2
    a = [int(c) - _LP.MOD if int(c) > _LP.MOD // 2 else int(c) for c in formal_G(ks).B.a]
    q, r = [0] * (len(a) - m), a[:]
    for i in range(len(a) - 1, m - 1, -1):
        if r[i]:
            q[i - m] += r[i]
            r[i - m] -= r[i]
            r[i] = 0
    assert not any(x % _LP.MOD for x in r[:m])
    vB, vQ = taylor_v2(_LP(a, 0), 700), taylor_v2(_LP(q, 0), 700)
    lamB, lamQ = vB.index(1), vQ.index(1)
    pts = [(j, h) for j, h in enumerate(vQ) if h is not None]
    A2 = min(m * h + j for j, h in pts)
    at2 = [(j, h) for j, h in pts if m * h + j == A2]
    A1 = min(n * h + j for j, h in pts)
    at1 = [(j, h) for j, h in pts if n * h + j == A1]
    d = [0] * m
    for e, c in enumerate(q):
        rr = e % n
        d[rr % m] += c if rr < m else -c
    vq = Cyc(m).val(d)
    return dict(lamB=lamB, lamQ=lamQ, A2=A2, at2=at2, A1=A1, at1=at1, vq=vq, vG=Cyc(n).val(Cyc(n).G(ks)))


def part54():
    t = time.time()
    n, m = 64, 32
    def dstar(S):
        pairs = [a for a in S if a < m and a + m in S]
        sing = [k for k in S if not ((k < m and k + m in S) or (k >= m and k - m in S))]
        E = [sum(2 ** v2((s - a) % n) for s in sing) for a in pairs]
        Ess = sum(2 ** v2((a - b) % n) for a, b in itertools.combinations(sing, 2))
        return E.count(min(E)) % 2, m + 20 + 8 * (len(pairs) - 1) + Ess + 2 * min(E)
    odd_words = [((1, 5, 9, 13, 17, 21, 33, 37, 41), (1, 0, 1, 0, 0, 0, 1, 0, 0)), ((1, 5, 9, 13, 17, 21, 33, 41, 45), (1, 1, 0, 0, 1, 1, 1, 1, 1)),
                 ((1, 5, 9, 17, 21, 25, 33, 37, 41), (1, 0, 0, 1, 0, 0, 0, 1, 1)),
                 ((1, 5, 9, 13, 17, 21, 25, 33, 37, 41, 45), (1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0)),
                 ((1, 5, 9, 13, 17, 21, 25, 33, 37, 45, 49), (0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 1))]
    seen = []
    for S, L in odd_words:
        odd, D = dstar(S)
        r = _q_data([c + n * b for c, b in zip(S, L)])
        # odd attainment: Q's level-n/2 minimum sits only at (lambda_Q, 1), so no kink at n and v(G) is frozen at n + lambda_B
        assert odd == 1 and r['at2'] == [(r['lamQ'], 1)] and r['at1'] == [(r['lamQ'], 1)]
        assert r['vq'] == D == r['lamB'] == r['lamQ'] + m and r['vG'] == n + r['lamB']
        seen.append(D)
    assert seen == [116, 124, 132, 124, 132]
    # a kink at n: deficit n/2, so v(Q(zeta_n)) = lambda_B - n/2 (eleven points, closeness 16 and 104 words)
    S0 = (1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57)
    for L in ((0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1), (0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1)):
        r = _q_data([c + n * b for c, b in zip(S0, L)])
        assert r['lamB'] == 188 and r['vq'] == r['lamB'] - m and len(r['at1']) == 2
    # the step value -> polygon fails without odd attainment: a level-n/2 tie of Q with surplus 24 (nine points, even attainment)
    S1, L1 = (1, 5, 9, 13, 17, 25, 37, 41, 45), (0, 1, 1, 0, 1, 0, 1, 0, 1)
    r = _q_data([c + n * b for c, b in zip(S1, L1)])
    assert dstar(S1)[0] == 0 and r['at2'] == [(84, 2), (116, 1)] and r['A2'] == r['lamB'] == 148 and r['vq'] == 172
    assert r['at1'] == [(116, 1)]
    print(f"(54) fold-down freeze: on odd-attainment words Q's level-n/2 minimum is only (lambda_Q, 1), v(Q(zeta_n)) = D* = lambda_B and "
          f"v(G) = n + lambda_B; a kink pays exactly n/2 there; an even-attainment tie shows a surplus of 24 [{time.time() - t:.0f} s]")


def _half2(ks):
    """B_J/2 mod 2 as a set of exponents (F2 Laurent polynomial)."""
    B = formal_G(ks).B
    return frozenset(B.off + i for i, c in enumerate(B.a) if (int(c) // 2) % 2)


def _ord2(P):
    """order at x = 1 of an F2 Laurent polynomial given as an exponent set: least j with an odd count of e (shifted) having j subset of e."""
    if not P:
        return None
    lo = min(P)
    es = [e - lo for e in P]
    j = 0
    while sum(1 for e in es if e & j == j) % 2 == 0:
        j += 1
    return j


def part55():
    t = time.time()
    n, m = 64, 32
    def mul2(P, Q):
        R = set()
        for i in P:
            for j in Q:
                R ^= {i + j}
        return frozenset(R)
    cases = {(1, 5, 9, 13, 17, 21, 33, 37, 41): ((1, 0, 1, 0, 0, 0, 1, 0, 0), 1, 116),
             (1, 5, 9, 13, 17, 21, 33, 41, 49): ((0, 0, 1, 0, 0, 1, 0, 0, 1), 1, 124),
             (1, 5, 9, 13, 17, 21, 33, 37, 49): ((0, 0, 0, 1, 1, 1, 1, 1, 1), 0, 116)}
    for S, (L, odd, Dmin) in cases.items():
        ks = [c + n * b for c, b in zip(S, L)]
        cls = [k % n for k in ks]
        pairs = [(i, cls.index(c + m)) for i, c in enumerate(cls) if c < m and c + m in cls]
        sing = [i for i in range(len(ks)) if not any(i in pr for pr in pairs)]
        Ess = sum(2 ** v2(ks[a] - ks[b]) for a, b in itertools.combinations(sing, 2))
        W = {}
        for r in range(len(pairs) + 1):
            for A in itertools.combinations(pairs, r):
                kk = ks[:]
                for a, a2 in pairs:
                    if (a, a2) not in A:
                        kk[a2] = ks[a]
                W[A] = _half2(kk)
        assert W[()] == frozenset()
        Ds = []
        for (a, a2) in pairs:
            Eas = sum(2 ** v2(ks[s] - ks[a]) for s in sing)
            D = m + 8 * (len(pairs) - 1) + 20 + Ess + 2 * Eas
            Ds.append(D)
            # (a) one pair broken: exact factorisation and exact order
            rhs = _half2([ks[a], ks[a2]] + [ks[s] for s in sing])
            for b, b2 in pairs:
                if b != a:
                    e = frozenset({ks[b], -ks[b]})
                    rhs = mul2(mul2(rhs, mul2(e, e)), mul2(e, e))
            assert W[((a, a2),)] == rhs and _ord2(rhs) == D
        assert min(Ds) == Dmin and (Ds.count(Dmin) % 2) == odd
        # (b) Moebius over F2: W(all) = sum_a W^a + sum_(|A| >= 2) c_A, and every c_A lies above |A| n/2 + 8(p - |A|)
        full = W[tuple(pairs)]
        tot = frozenset()
        for r in range(1, len(pairs) + 1):
            for A in itertools.combinations(pairs, r):
                c = frozenset()
                for rr in range(r + 1):
                    for Bs in itertools.combinations(A, rr):
                        c = c ^ W[Bs]
                tot = tot ^ c
                oc = _ord2(c)
                assert oc is None or oc >= r * m + 8 * (len(pairs) - r)
                if r >= 2:
                    assert oc is None or oc > Dmin
        assert tot == full
        lam = _ord2(full)
        assert (lam == Dmin) if odd else (lam > Dmin)
    print(f"(55) char-2 derivative lemma: one broken pair = prod eta^4 Vand R5 of order D*(a) exactly; Moebius over the pairs; "
          f"lambda_B = D*_min under odd attainment, deeper under even (nine-point checks) [{time.time() - t:.0f} s]")


def part56():
    t = time.time()
    n, m = 64, 32
    # (a) adjacent levels see disjoint root populations: a surplus of n/2 and more at level n/2 under a frozen level n
    for S, L, sur in (((1, 5, 9, 13, 21, 33, 41, 53, 61), (0, 0, 1, 1, 0, 0, 1, 0, 0), 64),
                      ((1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57), (1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0), 48)):
        r = _q_data([c + n * b for c, b in zip(S, L)])
        assert r['vq'] - r['A2'] == sur and r['A2'] == r['lamB']           # Sur = sur, Def = 0
        assert len(r['at1']) == 1 and r['vG'] == n + r['lamB']               # level n frozen, no kink
    # (b) decoupling: ord c_ab >= max(D*(a), D*(b)), with >= 24 more when D*(a) = D*(b); |A| = 3 at least 48 above the max
    for S, L in (((1, 5, 9, 13, 17, 21, 33, 37, 41), (1, 0, 1, 0, 0, 0, 1, 0, 0)), ((1, 5, 9, 13, 17, 21, 33, 41, 49), (0, 0, 1, 0, 0, 1, 0, 0, 1)),
                 ((1, 5, 9, 13, 17, 21, 33, 37, 49), (0, 0, 0, 1, 1, 1, 1, 1, 1))):
        ks = [c + n * b for c, b in zip(S, L)]
        cls = [k % n for k in ks]
        pairs = [(i, cls.index(c + m)) for i, c in enumerate(cls) if c < m and c + m in cls]
        sing = [i for i in range(len(ks)) if not any(i in pr for pr in pairs)]
        Ess = sum(2 ** v2(ks[a] - ks[b]) for a, b in itertools.combinations(sing, 2))
        D = {pr: m + 8 * (len(pairs) - 1) + 20 + Ess + 2 * sum(2 ** v2(ks[s] - ks[pr[0]]) for s in sing) for pr in pairs}
        assert len({d % 8 for d in D.values()}) == 1
        W = {}
        for r in range(len(pairs) + 1):
            for A in itertools.combinations(pairs, r):
                kk = ks[:]
                for a, a2 in pairs:
                    if (a, a2) not in A:
                        kk[a2] = ks[a]
                W[A] = _half2(kk)
        for r in (2, 3):
            for A in itertools.combinations(pairs, r):
                c = frozenset()
                for rr in range(r + 1):
                    for Bs in itertools.combinations(A, rr):
                        c = c ^ W[Bs]
                top = max(D[pr] for pr in A)
                need = top + (48 if r == 3 else (24 if len({D[pr] for pr in A}) == 1 else 0))
                assert _ord2(c) >= need
    print(f"(56) adjacent levels: surplus 64 and 48 at level n/2 under a frozen, kink-free level n; decoupling of broken pairs "
          f"(ord c_ab >= max D*, +24 on ties, +48 for three) on three nine-point orbits [{time.time() - t:.0f} s]")


def part57():
    t = time.time()
    n = 64
    S0 = (1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57)
    want = {(0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1): {32: (32, 0, 156), 16: (48, 0, 108), 8: (56, 0, 84)},
            (0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1): {32: (32, 0, 156), 16: (48, 0, 108), 8: (56, 0, 84)},
            (1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0): {32: (0, 48, 204), 16: (16, 0, 108), 8: (24, 0, 84)}}
    for L, table in want.items():
        ks = [c + n * b for c, b in zip(S0, L)]
        a = [int(c) - _LP.MOD if int(c) > _LP.MOD // 2 else int(c) for c in formal_G(ks).B.a]
        vB = taylor_v2(_LP(a, 0), 900)
        lamB = vB.index(1)
        # (b) the final segment: the only level whose polygon minimum is attained at (lambda, 1) and elsewhere
        pts = [(j, h) for j, h in enumerate(vB) if h is not None]
        vertex_levels = []
        for M in range(2, 10):
            lev = 1 << M
            mn = min(lev * h + j for j, h in pts)
            at = [(j, h) for j, h in pts if lev * h + j == mn]
            if (lamB, 1) in at and len(at) > 1:
                vertex_levels.append(lev)
        assert vertex_levels == ([64] if lamB == 188 else [32])
        q, shift = a, 0
        for m in (32, 16, 8):
            q2 = [0] * (len(q) - m)
            r = q[:]
            for i in range(len(q) - 1, m - 1, -1):
                if r[i]:
                    q2[i - m] += r[i]
                    r[i - m] -= r[i]
                    r[i] = 0
            assert not any(x % _LP.MOD for x in r[:m])
            q, shift = q2, shift + m
            vq = taylor_v2(_LP(q, 0), 900)
            lam = vq.index(1)
            assert lam == lamB - shift                                      # lambda_(Q_m) = lambda_B - sum m'
            A = min(m * h + j for j, h in enumerate(vq) if h is not None)
            d = [0] * m
            for e, c in enumerate(q):
                rr = e % (2 * m)
                d[rr % m] += c if rr < m else -c
            v = Cyc(m).val(d)
            Def, Sur = lam + m - A, v - A
            assert (Def, Sur, v) == table[m]
            if lamB == 188:
                assert Def == n - m                                          # the kink's n roots at 1/n pay n - m at level m
    print(f"(57) root sums at every exact zero below the kink: Def_m = n - m (32, 48, 56) on the eleven-point kink words, the values "
          f"108 and 84 at levels 16 and 8 lift-blind; one vertex tie per word (64 on kink words, the exact zero 32 when the surplus is 48) [{time.time() - t:.0f} s]")


def _formal_Gs(ks, sg):
    """formal_G with signed monomials sg_j x^(k_j) (sg = -1 puts a point on the antipodal locus of its partner)."""
    Z = _LP([0], 0)
    mono = lambda k, s=1: _E(_LP([s], k), Z)
    I = _E(Z, _LP([1], 0))
    X = [mono(k, s) for k, s in zip(ks, sg)]
    Xi = [mono(-k, s) for k, s in zip(ks, sg)]

    def esym(vs, m):
        e = [mono(0)] + [_E(Z, Z) for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = e[r] + v * e[r - 1]
        return e

    def qs(vs):
        a, b = _E(Z, Z), mono(0)
        for eta in vs:
            a, b = b - eta * a, a.scal(2) - eta * b
        e = esym(vs, 3)
        return e[1] * a + b, e[3] * a + e[2] * b
    q1, q2 = qs([p + q for p, q in zip(X, Xi)])
    p1, p2 = qs([I * (p - q) for p, q in zip(X, Xi)])
    return (q2 * p1 + p2 * q1 + (q1 * p1).scal(2 * (len(ks) - 1))).B


def _lp_vec(lp, off0, L0):
    out = np.zeros(L0, dtype=np.int64)
    out[lp.off - off0: lp.off - off0 + len(lp.a)] = lp.a
    return out % _LP.MOD


def _div_xk1(a, k):
    a = [int(x) - _LP.MOD if int(x) > _LP.MOD // 2 else int(x) for x in a]
    q, r = [0] * len(a), a[:]
    for i in range(len(a) - 1, k - 1, -1):
        if r[i]:
            q[i - k] += r[i]
            r[i - k] -= r[i]
            r[i] = 0
    assert not any(x % _LP.MOD for x in r[:k])
    return q


def _gauss(a, lev):
    a = [int(x) for x in a]
    nz = [i for i, x in enumerate(a) if x % _LP.MOD]
    vs = taylor_v2(_LP(a[nz[0]:nz[-1] + 1], 0), 1000)
    pts = [(j, h) for j, h in enumerate(vs) if h is not None]
    mn = min(lev * h + j for j, h in pts)
    return mn, [(j, h) for j, h in pts if lev * h + j == mn]


def part58():
    t = time.time()
    n, m = 64, 32
    cases = {(1, 5, 9, 13, 17, 21, 33, 37, 41): ((1, 0, 1, 0, 0, 0, 1, 0, 0), True),
             (1, 5, 9, 13, 17, 21, 33, 41, 49): ((0, 0, 1, 0, 0, 1, 0, 0, 1), True),
             (1, 5, 9, 13, 17, 21, 33, 37, 49): ((0, 0, 0, 1, 1, 1, 1, 1, 1), False)}
    for S, (L, odd) in cases.items():
        ks = [c + n * b for c, b in zip(S, L)]
        cls = [k % n for k in ks]
        pairs = [(i, cls.index(c + m)) for i, c in enumerate(cls) if c < m and c + m in cls]
        sing = [i for i in range(len(ks)) if not any(i in pr for pr in pairs)]
        Ess = sum(2 ** v2(ks[a] - ks[b]) for a, b in itertools.combinations(sing, 2))
        off0, L0 = -8 * n * len(ks), 16 * n * len(ks)
        W = {}
        for r in range(len(pairs) + 1):
            for A in itertools.combinations(pairs, r):
                kk, sg = ks[:], [1] * len(ks)
                for a, a2 in pairs:
                    if (a, a2) not in A:
                        kk[a2], sg[a2] = ks[a], -1
                W[A] = _lp_vec(_formal_Gs(kk, sg), off0, L0)
        assert not W[()].any()                                                # all pairs antipodal: G_3 = 0
        D = {}
        for pr in pairs:
            a, a2 = pr
            # one pair true, the others antipodal: prod (2 - eta_b^2)^2 B_5(S_a), exactly over Z
            f = _formal_Gs([ks[a], ks[a2]] + [ks[s] for s in sing], [1] * 5)
            for b, b2 in pairs:
                if b != a:
                    eta = _LP([1], ks[b]) + _LP([1], -ks[b])
                    g = _LP([2], 0) - eta * eta
                    f = f * (g * g)
            fv = _lp_vec(f, off0, L0)
            assert (W[(pr,)] == fv).all() or (W[(pr,)] == (-fv) % _LP.MOD).all()
            D[pr] = m + 20 + 8 * (len(pairs) - 1) + Ess + 2 * sum(2 ** v2(ks[s] - ks[a]) for s in sing)
            g_, at = _gauss(_div_xk1(W[(pr,)], m), m)
            assert g_ == D[pr] and at == [(D[pr] - m, 1)]                     # monomial residual at the final vertex
        Dmin = min(D.values())
        for r in range(2, len(pairs) + 1):
            for A in itertools.combinations(pairs, r):
                c = np.zeros(L0, dtype=np.int64)
                for rr in range(r + 1):
                    for Bs in itertools.combinations(A, rr):
                        c = (c + (-1) ** (r - rr) * W[Bs]) % _LP.MOD
                q = list(c)
                for _ in range(r):
                    q = _div_xk1(q, m)                                        # c_A divisible by (x^(n/2) + 1)^|A|
                assert _gauss(q, m)[0] + (r - 1) * m > Dmin                   # (M2-Gauss)
        g_, at = _gauss(_div_xk1(_lp_vec(_formal_Gs(ks, [1] * len(ks)), off0, L0), m), m)
        if odd:
            assert g_ == Dmin and at == [(Dmin - m, 1)]                       # (F): Q's level-n/2 support is its final vertex
        else:
            assert g_ > Dmin
    print(f"(58) Z-level Moebius around the antipodal locus: Q = sum_a prod (2 - eta_b^2)^2 Q5(S_a) + (x^(n/2) + 1)(...); "
          f"monomial residuals at slope 2/n; (F) on odd orbits, cancellation on the even one [{time.time() - t:.0f} s]")


def part59():
    t = time.time()

    def f5_ok(S, L, n):
        m = n // 2
        a = [c for c in S if c < m and c + m in S][0]
        sing = [c for c in S if c not in (a, a + m)]
        lamK = 20 + sum(2 ** v2(x - y) for x, y in itertools.combinations(sing, 2)) + 2 * sum(2 ** v2(s - a) for s in sing)
        ks = [c + n * b for c, b in zip(S, L)]
        q = _div_xk1(_lp_vec(_formal_Gs(ks, [1] * 5), -8 * n * 5, 16 * n * 5), m)
        g, at = _gauss(q, m)
        return g == m + lamK and at == [(lamK, 1)], lamK
    # (F5) at level 32: every one-pair five-point seed (4 Galois orbits x 32 lift words); a sample at 64
    lams = set()
    for n, sets in ((32, [S for S in itertools.combinations(range(1, 32, 4), 5)
                          if sum(1 for c in S if c < 16 and c + 16 in S) == 1
                          and S == min(tuple(sorted(pow(5, a, 32) * c % 32 for c in S)) for a in range(8))]),
                    (64, [(1, 5, 9, 13, 33), (1, 5, 9, 25, 37), (1, 9, 13, 21, 41), (5, 9, 17, 29, 41)])):
        if n == 32:
            assert len(sets) == 4
        for S in sets:
            for L in itertools.product((0, 1), repeat=5):
                ok, lk = f5_ok(S, L, n)
                assert ok
                lams.add((n, lk))
    assert all(lk > n // 2 for n, lk in lams)                                  # the birth level is never in the late regime here
    # Gauss-level decoupling of broken pairs on two nine-point orbits
    n, m = 64, 32
    for S, L in (((1, 5, 9, 13, 17, 21, 33, 37, 41), (1, 0, 1, 0, 0, 0, 1, 0, 0)), ((1, 5, 9, 13, 17, 21, 33, 41, 49), (0, 0, 1, 0, 0, 1, 0, 0, 1))):
        ks = [c + n * b for c, b in zip(S, L)]
        cls = [k % n for k in ks]
        pairs = [(i, cls.index(c + m)) for i, c in enumerate(cls) if c < m and c + m in cls]
        off0, L0 = -8 * n * len(ks), 16 * n * len(ks)
        W = {}
        for r in range(len(pairs) + 1):
            for A in itertools.combinations(pairs, r):
                kk, sg = ks[:], [1] * len(ks)
                for a, a2 in pairs:
                    if (a, a2) not in A:
                        kk[a2], sg[a2] = ks[a], -1
                W[A] = _lp_vec(_formal_Gs(kk, sg), off0, L0)
        D = {pr: _gauss(_div_xk1(W[(pr,)], m), m)[0] for pr in pairs}
        for r in (2, 3):
            for A in itertools.combinations(pairs, r):
                c = np.zeros(L0, dtype=np.int64)
                for rr in range(r + 1):
                    for Bs in itertools.combinations(A, rr):
                        c = (c + (-1) ** (r - rr) * W[Bs]) % _LP.MOD
                q = list(c)
                for _ in range(r):
                    q = _div_xk1(q, m)
                term = _gauss(q, m)[0] + (r - 1) * m
                top = max(D[pr] for pr in A)
                assert term >= top + (48 if r == 3 else (24 if len({D[pr] for pr in A}) == 1 else 0))
    print(f"(59) (F5) on every one-pair five-point seed at 32 and on sampled ones at 64 (lambda_K > n/2 throughout); Gauss-level "
          f"decoupling >= max D*, +24 on ties, +48 for three pairs [{time.time() - t:.0f} s]")


# (Xa, X1, X2, X3) exponents and coefficients of the cofactor Psi of claim 60 (exact factorisation of the antipodal derivative)
_PSI = [(4, 4, 4, 4, 1), (4, 4, 3, 1, -1), (4, 4, 2, 2, -1), (4, 4, 1, 3, -1), (4, 3, 4, 1, -1), (4, 3, 3, 2, -1), (4, 3, 2, 3, -1),
        (4, 3, 1, 4, -1), (4, 2, 4, 2, -1), (4, 2, 3, 3, -1), (4, 2, 2, 4, -1), (4, 2, 1, 1, 1), (4, 1, 4, 3, -1), (4, 1, 3, 4, -1),
        (4, 1, 2, 1, 1), (4, 1, 1, 2, 1), (2, 4, 4, 2, -1), (2, 4, 3, 3, -1), (2, 4, 2, 4, -1), (2, 4, 1, 1, 1), (2, 3, 4, 3, -1),
        (2, 3, 3, 4, -1), (2, 3, 3, 0, -1), (2, 3, 0, 3, -1), (2, 2, 4, 4, -1), (2, 2, 0, 0, 1), (2, 1, 4, 1, 1), (2, 1, 1, 4, 1),
        (2, 1, 1, 0, 1), (2, 1, 0, 1, 1), (2, 0, 3, 3, -1), (2, 0, 2, 0, 1), (2, 0, 1, 1, 1), (2, 0, 0, 2, 1), (0, 3, 3, 2, -1),
        (0, 3, 2, 3, -1), (0, 3, 1, 0, 1), (0, 3, 0, 1, 1), (0, 2, 3, 3, -1), (0, 2, 2, 0, 1), (0, 2, 1, 1, 1), (0, 2, 0, 2, 1),
        (0, 1, 3, 0, 1), (0, 1, 2, 1, 1), (0, 1, 1, 2, 1), (0, 1, 0, 3, 1), (0, 0, 3, 1, 1), (0, 0, 2, 2, 1), (0, 0, 1, 3, 1),
        (0, 0, 0, 0, -1)]


def _pair_side(c0, c1, roots, Zr, one):
    """q1, q2 as polynomials in the pair sum s: P(z) = (z^2 + c1(s) z + c0(s)) prod (z - r); P(sqrt2) = b + a sqrt2."""
    def padd(A, B):
        k = max(len(A), len(B))
        return [(A[i] if i < len(A) else Zr) + (B[i] if i < len(B) else Zr) for i in range(k)]

    def pmul(A, B):
        out = [Zr] * (len(A) + len(B) - 1)
        for i, x in enumerate(A):
            for j, y in enumerate(B):
                out[i + j] = out[i + j] + x * y
        return out
    P = [c0, c1, [one]]
    for r in roots:
        nP = [[Zr] for _ in range(len(P) + 1)]
        for k, c in enumerate(P):
            nP[k + 1] = padd(nP[k + 1], c)
            nP[k] = padd(nP[k], [x * (Zr - r) for x in c])
        P = nP
    N = len(P) - 1
    a, b = [Zr], [Zr]
    for k, c in enumerate(P):
        sc = _E(_LP([2 ** (k // 2)], 0), _LP([0], 0))
        if k % 2:
            a = padd(a, [x * sc for x in c])
        else:
            b = padd(b, [x * sc for x in c])
    e = lambda k: [x * _E(_LP([(-1) ** k], 0), _LP([0], 0)) for x in P[N - k]]
    return padd(pmul(e(1), a), b), padd(pmul(e(3), a), pmul(e(2), b))


def _H1(ka, ks):
    """d B5 / d X_b at X_b = -X_a for the pair (a, b) and singles ks, through the pair sums sigma, sigma' (degree <= 2 in each)."""
    Z = _LP([0], 0)
    mono = lambda k, s=1: _E(_LP([s], k), Z)
    Zr, one, I = _E(Z, Z), mono(0), _E(Z, _LP([1], 0))
    eta, etp = mono(ka) + mono(-ka), mono(ka) - mono(-ka)
    q1, q2 = _pair_side([Zr - eta * eta, eta], [Zr, Zr - one], [mono(k) + mono(-k) for k in ks], Zr, one)
    p1, p2 = _pair_side([etp * etp, Zr - etp], [Zr, Zr - I], [I * (mono(k) - mono(-k)) for k in ks], Zr, one)
    F = lambda i, j: q2[i] * p1[j] + p2[j] * q1[i] + (q1[i] * p1[j]).scal(8)
    assert not (np.asarray(F(0, 0).B.a) % _LP.MOD).any()          # the antipodal value vanishes (claim 37)
    return ((mono(0) - mono(-2 * ka)) * F(1, 0) + (mono(0) + mono(-2 * ka)) * F(0, 1)).B


def part60():
    t = time.time()
    for ka, ks in ((1, [9, 13, 21]), (5, [1, 13, 57]), (65, [9, 29, 17]), (17, [1, 9, 117]), (37, [5, 9, 13]), (101, [21, 45, 73])):
        h1 = _H1(ka, ks)
        X = lambda k: _LP([1], k)
        rhs = _LP([2], 0)
        for i, j in itertools.combinations(range(3), 2):
            rhs = rhs * (X(ks[i]) + X(ks[j]))
        for s in ks:
            rhs = rhs * (X(s) - X(ka)) * (X(s) + X(ka))
        rhs = rhs * (X(4 * ka) + X(0))
        psi = _LP([0], 0)
        for ea, e1, e2, e3, c in _PSI:
            psi = psi + _LP([c], ea * ka + e1 * ks[0] + e2 * ks[1] + e3 * ks[2])
        rhs = rhs * psi
        lhs = h1 * X(4 * (ks[0] + ks[1] + ks[2]) + 8 * ka)
        d = lhs - rhs
        assert not (np.asarray(d.a) % _LP.MOD).any()                # exact factorisation (claim 60(a)) on this specialisation
        # (b) Psi mod 2 has order 16 at x = 1, so Psi is supported at (16, 0) on every circle v(T) = 2/n with n/2 > 16
        vpsi = taylor_v2(psi, 200)
        assert min(j for j, v in enumerate(vpsi) if v == 0) == 16 and all(v is None or v >= 1 for v in vpsi[:16])
    # (c) H_1 on the circle v(T) = 2/n: Gauss n/2 + lambda_K at a single point, for one-pair seeds at 64 and 128
    for n, sets in ((64, [(1, 33, (5, 9, 13)), (5, 37, (1, 9, 25)), (9, 41, (13, 21, 1))]), (128, [(1, 65, (5, 9, 13)), (13, 77, (1, 25, 41))])):
        m = n // 2
        for a, a2, sing in sets:
            for lift in itertools.product((0, 1), repeat=4):
                ka = a + n * lift[0]
                kss = [s + n * b for s, b in zip(sing, lift[1:])]
                lamK = 20 + sum(2 ** v2(x - y) for x, y in itertools.combinations(kss, 2)) + 2 * sum(2 ** v2(s - ka) for s in kss)
                h1 = _H1(ka, kss)
                g, at = _gauss(_lp_vec(h1, -40 * n, 80 * n), m)
                assert g == m + lamK and len(at) == 1 and at[0][1] == 1
    print(f"(60) antipodal derivative of the five-point certificate = 2 prod chords prod (X_s^2 - X_a^2)(X_a^4 + 1) Psi / monomial, "
          f"ord Psi = 16 mod 2; H_1 vertex-supported with Gauss n/2 + lambda_K at 64 and 128 [{time.time() - t:.0f} s]")


def part61():
    t = time.time()
    # Ten-chord divisibility of the five-point certificate, specialised to one-pair seeds at 64 and 128 (all 32 lift words each):
    # B_5 = prod_(i<j) (X_i + X_j) 2 M_1 with ord_(x=1)(M_1 mod 2) = 20, and Q_5 = B_5 / (x^(n/2) + 1) at a single height-1 point
    for n, sets in ((64, [(1, 33, (5, 9, 13)), (5, 37, (1, 9, 25)), (9, 41, (13, 21, 1))]), (128, [(1, 65, (5, 9, 13)), (13, 77, (1, 25, 41))])):
        m = n // 2
        for a, b, sing in sets:
            for lift in itertools.product((0, 1), repeat=5):
                ks = [c + n * l for c, l in zip((a, b) + sing, lift)]
                ka, kb, kss = ks[0], ks[1], ks[2:]
                Ess = sum(2 ** v2(x - y) for x, y in itertools.combinations(kss, 2))
                Eas = sum(2 ** v2(s - ka) for s in kss)
                assert Eas == sum(2 ** v2(s - kb) for s in kss)                   # a and b see every single alike
                lamK = 20 + Ess + 2 * Eas
                B = _lp_vec(_formal_Gs(ks, [1] * 5), -8 * n * 5, 16 * n * 5)
                c, ch = list(B), 0
                for i, j in itertools.combinations(range(5), 2):
                    d = abs(ks[i] - ks[j])
                    c = _div_xk1(c, d)                                            # exact: X_i + X_j divides B_5 (claim 37 + UFD)
                    if (i, j) != (0, 1):
                        g_, at = _gauss([1] + [0] * (d - 1) + [1], m)
                        assert at == [(g_, 0)] and g_ == 2 ** v2(d) <= n // 4    # non-pair chord at (2^v, 0)
                        ch += g_
                    else:
                        assert d % n == m                                         # pair chord / (x^(n/2) + 1) is a unit
                assert lamK == 20 + ch
                c = [int(x) % _LP.MOD for x in c]
                assert all(x % 2 == 0 for x in c) and any(x % 4 for x in c)       # content exactly 2 (Gauss's lemma)
                nz = [i for i, x in enumerate(c) if x]
                vs = taylor_v2(_LP(c[nz[0]:nz[-1] + 1], 0), 24)
                assert vs[20] == 1 and all(v is None or v >= 2 for v in vs[:20])   # ord (M_1 mod 2) = 20 (claim 30b)
                g_, at = _gauss(_div_xk1(B, m), m)
                assert g_ == m + lamK and at == [(lamK, 1)]                       # (F5): supports add, single height-1 point
    print(f"(61) B_5 = prod of the ten chords X_i + X_j times 2 M_1, ord (M_1 mod 2) = 20; Q_5 has Gauss n/2 + lambda_K at a single "
          f"point on one-pair seeds at 64 and 128 [{time.time() - t:.0f} s]")


class _TZ:
    """Z[x, 1/x][i][e1, e2] / (e1^2, e2^2): first-order Hasse coefficients in X_a' and X_b'."""
    def __init__(s, c):
        s.c = c

    def __add__(s, o):
        d = dict(s.c)
        for k, v in o.c.items():
            d[k] = d[k] + v if k in d else v
        return _TZ(d)

    def __sub__(s, o):
        return s + _TZ({k: v.scal(-1) for k, v in o.c.items()})

    def scal(s, c):
        return _TZ({k: v.scal(c) for k, v in s.c.items()})

    def __mul__(s, o):
        d = {}
        for (i, j), v in s.c.items():
            for (k, l), w in o.c.items():
                if i + k <= 1 and j + l <= 1:
                    d[(i + k, j + l)] = d[(i + k, j + l)] + v * w if (i + k, j + l) in d else v * w
        return _TZ(d)


def _h11_pieces(ks):
    """B7 at X_a' = -X_a + e1, X_b' = -X_b + e2 (ks = [ka, kb, s, t, u]): the e1 e2 coefficient split by which Pell side (real q,
    imaginary p) carries each derivative: q11p00, q00p11, q10p01, q01p10 (imaginary parts, _LP)."""
    Z = _LP([0], 0)
    mono = lambda k, sg=1: _E(_LP([sg], k), Z)
    k0 = lambda e: _TZ({(0, 0): e})
    X = [k0(mono(ks[0])), _TZ({(0, 0): mono(ks[0], -1), (1, 0): mono(0)}), k0(mono(ks[1])),
         _TZ({(0, 0): mono(ks[1], -1), (0, 1): mono(0)})] + [k0(mono(k)) for k in ks[2:]]
    Xi = [k0(mono(-ks[0])), _TZ({(0, 0): mono(-ks[0], -1), (1, 0): mono(-2 * ks[0], -1)}), k0(mono(-ks[1])),
          _TZ({(0, 0): mono(-ks[1], -1), (0, 1): mono(-2 * ks[1], -1)})] + [k0(mono(-k)) for k in ks[2:]]
    I = k0(_E(Z, _LP([1], 0)))

    def qs(vs):
        c = [k0(mono(0))]
        for r in vs:
            nc = [k0(_E(Z, Z)) for _ in range(len(c) + 1)]
            for j, cj in enumerate(c):
                nc[j + 1] = nc[j + 1] + cj
                nc[j] = nc[j] - r * cj
            c = nc
        a, b = k0(_E(Z, Z)), k0(_E(Z, Z))
        for j, cj in enumerate(c):
            if j % 2:
                a = a + cj.scal(2 ** ((j - 1) // 2))
            else:
                b = b + cj.scal(2 ** (j // 2))
        e = lambda j: c[7 - j].scal((-1) ** j)
        return e(1) * a + b, e(3) * a + e(2) * b
    q1, q2 = qs([p + q for p, q in zip(X, Xi)])
    p1, p2 = qs([I * (p - q) for p, q in zip(X, Xi)])
    g = lambda t, i: t.c.get(i, _E(Z, Z))
    out = {}
    for name, i, j in (('q11p00', (1, 1), (0, 0)), ('q00p11', (0, 0), (1, 1)), ('q10p01', (1, 0), (0, 1)), ('q01p10', (0, 1), (1, 0))):
        f = g(q2, i) * g(p1, j) + g(p2, j) * g(q1, i) + (g(q1, i) * g(p1, j)).scal(12)
        assert not (np.asarray(f.A.a) % _LP.MOD).any()
        out[name] = f.B
    return out


def _seven_K(n, cls, lift):
    """W^(ab), W^(a), W^(b) of two pairs (cls[0], cls[1] = +n/2), (cls[2], cls[3]) and three singles; K = c_ab / (eps_a eps_b)."""
    m, L0 = n // 2, 16 * n * 7
    off0 = -8 * n * 7
    ks = [c + n * l for c, l in zip(cls, lift)]
    W = {}
    for key, (i, j) in (('ab', (None, None)), ('a', (3, 2)), ('b', (1, 0))):
        kk, sg = ks[:], [1] * 7
        if i is not None:
            kk[i], sg[i] = ks[j], -1
        W[key] = _lp_vec(_formal_Gs(kk, sg), off0, L0)
    c = (W['ab'] - W['a'] - W['b']) % _LP.MOD
    K = _div_xk1(_div_xk1(list(c), abs(ks[1] - ks[0])), abs(ks[3] - ks[2]))
    K = [int(x) % _LP.MOD for x in K]
    nz = [i for i, x in enumerate(K) if x]
    K = _LP(K[nz[0]:nz[-1] + 1], off0 - min(ks[0], ks[1]) - min(ks[2], ks[3]) + nz[0])
    S = ks[4:]
    Ess = sum(2 ** v2(x - y) for x, y in itertools.combinations(S, 2))
    tgt = 28 + Ess + 2 * min(sum(2 ** v2(s - ks[0]) for s in S), sum(2 ** v2(s - ks[2]) for s in S))
    return ks, K, tgt


def part62():
    t = time.time()
    g = lambda lp, m, n: _gauss(_lp_vec(lp, -40 * n, 80 * n), m)
    # (a) on a single-single chord X_t = -X_s the interaction is a two-pair five-point certificate (claims 37, 61)
    n, m = 64, 32
    for cls, lift in (((1, 33, 13, 45, 5, 9, 25), (0, 1, 1, 0, 0, 1, 0)), ((9, 41, 17, 49, 5, 29, 57), (1, 1, 0, 1, 0, 0, 1))):
        ks = [c + n * l for c, l in zip(cls, lift)]
        kk, sg = ks[:], [1] * 7
        kk[5], sg[5] = ks[4], -1                                                    # X_t = -X_s
        Wa = _formal_Gs([kk[i] if i != 3 else ks[2] for i in range(7)], [s if i != 3 else -1 for i, s in enumerate(sg)])
        Wb = _formal_Gs([kk[i] if i != 1 else ks[0] for i in range(7)], [s if i != 1 else -1 for i, s in enumerate(sg)])
        assert not (np.asarray(Wa.a) % _LP.MOD).any() and not (np.asarray(Wb.a) % _LP.MOD).any()
        cab = _formal_Gs(kk, sg)
        eta = _LP([1], ks[4]) + _LP([1], -ks[4])
        sp = _LP([2], 0) - eta * eta
        f = _formal_Gs(ks[:4] + [ks[6]], [1] * 5) * sp * sp
        off0, L0 = -8 * n * 7, 16 * n * 7
        u, v = _lp_vec(cab, off0, L0), _lp_vec(f, off0, L0)
        assert (u == v).all() or (u == (-v) % _LP.MOD).all()
        q = _div_xk1(_div_xk1(list(u), abs(ks[1] - ks[0])), abs(ks[3] - ks[2]))
        d = lambda i, j: 2 ** v2(ks[i] - ks[j])
        lam = 28 + 4 * d(0, 2) + 2 * d(0, 6) + 2 * d(2, 6)
        gq, at = _gauss(q, m)
        assert gq == m + lam and at == [(lam, 1)]                                 # chord-divisible: single point, 2m deeper than K's need
    # (b) digit split: K has content 2; (M2-G) holds, and the first digit decides, on sampled seeds at 64 (all 'deep': tgt >= 2m)
    #     and 128 (mostly tgt < 2m, where (M2-G) is equivalent to the char-2 (M2))
    rng = random.Random(62)
    for n, cnt in ((64, 24), (128, 12)):
        m = n // 2
        done = 0
        while done < cnt:
            a, b = rng.sample(range(1, m, 4), 2)
            rest = [c for c in range(1, n, 4) if c not in (a, a + m, b, b + m)]
            sing = rng.sample(rest, 3)
            if any((s + m) % n in sing for s in sing):
                continue
            ks, K, tgt = _seven_K(n, [a, a + m, b, b + m] + sing, [rng.randint(0, 1) for _ in range(7)])
            assert all(int(x) % 2 == 0 for x in K.a)                               # content >= 2
            assert tgt >= 64                                                       # every chord >= 4: the window tgt < 2m is empty at 64
            vs = taylor_v2(_LP(K.a, 0), 4 * m)
            gK = min(m * h + j for j, h in enumerate(vs) if h is not None)
            o1 = next(j for j, h in enumerate(vs) if h == 1)
            assert gK > tgt and gK - tgt >= 16                                     # (M2-G) with margin >= 16
            assert m + o1 > tgt                                                    # (M2), its first digit
            done += 1
    # (c), (d) leading Hasse term and the real-imaginary glue inside it, at 64 and 128
    for n, cls, lift in ((64, (9, 41, 17, 49, 5, 25, 61), (1, 1, 1, 1, 0, 0, 1)), (64, (13, 45, 17, 49, 41, 21, 33), (1, 1, 1, 1, 0, 1, 0)),
                         (64, (21, 53, 17, 49, 41, 25, 29), (1, 1, 0, 1, 0, 1, 0)), (128, (5, 69, 17, 81, 9, 29, 45), (0, 1, 1, 0, 1, 0, 0))):
        m = n // 2
        ks, K, tgt = _seven_K(n, list(cls), list(lift))
        pc = _h11_pieces([ks[0], ks[2]] + ks[4:])
        H11 = pc['q11p00'] + pc['q00p11'] + pc['q10p01'] + pc['q01p10']
        gH, gK = g(H11, m, n)[0], g(K, m, n)[0]
        assert gH == gK > tgt and g(K - H11, m, n)[0] >= 2 * m                    # K = H_11 + (>= one turn above content)
        for p1, p2 in (('q11p00', 'q00p11'), ('q10p01', 'q01p10')):
            g1, g2, gd = g(pc[p1], m, n)[0], g(pc[p2], m, n)[0], g(pc[p1] - pc[p2], m, n)[0]
            assert g1 == g2 and gd >= g1 + m                                      # real and imaginary sides agree to a turn
            assert g(pc[p1] + pc[p2], m, n)[0] >= g1 + m                           # so the pair sum gains a full turn
        lo = min(g(v, m, n)[0] for v in pc.values())
        assert lo <= tgt < lo + m <= gH                                            # no single term reaches the target; the turn pays
    print(f"(62) (M2-G): on X_t = -X_s the interaction is a chord-divisible two-pair B5; K has content 2 and its first digit is the "
          f"char-2 (M2); K = H_11 + (one turn); the real and imaginary sides of H_11 cancel to a turn [{time.time() - t:.0f} s]")


def _h11_gen(ks, sg):
    """Mixed first Hasse coefficient in X_1, X_3 of B_N at X_1 = -X_0, X_3 = -X_2 (points sg_j x^(k_j), ks[1], ks[3] unused),
    split by Pell side: complex _E pieces q11p00, q00p11, q10p01, q01p10 (G = i B)."""
    N = len(ks)
    Z = _LP([0], 0)
    mono = lambda k, s=1: _E(_LP([s], k), Z)
    k0 = lambda e: _TZ({(0, 0): e})
    X, Xi = [], []
    for j, (k, s) in enumerate(zip(ks, sg)):
        if j in (1, 3):
            src = ks[j - 1] * 1
            ssrc = -sg[j - 1]
            key = (1, 0) if j == 1 else (0, 1)
            X.append(_TZ({(0, 0): mono(src, ssrc), key: mono(0)}))
            Xi.append(_TZ({(0, 0): mono(-src, ssrc), key: mono(-2 * src, -1)}))
        else:
            X.append(k0(mono(k, s)))
            Xi.append(k0(mono(-k, s)))
    I = k0(_E(Z, _LP([1], 0)))

    def qs(vs):
        c = [k0(mono(0))]
        for r in vs:
            nc = [k0(_E(Z, Z)) for _ in range(len(c) + 1)]
            for j, cj in enumerate(c):
                nc[j + 1] = nc[j + 1] + cj
                nc[j] = nc[j] - r * cj
            c = nc
        a, b = k0(_E(Z, Z)), k0(_E(Z, Z))
        for j, cj in enumerate(c):
            if j % 2:
                a = a + cj.scal(2 ** ((j - 1) // 2))
            else:
                b = b + cj.scal(2 ** (j // 2))
        e = lambda j: c[N - j].scal((-1) ** j)
        return e(1) * a + b, e(3) * a + e(2) * b
    q1, q2 = qs([p + q for p, q in zip(X, Xi)])
    p1, p2 = qs([I * (p - q) for p, q in zip(X, Xi)])
    g = lambda t, i: t.c.get(i, _E(Z, Z))
    out = {}
    for name, i, j in (('q11p00', (1, 1), (0, 0)), ('q00p11', (0, 0), (1, 1)), ('q10p01', (1, 0), (0, 1)), ('q01p10', (0, 1), (1, 0))):
        out[name] = g(q2, i) * g(p1, j) + g(p2, j) * g(q1, i) + (g(q1, i) * g(p1, j)).scal(2 * (N - 1))
    return out


def _quarter(e):
    """sigma: x -> i x on a complex Laurent polynomial (exponent e picks up i^e)."""
    lo = min(e.A.off, e.B.off)
    hi = max(e.A.off + len(e.A.a), e.B.off + len(e.B.a))
    ra, rb = np.zeros(hi - lo, dtype=np.int64), np.zeros(hi - lo, dtype=np.int64)
    ra[e.A.off - lo:e.A.off - lo + len(e.A.a)] = e.A.a
    rb[e.B.off - lo:e.B.off - lo + len(e.B.a)] = e.B.a
    for idx in range(hi - lo):
        a, b = int(ra[idx]), int(rb[idx])
        for _ in range((idx + lo) % 4):
            a, b = -b, a
        ra[idx], rb[idx] = a, b
    return _E(_LP(ra, lo), _LP(rb, lo))


def _cls(lp, r):
    """the part of lp with exponent = r mod 4"""
    out = np.array(lp.a, dtype=np.int64)
    for idx in range(len(out)):
        if (idx + lp.off) % 4 != r:
            out[idx] = 0
    return _LP(out, lp.off)


def part63():
    t = time.time()
    zero = lambda lp: not (np.asarray(lp.a) % _LP.MOD).any()
    # (a) the quarter turn sigma: X -> iX swaps the Pell sides; H_11 is the trace 2 pi_0(psi)
    for n, cls, lift in ((64, (9, 41, 17, 49, 5, 25, 61), (1, 1, 1, 1, 0, 0, 1)), (64, (13, 45, 17, 49, 41, 21, 33), (1, 1, 1, 1, 0, 1, 0)),
                         (128, (5, 69, 17, 81, 9, 29, 45), (0, 1, 1, 0, 1, 0, 0))):
        m = n // 2
        g = lambda lp: _gauss(_lp_vec(lp, -40 * n, 80 * n), m)[0]
        ks = [c + n * l for c, l in zip(cls, lift)]
        B7 = _formal_Gs(ks, [1] * 7)
        assert zero(_cls(B7, 0)) and zero(_cls(B7, 1)) and zero(_cls(B7, 3))           # G(iX) = -G(X): exponents = 2 mod 4
        pc = _h11_gen(ks, [1] * 7)
        for p, q in (('q11p00', 'q00p11'), ('q10p01', 'q01p10')):
            d = _quarter(pc[p]) - pc[q]
            assert zero(d.A) and zero(d.B)                                              # sigma swaps real and imaginary sides
        for v in pc.values():
            assert zero(v.A) and zero(_cls(v.B, 1)) and zero(_cls(v.B, 3))             # purely imaginary, even total degree
        psi = pc['q11p00'].B + pc['q10p01'].B
        H = pc['q11p00'].B + pc['q00p11'].B + pc['q10p01'].B + pc['q01p10'].B
        p0 = _cls(psi, 0)
        assert zero(H - p0.scal(2)) and any(int(c) % 2 for c in p0.a)                 # H_11 = psi + psi^sigma = 2 pi_0(psi), pi_0 psi primitive
        S = ks[4:]
        Ess = sum(2 ** v2(x - y) for x, y in itertools.combinations(S, 2))
        tgt = 28 + Ess + 2 * min(sum(2 ** v2(s - ks[0]) for s in S), sum(2 ** v2(s - ks[2]) for s in S))
        assert g(H) == m + g(p0) > tgt and g(p0) > g(psi)                               # the gain: one turn, plus no class cancellation [T]
        assert min(g(pc['q11p00'].B), g(pc['q10p01'].B)) >= tgt - m + 12                # per-term bound on the data [T]
        h2 = [(int(c) // 2) % 2 for c in (np.asarray(H.a) % _LP.MOD)]
        nz = [i for i, c in enumerate(h2) if c]
        assert all((i + H.off) % 4 == 0 for i in nz)                                   # H_11 / 2 mod 2 = f_0(x)^4 (Frobenius)
        o = next(j for j, v in enumerate(taylor_v2(_LP(h2[nz[0]:nz[-1] + 1], 0), 6 * m)) if v == 0)
        assert o % 4 == 0
    # (b) on a single-single chord X_t = -X_s, H_11 is (2 - eta_s^2)^2 times the mixed Hasse coefficient of the two-pair B_5
    n, m = 64, 32
    for cls, lift in (((1, 33, 13, 45, 5, 9, 25), (0, 1, 1, 0, 0, 1, 0)), ((9, 41, 17, 49, 5, 29, 57), (1, 1, 0, 1, 0, 0, 1))):
        ks = [c + n * l for c, l in zip(cls, lift)]
        kk = ks[:]
        kk[5] = ks[4]
        p7 = _h11_gen(kk, [1, 1, 1, 1, 1, -1, 1])
        p5 = _h11_gen(ks[:4] + [ks[6]], [1] * 5)
        H7 = p7['q11p00'].B + p7['q00p11'].B + p7['q10p01'].B + p7['q01p10'].B
        H5 = p5['q11p00'].B + p5['q00p11'].B + p5['q10p01'].B + p5['q01p10'].B
        eta = _LP([1], ks[4]) + _LP([1], -ks[4])
        sp = _LP([2], 0) - eta * eta
        f = H5 * sp * sp
        assert zero(H7 - f) or zero(H7 + f)
        d = lambda i, j: 2 ** v2(ks[i] - ks[j])
        lam = 20 + 4 * d(0, 2) + 2 * d(0, 6) + 2 * d(2, 6)
        g5, at = _gauss(_lp_vec(H5, -40 * n, 80 * n), m)
        assert g5 == m + lam and at == [(lam, 1)]                                       # 2 (X_a^2 - X_b^2)^2 (X_u^2 - X_a^2)(X_u^2 - X_b^2) M_1
    print(f"(63) the quarter turn X -> iX swaps the Pell sides of H_11, which is the trace 2 pi_0(psi): exactly one turn; "
          f"H_11/2 = f_0^4 mod 2; on a single chord H_11 is a two-pair five-point Hasse coefficient [{time.time() - t:.0f} s]")


def _f2_phi():
    """H_11 / 2 mod 2 as a formal Laurent polynomial over F2 in (y_a, y_b, y_s, y_t, y_u): the class-0 part of
    psi = Im(q11p00 + q10p01) mod 2 (claim 63), computed in Z[i]/2 with dual numbers.  Returns a set of exponent tuples."""
    nv = 5

    def norm(arr, off):
        nz = np.nonzero(arr % 2)
        if len(nz[0]) == 0:
            return (np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
        lo = [int(x.min()) for x in nz]
        hi = [int(x.max()) for x in nz]
        return (arr[tuple(slice(l, h + 1) for l, h in zip(lo, hi))] % 2, tuple(o + l for o, l in zip(off, lo)))

    def add(p, q):
        lo = [min(a, b) for a, b in zip(p[1], q[1])]
        hi = [max(a + n, b + k) for a, b, n, k in zip(p[1], q[1], p[0].shape, q[0].shape)]
        r = np.zeros([h - l for h, l in zip(hi, lo)], dtype=np.int64)
        for arr, off in (p, q):
            r[tuple(slice(o - l, o - l + n) for o, l, n in zip(off, lo, arr.shape))] += arr
        return norm(r, lo)

    def mul(p, q):
        if not p[0].any() or not q[0].any():
            return norm(np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
        shape = [n + k - 1 for n, k in zip(p[0].shape, q[0].shape)]
        ax = list(range(nv))
        f = np.fft.rfftn(p[0].astype(float), shape, axes=ax) * np.fft.rfftn(q[0].astype(float), shape, axes=ax)
        return norm(np.rint(np.fft.irfftn(f, shape, axes=ax)).astype(np.int64), [a + b for a, b in zip(p[1], q[1])])
    zero = norm(np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
    mono = lambda ex: (np.ones((1,) * nv, dtype=np.int64), tuple(ex))
    cadd = lambda u, v: (add(u[0], v[0]), add(u[1], v[1]))
    cmul = lambda u, v: (add(mul(u[0], v[0]), mul(u[1], v[1])), add(mul(u[0], v[1]), mul(u[1], v[0])))   # i^2 = -1 = 1 mod 2

    def dadd(u, v):
        d = dict(u)
        for k, x in v.items():
            d[k] = cadd(d[k], x) if k in d else x
        return d

    def dmul(u, v):
        d = {}
        for (i, j), x in u.items():
            for (k, l), y in v.items():
                if i + k <= 1 and j + l <= 1:
                    pr = cmul(x, y)
                    d[(i + k, j + l)] = cadd(d[(i + k, j + l)], pr) if (i + k, j + l) in d else pr
        return d
    ex = lambda v, e: tuple(e if w == v else 0 for w in range(nv))
    re = lambda e: (mono(e), zero)
    X, Xi = [], []
    for v, pert in ((0, None), (0, (1, 0)), (1, None), (1, (0, 1)), (2, None), (3, None), (4, None)):
        X.append({(0, 0): re(ex(v, 1))} if pert is None else {(0, 0): re(ex(v, 1)), pert: re((0,) * nv)})
        Xi.append({(0, 0): re(ex(v, -1))} if pert is None else {(0, 0): re(ex(v, -1)), pert: re(ex(v, -2))})
    one = {(0, 0): re((0,) * nv)}
    I = {(0, 0): (zero, mono((0,) * nv))}

    def qs(vs):
        c = [one]
        for r in vs:
            nc = [{} for _ in range(len(c) + 1)]
            for j, cj in enumerate(c):
                nc[j + 1] = dadd(nc[j + 1], cj)
                nc[j] = dadd(nc[j], dmul(r, cj))
            c = nc
        a, b, e = c[1], c[0], lambda j: c[7 - j]        # mod 2 only 2^0 survives in a, b
        return dadd(dmul(e(1), a), b), dadd(dmul(e(3), a), dmul(e(2), b))
    q1, q2 = qs([dadd(x, y) for x, y in zip(X, Xi)])
    p1, p2 = qs([dmul(I, dadd(x, y)) for x, y in zip(X, Xi)])
    g = lambda t, k: t.get(k, (zero, zero))
    t1 = cadd(cmul(g(q2, (1, 1)), g(p1, (0, 0))), cmul(g(p2, (0, 0)), g(q1, (1, 1))))
    t2 = cadd(cmul(g(q2, (1, 0)), g(p1, (0, 1))), cmul(g(p2, (0, 1)), g(q1, (1, 0))))
    arr, off = cadd(t1, t2)[1]
    return {tuple(int(i) + o for i, o in zip(idx, off)) for idx in zip(*np.nonzero(arr)) if sum(int(i) + o for i, o in zip(idx, off)) % 4 == 0}


def _f2_mul(P, Q):
    out = set()
    for p in P:
        for q in Q:
            out ^= {tuple(a + b for a, b in zip(p, q))}
    return out


def _f2_divmod(F, D, v, dv):
    """divide F by D (monic of degree dv in variable v, F and D sets of exponent tuples) over F2: (quotient, remainder)"""
    F, Q = set(F), set()
    while True:
        top = [e for e in F if e[v] >= dv]
        if not top:
            return Q, F
        e = max(top, key=lambda t: t[v])
        sh = tuple(x - (dv if w == v else 0) for w, x in enumerate(e))
        Q ^= {sh}
        F ^= {tuple(a + b for a, b in zip(sh, d)) for d in D}


def _f2_ord(F, kv):
    """order at x = 1 of F(x^k) over F2 (Lucas)"""
    par = {}
    for e in F:
        k = sum(a * b for a, b in zip(e, kv))
        par[k] = par.get(k, 0) ^ 1
    es = sorted(k for k, c in par.items() if c)
    if not es:
        return None
    ex = [k - es[0] for k in es]
    j = 0
    while sum(1 for k in ex if k & j == j) % 2 == 0:
        j += 1
    return j


def _f2_mult1(F):
    """multiplicity of F (polynomial, nonnegative exponents) at (1, ..., 1) over F2: y = 1 + z, (1 + z)^e = sum over bit-subsets"""
    par = {}
    for e in F:
        subs = [[b for b in range(x + 1) if b & x == b] for x in e]
        for beta in itertools.product(*subs):
            par[beta] = par.get(beta, 0) ^ 1
    odd = [sum(b) for b, c in par.items() if c]
    return min(odd) if odd else 10 ** 9


def part64():
    t = time.time()
    Phi = _f2_phi()
    # (a) it is H_11 / 2 mod 2 (checked against the integer computation on two seeds)
    for n, cls, lift in ((64, (9, 41, 17, 49, 5, 25, 61), (1, 1, 1, 1, 0, 0, 1)), (128, (5, 69, 17, 81, 9, 29, 45), (0, 1, 1, 0, 1, 0, 0))):
        ks = [c + n * l for c, l in zip(cls, lift)]
        pc = _h11_gen(ks, [1] * 7)
        H = pc['q11p00'].B + pc['q00p11'].B + pc['q10p01'].B + pc['q01p10'].B
        h2 = {i + H.off for i, c in enumerate(np.asarray(H.a) % _LP.MOD) if (int(c) // 2) % 2}
        kv = [ks[0], ks[2]] + ks[4:]
        par = {}
        for e in Phi:
            k = sum(a * b for a, b in zip(e, kv))
            par[k] = par.get(k, 0) ^ 1
        assert h2 == {k for k, c in par.items() if c}
    # (b) Phi = (1 + y_a)^4 (1 + y_b)^4 W^2 and W in (P_a, P_b), P_x = prod_s (y_x + y_s)
    lo = [min(e[v] for e in Phi) for v in range(5)]
    F = {tuple(x - l for x, l in zip(e, lo)) for e in Phi}
    for v in (0, 1):
        for _ in range(4):
            F, r = _f2_divmod(F, {tuple(1 if w == v else 0 for w in range(5)), (0,) * 5}, v, 1)
            assert not r
    assert all(x % 2 == 0 for e in F for x in e) and all(l % 2 == 0 for l in lo)
    W = {tuple(x // 2 for x in e) for e in F}
    lin = lambda v, w: {tuple(1 if z == v else 0 for z in range(5)), tuple(1 if z == w else 0 for z in range(5))}
    _, r = _f2_divmod(W, lin(0, 1), 0, 1)
    assert not r                                                                       # (y_a + y_b) | W
    Pa = _f2_mul(_f2_mul(lin(0, 2), lin(0, 3)), lin(0, 4))
    Pb = _f2_mul(_f2_mul(lin(1, 2), lin(1, 3)), lin(1, 4))
    Xq, R = _f2_divmod(W, Pa, 0, 3)
    Yq, r = _f2_divmod(R, Pb, 1, 3)
    assert not r and (_f2_mul(Pa, Xq) ^ _f2_mul(Pb, Yq)) == W
    # (c) ord X, ord Y >= 14 at every point y_j = x^(k_j), k_j = 1 mod 4: X(x w) = sum_i T^i X^(i)(w), w_j = 1 mod T^4
    for P in (Xq, Yq):
        assert all(x >= 0 for e in P for x in e)
        assert min(i + 4 * _f2_mult1({e for e in P if comb(sum(e), i) % 2}) for i in range(14)) >= 14
    # (d) consequence on seeds: ord(H_11/2 mod 2) >= 36 + 2 E_min, attained, and m + ord > tgt
    rng = random.Random(64)
    tight = 0
    for n in (64, 128, 256, 512):
        m = n // 2
        for _ in range(40):
            a, b = rng.sample(range(1, n, 4), 2)
            if (a - b) % m == 0:
                continue
            rest = [c for c in range(1, n, 4) if c not in (a, (a + m) % n, b, (b + m) % n)]
            sing = rng.sample(rest, 3)
            if any((s + m) % n in sing for s in sing):
                continue
            kv = [c + n * rng.randint(0, 1) for c in [a, b] + sing]
            o = _f2_ord(Phi, kv)
            d = lambda i, j: 2 ** v2(kv[i] - kv[j])
            Ess = d(2, 3) + d(2, 4) + d(3, 4)
            Emin = min(d(0, 2) + d(0, 3) + d(0, 4), d(1, 2) + d(1, 3) + d(1, 4))
            assert o >= 36 + 2 * Emin and Ess <= m and m + o > 28 + Ess + 2 * Emin
            tight += o == 36 + 2 * Emin
    assert tight > 0
    print(f"(64) H_11/2 = (1 + y_a)^4 (1 + y_b)^4 W^2 mod 2 with W in (prod_s (y_a + y_s), prod_s (y_b + y_s)), cofactors of order >= 14: "
          f"ord >= 36 + 2 E_min, so (M2) and (M2-G) hold for |A| = 2 whenever tgt < n [{time.time() - t:.0f} s]")


class _TM:
    """dual numbers with r independent infinitesimals e_k (e_k^2 = 0): keys are bit masks"""
    def __init__(s, c): s.c = c
    def __add__(s, o):
        d = dict(s.c)
        for k, v in o.c.items(): d[k] = d[k] + v if k in d else v
        return _TM(d)
    def __sub__(s, o): return s + _TM({k: v.scal(-1) for k, v in o.c.items()})
    def scal(s, c): return _TM({k: v.scal(c) for k, v in s.c.items()})
    def __mul__(s, o):
        d = {}
        for k, v in s.c.items():
            for l, w in o.c.items():
                if k & l == 0:
                    d[k | l] = d[k | l] + v * w if (k | l) in d else v * w
        return _TM(d)
def _hr_pieces(ks, sg, r):
    """r-fold mixed first Hasse coefficient of B_N at X_(2j+1) = -X_(2j) (j < r), split by Pell side: {(alpha, beta): complex _E},
    alpha = mask of derivatives on the real side, beta = the rest on the imaginary side."""
    N = len(ks)
    Z = _LP([0], 0)
    mono = lambda k, s=1: _E(_LP([s], k), Z)
    k0 = lambda e: _TM({0: e})
    X, Xi = [], []
    for j, (k, s) in enumerate(zip(ks, sg)):
        if j < 2 * r and j % 2:
            src, ss, bit = ks[j - 1], -sg[j - 1], 1 << (j // 2)
            X.append(_TM({0: mono(src, ss), bit: mono(0)}))
            Xi.append(_TM({0: mono(-src, ss), bit: mono(-2 * src, -1)}))
        else:
            X.append(k0(mono(k, s))); Xi.append(k0(mono(-k, s)))
    I = k0(_E(Z, _LP([1], 0)))
    def qs(vs):
        c = [k0(mono(0))]
        for rr in vs:
            nc = [k0(_E(Z, Z)) for _ in range(len(c) + 1)]
            for j, cj in enumerate(c):
                nc[j + 1] = nc[j + 1] + cj
                nc[j] = nc[j] - rr * cj
            c = nc
        a, b = k0(_E(Z, Z)), k0(_E(Z, Z))
        for j, cj in enumerate(c):
            if j % 2: a = a + cj.scal(2 ** ((j - 1) // 2))
            else: b = b + cj.scal(2 ** (j // 2))
        e = lambda j: c[N - j].scal((-1) ** j)
        return e(1) * a + b, e(3) * a + e(2) * b
    q1, q2 = qs([p + q for p, q in zip(X, Xi)])
    p1, p2 = qs([I * (p - q) for p, q in zip(X, Xi)])
    full = (1 << r) - 1
    g = lambda t, k: t.c.get(k, _E(Z, Z))
    out = {}
    for al in range(1 << r):
        be = full ^ al
        out[(al, be)] = g(q2, al) * g(p1, be) + g(p2, be) * g(q1, al) + (g(q1, al) * g(p1, be)).scal(2 * (N - 1))
    return out


def _f2_phi_r(r, ns=3, cls=None):
    """H_(1^r) / 2 mod 2 formally: class (2 - r) mod 4 of psi = Im(sum_{|alpha| >= ceil} term) mod 2; variables: r pair vars, ns singles"""
    nv = r + ns
    N = 2 * r + ns
    def norm(arr, off):
        nz = np.nonzero(arr % 2)
        if len(nz[0]) == 0:
            return (np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
        lo = [int(x.min()) for x in nz]; hi = [int(x.max()) for x in nz]
        return (arr[tuple(slice(l, h + 1) for l, h in zip(lo, hi))] % 2, tuple(o + l for o, l in zip(off, lo)))
    def add(p, q):
        lo = [min(a, b) for a, b in zip(p[1], q[1])]
        hi = [max(a + n, b + k) for a, b, n, k in zip(p[1], q[1], p[0].shape, q[0].shape)]
        rr = np.zeros([h - l for h, l in zip(hi, lo)], dtype=np.int64)
        for arr, off in (p, q):
            rr[tuple(slice(o - l, o - l + n) for o, l, n in zip(off, lo, arr.shape))] += arr
        return norm(rr, lo)
    def mul(p, q):
        if not p[0].any() or not q[0].any():
            return norm(np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
        shape = [n + k - 1 for n, k in zip(p[0].shape, q[0].shape)]
        ax = list(range(nv))
        f = np.fft.rfftn(p[0].astype(float), shape, axes=ax) * np.fft.rfftn(q[0].astype(float), shape, axes=ax)
        return norm(np.rint(np.fft.irfftn(f, shape, axes=ax)).astype(np.int64), [a + b for a, b in zip(p[1], q[1])])
    zero = norm(np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
    mono = lambda ex: (np.ones((1,) * nv, dtype=np.int64), tuple(ex))
    cadd = lambda u, v: (add(u[0], v[0]), add(u[1], v[1]))
    cmul = lambda u, v: (add(mul(u[0], v[0]), mul(u[1], v[1])), add(mul(u[0], v[1]), mul(u[1], v[0])))
    def dadd(u, v):
        d = dict(u)
        for k, x in v.items(): d[k] = cadd(d[k], x) if k in d else x
        return d
    def dmul(u, v):
        d = {}
        for k, x in u.items():
            for l, y in v.items():
                if k & l == 0:
                    pr = cmul(x, y); d[k | l] = cadd(d[k | l], pr) if (k | l) in d else pr
        return d
    ex = lambda v, e: tuple(e if w == v else 0 for w in range(nv))
    re = lambda e: (mono(e), zero)
    X, Xi = [], []
    for j in range(r):
        X += [{0: re(ex(j, 1))}, {0: re(ex(j, 1)), 1 << j: re((0,) * nv)}]
        Xi += [{0: re(ex(j, -1))}, {0: re(ex(j, -1)), 1 << j: re(ex(j, -2))}]
    for j in range(ns):
        X.append({0: re(ex(r + j, 1))}); Xi.append({0: re(ex(r + j, -1))})
    one = {0: re((0,) * nv)}
    I = {0: (zero, mono((0,) * nv))}
    def qs(vs):
        c = [one]
        for rr in vs:
            nc = [{} for _ in range(len(c) + 1)]
            for j, cj in enumerate(c):
                nc[j + 1] = dadd(nc[j + 1], cj); nc[j] = dadd(nc[j], dmul(rr, cj))
            c = nc
        a, b, e = c[1], c[0], lambda j: c[N - j]
        return dadd(dmul(e(1), a), b), dadd(dmul(e(3), a), dmul(e(2), b))
    q1, q2 = qs([dadd(x, y) for x, y in zip(X, Xi)])
    p1, p2 = qs([dmul(I, dadd(x, y)) for x, y in zip(X, Xi)])
    full = (1 << r) - 1
    g = lambda t, k: t.get(k, (zero, zero))
    tot = (zero, zero)
    for al in range(1 << r):
        if al <= (full ^ al):
            continue
        be = full ^ al
        tot = cadd(tot, cadd(cmul(g(q2, al), g(p1, be)), cmul(g(p2, be), g(q1, al))))
    arr, off = tot[1]
    c = (2 - r) % 4 if cls is None else cls
    return {tuple(int(i) + o for i, o in zip(idx, off)) for idx in zip(*np.nonzero(arr)) if sum(int(i) + o for i, o in zip(idx, off)) % 4 == c}


def part65():
    t = time.time()
    zero = lambda lp: not (np.asarray(lp.a) % _LP.MOD).any()
    # (a) the quarter-turn pairing for r = 3 and 4: term(beta, alpha) = -i^r sigma(term(alpha, beta)); H = 2 pi_(2 - r)(psi)
    n = 64
    for r, cls, lift in ((3, (1, 33, 5, 37, 9, 41, 13, 21, 25), (0, 1, 1, 0, 0, 0, 1, 0, 1)),
                         (3, (5, 37, 17, 49, 13, 45, 1, 29, 57), (1, 0, 0, 1, 1, 0, 0, 1, 0)),
                         (4, (1, 33, 5, 37, 9, 41, 21, 53, 13, 25, 61), (1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0))):
        ks = [c + n * l for c, l in zip(cls, lift)]
        pc = _hr_pieces(ks, [1] * len(ks), r)
        full = (1 << r) - 1
        cr = [(1, 0), (0, 1), (-1, 0), (0, -1)][r % 4]                              # i^r as (re, im)
        fa, fb = -cr[0], -cr[1]                                                      # -i^r
        for (al, be), v in pc.items():
            assert zero(v.A) and all(zero(_cls(v.B, c)) for c in range(4) if (c - r) % 2)   # purely imaginary, degree = r mod 2
            sv = _quarter(v)
            w = pc[(be, al)]
            assert zero(sv.A.scal(fa) - sv.B.scal(fb) - w.A) and zero(sv.A.scal(fb) + sv.B.scal(fa) - w.B)
        H = None
        psi = None
        for (al, be), v in pc.items():
            H = v.B if H is None else H + v.B
            if al > be:
                psi = v.B if psi is None else psi + v.B
        assert zero(H - _cls(psi, (2 - r) % 4).scal(2))
        assert min(v2(int(c)) for c in np.asarray(H.a) % _LP.MOD if c) == 2           # content 4 on these seeds
    # (b) formally: the class (2 - r) part of psi vanishes mod 2 for r = 3 (r = 4: scratch f2r.py, 97 s), so H_(1^r) = 0 mod 4
    assert _f2_phi_r(3) == set()
    assert _f2_phi_r(2) == _f2_phi()                                                  # the general routine reproduces claim 64's Phi
    # (c) the chord bounds used in the count: at a seed E_ss <= n/2 and E_as(x) <= n/2 for every pair point x
    rng = random.Random(65)
    for n in (64, 128, 256, 512):
        m = n // 2
        for _ in range(200):
            x = rng.randrange(1, n, 4)
            rest = [c for c in range(1, n, 4) if c not in (x, (x + m) % n)]
            sing = rng.sample(rest, 3)
            if any((s + m) % n in sing for s in sing):
                continue
            kv = [c + n * rng.randint(0, 1) for c in [x] + sing]
            d = lambda i, j: 2 ** v2(kv[i] - kv[j])
            assert d(1, 2) + d(1, 3) + d(2, 3) <= m and d(0, 1) + d(0, 2) + d(0, 3) <= m
    print(f"(65) quarter-turn pairing for r = 3, 4: H_(1^r) = 2 pi_(2-r)(psi); H_111 = 0 mod 4 formally (H_1111 too, scratch), so "
          f"(M2-G) holds for |A| = 3 when 3m > 36 + E_ss + 2 E_min, |A| = 4, 5 at n >= 128 and |A| >= 6 always [{time.time() - t:.0f} s]")


def _z_hasse7(R, mod):
    """Hasse coefficients of B_7 (pairs a, b; singles s, t, u) at X_a' = -X_a + e1, X_b' = -X_b + e2, formally in Z/mod [y^(+-1)]
    (variables a, b, s, t, u): {(i, j): {exponent tuple: coefficient}} for i <= R[0], j <= R[1]."""
    nv = 5

    def norm(arr, off):
        arr = arr % mod
        nz = np.nonzero(arr)
        if len(nz[0]) == 0:
            return (np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)
        lo = [int(x.min()) for x in nz]
        hi = [int(x.max()) for x in nz]
        return (arr[tuple(slice(l, h + 1) for l, h in zip(lo, hi))], tuple(o + l for o, l in zip(off, lo)))
    Z = norm(np.zeros((1,) * nv, dtype=np.int64), (0,) * nv)

    def add(p, q, sg=1):
        lo = [min(a, b) for a, b in zip(p[1], q[1])]
        hi = [max(a + n, b + k) for a, b, n, k in zip(p[1], q[1], p[0].shape, q[0].shape)]
        r = np.zeros([h - l for h, l in zip(hi, lo)], dtype=np.int64)
        for (arr, off), s in ((p, 1), (q, sg)):
            r[tuple(slice(o - l, o - l + n) for o, l, n in zip(off, lo, arr.shape))] += s * arr
        return norm(r, lo)

    def mul(p, q):
        if not p[0].any() or not q[0].any():
            return Z
        shape = [n + k - 1 for n, k in zip(p[0].shape, q[0].shape)]
        ax = list(range(nv))
        f = np.fft.rfftn(p[0].astype(float), shape, axes=ax) * np.fft.rfftn(q[0].astype(float), shape, axes=ax)
        return norm(np.rint(np.fft.irfftn(f, shape, axes=ax)).astype(np.int64), [a + b for a, b in zip(p[1], q[1])])
    mono = lambda ex, c=1: norm(np.full((1,) * nv, c, dtype=np.int64), tuple(ex))
    cadd = lambda u, v: (add(u[0], v[0]), add(u[1], v[1]))
    cmul = lambda u, v: (add(mul(u[0], v[0]), mul(u[1], v[1]), -1), add(mul(u[0], v[1]), mul(u[1], v[0])))
    csc = lambda u, c: (norm(u[0][0] * c, u[0][1]), norm(u[1][0] * c, u[1][1]))

    def dadd(u, v):
        d = dict(u)
        for k, x in v.items():
            d[k] = cadd(d[k], x) if k in d else x
        return d

    def dmul(u, v):
        d = {}
        for k, x in u.items():
            for l, y in v.items():
                kk = (k[0] + l[0], k[1] + l[1])
                if kk[0] <= R[0] and kk[1] <= R[1]:
                    pr = cmul(x, y)
                    d[kk] = cadd(d[kk], pr) if kk in d else pr
        return d
    dsc = lambda u, c: {k: csc(x, c) for k, x in u.items()}
    unit = lambda v, e: tuple(e if w == v else 0 for w in range(nv))
    re = lambda ex, c=1: (mono(ex, c), Z)
    X, Xi = [], []
    for v, idx in ((0, None), (0, 0), (1, None), (1, 1), (2, None), (3, None), (4, None)):
        if idx is None:
            X.append({(0, 0): re(unit(v, 1))})
            Xi.append({(0, 0): re(unit(v, -1))})
        else:
            key = (lambda p: (p, 0)) if idx == 0 else (lambda p: (0, p))
            X.append({(0, 0): re(unit(v, 1), -1), key(1): re((0,) * nv)})
            Xi.append({key(p): re(unit(v, -(p + 1)), -1) for p in range(R[idx] + 1)})          # 1/(-X + e) = -sum e^p / X^(p+1)
    one = {(0, 0): re((0,) * nv)}
    I = {(0, 0): (Z, mono((0,) * nv))}

    def qs(vs):
        c = [one]
        for r in vs:
            nc = [{} for _ in range(len(c) + 1)]
            for j, cj in enumerate(c):
                nc[j + 1] = dadd(nc[j + 1], cj)
                nc[j] = dadd(nc[j], dsc(dmul(r, cj), -1))
            c = nc
        a, b = {}, {}
        for k, ck in enumerate(c):
            if k % 2:
                a = dadd(a, dsc(ck, 2 ** ((k - 1) // 2)))
            else:
                b = dadd(b, dsc(ck, 2 ** (k // 2)))
        e = lambda j: dsc(c[7 - j], (-1) ** j)
        return dadd(dmul(e(1), a), b), dadd(dmul(e(3), a), dmul(e(2), b))
    q1, q2 = qs([dadd(x, y) for x, y in zip(X, Xi)])
    p1, p2 = qs([dmul(I, dadd(x, dsc(y, -1))) for x, y in zip(X, Xi)])
    G = dadd(dadd(dmul(q2, p1), dmul(p2, q1)), dsc(dmul(q1, p1), 12))
    out = {}
    for k, (rp, ip) in G.items():
        assert not rp[0].any()                                                      # G = i B
        out[k] = {tuple(int(i) + o for i, o in zip(idx, ip[1])): int(ip[0][idx]) for idx in zip(*np.nonzero(ip[0]))}
    return out


def _f2_mult1_fast(S):
    """multiplicity at (1, ..., 1) of an F2 polynomial (set of nonnegative exponent tuples), via y = 1 + z axis by axis"""
    if not S:
        return 10 ** 9
    nv = len(next(iter(S)))
    sh = [max(e[v] for e in S) + 1 for v in range(nv)]
    A = np.zeros(sh, dtype=np.int64)
    for e in S:
        A[e] ^= 1
    for ax in range(nv):
        M = np.array([[comb(e, k) % 2 for k in range(sh[ax])] for e in range(sh[ax])], dtype=np.int64)
        A = np.moveaxis(np.tensordot(A, M, axes=([ax], [0])) % 2, -1, ax)
    idx = np.nonzero(A)
    return int(min(sum(t) for t in zip(*idx))) if len(idx[0]) else 10 ** 9


def _f2_order_bound(S):
    """min_i (i + 4 mu(S^(i))): a lower bound for ord_(x=1) S(x^k) at every point with all k_j = 1 mod 4 (claim 64(c))"""
    lo = [min(e[v] for e in S) for v in range(len(next(iter(S))))]
    T = {tuple(x - l for x, l in zip(e, lo)) for e in S}
    best, i = 10 ** 9, 0
    while i < best:
        best = min(best, i + 4 * _f2_mult1_fast({e for e in T if comb(sum(e), i) % 2}))
        i += 1
    return best


def part66():
    t = time.time()
    H4 = _z_hasse7((2, 1), 4)
    H8 = _z_hasse7((1, 1), 8)
    half = lambda d: {e for e, c in d.items() if (c // 2) % 2}
    assert all(c % 2 == 0 for k in H4 for c in H4[k].values())                      # every Hasse coefficient has content 2
    Phi = _f2_phi()
    assert half(H4[(1, 1)]) == Phi and half(H8[(1, 1)]) == Phi
    lin = lambda v, w: {tuple(1 if z == v else 0 for z in range(5)), tuple(1 if z == w else 0 for z in range(5))}
    Pa = _f2_mul(_f2_mul(lin(0, 2), lin(0, 3)), lin(0, 4))
    Pb = _f2_mul(_f2_mul(lin(1, 2), lin(1, 3)), lin(1, 4))
    # the structured lift of Phi (claim 64(b)): Phi~ = y^lo (1 + y_a^4)(1 + y_b^4) (P_a X~ + P_b Y~)^2 over Z
    lo = [min(e[v] for e in Phi) for v in range(5)]
    F = {tuple(x - l for x, l in zip(e, lo)) for e in Phi}
    for v in (0, 1):
        F, r = _f2_divmod(F, {tuple(4 if w == v else 0 for w in range(5)), (0,) * 5}, v, 4)
        assert not r
    W = {tuple(x // 2 for x in e) for e in F}
    Xq, R = _f2_divmod(W, Pa, 0, 3)
    Yq, r = _f2_divmod(R, Pb, 1, 3)

    def zmul(P, Q):
        out = {}
        for p, a in P.items():
            for q, b in Q.items():
                k = tuple(x + y for x, y in zip(p, q))
                out[k] = (out.get(k, 0) + a * b) % 4
        return {k: v for k, v in out.items() if v}
    one = {e: 1 for e in Pa}
    Wt = zmul(one, {e: 1 for e in Xq})
    for k, v in zmul({e: 1 for e in Pb}, {e: 1 for e in Yq}).items():
        Wt[k] = (Wt.get(k, 0) + v) % 4
    Phit = zmul(zmul({(0,) * 5: 1, (4, 0, 0, 0, 0): 1}, {(0,) * 5: 1, (0, 4, 0, 0, 0): 1}), zmul(Wt, Wt))
    Phit = {tuple(x + l for x, l in zip(e, lo)): c for e, c in Phit.items()}
    assert {e for e, c in Phit.items() if c % 2} == Phi
    H11h = {e: (c // 2) % 4 for e, c in H8[(1, 1)].items()}
    keys = set(H11h) | set(Phit)
    D = {e: (H11h.get(e, 0) - Phit.get(e, 0)) % 4 for e in keys}
    assert all(c % 2 == 0 for c in D.values())
    Psi2 = {e for e, c in D.items() if c == 2}
    H21 = half(H4[(2, 1)])
    H12 = half(_z_hasse7((1, 2), 4)[(1, 2)])
    assert H12 == {(e[1], e[0]) + e[2:] for e in H21}                                # the pairs are exchangeable
    # (b) each second-layer polynomial L: L = (1 + y_a^4)(1 + y_b^4) U and (y_a + y_b) U in (P_a, P_b), cofactors of order >= 40
    for L in (Psi2, H21):
        l0 = [min(e[v] for e in L) for v in range(5)]
        U = {tuple(x - l for x, l in zip(e, l0)) for e in L}
        for v in (0, 1):
            U, r = _f2_divmod(U, {tuple(4 if w == v else 0 for w in range(5)), (0,) * 5}, v, 4)
            assert not r
        V = _f2_mul(U, lin(0, 1))
        Xl, Rl = _f2_divmod(V, Pa, 0, 3)
        Yl, r = _f2_divmod(Rl, Pb, 1, 3)
        assert not r and _f2_order_bound(Xl) >= 40 and _f2_order_bound(Yl) >= 40
    # (c) the chord sums at a seed: with node values n/4, ..., n/32 every labelled 2-adic tree on five points is realised by five
    #     classes mod 64 (scale m = 64); both sums are nondecreasing in the node values
    best1 = best2 = 0
    for a, b in itertools.combinations(range(1, 64, 4), 2):
        for S in itertools.combinations([c for c in range(1, 64, 4) if c not in (a, b)], 3):
            d = lambda x, y: 2 ** v2(x - y)
            Ess = d(S[0], S[1]) + d(S[0], S[2]) + d(S[1], S[2])
            Emin = min(sum(d(a, s) for s in S), sum(d(b, s) for s in S))
            best1, best2 = max(best1, Ess + 2 * Emin), max(best2, Ess + Emin + d(a, b))
    assert best1 == 144 and best2 == 120                                             # 9m/4 and 15m/8 at m = 64
    # (d) the consequence on sampled deep seeds (tgt >= n) at 128 and 256: every second-layer order clears tgt - n
    rng = random.Random(66)
    deep = 0
    for n in (128, 256):
        m = n // 2
        for _ in range(1500):
            a, b = rng.sample(range(1, n, 4), 2)
            if (a - b) % m == 0:
                continue
            rest = [c for c in range(1, n, 4) if c not in (a, (a + m) % n, b, (b + m) % n)]
            sing = rng.sample(rest, 3)
            if any((s + m) % n in sing for s in sing):
                continue
            kv = [c + n * rng.randint(0, 1) for c in [a, b] + sing]
            d = lambda i, j: 2 ** v2(kv[i] - kv[j])
            Ess = d(2, 3) + d(2, 4) + d(3, 4)
            Emin = min(d(0, 2) + d(0, 3) + d(0, 4), d(1, 2) + d(1, 3) + d(1, 4))
            tgt = 28 + Ess + 2 * Emin
            assert tgt < 3 * m
            if tgt < 2 * m:
                continue
            deep += 1
            for L in (Psi2, H21, H12):
                o = _f2_ord(L, kv)
                assert o is None or (o >= 48 + Emin - d(0, 1) and 2 * m + o > tgt)
    assert deep > 0
    print(f"(66) the second layer: H_11/2 = Phi~ + 2 Psi_2, and Psi_2, H_21/2, H_12/2 are (1 + y_a^4)(1 + y_b^4) U with (y_a + y_b) U "
          f"in (P_a, P_b), cofactors of order >= 40; with E_ss + 2 E_min <= 9m/4 and E_ss + E_min + E_ab <= 15m/8 this closes "
          f"the deep regime of |A| = 2 and empties that of |A| = 3 at n >= 128 [{time.time() - t:.0f} s]")


if __name__ == "__main__":
    t0 = time.time()
    F7, F11 = part1_2_3()
    part4()
    part5(F7)
    part6()
    part7()
    part8(F7, F11)
    part10_13(F7)
    part14()
    part15(F7)
    part16()
    part17(F7)
    part18(F11)
    part19(F11)
    part20(F7, F11)
    part21(F7, F11)
    part22(F7, F11)
    part23()
    part24()
    part25()
    part26()
    part27()
    part28()
    part29()
    part30()
    part31()
    part32()
    part33()
    part34()
    part35()
    part36()
    part37()
    part38()
    part39()
    part40()
    part41()
    part42()
    part43()
    part44()
    part45()
    part46()
    part47()
    part48()
    part49()
    part51a()
    part51b()
    part52()
    part53()
    part54()
    part55()
    part56()
    part57()
    part58()
    part59()
    part60()
    part61()
    part62()
    part63()
    part64()
    part65()
    part66()
    print(f"all claims hold [{time.time() - t0:.0f} s].  The prize is not proved.")
