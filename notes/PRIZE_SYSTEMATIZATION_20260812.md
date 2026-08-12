# SYSTEMATIZATION — the prize reframed as a necessary-and-sufficient list
**2026-08-12.** Companion to `LANDING.md`. Vocabulary, notation and numbering follow the prize
paper [ABF26] and the key references ([BCIKS20], [BCHKS25], [CS25], [KKH26], [GG25], [DG25],
[GCXK25], [Jo26], [BCFW25], [GGR11]); see `LANDING.md` §12 for sources and conventions.

Everything here is either (i) a published statement, cited, or (ii) an **[elementary
derivation]** assembled from published statements — flagged as such, with the arithmetic shown
or checkable in one line. No unpublished techniques are assumed anywhere.

---

## 1. The target, normalized

**The Grand MCA Challenge** ([ABF26] §1): for `𝒞 := RS[𝔽,ℒ,k]`, `ℒ` smooth, `n := |ℒ|`,
`ρ := k/n ∈ {1/2, 1/4, 1/8, 1/16}`, `ε* = 2^{−128}`, determine
> `δ*_𝒞 := max{ δ ∈ [0,1] : ε_mca(𝒞,δ) ≤ ε* }`, **two-sidedly** (prove `ε_mca(𝒞,δ) > ε*`
> for every `δ > δ*_𝒞`). Regime: `k ≤ 2^40`, `|𝔽| < 2^256`.

**The Grand List-Decoding Challenge**: determine
`δ^Λ_𝒞(m) := max{ δ : |Λ(𝒞^{≡m},δ)| ≤ ε*·|𝔽| }` for constant `m`, two-sidedly, purely
combinatorially.

Four normalizations, all elementary or published, that fix the *actual* object of study:

- **(N1) Well-posedness.** `ε_mca(𝒞,δ)` (Def 4.3 of [ABF26]) is nondecreasing in `δ`: enlarging
  `δ` enlarges the family of admissible `S` (`|S| ≥ (1−δ)n`), so the bad event only gains
  witnesses. Hence `{δ : ε_mca ≤ ε*}` is an interval and `δ*_𝒞` is well defined. *(Same for
  `|Λ|`, noted at [ABF26] Def 2.8.)* **[elementary derivation]**
- **(N2) Interleaving reduces away.** `ε_mca(𝒞^{≡t},δ) = ε_mca(𝒞,δ)` ([Jo26], Thm 4.7 in
  [ABF26]) — the MCA challenge is an `m = 1` question exactly. For lists, [GGR11] (Lemma 2.10)
  gives `|Λ(𝒞^{≡m},δ)| ≤ C(b+r,r)·|Λ(𝒞,δ)|^r`; **[elementary derivation]** at the radii that
  matter here (`η = δ_min − δ ≈ 2^{−8}`, see §2) `r = ⌈log(δ_min/η)⌉ ≈ 7`, so the `m`-interleaved
  list challenge reduces to `m = 1` with a 7th-power/poly loss — enough to locate `δ^Λ` to
  `o(1)`, not enough for exact constants. Tightness of Lemma 2.10 is [ABF26] open direction §7.3.
- **(N3) Extension fields reduce away.** `|Λ(𝒞_𝔽,δ)| = |Λ(𝒞_𝔹^{≡e},δ)|` ([BCFW25] Lemma D.3,
  Lemma 2.21 in [ABF26]). With (N2): **only the smallest subfield `𝔹` containing `ℒ` matters.**
  Since `ℒ` smooth forces `2^{v₂(n)} | |𝔹*|`, the characteristic is odd and the binary-field
  pathologies ([BKR06]; [BCHKS25] Thm 1.6) never apply directly — only through a small base
  field, via (N3).
- **(N4) The budget is polynomial slack, not a fine constant.** **[elementary derivation]**
  Define the *budget* `B := log₂(ε*·|𝔽|) = log₂|𝔽| − 128` and the *tolerance*
  `τ_max := B/log₂ n`. Any error or list of size `≤ n^{τ_max}` is invisible to the prize. At
  `|𝔽| ≈ 2^{254}`, `n = 2^{20}`: `B = 126`, `τ_max ≈ 6.3`; at the regime ceiling `n = 2^{44}`
  (`k = 2^{40}, ρ = 1/16`): `τ_max ≈ 2.9`. So "polynomial error" conjectures with any exponent
  `≤ τ_max` pin the same `δ*` — the fight is over *where counts become superpolynomial*, not
  over fine polynomial factors.

**The canonical instance** after (N1)–(N4): a single unfolded RS code over the base field `𝔹`,
lines only, `m = 1`, four rate cells, budget `B` bits.

---

## 2. What is already a theorem — the unconditional bracket

### 2.0 The field-size phase diagram — `δ*` is a function of `b := log₂|𝔽|`, and two of its three regimes are already solved

`δ*_𝒞` is not a single number; it is a curve `δ*(b, ρ)` at fixed `n`. Writing it out
analytically collapses most of the challenge. Two published bounds sandwich `ε_mca` below unique
decoding:
- **lower** ([ABF26] Lemma 4.16): `ε_mca(𝒞,δ) ≥ ⌊δn⌋/|𝔽|`, valid for **all** `δ ∈ (0,δ_min)`;
- **upper** ([ABF26] Thm 4.8, [AHIV17]): `ε_mca(𝒞,δ) = ε_ca(𝒞,δ) ≤ (nδ+1)/|𝔽|` for `δ ≤ δ_min/3`.

