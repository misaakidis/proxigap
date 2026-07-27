/-
# Proxigap.Domain.Dictionary — the syndrome fibre *is* a Reed–Solomon list

Gap `G-DICT` of `Proxigap/Domain/GAPS.md`, the load-bearing seam of the
programme.

`objects.md` calls `Λ_max` a "reparameterization of the list face **[exact]**"
and `notes/core_object.md` attributes the identification to "the
interpolation/Prony bijection".  That bijection is written down nowhere.  This
module writes it down, and it turns out to be **exact in one direction and not
the other** — which is the finding, and which changes how the corpus's results
should be read.

## The bijection

Fix an `m`-subset `M₀ ⊆ μ_n` with `m = k + w`, and take as received word the
restriction to `μ_n` of **minus its locator**,

```text
        f  :=  −σ_{M₀}|_{μ_n} ,        σ_{M₀} = ∏_{x ∈ M₀} (X − x) .
```

Then for every `m`-subset `M ⊆ μ_n`:

```text
    E_w(M) = E_w(M₀)   ⟺   M is the agreement set of f with some codeword
                             R of RS[F, μ_n, k] .
```

`mem_fibre_iff_agreement`.  Both directions are short given
`Locator.Ew_eq_iff_degree_sub_lt` (a fibre is a coset of `RS_k` in locator
space) and `Proxigap.locator_agreement_eq` (the agreement set of `σ_M − T`
with `−T` is `M` **on the nose**, no slack).  The codeword realising `M` is
`R = σ_M − σ_{M₀}`, of degree `< k` exactly because the syndromes agree.

`card_fibre_le_listSize` upgrades it to the quantity the grand challenge is
about: the fibre injects into `Λ(RS[F,μ_n,k], δ, f)` at `δ = (n−m)/n`.

## What this settles, and what it does not

**Settled — `Λ_max` is a genuine list size.**  Every lower bound on `Λ_max`
is a lower bound on the worst-case Reed–Solomon list size at the matching
radius.  So `CAP.FALSE` (`Condensate.lambdaMax_exp_lower`) and the capacity
bound (`Energy.choose_le_lambdaMax_mul`) really do refute list-decodability of
`RS` on `μ_n` at those parameters; they are not statements about a proxy.

**Refuted — the other direction.**  `objects.md`'s "**[exact]**" is **false**.
The inequality is *strict*, already at `n = 16`
(`experiments/dictionary_lambda_max_vs_list.py`):

```text
    p = 97, n = 16, k = 2, w = 2, m = 4
        Λ_max                      = 4
        max over ALL locator words = 4     ← this module, confirmed
        one explicit received word = 7     ← strictly more
```

The witness is `f = [3,9,20,17,78,81,26,70,4,56,66,33,57,82,1,11]` in exponent
coordinates, with seven codewords `a·x + b` each agreeing with `f` on exactly
four points.  **Their seven agreement sets carry seven *distinct* `E_w`
syndromes**, so no single fibre contains them.

The mechanism is visible in the proof above.  For a locator word the prefix is
monic of degree *exactly* `m`, so the cofactor in `f + R = σ_M · Q` is `Q = 1`
and the agreement set determines the syndrome.  For a general word the
interpolant has degree up to `n − 1`, `Q` varies with the codeword, and the
condition on `M` becomes `w` **`f`-dependent linear functionals** of the
locator coefficients — not "the top `w` coefficients take a prescribed value".
`Λ_max` is exactly the case where those functionals are the top `w`.

So:

```text
        Λ_max(m, m−k)   <   max_f |Λ(RS_k, δ, f)|      (strictly, at n = 16)
```

**Lower** bounds on `Λ_max` transfer to the grand challenge; **upper** bounds
do not.  `IT.INJECTIVITY`, block elimination and the `B = 4` milestone bound
`Λ_max`, and `Λ_max` is not the challenge quantity.  See `G-DICT` in
`GAPS.md`.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Locator
import Proxigap.Code

namespace Proxigap.Domain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. The locator is monic of the right degree -/

omit [DecidableEq F] in
theorem locator_monic (M : Finset F) : (Proxigap.locator M).Monic :=
  monic_prod_of_monic _ _ fun a _ => monic_X_sub_C a

