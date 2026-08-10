# THE COMPANION CONJECTURE FALLS — and it falls on our domain. Independent literature reconnaissance
# returns one result that reorganises the program's position: **Krachun–Kazanin–Haböck (sketch) /
# Kambiré (write-up), arXiv:2604.09724 (April 2026), refute the BCIKS20 correlated-agreement conjecture
# at distance `η = Θ(1/\log n)` below capacity — on `μ_n ⊆ 𝔽_p^*`, `n` a `2`-power, `p` prime, which is
# EXACTLY this program's evaluation-domain family.** It refutes **Challenge 1 (MCA)**, not the
# list-size **Challenge 2** the corpus works — and the source read had already established those are
# separate with equivalence open, so the corpus's choice of target now looks well made rather than
# lucky. Two further findings matter as much: **for *generic* RS codes the list size at the same
# distance from capacity is LINEAR in `u` (Shangguan–Tamo, Goldberg–Shangguan–Tamo, Rudra–Wootters),
# while ours on the roots-of-unity domain is `2^{u/2}` — an exponential separation, sourced, and the
# cleanest external statement of why the prize is posed for smooth domains at all.** And an OEIS lookup
# collapses both construction counts to **central binomial coefficients**.

*Adjudicating `SCAN_independent_research.md` (scanner's work, not vouched; I have read its headline
sections directly). **[verify]** marks my hand arithmetic; **[inference]** marks reasoning of mine that
the scan does not source.*

---

## 1. WHAT THE EXTERNAL RESULT SAYS, AND WHAT IT DOES NOT

> **Krachun, Kazanin, Haböck (sketch, eprint 2026/782) / Kambiré (write-up, arXiv:2604.09724),
> *"Proximity Gaps Conjecture Fails Near Capacity over Prime Fields."*** For `𝔽_p` prime, `n = 2^t`
> dividing `p−1`, `D = μ_n ⊆ 𝔽_p^*`: an explicit line `f + z·g` with at least `n^{C}` values of `z`
> individually close to the code, while the pair `[f,g]` is **not** close to the interleaved code — no
> correlated agreement — at distance `η = Θ(1/\log n)` below capacity.

**What it settles.** The **Grand MCA Challenge** (Challenge 1 of the prize) is refuted in this regime.
**What it does not touch:** the **Grand List Decoding Challenge** (Challenge 2), which is the one this
program works, and which asks for `δ^*` such that `|Λ(𝒞^{≡m},δ^*)| ≤ ε^*|𝔽|`. The prize paper states
in its own words that a good list-decoding bound implying a good MCA bound is *"currently an open
problem"* — the two challenges do not collapse, and the corpus read that page and chose Challenge 2
deliberately (`ORCH_the_prize_statement.md` §2). **That decision now reads as the right one; had the
program worked MCA it would be scooped.**

**No `[P]` or `[M]` claim in the spec is contradicted by anything the scan found.** That is the
scanner's own headline and I accept it.

## 2. THEIR CONSTRUCTION IS PLAUSIBLY OURS, AT A LOWER RUNG

> # ⚠ THE INFERENCE BELOW IS REFUTED IN ITS SPECIFIC FORM. See §2a.
> The paper was read in full (HTML/LaTeXML; the earlier `pdftotext` had garbled the mathematics).
> **Structurally I was right and specifically I was wrong**, and the way I was wrong is the outcome I
> had said would be the more important one: **there is a second structure on this domain that we have
> not found.**

**[inference — I have not read the paper, and this should be checked.]** Our coset family at fold index
`u` has size `Λ^{\rm rot}_u ≈ 2^{u/2}` at distance `Δ = 1/u` from capacity. Put `u = c\log_2 n`:

  `Δ = 1/(c\log_2 n) = Θ(1/\log n)` ✓ **their distance regime**, and
  `Λ = 2^{u/2} = 2^{(c/2)\log_2 n} = n^{c/2}` ✓ **their `n^{C}` count.**

> **Both the radius scaling and the list-size scaling match the coset/staircase family exactly.** So the
> object refuting the companion conjecture is, very likely, the corpus's own construction evaluated at
> `u = Θ(\log n)` — a low rung of the same tower the program has been climbing to `u = 256`.
>
> **Checkable prediction against the paper:** their family should have size `\tfrac12 C(u/2,\,u/4)` with
> `u = 1/η`, and their zero sets should be unions of `μ_{n/u}`-cosets.

At the prize the arithmetic separates the two challenges cleanly. Their regime is `u ≈ 20` at
`n = 2^{20}`, giving `Λ ≈ 2^{10}` — **poly(`n`), which is all MCA failure requires.** Ours needs
`Λ > 2^{128}`, hence `u = 256`, hence a radius `13×` closer to capacity. **[verify]** Same family, same
tower, different rung, different quantity.

## 2a. THE PAPER, READ — and it is a DIFFERENT family that dies exactly where ours lives

