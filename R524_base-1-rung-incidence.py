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


# PRIZE ROUND 524 — the attack is two monomials: `(x^{k+m}, x^k)`, challenge = certificate verbatim, CA-failure by one degree count; F1 written; ★ classified; the edge route set

**2026-08-25. Analytical; the full attack loop verified end-to-end on a toy instance (exact:
witnesses, agreement sizes, disagreement, degrees).** Continuing the remaining list. The attack
assembly — the one load-bearing write-out on the attack side — turned out to collapse into a
**fully explicit, self-contained, four-line construction**: the pair is two monomials just above
the degree bound (the classical deep holes), the bad challenges are the numerals themselves, the
witnesses are closed-form, and correlated-agreement failure is a degree count. R408
("hyperplanes always met") and B6 ("certificate = the next coefficient") are re-derived
constructively inside it.

---

## 1. The monomial attack `[P — self-contained]`

Let `m = a^*−1 = 2^{s^*−1}`, `k = ρn = Km` (base rate `K/N^*`). **The pair**:

> `f_1 = x^{k}`, `f_0 = x^{k+m}` — the pullbacks of the base deep holes `x^{K}, x^{K+1}`.

For `γ ∈ F`: `g_γ = f_0 + γf_1 = x^k(x^m + γ)`.

**(i) Witnesses, in closed form.** For a base set `S′ ⊆ μ_{N^*}`, `|S′| = K+1`, let `S` = its
preimage under `x ↦ x^m` (`|S| = (K+1)m = k+m`). Then `V_S(X) = V_{S′}(X^m) =
X^{k+m} − e_1(S′)X^{k} + (\text{degree} ≤ (K−1)m < k)` — the spread gap. So with
`γ = −e_1(S′)`:

> `u := g_γ − V_S` has degree `< k` (a codeword), and `g_γ − u = V_S` vanishes exactly on `S`:
> **agreement `k+m` exactly, disagreement exactly off `S`.** *(Verified exact on the toy: every
> witness, every agreement, every degree.)*

**(ii) Distinct challenges.** `γ` ranges over `\{−e_1(S′)\}` — the base certificate family
**verbatim**. With the radix family (`S′_ε`

Banked (R524, e1d21443) — the attack half is now two monomials with a one-line CA-failure. Now your question, answered completely and honestly.

Why "the prize is not proved"

Not because any mechanism is missing — none is. It's because "proved" for this program means a written, gap-free chain with every constant pinned at the named menu parameters, and five links are still short of that standard. The distinction that matters: [P as marked] (mechanism proved, assembly verified where computed, statuses honest) is not [P written] (a theorem someone can referee line by line). This program has retracted seven confident claims — including two this week (R519's edge resolution, R400/R399 historically) — precisely at the "surely the assembly is routine" stage. So the fence stays up until the assembly is on paper.

What is remaining, exactly — five items, three kinds

Kind 1: one genuinely open per-instance fact.

1. ★ — numeral distinctness mod the named prime (the attack's only prime input). Three routes, in order: (a) the radix congruence — does some small r ≥ 5 have ord_p(r) = 256 for the menu prime? One instant check; if yes, the attack is fully elementary, done. (b) If no: the conductor-256 Fermat-quotient route — frame proved (Bass/Ennola + h⁺(256) = 1), but its explicit integer set is unwritten. (c) The finite N₂ lattice certificate — a computation, which you said you don't want. If the named prime fails (a) and we don't finish (b), the attack tightness is conditional. And honestly: a certificate that is elementary for every split prime is provably adjacent to hard problems (short-vector counts in ideal lattices / Gauss periods of small subgroups) — that door is closed for principled reasons, not lack of effort.

Kind 2: one finite evaluation.

2. The ρ = ½ menu row's exact a*. The prize asks us to name δ* per row. That row sits on a bracket edge where the decision is ±1 bit — structurally undecidable, only the exact finite base census (conductor ≤ 512) settles whether a* = 4097 or 8193. Until computed (or derived in closed form via the exact fibre group — a plausible analytical route), that row's δ* is a two-case statement. ρ = ¼ and ⅛ are immune and already named: δ* = 1 − ρ − 4097/2^20.

Kind 3: mathematics that exists but isn't written.

3. The safety half as a theorem. The staircase's Bellman composition — free-step images along numerals, Lemma B's tie clause, uniform entry-dust constants — must be written once, end to end. No known gap; but this is exactly where surprises have historically lived.
4. The list-decoding half. The prize demands MCA and list decoding. "Same calculus, alignment multiplicity" is a proved-pattern sketch, not a written proof — both sides need the write-out (the attack transfers verbatim; safety adds O(log n)).
5. The paper: the four moves, the per-rate H(μ_ρ) bookkeeping for each menu row, the budget dictionary and rung-union paragraphs (now stated), small-n table, and optionally the Lean spine (~8 elementary lemmas).

The one-sentence verdict

The safety half will be unconditional once item 3 is written; the attack half is complete and elementary except for one per-prime fact (item 1) with an instant first check; one menu row awaits one finite evaluation (item 2); and the prize's second half (list decoding, item 4) is sketched but unwritten. If the named primes pass the radix check and the write-outs close without surprises, completing this list is the prize. If a named prime fails the radix check, the honest options are the Fermat-quotient write-out, the finite certificate, or a stated hypothesis — there is no fourth.
