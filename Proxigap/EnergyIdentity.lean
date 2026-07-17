/-
Proxigap: the exact energy identity
`E⁺(μ_s) = 3s² − 3s + 24s · V₄(μ_s, p)`.

Finite mechanizable half of the two-fluid law
(`notes/submission_stark_prime_admissibility.md` §4.1;
`notes/proximity_prize_session_archive.md` §15.2).

Setup: finite `G ⊆ F`, a multiplicative subgroup of `Fˣ` containing `-1`
with `1 ≠ -1` (char ≠ 2; automatic for even-order `μ_s`).

**Status (builds; zero `sorry`).**
* Definitions complete: `additiveEnergy`, `forcedFloor`, `T`/`Tacc`, `V₄`,
  `GenericStabilizer`, `EnergyDomain`, `TaccEnergy`.
* Proved: `T = T_triv + T_acc`; `|T_triv| = 2s−3`; scaling `E⁺ = s² + s·T`;
  forced-floor identity; boxed form under `GenericStabilizer`.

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

/-- Finite multiplicative subgroup of `Fˣ` containing `-1`, with `1 ≠ -1`. -/
structure EnergyDomain (G : Finset F) : Prop where
  zero_not_mem : (0 : F) ∉ G
  mul_mem : ∀ {x y : F}, x ∈ G → y ∈ G → x * y ∈ G
  inv_mem : ∀ {x : F}, x ∈ G → x⁻¹ ∈ G
  neg_one_mem : (-1 : F) ∈ G
  one_ne_neg_one : (1 : F) ≠ -1

omit [DecidableEq F] in
theorem EnergyDomain.ne_zero {G : Finset F} (hG : EnergyDomain G) {x : F}
    (hx : x ∈ G) : x ≠ 0 :=
  ne_of_mem_of_not_mem hx hG.zero_not_mem

omit [DecidableEq F] in
theorem EnergyDomain.one_mem {G : Finset F} (hG : EnergyDomain G) :
    (1 : F) ∈ G := by
  have h := hG.mul_mem hG.neg_one_mem (hG.inv_mem hG.neg_one_mem)
  simpa using h

omit [DecidableEq F] in
theorem EnergyDomain.neg_mem {G : Finset F} (hG : EnergyDomain G) {x : F}
    (hx : x ∈ G) : -x ∈ G := by
  have h := hG.mul_mem hG.neg_one_mem hx
  rwa [show (-1 : F) * x = -x from neg_one_mul x] at h

theorem EnergyDomain.two_le_card {G : Finset F} (hG : EnergyDomain G) :
    2 ≤ G.card := by
  classical
  have hsub : ({(1 : F), -1} : Finset F) ⊆ G := by
    intro x hx
    simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl
    · exact EnergyDomain.one_mem hG
    · exact hG.neg_one_mem
  have hcard2 : ({(1 : F), -1} : Finset F).card = 2 := by
    simp [hG.one_ne_neg_one]
  have := card_le_card hsub
  omega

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

/-! ### Supporting lemmas (session archive §15.2) -/

omit [DecidableEq F] in
private theorem one_add_ne_zero_of_ne_neg_one {u : F} (hu : u ≠ (-1 : F)) :
    (1 + u : F) ≠ 0 := by
  intro h
  apply hu
  have : u + 1 = 0 := by rw [add_comm]; exact h
  exact add_eq_zero_iff_eq_neg.mp this

omit [DecidableEq F] in
/-- `(1+u)/(1+u⁻¹) = u` for `u ≠ 0` and `u ≠ -1`. -/
theorem div_one_add_inv_eq {u : F} (hu0 : u ≠ 0) (hu1 : u ≠ (-1 : F)) :
    (1 + u) / (1 + u⁻¹) = u := by
  have h1u := one_add_ne_zero_of_ne_neg_one hu1
  have hden : (1 + u⁻¹ : F) = (1 + u) / u := by
    field_simp [hu0]
    ring
  rw [hden, div_div_eq_mul_div, mul_comm (1 + u), mul_div_cancel_right₀ _ h1u]

theorem EnergyDomain.inv_ne_neg_one {G : Finset F} {u : F}
    (hu : u ∈ G.erase (-1)) : u⁻¹ ≠ (-1 : F) := by
  intro h
  have : u = (-1 : F) := by
    simpa using congrArg (fun t : F => t⁻¹) h
  exact (mem_erase.mp hu).1 this