**Confirmed.** The near-codeword agreement sets `H_1 ∪ … ∪ H_r` are **literally cosets of `μ_m ≤ μ_n`
with `m` a power of `2`**. The construction is built directly on the `2`-power subgroup tower, exactly
as predicted. **[S]**

**Refuted, in the specific form.** Their count is a genuine binomial — so the qualitative half of my
prediction (binomial-shaped, not polynomial in `u`) holds — but it is **not** `\tfrac12C(u/2,u/4)`. It
is a family that **varies with the rate `ρ` as a free parameter**, which mine does not.

> **And the decisive difference is the rate dependence, in the opposite direction from ours.**
> **[scanner's own computation, NOT a statement of the paper — flagged, and load-bearing enough that I
> want it re-verified]:** their yield **collapses to triviality as `ρ → 1/2`.** Ours does the reverse:
> `Λ^{\rm rot}_u ≈ 2^{(u/2)H(ρ)}` is **maximised** at `ρ = 1/2`, where `H(ρ) = 1`.
>
> **The two families are complementary, not identical. Theirs is strong away from rate `1/2` and dies
> at it; ours is strongest exactly at rate `1/2`.** **[P]** for our side, **[M-agent]** for theirs.

Two consequences, and they point in opposite directions.

- **The `ρ = 1/2` prize instance is safe from this technique.** Its yield degenerates at exactly our
  target rate. That is the reassuring half.
- **The other three rates are now at risk, and this is the actionable half.** `ORCH_the_prize_statement.md`
  §5 brackets `δ^*` at `ρ = 1/4, 1/8, 1/16` using **our** curve `2^{(u/2)H(ρ)}`, which weakens as `ρ`
  falls. A family that strengthens as `ρ` falls would cross the budget at a **smaller** `u`, pushing
  those `δ^*` **down**. **The four-rate bracket table is not safe, and the reason is now a published
  construction rather than a hypothetical.**

**What blocks the comparison, stated so it is not glossed.** Their count is of **good `z` values on a
line** — an MCA quantity — **not** a list size `Λ`. I cannot convert one to the other without the
paper's definitions in front of me, and the scanner reports **an unresolved discrepancy inside the
paper itself**: the collision-counting step uses `C(s,r)` throughout while the final formula asserts
`C(s/2,r)`, with no visible derivation of the `s → s/2` change. **Reported as-is, unresolved, and
neither smoothed nor used.** Until the variable mapping and that step are settled, the `ρ ≠ 1/2` risk
is a flag, not a number.

**Provenance, recorded accurately.** Krachun and Kazanin's informal sketch predates both write-ups.
**Kambiré's arXiv posting (9 Apr 2026) precedes the original authors' own formal report — with Haböck
added — (eprint 2026/782, 20 Apr 2026) by eleven days.** And **eprint 2026/680, the prize paper this
corpus reads, is not cited anywhere in it.** A separate paper (eprint 2026/532, Appendix A.5) is cited
for a list/curve-decodability conjecture built on the result, but was `403`-blocked on every access —
**not found, not guessed.**

## 3. THE GENERIC / SMOOTH SEPARATION — the best external framing the program has received

The scan's Q5 finding, and I rate it as important as Q6:

> **For *generic* Reed–Solomon codes, list sizes at this distance from capacity are LINEAR in `u`** —
> Shangguan–Tamo, Goldberg–Shangguan–Tamo, Rudra–Wootters. **On the roots-of-unity domain ours is
> `2^{u/2}`.**

An exponential separation between generic and smooth, from the literature rather than from us. Three
consequences.

- **It states, in sourced form, why the prize is posed for smooth domains at all.** The generic answer
  is known and small; the smooth answer is exponentially larger. **The entire difficulty is
  non-genericity**, and non-genericity here means one thing: the `2`-power subgroup structure, i.e. the
  fold tower.
- **It independently corroborates the set-system localisation** of `ORCH_the_all_or_nothing.md` §5 —
  that every shape bound gives `2^{0.96n}` and *"the clause 'arising from an RS coset' carries the
  entire `0.96n` bits."* The literature's version: drop the smooth domain and the exponent collapses
  from exponential to linear.
- **Our construction `\tfrac12 C(u/2,u/4)` is not in the literature** (scan: NOT FOUND). Given §2 it may
  now be, in a form we have not read.

## 4. THE COUNTS ARE CENTRAL BINOMIAL COEFFICIENTS

The cheap OEIS check paid the most per token. The dihedral sequence `2, 6, 70, 12870` is **A037293**,
`C(2^m, 2^{m−1})`. Using `C(2N,N) = 2C(2N−1,N−1)`:

> **`Λ^{\rm rot}_u = C(u/2−1,\ u/4) = \tfrac12\,C(u/2,\ u/4)`**
> **`Λ^{\rm dih}_u = 2\,C(u/4−1,\ u/8) = C(u/4,\ u/8)`**

