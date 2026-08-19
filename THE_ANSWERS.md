# THE ANSWERS
### The programme's answers to the two Grand Challenges, in their own terms
**2026-08-16.** Companion to `THE_REDUCTION.md`. The challenges are quoted from the prize
statement ([ABF26], ePrint 2026/680); parameters `𝒞 = RS[𝔽, μ_{256}, 128]`, `ρ = 1/2`,
`ε* = 2^{−128}`, `|𝔽| = p ≈ 2^{255}`, `p ≡ 1 (mod 256)`. Status tags: **[PROVED]** (this
programme, unconditional), **[RSD]** (conditional on the Regev–Stephens-Davidowitz stable-lattice
conjecture, applicable by Theorem 132-A), **[OPEN]**.

---

> ### ⚠ AUDIT NOTICE — ROUND 331 (2026-08-19)
> This document's **MCA attack-side tag does not survive [ABF26] Def 4.3**, under which `ε_mca`
> counts **bad `γ` for one fixed pair** and each agreement set certifies **at most one** `γ`
> (Lemma 331-A1). The `2^{251.66}` family attacks `δ = 127/256` (both challenges: R125's list,
> and the quotient/deep-hole pencil 331-C — unconditional), **not** `126/256`; at threshold 130
> the best known pencil (antipodal) yields `≤ C(128,65) = 2^{124.15}` bad `γ`, under every
> admissible allowance. R142-A's premise "MCA needs no realisation" is retracted.
> **Candidate correction: `δ*_mca = 126/256 = δ*_list`**, decided either way by the per-pencil
> rank-1 bound (T4). Also: §2's `m ≥ 2` GGR11 evidence is provably insufficient at the prize
> point (needs `|Λ| ≤ 2^{17.2}`; census gives `2^{124.15}`). The body below is kept as written
> for the record. See `notes/PRIZE_PROOF_ROUND331_20260819.md`.
> **Source-validated in R332 (2026-08-19)** against `2026-680.pdf` itself: Lemma C.1's bad-challenge
> set is `Λ_ℱ = {Σ_{α∈S}α : S ∈ ℱ}` — distinct *values*, one per class — and Remark 6.14 states no
> attack beyond `ε_ca`-level value-counting is known. See `notes/PRIZE_PROOF_ROUND332_20260819.md`.
>
> **T2 written, R333 (2026-08-19).** `ε_mca(𝒞, 127/256) ≥ 2^{-12.38}` unconditionally, for every
> admissible `p`: `notes/PRIZE_PROOF_ROUND333_20260819.md`. Address mechanism: `…ROUND334…`.
> Seam as address-collision, rank-1 (335-C/B/A/D): `notes/PRIZE_PROOF_ROUND335_20260819.md`.
> T3/T4/T5 not proved.

## 1. The Grand MCA Challenge

> *Determine the largest `δ*` such that `ε_mca(𝒞, δ*) ≤ ε*`.*

### Answer: `δ*_mca = 125/256 = 0.48828125` — conditionally, with the following two-sided status.

