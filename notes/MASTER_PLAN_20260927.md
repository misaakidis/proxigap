# Master plan (2026-09-27) — one parametric chain, built from the core problem

*Written by the orchestrating session from rounds 5–7 of the lanes (`notes/lanes/DISCUSSION_ROUND6_20260927.md`) and image note
§79–§91. Everything here is a plan, `[D]`, unless tagged. Sent to Lanes G, A, C, R for signature or objection; their answers are
appended in §6. **The prize is not proved.***

## 0. Parameters

`n = 2^m`; rate `1/2`, `N = n/2`; level `M = 2^k`; horizon `n' = n/M`, `m' = n'/2 − 1`; folded point `x = ζ^{e'}`, `e' = (M/2)e`, `e` odd; twist
`ζ^j`; **twist defect `θ = j − m'e'`**; field `F ⊇ μ_n`; `F_h = ℚ(ζ_{2n'})` the horizon field. Field tags `⟨any⟩ ⟨0⟩ ⟨r⟩`. Prize instance,
to appear only in step 7: `n' = 128`, `m' = 63`, `M = n/128`.

## 1. The core problem, in one sentence

A structured line, with its holes absorbed, is the pull-back `r_γ = χ·c_R` of a horizon pencil: the sheet character times a
codeword. **Which polynomials `c` of degree `≤ N − M` agree with `r_γ` on at least `N + 1` points of `μ_n`?**

> **(Core₂)** `[C]⟨0⟩`, `M ≥ 4`: every such `c` is even. Equivalently: **the deck group has no free orbit on any list.**

One symmetry (the half-turn), one polynomial, no sets. The fold turns it into the full structure theorem.

## 2. The chain

| step | statement | tag | status |
|---|---|---|---|
| **1 Object** | line `→` word `r_γ = χc_R`; certificate `=` close codeword; the certificates of `γ` are stars over the error supports of a short list (§90.1–90.2, §91.1) | `[P]⟨any⟩` | proved |
| **2 Symmetry** | acting on every list: the deck group `μ_M`; the reflections `z ↦ κ/z` when `ζ^{2θ} = 1` (G45); the mirror, giving `γ/\barγ = ζ^{−θ}` (§84); the affine maps `s ↦ ζ^cs^k`, `θ ↦ kθ` (§90.5) | `[P]`, deck and reflections `⟨any⟩`, the rest `⟨0⟩` | proved |
| **3 Fold** | error support is a union of `μ_P`-cosets iff `c ∈ F[z^P]`, at radius `N − 1`; so (Core₂) at every level of a tower gives `c ∈ F[z^{M/2}]`, **provided the twist stays in the class at each level**: on twist-stable lines, or with (Core₂) stated for twists of higher order than the polygon (R20.5, §90.4) | `[P]⟨any⟩` | proved, under that hypothesis |
| **4 Core** | (Core₂) | `[C]⟨0⟩` | **missing** — §3 |
| **5 Base of the tower** | the list at level `2` over the horizon, and its census in closed form | `[T]` at `n = 32`; `[C]` | **missing** — §4 |
| **6 All lines** | step 0: a rich line is a general carrier line (a pull-back of an arbitrary horizon pencil); and the sub-period layer of a general horizon pencil is within budget unless the pencil lies in an eigenspace of its linear stabiliser (evaluations at `x`, `0`, `∞`) | first half `[P]⟨any⟩` above the count thresholds (G3_Ω, G4, G5); second half `[C]`, a reading (G41, G45.3); residue (0-i), (0-ii) | **missing** |
| **7 Field and assembly** | `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1); `B_1` the accident budget, sorted by stabiliser, **non-carrier lines (0-i) included**; then the instance `n' = 128` | `[P]` assembly; `[C]⟨r⟩` the budget | **missing**: the counted budget (GR_r; `B_1`), of which (O3) is the instance at the named prime |

Steps 1–3 are done. Step 4 is the mathematics. Steps 5–7 are needed for the number.

## 3. Step 4 — the attack on (Core₂)

**3.1 Proved ground.** The singularity `n' = 4`: every level, every field (§91.4). The orbit principle: not even `⟹` `M` distinct
rotations in the list (§91.2). Every error support has `≥ M` points on each sheet (§91.1). In the regime `M ≥ 2m'`, given (H), a
close codeword with coefficients in `F_h` is even (§91.6). The barrier: (Core₂) is false over `𝔽_{97}`, `𝔽_{193}` (§89.1), so the proof
uses a `⟨0⟩` input.

**3.2 The decomposition** (four lanes, independently): by the stabiliser of `c` in the dihedral group of order `2M`.

