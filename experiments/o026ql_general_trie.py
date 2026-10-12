"""o026ql -- one lone point, every trie: the uniform law at family level, and its ties (claims 8-22) (note KUMMER_TRACE_POINT_FORM_20261011.md, 27.5f, Theorem 27.16).

Model and engine as in o026qk (imported; precision P = 3200 bits): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j); all orders are T-orders.
Configuration: J = {x} + k cherries (N = 2k + 1), the cherries' trie arbitrary.  A cherry a = {p_a, p_a + s_a} has level beta_a = v2 s_a and
x-depth m_a = v2(x - p_a); its class is c = (beta, m) and eps_c = 2^beta + 2^(m+1) is the order of phi_a = V(x, p_a, p_a + s_a).  Every closed
committee is x plus two cherries.  The refined family F(N, c0, c1) sums the committees whose two cherries meet at the trie node N (level d),
taking class c0 on N's side 0 and class c1 on side 1; B0, B1 are those cherries' base positions.  Weighted code weight of a class-c set B:
w_c(B) = min{ sum_(b in J) f_b : #{a in B : bits(a - min B) contain J} odd }, f_b = 2^b except f_(m+1) = 2^(m+2) - 1 (the odd-led direction);
with all f_b = 2^b it is the plain code weight w(B) = ord_t sum_a (1+t)^a.  e_C = least committee energy; W_even = the tree recursion
E_v = E_L + E_R + {2^d} + {omega + 2^d : omega in E_L & E_R}.  m* = least refined family value.

Claims (each asserted below with counts).
  (1) [P] F1, subset sums.  For a class-c set B: ord sum_(a in B) phi_a = eps_c + w_c(B).  Proof: write a - min B in binary, so the sum is
      sum_J c_J nu_J over the cube of bits (nu_J the additive Moebius coefficient); ord nu_J = sum_J f_b by DO and CT (Theorem 27.14, G3; M4 for
      affine and virtual directions); distinct J give distinct sums (the odd-led f is the only odd one).  Series, random subsets.
  (2) [P] F2, families.  ord F(N, c0, c1) = eps_c0 + eps_c1 + 2^(d+2) + w_c0(B0) + w_c1(B1): the pole form gives (subset sum) x (subset sum)
      x chord^4; the second-moment corrections sit >= 3*2^(min J) >= 6*2^d higher for every J of odd count, the pair near-square corrections and
      the cross terms higher (CT), and the minimal J pair is unique.  Series, every refined family of random tries.
  (3) [P] F3, digit lemma.  For a class-c set B with top split t: w(B) has its bits in [t, beta), so w(B) < 2^beta, and W_even >= 2^beta + w(B)
      (the points of B form the sumset B + {0, s}).  The odd-led direction enters w_c(B) only if t = m + 1 and the two halves at t have equal
      code weight omega (the cap term omega in E_L & E_R of the recursion); then w(B) = omega + 2^t, w_c(B) = omega + 2^(t+1) - 1 and
      w(B) + 2^t <= 2^beta.  Formula sweep.
  (4) [P] F4, the uniform bound m* - e_C <= W_even - 1.  Let F* be the least-energy refined family, with sides B0, B1 of classes c0, c1.
      (a) F* off x's path: no odd-led direction inside its sides, and value - e_C = w(B0) + w(B1) <= max_i (2^beta_i + w(B_i)) - 1.
      (b) F* on x's path, at most one side odd-led-used: the used side has w_c <= 2^beta - 1; the same bound.
      (c) both used: the far side (x-depth = kappa, top at kappa + 1) and the near side (m = t - 1).  If beta_far <= beta_near the cap (the
          refined family at the far side's top, value 2 eps + 2^(kappa+3) + 2 omega) is <= e_C + 2^beta_far + w_far - 1; otherwise the face is.
      This is Theorem 27.14's case proof with sum D -> w(B) and sum_(l>t) 2^l -> omega.  Formula level, seeded sample.
  (5) [T] F5.  If m* is attained an odd number of times, ord sigma_5 = m* (this uses G2 for general tries, [T] here), and the split part
      sigma_5 - (closed families) lies above m*.  Series.
  (6) [T] / [P] F6.  [T] An even tie at m* is a nested pair (an outer node at level kappa and a node inside one of its sides), x above both, and
      the inner family carries the near side's class (case S): a near-twin.  [P] In case S the far side's cherries have beta >= kappa + 2
      (beta = kappa + 1 makes the far side one cherry and forces bit kappa+1 into w(B_near); then the tie equation fails outright when the
      inner family has one class, and otherwise contradicts the minimality of the face between the far side and the inner family's other
      class), and bit kappa+1 of w(B_far) + w(B_near) is even (the tie mod 2^(kappa+2)).
      So the terms of order 2^(kappa+1) - 1 in theta log(F_out/F_in) are: the moved cherry's own chord, once; no partner term (the cherry steps
      agree mod 2^(kappa+2)); an even number of direction units: ord theta log(F_out/F_in) = 2^(kappa+1) - 1 exactly [P given case S and CT+].
      [P] If F* is the outer family the slack against max(2^beta + w) - 1 is >= 2^(kappa+1) - 1; if it is the inner one, >= 2^(kappa+2) - 1;
      if F* lies outside the pair, (4) gives a family R <= e_C + W_even - 1, which bounds the resolved minimum unless R is a member of the pair
      (a cap; [T] only).
      Series on small ties: certificate 2^(kappa+1) - 1, depth = g_kappa (2^kappa, or 2^(kappa+1) - 1 with x at depth kappa - 1),
      ord sigma_5 = m* + depth when the pair resolves below every other family, and the law; formula level: L + 2^(kappa+1) - 1 - e_C <= W_even - 1.
  (8) [P] / [T] F7, shape of even ties.  Write a(S) = min_c (eps_c + w_c(class-c positions of S)) for a node side S; the least family at a
      node N of level d is 2^(d+2) + a(S_0) + a(S_1).  [P] Class separation: on one side the masses of different classes differ (an x-free
      side has one m, and eps + w_c lies in [2^beta + 2^(m+1), 2^(beta+1) + 2^(m+1)); on x's side the lowest bit of eps + w_c is m + 1, or
      the mass is odd at a cascade), so the least family at a node is unique: no two tied families share a node.  [P] Mass recursion: at a
      split, a(U) <= a(U') + f_l if the least class of the half U' has equal weight in the other half, and a(U) <= a(U') otherwise.
      [P] Descent: if x lies above N and N' sits inside the side S, a(S) <= V(N')/2 - 2^(d+1) (sum the f_l = 2^l over the path levels);
      so a disjoint tie with x above the meeting node N forces V(N) <= m*, a third tied family.  [T] Every even tie is nested, with x above
      the outer node, and case S.
  (9) [P] F8, the exact depth.  Two-term identity (pole form, from the product law y_P y_Q = y(R)^2 + D_(P-Q)^2/T, R = parent(P+Q)):
          y(P)(y(P) + y(X))^2 + y(Q)(y(Q) + y(X))^2 = c [(c + y(R) + y(X))^2 + D_(P-Q)^2 / T],   c = y(P) + y(Q) = D_(P-Q) y(R).
      With v2(P - Q) = l and v2(Q - X) = mu < l, E = that sum / (y(Q)(y(Q) + y(X))^2) has even part of order exactly 2^l when mu <= l - 2,
      and when mu = l - 1 even part >= 2^(l+1) and odd part exactly 2^(l+1) - 1.  For a near-twin pair (case S) the moved cherry's factor in
      R = F_out/F_in is (u/v)((u+w)/(v+w))^2, u, v its parent points before and after, w = y(x); every other factor deviates only from order
      2^(kappa+1) on, because [P] at a 2-way tie bit kappa+1 is absent from both outer weights (if both carried it, the two families at the
      sides' tops would average to F_out and tie it).  So depth = ord(R - 1) = g_kappa exactly (given case S).
 (10) [T] / [P] F9, second rounds.  [T] When the resolved pair meets another family, that family's node contains the old outer node and x
      lies above it: another nested near-twin at a smaller level kappa'.  The meeting levels strictly decrease, the depths add, and only
      the level m + 1 can be odd-led, so [P] the total depth is sum_j g_(kappa_j) <= 2^(kappa_1+1) - 1 (a binary word), within the slack
      of (6).  Series: ord sigma_5 = L + sum g on two-round chains.
 (11) [P] F10, the shape theorem.  Group the cherries by x-depth m into slots T_m (the subtrees hanging off x's path); alpha_m = least
      weighted mass of T_m, h_m = least family inside T_m, P_m = least family at x's branch node of level m = 2^(m+2) + alpha_m + mu
      (mu = least alpha of the slots below).  Lemmas: (i) class range eps_c + w_c in [2^beta + 2^(m+1), 2^(beta+1) + 2^(m+1)); (ii) an in-slot
      family is 0 mod 2^(m+2); (iii) h_m >= 2 alpha_m + 2, with equality reached at the slot's top when alpha_m uses the cascade
      (h_m <= 2 alpha_m + 2); (iv) signatures of P_m: v2 = m + 1 without cascades (unless T_m is one cherry at beta = m + 1), odd with one,
      = 2^(m+1) - 2 mod 2^(m+2) with two; (v) a path family with two cascades exceeds min(h_m, h_l) <= alpha_m + alpha_l + 2, so it is never
      least.  Then every two-way tie at m* is nested with x above the outer node: path-path ties die by the 2-adic signatures (the lower
      node's residue is 2^(m+1) - 1 against -1, and a one-cherry exception would need mu <= 0); path-slot ties by the signatures or by
      P_k < m*; slot-slot ties by P_j <= m* - 1 unless the upper slot's top family carries an odd number of digits 2^(m+2), which equal halves
      of one class cannot.
 (12) [P] F11, case S.  By (i) a class's masses fill [2^beta + 2^(m+1), 2^(beta+1) + 2^(m+1)), so in an x-free subtree the least class is
      the least class of the lighter half (a tie step stays in that range).  At a nested tie with x above, the descent makes the inner node
      lie on the light path of the near side, so the near side's least class is the least class of a side of the inner node.
 (13) [P] / [T] F12, rounds.  If the resolved pair (value L + g_kappa) is no larger than every other family, its partner at L + g_kappa is
      [P] not a path family above N1 with x below (2-adic residues and the size of a one-cherry slot), and [P] not a path family beside N1
      (else the path family at N1's own slot is < L + g_kappa); [T] it sits above N1 with x above.  [T] Families strictly between L and
      L + g_kappa sit at nodes above N1 (and then the least one decides).
  (14) [P] / [T] F13, later rounds: a tournament on x's path.  The resolution process: the items are refined families and groups; take
      the least value; an odd count ends it (ord sigma_5 = that value); a two-way tie (nested, x above the outer node) becomes one group
      at the outer node, of value + g_lambda.  Fix the slot T_m of a first tie (value L, outer node O_1 at level kappa_1) and let
      Q_0 = O_1 c Q_1 c ... be the branch nodes above O_1 (x above them), V_i their least family values.  Given two-way ties that stay
      inside one slot, and the depths of (16):
      [P] Signatures: a family at a node of level lambda is = 2^(m+2) mod 2^(lambda+1); a group sitting at Q (level lambda) is
      = 2^(m+2) + g_lambda, one extra digit at the virtual level lambda.  So in a tie of items at Q c Q' the item at Q' is a fresh least
      family (a group there carries the digit lambda', an item at Q is = 2^(m+2) mod 2^(lambda'+1)), and two items at one node never tie:
      every group climbs the path with strictly decreasing levels, and (binary word, only m + 1 odd-led) it never exceeds the value where
      it formed + 2^(lambda+1) - 1, lambda its first level.  The final value is <= L + 2^(kappa_1+1) - 1.
      [P] Dead families never reach the minimum: inside O_1 (= L mod 2^(kappa_1+1), so >= L + 2^(kappa_1+1)); second families at Q_i
      (>= V_i + 2^(lambda_i+1)); off the path below Q_i (descent: V >= 2 V_i - L >= V_i + 2^(lambda_i+1)); a path node that a group
      skipped (>= the tie value + 2^(its level + 1)).  Each lies above the window of the item that carries Q_i's family.  So every
      later tie is an item at some Q_i plus the fresh least family of some Q_j, j > i.
      [T] Case B: a later tie need not contain the last group; two fresh path families can tie strictly between L and L + g_kappa_1
      (CB27).  [X] The parenthesis "(and then the least one decides)" of (13), and the reading of (10) as one chain: the rounds form a
      tournament on the path, and each group is a carry chain.
      [P] Law reduction: F* off x's path at a node of level lambda has slack >= 2^(lambda+1) - 1 (W_even - 1 - w_0 - w_1 >= 2^beta_0 - 1 - w_1
      with beta_0 >= beta_1, w_1 <= 2^beta_1 - 2^(lambda+1)), and a group grows by <= 2^(lambda+1) - 1 after absorbing it.  So
      ord sigma_5 <= e_C + W_even - 1 whenever the process ends odd, given (16) and no tie across slots ([T]); an F* on x's path is a path
      family and is never absorbed; an absorbed cap of F4(c) stays [T].
  (15) [P] / [T] F14, the virtual configuration.  [P] For P - Q = 2^l odd and Q - X = 2^mu odd with mu <= l - 2: R = parent(P + Q) =
      Q + 2^(l-1) odd (the 2-adic midpoint), v2(R - X) = mu, and u(u+w)^2 + v(v+w)^2 = D_(P-Q) y(R)(y(R)+w)^2 (1 + delta) with
      ord delta = 2^(l+1) - 1 - 2^(mu+1) >= 2^l (the two-term identity; D^2/T beats c^2); D_n = T^(2^l)(1 + O(T^(2^(l+1)))) for v2 n = l.
      With F8's factorization ([P] given case S) this gives G = T^(2^kappa) F' (1 + O(T^(2^kappa))), F' the tied family with the moved
      cherry moved to the midpoint R at the same x-depth.  So K' = K with that cherry relocated, times one chord direction at level kappa.
      K' is not a configuration of cherries, but what the shape theorem uses is inherited: the side masses (class range) are
      unchanged, the descent from O_1 holds with V(O_1) = V'(O_1) - g, and the signature gains the one digit g_kappa of (14).
      [P] For v2(a - b) = v >= 1, y(a)/y(b) - 1 has even part of order 2^v and odd part of order 2^(v+1) - 1.  [T] A group at level lambda
      is T^(2^lambda) F_outer (1 + Psi): the odd part of Psi has order 2^lambda - 1, the even part 2^(lambda-1) when m <= lambda - 3 and more
      when m = lambda - 2 (the pole factor's square cancels it): one point moved by 2^(lambda-1).
  (16) [T] F15, later depths.  Every merge (a fresh pair, or a group with a fresh family) has depth g_lambda, certificate
      ord theta log(F_outer/inner) = 2^(lambda+1) - 1 exactly, and even part 2^lambda below the midpoint; ord sigma_5 = the process's final
      value.  The relocation keeps consecutive levels exact: when the group sits one level below (lambda + 1), theta log(F_outer/F_prev)
      has no term at 2^(lambda+1) - 1 (the new moved chord cancels the old direction unit) and Psi supplies it (odd 2^(lambda+1) - 1, even
      2^lambda); two or more levels apart, the moved chord alone gives it.  No tie across slots was seen.
      [X] (6)'s "an even tie at m* is a nested pair": a perfect sub-cube with consecutive directions inside the inner side gives 4- and
      8-way ties (MW17; the twins of o026qk).  [T] Split into nested pairs, deepest outer first, they resolve as above (series agrees).
  (17) [P] F16, group-merge depths: the factor bookkeeping of F8 on K'.  Phi(C) = y(C)(y(C) + y(x))^2.
      Factor lemma [P]: a refined family at a node of level d with x above and cherry levels >= d + 2 is
      F = T^k Phi(C_0) Phi(C_1) (y(P_0) + y(P_1))^4 (1 + O(T^(2^(d+1)))), C_i the centre of side i's least cube J_i* (the iterated 2-adic
      midpoint of the parent points p + s/2), P_i the parent points of the sides' base cherries.  Proof: phi = V(x, p, p+s) =
      D_s [Phi(P) + D_s y(x) y(P)^2 + D_s^2 y(P)/T] (chord and product laws); over a cube sum y = prod D_delta y(C) exactly (iterated chord
      law) and sum y^3 = prod D_delta [y(C)^3 + (rho - 1) y(-3C-1)/T] (y_a^3 = (y_(-3a-1) + y_a)/T, rho - 1 = O(T^(2^(l_min+1)))); the other
      cubes sit >= 2^(d+1) higher (weights are distinct multiples of 2^(d+1)); the four chords are (y(P_a) + y(P_b))^4 up to 2^(d+2), and
      their differences over a cube cost >= 3 2^l (Leibniz); affine steps move a parent point by a multiple of 2^beta.
      Relocation lemma [P]: for v2(a - b) = v, y(a)/y(b) - 1 = D_(a-b) y(parent(a+b))/y(b) has odd part of order 2^(v+1) - 1, and even part
      of order 2^v when v >= 1 (induction on v: D_(2^v n) = D_n^(2^v) has only even powers, lowest T^(2^v), and v2(parent(a+b) - b) = v - 1).
      Beta lemma [P]: if an item I at a node of level iota inside the near side of a fresh family F (level lambda) has F's value, F's
      cherries have beta >= lambda + 2 (a far cherry with beta = lambda + 1 is alone, and descent then needs a mass <= 2^(m+1)).
      Centres [P]: mod 2^(lambda+1) a side's centre is its prefix + 2^lambda [lambda+1 in J*]; I's centres agree with the inner prefix,
      except a group's relocated point R = P + 2^(iota-1) odd, which adds 2^lambda when iota = lambda + 1; and the tie mod 2^(lambda+2) gives
      bit_(lambda+1)(w_far) + bit_(lambda+1)(w_near) = [I is a group at level lambda + 1].  So the two centre pairs differ by exactly one point
      moved by 2^lambda, and F/I = M(C_F, C_I) (1 + O(T^(2^(lambda+1)))): congruent centres, the chords (parents 2^(lambda-1) apart, fourth
      power) and the pure D factors deviate from 2^(lambda+1) on.  Hence [P] every merge has depth g_lambda (F8's identity), certificate
      2^(lambda+1) - 1 exactly, and the new group is T^(2^lambda) F Phi(R')/Phi(C_F) (1 + O(T^(2^lambda))), R' = parent(C_F + C_I) (the
      virtual-cherry identity): the form the next merge needs.  This makes (16) [P], and (6), (9) no longer need case S (no class matching
      is used: only residues of centres).
  (18) [P] F17, no tie across slots.  Let a0_s be the lighter half's mass at slot T_s's top and c_s its cascade flag.  [P] h_s >=
      2 a0_s + 2^(s+3) (descent inside the halves) and alpha_s <= a0_s + c_s (2^(s+2) - 1).  [P] A cascaded slot is inert: its least value
      2 alpha_s + 2 is attained by a full binary tree of equal halves, 2^(r+1) - 1 families, an odd number.  For an item of T_k at the minimum v:
      against T_k' (k < k'), P_k >= v >= max(h_k, h_k') and P_k <= (h_k + h_k')/2 - 2^(k'+2) + c_k (2^(k+2) - 1) + c_k' (2^(k'+2) - 1) force
      c_k = c_k' = 1, both slots are inert, and their minima are = 2^(k+2) and = 0 mod 2^(k+3); against P_l with l > k, P_k <= P_l - 2^(l+1)
      + c_k (2^(k+2) - 1) < v; against P_l with l <= k, the signatures of (11) differ mod 2^(l+2) from every item of T_k (even items = 0 mod
      2^(k+2), a top group = -1), a two-cascade P_0 exceeds min(h_0, h_l') of two inert slots, and the one-cherry exception fails by size;
      path against path is (11); a second family at a node lies above its least family.  So every tie lies inside one slot, the
      hypothesis of (14).
  (19) [P] F18, multi-way ties.  In an even tie the tied nodes are closed under meets (descent: the meet's family is <= the average),
      and a group is never an outer item ((14) signatures).  A meet-closed set always contains a nested pair until it is empty, so the
      deepest-first split never gets stuck, and every pair is a merge of (17), which uses only the pair's equality.  So multi-way ties
      reduce to two-way merges.  In MW17 the twin diagonals (5,14), (5,30) sum to 1192, the deeper diagonal of the merged tree (o026qk E1),
      leaving the two-way pair (2,2), (4,14): the canonical merge.  Deepest first pairs differently; both reach 1167 = ord sigma_5.
  (20) [P] F19, the cap of F4(c) is never absorbed.  F* has the least energy, and x + K + (F*'s near cherry) has energy eps_K + eps_near +
      2^(kappa+2) for every cherry K of the far slot T_kappa, so F*'s far class has the least beta there, hence the least mass (class
      range); F*'s far side is all of that class in T_kappa and uses the odd-led direction, so alpha_kappa is odd: T_kappa is cascaded,
      hence inert ((18)), and the cap is its minimum 2 alpha_kappa + 2.  So the cap stays an item, the process ends at or below it, and
      the rescue of F4(c) holds after any number of rounds.
  (21) [P] / [T] F20, split committees at a tie.  [X] The hope that the G2 digit bound beats m* by more than 2^(kappa_1+1) - 1: in SP17
      the split families on three cherries of the inner node have digit bound 108 <= 111, the final value (m* = 104, kappa_1 = 2).
      [P] Theorem 24.2 per type, with its matching (each half-open point gives up one chord at it, and a chord between the two
      half-open points pays only once) gives those types 120, 112, 120 > 111; the exact order is 136.  [P] A split family touching no
      absorbed family's cherry sits above the final value: the digit lemma's comparison family through its cherries is live, so it
      is >= the final value.  [T] Touching the tie: outside the inner node N2 the digit bound alone exceeds the final value, inside N2
      the larger of the digit bound and the matched type floor does (and the whole split part does, (16)).
  (22) [T] F21, what the proved law gives for lemma (S).  Level n: points in [0, n/4), ticks = 4 T-units.  Exhaustive over 2-adic tree
      shapes (a dynamic programme over the trie for e_min, e_C and W_even, checked against brute force): the maximum of
      (e_C - e_min) + W_even - 1 is 23 T = 92 ticks = 2n - 36 at n = 64 (230 shapes) and 55 T = 220 ticks = 2n - 36 at n = 128 (26,795
      shapes), with max(e_C - e_min) = n/4 - 6 T-units; at n = 256 with N <= 21 (6.76 million shapes, scratch) it is 117 T = 468 ticks.
      The same as the e~ table: e~ = e_C on every shape checked (all of level 64, a sample of level 128).
Named sets (asserted; cherries as (base, partner)):
  NT9 = {1,11,33,38,43,49,51,81,83}, x = 38, cherries (1,33), (11,43), (49,81), (51,83), one class (5, 0): a nested near-twin at nine points
        (the outer node at kappa = 1 and the node at level 3 inside it), x at depth 0 = kappa - 1: m* = 100, ord sigma_5 = 103 = m* + 3,
        e_C = 76, W_even = 48.
  RES13 = {2,3,4,7,8,9,11,14,15,16,26,28,38}, x = 9, cherries (2,26), (3,11), (4,28), (7,15), (8,16), (14,38): F* is the root face, both sides
        odd-led-used, value 40 > e_C + W_even - 1 = 39; the least families (three, at levels 1 and 2) rescue it: e_C = 26, W_even = 14, m* = 36,
        ord sigma_5 = 36.
  LS9 = {0,5,9,10,17,18,29,30,38}, x = 0, cherries (5,29), (9,17), (10,18), (30,38): the least slack (2) of the sweep: e_C = 26, W_even = 13,
        m* = 36, ord sigma_5 = 36.
  R17 = {0,1,7,9,33,39,71,73,103,129,135,137,161,167,199,201,231}, x = 0: a two-round chain, kappa = 3 then 1: m* = 388,
        ord sigma_5 = 399 = 388 + 8 + 3, e_C = 268, W_even = 224.
  CB27 = {0,1,3,5,13,17,21,29,37,45,53,61,65,67,129,193,259,261,269,273,277,285,293,301,309,317,323}, x = 0, cherries (1,129), (65,193)
        of class (7, 0) and (17,273), (3,259), (67,323), 5 + {8,16,32} (partner + 256) of class (8, 0): Case B.  The first pair (4,1), (6,1)
        ties at m* = 516 and alone resolves at 532 = 516 + g_4; the fresh pair (2,1), (1,1) ties at 524 and resolves at 527 = 524 + g_1 =
        ord sigma_5; e_C = 396, W_even = 320.
  MW17 = {0,2,14,18,30,46,62,66,146,514,526,530,542,558,574,578,658}, x = 0, eight cherries of class (9, 1): a four-way tie at m* = 1160,
        the face (2,2) and the three families inside the perfect sub-cube 14 + {16, 32}; split into nested pairs (deepest first) it
        resolves at 1167 = m* + g_2 = ord sigma_5; e_C = 1048, W_even = 640.
  SP17 = {0,2,8,10,14,18,22,24,26,30,50,86,98,152,392,398,414}, x = 0: the tie (2,2), (3,2) at m* = 104 resolves at 111 = ord sigma_5; the
        three split families on (2,98), (10,26), (18,50) have digit bound 108, matched type floors 120, 112, 120, exact order 136;
        e_C = 88, W_even = 146.
Counts for (20)-(22) (seeds 20261027-20261029): 20,000 tries for F4(c) (119 caps, all in inert slots); 120 tie configurations
(720 split families touching no absorbed cherry, 3,246 touching the tie outside N2, 93 inside N2 of which 6 need the matched floor);
lemma (S): 230 + 26,795 shapes, 246 brute-force checks of the dynamic programme and of e~ = e_C.
Counts for (17)-(19) (seeds 20261023-20261026): 45 families for the factor lemma and 40 relocation pairs (series); 6,000 process runs
(2,028 merges: beta lemma, parity); 16 series configurations (32 merges, 16 with a group, 7 one level down; 26 group forms); 8,000 runs
for slots (10,539 slot bounds, 1,180 inert cascaded slots, 2,821 path comparisons, 2,116 one-slot merges); 30,000 runs for multi-way ties
(16 met, 8 by series).
Counts for (14)-(16) (seeds 20261020-20261022): 16,000 process runs (random, slot, chain and window generators; 4 stop at a multi-way
tie), 4,165 two-way merges (561 group + fresh family, 8 Case B), 1,073 dead-node checks, 10,992 F* slacks (2,269 F* absorbed); 60
virtual-cherry cases; 30 series configurations (61 merges, 31 with a group, 18 at consecutive levels), 55 relocation factors.
Counts for (11)-(13) (seeds 20261018, 20261019): 16,000 tries (random and x-path slot generators): 71,214 class-range checks, 82,878 in-slot
residues, 26,493 slot bounds (4,641 with a used cascade), 247 two-cascade path families, 22,120 path signatures, 55,279 least-class
inheritances, 21 two-way ties (nested, x above, case S); 16,000 tries for rounds: 17 second-round partners, 5 intermediate families.
Counts for (8)-(10) (seeds 20261014-20261017): F7 20,000 tries (260,884 side-class checks, 72,275 descent pairs, 22 ties); F8 60 identity
cases (42 below, 18 at the midpoint) and 24 series near-twins (16 at the midpoint); F9 20,000 targeted tries, 7,765 chains (45 with two
rounds), 4 by series.
Counts (seeds 20261012 and 20261013): F1 122 series subset sums (38 using the odd-led direction); F2 80 random tries, 792 refined families by
series (F* odd-led-used on 0/1/2 sides: 44/34/2); F3 4,000 tries (6,824 class sets, 2,318 using the odd-led direction); F4 20,000 tries
(F* off x's path 4,552; on it with <= 1 side used 15,276, one used 3,576; both used 245: cap 196, face 49; F* alone over the bound 10;
least slack 2); F5 80 series; F6 40,000 tries with 38 even ties, all nested 2-way with x above, 10 by series (1 second round); 7 named sets.
Runtime: about 180 seconds.  The prize is not proved.
"""
import itertools
import random
import time
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qk_even_ties as K
from o026qk_even_ties import mul, inv, y, v2, theta, V, tor, ordp, tlog, sigma5, W_even, energy

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

