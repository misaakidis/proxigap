/-
# Proxigap.univ.Vacuum — the crystal IS the boson vacuum sector, in char 0

This file proves, as a genuine theorem rather than an analogy, the claim
`Proxigap/Domain/DEEP.md` makes in prose in its "quantum reality" section:

> "the crystal = the boson VACUUM sector (all low modes exactly zero —
> `Crystal.lean` is a classification of boson vacua)"

The `⟸` half (a union of blocks has zero energy) holds over **every field**,
prize characteristic included — it is nothing but
`Proxigap.Domain.Vanishing.Ew_union_blocks` reread. The `⟹` half (zero
energy forces a block-union) is `Proxigap.Domain.Crystal`'s **characteristic
zero** PTE-rigidity theorem, specialized to a single vanishing set rather
than a PTE pair — the same machine `Proxigap.Domain.Crystal` already built,
minus the artificial `card_eq` requirement of `IsPTE`, which the corpus
already knew is not used by the proof (`Crystal.lean`'s docstring: *"In
particular `r = 0`, i.e. `|A| = |B|`, is not used"*).

**What this file does and does not establish.** It proves "vacuum = crystal"
over `ℂ` (and any characteristic-zero field). It does **not** prove it over
the prize field `𝔽_p` — the `⟹` direction genuinely needs characteristic
zero, exactly as `Proxigap.Domain.Crystal` documents (see its module
docstring's "What is not covered"). So in the physics vocabulary: **vacuum
uniqueness for the free boson over `ℂ` is a theorem here; vacuum uniqueness
for the free boson over `𝔽_p` is the open problem the rest of this
repository is chasing.** That identification — that the coding-theoretic
open question and the physics-flavored one are literally the same
proposition, just read two ways — is the actual content of this file, more
than either direction's proof.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.univ.Hamiltonian
import Proxigap.Domain.Crystal

namespace Proxigap.univ

open Finset Proxigap.Domain

/-! ## 1. Blocks are vacua, over every field -/

/-- **A union of blocks has vanishing low syndrome, over any field.** This is
`Vanishing.Ew_union_blocks` at the empty remainder, unpacked from `Ew` to
`psum`. It costs nothing in characteristic, unlike the converse below. -/
theorem vanishesUpTo_of_biUnion_block {F : Type*} [Field F] [DecidableEq F]
    (D : Smooth F) {q d : ℕ} (hd : d ∣ D.n) (hqd : q < d) {J : Finset ℕ}
    (hJ : ∀ j ∈ J, j < D.blockCount d) :
    VanishesUpTo q (J.biUnion (D.block d)) := by
  have hEw : Rigidity.Ew q (J.biUnion (D.block d) ∪ (∅ : Finset F))
      = Rigidity.Ew q (∅ : Finset F) :=
    D.Ew_union_blocks hd hqd hJ (by simp)
  rw [Finset.union_empty] at hEw
  rw [Ew_empty] at hEw
  intro r hr1 hrq
  have hi : r - 1 < q := by omega
  have hcong := congrFun hEw ⟨r - 1, hi⟩
  simpa [Ew_apply, Nat.sub_add_cancel hr1] using hcong

/-! ## 2. The converse, in characteristic zero -/

section CharZeroVacuum

variable {F : Type*} [Field F] [DecidableEq F] [CharZero F]

/-- **The vacuum classification, in characteristic zero.** Vanishing of the
first `q` power sums of `M` forces `M` to be a union of `μ_{d₀(q)}`-cosets —
the converse of `vanishesUpTo_of_biUnion_block` above, and the same theorem as
`Proxigap.Domain.Crystal.Smooth.pte_eq_biUnion_block` run at the degenerate
"PTE pair" `(M, ∅)` — but routed through that theorem's `IsPTE`-free core
`Proxigap.Domain.pte_index_biUnion`, which takes the dyadic power-sum
equalities directly and never mentions `IsPTE` or its `card_eq` field.  (An
earlier draft of this docstring claimed the detour was needed to *drop*
`card_eq`; reviewed 2026-07-29 — there is no `card_eq` on this path to drop.) -/
theorem exists_biUnion_block_of_vanishesUpTo (D : Smooth F) {q : ℕ} (hq : 0 < q)
    (hEn : d0 q ≤ D.n) {M : Finset F} (hM : M ⊆ D.pts) (hvanish : VanishesUpTo q M) :
    ∃ S : Finset ℕ, (∀ s ∈ S, s < D.blockCount (d0 q)) ∧
      M = S.biUnion (D.block (d0 q)) := by
  classical
  set L : ℕ := Nat.log 2 q + 1 with hLdef
  have hLv : L ≤ D.v := D.log_succ_le_v hEn
  have hE : d0 q = 2 ^ L := rfl
  have hmb : D.blockCount (d0 q) = 2 ^ (D.v - L) := by
    rw [Smooth.blockCount, Smooth.n, hE, Nat.pow_div hLv (by norm_num)]
  have hpow : ∀ l < L, ∑ a ∈ D.idx M, (D.g ^ a) ^ (2 ^ l)
      = ∑ b ∈ (∅ : Finset ℕ), (D.g ^ b) ^ (2 ^ l) := by
    intro l hl
    rw [Finset.sum_empty, ← D.psum_eq_sum_idx hM (2 ^ l)]
    have hle2 : (2:ℕ) ^ l ≤ q := by
      have h1 : (2 : ℕ) ^ l ≤ 2 ^ (Nat.log 2 q) :=
        Nat.pow_le_pow_right (by norm_num) (by omega)
      exact le_trans h1 (Nat.pow_log_le_self 2 hq.ne')
    exact hvanish (2 ^ l) (Nat.one_le_pow _ _ (by norm_num)) hle2
  have hbi := pte_index_biUnion (K := F) (v := D.v) (L := L) hLv
    (D.idx_subset M) (Finset.empty_subset _) (by simp) D.isRoot' hpow
  set S : Finset ℕ := (D.idx M).image (· % 2 ^ (D.v - L)) with hSdef
  refine ⟨S, ?_, ?_⟩
  · intro s hs
    obtain ⟨a, -, rfl⟩ := Finset.mem_image.mp hs
    rw [hmb]
    exact Nat.mod_lt _ (pow_pos (by norm_num) _)
  · have h1 : M = (D.idx M).image (fun i => D.g ^ i) := (D.image_idx hM).symm
    have hfun : (fun s => (prog (2 ^ (D.v - L)) (2 ^ L) s).image (fun i => D.g ^ i))
        = D.block (d0 q) := by
      funext s
      rw [D.block_eq_image_prog (d0 q) s, hmb, hE]
    rw [h1, hbi, image_biUnion', hfun]

end CharZeroVacuum

/-! ## 3. The Hamiltonian form: vacuum = crystal, over `ℂ` -/

/-- **Vacuum = crystal, as a single `iff`, in the Hamiltonian's own
language.** `Hamiltonian q M = 0` — the boson vacuum condition — holds
exactly when `M` is a union of blocks of size `d₀(q)`. This is
`hamiltonian_eq_zero_iff` (energy vanishes iff the syndrome does) composed
with the two halves above. -/
theorem hamiltonian_eq_zero_iff_exists_biUnion_block (D : Smooth ℂ) {q : ℕ}
    (hq : 0 < q) (hEn : d0 q ≤ D.n) {M : Finset ℂ} (hM : M ⊆ D.pts) :
    Hamiltonian q M = 0 ↔
      ∃ S : Finset ℕ, (∀ s ∈ S, s < D.blockCount (d0 q)) ∧
        M = S.biUnion (D.block (d0 q)) := by
  rw [hamiltonian_eq_zero_iff]
  constructor
  · exact fun h => exists_biUnion_block_of_vanishesUpTo D hq hEn hM h
  · rintro ⟨S, hS, rfl⟩
    exact vanishesUpTo_of_biUnion_block D (D.d0_dvd hEn) (lt_d0 q) hS

end Proxigap.univ