/-- A monic degree-`m` polynomial vanishing on an `m`-set **is** that set's
locator.  (Both are monic of degree `m`; their difference has degree `< m` and
`m` roots.) -/
theorem eq_locator_of_monic_of_vanishing {M : Finset F} {q : Polynomial F}
    (hq : q.Monic) (hdeg : q.natDegree = M.card) (hvan : ∀ b ∈ M, q.eval b = 0) :
    q = Proxigap.locator M := by
  classical
  by_contra hne
  set r : Polynomial F := q - Proxigap.locator M with hr
  have hr0 : r ≠ 0 := sub_ne_zero.mpr hne
  have hqd : q.degree = (M.card : WithBot ℕ) := by
    rw [degree_eq_natDegree hq.ne_zero, hdeg]
  have hLd : (Proxigap.locator M).degree = (M.card : WithBot ℕ) := by
    rw [degree_eq_natDegree (locator_monic M).ne_zero, natDegree_locator]
  have hlt : r.degree < (M.card : WithBot ℕ) := by
    rw [hr, ← hqd]
    exact degree_sub_lt (hqd.trans hLd.symm) hq.ne_zero
      (by rw [hq.leadingCoeff, (locator_monic M).leadingCoeff])
  -- but `r` vanishes on all of `M`
  have hsub : M ⊆ r.roots.toFinset := by
    intro b hb
    have : r.eval b = 0 := by
      rw [hr, eval_sub, hvan b hb, (Proxigap.locator_eval_eq_zero_iff M b).mpr hb, sub_zero]
    simpa [Multiset.mem_toFinset, mem_roots, hr0] using this
  have hcard : M.card ≤ r.natDegree :=
    le_trans (le_trans (Finset.card_le_card hsub) r.roots.toFinset_card_le) r.card_roots'
  have : (r.natDegree : WithBot ℕ) < (M.card : WithBot ℕ) := by
    rwa [← degree_eq_natDegree hr0]
  have : r.natDegree < M.card := by exact_mod_cast this
  omega

/-- **The received word of the dictionary**: minus the locator of `M₀`.  The
word of the challenge is its restriction to `μ_n`. -/
noncomputable def locatorWord (M₀ : Finset F) : F → F :=
  fun b => -((Proxigap.locator M₀).eval b)

/-! ## 2. The bijection -/

namespace Smooth

variable (D : Smooth F)

/-- **`G-DICT`, the bijection.**  With received word `f = −σ_{M₀}|_{μ_n}`, the
`m`-subsets of `μ_n` in the syndrome fibre over `E_w(M₀)` are exactly the
agreement sets of `f` with the codewords of `RS[F, μ_n, k]`, `m = k + w`.

Forward: the syndromes agree, so `R := σ_M − σ_{M₀}` has degree `< k`
(`Ew_eq_iff_degree_sub_lt`) and its agreement set with `f` is `M` exactly
(`Proxigap.locator_agreement_eq`).

