/-
# Proxigap.Domain.Vanishing — the domain and its blocks are syndrome-invisible

The single arithmetic fact underneath the whole block/seed programme:

```text
        p_r(g^j · μ_d)  =  g^{jr} · Σ_{y ∈ μ_d} y^r  =  0        whenever  d ∤ r .
```

Two specializations carry everything downstream:

* `d = n` — **the domain itself has vanishing low power sums**, `p_r(μ_n) = 0`
  for `1 ≤ r < n`.  This is `[THM D]` of
  `notes/MILESTONE_B4_FIRST_MEASUREMENT.md` §1, the input to complement
  duality (`Proxigap.Domain.Duality`).
* `d = d₀(w) > w` — **a full block is invisible to `E_w`**, `E_w(g^j μ_d) = 0`.
  This is `[THM S]`, the seed decomposition: adding or deleting a full block
  never changes the syndrome, so the fibre over any `z` is stratified by
  block-free seeds, and the *condensate* (`Proxigap.Domain.Condensate`) is the
  free lower bound it produces.

The per-coset geometric identity itself is `Proxigap.powerSum_coset_eq_zero`
(`Proxigap/CosetVanishing.lean`); this module is the transport of that identity
onto `Smooth.pts` and `Smooth.block`, where the exponent bookkeeping lives.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Basic
import Proxigap.CosetVanishing

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The block subgroup is a genuine `μ_d` -/

omit [DecidableEq F] in
/-- `g^B` with `B = n/d` is a primitive `d`-th root of unity: the blocks really
are cosets of `μ_d ≤ μ_n`. -/
theorem blockGen_isPrimitiveRoot {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    IsPrimitiveRoot (D.g ^ D.blockCount d) d := by
  have hdvd : D.blockCount d ∣ D.n := ⟨d, (D.blockCount_mul hd).symm⟩
  have hne : D.blockCount d ≠ 0 := (D.blockCount_pos hd hd0).ne'
  have h := D.isRoot'.pow_of_dvd hne hdvd
  have heq : D.n / D.blockCount d = d := by
    rw [blockCount]; exact Nat.div_div_self hd D.n_ne_zero
  rwa [heq] at h

/-- The block, rewritten as an honest coset `{c · ζ^i : i < d}` with `c = g^j`
and `ζ = g^B` a primitive `d`-th root — the shape
`Proxigap.powerSum_coset_eq_zero` consumes. -/
theorem block_eq_coset (d j : ℕ) :
    D.block d j = (range d).image (fun i => D.g ^ j * (D.g ^ D.blockCount d) ^ i) := by
  refine Finset.image_congr (fun i _ => ?_)
  rw [← pow_mul, ← pow_add]

/-! ## 2. Vanishing -/

/-- **A block is invisible to `p_r` whenever `d ∤ r`.**  This is the geometric
identity `Σ_{i<d} (ζ^r)^i = 0` transported to `g^j μ_d`. -/
theorem psum_block_eq_zero {d j r : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d)
    (hdr : ¬ d ∣ r) :
    psum (D.block d j) r = 0 := by
  classical
  have hζ := D.blockGen_isPrimitiveRoot hd hd0
  have hinj : ∀ a ∈ range d, ∀ b ∈ range d,
      D.g ^ j * (D.g ^ D.blockCount d) ^ a = D.g ^ j * (D.g ^ D.blockCount d) ^ b → a = b := by
    intro a ha b hb hab
    exact hζ.pow_inj (mem_range.mp ha) (mem_range.mp hb)
      (mul_left_cancel₀ (pow_ne_zero _ D.g_ne_zero) hab)
  rw [psum, D.block_eq_coset, Finset.sum_image hinj]
  exact Proxigap.powerSum_coset_eq_zero hζ hd0 hdr

/-- **A full block carries the zero syndrome** (`[THM S]`).  For `w < d` no
index `1 ≤ r ≤ w` is divisible by `d`, so every coordinate of `E_w` vanishes on
`g^j μ_d`. -/
theorem Ew_block_eq_zero {d j w : ℕ} (hd : d ∣ D.n) (hw : w < d) :
    Rigidity.Ew w (D.block d j) = 0 := by
  have hd0 : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  funext i
  have hi : (i : ℕ) + 1 ≤ w := by have := i.isLt; omega
  have hdr : ¬ d ∣ ((i : ℕ) + 1) := fun hdvd =>
    absurd (Nat.le_of_dvd (by omega) hdvd) (by omega)
  simpa [Ew_apply] using D.psum_block_eq_zero hd hd0 hdr

/-- **The domain has vanishing low power sums**: `p_r(μ_n) = 0` for
`1 ≤ r < n`.  (The `d = n`, `B = 1`, single-block case of the above.) -/
theorem psum_pts_eq_zero {r : ℕ} (hr : 0 < r) (hrn : r < D.n) :
    psum D.pts r = 0 := by
  have hb : D.block D.n 0 = D.pts := by
    have hone : D.blockCount D.n = 1 := Nat.div_self D.n_pos
    rw [block, pts, hone]
    exact Finset.image_congr (fun i _ => by rw [Nat.one_mul, Nat.zero_add])
  have := D.psum_block_eq_zero (d := D.n) (j := 0) (r := r) dvd_rfl D.n_pos
    (fun hdvd => absurd (Nat.le_of_dvd hr hdvd) (by omega))
  rwa [hb] at this

/-- The syndrome of the whole domain is zero, for any `w < n`. -/
theorem Ew_pts_eq_zero {w : ℕ} (hw : w < D.n) : Rigidity.Ew w D.pts = 0 := by
  funext i
  have hi : (i : ℕ) + 1 ≤ w := by have := i.isLt; omega
  simpa [Ew_apply] using D.psum_pts_eq_zero (r := (i : ℕ) + 1) (by omega) (by omega)

/-! ## 3. Seed invariance — deleting full blocks preserves the syndrome -/

/-- **Seed invariance** (`[THM S]`, the load-bearing half).  If `M` splits as a
disjoint union of a set `T` of full blocks and a remainder `S`, then
`E_w(M) = E_w(S)`: the blocks are free.  Everything the fibre knows about `M`,
it knows about its block-free seed. -/
theorem Ew_union_blocks {d w : ℕ} {J : Finset ℕ} {S : Finset F}
    (hd : d ∣ D.n) (hw : w < d) (hJ : ∀ j ∈ J, j < D.blockCount d)
    (hdisj : Disjoint (J.biUnion (D.block d)) S) :
    Rigidity.Ew w (J.biUnion (D.block d) ∪ S) = Rigidity.Ew w S := by
  have hpair : (J : Set ℕ).PairwiseDisjoint (D.block d) := by
    intro a ha b hb hab
    exact D.block_disjoint hd (hJ a ha) (hJ b hb) hab
  funext i
  have hi : (i : ℕ) + 1 ≤ w := by have := i.isLt; omega
  have hd0 : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  have hdr : ¬ d ∣ ((i : ℕ) + 1) := fun hdvd =>
    absurd (Nat.le_of_dvd (by omega) hdvd) (by omega)
  simp only [Ew_apply]
  rw [psum_union hdisj, psum_biUnion hpair]
  rw [Finset.sum_eq_zero fun j hj => D.psum_block_eq_zero hd hd0 hdr, zero_add]

end Smooth

end Proxigap.Domain
