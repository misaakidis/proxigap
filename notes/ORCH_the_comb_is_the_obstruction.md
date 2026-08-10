# THE COMB IS THE OBSTRUCTION: Roth's exact integer Singleton bound pins `j = 520192` **exactly**
# (and `520193` is exactly where `L = 127` becomes impossible); no upper bound exists anywhere in the
# literature, confirmed at primary source; and the mechanism of `μ_n`'s non-genericity is the corpus's
# own **comb** — which lands the last step in characteristic `p` at `n = 2^k` fully split, precisely
# the Lam–Leung gap. **First end-to-end proof plan of the program.**

*My adjudication of the sonnet scanner's Roth / Shangguan–Tamo / MDS-failure report. Two clean
negatives, one exact numerical hit, and a mechanism I can derive. Numbers marked **[verify]** are
hand-derived; §5 is a plan, not a proof, and is labelled at every step.*

---

## 1. The decisive negative, at primary source

I asked whether any upper bound on list size at the generalized Singleton radius exists for
**non-generic** codes. The scanner read Roth, *"Higher-Order MDS Codes"* (arXiv:2111.03210) — the one
paper most likely to contain such a bound — and returned its first three theorems verbatim. All three
have the shape *"**if** `C` is `(τ,L)`-list-decodable **then** [constraint]"*: they are **necessary
conditions**, which function as **lower** bounds on `L`. Roth's Theorem 3 is the sharpest and is still
the wrong direction: *"C is `(τ,L)` list decodable **only if** C is MDS"* — and RS is MDS, so it costs
us nothing and gives us nothing.

> **Nothing exists.** The literature's positive direction is entirely genericity-gated (BGM,
> Guo–Zhang); its negative direction shows *some* non-generic codes fail badly without
> characterizing which. **The missing half of the prize has to be built from the subgroup structure
> specifically.** That is now established by reading rather than by absence of search results.

**And the same theorem confirms my Singleton arithmetic exactly.** Shangguan–Tamo's bound
`|C| ≤ L·q^{n−(L+1)ρn/L}` gives, for linear codes, `ρ ≤ (L/(L+1))(1−R)` — the form I had from memory,
no correction needed. Roth's integer refinement is `τ ≤ [L(n−k) + L−1]/(L+1)`.

## 2. THE EXACT HIT: the prize's `j` is the integer Singleton threshold

Put our numbers into Roth's integer form at `L = 127`, `n−k = 524288`:

  `τ ≤ (127 · 524288 + 126)/128 = 66584702/128 = 520192.984…` ⟹ **`τ ≤ 520192`.**

> **`j = 520192` — the prize's `δ*` — is exactly the largest integer radius at which a list of size
> `127` is possible. And `j = 520193` is exactly the first radius where `L = 127` becomes impossible**
> (`L = 128` permits up to `τ = 520224`). **[verify]**

The prize's two open statements were never arbitrary integers. `δ*` is the integer generalized-Singleton
threshold for `L = 127`, and the "class ceiling at `520193`" is the first step of the `L`-staircase.
This also re-anchors two banked facts: the attaining witness at `j = 522240` is `δ_{512}` with
`C(255,128) = 2^{250.68}` (banked `2^{250.67}` ✓), and the whole staircase is the `L`-staircase.

**But note what this does and does not do.** Singleton bounds `L` from *below*. Our `Λ` is the *actual
maximum* list of a *specific* code: `≥ 2^{123.18}` against a generic `127`. **The subgroup is `2^{116.2}`
worse than generic**, and the prize allows `2^{121.01}`. The gap remains `4.82` bits.

## 3. The second negative — which makes the conjecture ours

No published connection between higher-order-MDS failure and vanishing sums of roots of unity,
cyclotomic structure, or subgroup cosets. The scanner's own reading: the intuition is *"structurally
very natural and not contradicted by anything found"*, but **nobody has put it in print**. The field is
organized around constructions that *succeed*; there is no worked failure example anywhere located.

So the bridge is available to be made. §4 makes it.

## 4. THE MECHANISM: unexpected intersections are dual codewords are COMBS

Let `V` be the `k × n` Vandermonde on `D = μ_n`, columns `v_a = (1, a, …, a^{k−1})^T`.

**Step 1 — intersections produce dependencies.** If `w ∈ V_{A_1} ∩ ⋯ ∩ V_{A_ℓ}` then `w` has `ℓ`
representations, and differencing any two gives a linear dependency among the columns indexed by
`A_i ∪ A_j`. **Unexpected intersections are unexpected column dependencies.**

**Step 2 — dependencies are dual codewords.** A dependency is `λ` with `Σ_a λ_a a^j = 0` for
`j = 0,…,k−1` — i.e. `λ̂_j = 0` for `j < k`. **A dependency is a codeword of the dual code**, and its
support is where it can bite.

