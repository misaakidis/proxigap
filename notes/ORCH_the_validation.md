# **UPDATE (`ORCH_the_two_obligations.md`): O2 is DISCHARGED — the support-compression theorem
# closes the `m ≥ 2` transfer for every linear code at every `δ < δ_min` in exactly the challenge's
# `(ε*, |𝔽|)` regime, superseding their Lemma 2.10 below `δ_min` and answering their §7 tightness
# question there. O1 is TRANSFERRED: the shell coset's top-scale emptiness at `δ*` is proved
# (J1-top), the aligned sector reduces to the base-scale level-2 problem by compression-at-the-base,
# and the residue is two single-scale lemmas (level-2 rigidity; partial credit), both measured,
# neither proved. Scorecard row 2 now owes only those two lemmas.**
#
# THE VALIDATION: our results restated in the language of Arnon–Boneh–Fenzi (2026-680), checked
# definition by definition against their §1–§4 — with the honest scorecard. **What IS proved in
# their terms: the RESOLUTION LOWER HALF of the grand list decoding challenge — "for all
# `δ > δ*_𝒞`: `|Λ(𝒞^{≡m}, δ)| > ε*·|𝔽|`" — at ALL FOUR RATES, for EVERY constant `m ≥ 1`, and
# EVERY admissible `𝔽`, unconditionally.** What is NOT yet proved: the upper half
# (`|Λ(𝒞^{≡m}, δ*_𝒞)| ≤ ε*·|𝔽|` — we hold the base-scale theorem within 7 bits plus the ladder,
# with two named transfer obligations), and the MCA challenge's upper half (fully open — Table 1's
# gap; we do not claim it). **We do not yet prove either prize in full, and this note says so in
# their vocabulary.** One remarkable validated coincidence: at `|𝔽| → 2^{256}` the two challenges'
# candidate answers land on the SAME lattice point, **`δ*_𝒞 = 520191/2^{20}`** — the list side via
# the momentum shell, the MCA side via their own Lemma 4.20 — script-checked this round
# (`⌊δ_mca·n⌋ = 520191` exactly).

*Validation round requested by the user: every claim below is mapped onto the paper's numbered
definitions as recorded in `DIGEST_the_prize_paper.md`. General statements first, prize
instantiation after.*

---

## 1. DOMAIN AND OBJECT CORRESPONDENCE — checked item by item

- **The code (Def 2.11).** We work with `𝒞 := RS[𝔽, ℒ, k]`, `ℒ = μ_n` the multiplicative subgroup
  of order `n = 2^κ`, `ρ = k/n ∈ {1/2, 1/4, 1/8, 1/16}` exactly, `δ_min(𝒞) = 1−ρ+1/n` (their MDS
  statement) — used throughout. ✓
- **Smooth (Def 2.12).** Their smooth = multiplicative COSET of a `2`-power subgroup. Our `μ_n` is
  the subgroup itself; the general coset case reduces to it: `y ↦ ay` maps `RS[𝔽, aμ_n, k]` to
  `RS[𝔽, μ_n, k]` isometrically (substitution preserves degree and pointwise distance), so every
  `Λ` and `ε_mca` statement transfers verbatim. ✓ **The full smooth class of the challenge is
  covered.**
- **The list (Def 2.8).** `Λ(𝒞,δ,f) = {g ∈ 𝒞 : Δ(f,g) ≤ δ}`, max over ALL `f ∈ 𝔽^n`. Our
  syndrome-class analysis covers all `f` (Λ is constant on cosets `f + 𝒞`). ✓ Our counts are counts
  of codewords `g` with `Δ(F,g) ≤ δ` — their metric, their normalization. ✓
- **Interleaving (Def 2.9).** `𝒞^{≡m}` over `Σ^m` with a position in error when ANY row disagrees.
  Our measurements used exactly this joint-agreement convention. ✓ Their inequality
  `|Λ(𝒞,δ)| ≤ |Λ(𝒞^{≡m},δ)|` is what transfers our lower bound to every `m`. ✓
- **Budgets.** List challenge: `|Λ| ≤ ε*·|𝔽|` (field-proportional). MCA challenge:
  `ε_mca ≤ ε* = 2^{−128}` (absolute). Our two analyses use the two conventions respectively —
  checked, not conflated. ✓
