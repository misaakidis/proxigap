# THE TRACE OF ONE UNIT: the whole fibre problem is Galois theory — `X_p + 1 = (3^m + 2m·Tr_{K/ℚ}(ε_p))/p`
# for a SINGLE canonical unit `ε_p` of the period field, whose conjugates are the `P(t)`, whose house
# is `B`, whose Mahler measure is the positive log-mass, and whose trace-integrality RE-DERIVES
# `256 | X_p`. The moments live on the arcsine law on `[−1, 3]` (that is what A002426 is), whose two
# endpoints are the alphabet and the antipode. And the binary tree is the 2-tower of `Gal(K/ℚ)`:
# admissibility `v₂(p−1) ≥ 21` is a TREE-DEPTH condition, and the trace is a fold cascade.

*Answering "A002426 — do we also have the binary tree / ultrametric / hyperbolic disk? what about
Galois theory?" The answer to the Galois question is the strongest crystallization the program has
had; the tree answer transports a banked frame onto the Galois side; the A002426 answer is exact.
**[verify]** marks hand arithmetic.*

---

## 1. A002426, placed exactly: the arcsine law on `[−1, 3]`

Our per-coordinate factor is `X = 1 + 2cos θ` with `θ` uniform. Change of variables:

> **`X` has density `1/(π√((3−x)(x+1)))` on `[−1, 3]` — the arcsine law — and the central trinomial
> coefficients `T_k` are exactly its moments.** That is what A002426 *is* for us: the moment sequence
> of the factor distribution. **[verify]**

The generating function `1/√(1−2x−3x²)` has its two singularities at `x = 1/3` and `x = −1`:

> **the radius `1/3` is the alphabet (growth `3^k`), and the second singularity at `−1` is the
> antipode** (the alternating sub-leading term). The two actors of the whole program — `3` from the
> alphabet, `−1` from antipodal pairing — are the two branch points of the moment generating
> function. The endpoints of the support are where `λ = log|X|` hits `+log 3` (the cap) and the
> `Φ_3` pole (the thirds).

## 2. THE GALOIS CRYSTALLIZATION: the fibre count is the trace of one unit

Work with the symmetrized factor `f_a := ζ_p^{−a} + 1 + ζ_p^{a} = 1 + 2cos(2πa/p)` — a real
algebraic integer and a unit (monomial times the cyclotomic unit `(1−ζ^{3a})/(1−ζ^a)`). Define

> **`ε_p := P(1) = ∏_{i=0}^{m−1} f_{x^i} ∈ 𝒪_K^×`** — a single canonical **unit of the
> Gaussian-period field `K`** (it is `H`-invariant since `f_{−a} = f_a` and `x^m = −1`), with
> `N_{K/ℚ}(ε_p) = ±1` (from `∏_{t≠0}P(t) = 1`).

Then, with `σ_t ∈ Gal(ℚ(ζ_p)/ℚ) ≅ 𝔽_p^×` restricted to `Gal(K/ℚ) ≅ 𝔽_p^×/H`:

> **`P(t) = σ_t(ε_p)` — the values of `P` on cosets are exactly the conjugates of the one unit
> `ε_p`.** Summing over the Galois group:
>
> **`X_p + 1 = ( 3^m + 2m · Tr_{K/ℚ}(ε_p) ) / p`.**
>
> **The prize's hard half is an upper bound on the traces of one canonical family of units, one per
> admissible prime.** Everything the program has built translates: `B = ` the **house** of `ε_p`
> (largest conjugate; LD-predicted `2^{193}`); the conservation law = `N(ε_p) = ±1`; the
> **Mahler measure** `M(ε_p) = exp(½·positive log-mass)` — the archimedean route of R68 returns as
> the exact positive-mass functional; the mean-quantization = the normalized trace sits at
> `1 − 2^{−52.6}` for clean primes and each relation raises it by exactly `p/(p−1)·(1/2m)`-steps.

**Consistency theorem, free.** `Tr_{K/ℚ}(ε_p) ∈ ℤ` forces `p(X_p+1) ≡ 3^m mod 2m`. Since
`p ≡ 1 mod 256` and `ord(3 mod 256) = 64` gives `3^{128} ≡ 1 mod 256`:

> **trace integrality forces `256 | X_p` — re-deriving the full free-orbit theorem (rotation ×
> nontrivial-stabilizer exclusion) from pure Galois theory.** Two independent proofs of the same
> divisibility, one geometric (orbit freeness via `p ∥ N`), one arithmetic (integrality of a trace).
> **[verify]**

