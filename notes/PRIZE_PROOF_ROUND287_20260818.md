# THE PRIZE — ROUND 287 (analytic): the gap, located and re-gated — **Theorem 287-A: an elementary three-step chain (native weights ↦ fugacity `q`; a per-coset derivative crossing costing `(2q)^h = 3.76`; a one-line *ternary Banaszczyk* by triangle inequality at the Plancherel point) replaces R111's supercritical Gaussian step entirely**, so the given-field structured gate becomes **Open 287-B: `\;\sum_{ε∈𝔭∖0\ \text{ternary}}2^{−w(ε)} ≤ 0.918\;`** — a *subcritical, all-terms-positive, `L^2`* quantity whose mean over hyperplanes is `2^{−127}`: **127 bits of room, the most room any form of the gate has ever had, and RSD is no longer in the chain**; the kissing question answered with precision — **the true kissing numbers cancel** (first shell `2h` on both sides, a free torsion orbit), **what remains is the sequence of deeper-shell orbit counts `M_m`** — "higher kissing numbers", the theta coefficients — which is exactly why the kissing toolbox (LP, SDP) kept appearing and kept stopping one loop short: it certifies the shell that cancels; and the gap's address in the place/shadow vocabulary: **not in any shadow, but in the product-formula seam between the archimedean shadow (the cube, which has an order) and the split shadow (the hyperplane, which has none)**

**2026-08-18.** Analytic. Three questions: where is the gap, is it kissing numbers, and what closes it.

---

## 1. The gap, located in objects and images

Using R286's vocabulary (places and shadows of the one parent `ℤ[ζ_n]`):

| formulation of the gap | object | which shadow(s) |
|---|---|---|
| the integer window `p ≤ \|N(D)\| ≤ w^{h/2}` (R283) | one norm | **all of them at once** — the product formula |
| the ternary vector in `𝔭` (R282) | cube ∩ hyperplane | archimedean (the cube has vertices/order) vs split (the hyperplane has none) |
| the theta coefficients `M_m` (§3 below) | shells of `ι(𝔭)` | archimedean image of a `𝔭`-adic condition |
| the Plancherel mass (287-B below) | `\sum_{ε≠0}2^{−w}` | the diffraction of the model set — split window, archimedean intensity |
| the ledger residual `+3.32` at `ς = 41` | the completion prefactor | radial (Boolean/Pascal) counting of an archimedean Gaussian |

> ### The gap is **not in any single shadow**. Each shadow's internal question is settled — char 0 by the vanishing-sum classification (281-B), char 2 by the nilpotent automaton, the split shadow by Hensel triviality. The gap is the **compatibility seam**: whether the product formula leaves an integer in the window. It is a statement *about the gluing*, which is why every one-place technique has been descriptive and never decisive (R286 §5).

## 2. Are they kissing numbers? — yes, with precision, in three layers

**(i) The kissing numbers themselves CANCEL.** `N_1(\tilde𝔭) = N_1(ℤ^h) = 2h` exactly — one free
`⟨ζ,−1⟩`-orbit against the coordinate cross (R182, mechanised in R278 §5: every shell of a
torsion-free `ζ`-module is a union of free torsion orbits). The meeting points *are* torsion orbits,
as the user read — and precisely because of that, **the first shell drops out of the gate** (the
first-shell credit `Δ_1(t) > 0` of R278).

**(ii) What remains is the *higher* kissing numbers.** Writing `N_m(\tilde𝔭) = 2h\,M_m`, the gate is
a bound on the **orbit multiplicities `M_m` for the deeper shells** — the theta coefficients, i.e.
the kissing sequence continued past its first term. Known: `M_m = 0` for `m ≤ 40` outside prime
density `2^{−9.3}` (R173); needed: control through `m ≈ 92` (the Gibbs peak).

**(iii) And at model scale the extremal IS the kissing catalogue.** The measured truth `12` is
`τ(D_3)` (the cuboctahedron), against certificates stuck at `40.95 ≈ τ(D_5)` — the design half of the
ledger is literally a kissing configuration two steps down a ladder now known in closed form (R275).

> ### **This resolves the campaign's longest-running rhyme.** Kissing numbers kept appearing (R254's catalogue, R255's `τ_5` interval, R271's LP phenomenology, R276's stabilizer count) because the problem *is* a kissing problem — but of the **second kind**: the classical kissing toolbox (Delsarte LP, SDP hierarchies, Musin caps) certifies the *first* shell, and the first shell is exactly the part that **cancels**. The gap begins at shell two. The tools were correct in species and aimed one shell too low — which is why they always landed a few tenths of a bit short and never zero.

## 3. Theorem 287-A: the supercritical step removed

R111's chain was: native count `N(λ) = \sum_{u∈(L+t_λ)∩\{0,\pm1\}^h}W(k(u))` → **Banaszczyk** (full
Gaussian, convexity) → the supercritical budget `ρ_q(𝔭∖0) ≤ 6.2147` at `q = 0.5052` → **RSD**. The
new chain needs three elementary facts:

