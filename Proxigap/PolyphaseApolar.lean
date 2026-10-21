/-
Proxigap: the polyphase–apolar lemma for pull-back lines and the charge-row bound (round note §204–§205),
in the Hankel form of `Proxigap.Apolar` (`win p s` = the window of `p` on the syndrome sequence `s`).

Setting, any field `F`, any `M ≥ 1`.  A line pulled back along `x ↦ x^M` has upstairs syndromes that are the
downstairs ones *upsampled*: `(up M d)_j = d_{(j+1)/M − 1}` if `M ∣ j + 1`, else `0` (the engine convention
`s_j = Σ_x f(x) x^{j+1}`; for RS weights on `μ_n` this is the GRS syndrome of `Proxigap.Apolar`).  The
polyphase components of `σ` are `A_r(Y) = Σ_i [X^{Mi+r}]σ · Y^i`, so `σ = Σ_{r<M} X^r A_r(X^M)`.

* `polyphase_decomp`, `polyphase_unique` — the polyphase decomposition and its uniqueness;
* `win_expand_up` — `p(X^M)` acting upstairs is `p` acting downstairs: `win (expand M p) ∘ up = up ∘ win p`;
* `win_up` — **row `j = M l + m` of the upstairs window sees exactly one component**:
  `win σ (up M d) (M l + m) = win A_{M−1−m} d l`;
* `window_up_zero_iff` — the upstairs margin-`Ma` window of `σ` vanishes iff every component lies in the
  kernel of the downstairs margin-`a` catalecticant;
* `polyphase_apolar` — **the polyphase–apolar lemma**: the upstairs pencil has a bad challenge at margin
  `Ma` iff some `γ` puts every component `A_r` in `ker Cat_a(F_U + γ F_W)` (one ruling), not all in
  `ker Cat_a(F_W)`; `grs_badAt_iff_polyphase` reads it for a GRS code whose syndromes are upsampled;
* `polyphase_expand_mul`, `win_polyphase_fibre` — the fibre form: for `σ_T = σ_G(X^M)·P_H`, the components are
  `σ_G·A_{H,r}`, and the condition is apolarity of the `A_{H,r}` to the contracted pencil `win σ_G (F_γ)`;
  `polyphase_expand` — fibre unions: only `A_0 = σ_{T^M}` survives (the downstairs problem);
* the charge row (§205): `end_rows_unique`, `card_end_rows_le_one` — among rows `l < a ≤ K` of a Hankel
  system with `K + 1` columns, at most one has vanishing interior and both end entries nonzero;
  `win_row_ends` — such a row reads only the two end coefficients; `coeff_zero_locator`,
  `polyphase_zero_top` — for `A_{H,0}` these are `(−1)^{|H|} Π_{x∈H} x` and `1`, so the charge reads only
  the product of the points.

Standard axioms, no `sorry`.
-/
import Proxigap.ApolarWindow
import Mathlib.Algebra.Polynomial.Expand

namespace Proxigap.Apolar

open Finset Polynomial

variable {F : Type*} [Field F]

/-! ## Upsampling and polyphase components -/

/-- Upsampling by `M` (engine convention): `(up M d)_j = d_{(j+1)/M − 1}` if `M ∣ j + 1`, else `0`. -/
def up (M : ℕ) : Module.End F (ℕ → F) where
  toFun d j := if M ∣ j + 1 then d ((j + 1) / M - 1) else 0
  map_add' d e := by
    funext j
    simp only [Pi.add_apply]
    split_ifs <;> simp
  map_smul' c d := by
    funext j
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs <;> simp

theorem up_apply (M : ℕ) (d : ℕ → F) (j : ℕ) :
    up M d j = if M ∣ j + 1 then d ((j + 1) / M - 1) else 0 := rfl

/-- The `r`-th polyphase component `A_r(Y) = Σ_i [X^{Mi+r}]σ · Y^i`. -/
noncomputable def polyphase (M r : ℕ) (σ : F[X]) : F[X] :=
  ∑ i ∈ range (σ.natDegree + 1), C (σ.coeff (M * i + r)) * X ^ i

