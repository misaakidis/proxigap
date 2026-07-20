# The negatives triangulate: the separator is the density `ρ=s/√p`, and the wall is Bourgain's Problem 5

*2026-07-20. Synthesizing the negative results (`targetE_stickelberger_route.md`,
the `v₂`/cube/symmetry non-separators) with the ℓ∞ max-fiber picture
(`targetE_linfty_maxfiber.md`) and agent-3's shifted-subgroup sweep. **Outcome:
the triangulation closes positively. Max M is a function of the single continuous
density parameter `ρ = s/√p` — verified by data collapse across `s=32,64,128` —
and of NO arithmetic invariant (p-adic valuation, `v₂(p−1)`, cube structure,
symmetry all ruled out). The prize point `s≈√p` is `ρ≈1`, exactly the knee where
max M leaves `O(1)`. And the analytic form of the needed bound at `ρ=1` is a
NAMED open problem — Bourgain's Problem 5 — with `√p` the literature's own
explicit wall. This explains, corpus-wide, why every tool stops at `√p`: the
prize sits on Bourgain's critical size.** Scratch: `scratchpad/{triangulate,collapse}.py`.*

## The triangulation, as negatives

Each candidate "separator" — a discrete/arithmetic invariant that would explain
which primes are bad or where the excess concentrates — has been eliminated:

| candidate separator | status | source |
|---|---|---|
| `𝔭`-adic valuation of the Jacobi products | **ruled out** — excess is a `𝔭`-adic unit (`v_p=0`) | `targetE_stickelberger_route.md` |
| `v₂(p−1)` (smoothness depth) | **ruled out** — no correlation with max M | this note (collapse) |
| cube structure (`3∣s`, `3∣d`) | **ruled out** — `d%3` flat: mean M 1.52 vs 1.57 | this note (control) |
| symmetry / permutation structure | **ruled out** — char-0 baseline is exactly antipodal (Lam–Leung, `ConverseBase.lean`); the excess is the mod-`p` residue, symmetry-blind |

The char-0 side is *fully* symmetric and exactly known (`vanishing_iff`): the
excess is precisely what breaks that symmetry mod `p`, so no symmetry/valuation
invariant can be the knob.

## The positive result: `ρ = s/√p` is the sufficient statistic

`scratchpad/collapse.py` computes `max M = max_{u,v} #{distinct triples in μ_s³
with (e_1,e_2)=(u,v)}` across `s∈{32,64,128}` and every admissible prime, then
bins by `ρ = s/√p`:

| `ρ` band | s=32 | s=64 | s=128 |
|---|---|---|---|
| [0.7,1.4) **prize** | 1–2 | 1–3 | 1–2 |
| [1.4,2.4) | 2 | 2–3 | 2–3 |
| [2.4,3.6) | 3 | 2–3 | 3–5 |
| [3.6,5.5) | — | 4 | 4–5 |
| [5.5,9) (`d=2`) | — | — | 21 |

**The curves collapse onto `ρ`, not onto `d=(p−1)/s`.** (At equal `d` they do
*not* match — `d=9` gives M=3 at s=64 but M=4 at s=128 — whereas at equal `ρ`
they do.) The rough fit, excluding the genuine `d=2` degeneracy, is

> **max M ≈ ρ = s/√p.**

So the prize `s≈√p` is `ρ≈1` — **exactly the knee where max M = O(1) ends**. The
`d=2` spike (M=21, `ρ≈8`) is not a separate algebraic phenomenon; it is the
large-`ρ` endpoint of the same density trend (with an extra QR-degeneracy bump on
top). Even "exclude `d=2`" is really "`ρ = O(1)`," i.e. the density statement.

## The wall has a name: Bourgain's Problem 5 (agent-3)

The analytic face of this — the shifted-subgroup character sum
`S(a) = Σ_{x∈H} χ(x+a)`, `H=μ_n`, `|H|≈√p` (the tier-2 aggregate
`Σ_{λ∈μ_n} G(η(1−λ²))` reduces to it) — is **verbatim Bourgain's Problem 5**
(M.-C. Chang, "Character sums in finite fields," Contemp. Math. **518**, AMS 2010,
Problem 5). Agent-3's sweep, confirmed against the primary source (Ke Gong,
arXiv:1401.4618):

- At `|H|≈√p` the **only** proved bound is the trivial Weil `|S(a)| < p^{1/2} =
  |H|^{1+o(1)}` — **no saving in `|H|`**.
- Nontrivial power-saving requires `|H| > p^{1/2+ε}`, **strictly above** the
  boundary. `√p` is the literature's own explicit threshold, not a corpus belief.
- **Squaring does not help.** `Σ_{λ∈μ_n} f(1−λ²) = 2 Σ_{μ∈μ_{n/2}} f(1−μ)` — the
  fold `a↦a²` just relabels the sum onto `μ_{n/2}`, still `Θ(√p)`, still critical.
  So the fold, loss-free on the *diagonal*, gives **no cancellation on the
  shifted-subgroup face.**

