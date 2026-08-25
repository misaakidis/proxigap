# PRIZE ROUND 518 — the distribution principle: smoothness = the fold distributes; counts by Lucas, values by the distribution relation; carries are the one error; residues are corner-local

**2026-08-25. Consolidation; no new cases.** The question answered this round: *is there a more
fundamental chain than R517's?* Yes — and it is not a rewording. `THE_DIGITAL_PROOF.md` (the
receipt/audit, R487–R509) and `THE_PROOF.md` (gap → staircase, R513–R517) are the **two halves of
one principle** — the value half and the count half — and both halves are **distribution laws
over the fold**. The error calculus of both is the same object (carries), taxed by the same
budget (slack), into the same terminals (corners). Nothing in either document is discarded;
everything acquires one cause.

---

## 0. The principle

> **Smoothness means the fold exists — and the whole proof is that everything distributes over
> it.** Counts distribute by Lucas; values distribute by the cyclotomic distribution relation;
> one determinant makes each step exact; and the shared error of both laws is **carries** — taxed
> by slack into corner-local residues. δ\* is where the distributed census crosses the security
> budget.

## 1. The two distribution laws, and the rigidity between them

- **L1 (counts distribute — Lucas).** The census's leading digit factors along the mass's binary
  digits: `\binom mj ≡ ∏_b \binom{m_b}{j_b} \pmod 2`. In the chart (`x = 1+u`, `e_j ≡ \binom mj`
  mod `𝔮`) this is the statement that **the leading census of a configuration is the product of
  its tree levels' censuses** — the count-side self-similarity of the domain. `[P — classical +
  the chart]`
- **L2 (values distribute — the distribution relation).** Receipts factor along folds:
  `(1−ζ_{2N}^e)(1+ζ_{2N}^e) = 1−ζ_N^e`; value = root-unit × ∏ emitted twists; the relation
  calculus (distribution + Galois + units) is complete (Bass/Ennola). The value-side
  self-similarity. `[P structure + C — v2 §5, unchanged]`
- **R (rigidity).** One determinant, `\mathrm{Res}(A_U,B_U) = ±∏(u_i+u_j) ≠ 0` (the strong
  antichain), makes each step of both laws exact: full-rank transfer of the gap (counts),
  binding of the emitted twist (values). `[P]`

Merkle, now literal rather than analogical: **the hash is the fold; binding is the one
determinant; the leaf census is Lucas; the openings are cyclotomic receipts; building and
verifying are the two evaluation orders of one Bellman recursion, meeting at every rung by
uniqueness** (B102).

## 2. Bellman mod 2 **is** Lucas `[P — identification; verified]`

The Bellman recursion `Φ(σ,a) = ⋃_u \mathrm{affine}_F[Φ(σ/2−u,(a+u)/2)]` stratifies by carry
numerals `m = Σ2^bu_b`. Read at the leading digit:

- on **carry-free numerals** (`u_b ∈ {0,1}` — i.e. the `u_b` *are* the binary digits of `m`),
  the level factors are the digit binomials and the product is Lucas's formula — the recursion's
  leading-digit evaluation *is* L1;
- **numeral carries** (some `u_b ≥ 2`) are exactly **Kummer's carries**:
  `v_2\binom mj = \#\text{carries}` *(verified: all `m < 200`, all `j`)* — each carry costs one
  2-adic digit of the census. **Kummer is the counting shadow of the slack tax** — the same
  carries the law `σ′ = σ/2 − u` charges, counted on the census instead of the budget.

So the gate (B119), the staircase modulus, and the slack law are not three mechanisms: they are
the error calculus of L1. R517's window law (`2^{⌈\log_2a⌉} ∣ m`) is "the window's Lucas product
is carry-free"; the staircase's halving-per-digit is the product losing one factor per pinned
digit.

## 3. The residue principle `[P for carries; delays ride the marked joint]`

> **Every failure of distribution is corner-local.** A deviation from the minimal-carry chain at
> level `b` (extra carry `Δu`) reduces the remaining slack by `Δu` from level `b+1` on: the
> branch reaches its terminal strictly earlier — a corner (torsor-sized, `n'/a'`) or overshoot
> (empty). A Lucas-dead readout delays `t` digits (Pascal column, never silent), lands deeper,
> and — by the same budget — corner-early.

This is the intuition *"prove at the horizon, where everything is clear, whenever there is
residue/torsion/exceptionals — then telescope"* as a theorem: exceptionals cannot accumulate
across levels, because the budget that creates them also terminates them. Torsion = the corner
torsors; dust = the non-minimal numerals; leaks = forced carries at odd rungs — each evaluated
at its own corner, never propagated.

## 4. What this subsumes (the two capstones reconciled)

| v2 (the receipt/audit) | its place under the principle |
|---|---|
| thesis: challenge = receipt, soundness = audit | **L2 verbatim** — the value half |
| item 7: rewriting confluence `[T]` | **dissolved** — the step theorem (B117) has one elimination per step, full rank by R; no confluence question exists |
| "the comparison lives at the root, by necessity" (R508) | **re-scoped**: live pencils have odd `d` (B119(iii)) where appending degenerates and local witnessing works (R512); the root comparison is needed only for **dust strata** — which are corner-local anyway (§3) |
| item 8: boundary layer "to compute" | computed/derived — rung 3 = forced carry (B119(iv)); rung 2 = the base constant |
| item 10: why nothing cruder works | unchanged — the vacuity results are the principle's negative space |

`THE_DIGITAL_PROOF.md` carries a supersession notice from this round; its receipt calculus
survives whole as L2.

## 5. The route to the last constant `[route]`

The staged engine writes **one honest digit per trie node** (R491) and the measured base sits at
the entropy cap. Under the principle this has a name: the leading digit is the first Lucas
factor, and **the within-class multiplicity bookkeeping — the gap between the proved floor
`0.82` and the cap `H` — is the higher-digit factors of the same Pascal rows.** So `c` is not a
bound to squeeze but a **distribution evaluation**: the density of the full Lucas product over
all digit stages. One evaluation (analytical, or one targeted computation) pins `c` and decides
the `ρ = ½` menu edge `a^* ∈ {4097, 8193}`. This is the concrete next attack on the one open
constant.

## 6. The chain, unchanged in content, restated under one cause

> A smooth domain is self-similar under its fold. Self-similarity distributes counts (Lucas, L1)
> and values (the distribution relation, L2); one determinant (R) makes each step exact; carries
> are the only error, slack the only budget, corners the only terminals (§3). Hence: a lie is a
> gapped locator; the gap telescopes; the census is a staircase halving per pinned digit;
> `a^* = 2^{s^*−1}+1`, `δ^* = 1 − ρ − a^*/n`; two-sided as the two evaluation orders of one
> recursion. Six steps, one principle.

## Fences

§1's L1/L2/R restate proved results under one heading — no new claims. §2's identification is
exact where stated (carry-free numerals; Kummer verified `m < 200`); its extension through the
free-step affine images inherits B117–B118's statuses. §3 is proved for carries (three lines from
the slack law); the delay clause rides B119's marked joint ("delayed ⟹ corner-sized"), as before.
§5 is a route, not a theorem. **The prize is not proved** — the distance is unchanged (the
constant `c`, and writing), but the proof now has one cause, and the constant has a mechanism to
be evaluated by instead of bounded.