theorem coeff_polyphase {M : ℕ} (hM : 0 < M) (r : ℕ) (σ : F[X]) (i : ℕ) :
    (polyphase M r σ).coeff i = σ.coeff (M * i + r) := by
  rw [polyphase, finsetSum_coeff]
  simp only [coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero, sum_ite_eq, mem_range]
  split_ifs with hi
  · rfl
  · symm
    apply coeff_eq_zero_of_natDegree_lt
    have : i ≤ M * i := Nat.le_mul_of_pos_left i hM
    omega

/-- `M ∣ m + r + 1` with `m, r < M` forces `m + r + 1 = M`. -/
theorem eq_of_dvd_small {M m r : ℕ} (hm : m < M) (hr : r < M) (h : M ∣ m + r + 1) :
    m + r + 1 = M := by
  obtain ⟨q, hq⟩ := h
  have hq2 : q < 2 := by
    by_contra hc
    have : M * 2 ≤ M * q := Nat.mul_le_mul_left M (by omega)
    omega
  have hq0 : q ≠ 0 := by
    rintro rfl
    omega
  have : q = 1 := by omega
  subst this
  omega

/-- **Polyphase decomposition** `σ = Σ_{r<M} X^r A_r(X^M)`. -/
theorem polyphase_decomp {M : ℕ} (hM : 0 < M) (σ : F[X]) :
    σ = ∑ r ∈ range M, X ^ r * expand F M (polyphase M r σ) := by
  ext n
  rw [finsetSum_coeff]
  simp only [coeff_X_pow_mul', coeff_expand hM, coeff_polyphase hM]
  rw [sum_eq_single (n % M)]
  · rw [if_pos (Nat.mod_le n M), if_pos (Nat.dvd_sub_mod n), Nat.mul_div_cancel' (Nat.dvd_sub_mod n),
      Nat.sub_add_cancel (Nat.mod_le n M)]
  · intro r hr hne
    split_ifs with h1 h2
    · exfalso
      obtain ⟨q, hq⟩ := h2
      have hn : n = M * q + r := by rw [← hq]; exact (Nat.sub_add_cancel h1).symm
      apply hne
      rw [hn, Nat.mul_add_mod, Nat.mod_eq_of_lt (mem_range.mp hr)]
    · rfl
    · rfl
  · intro h
    exact absurd (mem_range.mpr (Nat.mod_lt n hM)) h

/-- **Uniqueness of the polyphase decomposition.** -/
theorem polyphase_unique {M : ℕ} (hM : 0 < M) {σ : F[X]} (B : ℕ → F[X])
    (hσ : σ = ∑ r ∈ range M, X ^ r * expand F M (B r)) {r : ℕ} (hr : r < M) :
    polyphase M r σ = B r := by
  ext i
  rw [coeff_polyphase hM, hσ, finsetSum_coeff]
  simp only [coeff_X_pow_mul', coeff_expand hM]
  rw [sum_eq_single r]
  · rw [if_pos (by omega), Nat.add_sub_cancel, if_pos (dvd_mul_right M i),
      Nat.mul_div_cancel_left i hM]
  · intro r' hr' hne
    split_ifs with h1 h2
    · exfalso
      obtain ⟨q, hq⟩ := h2
      have h3 : M * i + r = M * q + r' := by rw [← hq]; exact (Nat.sub_add_cancel h1).symm
      have := congrArg (· % M) h3
      simp only [Nat.mul_add_mod, Nat.mod_eq_of_lt hr, Nat.mod_eq_of_lt (mem_range.mp hr')] at this
      exact hne this.symm
    · rfl
    · rfl
  · intro h
    exact absurd (mem_range.mpr hr) h

/-- Fibre form: `A_r(σ_G(X^M)·P) = σ_G · A_r(P)`. -/
theorem polyphase_expand_mul {M : ℕ} (hM : 0 < M) (g P : F[X]) {r : ℕ} (hr : r < M) :
    polyphase M r (expand F M g * P) = g * polyphase M r P := by
  refine polyphase_unique hM (fun r => g * polyphase M r P) ?_ hr
  conv_lhs => rw [polyphase_decomp hM P]
  rw [mul_sum]
  refine sum_congr rfl fun r' _ => ?_
  rw [map_mul]
  ring

/-- Fibre unions: the components of `g(X^M)` are `g` and `0`. -/
theorem polyphase_expand {M : ℕ} (hM : 0 < M) (g : F[X]) {r : ℕ} (hr : r < M) :
    polyphase M r (expand F M g) = if r = 0 then g else 0 := by
  have h := polyphase_expand_mul hM g 1 hr
  rw [mul_one] at h
  rw [h]
  have h1 : polyphase M r (1 : F[X]) = if r = 0 then 1 else 0 := by
    ext i
    rw [coeff_polyphase hM, coeff_one]
    by_cases hr0 : r = 0
    · subst hr0
      simp [hM.ne', coeff_one]
    · rw [if_neg hr0, coeff_zero, if_neg (by omega)]
  rw [h1]
  split_ifs <;> simp

/-! ## The window upstairs -/

theorem up_mul_shiftL (M : ℕ) (hM : 0 < M) : up M * shiftL = (shiftL ^ M) * up (F := F) M := by
  ext d j
  rw [Module.End.mul_apply, Module.End.mul_apply, shiftL_pow_apply, up_apply, up_apply]
  simp only [shiftL, LinearMap.funLeft_apply]
  have hiff : M ∣ j + M + 1 ↔ M ∣ j + 1 := by
    rw [show j + M + 1 = j + 1 + M * 1 by ring]
    exact Nat.dvd_add_left (dvd_mul_right M 1)
  by_cases h : M ∣ j + 1
  · rw [if_pos h, if_pos (hiff.mpr h)]
    congr 1
    rw [show j + M + 1 = j + 1 + M * 1 by ring, Nat.add_mul_div_left _ _ hM]
    have : 0 < (j + 1) / M := Nat.div_pos (Nat.le_of_dvd (Nat.succ_pos j) h) hM
    generalize (j + 1) / M = q at this ⊢
    omega
  · rw [if_neg h, if_neg (fun h' => h (hiff.mp h'))]

theorem up_mul_shiftL_pow (M : ℕ) (hM : 0 < M) (i : ℕ) :
    up M * shiftL ^ i = (shiftL ^ M) ^ i * up (F := F) M := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [pow_succ, ← mul_assoc, ih, mul_assoc, up_mul_shiftL M hM, ← mul_assoc, ← pow_succ]

/-- `p(X^M)` acting upstairs is `p` acting downstairs. -/
theorem win_expand_up {M : ℕ} (hM : 0 < M) (p : F[X]) :
    win (expand F M p) * up M = up M * win p := by
  rw [win, win, expand_aeval, aeval_eq_sum_range, aeval_eq_sum_range, sum_mul, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [smul_mul_assoc, mul_smul_comm, up_mul_shiftL_pow M hM i]

/-- **Each upstairs window row sees exactly one polyphase component**:
`win σ (up M d) (M l + m) = win A_{M−1−m} d l` for `m < M`. -/
theorem win_up {M : ℕ} (hM : 0 < M) (σ : F[X]) (d : ℕ → F) (l : ℕ) {m : ℕ} (hm : m < M) :
    win σ (up M d) (M * l + m) = win (polyphase M (M - 1 - m) σ) d l := by
  have hterm : ∀ r ∈ range M,
      (aeval shiftL (X ^ r * expand F M (polyphase M r σ))) (up M d) (M * l + m) =
        up M (win (polyphase M r σ) d) (M * l + m + r) := by
    intro r _
    rw [map_mul, Module.End.mul_apply, ← Module.End.mul_apply (aeval shiftL (expand F M _))]
    change (aeval shiftL (X ^ r))
      ((win (expand F M (polyphase M r σ)) * up M : Module.End F (ℕ → F)) d) (M * l + m) = _
    rw [win_expand_up hM, Module.End.mul_apply, map_pow, aeval_X, shiftL_pow_apply]
  conv_lhs => rw [polyphase_decomp hM σ]
  rw [win, map_sum, LinearMap.sum_apply, Finset.sum_apply, sum_congr rfl hterm,
    sum_eq_single (M - 1 - m)]
  · have hidx : M * l + m + (M - 1 - m) + 1 = M * (l + 1) := by
      rw [Nat.mul_succ]
      generalize M * l = A
      omega
    rw [up_apply, hidx, if_pos (dvd_mul_right M _), Nat.mul_div_cancel_left _ hM, Nat.add_sub_cancel]
  · intro r hr hne
    rw [up_apply, if_neg]
    intro h
    apply hne
    have h' : M ∣ m + r + 1 := by
      rw [show M * l + m + r + 1 = M * l + (m + r + 1) by ring] at h
      exact (Nat.dvd_add_right (dvd_mul_right M l)).mp h
    have := eq_of_dvd_small hm (mem_range.mp hr) h'
    omega
  · intro h
    exact absurd (mem_range.mpr (by omega)) h

/-- The upstairs rows `j < M a` are the pairs `(l, m)`, `l < a`, `m < M`. -/
theorem forall_lt_mul_iff {M a : ℕ} (hM : 0 < M) (P : ℕ → Prop) :
    (∀ j < M * a, P j) ↔ ∀ l < a, ∀ m < M, P (M * l + m) := by
  constructor
  · intro h l hl m hm
    apply h
    have : M * l + M ≤ M * a := by
      rw [← Nat.mul_succ]
      exact Nat.mul_le_mul_left M hl
    omega
  · intro h j hj
    have hj' := Nat.div_add_mod j M
    rw [← hj']
    refine h (j / M) ?_ (j % M) (Nat.mod_lt j hM)
    exact Nat.div_lt_of_lt_mul hj

/-- `m ↦ M − 1 − m` is a bijection of `[0, M)`. -/
theorem forall_lt_rev_iff {M : ℕ} (P : ℕ → Prop) : (∀ m < M, P (M - 1 - m)) ↔ ∀ r < M, P r := by
  constructor
  · intro h r hr
    have := h (M - 1 - r) (by omega)
    rwa [show M - 1 - (M - 1 - r) = r by omega] at this
  · intro h m hm
    exact h _ (by omega)

/-- **The upstairs window vanishes iff every component is in the downstairs catalecticant kernel.** -/
theorem window_up_zero_iff {M : ℕ} (hM : 0 < M) (σ : F[X]) (e : ℕ → F) (a : ℕ) :
    (∀ j < M * a, win σ (up M e) j = 0) ↔ ∀ r < M, ∀ l < a, win (polyphase M r σ) e l = 0 := by
  rw [forall_lt_mul_iff hM]
  constructor
  · intro h r hr l hl
    have := h l hl (M - 1 - r) (by omega)
    rwa [win_up hM σ e l (by omega), show M - 1 - (M - 1 - r) = r by omega] at this
  · intro h l hl m hm
    rw [win_up hM σ e l hm]
    exact h _ (by omega) l hl

/-- **The polyphase–apolar lemma (Hankel form).**  For the pencil of upsampled syndromes
`up M dU + γ · up M dW`, a challenge `γ` kills the upstairs margin-`Ma` window of `σ` with a nonzero
`w`-row iff every polyphase component `A_r` of `σ` lies in `ker Cat_a(F_U + γ F_W)` — one ruling of the
downstairs catalecticant locus — and not every `A_r` lies in `ker Cat_a(F_W)`. -/
theorem polyphase_apolar {M : ℕ} (hM : 0 < M) (σ : F[X]) (dU dW : ℕ → F) (a : ℕ) (γ : F) :
    ((∀ j < M * a, win σ (up M dU) j + γ * win σ (up M dW) j = 0) ∧
        ∃ j < M * a, win σ (up M dW) j ≠ 0) ↔
      ((∀ r < M, ∀ l < a, win (polyphase M r σ) (dU + γ • dW) l = 0) ∧
        ∃ r < M, ∃ l < a, win (polyphase M r σ) dW l ≠ 0) := by
  have hlin : ∀ j, win σ (up M dU) j + γ * win σ (up M dW) j = win σ (up M (dU + γ • dW)) j := by
    intro j
    rw [map_add, map_smul, map_add, map_smul]
    rfl
  simp only [hlin]
  rw [window_up_zero_iff hM σ (dU + γ • dW) a]
  apply and_congr Iff.rfl
  have h := window_up_zero_iff hM σ dW a
  constructor
  · rintro ⟨j, hj, hne⟩
    by_contra hc
    push Not at hc
    exact hne (h.mpr hc j hj)
  · rintro ⟨r, hr, l, hl, hne⟩
    by_contra hc
    push Not at hc
    exact hne (h.mp hc r hr l hl)

/-- Given `U + γ W = 0` on the rows, "not both rows zero" is "the `w`-row is somewhere nonzero". -/
theorem not_both_zero_iff (P : ℕ → Prop) (U W : ℕ → F) (γ : F) (h : ∀ j, P j → U j + γ * W j = 0) :
    ¬ ((∀ j, P j → U j = 0) ∧ (∀ j, P j → W j = 0)) ↔ ∃ j, P j ∧ W j ≠ 0 := by
  constructor
  · intro hn
    by_contra hc
    push Not at hc
    exact hn ⟨fun j hj => by simpa [hc j hj] using h j hj, hc⟩
  · rintro ⟨j, hj, hne⟩ hc
    exact hne (hc.2 j hj)

/-- **The polyphase–apolar lemma for a GRS code with upsampled syndromes.**  If the syndromes of `u`, `w`
on `D` are the upsampled downstairs sequences `dU`, `dW`, and `r = M a + |T|` (the upstairs window has
`M a` rows), then some challenge is bad with error set `T` iff for some `γ` every polyphase component of
`σ_T` is apolar to `F_U + γ F_W` (`a` rows) and not every one is apolar to `F_W`. -/
theorem grs_badAt_iff_polyphase {M : ℕ} (hM : 0 < M) [DecidableEq F] (D : Finset F) (v : F → F)
    (r : ℕ) (hv : ∀ x ∈ D, v x ≠ 0) (T : Finset ↥D) (u w : ↥D → F) (dU dW : ℕ → F) (a : ℕ)
    (hr : r = M * a + T.card) (hu : synd D v u = up M dU) (hw : synd D v w = up M dW) :
    (∃ γ, BadAt (grsCode D v r) T u w γ) ↔
      ∃ γ : F, (∀ r' < M, ∀ l < a, win (polyphase M r' (locator (pts T))) (dU + γ • dW) l = 0) ∧
        ∃ r' < M, ∃ l < a, win (polyphase M r' (locator (pts T))) dW l ≠ 0 := by
  have hrows : ∀ j, j + T.card < r ↔ j < M * a := fun j => by omega
  simp only [grs_badAt_iff D v r hv, hu, hw, hrows]
  refine exists_congr fun γ => ?_
  rw [← polyphase_apolar hM]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (not_both_zero_iff (fun j => j < M * a) _ _ γ h1).mp h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (not_both_zero_iff (fun j => j < M * a) _ _ γ h1).mpr h2⟩

/-- Fibre form of the window: `win (σ_G · A) e = win A (win σ_G e)` — the components of `P_H` against the
pencil contracted by the full-fibre locator. -/
theorem win_polyphase_fibre {M : ℕ} (hM : 0 < M) (g P : F[X]) (e : ℕ → F) {r : ℕ} (hr : r < M)
    (l : ℕ) : win (polyphase M r (expand F M g * P)) e l = win (polyphase M r P) (win g e) l := by
  rw [polyphase_expand_mul hM g P hr, mul_comm, win_mul, Module.End.mul_apply]

/-! ## The charge row (§205) -/

/-- Two rows `l < l' < l + K` of a Hankel system with `K + 1` columns, each with vanishing interior,
annihilate each other's end entries. -/
theorem end_rows_unique (e : ℕ → F) {K l l' : ℕ} (hl : l < l') (hl' : l' < l + K)
    (h : ∀ c, 0 < c → c < K → e (l + c) = 0) (h' : ∀ c, 0 < c → c < K → e (l' + c) = 0) :
    e l' = 0 ∧ e (l + K) = 0 := by
  constructor
  · have := h (l' - l) (by omega) (by omega)
    rwa [show l + (l' - l) = l' by omega] at this
  · have := h' (l + K - l') (by omega) (by omega)
    rwa [show l' + (l + K - l') = l + K by omega] at this

open scoped Classical in
/-- **At most one charge row.**  Among the rows `l < a ≤ K`, at most one has vanishing interior entries and
both end entries nonzero. -/
theorem card_end_rows_le_one (e : ℕ → F) {K a : ℕ} (haK : a ≤ K) :
    ((range a).filter fun l => (∀ c, 0 < c → c < K → e (l + c) = 0) ∧ e l ≠ 0 ∧ e (l + K) ≠ 0).card
      ≤ 1 := by
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨l₁, h₁, l₂, h₂, hne⟩ := one_lt_card.mp hlt
  simp only [mem_filter, mem_range] at h₁ h₂
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact h₂.2.2.1 (end_rows_unique e h (by omega) h₁.2.1 h₂.2.1).1
  · exact h₁.2.2.1 (end_rows_unique e h (by omega) h₂.2.1 h₁.2.1).1

/-- A row with vanishing interior reads only the two end coefficients. -/
theorem win_row_ends (A : F[X]) {K : ℕ} (hK0 : 0 < K) (hK : A.natDegree ≤ K) (e : ℕ → F) (l : ℕ)
    (h : ∀ c, 0 < c → c < K → e (l + c) = 0) :
    win A e l = A.coeff 0 * e l + A.coeff K * e (l + K) := by
  have hext : win A e l = ∑ i ∈ range (K + 1), A.coeff i * e (l + i) := by
    rw [win_apply]
    refine sum_subset (range_subset_range.mpr (by omega)) fun i hi hni => ?_
    simp only [mem_range] at hi hni
    rw [coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]
  rw [hext, sum_eq_add 0 K (by omega)]
  · rw [add_zero]
  · intro c hc hne
    rw [h c (by omega) (by simp only [mem_range] at hc; omega), mul_zero]
  · intro h0
    exact absurd (mem_range.mpr (by omega)) h0
  · intro hK'
    exact absurd (mem_range.mpr (by omega)) hK'

/-- The constant coefficient of a locator is `(−1)^{|H|} Π_{x∈H} x`. -/
theorem coeff_zero_locator (H : Finset F) : (locator H).coeff 0 = (-1) ^ H.card * ∏ x ∈ H, x := by
  rw [coeff_zero_eq_eval_zero, locator, eval_prod]
  simp only [eval_sub, eval_X, eval_C, zero_sub]
  rw [prod_neg]

/-- The top coefficient of the component `A_{H,0}` of a locator with `M ∣ |H|` is `1`. -/
theorem polyphase_zero_top {M : ℕ} (hM : 0 < M) (H : Finset F) {K : ℕ} (hK : H.card = M * K) :
    (polyphase M 0 (locator H)).coeff K = 1 := by
  rw [coeff_polyphase hM, add_zero, ← hK]
  have hmon : (locator H).Monic := monic_prod_of_monic _ _ fun x _ => monic_X_sub_C x
  rw [← natDegree_locator H]
  exact hmon.leadingCoeff

end Proxigap.Apolar
