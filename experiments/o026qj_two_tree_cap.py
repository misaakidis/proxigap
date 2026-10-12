"""o026qj -- the cap lemma in the basic two-tree model M: committees that split a cherry sit strictly above the closed minimum (G2),
and Theorem 27.12's direction orders and cross terms hold for committee ratios (G3) (note KUMMER_TRACE_POINT_FORM_20261011.md, 27.5f).

Model as in o026qe (imported): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j), C_m = Box_(2m+1), D_n = x^n + x^-n; all orders are T-orders.
Every chord, C_m, D_n and y(j) lies in F_2[[T]], so a nonzero leading coefficient is 1 and two terms of equal order cancel.
Model M: K = C_1 + C_2 + {x}.  C_v = base_v + {e 2^beta_v + sum_(l in D_v) e_l 2^l} is a perfect tree (top level t_v = min D_v, cherry level
beta_v > max D_v); base_1 = 0, base_2 = 2^kappa; t_v >= kappa + 1, beta_v >= t_v + 2; the lone point x meets C_v at depth m_v < t_v.
b_v = 2^beta_v, mu_v = 2^m_v, k = 2^kappa.  Closed families: x plus two cherries -- the face (one cherry per tree) and the diagonal of
slot v at level d (two cherries of C_v crossing at d).  e_face = b_1 + b_2 + 4k + 2mu_1 + 2mu_2; g_l = 2^l, except g_t = 2^(t+1) - 1 at an
odd-led top (m_v = t_v - 1); f = sum_v sum_(l in D_v) g_l; Delta_v = b_v - b_w + 4(2^t_v - k) + 2(mu_v - mu_w);
delta_v = Delta_v + 2 sum_(l in D_v, l > t_v) 2^l.  A committee type fixes the points outside its half-open cherries H and sums over the
choices inside them.

Claims (each asserted below with counts).
  (1) [P] Product law y_a y_b = C_(a+b)^2 + D_(a-b)^2 / T; chord law y_a + y_b = D_(a-b) C_(a+b); D_(2^l) = T^(2^l);
      theta D_n = n D_n (the angle factor is flat under theta).
  (2) [P] Half-open row identity.  For rows [1, Y, Y^2, Y^3, Y^4] in any centre, row(p) + row(p') = eps [0, 1, eps, eps^2 + p p', eps^3],
      eps = y_p + y_p'; hence a type sum is prod_h eps_h * det(cherry rows, full-point rows).  [T] The naive leading term
      eps eta (p+q)^2 V(R)^2 gives the order of an H = 2 type only in a minority of types (counted), so the proof bounds all six terms.
  (3) [P] G2.  Odd |H| cancels (Theorem 24.3, re-checked here); even |H| forces x in B, H = 2 (x + full cherry + two halves) or H = 4.
      Every even-H type sum has order > e_face + min(f, delta_1, delta_2).  Proof data asserted: (a) centre x, Laplace along the cherry
      rows: the six digit bounds lb(i,j) are <= the exact term orders, and their minimum exceeds the ceiling
      min(e_face + b_1 + b_2 - 2, 4b_1 + 4mu_1, 4b_2 + 4mu_2) >= e_face + min(f, delta_1, delta_2); (b) H = 4: Leibniz on the cofactor of
      x's row gives ord >= sum E_i + min(E_i + 2mu_j + 3E_l) >= 8 b_min > ceiling; (c) the ceilings f <= b_1 + b_2 - 2 and
      e_face + delta_v <= 4b_v + 4mu_v; (d) the same digit inequalities on a parameter sweep (no series).
  (4) [P] G3.  (DO) For every face and top-diagonal direction at level l and every base committee: rho - 1 = T^(2^l) mod T^(2^l + 1),
      except at an odd-led top, where rho - 1 = T^(2^(l+1) - 1) mod T^(2^(l+1)); ord theta(rho - 1) = 2^(l+1) - 1 always.
      (CT) ord(M_T - 1) > sum_(i in T) g_i for |T| = 2, 3.  Linear-loss lemma: phi(S) = 1 + x^(e + sum_S s_i) has
      ord_pi(M_T(phi) - 1) >= sum_T (ord_pi(1 + x^(s_i)) - ord_pi(1 + x^e)), tight at |T| = 2.  Consequences: the face sum has order
      e_face + f, the top diagonal e_face + delta_v; a deeper diagonal splits into an even number of top diagonals of order E_d exactly,
      so it sits above E_d >= e_face + delta_v.
  (5) [P] In model M, ord sigma_5 = e_face + min(f, delta_1, delta_2) exactly; the families at the minimum are 1 or 3 (odd);
      valuation identity delta_1 + delta_2 - 2f = 2(2^t_1 + 2^t_2 - 4k - E), E the odd-led extras; e_C = e_face + min(0, Delta_1, Delta_2).
  (6) [T] Uniform law ord sigma_5 <= e~ + W_even - 1 on every configuration, with e~ = e_C; configurations with e_C < e_face included.
      [D] Patch for Delta_v < 0: min - Delta_v <= 2 sum_(l > t_v) 2^l < b_v + sum_(D_v) 2^l - 1 <= W_even - 1.
  (7) [P] Pair near-square: for cherries a = {p_a, z_a}, b = {p_b, z_b} with openings d_a = y_pa + y_za, d_b = y_pb + y_zb and D = y_pa + y_pb,
      prod_(p in a, q in b) (y_p + y_q) = Q (Q + d_a d_b), Q = D (D + d_a + d_b); and (y_pa + y_x)(y_za + y_x) = R_a (R_a + d_a), R_a = y_pa + y_x.
  (8) [P] G2 for r perfect cherry trees and one lone point x (every tree has a top level, beta_v >= t_v + 2, x outside every top
      ball): every even-H type sum has order > min over the trees v it touches of 4b_v + 4mu_v >= top_v >= m*.  Every Laplace term
      carries b_a + b_b + b_c plus one more cherry chord: unequal chords give >= 5B > 4B + 4mu_s, equal chords give >= 4B + 4mu_a + 2.
      Asserted: (a) the abstract sweep (every third placement), smallest margin 2; (b) exact type sums over 1, 2, 3 trees (H = 2) and
      four trees (H = 4), and digit bound <= exact Laplace term order; (c) faces and top diagonals keep their two-tree values.
  (9) [P] Several lone points (s odd).  A family with one lone point keeps its two-tree value; the family of three lone points X3
      plus a cherry of C_v has order e(X3) + b_v + 2 sum mu_v(x) + sum_(l in D_v, l > t) 2^l + g_t, where g_t = 2^t if an even
      number of X3 sits at depth t - 1, else g_t = min(2^(t+1) - 1, 2^(t+1) + 2 ord R_rest), R_rest the residue mass
      sum 1/(y_a + y_x) of the other lone points (so the odd-led extra is 2^t - 2^(e_2+1) when a lone point sits at depth e_2 < t - 1).
      Split types with one lone point satisfy (8) with mu_v(x).
  (10) [X] Per-type G2 fails for split types with three lone points (named set E).  [T] There the split family over the trees'
      level cubes has order 238 = 142 + 48 + 48, the split part 238, the closed part 152 = m*.
  (11) G2 for a general trie of cherries with one lone point x (N odd).  Refined family F(N, c0, c1): x plus a cherry of class
      c0 = (b, mu) on one side of the node N (depth d) and one of class c1 on the other.  [T] (the fold agent's [P]) its order is
      eps_c0 + eps_c1 + 2^(d+2) + w(B0) + w(B1), eps = b + 2mu, w = weighted code weight of the side's class set (levels in (d, beta),
      f_l = 2^l, or 2^(l+1) - 1 when x meets the side at depth l - 1).  [P] The Laplace digit bound LB of claim (3) holds for every
      type.  [T] Every type beats m*: exact type sums on a seeded sample; digit sweep: LB > the least refined family through a touched
      cherry, and the H=4 Leibniz bound > m*.  [X] The r-tree ceiling m* <= min_z 4b_z + 4mu_z does not transfer (counted), and the
      families through touched pairs alone do not suffice (named set F); a class diagonal through the full cherry does.
  (12) [P] Family-level G2 for split types with three lone points.  A cross-tree split family factors through tree power sums:
      family = V(X3) det[[A0(b), A1(b)], [A0(c), A1(c)]], A_k(v) = sum_(C_v) F(y_p) y_p^k, F = prod_(X3)(Y + y_x), and in the power sums
      P_j of C_b and Q_j of C_c (centre in C_b, d_x = y_x + y_0):
        family/V(X3) = s22 P1Q1(P1+Q1) + e2 P1Q1(P1^3+Q1^3) + e1 P1^2Q1^2(P1+Q1)^2 + V(X3)(P1Q3 + P3Q1) + h2(P1^2Q3 + P3Q1^2) + P3Q1^4 + P1^4Q3.
      The cube sum of points is exact, sum_(C_v) y = T^(W_v) y(centre), W_v = 2^beta_v + sum_(D_v) 2^l (iterated chord law), and
      ord P3 = W_v + 2^(t_v) (from y_a^3 = (y_(-3a-1) + y_a)/T).  The resulting digit bound exceeds min_s C3(s), where
      C3(s) = e(X3) + 2b_s + 2 sum mu_s(x) - 1 bounds the three-lone family of tree s.  Same-tree types beat C3 per type.
  (13) [P] Split families of a general trie (one lone point x).  Group the H = 2 split committees x + K + p + q by the two meeting
      nodes and the classes and sides of K, u, w: a split family is a product B_K x B_u x B_w of class sets, and by multilinearity
      (centre x) it is the 4-form  family = sum Omega_lm(B_K) M_ij(Pi_u, Pi_w)  over complementary pairs {l,m} u {i,j} = {1,2,3,4}:
      the full cherries enter as a bivector Omega_lm = sum_K V(x,K) g_lm(K) (g = 1, eps, N, eps^2 + N, N eps, N^2 for 12, 13, 23, 14,
      24, 34; N = d_k d_k'), the half-open ones as power-sum rows Pi = (0, P1, P1^2, P3, P1^4).
  (14) [P] Code-weight lemma: ord_T sum_(m in M) y(m) = w(M) (from y(m) = (x^(2m+1) + x^(-2m))/(1+x) and sum (1+Z)^m = Z^w(1 + ...));
      hence ord P1(B) = b + w(B), the perfect-tree cube sum being the case of a cube; and P3(B) = sum eps^3 + sum V(x, a, a'), so
      ord P3 = eps + w_f(B) below 3b (the F1 sum).
  (15) [T] Bivector moments: ord Omega_lm(B_K) >= eps_K + ord g_lm + w(B_K); Omega_12 = sum V(x,K) has order eps_K + w_f(B_K) (F1).
  (16) [T] Family digit lemma, a statement in code weights alone: the split-family digit bound built from (14)-(15) exceeds the least
      refined family through its cherries -- in fact the least of: the lower pair's family, the two top-pair families at the upper
      node, and the top diagonals of the three class sets (neither the pairs nor the diagonals alone suffice).  Exact split families sit
      above m* on a seeded sample; named set F at family level: B_K = four class-(8,1) cherries, w(B_K) = 6, family order 49 >= 44 > 36.
  (17) [P] The bivector bound (15).  Expand Omega_lm(B) over the cube of B's varying levels: sum_B h = sum_J c_J nu_J(h), c_J the number
      of members containing J (mod 2).  For h = V(x,K) g with g a product of chord factors (1, eps, N, N eps, N^2, eps^2; and
      Omega_14 = sum V eps^2 + Omega_23), each direction costs at least 2^l (cube factor exactly 2^l, x-pole pair >= 2^(l+1) - 2^(m+1)
      >= 2^l since the varying levels lie above m) and every cross term at least sum 2^l (linear loss with cherry pairing), so
      ord nu_J >= ord h + sum_(l in J) 2^l and ord Omega_lm >= eps + ord g + w(B).  The odd-led extra survives only for g = 1: a factor
      with its own T^(2^l) digit (eps: the cube factor; N: the x-pole at the midpoint depth) turns the cancellation 1 + 1 into 1 + 1 + 1.
  (18) The digit lemma's case table.  Designated class: K if the three chords are equal, else the class with the smallest chord B.
      [P] Every family term is >= sum b + B + 2mu_K + 2mu_min + min(2mu_K, 2B) (masses >= chords, P3 >= b + 2mu).
      (a) [P] A class set with >= 2 cherries has top diagonal <= 4b + 4mu: its halves are never odd-led (x sits above the top split).
      (b) [P] Designated class with >= 2 cherries: equal chords give >= 4B + 4mu_K + 2; unequal give >= 5B + 6 > 4B + 4mu_s, since
          b_s = 2mu_s forces a single cherry.  Both beat that diagonal.
      (c) [P] Equal chords, K a single cherry: beats the lower-pair family (K in the lower pair) or a top-pair family (K on top), by
          cases on where x sits (outside the upper node, on K's side, on the other side), with w_f <= b - 2^(d+1) + (2mu - 1).
      (d) Unequal chords, designated single cherry (now [P], claim 19): beats min(lower pair, top pair through it) (designated below) or a top pair
          (designated on top).  Below, w-free bounds suffice; on top, the bound needs the coupling of w(B_u), w(B_w) with w_f of the
          larger class set at the upper node.
      (e) The smallest margin, 1, sits in (d) with the designated cherry on top and x adjacent to it: the top-pair family carries an
          odd-led weight 2^(l+1) - 1.
  (19) [P] Case (d) closed, so G2 holds for every trie with one lone point (the even-H split part sits strictly above m*).
      Family bound (from the terms): LB >= sum of masses + lambda + 2mu_K + 2mu' + min(2mu_K, 2 lambda), lambda = min(b_K, masses of
      the halves) >= B, mu' = min mu.  Ceilings use the family's own class sets (w_f <= w + o) and, for a larger class set at the upper
      node, the union rule w_f(U) <= min(w_f(U'), w_f(U'')) + f_t at a split of level t (proved: lift the minimising J of either half,
      adding t when the other half spoils the parity), summed over the split levels between the lower node and the upper node.
      (a) the union rule on random class sets.  (b) designated cherry below (paired with z at N2, zeta alone at N1), by where x sits:
          P1 outside N1, P4/P5 inside N2: the top pair (zeta, s); P2 on zeta's side: the lower pair; P3 on the pair side outside N2:
          the lower pair if K is in the pair, else the top pair.  (c) designated cherry on top: TP(s, c) with c the pair member x is not
          beside (x inside N2), else the lighter pair member; the class set of c at N1 is bounded by the union rule (Q1, Q2: levels in
          (d1, d2]; Q3: levels in (m, d2]; Q4: it equals B_c).  The margin 1 sits at the odd-led path level f_(m+1) = 2^(m+2) - 1.
      (d) H = 4: the Leibniz bound >= 5B + 3b_c + 2 exceeds 3B + 3b_c >= the pair family of the two smallest chords.
  (20) Families with several lone points (s odd >= 3; the cherries are the mutual-nearest pairs of J, in any trie).  A closed committee is
      x + two cherries, X3 + one cherry, or X5.
      (a) [P] One-lone families are intrinsic: x + K + K' involves no other lone point, and J_x = cherries + x is a one-lone trie, so
          F(N, c0, c1) keeps Theorem 27.16's order eps_c0 + eps_c1 + 2^(d+2) + w_c0(B0) + w_c1(B1), class c = (beta, m_x).
      (b) [T] Three-lone family.  Class c = (beta; m_x for x in X3), eps_c = 2^beta + 2 sum_x 2^(m_x):  ord sum_(K in B) V(X3, K) =
          e(X3) + eps_c + w_c(B), over B's varying levels (all > m_max = max m_x), f_l = 2^l except at t = m_max + 1 when an odd number
          of X3 sit at depth t - 1: f_t = min(2^(t+1) - 1, 2^(t+1) + 2 ord R_rest).
      (c) [P] The five-lone family is one committee: e(X5).
      (d) [P] Residue mass: R_X(a) = sum_(x in X3) 1/(y_a + y_x) has order -2^(e*), e* the deepest depth held by an odd number of X3 once
          equal-depth pairs cancel (m1 <= m2 <= m3: e* = m1 if m2 = m3 > m1, else m3).  Odd-led <=> e* = t - 1 (the parity of the lone
          points at depth t - 1).  R_rest drops the top point: the other two at distinct depths give ord R_rest = -2^(e2), e2 the deeper,
          and f_t = 2^(t+1) - 2^(e2+1), strictly between 2^t and 2^(t+1) - 1; at equal depth R_rest has order >= 0 and f_t = 2^(t+1) - 1.
          With one lone point R_rest = 0: the old odd-led weight.
      (e) [T] DO and CT with three lone points: along a cube direction l > m_max, ord(rho_l - 1) = f_l, and the cube differences have
          ord nu_J = ord phi + sum_J f_l (|J| = 2, 3).  [P] given these, (b) follows by the Moebius expansion over the cube: sums with and
          without t differ mod 2^(t+1), so the minimising J is unique.
  (21) [P] Uniform bound m* - e_C <= W_even - 1 with several lone points (using (20b) when a three-lone committee has the least energy).
      By the kind of a least-energy committee C:  x + two cherries: e_C(J_x) = e_C, m* <= m*(J_x), W_even(J_x) <= W_even(J), and
      Theorem 27.16.4 on J_x (the three-node argument);  X3 + K: m* - e_C <= w_c(B) <= w(B) + (f_t - 2^t) <= b + w(B) - 1 = w(S_B) - 1
      <= W_even - 1, by the binary-word lemma w(S_B) = b + w(B) for the points S_B = B + {0, b} ((1+Z)^a + (1+Z)^(a+b) = Z^b (1+Z)^a);
      X5: m* <= e(X5) = e_C.  [P] W_even is the tree recursion of o026qh (14) on all of J, lone points included.
  (22) G2 with several lone points.  The even-H split committees are x + K + p + q, x + four halves, and X3 + p + q.
      (a) [P] One-lone kinds: reduce to J_x; claims 13-19 put every split family and H=4 type above m*(J_x) >= m*.
      (b) [P] Three-lone split family (u in su, w in sw, the class sides at the node d where u and w meet):
          family = V(X3) det[[A0(su), A1(su)], [A0(sw), A1(sw)]], A_k(S) = sum_(p in S) F(y_p) y_p^k, F = prod_(X3) (Y + y_x); the
          power-sum identity of (12) in any lone centre; ord P1 = b + w(S) (centre-free), ord P3 >= min(3b, eps_xc + w_c(S; xc)).
      (c) [P] Virtual cherry.  The odd one out x1 of X3 has c12 = c13 < c23 (three points are never equidistant), so X3 = x1 + K*,
          K* = {x2, x3} cherry-shaped (b* = c23 > mu* = c12, V(X3) = eps_K*).  In the centre x1 the family is the one-lone 4-form
          sum Omega_lm({K*}) M_ij(Pi_u, Pi_w) of (13), and its digit bound is (16)'s with w(B_K) = w_f(B_K) = 0.  When no class side lies
          in K*'s ball, T' = su + sw + K* + x1 is a one-lone trie and the family is its split family with B_K = {K*}.
      (d) [T] Digit lemma.  Centre x1, or, when a class side lies in K*'s ball, the point of K* nearest that side:
          LB > min(C3loc(u), C3loc(w)) >= min(C3(u), C3(w)) >= m*, with C3loc(S) = e(X3) + eps_S + w_c(S) + sum of f_t over the full
          class's split levels t <= d, and [P] C3loc >= C3 by the union rule (19a) along the path.  Exact split families > m*.
      (e) [X] The odd-one-out centre alone fails when a class side lies in K*'s ball (7 sweep cases, margin down to -2); per type
          G2 fails (named set E): a single type at 142 < 152 = m*, while its families sit at 204, 236, 238.
      Open: a hand proof of (d) -- the case table of (18)-(19) on T' with the path coupling, and the case with a side in K*'s ball.
  (23) [P] Three-lone DO and CT (any odd set X of lone points), so (20b), (20e) and (21) are [P].
      (a) DO.  A direction l > m_max moves phi_K = V(K) prod_x (y_x + y_a)(y_x + y_(a+b)) by rho_l = rho_V prod_x pi_x, with the pole
          factor pi_x = (1 + c/(y_a + y_x))(1 + c'/(y_(a+b) + y_x)), c = y_a + y_a', c' = y_(a+b) + y_(a'+b).  Then
          rho_l - 1 = beta + c c' R(a)^2 + E:  beta = rho_V - 1 has order exactly 2^l;  c c' R(a)^2 has order 2^(l+1) - 2^(e*+1)
          (Frobenius: the squares of the poles add up to the square of the residue mass);  ord E >= 2^(l+1) (the first-order terms
          pair across the cherry, 2^l + b - 2mu_x >= 2^(l+1); the mixed terms 2^(l+1) + b - 3mu_x; products of two poles and beta times
          a pole >= 2^(l+1)).  An even count at
          depth l - 1 gives f_l = 2^l.  An odd count: beta + c c'/(y_a + y_top)^2 is the one-lone ratio of x_top up to E, of order
          2^(l+1) - 1 (Theorem 27.14's DO), and c c' R_rest^2 has the even order 2^(l+1) + 2 ord R_rest, so they cannot cancel:
          f_l = min(2^(l+1) - 1, 2^(l+1) + 2 ord R_rest).
      (b) The region table on the X3-tree (x1 the odd one out at mu* = 2^alpha, K* at b* = 2^kappa, h = m_max) is that case split:
          above the root 2 sum 2^m = 6 2^h, f = 2^(h+2) - 1;  on x1's branch 2^(h+1) + 2^(alpha+2), f = 2^(h+2) - 1;  on the stem
          2^(h+2) + 2^(alpha+1), f = 2^(h+1);  on a branch of K* 2^(h+1) + 2^(kappa+1) + 2^(alpha+1), f = 2^(h+2) - 2^(kappa+1).
      (c) CT.  M_T is multiplicative over the factors of phi_K.  One chord y_x + y_a = D_(a-x) C_(a+x) is a product of terms
          1 + x^(e + sum s_i), so linear loss gives ord(M_T - 1) >= sum_T (2^l - 2^(m_x)); cherry pairing squares it (the factor at
          a + b differs by a Moebius term in the direction b, which costs 2^beta): >= 2 sum_T (2^l - 2^(m_x)); the cherry's own chord
          C_(2a+b) has no pole: >= sum_T 2^(l+1) - |T|/2.  Hence ord(M_T(phi) - 1) >= sum_T (2^(l+1) - 2^(m_max+1)) > sum_T f_l
          (margin >= 1, reached at T = {t, t+1} with an odd-led t), and the Moebius lemma (nu_J / phi = prod_J (rho_i - 1) plus
          products of cross terms, each above sum_J f) gives ord nu_J = ord phi + sum_J f_l.
  (24) [P] The three-lone split digit lemma by hand (the open item of (22)).  Mass M_S = b_S + w(S), D = 2^d, centre z by the rule of
      (22d).  Lower bound: the six terms of (22b) with ord P3(S) >= M_S + 2 mu_z(S) (sum V(z, K) >= eps + w(S), and
      b + 2mu + w < 3b).  Ceiling: C3(S) <= e(X3) + Gam_S, Gam_S = M_S + 2 sum_x mu_x(S) + o_S + path_S, where o_S = w_c(S) - w(S) is 0
      or at most min(f_t - 2^t, w(S) - 1) with t = m_max + 1 > d, and path_S = sum_(m_max < t <= d) f_t pays the climb to the full
      class by the union rule (19a).  Facts: b_S >= 2D, mu_x(S) <= b_S/2.  Every term beats the route's ceiling:
      - no class side in K*'s ball (centre x1): the lighter side L, which lies above the X3 root (2 sum mu = 6h, h < mu*), on x1's
        branch (2mu_L + 4mu*) or on the stem (2mu* + 4kappa, mu* < kappa < b*); a nonzero path is 2D - 1 or 2D - 2kappa, and then the
        heavier side has L's profile.  E.g. tau4 >= b* + 2mu* + M_L + M_H + 2 min mu_x1 needs only b* >= 2mu*, M_H >= 2D > path and
        M_H >= M_L >= 2mu_L + o_L.
      - one side S_in in K*'s ball (z its nearest point of K*, mu_z(S_in) >= 2b*): the other side R meets K* at d < t23, above the root
        (D < mu*), on x1's branch (D = mu*) or on the stem (mu* < D < b*).  Route R; on x1's branch with M_R >= M_in + b*, route S_in.
      - both sides in K*'s ball: the lighter side; next to opposite points of K* (d = t23, mu_z(far) = b*) or next to the same point,
        inside the node (mu_z(far) = D) or outside it (path = 2D - 2b*).
      [X] The re-centred virtual trie does not exist: with the centre in K*, the other two lone points are not a cherry (the far point of
      K* is nearer z than x1), so the inside cases are closed by the table directly.
  (25) [P] Consequences.  G2 holds for every trie of cherries with any odd number of lone points (one-lone kinds by (22a), three-lone
      kinds by (24)); ord sigma_5 = m* whenever the least family is attained an odd number of times, and then
      ord sigma_5 <= e_C + W_even - 1 by (21).  Asserted on the sample: the whole split part sits above m*.
  (26) The cherry floor against the closed floor (Theorems 24.2-24.3): e~ = min_B e(B) + sum_(half-open) (2^b - gamma) <= e_C.
      (a) [P] Reduction.  Pair closing (Theorem 24.3, step 3, valid for any |H| >= 2) leaves an e~-minimiser with one half-open cherry, at u.
          Nearest-lone closing: if a nearest point l of u in B is lone, then e(B - l + u') = e~(B) + deg_B u - deg_B l <= e~(B), since
          deg_B l >= deg_B u by the isosceles rule.  So e~ < e_C needs u's nearest points in B to lie in one full cherry K.
      (b) [P] N <= 7: e~ = e_C.  With one cherry the nearest-lone closing applies.  With two cherries K, H and three lone points, B = K + u + 2
          lone points; a lone point inside the quad K + H gives a closed set with e - e~ = g - k < 0 or g - h < 0, and with all three
          outside, non-pairing keeps the lone chords <= g/2, so K + 3 lone points has e - e~ <= g - h < 0.  With three cherries and one lone
          point, B = K1 + K2 + u, and one of K_i + K_j + x lies at or below e~ by the placements of x.  [T] all 6195 seven-point trees.
      (c) [P] e~ < e_C does occur, first at N = 9: named set H (below), the only nine-point shape with depths <= 5 [T].  There
          e~ = 18 < e_C = 20 = ord sigma_5 <= e~ + W_even - 1 = 49.  Picture: a half-open cherry next to a full cherry (a quad), and two lone
          points close to each other but kept lone by a deeper cherry, which needs N >= 9.  [T] (scratch, not asserted here) all 87 sub-floor
          shapes of the 107964 nine-point trees with depths <= 7 have three cherries and three lone points, gaps e_C - e~ from 2 to 14, and
          satisfy ord sigma_5 <= e~ + W_even - 1 with slack >= 29.  [C] the e~-form of the law in general.
  (27) Even ties with several lone points: a two-way tie at m* is one move between the two families.
      (a) [P] Mirror classes: a class set B on x2's branch of K* at depth h and its translate B + d, d = x3 - x2 (v2 d = kappa), have
          mirrored profiles, so equal values (the region table is symmetric in x2, x3).
      (b) Depth of a mirror pair = g_kappa(x1): 2^(kappa+1) - 1 when x1 is adjacent to K* (alpha = kappa - 1), else 2^kappa (both guesses,
          split by alpha).  [P] for one cherry: the K* poles enter through f(Y) = (Y + y_x2)(Y + y_x3), and
          f(y_(p+d)) + f(y_p) = c (y_p + y_(p+d) + y_x2 + y_x3) is a chord times a parallelogram, so the composite deviates at 2^kappa per point
          and at >= 2^(kappa+1) over the cherry (Frobenius); the mirror ratio is x1's one-lone ratio at level kappa up to that, and the
          one-lone DO gives g_kappa(x1).  [T] for class sets (translates), and on 99 + 46 mirror ties in scratch censuses.
      (c) [T] The other two-way ties, classified by the move:
          - a cherry move inside one lone frame (same x, same X3, or x1 + K* against x1 + K + K'): depth g_lam, as in the one-lone theory
            (same x reduces to J_x and the one-lone shape theorem [P]);
          - one lone point moved, p -> q at level lam (X3 against X3' sharing two points): depth min(2^lam + ord R_lone(p),
            2^(lam+1) + 2 ord R_cherry(p)), where the unpaired lone poles act at half price and the paired cherry poles as squares;
          - three-lone against five-lone, and one-lone families with different x: depths 4, 7, 8, 12, 14, 15, 16 (open).
      (d) [T] (scratch) With an even count at m* (120 tries, N <= 13): ord sigma_5 <= e_C + W_even - 1 and <= e~ + W_even - 1, slack >= 12.
  (28) The split part inside a tie's inner node: the exact leading term.
      (a) [P] Per type (K full; u, w half-open), centre k, G = y_x + y_k:  sum_(p,q) V(x,K,p,q) = N_K eps_K eps_u eps_w Sigma3, with
          N_K = G^2 + G eps_K, a_c = eps_c + eps_K, n_c = (y_c + y_k)(y_c' + y_k), N_c + N_K = n_c + G a_c, and
          Sigma3 = (eps_u + eps_w) a_u a_w (G + eps_u)(G + eps_w) + a_u n_w (eps_u a_u + G^2 + G eps_K) + a_w n_u (eps_w a_w + G^2 + G eps_K).
          Every x-centred cherry norm is G^2 plus higher terms; the G^2 parts are the x-poles, and they cancel exactly between Omega14 M23 and
          Omega34 M12.  What remains is G^4 times the x-free type eps_K eps_u eps_w det3, det3 = V(eps_K, eps_u, eps_w) + n_u (eps_K + eps_w)
          + n_w (eps_K + eps_u).  [D] So the pair cancels from 2 mu up to the centred norms n_c >= 2^(f+1), far beyond any merge depth.
      (b) [P] For class sets the x-free split family is the 3x3 power-sum determinant Phi0 = det[[P1, P1^2, P3]] of the three class sets
          (any centre; the full class and the half-open ones enter alike):  Phi0 = abc(a+b)(a+c)(b+c) + sum_cyc Q_a bc(b+c), Q = P3 + P1^3.
          [T] When x lies outside the trio's upper node (depth f, chord mu to x), ord(split family) = 4 mu + ord Phi0.
      (c) Named set SP17 (below): Omega14 M23 = Omega34 M12 = 108, their sum 138; the family is 136 = 4 2 + 128 = 4 mu2 + ord Phi0.
  (29) [P] The margin.  Laplace along x's row, with the centre on a cherry of a lower-pair class, or on the full cherry when its class is
      one cherry:  family = G^4 Phi0 + G^3 Moore + G^2 D134 + G D234 + R0, where Moore = abc(a+b)(a+c)(b+c)(a+b+c),
      D134 = abc V(a,b,c) e2(a,b,c) + sum Q_a bc(b^3 + c^3), D234 = (abc)^2 V(a,b,c) + sum Q_a (bc(b+c))^2, and R0 carries the full
      cherry's own row (R0 = 0 for a one-cherry full class centred on it).
      - Case table for Phi0, with the masses M (o(P1) = M), Q >= min(3b, b + 2^(dz+1) + w, 3M) (the bivector bound with the centre as pole),
        and the union rule M^(f) <= M + 2^(e+1) - 2^(f+1):  each of its four terms is >= min(CL13, CL23) + 2^(f+1), where
        CL = M^(f) + M_single + 2^(f+2) are the closed x-free families through the single class and a lower-pair class at the upper node.
      - Each lost power of G is paid by at least 2^(f+1) > mu in the other pieces, so they clear the same target.
      - Hence a split family whose classes lie inside a node that x is outside has order >= 4 mu + min(CL13, CL23) + 2^(f+1) >= m* + 2^(f+1)
        ([P] for a one-cherry full class; [T] for R0 otherwise).
      - At a tie: inside the inner node N2 (x above it) f >= d2, and the final value is <= m* + 2^(kappa_1+1) - 1 < m* + 2^(d2+1) (binary
        word, o026ql (14)).  So the split part inside N2 lies above the final value; this replaces o026ql (21)'s [T] dichotomy (digit bound or
        matched floor).  The x-centred digit bound falls short there only because it bounds the x-poles term by term.
  (30) [P] R0 for a full class of several cherries.  Put the centre z on a cherry of the class across the full class's node (a lower-pair
      class).  Then the full class is one z-class at depth s, and R0 = sum_K det4[d_k; d_k'; U; W] is the split family with x replaced by z
      (row x + row k = (G + d_k, ...) splits into the G-row and the d_k-row).  Claims 13-17 with z as the pole bound it by the six-term
      bound LB_z, which keeps the full class's code weight (bivector bound), and LB_z >= min(CL13, CL23) + 2^(f+1) + 4 mu by six
      inequalities, in both placements of the full class (single, or in the lower pair).  The case table of (29) holds with this centre.
      So (29)'s margin holds for every full class.  [X] Centring on the full class's own cherry instead loses its code weight: the
      bivector moment keeps only the other cherries, each at its own depth (B = {1,3}, z = 1: order 8 < 10).
  (31) Split families touching a tie.
      - [P] If x lies outside the trio's upper node (all three classes in one slot), the family is >= F + 2^(f+1) for a family F at the
        upper node through the single class and a lower-pair class ((29), (30)).  A live F has F >= the final value; an absorbed F at
        node f merged at a level lambda <= f, so the final value is <= F + 2^(lambda+1) - 1 (binary word, o026ql (14)).  Either way the
        family lies above the final value.  This covers the inner node N2 and every family inside the tie's slot.
      - [T] If x lies inside the trio's upper node (classes in two slots), the digit lemma's route through a class outside the tie's slot
        is live (no tie crosses slots), so only a route inside the slot can be absorbed.  Scratch: 7,119 such families touching a tie in
        configurations with cherries added in other slots, digit bound > the final value on all; when the lower pair inside the slot was
        absorbed (5,100 cases), digit bound >= that family + 2^(lambda+1), lambda its tie level.
      - Scratch census inside the tie's slot (o026ql's tie generators): 13,629 families touching a tie outside N2, all with
        UB >= m* + 2^(kappa_1 + 1); 3,318 inside N1, 10,311 elsewhere in the slot.
Named sets (asserted; given as kappa, beta, (D_1, D_2), x):
  A  1, (4,4), ([2,3],[2,3]), 1 = the W_even set {0,2,...,30} + {1}:  N = 17, e_face = e_C = 44, f = delta_1 = delta_2 = 24 (a three-way tie),
     ord sigma_5 = 68, W_even = 30.
  B  0, (3,4), ([1],[2,3]), 3 (both slots odd-led, Delta_1 = -6):  N = 13, e_face = 34, (f, delta_1, delta_2) = (18, -6, 38),
     e_C = e~ = 28 < e_face, ord sigma_5 = 28, W_even = 28.
  C  1, (4,4), ([2],[2]), 1:  N = 9, J = {0,1,2,4,6,16,18,20,22}, e_face = 44, f = delta_1 = delta_2 = 8, ord sigma_5 = 52, W_even = 22.
  BIG  0, (6,3), ([2,3,4],[1]), 2:  N = 21 (for the three-direction cross terms of a top diagonal).
  D  trees (base, beta, D) = (0,5,[3]), (3,5,[2]), (1,5,[2,4]), x = 84: J = {0,1,3,5,7,8,17,21,32,33,35,37,39,40,49,53,84}, N = 17,
     m* = 84 (top diagonal of the base-3 tree) = ord sigma_5; the three-tree type K = {3,35}, halves {0,32}, {1,33} has order 136 > 132.
  E  trees (0,6,[4,5]), (1,6,[4,5]), lone points {4,8,9}: N = 19, m* = 152 (three-lone family of tree 0) = ord sigma_5 = closed part;
     the type {4,8,9} + {0|64} + {1|65} has order 142 < m*; its split family has order 238 = split part.
  F  general trie: cherries {5,13}, {3,11}, {7,15}, {6,14}, {0,32}, {2,10}, {1,9}, x = 60: N = 15, m* = 36 = ord sigma_5 (class-(8,1)
     families through K); for K in {5,13}, {3,11}, {7,15}, {1,9} and halves {6,14}, {2,10} the type has order 42 and digit bound 38,
     below 40, the order of both families through a touched pair.
  C21  J = {0,5,8,13,14,21,24,29,30,40,46,62,120,133,141,250,314,336,405,413,592}, x = 0: a two-way tie at 136 (nodes (2,2) and (4,14))
     ends at 139; it has split families touching the tie with classes in two slots.
  SP17  J = {0,2,8,10,14,18,22,24,26,30,50,86,98,152,392,398,414}, x = 0: the tie at m* = 104 resolves at ord sigma_5 = 111; the split
     families on {2,98}, {10,26}, {18,50} have x-centred digit bound 108 and order 136 = 4 2 + 128.
  H  {0,1,2,3,4,6,9,17,33}: cherries {0,4}, {2,6}, {1,33}, lone points 3, 9, 17: e~ = 18 at {0,2,3,4,9} (energy 16 plus the opening
     4 - 2 of the half-open cherry {2,6}) < e_C = 20 = ord sigma_5 (three least families), W_even = 32.
  G  cherries {0,32}, {8,40}, lone points {1,2,4}: N = 7, m* = ord sigma_5 = 62, the three-lone family 4 + 46 + 12: f_3 = 2^4 - 2^2
     (one lone point at depth 2; the residue of the other two has order -2), not the plain odd-led 15 nor the even 8; e_C = 50,
     W_even = 40.
Counts (seed 20261012, 26 random model-M configurations with N = 9..17, plus A, B, C and BIG): exact type sums 312 (H = 2) + 76 (H = 4)
with the full proof data and 414 more by order; 1872 Laplace terms; digit sweep 227904 + 74160 placements; 182 face and 62 diagonal
directions (24 odd-led); 288 face and 39 diagonal cross terms; 100 linear-loss cases; 30 configurations for (5)-(6), 5 with e_C < e_face.
Claims (8)-(10) (seed 20261013): sweep 105553 placements; 540 exact H=2 types (12, 408, 120 over 1, 2, 3 trees) and 16 four-tree H=4
types; 1080 Laplace terms; 18 two-tree family values; 48 one-lone family values and 46 three-lone family values with several lone points.
Claim (11) (seed 20261014): 8 sample tries (41 refined families, 87 + 9 exact type sums, 6 tries with m* > min 4b + 4mu); sweep 33435
H=2 types and 8901 H=4 placements.  Claim (12) (seed 20261015): 6 configurations (12 cross-tree families, 32 same-tree types); sweep 11570 cross-tree families and
62364 same-tree types.
Claims (13)-(16) (seed 20261016): 60 code-weight sets; 5 sample tries (87 split families, 174 class moments, 522 bivector moments);
sweep 12456 split families.
Claims (17)-(18) (seeds 20261017-18): 10 class sets, 156 Moebius coefficients; 300 tries, 17409 split families in the case table.
Claim (19) (seed 20261019): 400 union-rule sets; 450 tries: 13582 split families below, 7223 on top, 11071 H=4 types.
Claims (20)-(22) (seeds 20261020-22): 14 sample tries with 3 or 5 lone points (N <= 13): 290 one-lone and 338 three-lone families
exact (8 odd-led, 3 cut by the residue), 9 five-lone; 47 directions and 32 cube differences; 150 tries in the formula sweep of the
uniform bound; 606 one-lone split families and 63 H=4 types; 459 exact three-lone split families (25 with the full series identities,
42 direct); digit sweep 1489 + 2480 three-lone split families.
Claims (23)-(25) (seeds 20261023-24): 51 directions (17 odd-led) with the pole-factor expansion, 160 region-table placements, 12 cubes
(20 cross terms, 60 + 60 factor bounds); 55 tries: 3010 three-lone split families through the case table (1093 out, 1490 one in,
427 both in); 4 sample tries with the whole split part.
Claims (26)-(27) (seeds 20261026-27): 300 nearest-lone closings; 6195 seven-point trees (depths <= 7); 5800 nine-point trees (depths <= 5),
one sub-floor shape; named set H with sigma_5; 25 mirror pairs with the composite and ratio checks; 30 two-way ties classified by moves.
Claims (28)-(29) (seeds 20261028-29): 60 types for the identities, 30 class-set families for the determinant and the leading term, named
set SP17; 70 families through the case table and the x-row expansion (65 with a one-cherry full class, 5 with R0 checked).
Claims (30)-(31) (seed 20261030): 45 families with the centre across the full class's node (30 with a full class of several cherries);
named sets SP17 and C21: 33 families with x outside the trio's upper node (12 meeting an absorbed family there), 90 with x inside it.
Runtime: about three minutes (measured 170 s with load average 2 on four cores).  The prize is not proved.
"""
import itertools
import random
import time
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qe_fold_halves as H
from o026qe_fold_halves import mul, inv, y, C, D, v2, P, MASK, same, theta, divT, xpow

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