# ---------------- code weights ----------------
def wf(B, m=None):
    """weighted code weight (f_(m+1) = 2^(m+2) - 1); m = None gives the plain code weight"""
    c = min(B); P = 0
    for a in B:
        d = a - c; poly = 1; b = 0
        while d:
            if d & 1:
                f = ((1 << (b + 1)) - 1) if (m is not None and b == m + 1) else (1 << b)
                poly ^= poly << f
            d >>= 1; b += 1
        P ^= poly
    return v2(P) if P else None
def cw(B): return wf(B, None)
def top(B): return min(v2(a - b) for a, b in itertools.combinations(B, 2)) if len(B) > 1 else None

# ---------------- tries ----------------
def make(rnd, k, M, xtra=2):
    while True:
        bases = rnd.sample(range(1 << M), k + 1); x = bases.pop(); ch = []
        for a in bases:
            mx = max(v2(a - z) for z in bases + [x] if z != a)
            beta = mx + 1 + rnd.randrange(xtra + 1); ch.append((a, a + (1 << beta) * rnd.choice([1, 1, 3]), beta))
        pts = [p for c in ch for p in c[:2]] + [x]
        if len(set(pts)) < len(pts): continue
        if all(not any(v2(p - a) >= v2(a2 - a) for p in pts if p not in (a, a2)) for a, a2, _ in ch): return ch, x, sorted(pts)