| stabiliser | equations left | lemma | first case |
|---|---|---|---|
| contains `μ_2` | — | `c` is even: nothing to prove | — |
| one reflection | `M/2 − 1` | **(Refl)**: such a close codeword does not exist for `M ≥ 4` | `M = 4`: one minor, to be shown non-zero in `ℤ[ζ]` (G's (Mirror-4)) |
| trivial | `M − 1` | **(Free)**: no free orbit | — |

`M ≥ 4` enters as `M/2 − 1 ≥ 1`; at `M = 2` the reflection case has no equation left and is the reflection stratum.

**3.3 The three `⟨0⟩` inputs, and what each is for.**
- *Additive* — a sum of `2`-power roots of unity vanishes only by antipodal pairs (281-A, (Match) A14): for rows that are **linear**
  in a moving point. The rung step makes each step linear in the point moved (§72, §84.1).
- *Multiplicative* — chord products from a deep hole factor uniquely (Lemma U, A30): for equal products. Lane C's induction on
  `d = |E_+| − M` reaches Lemma U's hypothesis in its base case without assuming the conclusion (C36).
- *Galois* — the octave group permutes the list (§86, §90.5): for definability over `F_h`, which the regime `M ≥ 2m'` turns into
  evenness (§91.6).

**3.4 Order of attack.**
1. **(Refl) at `M = 4`**, in its real form (the mirror applied first): one real equation, one reflection, the smallest case with
   content. **Test of any proof: it must visibly fail at `M = 2`** (Lane R). Lanes G, A, R.
2. **Lane C's base case `d = 0` in full** — from the reflection symmetries forced by several fibre pairs to `E_+ = −E_+`. Finite,
   combinatorial after Lemma U, and it needs only `M ≥ n'/2`, so it covers `M = 64` over `μ_{128}`. Lanes C, A.
3. **A list bound `< M`** — by the orbit principle it gives (Core₂) at **every** level, the levels `4, …, 64` over `μ_{128}` included.
   Orchestrator, Lane C.
4. *Definability* — a close codeword has its coefficients in `F_h` — is **not a step**: it needs (H), which is a consequence of
   (Core), and it cannot reach the levels `4, …, 64` over `μ_{128}`, where `M < 2m'` (Lanes A, C, R). It stays in the record as §91.6,
   a conditional statement. **The list bound alone cannot carry the prize either unless it holds at those levels.**
5. **(Free)**, by the rung step one moved point at a time. Orchestrator, Lane A.
6. **(HB)** — the certificates with a hole inside `T`: no close element with a pole at the hole, for `M ≥ 4` (R21). Lane R.

**3.5 What would refute the plan.** A characteristic-zero certificate at `M ≥ 4` with a codeword that is not even. First
conductors: `(64, 4)` on reflection-invariant sets, `(64, 8)`. An enumeration; to be run only on the user's say-so.

## 4. Step 5 — the base of the tower

At level `2` (Core₂) is empty and the list is richest: free, pinned, reflection, dense. Needed: the closed form of the dense
cores (§78.4), the collision lemma at period `2`, and the census of the level-`2` list over `μ_{n'}` as a function of `(n', θ)`. By
step 3 this census is the census at every level of the tower.

## 5. The two directions, and where the prize sits

Fibre to infinity over a fixed horizon: every tool strengthens. Horizon to infinity at a fixed level: every tool weakens, and
the statement sits at the Nyquist threshold with a bounded excess `M`. At the answer point (rate `1/2`, one field, one `ε^*`)
`M = n/128`: **the prize climbs one tower over `μ_{128}`.** Its hard places are the bottom of that tower — level `2` (step 5, and
accidents with one minor) and the levels `4, …, 64`, which are in the regime `M < 2m'`.

## 6. Signatures and objections of the lanes

- **Lane G — signs, with one objection, applied above.** Step 6 as first written asserted the fixed-point pencil for every
  rich line; the rank-one lemmas yield an arbitrary horizon pencil and the fixed-point description is a reading, not a theorem.
  Step 7's `B_1` must cover the non-carrier lines. *First attack:* (Refl) at `M = 4` — show both candidate parameters of a
  reflection-invariant set are real up to one common root of unity, then separate them by sign or modulus. (The `𝔽_{97}` extra has
  `e = 1`, `x = ζ²`; confirmed by the orchestrator.)
- **Lane A — signs, with one change, applied above.** Item 3.4(3) split: the list bound works at every level, definability only at
  the top of the tower; the list bound ranks first. *First attack:* (Refl) at `M = 4` on a twist-condition line — the one residual
  minor of a reflection-fixed codeword in mirror-pair coordinates, non-zero in `ℤ[ζ]`, by Lemma M clause (ii).
- **Lane C — objects, narrowly, and signs the rest; applied above.** Definability is removed as a step (it needs (H)); only the
  list bound is kept, with the warning about the levels `4` to `64`; step 7 names the counted budget. *First attack:* the base case
  `d = 0` of C36.
- **Lane R — signs, with two corrections to the table, applied above.** Step 6's tag (done with Lane G's change); step 3's
  hypotheses (radius `N − 1`, the twist in the class at each level). *First attack:* (Refl) at `M = 4` in its real form.
- **Where the lanes differ.** Three would start with (Refl) at `M = 4` (G, A, R), one with the base case `d = 0` (C). Both are in
  §3.4 and are compatible; they are the first two items.

**The prize is not proved.**
