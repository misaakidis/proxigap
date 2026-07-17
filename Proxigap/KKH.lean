/-
Proxigap: the Krachun–Kazanin–Haböck attack template (Appendix C of [ABF26]).

Lemma C.1 of [ABF26] is a fully finite, self-contained lower bound on the
correlated agreement error of smooth-domain Reed–Solomon codes at distance
`1 − r/s`, driven by sums of `r` distinct elements of the image subgroup.
It is the engine behind the near-capacity refutations [KKH26, CGHLL26,
Kam26] listed in Table 1 of [ABF26].

We state it with the two properties of the map `ψ(x) = x^m` that the proof
actually uses (`ψ` maps the domain `m`-to-1 onto a set `G` of size `s`),
rather than with subgroup machinery; concrete instances then discharge the
hypotheses by `native_decide` (see `Proxigap.Instances.F97`).

Proof (following page 47 of [ABF26], with signs adapted to the line
`f₁ + γ·f₂`):
* the bad line is `f₁(x) = (x^m)^r`, `f₂(x) = −(x^m)^{r−1}`;
* `(f₁, f₂)` is far from `C^{≡2}`: any codeword `h` has `deg h < k ≤ (r−1)m`,
  so `X^{(r−1)m} + h` is nonzero of degree `(r−1)m` and vanishes at no more
  than `(r−1)m` points of the domain;
* for `γ = Σ_{α ∈ S} α` with `S` an `r`-subset of `G`, the vanishing
  polynomial `V_S(Y) = ∏_{α ∈ S}(Y − α) = Y^r − γ·Y^{r−1} + w(Y)` with
  `deg w ≤ r − 2` gives the codeword `u(x) = −w(x^m)` (degree
  `≤ (r−2)m < k`), and `f₁ + γ·f₂` agrees with `u` on all of `ψ^{-1}(S)`,
  which has `r·m` of the `m·s` points — distance `≤ 1 − r/s`.
-/
import Proxigap.Agreement

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### Vanishing-polynomial toolkit

Facts about `V_S(X) = ∏_{α ∈ S} (X − α)` shared by the CA and list-decoding
lower bounds. -/

omit [Fintype F] [DecidableEq F] in
theorem vanishing_monic (S : Finset F) : (∏ α ∈ S, (X - C α)).Monic :=
  monic_prod_of_monic _ _ fun α _ => monic_X_sub_C α

omit [Fintype F] [DecidableEq F] in
theorem vanishing_natDegree (S : Finset F) :
    (∏ α ∈ S, (X - C α)).natDegree = S.card := by
  rw [natDegree_prod _ _ fun α _ => X_sub_C_ne_zero α]
  simp

omit [Fintype F] [DecidableEq F] in
theorem vanishing_coeff_card (S : Finset F) :
    (∏ α ∈ S, (X - C α)).coeff S.card = 1 := by
  have h := (vanishing_monic S).coeff_natDegree
  rwa [vanishing_natDegree] at h

omit [Fintype F] [DecidableEq F] in
theorem vanishing_coeff_pred (S : Finset F) (hS : 1 ≤ S.card) :
    (∏ α ∈ S, (X - C α)).coeff (S.card - 1) = -(S.sum id) := by
  have h1 : (∏ α ∈ S, (X - C α)).nextCoeff = -(∑ α ∈ S, α) := by
    simpa using prod_X_sub_C_nextCoeff (s := S) id
  have h2 := nextCoeff_of_natDegree_pos (p := ∏ α ∈ S, (X - C α))
    (by rw [vanishing_natDegree]; omega)
  rw [vanishing_natDegree] at h2
  rw [← h2, h1]
  rfl

omit [Fintype F] [DecidableEq F] in
theorem vanishing_eval_eq_zero_iff (S : Finset F) (y : F) :
    (∏ α ∈ S, (X - C α)).eval y = 0 ↔ y ∈ S := by
  rw [eval_prod, Finset.prod_eq_zero_iff]
  simp [sub_eq_zero]

omit [Fintype F] [DecidableEq F] in
/-- Chopping the leading term `X^{|S|}` leaves degree `≤ |S| − 1`. -/
theorem vanishing_sub_head1_natDegree_le (S : Finset F) :
    ((∏ α ∈ S, (X - C α)) - X ^ S.card).natDegree ≤ S.card - 1 := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  simp only [coeff_sub, coeff_X_pow]
  rcases Nat.lt_or_ge N S.card with h | h
  · exact ((by omega : False)).elim
  · rcases Nat.eq_or_lt_of_le h with heq | hlt
    · rw [← heq, if_pos rfl, vanishing_coeff_card]
      ring
    · rw [if_neg (by omega),
        coeff_eq_zero_of_natDegree_lt (by rw [vanishing_natDegree]; exact hlt)]
      ring

