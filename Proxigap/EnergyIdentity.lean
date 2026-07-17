/-
Proxigap: the exact energy identity
`E⁺(μ_s) = 3s² − 3s + 24s · V₄(μ_s, p)`.

Finite mechanizable half of the two-fluid law
(`notes/submission_stark_prime_admissibility.md` §4.1;
`notes/proximity_prize_session_archive.md` §15.2).

Setup: finite `G ⊆ F`, a multiplicative subgroup of `Fˣ` containing `-1`
(automatic for even-order subgroups in char ≠ 2, e.g. `μ_s` with `s` a
2-power).

Status
* Definitions: `additiveEnergy`, `forcedFloor`, `T` / `Tacc`, `V₄`,
  `GenericStabilizer`, `EnergyDomain` — complete.
* `T = T_triv + T_acc` and the boxed identity under `GenericStabilizer` —
  proved once the two supporting lemmas below are available.
* Supporting lemmas (`card_trivialNormalizedPairs`,
  `additiveEnergy_eq_sq_add_mul_T`) — combinatorial field arguments; see
  TODOs / `sorry` markers.  The unconditional forced-floor form and the
  boxed form are stated as theorems depending on those.

Out of scope: Lam–Leung over `ℂ`, Poisson law, MCA/list.
-/
import Proxigap.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### Core definitions -/

/-- Ordered additive energy `E⁺(G) = #{(x,y,z,w) ∈ G⁴ : x + y = z + w}`. -/
def additiveEnergy (G : Finset F) : ℕ :=
  #{p ∈ (G ×ˢ G) ×ˢ (G ×ˢ G) | p.1.1 + p.1.2 = p.2.1 + p.2.2}

/-- Forced / Lam–Leung floor `3s² − 3s`. -/
def forcedFloor (s : ℕ) : ℕ := 3 * s * s - 3 * s

/-- Finite multiplicative subgroup of `Fˣ` containing `-1`. -/
structure EnergyDomain (G : Finset F) : Prop where
  zero_not_mem : (0 : F) ∉ G
  mul_mem : ∀ {x y : F}, x ∈ G → y ∈ G → x * y ∈ G
  inv_mem : ∀ {x : F}, x ∈ G → x⁻¹ ∈ G
  neg_one_mem : (-1 : F) ∈ G

theorem EnergyDomain.ne_zero {G : Finset F} (hG : EnergyDomain G) {x : F}
    (hx : x ∈ G) : x ≠ 0 :=
  ne_of_mem_of_not_mem hx hG.zero_not_mem

theorem EnergyDomain.one_mem {G : Finset F} (hG : EnergyDomain G) :
    (1 : F) ∈ G := by
  have h := hG.mul_mem hG.neg_one_mem (hG.inv_mem hG.neg_one_mem)
  simpa using h

theorem EnergyDomain.neg_mem {G : Finset F} (hG : EnergyDomain G) {x : F}
    (hx : x ∈ G) : -x ∈ G := by
  have h := hG.mul_mem hG.neg_one_mem hx
  rwa [show (-1 : F) * x = -x from neg_one_mul x] at h

/-- Normalized pairs: `(u,v) ∈ (G \ {-1})²` with `(1+u)/(1+v) ∈ G`. -/
def normalizedPairs (G : Finset F) : Finset (F × F) :=
  ((G.erase (-1)) ×ˢ (G.erase (-1))).filter fun p =>
    (1 + p.1) / (1 + p.2) ∈ G

/-- `T(G) = |normalizedPairs|`. -/
def T (G : Finset F) : ℕ := (normalizedPairs G).card

/-- Trivial normalized pairs: diagonal `u = v` or inversion `v = u⁻¹`. -/
def trivialNormalizedPairs (G : Finset F) : Finset (F × F) :=
  (normalizedPairs G).filter fun p => p.1 = p.2 ∨ p.2 = p.1⁻¹

/-- Accidental (non-trivial) normalized pairs. -/
def accidentalNormalizedPairs (G : Finset F) : Finset (F × F) :=
  (normalizedPairs G).filter fun p => p.1 ≠ p.2 ∧ p.2 ≠ p.1⁻¹

/-- Accidental normalized count `T_acc`. -/
def Tacc (G : Finset F) : ℕ := (accidentalNormalizedPairs G).card

/-- Nondegenerate vanishing 4-sets in `G`. -/
def nondegVanishing4 (G : Finset F) : Finset (Finset F) :=
  (G.powersetCard 4).filter fun S =>
    S.sum id = 0 ∧ ∀ x ∈ S, ∀ y ∈ S, x + y ≠ 0

/-- Normalized nondegenerate vanishing 4-sets (contain `1`). -/
def nondegVanishing4Normalized (G : Finset F) : Finset (Finset F) :=
  (nondegVanishing4 G).filter fun S => (1 : F) ∈ S

/-- Projective `V₄`: `#nondegVanishing4Normalized / 4`.
Under trivial scaling stabilizers each orbit contributes exactly four
normalized sets, so this is the orbit count. -/
def V₄ (G : Finset F) : ℕ := (nondegVanishing4Normalized G).card / 4

/-- **Generic-stabilizer hypothesis** (submission §A.1): every accidental
projective class contributes exactly `24 = 4!` normalized pairs, i.e.
`T_acc = 24 · V₄`.  Equivalent to trivial residual pairing/`S₄`
stabilizers on accidental classes.  Fails only at atypical small primes;
`T_acc` itself is always an integer. -/
def GenericStabilizer (G : Finset F) : Prop := Tacc G = 24 * V₄ G