So for `δ ≤ δ_min/3`, `ε_mca(𝒞,δ)·|𝔽| ∈ [δn−1,\ δn+1]` — **pinned to ±1**. The `ε*`-crossing is
therefore, **[elementary derivation, two-sided]**,

> **`δ*_𝒞 = round(|𝔽|·2^{−128})/n`**, unconditional to within one grid step, valid while that
> value stays `≤ δ_min/3`.

Because the lower bound `δn/|𝔽|` holds up to `δ_min`, it also gives an unconditional **ceiling**
`δ*_𝒞 ≤ |𝔽|·2^{−128}/n` whenever the RHS `< δ_min`. Set the two matching boundaries
(`n = 2^{20}`, taking `δ_min ≈ 1−ρ`):

| threshold | equation | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|---|
| `b_exist` (δ* exists at all: `1/|𝔽| ≤ ε*`) | `b = 128` | 128 | 128 | 128 | 128 |
| `b_solved` (floor reaches `δ_min/3`, ±1-step region ends) | `148 + log₂((1−ρ)/3)` | 145.4 | 146.0 | 146.2 | 146.3 |
| `b_open` (Lemma-4.16 ceiling hits capacity; annealed takes over) | `148 + log₂(1−ρ)` | 147.0 | 147.6 | 147.8 | 147.9 |

> **The transition from "fully solved" to "genuinely open" happens in a ≈2-bit-wide field
> window around `|𝔽| ≈ 2^{146}`** — because in the floor regime `δ*·n = 2^{b−128}` is
> *exponential in `b`*, so one bit of `b` is one bit of `δ*n`, and the floor line races through
> the whole range `[δ_min/3, r_E]` in `log₂(r_E/(δ_min/3)) ≈ 1.6` bits.

**The three regimes** (`n = 2^{20}`), each `δ*` two-sided:

1. **`b < 128`:** `δ*` does not exist.
2. **`128 ≤ b ≲ 146` — SOLVED.** `δ* = round(2^{b−128})/n`, unconditionally, `±1` grid step
   (a constant-factor strip extends to `b ≈ 148` via [BCHKS25] Thm 1.3 to `δ_min/2` and
   Thm 4.12 to Johnson). Here `δ*` rises linearly-in-`2^b` from `1/n` up through `δ_min/3`.
   **The binding constraint is the mutuality floor (Lemma 4.16), not counting.**
3. **`148 ≲ b < 256` — OPEN.** The mutuality floor is vacuous (`|𝔽|2^{−128}/n > δ_min`), the
   annealed count binds the ceiling, and safety is stuck at Johnson (§2.2). This is the entire
   prize: **an open field window exactly `256 − 148 ≈ 108` bits wide.**

**Consequence — the two grand challenges genuinely diverge at small fields.** In regime 2 the
**list** challenge is *not* solved: Elias (§2.1) still puts `δ^Λ` at `≈ r_E` (its ceiling is
`H_q(δ) = 1−ρ + (b−128)/(nb) ≈ 1−ρ` for all `b`), and Johnson still puts its floor at `≈ 1−√ρ`,
so the list open-interval `(Johnson, r_E)` is **field-size-independent**. Meanwhile the MCA
answer `δ* = 2^{b−128}/n` is dragged far below Johnson by the mutuality floor (e.g. `δ* ≈ 0.004`
at `b = 140, ρ = 1/2`, against `δ^Λ ≈ 0.496`). **The two challenges coincide only in the
large-field limit `b → 256`; the "one problem" identity of §2.3 is a large-field statement, and
mutuality (`ε_mca > ε_ca`) is exactly the small-field wedge between them.**

### 2.1 The ceiling: counting (attack side, both challenges) — closed, and razor-sharp

- **General.** For any linear `𝒞 ⊆ 𝔽ⁿ` and `δ` below the covering radius ([DG25] Thm 2.5 =
  Lemma 4.20 in [ABF26]):
  `ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]`, and ([Eli57], Lemma 3.7 in [ABF26])
  `|Λ(𝒞,δ)| ≥ Vol_q(δ,n)/q^{n−k}`. [CS25] Thm 1/Lemma 1 give the same with explicit two-sided
  constants (`g(·)`); Fact 4.5 lifts the first to `ε_mca`.
- **The two ceilings, exactly, and one grid step apart.** **[elementary derivation]** In the
  Poisson regime (`E[|Λ|] ≪ 1`, disjoint balls), `Pr[Δ(u,𝒞)≤δ] ≈ E[|Λ|] = Vol_q(δ,n)/q^{n−k}
  ≈ q^{n(H_q(δ)−(1−ρ))}`. Writing `b := log₂|𝔽| = log₂ q`:
  - **CA/MCA ceiling** (DG25 crossing `Pr = ε*`): `H_q(δ^ca_ann) = (1−ρ) − 128/(nb)`.
  - **List ceiling** (Elias crossing `E[|Λ|] = ε*|𝔽|`): `H_q(δ^Λ_ann) = (1−ρ) + (b−128)/(nb)`.
  Since `H_q'(δ) = log_q((q−1)(1−δ)/δ) ≈ 1` near capacity at every rate, their gap is
  > **`δ^Λ_ann − δ^ca_ann = ( (b−128) + 128 )/(nb) · 1/H_q' = 1/n` — exactly one grid step**,
  with the CA answer the *lower* one, precisely as (Nest-1) predicts. Both `≈ r_E(ρ) := H_q^{-1}(1−ρ)`.