def cherries_of(J, x):
    ch = []
    for p in J:
        if p == x: continue
        q = max((z for z in J if z != p), key=lambda z: v2(z - p))
        if p < q and max(v2(z - q) for z in J if z != q) == v2(p - q) and \
           all(v2(z - p) < v2(q - p) for z in J if z not in (p, q)): ch.append((p, q, v2(q - p)))
    assert 2 * len(ch) + 1 == len(J), "every point but x lies in a cherry"
    return ch

def families(ch, x):
    fam = collections.defaultdict(list); cls = {a: (beta, v2(x - a)) for a, a2, beta in ch}
    for (a, a2, ba), (b, b2, bb) in itertools.combinations(ch, 2):
        d = v2(a - b); pre = a % (1 << d)
        (p0, q0), (p1, q1) = ((a, a2), (b, b2)) if not (a >> d) & 1 else ((b, b2), (a, a2))
        fam[(d, pre, cls[p0], cls[p1])].append((x, p0, q0, p1, q1))
    form = {}; sides = {}
    for key, comms in fam.items():
        d, pre, c0, c1 = key
        B0 = sorted({c[1] for c in comms}); B1 = sorted({c[3] for c in comms}); sides[key] = (B0, B1)
        eps = lambda c: (1 << c[0]) + (1 << (c[1] + 1))
        form[key] = eps(c0) + eps(c1) + (1 << (d + 2)) + wf(B0, c0[1]) + wf(B1, c1[1])
    E = {key: energy(comms[0]) for key, comms in fam.items()}
    for key, comms in fam.items(): assert all(energy(c) == E[key] for c in comms), "one energy per refined family"
    return fam, form, sides, E

def fam_series(fam):
    S = {}
    for key, comms in fam.items():
        s = 0
        for c in comms: s ^= V(c)
        S[key] = s
    return S

def on_xpath(key, x): return (x % (1 << key[0])) == key[1]
def anc(k1, k2):
    (d1, p1), (d2, p2) = k1[:2], k2[:2]
    if d1 == d2: return 'same node' if p1 == p2 else 'disjoint'
    if d1 > d2: (d1, p1), (d2, p2) = (d2, p2), (d1, p1)
    return 'nested' if p2 % (1 << d1) == p1 else 'disjoint'

# ---------------- (1) F1 ----------------
def part_F1(rnd, n):
    done = 0
    while done < n:
        ch, x, J = make(rnd, rnd.randrange(4, 12), rnd.choice([5, 6, 7]), xtra=rnd.choice([0, 1]))
        byc = collections.defaultdict(list)
        for a, a2, beta in ch: byc[(beta, v2(x - a))].append((a, a2))
        for c, L in byc.items():
            if len(L) < 2: continue
            for r_ in range(2, min(len(L), 6) + 1):
                sub = rnd.sample(L, r_); B = sorted(a for a, _ in sub)
                s = 0
                for a, a2 in sub: s ^= V((x, a, a2))
                eps = (1 << c[0]) + (1 << (c[1] + 1)); w_ = wf(B, c[1])
                check("(1) F1: ord sum phi_a = eps_c + w_c(B) (series)", tor(s) == eps + w_, (B, c, tor(s), eps, w_))
                if w_ != cw(B): COUNT["(1) F1: of which the odd-led direction is used"] += 1
                done += 1

# ---------------- (2), (5) F2, F5 series ----------------
def part_F2_F5(rnd, n, bias):
    done = 0
    while done < n:
        ch, x, J = make(rnd, rnd.randrange(3, 10), rnd.choice([4, 5, 6]), xtra=rnd.choice([0, 1]))
        if len(J) > 21: continue
        fam, form, sides, E = families(ch, x)
        if max(form.values()) > 1100: continue
        eC = min(E.values()); Fs = [kk for kk, e in E.items() if e == eC][0]
        used = sum(wf(B, c[1]) != cw(B) for B, c in zip(sides[Fs], Fs[2:]))
        if bias and used == 0 and rnd.random() < 0.7: continue
        done += 1
        S = fam_series(fam); closed = 0
        for key, s in S.items():
            closed ^= s
            check("(2) F2: refined family order = eps_c0 + eps_c1 + 2^(d+2) + w_c0(B0) + w_c1(B1) (series)", tor(s) == form[key], (J, x, key))
        lo = min(form.values()); cnt = sum(1 for v in form.values() if v == lo)
        s5 = sigma5(J); split = s5 ^ closed
        check("(5) [T] F5: the split part lies above m*", split == 0 or tor(split) > lo)
        if cnt % 2: check("(5) [T] F5: ord sigma_5 = m* when the minimum count is odd", tor(s5) == lo)
        check("(4) m* - e_C <= W_even - 1 (series sample)", lo - eC <= W_even(J) - 1)
        COUNT["(2) F2: configurations with F* odd-led-used on %d side(s)" % used] += 1

# ---------------- (3) F3 ----------------
def part_F3(rnd, n):
    for it in range(n):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        byc = collections.defaultdict(list)
        for a, a2, beta in ch: byc[(beta, v2(x - a))].append((a, a2))
        for c, L in byc.items():
            if len(L) < 2: continue
            B = sorted(a for a, _ in L); beta, m = c; t = top(B); w_ = cw(B); wc = wf(B, m)
            check("(3) F3: w(B) has its bits in [t, beta)", w_ >> t << t == w_ and w_ < (1 << beta))
            pts = [p for pr in L for p in pr]
            check("(3) F3: W_even(points of B) >= 2^beta + w(B)", W_even(sorted(pts)) >= (1 << beta) + w_)
            if wc != w_:
                h0 = [a for a in B if not (a >> t) & 1]; h1 = [a for a in B if (a >> t) & 1]
                om = cw(h0)
                check("(3) F3: used => t = m + 1 and the halves have equal weight omega", t == m + 1 and om == cw(h1))
                check("(3) F3: used => w = omega + 2^t, w_c = omega + 2^(t+1) - 1, w + 2^t <= 2^beta",
                      w_ == om + (1 << t) and wc == om + (1 << (t + 1)) - 1 and w_ + (1 << t) <= (1 << beta))

# ---------------- (4) F4 ----------------
def part_F4(rnd, n):
    least = 10 ** 9
    for it in range(n):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        eC = min(E.values()); we = W_even(J); lo = min(form.values())
        check("(4) F4: m* - e_C <= W_even - 1", lo - eC <= we - 1, (J, x)); least = min(least, we - 1 - (lo - eC))
        for key in [kk for kk, e in E.items() if e == eC]:
            d, pre, c0, c1 = key; B0, B1 = sides[key]; val = form[key] - eC
            sd = [dict(B=B, c=c, w=cw(B), used=wf(B, c[1]) != cw(B), cap=(1 << c[0]) + cw(B)) for B, c in ((B0, c0), (B1, c1))]
            mx = max(s_['cap'] for s_ in sd); nu = sum(s_['used'] for s_ in sd)
            if not on_xpath(key, x):
                check("(4) F4(a): F* off x's path has no odd-led side", nu == 0)
                check("(4) F4(a): value - e_C <= max(2^beta + w) - 1", val <= mx - 1)
            elif nu <= 1:
                check("(4) F4(b): F* on x's path, <= 1 side used: value - e_C <= max(2^beta + w) - 1", val <= mx - 1)
                COUNT["(4) F4(b): of which one side used"] += nu
            else:
                far = [s_ for s_ in sd if s_['c'][1] == d][0]; near = [s_ for s_ in sd if s_['c'][1] != d][0]
                tf = top(far['B'])
                check("(4) F4(c): both used => far top = kappa + 1, near m = t - 1", tf == d + 1 and near['c'][1] == top(near['B']) - 1)
                if val > we - 1: COUNT["(4) F4(c): F* alone exceeds e_C + W_even - 1 (rescued)"] += 1
                if far['c'][0] <= near['c'][0]:
                    capk = [kk for kk in fam if kk[0] == tf and kk[2] == far['c'] and kk[3] == far['c'] and far['B'][0] % (1 << tf) == kk[1]]
                    check("(4) F4(c): beta_far <= beta_near: cap - e_C <= 2^beta_far + w_far - 1", len(capk) == 1 and form[capk[0]] - eC <= far['cap'] - 1)
                else:
                    check("(4) F4(c): beta_far > beta_near: face - e_C <= 2^beta_far + w_far - 1", val <= far['cap'] - 1)
    COUNT["(4) F4: least slack of the sweep (value)"] = least

