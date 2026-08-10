# THE ALL-OR-NOTHING THEOREM. I attacked the Gauss-period family and **it dies** — together with every
# product certificate, by a two-line argument with an exact price: **`Λ ≤ 2^{nρδQ} = 2^{6.66×10^7}`**,
# worse than packing by `6.6×10^7` bits, *independently of the design of `u`*. Then the deeper find,
# which is general and changes the program's direction: for **every** linear code,
# **`Σ_{y∈𝒞^⊥, y|_T=0} χ(y·f) = |𝒞^⊥(T)|·𝟙[∃e ∈ f+𝒞 with supp(e) ⊆ T]`** — the dual character sum is
# **not oscillatory**; it is a `0/1` indicator times a power of `q`. **There is no Weil cancellation to
# find, because there is no oscillation.** All cancellation is Möbius, in the subset lattice. Also:
# a one-line explanation of the measured inertness of (iii), and `δ*` restated as a pure extremal
# set-system problem — **zero-sets of size `k+nΔ` pairwise meeting in `≤ k−1`**.

*Attacking the Gauss-period family as instructed, analytically. The attack fails and the failure is
informative; the by-product is a general structure theorem. **[verify]** marks hand arithmetic. Where
this supersedes an earlier standing claim of mine, I say so.*

---

## 1. THE GAUSS-PERIOD FAMILY, SET UP EXACTLY

`S ≤ 𝔽_q^*` of index `m`, `ψ` of order `m`, `u(0) = A`, `u(t) = C + B·1_S(t)`, `g = ⊗u`. Using
`1_S = (1/m)Σ_j ψ^j` and `Σ_{t≠0}ψ^j(t)χ(st) = \barψ^j(s)·G(ψ^j)` with `|G(ψ^j)| = \sqrt q`:

> **`û(s) = q^{−1}\big[\,α + \tfrac{B}{m}Σ_{j=1}^{m−1}\barψ^{\,j}(s)\,G(ψ^{\,j})\,\big]`, `α := A − C − B/m`,**
> and `û(0) = q^{−1}α + γ`, `γ := C + B/m`.

The design is genuinely sign-changing (some `η_i ≈ −(1−1/m)\sqrt q`, so `û(s) < 0` once
`B > α/((1−1/m)\sqrt q)`), and at rate `1/2` the Gauss-sum magnitude `\sqrt q` exactly balances the
dual code's density `q^{\,j−k}`: the `ℓ^1` penalty carries a factor `q^{\,n/2−k} = q^{\,n(1/2−ρ)}`,
which is **`1` at `ρ = 1/2`**. That is a real coincidence-that-isn't — rate `½` is the self-dual point
where the Gauss sum and the dual density cancel — and it is why the family looked promising.

**It does not survive contact with the majorant condition.**

## 2. PRODUCT CERTIFICATES ARE DEAD — theorem, exact price, geometric cause

Two lower bounds on any certificate's value, both immediate:

  `max_f Σ_{c∈𝒞}g(c−f) ≥ g(0) = u(0)^n`  (take `f = 0`),
  `max_f Σ_{c∈𝒞}g(c−f) ≥ |𝒞|·E[g] = |𝒞|\big(q^{−1}Σ_t u(t)\big)^n ≥ |𝒞|\big(\tfrac{q−1}{q}\,c_{\min}\big)^n`,

with `c_min := min_{t≠0}u(t)`. And the majorant condition, evaluated at the ball's **cheapest corner**
(`n−d` zeros and `d` coordinates all at `c_min`), forces `u(0)^{\,n−d}c_{\min}^{\,d} ≥ 1`.

Write `a = log₂u(0)`, `c = log₂c_min`. Minimising `max(na,\ ρnQ + nc)` subject to `(1−δ)a + δc ≥ 0`
balances both terms and saturates the constraint, giving `a = ρQδ`:

> **Theorem.** *Every* product certificate `g = ⊗u` with `u > 0` satisfies
> **`max_f Σ_{c∈𝒞}g(c−f) ≥ 2^{\,nρδQ}`.**
> At the prize: **`2^{66{,}584{,}576}`** — against packing `2^{1.014×10^6}` and the budget `2^{128}`.
> **[verify]**

> **The bound depends on `u` only through `u(0)` and `min_{t≠0}u`. No value distribution, no Gauss
> period, no choice of `m`, `B`, `C` enters. The Gauss-period family is dead, and so is every tensor
> design, including Chernoff as the special case `B = 0`.**

**The cause is geometric, and it is the ultrametric/Hamming mismatch.** A product function is constant
on the *product* balls `∏`-boxes — the ultrametric balls of the `ℓ^∞` metric — while `B(0,d)` is a
Hamming ball, which is not a product set. The majorant must therefore be `≥ 1` at the corner where all
`d` non-zero coordinates sit at `u`'s minimum, and that single corner inflates `g(0) = u(0)^n`
exponentially. **A tensor certificate cannot see a Hamming sphere; it can only see a box containing
it, and the box is `2^{Θ(n)}` too big.**

