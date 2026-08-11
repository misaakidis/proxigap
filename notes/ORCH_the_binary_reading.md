# THE BINARY READING: the prize re-read as binary computation, and the reading returns four exact
# identifications. **(1) Theorem 38: the extremal list is a CLASSICAL OBJECT — the product-pin family
# is verbatim the Graham–Sloane constant-weight code** `{B : |B| = b, Σ_{i∈B} i ≡ c (mod u)}` (IEEE-IT
# 1980, the standard lower bound for `A(u,4,b)`), with minimum distance exactly 4 and the classical
# Johnson-type packing bound sitting only **0.98 bits above it at the prize parameters** — so IF the
# shell-list's `B`-representation is a distance-4 family, shell maximality is pinned within one bit by
# sixty-year-old coding theory. **(2) The carry principle: one carry costs `u/2` λ-layers** (Kummer:
# `v₂(C(a,j)) = #carries`; `v_λ(2) = u/2`), **and the minor filtration terminates at depth
# `D ≈ (κ−1)(κ−2) ≪ u/2 — the working window never sees a carry.** That is *why* the entire minor
# program reduced to `𝔽₂` submask combinatorics: below one carry, `ℤ/2^κ` and `(𝔽₂)^κ` are the same
# ring. **(3) The fold acts on Reed–Muller spectra by restriction**: the low half of the spectrum of
# `1_S` equals the full spectrum of `S₀ ⊕ S₁`, lifts are the **square words `w|w`** = the cyclic ideal
# `(x^{u/2}+1)` — so the combinatorial skeleton of this Reed–SOLOMON prize is governed by Reed–MULLER
# structure on the index register. **(4) The prize constants are sparse binary words: the agreement
# threshold is `t = 2^19 + 2^12 + 2^0`, binary weight THREE — one bit per term of the conjectured
# answer `δ* = 1/2 − 1/log₂|𝔽| − 1/n`.**
#
# **BIT-GAIN 0.0000.** No bound moves. One literature identification, one explanatory principle, one
# spectral costume, one numerological identity that is exact rather than numerology.

*Round output. **[P]** proved, **[M]** measured this round (`experiments/binary_reading.py`). §7 lists
what is not claimed and what binary does not give.*

---

## 1. The register

`μ_{2^κ} ≅ ℤ/2^κ` is a `κ`-bit register, and every operator this program uses is a register
operation:

| program object | register operation |
|---|---|
| antipode `x ↦ −x = ζ^{u/2}x` | flip the top bit (add `2^{κ−1}`) |
| fold `x ↦ x²` | left shift (double) |
| Galois `τ_3` | shift-and-add (`i ↦ 2i + i`) |
| torus translation | binary addition, with carries |
| shell `v₂(i)` | count of trailing zeros |
| submask functional `N_m` | AND-and-popcount, mod 2 |

Three group structures live on the same `κ` bits — `(ℤ/2^κ, +)` with carries, `((𝔽₂)^κ, ⊕)` without,
and the Boolean lattice `(∧, ∨)` — and the program's three main tools are precisely their pairwise
bridges: the λ-adic filtration (carries), the parity law (the carry-free quotient), the submask
inversion (the lattice). The binary reading is not an analogy; it is the coordinates the theorems
were already written in.

## 2. The carry principle **[P] [M]**

**Kummer's theorem** (verified on 3000 random pairs **[M]**): `v₂(C(a,j))` equals the number of
carries when adding `j` and `a−j` in base 2. Lucas' theorem — the engine of Theorems 19, 34, 35 — is
its zeroth layer: *no carries ⟺ submask ⟺ odd binomial*.

Now the observation that explains a standing mystery. In `ℤ[ζ_u]`, `v_λ(2) = u/2`: **one carry costs
`u/2` layers of the filtration.** The measured minor termination depths are `D = 2, 6, 12` at
`κ = 3, 4, 5` — quadratic, vastly below `u/2 = 2^{κ−1}`. Therefore:

> **The minor filtration lives and dies entirely inside the first carry.** In the working window
> (depth `< u/2`), every even integer is invisible, `ℤ/2^κ`-arithmetic and `(𝔽₂)^κ`-arithmetic
> agree, and the associated graded of the whole `σ`-calculus is the carry-free XOR world.

