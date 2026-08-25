# PRIZE ROUND 514 — the slack law: `σ′ = σ/2 − u`, every telescope ends at a corner or in emptiness, and the two corners are one attractor

**2026-08-25. Analytical only; one line and its corollaries.** Step (4) — the horizon-side
telescoping — is proved by naming the right variable. Let the **slack** be the distance to the
corner, `σ := m − a` (mass minus rung). Then the renormalization `(a,u) ↦ ((a+u)/2, (m−u)/2)`
reads, in the slack variable:

> ### `σ′ = \dfrac{σ}{2} − u` — **every descent at least halves the slack, and carry eats it further.**

---

## 1. The termination theorem `[P — three lines]`

Iterating the slack law: `σ_s = σ_0/2^s − Σ_{b<s}u_b/2^{s−1−b}`, so within `⌈\log_2 σ_0⌉` steps
every telescope reaches:

- **`σ = 0` — the root corner**: mass = rung, `V = X^{a} + c`, a **coset**, value a torsor
  coordinate (B113); or
- **`σ < 0` — overshoot**: the inherited gap covers all coefficients, `V = X^{m′}`, whose roots
  are not on the domain: **the family is empty.**

> ### **Every witness telescopes to a coset or to nothing, in logarithmically many folds.** There are no other terminals. Emptiness is the *generic* outcome (most carry sequences overshoot); the census is carried entirely by the carry numerals that land the slack exactly on the diagonal.

## 2. The two corners are one attractor `[P — reconciliation]`

The "root corner" and the "horizon corner" of R513 are the two outcomes of *one* recursion:
landing (`σ = 0`: cosets, torsor values) and overshooting (`σ < 0`: empty — and the fully
pair-free horizon corner is the maximal-overshoot case, its emptiness the vanishing-sum theorem
seen through the slack law). Carry-light strata (`u` small) descend slowly along the ladder —
the base; carry-heavy strata (`u > a`) burn slack fast, hit the diagonal early, and contribute
only **corner-sized terms** (torsors of size `n′/a′` — polynomial) or nothing:

> ### **the dust digests itself**: heaviness buys earliness, earliness buys tininess. No counting — the same three-line elimination at every step, organized by one linear recursion.

## 3. Witnesses are numerals `[P — the bookkeeping identity]`

Solving the landing condition `σ_s = 0` gives `σ_0 = 2·Σ_{b<s}2^bu_b + (\text{corner residue})` —
the slack must be **spent as a carry numeral**. This is the mass numeral `m = Σ2^b|U_b|` (B71) in
the slack coordinate: nothing new is imposed, but the structure is now visible:

> **witnesses ⟷ carry numerals that land on the diagonal**, filtered by the alive bits (Pascal —
> numerals whose descent crosses a dead pencil are killed); **values ⟷ torsor coordinates
> composed backward through the pinned maps** (each step's elimination — the three lines — with
> its free directions bounded by the slack that step eats).

The census is therefore a *numeral census with torsor base cases*: the ladder is the
all-minimal-carry numeral; the dust is the other numerals, each paying its slack.

## 4. The chain, updated (the five lines, with (4) now proved as structure)

> (1) a lie is a gapped locator `[P]`; (2) the fold preserves the gap, one resultant per rung
> `[P computed; general mechanical]`; (3) corners: coset/torsor or empty `[P]`; **(4) the slack
> law: every telescope terminates at a corner or in emptiness within `\log_2` steps — heaviness
> buys earliness buys tininess `[P — this round]`**; (5) the census is the numeral census over
> torsor base cases; `δ^* = 1 − ρ − a^*/n`, two-sided by the two evaluation orders of one
> telescope `[P given the per-step eliminations written generally]`.

What remains is no longer a mechanism but an **assembly**: write the per-step elimination once
for all `(a, u)` (the three lines with the Sylvester minors — the free-direction count per step
is `\max(0, ⌈u/2⌉ − ⌈(a−1)/2⌉)`), and compose the pinned maps along numerals. The boundary dust
is not a residue to bound; it is the non-minimal numerals' contribution, each term corner-sized.

## Fences

§§1–3 are proved as stated (the slack law is arithmetic; termination and overshoot-emptiness are
three lines; the numeral identity is B71 re-coordinatized). §4's "what remains" is the general
per-step elimination and its composition — mechanical in the checked range, unwritten in general.
The value bookkeeping along non-minimal numerals (free directions composing through level-down
value sets) is the assembly's content. **The prize is not proved.**
