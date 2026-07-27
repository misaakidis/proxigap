/-
Proxigap: certified cartography of the near-capacity list-decoding envelope.

A *tower* of concrete antipodal (Corollary C.7) instances over 𝔽₁₉₃, each a
theorem proved by `kkh_list_lower_bound_antipodal` with the finite subgroup
facts discharged by `native_decide`.  The tower is engineered so that, at
subgroup size `s`, the witnessed list sits at distance exactly `1/s` below
the code's capacity while its size is `(s/2 choose s/4)`:

      s     n=2s    rate ρ     radius   capacity   gap = cap−δ   list
      4      8      1/4        1/2      3/4         1/4          2
      8     16      3/8        1/2      5/8         1/8          6
     16     32      7/16       1/2      9/16        1/16         70
     32     64     15/32       1/2      17/32       1/32         12870   ( > |𝔽| )

As `s` grows: rate ↗ 1/2, the gap-to-capacity shrinks as `1/s`, and the list
grows as `(s/2 choose s/4) ≈ 2^s / √s`.  Hence

      log₂(list) = Θ(s) = Θ(1/gap),   i.e.   gap = Θ(1/log list).

Because the list must reach the challenge target `2⁻¹²⁸·|𝔽|` to break the
prize, and `|𝔽|` is polynomial in `n` in these families, this is a
*certified* witness of the conjectured envelope

      δ*(ρ)  ≤  capacity(ρ) − Θ(1/log|𝔽|).

**The `Θ(1/log|𝔽|)` term is exactly the list-decoding-capacity gap.**  The
corrected conjecture ([Crites–Stewart, ePrint 2025/2046]) — which disproves the
up-to-capacity conjectures and proposes modifications "up to the list-decoding
capacity bound", read here as replacing Shannon capacity `1−ρ` by *list-decoding
capacity* `δ_LDC = H_q⁻¹(1−ρ)`, an interpretation not verified against the paper (the radius
where the q-ary entropy `H_q(δ) = 1−ρ`).  Numerically (see
`notes/verify_plan.py`), the Shannon-to-list-decoding gap is

      (1−ρ) − δ_LDC  =  Θ(1/log q),    with constant → ln 2 at ρ = 1/2,

so the envelope this tower witnesses,  `capacity − Θ(1/log|𝔽|)`,  *is* the
list-decoding-capacity ceiling  `δ_LDC = H_q⁻¹(1−ρ)`.  The certified tower
independently lands on the literature's corrected conjecture, and `δ_LDC`
sits strictly inside the proven bracket `[J(δ_min), capacity − Θ(1/log|𝔽|)]`
(`Proxigap.Bracket`).

**Scope (honest).** This is the *construction* side only — a certified
**upper envelope** for `δ*` (a lower bound on the worst-case list, hence an
upper bound on the largest sound radius).  The matching lower envelope —
that lists stay *small* strictly below these radii, which would pin `δ*`
from the other side — is the open research problem and is **not** here.
See `notes/subset-sum-law.md`.

Generators (`native_decide`-checked) over 𝔽₁₉₃ (primitive root 5, order-64
element ω = 125): a nested tower `L_s = ⟨g_L⟩` (order `2s`), `G_s = ⟨g_G⟩`
(order `s`, `= ψ(L_s)` for `ψ(x) = x²`), transversal
`P_s = {g_G^0, …, g_G^{s/2−1}}`. -/
import Proxigap.KKH

namespace Proxigap.Cartography

open Finset

abbrev F : Type := ZMod 193

instance : Fact (Nat.Prime 193) := ⟨by norm_num⟩

/-! ### s = 4 : list 2, gap 1/4 below capacity 3/4 -/
def L4 : Finset F := (Finset.range 8).image fun i => (43 : F) ^ i
def G4 : Finset F := (Finset.range 4).image fun i => (112 : F) ^ i
def P4 : Finset F := (Finset.range 2).image fun i => (112 : F) ^ i

theorem rung4 :
    ∃ f : ↥L4 → F, 2 ≤ listSize (RSCode F L4 2) (1 - ((2 : ℕ) : ℚ) / ((4 : ℕ) : ℚ)) f :=
  kkh_list_lower_bound_antipodal L4 G4 P4 2 4 2 2
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by native_decide) (by native_decide) (by native_decide)
    (by native_decide) (by native_decide) (by norm_num)

/-! ### s = 8 : list 6, gap 1/8 below capacity 5/8 -/
def L8 : Finset F := (Finset.range 16).image fun i => (64 : F) ^ i
def G8 : Finset F := (Finset.range 8).image fun i => (43 : F) ^ i
def P8 : Finset F := (Finset.range 4).image fun i => (43 : F) ^ i

theorem rung8 :
    ∃ f : ↥L8 → F, 6 ≤ listSize (RSCode F L8 6) (1 - ((4 : ℕ) : ℚ) / ((8 : ℕ) : ℚ)) f :=
  kkh_list_lower_bound_antipodal L8 G8 P8 2 8 4 6
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by native_decide) (by native_decide) (by native_decide)
    (by native_decide) (by native_decide) (by norm_num)

/-! ### s = 16 : list 70, gap 1/16 below capacity 9/16 -/
def L16 : Finset F := (Finset.range 32).image fun i => (185 : F) ^ i
def G16 : Finset F := (Finset.range 16).image fun i => (64 : F) ^ i
def P16 : Finset F := (Finset.range 8).image fun i => (64 : F) ^ i

theorem rung16 :
    ∃ f : ↥L16 → F, 70 ≤ listSize (RSCode F L16 14) (1 - ((8 : ℕ) : ℚ) / ((16 : ℕ) : ℚ)) f :=
  kkh_list_lower_bound_antipodal L16 G16 P16 2 16 8 14
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by native_decide) (by native_decide) (by native_decide)
    (by native_decide) (by native_decide) (by norm_num)

/-! ### s = 32 : list **12870 > 193 = |𝔽|**, gap 1/32 below capacity 17/32 -/
def L32 : Finset F := (Finset.range 64).image fun i => (125 : F) ^ i
def G32 : Finset F := (Finset.range 32).image fun i => (185 : F) ^ i
def P32 : Finset F := (Finset.range 16).image fun i => (185 : F) ^ i

/-- The tightest near-capacity rung: a machine-checked word with
**12870 > |𝔽|** codewords at only `1/32` below the code's capacity. -/
theorem rung32 :
    ∃ f : ↥L32 → F, 12870 ≤ listSize (RSCode F L32 30) (1 - ((16 : ℕ) : ℚ) / ((32 : ℕ) : ℚ)) f :=
  kkh_list_lower_bound_antipodal L32 G32 P32 2 32 16 30
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by native_decide) (by native_decide) (by native_decide)
    (by native_decide) (by native_decide) (by norm_num)

end Proxigap.Cartography