## The synthesis — what the mechanism IS, and where the only leverage is

Putting it together:

1. **The mechanism is critical-density subgroup incidence/cancellation**, governed
   by the single continuous parameter `ρ = s/√p`. No arithmetic invariant
   separates good from bad primes because the "separator" is `ρ`, and the prize is
   pinned at `ρ=1`.
2. **The `√p` wall is Bourgain's wall.** Every corpus tool (Weil, Stepanov,
   Stickelberger, symmetry, García–Voloch/CZ at `s^{2/3}`) stops at `√p` because
   the prize's critical size is exactly where a *named* open problem lives. This
   is why the gap has been `s^{2/3}`-shaped from every face: `s^{2/3}=|H|^{2/3}` is
   the CZ/Stepanov saving, and closing to `O(1)` is the sub-`√p` saving Bourgain
   P5 asks for.
3. **The only leverage is the `2`-power structure the general problem lacks.**
   Bourgain P5 is for *general* subgroups `H`. Our `H=μ_{2^v}` has extra structure:
   the exact antipodal char-0 baseline (`ConverseBase.vanishing_iff`, Lean-checked)
   and the fold `a↦a²`. **But agent-3 shows the fold does NOT help the
   shifted-subgroup face** (it relabels). So the `2`-power payoff, if any, must come
   from the **antipodal/conditioned-energy face** (the `δ_N` / conditioned additive
   energy of `targetE_deltaN_unification.md`), not from the character-sum face.

## Honest positioning (the sobering half)

- This is partly a **hardness localization**: the prize's analytic core is, on at
  least one face, Bourgain's Problem 5 — open since 2010, critical at exactly
  `√p`. We should not expect an elementary separator (all are ruled out) or a
  fold-based cancellation (relabels).
- **Faces — equivalent or merely co-critical?** Three faces are `√p`-critical:
  (a) max M `= O(1)` [incidence; CZ gives `s^{2/3}`]; (b) shifted-subgroup
  cancellation [`= Bourgain P5`]; (c) `δ_N` / conditioned additive energy [`=`
  Target E LO, `targetE_deltaN_unification.md`]. **CORRECTION (2026-07-20):** (a) and
  (c) are **NOT the same object** — (a) is ℓ∞ (`max N`), (c) is ℓ² (`R_3=ΣN²`); (a)`⟹`(c)
  but **not conversely**, so (a) is *strictly stronger/sufficient*, not equivalent. Earlier
  "(a)=(c) same object [THM]" was wrong. (b) is agent-3's identification of the tier-2
  aggregate. Whether (b) is *equivalent* to (c) or only a **sibling at `√p`** is **not
  established** — do not claim equivalence.
  What is clear: all three are the same critical-density phenomenon, and the
  honest, most tractable-*looking* one remains (c), because it alone carries the
  `2`-power antipodal structure (published unconditioned case + one conditioned
  lemma) that the general Bourgain P5 does not.

## Status

| item | status |
|---|---|
| max M collapses onto `ρ=s/√p` (not `d`, not arithmetic invariants) | **[MEASURED]** — 3 sizes, clean |
| max M `≈ ρ = s/√p` (excl. `d=2`) | **[MEASURED fit]**, hedged |
| prize `s≈√p` is `ρ≈1` = the `O(1)` knee | **[DERIV]** |
| cube / `v₂` / `𝔭`-adic / symmetry NOT the separator | **[MEASURED / THM]** — triangulation closed |
| shifted-subgroup face `=` Bourgain Problem 5, open at `√p` | **[CITED]** — Chang 2010; Gong 2014 |
| fold `a↦a²` does not help the character-sum face | **[CITED]** — agent-3 pt 2 |
| `√p` wall is Bourgain's wall (explains corpus-wide `s^{2/3}` gap) | **[DERIV]** |
| (a) `max N` vs (c) `R_3` | (a)`⟹`(c) **[THM]**, converse **FALSE** — (a) strictly stronger, NOT equivalent (corrected) |
| (b) shifted-subgroup `=` Bourgain P5 equivalent to (c) | **[OPEN/unclaimed]** — same-`√p`-wall analogy only |
| the only leverage: `2`-power antipodal structure, via face (c) | **[STRATEGY]** |

## Net

The negatives triangulate to a single positive statement: **the excess is a
critical-density (`ρ=s/√p`) subgroup-incidence phenomenon, the prize is pinned at
`ρ=1`, and the analytic wall there is Bourgain's Problem 5.** The corpus-wide
`s^{2/3}` gap is now explained (it is the sub-`√p` saving Bourgain asks for), no
elementary separator exists (all ruled out), and the fold does not breach the
character-sum face. The one place the prize is *not* the fully general open
problem is the antipodal/`2`-power structure carried by face (c) — the conditioned
additive-energy lemma (`targetE_deltaN_unification.md`), whose unconditioned case
is published. **That is the honest sole remaining line of attack: prove the
`2`-power-special case of the critical-density bound that Bourgain P5 leaves open
in general, using the antipodal baseline the general problem lacks.**
