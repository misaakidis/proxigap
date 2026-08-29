# THE PRIZE — ROUND 687 (2026-08-29): **THE CARRY DEFECT IS COMPUTED, AND THE BRANCHING CLOSES ON THE GAUSSIAN STRATUM**

**Symbolic round — no computations run.** Continues R686. Target: remove the "quantized shallow
part" from the branching bound `dim ker Ψ ≤ p(S) + …`.

---

## 1. A FORMULA FOR `β = v(1+e₂)` `[P]`

Take depths in the phase equation `c(e₁) = e₁·(1+e₁²+e₂)`, with `α = v(e₁)`, `u₁ = u_{e₁}`:

`min( 2^{v₂(α)}, v(c(u₁)) ) = v( (1+e₂) + e₁² ) = min(β, 2α)`.

If `β > 2α`, the right side is `2α`, but the left is `≤ 2^{v₂(α)} ≤ α` — forcing `α ≤ 0`,
impossible. The tie `β = 2α` fails the same way. Hence

> ### `β = min( 2^{v₂(α)},\ v(c(u₁)) ) ≤ 2^{v₂(α)} ≤ α`.

**The carry defect is never deeper than the configuration**, and its depth is *computed* — the
ruler stamp of `α` against the defect depth of `e₁`'s unit part. (No new hypothesis: this is the
phase equation read at one digit.)

## 2. NO SHALLOW KERNEL ELEMENTS WHEN `β > h/4` `[P]`

R686: a kernel element is either deep (`v ≥ h/2`) or quantized (`2^{v₂(v)} ≥ β`). The largest
ruler value available below `h/2` is `h/4`, at `v = h/4`. So if `β > h/4` the quantized branch is
empty and

> ### `ker Ψ ⊆ V ∩ ker π`, hence **`dim ker Ψ ≤ p(S)`** — the number of antipodal pairs in `S`, with no correction term.

## 3. THE HYPOTHESIS IS THE GAUSSIAN STRATUM `[P]`

By §1, `β > h/4` needs `2^{v₂(α)} > h/4`, i.e. `v₂(α) ≥ κ−1`, i.e. `α = h/2` (as `α < h`). And
`v(e₁) = h/2` means `π(e₁) = 0`:

> ### the branching bound closes exactly when **`S` is a union of antipodal pairs — the Gaussian stratum** (plus `v(c(u₁)) > h/4`).

This is the stratum where `ε` is provably blind (R675), where the mod-2 residue of R654–R660
stalled, and where R661's support argument had to be invented. **The branching bound is sharpest
precisely where the certificates are weakest** — the two difficulties are complementary rather
than compounding.

*Check:* `h = 8`, `S = {1,2,3,5,6,7}` = `{1,5}∪{2,6}∪{3,7}` is Gaussian, `α = β = 4 = h/2`,
`p(S) = 3`, measured `dim ker = 2 ≤ 3` ✓.

## 4. WHAT REMAINS OFF THE GAUSSIAN STRATUM `[C]`

For `α < h/2` the quantized branch can be non-empty, and the bound keeps its correction term. But
§1 pins the correction: shallow kernel elements need `2^{v₂(v)} ≥ β = min(2^{v₂(α)}, v(c(u₁)))`,
so the correction is controlled by the same two data. The remaining question is whether that ever
produces a kernel element at all — i.e. **is `dim ker Ψ ≤ p(S)` unconditional?**

## 5. STATUS

`[P]` §§1–3. Asserts owed: the `β` formula on the censuses; `dim ker Ψ ≤ p(S)` on the Gaussian
stratum at `h = 16, 32`; and the §4 question — the first counterexample or the general proof.

**Safety(3) is not proved; the prize is not proved.**
