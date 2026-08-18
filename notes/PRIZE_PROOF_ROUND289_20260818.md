# THE PRIZE — ROUND 289 (analytic): the horizon program assessed — the user's direction is correct and formalisable: **at rung 0 everything is exact in the strongest sense** (the horizon is *syndrome-blind*: `N_{≤ n−k}(s) = \binom{n}{n-k}` for **every** syndrome — max = mean as an identity; its partition function is 2-sparse, `\prod_{t∈μ_n}(1+xt) = 1−x^n`; and it is a **perfect monopole**: all moments vanish, with power sums = the Fourier coefficients of the indicator, so complementation is negation); **`n = 2^v` is exactly the domain where the horizon's sparsity descends the whole tower** (every cyclotomic factor of `z^n−1` has `ℓ^0`-weight 2 iff `n` is a 2-power — and the *first* non-sparse cyclotomic is `Φ_3`, which **is** R282's kernel: `1+2\cos θ = e^{−iθ}Φ_3(e^{iθ})`, so the seam is the weight-2 world probed by the first weight-3 object — `×2,×3` re-derived from sparsity classes); the **transfer laws to rungs 1 and 2 are exact and classical** — descent = finite differences off the horizon (the rung is the *order of contact*), and the coset counts at every rung are the **Krawtchouk transform of the exactly-known MDS dual weight distribution**, with horizon constancy = partial-Krawtchouk vanishing at the dual distance; and the honest stall: **the transfer preserves the law and the mean, never the maximum** — one rung down, the horizon's pointwise identity becomes an `L^∞` bound on an explicit character sum over `(k{+}1)`-subsets, which is the seam, met from a fourth direction

**2026-08-18.** Analytic. Instruction: all properties are clear at the horizon — rung 0, `ℓ^0` — solve
there and transfer to rungs 1 and 2. Assessment: right, and here is exactly how far it carries.

---

## 1. What is exactly true at the horizon (four identities)

**(H1) Syndrome-blindness.** For `|T| = n−k` the matrix `H_T` is square and invertible (MDS), so for
*every* syndrome `s` and every such `T` there is exactly one error supported in `T`:

> `N_{≤ n-k}(s) \;=\; \binom{n}{\,n-k\,}` **for every `s`** — the maximum equals the mean *as an
> identity*, not as a bound. The horizon is the unique rung where the adversary's choice of word is
> literally invisible.

**(H2) The 2-sparse partition function.** `\displaystyle\prod_{t∈μ_n}(1+xt) = 1-(-x)^n = 1-x^n` (`n`
even): the generating function of *all* elementary symmetric functions of the full domain has
`ℓ^0`-weight **2**. Equivalently `e_j(μ_n) = 0` for `1 ≤ j ≤ n−1`. Every divisor pairs with its
complement through this sparse master: `P_T\,P_{T^c} = z^n − 1`.

**(H3) The perfect monopole.** `p_j(μ_n) = \sum_t t^j = 0` for `n \nmid j`. Hence
`p_j(T) = −p_j(T^c)` for `1 ≤ j ≤ n−1` — **in Newton (power-sum) coordinates, complementation is
negation** — and, sharper: `p_j(T)` is the `j`-th **Fourier coefficient of the indicator `1_T`** on
`ℤ/n`. The horizon is the origin of moment space; the crystal is the coordinate subspace
`\{p_{\mathrm{odd}} = 0\}`; a set with *all* moments zero is `∅` or `μ_n` (constant Fourier
transform). From outside the circle, the whole domain is one point of charge `n` — the multipole
expansion truncates completely.

**(H4) The cube behind it.** `\log P_T = \sum_t 1_T(t)\log(z−t)` is **linear in `1_T`**: the divisor
variety is the image of the Boolean cube under `\exp∘(\text{linear})`. The vertices are the subsets,
the horizon is the all-ones vertex, the cube's antipodal map is complementation = (H3)'s negation.

## 2. Why this domain: the horizon's sparsity descends the tower

> ### **Lemma 289-A.** Every cyclotomic factor of `z^n−1` has `ℓ^0`-weight `≤ 2` **iff `n` is a power of two** (`Φ_1 = z−1`, `Φ_{2^j} = z^{2^{j-1}}+1`; any other `d` contributes `Φ_d` of weight `≥ 3`, e.g. `Φ_3 = z^2+z+1`, `Φ_p = ` all-ones).

So the prize's domain is *exactly* the one where (H2)'s sparsity is hereditary: the fold
factorisation `z^n−1 = (z^{n/2}−1)(z^{n/2}+1)` iterates with **every factor of weight 2, all the way
down**. The free structures are the shadows of these sparse factors — the constant term gives the
pancakes/phase pencil, `z^{n/2}+1` gives the fold and the crystal — and R281-A (only antipodal
vanishing sums) is the arithmetic face of the same fact (`\{1,…,ζ^{n/2-1}\}` a basis *because* the
tower is binomial).

**And the first failure of sparsity is the seam's other prime.** The smallest `d` with
`\mathrm{wt}(Φ_d) = 3` is `d = 3` — and `Φ_3` is *literally* the kernel of the ternary count:

> `1 + 2\cos θ \;=\; e^{−iθ}\big(1 + e^{iθ} + e^{2iθ}\big) \;=\; e^{−iθ}\,Φ_3(e^{iθ}).`
>
> ### R282's Dirichlet factor **is the third cyclotomic on the circle**; its zeros are `μ_3` because they are the roots of `Φ_3`. The digit set `\{0,\pm1\}` is the prime 3's object (three digits), the domain is the prime 2's object (all factors binomial), and **the seam is the interaction of the first two sparsity classes of cyclotomic polynomials** — the `×2,×3` of R283, re-derived a third way, now from `ℓ^0` alone.

