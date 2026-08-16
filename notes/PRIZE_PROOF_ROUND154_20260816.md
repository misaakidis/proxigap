# THE PRIZE — ROUND 154: the fold as FFT butterfly — angular (rotation/twiddle) × radial (ultrametric tree), bad challenges are the honest twiddles, and the two attack mechanisms are the two twiddle-invariances

**2026-08-16.** The user's intuition — the fold rotates on the ring (angular) and changes level
on the ultrametric tree (radial, FFT-like, emitting/dropping entropy) — is exactly right, and
making it precise upgrades Law 1, closes the chirality loop, and unifies four session variables
into one.

## 1. The identification: FRI = FFT with a randomized twiddle

The decimation-in-time butterfly computes `E(y) + ω·O(y)` with the position-dependent twiddle
`ω` a root of unity. FRI's fold computes `E(y) + β·O(y)` with **one random global `β` in place
of the twiddle**. So each fold is an FFT butterfly stage with its rotation randomized, and:

> **Law 1, restated: the bad challenges are the honest twiddles.** A half-pair survives folding
> exactly when the verifier's random twiddle equals the true one (measured in R148: the sole
> surviving challenge was `−v`, the pair's own twiddle). The bad set is the torsion arc because
> **the twiddle alphabet *is* the torsion** — the arc is not incidentally the bad locus; it is
> the set of rotations the honest transform uses.

## 2. Angular × radial, exactly — and the bit-reversal duality

- **Domain side**: fold on exponents is `j ↦ 2j (mod 256)` — drops the **top** bit, which is
  precisely the involution's bit (`±` ↔ `j` vs `j+128`).
- **Spectrum side** (R149): fold on coefficient exponents is `e ↦ ⌊e/2⌋` — drops the **bottom**
  bit.
- The tower therefore implements the FFT's **bit-reversal permutation one stage at a time**, and
  **the R149 attack tries (spectral, bottom-bit dynamics) and the crystal tower (domain,
  top-bit dynamics) are bit-reversal duals** — the same object seen through the transform.

**Radial** = the 2-adic ultrametric tree: levels = `v₂` of torsion order, the filtration
`μ₂ ⊂ μ₄ ⊂ ⋯`; the involution is the *first radial level* (the bit each butterfly consumes).
**Angular** = the rotations/characters. On `μ_{2^k}` both the domain and its Pontryagin dual are
ultrametric — downstairs the "angle" is itself 2-adic; the genuine archimedean angle exists only
upstairs (the complex circle of R137). So the user's split is R146's chirality decomposition
made literal: **angular = the archimedean component (heights, Bogomolov, upstairs); radial = the
2-adic component (tree, covers, downstairs).**

The constraint harmonics stratify accordingly: the power sums `p_j` sort by `v₂(j)`; the
involution kills the `v₂ = 0` (odd-`j`, purely angular) stratum for free; each deeper stratum is
a level-`v` lattice condition with squared certificate — the R140 two-level architecture *is*
this stratification.

## 3. Entropy: what the butterfly emits, what the random twiddle destroys

Each stage drops `n/2` bits of positional entropy. The honest FFT **emits** them into
bit-reversed spectral order (information preserved — the "perfect hash"); FRI's random twiddle
**destroys** them. The protocol's soundness is precisely: destroyed angular information cannot
be exploited except on the torsion refuge (§1). This yields a sharp characterization of the
extremal objects:

> **The two attack mechanisms are the two ways to be invariant under twiddle-randomization.**
> - **The crystal: zero angular content.** Antipodal sets have `p_j ≡ 0` for all odd `j` —
>   there is *nothing for the randomization to destroy*; the structure lives entirely in the
>   radial/tree direction, which the fold preserves. The crystal is the fixed point of the
>   entropy drop.
> - **The fiber (R125): torsion-valued angular content.** Its one structured harmonic is
>   `e_b(B) ∈ μ_n` — the unique angular harmonic whose **value set is the twiddle alphabet
>   itself**; the randomization maps it within its own value set (`λ ↦ λβ`, R148's covariance)
>   instead of destroying it. The one-shot-ness of the bonus (R125/R142) = there is exactly one
>   such harmonic.
>
> **Measured confirmation**: the 715-element R125 family's coherence histogram is
> `{F=1: 64, 2: 336, 3: 280, 4: 35}` — hugging the *random* mean `|A|²/2n ≈ 2.5`: radially
> generic, angularly structured. The crystal is the exact mirror: radially maximal, angularly
> null. The two extremal families occupy the two axes.

## 4. One variable, four roles

The half-pair count `H` of a list element **is** the ternary weight `k(u)` of Theorem A's
deviation vector, and now also the angular deviation of §2–3, and the descent-escape parameter
of 153-A:

| role | where |
|---|---|
| Gaussian energy `q^{k(u)}` | Theorem A/B, the attack classes (R111) |
| descent escape (`F = (agr − H)/2` vs the threshold) | Theorem 153-A |
| angular deviation (mass in the `v₂=0` harmonics) | this round |
| trie/cluster survival budget | R150's monotone width |

**The classes-side residual `ρ_σ(𝔭∖0)` and the words-side incoherent remainder are weighted
counts over the same variable, on the two sides of the reduction** — the cleanest statement yet
of why the two residues are one problem.

## 5. The proof lever this proposes: an all-words Banaszczyk

Weight each list element by its angular deviation: bound
### `Σ_{c ∈ Λ(w, ≥131)} q^{H(c)} ≤ 2^{127}·(budget-form)` for every `w`.
The weight factorizes over pairs (a product kernel — the natural PD shape); coherent mass
(`H` small, weight ≈ 1) is already bounded by 153-A; the weighted incoherent tail is the exact
words-side mirror of `ρ_σ(𝔭∖0)`. Caveat recorded: R144's negative (the pair-refined LP adds
nothing) applies to the *unweighted* count; the weighted target is genuinely open, and the
`q^H`-weight is precisely what the unweighted LP lacked — the words-side analogue of the step
from "count vectors" to "theta-weight vectors" that made the attack half tractable.

## 6. Fences

§1's restatement is exact (the measured surviving challenge equals the pair twiddle; the
identification of twiddle alphabet with torsion is definitional). §2's bit operations are the
verified fold laws (R148/R149); "bit-reversal one stage at a time" is the standard FFT fact
applied to them. §3's characterization of the two mechanisms is a synthesis of proved facts
(`p_odd ≡ 0` on antipodal sets; the `λ ↦ λβ` covariance) plus one new measurement (the
F-histogram); "the only harmonic with torsion values" is the R125 §-fact (`e_l` ranges over `𝔽_p`
for `l < b`). §4's identity `H = k(u)` is definitional given Theorem A's construction. §5 is a
proposed target, not a result. **No bound moved. The prize is not proved.**
