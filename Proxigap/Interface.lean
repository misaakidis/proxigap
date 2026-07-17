/-
Proxigap: the seam between the certified-attack ladder and the
additive-combinatorics (admissibility) track.

`Instances.F97.batch_soundness_one` is a *complete* protocol break because
𝔽₉₇ is small enough to `native_decide` the correlated-agreement certificate
(the `6`-subset sums of the order-`16` subgroup cover all of 𝔽₉₇, so
`ε_ca = 1`).  For a production prime the same coverage fact — that the
`3^{s/2}` distinct subset sums of a smooth subgroup hit every field element
— is exactly BCHKS *admissibility* (Conjecture 1.12), which is unproven and
the subject of the `notes/` energy/resonance work.

This file pre-wires the composition so that admissibility, once proven for a
field, drops straight into a certified protocol break with no extra glue —
the missing rung between "we believe these parameters are broken" and
"we proved a production STARK unsound."

**Scope (honest).**  Nothing here discharges the production CA certificate;
no admissibility axiom is assumed.  The theorems are pure composition:
*given* `ε_ca = 1`, Construction 6.9 has soundness error 1.  The Koala Bear
statement is therefore *conditional* — a zero-glue landing pad for the
parallel admissibility track, not a completed production break.

* `batchSoundnessGE_one_of_caError` — field-generic engine behind the 𝔽₉₇
  break: any `CAErrorGE (RS[F,L,k], δ) = 1` yields `BatchSoundnessGE … 1`.
* `KoalaBear.batch_soundness_one_of_ca` — same, specialized, still
  conditional on the CA hypothesis.
-/
import Proxigap.Protocol
import Proxigap.Instances.KoalaBear

namespace Proxigap

open Finset

section General

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **CA certificate ⇒ protocol break.**  If the Reed–Solomon code
`RS[F, L, k]` (`k > 0`) has a saturated correlated-agreement error
`ε_ca(C, δ) = 1` — some line is `δ`-far from the interleaved code yet every
folding is `δ`-close to `C` — then Construction 6.9 over `RSEnc L k` has
soundness error `1`: an invalid instance is accepted on every challenge.

This is the field-generic engine behind `F97.batch_soundness_one`.  It turns
any `CAErrorGE` certificate — whether discharged by `native_decide` (small
fields) or by `kkh_ca_lower_bound` under a subset-sum coverage / admissibility
hypothesis (production fields) — into a certified soundness break. -/
theorem batchSoundnessGE_one_of_caError (L : Finset F) (k : ℕ) (hk : 0 < k)
    (δ : ℚ) (hca : CAErrorGE (RSCode F L k) δ δ 1) :
    BatchSoundnessGE (RSEnc L k) δ 1 := by
  obtain ⟨f₁, f₂, hbad⟩ := hca
  have hall := caBadFrac_ge_one_forall hbad
  have h := batchSoundnessGE_of_line (RSEnc L k) δ f₁ f₂ Finset.univ
    (fun γ _ => by
      obtain ⟨c, hcC, hdist⟩ := (hall γ).1
      obtain ⟨m, hm⟩ := exists_RSEnc_eq L k hk hcC
      exact ⟨m, by rwa [hm]⟩)
    (fun m₁ m₂ hd =>
      (hall (0 : F)).2 ⟨RSEnc L k m₁, RSEnc_mem_code L k m₁,
        RSEnc L k m₂, RSEnc_mem_code L k m₂, hd⟩)
  have hone : ((Finset.univ : Finset F).card : ℚ) / (Fintype.card F : ℚ) = 1 := by
    rw [Finset.card_univ, div_self]
    exact Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  rwa [hone] at h

end General

/-! ### The conditional Koala Bear production-field break -/

namespace KoalaBear

/-- **Conditional production-field protocol break.**  *Given* a saturated
correlated-agreement certificate for `RS[𝔽_q, L, 64]` at `δ = 1/2` over the
Koala Bear prime — the production hypothesis that the order-`64` subgroup's
subset sums cover 𝔽_q (BCHKS admissibility, the open target of the
`notes/` work) — Construction 6.9 over the Koala Bear encoder has soundness
error `1`.

The seam: the certified list blow-up (`listSize_ge_central`,
`exceeds_challenge_budget`) already shows the list-decoding grand challenge
fails here; this turns the *correlated-agreement* companion into a full
protocol break the moment the admissibility hypothesis is supplied. -/
theorem batch_soundness_one_of_ca
    (hca : CAErrorGE (RSCode KoalaBear.F KoalaBear.L 64)
      (1 - (64 : ℚ) / 128) (1 - (64 : ℚ) / 128) 1) :
    BatchSoundnessGE (RSEnc KoalaBear.L 64) (1 - (64 : ℚ) / 128) 1 :=
  batchSoundnessGE_one_of_caError (F := KoalaBear.F) KoalaBear.L 64
    (by norm_num) _ hca

end KoalaBear

end Proxigap