GUARD = (1 << (P - 400)) - 1
def ordp(a):
    a &= GUARD
    return (a & -a).bit_length() - 1 if a else None
def tor(a):                       # T-order (pi-order / 2); None = beyond the guard
    o = ordp(a); return None if o is None else o / 2
def ratio(n, d):
    k = ordp(d); assert ordp(n) is None or ordp(n) >= k
    return mul(n >> k, inv(d >> k))
def ge(a, n):                     # ord_pi(a) >= n (a = 0 counts)
    o = ordp(a); return o is None or o >= n
def V(pts): return H.V([y(z) for z in pts])
def chord(a, b): return 1 << v2(a - b)
def energy(B): return sum(chord(a, b) for a, b in itertools.combinations(B, 2))
def Tpow(n): return D(n) if n & (n - 1) == 0 else None   # T^(2^l) = D_(2^l)

def perm(M):
    """determinant = permanent in characteristic 2 (column-mask recursion)"""
    nc = len(M[0]); F = [0] * (1 << nc); F[0] = 1
    for row in M:
        G = [0] * (1 << nc)
        for S in range(1 << nc):
            if not F[S]: continue
            for c_ in range(nc):
                if not S >> c_ & 1 and row[c_]: G[S | 1 << c_] ^= mul(F[S], row[c_])
        F = G
    full = sum(1 << c_ for c_ in range(nc)) if len(M) == nc else None
    return F[full]

def sigma5(J):
    """committee recursion: F_S <- F_S + sum_(c in S) F_(S-c) y^c over the points (N*80 products)"""
    F = [0] * 32; F[0] = 1
    for j in J:
        yy = y(j); row = [1, yy]
        for _ in range(3): row.append(mul(row[-1], yy))
        G = F[:]
        for S in range(1, 32):
            acc = 0; Tm = S
            while Tm:
                c_ = (Tm & -Tm).bit_length() - 1; Tm &= Tm - 1
                if F[S & ~(1 << c_)]: acc ^= mul(F[S & ~(1 << c_)], row[c_])
            G[S] ^= acc
        F = G
    return F[31]

# ---------------- model M ----------------
def tree(base, beta, Dl):
    pts = []
    for e in (0, 1):
        for bits in itertools.product((0, 1), repeat=len(Dl)):
            pts.append(base + e * (1 << beta) + sum(b << l for b, l in zip(bits, Dl)))
    return sorted(pts)

def build(kappa, betas, Ds, x):
    base = (0, 1 << kappa)
    Cs = [tree(base[v], betas[v], Ds[v]) for v in (0, 1)]
    t = [min(Ds[v]) for v in (0, 1)]
    for v in (0, 1):
        assert t[v] >= kappa + 1 and betas[v] >= t[v] + 2 and max(Ds[v]) < betas[v]
    m = [max(v2(x - p) for p in Cs[v]) for v in (0, 1)]
    assert x not in Cs[0] + Cs[1] and m[0] < t[0] and m[1] < t[1]
    ch = [[(a, a + (1 << betas[v])) for a in Cs[v] if a + (1 << betas[v]) in Cs[v]] for v in (0, 1)]
    k = 1 << kappa; b = [1 << betas[v] for v in (0, 1)]; mu = [1 << m[v] for v in (0, 1)]
    oddled = [m[v] == t[v] - 1 for v in (0, 1)]
    g = lambda v, l: ((1 << (l + 1)) - 1) if (l == t[v] and oddled[v]) else (1 << l)
    f = sum(g(v, l) for v in (0, 1) for l in Ds[v])
    Dl = [b[v] - b[1 - v] + 4 * ((1 << t[v]) - k) + 2 * (mu[v] - mu[1 - v]) for v in (0, 1)]
    dl = [Dl[v] + 2 * sum(1 << l for l in Ds[v] if l > t[v]) for v in (0, 1)]
    eface = b[0] + b[1] + 4 * k + 2 * mu[0] + 2 * mu[1]
    return dict(J=sorted(Cs[0] + Cs[1] + [x]), C=Cs, ch=ch, x=x, kappa=kappa, k=k, beta=list(betas), b=b, D=[list(d) for d in Ds],
                t=t, m=m, mu=mu, oddled=oddled, g=g, f=f, Delta=Dl, delta=dl, eface=eface, mn=min(f, dl[0], dl[1]))

def random_model(rnd, maxpts=17):
    while True:
        kappa = rnd.randrange(0, 3); be = rnd.randrange(kappa + 3, kappa + 5)
        be2 = be if rnd.random() < 0.6 else rnd.randrange(kappa + 3, kappa + 5)
        t1 = rnd.randrange(kappa + 1, be - 1); t2 = rnd.randrange(kappa + 1, be2 - 1)
        D1 = sorted(set([t1] + [d for d in range(t1 + 1, be) if rnd.random() < 0.5]))
        D2 = sorted(set([t2] + [d for d in range(t2 + 1, be2) if rnd.random() < 0.5]))
        if 2 ** (len(D1) + 1) + 2 ** (len(D2) + 1) + 1 > maxpts: continue
        C1 = tree(0, be, D1); C2 = tree(1 << kappa, be2, D2)
        cand = [z for z in range(0, 1 << (be + 2)) if z not in C1 + C2
                and max(v2(z - p) for p in C1) < t1 and max(v2(z - p) for p in C2) < t2]
        if cand: return build(kappa, (be, be2), (D1, D2), rnd.choice(cand))

def floors(M):
    """e_C (closed floor) and e~ (Theorem 24.2 floor: e(B) + sum over half-open cherries of bo(u) - max chord from the open point)"""
    J = M['J']; own = {}
    for v in (0, 1):
        for (a, a2) in M['ch'][v]:
            own[a] = (a, a2); own[a2] = (a, a2)
    eC = et = None
    for B in itertools.combinations(J, 5):
        Bs = set(B); e = energy(B); gain = 0; split = False
        for z in B:
            if z in own:
                u = own[z]
                if (u[0] in Bs) != (u[1] in Bs):
                    split = True
                    gain += chord(*u) - max(chord(z, w) for w in B if w != z)
        if not split: eC = e if eC is None else min(eC, e)
        et = e + gain if et is None else min(et, e + gain)
    return eC, et

def W_even(J):
    """max over nonempty even subsets A of the code weight w(A) (Gray code over subsets)"""
    L = max(J).bit_length() + 1
    def sm(j):
        r = 0
        for i in range(1 << L):
            if i & j == i: r |= 1 << i
        return r
    Ms = [sm(j) for j in J]; n = len(J); best = 0; cur = 0; size = 0; inc = [False] * n
    for kk in range(1, 1 << (n - 1)):
        bb = (kk & -kk).bit_length(); inc[bb] = not inc[bb]; cur ^= Ms[bb]; size += 1 if inc[bb] else -1
        vv = cur ^ Ms[0] if size % 2 else cur
        if vv: best = max(best, (vv & -vv).bit_length() - 1)
    return best

# ---------------- digit bounds (G2) ----------------
def lb2(b, mu, a, bb, cc, cpq):
    Eu, Ev = b[bb], b[cc]; Em = min(Eu, Ev); muK = mu[a]; eR = b[a] + 2 * muK; mub, muc = mu[bb], mu[cc]
    t = {(1, 2): Em + eR + 4 * muK, (1, 3): min(2 * cpq, mub + Eu, muc + Ev) + 2 * eR, (1, 4): 3 * Em + eR + 2 * muK,
         (2, 3): min(Eu + 2 * muc, Ev + 2 * mub) + eR + 2 * muK, (2, 4): Eu + Ev + 2 * Em + eR + b[a],
         (3, 4): min(2 * mub + 3 * Ev, 2 * muc + 3 * Eu) + eR}
    return {key: Eu + Ev + val for key, val in t.items()}
def lb4(b, mu, trees):
    E = [b[v] for v in trees]; Mm = [mu[v] for v in trees]
    return sum(E) + min(E[i] + 2 * Mm[j] + 3 * E[l] for i, j, l in itertools.permutations(range(4), 3))
def ceiling(M):
    b, mu = M['b'], M['mu']
    return min(M['eface'] + b[0] + b[1] - 2, 4 * b[0] + 4 * mu[0], 4 * b[1] + 4 * mu[1])

# ---------------- parts ----------------
def part1(rnd):
    TT = D(1)
    for _ in range(60):
        a, b = rnd.sample(range(0, 200), 2)
        check("(1) product law y_a y_b = C_(a+b)^2 + D_(a-b)^2 / T", same(mul(y(a), y(b)), mul(C(a + b), C(a + b)) ^ divT(mul(D(a - b), D(a - b)))))
        check("(1) chord law y_a + y_b = D_(a-b) C_(a+b)", same(y(a) ^ y(b), mul(D(a - b), C(a + b))))
        n = rnd.randrange(1, 300)
        check("(1) theta D_n = n D_n", same(theta(D(n)), D(n) if n % 2 else 0))
    for l in range(0, 7):
        Tp = 1
        for _ in range(1 << l): Tp = mul(Tp, TT)
        check("(1) D_(2^l) = T^(2^l)", same(D(1 << l), Tp))

