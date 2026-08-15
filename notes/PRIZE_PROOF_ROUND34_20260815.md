# THE PRIZE, RIGOROUSLY — ROUND 34: cut-and-project closed, and the sporadics are stealthy hyperuniform glasses
**2026-08-15.** Registered work (R33 §3): run the cut-and-project construction as a candidate sixth
mechanism, with the kill criterion fixed in advance.

> **Three results.**
> 1. **Cut-and-project is closed, in both directions.** Exhaustively over 17 cells at `n = 16, 32`:
>    every characteristic-zero band-vanishing pair of cut-and-project sets is a **block** — `0`
>    exceptions out of `28 + 6 + 120 + 28 + …` such pairs. And the measured sporadics are *not*
>    cut-and-project sets: `0/368` at `(32,3,4)`, `90/1488` at `(16,2,4)`.
> 2. **Correction to R33 §2, which was wrong.** The sporadics are **not quasicrystals.** Their
>    level-energy profile is statistically indistinguishable from random ternary configurations
>    (ratios `0.92–1.17`), while crystals are `(0, 0, 42.7, 42.7)`. They are **glasses**.
> 3. **The correct physical identification is stealthy hyperuniformity** — a structure factor that
>    vanishes identically on an exclusion window while the configuration is otherwise disordered.
>    That is our band condition verbatim, it is an active field with its own theorems, and its known
>    order–disorder transition sits in the right place. It is **not** the operative criterion here,
>    and the reason why is itself informative.

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. Cut-and-project, run and closed

In a cyclic group a window-projection set is an **arithmetic progression**: taking the superspace
`⟨(1,α)⟩ ⊂ Z_n × Z_n`, physical projection `i`, internal projection `αi`, and window `W` an interval
gives `Λ = α^{-1}W`, an AP of difference `α^{-1}`. Blocks are the degenerate case (a coset of `μ_d` is
an AP of difference `n/d`), so a new mechanism means a **band-vanishing AP-pair that is not a block**.

### 1.1 The construction produces nothing new

Exhaustive over all AP-pairs, testing characteristic-zero band-vanishing:

| `n` | `w` | `a` | AP pairs | char-0 band-vanishing | **not a block** |
|---|---|---|---|---|---|
| 16 | 1 | 2 | 5460 | 28 | **0** |
| 16 | 1 | 4 | 1462 | 6 | **0** |
| 16 | 2 | 4 | 1462 | 6 | **0** |
| 16 | 3 | 4 | 1462 | 6 | **0** |
| 32 | 1 | 2 | 107880 | 120 | **0** |
| 32 | 2 | 4 | 59388 | 28 | **0** |
| 32 | 3 | 4 | 59388 | 28 | **0** |
| (10 further cells) | | | | 0 in each | **0** |

**Kill criterion met exactly as registered.** The reason is R-D: char-0 band-vanishing forces
antipodal balance at every fold level `≤ log₂w`, hence `d₀`-periodicity, and an AP is
`d₀`-periodic only when it is a union of `μ_{d₀}`-cosets.

### 1.2 The superspace/section route dies in one line

> **Lemma R-P.** For `N = nm`, the reduction `π : Z_N → Z_n` is a group homomorphism, so it maps
> cosets to cosets. Hence the pushforward of a crystal is a crystal (whenever it is ternary at all),
> and no crystal in a higher "superspace" projects to a sporadic.

This closes the modulated-structure / superspace-crystallography import as well. Only the *window*
version could have produced anything, and §1.1 shows it does not.

### 1.3 And the sporadics do not have that form anyway

| cell | `p` | sporadics | `A` is an AP | both `A`,`B` APs | median #APs covering `A` |
|---|---|---|---|---|---|
| `(16,1,2)` | 17 | 336 | 336/336 | 336/336 | 1 |
| `(16,2,4)` | 17 | 1488 | 90/1488 | 16/1488 | 2 |
| `(16,3,6)` | 17 | 280 | 8/280 | 0/280 | 3 |
| `(32,3,4)` | 97 | 368 | **0/368** | **0/368** | 3 |

The `(16,1,2)` row is vacuous — every 2-element set is an AP. Everywhere else the fraction collapses,
and at `n = 32` **not a single sporadic is a cut-and-project set.**

## 2. Correction: they are glasses, not quasicrystals

R33 §2 identified the sporadics with quasicrystals under the IUCr's 1992 definition. **That was
wrong, and the test that refutes it is the ledger's own coordinates.** By Theorem R-E the level
energies are `E_ℓ = (n/2^{ℓ+1})‖g^{(ℓ)}‖²`, so `‖g^{(ℓ)}‖²` reads the spectrum directly: a flat
(disordered) spectrum spreads energy evenly and gives `‖g^{(ℓ)}‖² ≈ 2a` at every level; a crystal
concentrates it and gives `0` at the shallow levels.

| cell | class | `‖g^{(ℓ)}‖²` by level | vs random |
|---|---|---|---|
| `(16,2,4)`, `2a=8` | **sporadic** (1488) | `8.52  8.54  8.69  8.34` | **1.002, 1.004, 0.996, 0.974** |
| | crystal (6) | `0.00  0.00  42.67  42.67` | — |
| | random (400) | `8.49  8.51  8.72  8.57` | — |
| `(32,3,4)`, `2a=8` | **sporadic** (368) | `7.65  9.57  8.00  8.17  8.70` | **0.919 … 1.102** |
| | crystal (28) | `0.00  0.00  36.57  36.57  36.57` | — |

