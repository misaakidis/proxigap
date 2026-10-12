"""o026qn -- the bridge from the skeleton to the excess, measured (Kummer note section 27.8; framework sections 94, 113, 115, 166, 173, 178).

Conventions of o026gi / o026lz.  Level n, chiral points k = 1 mod 4 (class j = (k - 1)/4 mod n/4, lift bit = k div n), certificate
G = Cyc(n).G(ks).  Units: 1 tick = v(zeta_2n - 1); n ticks = v(2) = one turn = one binary digit; 8 ticks = one byte; 4 ticks = one T-unit.
  excess   := v(G) - (4N + n + E_min)                                  (o026lz)
  skeleton := v(S1) - 20 - E_min,   S1 = sum_{|S|=5} Vand(eta_S),   eta_k = x^k + x^-k at the lifted exponents
              (framework section 115: v(S1) - 20 - E_min = det excess / 2, the skeleton of section 94)
  u        := excess - skeleton                                         (framework section 94), so excess = skeleton + u in ticks.
  B        := 4 [(e_C - e_min) + W_even - 1]  (the proved uniform law, skeleton <= B; maximum 2n - 36 over shapes at 64 and 128).
A seed has >= 2 quarter-turn pairs (j, j + n/8).  Every level-n configuration is the fold of a pair-free level-2n one (k read mod 4n), so a
level-n seed is a seed at its birth level (checked on the named rows).

Claims.
  (1) [T] Named rows (all CORE2 hypotheses: N odd, k = 1 mod 4, no two points equal or opposite; G != 0):
          (64, 7)   (1,9,17,49,69,97,101)                       excess 112, skeleton 44,  u 68,  B 60,  3 pairs
          (64, 11)  (65,5,73,13,17,85,25,37,113,117,57)         excess 184, skeleton 44,  u 140, B 60,  4 pairs
          (64, 13)  (1,5,9,77,17,21,25,33,37,105,109,49,57)     excess 176, skeleton 68,  u 108, B 92 = 2n - 36, 6 pairs
          (128, 27) (129,5,9,13,145,25,29,33,165,41,173,49,185,61,193,69,201,205,81,89,225,229,105,237,241,249,253)
                                                                 excess 344, skeleton 196, u 148, B 220 = 2n - 36, 13 pairs.
  (2) [T] The alignment law of framework section 113 across N, on a seeded sample of 416 configurations (level 64: N = 7, 9, 11, 13;
          level 128: N = 9, 11; 395 aligned, 21 half-byte):
          excess = 0 mod 8; skeleton = 0 or 4 mod 8; skeleton = 0 mod 8 => u = 0; skeleton = 4 mod 8 => u = 4 mod 8, u >= 4; and
          skeleton <= B, with skeleton <= B - 16 when skeleton = 4 mod 8 (the complement lemma: u lives only where the proved bound has slack 16).
  (3) [T] Near-cubes (a digit cube c + <2^d1, ..., 2^dm> plus or minus one point, N odd) have u = 0 and skeleton = 0 mod 8: all Galois
          orbits at 64 for N = 7, 9 (15 each) and N = 15 (1), a seeded sample at 128 (N = 9, 17, 31; 46 class sets in all), with the maxima
          72 (nine points, 64) and 152 (nine points, 128; framework section 94's nine-point maximum), 200 (N = 17) and 208 (N = 31).
  (4) [T] The lift flag law: over all lifts of a class set, the superlevel sets {L in F_2^N : excess >= e} are a chain of affine
          subspaces.  Seven-point class set of (1,9,17,49,69,97,101): excess 48 -> 80 -> 96 -> 104 -> 112 on dimensions 7 -> 6 -> 5 -> 4 -> 3.
          Eleven-point class set of (1): 48 -> 72 -> 80 -> 96 -> 104 -> 112 -> 120 -> 128 -> 136 -> 144 -> 184 on dimensions 11 -> ... -> 1.
  (5) [X] The Euler / characteristic-0 hypothesis "excess = v(characteristic-0 lift of sigma_5 on the cosine points) - (20 + E_min)".
          The three characteristic-0 lifts S1 (signed Vandermondes), P1 = sum_S prod_{i<j in S} (eta_i + eta_j) and the characteristic-0
          Schur polynomial s_{4321}(eta) (Jacobi-Trudi) have depth exactly 20 + E_min + skeleton on every lift (44 on all 128 lifts of the
          seven-point class set, 44 on one lift per excess level of the eleven-point one), while the excess runs 48..112 and 48..184.
          u is not a carry of sigma_5; it lives in the certificate's committee weights and in the lift bits (claim 4).
  (6) [X] "excess <= 2n - 16 for every N" (the seven-point value carried forward as the target of framework sections 166, 178 and the [D]
          reading of its depth target) and "u <= n + 4 at every level" (link (U) of section 178) fail for seeds with N >= 11:
          (64, 11) excess 184 > 112 and u 140 > 68; (64, 13) excess 176 > 112, u 108 > 68; (128, 27) excess 344 > 240, u 148 > 132.
          At (64, 11) the skeleton half (S) still holds (44 = n - 20): the failure is entirely in u.
  (7) [T] / [C] The seed birth bound of CORE2 (framework section 166): B(64) >= 184 = 2n + 56 and B(128) >= 344 = 2n + 88.  With the
          scratch runs below, the level-64 maxima over odd N are 112 (N = 7), 72 (9), 184 (11), 176 (13), 80 (15), so B(64) = 184 over odd N
          (N = 15 on sampled lifts).  The skeleton half of a linear B(n) is the proved uniform law (skeleton <= 2n - 36); the u half is
          [C] (U_lin): on odd-offset seeds at their birth level, u <= c n for a constant c.  With (U_lin), L4 gives
          excess < (5/2)n + (2n - 52) + c n.  (O) and the nonvanishing of the cancelling seeds are untouched.

  (8) The alignment law read through the quarter turn sigma: x -> x^(1 + n/2) (the twist).
      (a) [P] Channel lemma.  S1 is fixed by x -> -x (ten factors per Vandermonde) and by conjugation, so it lies in L+, the real subfield
          of Q(zeta_n), on which sigma is an involution with fixed field F, [L+ : F] = 2, totally ramified.  Valuations in ticks: F-elements
          are 0 mod 8; sigma-odd elements are theta F with theta = x^2k + x^-2k (sigma-odd, depth 4), so they are 4 mod 8.  Hence
          S1 = A + B (A sigma-even, B sigma-odd) with v(A) = 0, v(B) = 4 mod 8 and v(S1) = min(v(A), v(B)): the skeleton is aligned exactly
          when the sigma-odd channel leads.  One Vandermonde is aligned (depth 20 + E = 4 mod 8, its odd channel leads); a half-byte skeleton
          is a sum of aligned terms whose odd channel cancels past the even one.
      (b) [P] u = skeleton mod 8.  v(G) = 4 mod 8 (framework section 66, conjugation), energies are 0 mod 8 (k = 1 mod 4: chords >= 4, and
          the chords of exactly 4 come in a(5 - a) in {0, 4, 6} pairs), n and 4(N - 5) are 0 mod 8, so u = 4 - v(S1) = skeleton mod 8.
          So skeleton = 4 mod 8 forces u = 4 mod 8 and u != 0, and an aligned skeleton forces u = 0 mod 8.
      (c) [T] The rest of the law: u >= 0 (the lower squeeze, framework section 87) and u = 0 on aligned skeletons (152 seeded checks here;
          10,801 aligned and 596 half-byte random configurations at 64 in scratch, all of them).
  (9) [T] The first flag step is the odd channel: on a half-byte skeleton u = 4 exactly when v(B) = v(S1) + 4, and u >= 12 exactly when
      v(B) >= v(S1) + 12 (596 of 596 in scratch).  Over the lifts of the named seven- and eleven-point class sets the first flag condition is
      this one; beyond it the channel gap stays 28 resp. 12 while u climbs to 68 resp. 140, so the later steps are not read from S1 (they
      live in the units, framework section 94).
  (10) [X] The lift function is not a quadratic form (the Gauss-sum / Arf reading): third differences of the excess over F_2^N do not vanish,
      and the F_2-degree of the byte bit (excess / 8 mod 2) is 4 and 10, the number of flag steps; a quadratic form gives degree <= 2, and a
      linearly twisted Gauss sum has constant modulus, not a staircase.  [P] given the flag law of (4): steps <= N - 1, since the all-ones
      lift (x -> -x on every point) fixes G (G is even, framework section 67); [T] the stabiliser of the excess has dimension 3 and 1, the
      dimension of the deepest flag set, so steps = N - dim(stabiliser) there.
  (11) The five-point units on the two channels.  lambda_S := T_S / Vand(eta_S), T_S = G_5(S) prod_(k not in S) w_k (framework section 58).
      (a) [P] G, every T_S and every Vand(eta_S) lie in L+: real (eta and i xi are real), even (G is even, section 67; W_S has N - 5, an
          even number, of factors w_k, each conjugation-odd and sigma-odd).  So lambda_S in L+, and the channel lemma (8a) applies to G.
      (b) [P] given the five-point lemma (v(G_5) = n + 20 + E): v(lambda_S) = 4N + n - 20 = 0 mod 8, so lambda_S leads on the even line, its
          sigma-odd part o_S lies >= 4 deeper (4 mod 8), and two units differ on the even line by >= 8 (residue field F2, F-valuations step
          by 8).  So lambda_S = c + eps_S + o_S, c the even part of one unit: uniform to a byte on the even line, a half-byte twist on the
          odd line.  This is the hypothesis "w_S = c (1 + sigma-odd correction of order >= 4)", up to even corrections of order >= 8.
      (c) Hence G = -(c S1 + X_even + X_odd) + rem, X_even = sum eps_S Vand_S, X_odd = sum o_S Vand_S, and the excess identity reads
          u = v(S1 + (X_even + X_odd)/c) - v(S1) (rem is one turn below the floor).  [P] u >= 0 <=> the corrections are no shallower than
          c S1; on an aligned skeleton u = 0 <=> their twisted channel is deeper than c B(S1) (by (8a) the even channel cannot cancel B).
  (12) [T] Where the corrections sit.  X_even lies >= 8 (in fact 28 to 40) below c S1: the even-line deviations cancel with S1 and more.
      X_odd lies >= 4 below c S1 on every aligned skeleton (exactly 4 on 477 of 477 random sets at 32 and 150 of 167 at 64, else 12, 16,
      20), so it cannot touch c B(S1): u = 0.  On a half-byte skeleton X_odd sits at the depth of c S1 and [P] (section 66: G never leads on the even
      line) its even part cancels c A(S1) exactly; the twisted half-byte of the units is what builds u.  Named: (1,9,17,49,69,97,101),
      skeleton 44, u 68.  Open: a proof that X_odd and X_even inherit S1's cancellation (the lower squeeze u >= 0).
  (13) The lower squeeze u >= 0, locally.  [X] The units are not Schur sums: G_5 is symmetric in its five points and nonzero on a diagonal,
      Vand(eta) alternates, so lambda_S = (symmetric)/(alternating) has poles on the diagonals and lambda_S - c is no sum of s_mu(eta_S).
      [T] The unit moves no faster than the Vandermonde: for a single move of one committee point, depth(lambda'/lambda -+ 1) >=
      depth(V'/V -+ 1) (60 + 24 moves at 32, equality on about a fifth).  [P] given that, a pair of committees one move apart contributes
      to G no shallower than c times its contribution to S1.
  (14) [X] The squeeze is not local.  A square of four committees (two independent moves) can be 8 shallower in G than c times its
      Vandermonde sum (2 of 60 squares at 32; named: base (25, 17, 9), moves 5 -> 45, 61 -> 21), while the full seven-point set on those
      points has u >= 0.  So u >= 0 is a property of the whole committee sum; a proof must go through an identity for the whole sum
      (the Cauchy-Binet determinant of framework section 87, or the Pell determinant of section 60), not through tiers, pairs or squares.
  (15) The whole-sum route.  [P] Cauchy-Binet / Andreief: D5 = det[sum_k eta_k^i xi_k^j] = sum_S Vand(eta_S) Vand(xi_S) (framework section 87)
      and det H = det[sum_k x_k^(i-j)] (the Toeplitz Gram of the points) = sum_S Vand(x_S) Vand(1/x_S), a sum of conjugation norms; Euler:
      Vand(eta_S) Vand(xi_S) = Vand(x_S)^2 prod_(i<j) (1 - x_i^-2 x_j^-2).  [X] G is not a Gram: its committee terms are amplitudes
      (one Vandermonde, depth E + const), the Grams' terms are squares (depth 2E).  [T] The Grams carry the skeleton: v(D5) = 2 v(S1) on
      every set (1,806 random seven-point sets at 64 in scratch, 24 here), so the squeeze of section 87 is exactly u >= 0; and
      v(det H) = 2 E_min + 2 skeleton on aligned skeletons, >= 8 deeper and lift-dependent on half-byte ones.
  (16) [T] The committee terms are Plucker coordinates to three quarters of a turn: with p_ij = T_(complement of {i, j}), every three-term
      relation p_ij p_kl - p_ik p_jl + p_il p_jk (exact for the Vandermondes V_S, [P]) holds for T_S to relative depth >= 3n/4 (24 to 40 at
      32, 48 to 104 at 64), never exactly.  The obstruction: a Cauchy-Binet proof of u >= 0 needs the units inside a matrix factor,
      G = sum_S Delta_S(M) with Delta_S(M) = lambda_S V_S the minors of one 5 x N matrix.  The units are not polynomial (13) and not
      exactly decomposable (16), so no such identity is exact; the approximate one at 3n/4 is the open lead (a 5-plane whose minors
      agree with the committee terms to 3n/4 would carry u up to 3n/4 by Cauchy-Binet, given a pairing with S1's all-ones side).
  (17) The approximate 5-plane.  [P] No 5 x N matrix (N >= 7) has all maximal minors = +-1 mod pi (a three-term Plucker relation on +-1
      values is a unit), so neither S1 nor G is a Cauchy-Binet pairing with any matrix to any positive depth: the plane route cannot be
      linear.  [P] Frobenius: v(G^2 - sum_S T_S^2) >= n + 2 floor, so v(G) = v(sum T_S^2)/2 whenever 2 excess < n ([T] up to excess n/2).
      [P] given (16): the chart 5-plane M (p^_ij = (p_1i p_2j - p_1j p_2i)/p_12) matches T_S to 3n/4, and sum_S Delta_S(M)^2 = det(M M^T);
      so for excess < 3n/8 the certificate's depth is half the self-Gram of one 5-plane, and u >= 0 becomes a 2-adic Cauchy-Schwarz
      between the self-Gram det(M M^T) and the cosine-sine cross-Gram D5 = det(A B^T).  [T] M is not a left multiple of the cosine plane A
      (the units vary at relative depth 4).  Open: the 2-adic Cauchy-Schwarz.
  (18) [P] The Cauchy-Schwarz form is the squeeze squared.  V(xi_S) = -sigma V(eta_S), so D5 = -sum_S V_S sigma(V_S); with the channels
      V_S = A_S + B_S, V_S sigma(V_S) = A_S^2 - B_S^2 = V_S^2 - 2 B_S V_S, and S1^2 - sum V_S^2 = 2 sum_(S<S') V_S V_S'.  So
      D5 + S1^2 = 0 modulo depth n + 2 (20 + E_min), and v(D5) = 2 v(S1) whenever 2 skeleton < n: the Vandermonde-sum law of framework
      section 115, proved in the Frobenius window.  With (17b), for 2 excess < n the inequality v(det M M^T) >= v(D5) + 2 (4N + n - 20)
      is exactly u >= 0 squared: both Grams are the squares of the linear sums modulo one turn.  The quadratic route adds nothing; the
      residual is the linear squeeze v(G) >= v(c S1) of claims 11-14 (positivity has no 2-adic substitute here: Frobenius turns every sum
      of squares into the square of the sum).
  (19) The Pade reading.  [P] Heine: a 5 x 5 Hankel of a point measure is sum_S prod_(k in S) w_k Vand(y_S)^2, committee terms of
      Coulomb-gas form (points times pairs), so the square ratio T(R+ac) T(R+bd) / (T(R+bc) T(R+ad)) does not depend on R.  [T] The five-
      point certificates break it at relative depth >= 8 (27 checks at 64, depths 8 to 72): the certificate's committee terms are no Coulomb
      gas, so G is no Hankel / Pade determinant of a point measure in the committee sense, and an accident is no Pade block of one.  The
      skeleton objects are: sigma_5 = V G_k^2 (Hankel of the square-root measure), D5 (bimoment, Cauchy-Binet), det H (Toeplitz, Heine).
  (20) [T] The skeleton is a paired Pade drop: the bimoment matrix [sum_k eta_k^i xi_k^j] has elementary divisors in equal pairs
      (0, a, a, b, b), and a deeper skeleton deepens a pair (skeleton 0: (0,22,22,62,62); 8: (0,30,30,62,62); 16: (0,38,38,62,62)), a rank
      drop by two, cos paired with sin by the quarter turn.  [P] The fold is APWW's 2-decimation on the point moments: the Toeplitz Gram
      with rows and columns sorted by parity is a 2 x 2 block Toeplitz matrix in the folded points x_k^2 with the rank-one weight
      (1, x_k; x_k^-1, 1).  [D] A fold recursion of APWW type exists for the skeleton objects; none for G, which is not Heine (19).
  (21) The 2-decimation of the Toeplitz Gram.  [P] Sorting rows and columns by parity turns T = [sum_k x_k^(i-j)] into [[A, B], [C, D]]:
      A, D Toeplitz in the folded points x_k^2, B, C the odd moments; Schur: det T det A = det(det A D - C adj(A) B) exactly.  [P] For a
      couple-closed set the odd moments vanish and det T = det A det D (APWW's clean case).  [P] For an admissible set (N odd, no couples)
      every odd moment is a sum of N roots of unity, = N = 1 mod pi, a unit: the carry blocks are units.  [T] The parity blocks do not
      track the skeleton (v(det A), v(det D) multiples of n/4; skeleton 16 occurs with v(det A) = 64 and 128 at 64) and
      v(det T) - v(det A) - v(det D) runs from -32 to +64: the skeleton sits in the unit carries, not in the sub-signals.  So the 2-decimation gives no valuation recursion on admissible sets: it neither
      reproves skeleton <= 2n - 36 nor reaches link (C) at ties; the same unit-carry argument applies to the square-root-measure Hankel
      (odd blocks sum_k sqrt(x_k) x_k^e) and to the cos-sin bimoment matrix.  The working fold remains the dilation J -> 2J (Theorems
      27.19-27.20), which acts on the exponents, not on the moments.
  (22) The squeeze as a Newton-polygon comparison (fixed integer exponent set J; B with G = I B, S = S1; Taylor coefficients c_j at
      x = 1 + pi; phi_P(n) = min_j (n v2 c_j + j)).
      (a) [P] Theorem A on both: v(P at level n) >= phi_P(n), with equality when the minimum is unique; so u(n) >= phi_B(n) - phi_S(n)
          - (4N + n - 20) - (excess of S over its polygon).  A kink of B only raises u; a kink of S could lower it (none seen).
      (b) [P] Stable levels.  B = 0 mod 2; let j_B be the first j with v2 c_j(B) = 1 and j_S the first with c_j(S) odd.  For n > j_B the
          minima are unique, v(G) = n + j_B and v(S1) = j_S, so u(n) = d(J) := j_B - j_S - (4N - 20), a constant of characteristic 2:
          ord_(x=1)(B/2 mod 2) - ord_(x=1)(S mod 2) - (4N - 20).  Above level j_B the squeeze is an inequality in F2[x].  Named:
          (1,9,17,49,69,97,101): j_B = 196, j_S = 152, u = 36 at 256 (68 at 64, a kink of B).
      (c) [T] d(J) >= 0 and d(J) = 0 or 4 mod 8 on every random exponent set (294 in scratch, 30 here).  Polygon domination
          phi_B(t) - phi_S(t) - 1 - (4N - 20) t >= 0 holds for every slope t <= 2/n0 (levels >= n0/2) on the test sets, and where it fails
          (two of the three sets) it does so only below n0/2, where points collide.  Open: d(J) >= 0 as a theorem in F2[x], and the levels between birth and j_B.
  (23) The stable squeeze in characteristic 2.  [T] The form B/2 = e_N^2 D(Q) of o026qo claims 27-28 (D = sum_j y_j^-1 d/d eta_j,
      Q = e1 e3 eps^2 + (e3 + e1 e2) eps + e2, eps = sum 1/eta_j) reproduces j_B.  [P] D_0 Q = 0 for N odd (D_0 = sum_j d/d eta_j:
      D_0 e_k = (N - k + 1) e_(k-1), D_0 eps = eps^2), so B/2 = e_N^2 sum_j theta_j dQ/d eta_j with theta_j = 1 + 1/y_j, theta_j^2 =
      eta_j / y_j, or with chord directions 1/y_j + 1/y_r.  [T] No local bound: single terms lie 17 to 117 below the target
      ord(S mod 2) + 4N - 20, so d(J) >= 0 needs cancellation across points (claim 14 in characteristic 2).  d(J) = 0 on 35 of 40 random
      stable sets.  Open: d(J) >= 0, and the half-byte residues of d(J), in F2[x].
  (24) The certificate's characteristic-2 form against sigma_5 (Schwartz-Zippel over GF(2^31)).  [T] Exact char-2 committee expansion:
      B/2(J) = sum_|S|=5 B/2(S) prod_(k not in S) eta_k^2 (w_k = eta_k^2 mod 2).  [T] Five points: B/2(S) vanishes on every y-diagonal,
      so B/2(S) = Vand(y_S) R5(S), but not on the quarter-turn diagonals y_a y_b = 1, while Vand(eta_S) = Vand(y_S) prod (1 + y_a y_b)/
      (y_a y_b).  [P] Each 1 + y_a y_b has order 2^v2(k_a + k_b) = 2 at x = 1 + T: the ten quarter-turn chords are the 20 of 4N - 20.
      [T] ord R5 = 20.  [T] For N >= 7 there is no factorisation: B/2 and S mod 2 are coprime in a one-variable restriction (gcd 1 on 6
      restrictions in scratch) and neither vanishes on a diagonal.  Reduction [P given these]: B/2 = sum_S Vand(y_S) w_S, w_S =
      R5(S) prod_(k not in S) eta_k^2 (order 4N), and S mod 2 = sum_S Vand(y_S) s_S, s_S = prod (1 + y_a y_b)/(y_a y_b) (order 20); so
      d(J) >= 0 says the w-weighted y-committee sum cancels as far as the s-weighted one, the char-2 face of claims 11-14.  w_S / s_S
      is neither a product over points nor of Coulomb form.  Half-byte residues: not obtained.
  (25) The 2-adic logarithm against the twists.  [P] At one turn the first order is exact without log: prod (1 + 2 delta_i) - 1 -
      2 sum delta_i lies in 4 Z[zeta]; log only adds 2 (sum delta_i)^2 mod 4 (the Artin-Schreier correction delta -> delta + delta^2), and
      log(1 + z) is an isometry only for v(z) > n.  So the chord twist of (Tw) (o026qo claim 23) linearises modulo two turns into the
      pair-pinned committee sum 2 sum_(a<b) delta'_ab sum_(B >= {a,b}) Vand(w_B).  [P] Below a turn log is no isometry (for v(z) = t < n
      the terms z^(2^r)/2^r sit at 2^r t - r n, e.g. -192 for t = 4 at 64), and the part of the units beyond a turn moves G only beyond
      excess n.  [T] The unit deviations of the named seven-point set sit at relative depths 4, 8, 16, 32, 36: all 20 below a turn.  So (Tw)
      is a linear statement at one turn, while u >= 0 lives entirely below a turn, in the Frobenius regime, where nothing linearises;
      claim 14's lost byte is a below-turn effect.
  (26) Newton above Hodge, tested.  [P] P(1 + T) = sum_i a_i (1 + T)^i is the Amice transform of the point measure sum a_i delta_i; its
      Mahler coefficients mod 2 are Lucas counts, so the stable depths are exact Lucas weights of mod-2 exponent supports: j_S = w(A_S),
      j_B = w(A_B) (A_B = {i : a_i(B)/2 odd}), and d(J) = w(A_B) - w(A_S) - (4N - 20), with nothing lost.  [P] Kummer gives, polynomial
      by polynomial, the Hodge-type bound min_(i,j) (n (v2 a_i + carries(j, i - j)) + j), which is Theorem A's polygon again.  [D] The
      Dwork / Adolphson-Sperber machinery does not apply natively (one evaluation of a fixed polynomial, no family over varying finite
      fields, no polynomial phase for a Galois-ring sum), and it is one-sided in any case: a Hodge bound bounds v(B) below, while u >= 0
      compares v(B) with the exact v(S) of a different polynomial.  The residual is the inequality between the Lucas weights of the two
      mod-2 supports.
  (27) The stable squeeze committee by committee (char 2, x = 1 + T).  [T] Per committee the two weightings share their floor:
      ord B/2(S) = ord Vand(eta_S) (the five-point lemma in char 2), so with the spectators every w-term sits exactly 4N - 20 above its
      s-term.  [P] given that: the two committee sums have the same tiers with leading coefficients 1, so an odd least tier gives
      d(J) = 0 exactly.  [T] With an even least tier the s-sum cancels 16 to 80 beyond it and the w-sum follows to the bit in 30 of 31
      random sets (d = 4 once), although the normalised units B/2(S)/Vand(eta_S) are not smooth along single moves in char 2 (faster than
      the Vandermonde on 9 of 630 moves): the uniform law's pairing does not transfer verbatim, and the inherited cancellation is a global
      property of the sum.  Open: the even-tier case.
  (28) Even least tiers, tier by tier (char 2).  [X] on (27): with one common Laurent offset the normalised units fail single-move
      smoothness on 1 of 630 moves, not 9 (the monomials x^s are units but differ between committees).  [T] Cumulative tier sums:
      named set, the least tier (108, four committees) cancels to 188 in both sums; the next tier (124, ten) decides: s stops at 152, w at
      180, final 152 against 188, d = 36.  Set (9,33,41,77,149,193,197): tiers 84 (4), 100 (8), 108 (6); after tier 100 the w-partial is 16
      shallower than the s-partial (164 against 180); the tier-108 group decides, s at 120 and w at 124, d = 4.  So the w-sum does not copy
      the s-sum's resolution step by step (partials can invert); d is the difference at the tier group where the s-sum's final order is
      first attained.  Open: mapping these tier groups onto the family / tournament theory of section 27.5f, and the half-byte residues.
  (29) The deciding tier group, mapped onto the sigma_5 tie theory of section 27.5f (char 2).  [P] Frobenius: Y_k = x^(-(k-1)/2)
      (1 + x^k) = (1 + x) y_k has Y_k^2 = x eta_k, so Vand(eta_S) = x^-10 Vand(Y_S)^2 and S mod 2 = x^-10 (1 + x)^20 sigma_5(y)^2: ord S =
      20 + 4 ord_T sigma_5.  [T] On the named set and on (9,33,41,77,149,193,197) the least sigma_5 family is unique (one lone point,
      m* = 33 resp. 25 = ord_T sigma_5): the even least committee tier is resolved inside one family, not by a tie between families.
      [T] That family is a cherry swap U + Q1, U + Q2 (U = lone point + shared cherry; every cross difference of Q1, Q2 has v2 = lambda,
      closer inside each cherry): named U = (2,17,25), (0,24) <-> (4,12), lambda = 2; d = 4 set U = (19,37,49), (2,10) <-> (8,48),
      lambda = 1.  Code weight 2^(lambda+1) - 1 (7, 3): a run of binary ones, one short of 2^(lambda+1).  The genuine two-way ties at m*
      (three lone points, two single-committee families) are the same object with U = the lone points.  In general the pair resolves at
      min(delta_a, delta_s)/4 T-units (below), so the code weight / tie depth is 2^(lambda+1) - 1 when the reflected chords decide and a
      Vandermonde depth (4 and 8 seen, even) when the Vandermonde decides first.  [P] Reflected chords under a
      double move: with Vand(eta_S) = a_S s_S, a_S = Vand(x^k), s_S = prod (1 + x^-(k_a+k_b)), moving a cherry by steps h, h' with
      v2 h = v2 h' = L = lambda + 2 < v2(q - q') and |U| = 3 changes s_S by exactly 2^(L+1) - 4 ticks (first-order terms cancel in pairs,
      the cross term ab AB/((1+A)(1+B)) leads with coefficient 1, three u's leave it): 4 ticks short of 2^(L+1), i.e. the code weight.
      [T] Pair law: s-pair depth = min(delta_a, delta_s), w-pair depth = min(delta_a, delta_r) (deeper on equality; char-2 leading
      coefficients are 1), where delta_r is the agreement of r_S = R5(S)/prod_S eta_k^2; delta_r >= 2^(L+1) = delta_s + 4 on every swap
      seen.  So d_pair = 0 when the Vandermonde resolves first, d_pair = min(delta_a, delta_r) - delta_s >= 4 when the reflected chords
      do.  Named: delta_a = delta_r = 32 > delta_s = 28, pair to 56, d_pair = 28, then +8 against the next family (value 40): d = 36.  d = 4
      set: delta_a = 16, delta_r = 32, d = 4.  Tie set (5,9,149,165,173,221,253): delta_s = 12, delta_a = delta_r = 16, d = 12.  [X] the
      prediction "d = the depth by which nu_S agree beyond the resolution point, summed over steps": nu_S agree exactly to the
      resolution depth (forced by delta_r > delta_s), never beyond, while d = 36, 4, 12.  [D] Half-byte residue (8b with the Frobenius
      form): d = 4 ord_T sigma_5 mod 8; with one least family, d = 4 mod 8 exactly when the s-pair stops at the reflected-chord depth.
      [T] At N = 9, d - d_pair takes -16, 0, 8 and some deciding pairs are single-point moves: the pair alone does not fix d.  Open: delta_r >= 2^(L+1) (R5 has m-adic order only 13 at
      the all-ones point, so its order 20 is 2-adic, not local), and the cancellation after the pair.  ord1 is now computed by greedy
      division by 1 + x^(2^m) (checked against the bit-by-bit version), which keeps every earlier assert and cuts the runtime.
  (30) The open half of (29d), proved.  [P] (exact computation) Since d(e_5^2) = 0 in characteristic 2, B/2(S) = sum_j y_j^-1 dP/d eta_j
      with P = e_5^2 Q = e1 e3 e4^2 + (e3 + e1 e2) e4 e5 + e2 e5^2 (60 terms); substituting eta = y + 1/y and dividing by Vand(y) is
      exact and gives R5 explicitly: a symmetric polynomial in u_j = 1/y_j with 392 terms, degrees <= 4, total degrees 0, 4, ..., 20,
      palindromic, with R5(u, ..., u) = (1 + u)^20 on the diagonal -- the diagonal of the reflected-chord product prod (1 + u_a u_b).
      [P] With u_j = 1 + p + delta_j (p = 1 + u_ref of order 1, delta_j = u_j + u_ref of order >= 4; weights 1 and 4 bound orders from
      below): R5 = p^20 + (weight >= 28).  So ord R5 = 20 exactly on every five-point set of exponents = 1 mod 4 (claim 24's [T] and the
      char-2 five-point lemma of 27a become [P]): R5 is the 20th power of one chord to within a byte, while each 1 + u_a u_b = p^2 +
      (delta_a + delta_b)(1 + p) + delta_a delta_b sits only 2 ticks above its position terms.  [P] Hasse weights in two points: first
      order >= 24, order m >= 2 at least 20 - 4(m - 2), and (D_q + D_q') R5 = (delta_q + delta_q') H with H of weight >= 20.  Theorem [P]:
      under any double move (v2 h = v2 h' = L >= 2 < v2(q - q'), any U) the unit r_S = R5 / prod_S eta_k^2 changes at depth >= 2^(L+1):
      the shifts A, B of delta_q, delta_q' have order 2^L and A + B order >= 2^(L+1); the first-order part A (D_q + D_q') R5 + (A + B)
      D_q' R5 lies at >= 2^(L+1) + 20, order m >= 2 at >= m 2^L + 20 - 4(m - 2) >= 2^(L+1) + 20, and prod_S eta_k^2 moves at >=
      min(4 (2^(L+1) - 2), 2^(L+2)).  So delta_r >= 2^(L+1) = delta_s + 4, the 4 being exactly the byte by which R5 is rigid.
      Consequence for R2 [P given [T] delta_a != delta_s]: d_pair >= 0 on every cherry-swap pair, >= 4 when the reflected chords resolve.
      delta_a = delta_s = 2^(L+1) - 4 would give d_pair < 0; it never occurs (2727 random double moves in scratch, 200 here) but is
      unproved.  Remaining for R2: that Vandermonde inequality, the cancellation after the pair (N = 9: d - d_pair = -16 seen), and the
      |U| = 4 single-point moves.  Scratch (twins35): r5sym.py, r5weight.py, hasse.py / hasse2.py (orders at real sets), dmove2.py.
  (31) The pure Vandermonde never moves at the reflected-chord depth.  [P] Lemma: for a cherry {q, q'} (v2(q - q') = lambda' >
      lambda) moved by g, g' (v2 = lambda, kappa = v2(g' - g)), any U, and R = V(S2)/V(S1) in z_j = x^j a unit, ord(R - 1) != 2^(lambda+1)
      - 1 when lambda >= 1 (or lambda = 0, kappa = 1).  As a_S = x^10 V(x^j)^4 exactly, delta_a = 4 ord(R - 1) and delta_s = 2^(L+1) - 4 =
      4 (2^(lambda+1) - 1), so delta_a != delta_s.  Proof by halving: for lambda >= 1 parities are kept and R = G^2 N exactly (G the same
      ratio for the halved parity class of q, one level down; N the odd-difference chords).  Mod pi^(2^(lambda+1)), R - 1 = [(G - 1)^2 +
      C] + O with [.] a square (C = sum over opposite-parity u of ab AB/((1+A)(1+B)), order 2^(lambda+1) - 2) and O = (a + b) sum A/(1+A),
      odd of order 2^(lambda+1) - 1 only when kappa = lambda + 1 and the opposite-parity count is odd.  So the bad depth forces ord(G - 1)
      = 2^lambda - 1 one level down with kappa_G = lambda_G + 1; at the base (lambda = 0, kappa = 1) the first-order homomorphism phi (pi-
      coefficient of the unit part) gives phi(R) = 1 + (a parity count) and equal energy mod 4 makes that count odd, so phi(R) = 0.
      [T] lambda = 0 with kappa >= 2 is a genuine exception (ord(R - 1) = 1 occurs), but no deciding swap has lambda = 0 (4029 deciding
      swaps at N = 7, 9, 11: single-valued cross distance, lambda in 1..4).  Consequence [P given that]: d_pair >= 0 on every cherry-swap-
      decided pair, >= 4 when the reflected chords resolve.  [T] The 24 single-point deciding moves (|U| = 4) at N = 9 are all resolved by
      the Vandermonde (delta_a < delta_s), d_pair = 0, d - d_pair in {0, 4, 12}.  Open for R2: why lambda >= 1 and why single moves resolve
      by the Vandermonde; the cancellation after the pair (N = 9: d - d_pair = -16 on swaps).  Scratch (twins35): va.py, va2.py,
      danger.py, pchain.py, hypcheck.py, lam0.py, single.py.
  (32) The pair law's hypotheses.  [P] Cherries are mutually unique nearest pairs, so each other point u is equidistant from both
      points of a cherry, and E(U + Q1) - E(U + Q2) = 2 sum_u (2^mu_u - 2^nu_u) + 2^c1 - 2^c2 (class units; c = inner cherry distance).
      For lambda = 0 every u term is 2 mod 4, so the difference is 2 mod 4 when c1, c2 >= 2, and negative when c1 = 1 (no u can share
      Q1's parity) or c2 = 1: a lambda = 0 swap always changes the tier.  So deciding swaps have lambda >= 1, (31b)'s [T] is closed,
      and with 29c, 30, 31: d_pair >= 0 on every cherry-swap-decided pair [P], >= 4 when the reflected chords resolve.  [P] Single-point
      moves (|U| = 4, all mu_u = v2(u - p) < lambda, so equal energy): if the top level mu* is held by an odd number of u, delta_a =
      2^L - 2^(mu*+2) exactly, delta_s >= 2^L (the four order -1 terms of tau, sigma = tau^2, cancel), delta_r >= 2^L + 4 by (30c): the
      Vandermonde resolves and d_pair = 0.  [T] Random single moves without that parity can have delta_a >= delta_s (about 6 percent);
      of 117 deciding single moves (N = 9, 11) all have mu_u < lambda, lambda in {3, 4}; 90 have an odd top count, 27 have mu = (0, 0,
      1, 1), where delta_a < delta_s holds (32 < 44, 56 < 64) unproved.  What remains for R2 at an even least tier: the deciding pair
      attains the s-sum's final order, so d >= 0 is ord(sum of w_S over the other committees) >= ord S + 4N - 20, a whole-sum statement
      on the rest (N = 9: the rest sits 16 below the pair's w-term with d = 12 >= 0).  Scratch (twins35): lam0b.py, single2.py,
      single3.py.
  (33) The mu = (0,0,1,1) single moves, and the squeeze group by group.  [P] For a pair of points u1, u2 = u1 + D (y = x^(p - u1)) a
      move p -> p + h multiplies the pair's chords by 1 + (1 + x^h)[(1 + x^-D) + (1 + x^h) + (y x^-D - 1)(1 + x^h)] y/((1 + y)(1 + y x^-D)).
      In a single move with mu = (0, 0, 1, 1), lambda >= 2, the mu = 0 pair at distance A1 = lambda and the mu = 1 pair at A2: the
      Vandermonde moves at delta_a = 4 (2^lambda + 2^A2 - 4), 4 (2^(lambda+1) - 2), 4 (2^(lambda+1) - 4) for A2 <, =, > lambda, and the
      reflected chords (Q^2, Q the same products at the odd points (k_u + k_p)/2 with step 2h) at delta_s = delta_a + 12, >= delta_a + 6,
      delta_a + 12: delta_a < delta_s, d_pair = 0.  [T] Every deciding (0,0,1,1) move has A1 = lambda (17 of 17 at N = 9); with A1 !=
      lambda delta_a >= delta_s occurs (845 of 5009 random).  [T] Group by group: split the sums into sigma_5 components (families, the
      tied least pair merged, and split-cherry cubes) and group them by s-order (the tournament's levels).  On 87 sets (N = 7: 62, N = 9:
      25) every group below ord S cancels to >= ord S in s, and every group's w-sum is >= ord S + 4N - 20, so d >= min over groups >= 0.
      Example (5,9,149,165,173,221,253): the deciding pair at 124 (d_pair 12) and a group at 132 (a family and three cubes) that cancels
      to 212 in s but 196 in w, still above ord S = 136: the shape behind d - d_pair = -16.  Families never fall below their own s-order
      (27a/30b, 29-32 [P]); cubes (11 of 193) and groups can, but stay >= ord S.  Residual of R2: a group bound -- every tie group and
      split-cherry cube keeps its w-sum >= the least level's final s-order.  [D] d = 4 ord_T sigma_5 mod 8 (29f); [T] d > 0 exactly when
      ord_T sigma_5 is odd (60 random seven-point sets: 58 even with d = 0, 2 odd with d > 0; o026qo claim 43).  Scratch (twins35): s0011.py, g0011.py, comp.py, cube.py, cube2.py,
      cube3.py, groups.py.
  (34) The (0,0,1,1) table for every A1, split-cherry cubes, and the level-132 square.  [P] By (33a)'s pair identity a (0,0,1,1)
      single move (lambda >= 2) has r0 = 2^lambda + 2^A1 - 2, 2^(lambda+1) - 1, 2^(lambda+1) - 2 (A1 <, =, > lambda), r1 = 2^lambda + 2^A2 - 4,
      2^(lambda+1) - 2, 2^(lambda+1) - 4, and the reflected chords q0 = 2 r0 + (2, 1, 2), q1 >= 2 r1 + (6, 3, 6): delta_s >= 4 min(r0, r1)
      + 2 and delta_a = 4 min(r0, r1) when r0 != r1, so delta_a < delta_s off the set r0 = r1 = {(A1, A2) = (1, 2), lambda >= 3; A1 >
      lambda = A2; lambda = 2, A1 = 1, A2 > 2}, where the two Vandermonde pairs cancel and delta_a >= delta_s occurs (10 of 10 sampled).
      [T] No deciding move lies there (A1 = lambda in all 17); the family-tie reason is not given.  [P] A one-split cube is a single move
      of a cherry point to its partner (lambda = c, mu_u < c by uniqueness), so w_cube >= min(s_cube, T_c + 2^L + 4) (30c); [T] T_c +
      sum 2^(L_i) + 4 >= ord S for all 559 cubes on 52 sets, so one-split cubes with s_cube >= ord S stay >= ord S in w.  [P] A
      multi-split cube is a sum of one-split pairs along any split cherry, so w_cube >= min over pairs of min(s(pair), T_c + 2^(L_i) + 4);
      [T] >= ord S for some i on 208 of 216 multi-split cubes, the other 8 need pairs of pairs.  [T] The tie set's level-132 group is a
      square (family, two-split cube, two one-split cubes): every proper sub-sum has equal s and w orders (148, 172, 132), only the full
      sum differs, 212 against 196 -- claim 14's square; the halves {family + two-split cube}, {two one-split cubes} sit at 172 in both
      sums, so the group's w-sum is >= 172 > ord S = 136.  Residual of R2: pairs-of-pairs bounds for multi-split cubes and squares, i.e.
      a second-difference version of (30c) for the w-units.  Scratch (twins35): cubeL.py, cubeL2.py, cubeP.py, tieg.py.
  (35) The certificate in moment form, and its Box square root.  [P] From B/2 = e_N^2 D(Q) with D(e_N^2) = 0 in characteristic 2:
      d_j Q = s (eps^(j))^2 + (1 + eps e1) e1^(j) eta_j eps^(j), hence (P = e_N^2 Q) dP/d eta_j = eta_j^2 e_{N-2}^(j) [s e_{N-2}^(j) +
      g e_1^(j)] and the leave-one-out form B/2 = sum_j y_j^-1 dP/d eta_j; with M_i = sum_j eta_j^i / y_j the M-form B/2 = s (e_{N-1}^2 M0
      + e_N^2 M_{-2}) + g (e1 e_N M0 + g M1 + e_{N-1} M2), s = e3 + e1 e2, g = e_N + e1 e_{N-1} (the weights 1/y_j may be shifted by c +
      c' eta_j).  [P] Box square root: with b_j = Box_kj, u = x + 1/x, eta = u b^2 and P homogeneous of degree 2N + 2 over F2,
      B/2 = x u^(2N+1) Lambda^2 with Lambda = sum_j x^-(k_j+1)/2 (dP/d eta_j)(b), while S mod 2 = u^10 sigma5(b)^2; so d = 2 (ord Lambda -
      ord sigma5(b) + 1): the 4N - 20 is Frobenius bookkeeping, and R2 at stable levels reads ord Lambda >= ord sigma5(b) - 1, with no
      constant.  [P] s = p3 + p1^3 is translation invariant and equals P3 (o026qr claim 3); g is not.  [T] The five M-form terms in
      Box variables lie 7 to 99 below ord Lambda and cancel (four-way tie with plain weights, two-way with centred weights); M_{-2}
      does not carry the 4N - 20, and no centring tried aligns the B-side with P3, P5, P7.  [T] Tropical FRI probe (o026qr claim 11):
      excess 68, 36, 36, 36 on the named set (n = 64..512) and 12 on the tie set; minimal stable B-leaf 1 (x24, x72; x32, x60), S1-leaf 0;
      the tie-set structure (d - d_pair = -16, the level-132 square) is invisible in the leaves.  [D] Critique: the tournament is a
      lossless re-encoding acting on the same layer as B/2 mod 2 (the Lucas weight of claim 26); R2's cancellations are XOR among the
      committee summands' leaves, upstream of the tie rule, and R2 compares two polynomials.  Scratch (twins35): moment.py, moment2.py,
      mterms.py, mterms2.py, lam.py, lamterms.py, tour.py, formal.py.
  (36) R2 is not a derivative of sigma5.  [T] With the weights z_j of Lambda, ord D_z sigma5 >= ord sigma5(b) + 1 on every set
      (excess 1, 3, 7, 11, 23 on 33 sets), while ord Lambda = ord sigma5 - 1 exactly on aligned sets (d = 0).  [X] So no decomposition
      P = sigma5 A + C routes R2 through D_z sigma5: D_z(sigma5 A) has order >= ord sigma5, and the leading tick of Lambda comes from
      D_z C, the non-sigma5 part of P (g, e_{N-2}^(j)).  [T] ord Lambda is odd, the odd part leads (ord Lambda = 1 + ord Lambda',
      Lambda' = B^2 for Lambda = A^2 + x B^2), so R2 <=> ord(d Lambda/dx) >= ord sigma5(b) - 2.  [T] ord tau - ord sigma5 is even for
      the twist tau = x d sigma5/dx, and Lambda + tau is never deeper than both.  Table (ord sigma5(b), ord Lambda, ord D_z sigma5,
      ord tau, d): named 66, 83, 67, 66, 36; tie set 58, 63, 59, 58, 12; d = 4 set 50, 51, 51, 50, 4.  Scratch (twins35): deriv.py.
  (37) Taylor pieces of P in the mean.  [P] With b = w + bbar (sum w = 0, N odd) and H_k = Delta^[k] P along the diagonal, D0 P = 0
      forces every odd piece to vanish (Delta^[2m+1] = Delta^[1] Delta^[2m]): P(w + bbar) = sum_m bbar^(2m) H_2m(w), and with centred
      weights Lambda = sum_m bbar^(2m) D_zeta H_2m(w), bbar a unit.  [T] (Schwartz-Zippel over GF(2^31), N = 7, 9, 11) the pieces are
      universal e-polynomials of the centred points: H_(2N-4) = e3^2 (N = 1 mod 4), H_(2N-6) = e3 e5, H_(2N-8) = e7 e3 + e5^2 + e5 e3 e2 +
      e4 e3^2 = e3 X + e5^2 = sigma5 (+ e5^2 for N = 1 mod 4), X = e7 + e2 e5 + e3 e4, e3 = P3; for N = 7, H4 = e7 e3 e2 + e6 e3^2 + e5^2 e2
      + e5 e4 e3, H2 = e7^2 + e7 e4 e3 + e6 e5 e3, H0 = e7^2 e2 + e7 e6 e3.  [T] Termwise ord D_zeta H_2m >= ord sigma5 - 1 on 33 sets; on
      the 29 aligned ones the top term D_zeta(e3 e5) sits at exactly ord sigma5 - 1.  [D] R2 follows from the termwise bound, hardest
      case the Wronskian bound ord(e5 D_zeta e3 + e3 D_zeta e5) >= ord(e3 X + e5^2) - 1.  Scratch (twins35): htay.py, hid.py, h8id.py,
      e35.py, wgap.py.
  (38) The Wronskian by weight degree.  [T] (Schwartz-Zippel, N = 7, 9; exact on the sets) with power weights w^m on centred points:
      W1 = W2 = W4 = 0, W0 = e5 e2 + e4 e3, W3 = e7 e3 + e5^2, W6 = e3 W3, W5 = e7 e5 + e6 e3^2 + e5 e4 e3 (+ e9 e3 at N = 9); so sigma5 =
      W3 + e3 W0 (the w^3 weight gives the Hankel e3 e7 + e5^2).  [P] Interpolating the centred weights, zeta_j = sum_(m<N) a_m w_j^m,
      gives W_zeta = sum_m a_m W_m, and centring forces a0 = sum_(m>=1) a_m P_m (P1 = P2 = P4 = 0, P6 = P3^2): W_zeta = sum_m a_m U_m,
      U_m = W_m + P_m W0, U3 = sigma5, U6 = e3 sigma5; for N = 7, W_zeta = (a3 + a5 e2 + a6 e3) sigma5 + a5 (e7 P5 + e6 e3^2).  [T] ord a3
      = -1, ord a5 = -3, ord a6 in {-3, -1}, ord e2, e3 >= 4, ord(e7 P5 + e6 e3^2) >= ord sigma5 + 2 (33 sets): the N = 7 Wronskian bound
      follows from ord a3 = -1, ord a5, a6 >= -3 and that depth fact.  [D] The a_m follow the Taylor recursion of the weight's quadratic,
      c_n = (c_(n-1) + rho [n even] c_(n/2)^2)/bbar, rho = x/(1 + x).  Scratch (twins35): wpow.py, interp.py, interp2.py, interp3.py.
  (39) Why the w^3 coefficient carries exactly one tick.  [P] ord(Box_a + Box_b) = 2^(v2(a - b) - 1) >= 2 for a = b = 1 mod 4, so the
      centred points and 1 + bbar have order >= 2.  [P] The weight is a power series: F(z) = x z^2 + (1 + x)(bbar + w) z + 1 has F' = (1 + x) b
      of order 1 and F(x^-1) of order >= 3, so Hensel gives the root c0 = x^-1 mod pi^2, and c_n = (c_(n-1) + rho [n even] c_(n/2)^2)/bbar
      (rho = x/(1 + x)) gives ord c_n >= -(2^floor(log2 n) - 1), equality at n = 2^k, 2^k + 1; Z(w) converges for ord w >= 2 and Z(w_j) = z_j
      (both roots = x^-1 mod pi^2 are the same branch; the branches differ at order 1).  [P] Interpolation keeps orders: a_m = c_m + sum_(n>=N)
      c_n r_(n,m) with r_(n,m) homogeneous of degree n - m in the w_j; so ord a3 = -1 exactly for N >= 5, and ord a_m >= -(2^floor(log2 m) - 1)
      for all m < N when N = 7, 9 (the bound can fail for larger N, e.g. N = 15, m = 14).  [T] N = 9: U1 = U2 = U4 = 0, U3 = sigma5, U6 =
      e3 sigma5, W5, W7, W8 universal (Schwartz-Zippel, stable in N), P7 = X + e2^2 e3, U8 = W8; every a_m U_m >= ord sigma5 - 1 (m = 3
      attains it), U5 - sigma5 in {4, 8}, U7 - sigma5 = 8, U8 - sigma5 >= 16 on 10 sets.  [C] Depth family: ord U_m >= ord sigma5 +
      2^floor(log2 m) - 2 for odd m >= 5 and m = 2^k >= 8.  Scratch (twins35): interp9.py, wpow9.py.
  (40) R2 at N = 7 reduced to one moment inequality.  [T] (Schwartz-Zippel) For N = 7 every Taylor piece decomposes by weight
      degree, D_zeta H_k = sum_(n>=1) a_n U_n(H_k), U_n(H) = D_(w^n) H + P_n D_1 H, with U1 = U2 = 0 and every U_n(H_k) in the ideal
      (sigma5, Y, H2), Y = e7 P5 + e6 e3^2, H2 = e7^2 + e7 e4 e3 + e6 e5 e3 (explicit e-coefficients in the harness), and e3 H2 = e7 sigma5
      + e5 Y.  [P] given these, (39)'s a_n bounds and ord e_k >= 2k: every term bbar^k a_n U_n(H_k) has order >= ord sigma5 - 1 once ord Y,
      ord H2 >= ord sigma5 + 2 (binding: a3 sigma5, a5 Y in U5(H8), a5 H2 in U5(H6)); [T] ord e5 >= ord e3, ord e7 >= ord e3 + 2 on 33
      sets turn the Y fact into the H2 fact.  So R2 at N = 7 <== ord Y >= ord sigma5 + 2.  [T] In centred moments (N = 7, 9, 11):
      U5(top) = P3 P9 + P5 P7 + P3^4 = det[[P3, P5], [P7, P9 + P3^3]], U7(top) = P3 P11 + P5 P9; for N = 7, Y = U5 + e2 sigma5 (ord e2 >= 4),
      so the Y fact reads ord det[[P3, P5], [P7, P9 + P3^3]] >= ord det[[P3, P5], [P5, P7]] + 2.  Scratch (twins35): lower.py, uid.py,
      ured.py, uhank.py, h2fact.py.
  (41) The raised-minor family, stress-tested.  [T] (Schwartz-Zippel, N = 9, 11, 13) for the top piece e3 e5: U3 = P3 P7 + P5^2 = sigma5,
      U5 = P3 P9 + P5 P7 + P3^4, U7 = P3 P11 + P5 P9, U9 = P3 P13 + P5 P11 + P3^2 P5^2, U1 = U2 = U4 = 0, U6 = P3 U3, U8 = P3 U5 + P5 U3.
      [P] Pair forms sigma5 = sum_(a<b) (w_a w_b)^3 (w_a + w_b)^4, U5 = sum_(a<b) (w_a w_b)^3 (w_a + w_b)^6 + P3^4; even members follow from
      odd ones (U8 >= sigma5 + 6 from U5 >= sigma5 + 2, ord P3 >= 6, ord P5 >= 10).  [T] Stress test of ord Y >= ord sigma5 + 2 at N = 7
      on 9500 class sets (random, wide random, cherry-heavy, near-cubes, Galois orbit of {1,5,9,17,33,37,49} with dilations and lift
      bits): no violation, minimum gap 2 (about 1100 sets), the orbit always at 2; raised minors on 1500 sets with N = 7, 9, 11: U5 - sigma5
      >= 2 (tight), U7 - sigma5 >= 6, U9 - sigma5 >= 10 against the needs 2, 2, 6.  [T] N = 9 termwise: tight only at a3 sigma5 and a5 U5
      of the top piece; U3(H10) = U5(H12), U4(H10) = U6(H12); every other term has margin >= 6 on 12 sets (full ideal membership not
      computed).  [C] ord U_(2k+1)(top) >= ord sigma5 + 2^floor(log2(2k+1)) - 2 for all k, odd N; only U5 is tight.  Scratch (twins35):
      stress.py (logs stress2.log, stress3.log), rminors.py, topfam.py, shiftrel.py, lower9.py.
  (42) The raised minor over sigma5 is a mean of the Prony derivative.  [P] With f = T^3 + e2 T + P3 (e2 = P5/P3) and rho = f(w) (o026qr
      claim 12), sum rho^2 = (sum rho)^2 = 0 and rho^3 = w rho^2 f'(w) + P3 rho^2, so U5/sigma5 = sum w rho^2 f'(w) / sum w rho^2 with f'(T) =
      T^2 + e2 = (T + s)^2: the mean of a squared distance under the signed measure w rho^2; equivalently U5/sigma5 = <w^2>_(w rho^2) +
      <w^2>_(w^3), two mean-square positions (polynomial form: sum g^3 = sum w g^2 (P3 w^2 + P5), g = P3 f).  [T] Both means have order
      >= 2 pi-ticks on 300 sets, so R2 at N = 7 follows from ord P5 >= ord P3 + 2 and ord sum w^3 rho^2 >= ord sum w rho^2 + 2; at the tight
      sets (orbit, named, tie) the w rho^2 mean sits at exactly 2 and e2 at 4; equal means cancel (gaps 8, 16).  [T] 56 of 59 tight sets
      (1500 random) have residual levels 4 + 2 + 1 with the shallowest four on a 2-adic parallelogram (orbit: {0,4,8,12} + {1,9} + {2});
      the shape also occurs with larger gaps.  Scratch (twins35): resid.py, orbitres.py, eqshape.py.
  (43) The N = 7 S-fraction in closed form.  [P] Dictionary (o026qr claim 13, centred points): sigma1 = tau1 = 1, sigma3 = P3, tau3 = P5,
      sigma5 = P3 P7 + P5^2, tau5 = P5 (P9 + P3^3) + P7^2, sigma7 = V, tau7 = V e6; so g1 = P5/P3, g2 = sigma5/(P3 P5), g3 = P3 tau5/(sigma5 P5),
      g4 = V P5/(sigma5 tau5), g5 = e6 sigma5/tau5.  [P] Residue forms: with F = prod (T + w_a), sigma5/sigma7 = X = sum_i w_i/F'(w_i)^2 and
      tau5/sigma7 = e6 Y + 1/e7, Y = sum_i 1/(w_i F'(w_i)^2) (two-point complements, sum w^m/F'(w) = h_(m-6), sum 1/(w F'(w)) = 1/e7).
      [P] Ladder: g1 g2 = sigma5/sigma3^2, g2 g3 = tau5/tau3^2, g3 g4 = sigma3 sigma7/sigma5^2 = P3/(V X^2), g4 g5 = tau3 tau7/tau5^2.
      [T] On 401 sets every g_i >= 1, every rung >= 2, and tight coefficients come in adjacent pairs only (rungs (1,2) 24, (2,3) 17, (3,4)
      16, (4,5) 15); orbit g = (2, 11, 1, 1, 7).  [D] R2 at N = 7 is tight exactly when the rung (3,4) is: 2 ord X <= ord P3 - ord V - 2.
      Scratch (twins35): gstil.py, resform.py, ladder.py.
  (44) The residue mass X as a node sum.  [P] With lambda_i = 1/F'(w_i) (sum lambda = 0) and the 2-adic tree of the classes, each node
      represented by its least class (A the child holding it, B the other, delta = w_rep(B) + w_rep(A), ord delta = the node's chord),
      telescoping and additivity of squaring give X = sigma5/sigma7 = sum_(nodes) delta_nu Lambda(B_nu)^2, Lambda(B) = sum_(j in B) lambda_j:
      a dipole times a squared partial residue mass, the weighted form of Lemma 27.2's recursion.  [T] The leading node terms are always
      odd|odd splits; a unique minimal node gives ord X (263 of 302 sets); two tied minimal odd|odd nodes cancel (39 of 302), as in Lemma
      27.2's parallelogram exception (orbit: the quad's two cherries at -64 cancel, X = -50).  Not done: the closed order of Lambda(B) on
      the tree and the rung comparison with ord P3 - ord V.  Scratch (twins35): nodesum.py, nodepred.py.
  (45) The order of a partial residue mass.  [P] For a child B (m points) of a node nu (chord d_nu, sibling A with a points),
      Lambda(B) = G_B[w_B] is the divided difference of the outsider product G_B = prod_(i not in B) 1/(T + w_i); expanding at a centre c in B,
      Lambda(B) = G_B(c) sum_(n>=m-1) h_n(R) h_(n-m+1)(t_B), R_i = 1/(c + w_i).  [P] Isosceles orders (ord R_i >= -d_nu with equality exactly on
      the sibling, ord t >= 2 d_nu) make the n = m - 1 term lead with coefficient C(a + m - 2, m - 1): ord Lambda(B) >= -S_B - (m - 1) d_nu
      (S_B = sum of the chords from B to the outsiders), with equality when that binomial is odd; the node term of (44) then has order d_nu -
      2 S_B - 2 (m - 1) d_nu.  [T] Exact on all 742 C-odd nodes of 150 random sets; C-even nodes sit deeper.  [T] Rung (3,4): with ord X
      the unique minimal node term, the trivial bound ord P3 >= min triple energy gives the rung on 142 of 150 sets; the other 8 need
      sigma3's own cancellation.  Scratch (twins35): nodepred.py, rungtest.py.
  (46) The rung (3,4) as a variance on the 2-adic tree.  [P] Cauchy-Binet and additive squaring give sigma3/sigma7 = mu1 mu5 + mu3^2
      (mu_k = sum w^k lambda^2; the even moments vanish), so with rho_i = w_i lambda_i^2 / X (sum rho = 1) the ladder quantity is a
      variance: Q = sigma3 sigma7/sigma5^2 = P3/(V X^2) = <w^4> + <w^2>^2 = sum_(i<j) rho_i rho_j (w_i + w_j)^4 = sum_nu delta_nu^4 rho(B_nu)
      rho(B_nu^c), and the rung is ord Q >= 4.  [P] sigma3 on the tree: P3 = sum_nu delta_nu^2 W(B_nu), W(B) = W(B^c) the even one of the
      two sums (on the 8 sets of (45c) this form has no cancellation).  [P] Leading node terms of X are cherries (child minus parent is
      -(2n - 3)(d_child - d_parent) in (45b)); ord M(B_nu) >= t* + 2 - d_nu for every partial mass; an odd number of leading cherries gives
      ord Q >= 8.  [P] Two leading cherries with common ancestor of chord e: that node's term of Q has order exactly 4e - 2r (r = ord X - t*),
      so the rung there is the parallelogram tie rule r <= 2e - 2.  [C] Separation lemma: ord X <= ord M(B_nu) + 2 d_nu - 2 at every node;
      it implies the rung.  [T] Every Q node term >= 4 on 300 sets; r <= 2e - 2 on 127 ties (54 equalities); the symbolic tree check
      leaves 20 of 9842 labelled trees (shape 1 + (2 + (2 + 2))) to a three-term cancellation, where sampled lifts still give ord Q = 4;
      2500 sets: slack >= 4 always, the 97 tight sets all have two leading cherries (shapes (2+1)+4, 2+(1+4), 1+(3+3), 1+(2+(1+3))).
      Scratch (twins35): qnode.py, tie2.py, tierule.py, treecheck.py, exc8.py, p3node.py.
  (47) The tie rule by the derivative in u.  [P] Difference times sum: b_J + b_K = D_(K-J)(x) E(J+K), E(s) = D_(2s+1)(z)/D_1(z) a unit
      in u = x + 1/x (D_a + D_b = D_((a+b)/2) D_((a-b)/2)).  [P] On F2((u)) the odd part of f is x f', so ord f <= ord f' and squares
      die; below the bit-0 root dlog delta = dlog E(s) (s = the sum of the representative classes) and ord(dlog E(s) + dlog E(s')) =
      2^(v2(s-s')+1) - 2.  [P] Hence ord X <= t_c + ord (X/T_c)' with terms (t_mu - t_c) + 2^(v2(s_mu - s_c)+1) - 2: the separation
      lemma's 2d - 2 is the log-derivative gap of two dipoles split at chord d.  [P] Pair tie rule: a tied pair rises by at most 2e - 2
      (a tie with exactly one cherry next to kappa is impossible, so v2(s1 - s2) = b_e + 1); at a four-point kappa it rises by exactly e
      iff an even number of outsiders sit at chord e/2, and otherwise T1/T2 - 1 = psi^2 mod pi^(2e-1), [T] ord psi = e - 1.  [T] SL at
      kappa is closed by these criteria on 62 of 63 ties (600 sets); the 20 trees 1 + (2 + (2 + 2)) are closed by the derivative (least
      term the outer cherry, 16 + 6 = 22 = r, SL with equality at the chord-4 node).  [D] The sigma-profile route needs the same ties.
      Scratch (twins35): dcheck.py, dbound.py, dcover.py, dfam.py, tie3.py, oddx.py.
  (48) The exact pair-rise law at a four-point kappa.  [P] With Y_J = x^(-2J), b_J = (Y_J + x/Y_J)/(1 + x) (Joukowski) and psi = tau H;
      splitting each outsider's ratio into its Y-part and its Joukowski part, H = H_GP + (#outsiders) pi^(e/2-1) + O(pi^(e/2)) with
      H_GP = 1 + sum_o w^(M - n_o) mod w^M (w = 1 + x^2, M = e/4, n_o = d_o/2) by Frobenius.  So the pair rises by e (even number of
      outsiders at e/2), by 2e - 2 (odd, the far outsiders pairing up level by level) or by 2e - 2 d* (d* the largest far chord taken an
      odd number of times).  [X] (47e)'s "ord psi = e - 1" is not general (caterpillar 4+1+1+1, chords 2, 4, 8, e = 16: rise 24).
      [T] Exact on 127 four-point ties; with it SL at kappa is fixed by proved rules on every tie sampled (six-point kappa by (47c)).
      [X] A uniquely least derivative term is not general (24 of 63 ties tie at 2e - 2).  Open: the six-point pair law and a case-free
      reason one rule always applies.  Scratch (twins35): pairlaw.py, cater.py.
  (49) The tau-profile at m = 3 (o026qp claims 123-133).  [P] V(a,b,c) e2(a,b,c) = sigma (sigma a^3 + (sigma^2 + pi) a^2 + pi^2) is a cubic in
      the odd half's point, so the collapse of claim 127 survives up to sigma Q3(K0); with centring (w0 = s2) and recentring at c1:
      T_1 = Q5(K1 - c1) + s2 eta^4 + s2^4 eta + Q3(K0) s2^2 (Q5 = P5 + P1^5), the twin of S_1 = Q(c1) + s2 eta^2 + s2^2 eta, and T_2 = 0.
      Q3(K0) = sigma3(K0) is translation invariant and >= 6d deep, so the leading term is s2 eta^4.  [P] tau's single-cluster quantity Q5
      recentres like Q3: odd|odd gives ord Q5 >= ord P1 + 5 delta; even|even Q5 = Q5' + Q5'' + P1'' A (A^3 + P1''^3), A = P1' + c, so the
      law ord Q5 >= ord P1 + 3 delta is again exactly claim 132's k <= delta (the same Lucas-carry lemma), while tau at m = 3 needs only
      k <= 2 delta - 1: modulo that, ord T_1 = ord P1(K1) + 4d always, so tau has no one-tick excess at m = 3.  [T] 150 sets, 1,500
      clusters (718 even|even, k <= delta at all, 261 at equality 3 delta).  Scratch (twins35): tau3.py, tau5c.py.
  (50) The tau-profile gluing for every m.  [P] e_(m-1)(B) = e_(j-1)(B0) e_(m-j)(B1) + e_j(B0) e_(m-j-1)(B1); in global coordinates the
      odd half holds the centre and the even half sits at c1 (order d), so the leading part of the B1 factor is prod_b (c1 + y_b)^(j+1),
      j odd: a function of squares, whose y-weights are e_i(y)^2, never e_2(y).  By claim 139 the fold-critical e2 tie cannot reach the
      leading tau term: T_j ~ ttil_j(K0) c1^((j+1)(m-j)) sigma_(m-j)(K1), ttil the odd half's tau seen from the centre.  [T] All 1,452 inner
      sums (m = 3, 5, 7, 300 sets) are exact at this value; T_j = 0 for even j; tau_m is the least candidate when unique (866) and one tick
      deeper at each two-way tie (34).  [D] So tau's excess is the reverse of sigma's: none inside an inner sum, one tick only where two j
      tie.  Conditional on 139 and [C] a step law for ttil.  Scratch (twins35): tauglue.py, tauglue2.py, tauglue3.py.
  (51) tau's tie excess is d, and the m = 3 step law.  [P] tau_3(X) = n (P5 + P1^2 P3) for any n points, so tau_3 = P5 on centred sets and
      0 on even ones.  [P] Recentring P5 down the odd spine gives P5(K) = sum_nu [s_nu eta_nu^4 + s_nu^4 eta_nu + Q5(E_nu - c_nu)] exactly
      (s = sum of the even half's Box points, eta = sum over the odd half plus one even reference), the step law of ttil at m = 3; claim
      49's Q3(K0) s2^2 cancels against ttil_3(K0) = P5_own(K0) + s2^2 sigma3(K0).  [P] By claim 134 the E-part of s eta^4 is G_s eta^2.
      [T] Ties at m = 3 are between consecutive spine nodes and exceed by 2^b, the shallower chord, carried by the two E-parts; at the top
      split of tau_m every two-way tie exceeds by exactly d (48 ties, d = 1, 2, 4, 8): tau's law is (0, d) like claim 135, not sigma's
      (0, 2d - 1), and claim 50's one tick is d = 1.  [D] b Frobenius roots then the derivative lemma (47b).  The tie lemma is not
      proved.  Scratch (twins35): tauties.py, p5spine.py, spineid.py.
  (52) The tie lemma at m = 3, and Hankel forms.  [P] For two tied spine leads s eta^4 at nodes of bits b < b', claim 134 writes each
      E-part as x^(r_E) W_r^2 (alpha beta^2)^N (1 + O(eps^(4d-2))), N = 2^(b+1), W_r = Box_(4r+1), with W_r'/W_r of depth >= d; the N-th powers
      cancel to >= M + 2d and v2(r_E' - r_E) = b leaves exactly M + d: the tied pair exceeds by d for every residue r.  Deeper leads differ
      by multiples of 2d, s^4 eta and Q5 sit >= 2 d_nu deeper; [T] no shallower lead within d of a tie (126 ties, N <= 13), which closes the
      m = 3 tie lemma: excess 0 at a unique minimum, d at a two-way tie.  [P] tau_m = sqrt det[P_(c_i + c_k)], c = (0, 2, ..., m), and sigma_m =
      sqrt det[P_(i+k)] (Cauchy-Binet): tau_3 = P5, tau_5 = P5 P9 + P7^2 + P3^3 P5, so tau_5's spine is a polarisation with cross terms, not a
      telescope.  Scratch (twins35): zties.py, leadgap.py, hankt.py, tau5fit.py.
  (53) The fold of the Hankel matrix is rho.  [P] For centred points (N odd) z f'/f = N + M in characteristic 2, so 1/M(t) = 1 + t rho(t^2)
      with rho = F_o/F_e (claim 13 of o026qr) and M + M^2 = O, the odd part: the moment series is the trace 1 + O + O^2 + O^4 + ...  The
      parity blocks of H_m are Frob(H_a), Frob(H^(1)_b) and odd moments, but Frob(H_a) is singular for even a (sigma_even = 0), so the
      block Schur complement does not close; the closed form is rho.  [P] Hurwitz minors of f are staircase Schur functions; [T]
      Delta_(2k)(f) = sigma_(2k+1) for k <= 3 (Orlando's formula at 2k + 1 = N), and by the Hurwitz-Markov correspondence this is
      H_k^(0)(rho) = sigma_(2k+1), now [T] to k = 5.  Open: the staircase identity for all k, tau, and the Stieltjes increments through the
      fold.  Scratch (twins35): foldhank.py, sig7fit.py, foldseries.py, foldseries2.py, schurtest.py, hurwitz.py.
  (54) Committee sums mod 2 are monomial functions; the carry law.  [P] Over F2 a Vandermonde is a permanent, so for any N points
      sigma_m = (N - m + 1) m_(m-1, ..., 1) and tau_m = (N - m + 1) m_(m, ..., 2) mod 2 (sigma = tau = 0 when m, N differ in parity).  [P] A Schur
      P-function of a strict partition reduces termwise to m_lambda mod 2; with P_delta = s_delta (Macdonald III.8 Ex. 3) the staircase Schur
      function, i.e. the Hurwitz minor Delta_(2k)(f), equals sigma_(2k+1) for odd N and every k, so o026qr claim 13's H^(0) identity holds
      for all k (via Hurwitz-Markov).  tau is P_(2k+1, ..., 2) mod 2, not a Schur function.  [X] Claim 52b's shallow-lead gap is false:
      J = (1, 65, 4, 20, 36, 52, 0, 32, 8) has leads 68, 64, 64 (bits 0, 2, 3) and ord tau_3 = 69.  [P] The carry law replaces it: a tied pair
      merges at lead + shallower chord, attached to the shallower node, and repeats (52a's computation applies to merged terms; the
      excesses halve).  [T] Exact on 6,002 sets (331 with merges).  [P] In the class indicator g = sum x^j, eps^n P_n(w) is a polynomial in
      x, g(x^k), ghat(x^k), so sigma_m^2 = det[P_(i+j)] is a Hankel determinant in them; at m = 3, eps^3 sigma3 = x F^2 + x^2 Fhat^2 with
      F = x(g(x^3) + g^3) + ghat(1 + g ghat), the fold polynomial.  Scratch (twins35): stair.py, leadgap2.py, leadsearch.py, counter.py,
      carry.py, foldF.py.
  (55) The coproduct of committee sums.  [P] Injection sums satisfy I_E(X) = sum over partial matchings of E of prod p_(pair sums)
      prod p_(singles) mod 2 (Moebius over set partitions), so sigma_m = I_{0..m-1} and tau_m = I_{0,2..m} are matching polynomials in power
      sums.  [P] Splitting injections, S_j = sum_(|S| = j) I_S(K0) I_(E-S)(K1) exactly; seen from the centre (held by the odd, near half) the
      tropical term is S* = the lowest exponents on the near half, sigma_j(near) times F_j(far) = sum V(B) prod w^j, the cross term j(m-j) d
      being the exponent shift.  [P] F_j's e_2 weight has coefficient j^2 = 1 for sigma (the fold-critical tie sits inside the far factor),
      while tau's far factor F_(j+1) is a function of squares (no e_2, no inner excess).  [T] At an excess S* itself is 2d - 1 deeper and no
      term is at the tropical value (400 inner sums).  [X] o026qp claim 139 fails on the cluster {0, 4, 6, 8, 12}: ord W_(2) = ord sigma3 + 1
      < ord sigma3 + delta at m = 3.  Scratch (twins35): coprod.py, coprod2.py, negcase.py, law139.py.
  (56) The corrected weighted law and the pairing.  [T] Claim 139 fails only on odd clusters (bare e2, h2 weights; singleton-topped
      shapes, cost exactly 1 instead of delta); on centred odd clusters at m = 3 that cost is ord g1, so "cost >= delta" would be a scaled
      Stieltjes property and fails.  [P] The pairing is binomial: the cross product of an inner sum is prod_b E_x(c + y_b), whose leading near
      weights are the coefficients of E(t)^n, n even, i.e. Frobenius powers Q_k(e)^(2^v) only; bare weights come with squared far chords.
      The two below-tropical terms of (55e) carry h2 and e2 and combine to e1^2.  [T] Even clusters obey claim 139 as stated; odd clusters
      obey it for Frobenius-square weights (e1^2, e1^4, e2^2, (e2 + e1^2)^2, e3^2).  [D] This gives claim 15's lower bound at leading far
      order; subleading orders and a proof of the corrected law remain.  Scratch (twins35): law139b.py, refdep.py, law2tab.py, lawsq.py.
  (57) The node inequality for one even cluster seen from a point.  [P] U5 = F3 F9 + F5 F7 + F3^4 = sum_(|B|=5) V(B) e2(B) on centred
      points (matching formula).  [P] For Y = {s} + K1 (K1 even) and z = K1 - s: sigma5(Y) = sum_(|B|=4) V(B) e4(z), U5(Y) = sum V(B) e4(z) e2(z),
      and in K1's own weighted sums U5(Y) = c'^5 W_e1 + c'^4 W_h2 + c'^2 (W_(e2^2) + W_(e1 e3)) + c' (W_(e2 e3) + W_(e1 e4)) + W_(e2 e4).
      [P given claim 139 on even clusters] U5(Y) >= ord sigma4(K1) + 6d and sigma5(Y) = ord sigma4(K1) + 4d off fold-critical K1: gap >= 2d.
      [T] At fold-critical K1, sigma5 is 2d - 1 deeper and the gap is exactly 1.  [X] o026qp 171's node inequality (>= d) fails at d >= 2:
      J = (1, 65, 25, 97, 57, 89, 61), one spine node, d = 4, gap 1 (claim 40's target still holds).  [T] Claim 139 holds on 300 even
      clusters; not proved.  Scratch (twins35): nodealg.py, u5w.py, ynode.py, even139.py.
Scratch runs (jetL; not repeated here): cubeorb.py (level 64, one class set per Galois orbit k -> a k, a = 1 mod 4, every lift: N = 11, 273
orbits, maximum 184, two orbits above 112; N = 13, 35 orbits, maximum 176, one orbit above 112; no vanishing; the alignment law on every
orbit and lift), cubes.py (near-cubes: at 64 every orbit with every lift for N = 7, 9; at 128 N = 7 (81 orbits, every lift), 9 (243), 15 (31),
17 (31), 31 (1) on sampled lifts), umeasure.py / umeasure128.py (all odd-N shapes at 64, all nine- and eleven-point shapes and the 232 shapes
with B >= 212 at 128, sampled), dlib.py (affine descent over the lift cube using claim 4: reproduces 112 / 184 / 176 at 64 and finds 344 at 128).
Claim 29 scratch (twins35): census29.py / cen2.py (230 random seven-point sets: least family unique except 3 two-way ties; every
size-2 least family and every tie a cherry swap), odd29.py (14 odd-weight sets), tie29.py (8 two-way ties), swaplaw.py (40 + 10
deciding pairs at N = 7, 9; at N = 9 two more are single-point moves, |U| = 4), dmove.py (124 random double moves), madic.py.
Runtime: about 2.6 minutes (158 s measured).  The prize is not proved.
"""
import itertools
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026lz_nine_points_and_seed_step import excess, v2  # noqa: E402

_C = {}


def cyc(n):
    if n not in _C:
        _C[n] = Cyc(n)
    return _C[n]


def emin(n, ks):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))


def rot(n, a, e):
    """a * x^e in Z[x]/(x^n + 1), x = zeta_2n"""
    e %= 2 * n
    s = 1
    if e >= n:
        e, s = e - n, -1
    return [-s * a[i - e + n] for i in range(e)] + [s * a[i - e] for i in range(e, n)]


def smul(n, a, terms):
    r = [0] * n
    for c, e in terms:
        r = [p + c * q for p, q in zip(r, rot(n, a, e))]
    return r


def S1(n, ks):
    """sum over 5-subsets (index order) of det[eta_b^c], c = 0..4, = Vand(eta_S): column DP, the sign counts inversions"""
    F = {0: cyc(n).mono(0)}
    for k in ks:
        G = dict(F)
        for S, val in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                p = smul(n, val, [(sign * comb(c, m), k * (c - 2 * m)) for m in range(c + 1)])
                T = S | 1 << c
                G[T] = [a + b for a, b in zip(G[T], p)] if T in G else p
        F = G
    return F[31]


def P1(n, ks):
    r = [0] * n
    for B in itertools.combinations(ks, 5):
        t = cyc(n).mono(0)
        for a, b in itertools.combinations(B, 2):
            t = smul(n, t, [(1, a), (1, -a), (1, b), (1, -b)])
        r = [p + q for p, q in zip(r, t)]
    return r


def schur4321(n, ks):
    C = cyc(n)
    h = [C.mono(0)] + [[0] * n for _ in range(7)]
    for k in ks:
        for d in range(1, 8):
            h[d] = [p + q for p, q in zip(h[d], smul(n, h[d - 1], [(1, k), (1, -k)]))]
    lam = (4, 3, 2, 1)
    H = lambda m: h[m] if 0 <= m <= 7 else [0] * n
    M = [[H(lam[i] - i + j) for j in range(4)] for i in range(4)]
    r = [0] * n
    for p in itertools.permutations(range(4)):
        sg = (-1) ** sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b])
        t = C.mono(0)
        for i in range(4):
            t = C.mul(t, M[i][p[i]])
        r = [a + sg * b for a, b in zip(r, t)]
    return r


def depth(n, el, E):
    return cyc(n).val(el) - 20 - E


def skeleton(n, ks):
    return depth(n, S1(n, ks), emin(n, ks))


# ---- the proved bound B (j-coordinates, T-units times 4) ----
def jchord(a, b):
    return 1 << v2(abs(a - b))


def trie(J):
    def rec(S, pos):
        if len(S) == 1:
            return ("L",)
        d = pos
        while len(set((j >> d) & 1 for j in S)) == 1:
            d += 1
        return (d, rec([j for j in S if not (j >> d) & 1], d + 1), rec([j for j in S if (j >> d) & 1], d + 1))
    return rec(sorted(J), 0)


def W_even(J):
    def rec(t):
        if t[0] == "L":
            return set()
        EA, EB = rec(t[1]), rec(t[2])
        return EA | EB | {1 << t[0]} | {w + (1 << t[0]) for w in EA & EB}
    return max(rec(trie(J)))


def Bbound(js):
    part = {}
    for p in js:
        best = max(jchord(p, z) for z in js if z != p)
        near = [z for z in js if z != p and jchord(p, z) == best]
        if len(near) == 1:
            q = near[0]
            b2 = max(jchord(q, z) for z in js if z != q)
            if b2 == best and [z for z in js if z != q and jchord(q, z) == b2] == [p]:
                part[p] = q
    e_min = e_C = 10 ** 9
    for B in itertools.combinations(js, 5):
        e = sum(jchord(a, c) for a, c in itertools.combinations(B, 2))
        e_min = min(e_min, e)
        if not [x for x in B if x in part and part[x] not in B]:
            e_C = min(e_C, e)
    return 4 * (e_C - e_min + W_even(js) - 1)


def classes(n, ks):
    return tuple(sorted(((k % n) - 1) // 4 for k in ks))


def pairs(n, js):
    return sum(1 for j in js if j < n // 8 and j + n // 8 in js)


def core2(n, ks):
    assert len(ks) % 2 == 1 and all(k % 4 == 1 for k in ks) and len({k % n for k in ks}) == len(ks), ks


def lifted(n, cls, L):
    return [c + n * ((L >> i) & 1) for i, c in enumerate(cls)]


def affine(S):
    S = sorted(S)
    a, basis = S[0], []
    for s in S[1:]:
        r = s ^ a
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(S) == 2 ** len(basis), len(basis)


ROWS = [
    (64, [1, 9, 17, 49, 69, 97, 101], 112, 44, 60, 3),
    (64, [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], 184, 44, 60, 4),
    (64, [1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57], 176, 68, 92, 6),
    (128, [129, 5, 9, 13, 145, 25, 29, 33, 165, 41, 173, 49, 185, 61, 193, 69, 201, 205, 81, 89, 225, 229, 105, 237, 241, 249, 253], 344, 196, 220, 13),
]

if __name__ == "__main__":
    t0 = time.time()

    # (1) named rows
    for n, ks, ex, sk, B, pr in ROWS:
        core2(n, ks)
        js = classes(n, ks)
        assert excess(cyc(n), ks) == ex and skeleton(n, ks) == sk and Bbound(js) == B and pairs(n, js) == pr, (n, ks)
        assert sk <= B
        pre = [k % (2 * n) for k in ks]  # the level-2n preimage (k read mod 4n) is pair-free: the row is a seed at its birth level
        assert pairs(2 * n, classes(2 * n, pre)) == 0 and len({k % (2 * n) for k in pre}) == len(ks)
    assert ROWS[2][4] == 2 * 64 - 36 and ROWS[3][4] == 2 * 128 - 36
    print(f"(1) named rows: excess 112 / 184 / 176 at 64 and 344 at 128; skeleton 44 / 44 / 68 / 196; u 68 / 140 / 108 / 148 [{time.time() - t0:.0f} s]")

    # (2) the alignment law across N, and the complement lemma
    rnd = random.Random(26)
    seen = {0: 0, 4: 0}
    upos = 0
    for n, N, ncls, nl in ((64, 7, 40, 3), (64, 9, 30, 3), (64, 11, 30, 3), (64, 13, 20, 3), (128, 9, 16, 2), (128, 11, 12, 2)):
        for _ in range(ncls):
            js = sorted(rnd.sample(range(n // 4), N))
            cls = [1 + 4 * j for j in js]
            B = Bbound(tuple(js))
            for _ in range(nl):
                ks = lifted(n, cls, rnd.randrange(1 << N))
                ex, sk = excess(cyc(n), ks), skeleton(n, ks)
                u = ex - sk
                assert ex is not None and ex % 8 == 0 and sk % 8 in (0, 4) and u >= 0 and sk <= B, (ks, ex, sk, B)
                seen[sk % 8] += 1
                if sk % 8 == 0:
                    assert u == 0, (ks, ex, sk)
                else:
                    assert u % 8 == 4 and sk <= B - 16, (ks, ex, sk, B)
                    upos += 1
    assert seen[0] > 100 and seen[4] >= 10 and upos == seen[4], seen
    print(f"(2) alignment law: {seen[0]} aligned (u = 0), {seen[4]} half-byte (u = 4 mod 8, skeleton <= B - 16) [{time.time() - t0:.0f} s]")

    # (3) near-cubes: u = 0
    def canon(n, js):
        return min(tuple(sorted(((a * (1 + 4 * j)) % n - 1) // 4 for j in js)) for a in range(1, n, 4))

    def near_cubes(n, m, plus):
        D = (n // 4).bit_length() - 1
        out = set()
        for dims in itertools.combinations(range(D), m):
            fixed = [d for d in range(D) if d not in dims]
            for fv in range(1 << len(fixed)):
                c = sum(((fv >> i) & 1) << d for i, d in enumerate(fixed))
                cube = {c + sum(((e >> i) & 1) << d for i, d in enumerate(dims)) for e in range(1 << m)}
                for p in range(n // 4):
                    if plus and p not in cube:
                        out.add(canon(n, cube | {p}))
                    if not plus and p in cube:
                        out.add(canon(n, cube - {p}))
        return sorted(out)

    rnd = random.Random(3)
    tests = [(64, js, 4) for js in near_cubes(64, 3, False) + near_cubes(64, 3, True) + near_cubes(64, 4, False)]
    assert len(tests) == 31
    tests += [(128, js, 1) for js in rnd.sample(near_cubes(128, 3, True), 12)]
    tests += [(128, (0, 1, 4, 8, 9, 16, 17, 24, 25), 2), (128, (0, 1, 2, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29), 1),
              (128, tuple(range(31)), 1)]
    best = {}
    for n, js, nl in tests:
        cls = [1 + 4 * j for j in js]
        for t in range(nl):
            ks = lifted(n, cls, rnd.randrange(1 << len(js)) if t else 0)
            ex, sk = excess(cyc(n), ks), skeleton(n, ks)
            assert sk % 8 == 0 and ex == sk, (n, js, ex, sk)
            best[(n, len(js))] = max(best.get((n, len(js)), 0), sk)
    assert best[(64, 9)] == 72 and best[(128, 9)] == 152 and best[(128, 17)] == 200 and best[(128, 31)] == 208
    print(f"(3) near-cubes: u = 0 on {len(tests)} class sets; nine-point maxima 72 (64) and 152 (128) are cubes plus a point [{time.time() - t0:.0f} s]")

    # (4) the lift flag law
    for ks, vals, dims in (([1, 9, 17, 49, 69, 97, 101], [48, 80, 96, 104, 112], [7, 6, 5, 4, 3]),
                           ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], [48, 72, 80, 96, 104, 112, 120, 128, 136, 144, 184],
                            [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1])):
        n = 64
        cls = [k % n for k in ks]
        E = {L: excess(cyc(n), lifted(n, cls, L)) for L in range(1 << len(cls))}
        got_v = sorted(set(E.values()))
        got_d = []
        for e in got_v:
            ok, d = affine([L for L in E if E[L] >= e])
            assert ok, (ks, e)
            got_d.append(d)
        assert got_v == vals and got_d == dims, (got_v, got_d)
    print(f"(4) flag law: superlevel sets affine, 48..112 on dims 7..3 and 48..184 on dims 11..1 [{time.time() - t0:.0f} s]")

    # (5) [X] the characteristic-0 lifts of sigma_5 do not see u
    n = 64
    cls = [1, 9, 17, 49, 5, 33, 37]
    exs = set()
    for L in range(1 << 7):
        ks = lifted(n, cls, L)
        E = emin(n, ks)
        exs.add(excess(cyc(n), ks))
        assert depth(n, S1(n, ks), E) == 44 and depth(n, schur4321(n, ks), E) == 44, ks
        if L % 16 == 0:
            assert depth(n, P1(n, ks), E) == 44, ks
    assert exs == {48, 80, 96, 104, 112}
    cls = [1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57]
    lev = {}
    for L in range(1 << 11):
        lev.setdefault(excess(cyc(n), lifted(n, cls, L)), L)
    for ex, L in lev.items():
        ks = lifted(n, cls, L)
        E = emin(n, ks)
        assert depth(n, S1(n, ks), E) == 44 and depth(n, schur4321(n, ks), E) == 44 and depth(n, P1(n, ks), E) == 44, (ks, ex)
    assert sorted(lev) == [48, 72, 80, 96, 104, 112, 120, 128, 136, 144, 184]
    print(f"(5) [X] Euler: S1, P1, s4321 at depth floor + 44 on every lift; excess 48..112 and 48..184 [{time.time() - t0:.0f} s]")

    # (6) [X] the 2n - 16 target and u <= n + 4 for N >= 11
    for n, ks, ex, sk, B, pr in ROWS[1:]:
        assert ex > 2 * n - 16 and ex - sk > n + 4
    assert ROWS[1][3] <= 64 - 20  # (S) holds at (64, 11); the failure is in u
    print(f"(6) [X] excess <= 2n - 16 and u <= n + 4 fail at (64, 11), (64, 13), (128, 27) [{time.time() - t0:.0f} s]")

    # (7) the birth bound data
    assert ROWS[1][2] == 2 * 64 + 56 and ROWS[3][2] == 2 * 128 + 88 and all(r[5] >= 2 for r in ROWS)
    print(f"(7) seeds at birth level: B(64) >= 184 = 2n + 56, B(128) >= 344 = 2n + 88; (U_lin) is [C] [{time.time() - t0:.0f} s]")

    # ---- (8)-(10): the quarter-turn channels of S1, the alignment law mod 8, the first flag step, and the lift function ----
    def galois(n, el, a):
        """x -> x^a on Z[x]/(x^n + 1)"""
        r = [0] * n
        for i, c in enumerate(el):
            if c:
                r = [p + c * q for p, q in zip(r, cyc(n).mono(i * a))]
        return r

    def channels(n, ks):
        """(v(S1), v(G), E_min, v(A), v(B)): S1 = A + B, A fixed and B negated by the quarter turn sigma: x -> x^(1 + n/2)"""
        C = cyc(n)
        s = S1(n, ks)
        sg = galois(n, s, 1 + n // 2)
        return (C.val(s), C.val(C.G(ks)), emin(n, ks), C.val([p + q for p, q in zip(s, sg)]) - n,
                C.val([p - q for p, q in zip(s, sg)]) - n)

    # (8a) [P] the channel lemma.  S1 is fixed by x -> -x and by conjugation, so it lies in L+ (the real subfield of Q(zeta_n)), on which
    # sigma is an involution; L+ is totally ramified of degree 8 over the fixed field F of sigma, so sigma-even elements have v = 0 mod 8,
    # and sigma-odd ones v = 4 mod 8 (their ratios lie in F, and theta = x^2k + x^-2k is sigma-odd of depth 4).
    for n in (32, 64, 128):
        C = cyc(n)
        for k in (1, 5, 9, 13):
            th = C.add(C.mono(2 * k), C.mono(-2 * k))
            assert galois(n, th, 1 + n // 2) == C.scal(-1, th) and C.val(th) == 4
    rnd = random.Random(8)
    stat = {"aligned": 0, "half": 0}
    for n, N, reps in ((32, 5, 20), (64, 5, 20), (64, 7, 60), (64, 9, 40), (128, 7, 12)):
        for _ in range(reps):
            js = sorted(rnd.sample(range(n // 4), N))
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in js]
            s = S1(n, ks)
            assert galois(n, s, 1 + n) == s and galois(n, s, -1) == s, ks       # x -> -x and conjugation fix S1
            vS, vG, E, vA, vB = channels(n, ks)
            assert vA % 8 == 0 and vB % 8 == 4 and vS == min(vA, vB), (ks, vA, vB, vS)   # (8a) [P] channels on two rungs, no cancellation
            sk, u = vS - 20 - E, vG - (4 * N + n + E) - (vS - 20 - E)
            assert E % 8 == 0 and vG % 8 == 4                                    # [P] energies 0 mod 8; v(G) = 4 mod 8 (framework section 66)
            assert (u - sk) % 8 == 0                                              # (8b) [P] u = skeleton mod 8
            if N == 5:
                assert sk == 0 and vB == vS and u == 0                            # (8a) one Vandermonde: depth 20 + E = 4 mod 8, odd channel leads
            aligned = vB < vA
            assert aligned == (sk % 8 == 0)                                       # (8b) [P] aligned <=> the sigma-odd channel leads
            assert (u == 0) if aligned else (u % 8 == 4 and u >= 4)              # (8c) [T] the rest of the alignment law
            if not aligned:
                assert (u == 4) == (vB == vS + 4) and (u >= 12) == (vB >= vS + 12), (ks, u, vB - vS)   # (9) [T] the first flag step
            stat["aligned" if aligned else "half"] += 1
    assert stat["aligned"] >= 100 and stat["half"] >= 5, stat
    print(f"(8) channels: {stat['aligned']} aligned, {stat['half']} half-byte; v(A) = 0, v(B) = 4 mod 8, u = skeleton mod 8 [{time.time() - t0:.0f} s]")

    # (9) [T] the first flag step over the lifts of the named class sets: u = 4 exactly where S1's sigma-odd channel is half a byte below
    # S1; beyond it the channel gap is fixed (28 and 12) while u keeps climbing, so later steps are not read from S1.
    n = 64
    for cls, gap in (([1, 9, 17, 49, 5, 33, 37], 28), ([1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57], 12)):
        seen = set()
        for L in range(0, 1 << len(cls), 1 if len(cls) == 7 else 9):
            ks = lifted(n, cls, L)
            vS, vG, E, vA, vB = channels(n, ks)
            u = vG - (4 * len(cls) + n + E) - (vS - 20 - E)
            assert vS - 20 - E == 44 and ((u == 4) == (vB - vS == 4)) and (u == 4 or vB - vS == gap), (L, u, vB - vS)
            seen.add(u)
        assert 4 in seen and max(seen) >= 60, seen
    print(f"(9) first flag step = the sigma-odd channel of S1 on both named class sets [{time.time() - t0:.0f} s]")

    # (10) [X] the lift function is not quadratic: over all lifts the excess is a staircase of nested linear conditions, whose byte bit
    # has F2-degree equal to the number of steps, and third differences do not vanish.  [P] given the flag law, steps <= N - 1: the all-ones
    # lift (x -> -x on every point) fixes G, since G is even (framework section 67).
    rnd = random.Random(10)
    for ks, steps, top in (([1, 9, 17, 49, 69, 97, 101], 4, 3), ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], 10, 1)):
        cls = [k % n for k in ks]
        N = len(cls)
        Ex = [excess(cyc(n), lifted(n, cls, L)) for L in range(1 << N)]
        full = (1 << N) - 1
        stab = [a for a in range(1 << N) if all(Ex[L ^ a] == Ex[L] for L in range(1 << N))]
        assert full in stab and len(stab) == 1 << top and len(set(Ex)) - 1 == steps == N - top, (len(stab), len(set(Ex)))
        g = [(e // 8) % 2 for e in Ex]
        for i in range(N):
            for L in range(1 << N):
                if L >> i & 1:
                    g[L] ^= g[L ^ (1 << i)]
        assert max(bin(L).count("1") for L in range(1 << N) if g[L]) == steps
        nz = 0
        for _ in range(400):
            L, a, b, c = (rnd.randrange(1 << N) for _ in range(4))
            nz += sum((-1) ** bin(m).count("1") * Ex[L ^ (a if m & 1 else 0) ^ (b if m & 2 else 0) ^ (c if m & 4 else 0)] for m in range(8)) != 0
        assert nz > 150, nz
    print(f"(10) [X] not a quadratic form: byte-bit degree 4 and 10 = number of steps; stabiliser dims 3 and 1, all-ones lift inside [{time.time() - t0:.0f} s]")

    # ---- (11)-(12): the five-point units on the two channels, and where they put the excess ----
    from fractions import Fraction
    from math import gcd

    def qsolve(n, a, b):
        """y with a * y = b in Q[x]/(x^n + 1), exact"""
        cols = [cyc(n).mul(a, cyc(n).mono(j)) for j in range(n)]
        A = [[Fraction(cols[j][i]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
        for c in range(n):
            p = next(r for r in range(c, n) if A[r][c] != 0)
            A[c], A[p] = A[p], A[c]
            A[c] = [x / A[c][c] for x in A[c]]
            for r in range(n):
                if r != c and A[r][c] != 0:
                    f = A[r][c]
                    A[r] = [x - f * y for x, y in zip(A[r], A[c])]
        return [A[i][n] for i in range(n)]

    def qval(n, y):
        d = 1
        for q in y:
            d = d * q.denominator // gcd(d, q.denominator)
        vz = cyc(n).val([int(q * d) for q in y])
        return None if vz is None else vz - n * v2(d) if d > 1 else vz

    def qmul(n, a, b):
        r = [Fraction(0)] * n
        for i, x in enumerate(a):
            if x:
                r = [p + x * q for p, q in zip(r, cyc(n).mul(cyc(n).mono(i), b))]
        return r

    def units(n, ks):
        """lambda_S = T_S / Vand(eta_S) with T_S = G_5(S) prod_(k not in S) w_k, w_k = x_k^-2 - x_k^2 (framework section 58)"""
        C = cyc(n)
        out = []
        for idx in itertools.combinations(range(len(ks)), 5):
            S = [ks[i] for i in idx]
            T = C.G(S)
            for k in ks:
                if k not in S:
                    T = C.mul(T, C.sub(C.mono(-2 * k), C.mono(2 * k)))
            V = C.mono(0)
            eta = [C.add(C.mono(k), C.mono(-k)) for k in S]
            for i, j in itertools.combinations(range(5), 2):
                V = C.mul(V, C.sub(eta[j], eta[i]))
            out.append((T, V, qsolve(n, V, T)))
        return out

    def fix(n, el, a):
        return galois(n, el, a) == el

    rnd = random.Random(11)
    tests = [(32, [1 + 4 * j + 32 * rnd.randrange(2) for j in sorted(rnd.sample(range(8), 7))]) for _ in range(6)]
    tests += [(64, [9, 21, 25, 41, 45, 53, 57]), (64, [1, 9, 17, 49, 69, 97, 101])]
    rows = []
    for n, ks in tests:
        C = cyc(n)
        N = len(ks)
        G = C.G(ks)
        s = S1(n, ks)
        E = emin(n, ks)
        UU = units(n, ks)
        h = Fraction(1, 2)
        # (11a) [P] G, every T_S and every Vand lie in L+ (real: eta and i xi are real; even: G is even, section 67; W_S has N - 5 factors)
        assert fix(n, G, -1) and fix(n, G, 1 + n)
        for T, V, lam in UU:
            assert fix(n, T, -1) and fix(n, T, 1 + n) and fix(n, V, -1) and fix(n, V, 1 + n)
        # (11b) [P] given the five-point lemma: v(lambda_S) = 4N + n - 20 = 0 mod 8, so lambda_S leads on the even line; its odd part is
        # >= 4 deeper (4 mod 8), and two units differ on the even line by >= 8 (F2 residue field, F-valuations step by 8).
        parts = []
        for T, V, lam in UU:
            sl = galois(n, lam, 1 + n // 2)
            ev, od = [h * (a + b) for a, b in zip(lam, sl)], [h * (a - b) for a, b in zip(lam, sl)]
            parts.append((ev, od, V))
        c = parts[0][0]
        vc = qval(n, c)
        assert vc == 4 * N + n - 20 and vc % 8 == 0
        Xe, Xo = [Fraction(0)] * n, [Fraction(0)] * n
        for ev, od, V in parts:
            de = [a - b for a, b in zip(ev, c)]
            if any(de):
                assert qval(n, de) >= vc + 8 and (qval(n, de) - vc) % 8 == 0
            assert qval(n, od) >= vc + 4 and (qval(n, od) - vc) % 8 == 4
            Xe = [p + q for p, q in zip(Xe, qmul(n, de, V))]
            Xo = [p + q for p, q in zip(Xo, qmul(n, od, V))]
        # committee expansion: G = -sum_S T_S + (remainder beyond one turn below the floor)
        Ts = [0] * n
        for T, V, lam in UU:
            Ts = C.add(Ts, T)
        assert C.val(C.add(G, Ts)) >= 4 * N + n + E + n + 16
        vS = C.val(s)
        sk, u = vS - 20 - E, C.val(G) - (4 * N + n + E) - (vS - 20 - E)
        rel_e, rel_o = qval(n, Xe) - vc - vS, qval(n, Xo) - vc - vS
        assert rel_e >= 8                                                     # (12) [T] the even deviations cancel with S1, and more
        if sk % 8 == 0:
            assert u == 0 and rel_o >= 4                                      # (12) [T] aligned: the twisted units sit >= half a byte below c S1
        else:
            # (12) [P] by section 66: G cannot lead on the even line, so the even part of the twisted correction cancels c A(S1) exactly
            sg = galois(n, s, 1 + n // 2)
            cA = qmul(n, c, [h * (a + b) for a, b in zip(s, sg)])
            assert rel_o == 0 and u > 0 and qval(n, [a + b for a, b in zip(cA, Xo)]) > qval(n, cA)
        rows.append((n, sk, u, rel_e, rel_o))
    assert sum(1 for r in rows if r[1] % 8 == 0) >= 7 and rows[-1][1:3] == (44, 68), rows
    print(f"(11) units: lambda_S = c (1 + even byte + twisted half byte) on {len(rows)} sets; (12) twisted units >= +4 aligned, cancelling c A at 0 "
          f"half-byte [{time.time() - t0:.0f} s]")

    # ---- (13)-(14): the lower squeeze, attacked locally ----
    def vand_s(n, S):
        C = cyc(n)
        V = C.mono(0)
        eta = [C.add(C.mono(k), C.mono(-k)) for k in S]
        for i, j in itertools.combinations(range(5), 2):
            V = C.mul(V, C.sub(eta[j], eta[i]))
        return V

    def qratio(n, a, b):
        d = 1
        for q in list(a) + list(b):
            d = d * q.denominator // gcd(d, q.denominator)
        return qsolve(n, [int(x * d) for x in b], [int(x * d) for x in a])

    def dev1(n, r):
        """depth of r - 1 or r + 1 (the sign is invisible above one turn)"""
        return max(qval(n, [x - (s if i == 0 else 0) for i, x in enumerate(r)]) or 0 for s in (1, -1))

    # (13) [X] the unit is not a polynomial: G_5 is symmetric in its five points and does not vanish on a diagonal, while Vand(eta) is
    # alternating; lambda_S = (symmetric)/(alternating) has poles on the diagonals, so lambda_S - c is no Schur sum s_mu(eta_S).
    n = 32
    C = cyc(n)
    for S in ([1, 5, 9, 13, 1], [5, 17, 21, 29, 5], [9, 13, 25, 29, 13]):
        assert any(C.G(S))
    assert C.G([1, 5, 9, 13, 17]) == C.G([5, 1, 9, 13, 17]) and vand_s(n, [5, 1, 9, 13, 17]) == C.scal(-1, vand_s(n, [1, 5, 9, 13, 17]))
    # (13) [T] the unit moves no faster than the Vandermonde: for a single move p -> q of one committee point,
    # depth(lambda'/lambda -/+ 1) >= depth(V'/V -/+ 1).  [P] given it, a pair of committees differing by one move contributes to G
    # no shallower than c times its contribution to S1:  lambda V + lambda' V' = lambda (V + V') + (lambda' - lambda) V'.
    rnd = random.Random(13)
    eq = 0
    for _ in range(24):
        ks = [1 + 4 * j + n * rnd.randrange(2) for j in rnd.sample(range(8), 6)]
        S, S2 = ks[:5], ks[:4] + [ks[5]]
        V1, V2 = vand_s(n, S), vand_s(n, S2)
        l1, l2 = qsolve(n, V1, C.G(S)), qsolve(n, V2, C.G(S2))
        dv = dev1(n, qratio(n, [Fraction(x) for x in V2], [Fraction(x) for x in V1]))
        dl = dev1(n, qratio(n, l2, l1))
        assert dl >= dv, (S, S2, dl, dv)
        eq += dl == dv
        pairG, pairV = C.add(C.G(S), C.G(S2)), C.add(V1, V2)
        assert C.val(pairG) >= qval(n, l1) + C.val(pairV)
    # (14) [X] the squeeze is not local: a square of four committees (two independent moves) can be shallower in G than c times
    # its Vandermonde sum.  Named square at 32: base (25, 17, 9), moves 5 -> 45 and 61 -> 21: deficit 8.  The full seven-point
    # configuration on these points still has u >= 0, so a proof must use the whole committee sum (e.g. the Cauchy-Binet determinant
    # of section 87 or the Pell determinant of section 60), not tiers, pairs or squares.
    base = [25, 17, 9]
    Ss = [base + [5, 61], base + [45, 61], base + [5, 21], base + [45, 21]]
    GS, VS = [0] * n, [0] * n
    for S in Ss:
        GS, VS = C.add(GS, C.G(S)), C.add(VS, vand_s(n, S))
    c0 = qval(n, qsolve(n, vand_s(n, Ss[0]), C.G(Ss[0])))
    assert C.val(GS) - c0 - C.val(VS) == -8
    ks7 = [25, 17, 9, 5, 45, 61, 21]
    E = emin(n, ks7)
    u7 = C.val(C.G(ks7)) - (4 * 7 + n + E) - (C.val(S1(n, ks7)) - 20 - E)
    assert u7 >= 0
    print(f"(13) unit moves no faster than Vandermonde moves (24 single moves, {eq} equal); (14) [X] a square fails by 8, the full set has u = {u7} "
          f"[{time.time() - t0:.0f} s]")

    # ---- (15)-(16): the whole-sum route ----
    def det5(n, M):
        C = cyc(n)
        r = [0] * n
        for p in itertools.permutations(range(5)):
            sg = (-1) ** sum(1 for a in range(5) for b in range(a + 1, 5) if p[a] > p[b])
            t = C.mono(0)
            for i in range(5):
                t = C.mul(t, M[i][p[i]])
            r = [a + sg * b for a, b in zip(r, t)]
        return r

    def pw(n, a, e):
        r = cyc(n).mono(0)
        for _ in range(e):
            r = cyc(n).mul(r, a)
        return r

    def grams(n, ks):
        """D5 = det[sum_k eta^i xi^j] and the Toeplitz Gram det H = det[sum_k x_k^(i-j)]"""
        C = cyc(n)
        eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
        xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
        M = [[[0] * n for _ in range(5)] for _ in range(5)]
        H = [[[0] * n for _ in range(5)] for _ in range(5)]
        for i in range(5):
            for j in range(5):
                for k in range(len(ks)):
                    M[i][j] = C.add(M[i][j], C.mul(pw(n, eta[k], i), pw(n, xi[k], j)))
                    H[i][j] = C.add(H[i][j], C.mono(ks[k] * (i - j)))
        return det5(n, M), det5(n, H), eta, xi

    # (15) [P] Cauchy-Binet / Andreief: D5 = sum_S Vand(eta_S) Vand(xi_S) and det H = sum_S Vand(x_S) Vand(1/x_S) (kappa-norms);
    # Euler: Vand(eta_S) Vand(xi_S) = Vand(x_S)^2 prod_(i<j) (1 - x_i^-2 x_j^-2).  The Grams are sums of squares (depth 2E), the
    # certificate a sum of amplitudes (depth E + const): G is not a Gram.
    n = 32
    C = cyc(n)
    for ks in ([1, 5, 9, 17, 25, 33, 45], [41, 13, 49, 53, 25, 29, 61]):
        D5, H, eta, xi = grams(n, ks)
        sD, sH = [0] * n, [0] * n
        for idx in itertools.combinations(range(7), 5):
            S = [ks[i] for i in idx]
            ve, vx = C.mono(0), C.mono(0)
            vxp, vxm, eul = C.mono(0), C.mono(0), C.mono(0)
            for i, j in itertools.combinations(idx, 2):
                ve = C.mul(ve, C.sub(eta[j], eta[i]))
                vx = C.mul(vx, C.sub(xi[j], xi[i]))
                vxp = C.mul(vxp, C.sub(C.mono(ks[j]), C.mono(ks[i])))
                vxm = C.mul(vxm, C.sub(C.mono(-ks[j]), C.mono(-ks[i])))
                eul = C.mul(eul, C.sub(C.mono(0), C.mono(-2 * ks[i] - 2 * ks[j])))
            assert C.mul(ve, vx) == C.mul(C.mul(vxp, vxp), eul)
            sD, sH = C.add(sD, C.mul(ve, vx)), C.add(sH, C.mul(vxp, vxm))
        assert sD == D5 and sH == H
    # (15) [T] the Grams carry the skeleton: v(D5) / 2 = v(S1) always (so the squeeze of section 87 is u >= 0), and on aligned skeletons
    # v(det H) = 2 E_min + 2 skeleton; on half-byte skeletons det H is >= 8 deeper and moves with the lift.
    rnd = random.Random(15)
    cnt = {"al": 0, "half": 0}
    for n, reps in ((32, 10), (64, 14)):
        C = cyc(n)
        for _ in range(reps):
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in sorted(rnd.sample(range(n // 4), 7))]
            D5, H, _, _ = grams(n, ks)
            E = emin(n, ks)
            vS = C.val(S1(n, ks))
            sk = vS - 20 - E
            assert C.val(D5) == 2 * vS
            if sk % 8 == 0:
                assert C.val(H) == 2 * E + 2 * sk
                cnt["al"] += 1
            else:
                assert C.val(H) >= 2 * E + 2 * sk + 8
                cnt["half"] += 1
    # (16) [T] the committee terms are Plucker coordinates to three quarters of a turn: with p_ij = T_(complement of ij), every relation
    # p_ij p_kl - p_ik p_jl + p_il p_jk (exact for the Vandermondes V_S) holds for T_S to relative depth >= 3n/4.
    for n, ks in ((32, [1, 37, 9, 45, 17, 53, 61]), (32, [5, 9, 13, 49, 21, 25, 29])):
        C = cyc(n)
        V, T = {}, {}
        for idx in itertools.combinations(range(7), 5):
            S = [ks[i] for i in idx]
            V[idx] = vand_s(n, S)
            t = C.G(S)
            for k in ks:
                if k not in S:
                    t = C.mul(t, C.sub(C.mono(-2 * k), C.mono(2 * k)))
            T[idx] = t
        comp = lambda i, j: tuple(x for x in range(7) if x not in (i, j))
        worst = 10 ** 9
        for i, j, k, l in itertools.combinations(range(7), 4):
            for P, exact in ((V, True), (T, False)):
                t1, t2, t3 = (C.mul(P[comp(a, b)], P[comp(c_, d)]) for (a, b, c_, d) in ((i, j, k, l), (i, k, j, l), (i, l, j, k)))
                r = C.add(C.sub(t1, t2), t3)
                if exact:
                    assert not any(r)
                else:
                    worst = min(worst, C.val(r) - min(C.val(t1), C.val(t2), C.val(t3)) if any(r) else 10 ** 9)
        assert 3 * n // 4 <= worst < 10 ** 9, worst
    print(f"(15) Cauchy-Binet for D5 and det H exact; v(D5)/2 = v(S1) on {sum(cnt.values())} sets ({cnt['half']} half-byte); "
          f"(16) T_S Plucker to 3n/4 [{time.time() - t0:.0f} s]")

    # ---- (17): the approximate 5-plane ----
    # (17a) [P] no 5 x N matrix (N >= 7) has all maximal minors = +-1 mod pi: a three-term Plucker relation of G(2, N) evaluated on +-1
    # values is a sum of three units, a unit, never 0 mod pi.  So S1 = sum_S Vand(eta_S) is no Cauchy-Binet pairing of the Vandermonde
    # with any matrix, to any positive depth, and neither is G = -sum_S T_S: the 5-plane route cannot be linear.
    for signs in itertools.product((1, -1), repeat=3):
        assert (signs[0] - signs[1] + signs[2]) % 2 == 1
    # (17b) [P] Frobenius: G^2 - sum_S T_S^2 = (G + sum T_S)(G - sum T_S) + 2 sum_(S<S') T_S T_S', so its depth is >= n + 2 floor
    # (the remainder G + sum T_S is one turn below the floor); hence v(G) = v(sum_S T_S^2) / 2 whenever 2 excess < n.  [T] the equality
    # holds up to excess n/2 in the samples.
    rnd = random.Random(17)
    for n, reps in ((32, 4), (64, 5)):
        C = cyc(n)
        for _ in range(reps):
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in sorted(rnd.sample(range(n // 4), 7))]
            G = C.G(ks)
            E = emin(n, ks)
            floor = 4 * 7 + n + E
            Ts = []
            for idx in itertools.combinations(range(7), 5):
                S = [ks[i] for i in idx]
                t = C.G(S)
                for k in ks:
                    if k not in S:
                        t = C.mul(t, C.sub(C.mono(-2 * k), C.mono(2 * k)))
                Ts.append(t)
            sq, sm = [0] * n, [0] * n
            for t in Ts:
                sq, sm = C.add(sq, C.mul(t, t)), C.add(sm, t)
            assert C.val(C.sub(C.mul(G, G), sq)) >= n + 2 * floor and C.val(C.add(G, sm)) >= floor + n
            assert C.val(sq) == 2 * C.val(G)
    # (17c) [P] given (16): in the chart p_12 (G(5,7) as G(2,7) by complements) the 5-plane M with p^_ij = (p_1i p_2j - p_1j p_2i) / p_12
    # matches T_S to relative depth >= 3n/4, and sum_S Delta_S(M)^2 = det(M M^T) (Cauchy-Binet).  So for excess < 3n/8 the certificate's
    # depth is half the depth of the self-Gram of one 5-plane, and u >= 0 reads: det(M M^T) is no shallower than shift^2 times the
    # cross-Gram D5 = det(A B^T) of the cosine and sine planes, a 2-adic Cauchy-Schwarz.  [T] The certificate's plane is not the cosine
    # plane: lambda_S varies at relative depth 4 (claim 11), so M is not a left multiple of A.  Open.
    print(f"(17) no +-1 Plucker point (no linear Cauchy-Binet); G^2 = sum T_S^2 mod one turn on 9 sets [{time.time() - t0:.0f} s]")

    # ---- (18): the Cauchy-Schwarz form is the squeeze squared ----
    # (18a) [P] Frobenius on the cross-Gram.  V(xi_S) = -sigma V(eta_S), so D5 = -sum_S V_S sigma(V_S); with V_S = A_S + B_S (channels,
    # claim 8a), V_S sigma(V_S) = A_S^2 - B_S^2 = V_S^2 - 2 B_S V_S, and S1^2 - sum_S V_S^2 = 2 sum_(S<S') V_S V_S'.  Hence
    # D5 + S1^2 = 0 modulo one turn below the squared floor (depth >= n + 2 (20 + E_min)), and v(D5) = 2 v(S1) whenever 2 skeleton < n:
    # the Vandermonde-sum law of framework section 115, proved in the Frobenius window.
    # (18b) [P] With (17b) the same step on the certificate side gives v(G) = v(sum_S T_S^2)/2 for 2 excess < n, so in that window the
    # Cauchy-Schwarz form v(det M M^T) >= v(D5) + 2 (4N + n - 20) is u >= 0 squared: both Grams are the squares of the two linear sums
    # modulo one turn, and the quadratic form carries no information the linear squeeze lacks.  The residual is the linear statement
    # v(G) >= v(c S1) of claims 11-14.
    rnd = random.Random(18)
    nw = 0
    for n, reps in ((32, 6), (64, 10)):
        C = cyc(n)
        for _ in range(reps):
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in sorted(rnd.sample(range(n // 4), 7))]
            D5, H, eta, xi = grams(n, ks)
            s = S1(n, ks)
            E = emin(n, ks)
            sq = [0] * n
            for idx in itertools.combinations(range(7), 5):
                V = vand_s(n, [ks[i] for i in idx])
                sV = galois(n, V, 1 + n // 2)
                Vx = C.mono(0)
                for i, j in itertools.combinations(idx, 2):
                    Vx = C.mul(Vx, C.sub(xi[j], xi[i]))
                assert Vx == C.scal(-1, sV)                                         # V(xi_S) = -sigma V(eta_S)
                assert C.val(C.sub(C.mul(V, sV), C.mul(V, V))) >= n + 2 * C.val(V)  # V sigma V = V^2 mod one turn
                sq = C.add(sq, C.mul(V, V))
            assert C.val(C.sub(C.mul(s, s), sq)) >= n + 2 * (20 + E)
            assert C.val(C.add(D5, C.mul(s, s))) >= n + 2 * (20 + E)
            sk = C.val(s) - 20 - E
            if 2 * sk < n:
                assert C.val(D5) == 2 * C.val(s)
                nw += 1
    assert nw >= 6, nw
    print(f"(18) D5 = -S1^2 mod one turn; v(D5) = 2 v(S1) proved for 2 skeleton < n ({nw} sets); Cauchy-Schwarz = squeeze squared "
          f"[{time.time() - t0:.0f} s]")

    # ---- (19)-(20): the Pade reading ----
    def detk(n, M, rows, cols):
        C = cyc(n)
        r = [0] * n
        k = len(rows)
        for p in itertools.permutations(range(k)):
            sg = (-1) ** sum(1 for a in range(k) for b in range(a + 1, k) if p[a] > p[b])
            t = C.mono(0)
            for i in range(k):
                t = C.mul(t, M[rows[i]][cols[p[i]]])
            r = [a + sg * b for a, b in zip(r, t)]
        return r

    # (19) [P] Heine: a 5 x 5 Hankel of a point measure, det[sum_k w_k y_k^(a+b)] = sum_S prod_(k in S) w_k Vand(y_S)^2, has committee
    # terms of Coulomb-gas form (points times pairs), so the square ratio T(R+ac) T(R+bd) / (T(R+bc) T(R+ad)) does not depend on R.
    # [T] The five-point certificates break it at relative depth >= 8 (a byte): the certificate's committee terms are no Coulomb gas,
    # so G is no Hankel / Pade determinant of a point measure in the committee sense (W_S is per point and cannot repair it).
    n = 64
    C = cyc(n)
    ks = [5, 13, 17, 29, 41, 49, 57, 61, 33]
    a, b, c_, d = ks[:4]
    ratios = []
    for R in itertools.combinations(ks[4:], 3):
        R = list(R)
        g = lambda S: C.G(sorted(S))
        ratios.append((C.mul(g(R + [a, c_]), g(R + [b, d])), C.mul(g(R + [b, c_]), g(R + [a, d]))))
    rel = []
    for nu, de in ratios[1:]:
        diff = C.sub(C.mul(nu, ratios[0][1]), C.mul(ratios[0][0], de))
        rel.append(C.val(diff) - C.val(C.mul(nu, ratios[0][1])) if any(diff) else None)
    assert None not in rel and min(rel) >= 8, rel
    # (20) [T] the skeleton is a paired Pade drop: the Smith form of the bimoment matrix [sum_k eta^i xi^j] (D5 = its determinant) has
    # elementary divisors in equal pairs (0, a, a, b, b), and a deeper skeleton deepens a pair, never one divisor alone: a rank drop by
    # two, the quarter turn pairing cos with sin.  [P] the fold is APWW's 2-decimation on the point moments: the Toeplitz Gram
    # [sum_k x_k^(i-j)] with rows and columns sorted by parity is a 2 x 2 block Toeplitz matrix in the folded points x_k^2, with the
    # rank-one matrix weight (1, x_k; x_k^-1, 1).  No fold recursion for G follows, since G is no Heine determinant (19).
    for ks in ([1, 9, 17, 49, 69, 97, 101], [89, 29, 97, 37, 41, 45, 113], [73, 13, 25, 41, 49, 117, 61]):
        eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
        xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
        M = [[[0] * n for _ in range(5)] for _ in range(5)]
        for i in range(5):
            for j in range(5):
                for k in range(7):
                    M[i][j] = C.add(M[i][j], C.mul(pw(n, eta[k], i), pw(n, xi[k], j)))
        dk = [0]
        for k in range(1, 6):
            dk.append(min(C.val(detk(n, M, r_, c2)) for r_ in itertools.combinations(range(5), k) for c2 in itertools.combinations(range(5), k)
                          if any(detk(n, M, r_, c2))))
        ed = [dk[k] - dk[k - 1] for k in range(1, 6)]
        assert ed[0] == 0 and ed[1] == ed[2] and ed[3] == ed[4], ed
        assert dk[5] - 40 - 2 * emin(n, ks) == 2 * (C.val(S1(n, ks)) - 20 - emin(n, ks))
    ks = [1, 9, 17, 49, 69, 97, 101]
    for i in range(5):
        for j in range(5):
            e = i - j
            assert all(C.mono(k * e) == (C.mono(2 * k * (e // 2)) if e % 2 == 0 else C.mul(C.mono(k), C.mono(2 * k * ((e - 1) // 2)))) for k in ks)
    print(f"(19) certificates are no Coulomb gas (square ratios move at depth {min(rel)}); (20) bimoment Smith form paired [{time.time() - t0:.0f} s]")

    # ---- (21): the 2-decimation of the Toeplitz Gram ----
    def anydet(n, M):
        return detk(n, M, list(range(len(M))), list(range(len(M))))

    def moment(n, ks, e):
        r = [0] * n
        for k in ks:
            r = cyc(n).add(r, cyc(n).mono(k * e))
        return r

    def adj3(n, A):
        C = cyc(n)
        out = [[None] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                rs, cs = [r for r in range(3) if r != j], [c for c in range(3) if c != i]
                m = C.sub(C.mul(A[rs[0]][cs[0]], A[rs[1]][cs[1]]), C.mul(A[rs[0]][cs[1]], A[rs[1]][cs[0]]))
                out[i][j] = m if (i + j) % 2 == 0 else C.scal(-1, m)
        return out

    # (21) [P] parity sort (APWW): T = [p_(i-j)] with p_e = sum_k x_k^e becomes [[A, B], [C, D]], A, D Toeplitz in the folded points x_k^2
    # (even moments), B, C the odd moments sum_k x_k^(+-1) x_k^(2e); Schur: det T det A = det(det A D - C adj(A) B) exactly.
    # [P] For a couple-closed set (x and -x both present) the odd moments vanish and det T = det A det D: APWW's clean case.  [P] For an
    # admissible set (N odd, no couples) every odd moment is a sum of N roots of unity, = N = 1 mod pi: a unit, so the carry blocks are
    # units.  [T] The parity blocks do not track the skeleton (v(det A), v(det D) are multiples of n/4; skeleton 16 occurs with
    # v(det A) = 64 and 128), and v(det T) - v(det A) - v(det D) runs from -32 to +64: the skeleton sits in the unit carries.  So the 2-decimation gives no valuation recursion on admissible sets: it neither reproves skeleton <= 2n - 36 nor reaches
    # link (C) at ties.  The same unit-carry argument applies to the square-root-measure Hankel (odd blocks sum_k sqrt(x_k) x_k^e).
    n = 64
    C = cyc(n)
    seen, gaps = {}, set()
    for ks in ([1, 9, 17, 49, 69, 97, 101], [89, 29, 97, 37, 41, 45, 113], [73, 13, 25, 41, 49, 117, 61], [9, 21, 93, 97, 37, 57, 125],
               [81, 89, 105, 49, 117, 57, 125], [1, 25, 33, 37, 41, 45, 57]):
        T = [[moment(n, ks, i - j) for j in range(5)] for i in range(5)]
        ev, od = [0, 2, 4], [1, 3]
        A = [[T[i][j] for j in ev] for i in ev]
        B = [[T[i][j] for j in od] for i in ev]
        Cb = [[T[i][j] for j in ev] for i in od]
        D = [[T[i][j] for j in od] for i in od]
        dT, dA, dD = anydet(n, T), anydet(n, A), anydet(n, D)
        aj = adj3(n, A)
        CadjB = [[[0] * n for _ in range(2)] for _ in range(2)]
        for i in range(2):
            for j in range(2):
                for p in range(3):
                    for q in range(3):
                        CadjB[i][j] = C.add(CadjB[i][j], C.mul(C.mul(Cb[i][p], aj[p][q]), B[q][j]))
        Sch = [[C.sub(C.mul(dA, D[i][j]), CadjB[i][j]) for j in range(2)] for i in range(2)]
        assert C.mul(dT, dA) == anydet(n, Sch)
        assert all(C.val(B[i][j]) == 0 and C.val(Cb[j][i]) == 0 for i in range(3) for j in range(2))
        assert C.val(dA) % (n // 4) == 0 and C.val(dD) % (n // 4) == 0
        sk = C.val(S1(n, ks)) - 20 - emin(n, ks)
        seen.setdefault(sk, set()).add(C.val(dA))
        gaps.add(C.val(dT) - C.val(dA) - C.val(dD))
    assert len(seen[16]) >= 2 and min(gaps) < 0 < max(gaps), (seen, gaps)
    ksym = [1, 9, 17, 1 + 64, 9 + 64, 17 + 64]          # couple-closed (not admissible): odd moments vanish, det T = det A det D
    T = [[moment(n, ksym, i - j) for j in range(5)] for i in range(5)]
    A = [[T[i][j] for j in (0, 2, 4)] for i in (0, 2, 4)]
    D = [[T[i][j] for j in (1, 3)] for i in (1, 3)]
    assert all(not any(T[i][j]) for i in range(5) for j in range(5) if (i - j) % 2) and anydet(n, T) == C.mul(anydet(n, A), anydet(n, D))
    print(f"(21) 2-decimation: Schur identity exact, carries are units, blocks do not track the skeleton; skeleton -> v(det A): "
          f"{ {k: sorted(v) for k, v in seen.items()} } [{time.time() - t0:.0f} s]")

    # ---- (22): the squeeze as a Newton-polygon comparison ----
    import numpy as np
    MODF = 1 << 20

    class LPf:
        def __init__(self, arr, off):
            self.a = np.asarray(arr, dtype=np.int64) % MODF
            self.off = off

        def __add__(s, o):
            lo, hi = min(s.off, o.off), max(s.off + len(s.a), o.off + len(o.a))
            r = np.zeros(hi - lo, dtype=np.int64)
            r[s.off - lo:s.off - lo + len(s.a)] += s.a
            r[o.off - lo:o.off - lo + len(o.a)] += o.a
            return LPf(r, lo)

        def __sub__(s, o):
            return s + LPf(-o.a, o.off)

        def __mul__(s, o):
            return LPf(np.convolve(s.a, o.a) % MODF, s.off + o.off)

        def scal(s, c):
            return LPf(s.a * c, s.off)

    def fmono(k):
        return LPf([1], k)

    def formal_B(ks):
        """G = I * B(x) as a formal Laurent polynomial (o026gi Cyc.G read in Z[x, 1/x][I]/(I^2 + 1)); returns B"""
        Z = LPf([0], 0)
        def mul(p, q):
            return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
        def add(p, q):
            return (p[0] + q[0], p[1] + q[1])
        def sub(p, q):
            return (p[0] - q[0], p[1] - q[1])
        def qs(vs):
            a, b = (Z, Z), (fmono(0), Z)
            for eta in vs:
                a, b = sub(b, mul(eta, a)), sub((a[0].scal(2), a[1].scal(2)), mul(eta, b))
            e = [(fmono(0), Z), (Z, Z), (Z, Z), (Z, Z)]
            for v in vs:
                for r in range(3, 0, -1):
                    e[r] = add(e[r], mul(v, e[r - 1]))
            return add(mul(e[1], a), b), add(mul(e[3], a), mul(e[2], b))
        q1, q2 = qs([(fmono(k) + fmono(-k), Z) for k in ks])
        p1, p2 = qs([(Z, fmono(k) - fmono(-k)) for k in ks])
        g = add(add(mul(q2, p1), mul(p2, q1)), (mul(q1, p1)[0].scal(2 * (len(ks) - 1)), mul(q1, p1)[1].scal(2 * (len(ks) - 1))))
        assert not (g[0].a % MODF).any()
        return g[1]

    def formal_S(ks):
        eta = [fmono(k) + fmono(-k) for k in ks]
        tot = LPf([0], 0)
        for S in itertools.combinations(range(len(ks)), 5):
            p = fmono(0)
            for i, j in itertools.combinations(S, 2):
                p = p * (eta[i] - eta[j])
            tot = tot + p
        return tot

    def taylor_v2(lp, jmax=640):
        """v2 of the Taylor coefficients c_j of the polynomial at x = 1 + pi"""
        a = lp.a % MODF
        row = np.zeros(jmax, dtype=np.int64)
        row[0] = 1
        acc = np.zeros(jmax, dtype=np.int64)
        for ai in a:
            acc = (acc + int(ai) * row) % MODF
            nxt = row.copy()
            nxt[1:] = (row[1:] + row[:-1]) % MODF
            row = nxt
        return [None if x == 0 else v2(int(x)) for x in acc]

    def phi(vs, n):
        return min(n * v + j for j, v in enumerate(vs) if v is not None)

    def phit(vs, t):
        return min(v + j * t for j, v in enumerate(vs) if v is not None)

    # (22a) [P] Theorem A on both polynomials: at level n the value of P(1 + pi) has valuation >= phi_P(n) = min_j (n v2 c_j + j), with
    # equality when the minimum is unique.  Hence u(n) >= phi_B(n) - phi_S(n) - (4N + n - 20) - (the excess of S over its polygon).
    # (22b) [P] Stable levels: let j_B be the first j with v2 c_j(B) = 1 (B = 0 mod 2) and j_S the first with c_j(S) odd.  For n > j_B the
    # minima are unique (v2 >= 2 costs >= 2n), so v(G) = n + j_B and v(S1) = j_S exactly, and u(n) = d(J) := j_B - j_S - (4N - 20), a
    # characteristic-2 constant: ord_(x=1)(B/2 mod 2) - ord_(x=1)(S mod 2) - (4N - 20).  So at stable levels the squeeze is an inequality
    # in F2[x].  [T] d(J) >= 0 and d(J) = 0 or 4 mod 8 on every random exponent set (294 in scratch, 30 here).
    named = [1, 9, 17, 49, 69, 97, 101]
    vB, vS = taylor_v2(formal_B(named)), taylor_v2(formal_S(named))
    jB = next(j for j, v in enumerate(vB) if v is not None and v <= 1)
    jS = next(j for j, v in enumerate(vS) if v == 0)
    assert vB[jB] == 1 and min(v for v in vB if v is not None) == 1 and (jB, jS) == (196, 152)
    n = 256
    C = cyc(n)
    assert C.val(C.G(named)) == n + jB and C.val(S1(n, named)) == jS
    assert C.val(C.G(named)) - (4 * 7 + n + emin(n, named)) - (C.val(S1(n, named)) - 20 - emin(n, named)) == jB - jS - 8 == 36
    rnd = random.Random(22)
    dvals = []
    for _ in range(30):
        N = rnd.choice([7, 9])
        ks = sorted(rnd.sample(range(1, 256, 4), N))
        vB2, vS2 = taylor_v2(formal_B(ks)), taylor_v2(formal_S(ks))
        jb = next(j for j, v in enumerate(vB2) if v is not None and v <= 1)
        js = next(j for j, v in enumerate(vS2) if v == 0)
        assert vB2[jb] == 1
        d = jb - js - (4 * N - 20)
        assert d >= 0 and d % 8 in (0, 4), (ks, d)
        dvals.append(d)
    # (22c) [T] polygon domination: D(t) = phi_B(t) - phi_S(t) - 1 - (4N - 20) t >= 0 for all slopes t in (0, 2/n0] (levels >= n0/2);
    # it fails only below n0/2, where the points collide.  (22d) [T] kinks: at the native level of the named seven-point set B has a
    # tie (u = 68 against the polygon's 36); a kink of B only raises u, a kink of S could lower it (none seen).
    for n0, ks in ((64, named), (64, [1, 9, 17, 49, 5, 33, 37]), (64, [89, 29, 97, 37, 41, 45, 113])):
        N = len(ks)
        vb, vs_ = taylor_v2(formal_B(ks)), taylor_v2(formal_S(ks))
        D = lambda t: phit(vb, t) - phit(vs_, t) - 1 - (4 * N - 20) * t
        assert min(D(Fraction(1, m)) for m in range(n0 // 2, 16 * n0 + 1)) >= 0
        if ks[0] == 1:
            assert min(D(Fraction(1, m)) for m in range(n0 // 4, n0 // 2)) < 0
    Cn = cyc(64)
    u_true = Cn.val(Cn.G(named)) - (28 + 64 + emin(64, named)) - (Cn.val(S1(64, named)) - 20 - emin(64, named))
    assert u_true == 68 and phi(vB, 64) - phi(vS, 64) - (28 + 64 - 20) == 36
    print(f"(22) stable u = j_B - j_S - (4N - 20): named 36 at 256; d(J) >= 0, 0/4 mod 8 on 30 sets (max {max(dvals)}); polygon domination "
          f"for levels >= n0/2; named kink 68 > 36 [{time.time() - t0:.0f} s]")

    # ---- (23): the stable squeeze in characteristic 2 ----
    def cl_mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a <<= 1
            b >>= 1
        return r

    class F2L:
        """GF(2)[x, 1/x] element: bits times x^s"""
        def __init__(s, b, sh=0):
            if b == 0:
                s.b, s.s = 0, 0
            else:
                t = (b & -b).bit_length() - 1
                s.b, s.s = b >> t, sh + t

        def __add__(p, q):
            if not p.b:
                return q
            if not q.b:
                return p
            m = min(p.s, q.s)
            return F2L((p.b << (p.s - m)) ^ (q.b << (q.s - m)), m)

        def __mul__(p, q):
            return F2L(cl_mul(p.b, q.b), p.s + q.s)

    def ord1_slow(p):
        P, k = p.b, 0
        while P and bin(P).count("1") % 2 == 0:
            d, q, c = P.bit_length() - 1, 0, 0
            for i in range(d, 0, -1):
                c ^= (P >> i) & 1
                q |= c << (i - 1)
            P, k = q, k + 1
        return k

    def ord1(p):
        """order at x = 1: greedy exact division by 1 + x^(2^m) = (1 + x)^(2^m), m descending (agrees with ord1_slow, checked below)"""
        P, k = p.b, 0
        if P == 0:
            return 0
        for m in range(P.bit_length().bit_length(), -1, -1):
            s, n = 1 << m, P.bit_length()
            if s >= n:
                continue
            R, c = P, 1 << ((-(-n // s)) - 1).bit_length()
            while c > 1:                           # P mod (x^s + 1): fold s-bit chunks
                c >>= 1
                R = (R >> (c * s)) ^ (R & ((1 << (c * s)) - 1))
            if R == 0:
                Q, t = P, s
                while t < n:                       # P / (1 + x^s) = P prod_i (1 + x^(s 2^i)), truncated
                    Q ^= Q << t
                    t <<= 1
                P, k = Q & ((1 << (n - s)) - 1), k + s
        return k

    _r = random.Random(1174)
    for _ in range(40):
        _P = _r.getrandbits(_r.randrange(1, 300)) | 1
        for _ in range(_r.randrange(0, 120)):
            _P ^= _P << 1
        assert ord1(F2L(_P)) == ord1_slow(F2L(_P))

    def char2_forms(ks):
        """F_j = e_N^2 dQ/d eta_j, Q = e1 e3 eps^2 + (e3 + e1 e2) eps + e2, eps = sum 1/eta; B/2 = sum_j y_j^-1 F_j; S mod 2"""
        N = len(ks)
        one = F2L(1)
        eta = [F2L(1, k) + F2L(1, -k) for k in ks]

        def es(vals, m):
            e = [one] + [F2L(0)] * m
            for v in vals:
                for r in range(m, 0, -1):
                    e[r] = e[r] + v * e[r - 1]
            return e
        e = es(eta, N)
        F = []
        for j in range(N):
            ej = es([eta[i] for i in range(N) if i != j], 2)
            Pj = one
            for i in range(N):
                if i != j:
                    Pj = Pj * eta[i]
            de1e3 = ej[0] * e[3] + e[1] * ej[2]
            dlin = ej[2] + ej[0] * e[2] + e[1] * ej[1]
            F.append(de1e3 * e[N - 1] * e[N - 1] + dlin * e[N] * e[N - 1] + (e[3] + e[1] * e[2]) * Pj * Pj + ej[1] * e[N] * e[N])
        B2 = F2L(0)
        for j in range(N):
            B2 = B2 + F2L(1, -ks[j]) * F[j]
        S = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p = one
            for a, b in itertools.combinations(T, 2):
                p = p * (eta[a] + eta[b])
            S = S + p
        return B2, S, F

    # (23a) [T] the characteristic-2 form of o026qo claims 27-28 reproduces j_B: ord(e_N^2 D(Q)) = j_B (claim 22b).
    # (23b) [P] D_0 Q = 0 for N odd, where D_0 = sum_j d/d eta_j: D_0 e_k = (N - k + 1) e_(k-1), D_0 eps = eps^2 (Frobenius),
    # D_0 e1 = 1, D_0 e2 = 0, D_0 e3 = e2, so D_0 (e1 e3) = e3 + e1 e2, D_0 (e3 + e1 e2) = 0 and D_0 Q = (e3 + e1 e2) eps^2 * 2 = 0.
    # Hence B/2 = e_N^2 sum_j theta_j dQ/d eta_j with theta_j = 1 + 1/y_j (order 1, theta_j^2 = eta_j / y_j), or with theta_j + theta_r =
    # 1/y_j + 1/y_r for any reference r: the derivative arrives only in chord directions.
    # (23c) [T] No local bound: single terms theta_j F_j lie far shallower than the target ord S + 4N - 20 (17 to 117 in scratch, also
    # for the best reference), so d(J) >= 0 needs the cancellation across points, the characteristic-2 face of claim 14.
    rnd = random.Random(23)
    dv = []
    for ks in [named] + [sorted(rnd.sample(range(1, 256, 4), rnd.choice([7, 9]))) for _ in range(8)]:
        N = len(ks)
        B2, S, F = char2_forms(ks)
        vb = taylor_v2(formal_B(ks))
        jb = next(j for j, v in enumerate(vb) if v is not None and v <= 1)
        assert ord1(B2) == jb
        D0 = F2L(0)
        for f in F:
            D0 = D0 + f
        assert D0.b == 0
        target = ord1(S) + 4 * N - 20
        dv.append(ord1(B2) - target)
        assert dv[-1] >= 0 and dv[-1] % 8 in (0, 4)
        assert min(ord1((F2L(1) + F2L(1, -k)) * f) for k, f in zip(ks, F) if f.b) < target
    assert dv[0] == 36
    print(f"(23) char-2: e_N^2 D(Q) reproduces j_B, D_0 Q = 0, local terms below target; d = {dv} [{time.time() - t0:.0f} s]")

    # ---- (24): the certificate's characteristic-2 form against sigma_5, over GF(2^31) ----
    GM, GP = 31, (1 << 31) | (1 << 3) | 1

    def gm(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> GM:
                a ^= GP
        return r

    def gi(a):
        r, e = 1, (1 << GM) - 2
        while e:
            if e & 1:
                r = gm(r, a)
            a = gm(a, a)
            e >>= 1
        return r

    def b2v(ys):
        """B/2 mod 2 = sum_j y_j^-1 F_j evaluated at a point of GF(2^31)^N (claim 23's form)"""
        N = len(ys)
        yi = [gi(y) for y in ys]
        eta = [y ^ z for y, z in zip(ys, yi)]
        def es(vals, m):
            e = [1] + [0] * m
            for v in vals:
                for r in range(m, 0, -1):
                    e[r] ^= gm(v, e[r - 1])
            return e
        e = es(eta, N)
        tot = 0
        for j in range(N):
            ej = es([eta[i] for i in range(N) if i != j], 2)
            Pj = 1
            for i in range(N):
                if i != j:
                    Pj = gm(Pj, eta[i])
            de1e3 = gm(ej[0], e[3]) ^ gm(e[1], ej[2])
            dlin = ej[2] ^ gm(ej[0], e[2]) ^ gm(e[1], ej[1])
            F = (gm(gm(de1e3, e[N - 1]), e[N - 1]) ^ gm(gm(dlin, e[N]), e[N - 1]) ^ gm(gm(e[3] ^ gm(e[1], e[2]), Pj), Pj)
                 ^ gm(gm(ej[1], e[N]), e[N]))
            tot ^= gm(yi[j], F)
        return tot

    def s5v(ys):
        eta = [y ^ gi(y) for y in ys]
        tot = 0
        for T in itertools.combinations(range(len(ys)), 5):
            p = 1
            for a, b in itertools.combinations(T, 2):
                p = gm(p, eta[a] ^ eta[b])
            tot ^= p
        return tot

    rnd = random.Random(24)
    # (24a) [T] exact characteristic-2 committee expansion (Schwartz-Zippel, random points of GF(2^31)):
    # B/2(J) = sum_|S|=5 B/2(S) prod_(k not in S) eta_k^2 -- the spectator weight w_k = x^-2k - x^2k is eta_k^2 mod 2, and the remainder of
    # the committee expansion vanishes mod 2.
    for N in (7, 9):
        for _ in range(3):
            ys = [rnd.randrange(2, 1 << GM) for _ in range(N)]
            eta = [y ^ gi(y) for y in ys]
            rhs = 0
            for S in itertools.combinations(range(N), 5):
                w = b2v([ys[i] for i in S])
                for k in range(N):
                    if k not in S:
                        w = gm(w, gm(eta[k], eta[k]))
                rhs ^= w
            assert b2v(ys) == rhs
    # (24b) [T] five points: B/2(S) vanishes on every y-diagonal y_a = y_b, hence = Vand(y_S) R5(S), but not on the quarter-turn
    # diagonals y_a y_b = 1, while Vand(eta_S) = Vand(y_S) prod (1 + y_a y_b)/(y_a y_b).  [P] at x = 1 + T each 1 + y_a y_b =
    # 1 + x^(k_a + k_b) has order 2^v2(k_a + k_b) = 2: the ten quarter-turn chords are the 20 of 4N - 20.  [T] ord R5 = 20 (char-2
    # five-point lemma; 20 of 20 random sets in scratch).
    for _ in range(3):
        ys = [rnd.randrange(2, 1 << GM) for _ in range(5)]
        for a, b in itertools.combinations(range(5), 2):
            z = ys[:]
            z[b] = z[a]
            assert b2v(z) == 0
            z[b] = gi(z[a])
            assert b2v(z) != 0 and s5v(z) == 0
    # (24c) [T] for N >= 7 there is no factorisation: restricted to one free variable t = y_1 (others random), B/2 and S mod 2 are
    # coprime polynomials in t (gcd 1), so B/2 is no multiple of sigma_5.  Reduction [P given (a), (b)]: B/2 = sum_S Vand(y_S) w_S with
    # w_S = R5(S) prod_(k not in S) eta_k^2 (order 4N), S mod 2 = sum_S Vand(y_S) s_S with s_S = prod (1 + y_a y_b)/(y_a y_b) (order 20):
    # d(J) >= 0 says the w-weighted y-committee sum cancels as far as the s-weighted one, the characteristic-2 face of claims 11-14; the
    # ratio w_S / s_S is neither a product over points nor of Coulomb form.
    for N in (7, 9):
        ys = [rnd.randrange(2, 1 << GM) for _ in range(N)]
        z = ys[:]
        z[1] = z[0]
        assert s5v(z) != 0 and b2v(z) != 0      # for N >= 7 neither form vanishes on a diagonal (no forced chord factors)
    print(f"(24) char-2 committee expansion exact (N = 7, 9); five-point B/2 = Vand(y) R5, quarter-turn chords give the 20; no "
          f"diagonal factors for N >= 7 [{time.time() - t0:.0f} s]")

    # ---- (25): the 2-adic logarithm against the twists ----
    # (25a) [P] At one turn the first order is exact without log: for elements delta_i of Z[zeta], prod_i (1 + 2 delta_i) - 1 - 2 sum delta_i
    # lies in 4 Z[zeta] (two turns); log only adds 2 sum delta_i^2 = 2 (sum delta_i)^2 mod 4 (Frobenius: the Artin-Schreier correction
    # delta -> delta + delta^2), and log(1 + z) is an isometry only for v(z) > n.  So the chord twist of (Tw) (o026qo claim 23) linearises
    # modulo two turns: Vand(w_B)(prod_(ab in B) (1 + 2 delta'_ab) - 1) = 2 Vand(w_B) sum_(ab in B) delta'_ab + O(4 Vand(w_B)), and the
    # committee sum becomes the pair-pinned sum 2 sum_(a<b) delta'_ab sum_(B >= {a,b}) Vand(w_B) plus two-turn terms.
    n = 32
    C = cyc(n)
    rnd = random.Random(25)
    for _ in range(20):
        ds = [[rnd.randrange(-3, 4) for _ in range(n)] for _ in range(rnd.randrange(2, 6))]
        prod_ = C.mono(0)
        lin = [0] * n
        for d in ds:
            prod_ = C.mul(prod_, C.add(C.mono(0), C.scal(2, d)))
            lin = C.add(lin, C.scal(2, d))
        rem = C.sub(C.sub(prod_, C.mono(0)), lin)
        assert not any(rem) or C.val(rem) >= 2 * n
    # (25b) [P] Below a turn log is no isometry: for v(z) = t < n the terms z^(2^r) / 2^r of log(1 + z) sit at 2^r t - r n, whose minimum
    # lies far below t (t = 4, n = 64: -192), so log cannot linearise the unit deviations, which sit at relative depth 4 (twisted) and 8
    # (even) (claim 11).  [P] (ultrametric) the part of the units beyond a turn moves G only at depth >= floor + n, i.e. not below excess n.
    # [T] On the named seven-point set at 64 the unit deviations lambda_S / c - 1 sit at relative depths 4, 8, 16, 32, 36, all below n:
    # u >= 0 lives below a turn, in the Frobenius regime, where linearisation is unavailable.
    assert min((1 << r) * 4 - r * 64 for r in range(12)) == -192
    n = 64
    UU = units(n, [1, 9, 17, 49, 69, 97, 101])
    lam0 = UU[0][2]
    depths = []
    for T, V, lam in UU[1:]:
        dl = [a - b for a, b in zip(lam, lam0)]
        if any(dl):
            depths.append(qval(n, dl) - qval(n, lam0))
    below = sum(1 for d in depths if d < n)
    assert min(depths) == 4 and below >= len(depths) - 3, (sorted(depths), below)
    print(f"(25) twists at one turn linearise mod two turns; unit deviations at {sorted(set(depths))} ({below} of {len(depths)} below a turn) "
          f"[{time.time() - t0:.0f} s]")

    # ---- (26): the Amice / Mahler reading, and why Newton-above-Hodge is one-sided ----
    def lucas_weight(A):
        """min d with #{i in A : d subset of i} odd (A a set of nonnegative exponents)"""
        d = 0
        while True:
            if sum(1 for i in A if i & d == d) % 2:
                return d
            d += 1

    def support_mod(lp, m):
        """exponents i (shifted to >= 0) where the coefficient / m is odd"""
        return [i for i, a in enumerate(lp.a) if (int(a) // m) % 2]

    # (26a) [P] P(1 + T) = sum_i a_i (1 + T)^i is the Amice transform of the point measure sum_i a_i delta_i, with Mahler coefficients
    # c_j = sum_i a_i C(i, j); mod 2, c_j = #{i : a_i odd, j subset of i} (Lucas).  So the stable depths are exact Lucas weights of mod-2
    # exponent supports: j_S = w(A_S), A_S = {i : a_i(S) odd}, and j_B = w(A_B), A_B = {i : a_i(B)/2 odd}, and
    # d(J) = w(A_B) - w(A_S) - (4N - 20): a statement about two finite subsets of Z, with nothing lost.
    for ks in (named, [1, 9, 17, 49, 5, 33, 37], [89, 29, 97, 37, 41, 45, 113]):
        B_, S_ = formal_B(ks), formal_S(ks)
        vb, vs_ = taylor_v2(B_), taylor_v2(S_)
        jb = next(j for j, v in enumerate(vb) if v is not None and v <= 1)
        js = next(j for j, v in enumerate(vs_) if v == 0)
        assert lucas_weight(support_mod(B_, 2)) == jb and lucas_weight(support_mod(S_, 1)) == js
    # (26b) [P] Kummer (v2 C(i, j) = number of carries in j + (i - j)) gives for each polynomial separately the Hodge-type bound
    # v(P(zeta_2n)) >= min_(i, j) (n (v2 a_i + carries(j, i - j)) + j), which is Theorem A's polygon again: a lower bound.
    # [D] Why the Dwork / Adolphson-Sperber machinery is one-sided here: P(zeta_2n) is one evaluation of a fixed polynomial, a sum over its
    # exponent support with integer weights, not a family of sums over varying finite fields (no Frobenius on a cohomology to bound),
    # and the Galois-ring analogue (sums over Z/2^m) needs a polynomial phase, which the committee weights are not.  More basically,
    # u >= 0 compares two polynomials: a Hodge bound bounds v(B) below, but the comparison needs v(B) >= v(S) + shift with v(S) itself
    # (an exact value of a different polynomial), so no lower bound for B alone can carry it.  The residual is (26a)'s inequality between
    # the Lucas weights of the two mod-2 supports.
    print(f"(26) Amice reading: j_B, j_S are exact Lucas weights of the mod-2 supports; Hodge bounds are one-sided [{time.time() - t0:.0f} s]")

    # ---- (27): the stable squeeze committee by committee (characteristic 2, x = 1 + T) ----
    def ser_order(p):
        """order at x = 1 of an F2L element"""
        return ord1(p)

    def five_forms(S):
        B2, Sm, F = char2_forms(S)
        return B2, Sm          # for five points S mod 2 = Vand(eta_S)

    # (27a) [T] per committee the two weightings have the same floor: ord B/2(S) = ord Vand(eta_S) (the five-point lemma in char 2), so
    # with the spectators (eta_k^2, order 4 each) every w-term sits exactly 4N - 20 above its s-term.  [P] given that: the two committee
    # sums have identical tiers with leading coefficients 1, so when the least tier is odd, d(J) = 0 exactly.
    # (27b) [T] when the least tier is even the s-sum cancels 16 to 80 beyond it, and the w-sum follows to the bit in 30 of 31 random
    # sets (d = 4 once); yet the normalised units nu_S = (B/2(S)/T^o)/(Vand(eta_S)/T^o) are not smooth along single moves in char 2
    # (they change faster than the Vandermonde on 9 of 630 moves), so the uniform law's pairing does not transfer verbatim: the inherited
    # cancellation is a global property of the sum.
    rnd = random.Random(27)
    odd_seen = even_seen = 0
    for ks in [named] + [sorted(rnd.sample(range(1, 256, 4), 7)) for _ in range(6)][:3]:
        N = len(ks)
        tiers = []
        for idx in itertools.combinations(range(N), 5):
            S = [ks[i] for i in idx]
            b, v = five_forms(S)
            assert ser_order(b) == ser_order(v)
            tiers.append(ser_order(v))
        B2, Sm, F = char2_forms(ks)
        d = ord1(B2) - ord1(Sm) - (4 * N - 20)
        m = min(tiers)
        if tiers.count(m) % 2:
            assert d == 0 and ord1(Sm) == m
            odd_seen += 1
        else:
            assert ord1(Sm) > m
            even_seen += 1
    assert odd_seen + even_seen == 4 and even_seen >= 1, (odd_seen, even_seen)
    print(f"(27) per-committee floors equal (w = s + 4N - 20); odd least tier => d = 0 ({odd_seen} odd, {even_seen} even tiers) "
          f"[{time.time() - t0:.0f} s]")

    # ---- (28): even least tiers, tier by tier (characteristic 2) ----
    # (28a) [X] on claim 27's count: with one common Laurent offset (the monomials x^s are units but differ between committees) the
    # normalised units fail single-move smoothness on 1 of 630 moves, not 9.
    # (28b) [T] Where the w-sum leaves the s-sum.  Cumulative tier sums P_t = sum_(ord <= t) Vand(eta_S), Q_t = sum_(ord <= t) w_S:
    # named set: the least tier (108, four committees) cancels to 188 in both; the next tier (124, ten committees) decides: the s-sum
    # stops at 152, the w-sum at 180, final 152 against 188, d = 36.  Set (9,33,41,77,149,193,197): tiers 84 (4), 100 (8), 108 (6); after
    # tier 100 the w-partial is 16 shallower than the s-partial (164 against 180), and the tier-108 group decides, s at 120 and w at 124:
    # d = 4.  So the w-sum does not copy the s-sum's resolution step by step (partial sums can invert); d is the difference at the tier
    # group where the s-sum's final order is first attained.
    def tier_partials(ks):
        N = len(ks)
        eta = [F2L(1, k) + F2L(1, -k) for k in ks]
        terms = []
        for idx in itertools.combinations(range(N), 5):
            S = [ks[i] for i in idx]
            b, v = five_forms(S)
            w = b
            for k in range(N):
                if k not in idx:
                    w = w * eta[k] * eta[k]
            terms.append((ord1(v), v, w))
        out = []
        for T in sorted(set(t for t, _, _ in terms)):
            P, Qw = F2L(0), F2L(0)
            for t, v, w in terms:
                if t <= T:
                    P, Qw = P + v, Qw + w
            out.append((T, ord1(P), ord1(Qw) - (4 * N - 20)))
        return out
    tp = tier_partials(named)
    assert tp[0] == (108, 188, 188) and tp[1] == (124, 152, 180) and tp[-1][1:] == (152, 188), tp
    tp = tier_partials([9, 33, 41, 77, 149, 193, 197])
    assert tp[0] == (84, 164, 164) and tp[1] == (100, 180, 164) and tp[2] == (108, 120, 124) and tp[-1][1:] == (120, 124), tp
    print(f"(28) tier partials: named d = 36 decided at tier 124 (152 vs 180); d = 4 set inverts after tier 100 (180 vs 164) "
          f"[{time.time() - t0:.0f} s]")
    # ---- (29): the deciding tier group is a cherry swap; the reflected chords stop four ticks short of a power of two ----
    # (29a) [P] Frobenius: with Y_k = x^(-(k-1)/2) (1 + x^k) (= (1 + x) y_k, y_k the symmetric box of o026qj) one has Y_k^2 = x eta_k in
    # characteristic 2, so Vand(eta_S) = x^-10 Vand(Y_S)^2 and S mod 2 = x^-10 (1 + x)^20 sigma_5(y)^2: ord S = 20 + 4 ord_T sigma_5.
    # [T] on the named set and the d = 4 set the least sigma_5 family of section 27.5f is unique (one lone point, m* = 33 resp. 25), so
    # ord_T sigma_5 = m* and the even least committee tier is resolved inside one family, not by a tie between families.
    # (29b) [T] That family has two committees, U + Q1 and U + Q2: a cherry swap.  U = the lone point plus a shared cherry, and the two
    # swapped cherries sit at one 2-adic distance lambda from each other (every cross difference has v2 = lambda in class units, L =
    # lambda + 2 in exponent units), closer inside each cherry.  Named: U = (2, 17, 25), (0, 24) <-> (4, 12), lambda = 2.  d = 4 set:
    # U = (19, 37, 49), (2, 10) <-> (8, 48), lambda = 1.  The family's code weight is 2^(lambda + 1) - 1 = 7 resp. 3 T-units: a run of
    # ones in binary, the carry one short of 2^(lambda + 1).  The genuine two-way ties at m* (three lone points, two single-committee
    # families) are the same object: U = the three lone points, a cherry swap.  In general the pair resolves at min(delta_a, delta_s)/4
    # T-units (29d): code weight / tie depth 2^(lambda + 1) - 1 when the reflected chords decide (3 at lambda = 1), an even Vandermonde
    # depth (4, 8 seen) when the Vandermonde decides first.
    # (29c) [P] Reflected chords under a double move.  Write Vand(eta_S) = a_S s_S with a_S = Vand(x^k) and s_S = prod (1 + x^-(k_a + k_b))
    # (each factor of order 2, k_a + k_b = 2 mod 4).  Moving a cherry {q, q'} to {q + h, q' + h'} with v2 h = v2 h' = L < v2 (q - q') and
    # |U| = 3 changes s_S by exactly 2^(L+1) - 4 ticks: for each u in U the two first-order terms aA/(1 + A) and bB/(1 + B) (a = x^-h - 1,
    # A = x^-(u+q), orders 2^L and -2) cancel to order >= 2^(L+1) - 2 because v2(h - h') > L and v2(q - q') > L, while the cross term
    # ab AB/((1 + A)(1 + B)) has order exactly 2^(L+1) - 4 with leading coefficient 1; three such u (an odd number) leave it, and the
    # internal factor moves at >= 2^(L+1) - 2.  In T-units: 2^(lambda + 1) - 1, the family code weight of (29b).
    # (29d) [T] Pair law.  With delta_a, delta_s, delta_r the agreement depths of a_S, s_S and the five-point unit r_S = R5(S) / prod_S
    # eta_k^2 across the swap (in characteristic 2 equal orders always cancel, leading coefficients being 1):
    # depth of the s-pair = min(delta_a, delta_s), depth of the w-pair = min(delta_a, delta_r) when these differ (deeper when equal).
    # [T] delta_r >= 2^(L+1) = delta_s + 4 on every swap seen (both test sets, 14 odd-weight sets, 40 + 10 swap pairs at N = 7 and 9,
    # 124 random double moves in scratch).  Hence on the pair: d_pair = 0 when the Vandermonde resolves first (delta_a < delta_s), and
    # d_pair = min(delta_a, delta_r) - delta_s >= 4 when the reflected chords resolve (delta_s < delta_a).  Named: delta_a = delta_r =
    # 32 > delta_s = 28, so the pair cancels on to 56 (d_pair = 28); the family's w-term then cancels against the single committee of the
    # next family (value 40) for d = 36.  d = 4 set: delta_a = 16 < delta_r = 32, d_pair = d = 4.  Tie set (5,9,149,165,173,221,253):
    # delta_s = 12, delta_a = delta_r = 16, d_pair = d = 12.
    # (29e) [X] the prediction "d = the depth by which the units nu_S agree beyond the resolution point, summed over resolution steps":
    # nu_S = r_S / s_S agree exactly to the resolution depth (delta_nu = delta_s, forced by delta_r > delta_s), never beyond, on all three
    # sets, while d = 36, 4, 12.  d is the shortfall of the reflected chords (4) plus what the Vandermonde and the unit do together.
    # (29f) [D] Half-byte residue (claim 8b with 29a): d = 4 ord_T sigma_5 mod 8; with one least family d = 4 (code weight) mod 8, so
    # d = 4 mod 8 exactly when the s-pair stops at the reflected-chord depth 2^(L+1) - 4.  [T] At N = 9, d - d_pair takes the values
    # -16, 0, 8: the pair alone does not fix d there.  Open: delta_r >= 2^(L+1) (R5 has m-adic order only 13 at the all-ones point,
    # so its order 20 is 2-adic, not local), and the cancellation after the pair.
    import o026qj_two_tree_cap as QJ

    def fams29(chs, X):
        out = []
        for x in X:
            fam, _, _ = QJ.gt_families(chs, x)
            for key, (mem, val, comms) in fam.items():
                out.append(([[x, *z, *z2] for z, z2 in comms], val))
        for X3 in itertools.combinations(X, 3):
            cl = {}
            for c_ in chs:
                cl.setdefault(QJ.cls3(c_, X3), []).append(c_)
            for key, B in cl.items():
                out.append(([[*X3, *K] for K in B], QJ.ml_lone3(X3, B)[0]))
        for X5 in itertools.combinations(X, 5):
            out.append(([list(X5)], QJ.energy(X5)))
        return out

    def vandF(pts):
        p = F2L(1)
        for a, b in itertools.combinations(pts, 2):
            p = p * (F2L(1, a) + F2L(1, b))
        return p

    def agree(p1, q1, p2, q2):
        """depth (ticks) by which p1/q1 and p2/q2 agree, relative to their common order"""
        return ord1(p1 * q2 + p2 * q1) - ord1(p1 * q2)

    def swap29(ks):
        N = len(ks)
        J = sorted((k - 1) // 4 for k in ks)
        chs = sorted(QJ.ml_mutual_pairs(J))
        inch = {p for c_ in chs for p in c_}
        X = [p for p in J if p not in inch]
        F = fams29(chs, X)
        ms = min(v for _, v in F)
        comms = [sorted(C) for cs, v in F if v == ms for C in cs]
        nfam = sum(1 for _, v in F if v == ms)
        C1, C2 = comms
        U = sorted(set(C1) & set(C2))
        Q1, Q2 = sorted(set(C1) - set(U)), sorted(set(C2) - set(U))
        lam = {v2(a - b) for a in Q1 for b in Q2}
        assert len(U) == 3 and len(lam) == 1
        lam = lam.pop()
        eta = [F2L(1, k) + F2L(1, -k) for k in ks]
        W, Sm, rows = F2L(0), F2L(0), {}
        for idx in itertools.combinations(range(N), 5):
            S = [ks[i] for i in idx]
            b, v = five_forms(S)
            w = b
            for k in range(N):
                if k not in idx:
                    w = w * eta[k] * eta[k]
            W, Sm = W + w, Sm + v
            e2 = F2L(1)
            for i in idx:
                e2 = e2 * eta[i] * eta[i]
            rows[tuple(sorted((ks[i] - 1) // 4 for i in idx))] = (vandF(S), v, b, e2, w)
        d = ord1(W) - ord1(Sm) - (4 * N - 20)
        (a1, t1, b1, e1, w1), (a2, t2, b2, e2_, w2) = rows[tuple(C1)], rows[tuple(C2)]
        da = ord1(a1 + a2) - ord1(a1)
        ds = agree(t1, a1, t2, a2)
        dr = agree(b1, a1 * e1, b2, a2 * e2_)
        dt = ord1(t1 + t2) - ord1(t1)
        dw = ord1(w1 + w2) - ord1(w1)
        dnu = agree(w1, t1, w2, t2)
        o5 = QJ.tor(QJ.sigma5(J))
        # (29a) Frobenius, committee by committee and for the whole sum
        Ysum = F2L(0)
        for idx in itertools.combinations(range(N), 5):
            Ys = [F2L(1, -(ks[i] - 1) // 2) * (F2L(1) + F2L(1, ks[i])) for i in idx]
            VY = F2L(1)
            for p, q in itertools.combinations(Ys, 2):
                VY = VY * (p + q)
            assert (F2L(1, 10) * rows[tuple(sorted((ks[i] - 1) // 4 for i in idx))][1] + VY * VY).b == 0
            Ysum = Ysum + VY
        assert (F2L(1, 10) * Sm + Ysum * Ysum).b == 0 and ord1(Sm) == 20 + 4 * int(o5)
        return dict(U=U, Q=(Q1, Q2), lam=lam, m=ms, nfam=nfam, o5=int(o5), d=d, da=da, ds=ds, dr=dr, dt=dt, dw=dw, dnu=dnu)

    res29 = {}
    for ks in (named, [9, 33, 41, 77, 149, 193, 197], [5, 9, 149, 165, 173, 221, 253]):
        r = swap29(ks)
        L = r["lam"] + 2
        assert r["ds"] == (1 << (L + 1)) - 4                                       # (29c)
        assert r["dt"] == min(r["da"], r["ds"]) and r["dr"] >= 1 << (L + 1)          # (29d)
        assert r["dw"] == min(r["da"], r["dr"]) if r["da"] != r["dr"] else r["dw"] > r["da"]
        assert r["dnu"] == r["dt"]                                                 # (29e)
        assert r["d"] % 8 == (4 * r["o5"]) % 8 and r["d"] >= 0                     # (29f)
        res29[tuple(ks)] = r
    r1, r2, r3 = res29.values()
    assert (r1["U"], r1["Q"], r1["lam"], r1["m"], r1["nfam"], r1["o5"]) == ([2, 17, 25], ([0, 24], [4, 12]), 2, 33, 1, 33)
    assert (r1["da"], r1["ds"], r1["dr"], r1["dt"], r1["dw"], r1["d"]) == (32, 28, 32, 28, 56, 36)
    assert (r2["U"], r2["Q"], r2["lam"], r2["m"], r2["nfam"], r2["o5"]) == ([19, 37, 49], ([2, 10], [8, 48]), 1, 25, 1, 25)
    assert (r2["da"], r2["ds"], r2["dr"], r2["dt"], r2["dw"], r2["d"]) == (16, 12, 32, 12, 16, 4)
    assert (r3["nfam"], r3["lam"], r3["o5"] - r3["m"], r3["da"], r3["ds"], r3["dr"], r3["dw"], r3["d"]) == (2, 1, 3, 16, 12, 16, 24, 12)
    # (29c) [P] checked on random double moves: s_S agrees to exactly 2^(L+1) - 4; (29d) [T] r_S to >= 2^(L+1)
    rnd = random.Random(29)
    moves = 0
    while moves < 6:
        L = rnd.choice([3, 4, 5])
        q1 = rnd.randrange(1, 120, 4)
        q1p = q1 + rnd.choice([1, 3]) * (1 << (L + 1 + rnd.randrange(0, 2)))
        h = rnd.choice([1, 3, 5]) * (1 << L)
        q2, q2p = q1 + h, q1p + h + rnd.choice([0, 1, 2]) * (1 << (L + 1))
        U = rnd.sample([u for u in range(1, 256, 4) if u not in (q1, q1p, q2, q2p)], 3)
        S1, S2 = U + [q1, q1p], U + [q2, q2p]
        if max(S1 + S2) > 255:
            continue
        a1, a2 = vandF(S1), vandF(S2)
        (b1, t1), (b2, t2) = five_forms(S1), five_forms(S2)
        e1 = e2 = F2L(1)
        for k in S1:
            e1 = e1 * (F2L(1, k) + F2L(1, -k)) * (F2L(1, k) + F2L(1, -k))
        for k in S2:
            e2 = e2 * (F2L(1, k) + F2L(1, -k)) * (F2L(1, k) + F2L(1, -k))
        assert agree(t1, a1, t2, a2) == (1 << (L + 1)) - 4
        assert agree(b1, a1 * e1, b2, a2 * e2) >= 1 << (L + 1)
        moves += 1
    print(f"(29) deciding group = a cherry swap; reflected chords stop at 2^(L+1) - 4 (code weight 2^(lambda+1) - 1); named d_pair 28 -> d 36, "
          f"d = 4 set d_pair 4, tie set 12; nu agree only to the resolution point [{time.time() - t0:.0f} s]")
    # ---- (30): the five-point unit is the 20th power of one chord to within a byte, so it survives the cherry swap ----
    # (30a) [P] (exact computation) R5 in closed form.  P := e_5^2 Q = e1 e3 e4^2 + (e3 + e1 e2) e4 e5 + e2 e5^2 (claim 23, N = 5) is a
    # polynomial in eta (60 terms), and since d(e_5^2) = 0 in characteristic 2, B/2(S) = sum_j y_j^-1 dP/d eta_j exactly.  Substituting
    # eta_j = y_j + 1/y_j and dividing by Vand(y) is exact (this proves (24b)'s diagonal vanishing) and gives R5 as a symmetric polynomial
    # in u_j = 1/y_j with 392 terms, every degree <= 4, total degrees 0, 4, ..., 20, palindromic (u -> 1/u up to u^(4,4,4,4,4)), and on
    # the full diagonal R5(u, ..., u) = (1 + u)^20 -- the same diagonal as the reflected-chord product s_S = prod (1 + u_a u_b).
    # (30b) [P] Weights.  Put u_j = 1 + p + delta_j with p = 1 + u_ref (ord 1, k odd) and delta_j = u_j + u_ref (ord >= 4, k = 1 mod 4)
    # and give p weight 1, delta weight 4 (weights bound orders from below).  Then R5 = p^20 + (terms of weight >= 28): so ord R5 = 20
    # exactly at every five-point set of exponents = 1 mod 4 (claim 24's [T] ord R5 = 20 and claim 27a's char-2 five-point lemma
    # ord B/2(S) = ord Vand(eta_S) are now [P]).  R5 is p^20 to within a byte; s_S is not: 1 + u_a u_b = p^2 + (delta_a + delta_b)(1 + p)
    # + delta_a delta_b sits only 2 ticks above its position terms, which is where (29c) loses its 4.
    # (30c) [P] Hasse weights of R5 in two points q, q': i + j = 1: >= 24; i + j = 2: >= 20; i + j = m >= 2: >= 20 - 4(m - 2); and
    # (d/d delta_q + d/d delta_q') R5 = (delta_q + delta_q') H with H of weight >= 20.
    # (30d) [P] Theorem: delta_r >= 2^(L+1) for every double move (v2 h = v2 h' = L >= 2 < v2(q - q'), any U).  Moving u_q -> u_q x^-h
    # shifts delta_q by A = u_q (x^-h - 1) (ord 2^L), delta_q' by B (ord 2^L), with A + B = (u_q + u_q')(x^-h - 1) + u_q' (x^-h - x^-h')
    # of order >= 2^(L+1).  Exactly R5(S2) - R5(S1) = sum_(i+j>=1) A^i B^j D^[i,j] R5.  First order: A (D_q + D_q') R5 + (A + B) D_q' R5 has
    # order >= 2^L + 2^(L+1) + 20 and >= 2^(L+1) + 24; order m >= 2: >= m 2^L + 20 - 4(m - 2) >= 2^(L+1) + 20 since (m - 2)(2^L - 4) >= 0.
    # With ord R5 = 20 the relative change is >= 2^(L+1).  The spectator-free factor prod_S eta_k^2 = prod x^-2k (1 + x^k)^4 moves at
    # >= min(4 (2^(L+1) - 2), 2^(L+2)) >= 2^(L+1) (the two first-order terms cancel as in (29c), and v2 2(h + h') >= L + 2).  So
    # r_S = R5 / prod_S eta_k^2 agrees to >= 2^(L+1) = delta_s + 4: the pair law's open half (29d) is proved.
    # (30e) Consequence for R2 [P given [T] delta_a != delta_s]: on every cherry-swap pair, d_pair = min(delta_a, delta_r) - min(delta_a,
    # delta_s) >= 0, and >= 4 when the reflected chords resolve.  delta_a = delta_s = 2^(L+1) - 4 would make d_pair negative (the s-pair
    # cancels on, the w-pair stops at delta_a); it never occurs (2727 random double moves in scratch, 200 here; all swap pairs), but is not
    # proved.  Remaining for R2: that inequality on the pure Vandermonde, the cancellation after the pair (N = 9: d - d_pair = -16 seen),
    # and the |U| = 4 single-point moves.
    def gpmul(a, b):
        c = {}
        for m in a:
            for n_ in b:
                k_ = tuple(i + j for i, j in zip(m, n_))
                c[k_] = c.get(k_, 0) ^ 1
        return {k_ for k_, v in c.items() if v}

    def gesym(k_):
        out = set()
        for T in itertools.combinations(range(5), k_):
            out ^= {tuple(int(i in T) for i in range(5))}
        return out

    def gdiv_lin(F, a, b):
        """exact division by (y_a + y_b) over GF(2), nonnegative exponents"""
        groups = {}
        for m in F:
            groups.setdefault(m[a], set()).add(m[:a] + (0,) + m[a + 1:])
        cur, out = set(), set()
        for k_ in range(max(groups), 0, -1):
            cur = groups.get(k_, set()) ^ {tuple(e + (i == b) for i, e in enumerate(m)) for m in cur}
            out ^= {m[:a] + (k_ - 1,) + m[a + 1:] for m in cur}
        assert not (groups.get(0, set()) ^ {tuple(e + (i == b) for i, e in enumerate(m)) for m in cur})
        return out

    E5 = [gesym(k_) for k_ in range(6)]
    P5 = gpmul(gpmul(E5[1], E5[3]), gpmul(E5[4], E5[4])) ^ gpmul(gpmul(E5[3] ^ gpmul(E5[1], E5[2]), E5[4]), E5[5]) \
        ^ gpmul(E5[2], gpmul(E5[5], E5[5]))
    assert len(P5) == 60
    B5 = {}
    for j in range(5):
        for m in P5:
            if m[j] % 2:
                dm = tuple(e - (i == j) for i, e in enumerate(m))
                parts = [[e - 2 * i for i in range(e + 1) if (i & e) == i] for e in dm]
                for combo in itertools.product(*parts):
                    k_ = tuple(c - (i == j) for i, c in enumerate(combo))
                    B5[k_] = B5.get(k_, 0) ^ 1
    B5 = {k_ for k_, v in B5.items() if v}
    shift = [-min(m[i] for m in B5) for i in range(5)]
    R5p = {tuple(e + s_ for e, s_ in zip(m, shift)) for m in B5}
    for a, b in itertools.combinations(range(5), 2):
        R5p = gdiv_lin(R5p, a, b)
    R5u = {tuple(s_ - e for e, s_ in zip(m, shift)) for m in R5p}          # exponents of u = 1/y
    assert len(R5u) == 392 and {e for m in R5u for e in m} == {0, 1, 2, 3, 4} and {sum(m) % 4 for m in R5u} == {0}
    assert {tuple(4 - e for e in m) for m in R5u} == R5u
    diag = {}
    for m in R5u:
        diag[sum(m)] = diag.get(sum(m), 0) ^ 1
    assert {d_ for d_, v in diag.items() if v} == {0, 4, 16, 20}             # (1 + u)^20 = 1 + u^4 + u^16 + u^20
    # numeric cross-check against the harness's five-point forms
    for S in ([1, 9, 17, 49, 69], [9, 41, 77, 149, 197], [5, 21, 133, 141, 253]):
        b, v = five_forms(S)
        R = F2L(0)
        for m in R5u:
            R = R + F2L(1, -sum(k_ * e for k_, e in zip(S, m)))
        assert (R * vandF(S) + b).b == 0 and ord1(R) == 20
    # (30b) the (p, delta) expansion and its weights
    pd = {}
    ex = {e: [(a, b) for a in range(e + 1) for b in range(e - a + 1) if a & b == 0 and (a | b) & (e - a - b) == 0] for e in range(5)}
    for m in R5u:
        for combo in itertools.product(*[ex[e] for e in m]):
            k_ = (sum(a for a, _ in combo),) + tuple(b for _, b in combo)
            pd[k_] = pd.get(k_, 0) ^ 1
    pd = {k_ for k_, v in pd.items() if v}

    def wt(k_):
        return k_[0] + 4 * sum(k_[1:])
    assert min(map(wt, pd)) == 20 and [k_ for k_ in pd if wt(k_) < 28] == [(20, 0, 0, 0, 0, 0)]

    def hasse5(F, q, i):
        out = {}
        for k_ in F:
            if k_[1 + q] >= i and (k_[1 + q] & i) == i:
                kk = list(k_)
                kk[1 + q] -= i
                out[tuple(kk)] = out.get(tuple(kk), 0) ^ 1
        return {k_ for k_, v in out.items() if v}
    hw = {}
    for i in range(5):
        for j in range(5):
            Hd = hasse5(hasse5(pd, 3, i), 4, j)
            hw[(i, j)] = min(map(wt, Hd)) if Hd else 10 ** 6
    assert hw[(1, 0)] >= 24 and hw[(0, 1)] >= 24
    assert all(hw[(i, j)] >= 20 - 4 * (i + j - 2) for i in range(5) for j in range(5) if i + j >= 2)
    Gs = hasse5(pd, 3, 1) ^ hasse5(pd, 4, 1)
    Hs = gdiv_lin({(k_[0], k_[1], k_[2], k_[3], k_[4], k_[5]) for k_ in Gs}, 4, 5)
    assert min(map(wt, Hs)) >= 20
    for L in range(2, 40):                                                     # (30d) bookkeeping for every L
        assert 2 ** L + 2 ** (L + 1) + 20 >= 2 ** (L + 1) + 20 and 2 ** (L + 1) + 24 >= 2 ** (L + 1) + 20
        assert all(m * 2 ** L + 20 - 4 * (m - 2) >= 2 ** (L + 1) + 20 for m in range(2, 9))
        assert min(4 * (2 ** (L + 1) - 2), 2 ** (L + 2)) >= 2 ** (L + 1)
    # (30e) [T] delta_a != delta_s on random double moves
    rnd = random.Random(30)
    seen = 0
    while seen < 200:
        L = rnd.choice([3, 4, 5])
        q1 = rnd.randrange(1, 400, 4)
        q1p = q1 + rnd.choice([1, 3, -1, -3]) * (1 << (L + 1 + rnd.randrange(0, 2)))
        h = rnd.choice([1, 3, 5, -1, -3]) * (1 << L)
        hp = h + rnd.choice([0, 1, 2, -1]) * (1 << (L + 1))
        U = rnd.sample([u for u in range(1, 400, 4) if u not in (q1, q1p, q1 + h, q1p + hp)], 3)
        S1, S2 = U + [q1, q1p], U + [q1 + h, q1p + hp]
        if len(set(S1)) < 5 or len(set(S2)) < 5:
            continue
        a1, a2 = vandF(S1), vandF(S2)
        s1 = s2 = F2L(1)
        for a, b in itertools.combinations(S1, 2):
            s1 = s1 * (F2L(1) + F2L(1, -(a + b)))
        for a, b in itertools.combinations(S2, 2):
            s2 = s2 * (F2L(1) + F2L(1, -(a + b)))
        da, ds = ord1(a1 + a2) - ord1(a1), ord1(s1 + s2) - ord1(s1)
        assert ds == (1 << (L + 1)) - 4 and da != ds
        seen += 1
    print(f"(30) R5 explicit (392 terms, diagonal (1 + u)^20); R5 = p^20 + weight >= 28, so ord R5 = 20 [P]; Hasse weights give "
          f"delta_r >= 2^(L+1) for every double move [P]; d_pair >= 0 given delta_a != delta_s [{time.time() - t0:.0f} s]")
    # ---- (31): the pure Vandermonde never moves at the reflected-chord depth (halving induction) ----
    # (31a) [P] Lemma.  z_j = x^j (classes), a cherry {q, q'} (v2(q - q') = lambda' > lambda) moved by g, g' with v2 g = v2 g' = lambda,
    # kappa := v2(g' - g) >= lambda + 1, any finite U, and R = V(S2)/V(S1) a unit (equal energy).  If lambda >= 1, or lambda = 0 and
    # kappa = 1, then ord(R - 1) != 2^(lambda+1) - 1.  Since a_S = x^10 V(x^j)^4 exactly (x^(k_a) + x^(k_b) = x (x^(j_a) + x^(j_b))^4),
    # delta_a = 4 ord(R - 1) and delta_s = 2^(L+1) - 4 = 4 (2^(lambda+1) - 1): so delta_a != delta_s, the [T] input of (30e).
    # Proof.  Halving: for lambda >= 1 the move keeps parities, and V(S) = (monomial) V(S_even)^2 V(S_odd)^2 Odd(S) with S_r the halved
    # parity classes and Odd the product over odd differences, so R = G^2 N with G the same kind of ratio one level down (moves g/2,
    # g'/2; lambda, lambda', kappa all drop by 1) and N = Odd(S2)/Odd(S1).  R unit => N unit (odd chords have order 1) => G unit.  Each
    # opposite-parity u gives N_u - 1 = aA/(1+A) + bB/(1+B) + ab AB/((1+A)(1+B)) (A = x^(q-u), B = x^(q'-u), a = x^g - 1, b = x^g' - 1):
    # = (a+b) A/(1+A) + b (A+B)/((1+A)(1+B)) + ab AB/((1+A)(1+B)); the middle term is >= 2^lambda + 2^lambda' - 2 >= 2^(lambda+1), the
    # last is a square mod pi^(2^(lambda+1)) of order 2^(lambda+1) - 2 (a, b, AB squares; (1+B)/(1+A) = 1 + O(pi^(2^lambda' - 1))), and
    # (a+b) A/(1+A) (a + b a square of order 2^kappa) reaches order 2^(lambda+1) - 1, odd, only when kappa = lambda + 1 and the number
    # of opposite-parity u is odd.  So mod pi^(2^(lambda+1)), R - 1 = [(G - 1)^2 + C] + O with [.] a square and O that odd term; hence
    # ord(R - 1) = 2^(lambda+1) - 1 forces kappa = lambda + 1, an odd count, and (G - 1)^2 = C to leading order, i.e. ord(G - 1) =
    # 2^lambda - 1 = 2^((lambda-1)+1) - 1 one level down with kappa_G = lambda_G + 1.  Base lambda = 0, kappa = 1: with phi(f) = the
    # pi-coefficient of the unit part (a homomorphism; phi(1 + x^n) = [n = 3 mod 4] for n odd, 0 for n even; phi(x^m) = m mod 2),
    # phi(R) = 1 + #{u = q mod 2} if c := v2(q' - q) >= 2 and 1 + #{u != q mod 2} if c = 1, while equal energy taken mod 4 forces that
    # count to be odd (even-class u contribute 2 resp. 0 mod 4, odd-class 0 resp. 2, the internal chord 2): phi(R) = 0, ord(R - 1) >= 2.
    # [T] lambda = 0 with kappa >= 2 is a genuine exception (ord(R - 1) = 1 occurs), but no deciding swap has lambda = 0: in 4029 deciding
    # cherry swaps (N = 7, 9, 11) the cross distance is single-valued with lambda in {1, 2, 3, 4}.
    # (31b) Consequence [P given that [T]]: d_pair >= 0 on every cherry-swap-decided pair, >= 4 when the reflected chords resolve.
    # [T] The 24 single-point deciding moves (|U| = 4) at N = 9 are all resolved by the Vandermonde (delta_a = 16..56 < delta_s), so
    # d_pair = 0 there, with delta_r >= delta_s; d - d_pair in {0, 4, 12} on them.  Open for R2: why lambda >= 1 and the single-move
    # resolution, and the cancellation after the pair (N = 9: d - d_pair = -16 seen on swaps).
    def vcl(S):
        p = F2L(1)
        for a, b in itertools.combinations(S, 2):
            p = p * (F2L(1, a) + F2L(1, b))
        return p

    def oddpart(S):
        p = F2L(1)
        for a, b in itertools.combinations(S, 2):
            if (a - b) % 2:
                p = p * (F2L(1, a) + F2L(1, b))
        return p

    rnd = random.Random(31)
    seen = {}
    exception = 0
    tries = 0
    while tries < 9000:
        tries += 1
        lam = rnd.choice([0, 0, 1, 2, 3])
        lamp = lam + 1 + rnd.randrange(0, 3)
        kap = lam + 1 + (rnd.random() < 0.3) * rnd.randrange(1, 3)
        q1 = rnd.randrange(0, 300)
        q1p = q1 + rnd.choice([1, 3, -1, -3]) * (1 << lamp)
        g = rnd.choice([1, 3, -1, -3, 5]) * (1 << lam)
        gp = g + rnd.choice([1, -1, 3]) * (1 << kap)
        U = rnd.sample([u for u in range(q1 - 80, q1 + 80) if u not in (q1, q1p, q1 + g, q1p + gp)], rnd.randrange(0, 5))
        S1, S2 = U + [q1, q1p], U + [q1 + g, q1p + gp]
        if len(set(S1)) < len(S1) or len(set(S2)) < len(S2):
            continue
        sh = 400 - min(S1 + S2)
        S1, S2 = [s + sh for s in S1], [s + sh for s in S2]
        V1, V2 = vcl(S1), vcl(S2)
        if ord1(V1) != ord1(V2):
            continue
        dp = ord1(V1 + V2) - ord1(V1)
        if lam == 0 and kap >= 2:
            exception += dp == 1
            continue
        assert dp != (1 << (lam + 1)) - 1, (S1, S2)
        seen[(lam, kap - lam)] = seen.get((lam, kap - lam), 0) + 1
        if lam >= 1:                                          # the halving identity R = G^2 N, exactly
            r = (q1 + sh) % 2
            E1 = [(s - r) // 2 for s in S1 if s % 2 == r]
            E2 = [(s - r) // 2 for s in S2 if s % 2 == r]
            G1, G2 = vcl(E1), vcl(E2)
            N1, N2 = oddpart(S1), oddpart(S2)
            assert (V2 * G1 * G1 * N1 + V1 * G2 * G2 * N2).b == 0
    assert exception >= 1 and all(seen.get((l_, k_), 0) >= 3 for l_ in (1, 2, 3) for k_ in (1, 2)) and seen.get((0, 1), 0) >= 20
    print(f"(31) Vandermonde under a cherry double move: ord(R - 1) != 2^(lambda+1) - 1 on {sum(seen.values())} unit moves "
          f"(halving induction, base phi(R) = 0); lambda = 0, kappa >= 2 exceptions {exception}; so delta_a != delta_s "
          f"[{time.time() - t0:.0f} s]")
    # ---- (32): deciding swaps have lambda >= 1; single-point moves resolve by the Vandermonde ----
    # (32a) [P] Cherry swap energy.  Cherries are pairs of mutually unique nearest points, so every other point u has v2(u - q1) =
    # v2(u - q1') =: mu_u < c1 = v2(q1 - q1') and v2(u - q2) = v2(u - q2') =: nu_u < c2.  Hence, in class units,
    #   E(U + Q1) - E(U + Q2) = 2 sum_u (2^mu_u - 2^nu_u) + 2^c1 - 2^c2.
    # If lambda = 0 (Q1, Q2 of opposite parity) each u has exactly one of mu_u, nu_u equal to 0 and the other >= 1, so each u term is
    # 2 mod 4 and the sum over |U| = 3 is 2 mod 4.  If c1, c2 >= 2 the difference is 2 mod 4.  If c1 = 1, no u can share Q1's parity
    # (it would have mu_u >= 1 = c1), so every term is 2 (1 - 2^nu_u) <= -2 and 2 - 2^c2 <= 0: the difference is negative (c2 = 1
    # symmetric).  So a cherry swap with lambda = 0 always changes the tier: deciding swaps (one tier) have lambda >= 1, which closes the
    # [T] of (31b).  With 29c, 30 and 31: d_pair >= 0 on every cherry-swap-decided pair [P], >= 4 when the reflected chords resolve.
    # (32b) [P] Single-point moves.  C1 = U + p, C2 = U + p' (|U| = 4, v2(p' - p) = lambda, L = lambda + 2), all mu_u = v2(u - p) <
    # lambda (then the energies agree).  Class level: R - 1 = sum_m a^m e_m(w), a = x^h - 1, w_u = 1/(1 + x^(u-p)) of order -2^mu_u;
    # if the top level mu* = max mu_u is held by an odd number of u, sum w_u has order -2^mu* and the m >= 2 terms are deeper, so delta_a
    # = 2^L - 2^(mu*+2) exactly.  The reflected chords: s ratio - 1 = b sigma + (b^m terms of order >= m (2^L - 2)), sigma = sum_u
    # 1/(1 + x^(k_u + k_p)) = tau^2 with four order -1 terms in tau (they cancel): delta_s >= 2^L.  And by (30c) (first-order weight 24)
    # delta_r >= 2^L + 4.  So delta_a < delta_s, delta_r and d_pair = 0.  [T] Random single moves without that parity can have delta_a
    # >= delta_s (about 6 percent), so the deciding geometry matters: of 117 deciding single moves (N = 9, 11) all have mu_u < lambda
    # and lambda in {3, 4}; 90 have an odd top count (covered), 27 have mu = (0, 0, 1, 1), where delta_a < delta_s holds (32 < 44,
    # 56 < 64) [T].
    # (32c) What remains for R2 at an even least tier: with the s-sum's final order attained by the deciding pair, d >= 0 is exactly
    # ord(sum over the other committees of w_S) >= ord S + 4N - 20; the pair contributes d_pair >= 0 [P] but the rest can sit below the
    # pair's w-term (N = 9: d - d_pair = -16 with d = 12), so the residual is a whole-sum statement on the remaining committees.
    def en(S):
        return sum(1 << v2(a - b) for a, b in itertools.combinations(S, 2))

    rnd = random.Random(32)
    lam0 = 0
    for _ in range(1500):
        J = sorted(rnd.sample(range(64), rnd.choice([7, 9])))
        chs = sorted(QJ.ml_mutual_pairs(J))
        for Q1, Q2 in itertools.combinations(chs, 2):
            rest = [p for p in J if p not in Q1 + Q2]
            for U in itertools.combinations(rest, 3):
                mu = [v2(u - Q1[0]) for u in U]
                nu = [v2(u - Q2[0]) for u in U]
                assert mu == [v2(u - Q1[1]) for u in U] and nu == [v2(u - Q2[1]) for u in U]
                c1, c2 = v2(Q1[0] - Q1[1]), v2(Q2[0] - Q2[1])
                diff = en(list(U) + list(Q1)) - en(list(U) + list(Q2))
                assert diff == 2 * sum((1 << m) - (1 << n_) for m, n_ in zip(mu, nu)) + (1 << c1) - (1 << c2)
                if v2(Q1[0] - Q2[0]) == 0:
                    assert diff != 0
                    lam0 += 1
    assert lam0 > 100
    # (32b) single moves with an odd top count
    checked = 0
    while checked < 60:
        lam = rnd.choice([2, 3, 4, 5])
        p = rnd.randrange(0, 200)
        h = rnd.choice([1, 3, -1, 5]) * (1 << lam)
        U = []
        while len(U) < 4:
            u = p + rnd.choice([1, -1, 3, -3, 5]) * (1 << rnd.randrange(0, lam)) + rnd.randrange(-3, 4) * (1 << (lam + 1))
            if u not in U and u not in (p, p + h):
                U.append(u)
        mus = [v2(u - p) for u in U]
        if mus.count(max(mus)) % 2 == 0:
            continue
        sh = 50 - min(U + [p, p + h])
        K1 = [4 * (c + sh) + 1 for c in U + [p]]
        K2 = [4 * (c + sh) + 1 for c in U + [p + h]]
        a1, a2 = vandF(K1), vandF(K2)
        s1 = s2 = F2L(1)
        for a, b in itertools.combinations(K1, 2):
            s1 = s1 * (F2L(1) + F2L(1, a + b))
        for a, b in itertools.combinations(K2, 2):
            s2 = s2 * (F2L(1) + F2L(1, a + b))
        L = lam + 2
        da, ds = ord1(a1 + a2) - ord1(a1), ord1(s1 + s2) - ord1(s1)
        assert da == (1 << L) - (1 << (max(mus) + 2)) and ds >= 1 << L
        if checked < 4:
            (b1, _), (b2, _) = five_forms(K1), five_forms(K2)
            e1 = e2 = F2L(1)
            for k_ in K1:
                e1 = e1 * (F2L(1, k_) + F2L(1, -k_)) * (F2L(1, k_) + F2L(1, -k_))
            for k_ in K2:
                e2 = e2 * (F2L(1, k_) + F2L(1, -k_)) * (F2L(1, k_) + F2L(1, -k_))
            assert agree(b1, a1 * e1, b2, a2 * e2) >= (1 << L) + 4
        checked += 1
    print(f"(32) lambda = 0 cherry swaps change the tier ({lam0} checked), so deciding swaps have lambda >= 1 and d_pair >= 0 [P]; "
          f"single moves with an odd top count: delta_a = 2^L - 2^(mu*+2) < 2^L <= delta_s ({checked}) [{time.time() - t0:.0f} s]")
    # ---- (33): the mu = (0,0,1,1) single moves, and the squeeze component by component ----
    # (33a) [P] Exact pair products.  For two points u1, u2 with p - u1 = d (y = x^d) and u2 = u1 + D, a move p -> p + h gives
    #   (1 + y x^h)(1 + y x^(h-D)) / ((1 + y)(1 + y x^-D)) - 1 = (1 + x^h) [ (1 + x^-D) + (1 + x^h) + (y x^-D - 1)(1 + x^h) ] y / ((1 + y)(1 + y x^-D)).
    # Single move with mu = (0, 0, 1, 1), lambda = v2 h >= 2, the mu = 0 pair at distance A1 = lambda, the mu = 1 pair at A2 (>= 2):
    # the class-level Vandermonde ratio is R = R0 R1 with ord(R0 - 1) = 2^(lambda+1) - 1 (the bracket is 2^lambda + 1: x^-D + x^h is
    # deeper since v2(D + h) > lambda) and ord(R1 - 1) = 2^lambda + 2^A2 - 4 (A2 < lambda), 2^(lambda+1) - 2 (A2 = lambda), 2^(lambda+1) - 4
    # (A2 > lambda).  The reflected chords are Q^2 with Q the same products at the odd points (k_u + k_p)/2 and step 2h: ord(Q0 - 1) =
    # 2^(lambda+2) - 1, ord(Q1 - 1) = 2^(lambda+1) + 2^(A2+1) - 2 (A2 < lambda), >= 2^(lambda+2) - 1 (A2 = lambda), 2^(lambda+2) - 2
    # (A2 > lambda).  So delta_a = 4 ord(R - 1) and delta_s = 2 ord(Q - 1) give delta_s - delta_a = 12, >= 6, 12 in the three cases:
    # delta_a < delta_s, d_pair = 0.  [T] Every deciding (0,0,1,1) move has A1 = lambda (17 of 17 at N = 9); with A1 != lambda delta_a >=
    # delta_s occurs (845 of 5009 random), so the deciding geometry is again what matters.
    # (33b) [T] Components and tie groups.  Split the committee sums into sigma_5 components: the families (the tied least pair merged)
    # and the split-cherry cubes (all committees obtained by flipping every split cherry; 2 or 4 committees), and group the components
    # by their s-order (the levels of the tournament).  On 87 sets (N = 7: 62, N = 9: 25) every group whose level lies below ord S
    # cancels to >= ord S in the s-sum, and every group's w-sum lies >= ord S + 4N - 20, so d >= min over groups of (w-order - ord S -
    # 4N + 20) >= 0.  Example (5,9,149,165,173,221,253): the deciding pair at level 124 (d_pair 12) and a second group at level 132 (one
    # family and three cubes) that cancels to 212 in s but only 196 in w (16 lower), still above ord S = 136; this is the kind of group
    # behind d - d_pair = -16 at N = 9.  Families never have w below s (single committees by 27a/30b [P], swap pairs by 29-32 [P]);
    # cubes do in 11 of 193 (8 below), and groups do, but each stays >= ord S.  So the residual of R2 is a group bound: every tie group
    # of the tournament, and every split-cherry cube, keeps its w-sum at or above the least level's final s-order.  [D] Parity: d = 4 ord_T sigma_5 mod 8 (29f); [T] d > 0 exactly when
    # ord_T sigma_5 is odd (60 random seven-point sets), as in o026qo claim 43.
    rnd = random.Random(33)
    cases = {}
    while sum(cases.values()) < 45:
        lam = rnd.choice([2, 3, 4, 5])
        A2 = rnd.choice([2, 3, 4, 5, 6, 7])
        odd = lambda: rnd.choice([1, 3, 5, 7, -1, -3, 9, 11])
        p = 300
        pp = p + (1 << lam) * odd()
        b = odd()
        U0 = [p + b, p + b + (1 << lam) * odd()]
        dd = odd()
        U1 = [p + 2 * dd, p + 2 * dd + (1 << A2) * odd()]
        U = U0 + U1
        if len(set(U + [p, pp])) < 6 or v2(U1[0] - U1[1]) != A2 or v2(U0[0] - U0[1]) != lam:
            continue
        K1 = [4 * c + 1 for c in U + [p]]
        K2 = [4 * c + 1 for c in U + [pp]]
        a1, a2 = vandF(K1), vandF(K2)
        s1 = s2 = F2L(1)
        for a, b_ in itertools.combinations(K1, 2):
            s1 = s1 * (F2L(1) + F2L(1, a + b_))
        for a, b_ in itertools.combinations(K2, 2):
            s2 = s2 * (F2L(1) + F2L(1, a + b_))
        da, ds = ord1(a1 + a2) - ord1(a1), ord1(s1 + s2) - ord1(s1)
        case = (A2 > lam) - (A2 < lam)
        dprime = {-1: (1 << lam) + (1 << A2) - 4, 0: (1 << (lam + 1)) - 2, 1: (1 << (lam + 1)) - 4}[case]
        qlow = {-1: (1 << (lam + 1)) + (1 << (A2 + 1)) - 2, 0: (1 << (lam + 2)) - 1, 1: (1 << (lam + 2)) - 2}[case]
        assert da == 4 * dprime and ds >= 2 * qlow and da < ds, (lam, A2, U, p, pp, da, ds)
        if case != 0:
            assert ds == 2 * qlow
        cases[case] = cases.get(case, 0) + 1
    assert all(cases.get(c_, 0) >= 5 for c_ in (-1, 0, 1))

    def comps33(ks):
        J = [(k_ - 1) // 4 for k_ in ks]
        pos = {j: i for i, j in enumerate(J)}
        Js = sorted(J)
        chs = sorted(QJ.ml_mutual_pairs(Js))
        inch = {p_ for c_ in chs for p_ in c_}
        X = [p_ for p_ in Js if p_ not in inch]
        F = fams29(chs, X)
        ms = min(v for _, v in F)
        out, used, tie = [], set(), set()
        for cs, v in F:
            sel = {tuple(sorted(pos[p_] for p_ in C)) for C in cs}
            used |= sel
            if v == ms:
                tie |= sel
            else:
                out.append(("family", sel))
        out.append(("least", tie))
        cubes = {}
        for idx in itertools.combinations(range(len(ks)), 5):
            if idx in used:
                continue
            C = {J[i] for i in idx}
            split = tuple(c_ for c_ in chs if len(C & set(c_)) == 1)
            rest = frozenset(C - {p_ for c_ in split for p_ in c_})
            cubes.setdefault((split, rest), set()).add(idx)
        out += [("cube", sel) for sel in cubes.values()]
        return out

    for ks in (named, [9, 33, 41, 77, 149, 193, 197], [5, 9, 149, 165, 173, 221, 253]):
        N = len(ks)
        eta = [F2L(1, k_) + F2L(1, -k_) for k_ in ks]
        t_, w_ = {}, {}
        for idx in itertools.combinations(range(N), 5):
            b, v = five_forms([ks[i] for i in idx])
            w = b
            for k_ in range(N):
                if k_ not in idx:
                    w = w * eta[k_] * eta[k_]
            t_[idx], w_[idx] = v, w
        St, Wt = F2L(0), F2L(0)
        for idx in t_:
            St, Wt = St + t_[idx], Wt + w_[idx]
        oS, d = ord1(St), ord1(Wt) - ord1(St) - (4 * N - 20)
        mins, levels = [], {}
        for kind, sel in comps33(ks):
            s_, ww = F2L(0), F2L(0)
            for idx in sel:
                s_, ww = s_ + t_[idx], ww + w_[idx]
            if kind != "cube" and s_.b and ww.b:
                assert ord1(ww) - (4 * N - 20) >= ord1(s_)          # families never fall below their own s-order
            if s_.b:
                levels.setdefault(ord1(s_), set()).update(sel)
        for lev, sel in levels.items():                             # tie groups: components sharing an s-order
            s_, ww = F2L(0), F2L(0)
            for idx in sel:
                s_, ww = s_ + t_[idx], ww + w_[idx]
            if s_.b:
                assert ord1(s_) >= oS
            if ww.b:
                assert ord1(ww) - (4 * N - 20) >= oS
                mins.append(ord1(ww) - (4 * N - 20) - oS)
        assert d >= min(mins) >= 0 and d % 8 == ((oS - 20) // 4 % 2) * 4
    print(f"(33) (0,0,1,1) single moves: delta_s - delta_a = 12 / >= 6 / 12 [P] ({cases}); tie groups of components cancel to "
          f">= ord S in s and stay >= ord S in w on the three test sets [{time.time() - t0:.0f} s]")
    # ---- (34): the (0,0,1,1) table for every A1, split-cherry cubes, and the level-132 square ----
    # (34a) [P] With the pair identity of (33a), a (0,0,1,1) single move (lambda >= 2) has R = R0 R1, Q = Q0 Q1 and
    #   r0 = ord(R0 - 1) = 2^lambda + 2^A1 - 2, 2^(lambda+1) - 1, 2^(lambda+1) - 2      (A1 <, =, > lambda)
    #   r1 = ord(R1 - 1) = 2^lambda + 2^A2 - 4, 2^(lambda+1) - 2, 2^(lambda+1) - 4      (A2 <, =, > lambda)
    #   q0 = ord(Q0 - 1) = 2 r0 + 2, 2 r0 + 1, 2 r0 + 2;  q1 = ord(Q1 - 1) = 2 r1 + 6, >= 2 r1 + 3, 2 r1 + 6.
    # So delta_s >= 2 min(q0, q1) >= 4 min(r0, r1) + 2, and delta_a = 4 min(r0, r1) whenever r0 != r1: delta_a < delta_s.  r0 = r1
    # happens exactly for (A1, A2) = (1, 2) with lambda >= 3, (A1 > lambda, A2 = lambda), and lambda = 2 with (1, > 2); there the two
    # Vandermonde pairs cancel each other and delta_a >= delta_s occurs.  [T] No deciding (0,0,1,1) move lies in that set (all 17 at
    # N = 9 have A1 = lambda); a structural reason (the sigma_5 family tie) is not given here.
    # (34b) [P] One-split cubes are single moves of a cherry point to its partner (lambda = c, the inner distance; |U| = 4; every other
    # point is nearer neither, so mu_u < c): s_cube = T_c + min(delta_a, delta_s), w_cube = T_c + min(delta_a, delta_r) with delta_r >=
    # 2^L + 4 (30c), so w_cube >= min(s_cube, T_c + 2^L + 4): the w-loss is at most s_cube - T_c - 2^L - 4.  [T] T_c + sum 2^(L_i) + 4
    # >= ord S for every cube on 52 sets (42 at N = 7, 10 at N = 9; 559 cubes), so a one-split cube with s_cube >= ord S has w_cube >= ord S.
    # [P] A multi-split cube is a sum of one-split pairs along any split cherry i, so w_cube >= min over those pairs of min(s(pair),
    # T_c + 2^(L_i) + 4); [T] for some i this is >= ord S on 208 of 216 multi-split cubes; the other 8 need the next level (pairs of
    # pairs), where only the bound w >= that minimum is in hand.
    # (34c) [T] The level-132 group of the tie set (5,9,149,165,173,221,253) is a square: its four components (a family, a two-split cube,
    # two one-split cubes) have equal s and w orders for every proper sub-sum (pairs at 148 and 172, triples at 132); only the full
    # four-term sum differs, 212 in s against 196 in w.  This is claim 14's square (the units lose bytes across a square, not along an
    # edge).  The split {family + two-split cube} + {two one-split cubes} has both halves at 172 in both sums, so the group's w-sum is
    # >= 172 > ord S = 136: the group bound holds through that pairing, with margin 36, while the square itself costs 16.
    rnd = random.Random(34)
    seen34 = {}
    while sum(seen34.values()) < 60:
        lam = rnd.choice([2, 3, 4])
        A1 = rnd.choice([1, 2, 3, 4, 5, 6])
        A2 = rnd.choice([2, 3, 4, 5, 6])
        odd = lambda: rnd.choice([1, 3, 5, 7, -1, -3, 9, 11])
        p = 300
        pp = p + (1 << lam) * odd()
        b = odd()
        U0 = [p + b, p + b + (1 << A1) * odd()]
        dd = odd()
        U1 = [p + 2 * dd, p + 2 * dd + (1 << A2) * odd()]
        U = U0 + U1
        if len(set(U + [p, pp])) < 6 or v2(U1[0] - U1[1]) != A2 or v2(U0[0] - U0[1]) != A1:
            continue
        K1 = [4 * c_ + 1 for c_ in U + [p]]
        K2 = [4 * c_ + 1 for c_ in U + [pp]]
        a1, a2 = vandF(K1), vandF(K2)
        s1 = s2 = F2L(1)
        for a, b_ in itertools.combinations(K1, 2):
            s1 = s1 * (F2L(1) + F2L(1, a + b_))
        for a, b_ in itertools.combinations(K2, 2):
            s2 = s2 * (F2L(1) + F2L(1, a + b_))
        da, ds = ord1(a1 + a2) - ord1(a1), ord1(s1 + s2) - ord1(s1)
        c0, c1 = (A1 > lam) - (A1 < lam), (A2 > lam) - (A2 < lam)
        r0 = {-1: (1 << lam) + (1 << A1) - 2, 0: (1 << (lam + 1)) - 1, 1: (1 << (lam + 1)) - 2}[c0]
        r1 = {-1: (1 << lam) + (1 << A2) - 4, 0: (1 << (lam + 1)) - 2, 1: (1 << (lam + 1)) - 4}[c1]
        q0 = 2 * r0 + (1 if c0 == 0 else 2)
        q1 = 2 * r1 + (3 if c1 == 0 else 6)
        assert ds >= 2 * min(q0, q1)
        if q0 != q1 and c1 != 0:
            assert ds == 2 * min(q0, q1)
        if r0 != r1:
            assert da == 4 * min(r0, r1) and da < ds
            key = "r0 != r1"
        else:
            assert (A1, A2) == (1, 2) or (A1 > lam and A2 == lam) or (lam == 2 and A1 == 1 and A2 > 2)
            key = ("tie", da >= ds)
        seen34[key] = seen34.get(key, 0) + 1
    assert seen34.get("r0 != r1", 0) >= 30 and seen34.get(("tie", True), 0) >= 1
    # (34b), (34c) on the tie set and the named set
    for ks in ([5, 9, 149, 165, 173, 221, 253], named):
        N = len(ks)
        eta = [F2L(1, k_) + F2L(1, -k_) for k_ in ks]
        t_, w_ = {}, {}
        for idx in itertools.combinations(range(N), 5):
            b, v = five_forms([ks[i] for i in idx])
            w = b
            for k_ in range(N):
                if k_ not in idx:
                    w = w * eta[k_] * eta[k_]
            t_[idx], w_[idx] = v, w
        St = F2L(0)
        for idx in t_:
            St = St + t_[idx]
        oS = ord1(St)
        J = [(k_ - 1) // 4 for k_ in ks]
        Js = sorted(J)
        chs = sorted(QJ.ml_mutual_pairs(Js))

        def osum(sel, d_):
            s_ = F2L(0)
            for idx in sel:
                s_ = s_ + d_[idx]
            return ord1(s_) - (4 * N - 20 if d_ is w_ else 0) if s_.b else 10 ** 6
        comps = comps33(ks)
        for kind, sel in comps:
            if kind != "cube":
                continue
            C0 = {J[i] for i in next(iter(sel))}
            split = [c_ for c_ in chs if len(C0 & set(c_)) == 1]
            Tc = ord1(t_[next(iter(sel))])
            assert Tc + sum(1 << (v2(a - b) + 2) for a, b in split) + 4 >= oS
            if len(split) == 1:
                assert osum(sel, w_) >= min(osum(sel, t_), Tc + (1 << (v2(split[0][0] - split[0][1]) + 2)) + 4)
        if ks[0] == 5:
            lev = [sel for kind, sel in comps if osum(sel, t_) == 132]
            assert len(lev) == 4
            whole = set().union(*lev)
            assert (osum(whole, t_), osum(whole, w_)) == (212, 196) and oS == 136
            for r in (1, 2, 3):
                for sub in itertools.combinations(range(4), r):
                    sel = set().union(*[lev[i] for i in sub])
                    assert osum(sel, t_) == osum(sel, w_)
            halves = sorted((osum(lev[i] | lev[j], t_), osum(lev[i] | lev[j], w_)) for i, j in itertools.combinations(range(4), 2))
            assert (172, 172) in halves
    print(f"(34) (0,0,1,1) table for all A1: delta_a < delta_s unless r0 = r1 ({seen34}); one-split cubes w >= min(s, T_c + 2^L + 4); "
          f"level-132 square 212 vs 196 with halves at 172 [{time.time() - t0:.0f} s]")
    # ---- (35): the certificate in moment form, and its Box square root ----
    # (35a) [P] Leave-one-out form.  From B/2 = e_N^2 D(Q) (claim 23; o026qo claims 27-28) with D(e_N^2) = 0 in characteristic 2 and
    # d_j e1 = 1, d_j e2 = e1 + eta_j, d_j e3 = e2 + e1 eta_j + eta_j^2, d_j eps = 1/eta_j^2, d_j eps^2 = 0, one finds
    #   d_j Q = s (eps^(j))^2 + (1 + eps e1) e1^(j) eta_j eps^(j)       (eps^(j) = eps + 1/eta_j, e1^(j) = e1 + eta_j, s = e3 + e1 e2),
    # and with e_N eps^(j) = eta_j e_{N-2}^(j), e_N (1 + eps e1) = g := e_N + e1 e_{N-1}:
    #   dP/d eta_j = eta_j^2 e_{N-2}^(j) [s e_{N-2}^(j) + g e_1^(j)]   (P = e_N^2 Q),   B/2 = sum_j y_j^-1 dP/d eta_j.
    # Summing with M_i = sum_j eta_j^i / y_j gives the M-form  B/2 = s (e_{N-1}^2 M0 + e_N^2 M_{-2}) + g (e1 e_N M0 + g M1 + e_{N-1} M2).
    # The weights 1/y_j may be shifted by c + c' eta_j for any c, c' (sum_j d_j Q = 0, and sum_j eta_j d_j Q = 2Q = 0, Q being
    # homogeneous of degree 2); in particular B/2 is unchanged under y -> 1/y.
    # (35b) [P] Box square root.  With b_j = Box_kj (symmetric box), u = x + 1/x, eta_j = u b_j^2, and P homogeneous of degree 2N + 2
    # over F2, dP/d eta_j at eta = u b^2 is u^(2N+1) (dP/d eta_j)(b)^2; and 1/y_j = x z_j^2 with z_j = x^-(k_j+1)/2.  Hence
    #   B/2 = x u^(2N+1) Lambda^2,   Lambda = sum_j z_j (dP/d eta_j)(b),      and  S mod 2 = u^10 sigma5(b)^2,
    # so  d = 2 (ord Lambda - ord sigma5(b) + 1):  the 4N - 20 is pure Frobenius bookkeeping (2 (2N+1) against 20), and R2 at stable
    # levels is  ord Lambda >= ord sigma5(b) - 1  with no constant left.  [P] s = e3 + e1 e2 = p3 + p1^3 is translation invariant and
    # equals P3, the centred third moment of o026qr claim 3; g is not translation invariant.  z_j is a root of x z^2 + (1 + x) b_j z + 1
    # (the other root is 1/(x z_j)), so Lambda = sum_j zeta(b_j) d_j P(b) is a derivation with a one-body algebraic weight.
    # (35c) [T] Which terms set ord Lambda: in Box variables the five M-form terms lie 7 to 99 below ord Lambda on 30 random sets and
    # cancel (plain weights: a four-way tie of s e_{N-1}^2 M0, s e_N^2 M_{-2}, g e1 e_N M0, g e_{N-1} M2; centred weights z + sum z: a
    # two-way tie of s e_N^2 M_{-2} and g e_{N-1} M2).  M_{-2} does not carry the 4N - 20 (the Frobenius degree does), and no centring
    # tried aligns the B-side leading terms with P3, P5, P7.
    # (35d) [T] The tropical FRI probe (o026qr claim 11): diameter leaves l_r = v2(C_r - C_(r+n)) of the formal B_J and S1 reproduce the
    # excess 68, 36, 36, 36 (named set, n = 64..512) and 12 (tie set, every n); at stable levels the minimal B-leaf is 1 (24 resp. 72
    # leaves at n = 256, 512 for the named set; 32, 60 for the tie set) and the minimal S1-leaf 0.  The tie-set structure (d - d_pair
    # = -16, the level-132 square) has no signature in the leaves: the leaves are totals of the committee sums.
    # (35e) [D] Critique of the tournament frame for R2: tropical FRI is a lossless re-encoding (with the negacyclic correction,
    # v(G) = n cont_2 + ord_(x+1)(primitive part mod 2)); at stable levels it is the Lucas weight of the mod-2 support (claim 26), the same
    # layer as B/2 mod 2.  The cancellations R2 needs -- pairs, cubes, squares -- are XOR cancellations among the leaves of the committee
    # summands, upstream of the tie rule; the tournament compares within one polynomial, R2 between two.
    def esym_list(vals, m):
        e_ = [F2L(1)] + [F2L(0)] * m
        for v_ in vals:
            for r in range(m, 0, -1):
                e_[r] = e_[r] + v_ * e_[r - 1]
        return e_

    def boxF(k_):
        h_ = (k_ - 1) // 2
        r = F2L(0)
        for i in range(-h_, h_ + 1):
            r = r + F2L(1, i)
        return r

    def dPj(vals, j):
        N_ = len(vals)
        e_ = esym_list(vals, N_)
        s_, g_ = e_[3] + e_[1] * e_[2], e_[N_] + e_[1] * e_[N_ - 1]
        ej = esym_list([vals[i] for i in range(N_) if i != j], N_ - 1)
        return vals[j] * vals[j] * ej[N_ - 2] * (s_ * ej[N_ - 2] + g_ * ej[1])

    rnd = random.Random(35)
    uu = F2L(1, 1) + F2L(1, -1)
    dl = []
    for ks in [named, [5, 9, 149, 165, 173, 221, 253], [9, 33, 41, 77, 149, 193, 197]] + \
            [sorted(rnd.sample(range(1, 256, 4), rnd.choice([5, 7, 9, 11]))) for _ in range(5)]:
        N = len(ks)
        B2, Sm, F = char2_forms(ks)
        eta = [F2L(1, k_) + F2L(1, -k_) for k_ in ks]
        e = esym_list(eta, N)
        s, g = e[3] + e[1] * e[2], e[N] + e[1] * e[N - 1]
        loo, M0, M1, M2, Mm2 = F2L(0), F2L(0), F2L(0), F2L(0), F2L(0)
        for j, k_ in enumerate(ks):
            yi = F2L(1, -k_)
            loo = loo + yi * dPj(eta, j)
            oth = F2L(1)
            for i in range(N):
                if i != j:
                    oth = oth * eta[i]
            M0, M1, M2, Mm2 = M0 + yi, M1 + eta[j] * yi, M2 + eta[j] * eta[j] * yi, Mm2 + yi * oth * oth
        assert (loo + B2).b == 0                                                         # (35a) leave-one-out
        assert (s * (e[N - 1] * e[N - 1] * M0 + Mm2) + g * (e[1] * e[N] * M0 + g * M1 + e[N - 1] * M2) + B2).b == 0   # M-form
        b = [boxF(k_) for k_ in ks]
        Lam = F2L(0)
        for j, k_ in enumerate(ks):
            Lam = Lam + F2L(1, -(k_ + 1) // 2) * dPj(b, j)
        up = F2L(1)
        for _ in range(2 * N + 1):
            up = up * uu
        assert (F2L(1, 1) * up * Lam * Lam + B2).b == 0                                  # (35b) B/2 = x u^(2N+1) Lambda^2
        s5 = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p_ = F2L(1)
            for a, c_ in itertools.combinations(T, 2):
                p_ = p_ * (b[a] + b[c_])
            s5 = s5 + p_
        u10 = F2L(1)
        for _ in range(10):
            u10 = u10 * uu
        assert (u10 * s5 * s5 + Sm).b == 0
        d = ord1(B2) - ord1(Sm) - (4 * N - 20)
        assert d == 2 * (ord1(Lam) - ord1(s5) + 1)
        eb = esym_list(b, N)
        bar = F2L(0)
        for t_ in b:
            bar = bar + t_
        P3 = F2L(0)
        for t_ in b:
            P3 = P3 + (t_ + bar) * (t_ + bar) * (t_ + bar)
        assert (eb[3] + eb[1] * eb[2] + P3).b == 0                                       # s = P3
        dl.append(d)
    assert dl[:3] == [36, 12, 4]
    # (35c) on the named set: Box M-form terms (plain and centred weights) against ord Lambda = 83
    b = [boxF(k_) for k_ in named]
    eb = esym_list(b, 7)
    sb, gb = eb[3] + eb[1] * eb[2], eb[7] + eb[1] * eb[6]
    zs = [F2L(1, -(k_ + 1) // 2) for k_ in named]
    zbar = F2L(0)
    for t_ in zs:
        zbar = zbar + t_
    LamN = F2L(0)
    for j in range(7):
        LamN = LamN + zs[j] * dPj(b, j)
    assert ord1(LamN) == 83
    for centred, want in ((False, [20, 20, 20, 40, 20]), (True, [None, 40, None, 59, 40])):
        z_ = [t_ + zbar for t_ in zs] if centred else zs
        Mb = [F2L(0)] * 3
        Mm = F2L(0)
        for j in range(7):
            Mb = [Mb[0] + z_[j], Mb[1] + z_[j] * b[j], Mb[2] + z_[j] * b[j] * b[j]]
            oth = F2L(1)
            for i in range(7):
                if i != j:
                    oth = oth * b[i]
            Mm = Mm + z_[j] * oth * oth
        terms = [sb * eb[6] * eb[6] * Mb[0], sb * Mm, gb * eb[1] * eb[7] * Mb[0], gb * gb * Mb[1], gb * eb[6] * Mb[2]]
        tot = F2L(0)
        for t_ in terms:
            tot = tot + t_
        assert (tot + LamN).b == 0 and [ord1(t_) if t_.b else None for t_ in terms] == want
    # (35d) tropical FRI probe
    INF = 10 ** 9

    def tour35(lp, n):
        R = 2 * n
        C = [0] * R
        for idx, c_ in enumerate(lp.a):
            C[(idx + lp.off) % R] += int(c_)

        def val(ix, Rl):
            if Rl == 2:
                dd = (C[ix[0]] - C[ix[1]]) % MODF
                return INF if dd == 0 else v2(dd)
            a_, b_ = val(ix[0::2], Rl // 2), val(ix[1::2], Rl // 2)
            if a_ == b_:
                return INF if a_ == INF else 2 * a_ + 1
            return 2 * min(a_, b_)
        leaves = []
        for r in range(n):
            dd = (C[r] - C[r + n]) % MODF
            leaves.append(INF if dd == 0 else v2(dd))
        return val(list(range(R)), R), leaves
    probe = {}
    for ks in (named, [5, 9, 149, 165, 173, 221, 253]):
        FB, FS = formal_B(ks), formal_S(ks)
        for n in (64, 128, 256, 512):
            vB, lB = tour35(FB, n)
            vS, lS = tour35(FS, n)
            probe[(ks[0], n)] = (vB - vS - (28 + n - 20), min(lB), lB.count(min(lB)), min(lS))
    assert [probe[(1, n)][0] for n in (64, 128, 256, 512)] == [68, 36, 36, 36]
    assert [probe[(5, n)][0] for n in (64, 128, 256, 512)] == [12, 12, 12, 12]
    assert probe[(1, 256)][1:] == (1, 24, 0) and probe[(1, 512)][1:] == (1, 72, 0)
    assert probe[(5, 256)][1:] == (1, 32, 0) and probe[(5, 512)][1:] == (1, 60, 0)
    print(f"(35) B/2 in leave-one-out and moment form; B/2 = x u^(2N+1) Lambda^2, S = u^10 sigma5(b)^2, d = 2(ord Lambda - ord sigma5 + 1) "
          f"(d = {dl}); s = P3; FRI probe excesses 68/36/36/36 and 12 [{time.time() - t0:.0f} s]")
    # ---- (36): R2 is not a derivative of sigma5 ----
    # (36a) [T] D_z sigma5 = sum_j z_j d sigma5/d b_j (z_j = x^-(k_j+1)/2, the weights of Lambda) is deeper than sigma5(b): ord D_z sigma5
    # >= ord sigma5 + 1 on every set tried (excess 1, 3, 7, 11, 23 on 33 sets), while ord Lambda = ord sigma5 - 1 exactly when d = 0.
    # (36b) [X] Hence no decomposition P = sigma5 A + C (A a polynomial in the Box points) routes R2 through D_z sigma5: D_z(sigma5 A) =
    # A D_z sigma5 + sigma5 D_z A has order >= ord sigma5, so on aligned sets the leading tick of Lambda comes from D_z C, the non-sigma5
    # part of P (g and the leave-one-out factors e_{N-2}^(j); s = P3 is shared).  Termwise, D_z sigma5 = P7 D_z P3 + P3 D_z P7 with ord
    # D_z P_m = ord P_m, but sigma5 sits far below P3 + P7 (named: 20, 24, 28 against 66), so valuations of the moments do not bound it.
    # (36c) [T] ord Lambda is odd (= ord sigma5 - 1 + d/2, d = 0 mod 4): writing Lambda = A^2 + x B^2 the odd part leads, so ord Lambda =
    # 1 + ord Lambda', Lambda' = d Lambda/dx = B^2, and R2 <=> ord(d Lambda/dx) >= ord sigma5(b) - 2.
    # (36d) [T] The twist tau = x d sigma5/dx (odd part of sigma5): ord tau - ord sigma5 is even (0, 2, 6, 10, 22) and Lambda + tau is never
    # deeper than both.  Table (ord sigma5(b), ord Lambda, ord D_z sigma5, ord tau, d): named 66, 83, 67, 66, 36; tie set 58, 63, 59, 58, 12;
    # d = 4 set 50, 51, 51, 50, 4.
    def dsig5_36(b, z):
        N_ = len(b)
        tot = F2L(0)
        for S in itertools.combinations(range(N_), 5):
            for j in S:
                p_ = F2L(1)
                for a, c_ in itertools.combinations(S, 2):
                    if j not in (a, c_):
                        p_ = p_ * (b[a] + b[c_])
                oth = [c_ for c_ in S if c_ != j]
                q_ = F2L(0)
                for c_ in oth:
                    qq = F2L(1)
                    for c2 in oth:
                        if c2 != c_:
                            qq = qq * (b[j] + b[c2])
                    q_ = q_ + qq
                tot = tot + z[j] * p_ * q_
        return tot

    def xderiv(p_):
        r = 0
        for i in range(p_.b.bit_length()):
            if (p_.b >> i) & 1 and (i + p_.s) % 2:
                r |= 1 << i
        return F2L(r, p_.s - 1)

    def oddpart(p_):
        r = 0
        for i in range(p_.b.bit_length()):
            if (p_.b >> i) & 1 and (i + p_.s) % 2:
                r |= 1 << i
        return F2L(r, p_.s)

    rnd = random.Random(36)
    table = {}
    for ks in [named, [5, 9, 149, 165, 173, 221, 253], [9, 33, 41, 77, 149, 193, 197]] + \
            [sorted(rnd.sample(range(1, 256, 4), 7)) for _ in range(5)]:
        N = len(ks)
        b = [boxF(k_) for k_ in ks]
        z = [F2L(1, -(k_ + 1) // 2) for k_ in ks]
        s5 = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p_ = F2L(1)
            for a, c_ in itertools.combinations(T, 2):
                p_ = p_ * (b[a] + b[c_])
            s5 = s5 + p_
        Lam = F2L(0)
        for j in range(N):
            Lam = Lam + z[j] * dPj(b, j)
        o5, oL, oD = ord1(s5), ord1(Lam), ord1(dsig5_36(b, z))
        tau = oddpart(s5)
        oT = ord1(tau)
        d = 2 * (oL - o5 + 1)
        assert oD >= o5 + 1 and oL % 2 == 1 and d >= 0 and d % 4 == 0
        if d == 0:
            assert oL == o5 - 1
        assert ord1(xderiv(Lam)) == oL - 1                       # odd part leads: ord Lambda = 1 + ord Lambda'
        assert (oT - o5) % 2 == 0 and ord1(Lam + tau) == min(oL, oT)
        table[tuple(ks)] = (o5, oL, oD, oT, d)
    t1, t2, t3 = table[tuple(named)], table[(5, 9, 149, 165, 173, 221, 253)], table[(9, 33, 41, 77, 149, 193, 197)]
    assert t1 == (66, 83, 67, 66, 36) and t2 == (58, 63, 59, 58, 12) and t3 == (50, 51, 51, 50, 4)
    print(f"(36) D_z sigma5 >= sigma5 + 1, Lambda = sigma5 - 1 when aligned: no sigma5-route; ord Lambda odd, R2 <=> ord Lambda' >= "
          f"ord sigma5 - 2; table named/tie/d4 = {t1}, {t2}, {t3} [{time.time() - t0:.0f} s]")
    # ---- (37): Taylor pieces of P in the mean, and the Wronskian form of R2 ----
    # (37a) [P] Only even pieces.  With b_j = w_j + bbar (bbar = sum b, so sum w = 0 for N odd), P(w + t) = sum_k t^k H_k(w) with
    # H_k = Delta^[k] P (Hasse derivatives along the diagonal Delta = sum_j d_j).  D0 P = Delta P = 0, and Delta^[1] Delta^[2m] =
    # (2m + 1) Delta^[2m+1] = Delta^[2m+1] in characteristic 2, so every odd piece vanishes: P(w + bbar) = sum_m bbar^(2m) H_2m(w).  With
    # centred weights zeta_j = z_j + zbar (allowed, sum_j d_j P = 0), Lambda = sum_m bbar^(2m) D_zeta H_2m(w); bbar is a unit.
    # (37b) [T] (Schwartz-Zippel at random points of GF(2^31) on the hyperplane sum w = 0, coefficients solved in the basis of products of
    # e_k, k >= 2) the pieces are universal e-polynomials: H_(2N-4) = e3^2 (N = 1 mod 4), H_(2N-6) = e3 e5, H_(2N-8) = e7 e3 + e5^2 + e5 e3 e2 +
    # e4 e3^2 = sigma5 (N = 3 mod 4; sigma5 + e5^2 for N = 1 mod 4), i.e. sigma5 = e3 X + e5^2 with X = e7 + e2 e5 + e3 e4 (e3 = P3);
    # for N = 7: H4 = e7 e3 e2 + e6 e3^2 + e5^2 e2 + e5 e4 e3, H2 = e7^2 + e7 e4 e3 + e6 e5 e3, H0 = e7^2 e2 + e7 e6 e3.
    # (37c) [T] Termwise: ord D_zeta H_2m >= ord sigma5 - 1 for every m on 33 sets (N = 7, 9); on the 29 aligned sets the top term decides,
    # D_zeta(e3 e5) at exactly ord sigma5 - 1; ord D_zeta e3 = ord e3, ord D_zeta e5 = ord e5, and pi D_zeta(e3 e5) + sigma5 cancels only 2
    # to 18 beyond sigma5 (no deep identity).
    # (37d) [D] So R2 follows from the termwise bound, whose hardest case is the Wronskian bound
    #   ord(e5 D_zeta e3 + e3 D_zeta e5) >= ord(e3 X + e5^2) - 1,   zeta_j a root of x zeta^2 + (1 + x) b_j zeta + 1 (centred).
    def tay_pieces(w, zeta, N):
        """coefficients [t^k] and [t^k eps] of P(w + t + eps zeta) over F2L[t, eps]/(eps^2): (H_k, D_zeta H_k)"""
        def mul(a, b_):
            r = {}
            for (i, e_), u_ in a.items():
                for (j, f_), v_ in b_.items():
                    if e_ + f_ > 1:
                        continue
                    k_ = (i + j, e_ + f_)
                    r[k_] = r[k_] + u_ * v_ if k_ in r else u_ * v_
            return r

        def add(a, b_):
            r = dict(a)
            for k_, v_ in b_.items():
                r[k_] = r[k_] + v_ if k_ in r else v_
            return r
        e_ = [{(0, 0): F2L(1)}] + [{} for _ in range(N)]
        for j in range(N):
            v_ = {(0, 0): w[j], (1, 0): F2L(1), (0, 1): zeta[j]}
            for r in range(N, 0, -1):
                e_[r] = add(e_[r], mul(v_, e_[r - 1]))
        P_ = add(add(mul(mul(e_[1], e_[3]), mul(e_[N - 1], e_[N - 1])), mul(mul(add(e_[3], mul(e_[1], e_[2])), e_[N - 1]), e_[N])),
                 mul(e_[2], mul(e_[N], e_[N])))
        return ({k_: P_.get((k_, 0), F2L(0)) for k_ in range(2 * N + 3)}, {k_: P_.get((k_, 1), F2L(0)) for k_ in range(2 * N + 3)})

    rnd = random.Random(37)
    aligned_top = 0
    for ks in [named, [5, 9, 149, 165, 173, 221, 253], [9, 33, 41, 77, 149, 193, 197]] + \
            [sorted(rnd.sample(range(1, 256, 4), 7)) for _ in range(4)]:
        N = len(ks)
        b = [boxF(k_) for k_ in ks]
        z = [F2L(1, -(k_ + 1) // 2) for k_ in ks]
        bbar, zbar = F2L(0), F2L(0)
        for t_ in b:
            bbar = bbar + t_
        for t_ in z:
            zbar = zbar + t_
        w = [t_ + bbar for t_ in b]
        zeta = [t_ + zbar for t_ in z]
        H, DH = tay_pieces(w, zeta, N)
        assert all(not H[k_].b and not DH[k_].b for k_ in H if k_ % 2)                    # (37a) odd pieces vanish
        Lam, bk = F2L(0), F2L(1)
        for k_ in range(2 * N + 3):
            Lam = Lam + bk * DH[k_]
            bk = bk * bbar
        Lam2 = F2L(0)
        for j in range(N):
            Lam2 = Lam2 + z[j] * dPj(b, j)
        assert (Lam + Lam2).b == 0
        s5 = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p_ = F2L(1)
            for a, c_ in itertools.combinations(T, 2):
                p_ = p_ * (b[a] + b[c_])
            s5 = s5 + p_
        e = esym_list(w, N)
        X = e[7] + e[2] * e[5] + e[3] * e[4]
        assert (H[2 * N - 8] + s5).b == 0 and (H[2 * N - 6] + e[3] * e[5]).b == 0 and (e[3] * X + e[5] * e[5] + s5).b == 0   # (37b), N = 7
        o5 = ord1(s5)
        assert all(ord1(DH[k_]) >= o5 - 1 for k_ in DH if DH[k_].b)                         # (37c) termwise
        if ord1(Lam) == o5 - 1:
            assert ord1(DH[2 * N - 6]) == o5 - 1
            aligned_top += 1
    assert aligned_top >= 3
    # (37b) Schwartz-Zippel identification of the top pieces for N = 7, 9, 11 over GF(2^31)
    def gpm(a, b_):
        r = [0] * (len(a) + len(b_) - 1)
        for i, x_ in enumerate(a):
            if x_:
                for j, y_ in enumerate(b_):
                    if y_:
                        r[i + j] ^= gm(x_, y_)
        return r

    def gpa(a, b_):
        n_ = max(len(a), len(b_))
        return [(a[i] if i < len(a) else 0) ^ (b_[i] if i < len(b_) else 0) for i in range(n_)]
    for N in (7, 9, 11):
        for _ in range(3):
            w = [rnd.randrange(1, 1 << GM) for _ in range(N - 1)]
            last = 0
            for x_ in w:
                last ^= x_
            w.append(last)
            e_ = [[1]] + [[0] for _ in range(N)]
            for wj in w:
                for r in range(N, 0, -1):
                    e_[r] = gpa(e_[r], gpm([wj, 1], e_[r - 1]))
            Pt = gpa(gpa(gpm(gpm(e_[1], e_[3]), gpm(e_[N - 1], e_[N - 1])), gpm(gpm(gpa(e_[3], gpm(e_[1], e_[2])), e_[N - 1]), e_[N])),
                     gpm(e_[2], gpm(e_[N], e_[N])))
            ev = [1] + [0] * N
            for wj in w:
                for r in range(N, 0, -1):
                    ev[r] ^= gm(wj, ev[r - 1])
            coef = lambda k_: Pt[k_] if k_ < len(Pt) else 0
            s5v = gm(ev[7], ev[3]) ^ gm(ev[5], ev[5]) ^ gm(gm(ev[5], ev[3]), ev[2]) ^ gm(gm(ev[4], ev[3]), ev[3])
            assert coef(2 * N - 6) == gm(ev[3], ev[5])
            assert coef(2 * N - 8) == (s5v if N % 4 == 3 else s5v ^ gm(ev[5], ev[5]))
            if N % 4 == 1:
                assert coef(2 * N - 4) == gm(ev[3], ev[3])
            assert all(coef(k_) == 0 for k_ in range(1, 2 * N + 3, 2))
            if N == 7:
                assert coef(4) == gm(gm(ev[7], ev[3]), ev[2]) ^ gm(gm(ev[6], ev[3]), ev[3]) ^ gm(gm(ev[5], ev[5]), ev[2]) ^ gm(gm(ev[5], ev[4]), ev[3])
                assert coef(2) == gm(ev[7], ev[7]) ^ gm(gm(ev[7], ev[4]), ev[3]) ^ gm(gm(ev[6], ev[5]), ev[3])
                assert coef(0) == gm(gm(ev[7], ev[7]), ev[2]) ^ gm(gm(ev[7], ev[6]), ev[3])
    print(f"(37) P(w + bbar) has only even pieces; H_(2N-6) = e3 e5, H_(2N-8) = e3 X + e5^2 (= sigma5); termwise D_zeta H_2m >= sigma5 - 1, "
          f"top term decides on {aligned_top} aligned sets [{time.time() - t0:.0f} s]")
    # ---- (38): the Wronskian by weight degree: the w^3 component is the Hankel, and its coefficient carries the one tick ----
    # (38a) [T] (Schwartz-Zippel over GF(2^31), N = 7, 9; exact in F2[x] on the sets below) Wronskians W_m := e5 D e3 + e3 D e5 with
    # power weights w_j^m on centred points: W1 = W2 = W4 = 0, W0 = e5 e2 + e4 e3, W3 = e7 e3 + e5^2, W6 = e3 W3, W5 = e7 e5 + e6 e3^2 +
    # e5 e4 e3 (+ e9 e3 at N = 9).  Hence sigma5 = W3 + e3 W0: the weight-w^3 Wronskian is the Hankel e3 e7 + e5^2, the constant weight
    # supplies the e2, e4 corrections.
    # (38b) [P] Interpolate the centred weights exactly, zeta_j = a(w_j), a(T) = sum_(m<N) a_m T^m; then W_zeta = sum_m a_m W_m.  Centring
    # (sum zeta = 0) gives a0 = sum_(m>=1) a_m P_m, and P1 = P2 = P4 = 0, P6 = P3^2 in characteristic 2, so W_zeta = sum_m a_m U_m with
    # U_m = W_m + P_m W0, U3 = sigma5, U6 = e3 sigma5.  For N = 7, with P5 = e5 + e2 e3 and U5 = e2 sigma5 + e7 P5 + e6 e3^2:
    #   W_zeta = (a3 + a5 e2 + a6 e3) sigma5 + a5 (e7 P5 + e6 e3^2).
    # (38c) [T] ord a3 = -1, ord a5 = -3, ord a6 in {-3, -1}, ord e2, e3 >= 4 and ord(e7 P5 + e6 e3^2) >= ord sigma5 + 2 (equality on the
    # named, tie and d = 4 sets), on 33 sets: so for N = 7 the Wronskian bound follows from ord a3 = -1, ord a5, a6 >= -3 and that
    # depth fact.  [D] The a_m track the Taylor coefficients of the weight's quadratic x zeta^2 + (1 + x) b zeta + 1 = 0 around bbar,
    # c_n = (c_(n-1) + rho [n even] c_(n/2)^2) / bbar with rho = x/(1 + x) of order -1: orders 0, -1, -1, -3, -3, -3 for m = 1..6; the lost
    # tick is the Jacobian (1 + x) b of the quadratic.
    def wron(w, N, weights):
        e_ = esym_list(w, N)

        def De(k_):
            tot = F2L(0)
            for j in range(N):
                ej = esym_list([w[i] for i in range(N) if i != j], k_ - 1)
                tot = tot + weights[j] * ej[k_ - 1]
            return tot
        return e_[5] * De(3) + e_[3] * De(5)

    def fpow(p_, m):
        r = F2L(1)
        for _ in range(m):
            r = r * p_
        return r
    rnd = random.Random(38)
    orders38 = []
    for ks in [named, [5, 9, 149, 165, 173, 221, 253], [9, 33, 41, 77, 149, 193, 197]] + \
            [sorted(rnd.sample(range(1, 256, 4), 7)) for _ in range(2)]:
        N = len(ks)
        b = [boxF(k_) for k_ in ks]
        z = [F2L(1, -(k_ + 1) // 2) for k_ in ks]
        bbar, zbar = F2L(0), F2L(0)
        for t_ in b:
            bbar = bbar + t_
        for t_ in z:
            zbar = zbar + t_
        w = [t_ + bbar for t_ in b]
        zeta = [t_ + zbar for t_ in z]
        e = esym_list(w, N)
        s5 = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p_ = F2L(1)
            for a, c_ in itertools.combinations(T, 2):
                p_ = p_ * (b[a] + b[c_])
            s5 = s5 + p_
        WW = {m: wron(w, N, [fpow(t_, m) for t_ in w]) for m in range(N)}
        assert not WW[1].b and not WW[2].b and not WW[4].b                                        # (38a)
        assert (WW[0] + e[5] * e[2] + e[4] * e[3]).b == 0 and (WW[3] + e[7] * e[3] + e[5] * e[5]).b == 0
        assert (WW[6] + e[3] * WW[3]).b == 0 and (WW[5] + e[7] * e[5] + e[6] * e[3] * e[3] + e[5] * e[4] * e[3]).b == 0
        assert (WW[3] + e[3] * WW[0] + s5).b == 0                                                 # sigma5 = W3 + e3 W0
        V = F2L(1)
        for a, c_ in itertools.combinations(range(N), 2):
            V = V * (w[a] + w[c_])
        num = {}
        for m in range(N):
            tot = F2L(0)
            for j in range(N):
                ej = esym_list([w[i] for i in range(N) if i != j], N - 1)
                rest = F2L(1)
                for a, c_ in itertools.combinations(range(N), 2):
                    if j not in (a, c_):
                        rest = rest * (w[a] + w[c_])
                tot = tot + zeta[j] * ej[N - 1 - m] * rest
            num[m] = tot                                                                          # a_m = num_m / V
        for j in range(N):                                                                        # exact interpolation
            s_ = F2L(0)
            for m in range(N):
                s_ = s_ + num[m] * fpow(w[j], m)
            assert (s_ + zeta[j] * V).b == 0
        Pm = {m: F2L(0) for m in range(1, 8)}
        for t_ in w:
            for m in range(1, 8):
                Pm[m] = Pm[m] + fpow(t_, m)
        cen = num[0]
        for m in range(1, N):
            cen = cen + num[m] * Pm[m]
        assert not cen.b                                                                          # (38b) centring
        P5 = e[5] + e[2] * e[3]
        assert (Pm[5] + P5).b == 0
        Wz = wron(w, N, zeta)
        Y = e[7] * P5 + e[6] * e[3] * e[3]
        assert ((num[3] + num[5] * e[2] + num[6] * e[3]) * s5 + num[5] * Y + Wz * V).b == 0       # the N = 7 exact formula
        oV, o5 = ord1(V), ord1(s5)
        oa = {m: ord1(num[m]) - oV for m in (3, 5, 6)}
        assert oa[3] == -1 and oa[5] == -3 and oa[6] in (-3, -1)                                  # (38c)
        assert ord1(e[2]) >= 4 and ord1(e[3]) >= 4 and ord1(Y) >= o5 + 2
        orders38.append((oa[3], oa[5], oa[6], ord1(Y) - o5))
    assert [r[3] for r in orders38[:3]] == [2, 2, 2]
    # (38a) Schwartz-Zippel for N = 9 over GF(2^31)
    for N in (7, 9):
        for _ in range(2):
            w = [rnd.randrange(1, 1 << GM) for _ in range(N - 1)]
            last = 0
            for x_ in w:
                last ^= x_
            w.append(last)

            def esg(vals):
                ev = [1] + [0] * N
                for v_ in vals:
                    for r in range(N, 0, -1):
                        ev[r] ^= gm(v_, ev[r - 1])
                return ev
            ev = esg(w)

            def Wg(m):
                def De(k_):
                    tot = 0
                    for j in range(N):
                        ej = esg([w[i] for i in range(N) if i != j])
                        wm = 1
                        for _ in range(m):
                            wm = gm(wm, w[j])
                        tot ^= gm(wm, ej[k_ - 1])
                    return tot
                return gm(ev[5], De(3)) ^ gm(ev[3], De(5))
            assert Wg(1) == Wg(2) == Wg(4) == 0
            assert Wg(0) == gm(ev[5], ev[2]) ^ gm(ev[4], ev[3]) and Wg(3) == gm(ev[7], ev[3]) ^ gm(ev[5], ev[5])
            assert Wg(6) == gm(ev[3], Wg(3))
            w5 = gm(ev[7], ev[5]) ^ gm(gm(ev[6], ev[3]), ev[3]) ^ gm(gm(ev[5], ev[4]), ev[3])
            assert Wg(5) == (w5 if N == 7 else w5 ^ gm(ev[9], ev[3]))
    print(f"(38) W_m identities, sigma5 = W3 + e3 W0, W_zeta = (a3 + a5 e2 + a6 e3) sigma5 + a5 (e7 P5 + e6 e3^2) at N = 7; "
          f"(ord a3, a5, a6, Y - sigma5) = {orders38} [{time.time() - t0:.0f} s]")
    # ---- (39): why the w^3 coefficient carries exactly one tick, and the U_m depth family ----
    # (39a) [P] Box chords: for k_a = k_b = 1 mod 4, Box_a + Box_b = (1 + x^D)(x^-(a-1)/2 + x^((b+1)/2))/(1 + x) with D = (a - b)/2 and
    # (a + b)/2 odd, so ord(Box_a + Box_b) = 2^(v2(a-b) - 1) >= 2; hence every centred point w_j = sum_(i != j)(b_i + b_j) has ord >= 2,
    # and so does 1 + bbar (N odd).
    # (39b) [P] The weight as a power series.  F(z) = x z^2 + (1 + x)(bbar + w) z + 1, F' = (1 + x) b of order 1.  At w = 0, F(x^-1) =
    # x^-1 (1 + x)(1 + bbar) has order >= 3 > 2 ord F', so Hensel gives a unique root c0 = x^-1 mod pi^2; comparing coefficients of w^n,
    #   c_n = (c_(n-1) + rho [n even] c_(n/2)^2) / bbar,   rho = x/(1 + x),
    # so by induction ord c_n >= -(2^floor(log2 n) - 1), with equality at n = 2^k and n = 2^k + 1 (c1 = c0/bbar of order 0, c2 = (c1 + rho c1^2)/bbar of
    # order exactly -1, c3 = c2/bbar).  Z(w) = sum c_n w^n converges for ord w >= 2 (terms >= n + 1), Z(w_j) is a root at b_j that is
    # = x^-1 mod pi^2, and the two roots differ at order 1 while z_j = x^-1 (x^-c_j)^2 = x^-1 mod pi^2: so Z(w_j) = z_j.
    # (39c) [P] Interpolation does not lower orders: the interpolant of T^n at the nodes is T^n for n < N, and T^n mod prod_j (T - w_j)
    # for n >= N has coefficients r_(n,m) homogeneous of degree n - m in the w_j, of order >= 2 (n - m).  So for 1 <= m < N
    #   a_m = c_m + sum_(n >= N) c_n r_(n,m),   ord(c_n r_(n,m)) >= -(2^floor(log2 n) - 1) + 2 (n - m).
    # For m = 3 the corrections have order >= n - 5 >= 0 > -1 (N >= 5): ord a3 = -1 exactly.  For N = 7, 9 every m < N satisfies ord a_m >=
    # -(2^floor(log2 m) - 1) (equality at m = 2^k, 2^k + 1); for larger N the corrections at n = 2^K can exceed that (e.g. N = 15, m = 14).
    # (39d) [T] N = 9: W_zeta = sum_m a_m U_m with U1 = U2 = U4 = 0, U3 = sigma5, U6 = e3 sigma5 and (Schwartz-Zippel; stable in N)
    #   W5 = e9 e3 + e7 e5 + e6 e3^2 + e5 e4 e3,   W7 = e11 e3 + e9 e5 + e8 e3^2 + e6 e3^2 e2 + e5^2 e4 + e5 e4 e3 e2,
    #   W8 = e9 e3^2 + e7 e3^2 e2 + e6 e3^3 + e5^3 + e5^2 e3 e2 + e5 e4 e3^2,   P7 = X + e2^2 e3,  U8 = W8.
    # Every a_m U_m has order >= ord sigma5 - 1 on 10 sets, m = 3 attaining it; ord U5 - ord sigma5 in {4, 8}, U7 - sigma5 = 8, U8 - sigma5 in
    # {16, ..., 28}.  [C] The depth family: ord U_m >= ord sigma5 + 2^floor(log2 m) - 2 for every odd m >= 5 and every m = 2^k >= 8.
    rnd = random.Random(39)
    for _ in range(40):
        a, b_ = rnd.sample(range(1, 400, 4), 2)
        assert ord1(boxF(a) + boxF(b_)) == (1 << (v2(a - b_) - 1))                              # (39a)

    def cord(n):
        k_ = n.bit_length() - 1
        return -((1 << k_) - 1)
    oc = {0: 0}                                                                                 # (39b) order bookkeeping of the recursion
    for n in range(1, 40):
        cand = [oc[n - 1]] + ([-1 + 2 * oc[n // 2]] if n % 2 == 0 else [])
        oc[n] = min(cand) if len(cand) == 1 or cand[0] != cand[1] else min(cand)              # lower bound (exact when unequal)
        assert oc[n] >= cord(n)
        if n & (n - 1) == 0 or (n - 1) & (n - 2) == 0:
            assert oc[n] == cord(n)
    for N, mmax in ((7, 6), (9, 8)):                                                            # (39c) correction orders
        for m in range(1, mmax + 1):
            for n in range(N, 64):
                assert cord(n) + 2 * (n - m) >= cord(m)
                if m == 3:
                    assert cord(n) + 2 * (n - m) > -1
    assert any(cord(n) + 2 * (n - 14) < cord(14) for n in range(15, 64))                        # the bound can fail for N = 15
    seen39 = 0
    for ks in [sorted(rnd.sample(range(1, 256, 4), 9)) for _ in range(2)]:                      # (39d)
        N = len(ks)
        b = [boxF(k_) for k_ in ks]
        z = [F2L(1, -(k_ + 1) // 2) for k_ in ks]
        bbar, zbar = F2L(0), F2L(0)
        for t_ in b:
            bbar = bbar + t_
        for t_ in z:
            zbar = zbar + t_
        w = [t_ + bbar for t_ in b]
        zeta = [t_ + zbar for t_ in z]
        assert all(ord1(t_) >= 2 for t_ in w) and ord1(F2L(1) + bbar) >= 2
        e = esym_list(w, N)
        s5 = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p_ = F2L(1)
            for a, c_ in itertools.combinations(T, 2):
                p_ = p_ * (b[a] + b[c_])
            s5 = s5 + p_
        o5 = ord1(s5)
        WW = {m: wron(w, N, [fpow(t_, m) for t_ in w]) for m in range(N)}
        assert (WW[7] + e[9] * e[5] + e[8] * e[3] * e[3] + e[6] * e[3] * e[3] * e[2] + e[5] * e[5] * e[4] + e[5] * e[4] * e[3] * e[2]).b == 0
        assert (WW[8] + e[9] * e[3] * e[3] + e[7] * e[3] * e[3] * e[2] + e[6] * e[3] * e[3] * e[3] + e[5] * e[5] * e[5]
                + e[5] * e[5] * e[3] * e[2] + e[5] * e[4] * e[3] * e[3]).b == 0
        Pm = {m: F2L(0) for m in range(1, N)}
        for t_ in w:
            for m in range(1, N):
                Pm[m] = Pm[m] + fpow(t_, m)
        X = e[7] + e[2] * e[5] + e[3] * e[4]
        assert (Pm[7] + X + e[2] * e[2] * e[3]).b == 0
        U = {m: WW[m] + Pm[m] * WW[0] for m in range(1, N)}
        assert not U[1].b and not U[2].b and not U[4].b and (U[3] + s5).b == 0 and (U[6] + e[3] * s5).b == 0
        V = F2L(1)
        for a, c_ in itertools.combinations(range(N), 2):
            V = V * (w[a] + w[c_])
        oV = ord1(V)
        Wz = F2L(0)
        for m in range(1, N):
            tot = F2L(0)
            for j in range(N):
                ej = esym_list([w[i] for i in range(N) if i != j], N - 1)
                rest = F2L(1)
                for a, c_ in itertools.combinations(range(N), 2):
                    if j not in (a, c_):
                        rest = rest * (w[a] + w[c_])
                tot = tot + zeta[j] * ej[N - 1 - m] * rest
            if tot.b and U[m].b:
                assert ord1(tot) - oV >= cord(m) and ord1(tot) - oV + ord1(U[m]) >= o5 - 1
                if m == 3:
                    assert ord1(tot) - oV == -1
            Wz = Wz + tot * U[m]
        assert (Wz + wron(w, N, zeta) * V).b == 0
        for m in (5, 7, 8):
            assert ord1(U[m]) >= o5 + (1 << (m.bit_length() - 1)) - 2
        seen39 += 1
    print(f"(39) Box chords 2^(v2 - 1); weight series c_n >= -(2^floor(log2 n) - 1) by Hensel + recursion; interpolation keeps orders "
          f"(N = 7, 9): ord a3 = -1 [P]; N = 9 U_m identities and depths on {seen39} sets [{time.time() - t0:.0f} s]")
    # ---- (40): R2 at N = 7 reduced to one moment inequality ----
    # (40a) [T] (Schwartz-Zippel over GF(2^31)) For N = 7 every lower Taylor piece passes through the weight-degree decomposition:
    # D_zeta H_k = sum_(n>=1) a_n U_n(H_k), U_n(H) = D_(w^n) H + P_n D_1 H, with U_1 = U_2 = 0 and every U_n(H_k) in the ideal (sigma5, Y, H2),
    # Y = e7 P5 + e6 e3^2, H2 = e7^2 + e7 e4 e3 + e6 e5 e3:
    #   H8: U3 = s5, U4 = 0, U5 = e2 s5 + Y, U6 = e3 s5;      H6: U3 = e2 s5 + Y, U4 = e3 s5, U5 = e2^2 s5 + H2, U6 = 0;
    #   H4: U3 = e4 s5 + e2 Y, U4 = e5 s5 + e3 Y, U5 = e4 e2 s5 + (e4 + e2^2) Y + e2 H2, U6 = (e7 + e5 e2 + e4 e3) s5;
    #   H2: U3 = e6 s5 + e4 Y, U4 = e7 s5 + e5 Y, U5 = e6 e2 s5 + (e6 + e4 e2) Y + e4 H2, U6 = 0;
    #   H0: U3 = e6 Y, U4 = e7 Y, U5 = e6 e2 Y + e6 H2, U6 = (e7 e2 + e6 e3) Y + e7 H2.
    # Also e3 H2 = e7 sigma5 + e5 Y.
    # (40b) [P] given (40a), (39) (ord a3 = -1, ord a_n >= -3 for n = 4, 5, 6) and ord e_k >= 2k (k centred points of order >= 2): every
    # term bbar^k a_n U_n(H_k) has order >= ord sigma5 - 1 provided ord Y >= ord sigma5 + 2 and ord H2 >= ord sigma5 + 2; the binding
    # entries are a3 sigma5 (exactly ord sigma5 - 1), a5 Y in U5(H8), a5 H2 in U5(H6).  [T] ord e5 >= ord e3 and ord e7 >= ord e3 + 2 on 33
    # sets, and then e3 H2 = e7 sigma5 + e5 Y gives the H2 fact from the Y fact.  So: R2 at N = 7 <== ord Y >= ord sigma5 + 2 (with the
    # [T] identities and orderings above).
    # (40c) [T] In centred moments (Schwartz-Zippel, N = 7, 9, 11): U5(top) = P3 P9 + P5 P7 + P3^4 = det[[P3, P5], [P7, P9 + P3^3]] and
    # U7(top) = P3 P11 + P5 P9, against sigma5 = det[[P3, P5], [P5, P7]]; for N = 7, Y = U5 + e2 sigma5 with ord e2 >= 4, so the Y fact
    # is  ord det[[P3, P5], [P7, P9 + P3^3]] >= ord det[[P3, P5], [P5, P7]] + 2  (the Hankel with one row raised, corrected by P3^4,
    # which often ties with P3 P9 + P5 P7 far below sigma5 and cancels).
    def tm40(a, b_, K):
        r = {}
        for (i, e_), u_ in a.items():
            for (j, f_), v_ in b_.items():
                if e_ + f_ > 1 or i + j > K:
                    continue
                k_ = (i + j, e_ + f_)
                r[k_] = r.get(k_, 0) ^ gm(u_, v_)
        return r

    def ta40(a, b_):
        r = dict(a)
        for k_, v_ in b_.items():
            r[k_] = r.get(k_, 0) ^ v_
        return r

    def DH40(w, weights, N):
        K = 2 * N + 2
        e_ = [{(0, 0): 1}] + [{} for _ in range(N)]
        for j in range(N):
            v_ = {(0, 0): w[j], (1, 0): 1, (0, 1): weights[j]}
            for r in range(N, 0, -1):
                e_[r] = ta40(e_[r], tm40(v_, e_[r - 1], K))
        P_ = ta40(ta40(tm40(tm40(e_[1], e_[3], K), tm40(e_[N - 1], e_[N - 1], K), K),
                       tm40(tm40(ta40(e_[3], tm40(e_[1], e_[2], K)), e_[N - 1], K), e_[N], K)), tm40(e_[2], tm40(e_[N], e_[N], K), K))
        return {k_: P_.get((k_, 1), 0) for k_ in range(K + 1)}

    def gp40(a, n):
        r = 1
        for _ in range(n):
            r = gm(r, a)
        return r
    rnd = random.Random(40)
    for N in (7, 9, 11):
        for _ in range(2):
            w = [rnd.randrange(1, 1 << GM) for _ in range(N - 1)]
            last = 0
            for x_ in w:
                last ^= x_
            w.append(last)
            ev = [1] + [0] * N
            for wj in w:
                for r in range(N, 0, -1):
                    ev[r] ^= gm(wj, ev[r - 1])
            Pg = {m: 0 for m in range(1, 13)}
            for x_ in w:
                for m in Pg:
                    Pg[m] ^= gp40(x_, m)
            D1 = DH40(w, [1] * N, N)
            Dn = {n: DH40(w, [gp40(x_, n) for x_ in w], N) for n in range(1, 7)}
            U = {(n, k_): Dn[n][k_] ^ gm(Pg[n], D1[k_]) for n in range(1, 7) for k_ in range(0, 2 * N + 3, 2)}
            top = 2 * N - 6
            s5g = gm(ev[7], ev[3]) ^ gm(ev[5], ev[5]) ^ gm(gm(ev[5], ev[3]), ev[2]) ^ gm(gm(ev[4], ev[3]), ev[3])
            assert U[(3, top)] == s5g == gm(Pg[3], Pg[7]) ^ gm(Pg[5], Pg[5])
            assert U[(5, top)] == gm(Pg[3], Pg[9]) ^ gm(Pg[5], Pg[7]) ^ gp40(Pg[3], 4)                  # (40c)
            if N <= 9:
                D7 = DH40(w, [gp40(x_, 7) for x_ in w], N)
                assert D7[top] ^ gm(Pg[7], D1[top]) == gm(Pg[3], Pg[11]) ^ gm(Pg[5], Pg[9])
            if N != 7:
                continue
            e2, e3, e4, e5, e6, e7 = ev[2], ev[3], ev[4], ev[5], ev[6], ev[7]
            Y = gm(e7, e5 ^ gm(e2, e3)) ^ gm(gm(e6, e3), e3)
            H2 = gm(e7, e7) ^ gm(gm(e7, e4), e3) ^ gm(gm(e6, e5), e3)

            def M(*xs):
                r_ = 1
                for x_ in xs:
                    r_ = gm(r_, x_)
                return r_
            table = {(3, 8): s5g, (4, 8): 0, (5, 8): M(e2, s5g) ^ Y, (6, 8): M(e3, s5g),
                     (3, 6): M(e2, s5g) ^ Y, (4, 6): M(e3, s5g), (5, 6): M(e2, e2, s5g) ^ H2, (6, 6): 0,
                     (3, 4): M(e4, s5g) ^ M(e2, Y), (4, 4): M(e5, s5g) ^ M(e3, Y),
                     (5, 4): M(e4, e2, s5g) ^ M(e4 ^ M(e2, e2), Y) ^ M(e2, H2), (6, 4): M(e7 ^ M(e5, e2) ^ M(e4, e3), s5g),
                     (3, 2): M(e6, s5g) ^ M(e4, Y), (4, 2): M(e7, s5g) ^ M(e5, Y),
                     (5, 2): M(e6, e2, s5g) ^ M(e6 ^ M(e4, e2), Y) ^ M(e4, H2), (6, 2): 0,
                     (3, 0): M(e6, Y), (4, 0): M(e7, Y), (5, 0): M(e6, e2, Y) ^ M(e6, H2), (6, 0): M(M(e7, e2) ^ M(e6, e3), Y) ^ M(e7, H2)}
            for (n, k_), val in table.items():
                assert U[(n, k_)] == val, (n, k_)
            assert all(U[(n, k_)] == 0 for n in (1, 2) for k_ in range(0, 2 * N + 3, 2))
            assert M(e3, H2) == M(e7, s5g) ^ M(e5, Y)
    # (40b) orders on the three test sets
    for ks in (named, [5, 9, 149, 165, 173, 221, 253], [9, 33, 41, 77, 149, 193, 197]):
        N = len(ks)
        b = [boxF(k_) for k_ in ks]
        bbar = F2L(0)
        for t_ in b:
            bbar = bbar + t_
        w = [t_ + bbar for t_ in b]
        e = esym_list(w, N)
        s5 = F2L(0)
        for T in itertools.combinations(range(N), 5):
            p_ = F2L(1)
            for a, c_ in itertools.combinations(T, 2):
                p_ = p_ * (b[a] + b[c_])
            s5 = s5 + p_
        o5 = ord1(s5)
        Y = e[7] * (e[5] + e[2] * e[3]) + e[6] * e[3] * e[3]
        H2 = e[7] * e[7] + e[7] * e[4] * e[3] + e[6] * e[5] * e[3]
        assert ord1(Y) == o5 + 2 and ord1(H2) >= o5 + 8
        assert ord1(e[5]) >= ord1(e[3]) and ord1(e[7]) >= ord1(e[3]) + 2 and all(ord1(e[k_]) >= 2 * k_ for k_ in range(2, 8))
    print(f"(40) N = 7: all U_n(H_k) lie in (sigma5, Y, H2), e3 H2 = e7 sigma5 + e5 Y; R2 at N = 7 <== ord Y >= ord sigma5 + 2; "
          f"U5 = det[[P3, P5], [P7, P9 + P3^3]], U7 = P3 P11 + P5 P9 [{time.time() - t0:.0f} s]")
    # ---- (41): the raised-minor family, stress-tested ----
    # (41a) [T] (Schwartz-Zippel over GF(2^31), N = 9, 11, 13) the top Taylor piece H_(2N-6) = e3 e5 has, in centred moments,
    #   U3 = P3 P7 + P5^2 = sigma5,   U5 = P3 P9 + P5 P7 + P3^4,   U7 = P3 P11 + P5 P9,   U9 = P3 P13 + P5 P11 + P3^2 P5^2  (N >= 11),
    #   U1 = U2 = U4 = 0,   U6 = P3 U3,   U8 = P3 U5 + P5 U3.
    # [P] Pair forms (expand (w_a + w_b)^m with Lucas and use sum_(a<b) f(a) g(b) + f(b) g(a) = P_f P_g + P_fg): sigma5 = sum_(a<b) (w_a w_b)^3
    # (w_a + w_b)^4 and U5 = sum_(a<b) (w_a w_b)^3 (w_a + w_b)^6 + P12, P12 = P3^4.
    # (41b) [P] Even members follow from odd ones: U6 = P3 sigma5 and U8 = P3 U5 + P5 sigma5 with ord P3 = ord e3 >= 6, ord P5 >= 10, so
    # ord U8 >= ord sigma5 + 6 once ord U5 >= ord sigma5 + 2.
    # (41c) [T] Stress test of the N = 7 reduction target ord Y >= ord sigma5 + 2 (Y = U5 + e2 sigma5): 9500 class sets (random in [0, 64)
    # and [0, 256), cherry-heavy tries, near-cubes, Galois orbit {1,5,9,17,33,37,49} with dilations and lift bits): no violation; gaps 2 (1100), 4 (3900), 8 (2000), 12, 16, ..., up to 1034;
    # the Galois orbit always has gap exactly 2.  Raised minors on 1500 sets with N = 7, 9, 11: ord U5 - ord
    # sigma5 >= 2 (tight), ord U7 - ord sigma5 >= 6, ord U9 - ord sigma5 >= 10, against the needs 2, 2, 6 from (39).
    # (41d) [T] N = 9: termwise every bbar^k a_n U_n(H_k) >= ord sigma5 - 1 on 12 sets; tight only at (H12, n = 3) (a3 sigma5, exact) and
    # (H12, n = 5) (a5 U5); (H10, n = 3) has margin 2 and equals a3 U5 (U3(H10) = U5(H12), U4(H10) = U6(H12)); every other term has margin
    # >= 6.  The full N = 9 ideal membership is not computed.
    # [C] Uniform statement: ord U_(2k+1)(top) >= ord sigma5 + 2^floor(log2(2k+1)) - 2 for every k and odd N; with (39)'s a_m bounds and the
    # lower-piece margins this would give R2.  Only U5 is tight in the data.
    def gp41(a, n):
        r = 1
        for _ in range(n):
            r = gm(r, a)
        return r
    rnd = random.Random(41)
    for N in (9, 11, 13):
        w = [rnd.randrange(1, 1 << GM) for _ in range(N - 1)]
        last = 0
        for x_ in w:
            last ^= x_
        w.append(last)
        Pg = {m: 0 for m in range(1, 16)}
        for x_ in w:
            for m in Pg:
                Pg[m] ^= gp41(x_, m)
        top = 2 * N - 6
        D1 = DH40(w, [1] * N, N)
        U = {n: DH40(w, [gp41(x_, n) for x_ in w], N)[top] ^ gm(Pg[n], D1[top]) for n in range(1, min(N, 10))}
        s5g = gm(Pg[3], Pg[7]) ^ gm(Pg[5], Pg[5])
        assert U[1] == U[2] == U[4] == 0 and U[3] == s5g
        assert U[5] == gm(Pg[3], Pg[9]) ^ gm(Pg[5], Pg[7]) ^ gp41(Pg[3], 4) and U[7] == gm(Pg[3], Pg[11]) ^ gm(Pg[5], Pg[9])
        assert U[6] == gm(Pg[3], U[3]) and U[8] == gm(Pg[3], U[5]) ^ gm(Pg[5], U[3])
        if N >= 11:
            assert U[9] == gm(Pg[3], Pg[13]) ^ gm(Pg[5], Pg[11]) ^ gm(gp41(Pg[3], 2), gp41(Pg[5], 2))
        pair4 = pair6 = 0
        for a, c_ in itertools.combinations(range(N), 2):
            base = gp41(gm(w[a], w[c_]), 3)
            pair4 ^= gm(base, gp41(w[a] ^ w[c_], 4))
            pair6 ^= gm(base, gp41(w[a] ^ w[c_], 6))
        assert pair4 == s5g and pair6 ^ Pg[12] == U[5]
    # (41c) gaps on random sets (bit-level arithmetic)
    def cm41(a, b_):
        r = 0
        while b_:
            if b_ & 1:
                r ^= a
            a <<= 1
            b_ >>= 1
        return r
    gaps = {5: [], 7: [], 9: []}
    for _ in range(40):
        N = rnd.choice([7, 9, 11])
        ks = [1 + 4 * j for j in sorted(rnd.sample(range(0, 128), N))]
        H_ = (max(ks) - 1) // 2
        bb = [((1 << (k_ - 1 + 1)) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        P = {}
        pw = [1] * N
        for m in range(1, 14):
            pw = [cm41(p_, v_) for p_, v_ in zip(pw, w)]
            s_ = 0
            for p_ in pw:
                s_ ^= p_
            P[m] = s_
        s5 = cm41(P[3], P[7]) ^ cm41(P[5], P[5])
        o5 = ord1(F2L(s5))
        U5 = cm41(P[3], P[9]) ^ cm41(P[5], P[7]) ^ cm41(cm41(P[3], P[3]), cm41(P[3], P[3]))
        U7 = cm41(P[3], P[11]) ^ cm41(P[5], P[9])
        U9 = cm41(P[3], P[13]) ^ cm41(P[5], P[11]) ^ cm41(cm41(P[3], P[3]), cm41(P[5], P[5]))
        for n, u_ in ((5, U5), (7, U7), (9, U9)):
            g = ord1(F2L(u_)) - o5 if u_ else 99
            assert g >= (1 << (n.bit_length() - 1)) - 2
            gaps[n].append(g)
    print(f"(41) raised minors U5, U7, U9 (P3 P_(n+4) + P5 P_(n+2) + corrections), U8 = P3 U5 + P5 U3; gaps >= need on 40 sets "
          f"(min U5 {min(gaps[5])}, U7 {min(gaps[7])}, U9 {min(gaps[9])}) [{time.time() - t0:.0f} s]")
    # ---- (42): the raised minor over sigma5 is a mean of the Prony derivative ----
    # (42a) [P] With f(T) = T^3 + e2 T + P3 (e2 = P5/P3, o026qr claim 12) and rho_a = f(w_a): rho is orthogonal to 1, so sum rho^2 =
    # (sum rho)^2 = 0, and rho^3 = rho^2 f(w) = w rho^2 (w^2 + e2) + P3 rho^2.  Hence
    #   U5 / sigma5 = sum_a w_a rho_a^2 f'(w_a) / sum_a w_a rho_a^2,   f'(T) = T^2 + e2 = (T + s)^2,  s^2 = e2,
    # the mean of the Prony derivative (a squared distance to the point s) under the signed measure w rho^2; equivalently, in char 2,
    #   U5 / sigma5 = <w^2>_(w rho^2) + <w^2>_(w^3)        (e2 = P5/P3 = <w^2>_(w^3)),
    # the difference of two mean-square positions.  Polynomial form with g = P3 f: sum g^3 = sum_a w_a g_a^2 (P3 w_a^2 + P5).
    # (42b) [T] Both means have order >= 2 pi-ticks on 300 random seven-point sets, so R2 at N = 7 would follow from the two bounds
    # ord P5 >= ord P3 + 2 and ord sum w^3 rho^2 >= ord sum w rho^2 + 2; at the tight sets (gap exactly 2: the Galois orbit, the named
    # set, the tie set) the gap is set by the w rho^2 mean (exactly 2) while e2 sits at 4; when both means sit at 2 they cancel (gap 8, 16).
    # (42c) [T] Shape of equality: on 1500 random sets, 56 of the 59 tight ones have residual levels 4 + 2 + 1 with the four shallowest
    # residuals on a 2-adic parallelogram (the quad of the five-point law), e.g. classes {0,4,8,12} + {1,9} + {2} for the orbit; the shape
    # also occurs with gap 4 and more, so it is necessary-like, not sufficient.
    def cm42(a, b_):
        r = 0
        while b_:
            if b_ & 1:
                r ^= a
            a <<= 1
            b_ >>= 1
        return r
    rnd = random.Random(42)
    tight = []
    for t_i in range(60):
        J = [0, 1, 2, 4, 8, 9, 12] if t_i == 0 else sorted(rnd.sample(range(0, 64), 7))
        ks = [1 + 4 * j for j in J]
        H_ = (max(ks) - 1) // 2
        bb = [((1 << k_) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        P = {}
        for m in (3, 5, 7, 9):
            s_ = 0
            for v_ in w:
                p_ = 1
                for _ in range(m):
                    p_ = cm42(p_, v_)
                s_ ^= p_
            P[m] = s_
        g = [cm42(P[3], cm42(cm42(v_, v_), v_)) ^ cm42(P[5], v_) ^ cm42(P[3], P[3]) for v_ in w]
        G3 = A2 = B2 = rhs = 0
        for v_, gg in zip(w, g):
            q_ = cm42(gg, gg)
            G3 ^= cm42(q_, gg)
            A2 ^= cm42(v_, q_)
            B2 ^= cm42(cm42(cm42(v_, v_), v_), q_)
            rhs ^= cm42(cm42(v_, q_), cm42(P[3], cm42(v_, v_)) ^ P[5])
        assert G3 == rhs                                                                         # (42a)
        s5 = cm42(P[3], P[7]) ^ cm42(P[5], P[5])
        U5 = cm42(P[3], P[9]) ^ cm42(P[5], P[7]) ^ cm42(cm42(P[3], P[3]), cm42(P[3], P[3]))
        assert A2 == cm42(P[3], s5) and cm42(cm42(P[3], P[3]), U5) == G3
        if not s5:
            continue
        o_ = lambda x_: ord1(F2L(x_))
        gap, e2o, bao = o_(U5) - o_(s5), o_(P[5]) - o_(P[3]), o_(B2) - o_(A2)
        assert e2o >= 2 and bao >= 2 and gap >= 2                                                # (42b)
        if gap == 2:
            tight.append((J, e2o, bao))
    assert tight[0] == ([0, 1, 2, 4, 8, 9, 12], 4, 2) and all(t_[2] == 2 for t_ in tight)
    print(f"(42) U5/sigma5 = <f'(w)>_(w rho^2) = <w^2>_(w rho^2) + <w^2>_(w^3); both means >= 2 on 60 sets; tight sets ({len(tight)}) "
          f"decided by the w rho^2 mean [{time.time() - t0:.0f} s]")
    # ---- (43): the N = 7 S-fraction in closed form, its residue forms and its ladder ----
    # (43a) [P] (by hand; Schwartz-Zippel check over GF(2^31)) Hankel dictionary at N = 7 (o026qr claim 13; centred points, p1 = 0):
    # sigma1 = tau1 = 1, sigma3 = P3 ((a+b)(a+c)(b+c) = sum_sym a^2 b), tau3 = P5, sigma5 = P3 P7 + P5^2, tau5 = P5 (P9 + P3^3) + P7^2,
    # sigma7 = V(all), tau7 = V(all) e6.  Hence g1 = P5/P3 (= e2), g2 = sigma5/(P3 P5), g3 = P3 tau5/(sigma5 P5), g4 = V P5/(sigma5 tau5),
    # g5 = e6 sigma5/tau5, with g1 + g2 = P7/P5 and g1 + g2 + g3 = U5/sigma5 (claims 12, 42).
    # (43b) [P] Residue forms.  F(T) = prod_a (T + w_a): complementation gives 1/(V(C) Pi_cross(C)) = V(C)/prod_(c in C) F'(w_c); with
    # sum_i w_i^m/F'(w_i) = h_(m-6) (0 for m < 6) and sum_i 1/(w_i F'(w_i)) = 1/e7, the two-point complements collapse:
    #   sigma5/sigma7 = X := sum_i w_i/F'(w_i)^2,   tau5/sigma7 = e6 Y + 1/e7,  Y := sum_i 1/(w_i F'(w_i)^2)
    # (e4 of a 5-committee with complement {1,2} is e6/(w1 w2) + e7 (w1 + w2)/(w1 w2)^2), so g5 = e6 e7 X/(e6 e7 Y + 1).
    # (43c) [P] Ladder: g1 g2 = sigma5/sigma3^2, g2 g3 = tau5/tau3^2, g3 g4 = sigma3 sigma7/sigma5^2 = P3/(V X^2), g4 g5 = tau3 tau7/tau5^2:
    # neighbouring S-fraction coefficients multiply to committee log-convexities.
    # (43d) [T] On 401 sets (the Galois orbit and 400 random seven-point sets): every g_i has u-order >= 1 and every rung >= 2; whenever
    # some g_i = 1 exactly, exactly two adjacent ones are (rungs (1,2): 24, (2,3): 17, (3,4): 16, (4,5): 15), never one, never three.
    # The orbit: g = (2, 11, 1, 1, 7).  [D] Since U5/sigma5 = g1 + g2 + g3 and F2 leading coefficients are 1, a tight rung (1,2) or (2,3)
    # cancels inside the sum, so R2 at N = 7 is tight exactly when the rung (3,4) is: the top log-convexity ord(sigma3 sigma7/sigma5^2) >= 2,
    # i.e. 2 ord X <= ord P3 - ord V - 2 (an upper bound on the depth of the residue mass X).
    def gpw43(a, n):
        r = 1
        for _ in range(n):
            r = gm(r, a)
        return r
    rnd = random.Random(43)
    for _ in range(2):
        N = 7
        w = [rnd.randrange(1, 1 << GM) for _ in range(N - 1)]
        last = 0
        for x_ in w:
            last ^= x_
        w.append(last)

        def esg(vals):
            ev = [1] + [0] * len(vals)
            for v_ in vals:
                for r in range(len(vals), 0, -1):
                    ev[r] ^= gm(v_, ev[r - 1])
            return ev
        e = esg(w)
        sig, tau = {3: 0, 5: 0, 7: 0}, {3: 0, 5: 0, 7: 0}
        for k_ in (3, 5, 7):
            for B in itertools.combinations(range(N), k_):
                v_ = 1
                for a, c_ in itertools.combinations(B, 2):
                    v_ = gm(v_, w[a] ^ w[c_])
                sig[k_] ^= v_
                tau[k_] ^= gm(v_, esg([w[i] for i in B])[k_ - 1])
        Pg = {m: 0 for m in range(1, 10)}
        for x_ in w:
            for m in Pg:
                Pg[m] ^= gpw43(x_, m)
        assert sig[3] == Pg[3] and tau[3] == Pg[5] and sig[5] == gm(Pg[3], Pg[7]) ^ gm(Pg[5], Pg[5])
        assert tau[5] == gm(Pg[5], Pg[9] ^ gpw43(Pg[3], 3)) ^ gm(Pg[7], Pg[7]) and tau[7] == gm(sig[7], e[6])
        Fp = [1] * N
        for i in range(N):
            for a in range(N):
                if a != i:
                    Fp[i] = gm(Fp[i], w[i] ^ w[a])
        X = Y = 0
        for i in range(N):
            X ^= gm(w[i], gi(gm(Fp[i], Fp[i])))
            Y ^= gi(gm(w[i], gm(Fp[i], Fp[i])))
        assert gm(sig[5], gi(sig[7])) == X and gm(tau[5], gi(sig[7])) == gm(e[6], Y) ^ gi(e[7])
    # (43d) on bit-level committee sums: the orbit and a few random sets
    def cm43(a, b_):
        r = 0
        while b_:
            if b_ & 1:
                r ^= a
            a <<= 1
            b_ >>= 1
        return r

    def gords43(J):
        ks = [1 + 4 * j for j in J]
        H_ = (max(ks) - 1) // 2
        bb = [((1 << k_) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        sg, ta = {}, {}
        for k_ in (1, 3, 5, 7):
            s_ = t2 = 0
            for B in itertools.combinations(range(7), k_):
                v_ = 1
                for a, c_ in itertools.combinations(B, 2):
                    v_ = cm43(v_, w[a] ^ w[c_])
                ev = [1] + [0] * k_
                for i in B:
                    for r in range(k_, 0, -1):
                        ev[r] ^= cm43(w[i], ev[r - 1])
                s_ ^= v_
                t2 ^= cm43(v_, ev[k_ - 1])
            sg[k_], ta[k_] = ord1(F2L(s_)), ord1(F2L(t2))
        return {1: (ta[3] + sg[1] - sg[3] - ta[1]) // 2, 2: (sg[5] + ta[1] - sg[3] - ta[3]) // 2, 3: (ta[5] + sg[3] - sg[5] - ta[3]) // 2,
                4: (sg[7] + ta[3] - sg[5] - ta[5]) // 2, 5: (ta[7] + sg[5] - sg[7] - ta[5]) // 2}
    assert gords43([0, 1, 2, 4, 8, 9, 12]) == {1: 2, 2: 11, 3: 1, 4: 1, 5: 7}
    for _ in range(8):
        g = gords43(sorted(rnd.sample(range(0, 64), 7)))
        assert all(v_ >= 1 for v_ in g.values())
        ones = [i for i in g if g[i] == 1]
        assert ones == [] or (len(ones) == 2 and ones[1] == ones[0] + 1)
    print(f"(43) N = 7 dictionary and g1..g5 closed forms; sigma5/sigma7 = sum w/F'^2, tau5/sigma7 = e6 Y + 1/e7; ladder rungs; "
          f"orbit g = (2, 11, 1, 1, 7) [{time.time() - t0:.0f} s]")
    # ---- (44): the residue mass X as a sum over the nodes of the 2-adic tree ----
    # (44a) [P] Node-sum identity.  Let lambda_i = 1/F'(w_i), so X = sigma5/sigma7 = sum_i w_i lambda_i^2 (claim 43), and sum_i lambda_i =
    # h_(-(N-1)) = 0.  Take the binary 2-adic tree of the classes; give every node nu its least class as representative, let A_nu be the
    # child holding it and B_nu the other child, delta_nu = w_rep(B) + w_rep(A) (ord delta_nu = the chord of nu, exactly).  Telescoping along
    # the path, w_j = w_rep(root) + sum_(nu : j in B_nu) delta_nu; since squaring is additive in characteristic 2, sum_(j in B) lambda_j^2 =
    # Lambda(B)^2 with Lambda(B) = sum_(j in B) lambda_j, and the root term carries (sum lambda)^2 = 0.  Hence
    #   X = sum_(internal nodes nu) delta_nu Lambda(B_nu)^2:
    # a dipole of the node times the squared partial residue mass of one child -- the weighted form of Lemma 27.2's recursion.
    # (44b) [T] The leading node terms are always at odd|odd splits; when the minimal node term is unique (263 of 302 random seven-point
    # sets) ord X equals it; when two minimal odd|odd nodes tie (39 of 302) they cancel, as in Lemma 27.2's parallelogram exception.  The
    # Galois orbit {0,1,2,4,8,9,12}: node terms -22 (5|2), -36 (4|1), -48 (2|2), -64 (1|1), -64 (1|1), -36 (1|1); the two -64 cherries of
    # the quad {0,4,8,12} cancel and X sits at -50.  Not done: the closed order of Lambda(B) on the tree (a divided difference of
    # prod_(i not in B) 1/(T + w_i), with binomial parity coefficients) and the comparison with ord P3 - ord V that the rung (3,4) needs.
    def cm44(a, b_):
        r = 0
        while b_:
            if b_ & 1:
                r ^= a
            a <<= 1
            b_ >>= 1
        return r

    def trie44(J, idx, bit=0):
        if len(idx) == 1:
            return idx[0]
        while True:
            L = [i for i in idx if not (J[i] >> bit) & 1]
            R = [i for i in idx if (J[i] >> bit) & 1]
            if L and R:
                return (bit, trie44(J, L, bit + 1), trie44(J, R, bit + 1))
            bit += 1

    def leaves44(t):
        return [t] if isinstance(t, int) else leaves44(t[1]) + leaves44(t[2])

    def nodes44(J):
        ks = [1 + 4 * j for j in J]
        H_ = (max(ks) - 1) // 2
        bb = [((1 << k_) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        N = len(w)
        Fp = []
        for i in range(N):
            p_ = 1
            for a in range(N):
                if a != i:
                    p_ = cm44(p_, w[i] ^ w[a])
            Fp.append(p_)
        D = 1
        for f_ in Fp:
            D = cm44(D, f_)
        lam = []
        for i in range(N):
            p_ = 1
            for j in range(N):
                if j != i:
                    p_ = cm44(p_, Fp[j])
            lam.append(p_)
        Xn = 0
        for i in range(N):
            Xn ^= cm44(w[i], cm44(lam[i], lam[i]))
        out = []

        def walk(t_):
            if isinstance(t_, int):
                return
            bit, A, B = t_
            la, lb = leaves44(A), leaves44(B)
            ra, rb = min(la, key=lambda i: J[i]), min(lb, key=lambda i: J[i])
            if J[rb] < J[ra]:
                A, B, la, lb, ra, rb = B, A, lb, la, rb, ra
            Lb = 0
            for j in lb:
                Lb ^= lam[j]
            out.append((len(la), len(lb), cm44(w[ra] ^ w[rb], cm44(Lb, Lb))))
            walk(A)
            walk(B)
        walk(trie44(J, list(range(N))))
        tot = 0
        for _, _, t_ in out:
            tot ^= t_
        assert tot == Xn                                                                          # (44a)
        oD = 2 * ord1(F2L(D))
        return ord1(F2L(Xn)) - oD, [(na, nb, ord1(F2L(t_)) - oD if t_ else None) for na, nb, t_ in out]
    oX, terms = nodes44([0, 1, 2, 4, 8, 9, 12])
    assert oX == -50 and terms == [(5, 2, -22), (4, 1, -36), (2, 2, -48), (1, 1, -64), (1, 1, -64), (1, 1, -36)]
    rnd = random.Random(44)
    uniq = 0
    for _ in range(14):
        oX, terms = nodes44(sorted(rnd.sample(range(0, 64), 7)))
        fin = [t_ for t_ in terms if t_[2] is not None]
        mn = min(t_[2] for t_ in fin)
        lead = [t_ for t_ in fin if t_[2] == mn]
        assert all(na % 2 == 1 and nb % 2 == 1 for na, nb, _ in lead)                             # (44b)
        if len(lead) == 1:
            assert oX == mn
            uniq += 1
    print(f"(44) X = sum_nodes delta Lambda(B)^2 exact; leading nodes odd|odd, ord X = unique minimal node ({uniq} of 14); orbit X at -50 "
          f"after the quad's two cherries cancel [{time.time() - t0:.0f} s]")
    # ---- (45): the order of a partial residue mass on the 2-adic tree ----
    # (45a) [P] Divided-difference form.  For a child B (m points) of the node nu (chord d_nu, sibling A with a points), F'(w_j) =
    # F_B'(w_j) / G_B(w_j) with G_B(T) = prod_(i not in B) 1/(T + w_i), so Lambda(B) = sum_(j in B) G_B(w_j)/F_B'(w_j) = G_B[w_B], the divided
    # difference.  Expanding G_B around a centre c in B (t_j = w_j + c): G_B(c + t) = G_B(c) sum_n h_n(R) t^n with R_i = 1/(c + w_i), and the
    # divided difference of t^n over m nodes is h_(n-m+1)(t_B), so
    #   Lambda(B) = G_B(c) sum_(n >= m-1) h_n(R) h_(n-m+1)(t_B).
    # (45b) [P] Leading order.  ord(c + w_i) = d(B, i) exactly (isosceles), ord t_j >= 2 d_nu, and every R_i has order >= -d_nu with equality
    # exactly for the a sibling points, which agree to leading order; so the n = m - 1 term leads with h_(m-1)(R) = C(a + m - 2, m - 1) R_0^(m-1)
    # + deeper.  Hence ord Lambda(B) >= -S_B - (m - 1) d_nu, S_B = sum_(i not in B) d(B, i), with equality when C(a + m - 2, m - 1) is odd, and
    # the node term of (44) has order d_nu + 2 ord Lambda(B) = d_nu - 2 S_B - 2 (m - 1) d_nu.  [T] On 150 random seven-point sets every
    # node with C odd (742) has exactly this order; the C-even nodes sit 4 to 20+ deeper.
    # (45c) [T] The rung (3,4) at the minimal node: with ord X = the unique minimal node term, the trivial bound ord P3 >= min triple
    # energy already gives 2 ord X <= ord P3 - ord V - 4 on 142 of 150 sets; the other 8 need the cancellation of sigma3 = P3 itself
    # (ord P3 - min triple energy = 8 or more), two of them rung-tight.  Not done: sigma3's own least-family order in the same tree terms.
    def chord45(J, a, b_):
        return 2 ** (v2(J[a] - J[b_]) + 1)

    def binodd45(n, k_):
        return (k_ & n) == k_

    def nodecheck45(J):
        oX, terms = nodes44(J)
        preds = []

        def walk(t_):
            if isinstance(t_, int):
                return
            bit, A, B = t_
            la, lb = leaves44(A), leaves44(B)
            if min(J[i] for i in lb) < min(J[i] for i in la):
                la, lb, A, B = lb, la, B, A
            dn = 2 ** (bit + 1)
            S = sum(chord45(J, lb[0], i) for i in range(len(J)) if i not in lb)
            preds.append((len(la), len(lb), dn - 2 * S - 2 * (len(lb) - 1) * dn, binodd45(len(la) + len(lb) - 2, len(lb) - 1)))
            walk(A)
            walk(B)
        walk(trie44(J, list(range(len(J)))))
        for (na, nb, act), (pa, pb, pr, codd) in zip(terms, preds):
            assert (na, nb) == (pa, pb)
            if codd:
                assert act == pr
            else:
                assert act is None or act >= pr
        return len(preds)
    rnd = random.Random(45)
    cnt45 = nodecheck45([0, 1, 2, 4, 8, 9, 12])
    for _ in range(12):
        cnt45 += nodecheck45(sorted(rnd.sample(range(0, 64), 7)))
    print(f"(45) Lambda(B) = G_B(c) sum h_n(R) h_(n-m+1)(t): ord = -S_B - (m-1) d_nu when C(a+m-2, m-1) odd, checked on {cnt45} nodes "
          f"[{time.time() - t0:.0f} s]")
    # ---- (46): the rung (3,4) as a variance on the 2-adic tree ----
    # (46a) [P] Variance form.  With lambda_i = 1/F'(w_i) and mu_k = sum_i w_i^k lambda_i^2, Cauchy-Binet and additive squaring give
    # sigma3/sigma7 = sum_(|Q|=4) Delta(Q) prod_Q lambda = sqrt(det[mu_(r+s)]_(r,s<=3)); mu_2k = (sum w^k lambda)^2 = 0 for k <= 5 makes the
    # Hankel matrix a checkerboard, so sigma3/sigma7 = mu1 mu5 + mu3^2, mu1 = X.  With rho_i = w_i lambda_i^2 / X (sum rho = 1) this is
    #   Q := sigma3 sigma7 / sigma5^2 = P3/(V X^2) = <w^4> + <w^2>^2 = sum_(i<j) rho_i rho_j (w_i + w_j)^4,
    # and telescoping w_i^4 along the tree, Q = sum_nu delta_nu^4 rho(B_nu) rho(B_nu^c), rho(B) = M(B)/X, M(B) = sum_(i in B) w_i lambda_i^2.
    # The rung (3,4) is ord Q >= 4.  Exact identities checked: P3 V^7 = sum_(i<j) r_i r_j (w_i + w_j)^4 = sum_nu delta^4 R(B) (R(B) + R),
    # r_i = w_i (lambda_i V^2)^2, R(B) = sum_B r_i, R = sum r_i.
    # (46b) [P] sigma3 = P3 on the tree: P3 = sum_nu delta_nu^2 W(B_nu), W(B) = sum_(j in B) w_j = W(B^c) (sum w = 0), the sum over whichever
    # of B, B^c is even; ord W >= the chord of its topmost odd|odd node.  [T] On the 8 sets of (45c) the node form has no cancellation:
    # ord P3 = its least node term (16, 16, 16, 40, 16, 16, 16, 40), where the triple-energy form cancelled by 8 or more.
    # (46c) [P] The leading node terms of X are cherries: by (45b) a node of size n has formula order -(2n - 3) d - 2 R (R = the chords
    # from the node to the outside), and child minus parent is -(2 n_child - 3)(d_child - d_parent) < 0; cherries are exact (C(0,0) = 1).
    # (46d) [P] Mass bound: M(B_nu) = w_rep(B) Lambda(B)^2 + (node terms inside B), and ord w >= 2, so ord M(B_nu) >= t* + 2 - d_nu
    # (t* = least node term).  If ord M(B) >= ord X the Q node term has order >= 4 d_nu; otherwise M(B^c) = X + M(B) has the order of
    # M(B) and the term has order >= 2 d_nu + 4 - 2 r, r = ord X - t*.  Over the residue field F2 an odd number of leading cherries gives
    # r = 0, hence ord Q >= 8: the rung with 4 to spare.  Seven points carry at most three cherries, so the one open case is two.
    # (46e) [P] Two leading cherries, lowest common ancestor kappa (chord e): M(B_kappa) holds exactly one of them and its other terms
    # are deeper (the w_rep term by at least 2), so the kappa term of Q has order exactly 4 e - 2 r.  The rung at kappa is the
    # parallelogram tie rule r <= 2 e - 2, tight exactly when r = 2 e - 2.
    # (46f) [C] Separation lemma: for every node, ord X <= ord M(B_nu) + 2 d_nu - 2 (equivalently every Q node term has order >= 4); it
    # implies the rung, and at kappa it is the tie rule.  [T] Every Q node term >= 4 on 300 random sets (qnode.py); r <= 2 e - 2 on all
    # 127 two-cherry ties among 1500 sets (54 equalities); the pair alone rises by e or 2 e - 2 (tie2.py); on all 9842 labelled
    # seven-leaf trees with bits <= 7 the lower bounds of (46d) plus the tie rule close every tree but 20 of shape 1 + (2 + (2 + 2)),
    # where the pair's rise meets the outer cherry (sampled lifts: three-term cancellation r = 22 < 30, ord Q = 4 at the chord-4 node).
    # [T] The 8 sets of (45c): two are single-cherry (ord Q = 28, 24); six have a tied pair at e = 4 with r = 6 (ord Q = 4, kappa tight)
    # or r = 4 (ord Q = 8).  [T] Census of 2500 random sets (tightshape.py): every slack >= 4; the 97 tight sets all have two leading
    # cherries, in shapes (2+1)+4 (29), 2+(1+4) (42), 1+((1+2)+(1+2)) (25), 1+(2+(1+(1+2))) (1); the orbit is tight at kappa (r = 14 = 2e - 2).
    def qdata46(J):
        ks = [1 + 4 * j for j in J]
        H_ = (max(ks) - 1) // 2
        bb = [((1 << k_) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        N = len(w)

        def pw(a, n):
            r_ = 1
            for _ in range(n):
                r_ = cm44(r_, a)
            return r_
        V = 1
        for i, j in itertools.combinations(range(N), 2):
            V = cm44(V, w[i] ^ w[j])
        Fp = []
        for i in range(N):
            p_ = 1
            for a in range(N):
                if a != i:
                    p_ = cm44(p_, w[i] ^ w[a])
            Fp.append(p_)
        lam = []
        for i in range(N):
            p_ = 1
            for j in range(N):
                if j != i:
                    p_ = cm44(p_, Fp[j])
            lam.append(p_)
        r = [cm44(w[i], cm44(lam[i], lam[i])) for i in range(N)]
        R = 0
        for t_ in r:
            R ^= t_
        P3 = 0
        for v in w:
            P3 ^= pw(v, 3)
        rhs = 0
        for i, j in itertools.combinations(range(N), 2):
            rhs ^= cm44(cm44(r[i], r[j]), pw(w[i] ^ w[j], 4))
        assert cm44(P3, pw(V, 7)) == rhs                                                          # (46a)
        oD = 2 * ord1(F2L(V))                                    # ord of D = prod F' = V^2
        nodes = []

        def walk(t_):
            if isinstance(t_, int):
                return
            bit, A, B = t_
            la, lb = leaves44(A), leaves44(B)
            ra, rb = min(la, key=lambda i: J[i]), min(lb, key=lambda i: J[i])
            if J[rb] < J[ra]:
                A, B, la, lb, ra, rb = B, A, lb, la, rb, ra
            dl = w[ra] ^ w[rb]
            Lb, RB, WB = 0, 0, 0
            for j in lb:
                Lb ^= lam[j]
                RB ^= r[j]
                WB ^= w[j]
            nodes.append(dict(d=2 ** (bit + 1), A=la, B=lb, T=cm44(dl, cm44(Lb, Lb)), RB=RB,
                              Qt=cm44(pw(dl, 4), cm44(RB, RB ^ R)), Pt=cm44(cm44(dl, dl), WB)))
            walk(A)
            walk(B)
        walk(trie44(J, list(range(N))))
        sQ, sP, sX = 0, 0, 0
        for n_ in nodes:
            sQ ^= n_["Qt"]
            sP ^= n_["Pt"]
            sX ^= n_["T"]
        assert sQ == rhs and sP == P3 and sX == R                                                # (46a), (46b), (44)
        oX = ord1(F2L(R)) - 2 * oD
        for n_ in nodes:
            n_["o"] = ord1(F2L(n_["T"])) - 2 * oD if n_["T"] else None
            n_["oM"] = ord1(F2L(n_["RB"])) - 2 * oD if n_["RB"] else None
            n_["oQ"] = ord1(F2L(n_["Qt"])) - 2 * ord1(F2L(R)) if n_["Qt"] else None
        ts = min(n_["o"] for n_ in nodes if n_["o"] is not None)
        lead = [n_ for n_ in nodes if n_["o"] == ts]
        assert all(len(n_["A"]) == 1 and len(n_["B"]) == 1 for n_ in lead)                     # (46c)
        rr = oX - ts
        for n_ in nodes:
            assert n_["oM"] is None or n_["oM"] >= ts + 2 - n_["d"]                             # (46d)
        qmin = min(n_["oQ"] for n_ in nodes if n_["oQ"] is not None)
        if len(lead) % 2:
            assert rr == 0 and qmin >= 8                                                        # (46d)
            e46 = None
        else:
            assert len(lead) == 2
            e46 = chord45(J, lead[0]["B"][0], lead[1]["B"][0])
            kap = [n_ for n_ in nodes if (set(lead[0]["A"] + lead[0]["B"]) <= set(n_["A"]) and set(lead[1]["A"] + lead[1]["B"]) <= set(n_["B"]))
                   or (set(lead[1]["A"] + lead[1]["B"]) <= set(n_["A"]) and set(lead[0]["A"] + lead[0]["B"]) <= set(n_["B"]))]
            assert len(kap) == 1 and kap[0]["d"] == e46 and kap[0]["oQ"] == 4 * e46 - 2 * rr       # (46e)
        assert qmin >= 4                                                                        # (46f) [T]
        oQ = ord1(F2L(rhs)) - 2 * ord1(F2L(R))
        oP3 = ord1(F2L(P3))
        pmin = min(ord1(F2L(n_["Pt"])) for n_ in nodes if n_["Pt"])
        return oQ, len(lead), e46, rr, oP3, pmin
    exc46 = [[10, 11, 33, 35, 54, 56, 57], [10, 23, 25, 28, 45, 48, 54], [1, 14, 18, 19, 21, 28, 31], [5, 16, 25, 39, 48, 55, 57],
             [1, 6, 28, 40, 50, 53, 55], [6, 9, 12, 20, 31, 46, 59], [1, 12, 13, 35, 38, 48, 63], [2, 6, 12, 18, 20, 38, 44]]
    want46 = [(4, 2, 4, 6), (8, 2, 4, 4), (8, 2, 4, 4), (28, 1, None, 0), (8, 2, 4, 4), (4, 2, 4, 6), (8, 2, 4, 4), (24, 1, None, 0)]
    for J, wnt in zip(exc46, want46):
        oQ, nl, e46, rr, oP3, pmin = qdata46(J)
        assert (oQ, nl, e46, rr) == wnt and oP3 == pmin                                         # (46b), (46f) on the sets of (45c)
    oQ, nl, e46, rr, oP3, pmin = qdata46([0, 1, 2, 4, 8, 9, 12])
    assert (nl, rr) == (2, 14) and e46 == 8 and oQ == 4                                         # orbit: the quad's cherries, kappa tight
    print(f"(46) Q = sigma3 sigma7/sigma5^2 = sum rho_i rho_j (w_i+w_j)^4 = sum_nu delta^4 rho(B) rho(B^c); leading X terms are cherries; "
          f"odd lead => ord Q >= 8; tied pair => kappa term 4e - 2r; 9 sets [{time.time() - t0:.0f} s]")
    # ---- (47): the tie rule by the derivative in u ----
    # (47a) [P] Difference times sum.  b_J = D_(4J+1)(z)/D_1(z) (z^2 = x, D_n(z) = z^n + z^-n), and D_a + D_b = D_((a+b)/2) D_((a-b)/2), so
    #   b_J + b_K = D_(K-J)(x) E(J+K),  E(s) = D_(2s+1)(z)/D_1(z) = 1 + sum_(i<=s) D_i(x) = x^-s (1 + x^(2s+1))/(1 + x),
    # a Dickson polynomial in u = x + 1/x of the class difference times a unit of the class sum (cos a - cos b = sin sin).
    # (47b) [P] Derivative lemma.  Every quantity here lies in F2((u)); with d/dx, x f' = u df/du is the odd-u part of f, so
    # ord f <= ord f' (pi-ticks) and squares have zero derivative.  D_n(x) is a square for n even, so for a node below the bit-0 root
    # dlog delta = dlog E(s), s = the sum of the two representative classes, and ord(dlog E(s) + dlog E(s')) = 2^(v2(s - s') + 1) - 2.
    # (47c) [P] Normalised derivative bound.  For any node term T_c, X/T_c = sum_mu T_mu/T_c and (T_mu/T_c)' = (T_mu/T_c)(dlog delta_mu
    # + dlog delta_c) (Lambda^2 is a square), so ord X <= t_c + ord (X/T_c)', whose terms have orders (t_mu - t_c) + 2^(v2(s_mu - s_c)+1) - 2;
    # a uniquely least term bounds ord X.  The constant 2d - 2 of the separation lemma is this term for two dipoles split at chord d.
    # (47d) [P] Pair tie rule.  For two tied leading cherries (common ancestor kappa, chord e = 2^(b+1)), T1/T2 = (E(s2)/E(s1)) x square,
    # so ord(T1/T2 - 1) <= ord (T1/T2)' = 2^(v2(s1 - s2) + 1) - 2; and v2(s1 - s2) = b + 1, because s1 - s2 = 2(p1 - p2) + (D1 - D2) and a tie
    # with exactly one cherry at chord 2e is impossible (it would need d2 + 2 s2' = 2e(|K2| - 1) against d2 + 2 s2' >= 4e(|K2| - 1)).
    # Hence the pair rises by at most 2e - 2.
    # (47e) [P] Parity at a four-point kappa.  All factors of T1/T2 then have depth >= e and their pi^e coefficients add: E(s2)/E(s1)
    # gives 1, each outsider at chord e/2 gives 1, everything else is deeper.  So the pair rises by exactly e iff an even number of
    # outsiders sit at chord e/2.  Otherwise T1/T2 - 1 = psi^2 mod pi^(2e-1), psi = (x^(-g/2) - 1) + eta sum_o 1/(w_q1 + w_o) (g = s2 - s1,
    # eta = w_q1 + w_q2), and [T] ord psi = e - 1, so the rise is 2e - 2 (every odd-parity tie among 600 sets, tie3.py).
    # (47f) [T] SL at kappa: of 63 two-cherry ties (600 sets), 62 are closed by proved criteria: (47c) with a unique least term
    # <= 2e - 2 (39), or (47e) with the remaining terms deeper than t* + e (even parity), or with a unique least other term <= e (odd
    # parity).  The last one, [1, 3, 10, 11, 23, 26, 31], needs ord psi = e - 1.  The 20 trees of shape 1 + (2 + (2 + 2)): the least
    # term of (47c) is the outer cherry, at (t3 - t*) + 2 d_nu - 2 = 16 + 6 = 22 = r, which is the separation lemma at the chord-4 node
    # with equality (ord Q = 4).
    # (47g) [D] The sigma-profile route is not shorter: its exact steps reproduce (46d) (second differences >= the root chord give
    # ord Q >= 8 when sigma5 is exact), and sigma5 is inexact exactly at the ties of X, which need (47d) - (47f) anyway.
    def der47(p):
        r_, i = 0, 1
        while p >> i:
            if i & 1 and (p >> i) & 1:
                r_ |= 1 << (i - 1)
            i += 1
        return r_

    def od47(a, b_):
        """ord of (a/b)' for polynomials a, b (bits)"""
        return ord1(F2L(cm44(der47(a), b_) ^ cm44(a, der47(b_)))) - 2 * ord1(F2L(b_))
    rnd = random.Random(47)
    for _ in range(40):                                                                       # (47a)
        J, K = sorted(rnd.sample(range(0, 60), 2))
        H_ = 2 * K
        bJ = ((1 << (4 * J + 1)) - 1) << (H_ - 2 * J)
        bK = ((1 << (4 * K + 1)) - 1) << (H_ - 2 * K)
        rhs = cm44((1 << (2 * (K - J))) | 1, (1 << (2 * (J + K) + 1)) - 1)
        lhs = bJ ^ bK
        assert lhs >> ((lhs & -lhs).bit_length() - 1) == rhs
    for _ in range(40):                                                                       # (47b)
        s1, s2 = rnd.sample(range(1, 200), 2)
        if (s1 - s2) % 2:
            continue
        E1, E2 = (1 << (2 * s1 + 1)) - 1, (1 << (2 * s2 + 1)) - 1
        assert od47(E1, E2) == 2 ** (v2(abs(s1 - s2)) + 1) - 2

    def terms47(J):
        ks = [1 + 4 * j for j in J]
        H_ = (max(ks) - 1) // 2
        bb = [((1 << k_) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        N = len(bb)
        Fp = []
        for i in range(N):
            p_ = 1
            for a in range(N):
                if a != i:
                    p_ = cm44(p_, bb[i] ^ bb[a])
            Fp.append(p_)
        D = 1
        for f_ in Fp:
            D = cm44(D, f_)
        oD = ord1(F2L(D))
        lam = []
        for i in range(N):
            p_ = 1
            for j in range(N):
                if j != i:
                    p_ = cm44(p_, Fp[j])
            lam.append(p_)
        nodes = []

        def walk(t_):
            if isinstance(t_, int):
                return
            bit, A, B = t_
            la, lb = leaves44(A), leaves44(B)
            ra, rb = min(la, key=lambda i: J[i]), min(lb, key=lambda i: J[i])
            if J[rb] < J[ra]:
                A, B, la, lb, ra, rb = B, A, lb, la, rb, ra
            Lb = 0
            for j in lb:
                Lb ^= lam[j]
            T = cm44(bb[ra] ^ bb[rb], cm44(Lb, Lb))
            nodes.append(dict(d=2 ** (bit + 1), A=la, B=lb, ra=ra, rb=rb, s=J[ra] + J[rb], T=T,
                              o=ord1(F2L(T)) - 2 * oD if T else None))
            walk(A)
            walk(B)
        walk(trie44(J, list(range(N))))
        Xn = 0
        for n_ in nodes:
            Xn ^= n_["T"]
        return nodes, Xn, ord1(F2L(Xn)) - 2 * oD, oD

    def tie47(J):
        nodes, Xn, oX, oD = terms47(J)
        ts = min(n_["o"] for n_ in nodes if n_["o"] is not None)
        c1, c2 = [n_ for n_ in nodes if n_["o"] == ts]
        e = chord45(J, c1["rb"], c2["rb"])
        assert v2(abs(c1["s"] - c2["s"])) == v2(e) and od47(c1["T"], c2["T"]) == 2 * e - 2       # (47d)
        rise = ord1(F2L(c1["T"] ^ c2["T"])) - 2 * oD - ts
        assert rise <= 2 * e - 2                                                                # (47d)
        kap = [i for i in range(len(J)) if (J[i] - J[c1["rb"]]) % (e // 2) == 0]
        nout = sum(1 for i in range(len(J)) if i not in kap and chord45(J, i, c1["rb"]) == e // 2)
        if len(kap) == 4:
            assert (rise == e) == (nout % 2 == 0)                                               # (47e)
        best = None
        for c in (c1, c2):
            assert oX - ts <= od47(Xn, c["T"])                                                  # (47c)
            pr = sorted((n_["o"] - ts + (0 if n_["d"] == 2 else 2 ** (v2(abs(n_["s"] - c["s"])) + 1) - 2)) for n_ in nodes
                        if n_ is not c and n_["o"] is not None)
            if len(pr) == 1 or pr[1] > pr[0]:
                assert od47(Xn, c["T"]) == pr[0]                                                # (47c): the unique least term
                best = pr[0] if best is None else min(best, pr[0])
        return e, rise, oX - ts, nout, len(kap), best
    out47 = []
    for J in exc46[:3] + exc46[4:7] + [[0, 1, 2, 4, 8, 9, 12], [0, 1, 3, 11, 19, 27, 33], [1, 3, 10, 11, 23, 26, 31]]:
        out47.append(tie47(J))
    assert all(o_[:5] in ((4, 6, 6, 3, 4), (4, 6, 4, 3, 4)) for o_ in out47[:6])                 # (45c) ties: odd parity, rise 6
    assert out47[6] == (8, 14, 14, 1, 4, 14)                                                  # orbit: odd parity, rise 2e - 2
    assert out47[7] == (16, 16, 22, 0, 4, 22)                                                 # 1 + (2 + (2 + 2)): derivative gives r
    assert out47[8][:5] == (8, 14, 12, 1, 4)                                                  # the case left to ord psi = e - 1
    print(f"(47) chord = D_(K-J) E(J+K); ord f <= ord f' on F2((u)); pair rise <= 2e - 2 and = e iff even outsiders at e/2 "
          f"(|kappa| = 4); normalised derivative bound on {len(out47)} tie sets [{time.time() - t0:.0f} s]")
    # ---- (48): the exact pair-rise law at a four-point kappa ----
    # (48a) [P] Seven points, kappa = two cherries (chords d), three outsiders o at chords d_o <= e/2 from kappa.  With Y_J = x^(-2J)
    # the chord law (47a) reads b_J + b_K = (Y_J + Y_K)(1 + x/(Y_J Y_K))/(1 + x) (Joukowski, b = (Y + x/Y)/(1 + x)).  In (47e)
    # psi = tau H, tau = 1 + x^(q1 - q2) (order e/2; x^(-g/2) agrees with it mod pi^e), H = 1 + tau kappa1 sum_o 1/(w_q1 + w_o),
    # kappa1 = (Y_q1 + x/Y_q2)/(1 + x) a unit.  Splitting each outsider's ratio into its Y-part and its Joukowski part:
    #   H = H_GP + (#outsiders) pi^(e/2 - 1) + O(pi^(e/2)),  H_GP = 1 + sum_o tau/(1 + y^(o - q1)),  y = x^2;
    # each Joukowski part has order exactly e/2 - 1 (odd, so it cannot meet the even-order H_GP).  With w = 1 + y, M = e/4 and
    # n_o = d_o/2, Frobenius gives tau/(1 + y^(o-q1)) = w^(M - n_o) V^M / U^(n_o) with units V, U = 1 mod w, so
    #   H_GP = 1 + sum_o w^(M - n_o)  mod w^M.
    # Hence, with three outsiders: an even number at chord e/2 gives ord H = 0 and the pair rises by e; an odd number gives ord H =
    # min(e/2 - 1, e/2 - d*), d* the largest outsider chord below e/2 carried an odd number of times, and the pair rises by
    #   2e - 2 when the far outsiders pair up level by level, and by 2e - 2 d* otherwise.
    # [X] (47e)'s "[T] ord psi = e - 1" is not general: the caterpillar 4+1+1+1 with outsider chords (2, 4, 8), e = 16, rises by 24.
    # (48b) [T] The law is exact on every four-point tie of 600 random sets (52) and of 120 caterpillar-rich sets (75) (pairlaw.py).
    # (48c) [T] SL at kappa in those censuses: r is fixed by proved rules in every four-point case (the exact pair rise against a
    # uniquely least remaining term), and by (47c) in every six-point case (11 of 11).  [X] A uniquely least term of (47c) is not
    # general: 24 of 63 ties have the c1 term tied with another at 2e - 2 (they cancel).  Open for R2 at N = 7: the pair law at a
    # six-point kappa, and a case-free reason why one of the rules always applies (SL at the other nodes).
    def law48(J):
        nodes, Xn, oX, oD = terms47(J)
        ts = min(n_["o"] for n_ in nodes if n_["o"] is not None)
        c1, c2 = [n_ for n_ in nodes if n_["o"] == ts]
        e = chord45(J, c1["rb"], c2["rb"])
        q1 = c1["rb"]
        kap = [i for i in range(len(J)) if (J[i] - J[q1]) % (e // 2) == 0]
        assert len(kap) == 4
        lev = {}
        for i in range(len(J)):
            if i not in kap:
                lev[chord45(J, i, q1)] = lev.get(chord45(J, i, q1), 0) + 1
        if lev.get(e // 2, 0) % 2 == 0:
            pred = e
        else:
            odd = [dd for dd, m in lev.items() if dd < e // 2 and m % 2]
            pred = 2 * e - 2 if not odd else 2 * e - 2 * max(odd)
        rise = ord1(F2L(c1["T"] ^ c2["T"])) - 2 * oD - ts
        assert rise == pred                                                                     # (48a)
        rest = sorted(n_["o"] - ts for n_ in nodes if n_ is not c1 and n_ is not c2 and n_["o"] is not None)
        if rest[0] != pred and (len(rest) == 1 or rest[1] > rest[0] or rest[0] > pred):
            assert oX - ts == min(rest[0], pred)                                                # (48c)
        return e, pred, oX - ts
    sets48 = exc46[:3] + exc46[4:7] + [[0, 1, 2, 4, 8, 9, 12], [0, 1, 3, 11, 19, 27, 33], [1, 3, 10, 11, 23, 26, 31],
                                         [0, 1, 2, 4, 8, 16, 24], [0, 3, 4, 5, 8, 16, 24], [0, 1, 4, 6, 8, 16, 24]]
    out48 = [law48(J) for J in sets48]
    assert out48[6:] == [(8, 14, 14), (16, 16, 22), (8, 14, 12), (16, 24, 24), (16, 30, 30), (16, 24, 24)]
    print(f"(48) pair rise at a four-point kappa: e, 2e - 2 or 2e - 2 d* by the outsider levels, exact on {len(out48)} ties "
          f"[{time.time() - t0:.0f} s]")
    # ---- (49): the tau-profile at m = 3 (o026qp claims 123-133, the twisted committee sums) ----
    # tau_3 = sum_(|B| = 3) V(B) e2(B) over centred points (sum w = 0), u-orders, top split K = K0 (odd) + K1 (even), chord d.
    # (49a) [P] The inner sums.  For a pair b, c (sigma = b + c, pi = b c), V(a, b, c) e2(a, b, c) = sigma (sigma a^3 + (sigma^2 + pi) a^2
    # + pi^2): a cubic in the third point, so the extra e2 weight breaks the additive collapse of claim 127 only through the a^3 term.
    # Summing over the odd half, sum_(K0) f(a) = f(w0) + sigma Q3(K0), Q3 = P3 + P1^3; summing over pairs of the even half,
    # sum sigma^2 = s2^2, sum (sigma^3 + sigma pi) = P3(K1), sum sigma pi^2 = P3 P1^2 + P5; centring gives w0 = sum_(K0) w = s2 = sum_(K1) w.
    # Recentring at c1 in K1 (sum (c + x)^5 = P5(x) + c P1^4 + c^4 P1 over an even set), with eta = w0 + c1 (order d):
    #   T_1 = sum_(a in K0, b<c in K1) V e2 = Q5(K1 - c1) + s2 eta^4 + s2^4 eta + Q3(K0) s2^2,    Q5 = P5 + P1^5,
    # the twin of claim 127's S_1 = Q(c1) + s2 eta^2 + s2^2 eta, and T_2 = 0 (as S_2 = 0): the pair sums of an odd half vanish.
    # (49b) [P] The odd half's term is harmless: for an odd cluster Q3 = e3 + e1 e2 = sigma3(K0) is translation invariant, of order >= 6d,
    # so Q3(K0) s2^2 sits >= 2d + ord s2 below the leading s2 eta^4 (order ord s2 + 4d); s2^4 eta sits >= 3d below.
    # (49c) [P] tau's single-cluster quantity Q5(K) = P5 + P1^5 (x = w - c, c in K, |K| even; reference-independent at the law's precision).
    # Odd|odd node (chord delta, c the references' chord, s = P1' + P1''): Q5 = P5' + P5'' + c^4 P1' + c P1'^4 + s^5, so ord Q5 >= ord P1 + 5 delta.
    # Even|even node: Q5 = Q5' + Q5'' + P1'' A (A^3 + P1''^3), A = P1' + c (order delta), the cross term of order exactly ord P1'' + 4 delta.
    # By induction (base |K| = 2: Q5 = 0), ord Q5 >= ord P1 + 4 delta - k, k = ord(P1' + P1'') - min(ord P1', ord P1''): the single-cluster law
    #   ord Q5(K) >= ord P1(K) + 3 delta  holds exactly when claim 132's bound k <= delta does (the same Lucas-carry lemma),
    # while tau at m = 3 needs only ord Q5(K1) > ord P1(K1) + 4d, which follows from the weaker k <= 2 delta - 1 (delta >= 2d).
    # (49d) [P modulo k <= 2 delta - 1] No one-tick excess for tau at m = 3: ord T_1 = ord P1(K1) + 4d exactly, its leading term s2 eta^4
    # never meets a tie (Q5 sits >= 3 delta - 4d >= 2d below it given claim 132, and strictly below given the weaker bound), unlike
    # sigma's S_1, whose tie at Q(c1) gives claim 128's one-tick excess.
    # (49e) [T] T_1 identity and exactness on 150 seven-point sets (all splits); 1,500 clusters of 4, 6, 8 points: odd|odd margins >= 5 delta,
    # the even|even recursion exact, k <= delta at all 718 even|even nodes, margin >= 3 delta with equality at 261 (tau3.py, tau5c.py).
    UM49 = (1 << 600) - 1

    def um49(a, b_):
        r_ = 0
        while a:
            r_ ^= b_ << ((a & -a).bit_length() - 1)
            a &= a - 1
        return r_ & UM49

    def uo49(a):
        return (a & -a).bit_length() - 1 if a else None

    def ub49(k_):
        s_ = (k_ - 1) // 2
        return sum(1 << c for c in range(s_ + 1) if comb(s_ + c, 2 * c) % 2)

    def up49(a, m):
        r_ = 1
        for _ in range(m):
            r_ = um49(r_, a)
        return r_

    def ps49(xs, m):
        s_ = 0
        for x_ in xs:
            s_ ^= up49(x_, m)
        return s_

    def V49(p_):
        r_ = 1
        for a, b_ in itertools.combinations(p_, 2):
            r_ = um49(r_, a ^ b_)
        return r_

    def e2_49(a, b_, c):
        return um49(a, b_) ^ um49(a, c) ^ um49(b_, c)
    rnd = random.Random(49)
    cnt49 = 0
    for _ in range(40):
        js = rnd.sample(range(rnd.choice([16, 32, 64])), 7)
        bb = [ub49(1 + 4 * j) for j in js]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        bit = 0
        while len({(j >> bit) & 1 for j in js}) == 1:
            bit += 1
        d = 1 << bit
        I0 = [i for i in range(7) if not (js[i] >> bit) & 1]
        I1 = [i for i in range(7) if (js[i] >> bit) & 1]
        A, Bh = (I0, I1) if len(I0) % 2 else (I1, I0)
        T1 = T2 = 0
        for a in A:
            for b_, c in itertools.combinations(Bh, 2):
                T1 ^= um49(V49([w[a], w[b_], w[c]]), e2_49(w[a], w[b_], w[c]))
        for a, a2 in itertools.combinations(A, 2):
            for b_ in Bh:
                T2 ^= um49(V49([w[a], w[a2], w[b_]]), e2_49(w[a], w[a2], w[b_]))
        assert T2 == 0                                                                          # (49a)
        c1 = w[Bh[0]]
        xs = [w[b_] ^ c1 for b_ in Bh]
        s2 = ps49([w[b_] for b_ in Bh], 1)
        assert s2 == ps49([w[a] for a in A], 1) == ps49(xs, 1)
        q5 = ps49(xs, 5) ^ up49(s2, 5)
        q3 = ps49([w[a] for a in A], 3) ^ up49(s2, 3)
        eta = s2 ^ c1
        assert uo49(eta) == d
        assert T1 == q5 ^ um49(s2, up49(eta, 4)) ^ um49(up49(s2, 4), eta) ^ um49(q3, um49(s2, s2))  # (49a)
        if s2:
            assert uo49(T1) == uo49(s2) + 4 * d and (not q5 or uo49(q5) > uo49(s2) + 4 * d)       # (49d)
            assert not q3 or uo49(q3) >= 6 * d                                                  # (49b)
        cnt49 += 1
    st49 = {"odd": 0, "even": 0}
    for _ in range(300):
        n = rnd.choice([4, 6, 8])
        js = rnd.sample(range(rnd.choice([16, 32, 64, 128])), n)
        bit = 0
        while len({(j >> bit) & 1 for j in js}) == 1:
            bit += 1
        dl = 1 << bit
        wa = [ub49(1 + 4 * j) for j in js if not (j >> bit) & 1]
        wb = [ub49(1 + 4 * j) for j in js if (j >> bit) & 1]

        def q5c(ws):
            xs = [x_ ^ ws[0] for x_ in ws]
            p1 = ps49(xs, 1)
            return ps49(xs, 5) ^ up49(p1, 5), p1
        Q, P1 = q5c(wa + wb)
        if not P1:
            continue
        if len(wa) % 2:
            assert not Q or uo49(Q) >= uo49(P1) + 5 * dl                                         # (49c) odd|odd
            st49["odd"] += 1
            continue
        Qa, Pa = q5c(wa)
        Qb, Pb = q5c(wb)
        Av = Pa ^ wa[0] ^ wb[0]
        assert Q == Qa ^ Qb ^ um49(um49(Pb, Av), up49(Av, 3) ^ up49(Pb, 3))                      # (49c) even|even
        k = uo49(P1) - min(x_ for x_ in (uo49(Pa), uo49(Pb)) if x_ is not None)
        assert k <= dl and (not Q or uo49(Q) >= uo49(P1) + 3 * dl)                               # (49c) [T] with claim 132's bound
        st49["even"] += 1
    print(f"(49) tau at m = 3: T_1 = Q5(K1 - c1) + s2 eta^4 + s2^4 eta + Q3(K0) s2^2, T_2 = 0, ord T_1 = ord s2 + 4d on {cnt49} sets; "
          f"Q5 recursion on {sum(st49.values())} clusters [{time.time() - t0:.0f} s]")
    # ---- (50): the tau-profile gluing for every m (o026qp claims 138-141) ----
    # Seven centred points, top split K = K0 (odd) + K1 (even), chord d; T_j = sum over committees with j points in K0 of V(B) e_(m-1)(B).
    # (50a) [P] e_(m-1)(B) = e_(j-1)(B0) e_(m-j)(B1) + e_j(B0) e_(m-j-1)(B1).  In global coordinates the odd half holds the centre (its
    # reference c0 has order >= 2d) and the even half sits at c1 = c0 + eta (order d), w_b = c1 + y_b.  For n = m - j points of B1 the cross
    # product and e_(m-j)(B1) give prod_b F_B0(c1 + y_b) (c1 + y_b), whose leading part is prod_b (c1 + y_b)^(j+1); for odd j this is a
    # function of the squares (c1 + y_b)^2, so its y-dependence runs through e_i(y)^2: the first weight is e_1(y)^2 (lambda = (1, 1)), never
    # e_2(y).  By claim 139 (lambda = (1, 1) is strict) the fold-critical e2 tie that gives sigma its one-tick excess cannot occur in the
    # leading tau term; the second piece e_(n-1)(c1 + y) (n even) carries only odd e_i(y) and an extra K0 degree.  So the leading term is
    #   T_j ~ ttil_j(K0) c1^((j+1)(m-j)) sigma_(m-j)(K1),   ttil_j(K0) = sum_(|B0| = j) V(B0) e_(j-1)(w_B0)  (global coordinates),
    # the odd half carrying the tau weight seen from the centre and the even half only its sigma.
    # (50b) [T] Every inner sum is exact: ord T_j = ord ttil_j(K0) + ord sigma_(m-j)(K1) + (j + 1)(m - j) d (1,452 inner sums, m = 3, 5, 7,
    # 300 sets, 109 of them with a fold-critical K1); T_j = 0 for even j, and sigma_k(X) = 0 whenever k and |X| differ in parity.
    # tau_m equals the least candidate whenever the least is unique (866) and exceeds it by exactly one tick at each two-way tie (34).
    # (50c) [D] The tau convolution: ord tau_m(K) = min over odd j of [ord ttil_j(K0) + ord sigma_(m-j)(K1) + (j + 1)(m - j) d], plus one
    # at a two-way tie.  Its excess pattern is the reverse of sigma's (o026qr claim 15): sigma's one-tick excess sits inside a unique
    # argmin at a fold-critical e2 weight; tau's inner sums have none (the e2 coefficient vanishes by the squares), and its only excess
    # is the parity cancellation of two tied j.  Conditional on claim 139, and [C] a step law for ttil in global coordinates.
    def es50(ws):
        e = [1] + [0] * len(ws)
        for v in ws:
            for i in range(len(ws), 0, -1):
                e[i] ^= um49(e[i - 1], v)
        return e

    def sg50(xs, k_):
        s_ = 0
        for B in itertools.combinations(xs, k_):
            s_ ^= V49(list(B))
        return s_

    def tt50(ws, j):
        s_ = 0
        for B in itertools.combinations(ws, j):
            s_ ^= um49(V49(list(B)), es50(list(B))[j - 1])
        return s_
    rnd = random.Random(50)
    tal50 = {"exact": 0, "unique": 0, "tie": 0}
    for _ in range(40):
        js = rnd.sample(range(rnd.choice([16, 32, 64, 128])), 7)
        bb = [ub49(1 + 4 * j) for j in js]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        bit = 0
        while len({(j >> bit) & 1 for j in js}) == 1:
            bit += 1
        d = 1 << bit
        I0 = [i for i in range(7) if not (js[i] >> bit) & 1]
        I1 = [i for i in range(7) if (js[i] >> bit) & 1]
        K0, K1 = (I0, I1) if len(I0) % 2 else (I1, I0)
        x1 = [w[i] ^ w[K1[0]] for i in K1]
        for X in ([w[i] ^ w[K0[0]] for i in K0], x1):
            for k_ in range(2, len(X) + 1):
                if (len(X) - k_) % 2:
                    assert sg50(X, k_) == 0                                                      # (50b) parity
        for m in (3, 5, 7):
            T = {}
            for B in itertools.combinations(range(7), m):
                j = sum(1 for i in B if i in K0)
                p_ = [w[i] for i in B]
                T[j] = T.get(j, 0) ^ um49(V49(p_), es50(p_)[m - 1])
            tot = 0
            for j, v in T.items():
                tot ^= v
                if j % 2 == 0:
                    assert v == 0                                                               # (50b) even j vanish
            cand = {}
            for j in range(1, m + 1, 2):
                if j > len(K0) or m - j > len(K1):
                    continue
                a = tt50([w[i] for i in K0], j)
                b_ = sg50(x1, m - j) if m - j else 1
                if not a or not b_:
                    continue
                cand[j] = uo49(a) + uo49(b_) + (j + 1) * (m - j) * d
                assert uo49(T[j]) == cand[j]                                                    # (50b) exact inner sums
                tal50["exact"] += 1
            if cand:
                mn = min(cand.values())
                nt = sum(1 for v in cand.values() if v == mn)
                assert uo49(tot) - mn == (0 if nt == 1 else 1)                                  # (50b) excess only at a tie, one tick
                tal50["unique" if nt == 1 else "tie"] += 1
    print(f"(50) tau glues as ttil_j(K0) c1^((j+1)(m-j)) sigma_(m-j)(K1): {tal50['exact']} inner sums exact, tau_m exact at "
          f"{tal50['unique']} unique minima, +1 at {tal50['tie']} two-way ties [{time.time() - t0:.0f} s]")
    # ---- (51): tau's tie excess is d, and the m = 3 step law ----
    # (51a) [P] tau_3 is a power sum.  For a point set X (n points, any coordinates), summing V e2 = sigma (sigma a^3 + (sigma^2 + pi) a^2 + pi^2)
    # over (pair, third point) counts each triple three times (3 = 1), and with sum sigma^2 = (n - 1) P1^2, sum (sigma^3 + sigma pi) = (n - 1) P3,
    # sum sigma pi^2 = P3 P1^2 + P5:  tau_3(X) = n (P5 + P1^2 P3).  So tau_3 vanishes on even sets and tau_3(K) = P5(K) for centred K.
    # (51b) [P] The step law at m = 3 (the recursion of ttil down the tree).  Recentring P5 at the top split (odd half K0 = own-centred
    # points + s2, even half = c1 + y, c1 = s2 + eta): P5(K) = s2 eta^4 + s2^4 eta + Q5(K1 - c1) + P5_own(K0); claim 49's Q3(K0) s2^2 cancels
    # against ttil_3(K0) = P5_own(K0) + s2^2 sigma3(K0) (Q3 = sigma3 on odd sets).  Down the odd spine (nodes nu, even half E_nu, odd half O_nu):
    #   P5(K) = sum_nu [ s_nu eta_nu^4 + s_nu^4 eta_nu + Q5(E_nu - c_nu) ],  s_nu = sum_(E_nu) Box, eta_nu = sum_(O_nu + c_nu) Box,
    # an exact identity in the Box points alone (checked for N = 5, 7, 9).
    # (51c) [P] E-parts.  By claim 134 an even Box sum is G^2 + eps^-1 H^2 with G = g_X(x), so s eta^4 = (G_s eta^2)^2 + eps^-1 (H_s eta^2)^2 and
    # its E-part (claim 143) is G_s eta^2: a tie of two spine terms is decided by ord_eps(G_s eta^2 + G_s' eta'^2).
    # (51d) [T] The tie law.  At m = 3 ties occur only between consecutive spine nodes (bits b, b + 1), the excess is exactly 2^b, the
    # chord of the shallower node, and the two E-parts alone already carry it.  At the top split of tau_m (m = 3, 5, 7) every two-way tie
    # of claim 50 has excess exactly d for d = 1, 2, 4, 8 (48 ties of 1,200 committee sizes; inner sums exact at every d).  So tau's
    # dichotomy is (0, d), the cancellation lemma's (claim 135), not sigma's (0, 2d - 1); claim 50's "one tick" is the d = 1 case.
    # (51e) [D] Mechanism: an excess 2^b is b Frobenius square roots followed by the derivative lemma (47b) (after b halvings the excess
    # is one tick, of odd order, carried by the odd part).  Not proved: the tie lemma itself.
    UM51 = (1 << 3000) - 1

    def um51(a, b_):
        r_ = 0
        while a:
            r_ ^= b_ << ((a & -a).bit_length() - 1)
            a &= a - 1
        return r_ & UM51

    def up51(a, m):
        r_ = 1
        for _ in range(m):
            r_ = um51(r_, a)
        return r_

    def V51(p_):
        r_ = 1
        for a, b_ in itertools.combinations(p_, 2):
            r_ = um51(r_, a ^ b_)
        return r_

    def es51(ws):
        e = [1] + [0] * len(ws)
        for v in ws:
            for i in range(len(ws), 0, -1):
                e[i] ^= um51(e[i - 1], v)
        return e

    def spine51(J):
        out, cur = [], list(range(len(J)))
        while len(cur) >= 3:
            bit = 0
            while len({(J[i] >> bit) & 1 for i in cur}) == 1:
                bit += 1
            A = [i for i in cur if not (J[i] >> bit) & 1]
            B = [i for i in cur if (J[i] >> bit) & 1]
            O, E = (A, B) if len(A) % 2 else (B, A)
            out.append((E, O, bit))
            cur = O
        return out
    rnd = random.Random(51)
    for _ in range(30):                                                                         # (51a), (51b)
        N = rnd.choice([5, 7, 9])
        J = rnd.sample(range(rnd.choice([16, 32, 64])), N)
        b = [ub49(1 + 4 * j) for j in J]
        bbar = 0
        for t_ in b:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in b]
        tau3 = 0
        for B in itertools.combinations(range(N), 3):
            p_ = [w[i] for i in B]
            tau3 ^= um51(V51(p_), es51(p_)[2])
        P5 = 0
        for v in w:
            P5 ^= up51(v, 5)
        assert tau3 == P5
        rhs = 0
        for E, O, bit in spine51(J):
            s_ = eta = 0
            for i in E:
                s_ ^= b[i]
            for i in O + [E[0]]:
                eta ^= b[i]
            y = [b[i] ^ b[E[0]] for i in E]
            p5 = 0
            for v in y:
                p5 ^= up51(v, 5)
            rhs ^= um51(s_, up51(eta, 4)) ^ um51(up51(s_, 4), eta) ^ p5 ^ up51(s_, 5)
        assert rhs == P5
    ties51 = {}
    for _ in range(150):                                                                        # (51d) tie excess = d
        bt = rnd.choice([0, 1, 2])
        r0 = rnd.randrange(2 ** bt) if bt else 0
        while True:
            J = [r0 + 2 ** bt * t for t in rnd.sample(range(16), 7)]
            if len({(j >> bt) & 1 for j in J}) == 2:
                break
        d = 1 << bt
        b = [ub49(1 + 4 * j) for j in J]
        bbar = 0
        for t_ in b:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in b]
        I0 = [i for i in range(7) if not (J[i] >> bt) & 1]
        I1 = [i for i in range(7) if (J[i] >> bt) & 1]
        K0, K1 = (I0, I1) if len(I0) % 2 else (I1, I0)
        x1 = [w[i] ^ w[K1[0]] for i in K1]
        for m in (3, 5):
            tot = 0
            for B in itertools.combinations(range(7), m):
                p_ = [w[i] for i in B]
                tot ^= um51(V51(p_), es51(p_)[m - 1])
            cand = {}
            for j in range(1, m + 1, 2):
                if j > len(K0) or m - j > len(K1):
                    continue
                a = 0
                for B0 in itertools.combinations(K0, j):
                    p_ = [w[i] for i in B0]
                    a ^= um51(V51(p_), es51(p_)[j - 1])
                b_ = 0 if m - j else 1
                for B1 in itertools.combinations(x1, m - j):
                    b_ ^= V51(list(B1))
                if a and b_:
                    cand[j] = uo49(a) + uo49(b_) + (j + 1) * (m - j) * d
            if len(cand) >= 2:
                mn = min(cand.values())
                if sum(1 for v in cand.values() if v == mn) == 2:
                    assert uo49(tot) - mn == d
                    ties51[d] = ties51.get(d, 0) + 1
    assert set(ties51) == {1, 2, 4}
    print(f"(51) tau_3 = n(P5 + P1^2 P3); P5 = sum over the odd spine of s eta^4 + s^4 eta + Q5(E); tau tie excess = d "
          f"({ties51}) [{time.time() - t0:.0f} s]")
    # ---- (52): the tie lemma at m = 3, and tau_m as a Frobenius root of a Hankel determinant ----
    # (52a) [P] The pair lemma.  Two spine nodes nu (bit b, d = 2^b) above nu' (bit b' > b) whose leads s eta^4 tie at order M.  By claim 134,
    # with g_X(x) = sum_(j in X) x^j and N = 2^(b+1): the even half gives G_s = x^(r_E) alpha(x)^N (r_E its least class), and the fold
    # vector's class polynomial is g = x^r beta(x)^(2^b) (r the node's residue mod 2^b, mult beta = 1), so
    #   eta = W_r beta^N + x^(-2r) (beta + betahat)^N / eps,   W_r = x^(-2r)(1 + x + ... + x^(4r)) = Box_(4r+1),
    # the second (odd eps-order) part >= 2N - 1 deep, hence the E-part E = G_s eta^2 = x^(r_E) W_r^2 Pi (1 + O(eps^(4d-2))) with Pi = (alpha beta^2)^N
    # an N-th power.  For nu' the same holds with N' = 2^(b'+1) (still an N-th power), W_r' / W_r = Box_(4r'+1)/Box_(4r+1) of u-depth
    # 2^(v2(r' - r)) >= d.  Hence
    #   E + E' = W_r^2 x^(r_E) [ (Pi + Pi') + (1 + x^(r_E' - r_E)) Pi' ] + O(M + 4d - 2):
    # Pi + Pi' is an N-th power that cancels at M, so it is >= M + 2d deep, while v2(r_E' - r_E) = b (the even halves lie on opposite
    # sides of bit b) makes the second term exactly M + d.  So the tied pair exceeds by exactly d, for every residue r and every b.
    # (52b) [P] The remaining terms: deeper spine leads differ from M by a multiple of 2d (leads at a node of bit c are = 0 mod 2^(c+1));
    # s^4 eta and Q5 (claim 135's law) sit >= 3 d_nu and >= 2 d_nu above their node's lead.  [T] No shallower lead lies within d of a tied
    # minimum (126 ties on 3,000 sets, N <= 13; at unique minima a shallower lead 2 above does occur, harmlessly).  With that, the m = 3
    # tie lemma: tau_3's excess is 0 at a unique minimum and exactly d at a two-way tie.
    # (52c) [P] Hankel form.  V(B) e_(m-1)(B) = det[b^(c_k)], c = (0, 2, 3, ..., m), so by Cauchy-Binet and additive squaring
    #   tau_m = sqrt det[P_(c_i + c_k)],   sigma_m = sqrt det[P_(i + k)]_(i,k < m)   (power sums P of the centred points);
    # with P1 = 0 and P_(2k) = P_k^2:  tau_3 = P5,  tau_5 = P5 P9 + P7^2 + P3^3 P5  (sigma5 = P3 P7 + P5^2).  So tau_5 is a quadratic-and-
    # quartic form in power sums: the odd spine does not telescope additively as P5 did; over a split with half power sums A, B,
    #   tau_5 = F(A) + F(B) + A5 B9 + A9 B5 + (A3^2 B3 + A3 B3^2)(A5 + B5) + A3^3 B5 + B3^3 A5,  F(X) = X5 X9 + X7^2 + X3^3 X5,
    # the P7^2 term splitting with no cross term (Frobenius).  The step law of ttil_5 is this polarisation; its orders are not done.
    def eo52(p_):
        return ord1(F2L(p_)) if p_ else None
    rnd = random.Random(52)
    tie52 = 0
    for _ in range(600):
        bt = rnd.choice([0, 1, 2])
        r0 = rnd.randrange(2 ** bt) if bt else 0
        J = [r0 + 2 ** bt * t for t in rnd.sample(range(rnd.choice([16, 32])), 7)]
        ks = [1 + 4 * j for j in J]
        H_ = (max(ks) - 1) // 2
        bx = [((1 << k_) - 1) << (H_ - (k_ - 1) // 2) for k_ in ks]
        nds = []
        for E, O, bit in spine51(J):
            s_ = eta = 0
            for i in E:
                s_ ^= bx[i]
            for i in O + [E[0]]:
                eta ^= bx[i]
            rE = min(J[i] for i in E)
            A = 0
            for i in E:
                A ^= 1 << (J[i] - rE)
            nds.append(dict(bit=bit, lead=eo52(s_) + 4 * eo52(eta) if s_ else None, rE=rE, At=cm44(A, cm44(eta, eta))))
        leads = [n_["lead"] for n_ in nds if n_["lead"] is not None]
        M2 = min(leads)
        tied = [i for i, n_ in enumerate(nds) if n_["lead"] == M2]
        if len(tied) != 2:
            continue
        n1, n2 = nds[tied[0]], nds[tied[1]]
        d = 2 ** n1["bit"]
        M = M2 // 2
        assert v2(abs(n2["rE"] - n1["rE"])) == n1["bit"]
        Esum = cm44(1 << n1["rE"], n1["At"]) ^ cm44(1 << n2["rE"], n2["At"])
        assert eo52(Esum) - M == d                                                              # (52a)
        assert eo52(n1["At"] ^ n2["At"]) - M >= 2 * d                                           # (52a) the N-th power part
        for i in range(tied[0]):
            if nds[i]["lead"] is not None:
                assert nds[i]["lead"] - M2 > 2 * d                                              # (52b) [T]
        for i in range(tied[0] + 1, len(nds)):
            if i != tied[1] and nds[i]["lead"] is not None:
                assert (nds[i]["lead"] - M2) % (4 * d) == 0                                     # (52b) congruence (eps-ticks)
        tie52 += 1
    assert tie52 >= 20
    for _ in range(12):                                                                         # (52c)
        N = rnd.choice([5, 7, 9])
        J = rnd.sample(range(32), N)
        bb = [ub49(1 + 4 * j) for j in J]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        P = [0] * 10
        for k_ in range(10):
            for v in w:
                P[k_] ^= up51(v, k_)
        t5 = s5 = 0
        for B in itertools.combinations(range(N), 5):
            p_ = [w[i] for i in B]
            vb = V51(p_)
            t5 ^= um51(vb, es51(p_)[4])
            s5 ^= vb
        assert t5 == um51(P[5], P[9]) ^ um51(P[7], P[7]) ^ um51(up51(P[3], 3), P[5])
        assert s5 == um51(P[3], P[7]) ^ um51(P[5], P[5])
    print(f"(52) m = 3 tie lemma: E-parts of a tied spine pair exceed by exactly d on {tie52} ties; tau_m = sqrt det of a "
          f"power-sum Hankel matrix [{time.time() - t0:.0f} s]")
    # ---- (53): the fold of the Hankel matrix is rho; committee sums are Hurwitz determinants ----
    # (53a) [P] With M(t) = sum_k P_k t^k (centred points, N odd, P0 = 1) and f(z) = prod (1 + w z) = F_e(z^2) + z F_o(z^2): in characteristic 2
    # z f'(z) = z F_o(z^2) and z f'/f = sum w z/(1 + w z) = N + M, so M = f_even/f and
    #   1/M(t) = 1 + t rho(t^2),  rho = F_o/F_e  (o026qr claim 13's rho),     M + M^2 = O(t) := sum_k P_(2k+1) t^(2k+1)  (Artin-Schreier).
    # So the moment series is the trace 1 + O + O^2 + O^4 + ... of its odd part, and the fold of the Hankel matrix H_m = [P_(i+k)] is the
    # passage to rho: the parity-permuted blocks of H_m are Frob(H_a), Frob(H^(1)_b) and odd moments, but Frob(H_a) is singular whenever a
    # is even (sigma_even = 0 on odd sets), so the block Schur complement does not close by itself; the closed form is rho.
    # (53b) [P] / [T] Committee sums are Hurwitz determinants.  The Hurwitz minors Delta_k = det[e_(k+1-2i+j)] of f are the staircase Schur
    # functions s_(k, ..., 1)(w) (dual Jacobi-Trudi), and [T] Delta_(2k) = sigma_(2k+1) for k <= 3 (N = 7, 9; also uncentred), the case
    # 2k + 1 = N being Orlando's formula prod (w_i + w_j) = Vand.  By the Hurwitz-Markov correspondence Delta_(2k) is the k x k Hankel
    # determinant of the Markov parameters of F_o/F_e = rho, which is claim 13's H_k^(0)(rho) = sigma_(2k+1); [T] that identity now to k = 5
    # (sigma_11 at N = 11, 13).  Open: Delta_(2k) = sigma_(2k+1) for all k (a staircase Schur function as a committee sum mod 2), the tau
    # analogue, and reading the Stieltjes increments through the fold.
    def det53(Mx):
        n_ = len(Mx)
        s_ = 0
        for perm in itertools.permutations(range(n_)):
            p_ = 1
            for i in range(n_):
                if not Mx[i][perm[i]]:
                    p_ = 0
                    break
                p_ = um51(p_, Mx[i][perm[i]])
            s_ ^= p_
        return s_
    rnd = random.Random(53)
    L53 = 24
    for N in (7, 9, 11):
        J = rnd.sample(range(32), N)
        bb = [ub49(1 + 4 * j) for j in J]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        P = [0] * L53
        for k_ in range(L53):
            for v in w:
                P[k_] ^= up51(v, k_)
        e = es51(w) + [0] * (2 * L53 + 2)
        Fe = [e[2 * i] for i in range(L53)]
        Fo = [e[2 * i + 1] for i in range(L53)]
        inv = [1] + [0] * (L53 - 1)                                                             # 1/F_e as a series in S
        for k_ in range(1, L53):
            s_ = 0
            for i in range(1, k_ + 1):
                s_ ^= um51(Fe[i], inv[k_ - i])
            inv[k_] = s_
        rho = [0] * L53
        for i in range(L53):
            for j in range(L53 - i):
                rho[i + j] ^= um51(Fo[i], inv[j])
        rinv = [0] * L53                                                                        # 1 + t rho(t^2)
        rinv[0] = 1
        for i in range(L53):
            if 2 * i + 1 < L53:
                rinv[2 * i + 1] = rho[i]
        for k_ in range(L53):                                                                   # (53a) M (1 + t rho(t^2)) = 1
            s_ = 0
            for i in range(k_ + 1):
                s_ ^= um51(P[i], rinv[k_ - i])
            assert s_ == (1 if k_ == 0 else 0)
        for k_ in range(1, L53):                                                                # (53a) M + M^2 = odd part
            sq = up51(P[k_ // 2], 2) if k_ % 2 == 0 else 0
            assert (P[k_] ^ sq) == (P[k_] if k_ % 2 else 0)
        r = rho[1:]                                                                             # r_1, r_2, ... (r_1 = P3)
        assert r[0] == P[3]
        for k_ in range(1, (N - 1) // 2 + 1):
            sig = 0
            for B in itertools.combinations(range(N), 2 * k_ + 1):
                sig ^= V51([w[i] for i in B])
            assert det53([[r[i + j] for j in range(k_)] for i in range(k_)]) == sig              # (53b) H_k^(0)(rho)
            if N <= 9 and k_ <= 3:
                D = det53([[e[2 * k_ + 1 - 2 * i + j] if 2 * k_ + 1 - 2 * i + j >= 0 else 0 for j in range(1, 2 * k_ + 1)]
                           for i in range(1, 2 * k_ + 1)])
                assert D == sig                                                                 # (53b) Hurwitz Delta_(2k)
    print(f"(53) 1/M = 1 + t rho(t^2), M + M^2 = odd part; sigma_(2k+1) = H_k(rho) to k = 5 and = Hurwitz Delta_(2k) to k = 3 "
          f"[{time.time() - t0:.0f} s]")
    # ---- (54): committee sums mod 2 are monomial symmetric functions; the carry law for tau_3 ----
    # (54a) [P] Over F2 a Vandermonde is a permanent, V(B) = sum over bijections B -> {0, ..., m-1} of prod x_b^(exponent).  Summing over all
    # m-subsets, each monomial with exponents (m-1, ..., 1) on m - 1 distinct points arises once for each of the N - m + 1 choices of the
    # point carrying exponent 0, so for any N points
    #   sigma_m = (N - m + 1) m_(m-1, ..., 1)(x),     tau_m = sum V(B) e_(m-1)(B) = (N - m + 1) m_(m, m-1, ..., 2)(x)    (mod 2),
    # m_lambda the monomial symmetric function.  In particular sigma_m = tau_m = 0 when m and N differ in parity (used in claim 50).
    # (54b) [P] For a strict partition lambda, the Schur P-function P_lambda = sum_w w(x^lambda prod (x_i + x_j)/(x_i - x_j)) reduces mod 2
    # termwise (each ratio is 1 in F2(x)) to m_lambda.  With P_delta = s_delta (Macdonald III.8, Ex. 3) the staircase Schur function is
    # m_delta mod 2, hence for N odd: s_(2k, ..., 1)(w) = sigma_(2k+1)(w) for every k (for N even it fails: sigma = 0).  The Hurwitz minors of
    # f are these staircase functions, so Delta_(2k)(f) = sigma_(2k+1) for all k, and with the Hurwitz-Markov correspondence o026qr
    # claim 13's H_k^(0)(rho) = sigma_(2k+1) holds for every k.  The tau side is the P-function P_(2k+1, ..., 2) mod 2, not a single Schur
    # function ([T] s_(m, ..., 2) differs from m_(m, ..., 2)).
    # (54c) [X] Claim 52b's "no shallower lead within d of a tie" is false: J = (1, 65, 4, 20, 36, 52, 0, 32, 8) has spine leads 68 (bit 0),
    # 64 (bit 2), 64 (bit 3): a tie at M = 64 with d = 4, the shallow lead exactly M + d, and ord tau_3 = ord P5 = 69, not 68.  (The earlier
    # census had only six ties below a shallower node.)
    # (54d) [P] The carry law replaces it.  Order the spine leads; a unique least lead is ord tau_3; a tied pair merges into one term at the lead
    # plus the shallower node's chord, attached to the shallower node; repeat.  Proof: claim 52a's computation applies verbatim to a merged
    # term (an x^r W^2 times an N-th power) against a shallower lead; leftovers sit >= 2 d_shallow deeper; the excesses of successive merges
    # halve, so the total stays < 2d of the first merge and the s^4 eta and Q5 terms stay below.  [T] Exact on 6,002 sets (331 with merges,
    # the example above included: 64 + 4 = 68, then 68 + 1 = 69).
    # (54e) [P] The class-indicator form.  For Box points eps w_j = x^(2j+1) + x^(-2j) one has sum_j (x^(2j+1))^a (x^(-2j))^b = x^a g(x^(a-b))^2
    # (g = sum_K x^j, g(x^-k) = ghat(x^k)), so every power sum eps^n P_n(w) is an explicit polynomial in x, g(x^k), ghat(x^k), and with (52c)
    # sigma_m^2 = det[P_(i+j)] the general committee sum is a Hankel determinant in these.  At m = 3 this is the other agent's fold
    # polynomial: eps^3 sigma3 = eps^3 (P3 + P1^3) = x F^2 + x^2 Fhat^2,  F = x (g(x^3) + g^3) + ghat (1 + g ghat)  (odd and even x-parts
    # regrouped as squares).  So the Schur picture gives sigma_(2k+1) = m_delta(w) mod 2 and a Hankel (not a Jacobi-Trudi) determinant in the
    # power sums g(x^k), ghat(x^k); no new determinant beyond (52c).
    def mono54(x, lam):
        s_ = 0
        for idx in itertools.permutations(range(len(x)), len(lam)):
            p_ = 1
            for i, l_ in zip(idx, lam):
                for _ in range(l_):
                    p_ = cm44(p_, x[i])
            s_ ^= p_
        return s_

    def Vx54(p_):
        r_ = 1
        for a, b_ in itertools.combinations(p_, 2):
            r_ = cm44(r_, a ^ b_)
        return r_

    def e54(ws, K):
        e = [1] + [0] * K
        for v in ws:
            for i in range(K, 0, -1):
                e[i] ^= cm44(e[i - 1], v)
        return e

    def h54(ws, K):
        h = [1] + [0] * K
        for v in ws:
            for k_ in range(1, K + 1):
                h[k_] ^= cm44(h[k_ - 1], v)
        return h

    def det54(Mx):
        s_ = 0
        for perm in itertools.permutations(range(len(Mx))):
            p_ = 1
            for i in range(len(Mx)):
                if not Mx[i][perm[i]]:
                    p_ = 0
                    break
                p_ = cm44(p_, Mx[i][perm[i]])
            s_ ^= p_
        return s_
    rnd = random.Random(54)
    for N in (4, 5, 6, 7):                                                                      # (54a), (54b)
        x = [rnd.getrandbits(5) | 1 for _ in range(N)]
        h = h54(x, 16)
        for m in range(2, min(N, 5) + 1):
            sig = tau = 0
            for B in itertools.combinations(range(N), m):
                p_ = [x[i] for i in B]
                vb = Vx54(p_)
                sig ^= vb
                tau ^= cm44(vb, e54(p_, m)[m - 1])
            dl = list(range(m - 1, 0, -1))
            mu = list(range(m, 1, -1))
            c = (N - m + 1) % 2
            md = mono54(x, dl)
            assert sig == (md if c else 0) and tau == (mono54(x, mu) if c else 0)
            assert det54([[h[dl[i] - i + j] if dl[i] - i + j >= 0 else 0 for j in range(len(dl))] for i in range(len(dl))]) == md

    def lead54(J):
        b = [ub49(1 + 4 * j) for j in J]
        T = []
        for E, O, bit in spine51(J):
            s_ = 0
            for i in E:
                s_ ^= b[i]
            if s_:
                T.append((uo49(s_) + 4 * (1 << bit), bit))
        bbar = 0
        for t_ in b:
            bbar ^= t_
        P5 = 0
        for t_ in b:
            P5 ^= up51(t_ ^ bbar, 5)
        return T, uo49(P5)

    def carry54(T):
        while True:
            m = min(t_[0] for t_ in T)
            at = [t_ for t_ in T if t_[0] == m]
            if len(at) % 2:
                return m
            assert len(at) == 2
            T = [t_ for t_ in T if t_[0] != m] + [(m + (1 << min(at[0][1], at[1][1])), min(at[0][1], at[1][1]))]
    T, o5 = lead54([1, 65, 4, 20, 36, 52, 0, 32, 8])
    assert sorted(T) == [(64, 2), (64, 3), (68, 0)] and o5 == 69 == carry54(T)                 # (54c)
    merges = 0
    for _ in range(300):                                                                        # (54d)
        if rnd.random() < 0.5:
            J = rnd.sample(range(rnd.choice([64, 128, 256])), rnd.choice([7, 9, 11]))
        else:
            a = 2 * rnd.randrange(32) + 1
            J = [a, a + 2 ** rnd.choice([3, 4, 5, 6]) * rnd.choice([1, 3])] + rnd.sample(range(0, 256, rnd.choice([2, 4])), rnd.choice([5, 7]))
            if len(set(J)) < len(J):
                continue
        T, o5 = lead54(J)
        cr = carry54(T)
        assert cr == o5
        merges += cr != min(t_[0] for t_ in T)
    for _ in range(20):                                                                         # (54e)
        J = rnd.sample(range(64), rnd.choice([5, 7, 9]))
        g = gh = g3 = gh3 = F2L(0)
        for j in J:
            g = g + F2L(1, j)
            gh = gh + F2L(1, -j)
            g3 = g3 + F2L(1, 3 * j)
            gh3 = gh3 + F2L(1, -3 * j)
        x1, one = F2L(1, 1), F2L(1)
        F = x1 * (g3 + g * g * g) + gh * (one + g * gh)
        Fh = F2L(1, -1) * (gh3 + gh * gh * gh) + g * (one + gh * g)
        rhs = x1 * F * F + x1 * x1 * Fh * Fh
        p1 = p3 = F2L(0)
        for j in J:
            v = F2L(1, 2 * j + 1) + F2L(1, -2 * j)
            p1 = p1 + v
            p3 = p3 + v * v * v
        lhs = p3 + p1 * p1 * p1
        assert (lhs.b, lhs.s) == (rhs.b, rhs.s)
    print(f"(54) sigma_m, tau_m = (N - m + 1) m_lambda mod 2; staircase s = m mod 2; tau_3 order by the spine carry law ({merges} merges) "
          f"[{time.time() - t0:.0f} s]")
    # ---- (55): the coproduct of committee sums; where sigma's and tau's excess live ----
    # (55a) [P] Matching formula.  For an exponent set E and points X, the injection sum I_E(X) = sum over injections E -> X of prod x^e
    # satisfies (Moebius over set partitions, coefficient (-1)^(|B|-1) (|B|-1)! odd only for blocks of size <= 2)
    #   I_E(X) = sum over partial matchings of E of prod_(pairs) p_(e+e') prod_(singles) p_e   (mod 2, p_0 = |X|),
    # and sigma_m = I_{0..m-1}, tau_m = I_{0,2,..,m} (claim 54a).  E.g. sigma5 = P3 P7 + P5^2 on centred points.
    # (55b) [P] Laplace coproduct.  Splitting injections by where they land, for K = K0 + K1 and any common origin
    #   S_j = sum_(|B0| = j) V(B) = sum_(|S| = j, S in E) I_S(K0) I_(E - S)(K1).
    # With the global centre as origin (held by the odd half, the near half) the tropical term is S* = the j lowest exponents on the near
    # half: I_S*(near) = sigma_j(near) exactly, and the far factor is F_j(far) = sum_(|B|) V(B) prod_B w^j, whose leading part is
    # c^(j(m-j)) sigma_(m-j)(far): the cross term j(m-j) d is the exponent shift prod w^j.  For tau, S* = {0, 2, ..., j} on the near half and
    # the far factor is F_(j+1).
    # (55c) [P] Inside the far factor, prod_b (c + y_b)^j has degree-2 part c^(jn-2)[C(j,2) p_2(y) + j^2 e_2(y)].  For sigma (j odd) the
    # e_2 weight carries coefficient 1: the fold-critical tie of claims 128 and 140 sits inside F_j(far).  For tau the shift j + 1 is even,
    # F_(j+1) is a function of the squares (c + y_b)^2, e_2(y) never appears, and tau's only excess is a tie between two j (claims 51, 54).
    # (55d) [T] On 400 inner sums (m = 3, 5, d = 1, 2, 4): when S_j is at the tropical value, S* is the only term there (apart from rare
    # pairs below it that cancel); at an excess, S* itself is deeper by exactly 2d - 1 (1, 3, 7) and no term sits at the tropical value.
    # (55e) [X] for o026qp claim 139: the cluster {0, 4, 6, 8, 12} (top chord 2) has, at m = 3, ord W_(2) = ord sigma3 + 1 < ord sigma3 + 2,
    # and lambda = (3), (2, 1) reach equality; 400 random clusters show no violation.  It is the near half of the seven-point set
    # (7, 12, 15, 4, 0, 6, 8), whose two below-tropical coproduct terms cancel each other, so S_j stays tropical there; but the termwise
    # route through claim 139 needs a corrected weighted law.
    def inj55(E, X):
        s_ = 0
        for idx in itertools.permutations(range(len(X)), len(E)):
            p_ = 1
            for e_, i in zip(E, idx):
                p_ = um51(p_, up51(X[i], e_))
            s_ ^= p_
        return s_

    def match55(E):
        if not E:
            yield []
            return
        a, rest = E[0], E[1:]
        for mm in match55(rest):
            yield [(a,)] + mm
        for k_ in range(len(rest)):
            for mm in match55(rest[:k_] + rest[k_ + 1:]):
                yield [(a, rest[k_])] + mm

    def imatch55(E, X):
        P = {}
        s_ = 0
        for mm in match55(list(E)):
            t_ = 1
            for blk in mm:
                n_ = sum(blk)
                if n_ not in P:
                    P[n_] = len(X) % 2
                    if n_:
                        P[n_] = 0
                        for v in X:
                            P[n_] ^= up51(v, n_)
                t_ = um51(t_, P[n_])
            s_ ^= t_
        return s_
    rnd = random.Random(55)
    for _ in range(6):                                                                          # (55a)
        X = [ub49(1 + 4 * j) for j in rnd.sample(range(32), rnd.choice([5, 6, 7]))]
        for E in ([0, 1, 2], [0, 1, 2, 3, 4], [0, 2, 3, 4, 5]):
            assert inj55(E, X) == imatch55(E, X)
    tal55 = {}
    for _ in range(40):                                                                         # (55b), (55d)
        b0 = rnd.choice([0, 1, 2])
        r0 = rnd.randrange(2 ** b0) if b0 else 0
        while True:
            js = [r0 + 2 ** b0 * t for t in rnd.sample(range(16), 7)]
            if len({(j >> b0) & 1 for j in js}) == 2:
                break
        d = 1 << b0
        bb = [ub49(1 + 4 * j) for j in js]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        I0 = [i for i in range(7) if not (js[i] >> b0) & 1]
        I1 = [i for i in range(7) if (js[i] >> b0) & 1]
        A, B = (I0, I1) if len(I0) % 2 else (I1, I0)
        KA, KB = [w[i] for i in A], [w[i] for i in B]
        for m, j in ((3, 1), (5, 1), (5, 3)):
            if j > len(KA) or m - j > len(KB):
                continue
            E = list(range(m))
            terms = {}
            for S in itertools.combinations(E, j):
                terms[S] = um51(inj55(list(S), KA), inj55([e_ for e_ in E if e_ not in S], KB))
            Sj = 0
            for v in terms.values():
                Sj ^= v
            direct = 0
            for B0 in itertools.combinations(A, j):
                for B1 in itertools.combinations(B, m - j):
                    direct ^= V51([w[i] for i in B0 + B1])
            assert Sj == direct                                                                 # (55b)
            sa = sb = 0
            for Bb in itertools.combinations([v ^ KA[0] for v in KA], j):
                sa ^= V51(list(Bb))
            for Bb in itertools.combinations([v ^ KB[0] for v in KB], m - j):
                sb ^= V51(list(Bb))
            if not (sa and sb and Sj):
                continue
            trop = uo49(sa) + uo49(sb) + j * (m - j) * d
            ex = uo49(Sj) - trop
            st_ = uo49(terms[tuple(range(j))]) - trop
            assert ex in (0, 2 * d - 1) and (ex == 0) == (st_ == 0) and (ex == 0 or st_ == ex)  # (55d)
            tal55[(d, ex)] = tal55.get((d, ex), 0) + 1
    xs = [ub49(1 + 4 * j) for j in (0, 4, 6, 8, 12)]                                            # (55e)
    xs = [v ^ xs[0] for v in xs]
    s3 = w2 = 0
    for Bb in itertools.combinations(xs, 3):
        vb = V51(list(Bb))
        s3 ^= vb
        w2 ^= um51(vb, es51(list(Bb))[2])
    assert uo49(w2) == uo49(s3) + 1
    print(f"(55) matching formula; coproduct S_j = sum I_S(near) I_(E-S)(far), tropical term = lowest exponents near, excess 2d - 1 "
          f"inside it {tal55}; claim 139 fails on {{0, 4, 6, 8, 12}} [{time.time() - t0:.0f} s]")
    # ---- (56): the corrected weighted law, and the pairing of below-tropical coproduct terms ----
    # (56a) [T] Violations of o026qp claim 139 occur only on odd clusters (bare e2 and h2 weights: 118 of 2,927 odd cases, 0 of 2,635 even),
    # on shapes with a singleton at the top split (1 + even); there the e2-weighted sum is exactly 1 deeper than sigma_m: its cost is 1,
    # not delta (delta = 2, 4).  At m = 3 on a centred odd cluster the e2-weighted sum is tau_3 = P5 and sigma_3 = P3, so the cost is ord g1:
    # "cost >= delta" would be a scaled Stieltjes property g1 >= delta, which fails; the floor is g1 >= 1.
    # (56b) [P] The pairing is the binomial grouping.  With the origin at a near reference and c the far reference, the cross product of an
    # inner sum is prod_(b in B1) E_x(c + y_b), E_x(T) = prod_(a in B0)(T + x_a).  At leading far order (y = 0) the near weights are the
    # coefficients of E(t)^n (n = |B1|, even for the far half), and E(t)^n = (sum_i e_i^(2^v) t^(i 2^v))^o for n = 2^v o: only Frobenius powers
    # Q_k(e)^(2^v) occur.  Bare weights such as e2 or h2 appear only with far differences: for two far points the e2 coefficient is
    # (c + y1)^(j-2) (c + y2)^(j-2) (y1 + y2)^2, a squared far chord.  The two below-tropical terms of (55e), S = {0,1,4} (weight h2) and
    # S = {0,2,3} (weight e2), are such a pair: their leading parts combine to h2 + e2 = e1^2 = [t^2] E(t)^2.
    # (56c) [T] Corrected law: even clusters satisfy claim 139 as stated (bare e2, h2: 2,635 cases); odd clusters satisfy it for the weights
    # that occur, Frobenius squares Q^(2^v) (e1^2, e1^4, e2^2, (e2 + e1^2)^2, e3^2: 4,200 cases), cost >= L delta/2 for degree L.
    # (56d) [D] With (56b) and (56c) the tropical lower bound of o026qr claim 15 holds at leading far order; the subleading far orders bring
    # far weights (even half, where claim 139 holds) together with bare near weights paid for by squared far chords.  The upper bound (S*
    # attained unless the far half is fold-critical) is (55c) once every other term is at or above tropical.  Not proved: the corrected law.
    def wsum56(xs, m, f):
        s_ = 0
        for Bb in itertools.combinations(xs, m):
            s_ ^= um51(V51(list(Bb)), f(es51(list(Bb)) + [0] * 8))
        return s_

    def tb56(js):
        b_ = 0
        while len({(j >> b_) & 1 for j in js}) == 1:
            b_ += 1
        return b_
    one56 = lambda e: 1
    sq56 = {"e1^2": lambda e: um51(e[1], e[1]), "e1^4": lambda e: up51(e[1], 4), "e2^2": lambda e: um51(e[2], e[2]),
            "(e2+e1^2)^2": lambda e: up51(e[2] ^ um51(e[1], e[1]), 2)}
    deg56 = {"e1^2": 2, "e1^4": 4, "e2^2": 4, "(e2+e1^2)^2": 4}
    xs = [ub49(1 + 4 * j) for j in (0, 4, 6, 8, 12)]                                            # (56a) the violator
    xs = [v ^ xs[0] for v in xs]
    s3 = uo49(wsum56(xs, 3, one56))
    assert uo49(wsum56(xs, 3, lambda e: e[2])) - s3 == 1
    assert 2 * (uo49(wsum56(xs, 3, sq56["e1^2"])) - s3) - 2 * 2 >= 0
    rnd = random.Random(56)
    viol56 = {0: 0, 1: 0}
    for _ in range(100):                                                                        # (56c)
        n = rnd.choice([3, 4, 5, 6, 7])
        if rnd.random() < 0.5:
            js = rnd.sample(range(rnd.choice([32, 64])), n)
        else:
            b0 = rnd.choice([0, 1, 2])
            base = rnd.sample(range(0, 64, 2 ** (b0 + 1)), n - 1)
            js = base + [rnd.choice(base) + 2 ** b0]
            if len(set(js)) < n:
                continue
        dl = 1 << tb56(js)
        w = [ub49(1 + 4 * j) for j in js]
        xs = [v ^ w[0] for v in w]
        for m in range(1, n + 1, 1):
            if (n - m) % 2:
                continue
            s0 = wsum56(xs, m, one56)
            if not s0:
                continue
            for k_, f in sq56.items():
                v = wsum56(xs, m, f)
                if v:
                    assert 2 * (uo49(v) - uo49(s0)) - deg56[k_] * dl >= 0                         # (56c) squares
            if m >= 2:
                v = wsum56(xs, m, lambda e: e[2])
                if v and 2 * (uo49(v) - uo49(s0)) - 2 * dl < 0:
                    viol56[n % 2] += 1
                    assert n % 2 == 1                                                           # (56a) only odd clusters
    print(f"(56) bare e2 violates claim 139 only on odd clusters ({viol56[1]} here); Frobenius-square weights obey it; "
          f"the pairing is E(t)^n [{time.time() - t0:.0f} s]")
    # ---- (57): the node inequality for one even cluster seen from a point ----
    # (57a) [P] U5 is the e2-weighted committee sum.  With the matching formula (55a) on centred points (p0 = 1, p1 = p2 = p4 = p8 = 0) the
    # injection sum over {0, 1, 2, 4, 5} has exactly the matchings (12)(45), (14)(25), (15)(24) with 0 single, so
    #   U5 = F3 F9 + F5 F7 + F3^4 = sum_(|B| = 5) V(B) e2(B) = sum_(|B| = 5) V(B) h2(B)   (and sum V(B) e1(B)^2 = 0).
    # (57b) [P] Node formulas.  For Y = {s} + K1 (K1 even, centred Y) and z = K1 - s: committees inside K1 vanish by parity (54a), and
    # e2(w) + s e1(w) = e2(z) for four points, so
    #   sigma5(Y) = sum_(|B| = 4, B in K1) V(B) e4(z_B),     U5(Y) = sum_(|B| = 4) V(B) e4(z_B) e2(z_B).
    # With z = c' + y (c' of order d, y relative to a point of K1) and W_k = sum V(B) e_k(y):
    #   sigma5(Y) = sum_i c'^(4-i) W_i,   U5(Y) = c'^5 W_(e1) + c'^4 W_(h2) + c'^2 (W_(e2^2) + W_(e1 e3)) + c' (W_(e2 e3) + W_(e1 e4)) + W_(e2 e4),
    # the two c'^3 W_(e1 e2) terms cancelling.
    # (57c) [P given claim 139 on even clusters] Every term of U5(Y) is >= ord sigma4(K1) + 6d, and sigma5(Y) sits at ord sigma4(K1) + 4d unless
    # K1 is fold-critical (delta1 = 2d, ord W_2 = ord sigma4 + 2d): off fold-critical nodes the gap ord U5 - ord sigma5 is >= 2d.
    # [T] At fold-critical nodes sigma5 is 2d - 1 deeper and the gap is exactly 1 (57 nodes, d = 1, 2, 4; 801 non-critical nodes all >= 2d).
    # (57d) [X] for o026qp claim 171's node inequality ord DU >= ord D + d: it fails at fold-critical nodes with d >= 2.  J = (1, 65, 25, 97,
    # 57, 89, 61) is a single spine node (K0 = {61}, so D = sigma5 and DU = U5 exactly) with d = 4, K1 fold-critical (delta1 = 8), and gap 1.
    # Claim 40's target (gap >= 1) holds there.  The correct node law is: gap >= 2d off fold-critical nodes, >= 1 (= 1 observed) at them.
    # (57e) [T] Claim 139 on even clusters: no violation among 300 clusters (179 of them odd|odd glued from violating odd children),
    # |lambda| <= 4.  Not proved: the even|even gluing gives W_lambda >= tropical + |lambda| delta, but the upper side needs sigma_m's excess,
    # and odd|odd nodes need bounds on the odd children that fail termwise.
    def F57(w, k_):
        s_ = 0
        for v in w:
            s_ ^= up51(v, k_)
        return s_

    def node57(js):
        b = [ub49(1 + 4 * j) for j in js]
        bbar = 0
        for t_ in b:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in b]
        sig5 = um51(F57(w, 3), F57(w, 7)) ^ up51(F57(w, 5), 2)
        U5 = um51(F57(w, 3), F57(w, 9)) ^ um51(F57(w, 5), F57(w, 7)) ^ up51(F57(w, 3), 4)
        return b, w, sig5, U5
    rnd = random.Random(57)
    for N in (5, 7):                                                                            # (57a)
        b, w, sig5, U5 = node57(rnd.sample(range(32), N))
        we2 = we11 = 0
        for B in itertools.combinations(w, 5):
            vb = V51(list(B))
            e = es51(list(B))
            we2 ^= um51(vb, e[2])
            we11 ^= um51(vb, um51(e[1], e[1]))
        assert we2 == U5 and we11 == 0
    gaps57 = {}
    for _ in range(60):                                                                         # (57b), (57c)
        bt = rnd.choice([0, 1, 2])
        r0 = rnd.randrange(2 ** bt) if bt else 0
        K1 = [r0 + 2 ** (bt + 1) * t for t in rnd.sample(range(16), rnd.choice([4, 6]))]
        js = K1 + [r0 + 2 ** bt + 2 ** (bt + 1) * rnd.randrange(16)]
        d = 1 << bt
        b, w, sig5, U5 = node57(js)
        n1 = len(K1)
        z = [b[i] ^ b[-1] for i in range(n1)]
        A = Bq = 0
        for B in itertools.combinations(z, 4):
            e = es51(list(B))
            vb = um51(V51(list(B)), e[4])
            A ^= vb
            Bq ^= um51(vb, e[2])
        assert A == sig5 and Bq == U5                                                           # (57b)
        y = [b[i] ^ b[0] for i in range(n1)]
        s4 = w2 = 0
        for B in itertools.combinations(y, 4):
            vb = V51(list(B))
            s4 ^= vb
            w2 ^= um51(vb, es51(list(B))[2])
        tb = 0
        while len({(j >> tb) & 1 for j in K1}) == 1:
            tb += 1
        crit = (1 << tb) == 2 * d and w2 and uo49(w2) == uo49(s4) + 2 * d
        assert not U5 or uo49(U5) >= uo49(s4) + 6 * d                                           # (57c)
        if sig5 and U5:
            gap = uo49(U5) - uo49(sig5)
            assert (gap >= 2 * d) if not crit else (gap == 1 and uo49(sig5) == uo49(s4) + 6 * d - 1)
            gaps57[(d, bool(crit))] = gaps57.get((d, bool(crit)), 0) + 1
    b, w, sig5, U5 = node57([1, 65, 25, 97, 57, 89, 61])                                        # (57d)
    assert uo49(U5) - uo49(sig5) == 1
    print(f"(57) U5 = sum V e2; node sigma5, U5 as e4- and e4 e2-weighted sums of K1; gap >= 2d off fold-critical, 1 at it {gaps57}; "
          f"o026qp 171's node inequality fails at d = 4 [{time.time() - t0:.0f} s]")
    print("all claims pass.  The prize is not proved.")