def type_sums(M, H_size):
    """exact type sums for even H containing x: H=2 (x + full cherry + two halves), H=4 (x + four halves)"""
    chs = [(v, u) for v in (0, 1) for u in M['ch'][v]]; x = M['x']; out = []
    if H_size == 2:
        for iK, (vK, K) in enumerate(chs):
            rest = [cu for i, cu in enumerate(chs) if i != iK]
            for (vu, u), (vv, w) in itertools.combinations(rest, 2):
                T = 0
                for p in u:
                    for q in w: T ^= V([x, K[0], K[1], p, q])
                out.append(((vK, K), [(vu, u), (vv, w)], T))
    else:
        for four in itertools.combinations(chs, 4):
            T = 0
            for pick in itertools.product(*[cu[1] for cu in four]): T ^= V([x] + list(pick))
            out.append((None, list(four), T))
    return out

def rows_at(centre, pts_full, halves):
    zz = y(centre); rows = []
    for (a, a2) in halves:
        p, pp = y(a) ^ zz, y(a2) ^ zz; e = p ^ pp
        rows.append([0, 1, e, mul(e, e) ^ mul(p, pp), mul(mul(e, e), e)])
    for z in pts_full:
        r_ = y(z) ^ zz; r2 = mul(r_, r_); rows.append([1, r_, r2, mul(r2, r_), mul(r2, r2)])
    return rows

def part2_3(models, full):
    lead_ok = lead_n = 0
    for M in models:
        if M not in full:
            tgt = M['eface'] + M['mn']
            for (_, _, T) in type_sums(M, 2) + type_sums(M, 4):
                o = tor(T)
                check("(3) G2: ord type sum > e_face + min(f, delta_1, delta_2) (exact type sums, order only)", o is None or o > tgt)
            continue
        x = M['x']; b, mu = M['b'], M['mu']; tgt = M['eface'] + M['mn']; ceil_ = ceiling(M)
        check("(3c) ceiling f <= b_1 + b_2 - 2", M['f'] <= M['b'][0] + M['b'][1] - 2)
        for v in (0, 1): check("(3c) ceiling e_face + delta_v <= 4 b_v + 4 mu_v", M['eface'] + M['delta'][v] <= 4 * b[v] + 4 * mu[v])
        check("(3a) ceiling >= e_face + min(f, delta_1, delta_2)", ceil_ >= tgt)
        # row identity on single cherries, random centres
        for v in (0, 1):
            for (a, a2) in M['ch'][v][:2]:
                for centre in (x, a, M['ch'][1 - v][0][0]):
                    zz = y(centre); p, pp = y(a) ^ zz, y(a2) ^ zz; e = p ^ pp
                    rp = [1, p, mul(p, p), mul(mul(p, p), p), mul(mul(p, p), mul(p, p))]
                    rq = [1, pp, mul(pp, pp), mul(mul(pp, pp), pp), mul(mul(pp, pp), mul(pp, pp))]
                    want = [0, e, mul(e, e), mul(e, mul(e, e) ^ mul(p, pp)), mul(mul(e, e), mul(e, e))]
                    check("(2) row(p) + row(p') = eps [0, 1, eps, eps^2 + pp', eps^3]", all(same(s ^ t2, w) for s, t2, w in zip(rp, rq, want)))
        for (K, halves, T) in type_sums(M, 2):
            vK, Kp = K; hs = [h for _, h in halves]
            rows = rows_at(x, [x, Kp[0], Kp[1]], hs)
            eps = [y(h[0]) ^ y(h[1]) for h in hs]; pe = mul(eps[0], eps[1])
            check("(2) H=2 type sum = eps eta det(rows)", same(T, mul(pe, perm(rows))))
            oT = tor(T)
            check("(3) G2, H=2: ord type sum > e_face + min(f, delta_1, delta_2)", oT is None or oT > tgt, (M['J'], K, halves))
            p, q = y(hs[0][0]), y(hs[1][0]); VR = H.V([y(x), y(Kp[0]), y(Kp[1])])
            T0 = mul(pe, mul(mul(p ^ q, p ^ q), mul(VR, VR))); lead_n += 1; lead_ok += (tor(T0) == oT)
            cpq = chord(hs[0][0], hs[1][0])
            dig = lb2(b, mu, vK, halves[0][0], halves[1][0], cpq)
            R = rows[2:]
            for (i, j), dv in dig.items():
                m2 = mul(rows[0][i], rows[1][j]) ^ mul(rows[0][j], rows[1][i])
                comp = [c_ for c_ in range(5) if c_ not in (i, j)]
                term = mul(pe, mul(m2, perm([[r[c_] for c_ in comp] for r in R])))
                ot = tor(term)
                check("(3a) Laplace term (i,j): digit bound <= exact order", ot is None or ot >= dv, (M['J'], (i, j), dv, ot))
            check("(3a) min of the six digit bounds > ceiling", min(dig.values()) > ceil_, (M['J'], dig, ceil_))
        for (_, four, T) in type_sums(M, 4):
            hs = [h for _, h in four]
            rows = rows_at(x, [x], hs)
            pe = 1
            for h in hs: pe = mul(pe, y(h[0]) ^ y(h[1]))
            cof = perm([r[1:] for r in rows[:4]])
            check("(2) H=4 type sum = prod eps * det = prod eps * cofactor of x's row", same(T, mul(pe, perm(rows))) and same(T, mul(pe, cof)))
            L = lb4(b, mu, [v for v, _ in four]); oT = tor(T)
            check("(3b) H=4: ord type sum >= Leibniz digit bound", oT is None or oT >= L)
            check("(3b) H=4: Leibniz bound >= 8 b_min > ceiling", L >= 8 * min(b[v] for v, _ in four) and L > ceil_)
            check("(3) G2, H=4: ord type sum > e_face + min(f, delta_1, delta_2)", oT is None or oT > tgt)
    COUNT["(2) [T] H=2 types where eps eta (p+q)^2 V(R)^2 gives the order"] += lead_ok
    COUNT["(2) [T] H=2 types examined for the naive leading term"] += lead_n
    check("(2) the naive leading term fails in most H=2 types", 2 * lead_ok < lead_n)

def part3_odd(models):
    for M in models:
        own = {}
        for v in (0, 1):
            for u in M['ch'][v]: own[u[0]] = u; own[u[1]] = u
        odd = 0
        for B in itertools.combinations(M['J'], 5):
            Bs = set(B); h = len({own[z] for z in B if z in own and ((own[z][0] in Bs) != (own[z][1] in Bs))})
            if h % 2: odd ^= V(B)
        check("(3) odd-H committees sum to 0 (Theorem 24.3)", same(odd, 0))

def part3_sweep():
    n2 = n4 = 0
    for kappa in range(0, 3):
        for b0e in range(kappa + 3, kappa + 7):
            for b1e in range(kappa + 3, kappa + 7):
                for t0 in range(kappa + 1, b0e - 1):
                    for t1 in range(kappa + 1, b1e - 1):
                        t = (t0, t1); bexp = (b0e, b1e)
                        Ds = []
                        for v in (0, 1):
                            rest = list(range(t[v] + 1, bexp[v]))
                            Ds.append([sorted([t[v]] + list(S)) for r in range(len(rest) + 1) for S in itertools.combinations(rest, r)])
                        ms = [(mm, mm) for mm in range(kappa)] + [(kappa, mm) for mm in range(kappa + 1, t1)] + [(mm, kappa) for mm in range(kappa + 1, t0)]
                        for D0 in Ds[0]:
                            for D1 in Ds[1]:
                                b = (1 << b0e, 1 << b1e); k = 1 << kappa
                                for m in ms:
                                    mu = (1 << m[0], 1 << m[1]); Dd = (D0, D1)
                                    g = lambda v, l: ((1 << (l + 1)) - 1) if (l == t[v] and m[v] == t[v] - 1) else (1 << l)
                                    f = sum(g(v, l) for v in (0, 1) for l in Dd[v])
                                    dl = [b[v] - b[1 - v] + 4 * ((1 << t[v]) - k) + 2 * (mu[v] - mu[1 - v]) + 2 * sum(1 << l for l in Dd[v] if l > t[v]) for v in (0, 1)]
                                    ef = b[0] + b[1] + 4 * k + 2 * mu[0] + 2 * mu[1]
                                    ceil_ = min(ef + b[0] + b[1] - 2, 4 * b[0] + 4 * mu[0], 4 * b[1] + 4 * mu[1])
                                    assert ceil_ >= ef + min(f, dl[0], dl[1])
                                    nch = [1 << len(D0), 1 << len(D1)]
                                    for a, bb, cc in itertools.product((0, 1), repeat=3):
                                        need = collections.Counter([a, bb, cc])
                                        if any(need[v] > nch[v] for v in (0, 1)): continue
                                        for cpq in ([1 << l for l in Dd[bb]] if bb == cc else [k]):
                                            assert min(lb2(b, mu, a, bb, cc, cpq).values()) > ceil_; n2 += 1
                                    for trees in itertools.combinations_with_replacement((0, 1), 4):
                                        cnt = collections.Counter(trees)
                                        if any(cnt[v] > nch[v] for v in (0, 1)): continue
                                        assert lb4(b, mu, trees) > ceil_; n4 += 1
    COUNT["(3d) digit sweep, H=2 placements: min digit bound > ceiling >= e_face + min"] += n2
    COUNT["(3d) digit sweep, H=4 placements: Leibniz bound > ceiling"] += n4

def face_comm(M, sel):            # sel = (index of cherry in C_1, index in C_2)
    return [M['x']] + list(M['ch'][0][sel[0]]) + list(M['ch'][1][sel[1]])

def cherry_index(M, v, bits):     # bits: dict level -> 0/1  ->  index into ch[v]
    base = (0, M['k'])[v]; a = base + sum(bits[l] << l for l in M['D'][v])
    return [u[0] for u in M['ch'][v]].index(a)

def part4(rnd, models):
    for M in models:
        g = M['g']
        dirs = [(v, l) for v in (0, 1) for l in M['D'][v]]
        for trial in range(2):
            bits = [{l: rnd.randrange(2) for l in M['D'][v]} for v in (0, 1)]
            def face(flip):
                bb = [dict(bits[0]), dict(bits[1])]
                for (v, l) in flip: bb[v][l] ^= 1
                return face_comm(M, (cherry_index(M, 0, bb[0]), cherry_index(M, 1, bb[1])))
            V0 = V(face(())); r = {}
            for S in itertools.chain.from_iterable(itertools.combinations(dirs, kk) for kk in range(0, 4)):
                if len(S) <= 3: r[S] = ratio(V(face(S)), V0)
            for dd in dirs:
                v, l = dd; e1 = r[(dd,)] ^ 1
                check("(4) DO: ord theta(rho - 1) = 2^(l+1) - 1", tor(theta(e1)) == (1 << (l + 1)) - 1)
                if l == M['t'][v] and M['oddled'][v]:
                    check("(4) DO odd-led: rho - 1 = T^(2^(l+1)-1) mod T^(2^(l+1))", ge(e1 ^ divT(D(1 << (l + 1))), 1 << (l + 2)))
                else:
                    check("(4) DO: rho - 1 = T^(2^l) mod T^(2^l + 1)", ge(e1 ^ D(1 << l), (1 << (l + 1)) + 1))
                check("(4) DO: ord(rho - 1) = g_l", tor(e1) == g(v, l))
            for kk in (2, 3):
                for Tset in itertools.combinations(dirs, kk):
                    num = den = 1
                    for s in range(kk + 1):
                        for S in itertools.combinations(Tset, s):
                            if (kk - s) % 2 == 0: num = mul(num, r[S])
                            else: den = mul(den, r[S])
                    mt = mul(num, inv(den)) ^ 1; o = tor(mt)
                    check("(4) CT face: ord(M_T - 1) > sum g, |T| = %d" % kk, o is None or o > sum(g(v, l) for v, l in Tset))
        # top diagonals: K (t-bit 0) and K' (t-bit 1), directions (which, l), l > t
        for v in (0, 1):
            deep = [l for l in M['D'][v] if l > M['t'][v]]
            if not deep: continue
            dirs2 = [(cK, l) for cK in (0, 1) for l in deep]
            bitsK = [{l: rnd.randrange(2) for l in M['D'][v]} for _ in (0, 1)]
            bitsK[0][M['t'][v]] = 0; bitsK[1][M['t'][v]] = 1
            def diag(flip):
                bb = [dict(bitsK[0]), dict(bitsK[1])]
                for (cK, l) in flip: bb[cK][l] ^= 1
                return [M['x']] + list(M['ch'][v][cherry_index(M, v, bb[0])]) + list(M['ch'][v][cherry_index(M, v, bb[1])])
            V0 = V(diag(())); r = {}
            for kk in range(0, 4):
                for S in itertools.combinations(dirs2, kk): r[S] = ratio(V(diag(S)), V0)
            for dd in dirs2:
                l = dd[1]; e1 = r[(dd,)] ^ 1
                check("(4) DO diagonal: rho - 1 = T^(2^l) mod T^(2^l + 1)", ge(e1 ^ D(1 << l), (1 << (l + 1)) + 1))
                check("(4) DO diagonal: ord theta(rho - 1) = 2^(l+1) - 1", tor(theta(e1)) == (1 << (l + 1)) - 1)
            for kk in (2, 3):
                for Tset in itertools.combinations(dirs2, kk):
                    num = den = 1
                    for s in range(kk + 1):
                        for S in itertools.combinations(Tset, s):
                            if (kk - s) % 2 == 0: num = mul(num, r[S])
                            else: den = mul(den, r[S])
                    mt = mul(num, inv(den)) ^ 1; o = tor(mt)
                    check("(4) CT top diagonal: ord(M_T - 1) > sum 2^l, |T| = %d" % kk, o is None or o > sum(1 << l for _, l in Tset))

def families(M):
    """face, top diagonals and deeper diagonals as exact sums"""
    x = M['x']; ch = M['ch']
    face = 0
    for K1 in ch[0]:
        for K2 in ch[1]: face ^= V([x] + list(K1) + list(K2))
    diag = {}
    for v in (0, 1):
        for K, K2 in itertools.combinations(ch[v], 2):
            d = v2(K[0] - K2[0]); low = K[0] & ((1 << d) - 1)
            key = (v, d)
            diag.setdefault(key, {}).setdefault(low, 0)
            diag[key][low] ^= V([x] + list(K) + list(K2))
    return face, diag

def part4_5_6(models):
    nlow = 0
    for M in models:
        J = M['J']; ef = M['eface']; mn = M['mn']; f = M['f']; dl = M['delta']
        face, diag = families(M)
        check("(4) face family: order e_face + f", tor(face) == ef + f)
        closed = face
        for (v, d), subs in diag.items():
            tot = 0
            for s in subs.values(): tot ^= s
            closed ^= tot
            if d == M['t'][v]:
                check("(4) top diagonal: order e_face + delta_v", tor(tot) == ef + dl[v])
            else:
                Ed = 2 * M['b'][v] + 4 * (1 << d) + 4 * M['mu'][v] + 2 * sum(1 << l for l in M['D'][v] if l > d)
                check("(4) deeper diagonal: each part (fixed lower bits) has order E_d exactly", all(tor(s) == Ed for s in subs.values()))
                check("(4) deeper diagonal: the number of parts is even", len(subs) % 2 == 0)
                check("(4) deeper diagonal: order > E_d >= e_face + delta_v", (tor(tot) is None or tor(tot) > Ed) and Ed >= ef + dl[v])
        check("(5) closed part: order e_face + min(f, delta_1, delta_2)", tor(closed) == ef + mn)
        s5 = sigma5(J)
        check("(5) ord sigma_5 = e_face + min(f, delta_1, delta_2)", tor(s5) == ef + mn, (J, tor(s5), ef, mn))
        vals = [f, dl[0], dl[1]]
        check("(5) the families at the minimum are 1 or 3", vals.count(mn) in (1, 3))
        E = sum(((1 << M['t'][v]) - 1) for v in (0, 1) if M['oddled'][v])
        check("(5) valuation identity delta_1 + delta_2 - 2f = 2(2^t1 + 2^t2 - 4k - E)",
              dl[0] + dl[1] - 2 * f == 2 * ((1 << M['t'][0]) + (1 << M['t'][1]) - 4 * M['k'] - E))
        eC, et = floors(M); we = W_even(J)
        check("(5) e_C = e_face + min(0, Delta_1, Delta_2)", eC == ef + min(0, M['Delta'][0], M['Delta'][1]))
        check("(6) [T] e~ = e_C in model M", et == eC)
        check("(6) [T] uniform law ord sigma_5 <= e~ + W_even - 1", ef + mn <= et + we - 1, (J, ef, mn, et, we))
        if eC < ef:
            nlow += 1
            for v in (0, 1):
                if M['Delta'][v] < 0:
                    s_ = sum(1 << l for l in M['D'][v] if l > M['t'][v])
                    check("(6) [D] patch: min - Delta_v <= 2 sum_(l > t_v) 2^l", mn - M['Delta'][v] <= 2 * s_)
                    check("(6) [D] patch: 2 sum_(l > t_v) 2^l < b_v + sum_(D_v) 2^l - 1", 2 * s_ < M['b'][v] + sum(1 << l for l in M['D'][v]) - 1)
                    check("(6) [D] patch: b_v + sum_(D_v) 2^l <= W_even", M['b'][v] + sum(1 << l for l in M['D'][v]) <= we)
        else:
            check("(6) case e_C = e_face: min(f, delta_1, delta_2) <= W_even - 1", mn <= we - 1)
    COUNT["(6) [T] configurations with e_C < e_face"] += nlow
    check("(6) some configurations have e_C < e_face", nlow >= 3)

def part4_linloss(rnd):
    n = 0
    while n < 100:
        e = rnd.randrange(1, 200)
        if rnd.random() < 0.5: e |= 1
        if v2(e) > 3: continue
        p = 1 << v2(e); kk = rnd.randrange(2, 4)
        ds = sorted(rnd.sample(range(v2(e) + 1, v2(e) + 5), kk))
        s = [rnd.choice((1, -1)) * (1 << d) * (2 * rnd.randrange(0, 3) + 1) for d in ds]
        num = den = 1
        for rr in range(kk + 1):
            for S in itertools.combinations(range(kk), rr):
                val = 1 ^ xpow(e + sum(s[i] for i in S))
                if (kk - rr) % 2 == 0: num = mul(num, val)
                else: den = mul(den, val)
        o = ordp(ratio(num, den) ^ 1); bound = sum((1 << v2(si)) - p for si in s)
        check("(4) linear-loss lemma: ord_pi(M_T(phi) - 1) >= sum (ord_pi(1 + x^s_i) - ord_pi(1 + x^e))", o is None or o >= bound)
        if kk == 2: check("(4) linear-loss lemma is tight at |T| = 2", o == bound)
        n += 1

def part7(rnd, models):
    for M in models:
        x = M['x']; chs = M['ch'][0] + M['ch'][1]
        for _ in range(6):
            (pa, za), (pb, zb) = rnd.sample(chs, 2)
            da, db = y(pa) ^ y(za), y(pb) ^ y(zb); Dd = y(pa) ^ y(pb)
            Q = mul(Dd, Dd ^ da ^ db)
            lhs = mul(mul(y(pa) ^ y(pb), y(pa) ^ y(zb)), mul(y(za) ^ y(pb), y(za) ^ y(zb)))
            check("(7) pair near-square prod (y_p + y_q) = Q (Q + d_a d_b)", same(lhs, mul(Q, Q ^ mul(da, db))))
            Ra = y(pa) ^ y(x)
            check("(7) (y_pa + y_x)(y_za + y_x) = R_a (R_a + d_a)", same(mul(Ra, y(za) ^ y(x)), mul(Ra, Ra ^ da)))

NAMED = {'A': (1, (4, 4), ([2, 3], [2, 3]), 1), 'B': (0, (3, 4), ([1], [2, 3]), 3), 'C': (1, (4, 4), ([2], [2]), 1)}
BIG = (0, (6, 3), ([2, 3, 4], [1]), 2)          # N = 21: two deep levels in slot 1, odd-led top; |T| = 3 on the top diagonal
NAMED_VALUES = {'A': (17, 44, (24, 24, 24), 68, 44, 30), 'B': (13, 34, (18, -6, 38), 28, 28, 28), 'C': (9, 44, (8, 8, 8), 52, 44, 22)}

def part_named():
    for name, args in NAMED.items():
        M = build(*args); s5 = tor(sigma5(M['J'])); eC, et = floors(M)
        got = (len(M['J']), M['eface'], (M['f'], M['delta'][0], M['delta'][1]), s5, eC, W_even(M['J']))
        check("(5) named sets: N, e_face, (f, delta_1, delta_2), ord sigma_5, e_C, W_even", got == NAMED_VALUES[name], (name, got))
        check("(6) named sets: e~ = e_C", et == eC)
    check("(5) named set A is the W_even set {0,2,...,30} + {1}", build(*NAMED['A'])['J'] == sorted(list(range(0, 32, 2)) + [1]))

# ---------------- many trees and several lone points (claims 8-10) ----------------
def mt_build(trees, lone):
    """trees: list of (base, beta, D) with D nonempty; lone: list of lone points outside every top ball"""
    T = []
    for (base, beta, Dl) in trees:
        Cv = tree(base, beta, Dl); t = min(Dl)
        assert beta >= t + 2 and max(Dl) < beta
        T.append(dict(base=base, beta=beta, b=1 << beta, D=list(Dl), t=t, C=Cv,
                      ch=[(a, a + (1 << beta)) for a in Cv if a + (1 << beta) in Cv]))
    for v, w in itertools.combinations(range(len(T)), 2):
        assert v2(T[v]['base'] - T[w]['base']) < min(T[v]['t'], T[w]['t'])
    pts = [p for tv in T for p in tv['C']]
    for x in lone:
        assert x not in pts and all(v2(x - tv['base']) < tv['t'] for tv in T)
    J = sorted(pts + list(lone)); assert len(J) % 2 == 1
    tr = {}
    for v, tv in enumerate(T):
        for u in tv['ch']: tr[u] = v
    return dict(T=T, X=list(lone), J=J, tr=tr)

def mt_random(rnd, r, s, maxpts):
    while True:
        K = 2; bases = rnd.sample(range(1 << K), r); trees = []
        for v in range(r):
            t = rnd.randrange(K, K + 2); be = rnd.randrange(t + 2, t + 4)
            trees.append((bases[v], be, sorted(set([t] + [d for d in range(t + 1, be) if rnd.random() < 0.3]))))
        if sum(2 ** (len(Dl) + 1) for _, _, Dl in trees) + s > maxpts: continue
        pts = set(p for (bs, be, Dl) in trees for p in tree(bs, be, Dl))
        cand = [z for z in range(1 << (max(be for _, be, _ in trees) + 2)) if z not in pts
                and all(v2(z - bs) < min(Dl) for bs, _, Dl in trees)]
        if len(cand) >= s: return mt_build(trees, rnd.sample(cand, s))

def mt_one_lone_values(M, x):
    """two-tree values of the families x + two cherries: faces (v, w) and top diagonals"""
    T = M['T']; mu = [1 << v2(x - tv['base']) for tv in T]; vals = {}
    def Fv(v):
        tv = T[v]; m = v2(x - tv['base'])
        return sum(((1 << (l + 1)) - 1) if (l == tv['t'] and m == tv['t'] - 1) else (1 << l) for l in tv['D'])
    for v, w in itertools.combinations(range(len(T)), 2):
        k = 1 << v2(T[v]['base'] - T[w]['base'])
        vals[('face', v, w)] = T[v]['b'] + T[w]['b'] + 4 * k + 2 * mu[v] + 2 * mu[w] + Fv(v) + Fv(w)
    for v, tv in enumerate(T):
        vals[('top', v)] = 2 * tv['b'] + 4 * (1 << tv['t']) + 4 * mu[v] + 2 * sum(1 << l for l in tv['D'] if l > tv['t'])
    return vals, mu

def residue_ord(a, pts):
    """T-order of R = sum_(z in pts) 1/(y_a + y_z); None if R vanishes to precision"""
    Dn = 1
    for z in pts: Dn = mul(Dn, y(a) ^ y(z))
    Nm = 0
    for z in pts:
        pr = 1
        for z2 in pts:
            if z2 != z: pr = mul(pr, y(a) ^ y(z2))
        Nm ^= pr
    return None if ordp(Nm) is None else tor(Nm) - tor(Dn)

def lone3_value(M, X3, v):
    tv = M['T'][v]; t = tv['t']; a = tv['ch'][0][0]
    top = [x for x in X3 if v2(x - tv['base']) == t - 1]
    if len(top) % 2 == 0: gt = 1 << t
    else:
        oR = residue_ord(a, [x for x in X3 if x != top[0]])
        gt = (1 << (t + 1)) - 1 if oR is None else min((1 << (t + 1)) - 1, (1 << (t + 1)) + 2 * int(oR))
    eX = sum(chord(p, q) for p, q in itertools.combinations(X3, 2))
    return eX + tv['b'] + 2 * sum(1 << v2(x - tv['base']) for x in X3) + sum(1 << l for l in tv['D'] if l > t) + gt

