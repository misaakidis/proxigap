/-
Proxigap: free-orbit divisibility — the theorem that replaces the false P1.

`notes/zero_fiber_recursion.md` pre-registered **P1**: `gas ≡ 0 (mod s)`, on the
grounds that accidental subsets have trivial `μ_s`-stabiliser and so form orbits
of size exactly `s`.  **P1 is false** — falsified with 80,736 counterexamples.

The error was not the orbit argument but its *range*.  The `z = 0` fiber
stratifies by stabiliser, and the stratum with `stab = μ_e` is the same problem
one fold down (`zero_fiber_recursion.md`), contributing `T_e` members that form
free `μ_{s/e}`-orbits.  So the correct divisor is `s/e`, not `s`:

    gas  =  ∑_{e | gcd(j,s), e ≤ w}  T_e,      with  (s/e) ∣ T_e,

and `gas ≡ 0 (mod s)` only when `∑_{1<e≤w} T_e ≡ 0 (mod s)` — in particular
whenever every stratum with `1 < e ≤ w` is empty, which is what held at the small
parameters where P1 was "confirmed".  Verified: `(s/e) ∣ T_e` on 10/10 measured
strata, while `s ∣ T_e` fails on 6 of them.

**This module proves the divisibility step**: a finite group acting freely on a
finite type has order dividing that type's cardinality.  Orbits are exactly the
fibres of the orbit map, so it follows from `CondCount.card_sat`.

Standard axioms only.  Not root-wired.
-/
import Proxigap.CondensateCount
import Mathlib.GroupTheory.GroupAction.Basic
open MulAction Finset

/-- **Free-orbit divisibility.**  A finite group acting freely on a finite type
has order dividing the type's cardinality.  Orbits are the fibres of the orbit
map, so this is `CondCount.card_sat` with `d = |G|`. -/
theorem card_dvd_of_free {G α : Type*} [Group G] [Fintype G]
    [MulAction G α] [Fintype α] [DecidableEq α]
    (hfree : ∀ (a : α) (g : G), g • a = a → g = 1) :
    Fintype.card G ∣ Fintype.card α := by
  classical
  have hinj : ∀ x : α, Function.Injective (fun g : G => g • x) := by
    intro x g₁ g₂ h
    have h2 : (g₁⁻¹ * g₂) • x = x := by
      simp only at h
      rw [mul_smul, ← h, inv_smul_smul]
    have := hfree x _ h2
    have : g₂ = g₁ := by
      have := congrArg (g₁ * ·) this
      simpa [mul_assoc] using this
    exact this.symm
  have hfib : ∀ q : orbitRel.Quotient G α,
      #{a | (Quotient.mk'' a : orbitRel.Quotient G α) = q} = Fintype.card G := by
    intro q
    have hset : ({a | (Quotient.mk'' a : orbitRel.Quotient G α) = q} : Finset α)
        = (univ : Finset G).image (fun g => g • q.out) := by
      ext a
      simp only [mem_filter, mem_univ, true_and, mem_image]
      rw [← orbitRel.Quotient.mem_orbit,
        orbitRel.Quotient.orbit_eq_orbit_out q Quotient.out_eq', mem_orbit_iff]
    rw [hset, card_image_of_injective _ (hinj q.out), card_univ]
  have hu : Proxigap.CondCount.sat (fun a : α => (Quotient.mk'' a : orbitRel.Quotient G α))
      (univ : Finset (orbitRel.Quotient G α)) = univ := by
    ext a; simp [Proxigap.CondCount.sat]
  have key := Proxigap.CondCount.card_sat hfib (univ : Finset (orbitRel.Quotient G α))
  rw [hu, card_univ, card_univ] at key
  exact ⟨_, key⟩