> **A sporadic's diffraction is flat — indistinguishable from a random ternary configuration — with
> a hole punched in it by the band.** That is not a quasicrystal (sharp Bragg peaks at incommensurate
> positions); it is an **amorphous solid with a spectral gap**. The identification in R33 §2 is
> withdrawn, and the historical warning it drew from Shechtman stands only as a warning about
> completeness quantifiers, not as a structural claim.

This is also the third independent measurement saying the same thing about the sporadics: Round 25's
alignment null (bad locators indistinguishable from random `t`-subsets), the corpus's homometry test
(`0/62`), and now the level-energy profile. **The sporadic sector is structureless by every probe
built so far.**

## 3. The right name: stealthy hyperuniformity

A point configuration is **stealthy hyperuniform** when its structure factor vanishes identically on
an exclusion window of low wavevectors, `S(k) = 0` for `0 < |k| < K`, while the configuration is
otherwise disordered. Our band condition is that statement verbatim: `F̂(r) = 0` for `1 ≤ r ≤ w`, on
a disordered `F`. The field's own control parameter is

> `χ = M(K)/(d·N)` — constrained wavevectors per degree of freedom —

and its central empirical fact is an **order–disorder transition near `χ ≈ 1/2`**: below it the
ground-state manifold is highly degenerate and disordered; above it only crystalline ground states
survive. Here `d = 1`, `M = w`, and the degrees of freedom scale with `a`, so `χ ≍ w/a` and the
transition should sit at `a ≈ 2w`.

**Measured onset of disorder** — the least `a` carrying a non-block band-vanishing pair:

| `n` | `w` | `p` | `d₀` | `2w` | onset | onset/`d₀` | onset/`2w` |
|---|---|---|---|---|---|---|---|
| 16 | 1 | 97 / 257 | 2 | 2 | 2 / 2 | 1.00 | 1.00 |
| 16 | 2 | 97 / 257 | 4 | 4 | **3 / 4** | 0.75 / 1.00 | 0.75 / 1.00 |
| 32 | 2 | 97 | 4 | 4 | 3 | 0.75 | 0.75 |
| 32 | 3 | 97 | 4 | 6 | 4 | 1.00 | 0.67 |
| 32 | 4 | 97 | 8 | 8 | 5 | 0.62 | 0.62 |
| 16 | 3,4,5,6 | 257 | 4,8,8,8 | 6,8,10,12 | `> 8` | — | — |

The transition is **in the right place** — `onset/2w ∈ [0.62, 1.00]` on every cell where it is
reached — but it is **not the operative criterion**, and the failure is diagnostic:

> **The onset moves with `p`.** At `(16,2)` it is `3` at `p = 97` and `4` at `p = 257`. The parameter
> `χ` contains no `p`, because in the physical problem `S(k) = 0` is an *exact* constraint; here it
> is a *congruence*. The correct generalisation weights each constraint by the field's entropy,
> giving `w·log₂p` against `log₂(#configurations)` — which is exactly the corpus's
> `SPORADIC.COLLAPSE.IS.CAPACITY`, verified 20/20.

> **So: `SPORADIC.COLLAPSE.IS.CAPACITY` is the mod-`p` generalisation of the stealthy-hyperuniform
> `χ` criterion, and `χ ≈ 1/2` is its `p → ∞` shadow.** The corpus derived it from a counting
> argument; the physics derived it from ground-state degeneracy; they are the same statement, and the
> field weight `log₂p` is the only difference.

## 4. What this is worth, and what it is not

**Worth.** The problem has a name outside coding theory, in an active field with its own theorems
(Torquato–Stillinger and successors on stealthy ground states, their degeneracy, and their
crystallisation transition). The prize's open half — *does this code crystal admit disordered
band-vanishing configurations at scale?* — is, in that language, *are the stealthy ground states at
`χ = w/a` degenerate or crystalline when the constraint is a congruence mod `p` rather than an
equality?* Round 31 §8b's deficit table is exactly the phase diagram of that question.

**Not worth.** Nothing here proves anything about the prize. The `χ ≈ 1/2` transition is an empirical
fact in the physical literature, not a theorem, and it does not carry `p`. Importing it gives
vocabulary and a place to look, not a bound.

## 5. Fences

§1.1 is an exhaustive enumeration over all AP-pairs at the listed `(n,w,a)`, with band-vanishing
tested in characteristic zero by exact integer norms — the `0` in the last column is a complete
count, not a sample. §1.2 is a one-line proof. §1.3 tests "is an AP" exactly, over all sporadics at
one prime per cell. §2's profiles are means over the full sporadic and crystal populations with a
matched random control of 400 draws; the claim is that sporadics and random are indistinguishable at
this resolution, not that they are identical. §3's `χ` mapping fixes `d = 1, M = w` and lets the
degrees of freedom scale as `a`; the constant in `χ ≍ w/a` is not derived, so "the transition is in
the right place" means order-of-magnitude agreement across seven cells and nothing sharper. The
stealthy-hyperuniform literature is cited from general knowledge and **was not fetched or checked at
source in this round** — that is the round's main sourcing gap and should be closed before anything
here is built on. **The prize is not proved.**