theorem EnergyDomain.mem_erase_inv {G : Finset F} (hG : EnergyDomain G) {u : F}
    (hu : u ∈ G.erase (-1)) : u⁻¹ ∈ G.erase (-1) :=
  mem_erase.mpr ⟨EnergyDomain.inv_ne_neg_one hu, hG.inv_mem (mem_erase.mp hu).2⟩

theorem EnergyDomain.one_mem_erase {G : Finset F} (hG : EnergyDomain G) :
    (1 : F) ∈ G.erase (-1) :=
  mem_erase.mpr ⟨hG.one_ne_neg_one, EnergyDomain.one_mem hG⟩

/-- Diagonal trivial pairs `{(u,u) : u ∈ G ∖ {-1}}`. -/
def diagTrivialPairs (G : Finset F) : Finset (F × F) :=
  (G.erase (-1)).image fun u => (u, u)

/-- Inversion trivial pairs `{(u,u⁻¹) : u ∈ G ∖ {-1}}`. -/
def invTrivialPairs (G : Finset F) : Finset (F × F) :=
  (G.erase (-1)).image fun u => (u, u⁻¹)

theorem diagTrivialPairs_subset_trivial {G : Finset F} (hG : EnergyDomain G) :
    diagTrivialPairs G ⊆ trivialNormalizedPairs G := by
  classical
  intro p hp
  obtain ⟨u, hu, rfl⟩ := mem_image.mp hp
  have hu1 : u ≠ (-1 : F) := (mem_erase.mp hu).1
  have hnorm : (u, u) ∈ normalizedPairs G := by
    refine mem_filter.mpr ⟨mem_product.mpr ⟨hu, hu⟩, ?_⟩
    simp only [div_self (one_add_ne_zero_of_ne_neg_one hu1)]
    exact EnergyDomain.one_mem hG
  exact mem_filter.mpr ⟨hnorm, Or.inl rfl⟩

theorem invTrivialPairs_subset_trivial {G : Finset F} (hG : EnergyDomain G) :
    invTrivialPairs G ⊆ trivialNormalizedPairs G := by
  classical
  intro p hp
  obtain ⟨u, hu, rfl⟩ := mem_image.mp hp
  have huG : u ∈ G := (mem_erase.mp hu).2
  have hu0 : u ≠ 0 := EnergyDomain.ne_zero hG huG
  have hu1 : u ≠ (-1 : F) := (mem_erase.mp hu).1
  have hinv : u⁻¹ ∈ G.erase (-1) := EnergyDomain.mem_erase_inv hG hu
  have hnorm : (u, u⁻¹) ∈ normalizedPairs G := by
    refine mem_filter.mpr ⟨mem_product.mpr ⟨hu, hinv⟩, ?_⟩
    rw [div_one_add_inv_eq hu0 hu1]
    exact huG
  exact mem_filter.mpr ⟨hnorm, Or.inr rfl⟩

theorem trivialNormalizedPairs_eq_diag_union_inv {G : Finset F}
    (hG : EnergyDomain G) :
    trivialNormalizedPairs G = diagTrivialPairs G ∪ invTrivialPairs G := by
  classical
  ext p
  constructor
  · intro hp
    obtain ⟨hnorm, htriv⟩ := mem_filter.mp hp
    obtain ⟨hpprod, _⟩ := mem_filter.mp hnorm
    obtain ⟨hu, _⟩ := mem_product.mp hpprod
    rcases htriv with heq | hinv
    · exact mem_union_left _ (mem_image.mpr ⟨p.1, hu, Prod.ext rfl heq⟩)
    · exact mem_union_right _ (mem_image.mpr ⟨p.1, hu, Prod.ext rfl hinv.symm⟩)
  · intro hp
    rcases mem_union.mp hp with h | h
    · exact diagTrivialPairs_subset_trivial hG h
    · exact invTrivialPairs_subset_trivial hG h

theorem card_diagTrivialPairs (G : Finset F) :
    (diagTrivialPairs G).card = (G.erase (-1)).card :=
  card_image_of_injective _ fun _ _ h => (Prod.mk.inj h).1

theorem card_invTrivialPairs (G : Finset F) :
    (invTrivialPairs G).card = (G.erase (-1)).card :=
  card_image_of_injective _ fun _ _ h => (Prod.mk.inj h).1

