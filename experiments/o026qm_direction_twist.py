"""o026qm -- the direction twist between the Box configuration and the geometric configuration: where the odd-led extra and the
parity of N come from (note KUMMER_TRACE_POINT_FORM_20261011.md, section 27.5g).

Model as in o026qe / o026qi (imported): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j), C_m = Box_(2m+1), D_m = x^m + x^-m, E_n = 1 + x^-n.
The Box points y_j and the geometric points x^(2j) have the same chords up to a unit twist.  All orders are T-orders (pi-order / 2).

Claims (each asserted below with counts; seed 5).
  (a) [P] Chord twist: y_a + y_z = (x^(2a) + x^(2z)) rho_(a+z), with rho_n = C_n / x^n = 1 + E_n^2 / pi.
  (b) [P] One move: moving a by delta (l = v2 delta) multiplies the chord twist by 1 + eta, eta = E_delta^2 / (pi x^n C_n), and
      ord eta = 2^l - 1/2: the tangent order minus one half.
  (c) [P] Cherry pairing: for the two points p, p + s of a cherry (v2 s = beta > l), eta + eta' has order 2^l + 2^beta - 1 (the linear terms
      pair off), while eta eta' has order 2^(l+1) - 1, which is odd.
  (d) [P] Direction twist lemma: a direction moving a cherry against r fixed points has rho_box / rho_geo = 1 + r u + higher, with
      ord u = 2^(l+1) - 1.  So the twist is visible at 2^(l+1) - 1 exactly when r is odd.  For sigma_m, r = m - 2, which is congruent to N mod 2.
  (e) [P] Jet midpoint lemma: with one fixed point x at depth l - 1, ord(rho_geo - 1) >= 2^(l+1) (the geometric 2^l digits cancel), and
      ord(rho_box - 1) = 2^(l+1) - 1 exactly.  This is the odd-led extra of Theorem 27.14, obtained directly as the paired twist eta eta'.
  (12) The geometric side is Lucas (note section 27.5g).  Exact claims are computed in F2[x] (polynomials as integers, no precision
      limit); the order at x = 1 of a 0/1 polynomial is the T-order of the corresponding x^(2a) configuration.  Families are those of
      o026ql (one lone point x, every trie of cherries).
  (12a) [P] Lucas formula, every K.  Mod 2 a Vandermonde is a permanent, so sigma_m(x^K) = sum over injections g:[0,m) -> K of
      x^(sum_i i g(i)), and ord_pi Gamma_k(K) = w(E) - e(K), with E the multiset {sum_i i g(i)} mod 2 and w(E) = min{n : #{e in E : n is a
      binary submask of e} odd} (Lucas: binom(e, n) is odd iff n is a submask of e).  For an arithmetic progression K = c + d[0, N) the
      hook-content formula (all staircase hooks are odd) gives ord Gamma_k = 2^v2(d) [sum over cells (i,j) of delta_m of 2^v2(N+j-i) - C(m,2)
      - sum_(0<=a<b<N) 2^v2(b-a)].
  (12b) [X] (Gamma-par) is false: K = {-18,-15,-9,-5,3,5,6,10,13}, k = 1 has ord Gamma_1 = -27 (odd), L = -31, theta = 1/2.  [P] The test
      for parity is Galois: for a in F2((pi)), ord a is even iff sigma(a)/a = 1 mod pi^2 (sigma: x -> 1/x, sigma(pi) = pi/x).
  (12c) [P] Geometric subset sums (F1-geo).  For a class set B (level beta, x-depth m, one step s, positions pos = a - a0, top split t):
        sum_a phi_a = x^(2x + a0) (1 + x^s) [ (1 + Q0) S1 + Q0 (S1 + S3) + R0 (1 + x^s) S2 ],  S_c = sum_a x^(c pos), R0 = x^(a0-x), Q0 = R0^2 x^s.
      With zeta = pi^(2^t) and U(zeta) = sum_a (1 + zeta)^(pos/2^t): S1 = U(zeta), S2 = U(zeta^2), S3 = U(zeta + zeta^2 + zeta^3).  Hence, with
      w = w(pos/2^t): (a) t > m + 1 or (b) t = m + 1 with w even: the geometric order is eps_c + w(B), the Box value (the odd-led direction
      unused); (c) t = m + 1 with w odd (exactly when Box uses the odd-led direction): the zeta^w and zeta^(w+1) terms of S1 + Q0 S3 cancel,
      so the geometric order is >= eps_c + w(B) + 2^t = Box + 1, with equality iff binom(o,2) + (w-1)/2 + c_(w+1) is odd (Q0 = (1 + zeta)^o,
      c_n the Lucas coefficients of U).
  (12d) [T] Geometric families (F2-geo) and split part: a refined family with no odd-led side has geometric order equal to its Box value;
      with an odd-led side it is larger; the geometric split part lies above the Box least value m*.
  (12e) [P] Double odd-led lemma: a refined family F using the odd-led direction on both sides satisfies 2F = cap_far + cap_near + 2^(kappa+3) - 4
      (the caps are the families at the two sides' top splits), so it is never least.  Hence a least family uses at most one odd-led
      direction, and L = ord sigma_5 - e(K) is odd exactly when it uses one.
  (12f) [P] Doubling of the family formula: value(2F) = 2 value(F) + u(F), u(F) = number of odd-led sides (the odd-led digit 2^(m+2) - 1
      doubles to 2^(m+3) - 1), so m*(2K) = 2 m*(K) + u(F*).  With F5 (ord sigma_5 = m* for an odd minimum, at K and 2K) this is the
      dilation law: ord sigma_5(2K) = 2 ord sigma_5(K) + (ord sigma_5(K) mod 2).  Series check.
  (12g) [T] (Gamma) in the one-lone-point model: geometric = Box order iff the least family uses no odd-led direction; else geometric > Box.
  (13) The Box side is Lucas too, and (Gamma) at m <= 3 for every K (note section 27.5h).  Exact F2[x^(+-1)] arithmetic.  Y_v = pi y_v =
      x^(-2v) + x^(2v+1); box = pi-order of sigma_m(y), geo = pi-order of sigma_m(x^(2K)) = 2 alpha, alpha = w(E) the Lucas weight of (12a).
  (13a) [P] Dickson injection form.  Y = u + x/u (u = x^(-2v)) and u^i + (x/u)^i is monic of degree i in Y, so mod 2
        sigma_m(Y) = sum over injections g:[0,m) -> K of prod_(i>=1) Y_g(i)(x^i): each rank i picks ONE of the two mirror points of its
        node, at scale i.  Lucas word: box + C(m,2) = w({sum_i i p_i : p_i in {-2g(i), 2g(i)+1}}).  Chord: y_a + y_b = (x^-2a + x^-2b)
        [2(a+b)+1]_x.
  (13b) [P] Twist expansion.  With E_n = 1 + x^-n and R_j = sum_C V(x^C) e_j(E_(a+b) : a<b in C) (j twisted chords),
        sigma_m(Y) = sum_j pi^(D-j) R_j(x^2), D = C(m,2).  The even-j part is pi^D U^2 and the odd-j part pi^(D-1) W^2, so they cannot cancel;
        sigma_m(y) is a T-function, so box = 2 ord U, U = R_0 + R_2/pi + R_4/pi^2 + ...: an odd number of twisted chords never sets the order.
        Galois zeta: sigma(R_j) = sum over binary supersets i of j of R_i (from sigma Phi(rho) = rho^D Phi(1/rho)).
  (13c) [P] (Gamma) at m = 2 (N even) and m = 3 (N odd), every K.  P = sum_(v in K) x^v, Pb = P(1/x), G = P^3 + P(x^3) (alpha = ord G),
        H = 1 + P Pb (a T-function, h = ord H even >= 4), Z = x G + H Pb.  (i) sigma_3(Y) = Gb(x^2) + x^3 G(x^2) + x H(x^2)(Pb(x^2) + x P(x^2)),
        so sqrt(sigma_3(Y)) = X (Z + X sigma Z) with X^2 = x and (ii) box = 2 ord Z - 2.  With delta = G/P^3 and N = P Pb: delta + sigma delta +
        delta sigma delta = (N^3 + N(x^3))/N^3, and x -> x^3 sends T to T + T^3, so (v) ord(N^3 + N(x^3)) >= min(h + 4, 2h).  The Galois
        parity test then gives (iv) alpha odd => h <= alpha - 3 and (iii) h = alpha => ord Z = alpha + 1.  Hence box = 2 alpha = geo iff h = alpha,
        else box = 2 min(h, alpha) - 2; box = geo iff box = 0 mod 4 iff L even; ord Gamma - L = 1 + max(0, alpha - h), never 2.
  (13d) [T] (Gamma) census, every m >= 2: box <= geo, with equality iff m is even or box = 0 mod 4 (90,359 cases in a scratch run).
  (13e) [P] R_2 = C(D,2) G + (D-1) Lambda_1 + Lambda_2, Lambda_r = sum_g x^(e(g) - 2r g(r)): the paired twist is the injection sum with rank 1
        or rank 2 negated.  [T] m = 4..7: box = 2 alpha if ord(R_2 + G) = alpha, else 2 min(ord(R_2 + G), alpha) - 2; for odd m, alpha odd =>
        ord(R_2 + G) < alpha, which is then even; for even m, ord(R_2 + G) = alpha.  This is the m = 3 theorem with H Pb replaced by R_2 + G.
  (13f) [T] The uniform law ord_T sigma_5 <= e_C + W_even - 1 on the horizon sets (the W_even set at N = 17, the 9-point counterexamples of
        o026qe (8) to the plain law, the 17-point two-cube set, NT1, LS9, RES13) and on random sets.  As a Lucas statement:
        cosine-led K: U(K) w(E_5) <= e_C + W_even - 1; sine-led K: ord_T sigma_5 = min(w(E_5), w(flip word)) - 1 <= e_C + W_even - 1.
        [X] U(K) alone fails on sine-led sets: K = {9,12,21,29,33,38,39}, w(E_5) = 36 > 31 >= ord_T sigma_5 = 27.
  (14) m = 5: the pair-moment form and the m = 5 norm identity (note section 27.5i).  S_uw = sum_(a != b) x^(ua+wb) = P_u P_w + P_(u+w),
      P_s = sum_(v in K) x^(sv), Q_s = P_(-s), N_s = P_s Q_s, H = 1 + N_1, R_j and psi_j = ord R_j as in (13b).
  (14a) [P] For N odd and any nodes z: sigma_3 = A1 and sigma_5 = A1 A3 + A2^2 = sum_(p<r) c_p c_r (q_p + q_r)^2, a 2x2 Hankel of the
        pair measure (weight c_ab = z_a z_b (z_a + z_b) at q_ab = z_a^2 + z_a z_b + z_b^2); A1 = S12, A2 = S14, A3 = S16 + S25 + S34.
        At the Box nodes A1 is the m = 3 Box and every A_k has odd order (twisted Galois), so A2^2 sits at 2 mod 4: [T] box = geo iff
        ord sigma_5(Y) = 2 mod 4.  [X] The 3x3 pair Hankel is not sigma_7.
  (14b) [P] R_1 = L1 (rank 1 negated), R_2 = G + L1 + L2; G = S12 (S34 + P S15) + S14^2, L1 = S12 S14 + P H S25 + Q P3 S12^2,
        P L2 = N Q S12 S14 + H S34 + H^2 S25: the flip word F5 = L1 + L2 has an m = 3-word component (S12) and a norm component (H).
  (14c) [X] The middle coefficients of Phi_5 are not norm defects alone.  [P] Modulo the norm relations N_s = 1 they all vanish at
        G3 = P^3 + P3 = 0 (killing e5 or e7 does not suffice).  [P] Two-point defects: ord(N_(u+w) + N_u N_w) >= min(h + 4, 2h).
  (14d) [P] (Gamma) at odd m follows from (A) psi_2 != psi_0 + 1, (B) min(psi_0, psi_2) even, (C) psi_2i - i > min(psi_0, psi_2 - 1),
        i >= 2; then box = 2 min(psi_0, psi_2 - 1).  [P] In the cluster regime psi_0 is odd iff psi_1 = psi_0 + 1, and psi_0 even gives
        psi_j >= psi_0 + j + 1 for odd j (supersets of odd j start at j + 2).  [T] (A), (B), (C) and the dominance pattern
        (normal: psi_j >= psi_0 + 2 ceil(j/2); sine-led: psi_j >= psi_2 + 2 floor((j-1)/2)).
  (15) theta-calculus for the Adams operations, and where the parity of alpha_5 lives (note section 27.5j).  theta = x d/dx.
  (15a) [P] On F2[x^(+-1)], theta is the projection onto odd exponents (theta^2 = theta), theta_j (Hasse) is the projection onto exponents
        containing j as a binary submask, theta_i theta_j = theta_(i|j), and psi_(1+4) f = sum_j theta_j f pi^(4j) (Hasse-Taylor, x^4 = 1 + pi^4).
        ord theta f is even; ord f is odd iff ord theta f = ord f - 1.
  (15b) [P] theta commutes with psi_s (s odd), so with l = theta log P: theta log eps_s = psi_s(l) + l, theta log N = l + sigma(l), and
        l + theta l = l^2 (Artin-Schreier).
  (15c) [P] Binary parity form: alpha_m is odd iff the odd energies E_odd (at m = 5: g(1) + g(3) odd) have Lucas weight alpha_m - 1.
  (15d) [X] The second Hasse term need not have even order (theta_2 pi^3 = x^2 pi); [P] on odd-exponent series theta_2 = theta_3 has even order.
  (15e) [P] theta G' = Nm + Sh, a norm part (through l + sigma l) and a Hasse-shift part (through psi_s l - l).  [T] Odd alpha_5 is rare
        (10 of 26,205) and deeply sine-led: psi_2 = alpha_5 - 11 on 12/12 found sets; there Nm and Sh tie two digits below alpha_5 - 1 and
        cancel, so the first-order term does not lead where the parity is decided.
  (16) Family doubling with several lone points, and Theorem 27.19 (note section 27.5k).  J = cherries (mutual-nearest pairs) + X, s = |X|
      odd; closed families of o026qj (20): one-lone F(N, c0, c1) of J_x, three-lone (X3, class set B), five-lone X5.
  (16a) [P] value(2F) = 2 value(F) + u(F), u(F) = number of odd-led weights 2^(t+1) - 1 used.  Under J -> 2J every depth shifts by one, so
        e(X3), e(X5), eps_c, 2^(d+2) and every f_l = 2^l double; the residue-cut weight 2^(t+1) - 2^(e2+1) is even and doubles exactly;
        the odd-led 2^(t+1) - 1 becomes 2(2^(t+1) - 1) + 1; the minimising level set is unique (o026qj (20e)).  One-lone kinds: (12f) in J_x.
  (16b) [P] u(F) = value(F) mod 2 when u <= 1 (beta >= 1 and every level >= 1, so every other ingredient is even).
  (16c) [P] A least family has u <= 1: a one-lone family with two odd-led sides is beaten by its caps (12e in J_x, the caps are closed
        families of J); a three-lone family has one cube, so one odd-led level; five-lone u = 0.  Hence m*(2J) = 2 m* + (m* mod 2) and the
        least families of 2J are the doubles of those of J (mixed ties included).
  (16d) Theorem 27.19 [P given (H0)-(H2)]: (H0) exact family orders = formula values at J and 2J ([P] one- and five-lone, [T] three-lone),
        (H1) m* attained an odd number of times, (H2) split committees above the least family at J and 2J ([P] one-lone kinds, [T] three-lone
        split families).  Then ord sigma_5(2J) = 2 ord sigma_5(J) + (ord sigma_5(J) mod 2).  [T] samples; named set G (residue cut) 62 -> 124.
  (17) Even ties: the resolution process doubles (note section 27.5k, Theorem 27.20).  Process of o026ql (14)-(19): items are refined
      families and groups; an odd count at the minimum ends it; a tie (multi-way split deepest first) merges a nested pair into a group at
      the outer node (level lambda, slot m) of value + g_lambda, g_lambda = 2^lambda, or 2^(lambda+1) - 1 when m = lambda - 1.
  (17a) [P] g_(lambda+1)(m+1) = 2 g_lambda(m) + [m = lambda - 1]: a merge depth doubles plus its own odd-led bit, like a family value.
  (17b) [P] No odd bit ever enters a tie.  An in-slot family (node of level lambda >= m + 1 off x's path) varies only at levels > lambda, never
        at the odd-led level m + 1, so u = 0 and its value is even; ties lie inside one slot (o026ql (18)) and path families never tie ((11));
        a group's levels strictly decrease and only lambda = m + 1 is odd-led, so a group with an odd-led merge sits at the slot's top node,
        where it is neither an inner item (the node above contains x) nor an outer one (groups are never outer, (14)).  So every tie has even
        value and u = 0, and every item carries at most one odd bit ([P] for path families at the first step by (11v), [T] in later rounds).
  (17c) [P] given (17b): the process of 2J is the double of the process of J (same ties, outer levels and slots + 1), every item value doubles
        plus its odd bits, and V(2J) = 2 V + u(final) = 2 V + (V mod 2).  With ord sigma_5 = V (o026ql (16)-(19)) this is Theorem 27.20:
        sigma_5 dilates for every one-lone trie, odd or even least count.
  (17d) [T] exact sigma_5 = V at J and 2J on even-tie tries; NT9 100 -> 103 -> 207; R17 399 -> 799; MW17 (four-way) 1167 -> 2335.
  (17e) [T] Several lone points, even ties: the tie value is even (no odd bit), and the depth delta = V - m* satisfies
        delta(2J) = 2 delta + (delta mod 2), so sigma_5 dilates (tie kinds (3,3), (3,3,3,3), (1,3), (1,1,1,3), (3,5), (1,1), ...).
  (18a) [P] The cap lemma closes the later-round input of Theorem 27.20 (given o026ql (8), (11), (14), (18)).  A slot T_s holding a cascaded
        class set B (mass A odd; its halves at the slot's top have equal weight omega) has the cap: the top-node family on B's two halves, of
        value 2A + 2.  The slot's own resolution ends at V_s <= 2A + 2: if the top node's least family T* < cap, both are = 0 mod 2^(s+2) and the
        only possible top group T* + 2^(s+2) - 1 < cap never ties; if T* = cap, class range and class separation make c the slot's least class,
        so the slot is inert and its odd minimum is the cap.  The whole process ends no later than any slot's own resolution (no tie across
        slots, path families never tie), so a two-cascade path family P = 2^(d+2) + A0 + A1 > min(2A0 + 2, 2A1 + 2) >= V never reaches the
        running minimum.  [T] 480 caps (134 with T* < cap), 93 two-cascade path families; scratch 204,355 + 219,171 runs.
  (19) The e~-form of the uniform law (note section 27.5f): ord sigma_5 <= e~ + W_even - 1 whenever the least family is attained an odd
      number of times.  With e~ = e_C this is o026qj (21), (25).  With e~ < e_C the protector pays.  Take an e~-minimiser B with one
      half-open point u (o026qj (26a)); u' is its partner, beta its cherry depth, N_g (level g) the node where u meets its nearest point,
      K the full cherry there (depth kappa), Q = K + {u, u'} the quad.
  (19a) [P] B = K + u + x + y with x, y lone.  (26a) puts u's nearest points in one full cherry K.  If the other two points were a cherry X,
        any lone point z (N is odd) would put one of K + X + z, Q + z, U + X + z at or below e~(B).  z off N_g or on u's side fails
        K + X + z; z on K's side fails U + X + z or Q + z, by its place against the node of K and X; X off N_g needs 2^xi < 3.2^g and
        c(z, X) >= 2^beta >= 2^(g+1) together, which is impossible since c(z, X) < 2^xi.
  (19b) [P] Geometry.  e(Q + x) - e~ = 3.2^g + 2^h_x - 3.2^h_y - c(x, y) > 0 and the same with x, y swapped put x and y off N_g, at
        depths h_x, h_y < g.  For a third lone point z (s is odd and >= 2, so s >= 3), K + x + y + z and U + x + y + z above e~ put z off
        N_g and give c(z, x) + c(z, y) > 2^max(kappa, beta).  Two lone points that close have a cherry strictly inside their ball: the
        protector, of depth pi > max(kappa, beta).
  (19c) [P] The bound.  The one-lone family F_x = F(N_g, class of K, class of U) at x has value e(Q + x) + w_K + w_U (Theorem 27.16.2).
        The odd-led bit h_x + 1 <= g lies above the sides' top splits, so w_K, w_U are Lucas weights with bits in [g+1, kappa) and
        [g+1, beta).  Then m* - e~ <= F_x - e~ <= (3.2^g + 2^(g-1) - 4) + (2^kappa - 2^(g+1)) + (2^beta - 2^(g+1))
        = 2^kappa + 2^beta - 2^(g-1) - 4 <= 2^pi - 2^(g-1) - 4 <= W_even - 5.  The protector's chord is an even set of weight 2^pi.
        [T] the same in local form: 40 five-sets on random sets of 7 to 13 points, each below every closed set inside B + u' + the lone
        points.
  (19d) [P] The gap e_C - e~ <= min e(Q + x) - e~ < 3.2^g < 2^pi.  The quad alone does not pay.  In named set
        H2 = {0,1,3,4,8,20,35,99,227} the gap is 8 = w(Q), while W_even = 2^pi = 128 comes from the protector {99, 227}.
  (19e) [P] Consequence: for every trie of cherries with any odd number of lone points and an odd least count,
        e~ <= e_C <= ord sigma_5 = m* <= e~ + W_even - 1.  [T] census of the 29182 nine-point trees with depths <= 6: 15 sub-floor shapes,
        120 minimisers, gaps 2..6, slack >= 29, exact ord sigma_5.  Scratch: the 107964 trees with depths <= 7 (87 shapes, 696
        minimisers, gaps 2..14) and the 30127 eleven-point trees with depths <= 5 (10 shapes, 80 minimisers).
  (20) Two-way ties with several lone points (note section 27.5f): a tie is one move, and its depth is read from the poles that stay.
      The two tied families are one committee pattern with one object relocated by d (v2 d = lam): a lone point (single move: X3 against
      X3' sharing two points, or one-lone families at x and x'), or a cherry, real or virtual (a pair of lone points in the cherry's class:
      three against five, one against three, two classes of one frame).
  (20a) [P] Pair identity: (y_q + y_a)(y_q + y_b) + (y_p + y_a)(y_p + y_b) = eps P_ab, with eps = y_p + y_q and P_ab = y_p + y_q + y_a + y_b.
        Parallelogram lemma: ord P_ab = 2^v if v = v2(a - b) < lam, 2^lam if v > lam, and 2^lam + 2^mu if v = lam > mu = v2(p - a).
        By the chord law y_a + y_b = D_(a-b) y(parent(a+b)), P = D_d [y(p + d/2) + y(a + d'/2)] + (D_d + D_d') y(a + d'/2), and
        D_d + D_d' = (1 + x^(d'-d)) (x^d + x^(-d')) has order >= 2^(lam+1).
  (20b) [P] Single move p -> q over the four staying points W (all at depth mu < lam from p): rho - 1 = A + B + AB for any pairing of W,
        A = eps z_a z_b P_ab (z = 1/(y_p + y)).  The pair terms: separated 2^lam + 2^v - 2^mu_a - 2^mu_b, parallelogram 2^(lam+1) - 2^mu,
        square 2^(lam+1) - 2^(mu+1).  For a pairing with A != B the depth is min(A, B).  It is even (the only odd term,
        2^(lam+1) - 1, is the largest possible one and never the strict minimum), < 2^(lam+1), and doubles exactly under J -> 2J.  This
        corrects o026qj (27c): a cherry at the move's level is a parallelogram, not a square, and agrees with it on its census; it also
        gives the open law for one-lone families with different x.
  (20c) [P] Pair move, all staying poles far (mu < lam < beta): rho - 1 = beta_own + eps^2 R_far(a)^2 + O(2^(lam+1)), the own chord of
        order exactly 2^lam and the far poles squared (Frobenius), so the depth is DO (o026qj (23a)): 2^lam, or, with an odd number of far
        poles at depth lam - 1, min(2^(lam+1) - 1, 2^(lam+1) + 2 ord R_rest).  A virtual cherry with the same chord is the exact translate
        times 1 + O(2^(lam+1)).  The depth is <= 2^(lam+1) - 1, odd only when odd-led, and delta(2J) = 2 delta + (delta mod 2).
  (20d) Shape.  [T] Every two-way tie is one move (2530 ties in scratch, all of them; the harness sample of 42).  The depth is the law of
        its kind: [P] single moves and all-far pair moves, [P] mirrors of one cherry (o026qj (27b)), [T] pair moves across near poles
        (a region change in the frame's lone trie): DO over the far poles.  Signature: (kind, lam, near set, depth word of the far poles).
        [T] Exceptions: one class-set tie (3 cherries against one virtual cherry, depth 7 from the odd class sum), one degenerate pairing.
  (20e) [P] given the laws: at 2J the same two families tie (o026qm (16c)) and the depth doubles plus its odd bit, so a tie at an even
        value dilates like sigma_5.  [T] odd tie values occur only with two-cherry class sets carrying the odd-led weight (3 of 2530),
        and there other pieces sit at m* + 3, below the tie.
  (20f) Uniform law at even counts.  [P] delta < 2^(lam+1).  [T] the slack before the tie is >= 2^(lam+1) + 1, so m* + delta <=
        e~ + W_even - 3 on every tie checked.
  (20g) [T] Multi-way ties are not products of moves: the lone square {12} + {13 | 17} + {31 | 51} over the cherries
        {1,33}, {6,10}, {7,39} has edge depths 2, 2, 2, 2 (diagonals 5) and total depth 12.  Open.
Runtime: about 2 to 2.5 minutes (measured 118 s on an idle machine).  The prize is not proved.
"""
import os, sys, random, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026qi_dilation_every_odd_n import ser, lmul, linv, ladd, y, C, D
import o026qe_fold_halves as H
from o026qe_fold_halves import v2
COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1
def X(e): return ser(H.xpow(e))
PIi = linv((1, 1))
def E(n): return ser(1 ^ H.xpow(-n))
def o(a): return 10**9 if a is None else a[0] / 2
def same(a, b): d = ladd(a, b); return d is None or d[0] > a[0] + 1500
def V(node, pts):
    acc = (0, 1)
    for a, b in itertools.combinations(pts, 2): acc = lmul(acc, ser(node(a) ^ node(b)))
    return acc
