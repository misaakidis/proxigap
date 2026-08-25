  # R524: base-rung-1 incidence: syndrome functional of the line is affine phi(g) = c0 + g*c1;
  # with c1 != 0 every certificate value v is hit at exactly one g. Verify the full loop on a toy:
  # base domain mu_8 in F_p (p = 17: 8 | p-1), rate 1/2 (K = 4), rung 1: for random pair (f0,f1)
  # and each ternary value v of a pair-free base set, check exactly one g with top-syndrome = v,
  # and that distinct v give distinct g.
  p = 17
  # omega: order 8 mod 17: 2^8 = 256 = 1 mod 17, ord(2) = 8 -> omega = 2
  w = 2
  D = [pow(w, j, p) for j in range(8)]           # mu_8 = domain
  def syndrome_top(f):  # top coefficient functional: <f, x^{-(K)}...> — use sum f(x) x^{-K} style
      # For RS with K=4: the first syndrome coefficient S_0 = sum_x f(x) * x^{-4} (a nonzero linear functional
      # vanishing on the code). Any fixed such functional works for the affine-incidence check.
      return sum(fx * pow(x, p-1-4, p) for fx, x in zip(f, D)) % p
  import random
  random.seed(1)
  f0 = [random.randrange(p) for _ in D]
  f1 = [random.randrange(p) for _ in D]
  c0, c1 = syndrome_top(f0), syndrome_top(f1)
  assert c1 % p != 0
  seen = {}
  ok = True
  vals = set()
  for e0 in (-1, 0, 1):
      for e1 in (-1, 0, 1):
          for e2 in (-1, 0, 1):
              v = (e0 * pow(w,0,p) + e1 * pow(w,1,p) + e2 * pow(w,2,p)) asses
              vals.add(v)
  for v in vals:
      g = ((v - c0) * pow(c1, p-2, p)) % p       # phi^{-1}(v)
      if g in seen and seen[g] != v: ok = False
      seen[g] = v
  print(f"affine incidence: {len(vals)} distinct values -> {len(seen)} d: {ok and len(seen)==len(vals)}")
  EOF)
affine incidence: 15 distinct values -> 15 distinct challenges, injective: True


  # R524 toy: full attack loop. p=17, domain mu_8 = <2>, fold x->x^2 (m=2), K=2 => k=4, top rung m=2.
  # Pair (f0,f1) = (x^6, x^4). Claim: for each base point b in mu_4, gamma = b is a bad challenge:
  # u = g - V_S has deg < 4 and g agrees with u exactly on S = preimage of mu_4 \ {b} (6 points).
  # And CA fails: any codeword pair agrees with (x^6, x^4) on <= 4 = rho*n points.
  p = 17
  D = [pow(2, j, p) for j in range(8)]          # mu_8
  B4 = [pow(4, j, p) for j in range(4)]         # mu_4 = squares
  def polymulmany(roots):
      P = [1]
      for r in roots:
          P = [0] + P
          P = [(P[i] - r * (P[i+1] if i+1 < len(P) else 0)) % p for i in range(len(P))]
      # rebuild properly: coefficient list low->high of prod (X - r)
      P = [1]
      for r in roots:
          newP = [0]*(len(P)+1)
          for i, c in enumerate(P):
              newP[i] = (newP[i] - r*c) % p
              newP[i+1] = (newP[i+1] + c) % p
          P = newP
      return P
  def peval(P, x):
      r = 0
      for c in reversed(P): r = (r*x + c) % p
      return r
  ok = True
  for b in B4:
      gamma = b
      Sbase = [y for y in B4 if y != b]
      S = [x for x in D if pow(x, 2, p) in Sbase]           # 6 points
      T = [x for x in D if pow(x, 2, p) == b]               # 2 points
      VS = polymulmany(S)                                    # degree 6,
      # g = x^6 + gamma x^4
      g = [0]*7; g[6] = 1; g[4] = gamma
      u = [(gc - vc) % p for gc, vc in zip(g + [0]*(len(VS)-len(g)), VS)]
      if any(c % p for c in u[4:]): ok = False               # deg u < 4
      for s in S:
          if (peval(g, s) - peval(u, s)) % p: ok = False     # agree on
      for t in T:
          if not (peval(g, t) - peval(u, t)) % p: ok = False # disagree
  # CA failure: agreement of x^4 with any codeword (deg<4) is <= 4 zeros of a nonzero deg-4 poly: structural.
  # distinctness: gammas = the base points, distinct by construction.
  print("attack loop (witness exact, agreement = k+m on S, disagree on T, deg u < k):", "OK" if ok else "FAIL")
  print("challenges = base certificates verbatim:", B4)
  EOF)
attack loop (witness exact, agreement = k+m on S, disagree on T, de
challenges = base certificates verbatim: [1, 4, 16, 13]