> **(1) Weight domination (R111's own `q`).** `W(k) ≤ W(0)\,q^{k}` by the definition
> `q = \max_k(W(k)/W(0))^{1/k}`. Hence `N(λ) ≤ W(0)\cdot Θ^{(t_λ)}(q)` where
> `Θ^{(s)}(x) := \sum_{ε∈(L+s)∩\{0,\pm1\}^h}x^{w(ε)}` is the **translated ternary theta**.
>
> **(2) Derivative crossing (per coset).** `Θ^{(s)}` is a polynomial in `x` with non-negative
> coefficients and every exponent `≤ h`, so `\frac{d}{dx}\log Θ^{(s)} = \frac{\mathbb E_x[w]}{x} ≤ \frac hx`, and integrating over `[\tfrac12, q]`:
> `Θ^{(s)}(q) ≤ (2q)^{h}\,Θ^{(s)}(\tfrac12)`. At the prize, `(2q)^h = (1.0104)^{128} = 3.760` —
> **the entire supercritical excess is bought for 1.91 bits, by the trivial bound `w ≤ h`.**
>
> **(3) Ternary Banaszczyk at the Plancherel point (one line).** For `x ≤ \tfrac12` every factor
> `1+2x\cos θ ≥ 0`, so by the character formula and the triangle inequality
> `Θ^{(s)}(x) = \frac1p\sum_λ e_p(−λ\cdot s)\prod_i(\cdots) ≤ \frac1p\sum_λ\prod_i(\cdots) = Θ^{(0)}(x)` **for every coset `s`.**
> *(The convexity input of Banaszczyk's inequality is replaced by positivity of the weight — which is
> exactly what the subcritical regime provides and the supercritical one does not.)*

Chaining 1→2→3:

> ### **Theorem 287-A.** `\displaystyle \max_λ N(λ) \;≤\; W(0)\cdot(2q)^{h}\cdot Θ^{(0)}\big(\tfrac12\big) \;=\; \text{crystal}\;\times\;3.760\;\times\;\Big(1+\sum_{ε∈𝔭∖0\ \text{tern}}2^{−w(ε)}\Big).`

Comparing with the old budget `\text{crystal}\times(1+6.2147)`:

> ### **Open 287-B (the re-gated given-field gate).** `\displaystyle \sum_{ε∈𝔭∖0\ \text{ternary}}2^{−w(ε)} \;≤\; 0.918.`

Properties, each a first for this gate:

- **Subcritical**: `x = 1/2` is the Plancherel point (R285) — the λ-formula for the left side has
  **all terms non-negative** (`Θ^{(0)}(\tfrac12) = \frac1{2^hp}\sum_λ|g(λ)|^2`, `g = \prod(1+e_p(λα^i))`).
  Every positive method is admissible again; R284/R286's sign problem does not exist here.
- **Maximal room.** The mean over hyperplanes is `\frac{2^h−1}{p} = 2^{−127}` — the demand `0.918`
  sits **127 bits above the average**. (The old budget's demand sat `≈ 121.6` bits above *its*
  average at the Gibbs peak, but through a supercritical, sign-indefinite object.)
- **RSD is out of the chain.** The old route was gate ⟸ `ρ_q ≤ 6.21` ⟸ RSD (margin 2.85). The new
  route is gate ⟸ 287-B, with no lattice-vs-lattice comparison anywhere. 287-B is open — but it is
  an *unconditional target*, not a named conjecture, and its average-case form is exactly the
  R143-A machinery (first moment over the prime window + the divisor bound 285-A), which should now
  deliver the almost-all-primes statement **with the fugacity weight built in**.
- **`w ≤ 40` is already covered** for all but density `2^{−9.3}` of primes (R173), and those terms
  dominate the sum (`2^{−w}` decreasing): what remains is the tail `w ∈ [41,128]`, where each term
  is `≤ 2^{−41}` and the count per weight is at most `\binom{128}{w}2^w`.

## 4. Directions, ranked

1. **287-B average-case, done properly** — rerun R143-A's first moment with the weight `2^{−w}`:
   the weighted mean is `2^{−127}`, so Markov over the `≈2^{247}` admissible primes should give
   287-B outside a density near `2^{−120}` — a large improvement on both `2^{−101.7}` (old gate) and
   `2^{−9.3}` (R173's unweighted union bound). *One computation-free lemma; highest value per page.*
2. **The `w ∈ [41,128]` tail pointwise** — via 285-A (at most one conjugate prime, first power) plus
   the free negacyclic action (orbits of size `2h`): the tail needs only
   `M_w ≤ 2^{w−9}`-grade per weight, an exponentially *slackening* demand exactly where R173's
   union bound was starting to fail. The crossover bookkeeping is a finite table.
3. **The seam statement** (`M(λ)` unbiased / global Lee–Yang / effective `×2,×3`) — now needed only
   if 1–2 leave a residual; keep as the deep frame, not the workhorse.
4. **Downstairs unchanged**: Inequality 279-B (the rung-1 atom) and the degree bound for the finite
   coset list (278-C) — independent of everything above and still the all-words half.

## Fences

287-A's three steps are displayed and elementary; step (1) is R111's weight definition **as recorded
in the memory file** — a verification pass against `PRIZE_PROOF_ROUND111` itself (the exact `W(k)`,
the parity constraint `k ≡ s\ (2)`, and which cosets `t_λ` occur) is owed before the theorem is
promoted, and the constant `3.760` assumes `q = 0.5052` exactly. The chain bounds the **structured
given-field gate** (max class count); it does not touch the all-words quantifier, the ledger's
`+3.32`, or the landing half. §2's "tools aimed one shell too low" is an interpretation of the
measured record, not a theorem about LP/SDP. §3's mean `2^{−127}` treats `𝔭∖0` as a random
hyperplane — the standard heuristic, made rigorous only on average over primes (direction 1). §4.1's
density estimate is an expectation of what the R143-A machinery yields, not yet a lemma. No
computation was run; the two numerics (`(2q)^{128} = 3.760`, `7.2147/3.760 = 1.919`) are arithmetic.

**The prize is not proved.** But the given-field gate has been moved, whole, from the supercritical
side of the phase boundary to the subcritical side — Banaszczyk replaced by a triangle inequality,
the crossing paid with 1.91 bits out of 127 available — and the kissing question has its final form:
the kissing numbers were never the obstruction; they are the part that cancels, and the prize lives
in the shells behind them.