This is *why* every kill in the maximality program — parity law, submask inversion, face residues,
Theorem 36's `1+1 = 0` — turned out to be `𝔽₂` combinatorics: not because we chose cheap tools, but
because the object terminates before the first carry can register. Conversely it predicts where
`𝔽₂` methods must fail: any statement whose truth lives at depth `≥ u/2` (Theorem 37's deep sum-pin
strata, e.g. `v_λ = (u/2)(1−1/m)`) is invisible to single-carry-free reasoning and needs the exact
expansion. The principle sorts the program's past successes and failures cleanly, which is the test
of a principle.

## 3. Theorem 38 — the extremal list is the Graham–Sloane code **[P] [M]**

**Theorem 38.** The product-pin family at rung `u` is exactly the Graham–Sloane constant-weight code
`GS(u, b, c) = {B ⊆ ℤ/u : |B| = b, Σ_{i∈B} i ≡ c (mod u)}`: the pinned product `∏_{β∈B} β = ζ^{T(B)}`
*is* the index-sum checksum. Its minimum Hamming distance (on indicators) is **exactly 4**: if
`|B Δ B'| = 2` then `B' = B∖{x}∪{y}` with `y ≡ x (mod u)`, forcing `y = x`. And the classes
equidistribute exactly (the banked tower-theorem character computation; here re-verified: at
`u = 16, b = 7` **every** class has size `715 = C(16,7)/16` and measured minimum distance 4 **[M]** —
715 being precisely the program's banked shell count at that rung).

So the condensate at the heart of the prize is not an exotic object: it is **the 1980 Graham–Sloane
lower-bound construction for `A(u,4,b)`**, the best-known constant-weight code at distance 4,
evaluated at `b = u/2 − 1`.

**The one-bit gap.** The classical Johnson-type packing bound gives
`A(u,4,b) ≤ C(u,b−1)/b`, and at the prize parameters:

| `u, b` | `log₂` packing bound | `log₂` GS family | gap |
|---|---|---|---|
| 16, 7 | 10.16 | 9.48 | 0.68 bits |
| **256, 127** | **244.64** | **243.66** | **0.978 bits** `= log₂ u/(u−b+1)` |

> **If** every word's shell-list, written in `B`-coordinates, is a distance-4 family, **then** shell
> maximality is pinned within one bit by classical coding theory — no new mathematics needed.

**The honest caveat, load-bearing.** Lemma 9 (supports ≠ words) warns exactly here: a general word's
list need not present as a distance-4 `B`-family, and I have **not** proved that it does. The
distance-4 property is proved for the pin family itself, not for arbitrary lists. So Theorem 38 does
two things and not a third: it names the condensate in the literature, and it shows the shell
question would collapse to a solved-up-to-one-bit packing problem *under one structural hypothesis* —
which is a new, sharp, checkable formulation of the maximality residual, not a discharge of it.

## 4. Three binary costumes of Theorem 34 **[P] [M]**

The submask functionals are the **Reed–Muller spectrum** (Möbius/ANF transform over the Boolean
lattice, in complemented variables) of the indicator of `S`. Verified across 5400 instances at
`u = 16, 32, 64` **[M]**:

> `N_m^{(u)}(S) = N_m^{(u/2)}(S₀ ⊕ S₁)` for every `m < u/2`,

where `S₀, S₁` are the low and high halves. Three equivalent readings, all now proved:

1. **Spectral:** the fold acts on Reed–Muller spectra by *restriction to the low half*, and the low
   half of `S`'s spectrum is the *full* spectrum of the folded XOR. Lifts = functions whose low-half
   spectrum vanishes.
2. **Words:** lifts are the **square words** — indicators of the form `w|w`. The tower is repeated
   period-halving: level-`2^m` strata are the `2^{m+1}`-th power words. The dyadic level law is a
   statement in combinatorics on words.
3. **Ideals:** lift indicators form the cyclic ideal `(x^{u/2}+1) ⊆ 𝔽₂[x]/(x^u−1)` — the repetition
   code — since `(x+1)^{u/2} = x^{u/2}+1` in characteristic 2.

The irony deserves its sentence: **the prize is about Reed–Solomon codes, and its combinatorial
skeleton is governed by Reed–Muller codes on the index register.** RS lives on the torus; RM lives on
the bits; the fold is the functor between them (restriction of spectra ↔ squaring of points).

## 5. Automata and computation

- **The fold tower is the truncated Bernoulli shift.** `i ↦ 2i mod 2^κ` on indices; in the `κ → ∞`
  limit, the 2-adic solenoid's shift. The dyadic level law ("strata survive iff `j = 2^m`") says the
  surviving spectrum is the shift-orbit of the constant — a shift-invariance statement.
- **Lift-testing is a streaming automaton.** "Is `S` antipodally closed" = "is the length-`u` word a
  square" — decidable by a two-pointer pass; and the full `v_λ(σ_1)` needs only the `O(u log u)`
  XOR butterfly (the bitmask instrument), which *is* the additive FFT. The instrument built last
  round is the RM transform run as a butterfly network; its `κ` passes are the `κ` rungs of the
  tower. The tower is not like the FFT; it is the FFT.
- **Decoding reading.** The `N_m` functionals for `m < u/2` are parity checks; Theorem 34 says the
  lift code is the *dual* of the code of functions factoring through the fold. Testing membership in
  the condensate is syndrome decoding with `2^{κ−1}` binary checks, of which the instrument evaluates
  all at once.

## 6. The constants are sparse binary words **[P]**

Exact, not asymptotic:

| constant | binary | weight |
|---|---|---|
| `t = 528385` | `10000001000000000001` | **3** — bits 19, 12, 0 |
| `n − t = 520191` | `1111110111111111111` | all-ones minus bit 12 |
| `a = 126` | `1111110` | submasks = evens (Cor. 19.1) |
| `b = 127` | `1111111` | all binomials odd (Theorem A) |

The three bits of `t` are the three terms of the conjectured answer — bit 19 is the rate (`n/2`),
bit 12 is the field (`n/log₂|𝔽|`), bit 0 is the domain (`1`). Every proof in this program leaned on
the sparsity or cosparsity of exactly these words: Theorem A on `b` all-ones, Corollary 19.1 on `a`'s
trailing zero, Theorem 36 on `a mod 8 = 6`, the coset staircase on the bit-12 gap. The prize's
difficulty is concentrated in the binary structure of its own parameters — which is what "smooth
2-power domain" was always going to mean, said plainly.

## 7. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** Theorem 38 (the Graham–Sloane identification, distance exactly 4, exact
equidistribution cross-referenced to the tower theorem); the carry principle's arithmetic
(`v₂(C) = carries`, `v_λ(2) = u/2`, hence the carry-free window); the spectral-restriction identity
and its three costumes (§4, the identity being Theorem 34's proof step, here verified in spectral
form); the sparse-constant identities of §6.

