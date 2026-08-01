/-
# Proxigap.Domain.FoldNetwork — the radial filtration IS the `v₂` filtration

`Fold.lean` moves one level down the 2-adic tower, `μ_n → μ_{n/2}`.  This file
answers the question the *whole* tower poses: **which boundary functions are
visible at radial depth `k`?**  The answer is exact, and it is the statement
`notes/hmss_crystal_exploration.md` §4 conjectured (HMSS §4.4's "boundary modes
contribute precisely zero above this height in the tree"):

```text
        the depth-k sector  =  { f : μ_n → F | f factors through x ↦ x^(2^k) }
                            =  span{ χ_r : 2^k ∣ r }
```

so a boundary mode `χ_r : x ↦ x^r` **dies at height `v₂(r)`, exactly**.

## Why this is a computation and not an analogy

The characters of `μ_n` *are* the monomials `x ↦ x^r`.  Pulling a function on
`μ_{n/2^k}` back along the `2^k`-power map replaces `x^r` by `x^{2^k · r}`, so
the pullback's Fourier support lies in `2^k · ℤ` — and conversely a monomial is
constant on the fibres of `x ↦ x^{2^k}` exactly when the `2^k`-th roots of unity
kill it, i.e. exactly when `2^k ∣ r`.  Both directions are proved here
(`monomial_mem_depthSector_iff`), and the exact-height form
(`monomial_mem_depthSector_iff_le_factorization`) reads

```text
        χ_r  ∈  depth-k sector   ↔   k ≤ v₂(r) .
```

## What is proved

* `DepthSector k` — the depth-`k` sector, defined intrinsically as the functions
  constant on the fibres of `x ↦ x^(2^k)`.
* `depthSector_antitone` — the sectors are a **descending filtration**:
  `DepthSector l ⊆ DepthSector k` for `k ≤ l`.  Deeper is smaller.
* `mem_depthSector_iff_exists_pullback` — the sector is exactly the **image of
  the pullback** along the `2^k`-power map, i.e. the image of the `k`-fold
  co-isometry.  This is the "image of `(T*/√2)^k`" claim, with the normalizing
  scalar dropped: `√2` does not change an image, and dropping it keeps the
  statement over an arbitrary field.
* `monomial_mem_depthSector_iff` — `χ_r ∈ DepthSector k ↔ 2^k ∣ r`.
* `monomial_mem_depthSector_iff_le_factorization` — the exact-height form,
  `χ_r ∈ DepthSector k ↔ k ≤ v₂(r)` (for `r ≠ 0`).
* `mem_depthSector_one_iff_foldO_eq_zero` — the bridge to `Fold.lean`: the
  depth-`1` sector is exactly the **kernel of the odd half of the fold**.  This
  is what identifies the abstract filtration with the fold network's own
  operation rather than with a re-coordinatization of it.
* `monomial_mem_depthSector_of_crystal` and
  `monomial_not_mem_depthSector_of_band` — the prize corollary, stated with the
  depth as a hypothesis `13 ≤ D.v` rather than with `n = 2^20` spelled out: a
  crystal mode (`2^13 ∣ r`) lives at depth `13`, while the deepest band shell's
  mode `χ_{2^12}` does **not**.  The crystal sits exactly one tree level beyond
  the band's reach — "radical deficit exactly 1" in network coordinates.

## Fences

* **The `span` phrasing is not formalized as a span.** `DepthSector k` is
  defined by the fibre condition and proved equal to the pullback image; the
  monomial criterion then pins down exactly which characters lie in it.  Writing
  it literally as `span{χ_r : 2^k ∣ r}` additionally needs that the monomials
  *spread* the function space on `μ_n` (interpolation / invertibility of the
  `n × n` Vandermonde over `F`), which is not developed in this repository.  The
  content of the §4 claim — which modes survive to which height — is entirely in
  the two monomial theorems and does not depend on the span form.
* **No inner product, so "co-isometry" is used loosely.** `T*/√2` is a genuine
  co-isometry only with respect to a normalized inner product, which needs `ℂ`
  (or at least a square root of `2`).  The *image* is what the filtration claim
  is about, and the image is field-agnostic, so this file stays over an
  arbitrary field `F` and states nothing metric.  The metric statement belongs
  with `NormBound`/`univ.Hamiltonian`, not here.
* **`μ_n` coordinates, not `ZMod n`.** As in the task-#91 fence, the Fourier
  side here is the monomial basis of `μ_n ⊂ F`, which is what `Fold.lean` and
  the rest of `Domain/` speak; the dictionary to `Domain.Uncertainty`'s
  `ZMod N` transform is not built.  The two are the same statement in different
  coordinates, and nothing here depends on the identification.
* **R52's causal-diamond / torsion-coset extension is not taken** in this pass;
  the core filtration is the deliverable.

corpus pointers: `FOLDNETWORK.FILTRATION.THM`.

Standard axioms; zero `sorry`; no `native_decide`; no `ℂ`.
-/
import Proxigap.Domain.Fold

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. `2^k ∣ n`, and the `2^k`-power map -/

omit [DecidableEq F] in
/-- Every `2`-power up to the depth divides the block length, since `n = 2^v`. -/
theorem two_pow_dvd_n {k : ℕ} (hk : k ≤ D.v) : 2 ^ k ∣ D.n :=
  pow_dvd_pow 2 hk

/-- **A chosen `m`-th root of a point of `μ_{n/m}`** — the general-exponent form
of `Fold.exists_sqrt`, proved the same way from the fibre count. -/
theorem exists_pow_root {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) {y : F}
    (hy : y ∈ D.powImage m) : ∃ x, x ∈ D.pts ∧ x ^ m = y := by
  classical
  have h := D.card_fibre_powImage hm hm0 y hy
  obtain ⟨x, hx⟩ : (D.pts.filter fun x => x ^ m = y).Nonempty := by
    rw [← Finset.card_pos, h]; exact hm0
  exact ⟨x, (Finset.mem_filter.mp hx).1, (Finset.mem_filter.mp hx).2⟩

/-- The `2^k`-power map `μ_n → μ_{n/2^k}`, on subtypes: the radial projection
`k` levels down the tower. -/
def powPt (k : ℕ) (hk : k ≤ D.v) (x : ↥D.pts) : ↥(D.powImage (2 ^ k)) :=
  ⟨(x : F) ^ (2 ^ k),
    D.pow_mem_powImage (D.two_pow_dvd_n hk) (pow_pos two_pos k) (x : F) x.2⟩

@[simp] theorem coe_powPt (k : ℕ) (hk : k ≤ D.v) (x : ↥D.pts) :
    ((D.powPt k hk x : ↥(D.powImage (2 ^ k))) : F) = (x : F) ^ (2 ^ k) := rfl

/-- **The pullback along the radial projection**: a function `k` levels down,
read on the boundary.  Up to the normalization `2^{-k/2}` this is the `k`-fold
adjoint fold `(T*)^k`; the normalization is dropped deliberately (see the
module docstring). -/
def pullback (k : ℕ) (hk : k ≤ D.v) (g : ↥(D.powImage (2 ^ k)) → F) :
    ↥D.pts → F :=
  fun x => g (D.powPt k hk x)

/-! ## 2. The depth-`k` sector and the filtration -/

/-- **The depth-`k` sector**: the boundary functions that the tower can still
see `k` levels in, i.e. those constant on the fibres of `x ↦ x^(2^k)`. -/
def DepthSector (k : ℕ) : Set (↥D.pts → F) :=
  {f | ∀ x y : ↥D.pts, (x : F) ^ (2 ^ k) = (y : F) ^ (2 ^ k) → f x = f y}

/-- **The sectors are a descending filtration**: deeper is smaller, because the
fibres of `x ↦ x^(2^k)` sit inside the fibres of `x ↦ x^(2^l)` for `k ≤ l`. -/
theorem depthSector_antitone {k l : ℕ} (h : k ≤ l) :
    D.DepthSector l ⊆ D.DepthSector k := by
  intro f hf x y hxy
  refine hf x y ?_
  obtain ⟨c, hc⟩ := pow_dvd_pow 2 h
  rw [hc, pow_mul, pow_mul, hxy]

/-- Every function of depth `0` is unconstrained: the depth-`0` sector is
everything. -/
theorem depthSector_zero : D.DepthSector 0 = Set.univ := by
  ext f
  simp only [Set.mem_univ, iff_true]
  intro x y hxy
  have : (x : F) = (y : F) := by simpa using hxy
  exact congrArg f (Subtype.ext this)

/-- **The sector is exactly the image of the pullback.**  This is the
"`image of (T*/√2)^k`" statement: a boundary function is visible at depth `k`
iff it is the pullback of a function living `k` levels down. -/
theorem mem_depthSector_iff_exists_pullback (k : ℕ) (hk : k ≤ D.v)
    (f : ↥D.pts → F) :
    f ∈ D.DepthSector k ↔ ∃ g, f = D.pullback k hk g := by
  constructor
  · intro hf
    classical
    refine ⟨fun y => f ⟨(D.exists_pow_root (D.two_pow_dvd_n hk) (pow_pos two_pos k) y.2).choose,
      (D.exists_pow_root (D.two_pow_dvd_n hk) (pow_pos two_pos k) y.2).choose_spec.1⟩, ?_⟩
    funext x
    refine (hf _ x ?_).symm
    exact (D.exists_pow_root (D.two_pow_dvd_n hk) (pow_pos two_pos k)
      (D.powPt k hk x).2).choose_spec.2
  · rintro ⟨g, rfl⟩ x y hxy
    unfold pullback
    congr 1
    exact Subtype.ext hxy

/-! ## 3. The exact-height theorem -/

omit [DecidableEq F] in
/-- **The `2^k`-torsion generator**, `g^(n/2^k)`: a primitive `2^k`-th root of
unity inside the domain. -/
theorem isPrimitiveRoot_gen_pow {k : ℕ} (hk : k ≤ D.v) :
    IsPrimitiveRoot (D.g ^ (D.n / 2 ^ k)) (2 ^ k) :=
  D.isRoot'.pow (D.n_pos) (Nat.div_mul_cancel (D.two_pow_dvd_n hk)).symm

/-- **THE EXACT-HEIGHT CRITERION.**  The boundary mode `χ_r : x ↦ x^r` is
visible at radial depth `k` **iff** `2^k ∣ r`.

`⇐` is the computation `x^r = (x^(2^k))^(r / 2^k)`: a mode whose exponent is
divisible by `2^k` genuinely factors through the `k`-fold projection.  `⇒` tests
the mode against the `2^k`-torsion subgroup: the fibre over `1` is exactly the
`2^k`-th roots of unity, so constancy there forces `ζ^r = 1` for a primitive
`2^k`-th root `ζ`, i.e. `2^k ∣ r`. -/
theorem monomial_mem_depthSector_iff {k : ℕ} (hk : k ≤ D.v) (r : ℕ) :
    (fun x : ↥D.pts => (x : F) ^ r) ∈ D.DepthSector k ↔ 2 ^ k ∣ r := by
  constructor
  · intro hf
    have hone : (1 : F) ∈ D.pts := by simpa using D.pow_mem_pts 0
    have hgen : D.g ^ (D.n / 2 ^ k) ∈ D.pts := D.pow_mem_pts _
    have hpow : (D.g ^ (D.n / 2 ^ k)) ^ (2 ^ k) = (1 : F) ^ (2 ^ k) := by
      rw [← pow_mul, Nat.div_mul_cancel (D.two_pow_dvd_n hk), D.pow_n, one_pow]
    have h := hf ⟨D.g ^ (D.n / 2 ^ k), hgen⟩ ⟨1, hone⟩ hpow
    simp only [one_pow] at h
    exact (D.isPrimitiveRoot_gen_pow hk).dvd_of_pow_eq_one r h
  · rintro ⟨c, rfl⟩ x y hxy
    show (x : F) ^ (2 ^ k * c) = (y : F) ^ (2 ^ k * c)
    rw [pow_mul, pow_mul, hxy]

/-- **THE EXACT HEIGHT.**  A boundary mode `χ_r` dies at height `v₂(r)`: it is
visible at depth `k` iff `k ≤ v₂(r)`.  This is HMSS §4.4's "boundary modes
contribute precisely zero above this height in the tree", as an identity rather
than an analogy — the radial filtration of the fold network *is* the `2`-adic
valuation filtration on characters. -/
theorem monomial_mem_depthSector_iff_le_factorization {k : ℕ} (hk : k ≤ D.v)
    {r : ℕ} (hr : r ≠ 0) :
    (fun x : ↥D.pts => (x : F) ^ r) ∈ D.DepthSector k
      ↔ k ≤ r.factorization 2 := by
  rw [D.monomial_mem_depthSector_iff hk r]
  exact Nat.Prime.pow_dvd_iff_le_factorization Nat.prime_two hr

/-! ## 4. The bridge to `Fold.lean`: depth 1 is the kernel of the odd half -/

/-- **The depth-`1` sector is exactly the kernel of the odd half of the fold.**
This is what ties the abstract filtration to the network's own operation: the
fold discards `foldO`, and the functions it discards nothing of are precisely
the depth-`1` ones. -/
theorem mem_depthSector_one_iff_foldO_eq_zero (hv : 1 ≤ D.v) (f : ↥D.pts → F) :
    f ∈ D.DepthSector 1 ↔ D.foldO hv f = 0 := by
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  constructor
  · intro hf
    funext y
    have hx : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
    rw [D.foldO_eq hv f hx]
    have hne : ((D.rep hv y : ↥D.pts) : F) ≠ 0 := D.ne_zero_of_mem (D.rep hv y).2
    have heq : f (D.rep hv y) = f (D.negPt hv (D.rep hv y)) := by
      refine hf _ _ ?_
      rw [D.coe_negPt hv]
      ring_nf
    rw [heq, sub_self, zero_div]
    rfl
  · intro hf x y hxy
    have hsq : (y : F) ^ 2 = (x : F) ^ 2 := by
      have : (y : F) ^ (2 ^ 1) = (x : F) ^ (2 ^ 1) := hxy.symm
      simpa using this
    have hkey : f x = f (D.negPt hv x) := by
      have hx : (x : F) ^ 2 = ((D.sqPt hv x : ↥(D.powImage 2)) : F) := by simp
      have h0 : D.foldO hv f (D.sqPt hv x) = 0 := by rw [hf]; rfl
      rw [D.foldO_eq hv f hx] at h0
      have hne : (x : F) ≠ 0 := D.ne_zero_of_mem x.2
      have hd : (2 : F) * (x : F) ≠ 0 := mul_ne_zero h2 hne
      have := div_eq_zero_iff.mp h0
      rcases this with h | h
      · exact sub_eq_zero.mp h
      · exact absurd h hd
    rcases D.eq_or_eq_negPt hv hsq with h | h
    · exact congrArg f h.symm
    · rw [h, hkey]

/-! ## 5. The prize corollary: the crystal is one level beyond the band -/

/-- **A crystal mode lives at depth `13`.**  Any mode whose exponent is
divisible by `2^13` — the crystal's Fourier support condition at the prize
parameters — is visible `13` levels down the tower. -/
theorem monomial_mem_depthSector_of_crystal (hv : 13 ≤ D.v) {r : ℕ}
    (hr : 2 ^ 13 ∣ r) :
    (fun x : ↥D.pts => (x : F) ^ r) ∈ D.DepthSector 13 :=
  (D.monomial_mem_depthSector_iff hv r).mpr hr

/-- **The deepest band shell does NOT.**  The band's deepest mode at the prize
parameters is `χ_{2^12}` (`l = 12 = log₂ q`), and `2^13 ∤ 2^12`, so it dies one
level short: the crystal sits **exactly one tree level beyond the band's
reach**.  "Radical deficit exactly 1", in network coordinates. -/
theorem monomial_not_mem_depthSector_of_band (hv : 13 ≤ D.v) :
    (fun x : ↥D.pts => (x : F) ^ (2 ^ 12)) ∉ D.DepthSector 13 := by
  rw [D.monomial_mem_depthSector_iff hv (2 ^ 12)]
  intro h
  have := (Nat.pow_dvd_pow_iff_le_right one_lt_two).mp h
  omega

/-! ## 4. The root: the singularity of the tower

The filtration descends `DepthSector 0 = everything ⊇ DepthSector 1 ⊇ ⋯`.  Where does
it end?  At full depth `k = v` the map `x ↦ x^(2^v) = x^n` is constant on all of `μ_n`,
so its single fibre is everything and **the sector collapses to the constants**.  The
tower's terminal object is one-dimensional.

That is this model's **singularity**, in the precise sense Hofmann–Schneider's criterion
needs: `monomial_mem_depthSector_v_iff` says **only the DC mode `χ_0` reaches the root**,
every non-constant character dying strictly before it.  So a state's support genuinely
*vanishes toward the singularity* — not asymptotically, but at an exactly computed height
`v₂(r)` for each mode (`monomial_mem_depthSector_iff_le_factorization`).

This also identifies the FRONTIER item `PREDICTIONS.md` records as "`𝒯_p` is homogeneous;
our tower is rooted … *which crystal object is the marked point?*".  The marked point is
the constants, i.e. the DC mode `χ_0` — the unique mode of infinite `v₂`-height. -/

/-- Every domain point is an `n`-th root of unity. -/
theorem pow_n_eq_one {x : F} (hx : x ∈ D.pts) : x ^ D.n = 1 := by
  obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hx
  rw [← pow_mul, mul_comm i D.n, pow_mul, show D.n = 2 ^ D.v from rfl,
    D.isRoot.pow_eq_one, one_pow]

/-- **THE ROOT IS ONE-DIMENSIONAL.**  At the tower's full depth the only surviving
functions are the constants: `x ↦ x^(2^v)` is constant on `μ_n`, so its one fibre is the
whole domain and the fibre condition degenerates to `f x = f y` for all `x, y`. -/
theorem depthSector_v_eq_constants (f : ↥D.pts → F) :
    f ∈ D.DepthSector D.v ↔ ∀ x y : ↥D.pts, f x = f y := by
  constructor
  · intro hf x y
    exact hf x y (by rw [show (2 : ℕ) ^ D.v = D.n from rfl,
      D.pow_n_eq_one x.2, D.pow_n_eq_one y.2])
  · intro h x y _
    exact h x y

/-- **ONLY THE DC MODE REACHES THE ROOT.**  Every non-constant character dies strictly
before full depth — the precise form of "the state's support vanishes toward the
singularity". -/
theorem monomial_mem_depthSector_v_iff {r : ℕ} (hr : r < D.n) :
    (fun x : ↥D.pts => (x : F) ^ r) ∈ D.DepthSector D.v ↔ r = 0 := by
  rw [D.monomial_mem_depthSector_iff (le_refl D.v) r]
  constructor
  · intro h
    by_contra hne
    have hle : (2 : ℕ) ^ D.v ≤ r := Nat.le_of_dvd (Nat.pos_of_ne_zero hne) h
    have : D.n ≤ r := by rwa [show (2 : ℕ) ^ D.v = D.n from rfl] at hle
    omega
  · rintro rfl
    exact dvd_zero _

end Smooth

end Proxigap.Domain