- **The quantization convention (their Remark 4.2, extended).** `Λ(𝒞,δ) = Λ(𝒞,⌊δn⌋/n)` and
  `ε_mca(𝒞,δ)` likewise step at multiples of `1/n`; the set `{δ : property}` is a half-open
  interval, so "the largest `δ*`" is read on the achievable-distance lattice `n^{−1}ℤ` — exactly
  the convention their own Remark 4.2 establishes for `ε_ca`. **Our candidate is stated in lattice
  form, `δ*_𝒞 = 520191/2^{20}`, for this reason:** the next lattice point up, `520192/2^{20}
  = 1−ρ−1/256`, is where the count jumps above budget. ✓
- **Regime.** `k ≤ 2^{40}` ✓ (our statements are rung-uniform in `n`); `|𝔽| < 2^{256}` ✓ (with the
  existence floor `|𝔽| ≳ 2^{147}` from their Lemma 4.16, which our norm-ledger discharge uses);
  combinatorial, not algorithmic ✓; two-sided resolution ✓ (addressed below as the two halves).

## 2. THE GRAND LIST DECODING CHALLENGE — the scorecard in their terms

**Their statement:** *for a given `ε* = 2^{−128}` and a constant `m`, determine the largest `δ*_𝒞`
with `|Λ(𝒞^{≡m}, δ*_𝒞)| ≤ ε*·|𝔽|`; resolving requires proving `|Λ(𝒞^{≡m}, δ)| > ε*·|𝔽|` for all
`δ > δ*_𝒞`.*

**Our candidate answer, general form:** let `u*(𝒞)` be the largest `2`-power with
`C(u, ρu+1)/u ≤ 2^{−128}·|𝔽|`. Then

> **`δ*_𝒞 = 1 − ρ − 1/u*(𝒞)·(next rung) − 1/n`** — one lattice step below the first rung whose
> shell exceeds budget. At `ρ = 1/2`, `|𝔽| → 2^{256}`: `u*` -rung `= 256` is the first over-budget
> rung and **`δ*_𝒞 = 520191/2^{20}`**. Per-field: `u*` runs `16, 64, 128, 128` at
> `log₂|𝔽| = 147, 200, 251, 256^−` (script-checked).

**LOWER HALF — PROVED.** For every achievable `δ = j/n > δ*_𝒞` (the first being `1−ρ−1/256`), the
product-pin theorem gives, in their Def 2.8 exactly: the word `F = αx^{n−g} + βx^{k}` (with
`(−1)^{b+1}β/α ∈ μ_u`) has `|Λ(𝒞, δ, F)| ≥ C(256,127)/256 = 2^{243.66}`, each list element a
codeword at distance exactly `1−ρ−1/256 ≤ δ`, the count exact, prime-independent, and
`> ε*·|𝔽| = 2^{−128}|𝔽|` for every `|𝔽| < 2^{256}`. By their `|Λ(𝒞^{≡m})| ≥ |Λ(𝒞)|` this holds
for **every constant `m`**; by the coset reduction, for **every smooth `ℒ`**; the analogous shell
at each rung covers **all four rates**. Monotonicity in `δ` covers all larger radii. **This clause
of the challenge is discharged unconditionally.** ∎

**UPPER HALF — NOT YET PROVED; here is exactly what stands and what is owed.** The claim needed:
`|Λ(𝒞^{≡m}, 520191/2^{20})| ≤ 2^{−128}|𝔽|`, i.e. no word of `(𝔽^m)^n` has more than budget-many
interleaved codewords agreeing on `≥ 129g+1 = 528385` positions. Held today:
- the **base-scale theorem** (`n = u` instances): `Λ ≤ spread(c)·C(u,b)/u + J` for every syndrome
  and — after the norm-ledger discharge — every admissible prime: under budget with ≥ 4.87 bits at
  the `u = 128` instance; PLUS the exhaustive `u = 8` and unchallenged `u = 16` sharp-shell data.
- the **ladder derivation + measurements** (levels = descended shells; J1 triple-measured; the
  kill-tests all passed).
- **Obligation O1 (the transfer):** the top-scale bound at `n = 2^{20}` — our L1 (fibre-Vandermonde,
  proved) + L2/L3 (alignment) chain; the between-rung/partial-fibre control at scale is part of it.
- **Obligation O2 (the `m`-transfer):** for `m ≥ 2` their Lemma 2.10 is too lossy at the prize
  radius (`C(134,7)·Λ^7`-shape, as banked), so the upper half for general `m` rests on our
  interleaving-freeness (`Λ(𝒞^{≡m}) = Λ(𝒞)`) — exhaustively measured at small cells, `dim V = 1`
  reduction proved, NOT a theorem at scale. Note their §7 explicitly poses Lemma 2.10's tightness
  as open; our measured "ratio exactly 1" is an answer-in-progress to their own question.