omit [Fintype F] [DecidableEq F] in
/-- Chopping the two leading terms `X^{|S|} − (Σ S)·X^{|S|−1}` leaves degree
`≤ |S| − 2`. -/
theorem vanishing_sub_head2_natDegree_le (S : Finset F) (hS2 : 2 ≤ S.card) :
    ((∏ α ∈ S, (X - C α))
      - (X ^ S.card - C (S.sum id) * X ^ (S.card - 1))).natDegree
      ≤ S.card - 2 := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  simp only [coeff_sub, coeff_C_mul, coeff_X_pow]
  rcases Nat.lt_or_ge N S.card with h | h
  · have hNeq : N = S.card - 1 := by omega
    subst hNeq
    rw [if_neg (by omega), if_pos rfl, vanishing_coeff_pred S (by omega)]
    ring
  · rcases Nat.eq_or_lt_of_le h with heq | hlt
    · rw [← heq, if_pos rfl, if_neg (by omega), vanishing_coeff_card]
      ring
    · rw [if_neg (by omega), if_neg (by omega),
        coeff_eq_zero_of_natDegree_lt (by rw [vanishing_natDegree]; exact hlt)]
      ring

omit [Field F] [Fintype F] [DecidableEq F] in
/-- Filtering the ambient `Finset` or its coercion to a subtype gives the
same count. -/
theorem subtype_filter_card (L : Finset F) (P : F → Prop) [DecidablePred P] :
    (univ.filter fun x : ↥L => P (x : F)).card = (L.filter P).card := by
  apply Finset.card_bij (fun (x : ↥L) _ => (x : F))
  · intro x hx
    exact Finset.mem_filter.mpr ⟨x.2, (Finset.mem_filter.mp hx).2⟩
  · intro x _ y _ hxy
    exact Subtype.ext hxy
  · intro y hy
    obtain ⟨hyL, hyP⟩ := Finset.mem_filter.mp hy
    exact ⟨⟨y, hyL⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hyP⟩, rfl⟩

omit [Fintype F] in
/-- The preimage of `S ⊆ G` under the `m`-to-1 map `ψ(x) = x^m` has exactly
`|S|·m` points of the domain. -/
theorem psi_preimage_card (L G : Finset F) (m : ℕ) (S : Finset F)
    (hSG : S ⊆ G)
    (hfib : ∀ g ∈ G, (L.filter fun x => x ^ m = g).card = m) :
    (univ.filter fun x : ↥L => ((x : F)) ^ m ∈ S).card = S.card * m := by
  classical
  rw [subtype_filter_card L fun y => y ^ m ∈ S]
  have hsplit : L.filter (fun y => y ^ m ∈ S)
      = S.biUnion fun g => L.filter fun y => y ^ m = g := by
    ext y
    simp only [Finset.mem_filter, Finset.mem_biUnion]
    constructor
    · rintro ⟨hy, hyS⟩
      exact ⟨y ^ m, hyS, hy, rfl⟩
    · rintro ⟨g, hg, hyL, hyg⟩
      exact ⟨hyL, hyg ▸ hg⟩
  have hdisj : ∀ g₁ ∈ S, ∀ g₂ ∈ S, g₁ ≠ g₂ →
      Disjoint (L.filter fun y => y ^ m = g₁)
        (L.filter fun y => y ^ m = g₂) := by
    intro g₁ _ g₂ _ hne
    rw [Finset.disjoint_left]
    intro y hy₁ hy₂
    exact hne (((Finset.mem_filter.mp hy₁).2).symm.trans
      ((Finset.mem_filter.mp hy₂).2))
  rw [hsplit, Finset.card_biUnion hdisj]
  calc ∑ g ∈ S, (L.filter fun y => y ^ m = g).card
      = ∑ _g ∈ S, m := Finset.sum_congr rfl fun g hg => hfib g (hSG hg)
    _ = S.card * m := by rw [Finset.sum_const, smul_eq_mul]