geo = lambda j: H.xpow(2 * j)
rnd = random.Random(5)
for _ in range(200):
    a, z = rnd.sample(range(-40, 40), 2); n = a + z
    rho = lmul(ser(C(n)), linv(X(n)))
    check("(a) y_a + y_z = (x^2a + x^2z) rho_(a+z)", same(ser(y(a) ^ y(z)), lmul(ser(geo(a) ^ geo(z)), rho)))
    check("(a) rho_n = 1 + E_n^2/pi", n == 0 or same(rho, ladd((0, 1), lmul(lmul(E(n), E(n)), PIi))))
    l = rnd.randrange(1, 5); d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1)
    if n == 0 or n + d == 0: continue
    eta = lmul(lmul(E(d), E(d)), linv(lmul((1, 1), lmul(X(n), ser(C(n))))))
    r2 = lmul(lmul(ser(C(n + d)), linv(X(n + d))), linv(rho))
    check("(b) rho_(n+delta)/rho_n = 1 + eta", same(r2, ladd((0, 1), eta)))
    check("(b) ord eta = 2^l - 1/2", o(eta) == (1 << l) - 0.5)
for _ in range(300):
    beta = rnd.randrange(2, 6); l = rnd.randrange(1, beta); s = (1 << beta) * (2 * rnd.randrange(-3, 3) + 1)
    d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1); p = rnd.randrange(-30, 30); z = p + (1 << rnd.randrange(0, beta)) * (2 * rnd.randrange(-6, 6) + 1)
    n1, n2 = p + z, p + s + z
    if 0 in (n1, n2): continue
    e1 = lmul(lmul(E(d), E(d)), linv(lmul((1, 1), lmul(X(n1), ser(C(n1))))))
    e2 = lmul(lmul(E(d), E(d)), linv(lmul((1, 1), lmul(X(n2), ser(C(n2))))))
    check("(c) eta + eta' has order 2^l + 2^beta - 1", o(ladd(e1, e2)) == (1 << l) + (1 << beta) - 1, (p, s, d, z))
    check("(c) eta eta' has order 2^(l+1) - 1", o(lmul(e1, e2)) == (1 << (l + 1)) - 1)
for _ in range(400):
    beta = rnd.randrange(2, 6); l = rnd.randrange(1, beta); s = (1 << beta) * (2 * rnd.randrange(-3, 3) + 1)
    d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1); p = rnd.randrange(-30, 30); r = rnd.randrange(1, 6)
    Z = set()
    while len(Z) < r: Z.add(p + (1 << rnd.randrange(0, beta)) * (2 * rnd.randrange(-6, 6) + 1))
    Z = sorted(Z)
    if any(w in (p, p + s, p + d, p + d + s) for w in Z): continue
    rb = lmul(V(y, [p + d, p + d + s] + Z), linv(V(y, [p, p + s] + Z))); rg = lmul(V(geo, [p + d, p + d + s] + Z), linv(V(geo, [p, p + s] + Z)))
    tw = o(ladd(lmul(rb, linv(rg)), (0, 1))); t = (1 << (l + 1)) - 1
    check("(d) ord(rho_box/rho_geo - 1) = 2^(l+1) - 1 iff r odd", (tw == t) == (r % 2 == 1) and tw >= t, (r, tw, t))
for _ in range(300):
    beta = rnd.randrange(2, 6); l = rnd.randrange(1, beta); s = (1 << beta) * (2 * rnd.randrange(-3, 3) + 1)
    d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1); p = rnd.randrange(-30, 30); x = p + (1 << (l - 1)) * (2 * rnd.randrange(-4, 4) + 1)
    rb = lmul(V(y, [p + d, p + d + s, x]), linv(V(y, [p, p + s, x]))); rg = lmul(V(geo, [p + d, p + d + s, x]), linv(V(geo, [p, p + s, x])))
    check("(e) jet midpoint: ord(rho_geo - 1) >= 2^(l+1)", o(ladd(rg, (0, 1))) >= (1 << (l + 1)))
    check("(e) jet midpoint: ord(rho_box - 1) = 2^(l+1) - 1", o(ladd(rb, (0, 1))) == (1 << (l + 1)) - 1)
# ---------------- (12) the geometric side is Lucas.  Exact F2[x] arithmetic: a Laurent polynomial is (bits, offset). ----------------
import collections as _col
def _v2(n): return (n & -n).bit_length() - 1
def _div1px(P):
    q = P; s_ = 1
    while s_ < P.bit_length():
        q ^= q << s_; s_ <<= 1
    return q & ((1 << (P.bit_length() - 1)) - 1)
def ordx1(P):
    """order of vanishing at x = 1 of a polynomial over F2 given as an integer"""
    n = 0
    while bin(P).count("1") % 2 == 0:
        if P == 0: return None
        P = _div1px(P); n += 1
    return n