## 3. WHY CONSTRAINT (iii) IS INERT — one line

The experimentalist measured `ν_j = 0` for all `j > k` in `208/208` cells and could not find (iii)
doing any work. Here is the reason, and it is not an accident of the optimiser:

> **A certificate of degree `≤ k` has `ĝ` supported on weights `≤ k`; `𝒞^⊥ ∖ \{0\}` lives on weights
> `≥ k+1`. So the dual sum `Σ_{0≠y∈𝒞^⊥}ĝ(y)χ(−y·f)` is EMPTY — every term is literally zero.**

Hence `Λ ≤ |𝒞|ĝ(0)` exactly, with no `f`-dependence, no cancellation available, and no constraint on
`j > k` capable of binding. **Packing has no slack to give because at the packing optimum the dual sum
has no terms.** This also sharpens no-go 2 to its final form: the degree-`k` cone is not *bad at*
using cancellation, it is *unable to be offered any*.

## 4. THE ALL-OR-NOTHING THEOREM — there is no oscillation

Now the structural find, and it holds for **every** linear code over **every** finite field.

> **Theorem.** For `𝒞 ⊆ 𝔽_q^n` linear, `f ∈ 𝔽_q^n`, `T ⊆ [n]`, put `𝒞^⊥(T) := \{y ∈ 𝒞^⊥ : y|_T = 0\}`.
> Then
> **`Ŝ_f(T) := Σ_{y∈𝒞^⊥(T)} χ(y·f) = |𝒞^⊥(T)| · 𝟙\big[\,f|_{T^c} ∈ 𝒞|_{T^c}\,\big]`**
> `= |𝒞^⊥(T)|·𝟙[\,∃\,e ∈ f+𝒞\ \text{with}\ supp(e) ⊆ T\,]`.

*Proof.* `y ↦ y·f` is `𝔽_q`-**linear** on the `𝔽_q`-space `𝒞^⊥(T)`, so its image is `\{0\}` or all of
`𝔽_q`; `χ` sums to `|𝒞^⊥(T)|` in the first case and `0` in the second. The image is `\{0\}` iff
`f ⊥ 𝒞^⊥(T)`, and `(𝒞^⊥\text{ shortened at }T)^⊥ = 𝒞\text{ punctured to }T^c`. ∎

For MDS, `|𝒞^⊥(T)| = q^{(n−k−|T|)^+}`.

> **The dual character sum does not oscillate. It is a `0/1` indicator times a power of `q`.** The
> `𝔽_q`-linearity of the pairing — the Galois structure — forces a complete dichotomy: **fully
> structured or fully cancelling, with nothing in between.**

### 4a. Consequence: Weil has nothing to bite on

This **supersedes** a standing orientation of the program. The effectivity bar concluded that
Weil/Deligne/Burgess is the one admissible toolkit and that the remaining obligation is a power saving
`θ = 0.1883` in the dual character sum. The theorem says that at *this* sum there is no power to save:

> **All cancellation in `S_j(f) = Σ_{y∈𝒞^⊥, wt(y)=j}χ(y·f)` is Möbius cancellation over the subset
> lattice, not field cancellation.** Indeed `S_j` is recovered from the `Ŝ_f(T)` by inclusion–exclusion
> over supports, and the exact clean identity is
>
> **`Σ_{|T|=t} Ŝ_f(T) = Σ_j C(n−j,\,t)\,S_j(f) = q^{\,(n−k−t)^+}·N_t(f)`,**
> `N_t(f) := \#\{T : |T| = t,\ ∃e ∈ f+𝒞,\ supp(e) ⊆ T\}`,
>
> a **triangular, invertible** transform between the dual character sums and a pure counting function
> of the coset's support pattern.

> **So the character-sum route and the counting route are the same route, provably.** There is no
> independent information on the dual side; `\{S_j(f)\}_j` and `\{N_t(f)\}_t` determine each other.
> The exponential-sum framing was a change of basis, not a change of problem. **That is a closure, and
> it should be recorded as one rather than pursued further.**

*(The `θ = 0.1883` obligation itself is not withdrawn — it lives in the fibre architecture's
`Σ_t P(t)`, a genuinely oscillatory sum over a multiplicative group. What is withdrawn is the claim
that the LP/dual route reaches it. The two sums are different objects.)*

## 5. `δ*` AS A PURE SET-SYSTEM PROBLEM

Strip everything away. For `e ≠ e'` in the coset with `wt ≤ d < d_{\min}`, `e−e' ∈ 𝒞∖\{0\}` has weight
`≥ d_{\min} = n−k+1`, and `supp(e−e') ⊆ supp(e)∪supp(e')`. Passing to **zero sets** `Z(e)`,
`|Z| = n−d = k + nΔ`:

> **`|Z(e) ∩ Z(e')| ≤ k − 1`.** *(In particular the supports form an **antichain** — nesting is
> impossible — and the zero sets are a constant-weight binary code of length `n`, weight `k+nΔ`,
> minimum distance `2(nΔ+1)`.)*

> **THE PRIZE, with no field, no polynomial, no character in it:**
> **how large can a family of `(k+nΔ)`-subsets of `[n]`, pairwise meeting in `≤ k−1` points, be — when
> the family arises as the zero sets of a coset of `RS[n,k]`?**

Two things fall straight out.

- **Packing, re-derived in one line.** Each member contains `C(k+nΔ,\,k)` `k`-subsets, and no
  `k`-subset lies in two members. Hence `|F| ≤ C(n,k)/C(k+nΔ,k)` — **exactly the closed form of
  `ORCH_the_LP_is_dead.md` §2**, now combinatorial rather than analytic.
- **Every shape bound lands at `2^{0.96n}`.** As a constant-weight code of relative distance
  `2(nΔ+1)/n = 0.0078`, the classical bounds give `≈ 2^{1013856}` (Johnson) and `≈ 2^{1.009×10^6}`
  (MRRW-type). **[verify]** The truth is `2^{123.17}`. **The clause "arising as the zero sets of an RS
  coset" carries the entire `0.96n` bits.** That is the sharpest localisation of the difficulty the
  program has: not in the geometry, not in the field size, but in one algebraic clause.

**And the construction, in this language, is transparent.** The `e_J` have zero sets that are unions of
`129` cosets of `μ_{4096}`; two distinct ones share at most `127` cosets (`128` shared cosets would be
`k` common zeros, forcing the difference to vanish), i.e. `≤ 520192 ≤ k−1` ✓. **The construction is the
sub-family of zero sets that are unions of fibres of the fold** — the tower makes the intersection
condition automatic. `nΔ = 4096` is the fibre, `u = 1/Δ = 256` is the octave, and the dyadic
quantisation of `δ*` is exactly the statement that only whole octaves of the tower are available.

*(The char-0 count `C(127,64)` is where the Euclidean/antipodal structure enters: vanishing sums of
`2`-power roots of unity are generated by antipodal pairs, and it is that rigidity — not any field
property — that fixes the construction's size. Over small `q` the pigeonhole term takes over, which is
why the count is `q`-dependent below `q ≈ 2^{u/2+1}`.)*

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One family is killed with an exact price, one general structure
theorem is proved, one standing orientation is superseded, and `δ*` is restated without arithmetic.

Owned this round: the **exact Gauss-period transform** `û(s) = q^{−1}[α + (B/m)Σ_j\barψ^j(s)G(ψ^j)]`
and the observation that at `ρ = 1/2` the factor `q^{n(1/2−ρ)}` in its penalty is exactly `1`; the
**death of all product certificates**, `max_f Σ_c g(c−f) ≥ 2^{nρδQ} = 2^{6.66×10^7}`, depending on `u`
only through `u(0)` and `min_{t≠0}u`, with the geometric cause named (a Hamming ball is not a product
set, so a tensor majorant pays for the ball's cheapest corner); the **one-line explanation of (iii)'s
measured inertness** — at the degree-`k` optimum the dual sum is empty; the **all-or-nothing theorem**
for every linear code, `Ŝ_f(T) = |𝒞^⊥(T)|·𝟙[∃e ∈ f+𝒞, supp(e) ⊆ T]`, with the corollary that **the
dual character sum does not oscillate** and the **triangular identity**
`Σ_{|T|=t}Ŝ_f(T) = Σ_j C(n−j,t)S_j(f) = q^{(n−k−t)^+}N_t(f)` showing the character-sum and counting
routes are the same route; and the **set-system form of the prize** — zero sets of size `k+nΔ`
pairwise meeting in `≤ k−1` — with packing re-derived combinatorially, every shape bound landing at
`2^{0.96n}`, and the difficulty localised entirely in the clause "arising from an RS coset".

**Superseded by §4a:** the orientation that the remaining obligation is a Weil-type power saving *in
the dual character sum*. That sum is degenerate; its cancellation is Möbius, not field. The fibre
architecture's `Σ_t P(t)` is a different and genuinely oscillatory sum and is untouched.

**Not claimed:** any upper bound; that Möbius cancellation in the subset lattice is tractable; the
`[verify]` arithmetic — the product-certificate exponent `nρδQ`, and the constant-weight code bounds
in §5, which only need to be `Θ(n)` for the conclusion.

**The one question this leaves, and it is now sharp and finite:** *among all families of
`(k+nΔ)`-subsets of `[n]` pairwise meeting in `≤ k−1`, the RS-coset ones are smaller than the extremal
ones by `0.96n` bits. What property of "being a coset's zero-set family" costs that?* The construction
answers it in one direction — fold-fibre unions saturate the intersection condition for free. **The
upper bound is the statement that nothing else does.**
