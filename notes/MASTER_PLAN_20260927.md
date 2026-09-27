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

---

## 7. The plan in mechanisms (later statement; it wins over §2–§3 where they speak in cases)

*Asked that everything be explained by mechanisms and not by sub-cases in `j`, `M`, and that conjectures be stated as such. No
statement below distinguishes a level or a twist. `[D]` unless tagged. Sent to the four lanes for feedback; answers in §8.*

**7.1 The mechanisms, all proved.**

| mechanism | what it says | tag |
|---|---|---|
| **the fold** | the word of a rich line sees the polygon only through `z ↦ z^M`: it is constant on the fibres, which are the orbits of the deck group | `[P]⟨any⟩` |
| **the sheet** | the word is the sheet character times a codeword: it has two centres, `+c_R` and `−c_R`, one per sheet, and is not a codeword only because of the sheet | `[P]⟨any⟩` |
| **padding** | the certificates of one parameter are the stars over the error supports of a short list of codewords; a rung is a count of padding points; adding a point is a first-order filter, removing one leaves its pure tone | `[P]⟨any⟩` |
| **the symmetries of the word act on its list** | rotation (the deck group), reflection (inversion through the folded point), the mirror (inversion with conjugation), the octave (Galois composed with the rotation that restores the folded point) | `[P]`; rotation and reflection `⟨any⟩` |
| **the twist defect** | one invariant `θ` of a line over its folded point: it is the angle of the phase law, it says which reflections exist (`2θ = 0`), and the octave multiplies it by odd numbers | `[P]` |
| **symmetry of the support is algebra of the codeword** | the error support is stable under a subgroup of rotations iff the codeword is a polynomial in the corresponding power | `[P]⟨any⟩` |
| **the smooth domain** | additive: sums of roots of unity vanish only by antipodal pairs; multiplicative: chord products from a deep hole factor uniquely; ramified: every chord from a deep hole is the same prime times a unit | `[P]⟨0⟩` |

**7.2 The conjectures.**

> **Conjecture I (the symmetry conjecture)** `[C]⟨0⟩`. *A codeword close to the word keeps the rotations of the word, up to one bit:
> its stabiliser in the deck group has index at most two.*

Uniform in the level. Where the deck group has order two it says nothing, and that is where the reflection stratum lives; one
level up it says "every close codeword is even"; with the fold it is the structure theorem (E4) at every level. *The mechanism
proposed for the one bit:* the folded point is a half-point of the horizon; one level below it has two square roots, and the
word — which has its poles on the fibre over the folded point — can tell those two apart and nothing finer. **This explanation is
itself a conjecture; no lane has derived the bit from it.**