- **The annealed ceiling is razor-sharp — sub-grid.** **[elementary derivation]** With
  `d/dδ · log_q E[|Λ|] = n·H_q'(δ) ≈ n`, the whole transition of `ε_ca` from `ε*` to `O(1)`
  occupies `Δδ = (128/b)/(n H_q') ≈ 128/(nb)` in `δ` — `≈ 0.50` grid steps at `b = 256`, and
  `< 1` grid step for the entire open window `b > 147`. So **the attack side pins `δ*` to within
  one integer `j* := round(n·δ_ann)` — the ceiling is not "approximately `r_E`", it is one
  specific grid point.**
- **Correction to a coincidence, not a competition: KKH's count IS the Elias volume on the
  subgroup.** [KKH26]'s explicit families (App. C of [ABF26]) at rate `ρ` give
  `|Λ| ≥ C(s/2, r/2) ≈ 2^{(s/2)·(\cdots)}` at radius `δ_min − 1/s`; solving `2^{s/2} = ε*|𝔽|`
  at `ρ=1/2` gives `s ≈ 252`, radius `≈ 0.4960` — **the same `r_E`** the averaging bound gives.
  This is not a coincidence: the subset-sum count is the entropy volume `Vol_q(δ,n)/q^{n−k}`
  restricted to the smooth subgroup. So the structured and annealed attacks **realize the same
  frontier**; KKH's value is that it is an **explicit, constructive** witness over the *required*
  smooth domain (which averaging only shows to exist), **quantized** to radii `δ_min − 1/s` for
  `s` a power of two dividing `n`. The continuous Elias bound pins the exact threshold; KKH
  confirms it at the lattice points. *(The `p > s^{s/2}` field condition of Lemma C.2 is only
  for the line/proximity-gap version; the list-size count uses "distinct subsets → distinct
  polynomials", [KKH26] Remark 5, with no field condition — so it holds at the prize's `|𝔽|`.)*
- Calibration **[elementary]**: at `δ = δ_min − 2/n` the word `x^{k+1}` (prize-paper `k` =
  dimension) has `|Λ| = C(n,k+1)` — every `(k+1)`-subset interpolates. So `δ^Λ < δ_min − 1/n`
  trivially, and any candidate answer must degrade gracefully into this classical fact.

### 2.2 The floor: Johnson (safety side)

[BCHKS25] Thm 4.6 / [Hab25] (Thm 4.12 in [ABF26]): `ε_mca(𝒞,δ) ≤ O_ρ(n/(η⁵|𝔽|))` for
`δ ≤ 1 − √(ρ⁺) − η`. **[elementary derivation]** Solving `O_ρ(n/(η⁵|𝔽|)) ≤ ε*` at
`n = 2^{20}, |𝔽| ≈ 2^{254}` gives `η ≈ 2^{−20}`: the proven-safe frontier is
> **`δ_safe = J(δ_min) − ≈2^{−20}`** — Johnson, essentially exactly.

### 2.3 The bracket, and the nesting of the two challenges

> **State of the art, as a single line** (open regime, `b ≳ 148`):
> `J(δ_min) − 2^{−20} ≤ δ*_𝒞 ≤ δ_ann(𝒞)`, both ends instance-computable, the ceiling pinned to
> one grid step (§2.1) and the floor to `2^{−20}` (§2.2). The open interval, per rate
> (`b ≈ 254`): both ends are theorems; the answer is one of the ≈`n·(r_E − J)` integers between.

| ρ | floor `J(δ_min)` | ceiling `δ_ann ≈ r_E` | open width `r_E − J` | candidate integers `n(r_E−J)` |
|---|---|---|---|---|
| 1/2 | 0.2929 | 0.4961 | 0.2032 | ≈ 213,000 |
| **1/4** | 0.5000 | 0.7468 | **0.2468** | **≈ 258,800** |
| 1/8 | 0.6465 | 0.8728 | 0.2264 | ≈ 237,400 |
| 1/16 | 0.7500 | 0.9362 | 0.1862 | ≈ 195,200 |

> **The hardest cell is `ρ = 1/4`, not the flagship `ρ = 1/2`** — it has the widest gap between
> proven-safe and proven-attack. A resolution effort should calibrate on `ρ = 1/16` (narrowest)
> and stress on `ρ = 1/4`.

Two published reductions nest the challenges **[with elementary instantiation]**:

- **(Nest-1) MCA safety ⟹ list safety.** [CS25] Thm 2: if `ε_ca(𝒞,δ) ≤ η(1/k − n/(k|𝔽|))` then
  `|Λ(RS[𝔽,ℒ,k+1],δ)| ≤ |𝔽|·ε_ca/(1−η)`. At the prize instance `ε* = 2^{−128} ≪ 1/k = 2^{−19}`,
  so: *prize-level MCA safety at `δ` implies* `|Λ(RS[𝔽,ℒ,k+1],δ)| ≤ ≈ε*|𝔽| = 2^{B}` — i.e.
  **resolving the MCA challenge safe-side at `δ` resolves the list challenge safe-side at `δ`
  (for `k+1`, `m = 1`).** Hence `δ*_𝒞 ≤ δ^Λ_{𝒞⁺} + O(1/n)`.
- **(Nest-2) Beyond Johnson, list bounds are prerequisite.** [BCHKS25] Thm 1.9 (Thm 5.2 in
  [ABF26]): `ε_ca(𝒞, δ+2/n, 1−ρ−1/n) < 1/(2n)` ⟹ `|Λ(𝒞,δ)| < |𝔽|`. Since
  `ε* ≪ 1/(2n)` and proximity loss only shrinks `ε_ca`: *prize-level safety at `δ*` forces*
  `|Λ(𝒞,δ*−2/n)| < |𝔽|`.

**Consequence: at *large* fields the two grand challenges are one problem** — the MCA answer is
sandwiched by the list answer (Nest-1) and any MCA resolution contains a list resolution
(Nest-2). But this is a large-field statement only: §2.0 shows that for `b ≲ 146` the MCA answer
sits far below the list answer (mutuality floor), so the identity is asymptotic in `b`. The
converse direction (list ⟹ MCA) is exactly where the open conjectures live (§3).

### 2.4 The transfer-saturation identity **[elementary derivation, load-bearing]**

The only published black-box transfer list ⟹ MCA is [GCXK25] Thm 3 (Thm 5.1 in [ABF26]):
`|Λ(𝒞,δ)| ≤ L ⟹ ε_mca(𝒞, 1−√(1−δ)+η) ≤ O_δ(L²n/(η|𝔽|))` — a square-root proximity loss
`x = 1−√(1−δ) ⟺ δ = 1−(1−x)²`. Setting `x = J(δ_min) = 1−√(1−δ_min)` gives `δ = δ_min`
**exactly**:

> **The √-loss transfer maps the Johnson radius to capacity — it is exactly saturated at
> Johnson, at every rate.** To certify MCA at any `x > J(δ_min)` via this route one would need
> list bounds at `δ > δ_min`, which cannot exist.

So *no* transfer with square-root loss can move the safety frontier past Johnson, ever; a
transfer strictly better than √-loss (or a direct MCA argument) is **necessary** for any
`δ* > J(δ_min)` claim. The obstruction to loss-free transfer is [BGKS20] Lemma 3.3 (Thm 5.4 in
[ABF26]) — but that witness is full-domain (`ℒ = 𝔽`) characteristic 2; [BCHKS25] itself notes
the SNARK regime `|𝔽| ≫ n` may still allow it.

---

## 3. The necessary-and-sufficient list

Resolving the Grand MCA Challenge at an instance `𝒞` is equivalent to settling the following
four items. **A** is a computation; **Ω, T, M** are conjectures/problems, stated generally
first, then instantiated. Sufficiency: `A ∧ Ω ∧ T ∧ M ⟹` the full two-sided answer.
Necessity: any resolution must implicitly decide each item's instance-level content — `A` fixes
the ceiling every answer must respect; `Ω` is forced by (Nest-1)/(Nest-2); a `T`-type statement
(or a direct substitute) is forced by §2.4; `M` is forced because the prize asks for `ε_mca`
while every known attack bounds only `ε_ca` (Remark 6.14 of [ABF26]).

### A — the exact annealed frontier *(computation; no research risk)*

**General.** For linear `𝒞 ⊆ 𝔽ⁿ`, compute `δ_ann(𝒞)` and `δ_ann^Λ(𝒞)` exactly from
`Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]` with [CS25]'s two-sided constants (Lemma 1, `g(·)`), not the leading
entropy term.

**Instantiated.** For each of the four rate cells and each relevant base field
(`|𝔹| ≈ 2^{254}` prime; and the deployed small bases via (N3), e.g. 31-bit), produce the exact
crossing `δ` where the annealed count passes `2^{B}`. Leading-order values at
`log₂|𝔽| = 255, n = 2^{20}`: **0.4961 / 0.7468 / 0.8728 / 0.9362**; at a 31-bit base
(cf. [ABF26] Table 9): ≈ **0.468** at `ρ = 1/2`. This is the unconditional upper half of the
answer. *Status: the literature states the asymptotics; nobody has published the exact
finite-`n` numbers with the `g(·)` corrections.*

### Ω — list pseudorandomness for explicit smooth domains *(the core)*

**General (quenched = annealed + poly).** For `𝒞 = RS[𝔽,ℒ,k]` with `ℒ` smooth and `𝔽` prime
(or `𝔹` after (N3)): for every `δ < δ_min(𝒞)`,
> **`|Λ(𝒞,δ)| ≤ poly(n) · max( 1, Vol_q(δ,n)/q^{n−k} )`.**

Equivalently: the worst-case list exceeds the average-case (Elias) count by at most a
polynomial factor at every radius. This is the entropy-form family of [CS25] ("Our
Conjectures" 1/4) sharpened to the instance; by (N4), any polynomial with exponent `≤ τ_max`
gives the same `δ*`.

**Instantiated.** `|Λ(RS[𝔽,ℒ,k],δ)| ≤ n^{6}` for all `δ ≤ δ_ann^Λ − Θ̃(1/n)` at the four prize
cells. **Necessary** (Nest-1/2: any MCA resolution above Johnson contains such a bound) **and
sufficient for the list challenge** — `Ω ∧ A` *is* the two-sided list-challenge answer:
`δ^Λ_𝒞 = δ_ann^Λ(𝒞) − Θ̃(1/n)`.

**Evidence for:** random domains achieve it ([AGL24] Thm 3.6; [GG25] Thm 4.15 with `c₁=c₂=1`
up to the Elias radius); every known structured family ([KKH26], App. C of [ABF26]) sits *at*
the counting boundary, not below it; second-moment computations ([CS25] Lemma 2) show
concentration. **Evidence against:** none currently in odd characteristic; the only
sub-counting families known anywhere are the char-2 subspace-polynomial ones ([BKR06];
[BCHKS25] Thm 1.6), which (N3) confines to small-characteristic base fields.
**Difficulty:** implies beyond-Johnson combinatorial list bounds for an explicit RS code —
open since [GS99]. This is the hard core of the prize and is *shared by both challenges*.

### T — a transfer better than √-loss *(list ⟹ line)*

**General.** For RS codes with `|𝔽| ≥ poly(n)` (the SNARK regime): exhibit `c < ∞` and a loss
function `λ(δ) = δ − o_n(1)` (as opposed to `1−√(1−δ)`) with
> `|Λ(𝒞,δ)| ≤ L ⟹ ε_ca(𝒞, λ(δ)) ≤ L^c·poly(n)/|𝔽|`.

By §2.4 this — or a direct MCA argument playing its role — is **necessary** for any safety
claim past Johnson. Known: true with √-loss ([GCXK25]); false in general (full-domain char 2,
[BGKS20] Lemma 3.3); **open in the prize regime**, and the separation witness does not apply
there. Candidate routes named by the community: **line decoding** ([GG25] Def 4.21/Thm 4.22;
conjectures in [CGHLL26] App. A) — line decodability at `δ` with `β = (n+1)/|𝔽|` gives
`ε_mca(𝒞,δ) ≤ α` *with no radius loss at all*, subsuming both `T` and `M`; and derandomizing
[GG25] Thm 4.15 ([ABF26] §7.6).

**Instantiated.** Any `λ(δ) ≥ δ − 2^{−8}` and `c ≤ 6/…` suffices at the prize cells (budget
arithmetic (N4)): the transfer may be extremely lossy in the polynomial factors and still
resolve the prize.

### M — mutuality closure *(the empty quadrant of the literature)*

**General.** Decide, for RS codes, whether MCA exceeds CA:
> either **(M⁺)** prove `ε_mca(𝒞,δ) ≤ poly(n)·( ε_ca(𝒞,δ') + |Λ(𝒞^{≡2},δ)|/|𝔽| )` for some
> `δ' = δ − o(1)` — extending [ACFY25] Lemma 4.10 (equality below unique decoding) into the
> list-decoding regime — or **(M⁻)** exhibit `f₁,f₂` with `ε`-mass of `γ` that are
> `(S,δ)`-close pointwise while the line is not, at `δ < δ_ann`, beating every CA attack.

**Necessary**: the challenge is about `ε_mca`; the two-sided requirement needs *some* handle on
`ε_mca` past Johnson, and the only published attacks bound `ε_ca` ([ABF26] Remark 6.14: *no
attack reaching `ε_mca` is known*; Fact 4.5 converses unknown). **But `M` and `T` are not
independent**: line decoding ([GG25] Thm 4.22) bounds `ε_mca` *directly*, discharging both at
once — so the truly independent open axis is "an `ε_mca` upper bound at `δ_ann`", however
obtained, and `M⁺` is one route to it, `T`∘(list) another, line decoding a third that does both.

**Status — and a directional update from §2.0.** The only MCA-native lower bound is the linear
floor (Lemma 4.16, `⌊δn⌋/|𝔽|`); the only MCA-native equality is inside unique decoding
(Lemma 4.6). §2.0 shows the floor is exactly the term that **dominates at small fields and
vanishes at large ones** (`δn/|𝔽| = 2^{−236} ≪ ε*` at `b = 256`). So mutuality is structurally a
**small-`|𝔽|` phenomenon**, and at prize-scale fields the expectation shifts toward **`M⁺`
holding** (`ε_mca ≈ ε_ca`). The natural (M⁻) attempt — amplify Lemma 4.16's mechanism (an
indicator off an information set, distinct `γ_x`) with the App. C vanishing polynomials — must
overcome that the mechanism's mass is `δn/|𝔽|`, invisible at `b = 254`; it is nonetheless the
**cheapest place a genuinely new attack-side result could land**, precisely because the quadrant
is empty.

### The assembled answer

> **Theorem-schema (conditional).** `A ∧ Ω ∧ T ∧ M⁺ ⟹`
> **`δ*_𝒞 = δ_ann(𝒞) − Θ̃(1/n)`** and `δ^Λ_𝒞 = δ_ann^Λ(𝒞) − Θ̃(1/n)`,
> with the attack half already unconditional (§2.1) and exact via `A`.
>
> Conversely each failure is itself a resolution-shaped event: `¬Ω` (a structured family below
> the counting radius) lowers `δ^Λ` and, through Nest-1, `δ*`; `¬T`-with-`¬(direct MCA)` leaves
> `δ*` at Johnson; `M⁻` lowers `δ*` below every CA-based prediction. **In every branch, the
> quantity to determine is pinned by the four items — that is the sense in which the list is
> necessary and sufficient.**

Candidate closed form, generalized then instantiated (the single conjecture unifying [CS25]'s
six):

> **`δ*_𝒞 = r_E^{𝔹}(ρ) − Θ̃(1/n)`, where `𝔹` is the smallest subfield containing `ℒ` and
> `r_E^{𝔹}(ρ) = max{θ : ρ + H_{|𝔹|}(θ) ≤ 1}`** (the base-field Elias radius, budget-shifted by
> `B/(n log₂|𝔹|)`).

**This candidate answer is only for the *open* field regime `b ≳ 148` (§2.0). For `b ≲ 146` the
answer is already the theorem `δ* = round(2^{b−128})/n`, and the two regimes meet in a ≈2-bit
crossover around `|𝔽| ≈ 2^{146}`.** Full surface `δ*(b, ρ)` at `n = 2^{20}`:

| regime | `δ*(b,ρ)` | status |
|---|---|---|
| `b < 128` | undefined | — |
| `128 ≤ b ≲ 146` | `round(2^{b−128})/n` (rises `1/n → δ_min/3`) | **theorem, ±1 step** |
| `146 ≲ b ≲ 148` | `∈ (δ_min/3, r_E)`, crossing Johnson | constant-factor pinned |
| `148 ≲ b < 256` | `∈ (Johnson, r_E]`, **conjecturally `r_E`** | **open** |

Candidate `δ*` in the open regime (`log₂|𝔹| = 255`), with the proven bracket:

| cell (`n = 2^{20}`) | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|
| proven floor `δ_safe` (Johnson − 2^{−20}) | 0.2929 | 0.5000 | 0.6465 | 0.7500 |
| **candidate `δ*` = `δ_ann` = `r_E`** (ceiling pinned to `±1` step) | **0.4961** | **0.7468** | **0.8728** | **0.9362** |
| capacity `δ_min` | 0.5000 | 0.7500 | 0.8750 | 0.9375 |
| open gap `r_E − Johnson` (integers to decide) | 0.2032 | **0.2468** | 0.2264 | 0.1862 |

(Values are leading-order; item `A` replaces the ceiling with exact finite-`n` numbers — but
§2.1 already pins it to `±1` grid step. The widest open gap is `ρ = 1/4`. For extension-field
instances with `ℒ` in a small base, substitute `H_{|𝔹|}`: e.g. `≈ 0.468` at `ρ = 1/2` over a
31-bit base, cf. [ABF26] Table 9.)

---

## 3b. Optimality, and the minimal chain — TUBE

### 3b.1 In what sense is `δ* = r_E` provably the best bound?

Three distinct layers; keeping them apart is the whole answer.

1. **As a ceiling: yes, and it is unimprovable-in-general.** `δ* ≤ j*/n` is a theorem (§2.1),
   and it is **optimal among first-moment arguments**: the DG25/Elias attack spends the *exact*
   expected count, so no averaging argument can push the ceiling lower. Moreover it is
   **unimprovable uniformly in `ℒ`**: [GG25] Thm 4.15 proves random-domain RS *attains* MCA up
   to the Elias radius (`c₁ = c₂ = 1`) — most domains realize `δ* = r_E`, so any theorem forcing
   `δ* < r_E` must isolate what makes the smooth domain *atypical*. No such mechanism is known
   in odd characteristic; the only candidates are the three refutation paths of §4.
2. **As the value: not provable today, and provably not cheaply.** By (Nest-2), any proof of
   `δ* = j*/n` contains beyond-Johnson list bounds for an explicit RS code (open since [GS99]);
   by §2.4, it cannot route through any √-loss transfer. Equivalence with the kernel below is
   the sharpest available reformulation.
3. **As a floor: Johnson is not provably optimal — it is where the technology stops.** No
   barrier theorem caps `δ*` at `J(δ_min)` for this instance ([BCHKS25] Cor 1.7's jump is
   char 2, and by (N4) even an `n²/|𝔽|` jump would be invisible at the prize budget). The floor
   is a technique boundary (Guruswami–Sudan radius + transfer saturation), not a truth boundary.

### 3b.2 The TUBE chain **[elementary derivations; proof-sketch level, bookkeeping flagged]**

The chain that minimizes the conjectural surface. Define, for a line
`ℓ = {f₁+γf₂ : γ ∈ 𝔽}`, the **tube count**
`T(f₁,f₂,δ) := #{ w ∈ 𝒞 : ∃γ, Δ(f₁+γf₂, w) ≤ δ }` — codewords within `δ` of the line,
counted once.

- **T0 (theorem).** Ceiling: `δ* ≤ j*/n` (§2.1).
- **T1 (theorem).** Collapse to base field, `m = 1`, lines (§1, N2–N3).
- **T2 (Incidence Lemma — [elementary derivation], discharges `T` and `M⁺` together).**
  *Claim:* for `δ < 1` and any `f₁,f₂`,
  > `ε_mca`-bad `γ` are at most `(T(f₁,f₂,δ) − #affine part)·O(1/(1−δ)) + n·L₂` in number,
  > i.e. **`ε_mca(𝒞,δ) ≤ O(1/(1−δ))·T_excess/|𝔽| + n·L₂/|𝔽|`**,
  where `T_excess` excludes codewords on close affine families `{v₁+γv₂}` and `L₂` counts those
  families. *Derivation:* (i) a bad `γ` needs a witness codeword `w ∈ Λ(f₁+γf₂,δ)`; (ii) for
  fixed `w` off the affine families, each coordinate `x` with `f₂(x) ≠ 0` votes for the single
  `γ_x = (w(x)−f₁(x))/f₂(x)`, and agreement `≥ (1−δ)n` needs `≥ (1−δ)n − a₀` votes
  (`a₀` = `γ`-free agreements on `Z = {f₂ = 0}`), so **each such `w` serves at most
  `n/((1−δ)n − a₀) = O(1/(1−δ))` values of `γ`**; (iii) witnesses *on* an affine family
  `w = v₁+γv₂` make `γ` bad only through an accidental collision
  `(f₁−v₁)(x) = γ(v₂−f₂)(x)` at some pair-disagreement `x ∈ S` — **at most one `γ` per
  coordinate**, hence `≤ n` per family. *Flagged bookkeeping:* the degenerate branch
  `a₀ ≥ (1−δ)n/2` forces `f₂` to vanish on `≥ (1−δ)n/2` points where `w` tracks `f₁`; there the
  pair `(w, 0) ∈ 𝒞²` supplies agreement and those `γ` resolve to *good* — this and the
  multiple-affine-family accounting need a full writeup, but each branch closes.
  **Consequences of T2 alone:** the mutuality wedge is `≤ n·L₂/|𝔽|` — *matching Lemma 4.16's
  floor `⌊δn⌋/|𝔽|` from above*, so `M⁺` holds up to the `L₂` factor; and no per-center list
  bound (hence no transfer, hence no √-loss) is ever invoked.
- **T3 (THE KERNEL — the one open statement).**
  > **Tube-counting kernel.** For `𝒞 = RS[𝔽,ℒ,k]`, `ℒ` smooth, `𝔽` prime: for **every** line,
  > `T(f₁,f₂,δ) ≤ poly(n) · |𝔽| · Vol_q(δ,n)/q^{n−k}` for all `δ < δ_min`.
  "No line's tube beats the average tube by more than poly." Everything reduces to this:
  with T2 it gives `ε_mca ≤ ε*` for `δ ≤ j*/n − O(1/n)`; with T0 the two sides meet.
  **Why it is the minimal known form:** it is *strictly weaker* than Ω (a 1-parameter family
  of centers, `q` of them, not `q^n`; a single center's list embeds in its tube, so the kernel
  still implies Weak-Ω `|Λ| ≤ ε*|𝔽|` — the necessary amount by Nest-2, and no more); it needs
  only aggregate control, tolerating huge lists at isolated `γ`; and its expectation over
  *random* lines is exactly computable (first moment `|𝔽|·Vol/q^{n−k}`; second moment from the
  [CS25] Lemma 2 pair machinery), so the adversarial gap is `2n` field elements of freedom
  against exact moments.
  **Sharpness at both ends:** for `δ ≤ J(δ_min)` the kernel is a theorem (Johnson lists are
  `O(1/ηρ)` per center; sum over the `≤ q` centers); and [KKH26]'s construction is *literally a
  tube witness* — their bad line's tube is the subset-sum family, sitting exactly at the
  annealed threshold. The kernel is thus exactly the beyond-Johnson content, tight on both
  sides.
- **T4 (theorem).** Two-sidedness: T0's attack crosses `ε*` at `j*/n + 1/n`; T2+T3 give safety
  to `j*/n − O(1/n)`. **`δ* = j*/n ± O(1)` grid steps.**

> **The prize, in one sentence:** *modulo an elementary incidence lemma (T2, writeup pending),
> the Grand MCA Challenge is equivalent to tube-counting (T3) — prove that no affine line in
> `𝔽^ℒ` has more Reed–Solomon codewords in its `δ`-tube than a random line does, up to
> `poly(n)`, for `δ` up to the Elias radius.*

*(Why this beats the A∧Ω∧T∧M presentation of §3: T and M are absorbed into T2 at elementary
cost; Ω-for-all-centers is weakened to Ω-for-tubes, the exact strength Nest-2 demands; and the
kernel inherits computable moments, making it falsifiable by experiment at small `n` before
anyone attempts a proof.)*

---

## 4. Refutation paths — where the candidate answer could break

Ranked by my estimate of risk to the `δ* = r_E` picture (all mechanisms named in the sources):

1. **(vs M⁺) An MCA-specific attack.** Zero literature either way; the Lemma 4.16 mechanism is
   the seed and composes naturally with smooth-domain structure. If `ε_mca ≫ ε_ca` anywhere in
   the window, every CA-based prediction (including `r_E`) is wrong for the MCA challenge.
   *Cheapest genuinely-new result available on the attack side.*
2. **(vs Ω) A prime-field analogue of the Johnson jump.** [BCHKS25] Cor 1.7 shows `ε_ca` jumps
   to `Ω(n²/|𝔽|)` *exactly at* `J(δ_min)` in char 2 — by (N4) even `n²/|𝔽|` is invisible at the
   prize budget, so the jump itself is harmless; the risk is the *mechanism* (subspace
   polynomials + second moment) having a multiplicative-coset analogue that scales beyond
   `n^{τ_max}`. The smooth domain's subgroup lattice is a chain (only `2^j | n`), which
   restricts the candidate substructures; the known coset families land exactly at counting.
3. **(vs T) A separation in the SNARK regime.** Extend [BGKS20] Lemma 3.3 from full-domain
   char 2 to `|𝔽| ≫ n`, odd characteristic, smooth `ℒ`. If it extends, list bounds do not
   transfer, and `δ*` may sit at Johnson while `δ^Λ` sits at `r_E` — the challenges *separate*.

## 5. Path list with status

| # | path | decides | status / difficulty |
|---|---|---|---|
| P1 | **exact `δ_ann` at the 4×2 cells** (item A) | the unconditional ceiling, exactly | computation; days |
| P2 | **√-loss removal for RS, `|𝔽| ≫ n`** (item T) | safety past Johnson possible at all | open lemma; separation witness inapplicable |
| P3 | **MCA vs CA** (item M, either direction) | whether the prize is a CA question | untouched in the literature |
| P4 | **line decoding** ([GG25] Thm 4.22; [CGHLL26] App. A conjectures) | T and M simultaneously, loss-free | the community's own named route |
| P5 | prime-field Johnson-jump mechanism hunt | risk 2 above | bounded experiment + theory |
| P6 | **beyond-Johnson list bounds for explicit smooth RS** (item Ω) | the core; both challenges | open since [GS99]; the prize's true difficulty |
| P7 | second-moment / concentration program ([CS25] Lemma 2 refined) | quantitative evidence for Ω; possibly `Ω` up to `n^{τ_max}` | partial tools exist |
| P8 | derandomize [GG25] Thm 4.15 ([ABF26] §7.6) | Ω+T+M in one stroke for *some* explicit `ℒ` | stated open direction |

## 6. Fine print — consistency checks any resolution must pass

1. **`ρ = 1/2` is covered only by the quotienting route.** [KKH26] Lemma 1 requires `r ≤ s/2`,
   excluding the flagship rate from the §2 (distinct-sums) route — [ABF26] Thm 4.17's stated
   range `ρ ∈ (0,1/2)` reflects this; Appendix A / Prop 3–4 of [KKH26] cover `δ ∈ (0,1)`.
2. **Lemma C.2's field condition fails at the prize.** `p > s^{s/2}` needs `p > 2^{448}` at
   `s = 128`; within `|𝔽| < 2^{256}` the lemma applies only for `s ≤ 64`. Attack-side claims at
   the prize instance must route through Appendix A (Lemma 3 needs no field condition) or the
   annealed bound.
3. **Corollary C.6's degree window is empty at exact prize rates.** With `ρs ∈ ℕ` and `k = ρn`,
   `(r−1)m < k ≤ rm` forces `r = ρs` (radius `1−ρ`, trivial); sub-capacity families use C.7's
   wider window.
4. **The deep-hole calibration** (§2.1): any claimed list bound must reproduce
   `|Λ| = C(n,k+1)` at `δ = δ_min − 2/n`.
5. **[CS25] Conjectures 2/5 as printed contain a typo** (`δ ≤ 1−H_q(δ)−1/n−η`); target the
   intended entropy form `H_q(δ) ≤ 1−ρ−1/n−η`.
6. **Off-by-one conventions**: [BCIKS20] `k` = degree (`ρ = (k+1)/n`); [ABF26]/[CS25] `k` =
   dimension. All statements above use the prize paper's convention.
7. **"Capacity" is overloaded**: `δ_min ≈ 1−ρ` (CA ceiling) vs the Elias radius
   `r_E = H_q^{-1}(1−ρ)` (counting ceiling). They differ by `≈ H₂(δ)/log₂|𝔹|` — `≈ 0.004` at a
   254-bit field, `≈ 0.032` at a 31-bit base — and the prize's answer lives precisely on this
   distinction.

---

**Summary in four sentences.** As a function of `b = log₂|𝔽|` the answer `δ*(b,ρ)` is **already
a theorem for `b ≲ 146`** (the mutuality-floor regime, `δ* = round(2^{b−128})/n`, two-sided to
`±1` step) and open only in a ≈108-bit window `b ∈ (148, 256)`, where the *attack* side is also
closed — the annealed count pins the ceiling to a single grid point `j* = round(n·r_E)` (§2.1),
so the entire open content is the *safety* side, one of the ≈`n·(r_E−J)` integers between
Johnson and `r_E`. The full resolution is one computation (A, exact constants inside a
razor-thin ceiling) plus three problems that collapse toward one — list pseudorandomness for
explicit smooth domains (Ω, the hard core, shared by both challenges), and an `ε_mca` upper
bound past Johnson obtained via a better-than-√ transfer (T), a direct line-decoding argument,
or a mutuality-closure (M⁺) — with candidate `δ* = r_E^{𝔹}(ρ) − Θ̃(1/n)`. The two grand
challenges are one problem only in the large-field limit (§2.0): at small fields the MCA answer
sits far below the list answer, and mutuality is precisely that small-field wedge, which shifts
the intuition toward `M⁺` (and `δ* = r_E`) at the prize's fields. The cheapest genuinely new
results are the exact ceiling (P1, days of computation), the empty mutuality quadrant (P3), and
the transfer question (P2, whose only known obstruction is full-domain char-2 and inapplicable
here).