theorem diag_inter_inv_eq_singleton {G : Finset F} (hG : EnergyDomain G) :
    diagTrivialPairs G ∩ invTrivialPairs G = {((1 : F), 1)} := by
  classical
  ext p
  simp only [mem_inter, mem_singleton, diagTrivialPairs, invTrivialPairs, mem_image]
  constructor
  · rintro ⟨⟨u, hu, rfl⟩, ⟨v, hv, hEq⟩⟩
    have hvu : v = u := congrArg Prod.fst hEq
    have hvinv : v⁻¹ = u := congrArg Prod.snd hEq
    have huinv : u⁻¹ = u := by rw [hvu] at hvinv; exact hvinv
    have hu0 : u ≠ 0 := EnergyDomain.ne_zero hG (mem_erase.mp hu).2
    have hu2 : u * u = 1 := by
      calc u * u = u * u⁻¹ := by rw [huinv]
        _ = 1 := mul_inv_cancel₀ hu0
    rcases (mul_self_eq_one_iff).mp hu2 with rfl | rfl
    · rfl
    · exact absurd rfl (mem_erase.mp hu).1
  · rintro rfl
    exact ⟨⟨1, EnergyDomain.one_mem_erase hG, rfl⟩,
      ⟨1, EnergyDomain.one_mem_erase hG, by simp⟩⟩

/-- **Trivial count.**  `|T_triv| = 2s − 3`. -/
theorem card_trivialNormalizedPairs {G : Finset F} (hG : EnergyDomain G) :
    (trivialNormalizedPairs G).card = 2 * G.card - 3 := by
  classical
  rw [trivialNormalizedPairs_eq_diag_union_inv hG]
  have hcard := card_union_add_card_inter (diagTrivialPairs G) (invTrivialPairs G)
  rw [card_diagTrivialPairs, card_invTrivialPairs, diag_inter_inv_eq_singleton hG,
    card_singleton, card_erase_of_mem hG.neg_one_mem] at hcard
  have : 1 ≤ G.card := Nat.succ_le_of_lt (card_pos.mpr ⟨_, hG.neg_one_mem⟩)
  omega

/-! ### Scaling decomposition `E⁺ = s² + s·T` -/

/-- Energy triples normalized so the first summand is `1`: type `(y,z),w`. -/
def energyFiberAtOne (G : Finset F) : Finset ((F × F) × F) :=
  ((G ×ˢ G) ×ˢ G).filter fun p => (1 : F) + p.1.1 = p.1.2 + p.2

/-- Antipodal fiber `{((-1, z), -z) : z ∈ G}`. -/
def antipodalFiber (G : Finset F) : Finset ((F × F) × F) :=
  G.image fun z => (((-1 : F), z), -z)

/-- Non-antipodal fiber triples ≃ `normalizedPairs`. -/
def nonAntipodalFiber (G : Finset F) : Finset ((F × F) × F) :=
  (energyFiberAtOne G).filter fun p => p.1.1 ≠ (-1 : F)

theorem antipodalFiber_subset {G : Finset F} (hG : EnergyDomain G) :
    antipodalFiber G ⊆ energyFiberAtOne G := by
  classical
  intro p hp
  obtain ⟨z, hz, rfl⟩ := mem_image.mp hp
  refine mem_filter.mpr ⟨?_, by simp [add_neg_cancel]⟩
  exact mem_product.mpr ⟨mem_product.mpr ⟨hG.neg_one_mem, hz⟩, EnergyDomain.neg_mem hG hz⟩