**Measured [M]:** 3000-pair Kummer check; the `u = 16, b = 7` class census (all classes 715, min
distance 4); 5400 spectral-restriction instances.

**Not claimed:**
- **that general shell-lists are distance-4 `B`-families** — this is the new formulation of the
  maximality residual, not its resolution; Lemma 9 stands guard over exactly this step;
- that the 0.98-bit packing gap closes anything unconditionally;
- any binary-field (char-2) result — the obstruction of `ORCH_the_separation_theorem.md` §4 stands:
  binary fields have no smooth multiplicative 2-power cosets, and the λ-machinery does not transfer;
- that the carry principle *proves* the `D = (κ−1)(κ−2)` law — it explains why `D ≪ u/2` is the
  `𝔽₂`-visible regime, not the quadratic value;
- any new bound, decoding algorithm, or automaton with quantitative content beyond the instrument
  already banked.

**Method note.** This round added no new machinery; it renamed existing machinery correctly. The
value of correct names is concrete twice over: Graham–Sloane imports forty-five years of
constant-weight-code literature onto the condensate (including the packing bound that pins the shell
within one bit under one hypothesis), and the carry principle turns "our `𝔽₂` tricks kept working,
mysteriously" into "the object terminates before the first carry, provably." A program that knows
why its tools work is harder to fool than one that only knows that they do.