# ---------------- (6) F6 ----------------
def part_F6(rnd, n_formula, n_series):
    series_done = 0
    for it in range(n_formula):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        lo = min(form.values()); tied = sorted(kk for kk, v in form.items() if v == lo)
        if len(tied) % 2: continue
        check("(6) [T] F6: an even tie at m* has two members, nested, x above both",
              len(tied) == 2 and anc(*tied) == 'nested' and not any(on_xpath(kk, x) for kk in tied), (J, x, tied))
        kap0 = min(kk[0] for kk in tied); outer = [kk for kk in tied if kk[0] == kap0][0]; m = v2(x - outer[1])
        g = ((1 << (kap0 + 1)) - 1) if m == kap0 - 1 else (1 << kap0)
        eC = min(E.values()); we = W_even(J)
        check("(6) [T] F6: L + 2^(kappa+1) - 1 - e_C <= W_even - 1 (formula level)", lo + (1 << (kap0 + 1)) - 1 - eC <= we - 1)
        inn = [kk for kk in tied if kk != outer][0]; side = (inn[1] >> kap0) & 1
        cfar, cnear = (outer[2], outer[3]) if side == 1 else (outer[3], outer[2])
        Bfar, Bnear = (sides[outer][0], sides[outer][1]) if side == 1 else (sides[outer][1], sides[outer][0])
        check("(6) [T] F6: case S (the inner family carries the near side's class)", cnear in inn[2:])
        check("(6) [P] F6, case S: beta_far >= kappa + 2", cfar[0] >= kap0 + 2)
        check("(6) [P] F6: bit kappa+1 of w(B_far) + w(B_near) is even (the tie equation mod 2^(kappa+2))",
              ((cw(Bfar) >> (kap0 + 1)) + (cw(Bnear) >> (kap0 + 1))) % 2 == 0)
        if outer in [kk for kk, e in E.items() if e == eC]:
            check("(6) [P] F6, F* = outer family: slack >= 2^(kappa+1) - 1 against max(2^beta + w) - 1",
                  lo - eC + (1 << (kap0 + 1)) - 1 <= max((1 << cfar[0]) + cw(Bfar), (1 << cnear[0]) + cw(Bnear)) - 1)
        if series_done < n_series and len(J) <= 23 and lo < 1000:
            series_done += 1
            S = fam_series({kk: fam[kk] for kk in tied}); F1, F2 = S[tied[0]], S[tied[1]]
            dep = tor(F1 ^ F2) - lo
            check("(6) [T] F6: ord theta log(F_out/F_in) = 2^(kappa+1) - 1 (series)", tor(tlog(F1) ^ tlog(F2)) == (1 << (kap0 + 1)) - 1)
            check("(6) [T] F6: depth = g_kappa (series)", dep == g, (J, x, dep, g))
            o5 = tor(sigma5(J)); V2 = min(v for kk, v in form.items() if kk not in tied)
            check("(6) [T] F6: the law ord sigma_5 - e_C <= W_even - 1", o5 - eC <= we - 1)
            if lo + dep < V2: check("(6) [T] F6: ord sigma_5 = m* + depth (pair resolved below every other family)", o5 == lo + dep)
            else: COUNT["(6) [T] F6: second round (the resolved pair meets another family)"] += 1
            COUNT["(6) F6: series ties with x at depth kappa - 1"] += (m == kap0 - 1)

# ---------------- (8) F7: shape of even ties ----------------
def side_masses(ch, x):
    """A(S, c) = eps_c + w_c(class-c positions of S) for every node side S = (d, pre, bit d)"""
    nodes = set()
    for (a, _, _), (b, _, _) in itertools.combinations(ch, 2):
        d = v2(a - b); nodes.add((d, a % (1 << d)))
    out = {}
    for (d, pre) in nodes:
        for s in (0, 1):
            cl = collections.defaultdict(list)
            for a, a2, beta in ch:
                if a % (1 << d) == pre and (a >> d) & 1 == s: cl[(beta, v2(x - a))].append(a)
            out[(d, pre, s)] = {c: (1 << c[0]) + (1 << (c[1] + 1)) + wf(sorted(B), c[1]) for c, B in cl.items()}
    return out

def part_F7(rnd, n):
    for it in range(n):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        sm = side_masses(ch, x)
        for key, A in sm.items():
            check("(8) F7: class separation (distinct classes on a side have distinct masses A)", len(set(A.values())) == len(A))
        Vn = {}
        for k_, v in form.items(): Vn[k_[:2]] = min(v, Vn.get(k_[:2], 10 ** 9))
        for nd, v in Vn.items():
            check("(8) F7: least family at a node = 2^(d+2) + a(S_0) + a(S_1)",
                  v == (1 << (nd[0] + 2)) + min(sm[nd + (0,)].values()) + min(sm[nd + (1,)].values()))
        for nd in Vn:
            d, pre = nd
            if (x % (1 << d)) == pre: continue               # x below N: the descent bound may pick up an odd-led extra
            for nd2, v2_ in Vn.items():
                if nd2[0] > d and nd2[1] % (1 << d) == pre:
                    s = (nd2[1] >> d) & 1; aS = min(sm[nd + (s,)].values())
                    check("(8) F7: descent, x above N: a(S) <= V(N')/2 - 2^(d+1) for N' inside the side S", 2 * aS <= v2_ - (1 << (d + 2)))
        lo = min(form.values()); tied = sorted(kk for kk, v in form.items() if v == lo)
        if len(tied) % 2: continue
        check("(8) [P] F7: no tie between two families at the same node", len({kk[:2] for kk in tied}) == len(tied))
        if len(tied) == 2:
            sh = anc(*tied); out = min(tied); lca_above = True
            if sh == 'disjoint':
                d0 = 0
                while tied[0][1] % (1 << (d0 + 1)) == tied[1][1] % (1 << (d0 + 1)) and d0 + 1 <= min(tied[0][0], tied[1][0]): d0 += 1
                check("(8) [P] F7: a disjoint tie needs x below the meeting node", (x % (1 << d0)) == tied[0][1] % (1 << d0))
            check("(8) [T] F7: the tie is nested, x above the outer node", sh == 'nested' and not on_xpath(out, x))
            inn = max(tied); kap0 = out[0]; side = (inn[1] >> kap0) & 1
            cnear = out[3] if side else out[2]; cfar = out[2] if side else out[3]
            Bfar, Bnear = (sides[out][0], sides[out][1]) if side == 1 else (sides[out][1], sides[out][0])
            check("(8) [T] F7: case S", cnear in inn[2:])
            check("(9) [P] F8: at a 2-way tie bit kappa+1 is absent from both outer weights (else three families tie)",
                  (cw(Bfar) >> (kap0 + 1)) & 1 == 0 and (cw(Bnear) >> (kap0 + 1)) & 1 == 0)

# ---------------- (9) F8: the exact depth g_kappa ----------------
H = K.H
ratio = K.ratio
def part_F8_identity(rnd, n):
    for _ in range(n):
        l = rnd.randrange(1, 6); mu = rnd.randrange(0, l)
        Q = rnd.randrange(0, 1 << 8); P = Q + (1 << l) * (2 * rnd.randrange(0, 8) + 1)
        X = Q + (1 << mu) * (2 * rnd.randrange(0, 16) + 1)
        u, v, w = y(P), y(Q), y(X); c = u ^ v
        Dn = H.D(P - Q); R = H.parent(P + Q)
        check("(9) F8: chord law c = y(P) + y(Q) = D_(P-Q) y(parent(P+Q))", H.same(c, mul(Dn, y(R))))
        lhs = mul(u, mul(u ^ w, u ^ w)) ^ mul(v, mul(v ^ w, v ^ w))
        sq = c ^ y(R) ^ w
        rhs = mul(c, mul(sq, sq) ^ H.divT(mul(Dn, Dn)))
        check("(9) F8: two-term identity y(P)(y(P)+y(X))^2 + y(Q)(y(Q)+y(X))^2 = c[(c + y(R) + y(X))^2 + D^2/T]", H.same(lhs, rhs))
        Ev = ratio(lhs, mul(v, mul(v ^ w, v ^ w)))
        ev, od = tor(Ev ^ theta(Ev)), tor(theta(Ev))
        if mu <= l - 2:
            check("(9) F8: x below the midpoint (mu <= l - 2): even part of E has order 2^l exactly", ev == (1 << l))
        else:
            check("(9) F8: x at the midpoint (mu = l - 1): even part of E >= 2^(l+1), odd part exactly 2^(l+1) - 1",
                  (ev is None or ev >= (1 << (l + 1))) and od == (1 << (l + 1)) - 1)

def part_F8_series(rnd, n):
    for it in range(n):
        cl, x, kap0, m, L, tied = K.near_twin(rnd, 'DF')
        S = K.fam_series(cl, x)
        Fin, Fout = S[tied[0]], S[tied[1]]                  # tied = [diag (inner), face (outer)]
        Rm1 = ratio(Fout, Fin) ^ 1
        ev, od = tor(Rm1 ^ theta(Rm1)), tor(theta(Rm1))
        check("(9) F8 (series): odd part of R - 1 has order 2^(kappa+1) - 1", od == (1 << (kap0 + 1)) - 1)
        if m <= kap0 - 2: check("(9) F8 (series): x not at the midpoint: even part of R - 1 has order 2^kappa", ev == (1 << kap0))
        else: check("(9) F8 (series): x at the midpoint: even part of R - 1 has order >= 2^(kappa+1)", ev is None or ev >= (1 << (kap0 + 1)))
        g = ((1 << (kap0 + 1)) - 1) if m == kap0 - 1 else (1 << kap0)
        check("(9) F8 (series): depth = min(even, odd) = g_kappa", tor(Fout ^ Fin) - L == g)
        COUNT["(9) F8 (series): of which x at the midpoint"] += (m == kap0 - 1)

# ---------------- (10) F9: second rounds ----------------
def contains(a, b): return a[0] <= b[0] and b[1] % (1 << a[0]) == a[1]
def gk(k, m): return ((1 << (k + 1)) - 1) if m == k - 1 else (1 << k)
def chain_run(x, form):
    items = {('F',) + k: (v, k[:2]) for k, v in form.items()}; chain = []
    for _ in range(8):
        lo = min(v for v, _ in items.values()); tied = [k for k, (v, nd) in items.items() if v == lo]
        if len(tied) % 2: return chain, lo, 'odd'
        if len(tied) != 2: return chain, lo, 'even'
        n1, n2 = items[tied[0]][1], items[tied[1]][1]
        outer = n1 if contains(n1, n2) else n2 if contains(n2, n1) else None
        if outer is None or n1 == n2 or (x % (1 << outer[0])) == outer[1]: return chain, lo, 'other shape'
        if chain and not contains(outer, chain[-1]): return chain, lo, 'new outer not above'
        chain.append(outer)
        for t_ in tied: del items[t_]
        items[('G', len(chain))] = (lo + gk(outer[0], v2(x - outer[1])), outer)
    return chain, lo, 'too many'

def chain_config(rnd):
    while True:
        kap = rnd.randrange(2, 5); m = rnd.randrange(0, 2)
        beta = kap + 3 + rnd.randrange(1, 4); Dp = [l for l in range(kap + 4, beta) if rnd.random() < 0.4]
        zs = []; lv = kap
        for j in range(rnd.choice([1, 2, 2])):
            if lv <= m + 1: break
            lv = rnd.randrange(m + 1, lv); bz = rnd.randrange(lv + 2, beta + 3); tz = rnd.randrange(lv + 1, bz)
            zs.append((lv, bz, sorted(set([tz] + [l for l in range(tz + 1, bz) if rnd.random() < 0.4]))))
        c0 = 1 << m
        def clade(base, be, Dl):
            P = K.tree_pts(base, be, Dl); return [(p, p + (1 << be), be) for p in P if (p - base) >> be & 1 == 0]
        ch = clade(c0, beta, sorted([kap + 2] + Dp)) + clade(c0 + (1 << kap), beta, sorted([kap + 3] + Dp))
        for (lv_, bz, Dz) in zs: ch += clade(c0 + (1 << lv_) * rnd.choice([1, 3]), bz, Dz)
        pts = [p for c_ in ch for p in c_[:2]] + [0]
        if len(set(pts)) < len(pts) or len(pts) > 41: continue
        if all(not any(v2(p - a) >= v2(a2 - a) for p in pts if p not in (a, a2)) for a, a2, _ in ch): return ch, 0, sorted(pts)

def part_F9(rnd, n, n_series):
    sdone = 0
    for it in range(n):
        ch, x, J = chain_config(rnd)
        fam, form, sides, E = families(ch, x)
        chain, final, end = chain_run(x, form)
        if not chain: continue
        check("(10) [T] F9: every round is a nested near-twin whose outer node lies above the previous one, until an odd minimum", end == 'odd')
        ks = [nd[0] for nd in chain]; L1 = min(form.values())
        check("(10) F9: the meeting levels strictly decrease", all(a > b for a, b in zip(ks, ks[1:])))
        check("(10) [P] F9: total depth sum g_kappa_j <= 2^(kappa_1+1) - 1 (binary word)", final - L1 <= (1 << (ks[0] + 1)) - 1)
        eC = min(E.values()); we = W_even(J)
        check("(10) [T] F9: the law after the last round", final - eC <= we - 1)
        COUNT["(10) F9: chains with %d round(s)" % len(chain)] += 1
        if len(chain) >= 2 and sdone < n_series and len(J) <= 21:
            sdone += 1
            check("(10) [T] F9 (series): ord sigma_5 = L + sum g_kappa_j", tor(sigma5(J)) == final, (J, ks, final))

# ---------------- (11) F10, (12) F11: the shape theorem ----------------
def make_slots(rnd):
    """x = 0; x's path branches at levels m_0 < m_1 < ...; each slot is a small subtree whose top is often at m_j + 1 (cascade-prone)"""
    while True:
        M = rnd.choice([5, 6, 7]); x = 0
        bases = []
        for m in sorted(rnd.sample(range(0, M - 2), rnd.randrange(1, 4))):
            top = min(m + 1 if rnd.random() < 0.6 else rnd.randrange(m + 1, M), M - 1); k = rnd.choice([1, 2, 2, 3, 4])
            B = {(1 << m) + (rnd.randrange(1 << max(0, top - m - 1)) << (m + 1) if top > m + 1 else 1 << m)}; tries = 0
            while len(B) < k and tries < 50:
                tries += 1; a = rnd.choice(sorted(B)); B.add(a ^ (1 << rnd.randrange(top, M)))
            bases += sorted(B)
        bases = sorted(set(bases))
        if len(bases) < 2: continue
        ch = []
        for a in bases:
            mx = max(v2(a - z) for z in bases + [x] if z != a)
            beta = mx + 1 + rnd.randrange(3); ch.append((a, a + (1 << beta) * rnd.choice([1, 3]), beta))
        pts = [p for c_ in ch for p in c_[:2]] + [x]
        if len(set(pts)) < len(pts): continue
        if all(not any(v2(p - a) >= v2(a2 - a) for p in pts if p not in (a, a2)) for a, a2, _ in ch): return ch, x, sorted(pts)