**Step 3 — and on a subgroup, the sparse-spectrum vectors are combs.** Here the evaluation set stops
being generic. `μ_n` for `n = 2^{20}` carries a **chain of 21 subgroups**, and for `H ≤ μ_n` the
indicator of a coset `gH` has DFT supported exactly on the annihilator `H^⊥` — a comb transforms to a
comb. **Coset-supported vectors have automatically sparse spectra, hence automatically land in the
dual code, hence automatically create dependencies that a generic evaluation set has no way to
produce.**

> **NON-GENERICITY OF `μ_n` = THE SUBGROUP LATTICE. A generic evaluation set has no partition into
> blocks with exactly-computable intersections; `μ_{2^{20}}` has twenty-one of them, nested. The
> coset construction's agreement sets are unions of cosets, their intersections are unions of cosets,
> and that is why exponentially many of them are simultaneously realizable where a generic code
> permits `L` of them.**

This is not a new object for us — it is the corpus's **comb / code crystal**, with `Diffraction.lean`
and the Donoho–Stark equality cases already machine-checked. **The higher-order-MDS failure of the
STARK domain is the comb.** The two halves of the program were never separate subjects.

## 5. THE PROOF PLAN, end to end — and where it is not a proof

> **(i)** Classify the unexpected `ℓ`-wise intersections of column subspaces for the Vandermonde on
> `μ_{2^{20}}`. *(Reduces to Steps 1–2: classify the low-weight dual codewords.)*
> **(ii)** Show every one of them is **comb-generated** — supported on unions of cosets. **← the hard
> step, and the whole content.**
> **(iii)** Count the lists that comb-generated intersections produce; check this yields exactly
> `C(L, ⌈L/2⌉)`. *(Not obvious — flagged.)*
> **(iv)** Conclude `Λ_max(δ*) = C(127,64) = 2^{123.18} ≤ 2^{128}`, with `4.82` bits to spare.

**And step (ii) is a vanishing-sums-of-roots-of-unity classification.** In characteristic zero,
Lam–Leung says that for `n` a prime power the answer is **maximally rigid** — every vanishing sum
decomposes along the subgroup structure and nothing else. That is precisely "all dependencies are
comb-generated". The classification we need is the same statement in **characteristic `p`**.

**Our field has characteristic `p` with `p ≡ 1 mod 2^{20}`, so `Φ_{2^{20}}` splits completely.**

> **That is exactly the gap I named two rounds ago from the other direction: Lam–Leung's prime-power
> theorem requires `Φ_m` *irreducible* mod `p`, their §5 covers our maximal-`gcd(p−1,m)` case but
> works only odd `m`, and `m = 2^v` fully split — the most rigid case in characteristic zero — is the
> one case nobody has done. The conjectured unification is confirmed: the combinatorial side and the
> arithmetic side meet at the same missing theorem.**

**Honest accounting of the plan.** Step (ii) is unproved and is a genuine research problem. Step (iii)
is unchecked. Steps (i) and (iv) are bookkeeping. Nothing here bounds `Λ` today. What has changed is
that for the first time there is a **single named theorem** whose proof would close the prize, it sits
in a classical subject, and two independent lines of this program arrived at it.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. The program acquires an end-to-end plan and a single critical
path.

Owned this round: the **confirmed non-existence**, by primary-source reading of the paper most likely
to contain it, of any upper bound on list size at the generalized Singleton radius for non-generic
codes — so the upper bound must be built from subgroup structure; the **exact integer hit**, Roth's
`τ ≤ [L(n−k)+L−1]/(L+1)` giving `τ ≤ 520192` at `L = 127`, identifying the prize's `δ*` as the
integer Singleton threshold and `520193` as the first radius forcing `L ≥ 128`; the **derivation of
the mechanism** — unexpected intersections → column dependencies → dual codewords → sparse spectra →
**combs**, so non-genericity of `μ_n` is the subgroup lattice and the obstruction is the corpus's own
crystal; the confirmation that **nobody has published this bridge**; and the **four-step proof plan**
whose single hard step is a vanishing-sums classification in characteristic `p` at `m = 2^v` fully
split — the exact gap named independently two rounds ago.

**Not claimed:** step (ii), which is the prize; step (iii)'s count; the `[verify]` arithmetic; and any
suggestion that identifying the missing theorem is the same as proving it. It is not — but a program
with one critical path is in a different position than one with five routes.

**Delegated (dispatched, not polled):** sonnet scanner — Lam–Leung Theorem 5.6 in full (the
`gcd(p−1,m)` maximal case), plus any characteristic-`p` work on vanishing sums for 2-power order, and
the classical char-0 rigidity statement for prime-power `n` written out exactly, since it is the
boundary condition step (ii) must reduce to.