**Attack side (`δ > 125/256` ⟹ `ε_mca > ε*`): essentially PROVED.**
For `δ ∈ (125/256, 126/256]` the agreement threshold is 130, and the C.5/C.7 ladder family at
`t = 2` — all size-129 sets sharing a syndrome, `2^{251.66}` of them — exceeds `ε*|𝔽| = 2^{127}`
by 124 bits. The attack is executable and was reproduced at `n = 16` with C.7's constants exact
(R122–R123). Monotonicity in `δ` extends it upward. **[PROVED** in the programme's class framing,
which is LANDING C.5–C.7's own**]**

**Safety side (`ε_mca(125/256) ≤ ε*`): [RSD] on classes, [OPEN] in full.**
At threshold 131 every coset-structured family is a syndrome class; Theorem B + Theorem 132-A +
RSD give `max_λ N₃(λ) ≤ C(128,65)·1.0052 = 2^{124.16}` — **margin 2.85 bits**, robust for all
`log₂ p ≥ 181` (R132). The remaining distance to a full proof:
1. **[RSD]** itself — named, proved through rank 32 unimodular (Kominers 2026), open in general;
   unconditionally the residual stands at `ρ_{0.505}(𝔭) ≤ 2^{102.46}` vs needed `2^{2.85}`.
2. **[OPEN]** the all-words quantifier: that no *unstructured* word beats the classes. The exact
   bookkeeping is R136's excess profile; the fold-induction scheme (R139) localises it to one
   boundary lemma; nothing above Johnson is proved for any fixed domain, and R135 shows any proof
   must extract ≈100 bits from the domain beyond its distance distribution.

**Why exactly this value.** `n = 256` is the last power of two with `δ* = 1−ρ−3/n` rather than
`1−ρ−2/n`: the `t = 2` crystal misses `2^{127}` by exactly the Gaussian normalisation
`√(πn/4) = 2^{3.83}` (the availability law, R111). The design edges (`n ≈ log₂|𝔽|`, `ε*` two
rungs' worth above the crystal, the MacWilliams fixed rate `ρ = 1/2`) all sit on this coincidence.

---

## 2. The Grand List-Decoding Challenge

> *For a constant `m`, determine the largest `δ*` such that `|Λ(𝒞^{≡m}, δ*)| ≤ ε*·|𝔽|`.*

### Answer (m = 1): `δ*_list = 126/256 = 0.4921875` — **one rung above the MCA answer**, conditionally.

This split is new to the programme (found 2026-08-16, this round) and the reason is sharp:

**Attack side (`δ > 126/256`): PROVED.** At threshold 129 the word `w = x^{n−1} + x^{k}` has
`2^{243.66}` *distinct codewords* at agreement exactly 129 (R125's family; verified as a genuine
list, 715 elements at `n = 16`, delta profile `{9: 715}`). `2^{243.66} > 2^{127}`. **[PROVED]**

**Safety side (`|Λ(𝒞, 126/256)| ≤ 2^{127}`): [RSD] on the structured side, [OPEN] in full — with
a ~66-bit margin instead of 2.85.** A list element at agreement 130 for a word with top
coefficients `(1, −λ, ν)` requires its agreement set `S` (size 130) to satisfy **two** pinned
symmetric conditions `e₁(S) = λ` **and** `e₂(S) = ν` — the `x^{129}` and `x^{128}` coefficient
matches. So the `t = 2` list family is a *two-pinned class at `s = 130`*, exactly the object of
the two-level Theorem A/B (R140–141): under RSD it is `≈ 2^{61}`, not `2^{251.66}`.
**Measured confirmation** (`n = 16`): at the generic prime `p = 1153`, *every* tested word
(~60: C.5 with matched `λ, ν`, R125 words, monomials) has an **empty** list at agreement ≥ 10,
while at `p = 17` the best is 32 ≈ the background `C(16,10)/p² = 27.7` — identifying R122's "35"
as a small-`p` background artifact, exactly as the two-pinned analysis predicts.

**Why the two challenges differ by one rung.** The MCA attack at `t = 2` counts *sets* (no word
must realise them simultaneously); the list attack at `t = 2` must realise them against one word,
which costs a second symmetric-function condition, and R125's `μ_n`-fiber bonus — the only known
way to win a condition for free — **is one-shot** (R125: `e_b(B) ∈ μ_n` has only `n` values;
every other `e_l` ranges over `𝔽_p`). One free condition = one rung of difference.

### Answer (constant m ≥ 2): conjecturally the same `δ* = 126/256`. [OPEN]

Evidence: (i) interleaving with a common word does not square delta-profile lists (their agreement
sets overlap in ≈ `τ²/n < τ` positions — R139's measured profiles); (ii) the fold embedding
`(a,b) ↦ a(x²) + x·b(x²)` maps `Λ(RS[μ_{n/2}]^{≡2}, δ)` *injectively* into `Λ(RS[μ_n], δ)` — the
`m = 2` challenge over `μ_{128}` embeds in the `m = 1` challenge over `μ_{256}` exactly, so
interleaved structure is already priced into the plain answer one level up; (iii) [GGR11]
Lemma 2.10 bounds the blow-up by constants for `δ` bounded away from `δ_min`. A proof for all
constant `m` is open. ([Jo26]'s interleaving-stability would help but is unreviewed and is kept
off the critical path — R141.)

---

## 3. The one-table summary

| challenge | answer | attack side | safety: structured | safety: all words |
|---|---|---|---|---|
| MCA | **`125/256`** | [PROVED], `2^{251.66}` at `t=2` | **[PROVED for all but `≤ 2^{−101.7}` of admissible fields** (Thm 143-A)**]**; for a *given* field [RSD], margin **2.85 bits** | [OPEN] |
| list, `m=1` | **`126/256`** | [PROVED], `2^{243.66}` at `t=1` | same almost-all coverage (inherited); for a given field [RSD], margin **~66 bits** | [OPEN] |
| list, `m≥2` | `126/256` conj. | inherited | inherited + fold embedding | [OPEN] |

**Theorem 143-A** (R143): by a first-moment over the prime window `[2^{254}, 2^{256}]` with the
divisor bound `#{P : r ∈ 𝔭_P} ≤ ⌊64log₂‖r‖²/254⌋` (whose `D = 0` band *is* the norm certificate)
and exact `θ₃^{128}` shell counts, the exceptional-prime density is `≤ 2^{−101.7}` —
**unconditional**, every constant explicit.

Both answers are conditional on the same single named conjecture (RSD) for their structured
sides, and on the same single open quantifier (all words past Johnson) for their full statements.
The unconditional frontier: `ρ_{0.505}(𝔭) ≤ 2^{2.85}` (needed, MCA rung) against `2^{102.46}`
(proved); the relaxed rung-4 form `ρ_{0.707}(𝔭) ≤ 2^{63}` (Open 140-A′) against `2^{133.8}`.

**The prize — either challenge, fully — is not proved.**

## 4. The two-gate conditional form [added R217, 2026-08-17]

After the analytic campaign (rounds 187–216; syntheses `SYNTHESIS_SESSION_187_211`, notes
R212–R216), the conditional content of both answers compresses to exactly two gates:

> **(G1) The concentration gate** *(downstairs / all-words)*, final one-line form (R227-0d): for
> every marked point `y₀` and 16-set `{σ_j} ⊂ μ_64`,
> `#{T ⊂ μ_256, |T| = 63 : G_{P_T} ≠ 0, S | G_{P_T}} ≤ 2^{126}`-grade — equivalently, **no
> nonzero coset of the crystal band contains `2^{68}`-grade divisors** (`N₁₆ ≤ 2^{68}`).
> *(R218's softening to `2^{98}` was withdrawn by the balance audit R227-0: budget-critical
> fibers are automatically resonant — balance is the fiber's entry fee, paid once by the
> crystal, so every planted exotic carries full completion mass; the `2^{98}` demand survives
> only on the dissonant stratum, where everything is light.)* **Proved unconditionally:
> `N₁₆ ≤ 2^{105.2}`** (refined packing, R226-C: `±`-freeness + node-root avoidance) — the gate
> is **≈ 37 bits wide (resonant stratum) / ≈ 7 bits (dissonant)**. Cluster structure: companions
> over a core form the split locus of an explicit `(q−16)`-dim linear system; `M₁₇ ≤ 6`
> (R227-A). Measured true at `n = 16` with ~10 bits of room.
>
> **(G2) The unit-theta evaluation** *(upstairs)*, in two quantifier strengths (split R226):
> **(G2-given)** — for the given field, the log-unit-lattice theta at `t′ = 4.6` is below
> `log 7.18` at its Hecke point; *finitely certifiable* (truncation + AD-floored tail schema,
> R226-E). **(G2-uniform)** — the same for every admissible field: holds outside an explicit
> `2^{−125}`-grade-measure neighbourhood of the unit lattice on the log-unit torus (the
> Archimedean twin of 143-A's exceptional set); sits at R211's knife edge (`1.93` vs `1.97`), so
> only a sharp-constant page (189-B) or the effective-Hecke route (R225 §5) can close it.

**Theorem (conditional).** (G1) + (G2) ⟹ both Grand Challenges at their exact values
`δ*_mca = 125/256`, `δ*_list = 126/256`, via the proved reduction chains of rounds 111–216
(upstairs: 189-A → 195-C → 197-B → 196-A → 191-A → 193-A → 194-B → 196-B → 211-A → 196-C;
downstairs: 172 → 192-A → 198 → 199/200 → 201 → 202 → 203 → 204/205 (as corrected in R214) →
215-A/B/C → 216-A/B → 217-A, softened by 218, baselined by 225-A/226-C). Grade-level constants
and the boundary strata are catalogued debts (see the round fences); the two gates are the
entire conditional content.

**The prize is not proved. It is two gates wide.**