def slot_data(ch, x, form):
    """slots = cherries grouped by x-depth m; alpha_m (weighted least mass), cascade flag, single-cherry flag; h_m (least in-slot family),
    P_m (least path family at x's branch node of level m)"""
    slots = collections.defaultdict(lambda: collections.defaultdict(list))
    for a, a2, beta in ch: slots[v2(x - a)][(beta, v2(x - a))].append(a)
    ms = sorted(slots); alpha = {}; casc = {}; single = {}
    for mj in ms:
        A = {c: (1 << c[0]) + (1 << (mj + 1)) + wf(sorted(B), mj) for c, B in slots[mj].items()}
        alpha[mj] = min(A.values()); casc[mj] = alpha[mj] % 2 == 1; single[mj] = sum(len(B) for B in slots[mj].values()) == 1
        for c, v in A.items():
            check("(11) [P] F10: class range eps_c + w_c in [2^beta + 2^(m+1), 2^(beta+1) + 2^(m+1))", (1 << c[0]) + (1 << (mj + 1)) <= v < (1 << (c[0] + 1)) + (1 << (mj + 1)))
    h = {}; P = {}
    for kk, v in form.items():
        d, pre = kk[:2]
        if (x % (1 << d)) == pre: P[d] = min(v, P.get(d, 10 ** 9))
        else:
            mj = max(mm for mm in ms if pre % (1 << mm) == x % (1 << mm) and (pre >> mm) & 1 != (x >> mm) & 1)
            h[mj] = min(v, h.get(mj, 10 ** 9))
            check("(11) [P] F10: an in-slot family is 0 mod 2^(m+2)", v % (1 << (mj + 2)) == 0)
    return ms, alpha, casc, single, h, P

def part_F10_F11(rnd, n, gens):
    for it in range(n):
        g_ = gens[it % len(gens)]
        if g_ == 'random': ch, x, J = make(rnd, rnd.randrange(3, 14), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2, 3]))
        else: ch, x, J = make_slots(rnd)
        fam, form, sides, E = families(ch, x)
        ms, alpha, casc, single, h, P = slot_data(ch, x, form)
        for mj in ms:
            if mj in h:
                check("(11) [P] F10: h_m >= 2 alpha_m + 2", h[mj] >= 2 * alpha[mj] + 2)
                if casc[mj]: check("(11) [P] F10: a used cascade gives h_m <= 2 alpha_m + 2", h[mj] <= 2 * alpha[mj] + 2)
        for mj, v in P.items():
            ml = min((mm for mm in ms if mm > mj), key=lambda mm: alpha[mm]); nc = casc[mj] + casc[ml]
            if nc == 2:
                check("(11) [P] F10: a path family with both cascades exceeds min(h_m, h_l), so it is never least", v > min(h.get(mj, 10 ** 9), h.get(ml, 10 ** 9)))
                check("(11) [P] F10: both cascades: P = 2^(m+1) - 2 mod 2^(m+2)", (v + 2 - (1 << (mj + 1))) % (1 << (mj + 2)) == 0)
            elif nc == 1: check("(11) [P] F10: one cascade: P is odd", v % 2 == 1)
            elif not (single[mj] and alpha[mj] == 1 << (mj + 2)): check("(11) [P] F10: no cascade: v2(P) = m + 1", v2(v) == mj + 1)
        # least-class inheritance in x-free node subtrees
        sm = side_masses(ch, x)
        for (d, pre, s), A in sm.items():
            if s or (x % (1 << d)) == pre or not A or not sm[(d, pre, 1)]: continue
            A0, A1 = sm[(d, pre, 0)], sm[(d, pre, 1)]
            U = collections.defaultdict(list)
            for a, a2, beta in ch:
                if a % (1 << d) == pre: U[(beta, v2(x - a))].append(a)
            AU = {c: (1 << c[0]) + (1 << (c[1] + 1)) + wf(sorted(B), c[1]) for c, B in U.items()}
            cU = min(AU, key=AU.get); c0 = min(A0, key=A0.get); c1 = min(A1, key=A1.get)
            lighter = c0 if A0[c0] < A1[c1] else c1 if A1[c1] < A0[c0] else c0
            check("(12) [P] F11: the least class of an x-free subtree is the least class of its lighter half", cU == lighter, (d, pre))
        lo = min(form.values()); tied = sorted(kk for kk, v in form.items() if v == lo)
        if len(tied) == 2:
            out, inn = tied
            check("(11) [P] F10: a two-way tie is nested with x above the outer node",
                  out[0] < inn[0] and inn[1] % (1 << out[0]) == out[1] and (x % (1 << out[0])) != out[1], (J, x, tied))
            side = (inn[1] >> out[0]) & 1
            check("(12) [P] F11: case S", (out[3] if side else out[2]) in inn[2:])
            # light path: every node strictly between N1 and N2 has its N2-side no heavier than the other side
            for (d, pre, s), A in sm.items():
                if s or not (out[0] < d < inn[0] and inn[1] % (1 << d) == pre): continue
                sN = (inn[1] >> d) & 1
                check("(12) [P] F11: light path between the outer and the inner node", min(sm[(d, pre, sN)].values()) <= min(sm[(d, pre, 1 - sN)].values()))
            COUNT["(11) F10: two-way ties checked (%s generator)" % g_] += 1

# ---------------- (13) F12: rounds ----------------
def part_F12(rnd, n):
    for it in range(n):
        ch, x, J = chain_config(rnd) if it % 2 else make_slots(rnd)
        fam, form, sides, E = families(ch, x)
        lo = min(form.values()); tied = sorted(kk for kk, v in form.items() if v == lo)
        if len(tied) != 2: continue
        out = tied[0]; kap0 = out[0]; m = v2(x - out[1]); g = gk(kap0, m)
        rest = {kk: v for kk, v in form.items() if kk not in tied}
        if not rest: continue
        L2 = min(rest.values())
        for kk, v in rest.items():
            if v < lo + g:
                check("(13) [T] F12: a family strictly between L and L + g_kappa sits at a node above N1", contains(kk[:2], out[:2]))
        if L2 >= lo + g:
            for kk, v in rest.items():
                if v != lo + g: continue
                onpath = (x % (1 << kk[0])) == kk[1]
                check("(13) [P] F12: the resolved pair's partner is not a path family above N1 with x below it", not (contains(kk[:2], out[:2]) and onpath))
                check("(13) [P] F12: nor a path family beside N1", not (onpath and not contains(kk[:2], out[:2])))
                check("(13) [T] F12: the partner sits above N1 with x above it", contains(kk[:2], out[:2]) and not onpath)
                COUNT["(13) F12: second-round partners checked"] += 1

# ---------------- (14)-(16) F13-F15: later rounds as a tournament on the path ----------------
def clade(base, D, beta):
    pts = [base + sum(1 << l for l in S) for r in range(len(D) + 1) for S in itertools.combinations(D, r)]
    return [(p, p + (1 << beta), beta) for p in pts]
def side_mass(ch, x, d, pre):
    best = None
    for c in set((b, v2(x - p)) for p, q, b in ch if p % (1 << d) == pre):
        B = [p for p, q, b in ch if p % (1 << d) == pre and (b, v2(x - p)) == c]
        mm = (1 << c[0]) + (1 << (c[1] + 1)) + wf(B, c[1])
        best = mm if best is None else min(best, mm)
    return best
def tuned_clade(base, mass, m, lo_dir, maxpts):
    """a perfect clade of class (beta, m) at base with weighted mass `mass` (directions >= lo_dir), or None"""
    t = mass - (1 << (m + 1))
    if t <= 0: return None
    beta = t.bit_length() - 1; D = [l for l in range(beta) if t >> l & 1]
    if any(l < lo_dir for l in D) or (1 << len(D)) > maxpts: return None
    return clade(base, D, beta)
def window_config(rnd, maxJ=41):
    """x = 0, slot T_m: a near-twin at O_1 (level kappa_1; F_in = two cherries 2^d2 apart, far side tuned), then branch nodes Q above O_1
    whose far sides are tuned so that V(Q) = L + k 2^(lambda+1): groups climb, fresh pairs (Case B) and odd ends all occur"""
    while True:
        m = rnd.randrange(0, 2); x = 0; p0 = 1 << m
        k1 = rnd.randrange(m + 3, m + 6); d2 = rnd.randrange(k1 + 1, k1 + 3); beta = d2 + 1 + rnd.randrange(0, 2)
        far = tuned_clade(p0 + (1 << k1), (1 << beta) + 3 * (1 << d2) - (1 << (k1 + 2)) + (1 << (m + 1)), m, k1 + 1, 4)
        if far is None: continue
        ch = clade(p0, [d2], beta) + far
        L = (1 << (d2 + 2)) + 2 * ((1 << beta) + (1 << (m + 1)))
        for lam in range(k1 - 1, m, -1):
            if rnd.random() < 0.45: continue
            near = side_mass(ch, x, lam + 1, p0 % (1 << (lam + 1)))
            kmax = max(1, (1 << (k1 - lam)) + rnd.randrange(0, 2))
            c = tuned_clade(p0 + (1 << lam), L + rnd.randrange(1, kmax + 1) * (1 << (lam + 1)) - (1 << (lam + 2)) - near, m, lam + 1, 8)
            if c is not None: ch = ch + c
        pts = [p for c_ in ch for p in c_[:2]] + [x]
        if len(set(pts)) < len(pts) or len(pts) > maxJ: continue
        if all(not any(v2(p - a) >= v2(a2 - a) for p in pts if p not in (a, a2)) for a, a2, _ in ch): return ch, x, sorted(pts)

def slot_of(node, x): return None if (x % (1 << node[0])) == node[1] else v2(x - node[1])
def process(ch, x, form, assert_inv=True, split_multi=False):
    """the resolution process: items are families and groups; an odd minimum ends it; a two-way tie (nested, x above the outer node)
    becomes a group at the outer node of value + g.  With assert_inv the invariants of (14) are asserted at every step; with split_multi a
    multi-way tie is split into nested pairs, deepest outer first."""
    least_at = {}
    for k, v in form.items():
        if k[:2] not in least_at or v < form[least_at[k[:2]]]: least_at[k[:2]] = k
    items = {('F',) + k: dict(v=v, node=k[:2], kind='F', mem=[k], hist=[], first=None) for k, v in form.items()}
    act = {}; log = []; ng = 0
    while True:
        lo = min(it['v'] for it in items.values())
        at = [k for k, it in items.items() if it['v'] == lo]
        if assert_inv:
            for k in at:
                it = items[k]; s = slot_of(it['node'], x)
                if s in act and it['kind'] == 'F' and lo > act[s]['L']:
                    nd = it['node']
                    check("(14) [P] F13: after a slot's first tie, a family at the minimum is the least family of a branch node above O_1 (dead nodes never return)",
                          contains(nd, act[s]['O1']) and nd != act[s]['O1'] and least_at[nd] == k[1:], (x, nd))
        if len(at) % 2: return lo, log, 'odd'
        if len(at) != 2 and not split_multi: return lo, log, 'multi'
        best = None
        for ko in at:
            for ki in at:
                no, ni = items[ko]['node'], items[ki]['node']
                if ko != ki and contains(no, ni) and no != ni and (best is None or (no[0], ni[0]) > best[0]): best = ((no[0], ni[0]), ko, ki)
        if best is None: return lo, log, 'not nested'
        _, ko, ki = best; O, I = items[ko], items[ki]; on = O['node']; s = slot_of(on, x)
        if s is None: return lo, log, 'x below the outer node'
        m = s; lam = on[0]; g = gk(lam, m); two = len(at) == 2
        if assert_inv and two:
            check("(14) [T] F13: both tied items lie in one slot (no tie across slots)", slot_of(I['node'], x) == s)
            for it in (O, I):
                r = (it['v'] - (1 << (m + 2))) % (1 << (it['node'][0] + 1))
                if it['kind'] == 'F': check("(14) [P] F13: signature: a family at level lambda is 2^(m+2) mod 2^(lambda+1)", r == 0)
                else: check("(14) [P] F13: signature: a group at level lambda is 2^(m+2) + g_lambda mod 2^(lambda+1)", r == g_mod(it['node'][0], m))
            if s in act:
                check("(14) [P] F13: in a later tie the outer item is a fresh least family, never a group", O['kind'] == 'F' and least_at[on] == ko[1:])
                check("(14) [P] F13: the outer node lies on the path above O_1, strictly above the inner item's node",
                      contains(on, act[s]['O1']) and on != act[s]['O1'] and contains(on, I['node']) and on != I['node'])
                COUNT["(14) F13: later ties (%s)" % ('group + fresh family' if I['kind'] == 'G' else 'two fresh families, value > L: Case B' if lo > act[s]['L'] else 'two fresh families at L')] += 1
        if s not in act: act[s] = dict(L=lo, O1=on)
        hist = I['hist'] + [lam]; first = I['first'] if I['first'] is not None else (lo, lam)
        if assert_inv and two:
            check("(14) [P] F13: a group's levels strictly decrease", all(p > q for p, q in zip(hist, hist[1:])))
            check("(14) [P] F13: binary word: a group stays <= (the value where it formed) + 2^(its first outer level + 1) - 1", lo + g <= first[0] + (1 << (first[1] + 1)) - 1)
        log.append(dict(v=lo, outer=on, inner=I['node'], okind=O['kind'], ikind=I['kind'], m=m, lev=lam, ntie=len(at), omem=O['mem'], imem=I['mem']))
        del items[ko], items[ki]; ng += 1
        items[('G', ng)] = dict(v=lo + g, node=on, kind='G', mem=I['mem'] + O['mem'], hist=hist, first=first)