/-- Lemma C.1 of [ABF26]: with `L` a smooth domain of size `n = m·s` mapped
`m`-to-1 by `x ↦ x^m` onto `G` of size `s`, any family `Fam` of `r`-subsets
of `G` yields `ε_ca(C, 1 − r/s) ≥ |Λ_Fam| / |F|` for `C = RS[F, L, k]`
whenever `(r−2)·m < k ≤ (r−1)·m`, where `Λ_Fam` is the set of subset sums
`{Σ_{α ∈ S} α : S ∈ Fam}`. -/
theorem kkh_ca_lower_bound
    (L G : Finset F) (m s r k : ℕ)
    (hm : 0 < m) (hs : 0 < s) (hr2 : 2 ≤ r) (_hrs : r ≤ s)
    (hn : L.card = m * s) (_hG : G.card = s)
    (hfib : ∀ g ∈ G, (L.filter fun x => x ^ m = g).card = m)
    (Fam : Finset (Finset F))
    (hFam : ∀ S ∈ Fam, S ⊆ G ∧ S.card = r)
    (hk₁ : (r - 2) * m < k) (hk₂ : k ≤ (r - 1) * m) :
    CAErrorGE (RSCode F L k) (1 - (r : ℚ) / s) (1 - (r : ℚ) / s)
      (((Fam.image fun S => S.sum id).card : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  have hcardL : Fintype.card ↥L = m * s := by rw [Fintype.card_coe, hn]
  have hcardL_pos : 0 < Fintype.card ↥L := by rw [hcardL]; exact Nat.mul_pos hm hs
  have hm' : (0 : ℚ) < (m : ℚ) := by exact_mod_cast hm
  have hs' : (0 : ℚ) < (s : ℚ) := by exact_mod_cast hs
  have hk₂' : k ≤ m * (r - 1) := by rw [mul_comm]; exact hk₂
  -- the bad line
  set f₁ : ↥L → F := fun x => ((x : F) ^ m) ^ r with hf₁
  set f₂ : ↥L → F := fun x => -(((x : F) ^ m) ^ (r - 1)) with hf₂
  -- ============ the pair (f₁, f₂) is far from C^{≡2} ============
  have hfar : ¬ PairCloseTo (RSCode F L k) (1 - (r : ℚ) / s) f₁ f₂ := by
    rintro ⟨c₁, hc₁, c₂, hc₂, hd⟩
    have hd₂ : relDist f₂ c₂ ≤ 1 - (r : ℚ) / s :=
      (relDist_snd_le_pair f₁ f₂ c₁ c₂).trans hd
    obtain ⟨p, hpdeg, hpev⟩ := hc₂
    have hpm : p.degree < ((m * (r - 1) : ℕ) : WithBot ℕ) :=
      lt_of_lt_of_le hpdeg (by exact_mod_cast hk₂')
    -- the disagreement locus is controlled by a nonzero polynomial
    set qp : Polynomial F := X ^ (m * (r - 1)) + p with hqp
    have hcoeff : qp.coeff (m * (r - 1)) = 1 := by
      rw [hqp, coeff_add, coeff_X_pow, if_pos rfl,
        coeff_eq_zero_of_degree_lt hpm, add_zero]
    have hq0 : qp ≠ 0 := fun h0 => by simp [h0] at hcoeff
    have hqdeg : qp.natDegree ≤ m * (r - 1) := by
      rw [hqp]
      refine le_trans (natDegree_add_le _ _) ?_
      rw [natDegree_X_pow]
      exact max_le le_rfl (natDegree_le_iff_degree_le.mpr hpm.le)
    have hroot : ∀ x : ↥L, f₂ x = c₂ x → qp.eval (x : F) = 0 := by
      intro x hx
      have hc := hpev x
      simp only [hf₂] at hx
      have heval : qp.eval (x : F) = (x : F) ^ (m * (r - 1)) + p.eval (x : F) := by
        rw [hqp]; simp
      rw [heval, pow_mul, ← hc, ← hx]
      ring
    have hagree_le : (univ.filter fun x : ↥L => f₂ x = c₂ x).card ≤ m * (r - 1) := by
      refine le_trans
        (Finset.card_le_card_of_injOn (fun x => (x : F))
          (fun x hx => Multiset.mem_toFinset.mpr (mem_roots'.mpr
            ⟨hq0, hroot x (Finset.mem_filter.mp hx).2⟩))
          (fun x _ y _ hxy => Subtype.ext hxy))
        (le_trans (Multiset.toFinset_card_le _) (le_trans (card_roots' qp) hqdeg))
    have hge := le_relDist_of_agree_le hcardL_pos hagree_le
    rw [hcardL] at hge
    -- rational arithmetic: 1 − r/s < 1 − (r−1)/s = 1 − m(r−1)/(ms)
    have hr1 : ((r - 1 : ℕ) : ℚ) = (r : ℚ) - 1 := by
      push_cast [Nat.cast_sub (by omega : 1 ≤ r)]; ring
    have harith2 : (1 : ℚ) - (r : ℚ) / (s : ℚ)
        < 1 - ((m * (r - 1) : ℕ) : ℚ) / ((m * s : ℕ) : ℚ) := by
      push_cast [hr1]
      have key : (m : ℚ) * ((r : ℚ) - 1) / ((m : ℚ) * (s : ℚ))
          = ((r : ℚ) - 1) / (s : ℚ) := by
        field_simp
      rw [key]
      have hstep : (r : ℚ) / (s : ℚ) - ((r : ℚ) - 1) / (s : ℚ) = 1 / (s : ℚ) := by
        ring
      have h1s : (0 : ℚ) < 1 / (s : ℚ) := by positivity
      linarith
    linarith
  -- ============ each subset sum is a close challenge ============
  have hclose : ∀ γ ∈ Fam.image fun S => S.sum id,
      CloseTo (RSCode F L k) (1 - (r : ℚ) / s) (f₁ + γ • f₂) := by
    intro γ hγ
    obtain ⟨S, hSFam, rfl⟩ := Finset.mem_image.mp hγ
    obtain ⟨hSG, hScard⟩ := hFam S hSFam
    -- the vanishing polynomial of S and its low-degree tail
    set V : Polynomial F := ∏ α ∈ S, (X - C α) with hV
    have hVmonic : V.Monic := monic_prod_of_monic _ _ fun α _ => monic_X_sub_C α
    have hVdeg : V.natDegree = r := by
      rw [hV, natDegree_prod _ _ fun α _ => X_sub_C_ne_zero α]
      simp [hScard]
    have hVnext : V.coeff (r - 1) = -(S.sum id) := by
      have h1 : V.nextCoeff = -(∑ α ∈ S, α) := by
        rw [hV]
        simpa using prod_X_sub_C_nextCoeff (s := S) id
      have h2 : V.nextCoeff = V.coeff (V.natDegree - 1) :=
        nextCoeff_of_natDegree_pos (by rw [hVdeg]; omega)
      rw [hVdeg] at h2
      rw [← h2, h1]
      rfl
    have hVr : V.coeff r = 1 := by
      rw [← hVdeg]; exact hVmonic.coeff_natDegree
    set w : Polynomial F := V - X ^ r + C (S.sum id) * X ^ (r - 1) with hw
    have hwdeg : w.natDegree ≤ r - 2 := by
      rw [natDegree_le_iff_coeff_eq_zero]
      intro N hN
      rw [hw]
      simp only [coeff_add, coeff_sub, coeff_C_mul, coeff_X_pow]
      rcases Nat.lt_or_ge N r with hNr | hNr
      · have hNeq : N = r - 1 := by omega
        subst hNeq
        rw [if_neg (by omega), if_pos rfl, hVnext]
        ring
      · rcases Nat.eq_or_lt_of_le hNr with hNeq | hNr'
        · subst hNeq
          rw [if_pos rfl, if_neg (by omega), hVr]
          ring
        · rw [if_neg (by omega), if_neg (by omega),
            coeff_eq_zero_of_natDegree_lt (by rw [hVdeg]; exact hNr')]
          ring
    -- the explaining codeword u(x) = −w(x^m)
    set u : Polynomial F := -(w.comp (X ^ m)) with hu
    have hudeg : u.degree < (k : WithBot ℕ) := by
      have h1 : (w.comp (X ^ m)).natDegree ≤ (r - 2) * m :=
        le_trans natDegree_comp_le
          (by rw [natDegree_X_pow]; exact Nat.mul_le_mul_right _ hwdeg)
      have h2 : u.natDegree ≤ (r - 2) * m := by rw [hu, natDegree_neg]; exact h1
      calc u.degree ≤ (u.natDegree : WithBot ℕ) := degree_le_natDegree
        _ < (k : WithBot ℕ) := by exact_mod_cast lt_of_le_of_lt h2 hk₁
    -- the key evaluation identity on ψ^{-1}(S)
    have hkey : ∀ x : ↥L, ((x : F)) ^ m ∈ S →
        (f₁ + (S.sum id) • f₂) x = u.eval (x : F) := by
      intro x hx
      have hVeval : V.eval ((x : F) ^ m) = 0 := by
        rw [hV, eval_prod]
        exact Finset.prod_eq_zero hx (by simp)
      have hVid : V = X ^ r - C (S.sum id) * X ^ (r - 1) + w := by
        rw [hw]; ring
      have hev := congrArg (Polynomial.eval ((x : F) ^ m)) hVid
      rw [hVeval] at hev
      simp only [eval_add, eval_sub, eval_mul, eval_pow, eval_X, eval_C] at hev
      have hueval : u.eval (x : F) = -(w.eval ((x : F) ^ m)) := by
        rw [hu, eval_neg, eval_comp, eval_pow, eval_X]
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, hf₁, hf₂, hueval]
      linear_combination -hev
    -- the agreement set ψ^{-1}(S) has r·m points
    have hfilter_card :
        (univ.filter fun x : ↥L => ((x : F)) ^ m ∈ S).card = r * m := by
      rw [subtype_filter_card L fun y => y ^ m ∈ S]
      have hsplit : L.filter (fun y => y ^ m ∈ S)
          = S.biUnion fun g => L.filter fun y => y ^ m = g := by
        ext y
        simp only [Finset.mem_filter, Finset.mem_biUnion]
        constructor
        · rintro ⟨hy, hyS⟩
          exact ⟨y ^ m, hyS, hy, rfl⟩
        · rintro ⟨g, hg, hyL, hyg⟩
          exact ⟨hyL, hyg ▸ hg⟩
      have hdisj : ∀ g₁ ∈ S, ∀ g₂ ∈ S, g₁ ≠ g₂ →
          Disjoint (L.filter fun y => y ^ m = g₁)
            (L.filter fun y => y ^ m = g₂) := by
        intro g₁ _ g₂ _ hne
        rw [Finset.disjoint_left]
        intro y hy₁ hy₂
        exact hne (((Finset.mem_filter.mp hy₁).2).symm.trans
          ((Finset.mem_filter.mp hy₂).2))
      rw [hsplit, Finset.card_biUnion hdisj]
      calc ∑ g ∈ S, (L.filter fun y => y ^ m = g).card
          = ∑ _g ∈ S, m := Finset.sum_congr rfl fun g hg => hfib g (hSG hg)
        _ = r * m := by rw [Finset.sum_const, hScard, smul_eq_mul]
    have hsubfilter : (univ.filter fun x : ↥L => ((x : F)) ^ m ∈ S)
        ⊆ univ.filter fun x : ↥L => (f₁ + (S.sum id) • f₂) x = u.eval (x : F) :=
      fun x hx => Finset.mem_filter.mpr
        ⟨Finset.mem_univ _, hkey x (Finset.mem_filter.mp hx).2⟩
    have hagree_ge : r * m ≤ (univ.filter fun x : ↥L =>
        (f₁ + (S.sum id) • f₂) x = u.eval (x : F)).card :=
      hfilter_card ▸ Finset.card_le_card hsubfilter
    have hle := relDist_le_of_agree hagree_ge
    rw [hcardL] at hle
    have harith : (1 : ℚ) - ((r * m : ℕ) : ℚ) / ((m * s : ℕ) : ℚ)
        = 1 - (r : ℚ) / (s : ℚ) := by
      push_cast
      congr 1
      field_simp
    rw [harith] at hle
    exact ⟨fun x : ↥L => u.eval (x : F), ⟨u, hudeg, fun x => rfl⟩, hle⟩
  exact ⟨f₁, f₂, le_caBadFrac _ _ _ f₁ f₂ _ hclose hfar⟩

/-! ### List-decoding lower bounds (Lemma C.5 / Corollaries C.6–C.7)

The engine below is Lemma C.5 of [ABF26] in a head-polynomial formulation:
if all vanishing polynomials `V_S` of the family share a common *head*
`h(Y)` up to tails of degree `≤ d`, then `f(x) = h(x^m)` has a codeword
`u_S(x) = (h − V_S)(x^m)` at distance exactly `1 − r/s` for every
`S ∈ Fam`, provided `d·m < k`.

Distinctness of the `u_S` is purely combinatorial here (simpler than in the
paper): the agreement set of `u_S` with `f` is *exactly* `ψ^{-1}(S)`, so
`S` is recoverable from `u_S` by sampling one fiber point per subgroup
element. -/

theorem kkh_list_lower_bound_of_head
    (L G : Finset F) (m s r k d : ℕ)
    (hm : 0 < m) (hs : 0 < s)
    (hn : L.card = m * s) (_hG : G.card = s)
    (hfib : ∀ g ∈ G, (L.filter fun x => x ^ m = g).card = m)
    (Fam : Finset (Finset F))
    (hFam : ∀ S ∈ Fam, S ⊆ G ∧ S.card = r)
    (head : Polynomial F)
    (htail : ∀ S ∈ Fam, ((∏ α ∈ S, (X - C α)) - head).natDegree ≤ d)
    (hdk : d * m < k) :
    ∃ f : ↥L → F, Fam.card ≤ listSize (RSCode F L k) (1 - (r : ℚ) / s) f := by
  classical
  have hcardL : Fintype.card ↥L = m * s := by rw [Fintype.card_coe, hn]
  set f : ↥L → F := fun x => head.eval ((x : F) ^ m) with hf
  refine ⟨f, ?_⟩
  set Ψ : Finset F → (↥L → F) :=
    fun S => fun x => (head - ∏ α ∈ S, (X - C α)).eval ((x : F) ^ m) with hΨ
  -- the agreement set of `Ψ S` with `f` is exactly `ψ^{-1}(S)`
  have hiff : ∀ (S : Finset F) (x : ↥L),
      f x = Ψ S x ↔ ((x : F)) ^ m ∈ S := by
    intro S x
    rw [hf, hΨ]
    simp only [eval_sub]
    rw [← vanishing_eval_eq_zero_iff S ((x : F) ^ m)]
    constructor
    · intro he
      linear_combination he
    · intro h0
      rw [h0, sub_zero]
  -- each `Ψ S` is a codeword
  have hmem : ∀ S ∈ Fam, Ψ S ∈ RSCode F L k := by
    intro S hS
    have hd1 : (head - ∏ α ∈ S, (X - C α)).natDegree ≤ d := by
      rw [show head - ∏ α ∈ S, (X - C α)
          = -((∏ α ∈ S, (X - C α)) - head) by ring, natDegree_neg]
      exact htail S hS
    have hdeg : ((head - ∏ α ∈ S, (X - C α)).comp (X ^ m)).degree
        < (k : WithBot ℕ) := by
      have h1 : ((head - ∏ α ∈ S, (X - C α)).comp (X ^ m)).natDegree ≤ d * m :=
        le_trans natDegree_comp_le
          (by rw [natDegree_X_pow]; exact Nat.mul_le_mul_right _ hd1)
      calc ((head - ∏ α ∈ S, (X - C α)).comp (X ^ m)).degree
          ≤ (((head - ∏ α ∈ S, (X - C α)).comp (X ^ m)).natDegree : WithBot ℕ) :=
            degree_le_natDegree
        _ < (k : WithBot ℕ) := by exact_mod_cast lt_of_le_of_lt h1 hdk
    exact ⟨(head - ∏ α ∈ S, (X - C α)).comp (X ^ m), hdeg,
      fun x => by simp [hΨ, eval_comp]⟩
  -- each `Ψ S` is `(1 − r/s)`-close to `f`
  have hclose : ∀ S ∈ Fam, relDist f (Ψ S) ≤ 1 - (r : ℚ) / s := by
    intro S hS
    obtain ⟨hSG, hScard⟩ := hFam S hS
    have hcount : (univ.filter fun x : ↥L => ((x : F)) ^ m ∈ S).card = r * m := by
      rw [psi_preimage_card L G m S hSG hfib, hScard]
    have hsub : (univ.filter fun x : ↥L => ((x : F)) ^ m ∈ S)
        ⊆ univ.filter fun x : ↥L => f x = Ψ S x :=
      fun x hx => Finset.mem_filter.mpr
        ⟨Finset.mem_univ _, (hiff S x).mpr (Finset.mem_filter.mp hx).2⟩
    have hagree : r * m ≤ (univ.filter fun x : ↥L => f x = Ψ S x).card :=
      hcount ▸ Finset.card_le_card hsub
    have hle := relDist_le_of_agree hagree
    rw [hcardL] at hle
    have harith : (1 : ℚ) - ((r * m : ℕ) : ℚ) / ((m * s : ℕ) : ℚ)
        = 1 - (r : ℚ) / (s : ℚ) := by
      have hm' : ((m : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
      have hs' : ((s : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hs.ne'
      push_cast
      congr 1
      field_simp
    rw [harith] at hle
    exact hle
  -- `S` is recoverable from `Ψ S`, so `Ψ` is injective on the family
  have hinj : Set.InjOn Ψ ↑Fam := by
    have key : ∀ A B : Finset F, A ⊆ G → B ⊆ G → Ψ A = Ψ B → A ⊆ B := by
      intro A B hAG hBG hAB g hgA
      have hfibg : 0 < (L.filter fun x => x ^ m = g).card := by
        rw [hfib g (hAG hgA)]
        exact hm
      obtain ⟨x, hx⟩ := Finset.card_pos.mp hfibg
      obtain ⟨hxL, hxg⟩ := Finset.mem_filter.mp hx
      have h1 : f ⟨x, hxL⟩ = Ψ A ⟨x, hxL⟩ :=
        (hiff A _).mpr (by rw [show ((⟨x, hxL⟩ : ↥L) : F) = x from rfl, hxg]; exact hgA)
      have h2 : f ⟨x, hxL⟩ = Ψ B ⟨x, hxL⟩ := by rw [h1, hAB]
      have h3 := (hiff B _).mp h2
      rwa [show ((⟨x, hxL⟩ : ↥L) : F) = x from rfl, hxg] at h3
    intro S hS S' hS' hEq
    obtain ⟨hSG, -⟩ := hFam S (Finset.mem_coe.mp hS)
    obtain ⟨hS'G, -⟩ := hFam S' (Finset.mem_coe.mp hS')
    exact Finset.Subset.antisymm (key S S' hSG hS'G hEq) (key S' S hS'G hSG hEq.symm)
  -- count
  have hsubset : (↑(Fam.image Ψ) : Set (↥L → F))
      ⊆ {c ∈ RSCode F L k | relDist f c ≤ 1 - (r : ℚ) / s} := by
    intro c hc
    obtain ⟨S, hS, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact ⟨hmem S hS, hclose S hS⟩
  calc Fam.card = (Fam.image Ψ).card := (Finset.card_image_of_injOn hinj).symm
    _ = (↑(Fam.image Ψ) : Set (↥L → F)).ncard := (Set.ncard_coe_finset _).symm
    _ ≤ listSize (RSCode F L k) (1 - (r : ℚ) / s) f :=
        Set.ncard_le_ncard hsubset (Set.toFinite _)

/-- Corollary C.6 of [ABF26]: with `Fam` = all `r`-subsets of `G` (vacuously
a `(G, r, 0)`-useful family, head `X^r`), a single word has at least
`(s choose r)` codewords at distance `1 − r/s`, provided `(r−1)·m < k`. -/
theorem kkh_list_lower_bound
    (L G : Finset F) (m s r k : ℕ)
    (hm : 0 < m) (hs : 0 < s)
    (hn : L.card = m * s) (hG : G.card = s)
    (hfib : ∀ g ∈ G, (L.filter fun x => x ^ m = g).card = m)
    (hk₁ : (r - 1) * m < k) :
    ∃ f : ↥L → F, Nat.choose s r ≤ listSize (RSCode F L k) (1 - (r : ℚ) / s) f := by
  classical
  obtain ⟨f, hf⟩ := kkh_list_lower_bound_of_head L G m s r k (r - 1) hm hs hn hG hfib
    (G.powersetCard r) (fun S hS => Finset.mem_powersetCard.mp hS) (X ^ r)
    (fun S hS => by
      obtain ⟨-, hScard⟩ := Finset.mem_powersetCard.mp hS
      have h := vanishing_sub_head1_natDegree_le S
      rwa [hScard] at h)
    hk₁
  refine ⟨f, ?_⟩
  rwa [Finset.card_powersetCard, hG] at hf

/-- The `(G, r, 1)`-useful case of Lemma C.5 of [ABF26]: a family of
`r`-subsets with a *common sum* `λ` (head `X^r − λ·X^{r−1}`) gives a list
lower bound already for `(r−2)·m < k`.  Corollary C.7's antipodal families
are the special case `λ = 0`. -/
theorem kkh_list_lower_bound_common_sum
    (L G : Finset F) (m s r k : ℕ) (lam : F)
    (hm : 0 < m) (hs : 0 < s) (hr2 : 2 ≤ r)
    (hn : L.card = m * s) (hG : G.card = s)
    (hfib : ∀ g ∈ G, (L.filter fun x => x ^ m = g).card = m)
    (Fam : Finset (Finset F))
    (hFam : ∀ S ∈ Fam, S ⊆ G ∧ S.card = r)
    (hsum : ∀ S ∈ Fam, S.sum id = lam)
    (hk₁ : (r - 2) * m < k) :
    ∃ f : ↥L → F, Fam.card ≤ listSize (RSCode F L k) (1 - (r : ℚ) / s) f := by
  classical
  exact kkh_list_lower_bound_of_head L G m s r k (r - 2) hm hs hn hG hfib Fam hFam
    (X ^ r - C lam * X ^ (r - 1))
    (fun S hS => by
      obtain ⟨-, hScard⟩ := hFam S hS
      have h := vanishing_sub_head2_natDegree_le S (by omega)
      rwa [hScard, hsum S hS] at h)
    hk₁

/-- Corollary C.7 of [ABF26] (even case), proved.

Over a field of odd characteristic, suppose the size-`s` set `G` is a
disjoint union `P ⊔ (−P)` of a transversal `P` and its negation (this is
exactly the antipodal-pair structure of a power-of-two multiplicative
subgroup: `−1` lies in it, and the "first half" `P = {h^0, …, h^{s/2−1}}`
of the cyclic subgroup is a transversal of `x ↦ −x`).  Then the `(|P|
choose r/2)` unions of `r/2` antipodal pairs are `r`-subsets of `G` with
common sum `0`, so `kkh_list_lower_bound_common_sum` gives a word with that
many codewords at distance `1 − r/s`, already for `(r−2)·m < k`.

The sum is `0` for a purely structural reason: a negation-closed set `S`
satisfies `Σ S = Σ (−S) = −Σ S`, hence `2·Σ S = 0`, hence `Σ S = 0`.  The
count is combinatorial: `S` is recovered from `T` as `S ∩ P`.  Since
`|G| = 2|P|`, `|P| = s/2`. -/
theorem kkh_list_lower_bound_antipodal
    (L G P : Finset F) (m s r k : ℕ)
    (hm : 0 < m) (hs : 0 < s) (hr2 : 2 ≤ r) (hreven : r % 2 = 0)
    (hn : L.card = m * s) (hG : G.card = s)
    (hfib : ∀ g ∈ G, (L.filter fun x => x ^ m = g).card = m)
    (hPdisj : Disjoint P (P.image fun x => -x))
    (hPG : P ∪ P.image (fun x => -x) = G)
    (hk₁ : (r - 2) * m < k) :
    ∃ f : ↥L → F,
      Nat.choose (s / 2) (r / 2) ≤ listSize (RSCode F L k) (1 - (r : ℚ) / s) f := by
  classical
  have hneg_inj : Function.Injective (fun x : F => -x) := neg_injective
  -- |P| = s/2
  have hPcard : P.card = s / 2 := by
    have himg : (P.image fun x => -x).card = P.card :=
      Finset.card_image_of_injective _ hneg_inj
    have : P.card + P.card = s := by
      have := Finset.card_union_of_disjoint hPdisj
      rw [hPG, hG, himg] at this
      omega
    omega
  -- the doubling map T ↦ T ∪ (−T)
  set dbl : Finset F → Finset F := fun T => T ∪ T.image (fun x => -x) with hdbl
  set Fam : Finset (Finset F) := (P.powersetCard (r / 2)).image dbl with hFamdef
  -- each member is an r-subset of G with sum 0
  have hmem : ∀ S ∈ Fam, S ⊆ G ∧ S.card = r := by
    intro S hS
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hS
    obtain ⟨hTP, hTcard⟩ := Finset.mem_powersetCard.mp hT
    have hTdisj : Disjoint T (T.image fun x => -x) :=
      Finset.disjoint_of_subset_left hTP
        (Finset.disjoint_of_subset_right (Finset.image_subset_image hTP) hPdisj)
    refine ⟨?_, ?_⟩
    · rw [hdbl, ← hPG]
      exact Finset.union_subset_union hTP (Finset.image_subset_image hTP)
    · rw [hdbl, Finset.card_union_of_disjoint hTdisj,
        Finset.card_image_of_injective _ hneg_inj, hTcard]
      omega
  have hsum : ∀ S ∈ Fam, S.sum id = 0 := by
    intro S hS
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hS
    obtain ⟨hTP, -⟩ := Finset.mem_powersetCard.mp hT
    have hTdisj : Disjoint T (T.image fun x => -x) :=
      Finset.disjoint_of_subset_left hTP
        (Finset.disjoint_of_subset_right (Finset.image_subset_image hTP) hPdisj)
    rw [hdbl, Finset.sum_union hTdisj,
      Finset.sum_image fun x _ y _ h => hneg_inj h, ← Finset.sum_add_distrib]
    simp
  -- the doubling map is injective on subsets of P (recover T = S ∩ P)
  have hinj : Set.InjOn dbl ↑(P.powersetCard (r / 2)) := by
    intro T hT T' hT' hEq
    obtain ⟨hTP, -⟩ := Finset.mem_powersetCard.mp (Finset.mem_coe.mp hT)
    obtain ⟨hT'P, -⟩ := Finset.mem_powersetCard.mp (Finset.mem_coe.mp hT')
    have recover : ∀ U : Finset F, U ⊆ P → dbl U ∩ P = U := by
      intro U hUP
      rw [hdbl, Finset.union_inter_distrib_right,
        Finset.inter_eq_left.mpr hUP]
      have : (U.image fun x => -x) ∩ P = ∅ := by
        rw [← Finset.disjoint_iff_inter_eq_empty]
        exact Finset.disjoint_of_subset_left
          (Finset.image_subset_image hUP) hPdisj.symm
      rw [this, Finset.union_empty]
    rw [← recover T hTP, ← recover T' hT'P, hEq]
  have hFamcard : Fam.card = Nat.choose (s / 2) (r / 2) := by
    rw [hFamdef, Finset.card_image_of_injOn hinj, Finset.card_powersetCard, hPcard]
  -- feed the common-sum engine (λ = 0)
  obtain ⟨f, hf⟩ := kkh_list_lower_bound_common_sum L G m s r k 0
    hm hs hr2 hn hG hfib Fam hmem hsum hk₁
  exact ⟨f, hFamcard ▸ hf⟩

end Proxigap