> **Conjecture II (no accident in characteristic zero)** `[C]⟨0⟩`. *Every equation left to a certificate after its symmetries are
> used is an identity between two single roots of unity.* (Lane C's torsion cosets; core §15 E6.)

> **Conjecture III (rich lines)** `[C]`. *A line with many bad parameters is a pull-back* (`[P]⟨any⟩` above the count thresholds),
> *and its horizon pencil lies in an eigenspace of its linear stabiliser.*

> **Conjecture IV (the accident budget)** `[C]⟨r⟩`. *Over a prime field the certificates that do not hold in `ℤ[ζ]` occur at the rate
> `q^{−s}`, `s` the number of equations left after the symmetries of the set are used.* `[T]` at one conductor on the line without
> reflections; in excess on the line with them (§91.9).

**7.3 The three inductions, each one step at a time.** Along the **fold**: down a tower over a fixed horizon, the same statement at
every step (proved as a mechanism; its content is Conjecture I). Along the **rung**: one padding point at a time, the same line
and the same parameter (proved). From the **singularity**: the horizon of four points, where a count of agreement pairs settles
Conjecture I over every field (proved) — and no count can do so beyond it, because beyond it the statement is false over small
fields.

**7.4 The attack, by mechanism.**
1. *Reflection first.* A codeword fixed by a reflection, read through the mirror, satisfies real equations; show they have no
   solution beyond the one bit. Any proof must use the bit, i.e. must say nothing where the deck group has order two.
2. *Sheet exchange.* Induct on the excess of the error support on one sheet over its minimum; in the base case the multiplicative
   rule applies without assuming the conclusion.
3. *Short lists.* A codeword that loses more than one bit has at least four rotations in the list; any bound on the list below
   the order of the deck group gives the corresponding part of Conjecture I.

**The prize is not proved.**

## 8. Feedback of the lanes on §7

- **Lane A (A43).** Hidden cases: "which reflections exist" — the inversion through the folded point always acts on the pair
  (line, list), sending `θ` to `−θ`; a line is acted on by its stabiliser. Conjecture I is the right uniform statement. **The bit is
  the unique non-trivial real character of the deck group**: a deep hole lies on a mirror axis, distances see the polygon modulo
  reflection, reflection sends the character `k` to `−k`, and comparing deep holes kills every `k ≠ −k` and cannot kill the sign
  character; that is Lemma M's mirror clause. Proved for sets with constant bulk modulus on the fibre; conjectural for
  certificates. Conjecture II names the residue, not the mechanism: the mechanism is **matching** (sums vanish term against
  antipodal term, chord products agree chord against chord). Add (HB). No list-length conjecture: false at `(32, 4)`.
- **Lane C (C38).** Hidden cases: the twist — **the 2-adic valuation of `θ` is the number of fold steps the pencil survives**; "the
  horizon of four points" — the mechanism is that two fibres determine a codeword; Conjecture IV's `s` — an accident is an event
  of the base, inherited by everything padded over it or rotated from it. Conjecture I is right for the structure and not
  enough for the number. A competing mechanism for the bit, (Bit) `[C]`: the index is bounded by the order of the sheet character,
  the word having as many centres as that character has values; at rate one quarter the two mechanisms give different answers.
  Add Conjecture V, the count.
- **Lane R (R23).** Rows of 7.1 marked proved that are not, as written: *the fold* — "a rich line" is Conjecture III; `[P]⟨any⟩` for a
  carrier line with its holes absorbed and outside `T`; *the sheet* — rate `1/2` only; *padding* — the stars are `[P]`, "short list" is
  `[T]`; *the symmetries* — the octave maps the list of a line to the list of the line `kθ`, and that it acts on one list is (H),
  `[C]`; *the smooth domain* — the multiplicative rule is `[P]` given the classical independence of the cyclotomic units.
  Conjecture I: says nothing at deck order two ✓; in the larger group "index at most two" is wrong (`μ_{M/2}` has index four there
  and occurs) — the uniform statement is **the stabiliser meets the rotations in index at most two**. **The proposed mechanism of
  the bit is a restatement, and as worded it is wrong**: the word is a function of `z^M` and cannot tell the two square roots
  apart; the codeword does. It explains why index two occurs, not why index four does not. Conjecture IV: `[T]` against, on the
  line with reflections.
- **Lane G (G50).** Hidden cases: "reflections exist when `2θ = 0`" and "the octave multiplies `θ`" are **one mechanism** — the
  reflection is `k = −1` of the same group acting by `θ ↦ kθ`, a line's stabiliser is the stabiliser of `θ`; `k = ±1` act linearly over
  every field, the others semilinearly. "Says nothing where the deck group has order two" is a case in the level; the rule that
  replaces it: **symmetries fuse the rows into orbits, and the equations left are the orbits minus one.** The singularity is a
  parameter; the mechanism is that the phases live in a plane. Conjecture I is right in the deck group; its sharpening to the
  full linear group is false at the bottom (G28's mixed family). On the bit: the object is right, the wording is not — the
  reflection that carries the structure exchanges the two square roots of the folded point and, like the half-turn, has no
  fixed point on the polygon; a codeword may trade the half-turn for it, or pay one product condition; that this happens once
  only is the count, not a theorem. Conjecture III in its own words `[C]`: *a line is rich only by symmetry; its bad parameters
  come in layers, one per polygon symmetry mapping the pencil to itself by a scalar; rotations give the pull-back, each
  reflection adds an equal layer, and a layer is largest when the functionals are evaluations at the fixed points of the
  symmetry, since only then are the remaining conditions products.* Add, `[C]⟨r⟩`: a line with no lift carries boundedly many
  certificates not forced by its linear symmetries (Conjecture IV presupposes a lift).

## 9. Section 7 after the feedback (later statement; it wins over §7)

**9.0 One rule for every count** (Lane G). *The rows of a certificate share one slope; the symmetries of the set fuse the rows
into orbits; the equations left are the orbits minus one.* No level and no twist appears in it.

**9.1 Corrections to the table of mechanisms.** The fold, the sheet and padding are `[P]⟨any⟩` for **a carrier line at rate `1/2` with
its holes absorbed and outside the certificate**; that a rich line is such a line is Conjecture III; that lists are short is `[T]`.
The inversion through the folded point acts on pairs (line, list) and sends `θ` to `−θ`; the octave sends `θ` to `kθ`; each acts on
the list of a line exactly when it fixes `θ`, and for the octave "the same parameter" is (H). The multiplicative rule rests on a
classical theorem. **The depth of the twist** — the 2-adic valuation of `θ` — is the number of fold steps a pencil survives.

**9.2 The conjectures, restated.**

> **I (symmetry).** `[C]⟨0⟩` *The stabiliser of a close codeword meets the rotations of the word in index at most two.*
> Equivalently (Lane A): *a close codeword carries only the real characters of the rotation group* — and a cyclic `2`-group has
> exactly two, the trivial one and the sign.

*Mechanism, proposed, not derived:* the mirror pairs the character `k` with `−k`; what is compared at the deep holes is a modulus,
which is blind to the pairing and sees only the self-paired characters. Proved where the modulus is constant on the fibre
(Lemma M); conjectural for certificates. *What no lane can explain:* why index four does not occur. Lane C's competing mechanism
— the index is bounded by the number of centres of the word — agrees at rate `1/2` and differs at rate `1/4`, **which is a test
between the two.**

> **II (no accident in characteristic zero).** `[C]⟨0⟩` *Every equation satisfied by a certificate is satisfied by matching — sums
> term against antipodal term, chord products chord against chord — and what matching leaves is an identity between two roots
> of unity, or the certificate equation of the base one level down.* Not known at the bottom of a tower for the dense stratum.

> **III (rich lines).** `[C]` *unchanged.*

> **IV (the accident budget).** `[C]⟨r⟩` *A split prime cannot tell a non-zero cyclotomic number from zero except by chance: one
> independent draw per equation left to the base, equations tied by a symmetry of the line being one draw; an accident of a base
> is inherited by everything padded over it or rotated from it.* `[T]` for, on the line without reflections; **`[T]` against, on the
> line with them**, unless the count of equations there is taken after the reflections have acted.

> **V (the count).** `[C]` *The parameters whose list loses more than the bit are fewer than the slack of the budget.* (Lane C: the
> structure theorem is not needed in full; the number is.)

> **(HB).** `[C]⟨0⟩` *No close element has a pole at a hole*: the certificates with a hole inside the set are padded.

**The prize is not proved.**