Backward: `σ_{M₀} + R` is monic of degree `m` and vanishes on the `m` points of
the agreement set, hence *is* `σ_M`; so `σ_M − σ_{M₀} = R` has degree `< k` and
the syndromes agree. -/
theorem mem_fibre_iff_agreement {k w : ℕ} {M₀ M : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0)
    (hM₀ : M₀.card = k + w) (hMsub : M ⊆ D.pts) (hM : M.card = k + w) :
    Rigidity.Ew w M = Rigidity.Ew w M₀
      ↔ ∃ R : Polynomial F, R.degree < (k : WithBot ℕ) ∧
          D.pts.filter (fun b => R.eval b = locatorWord M₀ b) = M := by
  classical
  constructor
  · intro h
    refine ⟨Proxigap.locator M - Proxigap.locator M₀,
      (Ew_eq_iff_degree_sub_lt hchar hM hM₀).mp h, ?_⟩
    exact Proxigap.locator_agreement_eq D.pts M hMsub (Proxigap.locator M₀)
  · rintro ⟨R, hRdeg, hagree⟩
    -- `σ_{M₀} + R` is monic of degree `m` and kills `M`
    have hTm : (Proxigap.locator M₀).Monic := locator_monic M₀
    have hTd : (Proxigap.locator M₀).natDegree = k + w := by
      rw [natDegree_locator, hM₀]
    have hRlt : R.degree < (Proxigap.locator M₀).degree := by
      rw [degree_eq_natDegree hTm.ne_zero, hTd]
      exact lt_of_lt_of_le hRdeg (by exact_mod_cast Nat.le_add_right k w)
    have hmonic : (Proxigap.locator M₀ + R).Monic := hTm.add_of_left hRlt
    have hdeg : (Proxigap.locator M₀ + R).natDegree = M.card := by
      rw [natDegree_eq_of_degree_eq (degree_add_eq_left_of_degree_lt hRlt), hTd, hM]
    have hvan : ∀ b ∈ M, (Proxigap.locator M₀ + R).eval b = 0 := by
      intro b hb
      have hb' : b ∈ D.pts.filter (fun b => R.eval b = locatorWord M₀ b) := by
        rw [hagree]; exact hb
      have := (mem_filter.mp hb').2
      simp only [locatorWord] at this
      rw [eval_add, this]; ring
    have hEq : Proxigap.locator M₀ + R = Proxigap.locator M :=
      eq_locator_of_monic_of_vanishing hmonic hdeg hvan
    refine (Ew_eq_iff_degree_sub_lt hchar hM hM₀).mpr ?_
    have : Proxigap.locator M - Proxigap.locator M₀ = R := by rw [← hEq]; ring
    rw [this]; exact hRdeg

/-- **The fibre is a list of codewords.**  Every member of the fibre over
`E_w(M₀)` yields a degree-`<k` polynomial agreeing with `f = −σ_{M₀}|_{μ_n}` on
exactly `m` points of the domain, and distinct members yield distinct
polynomials.

This is the statement that makes `Λ_max` a genuine Reed–Solomon list size:
**every lower bound on `Λ_max` is a lower bound on the worst-case list size**
at radius `δ = (n − m)/n`. -/
theorem fibre_injects_into_codewords {k w : ℕ} {M₀ : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0) (hM₀ : M₀.card = k + w) :
    ∀ M ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
      (Proxigap.locator M - Proxigap.locator M₀).degree < (k : WithBot ℕ) ∧
      D.pts.filter (fun b =>
        (Proxigap.locator M - Proxigap.locator M₀).eval b = locatorWord M₀ b) = M := by
  intro M hM
  rw [mem_fibre] at hM
  obtain ⟨⟨hsub, hcard⟩, hEw⟩ := hM
  exact ⟨(Ew_eq_iff_degree_sub_lt hchar hcard hM₀).mp hEw,
    Proxigap.locator_agreement_eq D.pts M hsub (Proxigap.locator M₀)⟩

/-- The map `M ↦ σ_M − σ_{M₀}` is injective on the fibre: a codeword
determines its agreement set, which is `M`. -/
theorem locator_sub_injOn {k w : ℕ} {M₀ : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0) (hM₀ : M₀.card = k + w) :
    ∀ M ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
      ∀ M' ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
        Proxigap.locator M - Proxigap.locator M₀
          = Proxigap.locator M' - Proxigap.locator M₀ → M = M' := by
  intro M hM M' hM' heq
  have h1 := (D.fibre_injects_into_codewords hchar hM₀ M hM).2
  have h2 := (D.fibre_injects_into_codewords hchar hM₀ M' hM').2
  rw [← h1, ← h2, heq]

/-- **`Λ_max` is bounded by the worst-case list size.**  The fibre over
`E_w(M₀)` injects into the set of degree-`<k` polynomials whose agreement set
with `f = −σ_{M₀}|_{μ_n}` has exactly `k + w` points of the domain. -/
theorem card_fibre_le_card_codewords [Fintype F] {k w : ℕ} {M₀ : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0) (hM₀ : M₀.card = k + w)
    (S : Finset (Polynomial F))
    (hS : ∀ M ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
      Proxigap.locator M - Proxigap.locator M₀ ∈ S) :
    (D.fibre (k + w) w (Rigidity.Ew w M₀)).card ≤ S.card :=
  Finset.card_le_card_of_injOn _ hS (fun M hM M' hM' h =>
    D.locator_sub_injOn hchar hM₀ M hM M' hM' h)

/-! ## 3. The fibre injects into the 680 list -/

/-- The codeword realising a fibre member, as a word of the challenge: a
function on the domain. -/
noncomputable def codeword (M₀ M : Finset F) : ↥D.pts → F :=
  fun b => (Proxigap.locator M - Proxigap.locator M₀).eval (b : F)

/-- The agreement set of `codeword M₀ M` with the received word, transported to
the subtype, has exactly `|M|` elements. -/
theorem card_attach_filter_mem {M : Finset F} (hMsub : M ⊆ D.pts) :
    (D.pts.attach.filter (fun b => b.1 ∈ M)).card = M.card := by
  classical
  refine Finset.card_bij' (fun b _ => b.1) (fun x hx => ⟨x, hMsub hx⟩) ?_ ?_ ?_ ?_
  · intro b hb; exact (Finset.mem_filter.mp hb).2
  · intro x hx; exact Finset.mem_filter.mpr ⟨Finset.mem_attach _ _, hx⟩
  · intro b _; rfl
  · intro x _; rfl

/-- **`G-DICT`, the quantitative form.**  The syndrome fibre over `E_w(M₀)`
injects into the 680 list `Λ(RS[F, μ_n, k], δ, f)` at radius
`δ = (n − m)/n`, `m = k + w`, for the received word `f = −σ_{M₀}|_{μ_n}`.

Consequently **every lower bound on `Λ_max` is a lower bound on the worst-case
Reed–Solomon list size**: `Condensate.lambdaMax_exp_lower` and
`Energy.choose_le_lambdaMax_mul` are statements about the grand challenge, not
about a proxy.

The reverse inequality — bounding `|Λ(C,δ,f)|` for *every* `f` by `Λ_max` — is
**not** proved and is not expected to follow; see the module docstring. -/
theorem card_fibre_le_listSize [Fintype F] {k w : ℕ} {M₀ : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0)
    (hM₀ : M₀.card = k + w) (hkw : k + w ≤ D.n) :
    (D.fibre (k + w) w (Rigidity.Ew w M₀)).card
      ≤ Proxigap.listSize (Proxigap.RSCode F D.pts k)
          (((D.n - (k + w) : ℕ) : ℚ) / (D.n : ℚ))
          (fun b : ↥D.pts => locatorWord M₀ (b : F)) := by
  classical
  set δ : ℚ := ((D.n - (k + w) : ℕ) : ℚ) / (D.n : ℚ) with hδ
  set f : ↥D.pts → F := fun b => locatorWord M₀ (b : F) with hf
  have hn : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast D.n_pos
  have hcardι : (Fintype.card ↥D.pts : ℚ) = (D.n : ℚ) := by
    rw [Fintype.card_coe, card_pts]
  have hδ0 : 0 ≤ δ := by rw [hδ]; positivity
  -- the image of the fibre sits inside the list
  have hmaps : ∀ M ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
      D.codeword M₀ M ∈ {c ∈ Proxigap.RSCode F D.pts k | Proxigap.relDist f c ≤ δ} := by
    intro M hM
    obtain ⟨hdeg, hagree⟩ := D.fibre_injects_into_codewords hchar hM₀ M hM
    have hMmem := hM
    rw [mem_fibre] at hMmem
    have hMsub : M ⊆ D.pts := hMmem.1.1
    have hMcard : M.card = k + w := hMmem.1.2
    refine ⟨⟨Proxigap.locator M - Proxigap.locator M₀, hdeg, fun x => rfl⟩, ?_⟩
    refine Proxigap.relDist_le_of_eqOn (S := D.pts.attach.filter (fun b => b.1 ∈ M))
      hδ0 ?_ ?_
    · rw [D.card_attach_filter_mem hMsub, hMcard, hcardι, hδ, Nat.cast_sub hkw]
      exact le_of_eq (by field_simp; ring)
    · intro b hb
      have hbM : b.1 ∈ M := (Finset.mem_filter.mp hb).2
      rw [← hagree] at hbM
      exact ((Finset.mem_filter.mp hbM).2).symm
  -- and the map is injective there
  have hinj : ∀ M ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
      ∀ M' ∈ D.fibre (k + w) w (Rigidity.Ew w M₀),
        D.codeword M₀ M = D.codeword M₀ M' → M = M' := by
    intro M hM M' hM' heq
    have h1 := (D.fibre_injects_into_codewords hchar hM₀ M hM).2
    have h2 := (D.fibre_injects_into_codewords hchar hM₀ M' hM').2
    rw [← h1, ← h2]
    refine Finset.filter_congr fun b hb => ?_
    have := congrFun heq ⟨b, hb⟩
    simp only [codeword] at this
    rw [this]
  -- assemble
  have himg : ((D.fibre (k + w) w (Rigidity.Ew w M₀)).image (D.codeword M₀)).card
      = (D.fibre (k + w) w (Rigidity.Ew w M₀)).card :=
    Finset.card_image_of_injOn hinj
  have hsub : ↑((D.fibre (k + w) w (Rigidity.Ew w M₀)).image (D.codeword M₀))
      ⊆ {c ∈ Proxigap.RSCode F D.pts k | Proxigap.relDist f c ≤ δ} := by
    intro c hc
    obtain ⟨M, hM, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact hmaps M hM
  calc (D.fibre (k + w) w (Rigidity.Ew w M₀)).card
      = Set.ncard ↑((D.fibre (k + w) w (Rigidity.Ew w M₀)).image (D.codeword M₀)) := by
        rw [Set.ncard_coe_finset, himg]
    _ ≤ Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f :=
        Set.ncard_le_ncard hsub (Set.toFinite _)

end Smooth

end Proxigap.Domain