**And both Galois groups are now in harness, one per side of the duality.** The primal side carries
`Gal(ℚ(ζ_{256})/ℚ)` — order `2^7`, which with rotation gives the `2^{15}` group acting freely on
relations (the symmetry dividend). The dual side carries `Gal(ℚ(ζ_p)/ℚ)` — order `p−1`, whose
quotient `Gal(K/ℚ)` of size `≈ 2^{247.5}` acts transitively on the conjugates of `ε_p`. A tiny
2-power group organizes the relations; an enormous almost-cyclic group organizes the spikes; Poisson
summation is the pairing between their orbits.

## 3. The binary tree, the ultrametric, and the disk — on the Galois side

`Gal(K/ℚ)` is cyclic of order `(p−1)/2m = 2^{v−9}·odd` with `v = v₂(p−1) ≥ 21`. Its 2-filtration is
a **binary tower of depth `≥ 12` above `K`'s odd-part subfield**, and the trace factors through it:

> **`Tr_{K/ℚ} = ` a cascade of degree-2 relative traces, each step `ε ↦ ε + τ(ε)` — the corpus's
> FOLD, operating on the Galois side.** The ultrametric is the 2-adic filtration of the Galois
> group; the binary tree is its subgroup lattice; and the **admissibility condition of the STARK
> domain — `2^{20} | p−1` — is exactly the statement that this tree is deep.** The domain's
> smoothness requirement, which ABF26 Def 2.12 imposes for FRI's sake, reappears as the tree-depth
> of the trace cascade. (M7's "FRI folding = the crystal's fold adjoint" now has a third face:
> the trace of `ε_p` is computed by FRI-shaped folding.)

The holographic reading (R116/R139, transported, one paragraph and no more): conjugates of `ε_p`
live at the leaves, `ℚ` at the root, and the trace is radial propagation from boundary to center. A
relation is a resonance that **survives every fold** — constructive interference through `≥ 12`
successive halvings. That is the tree-form of the collectivity statement: the `2^{44.6}`-coset
conspiracy is what "surviving all folds at amplitude `p`" costs, level by level. Each fold is a
2-term trace, so cancellation is the default and survival is the event — the same reason the
corpus's fold-sink motifs kept finding "the odd sector" as the obstruction.

## 4. What is genuinely gained versus relabeled

**Gained:** the **canonical object** — the program's open question is now the size of
`Tr_{K/ℚ}(ε_p)` for one explicit unit per prime, which is a *named classical shape* (trace problems
for algebraic units; Schur–Siegel–Smyth is the totally-positive cousin on the same shelf, wrong
direction but right literature); the **consistency re-derivation** of `256 | X_p`; the exact
placement of the moment sequence on the arcsine law with its two meaningful singularities; and the
recognition that **admissibility is tree-depth**, tying the STARK domain's defining smoothness to
the trace cascade's geometry.

**Relabeled (honestly):** house = `B`, Mahler measure = positive log-mass, the tree = the old fold
tower transported to `Gal(K/ℚ)`, holography = the banked frame. Relabeling has value only where it
imports a literature; the trace formulation is the one that does.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. The program acquires its canonical object.

Owned this round: the identification **`P(t) = σ_t(ε_p)`** with `ε_p` a canonical norm-`±1` unit of
the period field, hence **`X_p + 1 = (3^m + 2m·Tr_{K/ℚ}(ε_p))/p`** — the fibre count as the trace of
one unit; the **integrality re-derivation of `256 | X_p`** (including the check
`3^{128} ≡ 1 ≡ p mod 256`); the **two-Galois-groups picture** (tiny 2-power group on relations,
enormous cyclic group on conjugates, Poisson as the pairing); the **arcsine-law placement of
A002426** with singularities = alphabet and antipode; and the **tree reading** — admissibility as
tree-depth, trace as fold cascade, relation as fold-surviving resonance.

**Not claimed:** any trace bound (the prize, untouched); `κ = 1` and the `[verify]` arithmetic; the
holographic paragraph as anything but the banked frame transported.

**Queued (both agents mid-batch, not interrupted):** scanner, next idle — the trace-problem
literature for *units* specifically (Schur–Siegel–Smyth statements, and any upper-bound results on
traces of unit families or of conjugate sets of bounded house); experimentalist — compute `ε_p` and
its trace directly at toy scale as a cross-check of the P-sum (same code path as Item 1).
