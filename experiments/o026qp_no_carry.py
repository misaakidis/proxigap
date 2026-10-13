"""o026qp -- link (C) of framework section 178 in Newton form: the committee sum S1 meets no carry at its leading digit
(Kummer note section 27.9; framework sections 115, 154, 165, 178).

Conventions of o026gi.  Level n, x = zeta_2n, pi = x - 1 (one tick), v(2) = n ticks (one turn).  Chiral points k = 1 mod 4 with the lifted
integer exponents, eta_k = x^k + x^-k, S1 = sum_{|B|=5} Vand(eta_B) (index order), floor = 20 + E_min.  The characteristic-2 model is the
reduction of the same integer Laurent polynomial S1(x) modulo 2, read at x = 1: its order is floor + 4 (ord_T sigma5 - e_min).
The integer polynomial is built with numpy modulo 2^20 (enough for every 2-adic valuation used here); S1(zeta) exactly with o026gi's Cyc.
Taylor coefficients at x = 1: c_j, with f(1 + pi) = sum_j c_j pi^j.  Newton function N(j) = n v2(c_j) + j.  m2 = min{j : c_j odd}.

Claims.
  (1) [P] Theorem A (Newton criterion).  For f in Z[x, 1/x]: if N(j) > m2 for every j < m2, then v(f(zeta_2n)) = m2; if min_j N(j) < m2
          and the minimum is attained once, then v(f(zeta_2n)) is that minimum (a carry sets the leading digit).  Proof: the series
          sum c_j pi^j converges to f(zeta) and v(c_j pi^j) = N(j); ultrametric inequality.  The hypothesis is invariant under f -> x^M f
          (x^M has c_0 = 1 and N(i) >= i), so any representatives of the exponents may be used.  Checked: f = pi^(n+5) + 2 pi^3 has
          v = n + 3 < m2 = n + 5 (the carry wins), and every row below.
  (2) [P] Proposition B (the carries of one committee).  For a committee B with l_B = 20 + E(B) and v_B = max v2(k_a - k_b) <= log2 n - 1:
          c_{l_B}(V_B) is odd, and for every j < l_B:   N(j) >= l_B + (l_B - j)(n / 2^(v_B - 1) - 1).
          At j = l_B - 2^(v_B - 1) this is the single carry l_B + n - 2^(v_B - 1) of the deepest chord's middle binomial (the carry lemma of
          framework section 154).  Proof: per chord x^d - 1 (v2(d) = v), Kummer gives v2 C(d, i) >= v - v2(i), hence
          N(i) >= 2^v + (2^v - i)(n/2^(v-1) - 1) for 0 < i < 2^v, with C(d, 2^v) odd (Lucas); units x^-k have N(i) >= i; the bound is
          preserved by products (term by term).  Checked on 80 random committees at 64 and 128; the single-carry value is attained on most.
  (3) [P] Corollary T (framework section 154 (T), re-derived in Newton form).  For j < floor, Proposition B (v_B <= log2 n - 1, so the
          slope is >= 3 and the deficit >= 3n/4) gives N(j) >= floor + max(3n/4, 3(floor - j)); for floor <= j < m2, c_j is even, so
          N(j) >= n + j.  Hence min_{j<m2} N(j) >= floor + 3n/4,
          and by Theorem A v(S1) = m2 whenever the skeleton m2 - floor is below 3n/4.  Beyond 3n/4, by Theorem A and Proposition B,
          (C) follows from the congruences
              (C_t)  c_j(S1) = 0 mod 2^(t+1)  for  floor - sk/3 <= j <= m2 - t n,   t = 1, 2, ...
          (outside that window Proposition B already gives N(j) > m2).  A carry from a tie at position j lands at j + n: one turn deeper
          than the tie (framework section 165 claim 1), so it reaches the leading digit only if the tie sits at least a turn below it.
  (4) [T] (C) holds on every configuration tested: v(S1(zeta)) = m2 (lifted exponents, index order) = m2 of the unlifted sorted class set
          (the characteristic-2 model), and v(S1) does not depend on the order of the points.  Scratch census (jetM, ncensus.py / census.py):
          level 64, every odd tree shape N = 5..15, 388 configurations (72 beyond 3n/4, 36 beyond a turn) plus 582 with two orders;
          level 128, every nine- and eleven-point shape and the 232 shapes with B >= 212 with skeleton >= 3n/4: 738 configurations,
          376 beyond a turn, skeletons up to 208 = 13n/8.  Harness: a seeded sample and four named rows at 64 (skeletons up to 80), twelve
          named rows at 128 (skeletons 104..208) with three point orders each.
  (5) [T] The carry margin  mu := min_{j < m2} N(j) - m2  is positive everywhere.  In class order (points sorted by j): mu >= 20 on the
          level-64 census (20 = n - 44 at the seven-point maximum, where the binding carry is the floor collision r1 = 0 and
          mu = n - skeleton); beyond 3n/4 the binding coefficient is a single carry (v2 = 1) at r1 = j - floor > 0 and mu >= n/4 + 8
          (24 at 64, 40 at 128, attained), so the floor count is = 0 mod 4 there and the first surviving carry sits at least n/4 + 8 ticks
          above (skeleton - n).  The margin depends on the order of the points (the signs); in shuffled orders it stays positive
          (minimum 16 in scratch shuffles at 64, 24 on the harness sample), while m2 and v(S1) do not move.
  (6) [C] (C_lin): in class order and beyond 3n/4, the first single carry of S1 sits at r1 >= skeleton - n + n/4 + 8 and no double carry
          lies below floor - 8 (data: r2 >= -8 at 128).  Carries with v2 >= 3 are harmless in the window of (3) as soon as the skeleton is
          below 9n/4, which the uniform law gives for the model (<= 2n - 36).  So (C_lin) with Theorem A gives (C),
          v(S1) = floor + 4 (ord_T sigma5 - e_min) for every configuration, and then the true skeleton is <= 2n - 36: the skeleton half
          of CORE2's linear birth bound.

Claims added for (C_lin) (Kummer note section 27.9, continued).
  (7) [P] The Witt split.  With T = x + 1/x - 2 (v(T) = 2), Box_k = sum_{|i| <= (k-1)/2} x^i (a unit, Box_k(1) = k) and z_k = Box_k^2:
          eta_k = 2 + T Box_k^2 exactly in Z[zeta_2n], so Vand(eta_B) = T^10 Vand(z_B) = T^10 A_B P_B with A_B = Vand(Box_B) and
          P_B = prod_{a<b in B}(Box_a + Box_b).  Since P_B = A_B + 2 D_B (each chord: Box_a + Box_b = (Box_a - Box_b) + 2 Box_b),
              S1 = T^10 (sigma^2 + 2 W),   sigma = sum_B A_B,   W = W_sign - e2(A),   W_sign = sum_B A_B D_B,   e2(A) = sum_{B<B'} A_B A_B'.
          sigma^2 is the characteristic-2 model (Frobenius); 2W is the whole carry layer.  Hence (C) holds as soon as v(sigma^2) is carry-free
          and  v(W) > v(sigma^2) - n.  Checked exactly on three rows.
  (8) [P] The two carry sources.  (a) Collisions: e2(A) = (sigma^2 - sum_B A_B^2)/2 and, by Cauchy-Binet, sum_B A_B^2 = det H with
          H_cd = sum_b Box_b^(c+d) (a Hankel determinant of power sums; sigma is the de Bruijn Pfaffian).  These are the equal-sign tied
          pairs.  (b) Sign carries inside chords: W_sign = sum_{a<b} Box_b Q_ab / (Box_a - Box_b) + 2 (...), Q_ab = sum_{B > {a,b}} A_B^2,
          i.e. modulo 2 a sum over point pairs of the pair-restricted committee squares divided by the pair's chord.  Checked exactly.
  (9) [T] Census (scratch wcensus.py: all 320 configurations with N >= 7 of the level-64 census of claim (4)):
          v(S1/T^10) = 2 v(sigma) on all 320 (the model leads);  v(e2) >= v(sigma^2) on all 320 (the collision carries, the Klein-paired
          equal-sign pairs, lie a full turn below the window, so they never bind);  the Witt margin n + v(W) - v(sigma^2) is >= 20 on all
          320, and v(W) = v(W_sign) < v(e2) on 294.  So the binding carry of (C) is the sign carry (b), not a collision.
 (10) [C] (C_sign): v(W_sign) > v(sigma^2) - n for every configuration, with margin n/4 + 8 beyond 3n/4 in class order.  Together with
          (9)'s v(e2) >= v(sigma^2) (also [C] in general) and a carry-free sigma, this is (C_lin) and gives (C).
 (11) [P] The square lever does not transfer as "unit squares are 1 mod 8": Z[zeta_2n] is ramified and (1 + pi)^2 - 1 has valuation 2.
          What survives is (8a): the square part sum_B A_B^2 = det H differs from sigma^2 only by the collisions 2 e2, which (9) finds deep;
          the non-square part of S1 is W_sign.
 (12) [P] Theorem C2 (the collision identity in characteristic 2).  Let y_1, ..., y_N lie in a commutative F_2-algebra and
          a_B = prod_{a<b in B}(y_a + y_b) for |B| = 5, sigma5 = sum_B a_B, e2 = sum_{B<B'} a_B a_B'.  Then sigma5 = 0 for even N, and for
          odd N >= 5   e2 = c_N sigma5^2,   c_N = ((N - 5)/2) mod 2   (0 for N = 5, 9, 13, ...; 1 for N = 7, 11, ...).
          Proof.  Both sides are symmetric of degree <= 20 (sigma5 of degree <= 10).  Put y_{N-1} = y_N = t: committees holding both
          points vanish; those holding one come in equal pairs x_Q, x_Q (Q a 4-subset of the rest); so sigma5 restricts to sigma5 of the
          other N - 2 points (the restriction rule) and e2 restricts to e2(N - 2 points) + (sum_Q x_Q)^2, while
          sum_Q x_Q = sigma5(N - 2 points, t) + sigma5(N - 2 points).  Even N: by induction from N = 4 (empty) the restriction of sigma5
          is 0, so sigma5 is divisible by prod_{i<j}(y_i + y_j), of degree C(N,2) >= 15 > 10: sigma5 = 0.  Odd N: then
          sum_Q x_Q = sigma5(N - 2 points) (the (N-1)-point sum vanishes), and by induction from N = 5 (e2 = 0) the restriction of
          e2 - c_N sigma5^2 is (c_{N-2} + 1 - c_N) sigma5(N-2)^2 = 0; the difference is divisible by prod_{i<j}(y_i + y_j), of degree
          C(N,2) >= 21 > 20, so it vanishes.  QED.  Checked at random points of GF(2^31) for N = 5..13 (Schwartz-Zippel), with the
          restriction formula.
 (13) [P] Consequences in characteristic 0.  e2(A) = c_N sigma^2 + 2F with F an integer polynomial in the Box values, hence exactly
              S1 = T^10 ((1 - 2 c_N) sigma^2 + 2 W_sign - 4 F).
          The collision carry enters at first order only as 2 c_N sigma^2, a full turn below the leading digit (for N = 3 mod 4 it flips
          the sign of the leading term).  (1) v(e2) >= v(sigma^2) is equivalent to v(F) >= v(sigma^2) - n, and (C) follows from: sigma
          carry-free, (C_sign), and v(F) > v(sigma^2) - 2n.  Checked exactly in Z[zeta_128] on three rows and in GR(16, 31).
 (14) [T] Second-level data (scratch fcensus.py, 100 configurations of the level-64 census with N >= 7): n + v(F) - v(sigma^2) >= 36 and
          2n + v(F) - v(sigma^2) >= 100: the collisions are deep at the second Witt level as well, and (1) holds on all of them.
 (15) [T] Obstructions.  (a) F mod 2 is not a multiple of sigma5^2 (GR(16, 31), N = 7, 9, 11): Theorem C2 does not iterate to the
          second Witt level, so (1) in general needs the configuration.  (b) The sign carry kappa = W_sign mod 2, its symmetric part
          sum_{a<b} y_a y_b rho_ab^2 and its square part (sum_{a<b} y_b rho_ab)^2 (sigma_ab = (y_a + y_b) rho_ab the pair-restricted sum)
          are not multiples of sigma5^2 at random points of GF(2^31): (C_sign) is not a polynomial identity and must use the 2-adic
          geometry of the class set.
 (16) [P] Cherry restriction (the 2-adic form of Theorem C2's restriction step).  Order the points with a cherry {a, b} last and
          adjacent; e = Box_a - Box_b, sigma0 = sigma(rest), and for any point set P the even sets P + {a}, P + {b}.  Splitting the
          committees by how they meet {a, b} (none / one / both; with a, b adjacent the one-point committees of a and b have the same sign
          pattern) gives exactly
              sigma = -sigma0 + eR + 2Y,   2Y = sigma(rest + a) + sigma(rest + b),   eR = sum_{B > {a,b}} A_B,
          and the same for Z with z = Box^2 (Z = -Z0 + e_z R_z + 2Yz).  Both even-set sums are = 0 mod 2 by Theorem C2, so 2Y is the
          cherry's collision carry; the restriction flips the sign of sigma0.  Squaring:
              W = -W0 + W_R - sigma0 (sigma0 - eR) + Yz + 2 (sigma0 Y - eR Y - Y^2),   W_R = (e_z R_z - (eR)^2)/2,
          W0 = W(rest) and W_R the Witt carry of the cherry block.  Checked exactly on three rows.
 (17) [T] The terms against the window v(sigma^2) - n (scratch cherryW.py / wtie.py: all 208 configurations with N >= 9 of the level-64
          census, the deepest cherry last): W >= 20; W_R - W0 >= 20 and binds; the tie term sigma0 (sigma0 - eR) >= 50; Yz >= 36;
          2 (sigma0 Y - eR Y - Y^2) >= 100.  W0 and W_R alone go down to 8: on the 78 configurations where the cherry ties
          (v(sigma) > v(sigma0), i.e. sigma0 = eR to leading order) the window moves deeper and only the difference W_R - W0 clears it.
          This is the eighth-turn binding level of claim (9) seen from the quarter-turn cherry: the sign carry binds where the cherry
          block meets the rest.
 (18) [C] The Witt-tie lemma: v(W_R - W0) > v(sigma^2) - n (margin n/4 + 8 beyond 3n/4).  With (16), the inductive hypothesis for the
          blocks and the deep terms of (17), it gives (C_sign) by peeling cherries.  The recursion breaks exactly here: at a cherry tie the
          char-2 theory says sigma0 = eR to leading order, and (C_sign) needs the same coincidence one Witt level up (W0 = W_R to the
          tie depth), which the odd-count theory does not see.
 (19) [P] The delta-ring reading.  Z[y_1, ..., y_N] with the Frobenius lift phi(y_i) = y_i^2 is a delta-ring, delta(f) = (phi(f) - f^2)/2.
          Z = phi(sigma) at y = Box, so W = delta(sigma), each committee carries the Witt vector (A_B, A_B D_B), and W = W_sign - e2 is
          Witt addition (delta(a + b) = delta(a) + delta(b) - ab).  The sign carry of one chord is exact:
              delta(y_a - y_b) = y_b (y_a - y_b).
          Hence (C) is equivalent to depth doubling under the Frobenius lift: v(sigma(Box^2)) = 2 v(sigma(Box)).  The lift is related to the
          fold by Box_k(x)^2 = u_k Box_k(x^2), u_k a unit depending on the point.  [X] (corrected in (23)) the formula
          u_k = Box_k(x)(x + 1)/(x^k + 1) given here misses the phase x^((k-1)/2) of the centred Box; the correct twist is
          u_k = (x^k - 1)(x + 1)/((x^k + 1)(x - 1)) = tan(k alpha)/tan(alpha).
 (20) [P] At a cherry tie the recursion is circular.  With h = sigma0 - eR:  W_R - W0 = eR h - delta(h)  (delta's sum rule), and since
          sigma = -h + 2Y,
              W_R - W0 = W + h sigma0 - 4hY + 4Y^2 - delta(2Y) - 2 sigma Y,
          where every term after W lies below the window as long as the tie is shallower than a turn (h sigma0 has margin n + v(sigma0) - v(sigma)).
          So at a tie the Witt-tie lemma is equivalent to (C_sign) for the whole configuration: peeling the cherry moves the statement, it does
          not reduce it.  Checked exactly on a tie row.
 (21) [T] Frobenius depth doubling of the tie difference: v(phi(h)) = 2 v(h) and v(h) = v(sigma) on all 208 configurations with N >= 9 of the
          level-64 census (78 ties); delta(h) lies >= 20 below the window, eR h >= 50 (scratch delta.py).
 (22) [P] Away from ties the recursion does reduce.  With R = sum_C Vand(C) prod_{c in C}(y_c - y_a)(y_c - y_b) (so that eR is the cherry
          block, e = y_a - y_b):  W_R = delta(eR) = e (e delta(R) + y_b R^2 + 2 y_b delta(R)).  The term e y_b R^2 lies n - v(e) - 2 (v(sigma) - v(eR)) below the
          window: >= n - v(e) >= 3n/4 when v(eR) >= v(sigma) (36 and 44 on the two tie rows checked).  So when v(sigma) = v(sigma0) (no tie), (C_sign) for N follows from (C_sign) for the N - 2
          other points and the residual  [C] v(e^2 delta(R)) > v(sigma^2) - n: delta of a weighted three-point committee sum, a new object.
          Residual statement of the whole recursion: Frobenius depth doubling for sigma at ties (equivalently (C) itself), and the delta-bound
          for the weighted pair-restricted sums R away from ties.
 (23) [P] The tangent twist.  With X_k = x^k, w_k = Box_k(x^2) (the folded point) and z_k = Box_k(x)^2 = phi(y_k):
              z_k = u_k w_k,   u_k = (X_k - 1)(x + 1)/((X_k + 1)(x - 1)) = 1 + 2 tau(X_k),   tau(X) = (X - x)/((X + 1)(x - 1)),
          v(u_k - 1) = n - 2 + 2^(v2(k-1)) (k != 1; u_1 = 1).  On chords the twist is exact and depends only on the sum chord:
              z_a - z_b = (w_a - w_b)(1 + 2 G(X_a X_b)),   G(Y) = (Y - x)/((x - 1)(Y + 1)),   v(2G) = n - 2,
          and with G0 = G(x^2), G(X_a X_b) = G0 + delta_ab, v(delta_ab) = 4 * 2^(v2(j_a + j_b)) - 4 >= 0: the sum tree of the classes
          (framework section 148's second dyadic tree).  Hence exactly
              phi(sigma) = sigma(z) = (1 + 2 G0)^10 sum_B Vand(w_B) prod_{a<b in B} (1 + 2 delta'_ab),   delta' = delta/(1 + 2 G0).
 (24) [P] The chain.  (C) <=> v(phi(sigma)) = 2 v(sigma) (claim 19), and this follows from
          (F) fold doubling: v(sigma(w)) = 2 v(sigma); and (Tw) v(phi(sigma)/(1 + 2G0)^10 - sigma(w)) > 2 v(sigma).
          (F) is a Newton statement for ONE integer polynomial P(X) = sigma(Box(X)): sigma(w) = P(zeta_n), so by Theorem A at level n/2
          (turn n/2, and v_2n = 2 v_n on Z[zeta_n]) (F) holds when P satisfies the Newton condition at turn n/2 and at turn n.
          (Tw) holds whenever the skeleton is below a turn: each term Vand(w_B)(prod(1 + 2 delta') - 1) lies >= n below the floor
          v(Vand(w_B)) >= E_min, and 2 v(sigma) = E_min + skeleton.
 (25) [T] On all 320 configurations with N >= 7 of the level-64 census (scratch twist.py, sigN.py): v(sigma(w)) = 2 v(sigma) and
          v(phi(sigma)) = 2 v(sigma) everywhere; v(phi(sigma) - sigma(w)) - 2 v(sigma) >= 64 = n (attained); the Newton margin of P is
          >= 42 at turn n and >= 10 at turn n/2.  So the twist lies a full turn below the leading digit even beyond a turn, ties included.
 (26) [C] The two residuals of (C), both about the half object sigma: (F') P = sigma(Box(X)) satisfies the Newton condition at turn
          n/2 (the fold of the Box committee sum is carry-free); (Tw') twist inheritance: the sum-tree-weighted committee sum
          sum_B Vand(w_B) sum_{a<b in B} delta'_ab is no shallower than sigma(w) (data: margin exactly n).  With (24) they give (C) for
          every configuration.
 (27) [P] Theorem A as a polygon statement.  For f in Z[X, 1/X] let m2 be its first odd Taylor index at X = 1 and take the lower convex hull
          of the points (j, v2(c_j)), j <= m2.  The Newton condition at turn m (N(j) = m v2(c_j) + j > m2 for j < m2) holds iff the hull
          segment ending at (m2, 0) has slope steeper than 1/m (convexity).  A carry can reach the leading digit at turn m only through a
          segment of slope exactly 1/m: a cluster of roots of f(1 + T) at the valuation of zeta_2m - 1.  So (F') says that
          P(X) = sigma(Box(X)) has no such segment at slope 2/n, the turn of the folded level.
 (28) [P] Proposition B for Box chords.  With Dk = k_a - k_b = 4 Dj and h = (k - 1)/2, exactly
              Box_a - Box_b = X^(-h_a) * ((X^(Dk/2) - 1)/(X - 1)) * (X^((k_a + k_b)/2) + 1),
          the middle factor has leading index 2^v - 1 (v = v2(Dk/2) = 1 + v2(Dj)) and the sum factor has odd degree, constant term 2
          and coefficient of T odd: the chord's leading index is 2^v.  Kummer per factor gives, at turn m and for i below the leading index,
          N(i) >= l + (l - i)(m / 2^(v - 1) - 1) (the sum factor's carry is its constant 2, with deficit m - 1).  Products keep the bound, so
          for a committee: N(j) >= l_B + (l_B - j)(m / 2^(v_B - 1) - 1) with 2^(v_B - 1) <= n/8.  As in Corollary T, for j in [floor, m2)
          N(j) >= m + j.  Hence the Newton condition for P holds at turn m when the half skeleton sk/2 = m2 - floor is below m - n/8:
          (F') holds whenever the skeleton is below 3n/4, and the turn-n condition holds below 7n/4.  Checked: the factorisation exactly in
          Z[zeta_128], and the committee bound on random committees at turns 32 and 64.
 (29) [T] Polygons of P on all 320 configurations with N >= 7 of the level-64 census (scratch polygon.py): no segment of slope 2/n = 1/32
          ends at m2 or occurs anywhere; the last slope is >= 1/22.  Slopes 1/2 and 1/4 occur on all 320 and 1/8 and 1/16 often: root
          clusters at the 2-power roots of unity of orders 4, 8, 16, 32.  So (F') holds on the census with room, ties included.
 (30) [C] Residuals.  (F'): for skeletons >= 3n/4, P has no slope-2/n segment ending at m2.  (Tw') is not a one-variable polygon problem:
          the weight G(Y) = (Y - x)/((x - 1)(Y + 1)) involves the base point x = zeta_2n as well as Y = X_a X_b, so the weighted sum changes
          with the level and the polygon of one fixed polynomial does not control it.
 (31) [P] Where the clusters of one committee term come from.  By (28) each Box chord is a unit times (X^(2Dj) - 1)/(X - 1) times
          X^(odd) + 1.  Its 2-power roots of unity are those of order 2^r, 1 <= r <= d + 1 (d = v2(Dj)), from the first factor, and X = -1
          from the second; roots of unity with an odd part > 1 have T = X - 1 a unit.  Hence the polygon of Vand(Box_B)(1 + T) left of l_B is
          exactly: per chord, slope 1 (length 1, the sum factor) and slopes 1/2^(r-1) with lengths 2^(r-1), r = 1, ..., d + 1.  All its
          slopes are >= 1/2^(d_B) >= 8/n.  Checked with exact integers on 40 random committees at 64 and 128.
 (32) [P] Consequently every slope of P strictly between 0 and 8/n (1/16, 1/18, 1/20, 1/22 on the census) is made by cancellation in the
          committee sum, and (F') says that this cancellation never builds a segment of slope 2/n ending at m2.  The last slope is the
          support value min_{j < m2} v2(c_j)/(m2 - j), so the polygon locates the clusters but adds no leverage beyond the Newton condition.
 (33) [T]/[C] The last vertex (j0, v0) of P's polygon on the census: (m2 - j0)/v0 <= 22 everywhere (sk = 44) and <= 20 for skeletons
          >= 3n/4 (scratch lastseg.py).  [C] (weak, one level): last slope >= min(2/sk, 1/(n/4 + 4)).
 (34) [P]/[T] (Tw) as one integer polynomial, no weights needed: T'(x) = (sigma(Box(x)^2) - sigma(Box(x^2)))/2 lies in Z[x, 1/x]
          (Box(x)^2 = Box(x^2) mod 2), and (Tw) reads v(T'(zeta_2n)) > 2 v(sigma) - n.  On all 320 census configurations (scratch twpoly.py)
          the characteristic-2 order of T' is >= that of phi(sigma) = 2 m2(P): a full turn beyond what (Tw) needs; T''s own Newton condition
          at turn n fails on some configurations by at most 8 ticks, which that turn absorbs.  [C] (Tw-formal): ord T' >= 2 ord P over F_2
          (a characteristic-2 statement about the twist, the remaining content of (Tw')).
 (35) [P] The twist is a square in characteristic 2.  Modulo 2, G(Y) = 1/(x + 1) + 1/(Y + 1) and Y + 1 = x^(k_a + k_b) + 1 =
          (x^((k_a + k_b)/2) + 1)^2, the ten copies of 1/(x + 1) cancel, and Vand(w_B) = a_B(Box(x))^2; by Frobenius
              T'(x) = tau(x)^2 mod 2,   tau = sum_B a_B sum_{a<b in B} 1/(x^((k_a + k_b)/2) + 1)   (a_B = prod (Box_a + Box_b)).
          So ord T' = 2 ord tau, and (Tw-formal) is equivalent to ord tau >= ord sigma5.  Checked as an exact identity in F_2[x] (up to a
          power of x, a unit at x = 1) on three rows.
 (36) [P] tau is a derivation of sigma5.  In the variables xi_k = x^(k/2) (so Box_k = c (xi_k + 1/xi_k) in characteristic 2, c a common
          constant) the weight is a divided difference: 1/(xi_a xi_b + 1) = c (eta_a + eta_b)/(Box_a + Box_b) with eta_k = 1/xi_k, the conjugate
          root of Box = c(xi + eta), xi eta = 1.  Hence tau = c D sigma5 with D = sum_k eta_k d/dy_k.  Moreover D_m = sum_k y_k^m d/dy_k kills
          sigma5 for m = 0, 1, 2 (translation; Euler in the even degree 10; each point lies in exactly four pairs of a committee), and
          D_3 sigma5 = sum_B a_B e2(y_B).  So only the part of eta beyond quadratic in y moves the order: (Tw-formal) says that the cubic and
          higher part of the conjugate-root vector field does not lower the order of the committee sum.  Checked at random points of GF(2^31)
          for N = 5, 7, 9, 11.
 (37) [T] (Tw-formal) holds on all 320 census configurations (claim 34's data: ord T' >= 2 ord P).  No closed form for D_3 sigma5 in terms
          of sigma5 was found (sigma5 times e1^2, e2 or their sum fail), so (Tw-formal) is not an identity of the C2 kind.
 (38) [C] What remains for link (C): (F') above 3n/4, and (Tw-formal) ord(D sigma5) >= ord(sigma5) for the conjugate-root field D, plus
          the at most 8-tick Newton deficit of T' (absorbed on the census).  Below 3n/4 link (C) is proved ((T), claims 3 and 28).
 (39) [P] The sl2 reading.  The fields 1, y, y^2 span sl2 (infinitesimal Moebius maps of the line); by claim (36) they kill sigma5, so
          sigma5 is an sl2-invariant modulo 2 and D acts on it only modulo sl2.  In characteristic 0 the invariance holds up to carries:
              D_0 sigma = 0,   D_1 sigma = 10 sigma,   D_2 sigma = 4 sum_B A_B e1(y_B)
          (translation; Euler in degree 10; every point lies in four pairs of a committee).  Checked with exact rationals at random points.
 (40) [P] The Schwarzian normalisation does not apply at the cluster.  y = c(xi + 1/xi) has dy/dxi = c (1 + xi)^2 / xi^2, and every point
          has xi_k = x^(k/2) -> 1: the whole configuration sits at the branch point of xi -> y, so eta = 1/xi is not a power series in y
          there (a square root in characteristic 0, inseparable in characteristic 2) and no Moebius 2-jet correction exists at the centre.
          The natural coordinate is the pair product P_ab = xi_a xi_b = x^m, m = (k_a + k_b)/2 odd:  1/(x^m + 1) = (1 + mu_m)/(x + 1),
          mu_m = (x + ... + x^(m-1))/(1 + ... + x^(m-1)), ord mu_m = 2^(v2(m-1)) - 1 = 2^(1 + v2(j_a + j_b)) - 1 (the sum tree again).
          The ten copies of 1/(x + 1) cancel:  (x + 1) tau = sum_B a_B sum_{a<b in B} mu_ab.  So (Tw-formal) is equivalent to
              ord( sum_B a_B sum_{a<b in B} mu_ab ) >= ord sigma5 + 1,
          a committee sum weighted by the pair-sum tree.
 (41) [T] Tightness: ord tau - ord sigma5 = (m2(T') - m2(phi sigma))/2 takes the values 0, 2, 6, 10, 14 on the 320 census configurations
          and is 0 on 44 of them.  Equality occurs, so a proof has to be sharp; a bound of the form "deeper by about 3 times the cluster
          radius" is false.
 (42) [C] Residual: the sum-tree-weighted committee sum of (40) is at least one order deeper than sigma5 (Tw-formal), and (F') above 3n/4.
          The characteristic-0 sl2 relations of (39) are relations in y; a Moebius change of y is not a substitution in X, so they give no
          handle on the root clusters of P(X) that I could find.
 (43) [P] The involution is Theorem C2.  Over F_2[[T]] (x = 1 + T), with tau' = (x + 1) tau = sum_B a_B M_B, M_B = sum_{a<b in B} mu_ab,
          for ANY pair {a, b} of points (odd N >= 7):
              sigma5(N) = sigma5(N - {a,b}) + C_ab,   tau'(N) = tau'(N - {a,b}) + C^tau_ab,
              C_ab = sum_{B > {a,b}} a_B,   C^tau_ab = sum_{B > {a,b}} a_B M_B.
          Proof: the committees holding exactly one of a, b give sigma5(rest + a) + sigma5(rest) and the same with b; sigma5 of the even
          set rest + a vanishes identically (Theorem C2), hence so does its derivative tau' = (x + 1) c D sigma5; the two one-point families
          contribute twice the same sum, 0 mod 2.  So the cherry-twin involution cancels its non-fixed orbits in total (orbit by orbit it
          does not: 208 of 320 census configurations have an orbit below the target).
 (44) [P] Induction.  If some pair {a, b} is tie-free (ord sigma5 = min(ord sigma5(rest), ord C_ab)) and satisfies the block inequality
          ord C^tau_ab >= ord C_ab + 1, then (Tw-formal) for the N - 2 other points gives it for N.  Base N = 5: tau' = a_B M_B and every
          mu has order >= 1.
 (45) [T] Census (320 configurations, scratch invtest*.py, anypair.py): the recursion is exact everywhere; the deepest cherry ties on 144;
          a tie-free pair satisfying the block inequality exists on 316.  The other 4 are one shape, N = 9, two octagons plus a point
          (j = {0,4,8,12} + {3,7,11,15} + {1}, the nine-point maximum, skeleton 72, a near-cube): every pair ties there.  The block
          inequality holds for the deepest cherry on all 320 (with margin 0 on 46): it is sharp.
 (46) [C] Residual of (Tw-formal): the block inequality ord C^tau_ab >= ord C_ab + 1 for a tie-free pair (a weighted three-point sum), the
          all-tie near-cubes, and the induction must range over all (N - 2)-point configurations.  Then (F') above 3n/4 remains for link (C).
 (47) [P] The pair recursion does not iterate inside the block.  It needs Theorem C2 on the ambient set minus one point, i.e. an odd ambient
          set.  Inside the block C_ab(N) (committees holding a and b) a second pair {c, d} splits it into committees holding both,
          neither, or exactly one of c, d, and the exactly-one families do not cancel: on the nine-point row the naive recursion
          C_ab(N) = C_ab(N - {c,d}) + sum_{B > {a,b,c,d}} a_B fails, and the exactly-c family differs from C_cd(N - {a,b}).  Directly: the block is
          (y_a + y_b) sum_{|C|=3} a_C prod_{c in C} f(y_c), f(y) = (y_a + y)(y_b + y), and such weighted three-point sums do not vanish on
          even sets (the weights push the degree past the C2 bound; GF(2^31), M = 4, ..., 10).
 (48) [P] Logical status of the induction.  When the block dominates (ord C_ab < ord sigma5(rest)), the block inequality is equivalent to
          (Tw-formal) for N given it for the rest; only when the rest dominates does the pair recursion reduce N to N - 2.  So the
          induction is a reduction only in the rest-dominant case.
 (49) [T] Near-cubes (two cosets j = c mod 2^s plus a lone point): (Tw-formal) holds on all 76 tested: two octagons plus a point at 64
          (all 48), two four-point cosets plus a point at 128 (24 sampled), two eight-point cosets plus a point at 128, N = 17 (4 sampled).
          Every pair ties on 32/48, 5/24 and 3/4 of them.  ord tau' - ord sigma5 takes only the values 3, 7, 15 = 2^r - 1, the orders of the
          sum-tree weights mu.  [C] On near-cubes tau' = lambda sigma5 + (deeper), lambda a sum-tree weight.  Burnside mod 2 does not apply
          as asked: the near-cube's tree symmetries are shape-level (they preserve orders, not the polynomials); the exact symmetry is
          Galois (k -> ak), which permutes committees but conjugates their terms.
 (50) [C] Status.  (Tw-formal) for every N would follow by induction from the block inequality in the block-dominant tie-free case and
          the near-cube statement of (49) where no tie-free pair exists; neither is reduced to something smaller.  Link (C) needs
          (Tw-formal) and (F') above 3n/4.
 (51) [T] The near-cube margin law at 64: on all 48 configurations "two octagons j = c1, c2 mod 4 plus a lone point",
              ord tau' - ord sigma5 = 2^(2 + v2(c1 - c2)) - 1   (3 for octagons of opposite parity, 7 for c1 = c2 mod 2),
          independent of the lone point: the margin is set by the level where the two octagons meet.  lambda = tau'/sigma5 is not a single
          sum-tree weight mu_m: its best agreement with any mu_m of the configuration is ord(lambda - mu_m) = 11 (ord lambda = 3) and 19 or 11
          (ord lambda = 7).  The Galois-trace proof was not reached.
 (52) [T] Rest-dominant pairs (ord sigma5(rest) < ord C_ab) exist on 228 of the 320 census configurations.  On all of them the twisted
          block satisfies ord C^tau_ab >= ord C_ab (hence >= ord sigma5(rest) + 1).  On the other 92 no rest-dominant pair exists; only 4 of
          them are the all-tie near-cube (example: N = 7, j = {0,1,3,7,9,11,15}, skeleton 32).  So (Tw-formal) does NOT reduce to the
          near-cubes alone: on 92/320 every usable pair is block-dominant.
 (53) [P] In the rest-dominant case (Tw-formal) for N follows from (Tw-formal) for the rest and ord C^tau_ab >= ord sigma5(rest) + 1, a
          condition with slack ord C_ab - ord sigma5(rest) > 0 over the block inequality.
 (54) [C] Residual: twisting a block does not lower its order, ord C^tau_ab >= ord C_ab (all rest-dominant pairs, and with +1 for the
          deepest cherry, on the census), together with the block-dominant configurations (92/320) and the near-cube margin law (51).
 (55) [P] Theorem A with ties (the half-turn parity lemma of o026qo (34), for any f in Z[X, 1/X] at turn m): with tau = zeta_2m - 1,
          tau^m = -2w and v(w - 1) = m/2, each Taylor term c_j tau^j is an odd unit times w^(-h) tau^(N(j)) (h = v2(c_j)): it sits at the
          virtual index N(j) = m h + j.  Equal virtual indices differ by d m; an odd d cancels a pair by exactly m/2.  So
          v(f(zeta_2m)) = N_min + o*, o* the least offset <= m/2 with odd count.  For P at turn n/2: (F) holds iff this value equals m2(P);
          (F') (Newton condition) is the case N_min = m2 with count 1.  Toy check: 2 + pi^n at turn n has v = 3n/2.
 (56) [T] P has no kink at turn n/2 on the census: its Newton minimum is attained only at m2 on all 320 configurations (next offset >= 10),
          so the parity lemma is never exercised for P.  It evaluates kinks but does not exclude them: (F') above 3n/4 still needs a lower
          bound on v2(c_j) for j < m2, the cancellation question for the folded committee sum.
 (57) [P]/[T] T'.  (Tw) needs only v(T') > 2 v(sigma) - n, and v(T') >= N_min(T') always; under (Tw-formal) (m2(T') >= 2 m2(P)) the Newton
          deficit m2(T') - N_min(T') matters only if it reaches n.  So (Tw) follows from (Tw-formal) and a deficit < n.  Census (scratch
          tkink.py): a deficit occurs on 2 of 320 configurations (8 ticks); at both the parity lemma predicts v(T'(zeta_2n)) = N_tie + o*
          exactly, 108 ticks above the (Tw) threshold.
 (58) [C] What remains for link (C): (Tw-formal); T''s Newton deficit < n (data <= 8); and (F') above 3n/4, equivalently: no kink of P at
          turn n/2 whose parity-lemma value differs from m2(P).
 (59) [P] What (F') above 3n/4 is.  At turn n/2 the Newton condition for P reads v2(c_j) > 2 (m2 - j)/n for j < m2.  For j < floor_P
          Proposition B for Box chords (28) gives n/2 v2(c_j) + j >= floor_P + 3 (floor_P - j), enough below floor_P - sk/6; for
          floor_P <= j < m2 the c_j are even.  So, with sk = 2 (m2 - floor_P), for 3n/4 <= sk < 3n/2:
              (F')  <=>  c_j(P) = 0 mod 4 for every j in W = [floor_P - sk/6, floor_P + (sk - n)/2]
          (W is empty below 3n/4, which is claim 28's window; from 3n/2 on, mod-8 conditions for j <= m2 - n join in).
 (60) [T] On the 72 census configurations with skeleton >= 48 (scratch mod4.py, mod4b.py) the congruences hold at every position of W.
          Below the floor every single committee coefficient is already = 0 mod 4 on 416 of the 480 positions; at and above the floor
          (j - floor in [0, 8]) cross-committee cancellation is needed almost everywhere.  Example (skeleton 64, j = floor): 16 least committees
          with residues 1 (6 of them) and 3 (10) and 16 committees = 2 mod 4 sum to 0 mod 4.
 (61) [D] The committee-wise vanishing below the floor comes from even numbers of order-one carries: at one below a committee's leading
          index the carries are its ten sum factors (constant term 2) and its p(5 - p) odd-chord difference factors (p = number of even j),
          both even counts of terms = 2 mod 4.
 (62) [C] Residual: a mod-4 parity law for the folded committee sum, sum_B c_j(A_B) = 0 mod 4 on W at and above the floor: the least-family
          count and its carries modulo 4 (the content-event carry).  Theorem C2 one Witt level up (e2 = c_N sigma5^2) concerns sigma^2, not
          sigma, so it does not give this digit directly.
 (63) [P] The sl2 ladder in the uniform coordinate.  sigma5 depends on the points only through y = c(xi + 1/xi), and dy/dxi = c(1 + xi)^2/xi^2
          vanishes at the caustic xi = 1.  The three invariant fields 1, y, y^2 (times d/dy) become, in xi (c = 1, characteristic 2),
              xi^2/(1 + xi)^2 d/dxi (singular at the caustic),   xi d/dxi,   (1 + xi)^2 d/dxi   (regular).
          Checked: D'_m = sum xi_k^m d/dxi_k kills sigma5 for m = 1 and for D'_0 + D'_2, and for no other m in -2..4 (GF(2^31), N = 7, 9).
 (64) [P] The twist field in the uniform coordinate.  With eps = xi + 1 (the unfolded coordinate, eps^2 = y (1 + eps) on the fold):
          eta = 1/xi = 1 + y + eps exactly, so D_eta sigma5 = D_eps sigma5 (the constant and the y-part are invariant).  In eps the field
          eps d/dy is (1/eps + eps) d/deps: a simple pole at the caustic.  Modulo the invariant span the twist is not a regular third-order
          aberration; it is the residue field of the fold.
 (65) [T] Consequently the remainder carries no extra order: (Tw-formal) is equivalent to ord(D_eps sigma5) >= ord sigma5, i.e. the same
          pair-product sum as (40), and its census status is that of claims 34 and 41 (sharp on 44 of 320).
 (66) [C] (Tw-formal) as a fold statement: the residue field of the fold, eps d/dy with eps^2 ~ y at the caustic, does not lower the order of
          the committee sum.  A regular "only third-order aberrations fill the null" theorem does not exist in this form, since the twist is
          of order -1 (a pole) in the uniform coordinate.
 (67) [T] Cherry swaps in the (F') window (scratch cswap2.py; the 148 window positions at and above the floor of the 72 census
          configurations with skeleton >= 48): at 140 positions some single cherry swap U + Q1 <-> U + Q2 (two cherries with uniform cross
          v2) makes every orbit sum and the fixed part = 0 mod 4; at 8 positions no single swap does.  So the window law is mostly, not
          always, a per-pair statement.
 (68) [P] The palindromic coordinate.  Every Box is palindromic, so P(X) = R(u) with u = X + 1/X - 2 = T^2/(1 + T), R in Z[u] (u-coefficients
          r_i).  At the folded level v(u) = 2, and Theorem A in the variable u gives: (F) holds if (n/2) v2(r_i) + 2i > 2 i0 for every i < i0
          (i0 the first odd r_i, i0 = m2/2), i.e. if r_(i0 - t) = 0 mod 4 for n/4 <= t < n/2, = 0 mod 8 for n/2 <= t < 3n/4, and so on.
 (69) [T] The u-profile (scratch ucoord.py, uprof.py; all 320 census configurations): min v2(r_(i0 - t)) is 1 for t <= 11, 2 for
          12 <= t <= 18, 3 for t = 19, 20, 4 for t = 21, 22 and >= 7 from t = 23.  The u-window law (v2 >= 2 from t = n/4 = 16) holds on all
          320 with four steps of room; the u-Newton condition at turn n/2 holds on all 72 configurations with skeleton >= 48.
 (70) [C] (F') above 3n/4 in the palindromic coordinate: v2(r_(i0 - t)) >= 2 for t >= n/4 (>= 3 for t >= n/2): the second 2-adic digit of P
          below its leading u-index.  Its natural proof would be the Witt (delta-ring) lift of the u-parity argument that proved
          (Tw-formal) (o026qo claim 41).  With (Tw-formal) proved there, link (C) needs only this and T''s Newton deficit below n.
 (71) [P] A common factor.  For k = 1 mod 4, Box_k(-1) = (-1)^((k-1)/2) = 1, so every Box chord vanishes at X = -1, i.e. at u = -4:
          Box_a - Box_b = (u + 4) F_ab(u) in Z[u].  Hence P = (u + 4)^10 P1(u), P1 = sum_B prod_{a<b in B} F_ab, and since
          (u + 4)^10 = u^10 mod 8, modulo 8 the u-coefficients of P are those of P1 shifted by 10.  The window law is a statement about P1.
 (72) [T] The onset of the second digit: v2(r_(i0 - t)) >= 2 from t = 12 at level 64 (all 320 census configurations) and from t = 23 at
          level 128 (40 nine- and eleven-point configurations with skeleton >= 96, scratch uprof128.py); about 3n/16 at both levels.  The room
          to the needed n/4 is 4 at 64 and 9 at 128: it grows with n.  At 128, v2 >= 4 from t = 39 on in the sample (>= 3 is needed only
          from n/2 = 64).
 (73) [C] Single carries of P in the u-coordinate lie within 3n/16 of the leading u-index: v2(r_(i0 - t)) >= 2 for t >= 3n/16.  This implies
          the window law with room n/16.
 (74) [C] Status.  The Z/4 lift of the pair identity behind o026qo claim 41 was not derived here, so the delta-ring proof of (F') is open.
          Link (C) needs (F') in u-form (claims 70, 73) and T''s Newton deficit below n.
 (75) [P] The pair identities in characteristic 0.  With y_k = Box_k(x) centred, k = 1 mod 4, m = (p + r)/2 (odd), d = (p - r)/2 (even):
              x (y_p' + y_r')/(y_p + y_r) = 1/2 [ m (x^m + 1)/(x^m - 1) + d (x^d - 1)/(x^d + 1) - (x + 1)/(x - 1) ],
              x (y_p' - y_r')/(y_p - y_r) = 1/2 [ m (x^m - 1)/(x^m + 1) + d (x^d + 1)/(x^d - 1) - (x + 1)/(x - 1) ].
          Proof: with t^2 = x, y_k = (t^k - t^-k)/(t - 1/t); put A = t^p, B = t^r, so AB = x^m and A/B = x^d; the numerators of y_p +- y_r factor as
          (A +- B)(AB -+ 1)/AB, and the logarithmic derivative t d/dt = 2 x d/dx splits into the sum class m and the difference class d, minus
          the reflection term (x + 1)/(x - 1) of the denominator t - 1/t.  Checked at random rational points.
 (76) [P] Hence for a committee  x dA_B/dx = A_B * ( 1/2 sum_{a<b in B} [ m_ab (x^m_ab - 1)/(x^m_ab + 1) + d_ab (x^d_ab + 1)/(x^d_ab - 1) ] - 5 (x + 1)/(x - 1) ):
          the Euler derivative of P is a committee sum weighted by sum-class and difference-class terms, plus ten copies of the reflection field.
 (77) [T] The second digit of P is not a derivative in the parity sense: below i0, the single carries (v2(r_i) = 1) of P's u-coefficients sit at
          both parities of t = i0 - i on 250 of the 320 census configurations (one parity only on 28, none on 42; scratch uparity.py).  So the
          derivative-parity mechanism of o026qo claim 41 does not carry over to the band law.
 (78) [C] What is missing: an order statement for the second digit of P, single carries confined to 3n/16 below i0 (claim 73).  It is not a
          parity statement, and the closed-form Euler derivative of (76) does not give it, since P's second digit is not P's derivative.
 (79) [P] The band of one committee.  By Proposition B for Box chords (28), a coefficient of A_B with v2 = 1 at T-index j satisfies
          m + j >= l_B + (l_B - j)(m / 2^(v_B - 1) - 1) at every turn m, hence l_B - j <= 2^(v_B - 1) = 2^(d_B), d_B the deepest chord level of B:
          single carries of one committee lie within 2^(d_B) <= n/8 T-steps (2^(d_B - 1) <= n/16 u-steps) of its leading index.
          [T] In u the deepest single carry sits exactly at depth 2^(d_B - 1) when there is one (150 random committees at 64 and 128;
          scratch comband.py), with further single carries at smaller depths.
 (80) [P] Hence a single carry of P more than n/16 u-steps below every committee's leading index comes only from the mod-4 sum of odd
          committee coefficients (an even count with residues summing to 2 mod 4).  The band law (3n/16, claim 73) is a statement about these
          cross-committee sums.
 (81) [T] Cherry-swap pair sums A_(U+Q1) + A_(U+Q2) (six shapes with skeleton >= 48, all uniform swaps, all U; scratch pairband2.py): their single
          carries below the pair's first odd index sit, relative to the committees' leading T-index, at depth <= 0 when the cross level is
          lambda = 2, but up to 16 below for lambda = 1 and up to 28 below for lambda = 0, deeper than any single committee's band (<= 8).
          So only deep-cross swaps push the carries out; the window law is not a per-pair band statement.
 (82) [C] Remaining for the band law: the cross-committee mod-4 cancellation for shallow-cross swaps (lambda <= 1) and the 8 positions of
          claim 67, which need several pairs at once.  Link (C) needs this and T''s Newton deficit below n.
 (83) [P] The interference symbols reduce to characteristic 2.  With eta_k = 2 + T Box_k^2 and E_m = (p_m^2 - p_2m)/2 = e2(eta^m) (exact),
          E_m = T^(2m) e2(Box^(2m)) = T^(2m) e2(Box^m')^(2^s) mod 2,  2m = 2^s m', m' odd,
          since e2(y^2) = e2(y)^2 over F2.  Checked coefficientwise in F2[[pi]] (x = 1 + pi, to pi^199) for m = 1..6 on 32 seeded sets.
 (84) [P] Dickson identity.  Put t^2 = x and w = t + 1/t (w^2 = u = T mod 2).  Then Box_k = D_k(w)/w, with D the Dickson polynomials over F2
          (D_0 = 0, D_1 = w, D_(n+1) = w D_n + D_(n-1); D_a D_b = D_(a+b) + D_(a-b), D_2a = D_a^2).  For k_a = 1 + 4 j_a:
              w^2 e2(Box) = A^2 + Delta^4,  A = sum_(a<b) D_(1 + 2(j_a + j_b)) (sum class),  Delta = sum_(a<b) D_|j_a - j_b| (difference class),
          the characteristic-2 shadow of the sum/difference split of claim 75.  Also w A = A'^2 with A' = sum_(a<b) (D_(j_a+j_b+1) + D_(j_a+j_b)).
          This is Frobenius only (A'(w) = sqrt(w) A(sqrt(w))) and adds no information; the closed form is (87).
 (85) [P] No-tie rule.  A has only odd w-powers, so 2 ord A = 2 mod 4 never equals 4 ord Delta:
              ord_w e2(Box) = min(2 ord A, 4 ord Delta) - 2 = min(4 ord A' - 4, 4 ord Delta - 2).
 (86) [P] Rigidity, elementary.  The constant term of A/w (and of e2(Box^m') for m' odd) is C(N, 2) mod 2.  So ord(E_m mod 2) >= 4m, with
          equality for every m exactly when C(N, 2) is odd (o026qr claim 10).  For odd N that is N = 3 mod 4, the c_N = 1 case of Theorem C2 [D].
 (87) [P] Closed tree formula.  Box_(2s+1) = sum_c C(s + c, 2c) u^c mod 2 (induction on Box_(2s+3) = u Box_(2s+1) + Box_(2s-1)).  Hence
          ord_w A = 2 c_A + 1, with c_A the least c such that #{a<b : C(j_a + j_b + c, 2c) odd} is odd.  Split Delta = sum_e X_e^(2^e) over the
          levels e = v2(j_a - j_b).  X_e has odd w-powers only, so X_e^(2^e) occupies w-powers = 2^e mod 2^(e+1) and the levels never cancel:
          ord_w Delta = min_e 2^e (2 c_e + 1), with c_e the least c such that #{a<b at level e : C((o_ab - 1)/2 + c, 2c) odd} is odd, o_ab the
          odd part of |j_a - j_b|.  Therefore
              ord_w e2(Box) = min(4 c_A, 4 min_e 2^e (2 c_e + 1) - 2),
          a no-tie formula in binomials mod 2 of the pair sums and the pair differences of the classes.  It agrees with the Dickson computation
          on 200 seeded sets, N = 3..13 (even N included).
 (88) [P] Coset recursion for Delta.  Delta(J) = X(J0, J1) + (Delta(J0') + Delta(J1'))^2, with J0' = {j/2 : j even}, J1' = {(j-1)/2 : j odd}
          and X the sum over cross pairs (odd differences: odd w-powers, leading coefficient N0 N1 mod 2), by D_2d = D_d^2.  This is (87) read on
          the 2-adic tree.  Checked on the same sets.
 (89) [T] Order formula: ord_pi(E_m mod 2) = 4m + 2^(1 + v2(m)) ord_w e2(Box) for m = 1..6 on the 32 sets of (83).  For m a power of 2 this is
          [P] by (83).  For odd m' > 1, the step ord e2(Box^m') = ord e2(Box) is only [T].  Orders seen for m = 1: N = 5: {12, 20};
          N = 7: {4}; N = 9: {12, 16, 28, 32}; N = 13: {12, 16, 20}.
          [X] (later statement) for m with odd part > 1 the step ord e2(Box^m') = ord e2(Box) is false: N = 9,
          k = (173,153,229,205,169,33,13,197,17) has ord_pi E_3 = 48 (formula 44), ord_pi E_6 = 96 (formula 88); [P] for m = 2^r by (83).
 (90) [P] Tournament structure.  For the tropical FRI tournament (o026qr claim 11) on the R/2 leaves l_r:
              v(f(zeta_R)) = (R/2) l_min + tau(Z),  l_min = min_r l_r,  Z = {r : l_r = l_min},
          with tau(Z) the order at X = 1 of sum_(r in Z) X^r over F2 (0 <= tau < R/2).  Proof: by induction, a subtree of depth d with least leaf
          l has value in [2^d l, 2^d l + 2^d).  So the deciding leaves carry l_min, and the remainder is the tournament of the indicator of Z,
          i.e. its characteristic-2 order.  The turn digit l_min carries the 2-adic (mod 4 and beyond) information; the tie word tau is
          characteristic-2 data of the leading digit.  Checked on P = sigma(Box) at zeta_n on 17 rows.  The tournament value is half the exact
          x-tick valuation on the 3 named rows.
 (91) [T] Hybrid census at the deciding leaves (P = sum_B P_B with all committees in one frame, the sum checked).  Rows: (1,5,17,21,25,33,
          37,49,53) and (1,5,9,77,17,21,25,33,37,105,109,49,57) at 64, (153,37,61,81,229,233,125) at 128, and 14 seeded rows.
          Delta_r = l_r(P) - min_B l_r(P_B) (cross-committee cancellation).
              rows                     V (level-n ticks)  deciding leaves  (l, Delta) there  committees below / cleared by one cherry swap
              9-point row, 64              72                  2              (2, 1)            80 / 64
              13-point row, 64             66                  2              (2, 1)            1232 / 1060
              7-point row, 128             66                  2              (1, 1)            24 / 16
              8 seeded rows, 64          32..50              1, 2, 4          (1, 0)            none below
              6 seeded rows, 128         32..48              2, 4, 8          (0, 0)            none below
          Cancellation (Delta >= 1) occurs on 436 of the 751 finite leaves.
 (92) [D] Reading.  The cross-committee cancellation of claim 80 is not localised at the O(log n) tie nodes: internal nodes cancel nothing,
          and leaf cancellation is everywhere.  What localises is relevance.  v(P(zeta_n)) depends only on the deciding leaves (1..8 of n/2) and
          on l_min.  There the cancellation is absent, or exactly one digit (Delta = 1) when it lifts l_min, adding n/2 to V.  A single cherry
          swap clears 67-86% of the sub-floor committees, never all (claim 82: several pairs at once).  The tournament sees one point, zeta_n,
          while the band law (73) is a statement on the whole u-expansion, so this does not prove the band law.  Link (C) still needs (F') in
          u-form and T''s Newton deficit below n.  The prize is not proved.
 (93) [P] Monomial forms at N = 7 (centred Box points w, e1 = 0; o026qn claims 39-40).  With e_k^(c) the elementary functions of the six
          points other than c, e5^(c) = e5 + w_c e4 + w_c^2 e3 + w_c^3 e2 + w_c^5, so
              Q := e7 P5 + e6 e3^2 = sum_c w_c^7 e5^(c) = m_(7,1^5)(w),   sigma5 = sum_(c != d) w_c^7 w_d^3 = m_(7,3)(w),
              Q = e2 sigma5 + U5,   U5 = P3 P9 + P5 P7 + P3^4 = e5 P7 + e3 e4 P5 + e3^2 e6.
          Since ord_u e2 >= 2, R2 at N = 7 is ord_u U5 >= ord_u sigma5 + 1.  Checked on 30 Box sets and 10 random centred sets.
 (94) [P] The raised row is a Hankel shift.  Let f(z) = prod (1 + w_a z), s = z^2, and rho(s) = f_odd(z) / (z f_even(z))
          = (e3 s + e5 s^2 + e7 s^3) / (1 + e2 s + e4 s^2 + e6 s^3) = sum r_i s^i.  Then sum_i P_(2i+1) s^i = rho / (1 + s rho^2)
          (char 2: 1/f = f/(f_e^2 + f_o^2)), so r = (P3, P5, P7, P9 + P3^3, ...), and
              sigma5 = r1 r3 + r2^2 = det[[r1, r2], [r2, r3]],   U5 = r1 r4 + r2 r3 = det[[r1, r2], [r3, r4]]:
          the diagonal P3^4 of the pair form is the P3^3 correction inside r4.
 (95) [P] Pade identity.  With the S-fraction rho/s = r1 / (1 + g1 s / (1 + g2 s / (1 + g3 s / ...))):
              g1 = P5/P3,  g2 = sigma5/(P3 P5),  g3 = P3 (P5 r4 + P7^2)/(sigma5 P5),   U5/sigma5 = g1 + g2 + g3,
          the linear coefficient of the [./2] Pade denominator of rho (multiply by sigma5 r1 r2 and expand:
          r1 r2 U5 = r2^2 sigma5 + sigma5^2 + r1^2 (r2 r4 + r3^2)).  So R2 at N = 7 is ord_u (g1 + g2 + g3) >= 1, and it follows from
          the 2-adic Stieltjes property of o026qr claim 12 [C].  g1 is the linear coefficient of the Prony cubic of o026qr claim 12.
 (96) [P] Three atoms (not centred, s = w1 + w2 + w3):  sigma5 = s (e3^3 + s^3 e2(w^3)) (o026qr claim 7);  U5 = s e2 e3^3 + O(s^2), the
          diagonal sum w^12 cancelling the pair part's s^0 term e3^4;  and exactly
              Y := U5 + e2 sigma5 = s^5 (e2^2 e3 + s e3^2 + s e2^3 + s^2 e2 e3 + s^7).
          So the natural object is Y, which vanishes to order s^5 where sigma5 vanishes to order s.  Checked on 100 random triples.
 (97) [T] Shoelace node law (o026qr claim 8).  On the 2-adic tree, sigma5 = sum_nodes A(V_L, V_R) with A on (w^3, w^7), and
          U5 = sum_a w_a^12 + sum_nodes B(V_L, V_R) with B(u, v) = u0 v3 + u3 v0 + u1 v2 + u2 v1 on (w^3, w^5, w^7, w^9).  At every node
          ord B - ord A >= 1; it equals the squared chord 2^(l+1) at most nodes but falls to 1 or 2 at composite nodes, so the chord factor is
          not fixed at a node.  Split on 1,500 seeded N = 7 sets: 574 have a unique minimal sigma5-node and U5 at its minimum (closed by the
          node law); 912 have the minimal sigma5-node attained twice (cancelling) and U5's minimum a tie between the diagonal sum w^12 and one
          node's B-term (root 896, level 1 14, level 2 2), which cancel; 14 other (13 double with U5 at its minimum, 1 unique with a
          cancelling L0 + L2 tie).  The node recursion gives no handle on the diagonal-node cancellation: that is the obstruction.
          (Scratch 1,500-set run with another seed: 625 / 863 / 12.)
 (98) [T] Evidence for o026qr claim 12 [C]: every S-fraction coefficient of rho is u-integral on 60 N = 7 and 15 N = 9 seeded sets here
          (scratch: all 11,440 N = 7 class sets in range(16), 3,000 random N = 7, 950 N = 9, 450 N = 11, 150 N = 5, 360 sets of arbitrary
          odd k; no failure).  It fails for the linear digit model y = 1 + sum d_l u^(2^l) and for random prefix units (orders down to -30),
          so it lives in the Dickson unit parts, not in the tree.  The gap ord U5 - ord sigma5 is 1 exactly when g3 alone of g1..g3 has
          order 1; the order-1 patterns among g1..g3 are {}, {g1, g2}, {g3}, {g2, g3} (500 scratch sets: 415, 40, 28, 17).
          Status: R2 at N = 7 is reduced to the 2-adic Stieltjes property (o026qr claim 12), not proved.  The prize is not proved.
 (99) [P] Tangent gluing.  For points w_a (any coordinates) put rho_K(s) = (sum_i e_(2i+1) s^i)/(sum_i e_(2i) s^i), s = z^2, so that
          rho_K(z^2) = f_odd(z)/(z f_even(z)), f = prod (1 + w_a z).  For a split K = A + B (f = f_A f_B, f_e = f_Ae f_Be + f_Ao f_Bo, ...):
              rho_K = (rho_A + rho_B) / (1 + s rho_A rho_B),   rho_({a}) = w_a,
          the tangent addition law; equivalently z f'/f = z rho/(1 + z rho) is additive (char 2: f' = f_odd/z), i.e. the char-2 tangent group
          is additive and the S-fraction of a glued set is not.  Torus form of a chord: (x^a + x^-a) + (x^b + x^-b) = x^(-a-b)(x^a + x^b)(1 + x^(a+b)),
          so V(B) is a type-D Weyl denominator in x_a = t^(k_a) up to monomials and (t + 1/t)^(-C(|B|,2)); summed over B this is the Andreief
          Hankel of o026qr claims 1 and 4, not a new object.  Checked on 30 random splits.
 (100) [P] Fold law.  For odd k, with D the Dickson polynomials (claim 84) in the variable u:
              y_(2k-1) = 1 + D_((k-1)/2)(u) y_k,       y_(2k-1)(u) = y_k(u^2) + u^-1 D_((k-1)/2)(u^2):
          the even part of the child point is the Frobenius of the parent point and the odd part is u^-1 times the Frobenius of a Dickson
          value.  Proof: D_k D_(k-1) = D_(2k-1) + D_1 and D_(2m)(w) = D_m(u); the second form is the char-2 Cassini identity
          D_k^2 + D_(k-1)^2 + w D_k D_(k-1) = w^2 (invariant under D_(k+1) = w D_k + D_(k-1)).  Every chiral set is a fold, K = 2 Kb - 1 with
          Kb = (K + 1)/2 a set of odd integers (both residues mod 4).  Checked for k < 400.
 (101) [T] Both halves of the fold law are needed.  Child sets K = 2 Kb - 1 (N = 7, 40 seeded parents per row): exact, 0 non-integral; the
          odd (Dickson) parts perturbed above their order, 2 non-integral; the even (parent) parts perturbed from u^1, 4 non-integral (scratch,
          L = 1, 2, 4, 8: 3/3, 4/5, 5/4, 1/1 of 40).  The S-fraction does not fold termwise: ord g_i(K) = 2 ord g_i(Kb) for 18, 7, 11, 8, 36 of
          150 scratch sets (i = 1..5), the rest mostly below (even orders) or above.  So no termwise fold recursion of the g_i exists, and
          (Frobenius over F2 being a relabelling) a fold cannot halve the required order; the recursion has to act on the gluing of the two
          halves, which by (99) is a tangent addition.
 (102) [D] Status.  The torus/fold objects are exact ((99)-(100)), but no gluing step preserving u-integrality was found: integrality
          needs the exact torus structure (o026qr note, 95915346) and is not hereditary in general (scratch deletion census).  The 2-adic
          Stieltjes property (o026qr claim 12) and with it R2 at N = 7 remain [C].  The prize is not proved.
 (103) [P] Characteristic-0 Box coefficients.  Over Z, with T = x + 1/x - 2,
              Box_(2s+1)(x) = sum_c (2s+1)/(2c+1) C(s+c, 2c) T^c,
          and v2 of the c-th coefficient is the number of carries in the binary addition (s - c) + 2c (Kummer); its unit part is a product
          of Morita Gamma_2 values (Legendre-Morita: n! = 2^(n - s2(n)) prod_i (-1)^(floor(n/2^i)+1) Gamma_2(floor(n/2^i) + 1)).  Mod 2 the
          coefficient is C(s+c, 2c) (claim 87), the carry-free (Lucas) case.  So the binary digit sums of the frozen depths (Lucas weights,
          o026qn claim 26) are Kummer carry counts, the same digit arithmetic that gives Legendre's v_p(n!) = (n - s_p(n))/(p - 1), Stickelberger's
          v_p(g) = s_p(a)/(p - 1) and the Gross-Koblitz formula; and the second 2-adic digit (the mod-4 window and band law, claims 59-82)
          is where the Gamma_2 unit parts enter (binomials mod 4, Granville).  Checked for s < 40 (identity) and s < 300 (carries).
 (104) [D] No Gauss-sum or Gamma_2 bridge for the depths themselves.  (a) Committee terms are products of cyclotomic units in Q(zeta_2n),
          where 2 is totally ramified with the single prime (1 - zeta); Stickelberger is about how a Gauss sum distributes over the several
          primes above p and is empty for one principal prime; Gauss sums over F_(2^f) live in Q(zeta_(2^f - 1)) (2 unramified), and Gauss or
          Jacobi sums of 2-power order (over F_p, p = 1 mod 2^m) are 2-adic units (|g|^2 = p).  So Vand(eta_B) and B/2 are not Gauss sums,
          and their depth is a cancellation phenomenon, not a single-term valuation.  (b) Hasse-Davenport, the Gauss multiplication and the
          Gamma duplication formula correspond, through the reflection formula, to the sine-product (distribution) relation
          prod_(zeta^m = 1)(1 - zeta x) = 1 - x^m, i.e. to norm compatibility of cyclotomic units along the tower; in characteristic 2 with
          m = 2 this is Frobenius, Box_k(x^2) = Box_k(x)^2, a relabelling (claim 101).  Our fold law (100) is the cosine addition formula and
          the gluing (99) is the tangent addition formula: addition laws of the torus, which Gamma has no counterpart of.  (c) For sums of
          Gauss sums, the Stickelberger congruence g = -pi^(s(a)) / prod a_i! (mod higher) gives leading coefficients 1/prod a_i!, all equal to
          1 when p = 2 (digits 0, 1): first-order cancellation is a parity count, as in our F2 tie rule; deeper cancellation is governed by
          the Taylor coefficients of log Gamma_2 (Boyarsky / Dwork), and Gross-Koblitz gives no general depth bound for sums.  The accidents
          are therefore not explained by Stickelberger.  The prize is not proved.
 (105) [P] The raised-minor family in moments.  For centred points (e1 = 0, N odd) and the top Taylor piece H = e3 e5 (o026qn claims 38-41),
          U_m := D_(w^m) H + P_m D_1 H, with D_(w^m) e_k = sum_(i<k) e_(k-1-i) P_(m+i) and D_1 e3 = e2, D_1 e5 = e4, is
              U_m = P5 P_(m+2) + P3 P_(m+4) + P3^2 P_(m+1)   for every m
          (the P_m terms cancel): U3 = sigma5, U5 = P3 P9 + P5 P7 + P3^4, U7 = P3 P11 + P5 P9, U9 = P3 P13 + P5 P11 + P3^2 P5^2, as in o026qn
          claim 41.  Checked against the derivation definition for m = 3..13 on 36 sets, N = 7, 9, 11.
 (106) [P] Generating functions.  With rho = sum r_i s^i (claim 94) and the 2 x 2 row-raised minors M_j = det[[r1, r2], [r_j, r_(j+1)]]:
              sum_j M_j s^j = (r1/s + r2) rho + r1^2 = sigma5 s^2 W / (1 + (g1 + g2 W) s),
          W = 1/(1 + g3 s/(1 + g4 s/(1 + ...))) the S-fraction tail from g3 (insert rho/s = r1/(1 + g1 s/(1 + g2 s W)), r2 = r1 g1,
          sigma5 = r1^2 g1 g2; the numerator collapses to g1 g2 s^2 W).  Using sum_(m odd) P_m z^m = R(z^2) z, R = rho/(1 + s rho^2), and
          sum_j P_j z^(j-1) = f'/f = rho/(1 + z rho) (P_(2j) = P_j^2):
              sum_k U_(2k+1) s^(k+1) (1 + s rho^2) = sum_j M_j s^j,      sum_k U_(2k) s^k = s rho(s) sum_k U_(2k+1) s^k,
          i.e. U_(2k+1)/sigma5 = [s^(k-1)] W / ((1 + g1 s + g2 s W)(1 + s rho^2)) and U_(2k) = sum_(i>=1) r_i U_(2(k-1-i)+1)
          (U6 = P3 U3, U8 = P3 U5 + P5 U3).  Checked coefficientwise to s^11 on the 36 sets.
 (107) [P] Stieltjes implies the whole family.  Each w_a has u-order >= 1, so ord e_k >= k and ord r_i >= 2i + 1, and the s^m coefficient of
          1/(1 + s rho^2) has order >= 2m.  If every S-fraction coefficient g_i has u-order >= 1 (o026qr claim 12), the s^m coefficient of
          W/(1 + g1 s + g2 s W) is a polynomial in the g_i homogeneous of degree m, of order >= m.  Hence, at every odd N,
              ord U_(2k+1) - ord sigma5 >= k - 1,      ord U_(2k) - ord sigma5 >= k        (u-orders),
          which covers the depth family of o026qn claim 41, ord U_m >= ord sigma5 + 2^floor(log2 m) - 2 pi-ticks = 2^(floor(log2 m) - 1) - 1
          u-orders, for every m (2k + 1 >= 2^L gives k - 1 >= 2^(L-1) - 1, equality at m = 2^L + 1; even m = 2^L has room 1).  So the
          2-adic Stieltjes property implies every top-piece depth fact for R2 at all odd N.
 (108) [T] On the 36 sets (all S-fractions u-integral) every gap is >= k - 1 (odd) and >= k (even), with equality for m = 3 and 5 only.
 (109) [D] Status.  At N = 7 the top piece is all of R2 (o026qn claim 40, ideal membership [T] by Schwartz-Zippel), so the 2-adic
          Stieltjes property implies R2 at N = 7.  At N >= 9 the lower Taylor pieces are bounded only termwise on 12 sets (o026qn claim 41,
          full ideal membership not computed); U_n is a derivation (D_(w^n) + P_n D_1), and its action on every e_k is a coefficient of a
          rational function of f'/f = rho/(1 + z rho), so the same S-fraction route applies once those pieces are written in the e_k.
          The single target "2-adic Stieltjes property implies R2 for all odd N" is therefore proved for the top piece and open for the lower
          pieces at N >= 9.  The prize is not proved.
 (110) [P] The Taylor pieces, exactly.  With P = e_N^2 Q = e1 e3 e_(N-1)^2 + (e3 + e1 e2) e_(N-1) e_N + e2 e_N^2 (o026qn claims 30, 35) and
          e_k(w + t) = sum_i C(N - i, k - i) t^(k-i) e_i(w) (e1(w) = 0), the pieces H_k = [t^k] P(w + t) are computed as e-polynomials: only
          even k occur, H_(2N-6) = e3 e5, and for N = 7 they are o026qn claim 37's list (H4, H2, H0 asserted), so that [T] becomes [P];
          N = 9 and 11 likewise.  U_n = D_(w^n) + P_n D_1 is a derivation with U_n e_k = sum_(i<k) e_(k-1-i) P_(n+i) + [k odd] P_n e_(k-1).
 (111) [P] Continuant parametrisation.  If the S-fraction rho/s = e3/(1 + g1 s/(1 + ... + g_M s)), M = N - 2, exists, then
          B = p_1 and A/s = e3 q_1 with p_M = 1 + g_M s, q_M = 1, p_i = p_(i+1) + g_i s q_(i+1), q_i = p_(i+1): every e_k, hence every power
          sum and every U_n(H_k), is a polynomial over F2 in (e3, g_1, ..., g_M).
 (112) [P] (exact computer algebra) For N = 7, 9, 11, every piece H_2m and every n < N, every monomial e3^a prod g_i^(b_i) of U_n(H_2m)
          has a >= 2, b1 >= 1, b2 >= 1 and 3(a - 2) + (b1 - 1) + (b2 - 1) + sum_(i>=3) b_i >= 2^(floor(log2 n) - 1) - 1 (17, 38, 67 nonzero
          pairs; slack 0 only at the top-piece U3, U5).  Since ord_u e3 >= 3 and sigma5 = e3^2 g1 g2, the 2-adic Stieltjes property
          (all ord_u g_i >= 1, o026qr claim 12) gives ord U_n(H_2m) >= ord sigma5 + 2^(floor(log2 n) - 1) - 1 u-orders
          = ord sigma5 + 2^floor(log2 n) - 2 pi-ticks for every piece.  With o026qn claim 39's interpolation bounds
          ord a_n >= -(2^floor(log2 n) - 1) ([P] for N = 7, 9) and Lambda = sum_m bbar^(2m) sum_n a_n U_n(H_2m) (claims 37-38, bbar a unit),
          every term of Lambda has order >= ord sigma5 - 1: the 2-adic Stieltjes property implies R2 at N = 7 and N = 9.
          (Scratch: the same monomial test passes at N = 13, 104 pairs.)
 (113) [D] Status.  R2 at N = 7, 9 is reduced to the single conjecture o026qr claim 12 (2-adic Stieltjes property of Box points).  At N >= 11
          the piece side holds (N = 11, 13 checked symbolically); the remaining input is claim 39's bound on the interpolation coefficients a_n,
          which is proved only for N = 7, 9 and can fail (N = 15, m = 14).  The prize is not proved.
 (114) [P] Recurrence in n.  For any symmetric polynomial H of the centred points and n >= N,
              U_n(H) = sum_(j=2..N) e_j U_(n-j)(H),   U_0 = 0,
          because U_n(H) = sum_i (w_i^n + P_n) d_i H and both w_i^n (F(w_i) = 0) and P_n (Newton, char 2, e1 = 0) obey x_n = sum_j e_j x_(n-j);
          U_0 = (1 + P_0) D_1 = (1 + N) D_1 = 0.  In the continuant parametrisation (111) every monomial of e_(2i) is a product of i of the g's
          and every monomial of e_(2i+1) is e3 times i - 1 of them, so multiplying by e_j raises the value
          v = 3(a - 2) + (b1 - 1) + (b2 - 1) + sum_(i>=3) b_i of claim 112 by at least i resp. i + 2.  Hence the law
              L(n) = (n - 3)/2 (n odd),  n/2 (n even)
          propagates: if every monomial of U_n(H) is divisible by e3^2 g1 g2 with value >= L(n) for 1 <= n <= N - 1, the same holds for all n
          (j even: j/2 + L(n - j) = L(n); j odd: (j + 3)/2 + L(n - j) >= L(n)).
 (115) [P] No interpolation.  The weights are z_j = Z(w_j) with the Hensel series Z(w) = sum c_n w^n, convergent for ord w >= 2 pi-ticks,
          ord c_n >= -(2^floor(log2 n) - 1) for every n (o026qn claim 39, [P]).  Since D_1 P(w + t) = 0 and U_n(e1) = P_n + N P_n = 0,
              Lambda = sum_m bbar^(2m) sum_(n>=1) c_n U_n(H_2m)
          with U_n for all n (no a_m, no polynomial interpolation).  A term has pi-order >= ord sigma5 - (2^floor(log2 n) - 1) + 2 L(n), and
          2 L(n) >= 2^floor(log2 n) - 2 for every n >= 1 (n odd >= 3 is not a power of 2), so every term is >= ord sigma5 - 1.
 (116) [P] (exact computer algebra) Base windows: for N = 7, 9, 11 and every piece H_2m, every monomial of U_n(H_2m), 1 <= n <= N - 1, is
          divisible by e3^2 g1 g2 with value >= L(n); the minimum over pieces is exactly (n - 3)/2 for odd n (the top piece, claim 107) and
          >= n/2 for even n (3 at n = 4).  The recurrence (114) is asserted to n = 16, 12, 10.  Scratch: N = 13 base window passes as well.
          Hence the 2-adic Stieltjes property (o026qr claim 12) implies R2 at N = 7, 9, 11 (and 13), with no interpolation bound.
 (117) [D] Status.  For every odd N, R2 follows from the Stieltjes property together with one finite statement, the base window
          v(U_n(H_2m)) >= L(n) for n < N and all Taylor pieces of P = e_N^2 Q at that N; it is checked exactly for N <= 13, and the minimum
          is always the top piece's law, so a general proof needs the lower pieces' values only up to n = N - 1.  The prize is not proved.
 (118) [P] The Taylor expansion in closed form.  With eta = w + t (e1(w) = 0, N odd), e_N(eta) = F(t) = prod (t + w_i), e_(N-1)(eta) = F'(t),
          e1(eta) = t, e2(eta) = e2 + c t^2, e3(eta) = e3 + t e2 + c t^3, c = C(N,2) = C(N,3) = [N = 3 mod 4] mod 2, and t F'(t) = t^N B(s),
          F(t) = t^(N-1) (t B(s) + A(s)), s = t^-2 (A, B the odd and even parts of claim 94):
              P(w + t) = t^(2N-2) A(s) [e3 B(s) + (e2 + c t^2) A(s)] = t^(2N-2) B(s)^2 [e3 rho(s) + e2 rho(s)^2] + c t^(2N) A(s)^2,
          all the t-terms of e1 e3 F'^2 + (e3 + e1 e2) F' F + e2 F^2 cancelling in pairs.  So H_(2(N-1-j)) = [s^j] of the bracket, and the
          top pieces are H_(2N-4) = (1 + c) e3^2, H_(2N-6) = e3 e5.  Checked against claim 110's pieces for N = 7, 9, 11, 13.
 (119) [P] All n at once.  D_y := sum_n y^n U_n is the derivation with weight 1/(1 + w y) + S(y), S(y) = sum_n P_n y^n = 1/(1 + y rho(y^2))
          (P_0 = N = 1).  From D_y log f(z) = z^2 y (rho(y^2) + rho(z^2)) / ((z + y)(1 + z rho(z^2))(1 + y rho(y^2))), splitting even and odd
          parts in z: with v = y^2 and Delta = (rho(v) + rho(s))/(v + s),
              D_y e3 = rho(v)/(y (1 + y rho(v))),   D_y e2 = rho(v)/(1 + y rho(v)),   D_y rho(s) = s y (1 + y rho(s)) Delta/(1 + y rho(v)),
          and since U_n kills squares,
              sum_n y^n sum_m t^(2m) U_n(H_2m) = t^(2N-2) B(s)^2 (1 + y rho(s)) T(v, s) / (y (1 + y rho(v))),
              T(v, s) = rho(v) rho(s) + e3 v s (rho(v) + rho(s))/(v + s).
          Checked coefficientwise (all pieces, n <= 10, 12, 10) at N = 7, 9, 11, and at N = 13 in scratch.
 (120) [P] Kernel factorization.  Write rho = e3 s/psi(s), psi = 1 + g1 s/(1 + g2 s/(1 + ...)), 1 + psi = g1 s V, V = 1/(1 + g2 s X), X the
          tail from g3.  Then
              T(v, s) = e3^2 g1 g2 v^2 s^2 V(v) V(s) / (psi(v) psi(s)) * (s X(s) + v X(v))/(s + v) = sigma5 v^2 s^2 Omega(v, s),
          and the v^a s^b coefficient of Omega is a polynomial in the g's, homogeneous of degree a + b.  Checked for a, b <= 6 at N = 7, 9, 11
          (every monomial of [v^a s^b] T is e3^2 g1 g2 times a g-monomial of degree (a - 2) + (b - 2)).
 (121) [P] The base window for every N, with room for the lower pieces.  Grade e3 by 3, each g by 1, s and v by -1, y by -1/2.  Then
          B(s)^2, V, 1/psi, Omega, (1 + y rho(s)) and 1/(1 + y rho(v)) have weight >= 0 (y rho has weight 3/2), so by (119)-(120) the coefficient
          of y^n s^j is sigma5 times a polynomial of weight >= n/2 + j - 7/2, and it vanishes for n <= 2.  Hence, for every odd N, every piece
          H_2m (j = N - 1 - m >= 2) and every n >= 1, every monomial of U_n(H_2m) is divisible by e3^2 g1 g2 with value
              v >= ceil((n - 3)/2) + (j - 2),
          the top piece (j = 2) carrying the law of claim 107 and each lower piece j - 2 more.  With claim 115 (2 ceil((n - 3)/2) >=
          2^floor(log2 n) - 2 for all n): the 2-adic Stieltjes property (o026qr claim 12) implies R2 for every odd N (given o026qn claims 35,
          37, 39 and the S-fraction of rho existing), with no base-window computation and no interpolation bound.
 (122) [D] On the Stieltjes property itself (o026qr claim 15's tropical gluing).  The g_i are ratios of committee sums sigma_(2k+1)
          and twisted sums tau_(2k+1) (o026qr claim 13), g_(2k) = sigma_(2k+3) tau_(2k-1)/(sigma_(2k+1) tau_(2k+1)), so integrality needs the
          exact orders of the denominators, not lower bounds; the tropical convolution gives lower bounds (exact on 175 of 180), and strong
          convexity of the sigma-profile controls only the rungs g_(2k) g_(2k+1) (o026qn claim 43), not each g.  A gluing proof needs the
          tau-profile and the exactness of both convolutions.  The prize is not proved.
 (123) [P] The Stieltjes property as a convexity of one interleaved profile.  With s_k = ord sigma_(2k+1), t_k = ord tau_(2k+1)
          (o026qr claim 13; s_0 = t_0 = 0) and the interleaved sequence u = (s_0, t_0, s_1, t_1, ...), Delta_i = u_i - u_(i-1):
              ord g_i = Delta_(i+2) - Delta_i      (g_(2k-1) = tau_(2k+1) sigma_(2k-1) / (sigma_(2k+1) tau_(2k-1)), g_(2k) = sigma_(2k+3) tau_(2k-1) / (sigma_(2k+1) tau_(2k+1))).
          So o026qr claim 12 says exactly that the odd-step increments t_k - s_k and the even-step increments s_(k+1) - t_k each increase by
          >= 1 at every step; the sigma-profile's own convexity is the sum of two consecutive conditions (the rungs of o026qn claim 43).
          Checked against the Hankel orders (claim 116's routine) on 12 sets, N = 7, 9.
 (124) [T] The top-split gluing of sigma (o026qr claim 15) per committee size, N = 7: the actual order is never below the tropical value
          min_j [ord sigma_j(K0) + ord sigma_(m-j)(K1) + j (m - j) d], exceeds it by exactly 1 when it exceeds it at all, and the excess occurs
          only with a unique minimising j; two-way ties are always exact (40 sets here: 115 exact single, 2 exact ties, 3 excess 1; scratch
          450 committee sizes m = 3, 5, 7 on 150 sets: 415 / 18 / 17).  So the deviation is not a parity cancellation between different j: it sits inside one inner
          sum S_j = sum_(B0, B1) V(B0) V(B1) prod_cross (delta + eps_a + eps_b).  Expanding the cross product to first order in eps/delta
          (half sums weighted by e1) does not detect it (scratch: identical verdicts on 222 inner sums), so the exact gluing is the full
          bilinear pairing of the halves' e_i-weighted committee sums through prod_(b in B1) F_(B0)(delta + eps_b), not a min-plus law;
          the tau-profile glues through the same hierarchy (e_(m-1)(B) = sum_i e_i(B0) e_(m-1-i)(B1)).
 (125) [C] Minimal hypothesis left by the gluing route: the excess law of (124) (excess in {0, 1}, 1 only at a unique minimiser) for both
          the sigma- and the tau-profile, together with an interleaving of their minimisers, would give the increments of (123); neither is
          proved.  The prize is not proved.
 (126) [T] Minimisers of the two profiles at the top split.  Per committee size m (N = 7), the inner sums S_j = sum_(|B0| = j) V(B) and
          T_j = sum_(|B0| = j) V(B) e_(m-1)(B) (centred points) have their minimal order at the same j, or tau's minimiser sits two steps toward
          the even-sized half (j + 2 when |K0| is even, j - 2 when odd); never at adjacent j.  Here 40 sets: 111 same j, 4 shifted by 2, 5 with
          a tie; scratch 120 sets: 338 same, 10 shifted, 12 ties, none adjacent.
 (127) [P] The m = 3, j = 1 inner sum by hand.  With |K0| odd and |K1| even, x -> (x + w_b)(x + w_c) = x^2 + (w_b + w_c) x + w_b w_c is
          additive up to a constant in characteristic 2, so summing over the odd set K0 collapses it to its sum w0 = sum_(K0) w:
              S_1 = sum_(a in K0, b<c in K1) V(a, b, c) = sum_(b<c in K1) V(w0, w_b, w_c) = Q(c1) + s2 eta^2 + s2^2 eta,
          for any reference c1 in K1, with eta = w0 + c1 of order exactly d (the top chord), s2 = sigma_2(K1) = sum_(K1) w = e1(K1 - c1), and
          Q(c1) = sum_(b<c) V(c1, w_b, w_c) = (e3 + e1 e2)(K1 - c1).  The tropical term of (124) is s2 eta^2 (order ord s2 + 2d exactly), the
          term s2^2 eta is deeper (ord s2 >= 2d), and the second-order cross term of the expansion is Q(c1): the odd half K0 folded onto the
          reference of K1.  So S_1 is deeper than tropical exactly when ord Q(c1) = ord s2 + 2d (an F2 tie), and shallower exactly when
          ord Q(c1) < ord s2 + 2d.
 (128) [T] The tie law at m = 3: ord Q(c1) >= ord s2 + 2d always, with equality iff S_1 is deeper than the tropical value (here 120
          (set, half) cases: 100 exact, 20 excess; scratch 300 sets: 35 of 35 excess cases at equality, 166 exact cases strictly above,
          99 with Q = 0; the inner sum S_1 is deeper by 1 in 33 and by 3 in 2, while sigma_3 itself is deeper by exactly 1, claim 124).
          By (127) the law is a single-cluster statement: for an even cluster K1 and the parent chord d,
              ord (e3 + e1 e2)(K1 - c1) >= ord e1(K1) + 2d,  equality iff one-tick excess,
          and since ord e1 e2 >= ord e1 + 4d it reduces to ord e3(K1 - c1) vs ord e1(K1) + 2d.
 (129) [D] Status.  The general (m, j) comparison of the zeroth- and second-order cross terms, the tau-profile's second-order term, and
          the induction up the tree (step >= 2d_parent from the halves' laws, then (123)'s increments) are not done; (127) shows the
          mechanism at m = 3 is a fold of one odd half onto the other half's reference, with the comparison reduced to one cluster.
          The prize is not proved.
 (130) [P] The single-cluster quantity.  For an even cluster K (top chord delta, u-order) put x = w - c (c a point of K), P1 = sum x
          (= sum_K w, translation invariant) and Q(K) = P3(x) + P1(x)^3 = (e3 + e1 e2)(x) (char-2 Newton); claim 128's inequality is
          ord Q(K) >= ord P1(K) + 2d for the parent chord d, and since delta >= 2d it follows from the single-cluster law
              ord Q(K) >= ord P1(K) + delta.
          Recentring (n even): sum (y + c)^3 = P3(y) + c P1(y)^2 + c^2 P1(y).  At an odd|odd top node (halves K', K'', c the chord between
          their references, ord c = delta): P1(K) = c + (terms >= 2 delta), so ord P1 = delta exactly, and
              Q(K) = P3(x') + P3(y'') + c^2 P1(x') + c P1(x')^2 + (P1(x') + P1(y''))^3,
          every term of order >= 4 delta: ord Q - ord P1 >= 3 delta.
 (131) [P] At an even|even top node, with references a0 in K', b0 in K'', c = a0 + b0 (order delta), P1', P1'' the halves' sums
          (order >= 2 delta) and P1 = P1' + P1'':
              Q(K) = Q(K') + Q(K'') + P1'' (P1' + c)(P1 + c),
          the cross term of order exactly ord P1'' + 2 delta.  By induction down the tree (base |K| = 2: Q = 0; halves' own chords >= 2 delta)
          ord Q(K) >= min(ord P1', ord P1'') + 2 delta, so the single-cluster law holds at the node as soon as
              k := ord(P1' + P1'') - min(ord P1', ord P1'') <= delta,
          i.e. the two even halves' sums cancel at most one chord deep.  With k = delta and no compensation the law is an equality: the
          fold-critical case of claim 128.
 (132) [T] The cancellation bound k <= delta holds at every even|even top node tested (900 seeded clusters of 4, 6, 8 points here: 453
          even|even, 180 at equality ord Q = ord P1 + delta; scratch 3,000 clusters: 1,437 even|even nodes, 505 at equality), and odd|odd
          nodes are always strict (447 here, 1,563 scratch).  It is the only unproved input of the single-cluster law; by claim 87
          ord sum_X Box_(1+4j) is the least c with an odd count #{b in X : C(2 j_b + c, 2c) odd}, so k <= delta is a Lucas-digit statement
          about the two halves' class sets.  It fails for generic points (any two even sums can cancel arbitrarily deep), so it is where the
          Box structure enters.
 (133) [D] Status.  m = 3: the excess law of claim 128 is proved modulo (132).  Not done: m = 5 (the cross expansion's second-order
          term is no longer an additive collapse), the tau-profile, and the induction step >= 2 d_parent towards claim 123.
          The prize is not proved.
 (134) [P] One even sum is a multiplicity.  For an even class set X and g_X(x) = sum_(j in X) x^j over F2,
              ord_u sum_(j in X) Box_(1+4j)(u) = mult_(x=1) g_X(x).
          Proof: Box_(2s+1) = (x^(s+1) + x^-s)/epsilon (x = 1 + epsilon, u = epsilon^2/x), so with s = 2j and g(x^2) = g(x)^2,
          sum_X Box = (x G^2 + Ghat^2)/epsilon, G = g_X(x), Ghat = g_X(1/x), and x G^2 + Ghat^2 = (G + Ghat)^2 + epsilon G^2: an even-order
          square plus an odd-order term, which cannot cancel.  Since the left side lies in F2[[u]] (even epsilon-order), the odd term
          epsilon G^2 is the smaller, so the epsilon-order is 2 mult_(x=1) g_X, i.e. the u-order is mult_(x=1) g_X.  (Checked on 1,500 sets.)
 (135) [P] The cancellation lemma (claim 132), proved.  At a cluster node at bit b (delta = 2^b), K' = {j = r mod 2^(b+1)} and
          K'' = {j = r + 2^b mod 2^(b+1)}, so g' = x^r A(x^(2^(b+1))), g'' = x^(r + 2^b) B(x^(2^(b+1))) with A(1) = B(1) = 0 and, since
          x^(2^(b+1)) - 1 = (x - 1)^(2^(b+1)) over F2, mu' = 2^(b+1) alpha, mu'' = 2^(b+1) beta (alpha, beta the multiplicities of A, B).
          With t = x^(2^b) = 1 + eta: A(t^2) + t B(t^2) = [A + B](1 + eta^2) + eta B(1 + eta^2), even plus odd in eta, so
              mu(K) = 2^b min(2 mu(A + B), 1 + 2 beta).
          If alpha != beta there is no cancellation (k = 0); if alpha = beta then k = 0 when mu(A + B) = alpha and k = delta exactly when
          mu(A + B) > alpha.  So k is 0 or delta, never more: the two even halves' sums cancel by at most one chord.  At an odd|odd node
          (A(1) = B(1) = 1) the same computation gives mu(K) = delta, as used in claim 130.
 (136) [P] Consequences.  The single-cluster law ord Q(K) >= ord P1(K) + delta (claims 130-131) holds for every even cluster of chiral
          Box points, by induction down the cluster's tree; equality needs k = delta at the top node.  Hence, with claim 127: at m = 3,
          the inner sum S_1 is never shallower than its tropical value, and it is deeper exactly at the F2 tie ord Q(c1) = ord s2 + 2d
          (the fold-critical case); claim 128 is [P].
 (137) [D] Status.  The m = 3 rung of the gluing is closed.  Open: m >= 5 (degree-4 maps), the tau-profile, and the induction
          towards the interleaved-profile increments of claim 123 (o026qr claim 12 remains [C]).  The prize is not proved.
 (138) [P] The m = 5, j = 1 inner sum.  With K' odd (|K'| = n'), w0 = sum_(K') w, a reference c'' in K'', relative coordinates x = w - c''
          and eta = w0 + c'' (order exactly d): for |B| = 4, sum_(a in K') F_B(w_a) = sum_i e_(4-i)(B) p_i(K') with p4 = p1^4, p2 = p1^2,
          so it equals F_B(w0) + e1(B) (p3 + p1^3)(K') = F_B(w0) + e1(B) sigma3(K') (the odd-cluster invariant), and F_B(w0) = sum_i eta^i
          e_(4-i)(B).  Hence, with the weighted committee sums W_(m,k)(X) = sum_(|B| = m) V(B) e_k(B) (relative coordinates),
              S_1 = sum_(i=0..4) eta^i W_(4,4-i)(K'') + sigma3(K') W_(4,1)(K''),
          the m = 5 analogue of claim 127 (there S_1 = sum_(i<=2) eta^i W_(2,2-i), W_(2,2) = Q, W_(2,1) = sigma2^2).  Checked exactly on
          the seeded sets; the inner sum is never below its tropical value eta^4 W_(4,0) and is deeper exactly when K'' is fold-critical
          (its top chord is 2d and ord W_(4,2) = ord W_(4,0) + 2d): 3 such cases of 38, all excess, no other excess.
 (139) [T] The weighted single-cluster law.  For a cluster K (top chord delta, relative coordinates, m = |K| mod 2) and any monomial
          e_lambda = prod e_(lambda_i):
              ord sum_(|B| = m) V(B) e_lambda(B) >= ord sum_(|B| = m) V(B) + |lambda| delta / 2,
          with equality only for lambda = (2).  Checked for |lambda| <= 3 on 40 seeded clusters here; scratch: single e_k for m <= 6 on 150
          clusters and all |lambda| <= 4 on 80.  For m = 2 and lambda = (2) this is the single-cluster law of claims 130-136, proved.
 (140) [P given (139)] The gluing for every m and j.  prod_(a in B0, b in B1) (eta + x_a + x_b) is homogeneous of degree j (m - j) and
          symmetric in each block, so S_j = sum c_(lambda, lambda') eta^(j(m-j) - |lambda| - |lambda'|) W_lambda(K0) W_lambda'(K1) with the
          lambda = lambda' = empty term eta^(j(m-j)) sigma_j(K0) sigma_(m-j)(K1) of coefficient 1.  With the halves' chords >= 2d, (139) makes
          every term at least the tropical value, with equality only for lambda, lambda' in {empty, (2)} on a half whose chord is exactly 2d
          and whose W_(2) gap is exactly that chord: the inner sums are never shallower than tropical, and an excess needs a fold-critical
          e2-weight on one half.  So the m = 3 and m = 5 laws are one statement, "weighted step >= |lambda| chord / 2, equality only at e2".
 (141) [D] Status.  The remaining single-cluster input is the weighted law (139) for m >= 3; it is self-similar (a cluster's weighted sums
          glue from its halves' by (140)), so the induction up the tree needs only the analogue of the cancellation lemma (claim 135) for
          the glued unweighted sums.  Claim 123's increments and the tau-profile are not done.  The prize is not proved.
 (142) [P] The chord in even/odd form.  With x = 1 + eps and eps y_j = x^(2j+1) + x^(-2j) (claim 134), for classes a, b and s = a + b,
              y_a + y_b = (x^a + x^b)^2 (1 + kappa_ab),     kappa_ab = (1 + x^s)^2 / (eps x^(2s)),
          since x^(2s+1) + 1 = (1 + x^s)^2 + eps x^(2s).  The first factor is an even square (the difference class, of eps-order
          2^(v2(a - b) + 1)); kappa is eps^-1 times a square (the sum class), of odd eps-order 2^(v2(s) + 1) - 1.  So
              V(B) = Vand(x^(j_B))^2 prod_(a<b in B) (1 + kappa_ab).
 (143) [P] Every committee sum's order is a root multiplicity.  Expanding prod (1 + kappa) over subsets S of the pairs, terms with |S|
          even are squares and terms with |S| odd are eps^-1 times squares, so sigma_m(K) = E_m^2 + eps^-1 O_m^2 with
              E_m(K) = sum_(|B| = m) Vand(x^(j_B)) sum_(S even) eps^(-|S|/2) prod_(a<b in S) (1 + x^-(j_a + j_b)).
          An even eps-order and an odd one cannot cancel, and sigma_m lies in F2[[u]] (even eps-order), so ord_u sigma_m(K) = ord_eps E_m(K)
          = mult_(x=1)(eps^M x^L E_m) - M (M = floor(C(m,2)/2)): the order of sigma_m is the multiplicity of x = 1 in an explicit Laurent
          polynomial built from the class set alone.  For m = 2 this is claim 134.  Checked on 108 committee sums (m <= 4) here and
          518 (m <= 5) in scratch.  The pure part (S empty) is the Vandermonde committee sum of the monomials x^j; the S-terms are the
          sum-class corrections that the ablations of claim 101 and the o026qr note showed to be essential.
 (144) [T] The top-split excess.  The actual order of sigma_m(K) exceeds the tropical value of o026qr claim 15 by 0 or by exactly 2d - 1
          (d = the top chord, u-order), and only at a unique minimiser; ties are exact.  Here 180 committee sizes on 60 sets with d = 1, 2, 4:
          excess 1 (d = 1) 4 times, 3 (d = 2) twice, 7 (d = 4) once; scratch 374 with d up to 16 (excess 3, 7, 15 at d = 2, 4, 8).  So the
          "one tick" of claims 124-129 is the d = 1 case of a 2d - 1 law: the run of binary ones of the cherry tie (o026qn claim 29),
          not a single tick.  For m = 2 (sums) the dichotomy is (0, d) instead (claim 135).
 (145) [D] Status.  (143) turns the profile into root multiplicities, but the gluing step, i.e. why the multiplicity of E_m(K0 + K1)
          is the tropical minimum or exactly 2d - 1 above it, is not proved; nor are the tau-profile's analogue and the induction to
          claim 123's increments.  o026qr claim 12 remains [C].  The prize is not proved.
 (146) [P] The lead pair at a fold-critical node (m = 3, j = 1).  With K1 = K1' + K1'' even|even at its top node (chord c, order 2d at the
          critical scale), claims 127 and 131 give S_1 = Q' + Q'' + P1''(P1' + c)(P1 + c) + s2 eta^2 + s2^2 eta, s2 = P1' + P1''.  Writing
          every even Box sum as in claim 134's proof, sum_X Box = G_X^2 + H_X^2/eps (G_X = g_X(x), H_X = G_X + g_X(1/x)), the lead pair
          L = P1'' c^2 + s2 eta^2 is G''^2 C^2 + ... and, since L lies in F2[[u]], ord_u L = ord_eps R with
              R = G'' C + S Theta,  S = G' + G'',  C = G_c^2 + H_c^2/eps,  Theta = G_eta^2 + H_eta^2/eps,
          the eta = w0 + c1 being the even sum over K0 + {c1} (the fold vector).  The tie of claims 127-128 is the F2 cancellation 1 + 1 = 0
          of the leading coefficients of G'' G_c^2 and S G_eta^2.  For classes with no common low bits below the top bit (r = 0):
          ord_eps G_eta = d exactly (an odd number of even exponents plus one odd exponent of t = x^(2^b): multiplicity 1 in t) and
          ord_eps H_eta = 2d exactly (H_eta = sum D_m(t + 1/t), one odd m, the rest even: order 2 in t - 1).
 (147) [T] At every excess (30 seeded fold-critical cases here, d = 1 and 2, r = 0): L alone carries the final order (all other terms of
          S_1 are deeper), and inside R the final order sits in S H_eta^2/eps alone (the even parts G'' G_c^2 + S G_eta^2 cancel at least 2
          further and G'' H_c^2/eps is deeper), so the excess is 2 ord H_eta - 1 - 2d = 2d - 1: after the even (difference-class) parts tie
          and cancel, the odd (sum-class) part of the fold vector takes over, one eps^-1 step at twice the fold order.  This is lead (2) of
          the brief, located in the fold vector eta rather than in sigma itself.
 (148) [P] Lead (2) as stated for sigma is false: by claim 143 ord sigma_m = 2 ord E always (sigma_m = E^2 + eps^-1 O^2 with the odd part
          strictly deeper), so the excess lives inside E; the eps^-1 step of (147) is the odd part of one factor (eta), not O of sigma.
 (149) [D] The tau mirror (o026qn claim 50): tau's inner sums are exact and tau's only excess is one tick at a two-way tie in j, while sigma's
          ties are exact and its excess is 2d - 1 inside a unique minimiser.  In the dictionary H_k^(0) = sigma_(2k+1), H_k^(1) = tau_(2k+1)
          these move the interleaved profile of claim 123 in opposite slots (sigma's excess raises Delta at even positions, tau's at odd
          ones); whether they always compensate in Delta_(i+2) - Delta_i >= 1 is the open step.  Not proved: (147) in general (r != 0, m >= 5)
          and the mirror statement.  The prize is not proved.
 (150) [P] The half-fold root.  By claim 134's split every even Box sum is a square in F2((eps^(1/2))):
              sum_X Box = G_X^2 + H_X^2/eps = Z_X^2,   Z_X = G_X + H_X eps^(-1/2)   (G_X = g_X(x), H_X = G_X + g_X(1/x)),
          and taking the square root is one fold back (Frobenius).  The lead pair of claims 146-147 is L = P1'' c^2 + s2 eta^2 = Z_L^2 with
              Z_L = Z'' Z_c^2 + Z_S Z_eta^2 = R + eps^(-1/2) (H'' C + H_S Theta),   R = G'' C + S Theta,
          so ord_u L = ord_eps Z_L, carried by the integer-order part R.  In these terms (146)-(147) say: the even parts G'' G_c^2 and
          S G_eta^2 of R tie (F2: 1 + 1) and the term S H_eta^2/eps, i.e. the half-fold component of Z_eta squared, takes over; at r = 0
          ord G_eta = d and ord H_eta = 2d, so Z_eta has its even part at d and its half-fold part at 2d - 1/2, and the excess is 2d - 1.
 (151) [P] The shift identity (task 1).  For classes sharing low bits r (j = r + j0), G(r) = x^r G0 and H(r) = x^r g0 + x^-r g0hat, so
          ord H_eta(r) can drop below 2d (to d + 2^(v2(r)+1)) and claim 146's r = 0 count does not transfer to H_eta itself.  But the root
          of the lead pair transforms exactly as
              R(r) = x^-r Odd0 + x^r (x^(2r) + D_r^2/eps) Tie0,   D_r = x^r + x^-r,  Odd0 = (G''0 H_c0^2 + S0 H_eta0^2)/eps,  Tie0 = G''0 G_c0^2 + S0 G_eta0^2,
          with x^r (x^(2r) + D_r^2/eps) a unit (D_r^2/eps has positive order).  So the shift multiplies the carrier Odd0 by the unit x^-r and the
          tie by a unit: the order structure of the r = 0 lead pair is kept (the guess "a fixed unit and a shifted base point" is right for
          R, not for H_eta).  Checked as series identities on 20 shifted configurations.
 (152) [T] Shift invariance and m = 5.  A common class shift preserves every sigma_m and tau_m order (8 sets here; scratch 320 pairs,
          m = 1..7) and every top-split excess (scratch 359 committee sizes, excess 0, 3, 7, 15).  At m = 5, j = 1 (claim 138) the lead pair
          eta^4 W_(4,0) + eta^2 W_(4,2) carries the final order at every fold-critical excess (scratch 12 cases, d = 1, 2, excess 2d - 1), and
          replacing the fold vector eta by its even part G_eta^2 moves the order: the half-fold part of Z_eta carries it, as at m = 3.
 (153) [D] The induction step on Z, and what is left.  Statement to prove: at every top node, each inner sum's root Z_(S_j) is the sum of
          the tropical term and fold-vector terms, its even parts tie only at a fold-critical e2 configuration (claim 140), and after such a
          tie the half-fold part of one Z_eta takes over at relative order 2d - 1; with the tau mirror (o026qn claims 50-51: excess d at a
          two-way tie) this would give the sigma-excess (0, 2d - 1) and tau-excess (0, d) laws.  Left: the general-(m, j) form of (150), the
          r = 0 ordering facts of (147) by hand (that Tie0 is at least 2 deeper and G'' H_c^2/eps deeper than S H_eta^2/eps), the
          weighted law (139), and the step from these excess laws to claim 123's increments.  o026qr claim 12 remains [C].
          The prize is not proved.
 (154) [P] The general form of (150).  Frobenius is additive, so the square root of a Box value is linear in the points: with
          sqrt(y_j) = ((1 + eps^(1/2)) x^j + x^-j) eps^(-1/2) (x^(1/2) = 1 + eps^(1/2)), every chord is a square,
              y_a + y_b = Z_ab^2,   Z_ab = sqrt(y_a) + sqrt(y_b) = (x^a + x^b)(1 + (1 + x^s)/(x^s eps^(1/2))),   s = a + b,
          which is claim 142 with kappa_ab = ((1 + x^s)/(x^s eps^(1/2)))^2.  Hence for every m and every weight,
              sigma_m(K) = Z_sigma^2,   Z_sigma = sum_(|B| = m) prod_(a<b in B) Z_ab = sigma_m evaluated at the points sqrt(y_j),
          and likewise sum V(B) e_lambda(B) = (sum V(sqrt y_B) e_lambda(sqrt y_B))^2.  The integer-eps part of Z_sigma is claim 143's E_m and
          the half-integer part is eps^(-1/2) O_m.  Checked as series identities in eps^(1/2) on 21 nonzero committee sums (m <= 5; the
          rest vanish identically and agree to working precision).
 (155) [P] The cross factor at the top node (task 1).  Split K = A + K1 at the top bit with |A| odd, w0 = sum_A y, and take committees with
          one point a in A and the rest B1 in K1 (j = 1).  Summing the cross factor over a gives power sums of A, and in characteristic 2
          p_(2i) = p_i^2 while p_3(A) = w0^3 + sigma_3(A) (Newton; sigma_3(A) = e1 e2 + e3 of A for |A| odd), so
              sum_(a in A) prod_(b in B1) (y_a + y_b) = sum_k e_(|B1|-k)(B1) p_k(A).
          For m = 3 (|B1| = 2) only p_0, p_1, p_2 enter and the cross factor factors through the fold vector exactly:
              sum_a V(a, b, c) = V(b, c)(w0 + y_b)(w0 + y_c),   i.e.   Z = Z_bc (Z_eta + Z_(c1 b))(Z_eta + Z_(c1 c)),
          because Z_(A + {b}) = sqrt(w0 + y_b) = Z_eta + Z_(c1 b) (eta = w0 + y_(c1), c1 in K1).  For m = 5 (|B1| = 4) it fails, and only by the
          p_3 defect:
              S_1 = sum_k eta^k W_(4,4-k) + sigma_3(A) W_(4,1),   W_(4,i) = sum_(|B| = 4) V(x_B) e_i(x_B),  x_b = y_b + y_(c1),
          so  Z_(S_1) = sum_B Z(B) [prod_(b in B) (Z_eta + Z_(c1 b)) + Z_(sigma_3(A)) e_1(Z_(c1 B))].  The defect is invariant (it does not see c1),
          vanishes when |A| = 1, and for general m the defects are p_k(A) + w0^k for odd k >= 3 (the even k reduce to these by squaring).
          Identities checked exactly in F2[u] on 308 (m = 3) and 194 (m = 5) split committee sets at N = 7, 9.
 (156) [P] The r = 0 ordering facts of claim 147 (task 2).  Put t = x^d, so t + 1 = eps^d and eps-orders are d times (t + 1)-orders.  At
          r = 0, K0 = d (even classes, an odd number of them), K1' = d (1 mod 4), K1'' = d (3 mod 4), and fold-criticality is
          ord S = ord G'' + 2 with ord G'' = 4 beta (in t + 1).  Since t^m = t (t^((m-1)/2))^2 with (m - 1)/2 even for m = 1 mod 4 and odd
          for m = 3 mod 4, G' = t A(t^2)^2 and G'' = t (t B(t^2))^2, and
              Tie0 = G'' G_c^2 + S G_eta^2 = t [t B(t^2)(G_c + G_eta) + A(t^2) G_eta]^2,
          so Tie0 has even (t + 1)-order.  trop = ord S + 2 ord G_eta = 4 beta + 4 is even as well, and the two terms have equal order with
          leading coefficient 1 each (claim 146's 1 + 1 = 0), so ord Tie0 >= trop + 2, i.e. at least 2d deeper in eps.  H_eta = sum D_m
          (D_m = t^m + t^-m, ord 2^(v2(m)+1)) has one odd m, so ord H_eta = 2 and the carrier S H_eta^2/eps sits at eps-order
          trop + 2d - 1 exactly.  H_c = D_ma + D_mb = (t^ma + t^mb)(1 + t^-(ma+mb)) with ma - mb = 2 and ma + mb = 0 mod 4, so ord H_c >= 6 and
          G'' H_c^2/eps lies at least 6d below the carrier.  Hence ord R = trop + 2d - 1: the excess is exactly 2d - 1.  The rest of S_1
          (claim 146) is deeper: P1'' c (P1' + P1) by >= 2d (ord P1'' >= 4d), P1'' P1' P1 further, s2^2 eta by >= 5d; Q', Q'' vanish when the
          halves of K1 have two points (all of N = 7).  Every factor here is an even Box sum whose order is a multiplicity of g_X (claim
          134), unchanged by g_X -> x^r g_X, and (151) moves the carrier and the tie by units, so the same count holds for every common
          shift r.  The fold-critical case of the m = 3, j = 1 sigma-excess law (excess exactly 2d - 1) is therefore [P]
          for every r when K1's halves have two points.  Caveat: for larger halves the bound Q' >= P1' + 6d is needed; it follows from the same
          recursion except when K1' is itself fold-critical with delta' = 4d, which is not done.  Checked: 24 seeded fold-critical cases
          (d = 1, 2), each assertion of the count above separately.
 (157) [T] and [D] m = 5 (task 3).  Since (155) does not factor through Z_eta at m = 5, the m = 3 argument does not transfer verbatim.
          [P] part: ord sigma_3(A) >= 6d (three chords inside one half, each >= 2d) and ord eta = d, so with claim 139's lambda = (1) case
          (ord W_(4,1) > ord W_(4,0) + delta/2) the defect lies more than 3d below trop = ord eta^4 W_(4,0); claim 139 is [T], so this is [T]
          overall.  [T]: at N = 7 every m = 5 fold-critical excess has |A| = 1 (defect identically 0; 8 here, scratch 60), and at N = 9 the
          defect is nonzero and lies >= 4d + 1 below ord S_1 (4 here, scratch 58 at d = 1, 2).  So at the horizon the m = 5 cross factor
          is the m = 3 one, and the m = 5 carrier reduces to the lead pair eta^4 W_(4,0) + eta^2 W_(4,2) plus the odd terms eta^3 W_(4,1),
          eta W_(4,3), W_(4,4).  Not done: the (156) count for that lead pair (the tie of the even parts of Z_eta^2 Z_W0 and Z_W2), the bounds
          on the odd terms, which need claim 139, and the induction to claim 123's increments.  o026qr claim 12 remains [C].
          The prize is not proved.
 (158) [P] sigma_3 and tau_3 are root multiplicities.  For n odd, summing (a + b)(a + c)(b + c) over triples gives sigma_3 = P3 + P1^3
          (P_k the power sums; for n even every y_i^2 y_j occurs n - 2 times, so sigma_3 = 0), and Cauchy-Binet (sigma_m^2 = det[P_(i+k)],
          o026qn claim 52) gives sigma_5 = P5^2 + P3 P7 + P1 P3^3 + P1^2 P3 P5 + P1^3 P7 + P1^5 P5 + P1^7 P3 + P1^10 for n odd and 0 for n even.
          By (154) sigma_m(y) = sigma_m(v)^2 at the half-fold points v_j = x^j + D_j eps^(-1/2), D_j = x^j + x^-j, and the integer-eps part of a
          power sum is P_k^int = sum_(i even) C(k, i) eps^(-i/2) sum_j x^((k-i)j) D_j^i.  For sigma_3 this collapses (eps + 1 = x) to
              ord_u sigma_3(K) = mult_(x=1) M3 - 1,   M3 = x (g(x^3) + g(x)^3) + ghat(x) (1 + g(x) ghat(x)),
          and for the centred tau_3 = P5 + P1^5 (o026qn claim 51: tau_3 = P5 on centred sets) to
              ord_u tau_3(K) = mult_(x=1) Mtau - 2,   Mtau = x^2 (g(x^5) + g(x)^5) + ghat(x^3) + g(x) ghat(x)^4,
          with g = g_K = sum_(j in K) x^j and ghat(x) = g(1/x): the m = 3 analogue of claim 134, one Laurent polynomial per set.  Checked by
          brute force on 60 sets (N = 3 to 9), and the two Hankel identities on n = 4 to 9.
 (159) [P] The m = 3 inner sum for every split and every r (task 1, closing the caveat of 156).  The same expansion applied to
          S_1 = sum_(a in K0, b<c in K1) V(a, b, c) = sum_b z_b^3 + (sum_b z_b)^3, z_b = w0 + y_b (claim 127; K0 odd, K1 even), gives
              ord_u S_1 = mult_(x=1)(eps C0 + C2) - 1,
              C0 = g0^2 g1 + g0 g1^2 + g1(x^3) + g1^3,   C2 = g1 H0^2 + g0 H1^2 + g1(x^3) + g1hat + g1 H1^2,   H = g + ghat.
          Shift: if every class is r + d m, then with C0, C2 of the unshifted classes, x^r (eps C0(r) + C2(r)) = C2 + (x^(4r+1) + 1) C0 exactly,
          and x^(4r+1) + 1 = eps times a unit, so r changes nothing (a cleaner form of 151).  At r = 0 put t = x^d, s = t^2, g0 = A(s) (A(1) = 1),
          g1 = t B(s) with beta = mult_s B >= 1.  Then C0 = s A B^2 + t [A^2 B + s B(s^3) + s B^3] and C2 = s A Psi^2 + t O2,
          Psi = B + s^-1 Bhat, O2 = B (A + Ahat)^2 + s B(s^3) + s^-1 Bhat + s B Psi^2.  With z = s + 1, mult_t(F(s) + t G(s)) =
          min(2 mult_z(F + G), 1 + 2 mult_z G) (claim 135's parity), and z-expansions (B(s^3) = w^beta b(w), w = z + z^2 + z^3;
          Bhat = z^beta (1 + z)^-beta b(z/(1 + z)); the two b-series agree to z^2) give:
            m2 := mult_t C2 = 2 beta + 4 always: O2 = z^(beta+2) (1 + O(z)), since (1 + z)(1 + z + z^2)^beta + (1 + z)^-(beta+1) has
                  z-coefficient 0 and z^2-coefficient C(beta, 2) + C(beta + 2, 2) = 2 beta + 1 = 1, while B (A + Ahat)^2 >= beta + 4,
                  s B Psi^2 >= 3 beta + 2 and s A Psi^2 >= 2 beta + 2 >= beta + 3;
            m0 := mult_t C0 = 2 beta + 2 when beta is even or beta = 1, and >= 2 beta + 4 when beta is odd >= 3: the odd part
                  G0 = A^2 B + s B(s^3) + s B^3 is z^beta times a series with constant term 0 and z-coefficient beta + 1, and the even
                  part s A B^2 has exact order 2 beta.  Beta even: G0 has order beta + 1 < 2 beta, so m0 = min(2 beta + 2, 2 beta + 3).
                  Beta = 1: G0 >= 3 and s A B^2 has order 2, so m0 = 4.  Beta odd >= 3: G0 >= beta + 2 and 2 beta >= beta + 3.
          For d >= 2 the multiplicities 1 + d m0 and d m2 differ mod d, and for d = 1, 1 + m0 differs from m2 by at least 1, so
              ord_u S_1 = T (beta even or 1),   T + 2d - 1 (beta odd >= 3),   T = ord s2 + 2d = d (2 beta + 2).
          Beta odd >= 3 is exactly K1 even|even with chord 2d and fold-critical there (claim 135: mult_s B = min(2 mu(B' + B''), 1 + 2 mu(B''))),
          beta = 1 is K1 odd|odd at 2d, and beta even is everything else.  So the m = 3, j = 1 excess is 0 or exactly 2d - 1 for every
          split and every r, with no assumption on K1's subtree: the caveat of 156 is gone.  [T] The bound Q' >= P1' + 6d itself is false:
          when both halves of K1 are fold-critical at 4d, Q(K1') = P1' + 4d exactly, and the excess is still 2d - 1 (3 cases here, 13 of 13
          in scratch at N = 9), because the closed form sees K1 whole and claim 131's recursion is not needed.  Checked: the closed form on
          40 splits, the shift identity on 30, the t-count and the law on 390 splits (d = 1 to 8, r = 0 and r != 0).
 (160) [P] sigma_3 at every node (task 3).  At the top node of an odd cluster K (chord d, K0 the odd half), the terms with two points
          in K0 sum to s2^2 sigma_2(K0) + s2 sigma_2(K0)^2 = 0 and sigma_3(K1) = 0, so sigma_3(K) = sigma_3(K0) + S_1 exactly; the tropical
          value is min(ord sigma_3(K0), T) (the j = 0 and j = 2 terms vanish).  Strong induction on depth, with hypothesis
          "ord sigma_3(K) = 0 or -1 mod 2 delta_K": K0 has chord >= 2d, so ord sigma_3(K0) = 0 or -1 mod 4d.  If beta is even,
          T = 2d mod 4d; if beta = 1, T = 4d < 6d <= ord sigma_3(K0) (three chords >= 2d); if beta is odd >= 3, T + 2d - 1 = 2d - 1 mod 4d.
          So sigma_3(K0) never meets ord S_1 (no cancellation), never lies strictly between T and T + 2d - 1, and ord sigma_3(K) =
          min(ord sigma_3(K0), ord S_1), which is again 0 or -1 mod 2d.  Hence: sigma_3's top-split excess is 0 or exactly 2d - 1 at
          every node, 2d - 1 exactly when K1 is fold-critical at 2d and ord sigma_3(K0) > T (a unique minimiser), and a tie between j = 1
          and j = 3 is exact.  Unrolled, ord sigma_3(K) = min over the odd spine of the nodes' ord S_1.  Checked on 362 spine nodes of 150
          sets (N = 5 to 13; 23 with excess 2d - 1), and the splitting identities by brute force on 4 sets.
 (161) [T] and [D] m = 5 (task 2).  The m = 5, j = 1 fold-critical half is not claim 159's: it is K1 odd|odd at 2d (beta = 1), where
          ord W_(4,k) - ord W_(4,0) = 2d, 2d, 4d, >= 8d for k = 1..4 (8 cases here, d = 1, 2; scratch 40).  So eta^3 W_(4,1) and eta W_(4,3)
          both sit at trop + d, above the final order trop + 2d - 1 when d >= 2, and cancel as a pair to >= trop + 2d: a second even tie
          beside the lead pair's.  The instance of claim 139 that a term-by-term argument needs is lambda = (1), (3), (4) on that half with
          gaps >= kd + 2d - 1; 139 gives only > kd, and the measured gaps for k = 1, 3 are kd + d, so no instance of 139 suffices and the
          sigma_3 induction (160) does not supply it: the pair has to be computed, not bounded.  The route that worked at m = 3 applies:
          (158) gives sigma_5 as a polynomial in P1, P3, P5, P7, hence ord sigma_5 = mult of one Laurent polynomial in g(x^k), ghat(x^k),
          k <= 7; its top-split count in t = x^d is the next step and is not done.
 (162) [P given o026qn claims 51-52] g_1 (task 3).  By claim 123, ord g_1 = Delta_3 - Delta_1 = ord tau_3 - ord sigma_3 =
          mult Mtau - mult M3 - 1.  By (160), ord sigma_3 = min_nu ord S_1(nu) <= min_nu (ord s_nu + 4 d_nu) - 1 over the odd spine.  The
          twins' spine expansion tau_3 = P5 = sum_nu [s_nu eta_nu^4 + s_nu^4 eta_nu + Q5(E_nu - c_nu)] with the last two terms deeper gives
          ord tau_3 >= min_nu (ord s_nu + 4 d_nu).  So g_1 >= 1: the first Stieltjes coefficient is positive for every odd class set.  What
          remains for g_1 is only that depth bound for s^4 eta and Q5 in o026qn claim 52; in closed form it is mult Mtau >= mult M3 + 2.
          Checked on 150 sets: g_1 = 1 (14), 2 (125), 4 (6), 5 (5), and ord tau_3 >= the spine minimum on all.  Left for claim 123:
          g_2 (sigma_5 against tau_3, (161)) and the tau-side increments beyond m = 3; o026qr claim 12 remains [C].  The prize is not proved.
 (163) [P] The power-sum single-cluster law.  For an even cluster E (top chord delta) and any reference c in E,
              ord P_m(E - c) >= ord P1(E) + (m - 1) delta / 2   for every m >= 1.
          Proof by induction down E's tree (base |E| = 2: P_m = c^m, ord m delta).  Changing the reference adds sum_(i<m) C(m, i)
          P_(m-i) (c - c')^i (the i = m term carries |E| = 0), which obeys the bound by induction on m.  At an even|even node with references
          a0, b0 (c = a0 + b0 of order delta), P_m(E - a0) = P_m(E' - a0) + sum_(i<m) C(m, i) P_(m-i)(E'' - b0) c^i.  The halves' chords are
          >= 2 delta, so every term is >= min(ord P1', ord P1'') + (m - 1) delta, and claim 135 (cancellation 0 or delta) gives
          min(ord P1', ord P1'') >= ord P1(E) - delta, hence >= ord P1(E) + (m - 2) delta >= ord P1(E) + (m - 1) delta / 2 for m >= 3
          (m = 2 is P1^2).  At an odd|odd node ord P1(E) = delta (claim 130) and every term is >= m delta.  Checked for m <= 9, two
          references each, on 200 clusters of 2 to 8 points.
 (164) [P] Centred power sums down the odd spine.  Let F_k be the k-th power sum of the centred points (F3 = sigma_3, F5 = tau_3).  At the
          top node (K0 odd, K1 even, s = sum_(K1) Box, x = K1 - c1, eta' = c1 + centre(K) of order exactly d) F_k(K) = F_k(K0) + S_k, with
              S_k = sum_(i>=1) C(k, i) F_(k-i)(K0) s^i + sum_(i<k) C(k, i) P_(k-i)(x) eta'^i.
          The first sum is >= ord s + 2(k - 1) d, since centred points of K0 are even sums of order >= 2d.  In the second sum, the
          i = k - 1 term s eta'^(k-1) has order exactly ord s + (k - 1) d, and by (163) every other term is >= that.  So
          ord S_k >= ord s + (k - 1) d for every odd k.  For k = 5 the order is exact: Mtau(K) + Mtau(K0) = x^2 U + V with
          U = g1(x^5) + g0^4 g1 + g0 g1^4 + g1^5 and V = g1hat(x^3) + g0 g1hat^4 + g1 g0hat^4 + g1 g1hat^4.  In t = x^d at r = 0:
            - mult_t U = 2 beta + 4 exactly: the odd part s^2 B(s^5) + A^4 B is z^(beta+2)(1 + O(z)), and s^2 A B^4 has order 4 beta;
            - mult_t (U + V) >= 2 beta + 8: its odd part is led by s^2 B(s^5) + s^-2 Bhat(s^3) = z^beta b [(1 + z)^2 (1 + z^3 + z^4)^beta
              + (1 + z)^-2 ((1 + z^3)(1 + z)^-4)^beta] = O(z^(beta+4)), the b-series at z + z^4 + z^5 + ... agreeing to z^5, and the rest
              is deeper.
          Since x^2 U + V = (U + V) + eps^2 U, mult_x = d (2 beta + 4) + 2 and ord S_5 = ord s + 4d exactly.  The shift identity
          x^(3r) (x^2 U(r) + V(r)) = (U + V) + (x^(8r+2) + 1) U, with x^(8r+2) + 1 = eps^2 times a unit, carries this to every r.
          [T] S_7 is d(6 or 7), S_9 is 8d and S_11 is d(10 or 11) above ord s (150 splits: 133 and 17).  Checked: the bound for
          k = 5..11, the closed form and its exact order on 150 splits, the t-count on 95, the shift on 55.
 (165) [P] g_1 >= 1 (task 1).  Telescoping (164) down the odd spine, tau_3 = F5 = sum_nu S_5(nu), so
          ord tau_3 >= min_nu (ord s_nu + 4 d_nu); this uses only the lower bound of (164), not o026qn claim 52.  By (160),
          ord sigma_3 = min_nu ord S_1(nu) <= min_nu (ord s_nu + 4 d_nu) - 1.  So ord g_1 = ord tau_3 - ord sigma_3 >= 1; equivalently,
          mult Mtau >= mult M3 + 2 for every odd class set.  The chain proposed with o026qn claim 54 checks out: the carry law only makes
          tau_3 deeper than its least spine lead, and (164) gives the s^4 eta and Q5 parts' depth directly.  On the twins' counterexample
          J = (1, 65, 4, 20, 36, 52, 0, 32, 8) the leads are 68, 64, 64, ord tau_3 = mult Mtau - 2 = 69 and ord sigma_3 = 48, so g_1 = 21.
          Checked on that set and 300 more.
 (166) [P given o026qn claim 54d] g_2 >= 1 (task 2).  By claim 123, ord g_2 = ord sigma_5 - ord sigma_3 - ord tau_3, and on centred
          points (158) sigma_5 = F5^2 + F3 F7.  So g_2 >= 1 follows from g_1 >= 1 and ord F7 > ord F5.  No sigma_5 inner-sum count is
          needed: the Hankel form reduces g_2 to that chain step.  Induction on the odd spine:
              H'(K):  ord F7(K) >= ord F5(K) + delta_K.
          S_5 is exact at ell = ord s + 4d and S_7 >= ell + 2d (164); H'(K0) gives F7(K0) >= F5(K0) + 2d.
            - If ord F5(K0) != ell, F5(K) = min(F5(K0), ell) and F7(K) >= that + 2d.
            - If they tie, the carry law (54d) puts F5(K) at ell + d, the chord of the new, shallower node, and F7(K) >= ell + 2d.
          The base is |K0| = 1.  Only "the carry is at most d" is used.  Checked: H' at every spine node of 301 sets, including J, where
          it is tight (F5 = 69, F7 = 70 at d = 1; 68 and 72 at d = 4); 18 ties all carried by exactly d (d = 1, 2, 4); sigma_5 =
          F5^2 + F3 F7 by brute force for N <= 9; g_2 >= 1 everywhere.
 (167) [T] and [D] General g_k (task 3).  With r = (F3, F5, F7, F9 + F3^3, ...) (o026qn claim 53), sigma_(2k+1) = det[r_(1+i+j)] and
          tau_(2k+1) = det[r_(2+i+j)].
            - For k <= 2: ord g_1 = ord r2 - ord r1, and ord g_2 >= min(ord r2 - ord r1, ord r3 - ord r2), so g_1, g_2 >= 1 follow from
              the chain ord r1 < ord r2 < ord r3.
            - From g_3 on (tau_5 = r2 r4 + r3^2, sigma_5 = r1 r3 + r2^2), products of different r's can tie, so the chain does not
              decide g_k.  [T] g_3 >= 1 on 301 sets, and ord r4 > ord F7 on all of them.
          The spine induction carries over as follows:
            - The lower bound ord F_k >= min_nu (ord s_nu + (k - 1) d_nu) holds for every k (164).
            - The step F_(k+2) >= F_k + delta_K needs ord S_k <= ord s + kd and a carry of at most d for F_k.  The first is [T] for
              k <= 11, and exact for k = 1 mod 4.
          What remains for g_k:
            - the t-count for S_k (k >= 7);
            - the carry law for F_k (k >= 7);
            - the Hankel ties from g_3 on.
          o026qr claim 12 remains [C].  The prize is not proved.
 (168) [X] Audit for o026qn claim 55.
          - Claim 139 is false.  The cluster {0, 4, 6, 8, 12} (delta = 2, m = 3, reference 0) has 2(ord W_(2) - ord sigma_3) -
            2 delta = -2, and equality at lambda = (3) and (2, 1).  There sigma_3 itself sits at a fold-critical excess (beta = 3,
            ord sigma_3 = T + 3), and that is the value 139 compares against.
          - Dependents: (140) is [X] as a proof (it was [P given 139]).  The remarks on 139 in (141), (153) and (161) are void.  In
            (157), the [P] part ("the defect lies more than 3d below trop") used 139 at lambda = (1) and is [X]; its measurements
            stay [T].
          - Not affected: 134-138, 142-152, 154-156 and 158-166, which use claims 130 and 135 and the closed forms only, and
            169-172 below.
          - [X] in (167): for k = 3 mod 4 the excess of S_k is 2d - 1 at a fold-critical node, not d (171).  So "S_7 is d(6 or 7)"
            and "ord S_k <= ord s + kd" are false for d >= 2; dividing by d had hidden it.
 (169) [P] Units of the N = 7 target.  The o026qn harness writes Box_k as the centred x-polynomial (x^k + 1)/(x + 1) and ord1 is the
          order at x = 1, the eps-order: twice the u-order (claim 134).  So claim 40's "+2" is +1 in u.  With F_k the centred power
          sums, the target is
              ord U5 >= ord sigma5 + 1,   U5 = F3 F9 + F5 F7 + F3^4 = det[[F3, F5], [F7, F9 + F3^3]],   sigma5 = F3 F7 + F5^2.
          U5 is the raised minor, not tau5 = F5 (F9 + F3^3) + F7^2 (claim 43).  Both normalisations were computed on 12 sets.
 (170) [P] The target is g_3.  Expanding gives F3 tau5 + F5 U5 = F7 sigma5.  Hence
              ord U5 - ord sigma5 >= min(ord F7 - ord F5, ord g_3),   ord g_3 >= min(ord U5 - ord sigma5, ord F7 - ord F5),
          with ord g_3 = ord tau5 + ord sigma3 - ord sigma5 - ord tau3 (claim 123).  Since F7 > F5 (166), claim 40's inequality holds
          exactly when g_3 >= 1, for every odd N.  [T] Both are >= 1 on 240 sets (N = 7 to 11); (gap, g_3) = (1, 1) on 14.
 (171) [P] sigma5 and U5 as node sums.  Writing F_k = sum_nu S_k(nu) down the odd spine, the cross terms S5(nu) S5(mu) cancel in
          pairs and F3^4 = sum_nu S3(nu)^4, so
              sigma5 = sum_nu D(nu) + sum_(nu<mu) X(nu, mu),   U5 = sum_nu DU(nu) + sum_(nu<mu) XU(nu, mu),
          where
            - D = S3 S7 + S5^2 and DU = S3 S9 + S5 S7 + S3^4 are each node's own sigma5 and U5;
            - X = S3(nu) S7(mu) + S3(mu) S7(nu);
            - XU = S3(nu) S9(mu) + S3(mu) S9(nu) + S5(nu) S7(mu) + S5(mu) S7(nu).
          Each node is a point set.  Let Y_nu = (K1 - centre(K)) + {s}: a centred set of |K1| + 1 points, a translate of
          K1 + {sum K0}, i.e. claim 127's j = 1 configuration.  Then S_k(nu) = P_k(Y_nu) for k = 3, 5, 9, and
          S7(nu) = P7(Y_nu) + F3(K0)^2 s + F5(K0) s^2 + F3(K0) s^4.  Proof: by (164), S_k = sum_(i>=1) C(k, i) F_(k-i)(K0) s^i +
          P_k(K1 - c_K), and F1 = F2 = F4 = F8 = 0 together with the even binomials remove every other term.
          The S_k law, [P] for k = 3, 5 and [T] for k = 7, 9, 11, 13, 15 on 600 splits: S_k sits at s + (k - 1) d, exactly for
          k = 1 mod 4; for k = 3 mod 4 it is 2d - 1 deeper exactly at a fold-critical node.  Given this law, for nu above mu,
          X(nu, mu) has the single leading term S3(mu) S7(nu) and XU(nu, mu) >= X(nu, mu) + 1 ([P]: every other term is at least 1
          deeper by the bounds of 159 and 164).
          [T] on 240 sets:
            - sigma5's least piece is unique, so the pieces never cancel.  This holds although F3 F7 ties F5^2 in 207 of 240 sets:
              the leading spine atoms s_nu eta_nu^(k-1) make the moments rank one at leading order, so the plan's upper control
              "sigma5 at F5^2 or F3 F7" is false;
            - the node inequality ord DU(nu) >= ord D(nu) + d_nu holds, and D(nu) = 0 forces DU(nu) = 0.
          So the target follows from three inputs: (i) the S7 law, (ii) uniqueness of sigma5's least piece, and (iii) the node
          inequality.
 (172) [D] Status, and what R2 at N = 7 rests on.
          - The node inequality (iii) is the U5-against-sigma5 question for a single node: an even cluster K1 seen from the point
            sum K0 at distance d.  Its sigma5 is claim 138's sum_i eta^i W_(4,4-i)(K1) without the sigma3 defect, so it needs K1's
            weighted sums, which is where 139 failed.  The corrected weighted law and pairing of o026qn 55 is the input it needs;
            nothing else in this route uses 139.
          - R2 at N = 7 rests on:
              (a) claim 40's reduction: its Schwartz-Zippel ideal identities [T] (exactly checkable); claim 39's a_n bounds [P];
                  ord e_k >= 2k (eps) [P]; and ord e5 >= ord e3, ord e7 >= ord e3 + 2 (eps) [T, 33 sets], which turn the Y fact
                  into the H2 fact;
              (b) Y = U5 + e2 sigma5 with ord e2 >= 4 (eps);
              (c) the U5 inequality, which is equivalent to g_3 >= 1 (170) and reduced here to (i)-(iii).
          - Claim 46's variance form (the rung (3,4)) is an alternative route, not used here; its separation lemma remains [C].
          - Not proved.  o026qr claim 12 remains [C].  The prize is not proved.
 (173) [P] The S_k law for every odd k (task i).  At a top node (K0 odd, K1 even with top chord delta1, s = sum_(K1) Box, ord s = 2d beta,
          x = K1 - c1, eta' = c1 + centre(K) of order exactly d), (164) gives
              S_k = sum_(i>=1) C(k, i) F_(k-i)(K0) s^i + sum_(m=1..k) C(k, m) P_m(x) eta'^(k-m).
          Bound each term (ord s >= 2d throughout):
            - The K0 part is >= ord s + 2(k - 1) d.
            - m = 1 gives k s eta'^(k-1), exactly at ord s + (k - 1) d (k is odd).
            - m = 2 gives s^2 eta'^(k-2), which is >= ord s + kd.
            - For m >= 3, the proof of (163) gives ord P_m(x) >= ord s + (m - 1) delta1 when K1 is odd|odd or its halves do not cancel.
              When the halves cancel (claim 135: by exactly delta1) it gives ord P_m(x) >= ord s + (m - 2) delta1.  So every m >= 3
              term is >= ord s + (k + 1) d, except m = 3 when K1 is even|even with delta1 = 2d and cancelling: the fold-critical case,
              beta odd >= 3.
          Non-critical nodes: S_k sits exactly at ord s + (k - 1) d.
          At a fold-critical node, S_k = s eta'^(k-1) + C(k, 3) P3(x) eta'^(k-3) + R with ord R >= ord s + (k + 1) d.  By Lucas,
          C(k, 3) is odd exactly when k = 3 mod 4: it is C(k, 3) that decides, not C(k, 2).
            - k = 1 mod 4: S_k is exact at ord s + (k - 1) d.
            - k = 3 mod 4: S_k = eta'^(k-3) L + R with L = P3(x) + s eta'^2.  At k = 3, S_3 = L + s^2 eta' + s^3, and claim 159
              puts S_3 exactly at ord s + 4d - 1, so ord L = ord s + 4d - 1.  Hence ord S_k = ord s + (k - 1) d + 2d - 1, below R.
          So S_k sits at ord s + (k - 1) d, plus 2d - 1 exactly when the node is fold-critical and k = 3 mod 4, for every odd k and every
          r.  The k = 3 case needs 159's t-count; every other k follows from it and (163).  Checked for k = 3..15 on 300 splits
          (d = 1 to 8, r = 0 and r != 0), including the refined bound P_m >= P1 + (m - 2) delta1 and the split S_k = eta'^(k-3) L + R
          at all 32 fold-critical splits.
 (174) [P] Consequences.  S7 = S3 + 4d at every node: a_nu + 4 d_nu, with a_nu := ord S3(nu).  The a_nu along the odd spine are pairwise
          distinct (claim 160's residues: a_nu = 0, -1 mod 2 d_nu, and mod 4 d_nu it is 2 d_nu (beta even), 0 with a_nu = 4 d_nu
          (beta = 1), or 2 d_nu - 1 (critical)).  This settles the S7 law (input (i) of 171), so the cross pieces of 171 are [P]:
          X(nu, mu) = a_nu + a_mu + 4 d_nu exactly (nu above mu; the other product is 4(d_mu - d_nu) deeper) and XU >= X + 1.
 (175) [P] The pieces of sigma5 (task ii, in part).  Let m be sigma3's node, the least a (claim 160).
          - The least cross piece is unique and contains m: replacing the partner with the larger a by m strictly lowers X.  Among the
            partners, the values a_q + 4 d_m (q below m) are distinct, the values a_p + 4 d_p (p above m) are distinct, and the two
            families never meet: mod 4 d_p one side is 0 or -1 and the other is 2 d_p or 2 d_p - 1, or it is 8 d_p against >= 16 d_p.
          - At a critical node D = S5^2 exactly: S3 S7 sits at 2a + 4d and S5^2 at 2a + 2.  So D(nu) = 2 a_nu + 2, and these values are
            pairwise distinct (4 d_nu mod 8 d_nu).
          - At a non-critical node both products of D sit at 2a + 4d, so ord D(nu) >= 2 a_nu + 4 d_nu.  For nu != m this already
            exceeds X(m, nu) = a_m + a_nu + 4 min(d): such D(nu) never carry.
          - If m is critical, sigma5 = S5(m)^2 uniquely, so ord sigma5 = 2 ord sigma3 + 2.
          What is left of (ii): when m is not critical, the candidates are the least X, D(m) and the critical D(nu), nu != m, and no
          two of them may tie.  That needs the exact order of the non-critical D(m), the node's own sigma5 (an even cluster seen from
          sum K0), which is the object of the node inequality (iii) that the twins have taken.  [T] On 200 sets the least piece is
          unique, and the non-critical D >= 2a + 8d on all 925 such nodes of 600 scratch sets.
 (176) [D] Status of g_3 >= 1 (equivalently claim 40's inequality, 170).  Input (i) is now [P] (173-174).  Input (ii) is [P] except
          for ties among the least X, the non-critical D(m) and the critical D(nu).  Input (iii), the node inequality, is with the
          twins.  The prize is not proved.
Runtime: about 2.9 minutes (176 s measured).  The prize is not proved.
"""
import collections
import itertools
import math
import random
import sys
import time
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
K = 20
MOD = 1 << K
_C = {}


def cyc(n):
    if n not in _C:
        _C[n] = Cyc(n)
    return _C[n]


def emin(n, ks):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))


# ---- S1 at zeta (exact, Z[zeta_2n]) by the column DP: sum over 5-subsets of det[eta_b^c], c = 0..4 ----
def rot(n, a, e):
    e %= 2 * n
    s = 1
    if e >= n:
        e, s = e - n, -1
    return [-s * a[i - e + n] for i in range(e)] + [s * a[i - e] for i in range(e, n)]


def S1_zeta(n, ks):
    F = {0: cyc(n).mono(0)}
    for k in ks:
        G = dict(F)
        for S, val in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                p = [0] * n
                for m in range(c + 1):
                    p = [a + sign * comb(c, m) * b for a, b in zip(p, rot(n, val, k * (c - 2 * m)))]
                T = S | 1 << c
                G[T] = [a + b for a, b in zip(G[T], p)] if T in G else p
        F = G
    return F[31]


# ---- S1 as an integer Laurent polynomial (mod 2^K), its Taylor coefficients at x = 1, and the Newton data ----
def S1_poly(ks):
    O = 10 * max(abs(k) for k in ks)
    Ln = 2 * O + 1
    F = {0: np.zeros(Ln, dtype=np.int64)}
    F[0][O] = 1
    for k in ks:
        G = {S: a.copy() for S, a in F.items()}
        for S, a in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                T = S | 1 << c
                acc = G.get(T)
                if acc is None:
                    acc = np.zeros(Ln, dtype=np.int64)
                for m in range(c + 1):
                    e, coef = k * (c - 2 * m), sign * comb(c, m)
                    if e >= 0:
                        acc[e:] += coef * a[:Ln - e]
                    else:
                        acc[:Ln + e] += coef * a[-e:]
                G[T] = acc % MOD
        F = G
    return F[31]


def taylor(p, jmax=None):
    """c_0, c_1, ... (mod 2^K) of p(x) at x = 1, up to the first odd one"""
    nz = np.nonzero(p % MOD)[0]
    arr = p[nz[0]:nz[-1] + 1] % MOD
    cs = []
    while len(arr):
        cs.append(int(arr.sum() % MOD))
        if cs[-1] % 2 or (jmax is not None and len(cs) > jmax):
            break
        arr = (np.cumsum(arr[::-1]) % MOD)[::-1][1:]
    return cs


def v2m(c):
    c %= MOD
    return K if c == 0 else v2(c)


def newton(n, cs):
    m2 = len(cs) - 1
    assert cs[m2] % 2 == 1
    Ns = [(n * v2m(c) + j, j, v2m(c)) for j, c in enumerate(cs[:m2])]
    return m2, Ns


def analyse(n, ks):
    fl = 20 + emin(n, ks)
    m2, Ns = newton(n, taylor(S1_poly(ks)))
    mu = min(Ns)[0] - m2
    single = [j - fl for N_, j, v in Ns if v == 1]
    return fl, m2, mu, (min(single) if single else None), min(Ns)


ROWS128 = [  # (class set j, lifted ks) at level 128, skeletons 104..208 (scratch census: the six smallest margins and six of the largest skeletons)
    ((0, 1, 5, 8, 13, 16, 21, 24, 29), [1, 5, 21, 33, 53, 65, 85, 97, 117]),
    ((0, 1, 4, 5, 12, 13, 17, 20, 21, 28, 29), [1, 5, 17, 21, 49, 53, 69, 81, 85, 113, 117]),
    ((0, 1, 3, 4, 7, 12, 15, 20, 23, 28, 31), [1, 5, 13, 17, 29, 49, 61, 81, 93, 113, 125]),
    ((0, 1, 4, 5, 9, 12, 13, 20, 21, 28, 29), [1, 5, 17, 21, 37, 49, 53, 81, 85, 113, 117]),
    ((0, 1, 3, 5, 7, 13, 15, 21, 23, 29, 31), [1, 5, 13, 21, 29, 53, 61, 85, 93, 117, 125]),
    ((0, 2, 6, 8, 14, 16, 22, 24, 30), [1, 9, 25, 33, 57, 65, 89, 97, 121]),
    (None, [1 + 4 * j for j in (0, 1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 27, 29, 30, 31)]),
    (None, [1 + 4 * j for j in (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 29, 30, 31)]),
    (None, [1 + 4 * j for j in range(32) if j not in (8, 16, 24)]),
    (None, [1 + 4 * j for j in range(32) if j != 16]),
    (None, [1 + 4 * j for j in (0, 1, 3, 4, 5, 7, 9, 11, 12, 13, 15, 17, 19, 20, 21, 23, 25, 27, 28, 29, 31)]),
    (None, [129, 5, 9, 13, 145, 25, 29, 33, 165, 41, 173, 49, 185, 61, 193, 69, 201, 205, 81, 89, 225, 229, 105, 237, 241, 249, 253]),
]

# ---- claims (7)-(11): the Witt split ----
def box(C, k):
    r = [0] * C.n
    h = (k - 1) // 2
    for i in range(-h, h + 1):
        r = C.add(r, C.mono(i))
    return r


def vand_sum(C, pts):
    pw = [[C.mono(0)] for _ in pts]
    for i, q in enumerate(pts):
        for c in range(4):
            pw[i].append(C.mul(pw[i][-1], q))
    F = {0: C.mono(0)}
    for i in range(len(pts)):
        G = dict(F)
        for S, val in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                T = S | 1 << c
                q = C.scal(sign, C.mul(val, pw[i][c]))
                G[T] = C.add(G[T], q) if T in G else q
        F = G
    return F[31]


def half(a):
    assert all(c % 2 == 0 for c in a)
    return [c // 2 for c in a]


def witt(n, ks, pair_form):
    C = cyc(n)
    Bx = [box(C, k) for k in ks]
    T = C.add(C.add(C.mono(1), C.mono(-1)), C.scal(-2, C.mono(0)))
    for k, b in zip(ks, Bx):
        assert C.add(C.mono(k), C.mono(-k)) == C.add(C.scal(2, C.mono(0)), C.mul(T, C.mul(b, b)))
    sig = vand_sum(C, Bx)
    Z = vand_sum(C, [C.mul(b, b) for b in Bx])
    T10 = C.mono(0)
    for _ in range(10):
        T10 = C.mul(T10, T)
    assert C.mul(T10, Z) == S1_zeta(n, ks)
    W = half(C.sub(Z, C.mul(sig, sig)))
    sA, sA2, sAD = [0] * n, [0] * n, [0] * n
    for Bs in itertools.combinations(range(len(ks)), 5):
        a, q = C.mono(0), C.mono(0)
        for i, j in itertools.combinations(Bs, 2):
            a, q = C.mul(a, C.sub(Bx[i], Bx[j])), C.mul(q, C.add(Bx[i], Bx[j]))
        sA, sA2, sAD = C.add(sA, a), C.add(sA2, C.mul(a, a)), C.add(sAD, C.mul(a, half(C.sub(q, a))))
    assert sA == sig
    # Cauchy-Binet: sum_B A_B^2 = det of the Hankel matrix of power sums
    p = [[0] * n for _ in range(9)]
    for b in Bx:
        t = C.mono(0)
        for e in range(9):
            p[e] = C.add(p[e], t)
            t = C.mul(t, b)
    H = [0] * n
    for perm in itertools.permutations(range(5)):
        sg = (-1) ** sum(1 for x in range(5) for y in range(x + 1, 5) if perm[x] > perm[y])
        t = C.mono(0)
        for c in range(5):
            t = C.mul(t, p[c + perm[c]])
        H = C.add(H, C.scal(sg, t))
    assert H == sA2
    e2 = half(C.sub(C.mul(sig, sig), sA2))
    assert C.sub(sAD, e2) == W
    if pair_form:
        N = len(ks)
        tot = [0] * n
        for a_, b_ in itertools.combinations(range(N), 2):
            rest = [c for c in range(N) if c not in (a_, b_)]
            R = [0] * n
            for Cs in itertools.combinations(rest, 3):
                t = C.mono(0)
                for i, j in itertools.combinations(Cs, 2):
                    t = C.mul(t, C.sub(Bx[i], Bx[j]))
                for c in Cs:
                    t = C.mul(t, C.mul(C.sub(Bx[a_], Bx[c]), C.sub(Bx[b_], Bx[c])))
                R = C.add(R, C.mul(t, t))
            tot = C.add(tot, C.mul(C.mul(Bx[b_], C.sub(Bx[a_], Bx[b_])), R))
        assert all(c % 2 == 0 for c in C.sub(sAD, tot))
    v = lambda a: C.val(a) if any(a) else 10 ** 6
    return dict(vZ=v(Z), vsig=v(sig), vW=v(W), ve2=v(e2), vAD=v(sAD))


def witt_claims(t0):
    C = cyc(64)
    assert C.val(C.sub(C.mono(2), C.mono(0))) == 2  # (1 + pi)^2 - 1 = x^2 - 1: a unit square need not be 1 mod 8 here (claim 11)
    for ks, pf, wm in (([1, 9, 17, 49, 69, 97, 101], True, 20), ([1, 5, 17, 21, 25, 33, 37, 49, 53], True, 24),
                       ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], False, 20)):
        ks = sorted(ks, key=lambda k: k % 64)
        d = witt(64, ks, pf)
        assert d["vZ"] == 2 * d["vsig"] and d["ve2"] >= 2 * d["vsig"] and d["vW"] == d["vAD"] < d["ve2"]
        assert 64 + d["vW"] - 2 * d["vsig"] == wm, (ks, d)
    print(f"(7)-(11) Witt split S1 = T^10 (sigma^2 + 2W) exact; Cauchy-Binet; pair form mod 2; sigma^2 leads, collisions deep, "
          f"sign carries bind with Witt margins 20 / 24 / 20 [{time.time() - t0:.0f} s]")


# ---- claims (12)-(15): the collision identity in characteristic 2 and its consequences ----
GM = 31
GPOLY = (1 << 31) | (1 << 3) | 1


def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> GM:
            a ^= GPOLY
    return r


def ginv(a):
    r, e = 1, (1 << GM) - 2
    while e:
        if e & 1:
            r = gmul(r, a)
        a, e = gmul(a, a), e >> 1
    return r


def gfam(y, pts=None):
    pts = range(len(y)) if pts is None else pts
    out = []
    for B in itertools.combinations(pts, 5):
        a = 1
        for i, j in itertools.combinations(B, 2):
            a = gmul(a, y[i] ^ y[j])
        out.append(a)
    return out


def gsig_e2(fam):
    s = e2 = 0
    for a in fam:
        e2 ^= gmul(a, s)
        s ^= a
    return s, e2


def gr_mul(a, b, Q):
    r = [0] * (2 * GM - 1)
    for i, x in enumerate(a):
        if x:
            for j, z in enumerate(b):
                if z:
                    r[i + j] += x * z
    for k in range(2 * GM - 2, GM - 1, -1):
        c = r[k]
        if c:
            r[k] = 0
            r[k - GM + 3] -= c
            r[k - GM] -= c
    return [c % Q for c in r[:GM]]


def collision_claims(t0):
    rnd = random.Random(12)
    for N in (6, 8, 10):
        y = [rnd.randrange(1, 1 << GM) for _ in range(N)]
        assert gsig_e2(gfam(y))[0] == 0
    for N in (5, 7, 9, 11, 13):
        c = ((N - 5) // 2) % 2
        for _ in range(2):
            y = [rnd.randrange(1, 1 << GM) for _ in range(N)]
            s_, e2 = gsig_e2(gfam(y))
            assert s_ and e2 == (gmul(s_, s_) if c else 0), N
    y = [rnd.randrange(1, 1 << GM) for _ in range(8)]
    y.append(y[7])  # restriction y_8 = y_9: e2 = e2(7 points) + sigma(7 points)^2
    s9, e9 = gsig_e2(gfam(y))
    s7, e7 = gsig_e2(gfam(y, range(7)))
    assert s9 == s7 and e9 == e7 ^ gmul(s7, s7)
    # (15b) the sign carry is not a multiple of sigma^2 (N = 7)
    y = [rnd.randrange(1, 1 << GM) for _ in range(7)]
    fam = dict(zip(itertools.combinations(range(7), 5), gfam(y)))
    s_, _ = gsig_e2(fam.values())
    s2 = gmul(s_, s_)
    kap = 0
    for B, a in fam.items():
        for i, j in itertools.combinations(B, 2):
            kap ^= gmul(gmul(a, a), gmul(y[j], ginv(y[i] ^ y[j])))
    ksym = tau = 0
    for i, j in itertools.combinations(range(7), 2):
        rest = [c for c in range(7) if c not in (i, j)]
        rho = 0
        for Cs in itertools.combinations(rest, 3):
            t = 1
            for a_, b_ in itertools.combinations(Cs, 2):
                t = gmul(t, y[a_] ^ y[b_])
            for cc in Cs:
                t = gmul(t, gmul(y[i] ^ y[cc], y[j] ^ y[cc]))
            rho ^= t
        ksym ^= gmul(gmul(y[i], y[j]), gmul(rho, rho))
        tau ^= gmul(y[j], rho)
    assert kap not in (0, s2) and ksym not in (0, s2) and gmul(tau, tau) not in (0, s2)
    # (13) and (15a) in the Galois ring GR(16, 31)
    Q = 16
    one = [1] + [0] * (GM - 1)
    for N in (7, 9, 11):
        c = ((N - 5) // 2) % 2
        y = [[rnd.randrange(Q) for _ in range(GM)] for _ in range(N)]
        sg, sq = [0] * GM, [0] * GM
        for B in itertools.combinations(range(N), 5):
            a = one
            for i, j in itertools.combinations(B, 2):
                a = gr_mul(a, [(u - w) % Q for u, w in zip(y[i], y[j])], Q)
            sg = [(u + w) % Q for u, w in zip(sg, a)]
            sq = [(u + w) % Q for u, w in zip(sq, gr_mul(a, a, Q))]
        ss = gr_mul(sg, sg, Q)
        two_e2 = [(u - w) % Q for u, w in zip(ss, sq)]
        assert all(u % 2 == 0 for u in two_e2)
        r = [(u // 2 - c * w) % (Q // 2) for u, w in zip(two_e2, ss)]
        assert all(u % 2 == 0 for u in r)  # e2 = c sigma^2 mod 2 (Theorem C2)
        Fm = [(u // 2) % 2 for u in r]
        assert any(Fm) and Fm != [u % 2 for u in ss]  # (15a)
    # (13) exactly in Z[zeta_128]: S1 / T^10 = (1 - 2c) sigma^2 + 2 W_sign - 4F
    for ks in ([1, 9, 17, 49, 69, 97, 101], [1, 5, 17, 21, 25, 33, 37, 49, 53], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57]):
        ks = sorted(ks, key=lambda k: k % 64)
        C = cyc(64)
        N = len(ks)
        c = ((N - 5) // 2) % 2
        Bx = [box(C, k) for k in ks]
        sig = vand_sum(C, Bx)
        Z = vand_sum(C, [C.mul(b, b) for b in Bx])
        sA2, sAD = [0] * 64, [0] * 64
        for Bs in itertools.combinations(range(N), 5):
            a, q = C.mono(0), C.mono(0)
            for i, j in itertools.combinations(Bs, 2):
                a, q = C.mul(a, C.sub(Bx[i], Bx[j])), C.mul(q, C.add(Bx[i], Bx[j]))
            sA2, sAD = C.add(sA2, C.mul(a, a)), C.add(sAD, C.mul(a, half(C.sub(q, a))))
        s2 = C.mul(sig, sig)
        e2 = half(C.sub(s2, sA2))
        F = half(C.sub(e2, C.scal(c, s2)))
        assert Z == C.add(C.add(C.scal(1 - 2 * c, s2), C.scal(2, sAD)), C.scal(-4, F))
        assert 64 + C.val(F) - C.val(s2) >= 36
    print(f"(12)-(15) collision identity e2 = c_N sigma5^2 in characteristic 2 (sigma5 = 0 for even N); S1/T^10 = (1-2c) sigma^2 + 2 W_sign - 4F; "
          f"F and the sign carry are not multiples of sigma5^2 [{time.time() - t0:.0f} s]")


# ---- claims (16)-(18): cherry restriction ----
def cherry_claims(t0):
    C = cyc(64)
    v = lambda x: C.val(x) if any(x) else 10 ** 6
    for ks, wm, dm in (([1, 5, 17, 21, 25, 33, 37, 49, 53], 32, 32), ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], None, None),
                       ([1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57], None, None)):
        ks = sorted(ks, key=lambda k: k % 64)
        js = [((k % 64) - 1) // 4 for k in ks]
        d, i, j = max((v2(abs(js[a] - js[b])), a, b) for a, b in itertools.combinations(range(len(ks)), 2))
        full = [k for t, k in enumerate(ks) if t not in (i, j)] + [ks[i], ks[j]]
        Bx = [box(C, k) for k in full]
        Zx = [C.mul(b, b) for b in Bx]

        def pieces(P):
            sN, s0 = vand_sum(C, P), vand_sum(C, P[:-2])
            sa, sb = vand_sum(C, P[:-2] + [P[-2]]), vand_sum(C, P[:-2] + [P[-1]])
            Y = half(C.add(sa, sb))
            eR = [0] * 64
            for Bs in itertools.combinations(range(len(P) - 2), 3):
                Bs = list(Bs) + [len(P) - 2, len(P) - 1]
                a = C.mono(0)
                for x, y in itertools.combinations(Bs, 2):
                    a = C.mul(a, C.sub(P[x], P[y]))
                eR = C.add(eR, a)
            assert sN == C.add(C.add(C.scal(-1, s0), eR), C.scal(2, Y))  # sigma = -sigma0 + eR + 2Y
            return sN, s0, Y, eR

        s_, s0, Y, eR = pieces(Bx)
        Z, Z0, Yz, ezRz = pieces(Zx)
        W, W0 = half(C.sub(Z, C.mul(s_, s_))), half(C.sub(Z0, C.mul(s0, s0)))
        WR = half(C.sub(ezRz, C.mul(eR, eR)))
        tie = C.mul(s0, C.sub(s0, eR))
        T4 = C.scal(2, C.sub(C.sub(C.mul(s0, Y), C.mul(eR, Y)), C.mul(Y, Y)))
        assert W == C.add(C.add(C.add(C.add(C.scal(-1, W0), WR), C.scal(-1, tie)), Yz), T4)
        top = 2 * v(s_) - 64
        assert v(W) - top >= 20 and v(C.sub(WR, W0)) - top >= 20 and v(tie) - top >= 50 and v(Yz) - top >= 36 and v(T4) - top >= 100
        if wm is not None:
            assert v(W) - top == wm and v(C.sub(WR, W0)) - top == dm
    print(f"(16)-(18) cherry restriction: sigma = -sigma0 + eR + 2Y and W = -W0 + W_R - sigma0(sigma0 - eR) + Yz + 2(...) exact; "
          f"W_R - W0 binds [{time.time() - t0:.0f} s]")


# ---- claims (19)-(22): delta-ring reading of the cherry recursion ----
def delta_claims(t0):
    C = cyc(64)
    v = lambda x: C.val(x) if any(x) else 10 ** 6
    dl = lambda f, pf: half(C.sub(pf, C.mul(f, f)))
    rows = ([1, 5, 17, 21, 25, 33, 37, 49, 53], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57])
    ties = 0
    for ks in rows:
        ks = sorted(ks, key=lambda k: k % 64)
        js = [((k % 64) - 1) // 4 for k in ks]
        d, i, j = max((v2(abs(js[a] - js[b])), a, b) for a, b in itertools.combinations(range(len(ks)), 2))
        full = [k for t, k in enumerate(ks) if t not in (i, j)] + [ks[i], ks[j]]
        Bx = [box(C, k) for k in full]
        Zx = [C.mul(b, b) for b in Bx]
        m = len(full) - 2

        def blocks(P):
            sN, s0 = vand_sum(C, P), vand_sum(C, P[:-2])
            Y = half(C.add(vand_sum(C, P[:-2] + [P[-2]]), vand_sum(C, P[:-2] + [P[-1]])))
            R = [0] * 64
            for Cs in itertools.combinations(range(m), 3):
                t = C.mono(0)
                for x, y in itertools.combinations(Cs, 2):
                    t = C.mul(t, C.sub(P[x], P[y]))
                for c in Cs:
                    t = C.mul(t, C.mul(C.sub(P[c], P[-2]), C.sub(P[c], P[-1])))
                R = C.add(R, t)
            e = C.sub(P[-2], P[-1])
            assert sN == C.add(C.add(C.scal(-1, s0), C.mul(e, R)), C.scal(2, Y))
            return sN, s0, Y, R, e

        s_, s0, Y, R, e = blocks(Bx)
        Z, Z0, Yz, Rz, ez = blocks(Zx)
        eR, ezRz = C.mul(e, R), C.mul(ez, Rz)
        ya, yb = Bx[-2], Bx[-1]
        assert dl(e, ez) == C.mul(yb, e)  # delta(y_a - y_b) = y_b (y_a - y_b)
        W, W0, WR = dl(s_, Z), dl(s0, Z0), dl(eR, ezRz)
        dR = dl(R, Rz)
        assert WR == C.mul(e, C.add(C.add(C.mul(e, dR), C.mul(yb, C.mul(R, R))), C.scal(2, C.mul(yb, dR))))
        h, ph = C.sub(s0, eR), C.sub(Z0, ezRz)
        dh = dl(h, ph)
        assert C.sub(WR, W0) == C.sub(C.mul(eR, h), dh)
        twoY, ph2Y = C.scal(2, Y), C.scal(2, Yz)
        rhs = C.add(W, C.mul(h, s0))
        rhs = C.sub(rhs, C.scal(4, C.mul(h, Y)))
        rhs = C.add(rhs, C.scal(4, C.mul(Y, Y)))
        rhs = C.sub(rhs, dl(twoY, ph2Y))
        rhs = C.sub(rhs, C.scal(2, C.mul(s_, Y)))
        assert C.sub(WR, W0) == rhs
        assert v(ph) == 2 * v(h) and v(h) == v(s_)
        top = 2 * v(s_) - 64
        eyR2 = v(C.mul(e, C.mul(yb, C.mul(R, R)))) - top
        assert v(dh) - top >= 20 and v(C.mul(eR, h)) - top >= 50
        assert eyR2 == 64 - v(e) - 2 * (v(s_) - v(eR)) and eyR2 > 0  # e y_b R^2: n - v(e) - 2 (v(sigma) - v(eR)) below the window
        ties += v(s_) > v(s0)
    assert ties >= 1
    print(f"(19)-(22) delta-ring: W = delta(sigma), delta(y_a - y_b) = y_b (y_a - y_b), W_R - W0 = eR h - delta(h), circular at ties, "
          f"Frobenius doubling v(phi(h)) = 2 v(h) [{time.time() - t0:.0f} s]")


# ---- claims (23)-(26): the tangent twist ----
def twist_claims(t0):
    C = cyc(64)
    v = lambda a: C.val(a) if any(a) else 10 ** 6
    one = C.mono(0)
    xm1, xp1 = C.sub(C.mono(1), one), C.add(C.mono(1), one)

    def boxsq(k):
        r = [0] * 64
        for i in range(-((k - 1) // 2), (k - 1) // 2 + 1):
            r = C.add(r, C.mono(2 * i))
        return r

    for k in (1, 5, 9, 13, 17, 33, 61, 69, 101):
        b, w = box(C, k), boxsq(k)
        Xm, Xp = C.sub(C.mono(k), one), C.add(C.mono(k), one)
        assert C.mul(C.mul(b, b), C.mul(Xp, xm1)) == C.mul(w, C.mul(Xm, xp1))  # z = u w
        if k != 1:
            tnum = C.sub(C.mul(Xm, xp1), C.mul(Xp, xm1))  # (u - 1)(X + 1)(x - 1)
            assert v(tnum) - v(C.mul(Xp, xm1)) == 64 - 2 + 2 ** v2(k - 1)
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], [1, 9, 17, 49, 69, 97, 101]):
        ks = sorted(ks, key=lambda k: k % 64)
        Bx = [box(C, k) for k in ks]
        Z = [C.mul(b, b) for b in Bx]
        Wf = [boxsq(k) for k in ks]
        for a, b in itertools.combinations(range(len(ks)), 2):
            Y = C.mono(ks[a] + ks[b])
            Yp = C.add(Y, one)
            lhs = C.mul(C.sub(Z[a], Z[b]), C.mul(xm1, Yp))
            rhs = C.mul(C.sub(Wf[a], Wf[b]), C.add(C.mul(xm1, Yp), C.scal(2, C.sub(Y, C.mono(1)))))
            assert lhs == rhs  # z_a - z_b = (w_a - w_b)(1 + 2 G(X_a X_b))
            ja, jb = ((ks[a] % 64) - 1) // 4, ((ks[b] % 64) - 1) // 4
            # delta_ab (x - 1)(Y + 1)(x^2 + 1) = (1 + x)(Y - x^2)
            dv = v(C.mul(xp1, C.sub(Y, C.mono(2)))) - v(C.mul(xm1, C.mul(Yp, C.add(C.mono(2), one))))
            if ja + jb < 16:
                assert dv == 4 * 2 ** v2(ja + jb) - 4 if ja + jb else dv >= 12
        s_, sw, sz = vand_sum(C, Bx), vand_sum(C, Wf), vand_sum(C, Z)
        assert v(sw) == 2 * v(s_) == v(sz) and v(C.sub(sz, sw)) - 2 * v(s_) >= 64
    print(f"(23)-(26) tangent twist: z = u w exact, chord twist 1 + 2G(X_a X_b), sum-tree depths; fold doubling and twist >= n on rows "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (27)-(30): polygons and Box chords ----
PK = 20
PMOD = 1 << PK


def box_np(k, O):
    p = np.zeros(2 * O + 1, dtype=np.int64)
    h = (k - 1) // 2
    p[O - h:O + h + 1] = 1
    return p


def P_np(ks, subsets=None):
    O = max(ks)
    Bx = [box_np(k, O) for k in ks]
    out = None
    for Bs in (subsets or itertools.combinations(range(len(ks)), 5)):
        a = np.array([1], dtype=np.int64)
        for i, j in itertools.combinations(Bs, 2):
            a = np.convolve(a, (Bx[i] - Bx[j]) % PMOD) % PMOD
        out = a if out is None else (out + a) % PMOD
    return out


def taylor_np(p):
    nz = np.nonzero(p % PMOD)[0]
    arr = p[nz[0]:nz[-1] + 1] % PMOD
    cs = []
    while len(arr):
        cs.append(int(arr.sum() % PMOD))
        if cs[-1] % 2:
            break
        arr = (np.cumsum(arr[::-1]) % PMOD)[::-1][1:]
    return cs


def vP(c):
    c %= PMOD
    return None if c == 0 else v2(c)


def last_slope(cs):
    m2 = len(cs) - 1
    pts = [(j, vP(c)) for j, c in enumerate(cs) if vP(c) is not None]
    hull = []
    for q in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (q[0] - hull[-2][0]) >= (q[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(q)
    return (hull[-2][1] - hull[-1][1]) / (hull[-1][0] - hull[-2][0])


def polygon_claims(t0):
    C = cyc(64)
    one = C.mono(0)
    rnd = random.Random(28)
    for _ in range(40):  # (28) the Box chord factorisation
        ka, kb = [1 + 4 * rnd.randrange(16) + 64 * rnd.randrange(2) for _ in range(2)]
        if (ka - kb) % 64 == 0:
            continue
        lhs = C.mul(C.sub(box(C, ka), box(C, kb)), C.sub(C.mono(1), one))
        rhs = C.mul(C.mono(-((ka - 1) // 2)), C.mul(C.sub(C.mono((ka - kb) // 2), one), C.add(C.mono((ka + kb) // 2), one)))
        assert lhs == rhs
    for _ in range(30):  # (28) the committee bound at turns 32 and 64
        js = rnd.sample(range(16), 5)
        ks = [1 + 4 * j for j in js]
        cs = taylor_np(P_np(ks))
        lB = len(cs) - 1
        assert lB == sum(2 ** (1 + v2(abs(a - b))) for a, b in itertools.combinations(js, 2))
        vB = 1 + max(v2(abs(a - b)) for a, b in itertools.combinations(js, 2))
        for m in (32, 64):
            rho = m // 2 ** (vB - 1) - 1
            assert all(m * vP(c) + j >= lB + (lB - j) * rho for j, c in enumerate(cs[:-1]) if vP(c) is not None)
    # (27), (29): polygons of P on rows, and the polygon form of the Newton condition
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], [1, 9, 17, 49, 69, 97, 101],
               [1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57]):
        ks = sorted(ks, key=lambda k: k % 64)
        cs = taylor_np(P_np(ks))
        m2 = len(cs) - 1
        ls = last_slope(cs)
        assert ls > 1 / 32
        for m in (8, 12, 16, 20, 24, 32, 64):
            cond = all(m * vP(c) + j > m2 for j, c in enumerate(cs[:-1]) if vP(c) is not None)
            assert cond == (ls > 1 / m), (ks, m, ls)
        assert C.val(vand_sum(C, [box(C, k) for k in ks])) == m2
    print(f"(27)-(30) polygon form of Theorem A; Box chord factorisation and Proposition B; P has no 2/n segment on the rows "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (31)-(34): committee clusters and the twist polynomial ----
def _pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x_ in enumerate(a):
        if x_:
            for j, y_ in enumerate(b):
                r[i + j] += x_ * y_
    return r


def _taylor_exact(p):
    while p and p[0] == 0:
        p = p[1:]
    cs, arr = [], p[:]
    while arr:
        cs.append(sum(arr))
        if cs[-1] % 2:
            break
        acc, q = 0, []
        for c in reversed(arr):
            acc += c
            q.append(acc)
        arr = list(reversed(q))[1:]
    return cs


def cluster_claims(t0):
    from fractions import Fraction
    rnd = random.Random(31)
    for _ in range(10):
        n = rnd.choice([64, 128])
        js = rnd.sample(range(n // 4), 5)
        ks = [1 + 4 * j + n * rnd.randrange(2) for j in js]
        O = max(ks)
        Bl = []
        for k in ks:
            q = [0] * (2 * O + 1)
            for i in range(O - (k - 1) // 2, O + (k - 1) // 2 + 1):
                q[i] = 1
            Bl.append(q)
        a = [1]
        for i, j in itertools.combinations(range(5), 2):
            a = _pmul(a, [x_ - y_ for x_, y_ in zip(Bl[i], Bl[j])])
        cs = _taylor_exact(a)
        pts = [(j, v2(c)) for j, c in enumerate(cs) if c]
        h = []
        for q in pts:
            while len(h) >= 2 and (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) >= (q[1] - h[-2][1]) * (h[-1][0] - h[-2][0]):
                h.pop()
            h.append(q)
        got = collections.Counter()
        for i in range(len(h) - 1):
            got[Fraction(h[i][1] - h[i + 1][1], h[i + 1][0] - h[i][0])] += h[i + 1][0] - h[i][0]
        pred = collections.Counter()
        for x_, y_ in itertools.combinations(js, 2):
            d = v2(abs(x_ - y_))
            pred[Fraction(1)] += 1
            for r in range(1, d + 2):
                pred[Fraction(1, 2 ** (r - 1))] += 2 ** (r - 1)
        assert got == pred and min(pred) >= Fraction(8, n)
    # (34) the twist polynomial T' on rows
    K2 = 1 << 24
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [1, 9, 17, 49, 69, 97, 101], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57]):
        ks = sorted(ks, key=lambda k: k % 64)
        O = max(ks)
        sq, fo = [], []
        for k in ks:
            h_ = (k - 1) // 2
            b = np.zeros(4 * O + 1, dtype=np.int64)
            b[2 * O - h_:2 * O + h_ + 1] = 1
            sq.append(np.convolve(b, b)[2 * O:6 * O + 1] % K2)
            f = np.zeros(4 * O + 1, dtype=np.int64)
            for i in range(-h_, h_ + 1):
                f[2 * O + 2 * i] = 1
            fo.append(f)

        def vs(pts):
            out = None
            for Bs in itertools.combinations(range(len(pts)), 5):
                a = np.array([1], dtype=np.int64)
                for i, j in itertools.combinations(Bs, 2):
                    a = np.convolve(a, (pts[i] - pts[j]) % K2) % K2
                out = a if out is None else (out + a) % K2
            return out

        Zp, Wp = vs(sq), vs(fo)
        assert np.all((Zp - Wp) % 2 == 0)
        Tp = ((Zp - Wp) % K2) // 2

        def m2(p):
            nz = np.nonzero(p % K2)[0]
            arr = p[nz[0]:nz[-1] + 1] % K2
            j = 0
            while True:
                if int(arr.sum() % K2) % 2:
                    return j
                arr = (np.cumsum(arr[::-1]) % K2)[::-1][1:]
                j += 1
        assert m2(Tp) >= m2(Zp) == 2 * m2(P_np(ks)) and 64 + m2(Tp) - m2(Zp) >= 64
    print(f"(31)-(34) committee clusters are cyclotomic (slopes >= 8/n); twist polynomial T' integral, formal order >= 2 m2(P) on rows "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (35)-(38): the twist as a square and as a derivation ----
GQ = GM


def tau_claims(t0):
    import functools

    def bmul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a <<= 1
            b >>= 1
        return r

    def bdiv(a, b):
        q, db = 0, b.bit_length()
        while a and a.bit_length() >= db:
            sh = a.bit_length() - db
            q |= 1 << sh
            a ^= b << sh
        assert a == 0
        return q

    def ladd(f, g):
        (a, sa), (b, sb) = f, g
        if a == 0:
            return g
        if b == 0:
            return f
        m = min(sa, sb)
        return ((a << (sa - m)) ^ (b << (sb - m)), m)

    def lmul(f, g):
        return (bmul(f[0], g[0]), f[1] + g[1])

    def lnorm(f):
        a, sh = f
        while a and not a & 1:
            a >>= 1
        return a

    K2 = 1 << 24
    for ks in ([1, 9, 17, 49, 69, 97, 101], [1, 5, 17, 21, 25, 33, 37, 49, 53], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57]):
        ks = sorted(ks, key=lambda k: k % 64)
        O = max(ks)
        sq, fo = [], []
        for k in ks:
            h_ = (k - 1) // 2
            b = np.zeros(4 * O + 1, dtype=np.int64)
            b[2 * O - h_:2 * O + h_ + 1] = 1
            sq.append(np.convolve(b, b)[2 * O:6 * O + 1] % K2)
            f = np.zeros(4 * O + 1, dtype=np.int64)
            for i in range(-h_, h_ + 1):
                f[2 * O + 2 * i] = 1
            fo.append(f)

        def vs(pts):
            out = None
            for Bs in itertools.combinations(range(len(pts)), 5):
                a = np.array([1], dtype=np.int64)
                for i, j in itertools.combinations(Bs, 2):
                    a = np.convolve(a, (pts[i] - pts[j]) % K2) % K2
                out = a if out is None else (out + a) % K2
            return out

        Zp, Wp = vs(sq), vs(fo)
        Tp = (((Zp - Wp) % K2) // 2) % 2
        Tb = 0
        for i in np.nonzero(Tp)[0]:
            Tb |= 1 << int(i)
        bx = {k: ((1 << k) - 1, -((k - 1) // 2)) for k in ks}
        halves = sorted({(a + b) // 2 for a, b in itertools.combinations(ks, 2)})
        L = (1, 0)
        for h_ in halves:
            L = lmul(L, ((1 << h_) | 1, 0))
        Lq = {h_: (bdiv(L[0], (1 << h_) | 1), 0) for h_ in halves}
        tL = (0, 0)
        for B in itertools.combinations(ks, 5):
            a = (1, 0)
            for p_, q_ in itertools.combinations(B, 2):
                a = lmul(a, ladd(bx[p_], bx[q_]))
            w = (0, 0)
            for p_, q_ in itertools.combinations(B, 2):
                w = ladd(w, Lq[(p_ + q_) // 2])
            tL = ladd(tL, lmul(a, w))
        assert lnorm(lmul((Tb, 0), lmul(L, L))) == lnorm(lmul(tL, tL))  # T' = tau^2 mod 2
    rnd = random.Random(36)
    for N in (5, 7, 9, 11):
        xi = [rnd.randrange(2, 1 << GM) for _ in range(N)]
        eta = [ginv(t) for t in xi]
        y = [a ^ b for a, b in zip(xi, eta)]
        fam = {}
        for B in itertools.combinations(range(N), 5):
            a = 1
            for i, j in itertools.combinations(B, 2):
                a = gmul(a, y[i] ^ y[j])
            fam[B] = a
        tau, e2s = 0, 0
        dk = [0] * N
        for B, a in fam.items():
            w, e2 = 0, 0
            for i, j in itertools.combinations(B, 2):
                w ^= ginv(gmul(xi[i], xi[j]) ^ 1)
                e2 ^= gmul(y[i], y[j])
            tau ^= gmul(a, w)
            e2s ^= gmul(a, e2)
            for k in B:
                sk_ = 0
                for c in B:
                    if c != k:
                        sk_ ^= ginv(y[k] ^ y[c])
                dk[k] ^= gmul(a, sk_)
        D = lambda f: functools.reduce(lambda u, v_: u ^ v_, [gmul(f(k), dk[k]) for k in range(N)], 0)
        assert tau == D(lambda k: eta[k])
        assert D(lambda k: 1) == 0 and D(lambda k: y[k]) == 0 and D(lambda k: gmul(y[k], y[k])) == 0
        assert D(lambda k: gmul(y[k], gmul(y[k], y[k]))) == e2s
    print(f"(35)-(38) T' = tau^2 mod 2 exactly on rows; tau = D sigma5 for the conjugate-root field, D_0 = D_1 = D_2 = 0, D_3 = sum a_B e2 "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (39)-(42): the sl2 reading ----
def sl2_claims(t0):
    from fractions import Fraction
    rnd = random.Random(39)
    for N in (7, 9):
        y = [Fraction(rnd.randrange(-50, 50)) for _ in range(N)]
        A = {}
        for B in itertools.combinations(range(N), 5):
            a = Fraction(1)
            for i, j in itertools.combinations(B, 2):
                a *= y[i] - y[j]
            A[B] = a
        sig = sum(A.values())
        dk = [Fraction(0)] * N
        for B, a in A.items():
            for k in B:
                dk[k] += a * sum(1 / (y[k] - y[c]) for c in B if c != k)
        D = lambda f: sum(f(k) * dk[k] for k in range(N))
        assert D(lambda k: 1) == 0 and D(lambda k: y[k]) == 10 * sig
        assert D(lambda k: y[k] ** 2) == 4 * sum(a * sum(y[i] for i in B) for B, a in A.items())
    # (40) ord mu_m = 2^(v2(m-1)) - 1 over F_2 for m = (k_a + k_b)/2
    def ord1(b):
        o = 0
        while b:
            q, r = 0, b
            # divide by (x + 1) over F_2
            d = r
            qq, rem = 0, d
            while rem.bit_length() >= 2:
                sh = rem.bit_length() - 2
                qq |= 1 << sh
                rem ^= 3 << sh
            if rem:
                return o
            b, o = qq, o + 1
        return o
    for ks in ([1, 9, 17, 49, 69, 97, 101], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57]):
        for a, b in itertools.combinations(ks, 2):
            m = (a + b) // 2
            num = ((1 << m) - 1) ^ 1  # x + x^2 + ... + x^(m-1)
            den = (1 << m) - 1  # 1 + x + ... + x^(m-1)
            assert ord1(den) == 0 and ord1(num) == 2 ** v2(m - 1) - 1
            ja, jb = ((a % 64) - 1) // 4, ((b % 64) - 1) // 4
            if ja + jb < 16 and (a + b) < 128:
                assert ord1(num) == 2 ** (1 + v2(ja + jb)) - 1
    print(f"(39)-(42) sl2: D_0 sigma = 0, D_1 sigma = 10 sigma, D_2 sigma = 4 sum A_B e1 exactly; pair-product weights mu with the sum-tree "
          f"orders [{time.time() - t0:.0f} s]")


# ---- claims (43)-(46): the C2 pair recursion for the twist ----
FR = 320
FMASK = (1 << FR) - 1


def fmul(a, b):
    r = 0
    while b:
        lb = b & -b
        r ^= a << (lb.bit_length() - 1)
        b ^= lb
    return r & FMASK


def finv(a):
    r, prec = 1, 1
    while prec < FR:
        prec = min(2 * prec, FR)
        r = fmul(fmul(r, r), a) & ((1 << prec) - 1)
    return r


_fx = {}


def fxpow(e):
    if e not in _fx:
        if e < 0:
            _fx[e] = finv(fxpow(-e))
        else:
            r, b, k = 1, 0b11, e
            while k:
                if k & 1:
                    r = fmul(r, b)
                b, k = fmul(b, b), k >> 1
            _fx[e] = r
    return _fx[e]


def fgeo(m):
    return (fxpow(m) ^ 1) >> 1


def ford(a):
    a &= FMASK
    return 10 ** 6 if a == 0 else v2(a)


def fdata(ks):
    y = {k: fmul(fxpow(-((k - 1) // 2)), fgeo(k)) for k in ks}
    mu = {}
    out = {}
    for B in itertools.combinations(ks, 5):
        a = 1
        for p_, q_ in itertools.combinations(B, 2):
            a = fmul(a, y[p_] ^ y[q_])
        M = 0
        for p_, q_ in itertools.combinations(B, 2):
            m = (p_ + q_) // 2
            if m not in mu:
                mu[m] = fmul(fgeo(m) ^ 1, finv(fgeo(m)))
            M ^= mu[m]
        out[B] = (a, M)
    return out


def recursion_claims(t0):
    # base N = 5
    D5 = fdata([1, 5, 9, 17, 33])
    (a5, M5), = D5.values()
    assert ford(fmul(a5, M5)) >= ford(a5) + 1
    for ks, all_tie in (([1, 9, 17, 49, 69, 97, 101], False), ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], False),
                        ([1, 5, 13, 17, 29, 33, 45, 49, 61], True)):
        ks = sorted(ks, key=lambda k: k % 64)
        D = fdata(ks)
        sig = tp = 0
        for a, M in D.values():
            sig ^= a
            tp ^= fmul(a, M)
        assert ford(tp) >= ford(sig) + 1
        good = 0
        for p_, q_ in itertools.combinations(ks, 2):
            s0 = t0_ = C = Ct = 0
            for B, (a, M) in D.items():
                if p_ not in B and q_ not in B:
                    s0 ^= a
                    t0_ ^= fmul(a, M)
                if p_ in B and q_ in B:
                    C ^= a
                    Ct ^= fmul(a, M)
            assert sig == s0 ^ C and tp == t0_ ^ Ct  # the C2 recursion, any pair
            if ford(sig) == min(ford(s0), ford(C)) and ford(Ct) >= ford(C) + 1:
                good += 1
        assert (good == 0) == all_tie
    print(f"(43)-(46) C2 pair recursion for sigma5 and tau' exact for every pair; tie-free pairs with the block inequality on rows; "
          f"the two-octagon near-cube ties at every pair [{time.time() - t0:.0f} s]")


# ---- claims (47)-(50): block recursion and near-cubes ----
def block_claims(t0):
    ks = sorted([1, 5, 17, 21, 25, 33, 37, 49, 53], key=lambda k: k % 64)
    D = fdata(ks)
    a_, b_, c_, d_ = ks[0], ks[1], ks[4], ks[6]

    def CC(excl, need):
        s1 = s2 = 0
        for B, (a, M) in D.items():
            if any(e in B for e in excl) or not all(t in B for t in need):
                continue
            s1 ^= a
            s2 ^= fmul(a, M)
        return s1, s2

    lhs = CC((), (a_, b_))
    r1 = CC((c_, d_), (a_, b_))
    r2 = CC((), (a_, b_, c_, d_))
    assert lhs[0] != r1[0] ^ r2[0]  # the naive block recursion fails (claim 47)
    rnd = random.Random(47)  # weighted three-point sums do not vanish on even sets
    al, be = rnd.randrange(1 << GM), rnd.randrange(1 << GM)
    yv = [rnd.randrange(1 << GM) for _ in range(6)]
    tot = 0
    for C3 in itertools.combinations(range(6), 3):
        t = 1
        for i, j in itertools.combinations(C3, 2):
            t = gmul(t, yv[i] ^ yv[j])
        for c in C3:
            t = gmul(t, gmul(al ^ yv[c], be ^ yv[c]))
        tot ^= t
    assert tot != 0
    # near-cubes: two octagons plus a point at 64
    for c1, c2, z in ((0, 3, 1), (0, 1, 2), (1, 2, 0), (0, 2, 5)):
        js = sorted([j for j in range(16) if j % 4 in (c1, c2)] + [z])
        kk = [1 + 4 * j for j in js]
        Dn = fdata(kk)
        sig = tp = 0
        for a, M in Dn.values():
            sig ^= a
            tp ^= fmul(a, M)
        assert ford(tp) - ford(sig) in (3, 7)
    print(f"(47)-(50) the pair recursion does not iterate inside the block; weighted three-point sums do not vanish on even sets; near-cubes satisfy (Tw-formal) "
          f"with margins 3 or 7 [{time.time() - t0:.0f} s]")


# ---- claims (51)-(54): near-cube margin law and rest-dominant pairs ----
def restdom_claims(t0):
    for c1, c2, z in ((0, 3, 1), (0, 2, 1), (1, 2, 0), (1, 3, 0), (0, 1, 6), (2, 3, 13)):
        js = sorted([j for j in range(16) if j % 4 in (c1, c2)] + [z])
        D = fdata([1 + 4 * j for j in js])
        sig = tp = 0
        for a, M in D.values():
            sig ^= a
            tp ^= fmul(a, M)
        assert ford(tp) - ford(sig) == 2 ** (2 + v2(c2 - c1)) - 1
    for ks, has in (([1, 5, 13, 17, 21, 29, 49, 53, 61], True), ([1, 5, 13, 29, 37, 45, 61], False)):
        ks = sorted(ks, key=lambda k: k % 64)
        D = fdata(ks)
        found = False
        for p_, q_ in itertools.combinations(ks, 2):
            s0 = C = Ct = 0
            for B, (a, M) in D.items():
                if p_ not in B and q_ not in B:
                    s0 ^= a
                if p_ in B and q_ in B:
                    C ^= a
                    Ct ^= fmul(a, M)
            if ford(s0) < ford(C):
                found = True
                assert ford(Ct) >= ford(C) and ford(Ct) >= ford(s0) + 1
        assert found == has
    print(f"(51)-(54) near-cube margin 2^(2 + v2(c1 - c2)) - 1; rest-dominant pairs satisfy the twisted block bound; a row without any "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (55)-(58): ties via the half-turn parity lemma ----
def parity_claims(t0):
    C = cyc(64)
    P_ = C.sub(C.mono(1), C.mono(0))
    pw = C.mono(0)
    for _ in range(64):
        pw = C.mul(pw, P_)
    f = C.add(C.scal(2, C.mono(0)), pw)  # 2 + pi^n: virtual indices n and n tie with d = 1
    assert C.val(f) == 64 + 32
    g = C.add(f, C.mul(pw, C.mul(P_, C.mul(P_, P_))))  # add pi^(n+3): odd count at offset 3 -> v = n + 3
    assert C.val(g) == 64 + 3
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], [1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57]):
        ks = sorted(ks, key=lambda k: k % 64)
        cs = taylor_np(P_np(ks))
        m2 = len(cs) - 1
        Ns = [32 * vP(c) + j for j, c in enumerate(cs[:-1]) if vP(c) is not None]
        assert min(Ns) > m2  # P's Newton minimum at turn n/2 is unique, at m2: no kink
    print(f"(55)-(58) half-turn parity lemma: 2 + pi^n has v = 3n/2, adding pi^(n+3) gives n + 3; P has no kink at turn n/2 on rows "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (59)-(62): the mod-4 window of (F') ----
def window_claims(t0):
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57], [1 + 4 * j for j in range(15)]):
        ks = sorted(ks, key=lambda k: k % 64)
        cs = taylor_np(P_np(ks))
        m2 = len(cs) - 1
        flP = emin(64, ks) // 2
        sk = 2 * (m2 - flP)
        assert sk >= 48
        W = range(flP - sk // 6, flP + (sk - 64) // 2 + 1)
        assert all(vP(cs[j]) is None or vP(cs[j]) >= 2 for j in W)
    print(f"(59)-(62) the (F') window: c_j(P) = 0 mod 4 on W = [floor - sk/6, floor + (sk - n)/2] on rows with skeleton >= 3n/4 "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (63)-(66): the uniform coordinate ----
def uniform_claims(t0):
    import functools
    rnd = random.Random(63)

    def gpow(a, e):
        if e < 0:
            a, e = ginv(a), -e
        r = 1
        while e:
            if e & 1:
                r = gmul(r, a)
            a, e = gmul(a, a), e >> 1
        return r

    for N in (7, 9):
        xi = [rnd.randrange(2, 1 << GM) for _ in range(N)]
        y = [a ^ ginv(a) for a in xi]
        dk = [0] * N
        for B in itertools.combinations(range(N), 5):
            a = 1
            for i, j in itertools.combinations(B, 2):
                a = gmul(a, y[i] ^ y[j])
            for k in B:
                t = 0
                for c in B:
                    if c != k:
                        t ^= ginv(y[k] ^ y[c])
                dk[k] ^= gmul(a, t)
        Dy = lambda f: functools.reduce(lambda u, w: u ^ w, [gmul(f(k), dk[k]) for k in range(N)], 0)
        Dp = lambda m: Dy(lambda k: gmul(gpow(xi[k], m), 1 ^ gpow(xi[k], -2)))
        assert [m for m in range(-2, 5) if Dp(m) == 0] == [1] and Dp(0) ^ Dp(2) == 0
        eps = [a ^ 1 for a in xi]
        eta = [ginv(a) for a in xi]
        assert all(e == 1 ^ yy ^ ep for e, yy, ep in zip(eta, y, eps))
        assert Dy(lambda k: eta[k]) == Dy(lambda k: eps[k]) != 0
    print(f"(63)-(66) uniform coordinate: xi d/dxi and (1 + xi)^2 d/dxi kill sigma5, eta = 1 + y + eps, the twist is the fold's residue "
          f"field [{time.time() - t0:.0f} s]")


# ---- claims (67)-(70): the palindromic coordinate ----
def u_coeffs_np(p, imax):
    nz = np.nonzero(p % PMOD)[0]
    c = (nz[0] + nz[-1]) // 2
    f = p % PMOD
    rs = []
    for _ in range(imax + 1):
        r = int(f.sum() % PMOD)
        rs.append(r)
        g = f.copy()
        g[c] = (g[c] - r) % PMOD
        g = np.concatenate([[0], g])
        for _ in range(2):
            acc = (np.cumsum(g[::-1]) % PMOD)[::-1]
            assert acc[0] % PMOD == 0
            g = acc[1:]
        f = g
    return rs


def u_claims(t0):
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [1 + 4 * j for j in range(15)], [1, 9, 17, 49, 69, 97, 101]):
        ks = sorted(ks, key=lambda k: k % 64)
        p = P_np(ks)
        rs = u_coeffs_np(p, 120)
        i0 = next(i for i, r in enumerate(rs) if r % 2)
        assert 2 * i0 == len(taylor_np(p)) - 1  # i0 = m2 / 2
        for i in range(i0):
            if rs[i] % PMOD:
                t = i0 - i
                assert 32 * v2(rs[i] % PMOD) + 2 * i > 2 * i0  # u-Newton at turn n/2
                if t >= 16:
                    assert v2(rs[i] % PMOD) >= 2
    print(f"(67)-(70) palindromic coordinate: i0 = m2/2, u-Newton at turn n/2 and r_(i0 - t) = 0 mod 4 for t >= n/4 on rows "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (71)-(74): the (u + 4) factor and the onset ----
def onset_claims(t0):
    for k in range(1, 256, 4):
        h = (k - 1) // 2
        assert sum((-1) ** i for i in range(-h, h + 1)) == 1  # Box_k(-1) = 1
    for ks in ([1, 5, 17, 21, 25, 33, 37, 49, 53], [1, 9, 17, 49, 69, 97, 101]):
        ks = sorted(ks, key=lambda k: k % 64)
        rs = u_coeffs_np(P_np(ks), 120)
        i0 = next(i for i, r in enumerate(rs) if r % 2)
        assert all(v2(rs[i] % PMOD) >= 2 for i in range(i0) if rs[i] % PMOD and i0 - i >= 12)
    print(f"(71)-(74) every Box chord vanishes at u = -4; second digit of P vanishes from 12 below i0 on rows [{time.time() - t0:.0f} s]")


# ---- claims (75)-(78): characteristic-0 pair identities ----
def pair_identity_claims(t0):
    from fractions import Fraction
    rnd = random.Random(75)

    def bx(k, x):
        h = (k - 1) // 2
        return sum(x ** i for i in range(-h, h + 1))

    def xdbx(k, x):
        h = (k - 1) // 2
        return sum(i * x ** i for i in range(-h, h + 1))

    cnt = 0
    while cnt < 12:
        p_, r_ = [1 + 4 * rnd.randrange(32) for _ in range(2)]
        if p_ == r_:
            continue
        x = Fraction(rnd.randrange(2, 30), rnd.randrange(31, 60))
        m, d = (p_ + r_) // 2, (p_ - r_) // 2
        refl = (x + 1) / (x - 1)
        assert (xdbx(p_, x) + xdbx(r_, x)) / (bx(p_, x) + bx(r_, x)) == Fraction(1, 2) * (m * (x ** m + 1) / (x ** m - 1) + d * (x ** d - 1) / (x ** d + 1) - refl)
        assert (xdbx(p_, x) - xdbx(r_, x)) / (bx(p_, x) - bx(r_, x)) == Fraction(1, 2) * (m * (x ** m - 1) / (x ** m + 1) + d * (x ** d + 1) / (x ** d - 1) - refl)
        cnt += 1
    ks = sorted([1, 5, 17, 21, 25, 33, 37, 49, 53], key=lambda k: k % 64)
    rs = u_coeffs_np(P_np(ks), 120)
    i0 = next(i for i, r in enumerate(rs) if r % 2)
    par = {(i0 - i) % 2 for i in range(i0) if rs[i] % PMOD and v2(rs[i] % PMOD) == 1}
    assert par == {0, 1}
    print(f"(75)-(78) characteristic-0 pair identities exact; single carries of P below i0 at both parities on the row [{time.time() - t0:.0f} s]")


# ---- claims (79)-(82): bands ----
def band_claims(t0):
    rnd = random.Random(79)
    for _ in range(12):
        js = rnd.sample(range(16), 5)
        ks = sorted(1 + 4 * j + 64 * rnd.randrange(2) for j in js)
        rs = u_coeffs_np(P_np(ks), 80)
        l = next(i for i, r in enumerate(rs) if r % 2)
        d = max(v2(abs(a - b)) for a, b in itertools.combinations(js, 2))
        singles = {l - i for i in range(l) if rs[i] % PMOD and v2(rs[i] % PMOD) == 1}
        assert not singles or max(singles) <= 2 ** (d - 1)
    print(f"(79)-(82) one committee's single carries lie within 2^(d_B - 1) below its leading u-index [{time.time() - t0:.0f} s]")



# ---- claims (83)-(89): interference symbols in characteristic 2 ----
LTE = 200  # pi-adic precision of the eta series (x = 1 + pi)


def eta_series(k, mod):
    """x^k + x^-k at x = 1 + pi, coefficients mod `mod`, truncated at pi^LTE"""
    return np.array([(comb(k, j) + (-1) ** j * comb(k + j - 1, j)) % mod for j in range(LTE)], dtype=np.int64)


def smul_t(a, b, mod):
    return np.convolve(a, b)[:LTE] % mod


def fpoly_mul(a, b):
    """carry-less product of F2[w] polynomials stored as ints"""
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


_DK = [0, 2]


def dickson(n):
    """D_n(w) over F2: D_0 = 0, D_1 = w, D_(n+1) = w D_n + D_(n-1)"""
    while len(_DK) <= n:
        _DK.append(fpoly_mul(_DK[-1], 2) ^ _DK[-2])
    return _DK[n]


def word(p):
    return None if p == 0 else v2(p)


def e2box_dickson(js):
    """ord_w e2(Box) from w^2 e2(Box) = A^2 + Delta^4"""
    A = Dl = 0
    for a, b in itertools.combinations(js, 2):
        A ^= dickson(1 + 2 * (a + b))
        Dl ^= dickson(abs(a - b))
    num = fpoly_mul(A, A) ^ fpoly_mul(fpoly_mul(Dl, Dl), fpoly_mul(Dl, Dl))
    return A, Dl, (None if num == 0 else word(num) - 2)


def least_c(vals, cmax=400):
    for c in range(cmax):
        if sum(comb(s + c, 2 * c) % 2 for s in vals) % 2:
            return c
    return None


def e2box_tree(js):
    """closed tree formula (87): min(4 c_A, 4 min_e 2^e (2 c_e + 1) - 2)"""
    cA = least_c([a + b for a, b in itertools.combinations(js, 2)])
    lev = collections.defaultdict(list)
    for a, b in itertools.combinations(js, 2):
        d = abs(a - b)
        lev[v2(d)].append(((d >> v2(d)) - 1) // 2)
    oD = [(1 << e) * (2 * c + 1) for e, vals in lev.items() for c in [least_c(vals)] if c is not None]
    cands = ([4 * cA] if cA is not None else []) + ([4 * min(oD) - 2] if oD else [])
    return min(cands) if cands else None


def interference_claims(t0):
    rnd = random.Random(83)
    # (83) E_m = T^(2m) e2(Box^m')^(2^s) mod 2, coefficientwise in F2[[pi]]; (89) the order formula
    Tm2 = (eta_series(1, 4) - 2 * (np.arange(LTE) == 0)) % 2  # T = x + 1/x - 2 mod 2
    def bpow(a, e):
        r = np.zeros(LTE, dtype=np.int64)
        r[0] = 1
        for _ in range(e):
            r = smul_t(r, a, 2)
        return r
    orders = collections.defaultdict(set)
    Q = 1 << 16
    for N in (5, 7, 9, 13):
        for _ in range(8):
            n = rnd.choice([64, 128])
            js = rnd.sample(range(n // 4), N)
            ks = [1 + 4 * j for j in js]
            et = [eta_series(k, Q) for k in ks]
            cur = [np.eye(1, LTE, dtype=np.int64)[0] for _ in ks]
            psum = {}
            for m in range(1, 13):
                cur = [smul_t(c, e, Q) for c, e in zip(cur, et)]
                psum[m] = sum(cur) % Q
            boxes = []
            for k in ks:
                b = np.eye(1, LTE, dtype=np.int64)[0]
                for i in range(1, (k - 1) // 2 + 1):
                    b = (b + eta_series(i, 2)) % 2
                boxes.append(b)
            _, _, oe2 = e2box_dickson(js)
            if N % 4 == 3:
                assert oe2 == 0
            for m in range(1, 7):
                E = (smul_t(psum[m], psum[m], Q) - psum[2 * m]) % Q
                assert np.all(E % 2 == 0)
                E = (E // 2) % 2
                s = v2(2 * m)
                ym = [bpow(b, (2 * m) >> s) for b in boxes]
                e2 = np.zeros(LTE, dtype=np.int64)
                for a, b in itertools.combinations(range(N), 2):
                    e2 = (e2 + smul_t(ym[a], ym[b], 2)) % 2
                assert np.array_equal(E, smul_t(bpow(Tm2, 2 * m), bpow(e2, 1 << s), 2)), (N, m)
                o = next((j for j in range(LTE) if E[j]), None)
                pred = 4 * m + 2 ** (1 + v2(m)) * oe2
                if pred < LTE:
                    assert o == pred, (N, js, m, o, pred)
                orders[(N, m)].add(o)
    assert orders[(7, 1)] == {4} and orders[(7, 3)] == {12}
    assert all(len(orders[(N, 1)]) >= 2 for N in (5, 9, 13)), dict(orders)
    # (84)-(88) on random sets: identity, no-tie rule, w A = A'^2, Delta's coset recursion, tree formula
    for N in (3, 5, 6, 7, 8, 9, 11, 13):
        for _ in range(25):
            n = rnd.choice([64, 128, 256])
            js = rnd.sample(range(n // 4), N)
            A, Dl, oe2 = e2box_dickson(js)
            assert A == 0 or word(A) % 2 == 1
            if A and Dl:
                assert oe2 == min(2 * word(A), 4 * word(Dl)) - 2
            Ap = 0
            for a, b in itertools.combinations(js, 2):
                Ap ^= dickson(a + b + 1) ^ dickson(a + b)
            assert fpoly_mul(A, 2) == fpoly_mul(Ap, Ap)
            J0 = [j // 2 for j in js if j % 2 == 0]
            J1 = [j // 2 for j in js if j % 2]
            X = 0
            for a in js:
                for b in js:
                    if a % 2 == 0 and b % 2:
                        X ^= dickson(abs(a - b))
            h = 0
            for Jc in (J0, J1):
                for a, b in itertools.combinations(Jc, 2):
                    h ^= dickson(abs(a - b))
            assert Dl == X ^ fpoly_mul(h, h)
            assert oe2 == e2box_tree(js)
            assert (word(A) == 1) == (comb(N, 2) % 2 == 1)
    # the Box coefficient rule (87)
    for s in range(200):
        p = dickson(2 * s + 1)
        assert all(((p >> (2 * c + 1)) & 1) == comb(s + c, 2 * c) % 2 and not (p >> (2 * c)) & 1 for c in range(s + 1))
    print(f"(83)-(89) E_m = T^(2m) e2(Box^m')^(2^s) mod 2; w^2 e2(Box) = A^2 + Delta^4 with no tie; tree formula; "
          f"ord E_m = 4m + 2^(1+v2 m) ord e2(Box) [{time.time() - t0:.0f} s]")


# ---- claims (90)-(92): the tournament at zeta_n and the hybrid census ----
def diam_leaves(p, R):
    """l_r data: D_r = C_r - C_(r+R/2) mod 2^PK, C_r the coefficient sum over exponents = r mod R (array index = exponent + offset)"""
    C = [0] * R
    for e, c in enumerate(p):
        C[e % R] = (C[e % R] + int(c)) % PMOD
    return [(C[r] - C[r + R // 2]) % PMOD for r in range(R // 2)]


TINF = 10 ** 6


def lval(d):
    d %= PMOD
    return TINF if d == 0 else v2(d)


def tval(D, R):
    """tropical FRI tournament (o026qr claim 11) in level-R ticks"""
    if R == 2:
        return lval(D[0])
    a, b = tval(D[0::2], R // 2), tval(D[1::2], R // 2)
    return 2 * min(a, b) + (1 if a == b < TINF else 0)


def dec_leaves(D, R, idx):
    if R == 2:
        return list(idx)
    a, b = tval(D[0::2], R // 2), tval(D[1::2], R // 2)
    return (dec_leaves(D[0::2], R // 2, idx[0::2]) if a <= b else []) + (dec_leaves(D[1::2], R // 2, idx[1::2]) if b <= a else [])


def ord_x1(Z):
    """order at X = 1 of sum_(r in Z) X^r over F2"""
    p, t = sum(1 << r for r in Z), 0
    while bin(p).count("1") % 2 == 0:
        q = c = 0
        for i in range(p.bit_length() - 1, 0, -1):
            c ^= (p >> i) & 1
            q |= c << (i - 1)
        p, t = q, t + 1
    return t


def cherry_pairs(js):
    out = []
    for a, b in itertools.combinations(range(len(js)), 2):
        d = v2(abs(js[a] - js[b]))
        if all(v2(abs(js[a] - js[c])) < d and v2(abs(js[b] - js[c])) < d for c in range(len(js)) if c not in (a, b)):
            out.append((a, b))
    return out


def hybrid_row(ks, n):
    N = len(ks)
    subs = list(itertools.combinations(range(N), 5))
    D = diam_leaves(P_np(ks) % PMOD, n)
    cD = {S: diam_leaves(P_np(ks, [S]) % PMOD, n) for S in subs}
    assert all(sum(cD[S][r] for S in subs) % PMOD == D[r] for r in range(n // 2))
    V = tval(D, n)
    ls = [lval(d) for d in D]
    lmin = min(ls)
    assert V == (n // 2) * lmin + ord_x1([r for r in range(n // 2) if ls[r] == lmin])
    dl = dec_leaves(D, n, list(range(n // 2)))
    assert all(ls[r] == lmin for r in dl)
    js = [((k % n) - 1) // 4 for k in ks]
    chs = cherry_pairs(js)
    dec = collections.Counter()
    pos = tot = low_n = clr = 0
    for r in range(n // 2):
        if ls[r] >= TINF:
            continue
        cm = min(lval(cD[S][r]) for S in subs)
        tot += 1
        pos += ls[r] > cm
        if r in dl:
            dec[(ls[r], ls[r] - cm)] += 1
            for S in subs:
                if lval(cD[S][r]) < ls[r]:
                    low_n += 1
                    clr += any(lval(cD[S][r] + cD[tuple(sorted(set(S) ^ {p, q}))][r]) >= ls[r]
                               for p, q in chs if (p in S) != (q in S))
    return V, len(dl), dec, pos, tot, low_n, clr


def pexact(ks, n):
    p, O, a = P_np(ks), max(ks), [0] * n
    for i, c in enumerate(p):
        e, s = (2 * (i - O)) % (2 * n), 1
        if e >= n:
            e, s = e - n, -1
        a[e] += s * int(c)
    return cyc(n).val(a)


def tournament_claims(t0):
    named = [(64, [1, 5, 17, 21, 25, 33, 37, 49, 53]), (64, [1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57]),
             (128, [153, 37, 61, 81, 229, 233, 125])]
    rows = [(n, sorted(ks, key=lambda k: k % n)) for n, ks in named]
    rnd = random.Random(90)
    for n, cnt, Ns, pool in ((64, 8, (7, 9, 11), 16), (128, 6, (7, 9), 32)):
        for _ in range(cnt):
            N = rnd.choice(Ns)
            js = rnd.sample(range(pool), N)
            rows.append((n, sorted((1 + 4 * j + n * rnd.randrange(2) for j in js), key=lambda k: k % n)))
    res = []
    for i, (n, ks) in enumerate(rows):
        r = hybrid_row(ks, n)
        if i < 3:
            assert 2 * r[0] == pexact(ks, n)
        res.append((n, len(ks)) + r)
    assert [x[2:4] + (dict(x[4]), x[7], x[8]) for x in res[:3]] == [
        (72, 2, {(2, 1): 2}, 80, 64), (66, 2, {(2, 1): 2}, 1232, 1060), (66, 2, {(1, 1): 2}, 24, 16)]
    assert all(set(x[4]) == ({(1, 0)} if x[0] == 64 else {(0, 0)}) for x in res[3:])
    assert sorted({x[3] for x in res}) == [1, 2, 4, 8]
    assert (sum(x[5] for x in res), sum(x[6] for x in res)) == (436, 751)
    print(f"(90)-(92) v(P(zeta_n)) = (n/2) l_min + tau(Z) on 17 rows; deciding leaves 1-8 of n/2 carry (l, Delta) = (1,0) at 64, (0,0) at 128, "
          f"(l, Delta) = (l_min, 1) on the three deep rows; cancellation Delta >= 1 on 436 of 751 leaves [{time.time() - t0:.0f} s]")


# ---- claims (93)-(98): the raised minor at N = 7 ----
UL = 600
UMASK = (1 << UL) - 1


def umul(a, b):
    """product in F2[[u]] truncated at u^UL (ints, bit i = u^i)"""
    r = 0
    if a.bit_count() > b.bit_count():
        a, b = b, a
    while a:
        r ^= b << v2(a)
        a &= a - 1
    return r & UMASK


def uord(a):
    return None if a == 0 else v2(a)


def ubox(k):
    """Box_k in F2[u] by claim 87"""
    s = (k - 1) // 2
    return sum(1 << c for c in range(s + 1) if comb(s + c, 2 * c) % 2)


def upow(a, m):
    r = 1
    for _ in range(m):
        r = umul(r, a)
    return r


def centred(ks):
    b = [ubox(k) for k in ks]
    bb = 0
    for x in b:
        bb ^= x
    return [x ^ bb for x in b]


def uesym(ws):
    e = [1] + [0] * len(ws)
    for w in ws:
        for i in range(len(ws), 0, -1):
            e[i] ^= umul(e[i - 1], w)
    return e


def upsum(ws, m):
    s = 0
    for w in ws:
        s ^= upow(w, m)
    return s


def rho_coeffs(e, N, imax):
    """rho(s) = (sum_i e_(2i+1) s^i) / (sum_i e_(2i) s^i) = sum r_i s^i (rho(z^2) = f_odd(z) / (z f_even(z)), f = prod (1 + w z))"""
    A = [e[2 * i + 1] if 2 * i + 1 <= N else 0 for i in range(imax + 1)]
    B = [e[2 * i] if 2 * i <= N else 0 for i in range(imax + 1)]
    r = [0] * (imax + 1)
    for i in range(imax + 1):
        acc = A[i]
        for j in range(1, i + 1):
            acc ^= umul(B[j], r[i - j])
        r[i] = acc
    return r


# Laurent series in u over F2: (valuation, odd unit part) with UL bits of precision
def lmk(a):
    return (None, 0) if a == 0 else (v2(a), a >> v2(a))


def lmul(A, B):
    return (None, 0) if A[1] == 0 or B[1] == 0 else (A[0] + B[0], umul(A[1], B[1]))


def linv(A):
    r = 1
    for _ in range(11):
        r = umul(umul(r, r), A[1])
    return (-A[0], r)


def ladd(A, B):
    if A[1] == 0:
        return B
    if B[1] == 0:
        return A
    m = min(A[0], B[0])
    s = ((A[1] << (A[0] - m)) ^ (B[1] << (B[0] - m))) & UMASK
    return (None, 0) if s == 0 else (m + v2(s), s >> v2(s))


def sfrac_orders(c, m):
    """u-orders of the S-fraction coefficients g_1..g_m of sum_j c_j s^j = c_0 / (1 + g_1 s / (1 + g_2 s / ...))"""
    cur = [lmk(x) for x in c]
    out = []
    for _ in range(m):
        if cur[0][1] == 0:
            break
        i0 = linv(cur[0])
        inv = [i0]
        for i in range(1, len(cur)):
            acc = (None, 0)
            for j in range(1, i + 1):
                acc = ladd(acc, lmul(cur[j], inv[i - j]))
            inv.append(lmul(acc, i0))
        h = [lmul(cur[0], x) for x in inv]
        g = h[1]
        if g[1] == 0:
            break
        out.append(g[0])
        gi = linv(g)
        cur = [lmul(x, gi) for x in h[1:]]
    return out


def tree_nodes(idx, js, bit=0):
    if len(idx) < 2:
        return
    L = [i for i in idx if not (js[i] >> bit) & 1]
    R = [i for i in idx if (js[i] >> bit) & 1]
    if not L or not R:
        yield from tree_nodes(idx, js, bit + 1)
        return
    yield bit, L, R
    yield from tree_nodes(L, js, bit + 1)
    yield from tree_nodes(R, js, bit + 1)


def node_split(js):
    """(sigma5 min node unique?, U5 cancels at its minimum?, min over nodes of ord B - ord A, the U5-minimum objects)"""
    w = centred([1 + 4 * j for j in js])
    pv = [{m: upow(x, m) for m in (3, 5, 7, 9, 12)} for x in w]
    def V(S):
        out = [0, 0, 0, 0]
        for i in S:
            for t, m in enumerate((3, 5, 7, 9)):
                out[t] ^= pv[i][m]
        return out
    T = V(range(7))
    s5 = umul(T[0], T[2]) ^ umul(T[1], T[1])
    U5 = umul(T[0], T[3]) ^ umul(T[1], T[2]) ^ upow(T[0], 4)
    diag = 0
    for i in range(7):
        diag ^= pv[i][12]
    rows, As, Bs = [], 0, 0
    for bit, L, R in tree_nodes(list(range(7)), js):
        a, b = V(L), V(R)
        An = umul(a[0], b[2]) ^ umul(a[2], b[0])
        Bn = umul(a[0], b[3]) ^ umul(a[3], b[0]) ^ umul(a[1], b[2]) ^ umul(a[2], b[1])
        As ^= An
        Bs ^= Bn
        rows.append((bit, len(L) + len(R), uord(An), uord(Bn)))
    assert As == s5 and Bs ^ diag == U5
    if s5 == 0:
        return None
    exc = min(r[3] - r[2] for r in rows if r[2] is not None and r[3] is not None)
    minA = min(r[2] for r in rows if r[2] is not None)
    minB = min([r[3] for r in rows if r[3] is not None] + [uord(diag)])
    Bmin = tuple(sorted([("node", r[0], r[1]) for r in rows if r[3] == minB] + ([("diag",)] if uord(diag) == minB else [])))
    return sum(1 for r in rows if r[2] == minA) == 1, uord(U5) > minB, exc, Bmin, uord(U5) - uord(s5)


def raised_minor_claims(t0):
    rnd = random.Random(93)
    # (93)-(95) on random Box sets (N = 7) and random centred points
    for t in range(40):
        if t < 30:
            w = centred(rnd.sample(range(1, 400, 4), 7))
        else:
            w = [rnd.getrandbits(40) << 1 for _ in range(6)]
            s_ = 0
            for x in w:
                s_ ^= x
            w.append(s_)
        e = uesym(w)
        assert e[1] == 0
        P = {m: upsum(w, m) for m in (3, 5, 7, 9, 11, 13)}
        s5 = umul(P[3], P[7]) ^ umul(P[5], P[5])
        Q = umul(e[7], P[5]) ^ umul(e[6], umul(e[3], e[3]))
        U5 = umul(P[3], P[9]) ^ umul(P[5], P[7]) ^ upow(P[3], 4)
        # (93) monomial forms and Q = e2 sigma5 + U5, U5 = e5 P7 + e3 e4 P5 + e3^2 e6
        m71 = m73 = 0
        for c in range(7):
            rest = w[:c] + w[c + 1:]
            m71 ^= umul(upow(w[c], 7), uesym(rest)[5])
            for d in range(7):
                if d != c:
                    m73 ^= umul(upow(w[c], 7), upow(w[d], 3))
        assert Q == m71 and s5 == m73
        assert Q == umul(e[2], s5) ^ U5 and U5 == umul(e[5], P[7]) ^ umul(umul(e[3], e[4]), P[5]) ^ umul(umul(e[3], e[3]), e[6])
        # (94) Hankel shift: sum_i P_(2i+1) s^i = rho / (1 + s rho^2), r = (P3, P5, P7, P9 + P3^3)
        r = rho_coeffs(e, 7, 6)
        assert r[0] == 0 and r[1:5] == [P[3], P[5], P[7], P[9] ^ upow(P[3], 3)]
        rsq = [0] * 7
        for i in range(7):
            for j in range(7 - i):
                rsq[i + j] ^= umul(r[i], r[j])
        R = [0] * 7  # R (1 + s rho^2) = rho
        for i in range(7):
            acc = r[i]
            for j in range(1, i + 1):
                acc ^= umul(rsq[j - 1], R[i - j])
            R[i] = acc
        assert R == [0, P[3], P[5], P[7], P[9], P[11], P[13]]
        assert s5 == umul(r[1], r[3]) ^ umul(r[2], r[2]) and U5 == umul(r[1], r[4]) ^ umul(r[2], r[3])
        # (95) Pade identity: r1 r2 U5 = r2^2 sigma5 + sigma5^2 + r1^2 (r2 r4 + r3^2), i.e. U5/sigma5 = g1 + g2 + g3
        assert umul(umul(r[1], r[2]), U5) == umul(umul(r[2], r[2]), s5) ^ umul(s5, s5) ^ umul(umul(r[1], r[1]), umul(r[2], r[4]) ^ umul(r[3], r[3]))
    # (96) three atoms (not centred), s = w1 + w2 + w3
    for _ in range(100):
        a, b, c = (rnd.getrandbits(30) for _ in range(3))
        tri = [a, b, c]
        s_ = a ^ b ^ c
        e2 = umul(a, b) ^ umul(a, c) ^ umul(b, c)
        e3 = umul(umul(a, b), c)
        sg = Up = 0
        for i, j in ((0, 1), (0, 2), (1, 2)):
            base = umul(upow(umul(tri[i], tri[j]), 3), upow(tri[i] ^ tri[j], 4))
            sg ^= base
            Up ^= umul(base, upow(tri[i] ^ tri[j], 2))
        U = Up ^ upow(a, 12) ^ upow(b, 12) ^ upow(c, 12)
        Y = U ^ umul(e2, sg)
        e2c = umul(upow(a, 3), upow(b, 3)) ^ umul(upow(a, 3), upow(c, 3)) ^ umul(upow(b, 3), upow(c, 3))
        assert sg == umul(s_, upow(e3, 3) ^ umul(upow(s_, 3), e2c))
        assert Y == umul(upow(s_, 5), umul(umul(e2, e2), e3) ^ umul(s_, umul(e3, e3) ^ upow(e2, 3)) ^ umul(umul(s_, s_), umul(e2, e3)) ^ upow(s_, 7))
    # (97) node law and the split (seeded sample; the 1,500-set scratch run gives 625 / 863 / 12)
    split = collections.Counter()
    for _ in range(1500):
        js = rnd.sample(range(rnd.choice([16, 32, 64])), 7)
        res = node_split(js)
        if res is None:
            continue
        uniq, canc, exc, Bmin, gap = res
        assert exc >= 1 and gap >= 1
        sig = "+".join("diag" if m[0] == "diag" else "L%d" % m[1] for m in Bmin)
        split[("unique" if uniq else "double", ("U5 cancels: " + sig) if canc else "U5 at its minimum")] += 1
    assert split == {("double", "U5 cancels: diag+L0"): 896, ("unique", "U5 at its minimum"): 574, ("double", "U5 cancels: diag+L1"): 14,
                     ("double", "U5 at its minimum"): 13, ("double", "U5 cancels: diag+L2"): 2, ("unique", "U5 cancels: L0+L2"): 1}, split
    # (98) S-fraction census (evidence for o026qr claim 12): every coefficient u-integral, and gap 1 iff g3 alone at order 1
    pat = collections.Counter()
    for N, cnt in ((7, 60), (9, 15)):
        for _ in range(cnt):
            js = rnd.sample(range(rnd.choice([16, 32, 64])), N)
            w = centred([1 + 4 * j for j in js])
            e = uesym(w)
            r = rho_coeffs(e, N, 2 * N + 2)
            g = sfrac_orders(r[1:], N - 1)
            assert len(g) == N - 1 and min(g) >= 1, (js, g)
            if N == 7:
                s5 = umul(r[1], r[3]) ^ umul(r[2], r[2])
                U5 = umul(r[1], r[4]) ^ umul(r[2], r[3])
                ones = tuple(i + 1 for i in range(3) if g[i] == 1)
                assert (uord(U5) - uord(s5) == 1) == (ones == (3,))
                pat[ones] += 1
    assert set(pat) <= {(), (1, 2), (3,), (2, 3)}
    print(f"(93)-(98) Q = m_(7,1^5) = e2 sigma5 + U5; r = (P3, P5, P7, P9 + P3^3); U5/sigma5 = g1 + g2 + g3; three-atom Y in s^5; "
          f"node law B >= A + 1, split 574 / 912 diag ties / 14 other; S-fraction u-integral on 75 sets [{time.time() - t0:.0f} s]")


# ---- claims (99)-(102): tangent gluing and the fold law on the torus ----
def ufrob(a):
    return umul(a, a)


def rho_any(ws, imax):
    """rho(s) = (sum_i e_(2i+1) s^i) / (sum_i e_(2i) s^i) for any (not necessarily centred) points"""
    return rho_coeffs(uesym(ws), len(ws), imax)


def sdiv_check(rK, rA, rB, imax):
    """rho_K (1 + s rho_A rho_B) == rho_A + rho_B up to s^imax"""
    prod = [0] * (imax + 1)
    for i in range(imax + 1):
        for j in range(imax + 1 - i):
            prod[i + j] ^= umul(rA[i], rB[j])
    lhs = list(rK)
    for i in range(imax + 1):
        for j in range(imax - i):
            lhs[i + j + 1] ^= umul(rK[i], prod[j])
    return lhs == [a ^ b for a, b in zip(rA, rB)]


def hankel_gorders(points):
    """exact u-orders of the S-fraction coefficients g_1 .. g_(N-2) via Hankel determinants (o026qr claim 13)"""
    N = len(points)
    w = centred_points(points)
    r = rho_coeffs(uesym(w), N, 2 * N + 2)
    c = r[1:]
    def det(M):
        if not M:
            return 1
        s = 0
        for j in range(len(M)):
            s ^= umul(M[0][j], det([row[:j] + row[j + 1:] for row in M[1:]]))
        return s
    m = (N - 1) // 2
    H0 = {k: uord(det([[c[i + j] for j in range(k)] for i in range(k)])) for k in range(m + 2)}
    H1 = {k: uord(det([[c[1 + i + j] for j in range(k)] for i in range(k)])) for k in range(m + 1)}
    g = []
    for k in range(1, m + 1):
        if None in (H0[k], H1[k], H0[k - 1], H1[k - 1]):
            return None
        g.append(H1[k] + H0[k - 1] - H0[k] - H1[k - 1])
        if k < m:
            if H0[k + 1] is None:
                return None
            g.append(H0[k + 1] + H1[k - 1] - H0[k] - H1[k])
    return g


def centred_points(b):
    bb = 0
    for x in b:
        bb ^= x
    return [x ^ bb for x in b]


def fold_claims(t0):
    rnd = random.Random(99)
    # (99) tangent gluing for random splits of Box sets, centred and not
    for _ in range(30):
        N = rnd.choice([5, 7, 9])
        ws = [ubox(1 + 4 * j) for j in rnd.sample(range(64), N)]
        if rnd.random() < .5:
            ws = centred_points(ws)
        cut = rnd.randrange(1, N)
        idx = rnd.sample(range(N), N)
        A, B = [ws[i] for i in idx[:cut]], [ws[i] for i in idx[cut:]]
        assert sdiv_check(rho_any(ws, 8), rho_any(A, 8), rho_any(B, 8), 8)
        assert rho_any(ws[:1], 3) == [ws[0], 0, 0, 0]
    # torus form of a chord: (x^a + x^-a) + (x^b + x^-b) = x^(-a-b) (x^a + x^b) (1 + x^(a+b)) over F2 (Laurent polynomials, offset 400)
    for _ in range(50):
        a, b = rnd.randrange(1, 150), rnd.randrange(1, 150)
        lhs = (1 << (400 + a)) ^ (1 << (400 - a)) ^ (1 << (400 + b)) ^ (1 << (400 - b))
        rhs = fpoly_mul(fpoly_mul((1 << a) ^ (1 << b), 1 ^ (1 << (a + b))), 1) << (400 - a - b)
        assert lhs == rhs
    # (100) fold law and Cassini
    for k in range(1, 400, 2):
        m = (k - 1) // 2
        Dm = dickson(m)
        assert ubox(2 * k - 1) == 1 ^ umul(Dm, ubox(k))
        assert (ubox(2 * k - 1) ^ ufrob(ubox(k))) << 1 == ufrob(Dm)
        Dk, Dk1 = dickson(k), dickson(k - 1)
        assert fpoly_mul(Dk, Dk) ^ fpoly_mul(Dk1, Dk1) ^ fpoly_mul(2, fpoly_mul(Dk, Dk1)) == 4
    # (101) ablations of the fold law at N = 7 (child K = 2 Kb - 1 from a parent set Kb of odd integers)
    res = collections.Counter()
    for mode in ("exact", "odd", "even"):
        for _ in range(40):
            Kb = [1 + 2 * i for i in rnd.sample(range(64), 7)]
            pts = []
            for k in Kb:
                Y, E = ubox(k), dickson((k - 1) // 2)
                if mode == "odd" and E:
                    E ^= rnd.getrandbits(40) << (uord(E) + 1)
                if mode == "even":
                    Y ^= rnd.getrandbits(40) << 1
                z = ufrob(Y) ^ (ufrob(E) >> 1)
                if mode == "exact":
                    assert z == ubox(2 * k - 1)
                pts.append(z)
            g = hankel_gorders(pts)
            if g is not None:
                res[(mode, min(g) >= 1)] += 1
    assert res == {("exact", True): 40, ("odd", True): 38, ("odd", False): 2, ("even", True): 36, ("even", False): 4}, res
    print(f"(99)-(102) tangent gluing rho_(A+B) = (rho_A + rho_B)/(1 + s rho_A rho_B); fold law y_(2k-1) = 1 + D_((k-1)/2) y_k = y_k(u^2) + D_((k-1)/2)(u^2)/u; "
          f"fold ablations {dict(res)} [{time.time() - t0:.0f} s]")


# ---- claims (103)-(104): the characteristic-0 Box coefficients, Kummer and Morita ----
def kummer_carries(a, b):
    c = k = 0
    while a or b or c:
        t = (a & 1) + (b & 1) + c
        c = t >> 1
        k += c
        a >>= 1
        b >>= 1
    return k


def morita_gamma2(n):
    """Morita Gamma_2(n) = (-1)^n prod_{0 < j < n, j odd} j for n >= 1"""
    r = 1
    for j in range(1, n, 2):
        r *= j
    return (-1) ** n * r


def gauss_claims(t0):
    from fractions import Fraction
    # (103) Box_(2s+1)(x) = sum_c (2s+1)/(2c+1) C(s+c, 2c) T^c over Z, T = x + 1/x - 2 (Laurent polynomials as dicts)
    def lmul(p, q):
        r = collections.defaultdict(int)
        for a, ca in p.items():
            for b, cb in q.items():
                r[a + b] += ca * cb
        return {k: v for k, v in r.items() if v}
    Tl = {1: 1, -1: 1, 0: -2}
    Tp = [{0: 1}]
    for _ in range(40):
        Tp.append(lmul(Tp[-1], Tl))
    for s in range(40):
        acc = collections.defaultdict(Fraction)
        for c in range(s + 1):
            coef = Fraction(2 * s + 1, 2 * c + 1) * comb(s + c, 2 * c)
            assert coef.denominator == 1
            for k, v in Tp[c].items():
                acc[k] += coef * v
        assert {k: v for k, v in acc.items() if v} == {i: 1 for i in range(-s, s + 1)}
    for s in range(300):
        for c in range(s + 1):
            coef = (2 * s + 1) * comb(s + c, 2 * c) // (2 * c + 1)
            assert v2(coef) == kummer_carries(s - c, 2 * c)
            assert (coef & 1) == comb(s + c, 2 * c) % 2
    # Legendre-Morita: n! = 2^(n - s2(n)) * prod_i (-1)^(floor(n/2^i)+1) Gamma_2(floor(n/2^i) + 1)
    for n in range(1, 200):
        unit = 1
        m = n
        while m:
            unit *= (-1) ** (m + 1) * morita_gamma2(m + 1)
            m >>= 1
        assert math.factorial(n) == 2 ** (n - bin(n).count("1")) * unit
    print(f"(103)-(104) Box_(2s+1) = sum (2s+1)/(2c+1) C(s+c,2c) T^c; v2 of each coefficient = Kummer carries of (s-c) + 2c; "
          f"unit parts are Morita Gamma_2 products [{time.time() - t0:.0f} s]")


# ---- claims (105)-(109): the raised-minor family through the S-fraction ----
def raised_family_claims(t0):
    rnd = random.Random(105)
    gaps = collections.Counter()
    for t in range(36):
        N = (7, 9, 11)[t % 3]
        ks = [1 + 4 * j for j in rnd.sample(range(rnd.choice([16, 32, 64])), N)]
        w = centred([k for k in ks])
        e = uesym(w)
        P = {m: upsum(w, m) for m in range(1, 34)}
        def U(m):
            return umul(P[5], P[m + 2]) ^ umul(P[3], P[m + 4]) ^ umul(umul(P[3], P[3]), P[m + 1])
        # (105) against the derivation definition U_m = D_(w^m)(e3 e5) + P_m D_1(e3 e5), D_(w^m) e_k = sum_j w_j^m e_(k-1)(others)
        def Dw(m, k):
            s_ = 0
            for jj in range(N):
                s_ ^= umul(upow(w[jj], m), uesym(w[:jj] + w[jj + 1:])[k - 1])
            return s_
        for m in range(3, 14):
            D1 = umul(e[5], e[2]) ^ umul(e[3], e[4])          # D_1 e3 = e2, D_1 e5 = e4 (N odd)
            assert U(m) == umul(e[5], Dw(m, 3)) ^ umul(e[3], Dw(m, 5)) ^ umul(P[m], D1)
        # (106) generating functions
        r = rho_coeffs(e, N, 14)
        G = [umul(r[1], r[j + 1]) ^ umul(r[2], r[j]) for j in range(13)]   # G_j = det[[r1, r2], [r_j, r_(j+1)]]
        s5 = G[2]
        assert s5 == umul(P[3], P[7]) ^ umul(P[5], P[5]) and G[1] == 0
        rho2 = [0] * 14
        for i in range(14):
            for j in range(14 - i):
                rho2[i + j] ^= umul(r[i], r[j])
        Uodd = [U(2 * k + 1) for k in range(12)]
        # sum_k U_(2k+1) s^(k+1) (1 + s rho^2) = G(s), coefficients s^1 .. s^12
        for n in range(1, 12):
            acc = Uodd[n - 1]
            for a in range(n - 1):              # s^(k+1) * s * rho2[a] with k + 2 + a = n
                k = n - 2 - a
                if 0 <= k:
                    acc ^= umul(Uodd[k], rho2[a])
            assert acc == G[n], (N, n)
        # even members: U_(2k) = sum_(i >= 1) r_i U_(2(k-1-i)+1)
        for k in range(2, 12):
            acc = 0
            for i in range(1, k):
                if 0 <= k - 1 - i:
                    acc ^= umul(r[i], Uodd[k - 1 - i])
            assert U(2 * k) == acc, (N, k)
        # (107)-(108) integrality (o026qr claim 12) and the resulting gaps ord U_(2k+1) - ord sigma5 >= k - 1, ord U_(2k) - ord sigma5 >= k
        g = hankel_gorders(ks and [ubox(k) for k in ks])
        assert g is not None and min(g) >= 1
        for k in range(1, 12):
            if Uodd[k]:
                assert uord(Uodd[k]) - uord(s5) >= k - 1
                gaps[(2 * k + 1, uord(Uodd[k]) - uord(s5) == k - 1)] += 1
            if k >= 2 and U(2 * k):
                assert uord(U(2 * k)) - uord(s5) >= k
    tight = sorted(m for (m, t), c in gaps.items() if t)
    print(f"(105)-(109) U_m = P5 P_(m+2) + P3 P_(m+4) + P3^2 P_(m+1); sum U_(2k+1) s^(k+1) (1 + s rho^2) = det-minor series G(s) = sigma5 s^2 W/(1 + (g1 + g2 W) s); "
          f"even members U_(2k) = sum r_i U_(2k-2i-1); gaps >= k - 1 on 36 sets (tight at m = {tight}) [{time.time() - t0:.0f} s]")


# ---- claims (110)-(113): the lower Taylor pieces through the S-fraction ----
def tp_mul(a, b):
    out = set()
    for x in a:
        for y in b:
            out ^= {tuple(i + j for i, j in zip(x, y))}
    return out


def tp_pieces(N):
    """Exact Taylor pieces H_k(w) of P(w + t), P = e1 e3 e_(N-1)^2 + (e3 + e1 e2) e_(N-1) e_N + e2 e_N^2 (o026qn claims 30, 35, 37), as
    polynomials in E_k = e_k(w), k = 2..N (e1(w) = 0), and the derivation U_n (U_n e_k = sum_i e_(k-1-i) P_(n+i) + [k odd] P_n e_(k-1))."""
    nv = N - 1
    one = {tuple([0] * nv)}
    E = {0: one, 1: set()}
    for k in range(2, N + 1):
        t = [0] * nv
        t[k - 2] = 1
        E[k] = {tuple(t)}
    for k in range(N + 1, 4 * N):
        E[k] = set()
    Pm = {}
    def P(m):
        if m not in Pm:
            acc = set()
            for i in range(1, m):
                if E[i]:
                    acc ^= tp_mul(E[i], P(m - i))
            if m % 2 and m <= N:
                acc ^= E[m]
            Pm[m] = acc
        return Pm[m]
    def et(k):
        d = collections.defaultdict(set)
        for i in range(k + 1):
            if comb(N - i, k - i) % 2 and E[i]:
                d[k - i] ^= E[i]
        return d
    def tm(a, b):
        d = collections.defaultdict(set)
        for i, x in a.items():
            for j, y in b.items():
                d[i + j] ^= tp_mul(x, y)
        return d
    def ta(*ds):
        d = collections.defaultdict(set)
        for x in ds:
            for i, y in x.items():
                d[i] ^= y
        return d
    e1, e2, e3, eN1, eN = et(1), et(2), et(3), et(N - 1), et(N)
    Pt = ta(tm(tm(e1, e3), tm(eN1, eN1)), tm(ta(e3, tm(e1, e2)), tm(eN1, eN)), tm(e2, tm(eN, eN)))
    H = {k: v for k, v in Pt.items() if v}
    def U(n, poly):
        ue = {}
        for k in range(2, N + 1):
            acc = set()
            for i in range(k):
                if E[k - 1 - i]:
                    acc ^= tp_mul(E[k - 1 - i], P(n + i))
            if k % 2:
                acc ^= tp_mul(P(n), E[k - 1])
            ue[k] = acc
        out = set()
        for mono in poly:
            for idx, ex in enumerate(mono):
                if ex % 2:
                    rest = list(mono)
                    rest[idx] -= 1
                    out ^= tp_mul({tuple(rest)}, ue[idx + 2])
        return out
    return H, U


def tp_continuants(N):
    """e_k of the centred points as polynomials in (e3, g_1 .. g_M), M = N - 2: rho/s = e3/(1 + g1 s/(1 + ... g_M s)), B = p_1, A/s = e3 q_1"""
    M = N - 2
    nv = M + 1
    one = {tuple([0] * nv)}
    def var(i):
        t = [0] * nv
        t[i] = 1
        return {tuple(t)}
    def sm(a, b):
        d = collections.defaultdict(set)
        for i, x in a.items():
            for j, y in b.items():
                d[i + j] ^= tp_mul(x, y)
        return d
    def sa(a, b):
        d = collections.defaultdict(set, {k: set(v) for k, v in a.items()})
        for k, v in b.items():
            d[k] ^= v
        return d
    p, q = {0: one, 1: var(M)}, {0: one}
    for i in range(M - 1, 0, -1):
        p, q = sa(p, sm({1: var(i)}, q)), p
    e = {0: one, 1: set()}
    for i, c in p.items():
        if i:
            e[2 * i] = c
    for i, c in q.items():
        e[2 * i + 3] = tp_mul(var(0), c)
    for k in range(N + 1):
        e.setdefault(k, set())
    return e, one


def tp_subst(poly, e, one):
    out, cache = set(), {}
    for mono in poly:
        term = one
        for idx, ex in enumerate(mono):
            if ex:
                if (idx, ex) not in cache:
                    r = one
                    for _ in range(ex):
                        r = tp_mul(r, e[idx + 2])
                    cache[(idx, ex)] = r
                term = tp_mul(term, cache[(idx, ex)])
        out ^= term
    return out


def lower_piece_claims(t0):
    results = {}
    for N in (7, 9, 11):
        H, U = tp_pieces(N)
        assert all(k % 2 == 0 for k in H) and H[2 * N - 6] == tp_mul({tuple([0, 1] + [0] * (N - 3))}, {tuple([0, 0, 0, 1] + [0] * (N - 5))})
        e, one = tp_continuants(N)
        pairs = slack = 0
        minslack = 99
        for k in sorted(H):
            for n in range(1, N):
                poly = tp_subst(U(n, H[k]), e, one)
                if not poly:
                    continue
                needn = 2 ** (n.bit_length() - 2) - 1 if n >= 2 else 0
                for mono in poly:
                    a, b = mono[0], mono[1:]
                    assert a >= 2 and b[0] >= 1 and b[1] >= 1, (N, k, n, mono)
                    val = 3 * (a - 2) + (b[0] - 1) + (b[1] - 1) + sum(b[2:])
                    assert val >= needn, (N, k, n, mono)
                    minslack = min(minslack, val - needn)
                pairs += 1
        results[N] = (pairs, minslack)
    # N = 7 pieces as in o026qn claim 37
    H7, _ = tp_pieces(7)
    def mono7(**kw):
        t = [0] * 6
        for name, ex in kw.items():
            t[int(name[1:]) - 2] = ex
        return tuple(t)
    assert H7[2] == {mono7(e7=2), mono7(e7=1, e4=1, e3=1), mono7(e6=1, e5=1, e3=1)}
    assert H7[0] == {mono7(e7=2, e2=1), mono7(e7=1, e6=1, e3=1)}
    assert results[7][0] == 17 and results[9][0] == 38 and results[11][0] == 67, results
    print(f"(110)-(113) every U_n(H_2m) (n < N, all pieces) lies in e3^2 g1 g2 times monomials of the needed degree: N = 7, 9, 11 "
          f"({results[7][0]}, {results[9][0]}, {results[11][0]} pairs, minimum slack {min(r[1] for r in results.values())}) [{time.time() - t0:.0f} s]")


# ---- claims (114)-(117): no interpolation -- the Hensel series directly, and the recurrence in n ----
def piece_value(poly, e, one):
    """min over monomials e3^a prod g^b of U_n(H) of 3(a-2) + (b1-1) + (b2-1) + sum_(i>=3) b_i, after asserting e3^2 g1 g2 | monomial"""
    best = None
    for mono in tp_subst(poly, e, one):
        a, b = mono[0], mono[1:]
        assert a >= 2 and b[0] >= 1 and b[1] >= 1
        v = 3 * (a - 2) + (b[0] - 1) + (b[1] - 1) + sum(b[2:])
        best = v if best is None else min(best, v)
    return best


def hensel_claims(t0):
    out = {}
    for N, nmax in ((7, 16), (9, 12), (11, 10)):
        H, U = tp_pieces(N)
        e, one = tp_continuants(N)
        nv = N - 1
        Ev = {k: {tuple(1 if i == k - 2 else 0 for i in range(nv))} for k in range(2, N + 1)}
        Us = {}
        mins = {}
        for n in range(0, nmax + 1):
            for k in sorted(H):
                Us[(n, k)] = U(n, H[k]) if n else set()
                if n >= N:      # (114) recurrence U_n = sum_(j=2..N) e_j U_(n-j)
                    acc = set()
                    for j in range(2, N + 1):
                        acc ^= tp_mul(Ev[j], Us[(n - j, k)])
                    assert acc == Us[(n, k)], (N, n, k)
                v = piece_value(Us[(n, k)], e, one) if Us[(n, k)] else None
                if v is not None:
                    mins[n] = min(mins.get(n, 99), v)
        for n, v in mins.items():
            assert v >= (n - 3) / 2 and (v == (n - 3) // 2 if n % 2 else v >= n // 2), (N, n, v)   # (116)
        out[N] = len(mins)
    print(f"(114)-(117) U_n = sum e_j U_(n-j) for n >= N; min value of U_n(H_2m) over all pieces = (n-3)/2 (n odd), >= n/2 (n even) "
          f"for n <= 16, 12, 10 at N = 7, 9, 11 [{time.time() - t0:.0f} s]")


# ---- claims (118)-(122): all Taylor pieces and all n at once -- the generating function ----
def gf_series_check(N, NY):
    """sum_n y^n sum_m t^(2m) U_n(H_2m) == t^(2N-2) B(sigma)^2 (1 + y rho(sigma)) T(y^2, sigma) / (y (1 + y rho(y^2))), coefficientwise"""
    H, U = tp_pieces(N)
    nv = N - 1
    one = {tuple([0] * nv)}
    E = {0: one, 1: set()}
    for k in range(2, N + 1):
        E[k] = {tuple(1 if i == k - 2 else 0 for i in range(nv))}
    NJ = N + 1
    IM = NY // 2 + NJ + 4
    def bmul(a, b, ny):
        out = collections.defaultdict(set)
        for (n1, j1), p1 in a.items():
            for (n2, j2), p2 in b.items():
                if n1 + n2 <= ny and j1 + j2 <= NJ:
                    out[(n1 + n2, j1 + j2)] ^= tp_mul(p1, p2)
        return {k: v for k, v in out.items() if v}
    def badd(*xs):
        out = collections.defaultdict(set)
        for x in xs:
            for k, v in x.items():
                out[k] ^= v
        return {k: v for k, v in out.items() if v}
    r = [set() for _ in range(IM + 1)]
    for i in range(1, IM + 1):
        acc = set(E[2 * i + 1]) if 2 * i + 1 <= N else set()
        for k in range(1, i):
            if 2 * k <= N:
                acc ^= tp_mul(E[2 * k], r[i - k])
        r[i] = acc
    W = NY + 4
    rho_s = {(0, i): r[i] for i in range(1, IM + 1) if r[i]}
    rho_v = {(2 * i, 0): r[i] for i in range(1, IM + 1) if r[i] and 2 * i <= W}
    Dl = {(2 * a, b): r[a + b + 1] for a in range(W // 2 + 1) for b in range(NJ + 1) if a + b + 1 <= IM and r[a + b + 1]}
    T = badd(bmul(rho_v, rho_s, W), bmul({(2, 1): E[3]}, Dl, W))
    yrv = bmul({(1, 0): one}, rho_v, W)
    inv, pk = {(0, 0): one}, {(0, 0): one}
    for _ in range(W):
        pk = bmul(pk, yrv, W)
        if not pk:
            break
        inv = badd(inv, pk)
    K = bmul(bmul(badd({(0, 0): one}, bmul({(1, 0): one}, rho_s, W)), T, W), inv, W)
    K = {(n - 1, j): v for (n, j), v in K.items()}
    B2 = {(0, 2 * i): tp_mul(E[2 * i], E[2 * i]) for i in range(N // 2 + 1)}
    G = bmul(B2, K, NY)
    checked = 0
    for n in range(NY + 1):
        for j in range(NJ + 1):
            m2 = 2 * (N - 1 - j)
            rhs = U(n, H[m2]) if (n >= 1 and m2 >= 0 and m2 in H) else set()
            assert G.get((n, j), set()) == rhs, (N, n, j)
            checked += 1
    return checked


def kernel_check(N, AB):
    """T(v, s) = e3^2 g1 g2 v^2 s^2 Omega(v, s) with Omega's v^a s^b coefficient homogeneous of degree a + b in the g's (no e3)"""
    e, one = tp_continuants(N)
    M = N - 2
    IM = 2 * AB + 4
    r = [set() for _ in range(IM + 1)]
    for i in range(1, IM + 1):
        acc = set(e[2 * i + 1]) if 2 * i + 1 <= N else set()
        for k in range(1, i):
            if 2 * k <= N:
                acc ^= tp_mul(e[2 * k], r[i - k])
        r[i] = acc
    cnt = 0
    for a in range(1, AB + 1):
        for b in range(1, AB + 1):
            # [v^a s^b] T = r_a r_b + e3 * r_(a+b-1)  (Delta coefficient of v^(a-1) s^(b-1) is r_(a+b-1))
            c = tp_mul(r[a], r[b]) ^ tp_mul(e[3], r[a + b - 1])
            if a < 2 or b < 2:
                assert not c, (a, b)
                continue
            for mono in c:
                assert mono[0] == 2 and mono[1] >= 1 and mono[2] >= 1 and sum(mono[1:]) - 2 == (a - 2) + (b - 2), (a, b, mono)
                cnt += 1
    return cnt


def genfun_claims(t0):
    checked = {N: gf_series_check(N, NY) for N, NY in ((7, 10), (9, 12), (11, 10))}
    kern = {N: kernel_check(N, 6) for N in (7, 9, 11)}
    # closed form of the Taylor expansion: P(w + t) = t^(2N-2) A(s) [e3 B(s) + (e2 + c t^2) A(s)], s = t^-2, c = [N = 3 mod 4]
    for N in (7, 9, 11, 13):
        H, _ = tp_pieces(N)
        nv = N - 1
        one = {tuple([0] * nv)}
        E = {k: {tuple(1 if i == k - 2 else 0 for i in range(nv))} for k in range(2, N + 1)}
        E[1] = set()
        E[0] = one
        A = {i: E[2 * i + 1] for i in range((N - 1) // 2 + 1) if 2 * i + 1 <= N}
        B = {i: E[2 * i] for i in range((N - 1) // 2 + 1)}
        c = 1 if N % 4 == 3 else 0
        Psi = collections.defaultdict(set)      # coefficient of s^j of A (e3 B + e2 A) + c t^2 A^2 (t^2 = s^-1)
        for i, a in A.items():
            for k, b in B.items():
                Psi[i + k] ^= tp_mul(tp_mul(E[3], a), b)
            for k, a2 in A.items():
                Psi[i + k] ^= tp_mul(tp_mul(E[2], a), a2)
                if c:
                    Psi[i + k - 1] ^= tp_mul(a, a2)
        for j, poly in Psi.items():
            assert H.get(2 * (N - 1 - j), set()) == poly, (N, j)
        assert all(Psi.get(N - 1 - k // 2, set()) == v for k, v in H.items())
    print(f"(118)-(122) P(w + t) = t^(2N-2) A (e3 B + (e2 + c t^2) A); sum_n y^n sum_m t^(2m) U_n(H_2m) = t^(2N-2) B^2 (1 + y rho) T/(y (1 + y rho(y^2))) "
          f"({checked[7]}, {checked[9]}, {checked[11]} coefficients at N = 7, 9, 11); T = sigma5 v^2 s^2 Omega ({sum(kern.values())} monomials) "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (123)-(125): the interleaved profile and the top-split gluing ----
def committee_profiles(ks):
    """orders of sigma_(2k+1) = sum V(B) and tau_(2k+1) = sum V(B) e_(2k)(B) (centred points), |B| = 2k + 1"""
    w = centred(ks)
    N = len(ks)
    sig, tau = {}, {}
    for m in range(1, N + 1, 2):
        s_ = t_ = 0
        for B in itertools.combinations(range(N), m):
            vb = 1
            for a, b in itertools.combinations(B, 2):
                vb = umul(vb, w[a] ^ w[b])
            s_ ^= vb
            t_ ^= umul(vb, uesym([w[i] for i in B])[m - 1])
        sig[m], tau[m] = uord(s_), uord(t_)
    return sig, tau


def gluing_profile(ks):
    """top split of the classes; per odd m: (ord sigma_m(K), tropical min_j [ord sigma_j(K0) + ord sigma_(m-j)(K1) + j (m - j) d], #argmin)"""
    js = [(k - 1) // 4 for k in ks]
    bit = 0
    while len({(j >> bit) & 1 for j in js}) == 1:
        bit += 1
    I0 = [i for i, j in enumerate(js) if not (j >> bit) & 1]
    I1 = [i for i, j in enumerate(js) if (j >> bit) & 1]
    w = [ubox(k) for k in ks]
    def V(B):
        p = 1
        for a, b in itertools.combinations(B, 2):
            p = umul(p, w[a] ^ w[b])
        return p
    def sh(I, k):
        s_ = 0
        for B in itertools.combinations(I, k):
            s_ ^= V(B)
        return s_
    out = []
    for m in range(3, len(ks) + 1, 2):
        tot = 0
        for B in itertools.combinations(range(len(ks)), m):
            tot ^= V(B)
        vals = []
        for j in range(m + 1):
            if j <= len(I0) and m - j <= len(I1):
                a, c = sh(I0, j), sh(I1, m - j)
                if a and c:
                    vals.append(uord(a) + uord(c) + j * (m - j) * (1 << bit))
        trop = min(vals)
        out.append((m, uord(tot), trop, vals.count(trop)))
    return out


def profile_claims(t0):
    rnd = random.Random(123)
    # (123) g_i from the interleaved profile u = (s0, t0, s1, t1, ...): ord g_i = Delta_(i+2) - Delta_i, Delta_m = u_m - u_(m-1)
    for _ in range(12):
        N = rnd.choice([7, 9])
        ks = [1 + 4 * j for j in rnd.sample(range(rnd.choice([16, 32, 64])), N)]
        sig, tau = committee_profiles(ks)
        u = []
        for k in range((N - 1) // 2 + 1):
            u += [sig[2 * k + 1] if k else 0, tau[2 * k + 1] if k else 0]
        u = [0, 0] + u[2:]                     # s0 = t0 = 0 (sigma_1 = tau_1 = 1)
        D = [None] + [u[i] - u[i - 1] for i in range(1, len(u))]
        g = hankel_gorders([ubox(k) for k in ks])
        for i in range(1, len(g) + 1):
            assert g[i - 1] == D[i + 2] - D[i], (ks, i)
    # (124) top-split gluing of sigma: never shallower than the tropical value, excess 0 or exactly 1, excess only with a unique argmin
    st = collections.Counter()
    for _ in range(40):
        ks = [1 + 4 * j for j in rnd.sample(range(rnd.choice([16, 32, 64])), 7)]
        for m, act, trop, cnt in gluing_profile(ks):
            assert act >= trop and act - trop <= 1 and (act == trop or cnt == 1), (ks, m)
            st[(act - trop, cnt)] += 1
    assert st == {(0, 1): 115, (1, 1): 3, (0, 2): 2}, st
    print(f"(123)-(125) ord g_i = Delta_(i+2) - Delta_i on the interleaved (sigma, tau) profile; top-split gluing excess/argmin {dict(st)} "
          f"[{time.time() - t0:.0f} s]")


# ---- claims (126)-(129): minimisers, and the one-tick excess at m = 3 by hand ----
def split_halves(ks):
    js = [(k - 1) // 4 for k in ks]
    bit = 0
    while len({(j >> bit) & 1 for j in js}) == 1:
        bit += 1
    return bit, [i for i, j in enumerate(js) if not (j >> bit) & 1], [i for i, j in enumerate(js) if (j >> bit) & 1]


def uV(pts):
    p = 1
    for a, b in itertools.combinations(pts, 2):
        p = umul(p, a ^ b)
    return p


def excess_claims(t0):
    rnd = random.Random(126)
    # (126) minimisers of the sigma and tau inner sums at the top split
    mins = collections.Counter()
    for _ in range(40):
        ks = [1 + 4 * j for j in rnd.sample(range(rnd.choice([16, 32, 64])), 7)]
        w = centred(ks)
        bit, I0, I1 = split_halves(ks)
        for m in (3, 5, 7):
            S, T = collections.defaultdict(int), collections.defaultdict(int)
            for B in itertools.combinations(range(7), m):
                j = sum(1 for i in B if i in I0)
                vb = uV([w[i] for i in B])
                S[j] ^= vb
                T[j] ^= umul(vb, uesym([w[i] for i in B])[m - 1])
            so = {j: uord(v) for j, v in S.items() if v}
            to = {j: uord(v) for j, v in T.items() if v}
            js_ = [j for j in so if so[j] == min(so.values())]
            jt = [j for j in to if to[j] == min(to.values())]
            if len(js_) == 1 and len(jt) == 1:
                shift = jt[0] - js_[0]
                assert shift in (0, 2, -2) and (shift == 0 or (shift == 2) == (len(I0) % 2 == 0)), (ks, m)
                mins[shift] += 1
            else:
                mins["tie"] += 1
    # (127)-(128) m = 3, j = 1: exact identity and the tie law
    law = collections.Counter()
    for _ in range(120):
        ks = [1 + 4 * j for j in rnd.sample(range(rnd.choice([16, 32, 64])), 7)]
        w = [ubox(k) for k in ks]
        bit, I0, I1 = split_halves(ks)
        d = 1 << bit
        for A, Bh in ((I0, I1), (I1, I0)):
            if len(A) % 2 == 0:
                continue
            S1 = 0
            for a in A:
                for b, c in itertools.combinations(Bh, 2):
                    S1 ^= uV([w[a], w[b], w[c]])
            w0 = 0
            for a in A:
                w0 ^= w[a]
            alt = 0
            for b, c in itertools.combinations(Bh, 2):
                alt ^= uV([w0, w[b], w[c]])
            assert S1 == alt
            c1 = w[Bh[0]]
            e = uesym([w[b] ^ c1 for b in Bh]) + [0, 0, 0]
            s2 = 0
            for b in Bh:
                s2 ^= w[b]
            Q = e[3] ^ umul(e[1], e[2])
            eta = w0 ^ c1
            assert s2 == e[1] and uord(eta) == d
            assert S1 == Q ^ umul(s2, umul(eta, eta)) ^ umul(umul(s2, s2), eta)
            if not S1 or not s2:
                continue
            trop = uord(s2) + 2 * d
            assert uord(S1) >= trop
            excess = uord(S1) > trop
            assert excess == (Q != 0 and uord(Q) == trop)
            assert not Q or uord(Q) >= trop
            law[excess] += 1
    assert mins == {0: 111, "tie": 5, -2: 2, 2: 2} and law == {False: 100, True: 20}, (mins, law)
    print(f"(126)-(129) minimiser shifts {dict(mins)} (never +-1); m = 3: S_1 = sum V(w0hat, b, c) = Q(c1) + s2 eta^2 + s2^2 eta, "
          f"excess iff ord Q = ord s2 + 2d, never below ({dict(law)}) [{time.time() - t0:.0f} s]")


# ---- claims (130)-(133): the single-cluster law by recentring down the cluster's tree ----
def cluster_Q(ws):
    """Q = P3(x) + P1(x)^3 with x relative to the first point; P1 = sum w (translation invariant for an even cluster)"""
    c = ws[0]
    p1 = p3 = 0
    for w in ws:
        x = w ^ c
        p1 ^= x
        p3 ^= umul(umul(x, x), x)
    return p3 ^ umul(umul(p1, p1), p1), p1


def single_cluster_claims(t0):
    rnd = random.Random(130)
    st = collections.Counter()
    for _ in range(900):
        n = rnd.choice([4, 6, 8])
        js = rnd.sample(range(rnd.choice([16, 32, 64, 128])), n)
        bit = 0
        while len({(j >> bit) & 1 for j in js}) == 1:
            bit += 1
        dl = 1 << bit
        A = [j for j in js if not (j >> bit) & 1]
        B = [j for j in js if (j >> bit) & 1]
        wa, wb = [ubox(1 + 4 * j) for j in A], [ubox(1 + 4 * j) for j in B]
        Q, P1 = cluster_Q(wa + wb)
        if len(A) % 2:
            # (130) odd|odd: ord P1 = delta exactly and ord Q >= ord P1 + 3 delta
            assert uord(P1) == dl and (not Q or uord(Q) >= uord(P1) + 3 * dl)
            st["odd|odd"] += 1
            continue
        # (131) even|even recursion with references a0 = wa[0], b0 = wb[0], c = a0 + b0
        Qa, Pa = cluster_Q(wa)
        Qb, Pb = cluster_Q(wb)
        c = wa[0] ^ wb[0]
        assert uord(c) == dl
        assert Q == Qa ^ Qb ^ umul(umul(Pb, Pa ^ c), P1 ^ c)
        if not P1:
            continue
        # (132) cancellation of the halves' sums is at most one chord deep, and the law ord Q >= ord P1 + delta
        k = uord(P1) - min(uord(Pa) if Pa else 10 ** 6, uord(Pb) if Pb else 10 ** 6)
        assert k <= dl, (js, k, dl)
        assert not Q or uord(Q) >= uord(P1) + dl
        st[("even|even", "equality" if Q and uord(Q) == uord(P1) + dl else "strict")] += 1
    assert st == {"odd|odd": 447, ("even|even", "strict"): 273, ("even|even", "equality"): 180}, st
    print(f"(130)-(133) single-cluster law ord(P3 + P1^3) >= ord P1 + delta on {sum(st.values())} clusters {dict(st)}; "
          f"even|even recursion exact; halves' sums cancel at most one chord deep [{time.time() - t0:.0f} s]")


# ---- claims (134)-(137): the cancellation lemma -- one even sum is the multiplicity of x = 1 in the class indicator ----
def mult_at_one(J):
    """multiplicity of x = 1 as a root of g_J(x) = sum_(j in J) x^j over F2"""
    g = 0
    for j in J:
        g ^= 1 << j
    m = 0
    while g and bin(g).count("1") % 2 == 0:
        q = c = 0
        for i in range(g.bit_length() - 1, 0, -1):
            c ^= (g >> i) & 1
            q |= c << (i - 1)
        g, m = q, m + 1
    return m


def lucas_claims(t0):
    rnd = random.Random(134)
    ks = collections.Counter()
    for _ in range(1500):
        n = rnd.choice([2, 4, 6, 8])
        J = rnd.sample(range(rnd.choice([16, 64, 256])), n)
        s = 0
        for j in J:
            s ^= ubox(1 + 4 * j)
        assert uord(s) == mult_at_one(J)                       # (134)
        bit = 0
        while len({(j >> bit) & 1 for j in J}) == 1:
            bit += 1
        A = [j for j in J if not (j >> bit) & 1]
        B = [j for j in J if (j >> bit) & 1]
        if len(A) % 2 == 0:                                     # (135) k in {0, delta}
            k = mult_at_one(J) - min(mult_at_one(A), mult_at_one(B))
            assert k in (0, 1 << bit)
            ks[k == 0] += 1
        else:                                                   # odd|odd: mu = delta
            assert mult_at_one(J) == 1 << bit
    print(f"(134)-(137) ord_u sum_X Box_(1+4j) = mult_(x=1) sum_X x^j for even X; halves cancel by 0 or exactly delta "
          f"({ks[True]} / {ks[False]}) [{time.time() - t0:.0f} s]")


# ---- claims (138)-(141): weighted committee sums -- one law for every m ----
def w_partitions(n, mx=None):
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx or n), 0, -1):
        for p in w_partitions(n - k, k):
            yield (k,) + p


def weighted_law_claims(t0):
    rnd = random.Random(138)
    # (138) m = 5, j = 1: S_1 = sum_i eta^i W_(4,4-i)(K'') + sigma3(K') W_(4,1)(K''), and the fold-critical tie
    tally = collections.Counter()
    for _ in range(60):
        ks = [1 + 4 * j for j in rnd.sample(range(rnd.choice([16, 32, 64])), 7)]
        w = [ubox(k) for k in ks]
        bit, I0, I1 = split_halves(ks)
        d = 1 << bit
        for A, Bh in ((I0, I1), (I1, I0)):
            if len(A) % 2 == 0 or len(Bh) < 4:
                continue
            S = 0
            for a in A:
                for B in itertools.combinations(Bh, 4):
                    S ^= uV([w[a]] + [w[i] for i in B])
            w0 = 0
            for a in A:
                w0 ^= w[a]
            c2 = w[Bh[0]]
            eta = w0 ^ c2
            x = {i: w[i] ^ c2 for i in Bh}
            W = [0] * 5
            for B in itertools.combinations(Bh, 4):
                vb = uV([x[i] for i in B])
                e = uesym([x[i] for i in B])
                for k in range(5):
                    W[k] ^= umul(vb, e[k])
            p1 = p3 = 0
            for a in A:
                p1 ^= w[a]
                p3 ^= upow(w[a], 3)
            s3 = p3 ^ upow(p1, 3)
            rhs = umul(s3, W[1])
            for i in range(5):
                rhs ^= umul(upow(eta, i), W[4 - i])
            assert rhs == S
            if not S or not W[0]:
                continue
            jsB = sorted((ks[i] - 1) // 4 for i in Bh)
            dB = 1 << next(bb for bb in range(20) if len({(j >> bb) & 1 for j in jsB}) > 1)
            trop = uord(W[0]) + 4 * d
            assert uord(S) >= trop
            critical = dB == 2 * d and W[2] != 0 and uord(W[2]) == uord(W[0]) + dB
            assert (uord(S) > trop) == critical, (ks, uord(S), trop)
            tally[critical] += 1
    # (139) the monomial-weighted single-cluster law, |lambda| <= 3
    worst = {}
    for _ in range(40):
        n = rnd.choice([4, 5, 6, 7])
        js = rnd.sample(range(rnd.choice([16, 32, 64, 128])), n)
        bit = 0
        while len({(j >> bit) & 1 for j in js}) == 1:
            bit += 1
        dl = 1 << bit
        w = [ubox(1 + 4 * j) for j in js]
        x = [v ^ w[0] for v in w]
        for m in range(2, n + 1):
            if (n - m) % 2:
                continue
            W0 = 0
            Wl = collections.defaultdict(int)
            for B in itertools.combinations(range(n), m):
                vb = uV([x[i] for i in B])
                e = uesym([x[i] for i in B]) + [0] * 6
                W0 ^= vb
                for size in range(1, 4):
                    for lam in w_partitions(size):
                        if max(lam) <= m:
                            t_ = vb
                            for p in lam:
                                t_ = umul(t_, e[p])
                            Wl[lam] ^= t_
            if not W0:
                continue
            for lam, val in Wl.items():
                if val:
                    r = 2 * (uord(val) - uord(W0)) - sum(lam) * dl
                    assert r >= 0 and (r > 0 or lam == (2,)), (js, m, lam)
                    worst[lam] = min(worst.get(lam, 99), r)
    assert worst[(2,)] == 0 and all(v > 0 for l, v in worst.items() if l != (2,))
    assert tally == {True: 3, False: 35}, tally
    print(f"(138)-(141) m = 5, j = 1 expansion exact, excess iff fold-critical e2 tie ({tally[True]} / {tally[False]}); "
          f"weighted law ord sum V e_lambda >= ord sum V + |lambda| delta/2, equality only at lambda = (2) [{time.time() - t0:.0f} s]")


# ---- claims (142)-(145): the chord in even/odd form, and sigma_m's order as a root multiplicity ----
def poly_mult_at_one(p):
    """multiplicity of x = 1 as a root of an F2 polynomial p (int bits), None for p = 0"""
    if p == 0:
        return None
    m = 0
    while bin(p).count("1") % 2 == 0:
        q = c = 0
        for i in range(p.bit_length() - 1, 0, -1):
            c ^= (p >> i) & 1
            q |= c << (i - 1)
        p, m = q, m + 1
    return m


def even_part_order(js, m, L=3000):
    """ord_eps E_m = mult_(x=1)(eps^M x^L E_m) - M, E_m = sum_B Vand(x^(j_B)) sum_(S even) eps^(-|S|/2) prod_S (1 + x^-(j_a + j_b))"""
    M = (m * (m - 1) // 2) // 2
    epsp = [1]
    for _ in range(M + 1):
        epsp.append(fpoly_mul(epsp[-1], 3))
    total = 0
    for B in itertools.combinations(range(len(js)), m):
        pairs = list(itertools.combinations(B, 2))
        vand = 1
        for a, b in pairs:
            vand = fpoly_mul(vand, (1 << js[a]) ^ (1 << js[b]))
        poly = {0: 1 << L}
        for a, b in pairs:
            s_ = js[a] + js[b]
            new = collections.defaultdict(int)
            for i, p in poly.items():
                new[i] ^= p
                new[i + 1] ^= fpoly_mul(p, (1 << s_) ^ 1) >> s_
            poly = new
        acc = 0
        for i, p in poly.items():
            if i % 2 == 0 and p:
                acc ^= fpoly_mul(p, epsp[M - i // 2])
        total ^= fpoly_mul(vand, acc)
    mm = poly_mult_at_one(total)
    return None if mm is None else mm - M


def even_part_claims(t0):
    rnd = random.Random(142)
    # (142) chord in even/odd form, as F2[x, 1/x] identities times eps = x + 1: eps (y_a + y_b) x^(2s) = (x^a + x^b)^2 (eps x^(2s) + (1 + x^s)^2)
    for _ in range(200):
        a, b = rnd.sample(range(200), 2)
        s_ = a + b
        # eps y_j = x^(2j+1) + x^(-2j); multiply both sides by x^(2s)
        lhs = (1 << (2 * a + 1 + 2 * s_)) ^ (1 << (2 * s_ - 2 * a)) ^ (1 << (2 * b + 1 + 2 * s_)) ^ (1 << (2 * s_ - 2 * b))
        za = (1 << a) ^ (1 << b)
        rhs = fpoly_mul(fpoly_mul(za, za), fpoly_mul(3, 1 << (2 * s_)) ^ fpoly_mul((1 << s_) ^ 1, (1 << s_) ^ 1))
        assert lhs == rhs
    # (143) ord_u sigma_m = ord_eps E_m
    cnt = 0
    for _ in range(40):
        n = rnd.choice([3, 4, 5, 6])
        js = rnd.sample(range(rnd.choice([16, 32, 64])), n)
        w = [ubox(1 + 4 * j) for j in js]
        for m in range(2, min(n, 4) + 1):
            s_ = 0
            for B in itertools.combinations(range(n), m):
                s_ ^= uV([w[i] for i in B])
            assert uord(s_) == even_part_order(js, m), (js, m)
            cnt += 1
    # (144) top-split excess 0 or exactly 2d - 1, only at a unique minimiser
    ex = collections.Counter()
    for _ in range(60):
        sh = rnd.choice([0, 1, 2])
        js = [(j << sh) | (1 if sh else 0) for j in rnd.sample(range(rnd.choice([8, 16, 32])), 7)]
        ks = [1 + 4 * j for j in js]
        bit, I0, I1 = split_halves(ks)
        d = 1 << bit
        for m, act, trop, nmin in gluing_profile(ks):
            exc = act - trop
            assert exc in (0, 2 * d - 1) and (exc == 0 or nmin == 1), (js, m, exc, d)
            ex[(d, exc)] += 1
    assert cnt == 108 and ex == {(4, 0): 62, (1, 0): 68, (2, 0): 43, (2, 3): 2, (4, 7): 1, (1, 1): 4}, (cnt, ex)
    print(f"(142)-(145) chord = (x^a + x^b)^2 (1 + kappa), kappa of odd eps-order; ord_u sigma_m = ord_eps E_m on {cnt} sums; "
          f"top-split excess in {{0, 2d - 1}}: {dict(ex)} [{time.time() - t0:.0f} s]")


# ---- claims (146)-(149): anatomy of the excess at m = 3 -- the fold vector's odd part ----
def eps_class_GH(J):
    """eps-series (bit i = eps^i) of G = sum_J x^j and H = G + sum_J x^-j, x = 1 + eps"""
    x1 = lmk(3)
    xi = linv(x1)
    G = H2 = (None, 0)
    for j in J:
        p, q = lmk(1), lmk(1)
        for _ in range(j):
            p, q = lmul(p, x1), lmul(q, xi)
        G, H2 = ladd(G, p), ladd(H2, q)
    return G, ladd(G, H2)


def tie_anatomy_claims(t0):
    rnd = random.Random(146)
    tab = collections.Counter()
    eps = lmk(2)
    def sq(a):
        return lmul(a, a)
    def rel(z, ref):
        return None if z[1] == 0 else z[0] - ref
    while sum(tab.values()) < 30:
        sh = rnd.choice([0, 1])
        js = [j << sh for j in rnd.sample(range(rnd.choice([16, 32, 64])), 7)]
        ks = [1 + 4 * j for j in js]
        w = {j: ubox(1 + 4 * j) for j in js}
        bit, I0, I1 = split_halves(ks)
        d = 1 << bit
        halves = ([js[i] for i in I0], [js[i] for i in I1])
        for A, Bh in (halves, halves[::-1]):
            if len(A) % 2 == 0 or len(Bh) < 4:
                continue
            b1 = 0
            while len({(j >> b1) & 1 for j in Bh}) == 1:
                b1 += 1
            B0 = [j for j in Bh if not (j >> b1) & 1]
            B1 = [j for j in Bh if (j >> b1) & 1]
            if len(B0) % 2:
                continue
            w0 = 0
            for a in A:
                w0 ^= w[a]
            Q, s2 = cluster_Q([w[j] for j in B0 + B1])
            eta = w0 ^ w[B0[0]]
            S1 = Q ^ umul(s2, umul(eta, eta)) ^ umul(umul(s2, s2), eta)
            if not s2 or not S1:
                continue
            trop = uord(s2) + 2 * d
            if uord(S1) == trop:
                continue
            # (146) the lead pair and its root form
            Qa, Pa = cluster_Q([w[j] for j in B0])
            Qb, Pb = cluster_Q([w[j] for j in B1])
            c = w[B0[0]] ^ w[B1[0]]
            L = umul(Pb, umul(c, c)) ^ umul(s2, umul(eta, eta))
            assert uord(L) == uord(S1)
            for other in (Qa, Qb, umul(umul(Pb, c), Pa ^ s2), umul(umul(Pb, Pa), s2), umul(umul(s2, s2), eta)):
                assert not other or uord(other) > uord(S1)
            G1, H1 = eps_class_GH(B0)
            G2, H2_ = eps_class_GH(B1)
            Gc, Hc = eps_class_GH([B0[0], B1[0]])
            Ge, He = eps_class_GH(A + [B0[0]])
            S = ladd(G1, G2)
            C = ladd(sq(Gc), lmul(sq(Hc), linv(eps)))
            Th = ladd(sq(Ge), lmul(sq(He), linv(eps)))
            R = ladd(lmul(G2, C), lmul(S, Th))
            assert R[0] == uord(L)
            # (147) the final order sits in S H_eta^2 / eps alone, at relative order 2 ord H_eta - 1 - 2d = 2d - 1
            corr_e = lmul(lmul(S, sq(He)), linv(eps))
            assert corr_e[0] == R[0] and He[0] == 2 * d and Ge[0] == d
            for z in (ladd(lmul(G2, sq(Gc)), lmul(S, sq(Ge))), lmul(lmul(G2, sq(Hc)), linv(eps))):
                assert z[1] == 0 or z[0] > R[0]
            assert uord(S1) - trop == 2 * d - 1
            tab[d] += 1
    assert tab == {2: 16, 1: 14}, tab
    print(f"(146)-(149) m = 3 excess anatomy: lead pair P1''c^2 + s2 eta^2 carries the order; in root form the final term is "
          f"S H_eta^2/eps, ord H_eta = 2d = 2 ord G_eta, excess 2d - 1 ({dict(tab)}) [{time.time() - t0:.0f} s]")


# ---- claims (150)-(153): the half-fold root Z, the shift identity, and m = 5 ----
def zfold_claims(t0):
    rnd = random.Random(150)
    eps = lmk(2)
    epsi = linv(eps)
    x1 = lmk(3)
    xi = linv(x1)
    def xp(k):
        b, r_ = (x1 if k >= 0 else xi), lmk(1)
        for _ in range(abs(k)):
            r_ = lmul(r_, b)
        return r_
    def gh(J):
        G = Gh = (None, 0)
        for j in J:
            G, Gh = ladd(G, xp(j)), ladd(Gh, xp(-j))
        return G, Gh
    sq = lambda a: lmul(a, a)
    # (151) the shift identity for the lead pair's root: R(r) = x^-r Odd0 + x^r (x^(2r) + D_r^2/eps) Tie0
    checked = 0
    for _ in range(20):
        sh = rnd.choice([1, 2])
        r = rnd.randrange(1, 1 << sh)
        J0 = [j << sh for j in rnd.sample(range(16), 7)]
        A0, B0_, B1_, c0 = J0[:3], J0[3:5], J0[5:7], None
        parts = {}
        for tag, shift in (("0", 0), ("r", r)):
            def GH2(J):
                g, gh_ = gh([j + shift for j in J])
                return g, ladd(g, gh_)
            G1, H1 = GH2(B0_)
            G2, H2 = GH2(B1_)
            Gc, Hc = GH2([B0_[0], B1_[0]])
            Ge, He = GH2(A0 + [B0_[0]])
            S = ladd(G1, G2)
            tie = ladd(lmul(G2, sq(Gc)), lmul(S, sq(Ge)))
            odd = lmul(ladd(lmul(G2, sq(Hc)), lmul(S, sq(He))), epsi)
            parts[tag] = (tie, odd, ladd(tie, odd))
        Dr = ladd(xp(r), xp(-r))
        pred = ladd(lmul(xp(-r), parts["0"][1]), lmul(lmul(xp(r), ladd(xp(2 * r), lmul(sq(Dr), epsi))), parts["0"][0]))
        Rr = parts["r"][2]
        assert ladd(Rr, pred)[1] == 0 or ladd(Rr, pred)[0] > max(Rr[0], 0) + 300, (J0, r)
        checked += 1
    # (152) common class shifts keep every sigma_m and tau_m order (claim 123's profiles)
    same = 0
    for _ in range(8):
        sh = rnd.choice([1, 2, 3])
        r = rnd.randrange(1, 1 << sh)
        J0 = [j << sh for j in rnd.sample(range(16), 7)]
        s0, t0_ = committee_profiles([1 + 4 * j for j in J0])
        s1, t1 = committee_profiles([1 + 4 * (j + r) for j in J0])
        assert s0 == s1 and t0_ == t1
        same += 1
    print(f"(150)-(153) half-fold root: lead pair L = (Z'' Z_c^2 + Z_S Z_eta^2)^2; shift identity R(r) = x^-r Odd0 + unit Tie0 "
          f"({checked} sets); sigma/tau profiles shift-invariant ({same} sets) [{time.time() - t0:.0f} s]")


# ---- claims (154)-(157): sigma_m as the square of a committee sum of half-fold chords; the m = 3 excess law by hand ----
def zchord_claims(t0):
    rnd = random.Random(154)
    rho = lmk(2)                 # rho = sqrt(eps), eps = rho^2, x = 1 + rho^2
    rhoi = linv(rho)
    x1 = lmk(5)
    xi = linv(x1)
    def xp(k):
        b, r_ = (x1 if k >= 0 else xi), lmk(1)
        for _ in range(abs(k)):
            r_ = lmul(r_, b)
        return r_
    epsi = lmul(rhoi, rhoi)
    # (154) sigma_m = (sum_B prod Z_ab)^2, Z_ab = (x^a + x^b)(1 + (1 + x^s)/(x^s rho)), s = a + b
    live = 0
    for _ in range(12):
        n = rnd.choice([3, 4, 5])
        js = rnd.sample(range(rnd.choice([8, 16])), n)
        y = {j: lmul(ladd(xp(2 * j + 1), xp(-2 * j)), epsi) for j in js}
        for m in range(2, n + 1):
            sig = Zs = (None, 0)
            mn = 10 ** 9
            for B in itertools.combinations(js, m):
                v = z = lmk(1)
                for a, b in itertools.combinations(B, 2):
                    v = lmul(v, ladd(y[a], y[b]))
                    s_ = a + b
                    z = lmul(z, lmul(ladd(xp(a), xp(b)), ladd(lmk(1), lmul(lmul(ladd(lmk(1), xp(s_)), xp(-s_)), rhoi))))
                mn = min(mn, v[0])
                sig, Zs = ladd(sig, v), ladd(Zs, z)
            diff = ladd(sig, lmul(Zs, Zs))
            assert diff[1] == 0 or diff[0] >= mn + 500       # equal to working precision (UL = 600 bits per unit)
            live += sig[1] != 0 and sig[0] < mn + 400
    assert live >= 20
    # (155) the cross factor at the top node (j = 1: one point a of the odd half A, the rest B1 in the other half), exact in F2[u]:
    #   sum_a prod_(b in B1) (y_a + y_b) = sum_k e_(|B1|-k)(B1) p_k(A),  p_k(A) = w0^k except p3 = w0^3 + sigma3(A) (|A| odd)
    # so m = 3 factors through eta, and m = 5 fails by exactly sigma3(A) W_(4,1); the defect sits > 3d below trop, and is 0 when |A| = 1
    ident = collections.Counter()
    defect_gap = collections.Counter()
    tries = 0
    while (sum(defect_gap.values()) < 16 or {k[2] for k in defect_gap} != {1, 2} or not any(k[1] == 3 for k in defect_gap)) and tries < 20000:
        tries += 1
        N = 7 if tries % 2 else 9
        js = [j << rnd.choice([0, 1]) for j in rnd.sample(range(rnd.choice([16, 32])), N)]
        bit, I0, I1 = split_halves([1 + 4 * j for j in js])
        d = 1 << bit
        y = {j: ubox(1 + 4 * j) for j in js}
        for A0, B0 in ((I0, I1), (I1, I0)):
            A = [js[i] for i in A0]
            Bh = [js[i] for i in B0]
            if len(A) % 2 == 0 or len(Bh) < 2:
                continue
            w0 = 0
            for a in A:
                w0 ^= y[a]
            s3 = 0
            for T in itertools.combinations(A, 3):
                s3 ^= uV([y[t] for t in T])
            for B in itertools.combinations(Bh, 2):          # m = 3: sum_a V(a, b, c) = V(b, c)(w0 + y_b)(w0 + y_c)
                lhs = 0
                for a in A:
                    lhs ^= uV([y[a]] + [y[j] for j in B])
                assert lhs == umul(uV([y[j] for j in B]), umul(w0 ^ y[B[0]], w0 ^ y[B[1]]))
            ident[3] += 1
            if len(Bh) < 4:
                continue
            c2 = y[Bh[0]]
            eta = w0 ^ c2
            x = {j: y[j] ^ c2 for j in Bh}
            W = [0] * 5
            S = 0
            for B in itertools.combinations(Bh, 4):
                vb = uV([x[j] for j in B])
                e = uesym([x[j] for j in B])
                for i in range(5):
                    W[i] ^= umul(vb, e[i])
                for a in A:
                    S ^= uV([y[a]] + [y[j] for j in B])
            defect = umul(s3, W[1])
            pred = defect
            for k in range(5):
                pred ^= umul(upow(eta, k), W[4 - k])
            assert pred == S                                  # m = 5: S = sum_k eta^k W_(4,4-k) + sigma3(A) W_(4,1)
            ident[5] += 1
            if S == 0 or W[0] == 0:
                continue
            trop = uord(umul(upow(eta, 4), W[0]))
            exc = uord(S) - trop
            if exc == 0:
                continue
            assert exc == 2 * d - 1 and uord(eta) == d
            assert umul(upow(eta, 4), W[0]) ^ umul(upow(eta, 2), W[2]) != 0
            assert uord(umul(upow(eta, 4), W[0]) ^ umul(upow(eta, 2), W[2])) == uord(S)     # the lead pair carries (claim 152)
            if len(A) == 1:
                assert s3 == 0
            else:
                assert N == 9 and uord(s3) >= 6 * d and uord(defect) - trop > 3 * d and uord(defect) - uord(S) >= 4 * d + 1
            defect_gap[(N, len(A), d)] += 1
    assert all(n_ == 9 for (n_, la, _) in defect_gap if la == 3) and {k[2] for k in defect_gap} == {1, 2}
    # (156) the m = 3 lead pair at r = 0: Tie0 = t Gamma^2 (even eta-order), carrier S H_eta^2/eps exact, excess 2d - 1
    eps = lmk(2)
    epsi1 = linv(eps)
    x2 = lmk(3)
    x2i = linv(x2)
    def xq(k):
        b, r_ = (x2 if k >= 0 else x2i), lmk(1)
        for _ in range(abs(k)):
            r_ = lmul(r_, b)
        return r_
    def GHq(J):
        G = Gh = (None, 0)
        for j in J:
            G, Gh = ladd(G, xq(j)), ladd(Gh, xq(-j))
        return G, ladd(G, Gh)
    sq = lambda a: lmul(a, a)
    done = collections.Counter()
    tries = 0
    while sum(done.values()) < 24 and tries < 5000:
        tries += 1
        b = rnd.choice([0, 1])
        d = 1 << b
        # K0: odd number of classes = 0 mod 2^(b+1); K1' = 2^b mod 2^(b+2) and K1'' = 3*2^b mod 2^(b+2), two each
        K0 = [d * m for m in rnd.sample(range(0, 40, 2), rnd.choice([1, 3]))]
        K1a = [d * m for m in rnd.sample(range(1, 60, 4), 2)]
        K1b = [d * m for m in rnd.sample(range(3, 60, 4), 2)]
        G1, H1 = GHq(K1a)
        G2, H2_ = GHq(K1b)
        S = ladd(G1, G2)
        if S[1] == 0 or G2[1] == 0 or S[0] != G2[0] + 2 * d:
            continue                                   # fold-critical: k = delta_1 = 2d at K1's node
        Gc, Hc = GHq([K1a[0], K1b[0]])
        Ge, He = GHq(K0 + [K1a[0]])
        assert Ge[0] == d and He[0] == 2 * d and Gc[0] == 2 * d and (Hc[1] == 0 or Hc[0] >= 6 * d)
        trop = S[0] + 2 * d
        tie = ladd(lmul(G2, sq(Gc)), lmul(S, sq(Ge)))
        assert tie[1] == 0 or (tie[0] - trop) % (2 * d) == 0 and tie[0] >= trop + 2 * d
        carrier = lmul(lmul(S, sq(He)), epsi1)
        assert carrier[0] == trop + 2 * d - 1
        other = lmul(lmul(G2, sq(Hc)), epsi1)
        assert other[1] == 0 or other[0] > carrier[0]
        R = ladd(ladd(tie, carrier), other)
        assert R[0] == trop + 2 * d - 1
        done[d] += 1
    print(f"(154)-(157) sigma_m = (sum_B prod Z_ab)^2 on {live} live sums; m = 3 lead pair at r = 0: tie of even eta-order >= trop + 2d, carrier exact "
          f"at trop + 2d - 1 ({dict(done)}); cross factor identities m = 3, 5 ({dict(ident)}), m = 5 excess cases by (N, |A|, d) "
          f"{dict(sorted(defect_gap.items()))}, defect > 3d below trop where nonzero [{time.time() - t0:.0f} s]")

# ---- claims (158)-(162): sigma_3 and tau_3 as root multiplicities; the m = 3 law at every node; m = 5; g_1 ----
def fold_engine_claims(t0):
    rnd = random.Random(158)
    SH = 3000                                         # Laurent polynomials over F2 as ints, bit i = x^(i - SH)

    def mono(e):
        return 1 << (e + SH)

    def lm(a, b):
        r = 0
        while a:
            lo = a & -a
            r ^= b << (lo.bit_length() - 1)
            a ^= lo
        return r >> SH

    def gp(J, k=1):
        s = 0
        for j in J:
            s ^= mono(k * j)
        return s

    one, xx = mono(0), mono(1)
    eps = xx ^ one
    mult = poly_mult_at_one                           # the shift x^SH does not move the multiplicity at x = 1

    def M3(J):                                        # ord sigma_3 = mult M3 - 1
        g, gh = gp(J), gp(J, -1)
        return lm(xx, gp(J, 3) ^ lm(g, lm(g, g))) ^ gh ^ lm(g, lm(gh, gh))

    def Mtau(J):                                      # ord tau_3 (centred) = mult Mtau - 2
        g, gh = gp(J), gp(J, -1)
        g2, gh2 = lm(g, g), lm(gh, gh)
        return lm(mono(2), gp(J, 5) ^ lm(lm(g2, g2), g)) ^ gp(J, -3) ^ lm(g, lm(gh2, gh2))

    def C02(K0, K1, k=1):                             # the m = 3, j = 1 inner sum: ord S_1 = mult(eps C0 + C2) - 1
        g0, g1 = gp([j // k for j in K0]), gp([j // k for j in K1])
        h0 = g0 ^ gp([j // k for j in K0], -1)
        h1 = g1 ^ gp([j // k for j in K1], -1)
        g13, g1h = gp([j // k for j in K1], 3), gp([j // k for j in K1], -1)
        C0 = lm(lm(g0, g0), g1) ^ lm(g0, lm(g1, g1)) ^ g13 ^ lm(g1, lm(g1, g1))
        C2 = lm(g1, lm(h0, h0)) ^ lm(g0, lm(h1, h1)) ^ g13 ^ g1h ^ lm(g1, lm(h1, h1))
        return C0, C2

    def halves(J):
        bit = 0
        while len({(j >> bit) & 1 for j in J}) == 1:
            bit += 1
        A = [j for j in J if not (j >> bit) & 1]
        B = [j for j in J if (j >> bit) & 1]
        return 1 << bit, A, B

    def psum(ys, k):
        s = 0
        for v in ys:
            s ^= upow(v, k)
        return s

    def sigma_direct(ys, m):
        s = 0
        for B in itertools.combinations(ys, m):
            s ^= uV(list(B))
        return s

    # (158) sigma_3 = P3 + P1^3, sigma_5 = P5^2 + P3 P7 + P1 P3^3 + P1^2 P3 P5 + P1^3 P7 + P1^5 P5 + P1^7 P3 + P1^10 (n odd), both 0 (n even);
    #       ord sigma_3 = mult M3 - 1 and ord tau_3 = mult Mtau - 2 (centred points)
    for n in (4, 5, 6, 7, 8, 9):
        ys = [ubox(1 + 4 * j) for j in rnd.sample(range(24), n)]
        P = {k: psum(ys, k) for k in (1, 3, 5, 7)}
        s3, s5 = sigma_direct(ys, 3), sigma_direct(ys, 5)
        if n % 2 == 0:
            assert s3 == 0 and s5 == 0
        else:
            p1 = P[1]
            assert s3 == P[3] ^ upow(p1, 3)
            f5 = (umul(P[5], P[5]) ^ umul(P[3], P[7]) ^ umul(p1, upow(P[3], 3)) ^ umul(umul(upow(p1, 2), P[3]), P[5])
                  ^ umul(upow(p1, 3), P[7]) ^ umul(upow(p1, 5), P[5]) ^ umul(upow(p1, 7), P[3]) ^ upow(p1, 10))
            assert s5 == f5
    closed = 0
    for _ in range(60):
        J = rnd.sample(range(rnd.choice([16, 32, 64])), rnd.choice([3, 5, 7, 9]))
        ys = [ubox(1 + 4 * j) for j in J]
        c = 0
        for v in ys:
            c ^= v
        ws = [v ^ c for v in ys]
        t3 = 0
        for B in itertools.combinations(ws, 3):
            t3 ^= umul(uV(list(B)), uesym(list(B))[2])
        assert uord(sigma_direct(ys, 3)) == mult(M3(J)) - 1 and uord(t3) == mult(Mtau(J)) - 2
        closed += 1
    # (159) the inner sum S_1 = sum_(a in K0, b<c in K1) V(a, b, c) in closed form, the shift identity, and the t = x^d count
    s1chk = shiftchk = 0
    for _ in range(40):
        J = rnd.sample(range(rnd.choice([16, 32, 64])), rnd.choice([5, 7, 9]))
        d, A, B = halves(J)
        K0, K1 = (A, B) if len(A) % 2 else (B, A)
        y = {j: ubox(1 + 4 * j) for j in J}
        S1 = 0
        for a in K0:
            for b, c in itertools.combinations(K1, 2):
                S1 ^= uV([y[a], y[b], y[c]])
        C0, C2 = C02(K0, K1)
        assert uord(S1) == mult(lm(eps, C0) ^ C2) - 1
        s1chk += 1
    for _ in range(30):
        d = 1 << rnd.choice([1, 2, 3])
        r = rnd.randrange(1, d)
        J0 = [d * m for m in rnd.sample(range(24), rnd.choice([5, 7, 9]))]
        _, A, B = halves(J0)
        K0, K1 = (A, B) if len(A) % 2 else (B, A)
        C0r, C2r = C02([j + r for j in K0], [j + r for j in K1])
        C00, C20 = C02(K0, K1)
        assert lm(mono(r), lm(eps, C0r) ^ C2r) == C20 ^ lm(mono(4 * r + 1) ^ one, C00)
        shiftchk += 1
    law = collections.Counter()
    for _ in range(400):
        d0 = 1 << rnd.choice([0, 1, 2])
        r0 = rnd.randrange(d0)
        J = [r0 + d0 * m for m in rnd.sample(range(rnd.choice([16, 32])), rnd.choice([5, 7, 9, 11]))]
        d, A, B = halves(J)
        r = J[0] % d
        K0, K1 = (A, B) if len(A) % 2 else (B, A)
        if len(K1) < 2:
            continue
        T = mult(gp(K1)) + 2 * d
        beta = mult(gp(K1)) // (2 * d)                 # g1 = x^r t B(t^2), t = x^d: mult_x = 2 d beta
        if r == 0:
            C0t, C2t = C02(K0, K1, d)
            m0, m2 = mult(C0t), mult(C2t)
            assert m2 == 2 * beta + 4
            assert m0 == 2 * beta + 2 if (beta % 2 == 0 or beta == 1) else m0 >= 2 * beta + 4
        C0, C2 = C02(K0, K1)
        oS = mult(lm(eps, C0) ^ C2) - 1
        crit = beta % 2 == 1 and beta >= 3
        if crit:                                       # beta odd >= 3: K1's top chord is 2d and it is even|even fold-critical there
            assert halves(K1)[0] == 2 * d and len(halves(K1)[1]) % 2 == 0
        assert oS - T == (2 * d - 1 if crit else 0)
        law[(d, crit, r > 0)] += 1
    # [T] the bound Q' >= P1' + 6d of claim 156's caveat fails when both halves of K1 are fold-critical at 4d; the excess is still 2d - 1
    caveat = 0
    tries = 0
    while caveat < 3 and tries < 20000:
        tries += 1
        J = rnd.sample(range(64), 9)
        d, A, B = halves(J)
        K0, K1 = (A, B) if len(A) % 2 else (B, A)
        if len(K1) != 8:
            continue
        beta = mult(gp(K1)) // (2 * d)
        if not (beta % 2 == 1 and beta >= 3):
            continue
        _, K1a, K1b = halves(K1)
        if len(K1a) != 4:
            continue
        dl, Ka, Kb = halves(K1a)
        if dl != 4 * d or len(Ka) % 2 or mult(gp(K1a)) <= min(mult(gp(Ka)), mult(gp(Kb))):
            continue
        q, p1 = cluster_Q([ubox(1 + 4 * j) for j in K1a])
        C0, C2 = C02(K0, K1)
        assert uord(q) - uord(p1) == 4 * d and mult(lm(eps, C0) ^ C2) - 1 - (mult(gp(K1)) + 2 * d) == 2 * d - 1
        caveat += 1
    assert caveat == 3
    # (160) sigma_3 at every node of an odd cluster: sigma_3(K) = sigma_3(K0) + S_1, no cancellation, ord = 0 or -1 mod 2 delta_K, excess 0 or 2d - 1
    for _ in range(4):
        J = rnd.sample(range(32), rnd.choice([5, 7]))
        y = {j: ubox(1 + 4 * j) for j in J}
        d, A, B = halves(J)
        K0, K1 = (A, B) if len(A) % 2 else (B, A)
        S1 = S2 = 0
        for a in K0:
            for b, c in itertools.combinations(K1, 2):
                S1 ^= uV([y[a], y[b], y[c]])
        for a, a2 in itertools.combinations(K0, 2):
            for b in K1:
                S2 ^= uV([y[a], y[a2], y[b]])
        assert S2 == 0 and sigma_direct([y[j] for j in K1], 3) == 0
        assert sigma_direct([y[j] for j in J], 3) == sigma_direct([y[j] for j in K0], 3) ^ S1
    nodes = collections.Counter()
    g1tab = collections.Counter()
    for _ in range(150):
        J = rnd.sample(range(rnd.choice([32, 64])), rnd.choice([5, 7, 9, 11, 13]))
        K = J
        spine_lead = None
        while len(K) >= 3:
            d, A, B = halves(K)
            K0, K1 = (A, B) if len(A) % 2 else (B, A)
            oK = mult(M3(K)) - 1
            o0 = mult(M3(K0)) - 1 if len(K0) >= 3 and M3(K0) else None
            C0, C2 = C02(K0, K1)
            oS = mult(lm(eps, C0) ^ C2) - 1
            T = mult(gp(K1)) + 2 * d
            assert o0 != oS and oK == (oS if o0 is None else min(o0, oS))
            assert oK % (2 * d) in (0, 2 * d - 1)
            trop = T if o0 is None else min(o0, T)
            exc = oK - trop
            assert exc in (0, 2 * d - 1) and (exc == 0 or (o0 is None or o0 > T))
            nodes[exc and 1] += 1
            lead = mult(gp(K1)) + 4 * d                  # the tau spine lead s eta^4 at this node
            spine_lead = lead if spine_lead is None else min(spine_lead, lead)
            K = K0
        # (162) g_1 = ord tau_3 - ord sigma_3 = mult Mtau - mult M3 - 1 >= 1
        s3, t3 = mult(M3(J)) - 1, mult(Mtau(J)) - 2
        assert s3 <= spine_lead - 1 and t3 >= spine_lead and t3 - s3 >= 1
        g1tab[t3 - s3] += 1
    # (161) [T] m = 5, j = 1: the fold-critical half is odd|odd at 2d (beta = 1); W gaps (2d, 2d, 4d, >= 8d); the odd pair eta^3 W1 + eta W3 ties
    m5 = collections.Counter()
    tries = 0
    while sum(m5.values()) < 8 and tries < 20000:
        tries += 1
        sh = rnd.choice([0, 1])
        J = [j << sh for j in rnd.sample(range(16), 7)]
        d, A, B = halves(J)
        K0, K1 = (A, B) if len(A) % 2 else (B, A)
        if len(K1) < 4:
            continue
        y = {j: ubox(1 + 4 * j) for j in J}
        w0 = 0
        for a in K0:
            w0 ^= y[a]
        c2 = y[K1[0]]
        eta = w0 ^ c2
        xr = {j: y[j] ^ c2 for j in K1}
        W = [0] * 5
        for Bq in itertools.combinations(K1, 4):
            vb = uV([xr[j] for j in Bq])
            e = uesym([xr[j] for j in Bq])
            for i in range(5):
                W[i] ^= umul(vb, e[i])
        if W[0] == 0 or W[2] == 0 or uord(W[2]) - uord(W[0]) != 2 * d:
            continue
        S = 0
        for k in range(5):
            S ^= umul(upow(eta, k), W[4 - k])
        trop = 4 * d + uord(W[0])
        odd = umul(upow(eta, 3), W[1]) ^ umul(eta, W[3])
        lead = umul(upow(eta, 4), W[0]) ^ umul(upow(eta, 2), W[2])
        assert mult(gp(K1)) // d == 2 and len(halves(K1)[1]) % 2 == 1 and halves(K1)[0] == 2 * d     # beta = 1: odd|odd at 2d
        assert [uord(W[k]) - uord(W[0]) for k in (1, 2, 3)] == [2 * d, 2 * d, 4 * d] and (W[4] == 0 or uord(W[4]) - uord(W[0]) >= 8 * d)
        assert uord(umul(upow(eta, 3), W[1])) == trop + d == uord(umul(eta, W[3])) and uord(odd) >= trop + 2 * d
        assert uord(S) == uord(lead) == trop + 2 * d - 1
        m5[d] += 1
    assert set(m5) == {1, 2}
    print(f"(158)-(162) sigma_3 = P3 + P1^3, sigma_5 by Hankel, both 0 on even sets; sigma_3, tau_3 as multiplicities ({closed} sets); S_1 closed form "
          f"({s1chk}), shift identity ({shiftchk}); S_1 excess law {dict(sorted(law.items()))}; caveat counterexamples {caveat}; sigma_3 at every "
          f"spine node (excess 0 / 2d - 1: {dict(nodes)}); g_1 {dict(sorted(g1tab.items()))}; m = 5 critical {dict(m5)} [{time.time() - t0:.0f} s]")


# ---- claims (163)-(167): centred power sums down the odd spine; g_1 >= 1 and g_2 >= 1 ----
def power_chain_claims(t0):
    rnd = random.Random(163)
    SH = 3000

    def mono(e):
        return 1 << (e + SH)

    def lm(a, b):
        r = 0
        while a:
            lo = a & -a
            r ^= b << (lo.bit_length() - 1)
            a ^= lo
        return r >> SH

    def gp(J, k=1, q=1):
        s = 0
        for j in J:
            s ^= mono(k * (j // q))
        return s

    one = mono(0)
    mult = poly_mult_at_one

    def halves(J):
        bit = 0
        while len({(j >> bit) & 1 for j in J}) == 1:
            bit += 1
        return 1 << bit, [j for j in J if not (j >> bit) & 1], [j for j in J if (j >> bit) & 1]

    def odd_even(J):
        d, A, B = halves(J)
        return (d, A, B) if len(A) % 2 else (d, B, A)

    def esum(J):
        s = 0
        for j in J:
            s ^= ubox(1 + 4 * j)
        return s

    def cpow(J, k):                                   # F_k: k-th power sum of the centred Box points
        y = [ubox(1 + 4 * j) for j in J]
        c = 0
        for v in y:
            c ^= v
        s = 0
        for v in y:
            s ^= upow(v ^ c, k)
        return s

    def sigma5_direct(ys):
        t = 0
        for B in itertools.combinations(ys, 5):
            t ^= uV(list(B))
        return t

    def Mtau(J):
        g, gh = gp(J), gp(J, -1)
        g2, gh2 = lm(g, g), lm(gh, gh)
        return lm(mono(2), gp(J, 5) ^ lm(lm(g2, g2), g)) ^ gp(J, -3) ^ lm(g, lm(gh2, gh2))

    def UV(K0, K1, q=1):                              # the tau inner sum: Mtau(K) + Mtau(K0) = x^2 U + V
        g0, g1 = gp(K0, 1, q), gp(K1, 1, q)
        h0, h1 = gp(K0, -1, q), gp(K1, -1, q)
        g04, h14, h04 = lm(lm(g0, g0), lm(g0, g0)), lm(lm(h1, h1), lm(h1, h1)), lm(lm(h0, h0), lm(h0, h0))
        g14 = lm(lm(g1, g1), lm(g1, g1))
        U = gp(K1, 5, q) ^ lm(g04, g1) ^ lm(g0, g14) ^ lm(g14, g1)
        V = gp(K1, -3, q) ^ lm(g0, h14) ^ lm(g1, h04) ^ lm(g1, h14)
        return U, V

    # (163) [P] the power-sum single-cluster law: ord P_m(E - c) >= ord P1(E) + (m - 1) delta / 2 for an even cluster E, c in E
    law = 0
    for _ in range(200):
        E = rnd.sample(range(rnd.choice([16, 32, 64])), rnd.choice([2, 4, 6, 8]))
        dl = halves(E)[0]
        p1 = uord(esum(E))
        for c in rnd.sample(E, 2):
            yc = ubox(1 + 4 * c)
            for m in range(1, 10):
                pm = 0
                for j in E:
                    pm ^= upow(ubox(1 + 4 * j) ^ yc, m)
                assert pm == 0 or 2 * uord(pm) >= 2 * p1 + (m - 1) * dl
        law += 1
    # (164) [P] S_k = F_k(K) + F_k(K0) >= ord s + (k - 1) d for odd k; S_5 = ord s + 4d exactly (closed form, t-count, shift)
    sk = collections.Counter()
    tcount = shift = 0
    for _ in range(150):
        d0 = 1 << rnd.choice([0, 1, 2])
        r0 = rnd.randrange(d0)
        J = [r0 + d0 * m for m in rnd.sample(range(rnd.choice([16, 32])), rnd.choice([3, 5, 7, 9, 11]))]
        d, K0, K1 = odd_even(J)
        r = J[0] % d
        o = uord(esum(K1))
        rel = []
        for k in (5, 7, 9, 11):
            S = cpow(J, k) ^ (cpow(K0, k) if len(K0) > 1 else 0)
            assert uord(S) >= o + (k - 1) * d
            rel.append((uord(S) - o) // d)
        assert rel[0] == 4 and rel[1] in (6, 7) and rel[2] == 8 and rel[3] in (10, 11)
        sk[tuple(rel)] += 1
        U, V = UV(K0, K1)
        MS = Mtau(J) ^ Mtau(K0)
        assert MS == lm(mono(2), U) ^ V and mult(MS) - 2 == o + 4 * d
        beta = mult(gp(K1)) // (2 * d)
        if r == 0:
            Ut, Vt = UV(K0, K1, d)
            assert mult(Ut) == 2 * beta + 4 and mult(Ut ^ Vt) >= 2 * beta + 8
            tcount += 1
        else:
            U0, V0 = UV([j - r for j in K0], [j - r for j in K1])
            assert lm(mono(3 * r), MS) == (U0 ^ V0) ^ lm(mono(8 * r + 2) ^ one, U0)
            shift += 1
    # (165) [P] g_1 >= 1: ord tau_3 >= min_nu (ord s_nu + 4 d_nu) > ord sigma_3; (166) [P given o026qn 54d] F7 > F5, so g_2 >= 1
    sets = [[1, 65, 4, 20, 36, 52, 0, 32, 8]] + [rnd.sample(range(rnd.choice([32, 64, 128])), rnd.choice([5, 7, 9, 11, 13])) for _ in range(300)]
    g1g2 = collections.Counter()
    ties = collections.Counter()
    for J in sets:
        K = J
        lead = None
        while len(K) >= 3:
            d, K0, K1 = odd_even(K)
            ell = uord(esum(K1)) + 4 * d
            lead = ell if lead is None else min(lead, ell)
            f5, f7 = uord(cpow(K, 5)), uord(cpow(K, 7))
            f50 = uord(cpow(K0, 5)) if len(K0) > 1 else None
            assert f7 - f5 >= d                                              # H'(K): F7 >= F5 + delta_K
            if f50 == ell:
                assert f5 - ell == d                                         # the carry: a tie moves by the shallower chord
                ties[d] += 1
            else:
                assert f5 == (ell if f50 is None else min(ell, f50))
            K = K0
        s3, t3 = uord(cpow(J, 3)), uord(cpow(J, 5))
        assert t3 == mult(Mtau(J)) - 2 and t3 >= lead and s3 <= lead - 1
        f3, f5, f7 = cpow(J, 3), cpow(J, 5), cpow(J, 7)
        s5 = umul(f5, f5) ^ umul(f3, f7)
        ys = [ubox(1 + 4 * j) for j in J]
        if len(J) <= 9:
            assert s5 == sigma5_direct(ys)
        assert uord(f7) > uord(f5) > uord(f3)
        g2 = uord(s5) - s3 - t3
        assert g2 >= 1
        # (167) [T] the next Hankel step: tau_5 = F5 r4 + F7^2, r4 = F9 + F3^3, sigma_5 = F5^2 + F3 F7; g_3 = ord tau_5 + ord sigma_3 - ord sigma_5 - ord tau_3
        r4 = cpow(J, 9) ^ upow(f3, 3)
        t5 = umul(f5, r4) ^ umul(f7, f7)
        g3 = uord(t5) + s3 - uord(s5) - t3 if t5 else None
        assert g3 is None or g3 >= 1
        g1g2[(min(t3 - s3, 3), min(g2, 3), None if g3 is None else min(g3, 3), uord(r4) > uord(f7))] += 1
    assert sum(ties.values()) >= 8
    print(f"(163)-(167) power-sum single-cluster law ({law} clusters); spine inner sums S_5..S_11 / d above ord s {dict(sorted(sk.items()))}, tau inner sum "
          f"t-count ({tcount}) and shift ({shift}); ties carried by d {dict(sorted(ties.items()))}; (g1, g2, g3, r4 > F7) capped at 3 "
          f"{dict(sorted(g1g2.items(), key=str))} [{time.time() - t0:.0f} s]")


# ---- claims (168)-(172): the N = 7 Hankel-minor target of o026qn claim 40 against g_3; node Hankels down the odd spine ----
def node_hankel_claims(t0):
    rnd = random.Random(168)

    def halves(J):
        bit = 0
        while len({(j >> bit) & 1 for j in J}) == 1:
            bit += 1
        A = [j for j in J if not (j >> bit) & 1]
        B = [j for j in J if (j >> bit) & 1]
        return (1 << bit, A, B) if len(A) % 2 else (1 << bit, B, A)

    def cpows(J, ks):
        y = [ubox(1 + 4 * j) for j in J]
        c = 0
        for v in y:
            c ^= v
        out = {}
        for k in ks:
            s = 0
            for v in y:
                s ^= upow(v ^ c, k)
            out[k] = s
        return out

    def cl(a, b):
        r = 0
        while a:
            lo = a & -a
            r ^= b << (lo.bit_length() - 1)
            a ^= lo
        return r

    KS = (3, 5, 7, 9)
    # (168) units: o026qn's Box polynomials are x-polynomials and ord1 is the order at x = 1 (eps-order), twice the u-order
    units = 0
    for _ in range(12):
        J = rnd.sample(range(64), 7)
        ks = [1 + 4 * j for j in J]
        H = (max(ks) - 1) // 2
        bb = [((1 << k) - 1) << (H - (k - 1) // 2) for k in ks]
        bbar = 0
        for t_ in bb:
            bbar ^= t_
        w = [t_ ^ bbar for t_ in bb]
        P = {}
        pw = [1] * 7
        for m in range(1, 10):
            pw = [cl(p_, v_) for p_, v_ in zip(pw, w)]
            s_ = 0
            for p_ in pw:
                s_ ^= p_
            P[m] = s_
        s5x = cl(P[3], P[7]) ^ cl(P[5], P[5])
        U5x = cl(P[3], P[9]) ^ cl(P[5], P[7]) ^ cl(cl(P[3], P[3]), cl(P[3], P[3]))
        F = cpows(J, KS)
        s5 = umul(F[3], F[7]) ^ umul(F[5], F[5])
        U5 = umul(F[3], F[9]) ^ umul(F[5], F[7]) ^ upow(F[3], 4)
        gx = poly_mult_at_one(U5x) - poly_mult_at_one(s5x)
        assert gx == 2 * (uord(U5) - uord(s5)) and gx >= 2
        units += 1
    # (169)-(172) on N = 7, 9, 11
    eqv = collections.Counter()
    nodeq = collections.Counter()
    piece = collections.Counter()
    for _ in range(240):
        N = rnd.choice([7, 7, 9, 11])
        J = rnd.sample(range(rnd.choice([32, 64, 128])), N)
        F = cpows(J, KS)
        a, b, c = uord(F[3]), uord(F[5]), uord(F[7])
        s5 = umul(F[3], F[7]) ^ umul(F[5], F[5])
        U5 = umul(F[3], F[9]) ^ umul(F[5], F[7]) ^ upow(F[3], 4)
        r4 = F[9] ^ upow(F[3], 3)
        t5 = umul(F[5], r4) ^ umul(F[7], F[7])
        assert umul(F[3], t5) ^ umul(F[5], U5) == umul(F[7], s5)          # (169) F3 tau5 + F5 U5 = F7 sigma5
        gap = uord(U5) - uord(s5)
        g3 = uord(t5) + a - uord(s5) - b
        assert c > b and gap >= min(c - b, g3) and g3 >= min(gap, c - b) and gap >= 1 and g3 >= 1
        eqv[(min(gap, 3), min(g3, 3))] += 1
        # (170) node Hankels: F_k = sum_nu S_k(nu); sigma5 = sum D(nu) + sum X(nu, mu); U5 = sum DU(nu) + sum XU(nu, mu), DU including S3^4
        K = J
        S, ds, crit = [], [], []
        while len(K) >= 3:
            d, K0, K1 = halves(K)
            FK, F0 = cpows(K, KS), cpows(K0, KS)
            Sn = {k: FK[k] ^ F0[k] for k in KS}
            s1 = 0
            for j in K1:
                s1 ^= ubox(1 + 4 * j)
            o = uord(s1)
            beta = poly_mult_at_one(sum(1 << j for j in K1)) // (2 * d)
            cr = beta % 2 == 1 and beta >= 3
            for k in KS:                                                       # (171) the S_k law
                ex = 2 * d - 1 if (cr and k % 4 == 3) else 0
                assert uord(Sn[k]) == o + (k - 1) * d + ex
            yK = [ubox(1 + 4 * j) for j in K]
            cK = 0
            for v in yK:
                cK ^= v
            Y = [ubox(1 + 4 * j) ^ cK for j in K1] + [s1]                     # the node's point set: centred, |K1| + 1 points
            PY = {k: 0 for k in KS}
            for v in Y:
                for k in KS:
                    PY[k] ^= upow(v, k)
            c7 = umul(umul(F0[3], F0[3]), s1) ^ umul(F0[5], upow(s1, 2)) ^ umul(F0[3], upow(s1, 4))
            assert Sn[3] == PY[3] and Sn[5] == PY[5] and Sn[9] == PY[9] and Sn[7] == PY[7] ^ c7
            Dn = umul(Sn[3], Sn[7]) ^ umul(Sn[5], Sn[5])
            Un = umul(Sn[3], Sn[9]) ^ umul(Sn[5], Sn[7]) ^ upow(Sn[3], 4)
            assert (Dn == 0 and Un == 0) or (Dn and uord(Un) >= uord(Dn) + d)  # the node inequality, one chord deep
            nodeq[(d, Dn == 0)] += 1
            S.append(Sn)
            ds.append(d)
            crit.append(cr)
            K = K0
        D = [umul(x[3], x[7]) ^ umul(x[5], x[5]) for x in S]
        DU = [umul(x[3], x[9]) ^ umul(x[5], x[7]) ^ upow(x[3], 4) for x in S]     # the node's own U5 (F3^4 = sum_nu S3^4)
        X, XU = {}, {}
        for i, j in itertools.combinations(range(len(S)), 2):              # i above j: d_i < d_j
            X[(i, j)] = umul(S[i][3], S[j][7]) ^ umul(S[j][3], S[i][7])
            XU[(i, j)] = (umul(S[i][3], S[j][9]) ^ umul(S[j][3], S[i][9]) ^ umul(S[i][5], S[j][7]) ^ umul(S[j][5], S[i][7]))
            assert uord(X[(i, j)]) == uord(S[j][3]) + uord(S[i][7]) and uord(XU[(i, j)]) >= uord(X[(i, j)]) + 1
        tot = totU = 0
        for v in D + list(X.values()):
            tot ^= v
        for v in DU + list(XU.values()):
            totU ^= v
        assert tot == s5 and totU == U5
        ords = [uord(v) for v in D + list(X.values()) if v]
        o5 = uord(s5)
        assert min(ords) == o5 and ords.count(o5) == 1                         # sigma5's least piece is unique
        assert all(v == 0 or uord(v) >= o5 + 1 for v in DU)
        who = 'D' if any(v and uord(v) == o5 for v in D) else 'X'
        piece[(who, len(S), a + c == 2 * b)] += 1
    print(f"(169)-(172) claim 40's +2 is +1 in u ({units} sets); F3 tau5 + F5 U5 = F7 sigma5, (gap, g3) capped {dict(sorted(eqv.items()))}; "
          f"sigma5 carried by one node piece (kind, spine nodes, F3F7 ties F5^2) {dict(sorted(piece.items(), key=str))}; node inequality "
          f"(d, vanishing) {dict(sorted(nodeq.items(), key=str))} [{time.time() - t0:.0f} s]")


# ---- claims (173)-(176): the S_k law for every odd k; the pieces of sigma5 down the odd spine ----
def spine_law_claims(t0):
    rnd = random.Random(173)

    def halves(J):
        bit = 0
        while len({(j >> bit) & 1 for j in J}) == 1:
            bit += 1
        A = [j for j in J if not (j >> bit) & 1]
        B = [j for j in J if (j >> bit) & 1]
        return (1 << bit, A, B) if len(A) % 2 else (1 << bit, B, A)

    def cpows(J, ks):
        y = [ubox(1 + 4 * j) for j in J]
        c = 0
        for v in y:
            c ^= v
        out = {}
        for k in ks:
            s = 0
            for v in y:
                s ^= upow(v ^ c, k)
            out[k] = s
        return out

    def esum(J):
        s = 0
        for j in J:
            s ^= ubox(1 + 4 * j)
        return s

    def beta_of(K1, d):
        return poly_mult_at_one(sum(1 << j for j in K1)) // (2 * d)

    KO = (3, 5, 7, 9, 11, 13, 15)
    # (173) the S_k law, and (174) its mechanism at a fold-critical node
    law = collections.Counter()
    mech = 0
    for _ in range(300):
        d0 = 1 << rnd.choice([0, 1, 2])
        r0 = rnd.randrange(d0)
        J = [r0 + d0 * m for m in rnd.sample(range(rnd.choice([16, 32])), rnd.choice([3, 5, 7, 9, 11]))]
        d, K0, K1 = halves(J)
        s = esum(K1)
        o = uord(s)
        beta = beta_of(K1, d)
        crit = beta % 2 == 1 and beta >= 3
        FK, F0 = cpows(J, KO), cpows(K0, KO)
        for k in KO:
            Sk = FK[k] ^ F0[k]
            assert uord(Sk) == o + (k - 1) * d + (2 * d - 1 if crit and k % 4 == 3 else 0)
        law[(d, crit)] += 1
        if crit:
            yK = [ubox(1 + 4 * j) for j in J]
            cK = 0
            for v in yK:
                cK ^= v
            c1 = ubox(1 + 4 * K1[0])
            etap = c1 ^ cK
            xs = [ubox(1 + 4 * j) ^ c1 for j in K1]
            P = {m: 0 for m in range(1, 16)}
            for v in xs:
                for m in P:
                    P[m] ^= upow(v, m)
            dl, Ka, Kb = halves(K1)
            assert dl == 2 * d and len(Ka) % 2 == 0
            for m in range(3, 16):                                            # critical refinement of (163): P_m >= P1 + (m - 2) delta
                assert P[m] == 0 or uord(P[m]) >= o + (m - 2) * 2 * d
            L = P[3] ^ umul(s, upow(etap, 2))
            assert uord(L) == o + 4 * d - 1
            for k in KO:
                if k % 4 == 3:
                    rest = (FK[k] ^ F0[k]) ^ umul(upow(etap, k - 3), L)
                    assert rest == 0 or uord(rest) >= o + (k + 1) * d
            mech += 1
    # (175) the pieces of sigma5: X(i, j) = a_i + a_j + 4 d_i, the least X unique and through sigma3's node; critical D = S5^2
    piece = collections.Counter()
    for _ in range(200):
        J = rnd.sample(range(rnd.choice([32, 64, 128])), rnd.choice([7, 9, 11, 13]))
        K = J
        nodes = []
        while len(K) >= 3:
            d, K0, K1 = halves(K)
            FK, F0 = cpows(K, (3, 5, 7)), cpows(K0, (3, 5, 7))
            x = {k: FK[k] ^ F0[k] for k in (3, 5, 7)}
            beta = beta_of(K1, d)
            nodes.append((d, x, beta % 2 == 1 and beta >= 3))
            K = K0
        a = [uord(n[1][3]) for n in nodes]
        assert len(set(a)) == len(a)
        m = a.index(min(a))
        F = cpows(J, (3, 5, 7))
        s5 = umul(F[3], F[7]) ^ umul(F[5], F[5])
        X = {}
        for i, j in itertools.combinations(range(len(nodes)), 2):
            v = umul(nodes[i][1][3], nodes[j][1][7]) ^ umul(nodes[j][1][3], nodes[i][1][7])
            assert uord(v) == a[i] + a[j] + 4 * nodes[i][0]
            X[(i, j)] = uord(v)
        if X:
            least = min(X.values())
            who = [k for k, v in X.items() if v == least]
            assert len(who) == 1 and m in who[0]
        pcs = list(X.values())
        for i, (d, x, cr) in enumerate(nodes):
            D = umul(x[3], x[7]) ^ umul(x[5], x[5])
            if cr:
                assert uord(D) == 2 * uord(x[5]) == 2 * a[i] + 2
            elif D:
                assert uord(D) >= 2 * a[i] + 8 * d                             # [T]; 2 a + 4d is immediate
                if i != m and X:
                    assert uord(D) > least
            if D:
                pcs.append(uord(D))
        assert pcs.count(min(pcs)) == 1 and min(pcs) == uord(s5)
        if nodes[m][2]:
            assert uord(s5) == 2 * a[m] + 2                                    # sigma3's node critical: sigma5 = S5(m)^2
        piece[(len(nodes), nodes[m][2])] += 1
    print(f"(173)-(176) S_k law for k = 3..15 on {sum(law.values())} splits {dict(sorted(law.items()))}, critical mechanism eta'^(k-3) L "
          f"({mech}); sigma5 pieces: least X unique through sigma3's node, critical D = S5^2, least piece unique "
          f"(spine nodes, m critical) {dict(sorted(piece.items()))} [{time.time() - t0:.0f} s]")


if __name__ == "__main__":
    t0 = time.time()

    # (1) Theorem A: a toy where the carry wins, and the criterion on a named row
    for n in (64, 128):
        C = cyc(n)
        P = C.add(C.mono(1), C.scal(-1, C.mono(0)))  # pi = x - 1
        pw = [C.mono(0)]
        for _ in range(n + 5):
            pw.append(C.mul(pw[-1], P))
        f = C.add(pw[n + 5], C.scal(2, pw[3]))
        assert C.val(f) == n + 3 and C.val(pw[n + 5]) == n + 5
    fl, m2, mu, r1, _ = analyse(64, [1, 9, 17, 49, 69, 97, 101])
    assert (fl, m2, mu, r1) == (108, 152, 40, 20) and cyc(64).val(S1_zeta(64, [1, 9, 17, 49, 69, 97, 101])) == 152
    print(f"(1) Theorem A: pi^(n+5) + 2 pi^3 has v = n + 3; (1,9,17,49,69,97,101): m2 = 152 = v(S1), margin 40 (single carry at floor + 20) [{time.time() - t0:.0f} s]")

    # (2) Proposition B on single committees
    rnd = random.Random(2)
    eq = 0
    for n in (64, 128):
        for _ in range(40):
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in rnd.sample(range(n // 4), 5)]
            lB = 20 + emin(n, ks)
            vB = max(v2((a - b) % (2 * n)) for a, b in itertools.combinations(ks, 2))
            assert vB <= n.bit_length() - 2
            m2, Ns = newton(n, taylor(S1_poly(ks)))
            # the trimmed polynomial differs from V_B by a unit x^M: compare with the bound after re-basing at the true order
            assert m2 == lB == cyc(n).val(S1_zeta(n, ks)), (ks, m2, lB)
            rho = n // 2 ** (vB - 1) - 1
            assert all(N_ >= lB + (lB - j) * rho for N_, j, v in Ns), ks
            eq += min(Ns)[0] == lB + n - 2 ** (vB - 1)
    assert eq >= 50
    print(f"(2) Proposition B: convex carry bound on 80 committees; single-carry value attained on {eq} [{time.time() - t0:.0f} s]")

    # (3)-(5) the census sample at 64 and the named rows at 128
    rnd = random.Random(26)
    seen = {"below": 0, "beyond34": 0, "beyond_turn": 0}
    mu_any = []
    for N, cnt in ((7, 16), (9, 16), (11, 12), (13, 8), (15, 3)):
        for _ in range(cnt):
            js = sorted(rnd.sample(range(16), N))
            ks = [1 + 4 * j + 64 * rnd.randrange(2) for j in js]  # class order (sorted by j), lifted
            fl, m2, mu, r1, _ = analyse(64, ks)
            sk = m2 - fl
            m2u = newton(64, taylor(S1_poly([1 + 4 * j for j in js])))[0]
            sh = rnd.sample(ks, N)
            fl2, m2s, mus_, r1s, _ = analyse(64, sh)
            assert m2u == m2 == m2s == cyc(64).val(S1_zeta(64, ks)) == cyc(64).val(S1_zeta(64, sh)), (ks, m2, m2u)
            assert mu >= 20 and mus_ > 0, (ks, mu, mus_)
            mu_any.append(mus_)
            if sk < 48:
                assert mu >= 48 - sk  # Corollary T
                seen["below"] += 1
            else:
                assert mu >= 64 // 4 + 8 and r1 is not None and r1 > 0, (ks, mu, r1)
                seen["beyond34"] += 1
            seen["beyond_turn"] += sk >= 64
    for ks, skn in (([1 + 4 * j for j in range(15)], 80), ([1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57], 68),
                    ([1, 5, 17, 21, 25, 33, 37, 49, 53], 72), ([1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57], 44)):
        ks = sorted(ks, key=lambda k: k % 64)
        fl, m2, mu, r1, _ = analyse(64, ks)
        assert m2 - fl == skn and m2 == cyc(64).val(S1_zeta(64, ks)) and mu >= 20, (ks, m2 - fl, mu)
        if skn >= 48:
            assert mu >= 24 and r1 > 0
            seen["beyond34"] += 1
            seen["beyond_turn"] += skn >= 64
    assert seen["beyond34"] >= 8 and seen["beyond_turn"] >= 6
    print(f"(3)-(5) level 64 sample: {seen}; v(S1) = m2 = model in class order and in a shuffled order; class-order margins >= 20, "
          f"shuffled-order margins >= {min(mu_any)} [{time.time() - t0:.0f} s]")

    n = 128
    mus = []
    for js, ks in ROWS128:
        fl, m2, mu, r1, _ = analyse(n, ks)
        sk = m2 - fl
        cls = sorted(1 + 4 * (((k % n) - 1) // 4) for k in ks)
        assert newton(n, taylor(S1_poly(cls)))[0] == m2
        vals = {cyc(n).val(S1_zeta(n, o)) for o in (ks, ks[::-1], random.Random(len(ks)).sample(ks, len(ks)))}
        assert vals == {m2}, (ks, vals, m2)
        assert sk >= 96 and mu >= n // 4 + 8 and r1 is not None and r1 > 0, (ks, sk, mu, r1)
        mus.append((sk, mu))
    assert min(m for s, m in mus) == 40 and max(s for s, m in mus) == 208 and sum(1 for s, m in mus if s >= n) >= 8
    print(f"(4)-(5) level 128 rows: (skeleton, margin) {mus}; three orders agree [{time.time() - t0:.0f} s]")
    witt_claims(t0)
    collision_claims(t0)
    cherry_claims(t0)
    delta_claims(t0)
    twist_claims(t0)
    polygon_claims(t0)
    cluster_claims(t0)
    tau_claims(t0)
    sl2_claims(t0)
    recursion_claims(t0)
    block_claims(t0)
    restdom_claims(t0)
    parity_claims(t0)
    window_claims(t0)
    uniform_claims(t0)
    u_claims(t0)
    onset_claims(t0)
    pair_identity_claims(t0)
    band_claims(t0)
    interference_claims(t0)
    tournament_claims(t0)
    raised_minor_claims(t0)
    fold_claims(t0)
    gauss_claims(t0)
    raised_family_claims(t0)
    lower_piece_claims(t0)
    hensel_claims(t0)
    genfun_claims(t0)
    profile_claims(t0)
    excess_claims(t0)
    single_cluster_claims(t0)
    lucas_claims(t0)
    weighted_law_claims(t0)
    even_part_claims(t0)
    tie_anatomy_claims(t0)
    zfold_claims(t0)
    zchord_claims(t0)
    fold_engine_claims(t0)
    power_chain_claims(t0)
    node_hankel_claims(t0)
    spine_law_claims(t0)
    print("all claims pass.  The prize is not proved.")