def mt_families(M):
    """exact closed family sums: (lone set, trees of the cherries, crossing level for two cherries of one tree)"""
    T = M['T']; X = M['X']; fam = {}
    for x in X:
        for v, w in itertools.combinations(range(len(T)), 2):
            s_ = 0
            for K1 in T[v]['ch']:
                for K2 in T[w]['ch']: s_ ^= V([x, *K1, *K2])
            fam[((x,), (v, w), None)] = s_
        for v, tv in enumerate(T):
            for K1, K2 in itertools.combinations(tv['ch'], 2):
                key = ((x,), (v, v), v2(K1[0] - K2[0])); fam[key] = fam.get(key, 0) ^ V([x, *K1, *K2])
    for X3 in itertools.combinations(X, 3):
        for v, tv in enumerate(T):
            s_ = 0
            for K in tv['ch']: s_ ^= V([*X3, *K])
            fam[(X3, (v,), None)] = s_
    for X5 in itertools.combinations(X, 5): fam[(X5, (), None)] = V(list(X5))
    return fam

def part8_sweep(step):
    """abstract single-inequality sweep (claim 8a), every step-th placement"""
    n = n_eq = n_ne = 0; worst = 10 ** 9
    trees_ = [(be, m) for be in range(3, 9) for m in range(0, be - 2)]
    idx = 0
    for A, Bt, Ct in itertools.product(trees_, repeat=3):
        for coinc in ('abc', 'ab', 'ac', 'bc', 'aaa'):
            idx += 1
            if idx % step: continue
            trs = {'a': A, 'b': Bt, 'c': Ct}
            if coinc in ('ab', 'aaa'): trs['b'] = trs['a']
            if coinc in ('ac', 'aaa'): trs['c'] = trs['a']
            if coinc == 'bc': trs['c'] = trs['b']
            b = [1 << trs[k][0] for k in 'abc']; mu = [1 << trs[k][1] for k in 'abc']
            for j in range(0, max(trs['b'][0], trs['c'][0])):
                L = min(lb2(b, mu, 0, 1, 2, 1 << j).values()); c1 = min(4 * b[v] + 4 * mu[v] for v in range(3))
                assert L > c1; n += 1; worst = min(worst, L - c1)
                if b[0] == b[1] == b[2]: assert L > 4 * b[0] + 4 * mu[0]; n_eq += 1
                else: assert L >= 5 * min(b); n_ne += 1
    COUNT["(8a) sweep: min of the six digit bounds > min_touched(4b + 4mu)"] += n
    COUNT["(8a) sweep: equal cherry chords beat 4b_a + 4mu_a"] += n_eq
    COUNT["(8a) sweep: unequal cherry chords give >= 5B"] += n_ne
    check("(8a) sweep: smallest margin is 2", worst == 2, worst)

def part8_types(M, x, laplace):
    """claim 8b: every even-H type with lone point x beats min over touched trees of 4b_v + 4mu_v(x)"""
    T = M['T']; b = [tv['b'] for tv in T]; mu = [1 << v2(x - tv['base']) for tv in T]
    chs = [(M['tr'][u], u) for u in M['tr']]
    for iK, (vK, K) in enumerate(chs):
        for (vu, u), (vw, w) in itertools.combinations([cu for i, cu in enumerate(chs) if i != iK], 2):
            touched = {vK, vu, vw}; c1 = min(4 * b[v] + 4 * mu[v] for v in touched)
            Ts = 0
            for p in u:
                for q in w: Ts ^= V([x, *K, p, q])
            o = tor(Ts)
            check("(8b) H=2 type over %d tree(s): ord > min_touched(4b_v + 4mu_v)" % len(touched), o is None or o > c1, (M['J'], K, u, w))
            dig = lb2(b, mu, vK, vu, vw, chord(u[0], w[0]))
            check("(8b) H=2: min digit bound > min_touched(4b_v + 4mu_v)", min(dig.values()) > c1)
            if laplace:
                rows = rows_at(x, [x, K[0], K[1]], [u, w]); R = rows[2:]
                pe = mul(y(u[0]) ^ y(u[1]), y(w[0]) ^ y(w[1]))
                for (i, j), dv in dig.items():
                    m2 = mul(rows[0][i], rows[1][j]) ^ mul(rows[0][j], rows[1][i])
                    comp = [c_ for c_ in range(5) if c_ not in (i, j)]
                    ot = tor(mul(pe, mul(m2, perm([[rr[c_] for c_ in comp] for rr in R]))))
                    check("(8b) Laplace term: digit bound <= exact order (several trees)", ot is None or ot >= dv)

def part8_9_10(rnd):
    # (8b), (8c): three-tree sample with one lone point
    for _ in range(3):
        M = mt_random(rnd, 3, 1, 13); x = M['X'][0]
        vals, mu = mt_one_lone_values(M, x); fam = mt_families(M)
        for (lone, trs, lev), s_ in fam.items():
            if trs[0] != trs[1]:
                check("(8c) face(v,w) has its two-tree value", tor(s_) == vals[('face', trs[0], trs[1])])
            elif lev == M['T'][trs[0]]['t']:
                check("(8c) top diagonal has its two-tree value", tor(s_) == vals[('top', trs[0])])
            else:
                check("(8c) deeper diagonal above the top diagonal", tor(s_) is None or tor(s_) > vals[('top', trs[0])])
        mstar = min(vals.values())
        check("(8) ord sigma_5 = m* (odd tie count)", sum(1 for v_ in vals.values() if v_ == mstar) % 2 == 0 or tor(sigma5(M['J'])) == mstar)
        part8_types(M, x, laplace=True)
    # four trees: the H=4 types with one half-open cherry per tree
    M = mt_random(rnd, 4, 1, 17); x = M['X'][0]; T = M['T']
    b = [tv['b'] for tv in T]; mu = [1 << v2(x - tv['base']) for tv in T]
    for four in itertools.product(*[tv['ch'] for tv in T]):
        Ts = 0
        for pick in itertools.product(*four): Ts ^= V([x, *pick])
        L = lb4(b, mu, [0, 1, 2, 3]); o = tor(Ts)
        check("(8b) H=4 over four trees: ord >= Leibniz bound > min(4b_v + 4mu_v)", (o is None or o >= L) and L > min(4 * b[v] + 4 * mu[v] for v in range(4)))
    # named set D
    MD = mt_build(NAMED_D[0], NAMED_D[1]); x = MD['X'][0]
    vals, mu = mt_one_lone_values(MD, x); mstar = min(vals.values())
    Ts = 0
    for p in (0, 32):
        for q in (1, 33): Ts ^= V([x, 3, 35, p, q])
    got = (MD['J'], mstar, [k for k, v_ in vals.items() if v_ == mstar], tor(sigma5(MD['J'])), tor(Ts))
    check("(8) named set D: J, m* = 84 (top diagonal of the base-3 tree), ord sigma_5 = 84, three-tree type 136",
          got == (NAMED_D_J, 84, [('top', 1)], 84, 136), got)
    part8_types(MD, x, laplace=False)
    # (9) several lone points: two-tree samples with three or five lone points
    for i_ in range(4):
        M = mt_random(rnd, 2, 3 if i_ % 2 == 0 else 5, 13); T = M['T']; fam = mt_families(M)
        for x in M['X']:
            vals, mu = mt_one_lone_values(M, x)
            for (lone, trs, lev), s_ in fam.items():
                if lone != (x,): continue
                if trs[0] != trs[1]: check("(9) one-lone face keeps its two-tree value", tor(s_) == vals[('face', trs[0], trs[1])])
                elif lev == T[trs[0]]['t']: check("(9) one-lone top diagonal keeps its two-tree value", tor(s_) == vals[('top', trs[0])])
            part8_types(M, x, laplace=False)
        for X3 in itertools.combinations(M['X'], 3):
            for v in range(len(T)):
                nodd = sum(1 for z in X3 if v2(z - T[v]['base']) == T[v]['t'] - 1) % 2
                check("(9) three-lone family = residue-rule value (%s count at depth t-1)" % ('odd' if nodd else 'even'),
                      tor(fam[(X3, (v,), None)]) == lone3_value(M, X3, v))
    # (10) named set E
    ME = mt_build(NAMED_E[0], NAMED_E[1]); fam = mt_families(ME)
    for X3 in itertools.combinations(ME['X'], 3):
        for v in range(2): check("(9) three-lone family = residue-rule value (named set E)", tor(fam[(X3, (v,), None)]) == lone3_value(ME, X3, v))
    mstar = min(tor(s_) for s_ in fam.values() if ordp(s_) is not None)
    closed = 0
    for s_ in fam.values(): closed ^= s_
    s5 = sigma5(ME['J']); X3 = tuple(ME['X'])
    Ts = 0
    for p in (0, 64):
        for q in (1, 65): Ts ^= V([*X3, p, q])
    famsplit = 0
    for p in ME['T'][0]['C']:
        for q in ME['T'][1]['C']: famsplit ^= V([*X3, p, q])
    got = (len(ME['J']), mstar, tor(s5), tor(closed), tor(Ts), tor(famsplit), tor(s5 ^ closed))
    check("(10) named set E: N, m*, ord sigma_5, closed part, type, split family, split part", got == (19, 152, 152, 152, 142, 238, 238), got)
    check("(10) [X] named set E: the type {4,8,9} + {0|64} + {1|65} sits below m*", tor(Ts) < mstar)
    check("(10) named set E: m* is the three-lone family of tree 0", tor(fam[(X3, (0,), None)]) == 152)

NAMED_D = ([(0, 5, [3]), (3, 5, [2]), (1, 5, [2, 4])], [84])
NAMED_D_J = [0, 1, 3, 5, 7, 8, 17, 21, 32, 33, 35, 37, 39, 40, 49, 53, 84]
NAMED_E = ([(0, 6, [4, 5]), (1, 6, [4, 5])], [4, 8, 9])

# ---------------- general tries of cherries with one lone point (claim 11) ----------------
def gt_gen(rnd, nch, M):
    """a random trie of nch cherries (mutual nearest pairs) and one lone point x outside every cherry; None if not found"""
    for _ in range(200):
        bases = rnd.sample(range(1 << M), nch); chs = []
        for a in bases:
            near = max([v2(a - b2) for b2 in bases if b2 != a] + [-1])
            if near + 1 > M + 2: break
            chs.append((a, a + (1 << rnd.randrange(near + 1, M + 3))))
        if len(chs) < nch: continue
        pts = [p for c_ in chs for p in c_]
        if not all(all(v2(p - z) < v2(c_[0] - c_[1]) for z in pts if z not in c_) for c_ in chs for p in c_): continue
        for _ in range(200):
            x = rnd.randrange(1 << (M + 3))
            if x not in pts and all(v2(x - c_[0]) < v2(c_[0] - c_[1]) for c_ in chs): return chs, x
    return None

def gt_wB(B, d, beta, m):
    """weighted code weight of a class set B on one side of a node at depth d (levels l in (d, beta);
    f_l = 2^l, or 2^(l+1) - 1 when x meets the side at depth l - 1)"""
    levels = list(range(d + 1, beta)); best = None
    f = {l: ((1 << (l + 1)) - 1) if m == l - 1 else (1 << l) for l in levels}
    for r_ in range(0, len(levels) + 1):
        for Jl in itertools.combinations(levels, r_):
            if sum(1 for K in B if all((K[0] >> l) & 1 for l in Jl)) % 2:
                val = sum(f[l] for l in Jl)
                if best is None or val < best: best = val
    return best

def gt_families(chs, x):
    """refined families F(N, c0, c1): key -> (members, formula value eps0 + eps1 + 2^(d+2) + w(B0) + w(B1), committees)"""
    b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; m = {c_: v2(x - c_[0]) for c_ in chs}
    fam = {}
    for z, z2 in itertools.combinations(chs, 2):
        d = v2(z[0] - z2[0]); s0, s1 = (z, z2) if not (z[0] >> d) & 1 else (z2, z)
        key = (d, z[0] & ((1 << d) - 1), (b[s0], mu[s0]), (b[s1], mu[s1]))
        if key not in fam:
            B0 = [c_ for c_ in chs if (b[c_], mu[c_]) == key[2] and v2(c_[0] - s0[0]) > d and v2(c_[0] - s1[0]) == d]
            B1 = [c_ for c_ in chs if (b[c_], mu[c_]) == key[3] and v2(c_[0] - s1[0]) > d and v2(c_[0] - s0[0]) == d]
            val = (b[s0] + 2 * mu[s0] + b[s1] + 2 * mu[s1] + (1 << (d + 2)) + gt_wB(B0, d, v2(s0[0] - s0[1]), m[s0])
                   + gt_wB(B1, d, v2(s1[0] - s1[1]), m[s1]))
            fam[key] = (set(B0) | set(B1), val, [])
        fam[key][2].append((z, z2))
    return fam, b, mu

def part11(rnd):
    # (a), (b): exact refined families and exact even-H type sums on a seeded sample of small tries
    n_r = 0
    for _ in range(40):
        if n_r == 8: break
        g = gt_gen(rnd, rnd.choice([3, 4, 5]), rnd.choice([3, 4]))
        if g is None: continue
        chs, x = g; n_r += 1
        fam, b, mu = gt_families(chs, x)
        exact = {}
        for key, (mem, val, comms) in fam.items():
            s_ = 0
            for z, z2 in comms: s_ ^= V([x, *z, *z2])
            exact[key] = tor(s_)
            check("(11a) refined family order = eps0 + eps1 + 2^(d+2) + w(B0) + w(B1)", exact[key] == val, (chs, x, key))
        mstar = min(v_ for v_ in exact.values() if v_ is not None)
        COUNT["(11) [T] sample tries with m* > min over cherries of 4b + 4mu (the r-tree ceiling does not transfer)"] += int(mstar > min(4 * b[z] + 4 * mu[z] for z in chs))
        for K in chs:
            for u, w in itertools.combinations([c_ for c_ in chs if c_ != K], 2):
                Ts = 0
                for p in u:
                    for q in w: Ts ^= V([x, *K, p, q])
                o = tor(Ts); L = min(lb2([b[K], b[u], b[w]], [mu[K], mu[u], mu[w]], 0, 1, 2, chord(u[0], w[0])).values())
                check("(11b) H=2 type: ord >= digit LB > m*", (o is None or o >= L) and L > mstar, (chs, x, K, u, w, o, L, mstar))
        for four in itertools.combinations(chs, 4):
            Ts = 0
            for pick in itertools.product(*four): Ts ^= V([x, *pick])
            o = tor(Ts); L = lb4([b[z] for z in four], [mu[z] for z in four], [0, 1, 2, 3])
            check("(11b) H=4 type: ord >= Leibniz bound > m*", (o is None or o >= L) and L > mstar)
    check("(11) sample of eight tries", n_r == 8)
    # (c) digit sweep (no series): LB > the least refined family through a touched cherry; Leibniz bound > m*
    n2 = n4 = 0; worst = 10 ** 9
    for _ in range(800):
        g = gt_gen(rnd, rnd.choice([3, 4, 5, 6, 7]), rnd.choice([3, 4, 5, 6]))
        if g is None: continue
        chs, x = g; fam, b, mu = gt_families(chs, x); ms = min(v_[1] for v_ in fam.values())
        for K in chs:
            for u, w in itertools.combinations([c_ for c_ in chs if c_ != K], 2):
                L = min(lb2([b[K], b[u], b[w]], [mu[K], mu[u], mu[w]], 0, 1, 2, chord(u[0], w[0])).values())
                gtouch = min(v_[1] for v_ in fam.values() if v_[0] & {K, u, w})
                assert L > gtouch >= ms, (chs, x, K, u, w); n2 += 1; worst = min(worst, L - gtouch)
        for four in itertools.combinations(chs, 4):
            assert lb4([b[z] for z in four], [mu[z] for z in four], [0, 1, 2, 3]) > ms; n4 += 1
    COUNT["(11c) sweep, H=2 types: digit LB > least refined family through a touched cherry"] += n2
    COUNT["(11c) sweep, H=4 placements: Leibniz bound > m*"] += n4
    check("(11c) sweep: smallest margin >= 1", worst >= 1, worst)
    # (d) named set F: the touched pairs alone do not suffice; a class diagonal through K does
    chs, x = NAMED_F
    fam, b, mu = gt_families(chs, x)
    exact = {}
    for key, (mem, val, comms) in fam.items():
        s_ = 0
        for z, z2 in comms: s_ ^= V([x, *z, *z2])
        exact[key] = tor(s_)
    mstar = min(v_ for v_ in exact.values() if v_ is not None)
    u, w = (6, 14), (2, 10); outs = []
    for K in [(5, 13), (3, 11), (7, 15), (1, 9)]:
        Ts = 0
        for p in u:
            for q in w: Ts ^= V([x, *K, p, q])
        L = min(lb2([b[K], b[u], b[w]], [mu[K], mu[u], mu[w]], 0, 1, 2, chord(u[0], w[0])).values())
        pairs = sorted(fam[k_][1] for k_ in fam if any(set(zz) in ({K, u}, {K, w}, {u, w}) for zz in fam[k_][2]))
        outs.append((tor(Ts), L, pairs))
    J = sorted([p for c_ in chs for p in c_] + [x])
    got = (len(J), mstar, tor(sigma5(J)), outs[0])
    check("(11d) named set F: N = 15, m* = 36 = ord sigma_5; type order 42 > LB 38 < 40 = both families through a touched pair",
          got == (15, 36, 36, (42, 38, [40, 40])) and all(o_ == outs[0] for o_ in outs), got)
    check("(11d) named set F: m* is attained by class-(8,1) families through K = {5,13}",
          any((5, 13) in fam[k_][0] and exact[k_] == 36 for k_ in fam))

NAMED_F = ([(5, 13), (3, 11), (7, 15), (6, 14), (0, 32), (2, 10), (1, 9)], 60)

# ---------------- family-level G2 with three lone points (claim 12) ----------------
def psum(C, y0, j):
    s_ = 0
    for p in C:
        z = y(p) ^ y0; zp = 1
        for _ in range(j): zp = mul(zp, z)
        s_ ^= zp
    return s_

def lb3(Eu, Ev, mub, muc, cpq, rho2, rho3, c23):
    """six Laplace digit bounds of a (3 lone, H=2) type, centre x1, R = X3"""
    Em = min(Eu, Ev); eR = rho2 + rho3 + c23
    t_ = [Em + eR + 2 * (rho2 + rho3), min(2 * cpq, mub + Eu, muc + Ev) + 2 * eR, 3 * Em + eR + rho2 + rho3,
          min(Eu + 2 * muc, Ev + 2 * mub) + eR + min(2 * c23, rho2 + rho3), Eu + Ev + 2 * Em + eR + c23,
          min(2 * mub + 3 * Ev, 2 * muc + 3 * Eu) + eR]
    return Eu + Ev + min(t_)

def fam_LB(Tb, Tc, X3, k):
    """digit lower bound of the cross-tree split family, centred in tree b"""
    eX = sum(chord(a, c_) for a, c_ in itertools.combinations(X3, 2))
    Wb = Tb['b'] + sum(1 << l for l in Tb['D']); Wc = Tc['b'] + sum(1 << l for l in Tc['D'])
    tb, tc = Tb['t'], Tc['t']; nu = sorted(1 << v2(x - Tb['base']) for x in X3); mW = min(Wb, Wc)
    xs = [2 * nu[0] + 2 * nu[1] + mW, nu[0] + nu[1] + 3 * mW, nu[0] + Wb + Wc + 2 * mW, eX + min(1 << tb, 1 << tc, 2 * k),
          2 * nu[0] + min(Wb + min(1 << tc, 2 * k), (1 << tb) + Wc), min((1 << tb) + 3 * Wc, 3 * Wb + min(1 << tc, 2 * k))]
    return eX + Wb + Wc + min(xs)

def C3(Ts, X3):
    eX = sum(chord(a, c_) for a, c_ in itertools.combinations(X3, 2))
    return eX + 2 * Ts['b'] + 2 * sum(1 << v2(x - Ts['base']) for x in X3) - 1

def part12(rnd):
    cfgs = [mt_build(NAMED_E[0], NAMED_E[1])] + [mt_random(rnd, 2, 3, 15) for _ in range(5)]
    for M in cfgs:
        T = M['T']; X = M['X']
        for v, tv in enumerate(T):
            y0 = y(tv['C'][0]); W = tv['b'] + sum(1 << l for l in tv['D'])
            mid = tv['base'] + (1 << (tv['beta'] - 1)) + sum(1 << (l - 1) for l in tv['D'])
            check("(12) cube sum of points: sum over C_v of y = T^W y(centre)", same(psum(tv['C'], y0, 1), mul(Tpow_int(W), y(mid))))
            check("(12) ord P3 = W + 2^t", tor(psum(tv['C'], y0, 3)) == W + (1 << tv['t']))
        for X3 in itertools.combinations(X, 3):
            VX = H.V([y(x) for x in X3])
            for v, tv in enumerate(T):
                s3 = 0
                for K in tv['ch']: s3 ^= V([*X3, *K])
                check("(12) the three-lone family of C_v sits at or below C3(v)", tor(s3) is not None and tor(s3) <= C3(tv, X3))
            for b_, c_ in itertools.permutations(range(len(T)), 2):
                Cb, Cc = T[b_]['C'], T[c_]['C']; y0 = y(Cb[0])
                d = [y(x) ^ y0 for x in X3]
                e1 = d[0] ^ d[1] ^ d[2]; e2 = mul(d[0], d[1]) ^ mul(d[0], d[2]) ^ mul(d[1], d[2]); e3 = mul(mul(d[0], d[1]), d[2])
                sq = lambda a: mul(a, a)
                P1, P3, Q1, Q3 = psum(Cb, y0, 1), psum(Cb, y0, 3), psum(Cc, y0, 1), psum(Cc, y0, 3)
                rhs = (mul(sq(e2) ^ mul(e1, e3), mul(mul(P1, Q1), P1 ^ Q1)) ^ mul(e2, mul(mul(P1, Q1), mul(sq(P1), P1) ^ mul(sq(Q1), Q1)))
                       ^ mul(e1, sq(mul(mul(P1, Q1), P1 ^ Q1))) ^ mul(VX, mul(P1, Q3) ^ mul(P3, Q1))
                       ^ mul(sq(e1) ^ e2, mul(sq(P1), Q3) ^ mul(P3, sq(Q1))) ^ mul(P3, sq(sq(Q1))) ^ mul(sq(sq(P1)), Q3))
                famsum = 0
                for p in Cb:
                    for q in Cc: famsum ^= V([*X3, p, q])
                check("(12) power-sum identity for the cross-tree split family", same(famsum, mul(VX, rhs)))
                k = 1 << v2(T[b_]['base'] - T[c_]['base'])
                L = fam_LB(T[b_], T[c_], X3, k)
                check("(12) cross-tree split family: ord >= digit LB > min_s C3(s) >= m*",
                      (tor(famsum) is None or tor(famsum) >= L) and L > min(C3(T[b_], X3), C3(T[c_], X3)))
            # same-tree types: per-type digit bound beats C3 of their tree
            for v, tv in enumerate(T):
                for u, w in itertools.combinations(tv['ch'], 2):
                    x1, x2, x3 = X3
                    L = lb3(tv['b'], tv['b'], 1 << v2(x1 - tv['base']), 1 << v2(x1 - tv['base']), chord(u[0], w[0]),
                            chord(x1, x2), chord(x1, x3), chord(x2, x3))
                    Ts = 0
                    for p in u:
                        for q in w: Ts ^= V([*X3, p, q])
                    check("(12) same-tree (3 lone, H=2) type: ord >= digit LB > C3(tree)", (tor(Ts) is None or tor(Ts) >= L) and L > C3(tv, X3))
    # digit sweep (no series) of the two inequalities
    n1 = n2 = 0
    for _ in range(6000):
        K_ = rnd.choice([1, 2, 3]); bases = rnd.sample(range(1 << K_), 2); T = []
        for bs in bases:
            t = rnd.randrange(K_, K_ + 3); be = rnd.randrange(t + 2, t + 5)
            T.append(dict(base=bs, b=1 << be, t=t, D=sorted(set([t] + [d for d in range(t + 1, be) if rnd.random() < 0.4]))))
        X = []
        for _ in range(400):
            if len(X) == 3: break
            z = rnd.randrange(1 << 9)
            if all(v2(z - tv['base']) < tv['t'] for tv in T) and z not in X: X.append(z)
        if len(X) < 3: continue
        k = 1 << v2(bases[0] - bases[1])
        for b_, c_ in ((0, 1), (1, 0)):
            assert fam_LB(T[b_], T[c_], X, k) > min(C3(T[0], X), C3(T[1], X)); n1 += 1
        for tv in T:
            for d in tv['D']:
                for i1 in range(3):
                    x1 = X[i1]; o_ = [X[j] for j in range(3) if j != i1]; mu1 = 1 << v2(x1 - tv['base'])
                    assert lb3(tv['b'], tv['b'], mu1, mu1, 1 << d, chord(x1, o_[0]), chord(x1, o_[1]), chord(o_[0], o_[1])) > C3(tv, X); n2 += 1
    COUNT["(12) sweep: cross-tree family digit LB > min_s C3(s)"] += n1
    COUNT["(12) sweep: same-tree type digit LB > C3(tree)"] += n2

def Tpow_int(n):
    r_ = 1
    for i in range(n.bit_length()):
        if n >> i & 1: r_ = mul(r_, D(1 << i))
    return r_