## 3. The transfer laws (exact, both)

**(T1) Descent = finite differences; the rung is the order of contact.** R278's dichotomy
(`Λ(P_{A∪\{y\}})` affine in `y`) is the first divided difference of the horizon identity; R279's
involution is the second. Rung `a` is the `a`-th infinitesimal neighbourhood of the horizon in the
family of shells, and "one free condition = one rung" (278-C) says **the horizon's normal direction
contains exactly one torsion line** — the tangent statement of the whole campaign.

**(T2) The Krawtchouk law: the fluctuation at every rung is explicit.** Let
`N_w(s) := \#\{e : \mathrm{wt}(e) = w,\ He = s\}`. Fourier over the syndrome group: as `v` ranges over
`𝔽_p^{n−k}`, `u = H^{\!\top}v` ranges over the **dual code** `𝒞^⊥`, and
`\sum_{\mathrm{wt}(e)=w}ψ(u·e) = K_w(\mathrm{wt}(u))` (the `p`-ary Krawtchouk). Hence, exactly:

> `\displaystyle N_w(s) \;=\; \frac{1}{p^{\,n-k}}\sum_{u∈𝒞^⊥} ψ(-\langle\cdot\rangle)\,K_w(\mathrm{wt}(u))` — **the coset counts at every rung are the Krawtchouk transform of the dual weight distribution**, and for MDS the dual is MDS `[n, n−k, k+1]` with *classically explicit* weight enumerator.

Two corollaries that frame the whole program:

- **Horizon constancy is a Krawtchouk vanishing.** (H1) ⟺ `\sum_{w ≤ n−k}K_w(j) = 0` for every dual
  weight `j ≥ k+1` — the partial Krawtchouk sums vanish exactly at the dual distance. The horizon is
  blind because the dual code is *too heavy to be seen* by shells that deep.
- **The rung-1 fluctuation is carried by the dual minimum weight.** One shell down, the surviving
  terms are the dual codewords of weight `k+1` — which for RS on `μ_n` are indexed by
  `(k{+}1)`-subsets `U` (unique up to scale, MDS). So the rung-1 max-fiber is the `L^∞` norm over
  syndromes of an **explicit character sum over `(k{+}1)`-subsets of `μ_n`** — the same species as
  the seam, reached from the horizon side. *(This is R239's Parseval `N ≤ \sqrt{P_2}` upgraded to
  the full Fourier law: R239 was the `L^2` shadow of (T2).)*

## 4. The assessment (where the program carries, where it stalls)

> ### **The direction is correct**: the horizon is exactly solvable in the strongest sense, the transfer laws to rungs 1 and 2 are exact and classical, and the campaign's descent (R278), fold (192-A), Parseval (R239) and pancake/crystal structures are all *shadows of horizon identities* pushed one or two rungs down. **What the transfer preserves is the law and the mean. What it does not preserve is the maximum.** (H1) is a pointwise identity; after one finite difference it becomes an `L^∞` question about an explicit exponential sum — and `L^∞` control is precisely what no transfer can carry, because differentiation kills constants: *the horizon's exactness is the statement that the fluctuation is zero, and one rung down the fluctuation is the whole problem.*

So the horizon program terminates, honestly, at the seam — met now from a **fourth** independent
direction (after the Gibbs/fugacity route, the projective pencil, and the trace-formula sign). Its
net new yield this round: the transfer *law* (T2) in closed form (worth keeping for the ledger — the
mean and `L^2` of every rung-shell count are now one formula), Lemma 289-A's characterisation of the
domain, and the `Φ_3` identity that derives `×2,×3` from sparsity classes alone.

**What I would extract from it as working tools:**

1. **Moment coordinates for the ledger.** (H3) makes complementation and the crystal *linear*; the
   R268 ledger's strata are unions of coordinate conditions in `p`-coordinates. Worth one rewrite
   pass: the `+3.32` residual's completion mass in Newton coordinates, where the fold is exactly
   `p_j ↦ p_{2j}`.
2. **The dual-minimum-weight form of rung 1** (T2's second corollary) as the cleanest statement to
   attack 279-B with: the inequality `Q ≥ \frac{m-1}{n}P` is a statement about that explicit
   `(k{+}1)`-subset character sum, and the horizon side supplies its exact mean and `L^2`.
3. **The sparsity-class principle** as the selection rule: any future technique must distinguish
   weight-2 cyclotomics from `Φ_3` — anything blind to that distinction (all `L^2` methods are)
   rediscovers the mean.

## Fences

(H1)–(H4) and Lemma 289-A are displayed one-line proofs (MDS invertibility; the product over `μ_n`;
Ramanujan/geometric sums; `Φ_d` weights — `\mathrm{wt}(Φ_d) ≥ 3` for `d` with an odd prime factor is
checked via `Φ_p` all-ones and `Φ_{2^am}(z) = Φ_m`-composed forms, flagged for a one-line write-out
at promotion). (T2) is standard Delsarte-type Fourier duality, re-derived here in our normalisation;
the MDS dual weight enumerator is classical (citation owed); **nothing in (T2) bounds a maximum** —
it gives the law, the mean, and the `L^2`, which is exactly the claim made. The `Φ_3` identity is a
two-line computation. The "fourth direction to the seam" is an architectural statement, not a
theorem. No computation was run.

**The prize is not proved.** But the user's horizon is now a theorem-grade organising principle: rung
0 is the one place where the maximum *is* the mean, the prize's domain is the one domain whose
horizon is sparse all the way down, the transfer laws are exact — and the reason the prize is hard
is that the one thing a transfer law cannot transfer is a supremum.