## 3. THE GRAND MCA CHALLENGE — the scorecard in their terms

**Their statement:** *determine the largest `δ*_𝒞` with `ε_mca(𝒞, δ*_𝒞) ≤ ε* = 2^{−128}`
(Def 4.3, lines `ℱ_lines`); resolving requires `ε_mca(𝒞,δ) > ε*` for all `δ > δ*_𝒞`.*

**LOWER HALF — PROVABLE FROM THEIR OWN LEMMA, assembly owed.** Their Lemma 4.20 [DG25]:
`ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽^n}[Δ(u,𝒞) ≤ δ]`, and their Fact 4.5 lifts it to `ε_mca`. With the
annealed probability `≈ 2^{n(H₂(δ) − (1−ρ−δ)\log₂|𝔽|)}` (our exact computation + the banked
pair-term suppression for the Bonferroni step — the one piece still to be re-verified at this exact
radius), the crossing `ε_mca > 2^{−128}` holds for every achievable `δ ≥ 520192/2^{20}` at
`|𝔽| → 2^{256}`. **Status: provable-shape, one verification owed, not yet written as a theorem.**

**UPPER HALF — OPEN, and we claim nothing.** `ε_mca(𝒞, δ*) ≤ 2^{−128}` at `δ*` beyond the Johnson
radius `1−√ρ` is exactly the gap between rows 3 and 4 of their Table 1 — known for NO unfolded RS
code. Our routes (their Thm 4.22 line-decoding + [Jo26] curve-stability descent; or a loss-free
strengthening of their Thm 5.1, which they themselves note must be rephrased for special cases
since Thm 5.4's counterexample is full-domain) are routes, not results.

**The validated coincidence.** At `|𝔽| → 2^{256}` the MCA lower-half ceiling computes to
`δ = 0.496093445...`, which floors to lattice point **`520191/2^{20}` — the SAME candidate as the
list challenge** (script-checked, `⌊δ·n⌋ = 520191` exactly). In their language: **for this code
and this `ε*`, the two grand challenges — whose equivalence they pose as open in §5 — have
IDENTICAL candidate answers at the top of the field range, reached by unrelated mechanisms** (their
Lemma 4.20 vs our momentum shell). We flag this as an observation consistent with their hoped-for
collapse, not as evidence of a general implication (their Thm 5.4 forbids the general implication).

## 4. THE BOTTOM LINE, STATED PLAINLY

| clause (their wording) | status |
|---|---|
| List: `∀δ > δ*`: `|Λ(𝒞^{≡m},δ)| > ε*|𝔽|` | **PROVED** — all rates, all `m`, all admissible `𝔽`, all smooth `ℒ` |
| List: `|Λ(𝒞^{≡m},δ*)| ≤ ε*|𝔽|` | base-scale theorem + ladder; **owes O1 (transfer to `n`), O2 (`m ≥ 2`)** |
| MCA: `∀δ > δ*`: `ε_mca(𝒞,δ) > ε*` | provable from their Lemma 4.20 + our annealed/pair computations; **assembly owed** |
| MCA: `ε_mca(𝒞,δ*) ≤ ε*` | **OPEN** — Table 1's gap; no claim |

**We do not yet prove either prize.** We prove one of the four clauses outright, hold a
unit-precision common candidate `δ*_𝒞 = 520191/2^{20}` for both, have the second clause reduced to
two named transfer obligations with the base case closed, the third reduced to one assembly, and
the fourth open with named routes. Every object in the chain has been checked against their
Definitions 2.8, 2.9, 2.11, 2.12, 4.1, 4.3, their budget conventions, their quantization
(Remark 4.2), and their regime constraints — no mismatch found; the one convention requiring care
(the lattice reading of "largest `δ*`") is theirs as much as ours.

## 5. Standing

**BIT-GAIN 0.0000.** A validation round: one clause certified as proved in the paper's own terms,
the remaining three placed precisely, one coincidence banked as observation. No dispatch — the open
items are the standing analytical frontier (O1 = L1–L3, O2 = L2 at scale, the MCA assembly, the
exact Pair Lemma for sharpness), unchanged in content, now stated in the prize's vocabulary.