theorem antipodalFiber_eq_y_neg_one {G : Finset F} (hG : EnergyDomain G) :
    antipodalFiber G =
      (energyFiberAtOne G).filter fun p => p.1.1 = (-1 : F) := by
  classical
  ext p
  constructor
  · intro hp
    exact mem_filter.mpr ⟨antipodalFiber_subset hG hp, by
      obtain ⟨_, _, rfl⟩ := mem_image.mp hp; rfl⟩
  · intro hp
    obtain ⟨hfib, hy⟩ := mem_filter.mp hp
    obtain ⟨hpprod, hsum⟩ := mem_filter.mp hfib
    obtain ⟨hyz, _⟩ := mem_product.mp hpprod
    obtain ⟨_, hz⟩ := mem_product.mp hyz
    have hw' : p.2 = -p.1.2 := by
      have h : (1 : F) + (-1) = p.1.2 + p.2 := by simpa [hy] using hsum
      simp only [add_neg_cancel] at h
      exact eq_neg_of_add_eq_zero_right h.symm
    refine mem_image.mpr ⟨p.1.2, hz, ?_⟩
    simp [Prod.ext_iff, hy, hw']

theorem card_antipodalFiber (G : Finset F) :
    (antipodalFiber G).card = G.card :=
  card_image_of_injective _ fun _ _ h => by
    have := Prod.mk.inj h
    exact (Prod.mk.inj this.1).2

theorem energyFiberAtOne_card_split {G : Finset F} (hG : EnergyDomain G) :
    (energyFiberAtOne G).card =
      (antipodalFiber G).card + (nonAntipodalFiber G).card := by
  classical
  have hunion : energyFiberAtOne G = antipodalFiber G ∪ nonAntipodalFiber G := by
    simp only [nonAntipodalFiber, antipodalFiber_eq_y_neg_one hG]
    ext p
    simp only [mem_union, mem_filter]
    constructor
    · intro hp
      by_cases h : p.1.1 = (-1 : F)
      · exact Or.inl ⟨hp, h⟩
      · exact Or.inr ⟨hp, h⟩
    · rintro (⟨hp, _⟩ | ⟨hp, _⟩) <;> exact hp
  have hdisj : Disjoint (antipodalFiber G) (nonAntipodalFiber G) := by
    refine disjoint_left.mpr fun p hp hq => (mem_filter.mp hq).2 ?_
    have := mem_filter.mp (by
      rw [← antipodalFiber_eq_y_neg_one hG]; exact hp :
      p ∈ (energyFiberAtOne G).filter fun q => q.1.1 = (-1 : F))
    exact this.2
  rw [hunion, card_union_of_disjoint hdisj]

/-- `(u,v) ↦ ((u, (1+u)/(1+v)), v·(1+u)/(1+v))`. -/
def normalizedToFiber (p : F × F) : (F × F) × F :=
  let z := (1 + p.1) / (1 + p.2)
  ((p.1, z), p.2 * z)

/-- `((y,z),w) ↦ (y, w/z)`. -/
def fiberToNormalized (p : (F × F) × F) : F × F :=
  (p.1.1, p.2 / p.1.2)

theorem normalizedToFiber_mem {G : Finset F} (hG : EnergyDomain G) {p : F × F}
    (hp : p ∈ normalizedPairs G) :
    normalizedToFiber p ∈ nonAntipodalFiber G := by
  classical
  obtain ⟨hpprod, hzG⟩ := mem_filter.mp hp
  obtain ⟨hu, hv⟩ := mem_product.mp hpprod
  set u := p.1
  set v := p.2
  set z : F := (1 + u) / (1 + v)
  have hu1 : u ≠ (-1 : F) := (mem_erase.mp hu).1
  have hv1 : v ≠ (-1 : F) := (mem_erase.mp hv).1
  have huG : u ∈ G := (mem_erase.mp hu).2
  have hvG : v ∈ G := (mem_erase.mp hv).2
  have hz : z ∈ G := by simpa [z] using hzG
  have hw : v * z ∈ G := hG.mul_mem hvG hz
  have h1v := one_add_ne_zero_of_ne_neg_one hv1
  have hsum : (1 : F) + u = z + v * z := by
    calc (1 : F) + u = ((1 + u) / (1 + v)) * (1 + v) := (div_mul_cancel₀ _ h1v).symm
      _ = z * (1 + v) := by rfl
      _ = z + v * z := by ring
  refine mem_filter.mpr ⟨mem_filter.mpr ⟨?_, ?_⟩, hu1⟩
  · exact mem_product.mpr ⟨mem_product.mpr ⟨huG, by simpa [normalizedToFiber, z] using hz⟩,
      by simpa [normalizedToFiber, z] using hw⟩
  · simpa [normalizedToFiber, z] using hsum

theorem fiberToNormalized_mem {G : Finset F} (hG : EnergyDomain G) {p : (F × F) × F}
    (hp : p ∈ nonAntipodalFiber G) :
    fiberToNormalized p ∈ normalizedPairs G := by
  classical
  obtain ⟨hfib, hy1⟩ := mem_filter.mp hp
  obtain ⟨hpprod, hsum⟩ := mem_filter.mp hfib
  obtain ⟨hyz, hw⟩ := mem_product.mp hpprod
  obtain ⟨hy, hz⟩ := mem_product.mp hyz
  set y := p.1.1
  set z := p.1.2
  set w := p.2
  have hz0 : z ≠ 0 := EnergyDomain.ne_zero hG hz
  have hyG : y ∈ G.erase (-1) := mem_erase.mpr ⟨hy1, hy⟩
  set v : F := w / z
  have hvG : v ∈ G := by
    simpa [v, div_eq_mul_inv] using hG.mul_mem hw (hG.inv_mem hz)
  have hv1 : v ≠ (-1 : F) := by
    intro h
    have hwneg : w = -z := by
      have := (div_eq_iff hz0).mp (show w / z = -1 from h)
      simpa [neg_one_mul] using this
    have : (1 : F) + y = 0 := by
      simpa [hwneg, add_neg_cancel] using hsum
    exact hy1 (by
      have : y + 1 = 0 := by rw [add_comm]; exact this
      exact add_eq_zero_iff_eq_neg.mp this)
  have hvErase : v ∈ G.erase (-1) := mem_erase.mpr ⟨hv1, hvG⟩
  have h1v := one_add_ne_zero_of_ne_neg_one hv1
  have hw' : v * z = w := by
    simp only [v]
    exact div_mul_cancel₀ _ hz0
  have hz_eq : z = (1 + y) / (1 + v) := by
    have : z + w = z * (1 + v) := by rw [← hw']; ring
    have hsum' : (1 : F) + y = z + w := hsum
    rw [this] at hsum'
    exact (eq_div_iff h1v).mpr hsum'.symm
  refine mem_filter.mpr ⟨mem_product.mpr ⟨hyG, hvErase⟩, ?_⟩
  simp only [fiberToNormalized]
  exact hz_eq.symm ▸ hz

theorem fiber_normalized_left_inv {G : Finset F} (hG : EnergyDomain G) {p : F × F}
    (hp : p ∈ normalizedPairs G) :
    fiberToNormalized (normalizedToFiber p) = p := by
  obtain ⟨_, hzG⟩ := mem_filter.mp hp
  have hz0 : (1 + p.1 : F) / (1 + p.2) ≠ 0 :=
    EnergyDomain.ne_zero hG (by simpa using hzG)
  unfold fiberToNormalized normalizedToFiber
  exact Prod.ext rfl (mul_div_cancel_right₀ _ hz0)

theorem fiber_normalized_right_inv {G : Finset F} (hG : EnergyDomain G)
    {p : (F × F) × F} (hp : p ∈ nonAntipodalFiber G) :
    normalizedToFiber (fiberToNormalized p) = p := by
  classical
  obtain ⟨hfib, hy1⟩ := mem_filter.mp hp
  obtain ⟨hpprod, hsum⟩ := mem_filter.mp hfib
  obtain ⟨hyz, _⟩ := mem_product.mp hpprod
  obtain ⟨_, hz⟩ := mem_product.mp hyz
  have hz0 : p.1.2 ≠ 0 := EnergyDomain.ne_zero hG hz
  set y := p.1.1
  set z := p.1.2
  set w := p.2
  set v : F := w / z
  have hv1 : v ≠ (-1 : F) := by
    intro h
    have hwneg : w = -z := by
      have := (div_eq_iff hz0).mp (show w / z = -1 from h)
      simpa [neg_one_mul] using this
    have : (1 : F) + y = 0 := by simpa [hwneg, add_neg_cancel] using hsum
    exact hy1 (by
      have : y + 1 = 0 := by rw [add_comm]; exact this
      exact add_eq_zero_iff_eq_neg.mp this)
  have h1v := one_add_ne_zero_of_ne_neg_one hv1
  have hw' : v * z = w := by
    simp only [v]
    exact div_mul_cancel₀ _ hz0
  have hz_eq : (1 + y) / (1 + v) = z := by
    have : z + w = z * (1 + v) := by rw [← hw']; ring
    have hsum' : (1 : F) + y = z + w := hsum
    rw [this] at hsum'
    exact (div_eq_iff h1v).mpr hsum'
  unfold normalizedToFiber fiberToNormalized
  refine Prod.ext (Prod.ext rfl ?_) ?_
  · simpa [v] using hz_eq
  · have : v * ((1 + y) / (1 + v)) = w := by rw [hz_eq, hw']
    simpa [v] using this

theorem card_nonAntipodalFiber {G : Finset F} (hG : EnergyDomain G) :
    (nonAntipodalFiber G).card = T G := by
  classical
  refine (card_nbij' fiberToNormalized normalizedToFiber
    (fun p hp => fiberToNormalized_mem hG hp)
    (fun p hp => normalizedToFiber_mem hG hp)
    (fun p hp => fiber_normalized_right_inv hG hp)
    (fun p hp => fiber_normalized_left_inv hG hp)).trans ?_
  simp only [T]

theorem card_energyFiberAtOne {G : Finset F} (hG : EnergyDomain G) :
    (energyFiberAtOne G).card = G.card + T G := by
  rw [energyFiberAtOne_card_split hG, card_antipodalFiber, card_nonAntipodalFiber hG]

/-- Scaling map: `(x,y,z,w) ↦ (x, ((y/x, z/x), w/x))`. -/
def scaleEnergyQuad (p : (F × F) × (F × F)) : F × ((F × F) × F) :=
  (p.1.1, ((p.1.2 / p.1.1, p.2.1 / p.1.1), p.2.2 / p.1.1))

/-- Inverse scaling: `(x, ((y,z),w)) ↦ ((x, x·y), (x·z, x·w))`. -/
def unscaleEnergyQuad (p : F × ((F × F) × F)) : (F × F) × (F × F) :=
  ((p.1, p.1 * p.2.1.1), (p.1 * p.2.1.2, p.1 * p.2.2))

theorem scaleEnergyQuad_mem {G : Finset F} (hG : EnergyDomain G)
    {p : (F × F) × (F × F)}
    (hp : p ∈ ((G ×ˢ G) ×ˢ (G ×ˢ G)).filter
      fun q => q.1.1 + q.1.2 = q.2.1 + q.2.2) :
    scaleEnergyQuad p ∈ G ×ˢ energyFiberAtOne G := by
  classical
  obtain ⟨hpprod, hsum⟩ := mem_filter.mp hp
  obtain ⟨hxy, hzw⟩ := mem_product.mp hpprod
  obtain ⟨hx, hy⟩ := mem_product.mp hxy
  obtain ⟨hz, hw⟩ := mem_product.mp hzw
  have hx0 : p.1.1 ≠ 0 := EnergyDomain.ne_zero hG hx
  set x := p.1.1
  set y' : F := p.1.2 / x
  set z' : F := p.2.1 / x
  set w' : F := p.2.2 / x
  have hyG : y' ∈ G := by
    simpa [y', div_eq_mul_inv] using hG.mul_mem hy (hG.inv_mem hx)
  have hzG : z' ∈ G := by
    simpa [z', div_eq_mul_inv] using hG.mul_mem hz (hG.inv_mem hx)
  have hwG : w' ∈ G := by
    simpa [w', div_eq_mul_inv] using hG.mul_mem hw (hG.inv_mem hx)
  have hsum' : (1 : F) + y' = z' + w' := by
    have h := congrArg (fun t : F => t * x⁻¹) hsum
    simp only [add_mul, mul_inv_cancel₀ hx0] at h
    simpa [y', z', w', div_eq_mul_inv] using h
  refine mem_product.mpr ⟨hx, mem_filter.mpr ⟨?_, ?_⟩⟩
  · change ((y', z'), w') ∈ (G ×ˢ G) ×ˢ G
    exact mem_product.mpr ⟨mem_product.mpr ⟨hyG, hzG⟩, hwG⟩
  · exact hsum'

theorem unscaleEnergyQuad_mem {G : Finset F} (hG : EnergyDomain G)
    {p : F × ((F × F) × F)} (hp : p ∈ G ×ˢ energyFiberAtOne G) :
    unscaleEnergyQuad p ∈
      ((G ×ˢ G) ×ˢ (G ×ˢ G)).filter fun q => q.1.1 + q.1.2 = q.2.1 + q.2.2 := by
  classical
  obtain ⟨hx, hfib⟩ := mem_product.mp hp
  obtain ⟨hpprod, hsum⟩ := mem_filter.mp hfib
  obtain ⟨hyz, hw⟩ := mem_product.mp hpprod
  obtain ⟨hy, hz⟩ := mem_product.mp hyz
  set x := p.1
  set y := p.2.1.1
  set z := p.2.1.2
  set w := p.2.2
  have hxy : x * y ∈ G := hG.mul_mem hx hy
  have hxz : x * z ∈ G := hG.mul_mem hx hz
  have hxw : x * w ∈ G := hG.mul_mem hx hw
  have hsum' : x + x * y = x * z + x * w := by
    calc x + x * y = x * (1 + y) := by ring
      _ = x * (z + w) := by rw [hsum]
      _ = x * z + x * w := by ring
  refine mem_filter.mpr ⟨?_, hsum'⟩
  exact mem_product.mpr ⟨mem_product.mpr ⟨hx, hxy⟩, mem_product.mpr ⟨hxz, hxw⟩⟩

theorem scale_unscale_left_inv {G : Finset F} (hG : EnergyDomain G)
    {p : (F × F) × (F × F)}
    (hp : p ∈ ((G ×ˢ G) ×ˢ (G ×ˢ G)).filter
      fun q => q.1.1 + q.1.2 = q.2.1 + q.2.2) :
    unscaleEnergyQuad (scaleEnergyQuad p) = p := by
  classical
  obtain ⟨hpprod, _⟩ := mem_filter.mp hp
  obtain ⟨hxy, _⟩ := mem_product.mp hpprod
  obtain ⟨hx, _⟩ := mem_product.mp hxy
  have hx0 : p.1.1 ≠ 0 := EnergyDomain.ne_zero hG hx
  unfold unscaleEnergyQuad scaleEnergyQuad
  simp [mul_div_cancel₀ _ hx0]

theorem scale_unscale_right_inv {G : Finset F} (hG : EnergyDomain G)
    {p : F × ((F × F) × F)} (hp : p ∈ G ×ˢ energyFiberAtOne G) :
    scaleEnergyQuad (unscaleEnergyQuad p) = p := by
  classical
  obtain ⟨hx, _⟩ := mem_product.mp hp
  have hx0 : p.1 ≠ 0 := EnergyDomain.ne_zero hG hx
  unfold scaleEnergyQuad unscaleEnergyQuad
  simp [mul_div_cancel_left₀ _ hx0]

/-- **Scaling decomposition.**  `E⁺(G) = s² + s · T(G)`. -/
theorem additiveEnergy_eq_sq_add_mul_T {G : Finset F} (hG : EnergyDomain G) :
    additiveEnergy G = G.card * G.card + G.card * T G := by
  classical
  unfold additiveEnergy
  have hcard :
      #{p ∈ (G ×ˢ G) ×ˢ (G ×ˢ G) | p.1.1 + p.1.2 = p.2.1 + p.2.2} =
        (G ×ˢ energyFiberAtOne G).card := by
    refine card_nbij' scaleEnergyQuad unscaleEnergyQuad
      (fun p hp => scaleEnergyQuad_mem hG hp)
      (fun p hp => unscaleEnergyQuad_mem hG hp)
      (fun p hp => scale_unscale_left_inv hG hp)
      (fun p hp => scale_unscale_right_inv hG hp)
  rw [hcard, card_product, card_energyFiberAtOne hG]
  ring

/-! ### Forced-floor and boxed identity -/

/-- **Forced-floor identity:** `E⁺(G) = 3s² − 3s + s · T_acc(G)`. -/
theorem additiveEnergy_eq_forcedFloor_add_s_mul_Tacc {G : Finset F}
    (hG : EnergyDomain G) :
    additiveEnergy G = forcedFloor G.card + G.card * Tacc G := by
  have hs : 2 ≤ G.card := EnergyDomain.two_le_card hG
  have h3 : 3 ≤ 2 * G.card := by omega
  rw [additiveEnergy_eq_sq_add_mul_T hG, T_eq_triv_add_acc, card_trivialNormalizedPairs hG]
  simp only [forcedFloor, Nat.mul_add]
  rw [← Nat.add_assoc]
  refine congrArg (fun n => n + G.card * Tacc G) ?_
  have hmul : G.card * (2 * G.card - 3) = G.card * (2 * G.card) - G.card * 3 :=
    Nat.mul_sub_left_distrib _ _ _
  rw [hmul, show G.card * (2 * G.card) = 2 * G.card * G.card by ring,
    show G.card * 3 = 3 * G.card by ring]
  have hle : 3 * G.card ≤ 2 * G.card * G.card := by
    calc 3 * G.card ≤ (2 * G.card) * G.card := Nat.mul_le_mul_right _ h3
      _ = 2 * G.card * G.card := by ring
  rw [← Nat.add_sub_assoc hle,
    show G.card * G.card + 2 * G.card * G.card = 3 * G.card * G.card by ring]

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