def g_mod(lam, m): return gk(lam, m) % (1 << (lam + 1))

def part_F13(rnd, n):
    for it in range(n):
        which = ('slots', 'chain', 'random', 'window')[it % 4]
        if which == 'slots': ch, x, J = make_slots(rnd)
        elif which == 'chain': ch, x, J = chain_config(rnd)
        elif which == 'random': ch, x, J = make(rnd, rnd.randrange(3, 14), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2, 3]))
        else: ch, x, J = window_config(rnd)
        fam, form, sides, E = families(ch, x)
        fin, log, end = process(ch, x, form)
        COUNT["(14) F13: process runs ending %s" % end] += 1
        if end != 'odd': continue
        eC = min(E.values()); we = W_even(J)
        check("(14) [T] F13: the law at the end of the process", fin - eC <= we - 1)
        if log: check("(14) [P] F13: final <= L + 2^(kappa_1+1) - 1", fin <= log[0]['v'] + (1 << (log[0]['lev'] + 1)) - 1)
        for k, e in E.items():
            if e == eC and not on_xpath(k, x):
                check("(14) [P] F13: F* off x's path at level lambda has slack >= 2^(lambda+1) - 1", (we - 1) - (form[k] - eC) >= (1 << (k[0] + 1)) - 1)
                if any(k in r['omem'] or k in r['imem'] for r in log): COUNT["(14) F13: F* absorbed into a group"] += 1

def part_F14(rnd, n):
    for _ in range(n):
        l = rnd.randrange(2, 7); mu = rnd.randrange(0, l - 1)
        Q = rnd.randrange(0, 1 << 8); P = Q + (1 << l) * (2 * rnd.randrange(0, 8) + 1); X = Q + (1 << mu) * (2 * rnd.randrange(0, 16) + 1)
        u, v, w = y(P), y(Q), y(X); R = H.parent(P + Q); yr = y(R)
        check("(15) [P] F14: R = parent(P+Q) = Q + 2^(l-1) odd, and v2(R - X) = mu", v2(R - Q) == l - 1 and v2(R - X) == mu)
        check("(15) [P] F14: ord(y(R) + y(X)) = 2^mu", tor(yr ^ w) == (1 << mu))
        lhs = mul(u, mul(u ^ w, u ^ w)) ^ mul(v, mul(v ^ w, v ^ w))
        virt = mul(H.D(P - Q), mul(yr, mul(yr ^ w, yr ^ w)))
        check("(15) [P] F14: virtual cherry: u(u+w)^2 + v(v+w)^2 = D_(P-Q) y(R)(y(R)+w)^2 (1 + delta), ord delta = 2^(l+1) - 1 - 2^(mu+1)",
              tor(ratio(lhs, virt) ^ 1) == (1 << (l + 1)) - 1 - (1 << (mu + 1)))
        n_ = (1 << l) * (2 * rnd.randrange(0, 30) + 1)
        Tl = H.TT
        for _i in range(l): Tl = mul(Tl, Tl)
        dd = tor(ratio(H.D(n_), Tl) ^ 1)
        check("(15) [P] F14: D_n = T^(2^l) (1 + O(T^(2^(l+1)))) for v2 n = l", dd is None or dd >= (1 << (l + 1)))
        vv = rnd.randrange(1, 7); a = rnd.randrange(0, 300); b = a + (1 << vv) * (2 * rnd.randrange(0, 20) + 1)
        r_ = ratio(y(a), y(b)) ^ 1
        check("(15) [P] F14: y(a)/y(b) - 1 has even part of order 2^v and odd part of order 2^(v+1) - 1 (v = v2(a-b) >= 1)",
              tor(r_ ^ theta(r_)) == (1 << vv) and tor(theta(r_)) == (1 << (vv + 1)) - 1)

def Tpow(n):
    r = 1; b = H.TT
    while n:
        if n & 1: r = mul(r, b)
        b = mul(b, b); n >>= 1
    return r
def part_F15(rnd, n_series):
    done = 0
    while done < n_series:
        ch, x, J = window_config(rnd, 25)
        fam, form, sides, E = families(ch, x)
        fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
        if end != 'odd' or len(log) < 2 or fin > 1300 or not any(r['ikind'] == 'G' for r in log): continue
        done += 1; S = fam_series(fam)
        check("(16) [T] F15: ord sigma_5 = the process's final value", tor(sigma5(J)) == fin, (J, fin))
        for r in log:
            a = 0
            for k in r['omem']: a ^= S[k]
            b = 0
            for k in r['imem']: b ^= S[k]
            lam, m = r['lev'], r['m']; g = gk(lam, m); mid = m == lam - 1
            Rm1 = ratio(a, b) ^ 1; ev, od = tor(Rm1 ^ theta(Rm1)), tor(theta(Rm1))
            kind = 'group + fresh family' if r['ikind'] == 'G' else 'two fresh families'
            check("(16) [T] F15: every merge has depth g_lambda (%s)" % kind, tor(a ^ b) - r['v'] == g)
            check("(16) [T] F15: certificate: odd part of R - 1 has order 2^(lambda+1) - 1 exactly (%s)" % kind, od == (1 << (lam + 1)) - 1)
            if mid: check("(16) [T] F15: at the midpoint the even part of R - 1 is >= 2^(lambda+1)", ev is None or ev >= (1 << (lam + 1)))
            else: check("(16) [T] F15: below the midpoint the even part of R - 1 has order 2^lambda exactly", ev == (1 << lam))
            if r['ikind'] == 'G':
                prev = r['imem'][-1]; gap = r['inner'][0] - lam
                th = tor(tlog(S[r['omem'][0]]) ^ tlog(S[prev]))
                if gap == 1 and not mid:
                    check("(16) [T] F15: consecutive levels: theta log(F_outer / F_prev) has no term at 2^(lambda+1) - 1 (the new moved chord cancels the old direction unit)",
                          th is None or th > (1 << (lam + 1)) - 1)
                elif gap >= 2:
                    check("(16) [T] F15: levels two or more apart: theta log(F_outer / F_prev) has order 2^(lambda+1) - 1 (the moved chord)", th == (1 << (lam + 1)) - 1)
                COUNT["(16) F15: group merges by series, level gap %d%s" % (min(gap, 3), ', midpoint' if mid else '')] += 1
            # the new group's relocation factor: group = T^(2^lambda) F_outer (1 + Psi)
            if not mid:
                Psi = ratio(a ^ b, mul(S[r['omem'][0]], Tpow(1 << lam))) ^ 1
                pe, po = tor(Psi ^ theta(Psi)), tor(theta(Psi))
                check("(15) [T] F14: a group at level lambda is T^(2^lambda) F_outer (1 + Psi): odd part of Psi of order 2^lambda - 1 (one point moved by 2^(lambda-1))",
                      po == (1 << lam) - 1)
                if lam - m >= 3: check("(15) [T] F14: even part of Psi of order 2^(lambda-1) when x is three or more levels up (m <= lambda - 3)", pe == (1 << (lam - 1)))
                else: check("(15) [T] F14: even part of Psi above 2^(lambda-1) when m = lambda - 2 (the pole factor cancels it)", pe is None or pe > (1 << (lam - 1)))

# ---------------- (17)-(19) F16-F18: group-merge depths, slots, multi-way ties ----------------
def least_J(B, m):
    """the least cube J* of a class set (weighted code weight), as a tuple of levels"""
    c = min(B); ds = [a - c for a in B]
    bits = sorted(set(b for d in ds for b in range(d.bit_length()) if d >> b & 1))
    f = lambda b: ((1 << (b + 1)) - 1) if b == m + 1 else (1 << b)
    best = None
    for r in range(len(bits) + 1):
        for Jt in itertools.combinations(bits, r):
            mask = sum(1 << b for b in Jt)
            if sum(1 for d in ds if d & mask == mask) % 2:
                w = sum(f(b) for b in Jt)
                if best is None or w < best[0]: best = (w, Jt)
    return best[1]
def Phi(C, x):
    a = y(C); b = a ^ y(x); return mul(a, mul(b, b))