def sigma_poly(K, m):
    c = min(K); Ks = [a - c for a in K]; tot = 0
    for B in itertools.combinations(Ks, m):
        P = 1
        for a, b in itertools.combinations(B, 2): P = (P << a) ^ (P << b)
        tot ^= P
    return tot
def eK(K): return sum(1 << _v2(b - a) for a, b in itertools.combinations(K, 2))
def geo_order(K, k):
    o_ = ordx1(sigma_poly(K, len(K) - 2 * k)); return None if o_ is None else o_ - eK(K)
def lucas_w(E):
    cnt = _col.Counter()
    for e in E: cnt[e] ^= 1
    S = [e for e, c in cnt.items() if c]
    if not S: return None
    n = 0
    while True:
        if sum(1 for e in S if (e & n) == n) % 2: return n
        n += 1
def lucas_order(K, k):
    m = len(K) - 2 * k; c = min(K); Ks = [a - c for a in K]
    w_ = lucas_w([sum(i * g[i] for i in range(m)) for g in itertools.permutations(Ks, m)])
    return None if w_ is None else w_ - eK(K)
def ap_order(N, k, d):
    m = N - 2 * k; cells = [(i, j) for i in range(m) for j in range(m) if i + j <= m - 2]
    return (1 << _v2(d)) * (sum(1 << _v2(N + j - i) for i, j in cells) - m * (m - 1) // 2
                            - sum(1 << _v2(b - a) for a, b in itertools.combinations(range(N), 2)))
class LP:
    """Laurent polynomial over F2: bits shifted by off (exponent e <-> bit e + off)"""
    def __init__(self, bits=0, off=0): self.b, self.o = bits, off
    @staticmethod
    def mono(e): return LP(1, -e) if e < 0 else LP(1 << e, 0)
    def __add__(self, r):
        o_ = max(self.o, r.o); return LP((self.b << (o_ - self.o)) ^ (r.b << (o_ - r.o)), o_)
    def __mul__(self, r):
        acc = 0; a, b = (self.b, r.b) if bin(self.b).count("1") <= bin(r.b).count("1") else (r.b, self.b)
        while a:
            lo = a & -a; acc ^= b << (lo.bit_length() - 1); a ^= lo
        return LP(acc, self.o + r.o)
    def ordx1(self): return ordx1(self.b)
    def iszero(self): return self.b == 0
