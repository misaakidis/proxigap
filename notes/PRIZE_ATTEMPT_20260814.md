# THE ATTEMPT: what "prove the prize" yields today — one new lemma, and the wall's exact equation
**2026-08-14.** Instruction: prove the prize. **The honest answer first: the prize is not proved,
and it cannot be proved by this session today** — the proof chain's Lemmas A and B remain open,
and no assembly of proved parts crosses the band. What the instruction *can* yield is the maximal
genuine attempt: take the one open lemma flagged "within reach" (Lemma C of `PROOF_CHAIN`) and
prove it. That attempt succeeded in its natural range, produced the sharpest in-house statement
of where the wall sits, and is verified below with zero violations
(`experiments/slope_packing_20260814.py`, `notes/data_slope_packing.txt`). HANDOFF untouched.

---

## 1. The mechanism: two bad slopes constrain each other through the code

Let `C = RS[F, dom, k]`, `|dom| = n`, and fix a line `(f₁, f₂)`. Suppose `γ ≠ γ'` are both
MCA-bad at agreement threshold `a`, with witnesses `(c_γ, A_γ)` and `(c_{γ'}, A_{γ'})`. On the
intersection `I = A_γ ∩ A_{γ'}`:

`f₁ + γf₂ = c_γ` and `f₁ + γ'f₂ = c_{γ'}` ⟹ `(γ−γ')f₂ = c_γ − c_{γ'}` on `I`,

so **`f₂` agrees with the codeword `(c_γ − c_{γ'})/(γ−γ') ∈ C` on the whole intersection.**
Badness is not free: every pair of bad slopes pays a toll to `f₂`'s own agreement structure.
Define the line-intrinsic quantity

> `m₂ := max_{g ∈ C} |Agree(f₂, g)|` (always `≥ k`; invariant under the codeword shifts
> `f₂ ↦ f₂ − d`, since the agreement multiset is coset-invariant).

Then `|A_γ ∩ A_{γ'}| ≤ m₂` for every pair of bad slopes: **the witnesses form an
`m₂`-almost-disjoint family**, and packing takes over.

## 2. The Slope-Packing Lemma (proved)

> **Lemma.** With notation as above, if `a² > m₂·n`, then the number `B` of MCA-bad slopes at
> threshold `a` satisfies `B ≤ max( n/a , a·n/(a² − m₂n) )`.
>
> *Proof.* Choose one witness `A_γ` (`|A_γ| ≥ a`) per bad slope, and let
> `deg(x) = #{γ : x ∈ A_γ}`. Then `Σ_x deg(x) ≥ Ba`, and
> `Σ_x C(deg(x),2) = Σ_{γ<γ'} |A_γ ∩ A_{γ'}| ≤ C(B,2)·m₂` by §1. If `Ba < n` then `B < n/a`
> and we are done. Otherwise convexity gives `Σ C(deg,2) ≥ n·C(Ba/n, 2)`, so
> `Ba(Ba − n)/n ≤ B(B−1)m₂ ≤ B²m₂`, i.e. `B(a² − m₂n) ≤ an`. ∎
>
> (The degenerate pair `c_γ = c_{γ'}` gives `f₂ = 0` on `I` — the zero codeword, covered by
> `m₂`. Multiple witnesses per slope: any choice works.)

**Verified: zero violations** across 15 lines × three fields × every applicable threshold at
`(n=16, k=2)` — and, worth noting, the bound is not vacuous slack: at the tested cells it
descends to `O(1)` within a few steps of its regime's edge.

**Two remarks on standing.** (i) The double count is the classical Johnson argument (the same
one Cho26's Thm 9.14 runs for codeword pairs); the content here is the *transport to MCA slopes*
with the toll mechanism of §1 and the line-intrinsic refinement `m₂` in place of `k−1`. It is
close in spirit to the counting core of the known Johnson-regime proximity gap (BCHKS) and is
best regarded as an elementary in-house proof of that regime at the slope level — not claimed as
new to the literature. (ii) It discharges **Lemma C of `PROOF_CHAIN` in its Johnson-interior
range**: at `a² > m₂n` *every* bad slope — tangent, coset, or residual alike — is inside one
polynomial bound, uniform in `q`; `ε_mca ≤ B/q ≤ poly(n)/q` there, which meets `2^{−128}` at
every prize field with enormous room.

## 3. The wall, now an equation of the line itself

The lemma's hypothesis fails at exactly `a² = m₂·n`. Since `m₂ ≥ k` always, this is the exact
Johnson boundary `a = √(kn)` at best — **the lemma covers the Johnson interior and dies at the
band edge, which is precisely where the prize's open question begins.** The measured regime map
says this sharply: all of the season's structured badness (the field-independent 17s and 16s of
the skeleton pencils, the fibre lines' dozen) sits in the `MID` regime (`a²/n ≤ m₂ < a`) — the
band's interior — and the `NEAR` regime (`m₂ ≥ a`) is Cho26 Thm 10.1's tangent territory. The
three regimes partition every line:

| regime | condition | status |
|---|---|---|
| `PACK` | `m₂ < a²/n` | **closed by the lemma** (this note) |
| `NEAR` | `m₂ ≥ a` | tangent analysis (Cho26 10.1) below half distance; band above |
| `MID` | `a²/n ≤ m₂ < a` | **the open band** — Lemmas A/B's territory, unchanged |

The prize, restated one more time in its sharpest form: *bound the bad slopes of lines whose
`f₂` has intermediate agreement `m₂ ∈ [a²/n, a)` at thresholds inside the band.* Everything
else is now theorem.

## 4. Verdict

Proved today: the Slope-Packing Lemma, closing the PACK regime for every line at every field
with no structural hypothesis at all. Not proved today, and not provable by assembling what
exists: the MID regime — the band — which is exactly Lemmas A (torsion transfer / rigidity) and
B (rich-rung telescope) of `PROOF_CHAIN`, plus the NEAR regime above half distance. The
two-sided state of the prize after this round: **safe side proven through the Johnson interior
(in-house, elementary, slope-level); unsafe side proven to within `2^{−9}` of capacity (Cho26,
external); the strip between them is the band, its interior characterized by one inequality
(`a²/n ≤ m₂ < a`), its structured content measured (coset + Mann-bounded exceptions), its
closing argument open.** That is the truthful answer to "prove the prize": one more brick laid,
the wall's coordinates published, the wall still standing. HANDOFF untouched per instruction.