def centre(B, part, J):
    """iterated 2-adic midpoint of the parent points p + s/2 over the least cube J (affine steps allowed)"""
    b0 = min(B); s0 = part[b0] - b0; pts = {}
    for r in range(len(J) + 1):
        for S in itertools.combinations(J, r):
            c = b0 + sum(1 << l for l in S); pts[S] = c + ((part[c] - c) // 2 if c in part else s0 // 2)
    for l in J:
        pts = {S: H.parent(P + pts[tuple(sorted(S + (l,)))]) for S, P in pts.items() if l not in S}
    return pts[()]
def unit_dev(a, b):
    """ord(a/b / T^k - 1), k = ord(a/b)"""
    r = ratio(a, b); k = tor(r)
    return tor(ratio(r, Tpow(int(k))) ^ 1)

def part_F16_factor(rnd, n):
    done = 0
    while done < n:
        ch, x, J = make_slots(rnd) if done % 2 else make(rnd, rnd.randrange(3, 10), rnd.choice([4, 5, 6]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        if max(form.values()) > 1300: continue
        done += 1; part = {a: a2 for a, a2, b in ch}; S = fam_series(fam)
        for k, v in form.items():
            d = k[0]
            if on_xpath(k, x) or min(k[2][0], k[3][0]) < d + 2: continue
            B0, B1 = sides[k]; C0, C1 = centre(B0, part, least_J(B0, k[2][1])), centre(B1, part, least_J(B1, k[3][1]))
            P0, P1 = min(B0) + (part[min(B0)] - min(B0)) // 2, min(B1) + (part[min(B1)] - min(B1)) // 2
            chd = y(P0) ^ y(P1); chd = mul(chd, chd)
            o = unit_dev(S[k], mul(Phi(C0, x), mul(Phi(C1, x), mul(chd, chd))))
            check("(17) [P] F16 factor lemma: F = T^k Phi(C_0) Phi(C_1) (y(P_0) + y(P_1))^4 (1 + O(T^(2^(d+1)))) (x above, beta >= d + 2)",
                  o is None or o >= (1 << (d + 1)), (J, x, k, o))
    for _ in range(40):
        vv = rnd.randrange(0, 7); a = rnd.randrange(0, 300); b = a + (1 << vv) * (2 * rnd.randrange(0, 20) + 1)
        r_ = ratio(y(a), y(b)) ^ 1
        check("(17) [P] F16 relocation lemma: y(a)/y(b) - 1 has odd part of order 2^(v+1) - 1 (all v >= 0), even part 2^v (v >= 1)",
              tor(theta(r_)) == (1 << (vv + 1)) - 1 and (vv == 0 or tor(r_ ^ theta(r_)) == (1 << vv)))

def centre_bits_parity(k, sides_k, lam, inner_kind, inner_lev):
    """bit lambda+1 of the two outer weights: s_F = bit(w_far) + bit(w_near) must be = [the inner item is a group one level down]"""
    B0, B1 = sides_k; c0, c1 = k[2], k[3]
    s = sum((wf(B, c[1]) >> (lam + 1)) & 1 for B, c in ((B0, c0), (B1, c1)))
    return s % 2 == (1 if (inner_kind == 'G' and inner_lev == lam + 1) else 0)

def part_F16_merges(rnd, n_formula, n_series):
    for it in range(n_formula):
        which = ('slots', 'chain', 'window')[it % 3]
        ch, x, J = make_slots(rnd) if which == 'slots' else chain_config(rnd) if which == 'chain' else window_config(rnd)
        fam, form, sides, E = families(ch, x)
        fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
        for r in log:
            k = r['omem'][0]; lam = r['lev']
            check("(17) [P] F16 beta lemma: the outer family of every merge has cherry levels >= lambda + 2", min(k[2][0], k[3][0]) >= lam + 2)
            check("(17) [P] F16 parity: bit lambda+1 of w_far + w_near = [the inner item is a group at level lambda + 1]",
                  centre_bits_parity(k, sides[k], lam, r['ikind'], r['inner'][0]))
    done = 0
    while done < n_series:
        ch, x, J = window_config(rnd, 25)
        fam, form, sides, E = families(ch, x)
        fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
        if end != 'odd' or fin > 1300 or not any(r['ikind'] == 'G' for r in log): continue
        done += 1; part = {a: a2 for a, a2, b in ch}; S = fam_series(fam); items = {}
        def fcen(k):
            B0, B1 = sides[k]; return [centre(B0, part, least_J(B0, k[2][1])), centre(B1, part, least_J(B1, k[3][1]))]
        for r in log:
            for mem in (r['imem'], r['omem']):
                if tuple(mem) not in items: items[tuple(mem)] = dict(ser=S[mem[0]], cen=fcen(mem[0]))
            I, Fo = items[tuple(r['imem'])], items[tuple(r['omem'])]
            lam, m = r['lev'], r['m']; mod = 1 << (lam + 1); cF, cI = Fo['cen'], I['cen']
            match = [(i, j) for i in (0, 1) for j in (0, 1) if cF[i] % mod == cI[j] % mod]
            pairs = [(i, j) for (i, j) in match if cF[1 - i] % mod != cI[1 - j] % mod]
            kind = 'group + fresh family' if r['ikind'] == 'G' else 'two fresh families'
            check("(17) [P] F16: at every merge exactly one centre moves, by 2^lambda (the others agree mod 2^(lambda+1)) (%s)" % kind, len(pairs) >= 1)
            i, j = pairs[0]; CF, CI = cF[1 - i], cI[1 - j]
            check("(17) [P] F16: the moved centres differ at bit lambda exactly", v2(CF - CI) == lam)
            o = unit_dev(Fo['ser'], mul(I['ser'], ratio(Phi(CF, x), Phi(CI, x))))
            check("(17) [P] F16: F/I = M(C_F, C_I) (1 + O(T^(2^(lambda+1)))), M = Phi(C_F)/Phi(C_I) (%s)" % kind, o is None or o >= (1 << (lam + 1)))
            G = Fo['ser'] ^ I['ser']; newc = list(cF)
            if m <= lam - 2:
                Rn = H.parent(CF + CI)
                o2 = unit_dev(G, mul(Fo['ser'], ratio(Phi(Rn, x), Phi(CF, x))))
                check("(17) [P] F16: the new group is T^(2^lambda) F Phi(R')/Phi(C_F) (1 + O(T^(2^lambda))), R' = parent(C_F + C_I) = C_F + 2^(lambda-1) odd",
                      (o2 is None or o2 >= (1 << lam)) and v2(Rn - CF) == lam - 1)
                newc[1 - i] = Rn
            items[tuple(r['imem'] + r['omem'])] = dict(ser=G, cen=newc)
            COUNT["(17) F16: merges by series (%s%s)" % (kind, ', one level down' if r['ikind'] == 'G' and r['inner'][0] == lam + 1 else '')] += 1

def slot_info(ch, x, form):
    slots = collections.defaultdict(lambda: collections.defaultdict(list))
    for a, a2, beta in ch: slots[v2(x - a)][(beta, v2(x - a))].append(a)
    info = {}
    for s, cls in slots.items():
        A = [(1 << c[0]) + (1 << (s + 1)) + wf(sorted(B), s) for c, B in cls.items()]
        top = (x ^ (1 << s)) % (1 << (s + 1))
        hv = [side_mass(ch, x, s + 2, top + (b << (s + 1))) for b in (0, 1)]
        info[s] = dict(alpha=min(A), casc=min(A) % 2 == 1, n=sum(len(B) for B in cls.values()), a0=min(h for h in hv if h is not None))
    P = {}; hcount = collections.Counter()
    for kk, v in form.items():
        d, pre = kk[:2]
        if (x % (1 << d)) == pre: P[d] = min(v, P.get(d, 10 ** 9))
        else:
            s = v2(x - pre); info[s]['h'] = min(v, info[s].get('h', 10 ** 9))
    for kk, v in form.items():
        d, pre = kk[:2]
        if (x % (1 << d)) != pre and v == info[v2(x - pre)]['h']: hcount[v2(x - pre)] += 1
    return info, P, hcount

def part_F17(rnd, n):
    for it in range(n):
        which = ('slots', 'random', 'chain', 'window')[it % 4]
        if which == 'slots': ch, x, J = make_slots(rnd)
        elif which == 'chain': ch, x, J = chain_config(rnd)
        elif which == 'random': ch, x, J = make(rnd, rnd.randrange(3, 14), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2, 3]))
        else: ch, x, J = window_config(rnd)
        fam, form, sides, E = families(ch, x)
        info, P, hc = slot_info(ch, x, form)
        S = [s for s in info if info[s]['n'] >= 2]
        for s in S:
            I = info[s]
            check("(18) [P] F17: h_s >= 2 a0_s + 2^(s+3) (a0 = the lighter half of the slot's top)", I['h'] >= 2 * I['a0'] + (1 << (s + 3)))
            check("(18) [P] F17: alpha_s <= a0_s + c_s (2^(s+2) - 1), c_s the cascade flag", I['alpha'] <= I['a0'] + I['casc'] * ((1 << (s + 2)) - 1))
            if I['casc']:
                check("(18) [P] F17: a cascaded slot is inert: h_s = 2 alpha_s + 2 is attained by 2^(r+1) - 1 in-slot families (odd)",
                      I['h'] == 2 * I['alpha'] + 2 and hc[s] in (1, 3, 7, 15))
                COUNT["(18) F17: cascaded slots, %d families at h_s" % hc[s]] += 1
        for k in S:
            if k not in P: continue
            for k2 in S:
                if k2 > k and P[k] >= max(info[k]['h'], info[k2]['h']):
                    check("(18) [P] F17: k < k': P_k >= max(h_k, h_k') forces both cascades", info[k]['casc'] and info[k2]['casc'])
            for l, Pl in P.items():
                if l > k and Pl >= info[k]['h']:
                    check("(18) [P] F17: l > k: P_l >= h_k forces P_k < P_l (so P_l never meets an item of T_k)", P[k] < Pl)
        fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
        check("(18) [P] F17: the process never meets a tie across slots or with a path family", end == 'odd', (J, x, end))
        for r in log: check("(18) [P] F17: every merge lies inside one slot", v2(x - r['inner'][1]) == r['m'])

def part_F18(rnd, n_formula, n_series):
    done = 0
    for it in range(n_formula):
        which = ('chain', 'window')[it % 2]
        ch, x, J = chain_config(rnd) if which == 'chain' else window_config(rnd)
        fam, form, sides, E = families(ch, x)
        # every even tie met by the process: LCA-closed (descent), and the deepest-first split never gets stuck
        items = {('F',) + k: (v, k[:2]) for k, v in form.items()}
        fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
        check("(19) [P] F18: deepest-first nested pairing always succeeds", end == 'odd')
        multi = [r for r in log if r['ntie'] > 2]
        if not multi: continue
        lo = multi[0]['v']
        tied = sorted(set(kk[:2] for kk, v in form.items() if v == lo))
        if len(tied) == multi[0]['ntie']:
            for a, b in itertools.combinations(tied, 2):
                if anc(a, b) == 'disjoint':
                    d = v2(a[1] - b[1]); lca = (d, a[1] % (1 << d))
                    check("(19) [P] F18: the tied set is closed under meets (descent: V(meet) <= average)", lca in tied)
        for r in multi:
            check("(19) [P] F18: in a multi-way tie every pair's outer item is a fresh family", r['okind'] == 'F')
        COUNT["(19) F18: multi-way ties (%s, %d-way)" % (which, multi[0]['ntie'])] += 1
        if done < n_series and len(J) <= 33 and fin <= 1300:
            done += 1
            check("(19) F18 (series): ord sigma_5 = the value after nested pairing", tor(sigma5(J)) == fin, (J, fin))

# ---------------- (20)-(22) F19-F21: the absorbed cap, split committees at ties, what the law gives for lemma (S) ----------------
def part_F19(rnd, n):
    for it in range(n):
        ch, x, J = make_slots(rnd) if it % 3 == 0 else make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        eC = min(E.values())
        for key in [kk for kk, e in E.items() if e == eC]:
            d, pre, c0, c1 = key
            if not on_xpath(key, x): continue
            B0, B1 = sides[key]
            sd = [dict(B=B, c=c, used=wf(B, c[1]) != cw(B)) for B, c in ((B0, c0), (B1, c1))]
            if sum(s_['used'] for s_ in sd) < 2: continue
            far = [s_ for s_ in sd if s_['c'][1] == d][0]; near = [s_ for s_ in sd if s_['c'][1] != d][0]
            if far['c'][0] > near['c'][0]: continue
            tf = top(far['B'])
            capk = [kk for kk in fam if kk[0] == tf and kk[2] == far['c'] and kk[3] == far['c'] and far['B'][0] % (1 << tf) == kk[1]][0]
            info, P, hc = slot_info(ch, x, form)
            betas = set(b for a, a2, b in ch if v2(x - a) == d)
            check("(20) [P] F19: F* has least energy, so its far class has the least beta in the far slot T_kappa", far['c'][0] == min(betas))
            check("(20) [P] F19: hence T_kappa is cascaded (its least mass uses the odd-led direction)", info[d]['casc'])
            check("(20) [P] F19: the cap is T_kappa's inert minimum h = 2 alpha + 2", form[capk] == info[d]['h'] == 2 * info[d]['alpha'] + 2)
            fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
            check("(20) [P] F19: the cap is never absorbed, so the process ends at or below it", not any(capk in r['omem'] + r['imem'] for r in log) and fin <= form[capk])
            check("(20) F19: the law at the end", fin - eC <= W_even(J) - 1)

def wcode_set(A):
    i = 0
    while True:
        if sum(1 for a in A if (i & a) == i) % 2: return i
        i += 1
def chord_(a, b): return 1 << v2(a - b)
def gt_wB(B, d, beta, m):
    levels = list(range(d + 1, beta)); best = None
    f = {l: ((1 << (l + 1)) - 1) if m == l - 1 else (1 << l) for l in levels}
    for r_ in range(0, len(levels) + 1):
        for Jl in itertools.combinations(levels, r_):
            if sum(1 for K in B if all((K[0] >> l) & 1 for l in Jl)) % 2:
                val = sum(f[l] for l in Jl)
                if best is None or val < best: best = val
    return best
def split_families(chs, x):
    """the H = 2 split families (o026qj (13)): class sets B_K x B_u x B_w on the sides of the two meeting nodes"""
    b = {c_: chord_(*c_) for c_ in chs}; mu = {c_: chord_(x, c_[0]) for c_ in chs}; cls = {c_: (b[c_], mu[c_]) for c_ in chs}
    def side_set(c_, d): return tuple(sorted(z for z in chs if cls[z] == cls[c_] and (z[0] - c_[0]) % (1 << (d + 1)) == 0))
    out = {}
    for K in chs:
        for u, w in itertools.combinations([c_ for c_ in chs if c_ != K], 2):
            trio = {'K': K, 'u': u, 'w': w}
            dd = {(i, j): v2(trio[i][0] - trio[j][0]) for i, j in itertools.combinations('Kuw', 2)}
            d1 = min(dd.values()); low = [p_ for p_, dv in dd.items() if dv > d1]
            if not low: continue
            d2 = dd[low[0]]; dep = {c_: (d2 if c_ in low[0] else d1) for c_ in 'Kuw'}
            BK, Bu, Bw = (side_set(trio[c_], dep[c_]) for c_ in 'Kuw')
            key = (BK, frozenset([Bu, Bw]))
            if key not in out: out[key] = (BK, Bu, Bw, dep['K'], dep['u'], dep['w'])
    return out
def fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw):
    """o026qj's split-family digit bound (claims 13-19)"""
    b = {c_: chord_(*c_) for c_ in chs}; mu = {c_: chord_(x, c_[0]) for c_ in chs}; m = {c_: v2(x - c_[0]) for c_ in chs}
    K, u, w = BK[0], Bu[0], Bw[0]; eps = lambda c_: b[c_] + 2 * mu[c_]
    wK = wcode_set([c_[0] for c_ in BK]); wfK = gt_wB(list(BK), dK, v2(K[0] - K[1]), m[K])
    U = b[u] + wcode_set([c_[0] for c_ in Bu]); W = b[w] + wcode_set([c_[0] for c_ in Bw])
    P3u = min(3 * b[u], eps(u) + gt_wB(list(Bu), du, v2(u[0] - u[1]), m[u]))
    P3w = min(3 * b[w], eps(w) + gt_wB(list(Bw), dw, v2(w[0] - w[1]), m[w]))
    eK, bK, mK = eps(K), b[K], mu[K]
    return min(eK + 4 * mK + wK + U + W + min(U, W), eK + 2 * mK + bK + wK + min(U + P3w, P3u + W),
               eK + 2 * mK + wK + U + W + 3 * min(U, W), eK + 2 * mK + wK + min(2 * U + P3w, P3u + 2 * W),
               eK + bK + wK + 2 * U + 2 * W + 2 * min(U, W), eK + wfK + min(P3u + 4 * W, 4 * U + P3w))
def type_floor(x, K, u, w):
    """Theorem 24.2 for one type (K full, u and w half-open), with its matching: each half-open point gives up one chord at it, and a chord
    between the two half-open points only once"""
    B = [x, K[0], K[1], u[0], w[0]]
    e = sum(chord_(a, c) for a, c in itertools.combinations(B, 2))
    cu = [(chord_(u[0], z), z) for z in B if z != u[0]]; cw_ = [(chord_(w[0], z), z) for z in B if z != w[0]]
    best = max(a + c for a, za in cu for c, zc in cw_ if not (za == w[0] and zc == u[0]))
    return e + chord_(*u) + chord_(*w) - best