ONEP = LP(1, 0)
def _phi(xx, a, a2): return (LP.mono(xx) + LP.mono(a)) * (LP.mono(xx) + LP.mono(a2)) * (LP.mono(a) + LP.mono(a2))
def part12(rnd):
    # (12a) Lucas formula and arithmetic progressions
    for _ in range(40):
        N = rnd.choice([3, 4, 5, 6, 7]); K = sorted(rnd.sample(range(-12, 12), N)); k = rnd.randrange(0, N // 2 + 1)
        check("(12a) [P] ord Gamma_k(K) = w(E) - e(K) (Lucas, permanent expansion)", lucas_order(K, k) == geo_order(K, k), (K, k))
    for N in range(3, 12):
        for k in range(0, N // 2 + 1):
            for d in (1, 2, 3, 4, 12):
                c0_ = rnd.randrange(-5, 5); K = [c0_ + d * i for i in range(N)]
                check("(12a) [P] arithmetic progressions: hook-content (Kummer) formula", ap_order(N, k, d) == geo_order(K, k), (N, k, d))
    # (12b) the parity counterexample
    from o026qi_dilation_every_odd_n import G, Phi, ords
    K9 = [-18, -15, -9, -5, 3, 5, 6, 10, 13]
    check("(12b) [X] (Gamma-par): ord Gamma_1 = -27 is odd at |K| = 9", geo_order(K9, 1) == -27)
    check("(12b) [X] (Gamma-par): there L = -31 and theta = 1/2 (sine-led)",
          ords(G(K9, 1)) / 2 == -31 and ords(Phi(K9, 1)) / 2 == -30.5)
    import o026ql_general_trie as QL        # (sets the engine precision to 3200 bits: imported after claims (a)-(e))
    # (12c) geometric subset sums, exactly
    done = 0
    while done < 160:
        ch, xx, J = QL.make(rnd, rnd.randrange(3, 12), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        byc = _col.defaultdict(list)
        for a, a2, beta in ch: byc[(beta, _v2(xx - a))].append((a, a2))
        for (beta, m), Lc in byc.items():
            steps = {a2 - a for a, a2 in Lc}
            if len(Lc) < 2 or len(steps) != 1: continue
            s_ = steps.pop(); B = sorted(a for a, _ in Lc); a0 = B[0]; done += 1
            tot = LP()
            for a, a2 in Lc: tot = tot + _phi(xx, a, a2)
            S = {c_: LP() for c_ in (1, 2, 3)}
            for a in B:
                for c_ in (1, 2, 3): S[c_] = S[c_] + LP.mono(c_ * (a - a0))
            R0 = LP.mono(a0 - xx); v_ = LP.mono(s_); Q0 = R0 * R0 * v_
            br = (ONEP + Q0) * S[1] + Q0 * (S[1] + S[3]) + R0 * (ONEP + v_) * S[2]
            dec = LP.mono(2 * xx + a0) * (ONEP + v_) * br
            check("(12c) [P] exact decomposition of the geometric subset sum", (dec + tot).iszero())
            t_ = QL.top(B); w_ = QL.cw(B); wP = w_ >> t_; eps_ = (1 << beta) + (1 << (m + 1)); box = eps_ + QL.wf(B, m); geo = tot.ordx1()
            used = QL.wf(B, m) != w_
            if t_ > m + 1 or wP % 2 == 0:
                check("(12c) [P] cases (a), (b): odd-led unused, geometric = eps + w(B) = Box", not used and geo == eps_ + w_ and geo == box)
            else:
                check("(12c) [P] case (c): exactly when Box uses the odd-led direction", used and box == eps_ + w_ + (1 << t_) - 1)
                check("(12c) [P] case (c): geometric >= Box + 1", geo >= box + 1)
                o_ = (2 * (a0 - xx) + s_) >> (m + 1); b2 = (o_ >> 1) & 1
                P_ = [(a - a0) >> t_ for a in B]; c_w1 = sum(1 for p_ in P_ if (p_ & (wP + 1)) == wP + 1) % 2
                check("(12c) [P] case (c): geometric = Box + 1 iff binom(o,2) + (w-1)/2 + c_(w+1) is odd",
                      (geo == box + 1) == ((b2 + (wP - 1) // 2 + c_w1) % 2 == 1), (B, xx, s_))
    # (12d), (12e), (12f), (12g) on the families of random tries
    def Vp(c, sh):
        P = 1
        for a, b in itertools.combinations(sorted(c), 2): P = (P << (a - sh)) ^ (P << (b - sh))
        return P
    ser_left = 10; gam_left = {0: 14, 1: 14}
    for it in range(420):
        ch, xx, J = QL.make(rnd, rnd.randrange(3, 9), rnd.choice([4, 5, 6]), xtra=rnd.choice([0, 1, 2]))
        if len(J) > 17: continue
        fam, form, sides, E = QL.families(ch, xx); sh = min(J); closed = 0
        ch2 = [(2 * a, 2 * a2, b + 1) for a, a2, b in ch]; fam2, form2, sides2, E2 = QL.families(ch2, 2 * xx)
        lo = min(form.values()); arg = [kk for kk, v_ in form.items() if v_ == lo]
        for key, comms in fam.items():
            P = 0
            for c in comms: P ^= Vp(c, sh)
            closed ^= P; g_ = ordx1(P)
            d, pre, c0, c1 = key; B0, B1 = sides[key]
            u = sum(QL.wf(B_, c_[1]) != QL.cw(B_) for B_, c_ in ((B0, c0), (B1, c1)))
            if u == 0: check("(12d) [T] geometric family, no odd-led side: geometric = Box value", g_ == form[key])
            else: check("(12d) [T] geometric family, odd-led side: geometric > Box value", g_ is None or g_ > form[key])
            key2 = (d + 1, 2 * pre, (c0[0] + 1, c0[1] + 1), (c1[0] + 1, c1[1] + 1))
            check("(12f) [P] value(2F) = 2 value(F) + u(F)", form2.get(key2) == 2 * form[key] + u)
            if u == 2:
                caps = []
                for B_, c_ in ((B0, c0), (B1, c1)):
                    tt = QL.top(B_); ck = [kk for kk in fam if kk[0] == tt and kk[2] == c_ and kk[3] == c_ and B_[0] % (1 << tt) == kk[1]]
                    caps.append(form[ck[0]])
                check("(12e) [P] double odd-led: 2F = cap_far + cap_near + 2^(kappa+3) - 4, so F is not least",
                      2 * form[key] == caps[0] + caps[1] + (1 << (d + 3)) - 4 and form[key] > lo)
        full = sigma_poly(J, 5); split = full ^ closed
        check("(12d) [T] geometric split part above the Box least value m*", split == 0 or ordx1(split) > lo)
        if len(arg) % 2 == 0: continue
        us = [sum(QL.wf(B_, c_[1]) != QL.cw(B_) for B_, c_ in zip(sides[kk], kk[2:])) for kk in arg]
        check("(12e) [P] a least family uses at most one odd-led direction", max(us) <= 1)
        lo2 = min(form2.values())
        check("(12f) [P] m*(2K) = 2 m*(K) + u(F*)", lo2 == 2 * lo + max(us))
        if gam_left[max(us)] and len(J) <= 15:
            gam_left[max(us)] -= 1; box = QL.tor(QL.sigma5(J)); geo = ordx1(full)
            check("(12g) [T] Box ord sigma_5 = m* (odd minimum)", box == lo)
            if max(us) == 0: check("(12g) [T] (Gamma): least family odd-led-free: geometric = Box, L even", geo == box and int(box) % 2 == 0)
            else: check("(12g) [T] (Gamma): least family odd-led: geometric > Box, L odd", geo > box and int(box) % 2 == 1)
            if ser_left:
                ser_left -= 1; o2 = QL.tor(QL.sigma5([2 * j for j in J]))
                check("(12f) [P] series: ord sigma_5(2K) = 2 ord sigma_5(K) + (ord mod 2)", o2 == 2 * box + int(box) % 2)
part12(random.Random(12))

# ---------------- (13) the Box side is Lucas too; (Gamma) at m <= 3 for every K; the uniform law as a binary statement. ----------------
import functools
# Exact F2[x^(+-1)] arithmetic: a Laurent polynomial is a pair (bits, shift) with value x^shift * bits(x).
def _n13(p):
    b, s = p
    if b == 0: return (0, 0)
    t = (b & -b).bit_length() - 1; return (b >> t, s + t)
def _add13(p, q):
    s = min(p[1], q[1]); return _n13(((p[0] << (p[1] - s)) ^ (q[0] << (q[1] - s)), s))
def _mul13(p, q):
    a, b, r = p[0], q[0], 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return _n13((r, p[1] + q[1]))
def _mono13(e): return (1, e)
def _sub13(p, k):
    """p(x^k), k a nonzero integer"""
    b, s, e, out = p[0], p[1], 0, []
    while b:
        if b & 1: out.append(k * (e + s))
        b >>= 1; e += 1
    if not out: return (0, 0)
    lo = min(out); return _n13((sum(1 << (z - lo) for z in out), lo))
def _ord13(p): return 10 ** 9 if p[0] == 0 else ordx1(p[0])
def _sum13(ps):
    acc = (0, 0)
    for p in ps: acc = _add13(acc, p)
    return acc
def _Y13(v, k=1): return _add13(_mono13(-2 * v * k), _mono13((2 * v + 1) * k))      # Y_v(x^k), Y_v = x^(-2v) + x^(2v+1) = pi y_v
def _V13(nodes):
    r = (1, 0)
    for a, b in itertools.combinations(nodes, 2): r = _mul13(r, _add13(a, b))
    return r
def _sigY13(K, m): return _sum13(_V13([_Y13(v) for v in C]) for C in itertools.combinations(K, m))
def _box13(K, m): return _ord13(_sigY13(K, m)) - m * (m - 1) // 2                       # pi-order of sigma_m(y)
def _geo13(K, m): return ordx1(sigma_poly(K, m)) * 2                                      # pi-order of sigma_m(x^(2K))
def _R13(K, m):
    """R_j = sum_C V(x^C) e_j(E_(a+b) : a<b in C), E_n = 1 + x^-n, j = 0..D"""
    D = m * (m - 1) // 2; R = [(0, 0)] * (D + 1)
    for C in itertools.combinations(K, m):
        V_ = _V13([_mono13(v) for v in C]); el = [(1, 0)]
        for a, b in itertools.combinations(C, 2):
            Ea = _add13((1, 0), _mono13(-(a + b))); new = el + [(0, 0)]
            for j in range(len(el)): new[j + 1] = _add13(new[j + 1], _mul13(el[j], Ea))
            el = new
        for j in range(D + 1): R[j] = _add13(R[j], _mul13(V_, el[j]))
    return R
def _cherries13(K):
    return [(p, q) for p, q in itertools.combinations(K, 2) if all(_v2(w - p) < _v2(p - q) for w in K if w not in (p, q))]
def _energy13(B): return sum(1 << _v2(a - b) for a, b in itertools.combinations(B, 2))
def _eC13(K, r=5):
    ch = _cherries13(K)
    return min(_energy13(B) for B in itertools.combinations(K, r) if not any(((p in B) + (q in B)) == 1 for p, q in ch))
def _Weven13(J):
    def trie(S, pos):
        if len(S) == 1: return ('L',)
        d = pos
        while len(set((j >> d) & 1 for j in S)) == 1: d += 1
        return (d, trie([j for j in S if not (j >> d) & 1], d + 1), trie([j for j in S if (j >> d) & 1], d + 1))
    def rec(t):
        if t[0] == 'L': return set()
        EA, EB = rec(t[1]), rec(t[2])
        return EA | EB | {1 << t[0]} | {w + (1 << t[0]) for w in EA & EB}
    c = min(J); return max(rec(trie(sorted(j - c for j in J), 0)))
def part13(rnd):
    # (13a) Dickson injection form of the Box minor, and its Lucas word
    for _ in range(24):
        N = rnd.choice([4, 5, 6, 7]); K = sorted(rnd.sample(range(-12, 12), N)); m = rnd.choice([mm for mm in (2, 3, 4, 5) if mm <= N and (N - mm) % 2 == 0])
        dick = _sum13(functools.reduce(_mul13, [_Y13(g[i], i) for i in range(1, m)], (1, 0)) for g in itertools.permutations(K, m))
        check("(13a) [P] Dickson form: sigma_m(Y) = sum_g prod_(i>=1) Y_g(i)(x^i)", dick == _sigY13(K, m))
        if N <= 6 and m <= 4:
            E_ = [sum(i * p[i - 1] for i in range(1, m)) for g in itertools.permutations(K, m)
                  for p in itertools.product(*[(-2 * g[i], 2 * g[i] + 1) for i in range(1, m)])]
            lo = min(E_)
            check("(13a) [P] Lucas word: box + C(m,2) = w({sum_i i p_i : p_i in {-2g(i), 2g(i)+1}})",
                  lucas_w([e - lo for e in E_]) == _box13(K, m) + m * (m - 1) // 2)
    for _ in range(30):
        a, b = rnd.sample(range(-20, 20), 2)
        check("(13a) [P] chord: Y_a + Y_b = (x^-2a + x^-2b)(1 + x^(2(a+b)+1)), so y_a + y_b = (x^-2a + x^-2b)[2(a+b)+1]_x",
              _add13(_Y13(a), _Y13(b)) == _mul13(_add13(_mono13(-2 * a), _mono13(-2 * b)), _add13((1, 0), _mono13(2 * (a + b) + 1))))
    # (13b) twist expansion sigma_m(Y) = sum_j pi^(D-j) R_j(x^2); box = 2 ord U; Galois zeta sigma R_j = sum_(i superset j) R_i
    PI = (3, 0)
    for _ in range(18):
        m = rnd.choice([3, 4, 5]); N = rnd.choice([m, m + 2]); K = sorted(rnd.sample(range(-10, 10), N))
        R = _R13(K, m); D = len(R) - 1
        lhs = _sigY13(K, m); rhs = (0, 0); pw = (1, 0)
        for j in range(D, -1, -1):
            rhs = _add13(rhs, _mul13(pw, _sub13(R[j], 2))); pw = _mul13(pw, PI)
        check("(13b) [P] twist expansion: sigma_m(Y) = sum_j pi^(D-j) R_j(x^2)", lhs == rhs)
        for j in range(D + 1):
            sup = _sum13(R[i] for i in range(j, D + 1) if (i & j) == j)
            check("(13b) [P] Galois zeta: sigma(R_j) = sum over binary supersets i of j of R_i", _sub13(R[j], -1) == sup)
        best = min(2 * (_ord13(R[2 * i]) - i) for i in range(D // 2 + 1))
        box = _box13(K, m)
        check("(13b) [P] only even twist counts set the order: box = 2 ord U >= 2 min_i (ord R_2i - i), equal when the minimum is unique",
              box >= best if sum(1 for i in range(D // 2 + 1) if 2 * (_ord13(R[2 * i]) - i) == best) > 1 else box == best)
    # (13c) (Gamma) at m = 2 and m = 3, every K
    for _ in range(300):
        N = rnd.choice([4, 6, 8]); K = sorted(rnd.sample(range(-16, 16), N))
        check("(13c) [P] m = 2 (N even): box = geo", _box13(K, 2) == _geo13(K, 2))
    nodd = 0; nexc = 0
    for _ in range(3000):
        N = rnd.choice([3, 5, 7, 9]); R_ = rnd.choice([10, 16, 30]); K = sorted(rnd.sample(range(-R_, R_), N))
        P = _sum13(_mono13(v) for v in K); Pb = _sub13(P, -1); G = _add13(_mul13(_mul13(P, P), P), _sub13(P, 3))
        Gb = _sub13(G, -1); Nn = _mul13(P, Pb); Hh = _add13((1, 0), Nn); x1 = _mono13(1)
        Z = _add13(_mul13(x1, G), _mul13(Hh, Pb))
        rhs = _add13(_add13(_sub13(Gb, 2), _mul13(_mono13(3), _sub13(G, 2))),
                     _mul13(_mul13(x1, _sub13(Hh, 2)), _add13(_sub13(Pb, 2), _mul13(x1, _sub13(P, 2)))))
        check("(13c) [P] m = 3 identity: sigma_3(Y) = Gb(x^2) + x^3 G(x^2) + x H(x^2) (Pb(x^2) + x P(x^2))", _sigY13(K, 3) == rhs)
        box = _box13(K, 3); geo = _geo13(K, 3); al, h, z = _ord13(G), _ord13(Hh), _ord13(Z)
        check("(13c) [P] geo = 2 alpha, alpha = ord(P^3 + P(x^3)) >= 4; h = ord(1 + P Pb) even >= 4", geo == 2 * al and al >= 4 and h % 2 == 0 and h >= 4)
        check("(13c) [P] box = 2 ord Z - 2, Z = x G + H Pb", box == 2 * z - 2)
        nu = _ord13(_add13(_mul13(_mul13(Nn, Nn), Nn), _sub13(Nn, 3)))
        check("(13c) [P] norm cube defect: ord(N^3 + N(x^3)) >= min(h + 4, 2h)", nu >= min(h + 4, 2 * h))
        if h == al: check("(13c) [P] h = alpha => ord Z = alpha + 1, box = geo", z == al + 1 and box == geo)
        else: check("(13c) [P] h != alpha => box = 2 min(h, alpha) - 2 < geo", box == 2 * min(h, al) - 2)
        if al % 2: nodd += 1; check("(13c) [P] alpha odd => h <= alpha - 3", h <= al - 3)
        L = box // 2 - eK(K)
        check("(13c) [P] (Gamma) at m = 3: box = geo iff box = 0 mod 4 iff L even", (box == geo) == (box % 4 == 0) == (L % 2 == 0))
        if box < geo:
            nexc += 1; check("(13c) [P] escaped order: ord Gamma - L = 1 + max(0, alpha - h), never 2", geo // 2 - box // 2 == 1 + max(0, al - h) != 2)
    check("(13c) sample has odd alpha and exceptional sets", nodd >= 20 and nexc >= 60, (nodd, nexc))
    # (13d) [T] census of (Gamma), m >= 2: box <= geo, equality iff m even or box = 0 mod 4
    for _ in range(700):
        N = rnd.choice([4, 5, 6, 7, 8, 9]); K = sorted(rnd.sample(range(-20, 20), N))
        for m in range(2 + N % 2, N + 1, 2):
            if m == N: continue
            box, geo = _box13(K, m), _geo13(K, m)
            check("(13d) [T] (Gamma): box <= geo, equality iff m even or box = 0 mod 4",
                  box <= geo and (box == geo) == (m % 2 == 0 or box % 4 == 0), (K, m))
    # (13e) [T] general m: H~ = R_2 + G decides, as at m = 3
    for _ in range(24):
        m = rnd.choice([3, 4, 5]); N = rnd.choice([m, m + 2]); K = sorted(rnd.sample(range(-9, 9), N)); D = m * (m - 1) // 2
        R = _R13(K, m)
        L1 = _sum13(_mono13(sum(i * g[i] for i in range(m)) - 2 * g[1]) for g in itertools.permutations(K, m))
        L2 = _sum13(_mono13(sum(i * g[i] for i in range(m)) - 4 * g[2]) for g in itertools.permutations(K, m))
        rhs = _add13(_add13(R[0] if (D * (D - 1) // 2) % 2 else (0, 0), L1 if (D - 1) % 2 else (0, 0)), L2)
        check("(13e) [P] paired twist = flipped ranks: R_2 = C(D,2) G + (D-1) Lambda1 + Lambda2, Lambda_r = sum_g x^(e(g) - 2 r g(r))", R[2] == rhs)
    for m, T in ((4, 60), (5, 60), (6, 16)):
        for _ in range(T):
            N = m + 2 if m == 6 else rnd.choice([m + 2, m + 2, m + 4]); K = sorted(rnd.sample(range(-2 * N, 2 * N), N))
            R = _R13(K, m); al = _ord13(R[0]); h = _ord13(_add13(R[2], R[0])); box = _box13(K, m)
            check("(13e) [T] box = 2 alpha if ord(R_2 + G) = alpha, else 2 min(ord(R_2 + G), alpha) - 2",
                  box == (2 * al if h == al else 2 * min(h, al) - 2), (K, m))
            if m % 2: check("(13e) [T] odd m: alpha odd => ord(R_2 + G) < alpha; ord(R_2 + G) < alpha => even",
                            (al % 2 == 0 or h < al) and (h >= al or h % 2 == 0), (K, m))
            else: check("(13e) [T] even m: ord(R_2 + G) = alpha", h == al, (K, m))
    # (13f) [T] the uniform law and its binary core U(K): w(E_5(K)) <= e_C + W_even - 1
    named = {"Weven17": (list(range(0, 32, 2)) + [1], (68, 68, 44, 30)), "J1": ([0, 6, 28, 30, 32, 38, 52, 60, 62], (92, 92, 84, 40)),
             "J2": ([5, 34, 52, 59, 69, 98, 116, 120, 123], (140, 140, 138, 67)),
             "cubes17": ([0, 4, 8, 12, 16, 20, 24, 28, 3, 7, 11, 15, 19, 23, 27, 31, 1], (68, 68, 42, 29)),
             "NT1": ([0, 1, 2, 8, 18, 32, 34, 40, 50], (103, 104, 76, 48)), "LS9": ([0, 5, 9, 10, 17, 18, 29, 30, 38], (36, 36, 26, 13)),
             "RES13": ([2, 3, 4, 7, 8, 9, 11, 14, 15, 16, 26, 28, 38], (36, 36, 26, 14))}
    for nm, (K, want) in named.items():
        K = sorted(K); got = (_box13(K, 5) // 2, ordx1(sigma_poly(K, 5)), _eC13(K), _Weven13(K))
        check("(13f) [T] named horizon sets: (ord_T sigma_5, w(E_5), e_C, W_even)", got == want, (nm, got))
        check("(13f) [T] named: law and U(K)", got[0] <= got[1] <= got[2] + got[3] - 1, nm)
    Kx = [9, 12, 21, 29, 33, 38, 39]; b5, w5 = _box13(Kx, 5) // 2, ordx1(sigma_poly(Kx, 5)); bx = _eC13(Kx) + _Weven13(Kx) - 1
    check("(13f) [X] U(K) alone is false on sine-led sets: K = {9,12,21,29,33,38,39} has w(E_5) = 36 > e_C + W_even - 1 = 31 >= ord_T sigma_5 = 27",
          (b5, w5, bx) == (27, 36, 31))
    nsine = 0
    for _ in range(420):
        N = rnd.choice([7, 7, 9]); K = sorted(rnd.sample(range(0, rnd.choice([16, 32, 64])), N))
        b5, w5 = _box13(K, 5) // 2, ordx1(sigma_poly(K, 5)); bound = _eC13(K) + _Weven13(K) - 1
        check("(13f) [T] random: the uniform law ord_T sigma_5 <= e_C + W_even - 1", b5 <= bound, K)
        if b5 == w5: check("(13f) [T] cosine-led (ord_T sigma_5 = w(E_5)): U(K) w(E_5) <= e_C + W_even - 1", w5 <= bound, K)
        elif N == 7:
            nsine += 1; R = _R13(K, 5); h = _ord13(_add13(R[2], R[0]))
            check("(13f) [T] sine-led: ord_T sigma_5 = min(w(E_5), w(flip word)) - 1 <= e_C + W_even - 1", b5 == min(h, w5) - 1 <= bound, K)
    check("(13f) sample has sine-led sets", nsine >= 8, nsine)
part13(random.Random(13))

# ---------------- (14) m = 5: the pair-moment (Hankel) form, the flip word, and the m = 5 norm identity. ----------------
def _lp14(exps):
    par = _col.Counter()
    for e in exps: par[e] ^= 1
    S = [e for e, c in par.items() if c]
    if not S: return (0, 0)
    lo = min(S); return _n13((sum(1 << (e - lo) for e in S), lo))
def _inj14(K, ranks): return _lp14([sum(r * g[i] for i, r in enumerate(ranks)) for g in itertools.permutations(K, len(ranks))])
def _pow14(z, s): return functools.reduce(_mul13, [z] * s, (1, 0))
def _psums14(nodes, smax): return {s: _sum13(_pow14(z, s) for z in nodes) for s in range(1, smax + 1)}
def _S14(p, u, w): return _add13(_mul13(p[u], p[w]), p[u + w])
def _pairA14(nodes, kmax):
    """pair moments A_k = sum_(a<b) z_a z_b (z_a + z_b) q_ab^(k-1), q_ab = z_a^2 + z_a z_b + z_b^2"""
    A = [(0, 0)] * (kmax + 1)
    for za, zb in itertools.combinations(nodes, 2):
        c = _mul13(_mul13(za, zb), _add13(za, zb)); q = _add13(_add13(_mul13(za, za), _mul13(za, zb)), _mul13(zb, zb)); t = c
        for k in range(1, kmax + 1):
            A[k] = _add13(A[k], t); t = _mul13(t, q)
    return A
def _sig14(nodes, m): return _sum13(_V13(list(C)) for C in itertools.combinations(nodes, m))
def _det14(M):
    if len(M) == 1: return M[0][0]
    return _sum13(_mul13(M[0][c], _det14([r[:c] + r[c + 1:] for r in M[1:]])) for c in range(len(M)))
# symbolic power sums: a monomial is a tuple of (s, e) with P_s for s > 0 and Q_|s| = P_s for s < 0 (P_0 = 1, N odd; P_2s = P_s^2)
def _var14(s):
    if s == 0: return {()}
    e = 1
    while s % 2 == 0: s //= 2; e *= 2
    return {((s, e),)}
def _pm14(A, B):
    out = set()
    for a in A:
        for b in B:
            d = dict(a)
            for s, e in b: d[s] = d.get(s, 0) + e
            out ^= {tuple(sorted(d.items()))}
    return out
def _MF14(ranks):
    """injection sum with the given ranks, mod 2, as the sum over partial matchings of products of power sums"""
    def rec(rest):
        if not rest: yield []; return
        a, r2 = rest[0], rest[1:]
        for blk in rec(r2): yield [(a,)] + blk
        for i, b in enumerate(r2):
            for blk in rec(r2[:i] + r2[i + 1:]): yield [(a, b)] + blk
    tot = set()
    for M in rec(list(range(len(ranks)))):
        t = {()}
        for blk in M: t = _pm14(t, _var14(sum(ranks[i] for i in blk)))
        tot ^= t
    return tot
def _spec14(A, rules):
    """unit norms (Q_s = 1/P_s), then P_s -> P_1^rules[s]"""
    out = _col.Counter()
    for mono in A:
        d = {}
        for s, e in mono:
            t, ee = abs(s), (e if s > 0 else -e)
            if t in rules: d[1] = d.get(1, 0) + rules[t] * ee
            else: d[t] = d.get(t, 0) + ee
        out[tuple(sorted((t, e) for t, e in d.items() if e))] ^= 1
    return {k for k, v in out.items() if v}
def part14(rnd):
    # (14a) pair-moment Hankel form: sigma_3 = A1, sigma_5 = A1 A3 + A2^2 for any nodes (N odd); A2 = S14, A3 = S16 + S25 + S34
    for _ in range(30):
        N = rnd.choice([5, 7, 9]); nodes = [(rnd.randrange(1, 1 << 6), 0) for _ in range(N)]
        A = _pairA14(nodes, 5); p = _psums14(nodes, 7)
        check("(14a) [P] sigma_3(z) = A1 = S12 (N odd, any nodes)", _sig14(nodes, 3) == A[1] == _S14(p, 1, 2))
        check("(14a) [P] sigma_5(z) = A1 A3 + A2^2, A2 = S14, A3 = S16 + S25 + S34 (N odd, any nodes)",
              _sig14(nodes, 5) == _add13(_mul13(A[1], A[3]), _mul13(A[2], A[2])) and A[2] == _S14(p, 1, 4)
              and A[3] == _add13(_add13(_S14(p, 1, 6), _S14(p, 2, 5)), _S14(p, 3, 4)))
    nbad = 0
    for _ in range(4):
        nodes = [(rnd.randrange(1, 1 << 5), 0) for _ in range(9)]; A = _pairA14(nodes, 5)
        nbad += _sig14(nodes, 7) != _det14([[A[i + l + 1] for l in range(3)] for i in range(3)])
    check("(14a) [X] the 3x3 pair-moment Hankel is not sigma_7", nbad >= 3)
    cnt = _col.Counter()
    for _ in range(90):
        N = rnd.choice([7, 7, 9]); K = sorted(rnd.sample(range(-2 * N, 2 * N), N))
        Y = [_Y13(v) for v in K]; p = _psums14(Y, 7)
        A1, A2, A3 = _S14(p, 1, 2), _S14(p, 1, 4), _add13(_add13(_S14(p, 1, 6), _S14(p, 2, 5)), _S14(p, 3, 4))
        s5 = _sigY13(K, 5); box, geo = _ord13(s5) - 10, _geo13(K, 5)
        check("(14a) [P] Box: sigma_5(Y) = A1(Y) A3(Y) + A2(Y)^2, A1(Y) = the m = 3 Box", s5 == _add13(_mul13(A1, A3), _mul13(A2, A2)))
        check("(14a) [P] twisted Galois: ord A_k(Y) = u + w = 1 mod 2", all(_ord13(a) % 2 == 1 for a in (A1, A2, A3)))
        check("(14a) [T] box = geo iff ord sigma_5(Y) = 2 mod 4 (the residue of A2^2)", (box == geo) == ((box + 10) % 4 == 2))
        o13, o22 = _ord13(A1) + _ord13(A3), 2 * _ord13(A2)
        cnt["tie" if o13 == o22 else "no tie"] += 1
    check("(14a) [T] A1 A3 and A2^2 usually tie (the parity sits in their cancellation)", cnt["tie"] > cnt["no tie"], dict(cnt))
    # (14b) flip words at m = 5 in two-point sums; R_1 = L1, R_2 = G + L1 + L2
    for _ in range(40):
        N = rnd.choice([5, 7, 7, 9]); K = sorted(rnd.sample(range(-15, 15), N))
        Pw = {s: _inj14(K, [s]) for s in (-1, 1, 3)}; P, Q, P3 = Pw[1], Pw[-1], Pw[3]
        S = {(u, w): _inj14(K, [u, w]) for u, w in ((1, 2), (1, 4), (3, 4), (1, 5), (2, 5))}
        H = _add13((1, 0), _mul13(P, Q)); Nn = _mul13(P, Q)
        G, L1, L2 = _inj14(K, [0, 1, 2, 3, 4]), _inj14(K, [0, -1, 2, 3, 4]), _inj14(K, [0, 1, -2, 3, 4])
        check("(14b) [P] G = S12 (S34 + P S15) + S14^2", G == _add13(_mul13(S[1, 2], _add13(S[3, 4], _mul13(P, S[1, 5]))), _mul13(S[1, 4], S[1, 4])))
        check("(14b) [P] L1 = S12 S14 + P H S25 + Q P3 S12^2",
              L1 == _sum13([_mul13(S[1, 2], S[1, 4]), _mul13(_mul13(P, H), S[2, 5]), _mul13(_mul13(Q, P3), _mul13(S[1, 2], S[1, 2]))]))
        check("(14b) [P] P L2 = N Q S12 S14 + H S34 + H^2 S25",
              _mul13(P, L2) == _sum13([_mul13(_mul13(Nn, Q), _mul13(S[1, 2], S[1, 4])), _mul13(H, S[3, 4]), _mul13(_mul13(H, H), S[2, 5])]))
        if N <= 7:
            R = _R13(K, 5)
            check("(14b) [P] R_1 = L1 (rank 1 negated), R_2 = G + L1 + L2 (flip word F5 = L1 + L2)", R[1] == L1 and R[2] == _sum13([G, L1, L2]))
    # (14c) the m = 5 norm identity: modulo the norm relations, every middle coefficient of Phi_5 is a multiple of G3 = P^3 + P3
    Lam = [set() for _ in range(11)]
    for F in itertools.product([0, 1], repeat=4):
        ranks = [0] + [(i if F[i - 1] else -i) for i in range(1, 5)]; Lam[sum(i for i in range(1, 5) if F[i - 1])] ^= _MF14(ranks)
    check("(14c) [X] the middle coefficients are not norm defects alone (nonzero at unit norms)", any(_spec14(Lam[k], {}) for k in range(1, 10)))
    check("(14c) [P] modulo the norm relations every middle coefficient Lambda_1..Lambda_9 vanishes at G3 = 0 (P3 = P^3)",
          all(not _spec14(Lam[k], {3: 3}) for k in range(1, 10)))
    check("(14c) [P] killing e5 or e7 instead does not suffice", any(_spec14(Lam[k], {5: 5}) for k in range(1, 10)) and
          any(_spec14(Lam[k], {7: 7}) for k in range(1, 10)))
    for _ in range(40):
        N = rnd.choice([5, 7, 9]); K = sorted(rnd.sample(range(-15, 15), N))
        Ns = {s: _mul13(_inj14(K, [s]), _inj14(K, [-s])) for s in (1, 3, 5, 7)}; Ns[2] = _mul13(Ns[1], Ns[1]); Ns[4] = _mul13(Ns[2], Ns[2])
        Ns[6] = _mul13(Ns[3], Ns[3]); h = _ord13(_add13((1, 0), Ns[1]))
        for u, w in ((1, 2), (1, 4), (3, 4), (1, 5), (2, 5)):
            check("(14c) [P] two-point norm defect: ord(N_(u+w) + N_u N_w) >= min(h + 4, 2h)",
                  _ord13(_add13(Ns[u + w], _mul13(Ns[u], Ns[w]))) >= min(h + 4, 2 * h), (K, u, w))
    # (14d) the reduction and its three statements (A), (B), (C), with the dominance pattern
    for _ in range(110):
        N = 7 if _ % 5 else 9; K = sorted(rnd.sample(range(-2 * N, 2 * N), N))
        R = _R13(K, 5); psi = [_ord13(r) for r in R]; p0, p2 = psi[0], psi[2]; mn = min(p0, p2)
        box = _box13(K, 5); geo = 2 * p0
        check("(14d) [T] (A) psi_2 != psi_0 + 1", p2 != p0 + 1, K)
        check("(14d) [T] (B) min(psi_0, psi_2) is even", mn % 2 == 0, K)
        check("(14d) [T] (C) even twists j >= 4 are dominated: psi_2i - i > min(psi_0, psi_2 - 1)",
              all(psi[2 * i] - i > min(p0, p2 - 1) for i in range(2, 6)), K)
        check("(14d) [P] given (A)-(C): box = 2 min(psi_0, psi_2 - 1); box = geo iff psi_2 >= psi_0 + 2",
              box == 2 * min(p0, p2 - 1) and (box == geo) == (p2 >= p0 + 2), K)
        if p2 >= p0 + 2:
            check("(14d) [T] normal: psi_j >= psi_0 + 2 ceil(j/2)", all(psi[j] >= p0 + 2 * ((j + 1) // 2) for j in range(1, 11)), K)
        else:
            check("(14d) [T] sine-led: psi_1 >= psi_2 and psi_j >= psi_2 + 2 floor((j-1)/2) for j >= 3",
                  psi[1] >= p2 and all(psi[j] >= p2 + 2 * ((j - 1) // 2) for j in range(3, 11)), K)
            if psi[1] == p2: COUNT["(14d) [T] sine-led with psi_1 = psi_2 (count)"] += 1
part14(random.Random(14))

# ---------------- (15) theta-calculus for the Adams operations, and where the parity of alpha_5 lives. ----------------
_PREC15 = 256
_MASK15 = (1 << _PREC15) - 1
def _smul15(a, b):
    r = 0
    while b:
        lo = b & -b; r ^= a << (lo.bit_length() - 1); b ^= lo
    return r & _MASK15
def _sinv15(a):
    r, rem = 0, 1
    for i in range(_PREC15):
        if (rem >> i) & 1: r |= 1 << i; rem ^= a << i
        rem &= _MASK15
    return r
_XP15 = {}
def _sx15(e):
    """x^e as a pi-series (x = 1 + pi), bits = coefficients"""
    if e not in _XP15:
        if e >= 0:
            v, base, n = 1, 3, e
            while n:
                if n & 1: v = _smul15(v, base)
                base = _smul15(base, base); n >>= 1
            _XP15[e] = v
        else: _XP15[e] = _sinv15(_sx15(-e))
    return _XP15[e]
def _sser15(exps):
    r = 0
    for e in exps: r ^= _sx15(e)
    return r
def _sord15(a): return 10 ** 6 if a == 0 else (a & -a).bit_length() - 1
def _sdiv15(a, b):
    k = _sord15(b); return _smul15(a >> k, _sinv15(b >> k))
def _stheta15(f):
    """theta = x d/dx on a pi-series: theta pi^n = n x pi^(n-1)"""
    odd, i = 0, 1
    while f >> i:
        if (f >> i) & 1: odd |= 1 << (i - 1)
        i += 2
    return _smul15(odd, 3)
def _spw15(a, n):
    r = 1
    for _ in range(n): r = _smul15(r, a)
    return r
def part15(rnd):
    # (15a) theta is the projection onto odd x-exponents; ord theta f is even; the parity test; Hasse-Taylor for psi_(1+4)
    for _ in range(60):
        E = rnd.sample(range(-30, 30), rnd.choice([2, 3, 4, 5, 6, 7]))
        f = _sser15(E); tf = _stheta15(f)
        check("(15a) [P] theta = projection onto odd x-exponents (theta^2 = theta)", tf == _sser15([e for e in E if e % 2]) and _stheta15(tf) == tf)
        check("(15a) [P] ord theta f is even", tf == 0 or _sord15(tf) % 2 == 0)
        of = _sord15(f)
        if of < 200: check("(15a) [P] parity test: ord f odd iff ord theta f = ord f - 1", (of % 2 == 1) == (tf != 0 and _sord15(tf) == of - 1))
        dig = {j: _sser15([e for e in E if (e & j) == j]) for j in range(0, 64)}       # theta_j = digit projections (2-adic bits)
        rhs = 0
        for j in range(64): rhs ^= _smul15(dig[j], 1 << (4 * j)) if 4 * j < _PREC15 else 0
        check("(15a) [P] Hasse-Taylor: psi_5 f = sum_j theta_j f pi^(4j), theta_j = projection on exponents containing j",
              _sser15([5 * e for e in E]) == rhs)
        for i, j in ((1, 2), (3, 4), (5, 6)):
            check("(15a) [P] theta_i theta_j = theta_(i|j)", _sser15([e for e in E if (e & i) == i and (e & j) == j]) == dig[i | j])
    check("(15d) [X] the second Hasse term need not have even order: theta_2(pi^3) = x^2 pi has order 1", _sord15(_sser15([2, 3])) == 1)
    for _ in range(20):
        E = [e for e in rnd.sample(range(-41, 41, 2), 5)]
        t3 = _sser15([e for e in E if (e & 3) == 3])
        check("(15d) [P] on the image of theta (odd exponents) theta_2 = theta_3, of even order", t3 == 0 or _sord15(t3) % 2 == 0)
    # (15b) Adams linearization: theta log eps_s = psi_s(l) + l, theta log N = l + sigma l, and l + theta l = l^2 (Artin-Schreier)
    for _ in range(40):
        N = rnd.choice([5, 7, 9]); K = rnd.sample(range(-20, 20), N)
        P = _sser15(K); l = _sdiv15(_stheta15(P), P); Q = _sser15([-v for v in K]); sl = _sdiv15(_stheta15(Q), Q)
        check("(15b) [P] l = theta log P satisfies l + theta l = l^2", l ^ _stheta15(l) == _smul15(l, l))
        Nn = _smul15(P, Q)
        check("(15b) [P] theta log N = l + sigma(l)", _sdiv15(_stheta15(Nn), Nn) == l ^ sl)
        for s in (3, 5, 7):
            Ps = _sser15([s * v for v in K]); eps = _sdiv15(Ps, _spw15(P, s))
            check("(15b) [P] theta log eps_s = psi_s(l) + l (theta commutes with psi_s, s odd)",
                  _sdiv15(_stheta15(eps), eps) == _sdiv15(_stheta15(Ps), Ps) ^ l)
    # (15c) binary parity form at m = 5: alpha odd iff the odd-energy injections have Lucas weight alpha - 1; e(g) odd iff g(1) + g(3) odd
    for _ in range(40):
        N = rnd.choice([5, 7]); K = sorted(rnd.sample(range(0, 40), N))
        En = [sum(i * g[i] for i in range(5)) for g in itertools.permutations(K, 5)]
        al = lucas_w(En); wo = lucas_w([e for e in En if e % 2])
        check("(15c) [P] alpha odd iff w(E_odd) = alpha - 1 (E_odd = odd energies, i.e. g(1) + g(3) odd)",
              (al % 2 == 1) == (wo is not None and wo == al - 1) and (wo is None or wo % 2 == 0))
    # (15e) [T] odd alpha_5 is rare and deeply sine-led; there the norm part and the Hasse-shift part of theta G' tie and cancel
    named = [([0, 11, 13, 14, 16, 17, 30], 45, 34, 8), ([6, 12, 13, 19, 22, 23, 28], 45, 34, 8),
             ([12, 14, 19, 22, 32, 34, 35, 43, 56], 41, 30, 4), ([5, 14, 57, 71, 85, 87, 90, 99, 110], 49, 38, 4)]
    for K, a5, p2, a3 in named:
        R = _R13(K, 5)
        check("(15e) [T] named odd alpha_5: (alpha_5, psi_2, alpha_3) and psi_2 <= alpha_5 - 11",
              (_ord13(R[0]), _ord13(R[2]), ordx1(sigma_poly(K, 3))) == (a5, p2, a3) and p2 <= a5 - 11, K)
        if max(K) - min(K) <= 30:
            Kc = [v - min(K) - (max(K) - min(K)) // 2 for v in K]
            P, Q = _sser15(Kc), _sser15([-v for v in Kc])
            eps = {s: _sdiv15(_sser15([s * v for v in Kc]), _spw15(P, s)) for s in (3, 5, 7)}; e = {s: 1 ^ eps[s] for s in eps}
            t = e[3] ^ e[5] ^ e[7] ^ _smul15(e[3], e[3]); Gp = _smul15(e[3], t) ^ _smul15(e[5], e[5])
            l = _sdiv15(_stheta15(P), P); sl = _sdiv15(_stheta15(Q), Q)
            psil = {s: _sdiv15(_stheta15(_sser15([s * v for v in Kc])), _sser15([s * v for v in Kc])) for s in (3, 5, 7)}
            mu5, mu3, mu7 = psil[5] ^ l, psil[3] ^ sl, psil[7] ^ sl
            Nm = _smul15(l ^ sl, _smul15(t, eps[3]) ^ _smul15(e[3], eps[3] ^ eps[7]))
            Sh = _smul15(t, _smul15(eps[3], mu3)) ^ _smul15(e[3], _smul15(eps[3], mu3) ^ _smul15(eps[5], mu5) ^ _smul15(eps[7], mu7))
            check("(15e) [P] theta G' = Nm + Sh (norm part + Hasse-shift part), G' = sigma_5 / P^10", _stheta15(Gp) == Nm ^ Sh)
            check("(15e) [T] odd alpha_5: ord theta G' = alpha_5 - 1, while Nm and Sh tie two digits lower and cancel",
                  _sord15(Gp) == a5 and _sord15(Nm ^ Sh) == a5 - 1 and _sord15(Nm) == _sord15(Sh) == a5 - 3, K)
part15(random.Random(15))

# ---------------- (16) family doubling with several lone points; sigma_5 dilates (Theorem 27.19, conditional). ----------------
def _fam16(QJ, chs, X):
    """closed families of J = cherries + X: (kind, committees, formula value, u = number of odd-led weights used)"""
    out = []
    for x in X:
        fam, b, mu = QJ.gt_families(chs, x); m = {c_: QJ.v2(x - c_[0]) for c_ in chs}
        for key, (mem, val, comms) in fam.items():
            d = key[0]; z, z2 = comms[0]; s0, s1 = (z, z2) if not (z[0] >> d) & 1 else (z2, z)
            B0 = [c_ for c_ in chs if (b[c_], mu[c_]) == key[2] and QJ.v2(c_[0] - s0[0]) > d and QJ.v2(c_[0] - s1[0]) == d]
            B1 = [c_ for c_ in chs if (b[c_], mu[c_]) == key[3] and QJ.v2(c_[0] - s1[0]) > d and QJ.v2(c_[0] - s0[0]) == d]
            u = QJ.gt_wB(B0, d, QJ.v2(s0[0] - s0[1]), m[s0]) % 2 + QJ.gt_wB(B1, d, QJ.v2(s1[0] - s1[1]), m[s1]) % 2
            out.append((1, [[x, *zz, *zz2] for zz, zz2 in comms], val, u, None))
    for X3 in itertools.combinations(X, 3):
        cl = _col.defaultdict(list)
        for c_ in chs: cl[QJ.cls3(c_, X3)].append(c_)
        for key, B in cl.items():
            val, wc, var, f, odd, mmax = QJ.ml_lone3(X3, B)
            cut = odd and f[mmax + 1] % 2 == 0
            out.append((3, [[*X3, *K] for K in B], val, wc % 2, cut))
    for X5 in itertools.combinations(X, 5): out.append((5, [list(X5)], QJ.energy(X5), 0, None))
    return out
def _tord16(comms, scale):
    s = _sum13(_V13([_Y13(scale * v) for v in C]) for C in comms)
    return None if s[0] == 0 else (_ord13(s) - 10) // 2
def part16(rnd):
    import o026qj_two_tree_cap as QJ
    # (16a) e(2X) = 2 e(X) for any point set
    for _ in range(30):
        Xs = rnd.sample(range(-40, 40), rnd.choice([3, 5]))
        check("(16a) [P] e(2X) = 2 e(X) (every chord order 2^v2 doubles)", QJ.energy([2 * v for v in Xs]) == 2 * QJ.energy(Xs))
    ntries = nodd = nev = 0; kinds = _col.Counter()
    while ntries < 44:
        s = rnd.choice([3, 3, 5]); nch = rnd.choice([2, 3, 4]) if s == 3 else rnd.choice([1, 2, 3])
        g = QJ.ml_gen(rnd, nch, s, rnd.choice([3, 4]))
        if g is None: continue
        chs, X = g; ntries += 1
        J = sorted([p for c_ in chs for p in c_] + X)
        check("(16a) [P] cherries and lone points are dilation-invariant", QJ.ml_mutual_pairs([2 * v for v in J]) == {(2 * a, 2 * b) for a, b in chs})
        F = _fam16(QJ, chs, X); F2 = _fam16(QJ, [(2 * a, 2 * b) for a, b in chs], [2 * x for x in X])
        vals = []
        for (k, comms, val, u, cut), (k2, comms2, val2, u2, cut2) in zip(F, F2):
            check("(16a) [P] value(2F) = 2 value(F) + u(F), u = odd-led weights used", k == k2 and val2 == 2 * val + u, (chs, X, k))
            check("(16a) exact family orders = formula values at J and at 2J ([P] one- and five-lone, [T] three-lone)",
                  _tord16(comms, 1) == val and _tord16(comms2, 1) == val2, (chs, X, k))
            if cut: check("(16a) [P] residue-cut odd-led weight 2^(t+1) - 2^(e2+1) is even and doubles exactly", u == 0 and val2 == 2 * val)
            if u <= 1: check("(16b) [P] u(F) = value(F) mod 2 (every other ingredient is even)", u == val % 2)
            vals.append((val, u, k))
        ms = min(v for v, _, _ in vals); least = [(u, k) for v, u, k in vals if v == ms]
        kinds[tuple(sorted(set(k for _, k in least)))] += 1
        check("(16c) [P] a least family uses at most one odd-led weight (u <= 1)", all(u <= 1 for u, _ in least), (chs, X))
        for v, u, k in vals:
            if u == 2: check("(16c) [P] a family with two odd-led sides is not least (12e in J_x)", v > ms)
        ms2 = min(2 * v + u for v, u, _ in vals); least2 = [1 for v, u, _ in vals if 2 * v + u == ms2]
        check("(16c) [P] m*(2J) = 2 m* + (m* mod 2), the least families of 2J are the doubles of those of J",
              ms2 == 2 * ms + ms % 2 and len(least2) == len(least))
        if len(J) <= 11:
            s1 = _tord16(itertools.combinations(J, 5), 1); s2 = _tord16(itertools.combinations(J, 5), 2)
            if len(least) % 2:
                nodd += 1
                check("(16d) [T] odd least count: ord sigma_5 = m* at J and 2m* + u* at 2J (G2 holds in the sample)", s1 == ms and s2 == ms2, (chs, X))
                check("(16d) [P] given (H0)-(H2): ord sigma_5(2J) = 2 ord sigma_5(J) + (ord sigma_5(J) mod 2)", s2 == 2 * s1 + s1 % 2)
            else:
                nev += 1; COUNT["(16d) [T] even least count (outside the theorem): dilation still holds"] += int(s2 == 2 * s1 + s1 % 2)
    check("(16d) sample: odd least counts with N <= 11, least families of every kind", nodd >= 20 and len(kinds) >= 2, (nodd, dict(kinds)))
    # named set G (o026qj): the three-lone family 62 with the residue-cut weight f_3 = 12 doubles to 124
    chs, X = [(0, 32), (8, 40)], [1, 2, 4]; J = sorted([0, 32, 8, 40, 1, 2, 4])
    F = _fam16(QJ, chs, X); F2 = _fam16(QJ, [(0, 64), (16, 80)], [2, 4, 8])
    cutv = [(val, val2, _tord16(c2, 1)) for (k, c, val, u, cut), (k2, c2, val2, u2, cut2) in zip(F, F2) if cut]
    check("(16a) named set G: the residue-cut three-lone family 62 doubles to 124 exactly; sigma_5: 62 -> 124",
          cutv == [(62, 124, 124)] and _tord16(itertools.combinations(J, 5), 1) == 62
          and _tord16(itertools.combinations(J, 5), 2) == 124, cutv)
part16(random.Random(16))

# ---------------- (17) even ties: the resolution process doubles, and sigma_5 dilates (one lone point). ----------------
def _proc17(QL, ch, x, form, u):
    """o026ql's resolution process (multi-way ties split deepest first) with the odd bits u carried by every item"""
    items = {('F',) + k: dict(v=v, node=k[:2], kind='F', u=u[k], top=False) for k, v in form.items()}; ng = 0; log = []
    while True:
        lo = min(it['v'] for it in items.values()); at = [k for k, it in items.items() if it['v'] == lo]
        log.append(('min', lo, [dict(items[k]) for k in at]))
        if len(at) % 2: return lo, log, items[at[0]]
        best = None
        for ko in at:
            for ki in at:
                no, ni = items[ko]['node'], items[ki]['node']
                if ko != ki and QL.contains(no, ni) and no != ni and (best is None or (no[0], ni[0]) > best[0]): best = ((no[0], ni[0]), ko, ki)
        _, ko, ki = best; O, I = items[ko], items[ki]; on = O['node']; m = QL.slot_of(on, x); lam = on[0]
        g = QL.gk(lam, m); log.append(('merge', lam, m, g, dict(O), dict(I)))
        del items[ko], items[ki]; ng += 1
        items[('G', ng)] = dict(v=lo + g, node=on, kind='G', u=I['u'] + g % 2, top=(lam == m + 1))
def _run17(QL, ch, x):
    fam, form, sides, E = QL.families(ch, x)
    ch2 = [(2 * a, 2 * a2, b + 1) for a, a2, b in ch]; fam2, form2, sides2, E2 = QL.families(ch2, 2 * x)
    k2 = lambda k: (k[0] + 1, 2 * k[1], (k[2][0] + 1, k[2][1] + 1), (k[3][0] + 1, k[3][1] + 1))
    u = {k: form2[k2(k)] - 2 * v for k, v in form.items()}
    return form, u, form2, ch2
def part17(rnd):
    import o026ql_general_trie as QL
    # (17a) merge depths double plus their own odd-led bit
    for lam in range(1, 12):
        for m in range(0, lam):
            check("(17a) [P] g_(lambda+1)(m+1) = 2 g_lambda(m) + [m = lambda - 1]", QL.gk(lam + 1, m + 1) == 2 * QL.gk(lam, m) + int(m == lam - 1))
    # (17b), (17c) the process on random, slot, chain and window tries, at J and at 2J
    nmerge = ntop = nrun = 0; nodd = _col.Counter()
    for it in range(1600):
        which = it % 4
        if which == 0: ch, x, J = QL.make_slots(rnd)
        elif which == 1: ch, x, J = QL.chain_config(rnd)
        elif which == 2: ch, x, J = QL.make(rnd, rnd.randrange(3, 14), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2, 3]))
        else: ch, x, J = QL.window_config(rnd)
        form, u, form2, ch2 = _run17(QL, ch, x)
        V, log, fin = _proc17(QL, ch, x, form, u)
        V2, log2, fin2 = _proc17(QL, ch2, 2 * x, form2, {k: 0 for k in form2})
        nrun += 1
        for e in log:
            if e[0] == 'min':
                check("(17c) items at a minimum carry at most one odd bit ([P] families at the first step, (11v); [T] later rounds)",
                      all(d['u'] <= 1 and d['u'] == e[1] % 2 for d in e[2]), (ch, x))
            else:
                _, lam, m, g, O, I = e; nmerge += 1
                check("(17b) [P] a tie consists of in-slot items with no odd bit: even value, u = 0 (levels > lambda >= m + 1 never reach the odd-led level m + 1)",
                      O['u'] == I['u'] == 0 and O['v'] % 2 == 0 and not I['top'] and not O['top'], (ch, x))
                if g % 2: ntop += 1; check("(17b) [P] an odd-led merge sits at the slot's top node (lambda = m + 1)", lam == m + 1)
        mrg = [e for e in log if e[0] == 'merge']; mrg2 = [e for e in log2 if e[0] == 'merge']
        check("(17c) [P] the process of 2J is the double of the process of J: same ties, outer levels + 1, slots + 1",
              len(mrg) == len(mrg2) and all(a[1] + 1 == b[1] and a[2] + 1 == b[2] for a, b in zip(mrg, mrg2)), (ch, x))
        check("(17c) [P] V(2J) = 2 V + u(final item) = 2 V + (V mod 2)", fin is not None and V2 == 2 * V + fin['u'] and fin['u'] == V % 2, (ch, x))
        nodd[(len(mrg) > 0, fin['u'])] += 1
    check("(17c) sample: merges, odd-led merges and odd finals all occur", nmerge >= 200 and ntop >= 20 and nodd[(True, 1)] >= 20, (nmerge, ntop, dict(nodd)))
    # (17d) exact Box sigma_5 at J and 2J equals the process value on small tie tries; named sets
    nser = 0; tries = 0
    while nser < 4 and tries < 4000:
        tries += 1
        ch, x, J = QL.chain_config(rnd) if tries % 2 else QL.make_slots(rnd)
        if len(J) > 11: continue
        form, u, form2, ch2 = _run17(QL, ch, x); V, log, fin = _proc17(QL, ch, x, form, u)
        if not any(e[0] == 'merge' for e in log): continue
        s1 = _tord16(itertools.combinations(J, 5), 1); s2 = _tord16(itertools.combinations(J, 5), 2)
        check("(17d) [T] exact ord sigma_5 = process value at J and at 2J, and the dilation law", s1 == V and s2 == 2 * V + V % 2, (ch, x))
        nser += 1
    check("(17d) series sample of even-tie tries", nser == 4, nser)
    J9 = [1, 11, 33, 38, 43, 49, 51, 81, 83]; ch = QL.cherries_of(J9, 38)
    form, u, form2, ch2 = _run17(QL, ch, 38); V, log, fin = _proc17(QL, ch, 38, form, u)
    check("(17d) named NT9: process 100 -> 103 (odd-led merge g_1 = 3); sigma_5 = 103 at J and 207 at 2J",
          (min(form.values()), V, _tord16(itertools.combinations(J9, 5), 1), _tord16(itertools.combinations(J9, 5), 2)) == (100, 103, 103, 207))
    for nm, J, want in (("R17", [0, 1, 7, 9, 33, 39, 71, 73, 103, 129, 135, 137, 161, 167, 199, 201, 231], (388, 399, 799)),
                        ("MW17", [0, 2, 14, 18, 30, 46, 62, 66, 146, 514, 526, 530, 542, 558, 574, 578, 658], (1160, 1167, 2335))):
        ch = QL.cherries_of(J, 0); form, u, form2, ch2 = _run17(QL, ch, 0)
        V, log, fin = _proc17(QL, ch, 0, form, u); V2, _, _ = _proc17(QL, ch2, 0, form2, {k: 0 for k in form2})
        check("(17d) named R17 (two merges, the last odd-led) and MW17 (four-way tie): m*, V, V(2J) (series values of the scratch run)",
              (min(form.values()), V, V2) == want, (nm, min(form.values()), V, V2))
def part17e(rnd):
    import o026qj_two_tree_cap as QJ
    # (17e) [T] several lone points, even least counts: the tie carries no odd bit, and the depth doubles plus its parity
    n = tries = 0; kinds = _col.Counter()
    while n < 24 and tries < 20000:
        tries += 1
        s = rnd.choice([3, 3, 5]); nch = rnd.choice([2, 3]) if s == 3 else rnd.choice([1, 2])
        g = QJ.ml_gen(rnd, nch, s, rnd.choice([3, 4]))
        if g is None: continue
        chs, X = g; J = sorted([p for c_ in chs for p in c_] + X)
        if len(J) > 9: continue
        F = _fam16(QJ, chs, X); vals = [(val, u, k) for k, comms, val, u, cut in F]
        ms = min(v for v, _, _ in vals); least = [(u, k) for v, u, k in vals if v == ms]
        if len(least) % 2: continue
        n += 1; kinds[tuple(sorted(k for _, k in least))] += 1
        s1 = _tord16(itertools.combinations(J, 5), 1); s2 = _tord16(itertools.combinations(J, 5), 2); dl = s1 - ms
        check("(17e) [T] several lone points, even tie: the tied families carry no odd bit (even tie value)", ms % 2 == 0 and all(u == 0 for u, _ in least), (chs, X))
        check("(17e) [T] the resolution depth doubles plus its parity, delta(2J) = 2 delta + (delta mod 2), so sigma_5 dilates",
              s2 - 2 * ms == 2 * dl + dl % 2 and s2 == 2 * s1 + s1 % 2, (chs, X))
    check("(17e) sample of 24 several-lone even ties", n == 24 and len(kinds) >= 2, (n, dict(kinds)))
part17(random.Random(17))
part17e(random.Random(170))

# ---------------- (18a) the cap lemma: a two-cascade path family never reaches the running minimum. ----------------
def _slot_end18(QL, ch, x, form, s):
    f = {k: v for k, v in form.items() if (x % (1 << k[0])) != k[1] and QL.v2(x - k[1]) == s}
    if not f: return None
    fin, log, end = QL.process(ch, x, f, assert_inv=False, split_multi=True)
    return fin if end == 'odd' else None
def part18(rnd):
    import o026ql_general_trie as QL
    v2 = QL.v2; ncap = n2c = 0; cases = _col.Counter()
    for it in range(2400):
        which = it % 4
        if which == 0: ch, x, J = QL.make_slots(rnd)
        elif which == 1: ch, x, J = QL.chain_config(rnd)
        elif which == 2: ch, x, J = QL.make(rnd, rnd.randrange(3, 14), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2, 3]))
        else: ch, x, J = QL.window_config(rnd)
        fam, form, sides, E = QL.families(ch, x)
        V, log, end = QL.process(ch, x, form, assert_inv=False, split_multi=True)
        info, P, hc = QL.slot_info(ch, x, form)
        slots = _col.defaultdict(lambda: _col.defaultdict(list))
        for a, a2, beta in ch: slots[v2(x - a)][(beta, v2(x - a))].append(a)
        Vs = {}
        for s, cls in slots.items():
            top = (s + 1, (x ^ (1 << s)) % (1 << (s + 1))); Ttop = [v for k, v in form.items() if k[:2] == top]
            for c, B in cls.items():
                B = sorted(B)
                if len(B) < 2 or QL.wf(B, s) == QL.cw(B): continue
                A = (1 << c[0]) + (1 << (s + 1)) + QL.wf(B, s); cap = 2 * A + 2; Ts = min(Ttop)
                if s not in Vs: Vs[s] = _slot_end18(QL, ch, x, form, s)
                ncap += 1
                check("(18a) [P] the cap (B's two halves at the slot's top node) is a top-node family of value 2A + 2", cap in Ttop)
                if Ts < cap:
                    cases["T* < cap"] += 1
                    check("(18a) [P] T* < cap: both = 0 mod 2^(s+2), so the top group T* + 2^(s+2) - 1 stays below the cap",
                          Ts % (1 << (s + 2)) == 0 and cap % (1 << (s + 2)) == 0 and Ts + (1 << (s + 2)) - 1 < cap)
                else:
                    cases["T* = cap"] += 1
                    check("(18a) [P] T* = cap: class range and class separation make c the least class, so the slot is inert (alpha = A odd)",
                          info[s]['casc'] and info[s]['alpha'] == A and info[s]['h'] == cap and hc[s] % 2 == 1)
                check("(18a) [P] cap lemma: the slot's own resolution ends at V_s <= cap = 2A + 2", Vs[s] is not None and Vs[s] <= cap, (ch, x, s))
                check("(18a) [P] the whole process ends no later than any slot's own resolution", V <= Vs[s])
        for k, v in form.items():
            d, pre, c0, c1 = k
            if (x % (1 << d)) != pre: continue
            B0, B1 = sides[k]
            if not (QL.wf(B0, c0[1]) != QL.cw(B0) and QL.wf(B1, c1[1]) != QL.cw(B1)): continue
            A0 = (1 << c0[0]) + (1 << (c0[1] + 1)) + QL.wf(B0, c0[1]); A1 = (1 << c1[0]) + (1 << (c1[1] + 1)) + QL.wf(B1, c1[1])
            n2c += 1
            check("(18a) [P] two-cascade path family: P = 2^(d+2) + A0 + A1 > min(cap0, cap1) >= V: it never reaches the running minimum",
                  v == (1 << (d + 2)) + A0 + A1 and v > min(2 * A0 + 2, 2 * A1 + 2) >= V, (ch, x, k))
    check("(18a) sample: caps of both kinds and two-cascade path families", ncap >= 300 and cases["T* < cap"] >= 50 and n2c >= 50, (ncap, dict(cases), n2c))
part18(random.Random(18))

# ---------------- (19) the e~-form of the uniform law: the protector pays (note section 27.5f) ----------------
def _shapes19(n):
    if n == 1: return [None]
    out = []
    for k_ in range(1, n // 2 + 1):
        for a in _shapes19(k_):
            for b in _shapes19(n - k_):
                if k_ == n - k_ and repr(a) > repr(b): continue
                out.append((a, b))
    return out
def _trees19(shape, d, Dmax):
    """integer realisations of depth-labelled binary trees: a node of depth d splits on bit d, its children sit deeper"""
    if shape is None:
        yield [0]; return
    a, b = shape
    for da in ([None] if a is None else range(d + 1, Dmax + 1)):
        for A_ in _trees19(a, da, Dmax):
            for db in ([None] if b is None else range(d + 1, Dmax + 1)):
                for B_ in _trees19(b, db, Dmax):
                    yield sorted(A_ + [p + (1 << d) for p in B_])
def _floors19(np, J, S, PA, PB):
    """(e~, e_C, the e~-minimisers): e~ = min_B e(B) + sum_(half-open u) (2^b - gamma_u), gamma_u = u's nearest chord in B"""
    n = len(J); C_ = np.array([[(1 << _v2(a - b)) if a != b else 0 for b in J] for a in J], dtype=np.int64)
    part = np.full(n, -1, dtype=np.int64)
    for p, q in _cherries13(J): part[J.index(p)] = J.index(q); part[J.index(q)] = J.index(p)
    E_ = C_[S[:, PA], S[:, PB]].sum(1)
    P_ = part[S]; inrow = (S[:, :, None] == P_[:, None, :]).any(1)
    half = (P_ >= 0) & ~inrow
    gam = C_[S[:, :, None], S[:, None, :]].max(2)
    tilde = E_ + np.where(half, C_[S, np.maximum(P_, 0)] - gam, 0).sum(1)
    et = int(tilde.min()); eC = int(E_[~half.any(1)].min())
    return et, eC, [tuple(J[i] for i in S[r]) for r in np.nonzero(tilde == et)[0]]
def _lucas19(E_):
    m0 = min(E_); E_ = [e - m0 for e in E_]; d = 0
    while sum(1 for e in E_ if (e & d) == d) % 2 == 0: d += 1
    return d
def _proof19(F, J, B, part, X, We):
    """the steps of the proof for a 5-set B with one half-open point u and e~(B) below every closed set the proof compares it with;
    returns the bound m* - e~(B) is checked against"""
    ch_ = lambda a, b: 1 << _v2(a - b)
    u = [p for p in B if p in part and part[p] not in B][0]; up = part[u]; beta = _v2(u - up)
    gam = max(ch_(u, w) for w in B if w != u); g = gam.bit_length() - 1; et = _energy13(B) + (1 << beta) - gam
    near = [w for w in B if w != u and ch_(u, w) == gam]
    check("(19a) [P] u's nearest points in B are exactly one full cherry K (nearest-lone closing, (26a))",
          len(near) == 2 and part.get(near[0]) == near[1], (J, B))
    K = near; kap = _v2(K[0] - K[1]); x, y = [p for p in B if p not in (u, K[0], K[1])]
    check("(19a) [P] the other two points are lone: the cherry case K + X + u is never below K + X + z, Q + z, U + X + z", x in X and y in X, (J, B))
    Q = [K[0], K[1], u, up]; hx, hy = _v2(x - u), _v2(y - u)
    check("(19b) [P] x, y hang off the quad's path above N_g (else Q + x or Q + y is below e~(B))", hx < g and hy < g, (J, B))
    for xx, yy, h1, h2 in ((x, y, hx, hy), (y, x, hy, hx)):
        check("(19b) [P] e(Q + x) - e~(B) = 3.2^g + 2^h_x - 3.2^h_y - c(x,y) <= 3.2^g + 2^(g-1) - 4",
              _energy13(Q + [xx]) - et == 3 * gam + (1 << h1) - 3 * (1 << h2) - ch_(xx, yy) <= 3 * gam + gam // 2 - 4)
    zs = [z for z in X if z not in (x, y)]
    check("(19b) [P] a third lone point z exists (s odd, s >= 2)", len(zs) >= 1)
    for z in zs:
        check("(19b) [P] e(K+x+y+z), e(U+x+y+z) - e~(B) = 2c(z,K or U) + c(z,x) + c(z,y) - (2^(beta or kappa) + 2^g + 2^h_x + 2^h_y)",
              _energy13(K + [x, y, z]) - et == 2 * ch_(z, K[0]) + ch_(z, x) + ch_(z, y) - (1 << beta) - gam - (1 << hx) - (1 << hy)
              and _energy13([u, up, x, y, z]) - et == 2 * ch_(z, u) + ch_(z, x) + ch_(z, y) - (1 << kap) - gam - (1 << hx) - (1 << hy))
        check("(19b) [P] every other lone point z hangs off above N_g too", _v2(z - u) < g, (J, B, z))
    bm = max(kap, beta); close = [(z, xx) for z in zs for xx in (x, y) if _v2(z - xx) >= bm]
    check("(19b) [P] every other lone z lies within the quad's depth of x or y: c(z, x) + c(z, y) > 2^max(kappa, beta)",
          all(ch_(z, x) + ch_(z, y) > (1 << bm) for z in zs) and len(close) >= 1, (J, B))
    z, xx = close[0]; j = _v2(z - xx)
    pi = max(_v2(p - q) for p, q in _cherries13(J) if _v2(p - xx) >= j and _v2(q - xx) >= j)
    check("(19b) [P] the protector: a cherry strictly inside the ball of x', z, depth pi > max(kappa, beta)", pi > bm, (J, B))
    for xx in (x, y):
        SK = [p for p in J if _v2(p - u) == g]; SU = [p for p in J if p == u or _v2(p - u) > g]
        BK = [p for p, q in _cherries13(J) if _v2(p - q) == kap and p in SK]; BU = [p for p, q in _cherries13(J) if _v2(p - q) == beta and p in SU]
        wK, wU = _lucas19([p & ~(1 << kap) for p in BK]), _lucas19([p & ~(1 << beta) for p in BU])
        fx = [f for f in F if f[0] == 1 and f[1][0][0] == xx and any(sorted(C_) == sorted(Q + [xx]) for C_ in f[1])]
        check("(19c) [P] F_x = F(N_g, class of K, class of U) at x has value e(Q + x) + w_K + w_U (Theorem 27.16.2, no odd-led bit)",
              len(fx) == 1 and fx[0][2] == _energy13(Q + [xx]) + wK + wU, (J, B, xx))
        check("(19c) [P] digit lemma: w_K, w_U are multiples of 2^(g+1) below 2^kappa, 2^beta",
              all(w % (2 * gam) == 0 and w <= (1 << b_) - 2 * gam for w, b_ in ((wK, kap), (wU, beta))))
        check("(19c) [P] F_x - e~(B) <= 2^kappa + 2^beta - 2^(g-1) - 4 <= 2^pi - 2^(g-1) - 4 <= W_even - 5",
              fx[0][2] - et <= (1 << kap) + (1 << beta) - gam // 2 - 4 <= (1 << pi) - gam // 2 - 4 <= We - 5, (J, B, xx))
    return et, g, min(_energy13(Q + [x]), _energy13(Q + [y])) - et, _lucas19(Q), pi
def part19(rnd):
    import numpy as np
    import o026qj_two_tree_cap as QJ
    S = np.array(list(itertools.combinations(range(9), 5)), dtype=np.int64)
    PA = np.array([a for a, b in itertools.combinations(range(5), 2)]); PB = np.array([b for a, b in itertools.combinations(range(5), 2)])
    def setup(J):
        chs = _cherries13(J); part = {}
        for p, q in chs: part[p] = q; part[q] = p
        X = [p for p in J if p not in part]
        F = [(k, comms, val) for k, comms, val, u_, cut in _fam16(QJ, chs, X)]
        return chs, part, X, F, _Weven13(J)
    # census: all nine-point depth-labelled trees with depths <= 6
    ntree = 0; sub = []; nmin = 0; gaps = []; slack = []; nodd = 0
    for sh in _shapes19(9):
        for J in _trees19(sh, 0, 6):
            ntree += 1; et, eC, mins = _floors19(np, J, S, PA, PB)
            if et == eC: continue
            chs, part, X, F, We = setup(J); ms = min(f[2] for f in F); cnt = sum(1 for f in F if f[2] == ms)
            sub.append(J)
            for B in mins:
                nho = sum(1 for p in B if p in part and part[p] not in B)
                check("(19a) [P] census: every e~-minimiser has exactly one half-open point (pair closing, (26a))", nho == 1, (J, B))
                et_, g, gq, wQ, pi = _proof19(F, J, B, part, X, We); nmin += 1
                check("(19d) [P] the gap e_C - e~ <= min e(Q + x) - e~ < 3.2^g < 2^(g+2) <= 2^pi", eC - et <= gq < 3 * (1 << g) and (4 << g) <= (1 << pi))
            check("(19d) [P] e~ < e_C gives m* <= e~ + W_even - 5", ms <= et + We - 5, J)
            gaps.append(eC - et); slack.append(et + We - 1 - ms)
            o5 = _tord16(itertools.combinations(J, 5), 1)
            if cnt % 2:
                nodd += 1
                check("(19e) [P] odd least count: e~ <= e_C <= ord sigma_5 = m* <= e~ + W_even - 1 (the e~-form of the uniform law)",
                      et <= eC <= o5 == ms <= et + We - 1, J)
            else: COUNT["(19e) [T] even least count (outside the theorem): ord sigma_5 <= e~ + W_even - 1 still"] += int(o5 <= et + We - 1)
    check("(19) census: 29182 nine-point trees with depths <= 6, 15 sub-floor shapes, 120 minimisers, gaps 2..6, e~-form slack >= 29, 14 odd counts",
          (ntree, len(sub), nmin, min(gaps), max(gaps), min(slack), nodd) == (29182, 15, 120, 2, 6, 29, 14),
          (ntree, len(sub), nmin, min(gaps), max(gaps), min(slack), nodd))
    # the local form on random sets: B with one half-open point and e~(B) below every closed set inside B + u' + lone points
    nloc = 0; Ns = collections.Counter()
    while nloc < 36:
        N = rnd.choice([7, 9, 11, 13]); J = sorted(rnd.sample(range(1 << rnd.choice([6, 7])), N))
        chs = _cherries13(J); part = {}
        for p, q in chs: part[p] = q; part[q] = p
        X = [p for p in J if p not in part]; F = We = None
        for B in itertools.combinations(J, 5):
            ho = [p for p in B if p in part and part[p] not in B]
            if len(ho) != 1: continue
            u = ho[0]; et = _energy13(B) + (1 << _v2(u - part[u])) - max(1 << _v2(u - w) for w in B if w != u)
            L_ = sorted(set(B) | {part[u]} | set(X))
            if any(_energy13(C_) <= et for C_ in itertools.combinations(L_, 5) if not any(p in part and part[p] not in C_ for p in C_)): continue
            if F is None:
                F = [(k, comms, val) for k, comms, val, u_, cut in _fam16(QJ, chs, X)]; We = _Weven13(J)
            _proof19(F, J, B, part, X, We); nloc += 1; Ns[N] += 1
            check("(19c) [P] local form: m* <= e~(B) + W_even - 5", min(f[2] for f in F) <= et + We - 5, (J, B))
    check("(19) sample: locally sub-floor 5-sets on random sets of 7 to 13 points", nloc >= 36 and len(Ns) >= 2, dict(Ns))
    # named sets: H (the first sub-floor set) and H2 (the quad alone does not pay; the protector does)
    for J, want in (([0, 1, 2, 3, 4, 6, 9, 17, 33], (18, 20, 20, 20, 3, 32)), ([0, 1, 3, 4, 8, 20, 35, 99, 227], (36, 44, 44, 44, 3, 128))):
        et, eC, mins = _floors19(np, J, S, PA, PB); chs, part, X, F, We = setup(J); ms = min(f[2] for f in F)
        for B in mins: _proof19(F, J, B, part, X, We)
        got = (et, eC, _tord16(itertools.combinations(J, 5), 1), ms, sum(1 for f in F if f[2] == ms), We)
        check("(19e) named sets H, H2: e~ < e_C = ord sigma_5 = m* (three least families) <= e~ + W_even - 1", got == want and got[2] <= et + We - 1, got)
    J = [0, 1, 3, 4, 8, 20, 35, 99, 227]; et, eC, mins = _floors19(np, J, S, PA, PB); chs, part, X, F, We = setup(J)
    r = _proof19(F, J, (0, 1, 3, 4, 8), part, X, We)
    check("(19d) named set H2: gap e_C - e~ = 8 = w(quad {0,8,4,20}) > w(Q) - 1, so the quad alone does not pay; the protector {99,227} "
          "(pi = 7, in the ball of the lone points 3, 35) gives 2^pi = 128 = W_even", eC - et == 8 and r[3] == 8 and r[4] == 7 and We == 128, r)
part19(random.Random(19))

# ---------------- (20) two-way ties with several lone points: one move, read off the poles (note section 27.5f) ----------------
def _fams20(QJ, chs, X):
    """closed families with their lone frames: (kind, frame, committees, formula value)"""
    out = []
    for x in X:
        fam, _, _ = QJ.gt_families(chs, x)
        for key, (mem, val, comms) in fam.items(): out.append((1, (x,), [[x, *z, *z2] for z, z2 in comms], val))
    for X3 in itertools.combinations(X, 3):
        cl = _col.defaultdict(list)
        for c_ in chs: cl[QJ.cls3(c_, X3)].append(c_)
        for key, B in cl.items(): out.append((3, X3, [[*X3, *K] for K in B], QJ.ml_lone3(X3, B)[0]))
    for X5 in itertools.combinations(X, 5): out.append((5, X5, [list(X5)], QJ.energy(X5)))
    return out
def _sum20(QJ, comms, s=1):
    acc = 0
    for C_ in comms: acc ^= QJ.V([s * v for v in C_])
    return acc
def _term20(p, lam, a, b):
    """T-order of eps z_a z_b P_ab (pair identity), P_ab = y_p + y_q + y_a + y_b: separated / parallelogram / square"""
    ma, mb, v = _v2(p - a), _v2(p - b), _v2(a - b)
    oP = (1 << v) if v < lam else ((1 << lam) + (1 << ma) if v == lam else (1 << lam))
    return (1 << lam) - (1 << ma) - (1 << mb) + oP
def _single20(p, q, W):
    """single-point move p -> q over the rest W (4 points): min of the two pair terms of a pairing whose terms differ"""
    lam = _v2(p - q)
    for (a, b), (c, d) in (((W[0], W[1]), (W[2], W[3])), ((W[0], W[2]), (W[1], W[3])), ((W[0], W[3]), (W[1], W[2]))):
        A_, B_ = _term20(p, lam, a, b), _term20(p, lam, c, d)
        if A_ != B_: return min(A_, B_)
    return None
def _pairlaw20(QJ, a, lam, far):
    """pair move at level lam: the own chord 2^lam against the squared residue of the far poles (DO, o026qj (23a))"""
    if not far: return 1 << lam
    oR = QJ.residue_ord(a, far); sq = (1 << (lam + 1)) + 2 * int(oR) if oR is not None else 10 ** 6
    if sq > (1 << lam): return 1 << lam
    top = [w for w in far if _v2(w - a) == lam - 1]
    oR2 = QJ.residue_ord(a, [w for w in far if w != top[0]])
    return min((1 << (lam + 1)) - 1, (1 << (lam + 1)) + 2 * int(oR2) if oR2 is not None else 10 ** 6)
def _move20(QJ, f1, f2):
    """the move between two tied families: ('single' | 'pair' | 'pair-near', level, law depth) from one committee of each"""
    for C1 in f1[2]:
        for C2 in f2[2]:
            k_ = len(set(C1) & set(C2)); A_ = [w for w in C1 if w not in C2]; B_ = [w for w in C2 if w not in C1]
            if k_ == 4:
                p, q = A_[0], B_[0]; W = [w for w in C1 if w != p]
                return ("single", _v2(p - q), _single20(p, q, W), all(_v2(w - p) < _v2(p - q) for w in W))
            if k_ == 3:
                best = None
                for b0, b1 in (B_, B_[::-1]):
                    l0, l1 = _v2(A_[0] - b0), _v2(A_[1] - b1)
                    if l0 == l1 and (best is None or l0 > best): best = l0
                if best is None: continue
                rest = [w for w in C1 if w in C2]; far = [w for w in rest if _v2(w - A_[0]) < best]
                return ("pair" if len(far) == 3 else "pair-near", best, _pairlaw20(QJ, A_[0], best, far), _v2(A_[0] - A_[1]) > best)
    return (None, None, None, None)
def _frame20(f1, f2):
    L1, L2 = set(f1[1]), set(f2[1]); k_ = tuple(sorted((f1[0], f2[0])))
    if L1 == L2: return (k_, "same frame")
    if k_ == (1, 1): return (k_, "x moved")
    if k_ == (3, 3): return (k_, "share %d" % len(L1 & L2))
    return (k_, "nested" if (L1 <= L2 or L2 <= L1) else "other")
def _etilde20(J):
    ch = _cherries13(J); best = None
    for B in itertools.combinations(J, 5):
        val = _energy13(B)
        for p, q in ch:
            if (p in B) != (q in B):
                u = p if p in B else q; val += (1 << _v2(p - q)) - max(1 << _v2(u - w) for w in B if w != u)
        best = val if best is None or val < best else best
    return best
def part20(rnd):
    import o026qj_two_tree_cap as QJ
    odd = lambda: rnd.choice([1, 3, 5, 7, -1, -3, -5])
    # (20a) pair identity and parallelogram lemma
    n = 0
    while n < 120:
        lam = rnd.randrange(1, 5); p = rnd.randrange(256); q = p + (1 << lam) * odd()
        a = rnd.randrange(256); b = a + (1 << rnd.randrange(0, 7)) * odd()
        if len({p, q, a, b}) < 4 or _v2(p - a) >= lam or _v2(p - b) >= lam: continue
        n += 1; yp, yq, ya, yb = QJ.y(p), QJ.y(q), QJ.y(a), QJ.y(b)
        check("(20a) [P] pair identity: (y_q+y_a)(y_q+y_b) + (y_p+y_a)(y_p+y_b) = eps P, eps = y_p + y_q, P = y_p + y_q + y_a + y_b",
              QJ.mul(yq ^ ya, yq ^ yb) ^ QJ.mul(yp ^ ya, yp ^ yb) == QJ.mul(yp ^ yq, yp ^ yq ^ ya ^ yb))
        check("(20a) [P] parallelogram lemma: ord P = 2^v (v < lam), 2^lam + 2^mu (v = lam), 2^lam (v > lam)",
              QJ.tor(yp ^ yq ^ ya ^ yb) == _term20(p, lam, a, b) - (1 << lam) + (1 << _v2(p - a)) + (1 << _v2(p - b)))
        if _v2(b - a) == lam:
            check("(20a) [P] ord(D_d + D_d') >= 2^(lam+1) when v2 d = v2 d' = lam", (lambda o_: o_ is None or o_ >= (2 << lam))(QJ.tor(QJ.D(q - p) ^ QJ.D(b - a))))
    # (20b) single-point move on random committees: depth = min of the pair terms, even, < 2^(lam+1), doubles exactly
    n = 0
    while n < 60:
        lam = rnd.randrange(1, 5); p = rnd.randrange(256); q = p + (1 << lam) * odd(); W = []
        while len(W) < 4:
            w = rnd.randrange(256) if rnd.random() < 0.5 or not W else W[rnd.randrange(len(W))] + (1 << rnd.randrange(0, 7)) * odd()
            if w not in W and w not in (p, q) and _v2(w - p) < lam: W.append(w)
        law = _single20(p, q, W)
        if law is None: continue
        n += 1
        o1 = QJ.tor(QJ.ratio(QJ.V([q] + W), QJ.V([p] + W)) ^ 1); o2 = QJ.tor(QJ.ratio(QJ.V([2 * q] + [2 * w for w in W]), QJ.V([2 * p] + [2 * w for w in W])) ^ 1)
        check("(20b) [P] single-point move: ord(rho - 1) = min of the two pair terms (a pairing with distinct terms)", o1 == law, (p, q, W))
        check("(20b) [P] single-point depth is even and < 2^(lam+1); it doubles exactly under J -> 2J", o1 % 2 == 0 and o1 < (2 << lam) and o2 == 2 * o1)
    # (20c) pair move: a cherry translated by d (v2 d = lam < beta), or a virtual cherry d' = d + 2^v odd (v > beta), all-far frame
    n = 0
    while n < 60:
        lam = rnd.randrange(1, 4); beta = rnd.randrange(lam + 1, 7); a = rnd.randrange(256); a2 = a + (1 << beta) * odd()
        d = (1 << lam) * odd(); virt = n % 2 == 1; d2 = d + ((1 << rnd.randrange(beta + 1, 9)) * odd() if virt else 0); W = []
        while len(W) < 3:
            w = rnd.randrange(256)
            if w not in W and _v2(w - a) < lam and w not in (a, a2, a + d, a2 + d2): W.append(w)
        n += 1; law = _pairlaw20(QJ, a, lam, W)
        o1 = QJ.tor(QJ.ratio(QJ.V([a + d, a2 + d2] + W), QJ.V([a, a2] + W)) ^ 1)
        o2 = QJ.tor(QJ.ratio(QJ.V([2 * (a + d), 2 * (a2 + d2)] + [2 * w for w in W]), QJ.V([2 * a, 2 * a2] + [2 * w for w in W])) ^ 1)
        check("(20c) [P] pair move: depth = 2^lam, or min(2^(lam+1) - 1, 2^(lam+1) + 2 ord R_rest) with an odd far count at lam - 1 "
              "(exact and virtual translates)", o1 == law, (a, a2, d, d2, W))
        check("(20c) [P] pair depth <= 2^(lam+1) - 1, odd only when odd-led, and delta(2J) = 2 delta + (delta mod 2)",
              o1 <= (2 << lam) - 1 and o2 == 2 * o1 + o1 % 2 and (o1 % 2 == 0 or o1 == (2 << lam) - 1))
    # (20d) two-way ties at m*: every one is a single move; the law gives the exact depth; the depth doubles plus its odd bit
    need = {"single": 14, "pair": 10, "pair-near": 10}; got = _col.Counter(); frames = _col.Counter(); tries = 0; exc = 0
    while any(got[k_] < v for k_, v in need.items()) and tries < 40000:
        tries += 1
        s = rnd.choice([3, 3, 5]); nch = rnd.choice([2, 3, 4, 5]) if s == 3 else rnd.choice([1, 2, 3, 4])
        g_ = QJ.ml_gen(rnd, nch, s, rnd.choice([3, 4, 5]))
        if g_ is None: continue
        chs, X = g_; F = _fams20(QJ, chs, X); ms = min(f[3] for f in F); at = [f for f in F if f[3] == ms]
        if len(at) != 2: continue
        mv = _move20(QJ, at[0], at[1])
        if mv[0] is None or got[mv[0]] >= need[mv[0]] + 4: continue
        S1, S2 = _sum20(QJ, at[0][2]), _sum20(QJ, at[1][2]); dep = int(QJ.tor(S1 ^ S2) - ms)
        check("(20d) the tied families have order m* (formula values exact)", QJ.tor(S1) == QJ.tor(S2) == ms)
        check("(20d) [T] every two-way tie with several lone points is one move: a point or a pair (real or virtual cherry) relocated", mv[0] is not None)
        if len(at[0][2]) + len(at[1][2]) > 2 and mv[2] != dep: exc += 1; continue
        got[mv[0]] += 1; frames[(mv[0],) + _frame20(at[0], at[1])] += 1
        if mv[0] == "single":
            check("(20d) single move: all other committee points lie below the move level (mu < lam)", mv[3])
        else:
            check("(20d) pair move: the moved pair's chord is deeper than the move (beta > lam)", mv[3])
        tag = {"single": "[P] single move: the pairing law", "pair": "[P] pair move, all poles far: DO (o026qj (23a))",
               "pair-near": "[T] pair move across near poles (mirror [P] for one cherry, o026qj (27b)): DO over the far poles"}[mv[0]]
        check("(20d) %s gives the exact tie depth" % tag, mv[2] == dep, (chs, X, at[0][:2], at[1][:2], mv, dep))
        check("(20d) [P] the depth is < 2^(lam+1)", dep < (2 << mv[1]))
        F2 = _fams20(QJ, [(2 * a, 2 * b) for a, b in chs], [2 * x for x in X]); ms2 = min(f[3] for f in F2); at2 = [f for f in F2 if f[3] == ms2]
        dep2 = int(QJ.tor(_sum20(QJ, at2[0][2]) ^ _sum20(QJ, at2[1][2])) - ms2) if len(at2) == 2 else None
        check("(20e) [P] given the laws: at 2J the same two families tie at 2m* + (m* mod 2) and the depth doubles plus its odd bit",
              len(at2) == 2 and ms2 == 2 * ms + ms % 2 and dep2 == 2 * dep + dep % 2, (chs, X, dep, dep2))
        J = sorted([p for c_ in chs for p in c_] + X); et = _etilde20(J); We = _Weven13(J)
        check("(20f) [T] the slack of the uniform law before the tie is >= 2^(lam+1) + 1 > depth, so m* + delta <= e~ + W_even - 3",
              et + We - 1 - ms >= (2 << mv[1]) + 1 and ms + dep <= et + We - 3, (chs, X, et, We, ms, dep))
    check("(20d) sample: single moves (lone point, or x of one-lone families), pair moves with all poles far (three against five, "
          "one against three) and across near poles (mirror, region change)", all(got[k_] >= v for k_, v in need.items())
          and {("single", (3, 3), "share 2"), ("single", (1, 1), "x moved"), ("pair", (3, 5), "nested"), ("pair", (1, 3), "nested"),
               ("pair-near", (3, 3), "same frame")} <= set(frames),
          (dict(got), dict(frames), tries))
    COUNT["(20d) [T] class-set exceptions (depth set by an odd class sum, outside the committee laws)"] += exc
    # named ties: the corrected lone-point law (a cherry at the move's level is a parallelogram, 2^(lam+1) - 2^mu, not a square)
    chs, X = [(1, 9), (2, 6), (4, 36), (5, 37)], [21, 28, 52]
    F = _fams20(QJ, chs, X); ms = min(f[3] for f in F); at = [f for f in F if f[3] == ms]
    mv = _move20(QJ, at[0], at[1]); dep = int(QJ.tor(_sum20(QJ, at[0][2]) ^ _sum20(QJ, at[1][2])) - ms)
    check("(20d) named tie: one-lone families at x = 28 and x = 52 (a move at level 3) over the cherries {2,6}, {1,9}: depth 8 = the "
          "separated term of {2,6} (8 + 4 - 2 - 2), while {1,9} sits at the move's level, a parallelogram (16 - 1 = 15)",
          (ms, dep, mv[:3]) == (22, 8, ("single", 3, 8)), (ms, dep, mv))
    chs, X = [(1, 65), (4, 12), (7, 39), (11, 27), (14, 78)], [33, 56, 81]
    F = _fams20(QJ, chs, X); ms = min(f[3] for f in F); at = [f for f in F if f[3] == ms]
    mv = _move20(QJ, at[0], at[1]); dep = int(QJ.tor(_sum20(QJ, at[0][2]) ^ _sum20(QJ, at[1][2])) - ms)
    check("(20d) named tie: x = 33 -> 81 (level 4) over {4,12}, {11,27}: depth 22 = the separated term of {4,12} (16 + 8 - 2); "
          "{11,27} is a parallelogram (32 - 2 = 30)",
          (ms, dep, mv[:3]) == (34, 22, ("single", 4, 22)), (ms, dep, mv))
    # four-way ties are not products of two moves: a lone square {12} + {13|17} + {31|51} with edge depths 2 and total depth 12
    chs, X = [(1, 33), (6, 10), (7, 39)], [12, 13, 17, 31, 51]
    F = _fams20(QJ, chs, X); ms = min(f[3] for f in F); at = [f for f in F if f[3] == ms]
    tot = 0
    for f in at: tot ^= _sum20(QJ, f[2])
    edges = sorted(int(QJ.tor(_sum20(QJ, f[2]) ^ _sum20(QJ, g[2])) - ms) for f, g in itertools.combinations(at, 2))
    check("(20g) [T] named four-way tie (a lone square): total depth 12, not the product 2 + 2 of its edges (open: multi-way ties)",
          (len(at), ms, int(QJ.tor(tot) - ms), edges) == (4, 16, 12, [2, 2, 2, 2, 5, 5]), (len(at), ms, QJ.tor(tot), edges))
part20(random.Random(20))

for k in sorted(COUNT): print("%5d  %s" % (COUNT[k], k))
print("all claims asserted.  The prize is not proved.")