# ---------------- split families of a general trie via class moments (claims 13-16) ----------------
def wcode_set(A):
    """code weight w(A) = least i with an odd number of a in A containing i bitwise (0 when |A| is odd)"""
    i = 0
    while True:
        if sum(1 for a in A if (i & a) == i) % 2: return i
        i += 1

def gt_split_families(chs, x):
    """split families (H = 2) as product sets B_K x B_u x B_w of class sets on the sides of the two meeting nodes"""
    b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; cls = {c_: (b[c_], mu[c_]) for c_ in chs}
    def side_set(c_, d):
        return tuple(sorted(z for z in chs if cls[z] == cls[c_] and (z[0] - c_[0]) % (1 << (d + 1)) == 0))
    out = {}
    for K in chs:
        for u, w in itertools.combinations([c_ for c_ in chs if c_ != K], 2):
            trio = {'K': K, 'u': u, 'w': w}
            dd = {(i, j): v2(trio[i][0] - trio[j][0]) for i, j in itertools.combinations('Kuw', 2)}
            d1 = min(dd.values()); low = [p_ for p_, dv in dd.items() if dv > d1]
            if not low: continue
            pair = low[0]; d2 = dd[pair]
            dep = {c_: (d2 if c_ in pair else d1) for c_ in 'Kuw'}
            BK, Bu, Bw = (side_set(trio[c_], dep[c_]) for c_ in 'Kuw')
            key = (BK, frozenset([Bu, Bw]))
            if key not in out: out[key] = (BK, Bu, Bw, dep['K'], dep['u'], dep['w'])
    return out

def class_moments(B, yx):
    """P1, P3 of the point set of B (centre x) and the bivector moments Omega_lm = sum_K V(x,K) g_lm(K)"""
    P1 = P3 = 0
    for c_ in B:
        for p in c_:
            z = y(p) ^ yx; P1 ^= z; P3 ^= mul(mul(z, z), z)
    Om = {lm: 0 for lm in ('12', '13', '23', '14', '24', '34')}
    for K in B:
        k, k2 = y(K[0]) ^ yx, y(K[1]) ^ yx; N = mul(k, k2); e = k ^ k2; Vk = mul(N, e)
        for lm, gv in (('12', 1), ('13', e), ('23', N), ('14', mul(e, e) ^ N), ('24', mul(N, e)), ('34', mul(N, N))):
            Om[lm] ^= mul(Vk, gv)
    return P1, P3, Om

COMP = {'12': '34', '13': '24', '14': '23', '23': '14', '24': '13', '34': '12'}
def pluecker(Om, U, U3, W, W3):
    sq = lambda a: mul(a, a)
    M = {'12': mul(mul(U, W), U ^ W), '13': mul(U, W3) ^ mul(U3, W), '14': mul(mul(U, W), mul(sq(U), U) ^ mul(sq(W), W)),
         '23': mul(sq(U), W3) ^ mul(U3, sq(W)), '24': sq(mul(mul(U, W), U ^ W)), '34': mul(U3, sq(sq(W))) ^ mul(sq(sq(U)), W3)}
    tot = 0
    for lm in Om: tot ^= mul(Om[lm], M[COMP[lm]])
    return tot

def fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw):
    """digit lower bound of a split family from the class-moment bounds"""
    b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; m = {c_: v2(x - c_[0]) for c_ in chs}
    K, u, w = BK[0], Bu[0], Bw[0]; eps = lambda c_: b[c_] + 2 * mu[c_]
    wK = wcode_set([c_[0] for c_ in BK]); wfK = gt_wB(list(BK), dK, v2(K[0] - K[1]), m[K])
    U = b[u] + wcode_set([c_[0] for c_ in Bu]); W = b[w] + wcode_set([c_[0] for c_ in Bw])
    P3u = min(3 * b[u], eps(u) + gt_wB(list(Bu), du, v2(u[0] - u[1]), m[u]))
    P3w = min(3 * b[w], eps(w) + gt_wB(list(Bw), dw, v2(w[0] - w[1]), m[w]))
    eK, bK, mK = eps(K), b[K], mu[K]
    return min(eK + 4 * mK + wK + U + W + min(U, W), eK + 2 * mK + bK + wK + min(U + P3w, P3u + W),
               eK + 2 * mK + wK + U + W + 3 * min(U, W), eK + 2 * mK + wK + min(2 * U + P3w, P3u + 2 * W),
               eK + bK + wK + 2 * U + 2 * W + 2 * min(U, W), eK + wfK + min(P3u + 4 * W, 4 * U + P3w))

def part13_16(rnd):
    # (14) the code-weight lemma on random sets of integers
    for _ in range(60):
        Mset = rnd.sample(range(0, 300), rnd.choice([1, 2, 3, 4, 5, 6, 8]))
        s_ = 0
        for mm in Mset: s_ ^= y(mm)
        check("(14) code-weight lemma: ord_T sum_(m in M) y(m) = w(M)", tor(s_) == wcode_set(Mset), Mset)
    # (13)-(16) on a seeded sample of small tries, with exact sums
    n_t = 0
    while n_t < 5:
        g = gt_gen(rnd, rnd.choice([4, 5]), rnd.choice([3, 4]))
        if g is None: continue
        chs, x = g; n_t += 1; yx = y(x)
        b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; m = {c_: v2(x - c_[0]) for c_ in chs}
        fam, _, _ = gt_families(chs, x)
        ex_ = {}
        for key, (mem, val, comms) in fam.items():
            s_ = 0
            for z, z2 in comms: s_ ^= V([x, *z, *z2])
            ex_[key] = tor(s_)
        mstar = min(v_ for v_ in ex_.values() if v_ is not None)
        for (BK, Bu, Bw, dK, du, dw) in gt_split_families(chs, x).values():
            exact = 0
            for K in BK:
                for u in Bu:
                    for w in Bw:
                        for p in u:
                            for q in w: exact ^= V([x, *K, p, q])
            P1u, P3u, _ = class_moments(Bu, yx); P1w, P3w, _ = class_moments(Bw, yx); _, _, Om = class_moments(BK, yx)
            check("(13) split family = sum Omega_lm(B_K) M_ij(Pi_u, Pi_w) (Pluecker)", same(exact, pluecker(Om, P1u, P3u, P1w, P3w)))
            for B, P1, P3, dB in ((Bu, P1u, P3u, du), (Bw, P1w, P3w, dw)):
                check("(14) ord P1 = b + w(B)", tor(P1) == chord(*B[0]) + wcode_set([c_[0] for c_ in B]))
                s3 = 0
                for c_ in B: s3 ^= mul(mul(y(c_[0]) ^ y(c_[1]), y(c_[0]) ^ y(c_[1])), y(c_[0]) ^ y(c_[1])) ^ H.V([yx, y(c_[0]), y(c_[1])])
                check("(14) P3 = sum eps^3 + sum V(x, a, a')", same(P3, s3))
            K = BK[0]; eK = b[K] + 2 * mu[K]; wK = wcode_set([c_[0] for c_ in BK])
            og = {'12': 0, '13': b[K], '23': 2 * mu[K], '14': 2 * mu[K], '24': 2 * mu[K] + b[K], '34': 4 * mu[K]}
            for lm in Om:
                check("(15) Omega_lm(B_K) >= eps + ord g_lm + w(B_K)", tor(Om[lm]) is None or tor(Om[lm]) >= eK + og[lm] + wK)
            check("(15) Omega_12(B_K) = sum V(x,K) has order eps + w_f(B_K) (F1)",
                  tor(Om['12']) == eK + gt_wB(list(BK), dK, v2(K[0] - K[1]), m[K]))
            L = fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw); o = tor(exact)
            loc = min(v_[1] for v_ in fam.values() if v_[0] & (set(BK) | set(Bu) | set(Bw)))
            check("(16) split family: ord >= digit LB > least refined family through its cherries >= m*",
                  (o is None or o >= L) and L > loc >= mstar, (chs, x, BK, Bu, Bw, o, L, loc))
    # (16) digit sweep (no series)
    n = 0; worst = 10 ** 9
    for _ in range(200):
        g = gt_gen(rnd, rnd.choice([4, 5, 6, 7, 8]), rnd.choice([3, 4, 5, 6]))
        if g is None: continue
        chs, x = g; fam, _, _ = gt_families(chs, x)
        for (BK, Bu, Bw, dK, du, dw) in gt_split_families(chs, x).values():
            L = fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw)
            loc = min(v_[1] for v_ in fam.values() if v_[0] & (set(BK) | set(Bu) | set(Bw)))
            assert L > loc, (chs, x, BK, Bu, Bw); n += 1; worst = min(worst, L - loc)
    COUNT["(16) sweep: split-family digit LB > least refined family through its cherries"] += n
    check("(16) sweep: smallest margin >= 1", worst >= 1, worst)
    # (16) named set F at family level: the class-(8,1) set of K enters with its code weight
    chs, x = NAMED_F
    for (BK, Bu, Bw, dK, du, dw) in gt_split_families(chs, x).values():
        if set(Bu) | set(Bw) == {(6, 14), (2, 10)} and (5, 13) in BK:
            exact = 0
            for K in BK:
                for u in Bu:
                    for w in Bw:
                        for p in u:
                            for q in w: exact ^= V([x, *K, p, q])
            got = (len(BK), wcode_set([c_[0] for c_ in BK]), tor(exact), fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw))
            check("(16) named set F: B_K = four class-(8,1) cherries, w(B_K) = 6, split family order 49 >= digit LB 44 > 36 = m*",
                  got == (4, 6, 49, 44), got)

# ---------------- the bivector bound and the digit lemma's case table (claims 17-18) ----------------
def lattice_h(a, beta, x, gname):
    """h = V(x, {a, a + 2^beta}) g at any lattice point a (centre x)"""
    k, k2 = y(a) ^ y(x), y(a + (1 << beta)) ^ y(x); N = mul(k, k2); e = k ^ k2
    g = {'1': 1, 'eps': e, 'N': N, 'N eps': mul(N, e), 'N^2': mul(N, N), 'eps^2': mul(e, e)}[gname]
    return mul(mul(N, e), g)

def part17(rnd):
    """(17) Moebius coefficients of h = V(x,K) g over the cube of a class set cost at least 2^l per direction"""
    n_sets = 0
    for _ in range(60):
        if n_sets >= 10: break
        g_ = gt_gen(rnd, rnd.choice([5, 6, 7]), rnd.choice([3, 4]))
        if g_ is None: continue
        chs, x = g_
        b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}
        groups = collections.defaultdict(list)
        for c_ in chs: groups[(b[c_], mu[c_], c_[0] & 1)].append(c_)
        for B in groups.values():
            if len(B) < 2: continue
            be = v2(B[0][0] - B[0][1]); bases = [c_[0] for c_ in B]
            var = [l for l in range(be) if len({(a >> l) & 1 for a in bases}) == 2]
            a0 = bases[0] & ~sum(1 << l for l in var)
            n_sets += 1
            ordh = lambda gname: tor(lattice_h(a0, be, x, gname))
            for gname in ('1', 'eps', 'N', 'N eps', 'N^2', 'eps^2'):
                base_ord = ordh(gname)
                for r_ in range(1, min(3, len(var)) + 1):
                    for Jl in itertools.combinations(var, r_):
                        nu = 0
                        for s_ in range(r_ + 1):
                            for S in itertools.combinations(Jl, s_):
                                nu ^= lattice_h(a0 + sum(1 << l for l in S), be, x, gname)
                        o = tor(nu)
                        check("(17) Moebius coefficient nu_J(V g) >= ord(V g) + sum_(l in J) 2^l", o is None or o >= base_ord + sum(1 << l for l in Jl))
            # Omega_14 = sum V eps^2 + Omega_23
            yx = y(x); _, _, Om = class_moments(B, yx)
            s_ = 0
            for c_ in B: s_ ^= lattice_h(c_[0], be, x, 'eps^2')
            check("(17) Omega_14 = sum V eps^2 + Omega_23", same(Om['14'], s_ ^ Om['23']))
    check("(17) ten class sets", n_sets >= 10)

def gt_split_families_roles(chs, x):
    """as gt_split_families, with the roles: depth of the upper node d1, lower node d2, which class is the singleton"""
    b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; cls = {c_: (b[c_], mu[c_]) for c_ in chs}
    def side_set(c_, d):
        return tuple(sorted(z for z in chs if cls[z] == cls[c_] and (z[0] - c_[0]) % (1 << (d + 1)) == 0))
    out = {}
    for K in chs:
        for u, w in itertools.combinations([c_ for c_ in chs if c_ != K], 2):
            trio = {'K': K, 'u': u, 'w': w}
            dd = {(i, j): v2(trio[i][0] - trio[j][0]) for i, j in itertools.combinations('Kuw', 2)}
            d1 = min(dd.values()); low = [p_ for p_, dv in dd.items() if dv > d1]
            if not low: continue
            pair = low[0]; d2 = dd[pair]; single = [c_ for c_ in 'Kuw' if c_ not in pair][0]
            dep = {c_: (d2 if c_ in pair else d1) for c_ in 'Kuw'}
            Bs = {c_: side_set(trio[c_], dep[c_]) for c_ in 'Kuw'}
            key = (Bs['K'], frozenset([Bs['u'], Bs['w']]))
            if key not in out: out[key] = (trio, Bs, dep, d1, d2, single, pair, side_set)
    return out

def part18(rnd):
    """(18) the case table of the digit lemma"""
    st = collections.Counter(); worst = (10 ** 9, None)
    for _ in range(300):
        g_ = gt_gen(rnd, rnd.choice([4, 5, 6, 7, 8]), rnd.choice([3, 4, 5, 6]))
        if g_ is None: continue
        chs, x = g_
        b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; m = {c_: v2(x - c_[0]) for c_ in chs}
        eps = {c_: b[c_] + 2 * mu[c_] for c_ in chs}; beta = {c_: v2(c_[0] - c_[1]) for c_ in chs}
        for (trio, Bs, dep, d1, d2, single, pair, side_set) in gt_split_families_roles(chs, x).values():
            L = fam_digit_LB(chs, x, Bs['K'], Bs['u'], Bs['w'], dep['K'], dep['u'], dep['w'])
            def diag(c_):
                B = Bs[c_]; cc = trio[c_]
                dB = min(v2(p_[0] - q_[0]) for p_, q_ in itertools.combinations(B, 2))
                H0 = [p_ for p_ in B if not (p_[0] >> dB) & 1]; H1 = [p_ for p_ in B if (p_[0] >> dB) & 1]
                assert all(not (dB < l_ < beta[cc] and m[cc] == l_ - 1) for l_ in range(beta[cc]))   # halves are never odd-led
                return 2 * eps[cc] + (1 << (dB + 2)) + gt_wB(H0, dB, beta[cc], m[cc]) + gt_wB(H1, dB, beta[cc], m[cc])
            z, z2 = trio[pair[0]], trio[pair[1]]
            LP = eps[z] + eps[z2] + (1 << (d2 + 2)) + gt_wB(list(Bs[pair[0]]), d2, beta[z], m[z]) + gt_wB(list(Bs[pair[1]]), d2, beta[z2], m[z2])
            ss = trio[single]
            TP = {c_: eps[trio[c_]] + eps[ss] + (1 << (d1 + 2)) + gt_wB(list(side_set(trio[c_], d1)), d1, beta[trio[c_]], m[trio[c_]])
                  + gt_wB(list(Bs[single]), d1, beta[ss], m[ss]) for c_ in pair}
            bt = {c_: b[trio[c_]] for c_ in 'Kuw'}
            eq = bt['K'] == bt['u'] == bt['w']
            des = 'K' if eq else min('Kuw', key=lambda c_: (bt[c_], mu[trio[c_]]))
            if len(Bs[des]) >= 2:
                D_ = diag(des); dd_ = trio[des]
                check("(18a) a class set with >= 2 cherries has top diagonal <= 4b + 4mu", D_ <= 4 * b[dd_] + 4 * mu[dd_])
                check("(18b) designated class with a diagonal: LB > its diagonal", L > D_); ceil_ = D_; case = 'b'
            elif eq and des in pair:
                check("(18c) equal chords, K singleton in the lower pair: LB > lower-pair family", L > LP); ceil_ = LP; case = 'c'
            elif eq:
                ceil_ = min(TP.values()); check("(18c) equal chords, K singleton at the top: LB > top-pair family", L > ceil_); case = 'c'
            elif des in pair:
                ceil_ = min(LP, TP[des]); check("(18d) [T] unequal, designated singleton in the lower pair: LB > min(LP, TP)", L > ceil_); case = 'd'
            else:
                ceil_ = min(TP.values()); check("(18d) [T] unequal, designated singleton at the top: LB > top-pair family", L > ceil_); case = 'd'
            if L - ceil_ < worst[0]: worst = (L - ceil_, case, eq, des == single)
    check("(18e) smallest margin 1, in case (d) with the designated singleton at the top", worst[0] == 1 and worst[1] == 'd' and worst[3], worst)

# ---------------- case (d) closed: placements, the union rule, and H = 4 (claim 19) ----------------
def part19(rnd):
    # (19a) the union rule on random class sets: w_f(U) <= min(w_f(U'), w_f(U'')) + f_t
    n = 0
    while n < 400:
        d = rnd.randrange(0, 3); be = d + rnd.randrange(2, 6); m_ = rnd.randrange(0, be)
        lv = list(range(d + 1, be)); base = rnd.randrange(1 << (d + 1))
        cube = [base + sum(bb << l for bb, l in zip(bits, lv)) for bits in itertools.product((0, 1), repeat=len(lv))]
        U = [(a, 0) for a in rnd.sample(cube, rnd.randrange(2, len(cube) + 1))]
        t = rnd.choice(lv); U1 = [c_ for c_ in U if not (c_[0] >> t) & 1]; U2 = [c_ for c_ in U if (c_[0] >> t) & 1]
        if not U1 or not U2: continue
        f_t = ((1 << (t + 1)) - 1) if m_ == t - 1 else (1 << t)
        check("(19a) union rule: w_f(U) <= min(w_f(U'), w_f(U'')) + f_t", gt_wB(U, d, be, m_) <= min(gt_wB(U1, d, be, m_), gt_wB(U2, d, be, m_)) + f_t)
        n += 1
    # (19b), (19c): the placement routes of case (d) on split families; (19d) H = 4
    for _ in range(450):
        g_ = gt_gen(rnd, rnd.choice([4, 5, 6, 7, 8]), rnd.choice([3, 4, 5, 6]))
        if g_ is None: continue
        chs, x = g_
        b = {c_: chord(*c_) for c_ in chs}; mu = {c_: chord(x, c_[0]) for c_ in chs}; m = {c_: v2(x - c_[0]) for c_ in chs}
        eps = {c_: b[c_] + 2 * mu[c_] for c_ in chs}; beta = {c_: v2(c_[0] - c_[1]) for c_ in chs}
        for (trio, Bs, dep, d1, d2, single, pair, side_set) in gt_split_families_roles(chs, x).values():
            bt = {c_: b[trio[c_]] for c_ in 'Kuw'}
            if bt['K'] == bt['u'] == bt['w']: continue
            des = min('Kuw', key=lambda c_: (bt[c_], mu[trio[c_]]))
            if len(Bs[des]) >= 2: continue
            L = fam_digit_LB(chs, x, Bs['K'], Bs['u'], Bs['w'], dep['K'], dep['u'], dep['w'])
            mass = {c_: b[trio[c_]] + wcode_set([z[0] for z in Bs[c_]]) for c_ in 'Kuw'}
            def TP(top, c_):
                zz, ss = trio[c_], trio[top]
                return (eps[zz] + eps[ss] + (1 << (d1 + 2)) + gt_wB(list(side_set(zz, d1)), d1, beta[zz], m[zz])
                        + gt_wB(list(Bs[top]), d1, beta[ss], m[ss]))
            if des in pair:
                z_ = [c_ for c_ in pair if c_ != des][0]; s_, zz, zt = trio[des], trio[z_], trio[single]
                LP = eps[s_] + eps[zz] + (1 << (d2 + 2)) + gt_wB(list(Bs[z_]), d2, beta[zz], m[zz])
                if m[zt] < d1: pl = 'P1'
                elif m[zt] > d1: pl = 'P2'
                elif m[s_] == m[zz] and d1 < m[s_] < d2: pl = 'P3'
                elif m[zz] == d2: pl = 'P4'
                else: pl = 'P5'
                route = LP if (pl == 'P2' or (pl == 'P3' and single != 'K')) else TP(single, des)
                check("(19b) case (d), designated cherry below: LB > the route's ceiling (%s)" % pl, L > route, (chs, x, pl))
            else:
                s_ = trio[des]; c1, c2 = pair
                if m[s_] < d1: pl = 'Q1'
                elif m[s_] > d1: pl = 'Q2'
                elif m[trio[c1]] == m[trio[c2]] and d1 < m[trio[c1]] < d2: pl = 'Q3'
                else: pl = 'Q4'
                if pl == 'Q4': c_ = c1 if m[trio[c1]] == d2 else c2
                else: c_ = min(pair, key=lambda cc: mass[cc])
                # the coupled bound on the larger class set at the upper node
                zz = trio[c_]; lo = m[zz] if pl == 'Q3' else d1
                path = sum(((1 << (t + 1)) - 1) if m[zz] == t - 1 else (1 << t) for t in range(lo + 1, d2 + 1)) if pl != 'Q4' else 0
                big = gt_wB(list(side_set(zz, d1)), d1, beta[zz], m[zz]); own = gt_wB(list(Bs[c_]), d2, beta[zz], m[zz])
                check("(19c) union bound: w_f(class set at N1) <= w_f(B_c) + sum of f_t on the path (%s)" % pl, big <= own + path)
                check("(19c) case (d), designated cherry on top: LB > TP(s, c) (%s)" % pl, L > TP(single, c_), (chs, x, pl))
        # (19d) H = 4: Leibniz bound > the pair family of the two smallest chords
        for four in itertools.combinations(chs, 4):
            s_ = min(four, key=lambda z: (b[z], mu[z])); c_ = min([z for z in four if z != s_], key=lambda z: (b[z], mu[z]))
            dd = v2(s_[0] - c_[0])
            P_ = eps[s_] + eps[c_] + (1 << (dd + 2)) + gt_wB(list(side_set_all(chs, x, s_, dd)), dd, beta[s_], m[s_]) \
                + gt_wB(list(side_set_all(chs, x, c_, dd)), dd, beta[c_], m[c_])
            check("(19d) H=4 type: Leibniz bound > pair family of the two smallest chords", lb4([b[z] for z in four], [mu[z] for z in four], [0, 1, 2, 3]) > P_)

def side_set_all(chs, x, c_, d):
    b_ = chord(*c_); mu_ = chord(x, c_[0])
    return tuple(sorted(z for z in chs if chord(*z) == b_ and chord(x, z[0]) == mu_ and (z[0] - c_[0]) % (1 << (d + 1)) == 0))

# ---------------- several lone points: families, the uniform bound, G2 (claims 20-22) ----------------
def ml_mutual_pairs(J):
    """the cherries of J: pairs of points that are each other's unique nearest point"""
    near = {}
    for a in J:
        cs = sorted(((v2(a - z), z) for z in J if z != a), reverse=True)
        near[a] = cs[0][1] if len(cs) < 2 or cs[0][0] != cs[1][0] else None
    return set(tuple(sorted((a, z))) for a, z in near.items() if z is not None and near.get(z) == a)

def ml_gen(rnd, nch, s, M):
    """a random trie: nch cherries (exactly the mutual-nearest pairs of J) and s lone points; None if not found"""
    for _ in range(300):
        bases = rnd.sample(range(1 << M), nch); chs = []
        for a in bases:
            near = max([v2(a - b2) for b2 in bases if b2 != a] + [-1])
            if near + 1 > M + 2: break
            chs.append((a, a + (1 << rnd.randrange(near + 1, M + 3))))
        if len(chs) < nch: continue
        pts = [p for c_ in chs for p in c_]; X = []
        for _ in range(300):
            if len(X) == s: break
            z = rnd.randrange(1 << (M + 3))
            if z not in pts and z not in X: X.append(z)
        if len(X) == s and ml_mutual_pairs(pts + X) == set(chs): return sorted(chs), sorted(X)
    return None

def cls3(c_, X3): return (chord(*c_), tuple(v2(x - c_[0]) for x in X3))

def ml_lone3(X3, B):
    """three-lone family X3 + K over a class set B: (e(X3) + eps_c + w_c(B), w_c(B), varying levels, f, odd-led, m_max)"""
    K = B[0]; be = v2(K[0] - K[1]); ms = [v2(x - K[0]) for x in X3]; mmax = max(ms)
    bases = [c_[0] for c_ in B]; var = [l for l in range(be) if len({(a >> l) & 1 for a in bases}) == 2]
    f = {l: 1 << l for l in var}; top = [x for x, m_ in zip(X3, ms) if m_ == mmax]
    odd = len(top) % 2 == 1 and (mmax + 1) in var
    if odd:
        oR = residue_ord(K[0], [x for x in X3 if x != top[0]])
        f[mmax + 1] = (1 << (mmax + 2)) - 1 if oR is None else min((1 << (mmax + 2)) - 1, (1 << (mmax + 2)) + 2 * int(oR))
    wc = None
    for r_ in range(len(var) + 1):
        for Jl in itertools.combinations(var, r_):
            if sum(1 for a in bases if all((a >> l) & 1 for l in Jl)) % 2:
                val = sum(f[l] for l in Jl); wc = val if wc is None or val < wc else wc
    eps = (1 << be) + 2 * sum(1 << m_ for m_ in ms)
    return energy(X3) + eps + wc, wc, var, f, odd, mmax