def part_F20(rnd, n_cfg):
    done = 0
    while done < n_cfg:
        which = ('window', 'chain', 'slots')[done % 3]
        ch, x, J = window_config(rnd, 33) if which == 'window' else chain_config(rnd) if which == 'chain' else make_slots(rnd)
        fam, form, sides, E = families(ch, x)
        lo = min(form.values())
        if sum(1 for v in form.values() if v == lo) % 2 == 1: continue
        fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
        if not log or log[0]['ntie'] != 2: continue
        done += 1
        A = set(k for r in log for k in r['omem'] + r['imem'])
        Achs = set(a for k in A for a in sides[k][0] + sides[k][1])
        N2 = log[0]['inner']; d2 = N2[0]
        chs = [(a, a2) for a, a2, b in ch]
        for (BK, Bu, Bw, dK, du, dw) in split_families(chs, x).values():
            cs = [c_[0] for c_ in BK + Bu + Bw]
            LB = fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw)
            if not (set(cs) & Achs):
                check("(21) [P] F20: a split family touching no absorbed family: digit bound > a live family >= the final value", LB > fin)
                continue
            if all(c % (1 << d2) == N2[1] for c in cs):
                TF = min(type_floor(x, K, u, w) for K in BK for u in Bu for w in Bw)
                check("(21) [T] F20: inside the inner node N2: max(digit bound, matched type floor) > the final value", max(LB, TF) > fin)
                COUNT["(21) F20: inside N2, %s" % ('digit bound suffices' if LB > fin else 'matched floor needed')] += 1
            else:
                check("(21) [T] F20: touching the tie, outside N2: digit bound > the final value", LB > fin)

def shape_recs(L):
    """all 2-adic tree shapes of depth L (points in [0, 2^L)), with the DP vectors of least energies (any 5-subset / closed) and W_even"""
    INF_ = 10 ** 9
    def comb(EA, EB, nA, nB, two):
        out = [INF_] * 6
        for k0 in range(min(5, nA) + 1):
            if EA[k0] >= INF_: continue
            for k1 in range(min(5 - k0, nB) + 1):
                if EB[k1] >= INF_: continue
                v = 2 * EA[k0] + 2 * EB[k1] + k0 * k1
                if v < out[k0 + k1]: out[k0 + k1] = v
        if two: out[1] = INF_
        return tuple(out)
    S = [(1, (0, 0) + (INF_,) * 4, (0, 0) + (INF_,) * 4, frozenset(), (0,))]
    for _ in range(L):
        new = [(n, tuple(2 * v if v < INF_ else INF_ for v in Ea), tuple(2 * v if v < INF_ else INF_ for v in Ec), frozenset(2 * w for w in W),
                tuple(2 * p for p in pts)) for (n, Ea, Ec, W, pts) in S]
        for i in range(len(S)):
            for j in range(i, len(S)):
                (nA, EaA, EcA, WA, pA), (nB, EaB, EcB, WB, pB) = S[i], S[j]
                new.append((nA + nB, comb(EaA, EaB, nA, nB, False), comb(EcA, EcB, nA, nB, nA + nB == 2),
                            frozenset([2 * w for w in WA] + [2 * w for w in WB] + [1] + [2 * w + 1 for w in WA & WB]),
                            tuple(sorted([2 * p for p in pA] + [2 * p + 1 for p in pB]))))
        S = new
    return S
def floors_brute(J):
    pts = list(J); part = {}
    for p in pts:
        best = max(chord_(p, z) for z in pts if z != p); near = [z for z in pts if z != p and chord_(p, z) == best]
        if len(near) == 1:
            q = near[0]; b2 = max(chord_(q, z) for z in pts if z != q)
            if b2 == best and [z for z in pts if z != q and chord_(q, z) == b2] == [p]: part[p] = q
    emin = eC = et = 10 ** 9
    for B in itertools.combinations(pts, 5):
        e = sum(chord_(a, c) for a, c in itertools.combinations(B, 2)); emin = min(emin, e); Bs = set(B)
        half = [u for u in B if u in part and part[u] not in Bs]
        if not half: eC = min(eC, e)
        et = min(et, e + sum(chord_(u, part[u]) - max(chord_(u, w) for w in B if w != u) for u in half))
    return emin, eC, et
def part_F21(rnd):
    for L, want in ((4, 23), (5, 55)):
        S = shape_recs(L); best = -1
        for (n, Ea, Ec, W, pts) in S:
            if n % 2 == 0 or n < 5: continue
            best = max(best, Ec[5] - Ea[5] + max(W) - 1)
        n_level = 4 << L
        check("(22) [T] F21: exhaustive max over shapes of (e_C - e_min) + W_even - 1 = 2n - 36 ticks (ticks = 4 T-units)",
              best == want and 4 * best == 2 * n_level - 36, (L, best))
        check("(22) [T] F21: max (e_C - e_min) = n/4 - 6 T-units", max(Ec[5] - Ea[5] for (n, Ea, Ec, W, pts) in S if n % 2 and n >= 5) == n_level // 4 - 6)
        sample = [sh for sh in S if sh[0] % 2 and sh[0] >= 5 and sh[0] <= 13]
        for (n, Ea, Ec, W, pts) in (sample if L == 4 else rnd.sample(sample, 150)):
            emin, eC, et = floors_brute(pts)
            check("(22) F21: the shape DP reproduces e_min, e_C (brute force) and W_even (o026qk)", (Ea[5], Ec[5], max(W)) == (emin, eC, W_even(list(pts))))
            check("(22) [T] F21: e~ = e_C on the shapes (so the two tables coincide)", et == eC)
    # level 256, N <= 21: the exhaustive maximiser (a scratch run over 6.76 million two-child shapes) and the 2n - 36 bound needing N >= 33
    J21 = [0, 1, 3, 4, 7, 11, 15, 19, 23, 27, 31, 33, 35, 36, 39, 43, 47, 51, 55, 59, 63]
    emin, eC, et = floors_brute(J21)
    check("(22) [T] F21: level 256, N = 21 maximiser: (e_C - e_min) + W_even - 1 = 117 T = 468 ticks", eC - emin + W_even(J21) - 1 == 117)

# ---------------- named sets ----------------
NAMED = {
    'NT9': ([1, 11, 33, 38, 43, 49, 51, 81, 83], 38, dict(mstar=100, s5=103, eC=76, We=48)),
    'RES13': ([2, 3, 4, 7, 8, 9, 11, 14, 15, 16, 26, 28, 38], 9, dict(mstar=36, s5=36, eC=26, We=14)),
    'LS9': ([0, 5, 9, 10, 17, 18, 29, 30, 38], 0, dict(mstar=36, s5=36, eC=26, We=13)),
    'R17': ([0, 1, 7, 9, 33, 39, 71, 73, 103, 129, 135, 137, 161, 167, 199, 201, 231], 0, dict(mstar=388, s5=399, eC=268, We=224)),
    'CB27': ([0, 1, 3, 5, 13, 17, 21, 29, 37, 45, 53, 61, 65, 67, 129, 193, 259, 261, 269, 273, 277, 285, 293, 301, 309, 317, 323], 0,
             dict(mstar=516, s5=527, eC=396, We=320)),
    'MW17': ([0, 2, 14, 18, 30, 46, 62, 66, 146, 514, 526, 530, 542, 558, 574, 578, 658], 0, dict(mstar=1160, s5=1167, eC=1048, We=640)),
    'SP17': ([0, 2, 8, 10, 14, 18, 22, 24, 26, 30, 50, 86, 98, 152, 392, 398, 414], 0, dict(mstar=104, s5=111, eC=88, We=146)),
}
def part_named():
    for name, (J, x, want) in NAMED.items():
        ch = cherries_of(J, x); fam, form, sides, E = families(ch, x)
        eC = min(E.values()); lo = min(form.values())
        got = dict(mstar=lo, s5=tor(sigma5(J)), eC=eC, We=W_even(J))
        check("(7) named sets: m*, ord sigma_5, e_C, W_even", got == want, (name, got))
        check("(7) named sets: the law", got['s5'] - got['eC'] <= got['We'] - 1)
        Fs = [kk for kk, e in E.items() if e == eC][0]
        if name == 'RES13':
            check("(7) RES13: F* is a face with both sides used, exceeding e_C + W_even - 1 alone",
                  on_xpath(Fs, x) and all(wf(B, c[1]) != cw(B) for B, c in zip(sides[Fs], Fs[2:])) and form[Fs] - eC > got['We'] - 1)
            check("(7) RES13: value(F*) = 40", form[Fs] == 40)
        if name == 'NT9':
            tied = sorted(kk for kk, v in form.items() if v == lo)
            check("(7) NT9: a nested two-way tie at m*", len(tied) == 2 and anc(*tied) == 'nested')
        if name == 'LS9': check("(7) LS9: slack 2", got['We'] - 1 - (lo - eC) == 2)
        if name == 'R17':
            chain, final, end = chain_run(x, form)
            check("(7) R17: two rounds at kappa = 3, 1: ord sigma_5 = 388 + 8 + 3", [nd[0] for nd in chain] == [3, 1] and final == 399 and end == 'odd')
        if name == 'CB27':
            fin, log, end = process(ch, x, form)
            check("(7) CB27: the round-1 pair at (4,1) and (6,1) ties at 516; a fresh pair (2,1), (1,1) ties at 524 < 516 + g_4 = 532 (Case B) and resolves at 527",
                  end == 'odd' and fin == 527 and [(r['outer'], r['inner'], r['v'], r['okind'] + r['ikind']) for r in log] ==
                  [((4, 1), (6, 1), 516, 'FF'), ((1, 1), (2, 1), 524, 'FF')])
            S = fam_series(fam); pair = [k for k in form if k[:2] in ((4, 1), (6, 1)) and form[k] == 516]
            check("(7) CB27: the round-1 pair alone resolves at 532 = 516 + 16", len(pair) == 2 and tor(S[pair[0]] ^ S[pair[1]]) == 532)
        if name == 'SP17':
            fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
            chs = [(a, a2) for a, a2, bb in ch]
            sf = [v for v in split_families(chs, x).values() if set(c_[0] for c_ in v[0] + v[1] + v[2]) == {2, 10, 18}]
            ex_ = []
            for (BK, Bu, Bw, dK, du, dw) in sf:
                s_ = 0
                for K in BK:
                    for u in Bu:
                        for w in Bw:
                            for p_ in u:
                                for q_ in w: s_ ^= V([x, *K, p_, q_])
                ex_.append((fam_digit_LB(chs, x, BK, Bu, Bw, dK, du, dw), min(type_floor(x, K, u, w) for K in BK for u in Bu for w in Bw), tor(s_)))
            check("(7) SP17: the tie at 104 resolves at 111 = 104 + g_2; the split families on (2,98), (10,26), (18,50) have digit bound 108 <= 111, "
                  "matched type floors 120, 112, 120 > 111, and exact order 136", fin == 111 and len(ex_) == 3 and all(e[0] == 108 and e[2] == 136 for e in ex_)
                  and sorted(e[1] for e in ex_) == [112, 120, 120], ex_)
        if name == 'MW17':
            tied = sorted(kk[:2] for kk, v in form.items() if v == lo)
            fin, log, end = process(ch, x, form, assert_inv=False, split_multi=True)
            check("(7) MW17: a four-way tie at m* = 1160, (2,2) over the perfect sub-cube {14,30,46,62}; split deepest first it resolves at 1167",
                  tied == [(2, 2), (4, 14), (5, 14), (5, 30)] and end == 'odd' and fin == 1167 and [r['outer'] for r in log] == [(4, 14), (2, 2)])
            S = fam_series(fam); kk = {k_[:2]: k_ for k_, v_ in form.items() if v_ == lo}
            check("(7) MW17: canonical merge: the twin diagonals (5,14) + (5,30) sum to 1192 (the merged tree's deeper diagonal), and (2,2) + (4,14) to 1167",
                  tor(S[kk[(5, 14)]] ^ S[kk[(5, 30)]]) == 1192 and tor(S[kk[(2, 2)]] ^ S[kk[(4, 14)]]) == 1167)

if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(20261012)
    part_F1(rnd, 120)
    part_F2_F5(rnd, 40, bias=False)
    part_F2_F5(rnd, 40, bias=True)
    part_F3(rnd, 4000)
    part_F4(rnd, 20000)
    part_F6(random.Random(20261013), 40000, 10)
    part_F7(random.Random(20261014), 20000)
    part_F8_identity(random.Random(20261015), 60)
    part_F8_series(random.Random(20261016), 24)
    part_F9(random.Random(20261017), 20000, 4)
    part_F10_F11(random.Random(20261018), 16000, ['random', 'slots'])
    part_F12(random.Random(20261019), 16000)
    part_F13(random.Random(20261020), 16000)
    part_F14(random.Random(20261021), 60)
    part_F15(random.Random(20261022), 30)
    t1 = time.time()
    part_F16_factor(random.Random(20261023), 24)
    part_F16_merges(random.Random(20261024), 6000, 16)
    part_F17(random.Random(20261025), 8000)
    part_F18(random.Random(20261026), 30000, 8)
    print("F16-F18: %.0f s" % (time.time() - t1)); t1 = time.time()
    part_F19(random.Random(20261027), 20000)
    part_F20(random.Random(20261028), 120)
    part_F21(random.Random(20261029))
    print("F19-F21: %.0f s" % (time.time() - t1))
    part_named()
    for key in sorted(COUNT): print("%-110s %7d" % (key, COUNT[key]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