/-- Excess energy `E⁺ − (3s² − 3s)`. -/
def TaccEnergy (G : Finset F) : ℕ := additiveEnergy G - forcedFloor G.card

/-! ### Unconditional splitting `T = T_triv + T_acc` -/

theorem disjoint_triv_acc (G : Finset F) :
    Disjoint (trivialNormalizedPairs G) (accidentalNormalizedPairs G) := by
  classical
  refine disjoint_left.mpr fun p hp hq => ?_
  rcases (mem_filter.mp hp).2 with h | h
  · exact (mem_filter.mp hq).2.1 h
  · exact (mem_filter.mp hq).2.2 h

theorem normalizedPairs_eq_triv_union_acc (G : Finset F) :
    normalizedPairs G =
      trivialNormalizedPairs G ∪ accidentalNormalizedPairs G := by
  classical
  ext p
  simp only [trivialNormalizedPairs, accidentalNormalizedPairs, mem_union, mem_filter]
  constructor
  · intro hp
    by_cases h : p.1 = p.2 ∨ p.2 = p.1⁻¹
    · exact Or.inl ⟨hp, h⟩
    · push Not at h
      exact Or.inr ⟨hp, h⟩
  · rintro (⟨hp, _⟩ | ⟨hp, _⟩) <;> exact hp

/-- `T = T_triv + T_acc`. -/
theorem T_eq_triv_add_acc (G : Finset F) :
    T G = (trivialNormalizedPairs G).card + Tacc G := by
  simp only [T, Tacc]
  rw [← card_union_of_disjoint (disjoint_triv_acc G),
    normalizedPairs_eq_triv_union_acc]

/-! ### Supporting lemmas (combinatorial field arguments)

TODO: discharge the two `sorry`s below.  Both are finite bijection /
counting arguments from session archive §15.2:
* trivial families `u=v` and `v=u⁻¹` give `|T_triv| = 2s−3`;
* scaling by `x⁻¹` gives `E⁺ = s² + s·T`. -/

/-- **Trivial count.**  `|T_triv| = 2s − 3`.

Proof sketch: the diagonal image and inversion image of `G.erase (-1)`
each have card `s−1`, and intersect exactly at `{(1,1)}`. -/
theorem card_trivialNormalizedPairs {G : Finset F} (hG : EnergyDomain G) :
    (trivialNormalizedPairs G).card = 2 * G.card - 3 := by
  -- Diagonal ∪ inversion families, each of size s−1, intersect in 1.
  -- Full write-up: see session archive §15.2 / reproduce.py comments.
  sorry

/-- **Scaling decomposition.**  `E⁺(G) = s² + s · T(G)`.

Proof sketch: fibers of first coordinate are equicardinal by left-scaling
with `x⁻¹`; the fiber at `1` splits into `y = -1` (size `s`) and
`y ≠ -1` (bijective with `normalizedPairs`, size `T`). -/
theorem additiveEnergy_eq_sq_add_mul_T {G : Finset F} (hG : EnergyDomain G) :
    additiveEnergy G = G.card * G.card + G.card * T G := by
  sorry

/-! ### Forced-floor and boxed identity -/

/-- **Forced-floor identity** (unconditional once the supporting lemmas hold):
`E⁺(G) = 3s² − 3s + s · T_acc(G)`. -/
theorem additiveEnergy_eq_forcedFloor_add_s_mul_Tacc {G : Finset F}
    (hG : EnergyDomain G) :
    additiveEnergy G = forcedFloor G.card + G.card * Tacc G := by
  have hs : 1 ≤ G.card := card_pos.mpr ⟨_, EnergyDomain.one_mem hG⟩
  have hE := additiveEnergy_eq_sq_add_mul_T hG
  have hT := T_eq_triv_add_acc G
  have htr := card_trivialNormalizedPairs hG
  simp only [forcedFloor]
  calc additiveEnergy G
      = G.card * G.card + G.card * T G := hE
    _ = G.card * G.card +
          G.card * ((trivialNormalizedPairs G).card + Tacc G) := by rw [hT]
    _ = G.card * G.card + G.card * (2 * G.card - 3 + Tacc G) := by rw [htr]
    _ = 3 * G.card * G.card - 3 * G.card + G.card * Tacc G := by omega

/-- **Boxed identity** under `GenericStabilizer`:
`E⁺(G) = 3s² − 3s + 24s · V₄(G)`. -/
theorem additiveEnergy_eq_forcedFloor_add_24_mul_s_mul_V₄ {G : Finset F}
    (hG : EnergyDomain G) (hgen : GenericStabilizer G) :
    additiveEnergy G = forcedFloor G.card + 24 * G.card * V₄ G := by
  rw [additiveEnergy_eq_forcedFloor_add_s_mul_Tacc hG, hgen]
  ring

theorem TaccEnergy_eq_s_mul_Tacc {G : Finset F} (hG : EnergyDomain G) :
    TaccEnergy G = G.card * Tacc G := by
  have h := additiveEnergy_eq_forcedFloor_add_s_mul_Tacc hG
  unfold TaccEnergy
  omega

theorem TaccEnergy_eq_24_mul_s_mul_V₄ {G : Finset F}
    (hG : EnergyDomain G) (hgen : GenericStabilizer G) :
    TaccEnergy G = 24 * G.card * V₄ G := by
  rw [TaccEnergy_eq_s_mul_Tacc hG, hgen, mul_assoc, mul_left_comm]

end Proxigap