def estar(a, X3):
    """depth of the residue mass R = sum_x 1/(y_a + y_x): the deepest depth held by an odd number of X3 after pairs at equal depth cancel"""
    m1, m2, m3 = sorted(v2(x - a) for x in X3)
    return m1 if (m2 == m3 and m1 < m2) else m3

def ml_closed(chs, X):
    """exact closed families: (kind, key, exact order, formula value, member energy); kind = number of lone points"""
    out = []
    for x in X:
        fam, _, _ = gt_families(chs, x)
        for key, (mem, val, comms) in fam.items():
            s_ = 0
            for z, z2 in comms: s_ ^= V([x, *z, *z2])
            out.append((1, (x, key), tor(s_), val, energy([x, *comms[0][0], *comms[0][1]])))
    for X3 in itertools.combinations(X, 3):
        cl = collections.defaultdict(list)
        for c_ in chs: cl[cls3(c_, X3)].append(c_)
        for key, B in cl.items():
            s_ = 0
            for K in B: s_ ^= V([*X3, *K])
            out.append((3, (X3, key), tor(s_), ml_lone3(X3, B)[0], energy([*X3, *B[0]])))
    for X5 in itertools.combinations(X, 5):
        out.append((5, X5, tor(V(list(X5))), energy(X5), energy(X5)))
    return out

def ml_weven_tree(J):
    """o026qh (14): E_v = E_L + E_R + {2^d} + {w + 2^d : w in E_L and E_R} at a node splitting at bit d; W_even = max E_root"""
    def rec(P_, bit):
        if len(P_) <= 1: return set()
        while len({(p >> bit) & 1 for p in P_}) == 1: bit += 1
        A_ = [p for p in P_ if not (p >> bit) & 1]; B_ = [p for p in P_ if (p >> bit) & 1]
        EA, EB = rec(A_, bit + 1), rec(B_, bit + 1)
        return EA | EB | {1 << bit} | {w_ + (1 << bit) for w_ in EA & EB}
    E = rec(sorted(J), 0)
    return max(E) if E else 0

NAMED_G = ([(0, 32), (8, 40)], [1, 2, 4])      # N = 7: the odd-led weight cut by the residue of the other two lone points

def part20(rnd, cfgs, CL):
    for (chs, X), closed in zip(cfgs, CL):
        for kind, key, o, val, e_ in closed:
            if kind == 1: check("(20a) one-lone family = Theorem 27.16 value (intrinsic: the other lone points do not enter)", o == val, (chs, X, key))
            if kind == 5: check("(20c) five-lone family = e(X5)", o == val)
        for X3 in itertools.combinations(X, 3):
            cl = collections.defaultdict(list)
            for c_ in chs: cl[cls3(c_, X3)].append(c_)
            for key, B in cl.items():
                o = [r_[2] for r_ in closed if r_[0] == 3 and r_[1] == (X3, key)][0]
                val, wc, var, f, odd, mmax = ml_lone3(X3, B)
                check("(20b) three-lone family = e(X3) + eps_c + w_c(B), residue rule at m_max + 1", o == val, (chs, X3, B))
                check("(20b) the varying levels of a three-lone class set lie above m_max", all(l > mmax for l in var))
                es = estar(B[0][0], X3)
                check("(20d) residue mass: ord sum_x 1/(y_a + y_x) = -2^(e*)", residue_ord(B[0][0], list(X3)) == -(1 << es))
                check("(20d) odd-led <=> m_max + 1 varies and e* = m_max", odd == ((mmax + 1) in var and es == mmax))
                if odd:
                    COUNT["(20b) ... of which odd-led (count at m_max odd)"] += 1
                    if (1 << (mmax + 1)) < f[mmax + 1] < (1 << (mmax + 2)) - 1:
                        COUNT["(20b) ... of which the odd-led weight is cut by the residue of the other two (2^(t+1) - 2^(e2+1))"] += 1
    # (20e) the direction orders with three lone points, on virtual flips of each class base
    for chs, X in cfgs[:4]:
        for X3 in list(itertools.combinations(X, 3))[:2]:
            for c_ in chs:
                a, be = c_[0], v2(c_[0] - c_[1]); ms = [v2(x - a) for x in X3]; mmax = max(ms)
                base = V([*X3, *c_]); ob = tor(base)
                for l in range(mmax + 1, be):
                    a2 = a ^ (1 << l); o = tor(V([*X3, a2, a2 + (1 << be)]) ^ base) - ob
                    top = [x for x, m_ in zip(X3, ms) if m_ == l - 1]
                    if len(top) % 2 == 0: pred = 1 << l
                    else:
                        oR = residue_ord(a, [x for x in X3 if x != top[0]])
                        pred = (1 << (l + 1)) - 1 if oR is None else min((1 << (l + 1)) - 1, (1 << (l + 1)) + 2 * int(oR))
                    check("(20e) DO with three lone points: ord(rho_l - 1) = 2^l, or min(2^(l+1) - 1, 2^(l+1) + 2 ord R_rest) when odd-led", o == pred, (X3, c_, l))
    # (20e) cube differences: ord nu_J = ord phi + sum_(l in J) f_l for |J| = 2, 3 (the cross terms stay higher)
    n2 = n3 = 0
    for chs, X in cfgs:
        for X3 in itertools.combinations(X, 3):
            for c_ in chs:
                a, be = c_[0], v2(c_[0] - c_[1]); ms = [v2(x - a) for x in X3]; mmax = max(ms); lv = list(range(mmax + 1, be))
                if len(lv) < 2 or (n2 >= 24 and n3 >= 8): continue
                f = ml_lone3(X3, [c_, (a ^ sum(1 << l for l in lv), (a ^ sum(1 << l for l in lv)) + (1 << be))])[3]
                phi = lambda aa: V([*X3, aa, aa + (1 << be)]); o0 = tor(phi(a))
                for r_ in (2, 3):
                    for Jl in itertools.combinations(lv, r_):
                        if (r_ == 2 and n2 >= 24) or (r_ == 3 and n3 >= 8): continue
                        nu = 0
                        for k_ in range(r_ + 1):
                            for S_ in itertools.combinations(Jl, k_): nu ^= phi(a ^ sum(1 << l for l in S_))
                        check("(20e) CT with three lone points: ord nu_J = ord phi + sum_J f_l (|J| = 2, 3)", tor(nu) - o0 == sum(f[l] for l in Jl), (X3, c_, Jl))
                        if r_ == 2: n2 += 1
                        else: n3 += 1
    # named set G
    chs, X = NAMED_G; J = sorted([p for c_ in chs for p in c_] + X)
    closed = ml_closed(chs, X); _, ms_, eC = ml_uniform(chs, X, closed)
    val, wc, var, f, odd, mmax = ml_lone3(tuple(X), chs)
    got = (ml_mutual_pairs(J) == set(chs), sorted(r_[2] for r_ in closed), (val, wc, var, f[3], odd), residue_ord(0, [1, 2]),
           tor(sigma5(J)), ms_, eC, W_even(J))
    check("(20) named set G: N = 7, three-lone family 62 = 4 + 46 + 12 with f_3 = 2^4 - 2^(1+1) (not 15, not 8), = m* = ord sigma_5",
          got == (True, [62, 100, 104, 112], (62, 12, [3], 12, True), -2, 62, 62, 50, 40), got)

def ml_uniform(chs, X, closed=None):
    """m*, e_C and the minimisers of the energy; formula values when closed is None"""
    if closed is None:
        closed = []
        for x in X:
            fam, _, _ = gt_families(chs, x)
            for key, (mem, val, comms) in fam.items(): closed.append((1, (x, key), val, val, energy([x, *comms[0][0], *comms[0][1]])))
        for X3 in itertools.combinations(X, 3):
            cl = collections.defaultdict(list)
            for c_ in chs: cl[cls3(c_, X3)].append(c_)
            for key, B in cl.items():
                v_ = ml_lone3(X3, B)[0]; closed.append((3, (X3, key), v_, v_, energy([*X3, *B[0]])))
        for X5 in itertools.combinations(X, 5): closed.append((5, X5, energy(X5), energy(X5), energy(X5)))
    mstar = min(r_[2] for r_ in closed if r_[2] is not None); eC = min(r_[4] for r_ in closed)
    return closed, mstar, eC