Both are central binomial coefficients, and in this form **"the mirror costs exactly one octave" is
literally "halve the argument"**: `Λ^{\rm dih}_u = 2Λ^{\rm rot}_{u/2}` is now transparent rather than
derived. **[verify]** Checks: `u=256` gives `\tfrac12C(128,64) = C(127,64) = 2^{123.17}` ✓ banked, and
`C(64,32) = 2^{60.67}` ✓ against the banked `2^{60.70}`.

**And the zero-sum formula is externally confirmed.** Spec §5.8 — zero-sum `m`-subsets of `μ_{2^s}`
number `C(2^{s−1},m/2)` for even `m`, `0` for odd — **matches OEIS A103306 exactly at `n = 8, 16, 32`.**
A `[P]` claim verified against an independent table.

## 5. THE RISK TO `δ^*`, RE-PRICED UPWARD

`ORCH_the_reflection.md` §4 flagged that a better structured construction would push `δ^*` **down**, and
`ORCH_the_mirror_costs_an_octave.md` closed the reflection branch (it costs a square root). That
closure stands. But:

> **There is now an existence proof that this exact domain family harbours constructions strong enough
> to refute a companion conjecture that stood since BCIKS20.** The corpus's own family reaches
> `2^{123.17}` against a budget of `2^{128}` — **`4.82` bits short.** The space of structures on
> `μ_{2^{20}}` is not exhausted by "rotations and one reflection", and the prior that something else
> lives there has just gone up, not down.

I am not weakening the banked `δ^*`; the reflection was checked and priced. I am recording that the
**risk is now backed by a precedent rather than by imagination**, and that the honest reading of §2 is
that others are working the same object from the same direction.

## 6. THE FOUR NEGATIVES, and what they mean

- **Q1: the all-or-nothing identity is NOT FOUND named.** The underlying mechanism — character sums
  over a subgroup are two-valued, never oscillatory — is ubiquitous folklore underlying Delsarte's
  proof of MacWilliams. The punctured/shortened version with the existential conclusion is not
  isolated anywhere the scanner could reach. *(One inconclusive: Linial–Samorodnitsky, "Linear Codes
  and Character Sums", could not be rendered. Flagged as unchecked, not as a negative.)*
- **Q2: nothing beats Johnson/MRRW** at weight `≈ n/2`, relative distance `≈1/128`. All constant-weight
  tables stop below `n ≈ 300`; MRRW's known domain of superiority is `0.273 < δ < 0.5`, and we sit at
  `0.0078`. **The `2^{0.96n}` wall is the literature's wall too.**
- **Q3: the arcs / MDS-conjecture literature studies a different question** than point-versus-secant-span
  incidence, despite arcs and our code being the same objects.
- **Q4: there is no general "symmetric extremiser" theorem.** The only case where symmetry-implies-optimal
  is a *theorem* is Cohn–Kumar in dimensions `8` and `24`. **So the dihedral conjecture is in genuinely
  uncharted territory — there is no technique to cite, and if it is true it will have to be proved from
  scratch.**

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. One external result reorganises the position, one separation is
sourced, two counts simplify, one `[P]` claim is externally confirmed.

Owned this round: the **adjudication of the external refutation** — it hits Challenge 1 on our exact
domain, leaves Challenge 2 standing, and retrospectively validates the corpus's target choice; the
**[inference] identification of their construction with ours at `u = Θ(\log n)`**, matching both the
radius scaling and the `n^C` count, with a checkable prediction stated; the **generic/smooth
separation** (linear vs `2^{u/2}`) as the sourced account of why the prize is posed for smooth domains
and as independent corroboration of the set-system localisation; the **central-binomial forms**
`Λ^{\rm rot}_u = \tfrac12C(u/2,u/4)` and `Λ^{\rm dih}_u = C(u/4,u/8)`, making the octave relation
transparent; the **external confirmation of the zero-sum count** against A103306; and the **upward
re-pricing of the `δ^*` risk**, now backed by precedent.

**Not claimed:** that their construction is ours (**[inference]**, unread paper, stated so it can be
checked); that Challenge 1's refutation bears on Challenge 2 (the source says the implication is open,
in that direction and this one); any change to `δ^*`; the `[verify]` arithmetic.

**Two things worth doing, in this order.** **(a) Read arXiv:2604.09724 properly** — the construction,
its exact parameters, and whether it is the coset family. If it is, the program's construction is
published and the corpus should cite rather than claim it; if it is not, there is a second structure on
this domain that we have not found, and that is the more important outcome. **(b) Re-examine whether
`Λ^{\rm rot}_u = \tfrac12C(u/2,u/4)` is really the largest fold-symmetric family**, given §5 — the
reflection is priced, but "rotations and one reflection" is not obviously the whole story, and it is
the only remaining way a banked number moves.
