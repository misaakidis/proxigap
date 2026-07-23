# RESOLVED: the Lean bridge's N̄ is the sporadic (post-split) count, not the raw codeword count

*2026-07-23, orchestrator. Settles the `[FLAG]` raised in `self_averaging_gate_after_two_tracks.md`
§4a and the `FLAGSHIP_PROOF_LEDGER.md` C1 addendum: does `mcaErrorLE_of_lineKernel_main` consume the
raw total-agreement codeword count (`Θ(p)`, Track-3's measurement) or the post-split sporadic cluster
count (`O(n)`)? Read `Proxigap/LineDecoding.lean` at source. Answer: definitively the SPORADIC count.
The tension is a definitional mismatch, not a contradiction; the gate is unaffected.*

---

## The answer, from the Lean definition

`Proxigap/LineDecoding.lean` line 248–252:
```lean
def LineKernel (C : Set (ι → F)) (δ : ℚ) (t Nb Lb : ℕ) : Prop :=
  ∀ f₁ f₂ : ι → F,
    {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c}.ncard ≤ Nb ∧
    {c | c ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) - t ≤ (persAgr f₁ f₂ c : ℚ)}.ncard ≤ Lb
```
- **`Nb` = `N̄` bounds the CLUSTER / SPORADIC class:** `{c ∈ C : ∃γ, sporAgr(f₁,f₂,γ,c) ≥ t+1}`.
- `sporAgr` (line 58) = agreement with `f₁+γf₂` **off** the zero set `Z(f₂)`. Each off-`Z` coordinate
  serves **exactly one** challenge (`sum_sporAgr_le`, line 123), so a cluster codeword clusters at
  `≤ ⌊(n−|Z|)/(t+1)⌋` challenges (`card_sporChallenges_le`, line 154) — the `⌊n/(t+1)⌋` bridge constant.
- **`Lb` = `L̄` bounds the PERSISTENT class:** `{c : persAgr ≥ (1−δ)n − t}` (agreement **on** `Z(f₂)`,
  where the line point is `f₁` regardless of `γ`). `persistent_or_cluster` (line 79) splits every
  high-total-agreement codeword into exactly one of these two classes.

So `N̄` is unambiguously the **post-split sporadic count**, `[VERIFIED at source]`.

## Why the near-codeword `Θ(p)` family is NOT in `N̄`

The B10 caveat (line 239–247, verbatim intent): a generator near a codeword (`f₂ = v + small`,
`v ∈ C`) carries the "harmless family `c₀ + γ·v` of `≈|𝔽|` cluster codewords." This is exactly
Track-3's measured `Θ(p)` family `{γ − x : γ}` (`c₀ = −x`, `v = 1` the constant codeword). The Lean
handles it two ways, both making it NOT the `N̄` the conjecture supplies:
1. **Translation invariance.** `mcaBadFrac` is invariant under translating either word by a codeword
   (`mcaBadFrac_translate`), so the bridge feeds `mcaErrorLE_of_lineKernel_upToTranslation` (line 743) —
   the bounds are required only for **one representative per translation class**. The whole `c₀+γv`
   family is a single class. `[VERIFIED]`
2. **The split itself.** For `v = 1` (constant codeword) and `f₂ = 1_D` an indicator, the family's
   off-`Z` agreement condition `γ(1−f₂_i) = f₁_i + x_i` is `γ`-**independent** where `f₂_i = 1` — i.e.
   the agreement is persistent/constant, not genuinely sporadic. The family lands in the **persistent**
   class (`L̄`, discharged `O(n)` by the frozen strip), not the sporadic `N̄`. `[DERIV]`

Hence "the family evaporates" (`cluster_count …§4`) is **correct for the sporadic class** `N̄`.

## Reconciliation of the tension

- **Track-3 measured the wrong object.** Its "defined `N̄`" used **total** agreement
  `agr(c, f₁+γf₂) ≥ a` (which counts the persistent/near-codeword family) and got `Θ(p)`. The Lean `N̄`
  uses **sporadic** agreement `sporAgr ≥ t+1` (off `Z`). Different objects. Its `74→74`
  leader-translation non-collapse used a translation (`interpolate c₀,v on D[:k]`) that is **not** the
  codeword translation `mcaBadFrac_translate` uses. So the Track-3 retraction stands and is even
  cleaner: it measured neither the right count nor the right generator (`adv680` is the carve-out
  generator, not the open family). `[RESOLVED]`
- **The high-degree-sector reduction is on the RIGHT object.** The rs-locator `N̄ ≤ |Γ|·Λ₀` reduction
  (`STATUS_high_degree_line_sector.md` T1) uses `spor_γ(c) ≥ a` — the **sporadic** count — matching the
  Lean `N̄`. So that reduction, and the identification `|Γ| ≤ poly = C1`, are unaffected. `[CONFIRMED]`
- **The gate does not move.** Everything the two-track workflow concluded stands; only the `[FLAG]`
  is now closed. The Lean bridge measures the sporadic count, the open object is the sporadic cluster
  count of a genuinely-two-coordinate generator, and the `Θ(p)` near-codeword family is a separate,
  discharged (persistent + translation) object. `[RESOLVED — gate unchanged]`

## One residual, honestly

The B10 caveat text still says the persistent family is capped "at `n` by `heavy_fiber_false`" and the
near-codeword family is discharged by translation. The Track-3 finding does not contradict the Lean;
it contradicts the informal `cluster_count …§4` phrasing "the family evaporates [under leader
translation]" if that is read as "any leader translation collapses it." The precise statement is: the
family is discharged by the **codeword** translation `mcaBadFrac_translate` (into a single class) and/or
sits in the persistent class — not that an arbitrary interpolation collapses it. A one-line wording fix
to `cluster_count …§4` (specify "codeword translation") would remove the apparent tension; flagged for
the Lean-bridge/cluster-note owner, non-blocking. `[FLAG → wording only]`