def part21(rnd, cfgs, CL):
    def reduction(chs, X, closed, mstar, eC, We):
        """the bound by kinds of the least-energy committee"""
        for kind, key, o, val, e_ in closed:
            if e_ != eC: continue
            if kind == 1:
                x = key[0]; Jx = sorted([p for c_ in chs for p in c_] + [x])
                check("(21d) one-lone kind: J_x = cherries + x is a one-lone trie (cherries stay mutual nearest, x stays lone)", ml_mutual_pairs(Jx) == set(chs))
                msub = min(r_[3] for r_ in closed if r_[0] == 1 and r_[1][0] == x)
                Wx = ml_weven_tree(Jx)
                check("(21d) one-lone kind: m* <= m*(J_x), Theorem 27.16.4 on J_x, W_even(J_x) <= W_even(J)",
                      mstar <= msub and msub - eC <= Wx - 1 and Wx <= We, (chs, X, key))
            elif kind == 3:
                X3 = key[0]; B = [c_ for c_ in chs if cls3(c_, X3) == key[1]]
                wc = ml_lone3(X3, B)[1]; S = [p for c_ in B for p in c_]
                check("(21d) three-lone kind: m* - e_C <= w_c(B) <= w(S_B) - 1 <= W_even - 1",
                      mstar - eC <= wc <= wcode_set(S) - 1 <= We - 1, (chs, X, key))
            else: check("(21d) five-lone kind: m* <= e(X5) = e_C", mstar <= eC)
    for i_, ((chs, X), closed) in enumerate(zip(cfgs, CL)):
        J = sorted([p for c_ in chs for p in c_] + X)
        closed, mstar, eC = ml_uniform(chs, X, closed)
        We = W_even(J)
        check("(21c) W_even (Gray code over even subsets, lone points included) = the tree recursion", We == ml_weven_tree(J))
        for X3 in itertools.combinations(X, 3):
            cl = collections.defaultdict(list)
            for c_ in chs: cl[cls3(c_, X3)].append(c_)
            for key, B in cl.items():
                S = [p for c_ in B for p in c_]; wB_ = wcode_set([c_[0] for c_ in B]); b_ = chord(*B[0])
                check("(21a) binary-word lemma: w(S_B) = b + w(B), S_B the points of the class set", wcode_set(S) == b_ + wB_)
                val, wc, var, f, odd, mmax = ml_lone3(X3, B)
                ex_ = (f[mmax + 1] - (1 << (mmax + 1))) if odd else 0
                check("(21b) w(B) <= w_c(B) <= w(B) + (odd-led extra) <= b + w(B) - 1", wB_ <= wc <= wB_ + ex_ <= b_ + wB_ - 1)
        reduction(chs, X, closed, mstar, eC, We)
        check("(21e) uniform bound m* - e_C <= W_even - 1 (exact families)", mstar - eC <= We - 1)
        if i_ < 4:
            s5 = tor(sigma5(J)); nmin = sum(1 for r_ in closed if r_[2] == mstar)
            if nmin % 2: check("(21e) ord sigma_5 = m* when the least family is attained an odd number of times", s5 == mstar, (chs, X))
            check("(21e) ord sigma_5 <= e_C + W_even - 1", s5 <= eC + We - 1)
    # formula sweep (no series beyond the residue orders), N up to 21
    n = 0
    while n < 150:
        g_ = ml_gen(rnd, rnd.choice([3, 4, 5, 6, 7, 8]), rnd.choice([3, 3, 5]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, X = g_; n += 1; J = sorted([p for c_ in chs for p in c_] + X)
        closed, mstar, eC = ml_uniform(chs, X); We = ml_weven_tree(J)
        reduction(chs, X, closed, mstar, eC, We)
        check("(21e) sweep: uniform bound m* - e_C <= W_even - 1 (formula values)", mstar - eC <= We - 1)

def ml_split3_groups(chs, X3):
    """three-lone split families: X3 + p + q, p in u in su, q in w in sw, su / sw the class sets of u / w on the two sides of their node"""
    cls = {c_: cls3(c_, X3) for c_ in chs}; groups = {}
    for u, w in itertools.combinations(chs, 2):
        d = v2(u[0] - w[0])
        su = tuple(sorted(z for z in chs if cls[z] == cls[u] and (z[0] - u[0]) % (1 << (d + 1)) == 0))
        sw = tuple(sorted(z for z in chs if cls[z] == cls[w] and (z[0] - w[0]) % (1 << (d + 1)) == 0))
        groups[frozenset([su, sw])] = (su, sw, d)
    return list(groups.values())

def ml_centre(X3, su, sw):
    """the odd one out x1 (c12 = c13 < c23) unless a class side lies in the ball of K* = {x2, x3}; then the point of K* nearest that side"""
    x1 = [x for x in X3 if chord(*[z for z in X3 if z != x]) > max(chord(x, z) for z in X3 if z != x)][0]
    x2, x3 = [z for z in X3 if z != x1]; t23 = v2(x2 - x3)
    inside = [S for S in (su, sw) if v2(S[0][0] - x2) >= t23]
    if not inside: return x1, x1, 0
    return max((x2, x3), key=lambda z: v2(z - inside[0][0][0])), x1, len(inside)

def ml_split3_LB(xc, X3, su, sw, d):
    """digit lower bound of the three-lone split family from the power-sum identity, centre xc in X3"""
    o2 = [x for x in X3 if x != xc]; c12, c13, c23 = chord(xc, o2[0]), chord(xc, o2[1]), chord(*o2); eX = c12 + c13 + c23
    def mass(S): return chord(*S[0]) + (wcode_set([z[0] for z in S]) if len(S) % 2 == 0 else 0)
    def p3(S):
        b_ = chord(*S[0]); return min(3 * b_, b_ + 2 * chord(xc, S[0][0]) + gt_wB(list(S), d, v2(S[0][0] - S[0][1]), v2(xc - S[0][0])))
    U, W = mass(su), mass(sw); P3u, P3w = p3(su), p3(sw); mn = min(U, W)
    taus = [2 * (c12 + c13) + U + W + mn, c12 + c13 + U + W + 3 * mn, c23 + 2 * U + 2 * W + 2 * mn,
            eX + min(U + P3w, P3u + W), min(2 * c23, c12 + c13) + min(2 * U + P3w, P3u + 2 * W), min(P3u + 4 * W, 4 * U + P3w)]
    return eX + min(taus), U, W, P3u, P3w

def ml_A(S, X3):
    """A_0, A_1 of a class side: sum over its points of F(y_p) y_p^k, F = prod_(X3) (Y + y_x)"""
    A0 = A1 = 0
    for c_ in S:
        for p in c_:
            Fp = 1
            for x in X3: Fp = mul(Fp, y(p) ^ y(x))
            A0 ^= Fp; A1 ^= mul(Fp, y(p))
    return A0, A1

def ml_C3loc(X3, S, Bfull, d):
    """local ceiling of a class side S at the node d: e(X3) + eps + w_c(S) + sum of f_t over the full class set's split levels t <= d"""
    full = ml_lone3(X3, Bfull); side = ml_lone3(X3, list(S))
    path = sum(full[3][t] for t in full[2] if t <= d)
    return side[0] + path, full[0], full[1] <= side[1] + path

def part22(rnd, cfgs, CL):
    n_id = 0
    for (chs, X), closed in zip(cfgs, CL):
        closed, mstar, eC = ml_uniform(chs, X, closed)
        # (22a) the one-lone kinds reduce to claims 13-19 on J_x
        for x in X:
            fam, b, mu = gt_families(chs, x); msub = min(v_[1] for v_ in fam.values())
            check("(22a) one-lone kinds: m* <= m*(J_x)", mstar <= msub)
            for (BK, Bu, Bw, dK, du, dw) in gt_split_families(chs, x).values():
                L = fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw)
                loc = min(v_[1] for v_ in fam.values() if v_[0] & (set(BK) | set(Bu) | set(Bw)))
                check("(22a) one-lone split family (claims 13-19 on J_x): digit LB > least refined family through its cherries >= m*", L > loc >= mstar)
            for four in itertools.combinations(chs, 4):
                check("(22a) one-lone H=4 type (claim 19d on J_x): Leibniz bound > m*", lb4([b[z] for z in four], [mu[z] for z in four], [0, 1, 2, 3]) > mstar)
        # (22b)-(22d) the three-lone split families
        n_direct = 0
        for X3 in itertools.combinations(X, 3):
            VX = H.V([y(x) for x in X3])
            cl = collections.defaultdict(list)
            for c_ in chs: cl[cls3(c_, X3)].append(c_)
            C3 = {key: [r_[2] for r_ in closed if r_[0] == 3 and r_[1] == (X3, key)][0] for key in cl}
            for su, sw, d in ml_split3_groups(chs, X3):
                A0u, A1u = ml_A(su, X3); A0w, A1w = ml_A(sw, X3)
                fam_ = mul(VX, mul(A0u, A1w) ^ mul(A1u, A0w))
                if n_direct < 3 and len(su) * len(sw) <= 2:
                    direct = 0
                    for u in su:
                        for w in sw:
                            for p in u:
                                for q in w: direct ^= V([*X3, p, q])
                    check("(22b) factorisation: split family = V(X3) det[[A0(su), A1(su)], [A0(sw), A1(sw)]]", same(direct, fam_)); n_direct += 1
                xc, x1, nin = ml_centre(X3, su, sw)
                L, U, W, P3u, P3w = ml_split3_LB(xc, X3, su, sw, d)
                o = tor(fam_); kind = 'K* cherry-like' if nin == 0 else 'a side in the ball of K*'
                locs = [ml_C3loc(X3, S, cl[cls3(S[0], X3)], d) for S in (su, sw)]
                check("(22d) union rule on the path: C3(S) <= C3loc(S) = side value + sum of f_t over split levels <= d",
                      all(ok and full <= loc for loc, full, ok in locs) and [lc[1] for lc in locs] == [C3[cls3(S[0], X3)] for S in (su, sw)])
                check("(22d) three-lone split family: ord >= digit LB (rule centre) > min(C3loc(u), C3loc(w)) >= min C3 >= m* [%s]" % kind,
                      (o is None or o >= L) and L > min(lc[0] for lc in locs) and min(lc[1] for lc in locs) >= mstar, (chs, X3, su, sw))
                check("(22d) exact three-lone split family > m*", o is None or o > mstar)
                x2, x3 = [z for z in X3 if z != x1]
                check("(22c) the odd one out: c12 = c13 < c23 (three points of the 2-adic tree are never equidistant)",
                      chord(x1, x2) == chord(x1, x3) < chord(x2, x3))
                if nin == 0:
                    Tp = [p for c_ in su + sw for p in c_] + [x1, x2, x3]
                    check("(22c) no side in the ball of K*: T' = su + sw + K* + x1 is a one-lone trie with K* a cherry",
                          ml_mutual_pairs(Tp) == set(su) | set(sw) | {(min(x2, x3), max(x2, x3))})
                n_id += 1
                if n_id > 25: continue
                # (22b) power-sum identity in the centre xc; (22c) the one-lone 4-form with B_K = {K*}
                y0 = y(xc); dd = [y(x) ^ y0 for x in X3]
                e1 = dd[0] ^ dd[1] ^ dd[2]; e2 = mul(dd[0], dd[1]) ^ mul(dd[0], dd[2]) ^ mul(dd[1], dd[2]); e3 = mul(mul(dd[0], dd[1]), dd[2])
                sq = lambda a: mul(a, a)
                pu = [p for c_ in su for p in c_]; pw = [p for c_ in sw for p in c_]
                P1, P3, Q1, Q3 = psum(pu, y0, 1), psum(pu, y0, 3), psum(pw, y0, 1), psum(pw, y0, 3)
                rhs = (mul(sq(e2) ^ mul(e1, e3), mul(mul(P1, Q1), P1 ^ Q1)) ^ mul(e2, mul(mul(P1, Q1), mul(sq(P1), P1) ^ mul(sq(Q1), Q1)))
                       ^ mul(e1, sq(mul(mul(P1, Q1), P1 ^ Q1))) ^ mul(VX, mul(P1, Q3) ^ mul(P3, Q1))
                       ^ mul(sq(e1) ^ e2, mul(sq(P1), Q3) ^ mul(P3, sq(Q1))) ^ mul(P3, sq(sq(Q1))) ^ mul(sq(sq(P1)), Q3))
                check("(22b) power-sum identity in a lone centre", same(fam_, mul(VX, rhs)))
                check("(22b) ord P1 = b + w(B) (centre-free) and ord P3 >= min(3b, eps_xc + w_c(B; xc))",
                      tor(P1) == U and tor(Q1) == W and ge(P3, 2 * P3u) and ge(Q3, 2 * P3w))
                yx = y(x1); P1u_, P3u_, _ = class_moments(su, yx); P1w_, P3w_, _ = class_moments(sw, yx); _, _, Om = class_moments([(x2, x3)], yx)
                check("(22c) split family = sum Omega_lm({K*}) M_ij(Pi_u, Pi_w): x1 + virtual cherry K* = {x2, x3}",
                      same(fam_, pluecker(Om, P1u_, P3u_, P1w_, P3w_)))
    # named set E in the trie grouping: every three-lone split family sits above m* = 152, a single type does not (claim 10)
    M = mt_build(NAMED_E[0], NAMED_E[1]); chs = sorted(c_ for tv in M['T'] for c_ in tv['ch']); X3 = tuple(M['X'])
    VX = H.V([y(x) for x in X3]); cl = collections.defaultdict(list); got = []
    for c_ in chs: cl[cls3(c_, X3)].append(c_)
    for su, sw, d in ml_split3_groups(chs, X3):
        A0u, A1u = ml_A(su, X3); A0w, A1w = ml_A(sw, X3)
        xc, x1, nin = ml_centre(X3, su, sw)
        got.append((tor(mul(VX, mul(A0u, A1w) ^ mul(A1u, A0w))), ml_split3_LB(xc, X3, su, sw, d)[0],
                    min(ml_C3loc(X3, S, cl[cls3(S[0], X3)], d)[0] for S in (su, sw))))
    typ = 0
    for p in (0, 64):
        for q in (1, 65): typ ^= V([*X3, p, q])
    got = (ml_mutual_pairs(M['J']) == set(chs), sorted(got), tor(typ))
    check("(22) named set E (N = 19, m* = 152): split families 204 (x4), 236 (x2), 238 with digit LB 156, 220, 238; the type {0|64} + {1|65}: 142",
          got == (True, [(204, 156, 152)] * 2 + [(204, 156, 153)] * 2 + [(236, 220, 152), (236, 220, 153), (238, 238, 152)], 142), got)
    # (22d) digit sweep (no series beyond the residue orders of the ceilings)
    nfail = 0; worst = 0
    for _ in range(70):
        g_ = ml_gen(rnd, rnd.choice([3, 4, 5, 6]), rnd.choice([3, 5]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, X = g_
        for X3 in itertools.combinations(X, 3):
            cl = collections.defaultdict(list)
            for c_ in chs: cl[cls3(c_, X3)].append(c_)
            for su, sw, d in ml_split3_groups(chs, X3):
                locs = [ml_C3loc(X3, S, cl[cls3(S[0], X3)], d) for S in (su, sw)]
                ceil = min(lc[0] for lc in locs)
                xc, x1, nin = ml_centre(X3, su, sw)
                L = ml_split3_LB(xc, X3, su, sw, d)[0]
                assert L > ceil and all(ok for _, _, ok in locs), (chs, X3, su, sw)
                COUNT["(22d) sweep: rule-centre digit LB > min(C3loc(u), C3loc(w)) [%s]" % ('K* cherry-like' if nin == 0 else 'a side in the ball of K*')] += 1
                L1 = ml_split3_LB(x1, X3, su, sw, d)[0]
                if nin == 0: check("(22d) sweep: no side in the ball of K*, centre x1", L1 > ceil)
                elif not L1 > ceil: nfail += 1; worst = min(worst, L1 - ceil)
    return nfail, worst

def ml_sample(rnd, n):
    """seeded sample of small tries with s = 3 or 5 lone points (N <= 13)"""
    cfgs = []
    while len(cfgs) < n:
        g_ = ml_gen(rnd, rnd.choice([3, 4, 5]), rnd.choice([3, 5, 5]), rnd.choice([3, 4]))
        if g_ is not None and 2 * len(g_[0]) + len(g_[1]) <= 13: cfgs.append(g_)
    return cfgs

# ---------------- three-lone DO and CT proved; the split digit lemma by hand (claims 23-25) ----------------
def ml_phi(X, a, b):
    """phi_K = V(K) prod_x (y_x + y_a)(y_x + y_(a+b)) for the cherry K = (a, a + b)"""
    r_ = y(a) ^ y(a + b)
    for x in X: r_ = mul(r_, mul(y(x) ^ y(a), y(x) ^ y(a + b)))
    return r_

def ml_ccR2(X, a, b, a2):
    """c c' R(a)^2: c = y_a + y_a2, c' = y_(a+b) + y_(a2+b), R(a) = sum_x 1/(y_a + y_x)"""
    Dn = 1; Nm = 0
    for x in X: Dn = mul(Dn, y(a) ^ y(x))
    for x in X:
        pr = 1
        for x2 in X:
            if x2 != x: pr = mul(pr, y(a) ^ y(x2))
        Nm ^= pr
    return ratio(mul(mul(y(a) ^ y(a2), y(a + b) ^ y(a2 + b)), mul(Nm, Nm)), mul(Dn, Dn))

def ml_MT(h, a, T):
    """Moebius cross term M_T(h) = prod_(S in T) h(a + delta_S)^((-1)^|T - S|) over bit flips at the levels T"""
    num = den = 1
    for k_ in range(len(T) + 1):
        for S_ in itertools.combinations(T, k_):
            v_ = h(a ^ sum(1 << l for l in S_))
            if (len(T) - k_) % 2 == 0: num = mul(num, v_)
            else: den = mul(den, v_)
    return ratio(num, den)

def ml_fodd(X3, a):
    """the weight at t = m_max + 1 by the residue rule (whether or not a class varies there), and m_max"""
    ms = [v2(x - a) for x in X3]; mmax = max(ms); top = [x for x, m_ in zip(X3, ms) if m_ == mmax]
    if len(top) % 2 == 0: return 1 << (mmax + 1), mmax
    oR = residue_ord(a, [x for x in X3 if x != top[0]])
    return ((1 << (mmax + 2)) - 1 if oR is None else min((1 << (mmax + 2)) - 1, (1 << (mmax + 2)) + 2 * int(oR))), mmax

def part23(rnd):
    # (23a) DO: rho - 1 = beta + c c' R^2 + E with ord E >= 2^(l+1); odd-led: rho - 1 = (rho_top - 1) + c c' R_rest^2 + E'
    n = 0
    while n < 50:
        s = rnd.choice([3, 3, 5]); X = rnd.sample(range(256), s); a = rnd.randrange(64); ms = [v2(x - a) for x in X]; mm = max(ms)
        if a in X or mm > 3: continue
        be = rnd.randrange(mm + 2, 8)
        if any(m_ >= be for m_ in ms): continue
        b = 1 << be; p0 = ml_phi(X, a, b)
        for l in range(mm + 1, be):
            a2 = a ^ (1 << l); rm1 = ratio(ml_phi(X, a2, b), p0) ^ 1
            beta = ratio(y(a2) ^ y(a2 + b), y(a) ^ y(a + b)) ^ 1; cR = ml_ccR2(X, a, b, a2)
            cnt = collections.Counter(ms); es = max(m_ for m_ in cnt if cnt[m_] % 2)
            check("(23a) rho_l - 1 = beta + c c' R(a)^2 + E: ord beta = 2^l, ord c c' R^2 = 2^(l+1) - 2^(e*+1), ord E >= 2^(l+1)",
                  tor(beta) == (1 << l) and tor(cR) == (1 << (l + 1)) - (1 << (es + 1)) and ge(rm1 ^ beta ^ cR, 2 * (1 << (l + 1))), (X, a, be, l))
            top = [x for x in X if v2(x - a) == l - 1]
            if len(top) % 2:
                rest = [x for x in X if x != top[0]]
                rt = ratio(ml_phi([top[0]], a2, b), ml_phi([top[0]], a, b)) ^ 1
                check("(23a) odd-led: rho_l - 1 = (rho_top - 1) + c c' R_rest^2 + E', ord(rho_top - 1) = 2^(l+1) - 1 (one-lone DO), ord E' >= 2^(l+1)",
                      tor(rt) == (1 << (l + 1)) - 1 and ge(rm1 ^ rt ^ ml_ccR2(rest, a, b, a2), 2 * (1 << (l + 1))), (X, a, be, l))
            n += 1
    # (23b) the region table on the X3-tree (x1 the odd one out at mu* = 2^alpha, K* = {x2, x3} at b* = 2^kappa)
    n = 0
    while n < 160:
        X3 = rnd.sample(range(512), 3)
        x1 = [x for x in X3 if chord(*[z for z in X3 if z != x]) > max(chord(x, z) for z in X3 if z != x)][0]
        x2, x3 = [z for z in X3 if z != x1]; al, ka = v2(x1 - x2), v2(x2 - x3)
        a = rnd.randrange(512)
        if a in X3: continue
        f, h = ml_fodd(X3, a); S2 = 2 * sum(chord(x, a) for x in X3)
        m1, m2, m3 = v2(x1 - a), v2(x2 - a), v2(x3 - a)
        if m1 == m2 == m3: reg, want = 'above the root', (6 << h, (1 << (h + 2)) - 1)
        elif m1 > al: reg, want = "on x1's branch", ((1 << (h + 1)) + (1 << (al + 2)), (1 << (h + 2)) - 1)
        elif m2 == m3: reg, want = 'on the stem', ((1 << (h + 2)) + (1 << (al + 1)), 1 << (h + 1))
        else: reg, want = "on a branch of K*", ((1 << (h + 1)) + (1 << (ka + 1)) + (1 << (al + 1)), (1 << (h + 2)) - (1 << (ka + 1)))
        check("(23b) region table: 2 sum 2^m and f_(h+1) [%s]" % reg, (S2, f) == want, (X3, a))
        n += 1
    # (23c) CT per factor on cubes of |T| = 2, 3 directions above m_max
    n = 0
    while n < 12:
        X = rnd.sample(range(256), 3); a = rnd.randrange(64); ms = [v2(x - a) for x in X]; mm = max(ms)
        if a in X or mm > 3: continue
        be = rnd.randrange(mm + 3, 8)
        if any(m_ >= be for m_ in ms): continue
        b = 1 << be; lv = list(range(mm + 1, be)); n += 1
        far = a ^ sum(1 << l for l in lv); f = ml_lone3(tuple(X), [(a, a + b), (far, far + b)])[3]
        for T in [tuple(rnd.sample(lv, 2))] + ([tuple(rnd.sample(lv, 3))] if len(lv) >= 3 else []):
            T = tuple(sorted(T)); tot_ok = True
            for x in X:
                mu = 1 << v2(x - a)
                m1_ = ml_MT(lambda aa, x=x: y(x) ^ y(aa), a, T)
                m2_ = ml_MT(lambda aa, x=x: mul(y(x) ^ y(aa), y(x) ^ y(aa + b)), a, T)
                check("(23c) linear loss: one chord y_x + y_a has ord(M_T - 1) >= sum_T (2^l - mu_x)", ge(m1_ ^ 1, 2 * sum((1 << l) - mu for l in T)))
                check("(23c) cherry pairing squares it: ord(M_T(pole pair) - 1) >= 2 sum_T (2^l - mu_x)", ge(m2_ ^ 1, 4 * sum((1 << l) - mu for l in T)))
            m3_ = ml_MT(lambda aa: y(aa) ^ y(aa + b), a, T)
            check("(23c) the cherry's own chord: ord(M_T - 1) >= sum_T 2^(l+1) - |T|/2", ge(m3_ ^ 1, 4 * sum(1 << l for l in T) - len(T)))
            mt = ml_MT(lambda aa: ml_phi(X, aa, b), a, T)
            bound = sum((1 << (l + 1)) - (1 << (mm + 1)) for l in T)
            check("(23c) CT: ord(M_T(phi) - 1) >= sum_T (2^(l+1) - 2^(m_max+1)) > sum_T f_l",
                  ge(mt ^ 1, 2 * bound) and bound > sum(f[l] for l in T), (X, a, be, T))

def ml_side(X3, S, d, z, Bfull):
    """data of a class side for the digit lemma: mass, odd-led excess o, path, ceiling Gam, pi bound"""
    b_ = chord(*S[0]); w_ = wcode_set([c_[0] for c_ in S]) if len(S) % 2 == 0 else 0
    a = S[0][0]; mus = {x: chord(x, a) for x in X3}
    wc = ml_lone3(X3, list(S))[1]; ft, mmax = ml_fodd(X3, a)
    path = sum((ft if t == mmax + 1 else (1 << t)) for t in range(mmax + 1, d + 1)); o = wc - w_
    return dict(b=b_, w=w_, M=b_ + w_, o=o, path=path, ft=ft, mmax=mmax, mus=mus, base=a, muz=mus[z],
                Gam=b_ + w_ + 2 * sum(mus.values()) + o + path, C3=ml_lone3(X3, Bfull)[0],
                pi=min(3 * b_, b_ + 2 * mus[z] + gt_wB(list(S), d, v2(S[0][0] - S[0][1]), v2(z - a))))

def part24(rnd):
    """the case table of the three-lone split digit lemma, every step asserted"""
    n_it = 0
    while n_it < 55:
        g_ = ml_gen(rnd, rnd.choice([3, 4, 5, 6, 7]), rnd.choice([3, 5]), rnd.choice([3, 4, 5, 6]))
        if g_ is None: continue
        chs, X = g_; n_it += 1
        for X3 in itertools.combinations(X, 3):
            cl = collections.defaultdict(list)
            for c_ in chs: cl[cls3(c_, X3)].append(c_)
            for su, sw, d in ml_split3_groups(chs, X3):
                z, x1, nin = ml_centre(X3, su, sw)
                x2, x3 = [x for x in X3 if x != x1]; bs, ms_ = chord(x2, x3), chord(x1, x2); t23 = v2(x2 - x3); D = 1 << d; eX = energy(X3)
                Du = ml_side(X3, su, d, z, cl[cls3(su[0], X3)]); Dw = ml_side(X3, sw, d, z, cl[cls3(sw[0], X3)])
                for Dd in (Du, Dw):
                    check("(24) facts: b_S >= 2^(d+1), mu_x(S) <= b_S/2, pi_S >= M_S + 2 mu_z(S)",
                          Dd['b'] >= 2 * D and all(2 * m_ <= Dd['b'] for m_ in Dd['mus'].values()) and Dd['pi'] >= Dd['M'] + 2 * Dd['muz'])
                    check("(24) odd-led excess: o_S = 0, or 0 < o_S <= min(f_t - 2^t, w_S - 1) with t = m_max + 1 > d and no path",
                          Dd['o'] == 0 or (0 < Dd['o'] <= min(Dd['ft'] - (1 << (Dd['mmax'] + 1)), Dd['w'] - 1) and Dd['mmax'] + 1 > d and Dd['path'] == 0))
                    check("(24) ceiling: C3(S) <= e(X3) + Gam_S, Gam_S = M_S + 2 sum_x mu_x(S) + o_S + path_S (union rule (19a) up the path)",
                          Dd['C3'] <= eX + Dd['Gam'])
                    Dd['in'] = v2(Dd['base'] - x2) >= t23
                o2 = [x for x in X3 if x != z]; g1, g2, g12 = chord(z, o2[0]), chord(z, o2[1]), chord(*o2)
                U, W = Du['M'], Dw['M']; pu, pw = U + 2 * Du['muz'], W + 2 * Dw['muz']; mn = min(U, W)
                taus = [2 * (g1 + g2) + U + W + mn, g1 + g2 + U + W + 3 * mn, g12 + 2 * U + 2 * W + 2 * mn,
                        eX + min(U + pw, pu + W), min(2 * g12, g1 + g2) + min(2 * U + pw, pu + 2 * W), min(pu + 4 * W, 4 * U + pw)]
                light = Du if U <= W else Dw
                if nin == 0:
                    m1, k = light['mus'][x1], light['mus'][x2]
                    reg = 'A' if (m1 == k < ms_) else ('B' if (k == ms_ < m1) else 'C')
                    check("(24) out: the lighter side lies above the root (A), on x1's branch (B) or on the stem (C), with 2 sum mu = 6h, 2mu + 4mu*, 2mu* + 4kappa",
                          2 * sum(light['mus'].values()) == {'A': 6 * k, 'B': 2 * m1 + 4 * ms_, 'C': 2 * ms_ + 4 * k}[reg] and (reg != 'C' or ms_ == m1 < k < bs))
                    if light['path']:
                        check("(24) out: a nonzero path is 2D - 1 (A, B) or 2D - 2 kappa (C)", light['path'] == {'A': 2 * D - 1, 'B': 2 * D - 1, 'C': 2 * D - 2 * k}[reg])
                    route, kind = light, 'out'
                elif not (Du['in'] and Dw['in']):
                    Sin, R = (Du, Dw) if Du['in'] else (Dw, Du)
                    reg = 'A' if D < ms_ else ('B' if D == ms_ else 'C')
                    check("(24) one in: R meets K* at d < t23, mu_x1(R) = D (A), > mu* (B), = mu* (C); S_in beyond t23 (mu_z >= 2b*); no paths",
                          d < t23 and R['mus'][x2] == D == R['mus'][x3] and {'A': R['mus'][x1] == D, 'B': R['mus'][x1] > ms_, 'C': R['mus'][x1] == ms_}[reg]
                          and Sin['muz'] >= 2 * bs and Sin['path'] == R['path'] == 0)
                    route = R if (reg in 'AC' or R['M'] < Sin['M'] + bs) else Sin; kind = 'one in'
                else:
                    route, kind = light, 'both in'
                    if v2(Du['base'] - Dw['base']) <= t23:
                        check("(24) both in, opposite points of K*: d = t23, mu_z(the other side) = b*, no paths",
                              D == bs and min(Du['muz'], Dw['muz']) == bs and Du['path'] == Dw['path'] == 0)
                    elif max(v2(Du['base'] - z), v2(Dw['base'] - z)) < d:
                        check("(24) both in, same point outside the node: path_S = 2D - 2b*, o_S = 0",
                              all(Dd['path'] == 2 * D - 2 * bs and Dd['o'] == 0 for Dd in (Du, Dw)))
                    else:
                        check("(24) both in, same point inside the node: the far side has mu_z = D, no paths",
                              min(Du['muz'], Dw['muz']) == D and Du['path'] == Dw['path'] == 0)
                check("(24) all six terms beat the route's ceiling: tau_i > Gam_route [%s]" % kind, min(taus) > route['Gam'], (chs, X3, su, sw))
                if nin:
                    far = [x for x in (x2, x3) if x != z][0]; Tp = [p for c_ in su + sw for p in c_] + list(X3)
                    check("(24) [X] re-centred at z, the other two lone points {x1, far} are not a cherry: far's nearest point is z",
                          (min(x1, far), max(x1, far)) not in ml_mutual_pairs(Tp) and chord(x1, far) < chord(z, far))

def part25(cfgs, CL):
    """consequences on the sample: the whole split part sits above m*; ord sigma_5 = m* <= e_C + W_even - 1 when the minimum is odd"""
    for (chs, X), closed in list(zip(cfgs, CL))[:4]:
        _, mstar, eC = ml_uniform(chs, X, closed)
        J = sorted([p for c_ in chs for p in c_] + X); own = {}
        for c_ in chs: own[c_[0]] = c_; own[c_[1]] = c_
        cp = 0
        for x in X:
            for K1, K2 in itertools.combinations(chs, 2): cp ^= V([x, *K1, *K2])
        for X3 in itertools.combinations(X, 3):
            for K in chs: cp ^= V([*X3, *K])
        for X5 in itertools.combinations(X, 5): cp ^= V(list(X5))
        s5 = sigma5(J); nmin = sum(1 for r_ in closed if r_[2] == mstar); We = W_even(J)
        check("(25) G2 with several lone points: the split part sigma_5 - (closed part) has order > m*", ge(s5 ^ cp, 2 * mstar + 1), (chs, X))
        check("(25) the closed part has order m* exactly when the least family is attained an odd number of times", nmin % 2 == 0 or tor(cp) == mstar)
        if nmin % 2:
            check("(25) uniform law: ord sigma_5 = m* <= e_C + W_even - 1", tor(s5) == mstar <= eC + We - 1)

# ---------------- the cherry floor against the closed floor; even ties with several lone points (claims 26-27) ----------------
def fl_cherries_C(C, n):
    """cherries of a chord matrix: pairs of mutually unique nearest points"""
    out = []
    for i in range(n):
        ci = sorted(((C[i][j], j) for j in range(n) if j != i), reverse=True)
        if len(ci) >= 2 and ci[0][0] == ci[1][0]: continue
        j = ci[0][1]
        cj = sorted(((C[j][k_], k_) for k_ in range(n) if k_ != j), reverse=True)
        if (len(cj) < 2 or cj[0][0] != cj[1][0]) and cj[0][1] == i and i < j: out.append((i, j))
    return out

def fl_floors(C, n, r=5):
    """(e~, e_C, an e~-minimiser, its number of half-open cherries, cherries): e~ = min_B e(B) + sum_(half-open) (2^b - gamma)"""
    chs = fl_cherries_C(C, n); et = eC = None; best = None
    for B in itertools.combinations(range(n), r):
        Bs = set(B); e = sum(C[i][j] for i, j in itertools.combinations(B, 2)); gain = 0; H_ = 0
        for c_ in chs:
            if (c_[0] in Bs) != (c_[1] in Bs):
                u = c_[0] if c_[0] in Bs else c_[1]
                gain += C[c_[0]][c_[1]] - max(C[u][w] for w in B if w != u); H_ += 1
        if H_ == 0: eC = e if eC is None or e < eC else eC
        if et is None or e + gain < et: et, best = e + gain, (B, H_)
    return et, eC, best, chs

def fl_shapes(n):
    if n == 1: return [None]
    out = []
    for k_ in range(1, n // 2 + 1):
        for a in fl_shapes(k_):
            for b in fl_shapes(n - k_):
                if k_ == n - k_ and repr(a) > repr(b): continue
                out.append((a, b))
    return out

def fl_trees(shape, d, Dmax):
    """depth-labelled binary trees (internal depths strictly increase); yields chord matrices"""
    if shape is None:
        yield [[0]]
        return
    a, b = shape
    for da in ([d] if a is None else range(d + 1, Dmax + 1)):
        for Ca in fl_trees(a, da, Dmax):
            for db in ([d] if b is None else range(d + 1, Dmax + 1)):
                for Cb in fl_trees(b, db, Dmax):
                    na, nb = len(Ca), len(Cb); C = [[0] * (na + nb) for _ in range(na + nb)]
                    for i in range(na):
                        for j in range(na): C[i][j] = Ca[i][j]
                    for i in range(nb):
                        for j in range(nb): C[na + i][na + j] = Cb[i][j]
                    for i in range(na):
                        for j in range(nb): C[i][na + j] = C[na + j][i] = 1 << d
                    yield C

NAMED_H = [0, 1, 2, 3, 4, 6, 9, 17, 33]    # the smallest sub-floor configuration: e~ = 18 < e_C = 20

def part26(rnd):
    # (26a) nearest-lone closing on random sets: one half-open cherry, u's nearest point in B lone => a closed set at or below e~(B)
    n = 0
    while n < 300:
        J = sorted(rnd.sample(range(64), rnd.choice([7, 9, 11]))); C = [[chord(a, b) if a != b else 0 for b in J] for a in J]
        chs = fl_cherries_C(C, len(J)); inch = {i for c_ in chs for i in c_}; own = {}
        for c_ in chs: own[c_[0]] = c_; own[c_[1]] = c_
        for B in itertools.combinations(range(len(J)), 5):
            Bs = set(B); H_ = [c_ for c_ in chs if (c_[0] in Bs) != (c_[1] in Bs)]
            if len(H_) != 1: continue
            u = H_[0][0] if H_[0][0] in Bs else H_[0][1]; up = H_[0][0] + H_[0][1] - u
            g = max(C[u][w] for w in B if w != u); near = [w for w in B if w != u and C[u][w] == g]
            lone_near = [w for w in near if w not in inch]
            if not lone_near: continue
            l_ = lone_near[0]; et_B = sum(C[i][j] for i, j in itertools.combinations(B, 2)) + C[u][up] - g
            B2 = [w for w in B if w != l_] + [up]
            check("(26a) nearest-lone closing: e(B - l + u') = e~(B) + deg u - deg l <= e~(B)",
                  sum(C[i][j] for i, j in itertools.combinations(B2, 2)) <= et_B)
            n += 1
            break
    # (26b) N = 7: no sub-floor configuration (exhaustive over depth-labelled trees, internal depths <= 8)
    cnt = 0
    for sh in fl_shapes(7):
        for C in fl_trees(sh, 0, 7):
            et, eC, best, chs = fl_floors(C, 7); cnt += 1
            check("(26b) N = 7: e~ = e_C", et == eC)
    COUNT["(26b) ... depth-labelled seven-point trees checked"] += cnt - 1
    # (26c) N = 9 with depths <= 5: exactly one sub-floor shape, the named set H
    found = []
    for sh in fl_shapes(9):
        for C in fl_trees(sh, 0, 5):
            et, eC, best, chs = fl_floors(C, 9)
            if et < eC: found.append((sorted(sum(C, [])), et, eC, best[1]))
    CH = [[chord(a, b) if a != b else 0 for b in NAMED_H] for a in NAMED_H]
    etH, eCH, bestH, chsH = fl_floors(CH, 9)
    check("(26c) N = 9, depths <= 5: one sub-floor shape, isometric to H, with one half-open cherry in the e~-minimiser",
          len(found) == 1 and found[0][:3] == (sorted(sum(CH, [])), etH, eCH) and found[0][3] == 1, found)
    J = NAMED_H; chs = [(0, 4), (1, 33), (2, 6)]; X = [3, 9, 17]
    closed, mstar, eC = ml_uniform(chs, X, ml_closed(chs, X))
    got = ([tuple(sorted((NAMED_H[i], NAMED_H[j]))) for i, j in chsH], etH, eCH, [NAMED_H[i] for i in bestH[0]], tor(sigma5(J)),
           sum(1 for r_ in closed if r_[2] == mstar), W_even(J))
    check("(26c) named set H = {0,1,2,3,4,6,9,17,33}: cherries {0,4}, {1,33}, {2,6}; e~ = 18 at {0,2,3,4,9} < e_C = 20 = ord sigma_5 "
          "(three least families); W_even = 32, so ord sigma_5 <= e~ + W_even - 1 = 49",
          got == ([(0, 4), (1, 33), (2, 6)], 18, 20, [0, 2, 3, 4, 9], 20, 3, 32) and 20 <= 18 + 32 - 1, got)

def part27(rnd):
    # (27a, b) mirror pairs: a class on x2's branch and its translate by d = x3 - x2 on x3's branch
    n = 0
    while n < 25:
        al = rnd.randrange(0, 3); ka = rnd.randrange(al + 1, al + 4); h = rnd.randrange(ka + 1, ka + 3); be = rnd.randrange(h + 1, h + 3)
        if be > 7: continue
        x2 = rnd.randrange(1 << 8); x3 = (x2 ^ (1 << ka)) & ((1 << (ka + 1)) - 1) | (rnd.randrange(8) << (ka + 1))
        x1 = (x2 & ((1 << al) - 1)) | ((((x2 >> al) & 1) ^ 1) << al) | (rnd.randrange(16) << (al + 1))
        dd = x3 - x2; X3 = (x1, x2, x3)
        a0 = (x2 & ((1 << h) - 1)) | ((((x2 >> h) & 1) ^ 1) << h)
        bases = sorted({a0 + sum(rnd.randrange(2) << l for l in range(h + 1, be)) for _ in range(rnd.randrange(1, 3))})
        B = [(a, a + (1 << be)) for a in bases]; pts = [p for c_ in B for p in c_]
        if len(set(pts + [p + dd for p in pts] + list(X3))) < 2 * len(pts) + 3: continue
        n += 1
        f_ = lambda Y: mul(Y ^ y(x2), Y ^ y(x3))
        gk = ((1 << (ka + 1)) - 1) if al == ka - 1 else (1 << ka)
        check("(27a) mirror classes have equal profiles up to x2 <-> x3 (region table symmetric)",
              [v2(x - a) for x in X3 for a in [bases[0]]] == [v2(x - a - dd) for x in (x1, x3, x2) for a in [bases[0]]])
        for (a, a2) in B[:1]:
            c1 = ratio(f_(y(a + dd)), f_(y(a))) ^ 1
            cp = ratio(mul(f_(y(a + dd)), f_(y(a2 + dd))), mul(f_(y(a)), f_(y(a2)))) ^ 1
            check("(27b) composite of the K* poles: order 2^kappa per point, >= 2^(kappa+1) over the cherry (Frobenius)",
                  tor(c1) == (1 << ka) and ge(cp, 2 * (1 << (ka + 1))))
            r1 = ratio(V([*X3, a + dd, a2 + dd]), V([*X3, a, a2])) ^ 1
            r0 = ratio(V([x1, a + dd, a2 + dd]), V([x1, a, a2])) ^ 1
            check("(27b) the mirror ratio is x1's one-lone ratio up to order 2^(kappa+1): g_kappa(x1)",
                  tor(r1) == tor(r0) == gk and ge(r1 ^ r0, 2 * (1 << (ka + 1))) if gk < (1 << (ka + 1)) else tor(r1) == gk)
        FA = FB = 0
        for (a, a2) in B: FA ^= V([*X3, a, a2]); FB ^= V([*X3, a + dd, a2 + dd])
        check("(27b) [T] a mirror pair of class sets ties and cancels by exactly g_kappa(x1): 2^(kappa+1) - 1 if x1 is adjacent, else 2^kappa",
              tor(FA) == tor(FB) and tor(FA ^ FB) - tor(FA) == gk, (X3, B))
    # (27c) census of two-way ties at m*: classification by moves
    def lone_of(key): return (key[1][0],) if key[0] == 1 else (tuple(key[1][0]) if key[0] == 3 else tuple(key[1]))
    def series(chs, key):
        if key[0] == 1:
            x, k_ = key[1]; fam, _, _ = gt_families(chs, x); s_ = 0
            for z, z2 in fam[k_][2]: s_ ^= V([x, *z, *z2])
            return s_, [c_ for zz in fam[k_][2][:1] for c_ in zz]
        if key[0] == 3:
            X3, k_ = key[1]; Bk = [c_ for c_ in chs if cls3(c_, X3) == k_]; s_ = 0
            for K in Bk: s_ ^= V([*X3, *K])
            return s_, Bk[:1]
        return V(list(key[1])), []
    gform = lambda t: t & (t - 1) == 0 or (t + 1) & t == 0
    n2 = 0
    while n2 < 30:
        g_ = ml_gen(rnd, rnd.choice([3, 4, 5, 6]), rnd.choice([3, 5, 5]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, X = g_
        closed, mstar, eC = ml_uniform(chs, X, None)
        at = [r_ for r_ in closed if r_[2] == mstar]
        if len(at) != 2: continue
        n2 += 1
        (s1, R1), (s2, R2) = series(chs, at[0][:2]), series(chs, at[1][:2])
        check("(27c) the two tied families have order m* (formula values)", tor(s1) == tor(s2) == mstar)
        dep = int(tor(s1 ^ s2) - mstar); L1, L2 = set(lone_of(at[0][:2])), set(lone_of(at[1][:2])); kinds = tuple(sorted((at[0][0], at[1][0])))
        if L1 == L2:
            check("(27c) same lone frame (a cherry move): depth g_lam = 2^lam or 2^(lam+1) - 1 %s" % (kinds,), gform(dep), (chs, X, at[0][:2], at[1][:2], dep))
        elif kinds == (1, 3):
            check("(27c) one-lone x + K + K' against X3 + L with x in X3: depth g_lam", gform(dep) and (L1 < L2 or L2 < L1), (chs, X, dep))
        elif kinds == (3, 3) and len(L1 - L2) == 1:
            p, q = list(L1 - L2)[0], list(L2 - L1)[0]; lam = v2(p - q); shared = sorted(L1 & L2)
            oL = residue_ord(p, shared); oC = residue_ord(p, [R1[0][0]])
            pred = min((1 << lam) + int(oL) if oL is not None else 10 ** 6, (1 << (lam + 1)) + 2 * int(oC) if oC is not None else 10 ** 6)
            check("(27c) one lone point moved p -> q at level lam: depth = min(2^lam + ord R_lone(p), 2^(lam+1) + 2 ord R_cherry(p))", dep == pred, (chs, X, dep, pred))
        else:
            COUNT["(27c) other two-way ties (three-lone against five-lone, one-lone with different x), depth %d" % dep] += 1

# ---------------- the split part inside a tie's inner node (claims 28-29) ----------------
NAMED_SP17 = ([0, 2, 8, 10, 14, 18, 22, 24, 26, 30, 50, 86, 98, 152, 392, 398, 414], 0)

def in_side(chs, c_, d, b_):
    """the chord-b_ class side of cherry c_ at a node of depth d (x outside the node: classes are chords)"""
    return [z for z in chs if chord(*z) == b_ and (z[0] - c_[0]) % (1 << (d + 1)) == 0]

def in_mass(S): return chord(*S[0]) + (wcode_set([c_[0] for c_ in S]) if len(S) % 2 == 0 else 0)

def in_det3(rows, cols):
    m = [[r_[i] for i in cols] for r_ in rows]
    return (mul(m[0][0], mul(m[1][1], m[2][2]) ^ mul(m[1][2], m[2][1])) ^ mul(m[0][1], mul(m[1][0], m[2][2]) ^ mul(m[1][2], m[2][0]))
            ^ mul(m[0][2], mul(m[1][0], m[2][1]) ^ mul(m[1][1], m[2][0])))

def in_rows(S, y0):
    rows = []
    for Si in S:
        pts = [p for c_ in Si for p in c_]; a = psum(pts, y0, 1); a2 = mul(a, a)
        rows.append((a, a2, psum(pts, y0, 3), mul(a2, a2)))
    return rows

def part28(rnd):
    # (28a) per type, centre k: T = N_K e_K e_u e_w Sigma3 (the x-poles cancel), and the x-free type = e_K e_u e_w det3
    n = 0
    while n < 60:
        g_ = gt_gen(rnd, rnd.choice([3, 4, 5]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, x = g_
        K, u, w = rnd.sample(chs, 3); n += 1
        k, k2 = K; yk = y(k); G = y(x) ^ yk
        eK, eu, ew = y(k) ^ y(k2), y(u[0]) ^ y(u[1]), y(w[0]) ^ y(w[1])
        NK = mul(y(k) ^ y(x), y(k2) ^ y(x)); nu = mul(y(u[0]) ^ yk, y(u[1]) ^ yk); nw = mul(y(w[0]) ^ yk, y(w[1]) ^ yk)
        au, aw = eu ^ eK, ew ^ eK
        S3 = (mul(mul(eu ^ ew, mul(au, aw)), mul(G ^ eu, G ^ ew)) ^ mul(mul(au, nw), mul(eu, au) ^ mul(G, G) ^ mul(G, eK))
              ^ mul(mul(aw, nu), mul(ew, aw) ^ mul(G, G) ^ mul(G, eK)))
        ty = x4 = 0
        for p in u:
            for q in w: ty ^= V([x, k, k2, p, q]); x4 ^= V([k, k2, p, q])
        check("(28a) type identity: sum_(p,q) V(x,K,p,q) = N_K e_K e_u e_w Sigma3, N_K = G^2 + G e_K, N_c + N_K = n_c + G a_c",
              same(mul(mul(NK, eK), mul(mul(eu, ew), S3)), ty) and same(NK, mul(G, G) ^ mul(G, eK))
              and same(mul(y(u[0]) ^ y(x), y(u[1]) ^ y(x)) ^ NK, nu ^ mul(G, au)))
        det3 = mul(mul(eK ^ eu, eK ^ ew), eu ^ ew) ^ mul(nu, eK ^ ew) ^ mul(nw, eK ^ eu)
        check("(28a) x-free type: sum_(p,q) V(K,p,q) = e_K e_u e_w [V(e_K,e_u,e_w) + n_u(e_K+e_w) + n_w(e_K+e_u)]", same(mul(mul(eK, eu), mul(ew, det3)), x4))
    # (28b) class sets: Phi0 = det[[P1, P1^2, P3]] of the three class sets (x-free, symmetric), and the leading-term law
    n = 0
    while n < 30:
        g_ = gt_gen(rnd, rnd.choice([4, 5, 6]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, x = g_
        K, u, w = rnd.sample(chs, 3); trio = [K, u, w]
        dd = {(i, j): v2(trio[i][0] - trio[j][0]) for i, j in itertools.combinations(range(3), 2)}
        f = min(dd.values()); low = [p_ for p_, dv in dd.items() if dv > f]
        if not low or v2(x - K[0]) >= f: continue
        e = dd[low[0]]; dep = [e if i in low[0] else f for i in range(3)]
        S = [sorted(in_side(chs, trio[i], dep[i], chord(*trio[i]))) for i in range(3)]
        n += 1
        z = S[0][0][0]; rows = in_rows(S, y(z)); phi0 = in_det3(rows, (0, 1, 2))
        x4 = fam = 0
        for Kc in S[0]:
            for uc in S[1]:
                for wc in S[2]:
                    for p in uc:
                        for q in wc: x4 ^= V([*Kc, p, q]); fam ^= V([x, *Kc, p, q])
        check("(28b) the x-free split family is the 3x3 power-sum determinant det[[P1, P1^2, P3]] of the three class sets", same(phi0, x4))
        check("(28b) [T] leading term: ord(split family) = 4 mu + ord Phi0 when x lies outside the trio's upper node",
              tor(fam) is None or tor(fam) == 4 * chord(x, z) + tor(phi0))
    # (28c) named set SP17: the tie at 104 resolves at 111; the split families on {2,98}, {10,26}, {18,50}
    J, x = NAMED_SP17; chs = sorted(ml_mutual_pairs(J)); yx = y(x); got = []
    for K, u, w in [((2, 98), (10, 26), (18, 50)), ((18, 50), (2, 98), (10, 26))]:
        P1u, P3u, _ = class_moments([u], yx); P1w, P3w, _ = class_moments([w], yx); _, _, Om = class_moments([K], yx)
        sq = lambda a: mul(a, a)
        M12 = mul(mul(P1u, P1w), P1u ^ P1w); M23 = mul(sq(P1u), P3w) ^ mul(P3u, sq(P1w))
        t14, t34 = mul(Om['14'], M23), mul(Om['34'], M12)
        ex_ = pluecker(Om, P1u, P3u, P1w, P3w); rows = in_rows([[K], [u], [w]], y(K[0]))
        got.append((tor(t14), tor(t34), tor(t14 ^ t34), tor(ex_), tor(in_det3(rows, (0, 1, 2)))))
    s5 = tor(sigma5(J))
    check("(28c) named set SP17: Omega14 M23 and Omega34 M12 both 108, their sum 138; the family 136 = 4 mu2 + 128 = 4 2 + ord Phi0; "
          "ord sigma_5 = 111", got == [(108, 108, 138, 136, 128)] * 2 and s5 == 111, (got, s5))

def part29(rnd):
    """(29) the margin: Phi0 >= min(CL13, CL23) + 2^(f+1) by a four-term case table; every piece of the x-row expansion clears it"""
    n = 0
    while n < 70:
        g_ = gt_gen(rnd, rnd.choice([4, 5, 6]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, x = g_
        K, u, w = rnd.sample(chs, 3); trio = [K, u, w]
        dd = {(i, j): v2(trio[i][0] - trio[j][0]) for i, j in itertools.combinations(range(3), 2)}
        f = min(dd.values()); low = [p_ for p_, dv in dd.items() if dv > f]
        if not low or v2(x - K[0]) >= f: continue
        e = dd[low[0]]; dep = [e if i in low[0] else f for i in range(3)]
        S = [sorted(in_side(chs, trio[i], dep[i], chord(*trio[i]))) for i in range(3)]
        n += 1
        i1, i2 = low[0]; i3 = [i for i in range(3) if i not in low[0]][0]
        single_K = len(S[0]) == 1
        zc = S[0][0] if (single_K) else S[i1][0]        # centre: the full cherry itself when its class is one cherry
        z = zc[0]; zcls = [i for i in range(3) if zc in S[i]][0]
        y0 = y(z); G = y(x) ^ y0; mu = chord(x, z)
        M = [in_mass(Si) for Si in S]; bb = [chord(*Si[0]) for Si in S]; rows = in_rows(S, y0)
        Q = [rows[i][2] ^ mul(rows[i][1], rows[i][0]) for i in range(3)]
        CL = {}
        for i in (i1, i2):
            Mf = in_mass(in_side(chs, trio[i], f, bb[i]))
            check("(29) union rule up the path: M^(f) <= M + 2^(e+1) - 2^(f+1)", Mf <= M[i] + (1 << (e + 1)) - (1 << (f + 1)))
            CL[i] = Mf + M[i3] + (1 << (f + 2))
        qb = {}
        for i in range(3):
            if i == zcls:
                qb[i] = None if len(S[i]) == 1 else min(3 * bb[i], bb[i] + (1 << (dep[i] + 2)), 3 * M[i])
                if qb[i] is None: check("(29) a one-cherry class holding the centre has Q = 0", tor(Q[i]) is None)
            else:
                dz = v2(S[i][0][0] - z); qb[i] = min(3 * bb[i], bb[i] + 2 * (1 << dz) + M[i] - bb[i], 3 * M[i])
            if qb[i] is not None: check("(29) Q = P3 + P1^3 >= min(3b, b + 2^(dz+1) + w, 3M) (bivector bound with the centre as pole)", ge(Q[i], 2 * qb[i]))
        check("(29) o(P1) = the class mass (code-weight lemma)", all(tor(rows[i][0]) == M[i] for i in range(3)))
        mn = lambda i, j: min(M[i], M[j]); BIG = 10 ** 6
        T = {'T1': sum(M) + mn(0, 1) + mn(0, 2) + mn(1, 2)}
        for i, (j, k_) in ((0, (1, 2)), (1, (0, 2)), (2, (0, 1))):
            T['Q%d' % i] = (BIG if qb[i] is None else qb[i]) + M[j] + M[k_] + mn(j, k_)
        D_ = 1 << (f + 1); ceil = min(CL.values()) + D_
        check("(29) case table: every term of Phi0 >= min(CL13, CL23) + 2^(f+1)", all(v_ >= ceil for v_ in T.values()), (chs, S, T, CL))
        phi0 = in_det3(rows, (0, 1, 2))
        check("(29) ord Phi0 >= the least term", tor(phi0) is None or tor(phi0) >= min(T.values()))
        fam = 0
        for Kc in S[0]:
            for uc in S[1]:
                for wc in S[2]:
                    for p in uc:
                        for q in wc: fam ^= V([x, *Kc, p, q])
        target = ceil + 4 * mu
        pieces = {'G^4 Phi0': mul(mul(mul(G, G), mul(G, G)), phi0), 'G^3 Moore': mul(mul(mul(G, G), G), in_det3(rows, (0, 1, 3))),
                  'G^2 D134': mul(mul(G, G), in_det3(rows, (0, 2, 3))), 'G D234': mul(G, in_det3(rows, (1, 2, 3)))}
        R0 = fam
        for v_ in pieces.values(): R0 ^= v_
        for k_, v_ in pieces.items():
            check("(29) x-row expansion: %s >= target = min(CL13, CL23) + 2^(f+1) + 4 mu" % k_, ge(v_, 2 * target))
        if single_K: check("(29) the full cherry's own-row term R0 vanishes when its class is one cherry (centre on it)", ge(R0, 1400))
        else: check("(29) [T] the full cherry's own-row term R0 >= target (class of several cherries)", ge(R0, 2 * target))
        check("(29) hence the split family >= min(CL13, CL23) + 2^(f+1) + 4 mu > the closed floor through its classes", ge(fam, 2 * target))

# ---------------- the split part at a tie, completed: R0 for full classes of several cherries; families touching the tie (claims 30-31) ----------------
def lb_pole(bK, sK, wK, U, W, P3u, P3w):
    """the six-term digit bound of a split family whose lone point is the pole z, the full class one z-class at depth sK"""
    eK = bK + 2 * (1 << sK); mK = 1 << sK
    return min(eK + 4 * mK + wK + U + W + min(U, W), eK + 2 * mK + bK + wK + min(U + P3w, P3u + W),
               eK + 2 * mK + wK + U + W + 3 * min(U, W), eK + 2 * mK + wK + min(2 * U + P3w, P3u + 2 * W),
               eK + bK + wK + 2 * U + 2 * W + 2 * min(U, W), eK + wK + min(P3u + 4 * W, 4 * U + P3w))

def part30(rnd):
    """(30) the centre on the class across the full class's node: R0 is the split family seen from z, with the full class's code weight"""
    n = 0
    while n < 45:
        g_ = gt_gen(rnd, rnd.choice([4, 5, 6, 7]), rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, x = g_
        K, u, w = rnd.sample(chs, 3); trio = [K, u, w]
        dd = {(i, j): v2(trio[i][0] - trio[j][0]) for i, j in itertools.combinations(range(3), 2)}
        f = min(dd.values()); low = [p_ for p_, dv in dd.items() if dv > f]
        if not low or v2(x - K[0]) >= f: continue
        e = dd[low[0]]; dep = [e if i in low[0] else f for i in range(3)]
        S = [sorted(in_side(chs, trio[i], dep[i], chord(*trio[i]))) for i in range(3)]
        if n < 30 and len(S[0]) < 2: continue                     # mostly full classes of several cherries
        n += 1
        i1, i2 = low[0]; i3 = [i for i in range(3) if i not in low[0]][0]
        zi = (i2 if i1 == 0 else i1) if 0 in low[0] else i1        # the class across the full class's node
        oi = [i for i in (1, 2) if i != zi][0]
        z = S[zi][0][0]; y0 = y(z); G = y(x) ^ y0; mu = chord(x, z)
        M = [in_mass(Si) for Si in S]; bb = [chord(*Si[0]) for Si in S]
        sK = v2(S[0][0][0] - z)
        check("(30) the full class is one z-class: all its cherries at depth s from z", all(v2(c_[0] - z) == sK for c_ in S[0]) and sK == dep[0])
        fam = famz = 0
        for Kc in S[0]:
            for uc in S[1]:
                for wc in S[2]:
                    for p in uc:
                        for q in wc: fam ^= V([x, *Kc, p, q]); famz ^= V([z, *Kc, p, q])
        rows = in_rows(S, y0)
        main = (mul(mul(mul(G, G), mul(G, G)), in_det3(rows, (0, 1, 2))) ^ mul(mul(mul(G, G), G), in_det3(rows, (0, 1, 3)))
                ^ mul(mul(G, G), in_det3(rows, (0, 2, 3))) ^ mul(G, in_det3(rows, (1, 2, 3))))
        check("(30) R0 = the split family with x replaced by the centre z", ge(fam ^ main ^ famz, 1400))
        others = [c_ for c_ in S[zi] if z not in c_]
        P3own = 3 * bb[zi] if not others else min(3 * bb[zi], bb[zi] + (1 << (dep[zi] + 2)))
        dzo = v2(S[oi][0][0] - z); P3far = min(3 * bb[oi], bb[oi] + 2 * (1 << dzo) + M[oi] - bb[oi])
        P3 = {zi: P3own, oi: P3far}
        L = lb_pole(bb[0], sK, M[0] - bb[0], M[1], M[2], P3[1], P3[2])
        CL = {}
        for i in (i1, i2): CL[i] = in_mass(in_side(chs, trio[i], f, bb[i])) + M[i3] + (1 << (f + 2))
        target = min(CL.values()) + (1 << (f + 1)) + 4 * mu
        check("(30) R0 >= LB_z (claims 13-17 with z as the pole, bivector bound with the full class's code weight)", ge(famz, 2 * L))
        check("(30) LB_z >= target = min(CL13, CL23) + 2^(f+1) + 4 mu (six inequalities, %s)" % ('full class single' if i3 == 0 else 'full class in the lower pair'),
              L >= target, (chs, S, L, target))
        mn = lambda i, j: min(M[i], M[j]); qb = {}
        for i in range(3):
            if i == zi: qb[i] = None if len(S[i]) == 1 else min(3 * bb[i], bb[i] + (1 << (dep[i] + 2)), 3 * M[i])
            else: qb[i] = min(3 * bb[i], bb[i] + 2 * (1 << v2(S[i][0][0] - z)) + M[i] - bb[i], 3 * M[i])
        T = [sum(M) + mn(0, 1) + mn(0, 2) + mn(1, 2)] + [(10 ** 6 if qb[i] is None else qb[i]) + M[j] + M[k_] + mn(j, k_)
                                                         for i, (j, k_) in ((0, (1, 2)), (1, (0, 2)), (2, (0, 1)))]
        check("(30) with this centre the case table of (29) still holds and every x-row piece clears the target",
              min(T) >= target - 4 * mu and all(ge(v_, 2 * target) for v_ in (main,)))
        check("(30) hence the split family >= target for every full class", ge(fam, 2 * target))
    # [X] the centre on the full class's own cherry: the bivector moment keeps only the other cherries and loses the code weight
    B = [(1, 5), (3, 7)]; _, _, Om = class_moments(B, y(1))
    check("(30) [X] pole on the class's own cherry: B = {1, 3} (chord 4), z = 1: Omega12 has order 8 < b + 2^(s+2) + w(B) = 10",
          tor(Om['12']) == 8 and wcode_set([1, 3]) == 2)

NAMED_TIES = {
    'SP17': ([0, 2, 8, 10, 14, 18, 22, 24, 26, 30, 50, 86, 98, 152, 392, 398, 414], 0, 104, 111,
             [(2, 2, (16, 2), (64, 2)), (3, 2, (32, 2), (16, 2))]),
    'C21': ([0, 5, 8, 13, 14, 21, 24, 29, 30, 40, 46, 62, 120, 133, 141, 250, 314, 336, 405, 413, 592], 0, 136, 139,
            [(2, 2, (64, 2), (32, 2)), (4, 14, (32, 2), (32, 2))]),
}

def part31():
    """(31) every split family touching a tie, against the tie's final value (named sets)"""
    for name, (J, x, lo, fin, absorbed) in NAMED_TIES.items():
        chs = sorted(ml_mutual_pairs(J)); fam, b, mu = gt_families(chs, x); yx = y(x)
        check("(31) named %s: the absorbed families are refined families at m*" % name, all(k in fam and fam[k][1] == lo for k in absorbed), [k for k in fam if fam[k][1] == lo])
        Ach = set(c_ for k in absorbed for c_ in fam[k][0])
        Akeys = set(absorbed)
        for (BK, Bu, Bw, dK, du, dw) in gt_split_families(chs, x).values():
            tri = [BK[0], Bu[0], Bw[0]]
            if not (set(BK + Bu + Bw) & Ach): continue
            P1u, P3u, _ = class_moments(Bu, yx); P1w, P3w, _ = class_moments(Bw, yx); _, _, Om = class_moments(BK, yx)
            o = tor(pluecker(Om, P1u, P3u, P1w, P3w))
            dd = {(i, j): v2(tri[i][0] - tri[j][0]) for i, j in itertools.combinations(range(3), 2)}
            f = min(dd.values())
            if v2(x - tri[0][0]) < f:
                # x outside the trio's upper node: the families through the single class and each lower-pair class at the upper node
                low = [p_ for p_, dv in dd.items() if dv > f][0]; i3 = [i for i in range(3) if i not in low][0]
                Fs = []
                for i in low:
                    z1, z2 = tri[i], tri[i3]; d_ = v2(z1[0] - z2[0]); s0, s1 = (z1, z2) if not (z1[0] >> d_) & 1 else (z2, z1)
                    key = (d_, z1[0] & ((1 << d_) - 1), (b[s0], mu[s0]), (b[s1], mu[s1])); Fs.append((fam[key][1], key in Akeys))
                check("(31) %s, x outside the trio's upper node: family >= min(F13, F23) + 2^(f+1), and each such F + 2^(f+1) > the final value "
                      "(live: F >= fin; absorbed: fin <= F + 2^(f+1) - 1)" % name,
                      (o is None or o >= min(v_ for v_, _ in Fs) + (1 << (f + 1))) and all(v_ + (1 << (f + 1)) > fin for v_, _ in Fs) and all(v_ >= fin for v_, a_ in Fs if not a_))
                COUNT["(31) ... of which a family F at the upper node was absorbed"] += any(a_ for _, a_ in Fs)
            else:
                L = fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw)
                check("(31) [T] %s, x inside the trio's upper node (classes in two slots): digit bound > the final value" % name, L > fin and (o is None or o >= L))

if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(20261012)
    part1(rnd)
    models = [random_model(rnd) for _ in range(26)]
    named = [build(*a) for a in NAMED.values()]
    small = [M for M in models if len(M['J']) <= 13]
    full = small[:4] + named[1:]
    part2_3(full + small[6:10] + named[:1], full)
    part3_odd(small[:2] + named[2:])
    part3_sweep()
    big = build(*BIG)
    part4(rnd, models + named + [big])
    part4_linloss(rnd)
    part4_5_6(models + named + [big])
    part7(rnd, models[:10])
    part_named()
    part8_sweep(3)
    part8_9_10(random.Random(20261013))
    part11(random.Random(20261014))
    part12(random.Random(20261015))
    part13_16(random.Random(20261016))
    part17(random.Random(20261017))
    part18(random.Random(20261018))
    part19(random.Random(20261019))
    rnd = random.Random(20261020); cfgs = ml_sample(rnd, 14); CL = [ml_closed(chs, X) for chs, X in cfgs]
    part20(rnd, cfgs, CL)
    part21(random.Random(20261021), cfgs, CL)
    nfail, worst = part22(random.Random(20261022), cfgs, CL)
    check("(22e) [X] centre x1 alone, a side in the ball of K*: fails in 7 sweep cases, smallest margin -2", (nfail, worst) == (7, -2), (nfail, worst))
    part23(random.Random(20261023))
    part24(random.Random(20261024))
    part25(cfgs, CL)
    part26(random.Random(20261026))
    part27(random.Random(20261027))
    part28(random.Random(20261028))
    part29(random.Random(20261029))
    part30(random.Random(20261030))
    part31()
    for key in sorted(COUNT): print("%-100s %7d" % (key, COUNT[key]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
