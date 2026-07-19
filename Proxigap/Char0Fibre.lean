/-
Proxigap: the `180` and the `20` — fibres over multisets with repeated elements.

`Proxigap/Char0Count.lean` reduces `E_ℂ + 45s² = 15s³ + 40s` to the fibre count
`720 / 180 / 20`.  `FibreCount.card_fibreN_injective` supplies the `720` (six
distinct items, so the fibre is `6!`).  The other two are **multinomial**, not
factorial — `6!/(2!2!1!1!) = 180` and `6!/(3!3!) = 20` — and Mathlib has
`Nat.multinomial` but no "number of orderings of a multiset" theorem to cite.

Rather than prove that theorem, note the fibre size depends only on the
*multiplicity profile*, not on which elements carry it.  So:

* `card_fibreOver_map` — the fibre is invariant under an embedding of the value
  type, by the bijection `x ↦ f ∘ x` (surjective because every entry of a tuple
  in the fibre lies in `M.map f`, hence in the image of `f`);
* the two counts are `decide`d once on the smallest type carrying the profile —
  `Bool` for `3+3` (`2^6 = 64` tuples) and `Bool × Bool` for `2+2+1+1`
  (`4^6 = 4096`);
* `card_fibre_pairMultiset_*` transports them to `Elt h` for any `h`.

**Status.**  Builds; zero `sorry`.  All three fibre values are now proved.
-/
import Proxigap.Char0Count

namespace Proxigap

open Finset

variable {α β : Type*} [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β]

/-- The set of `n`-tuples with a prescribed multiset. -/
def fibreOver (n : ℕ) (M : Multiset α) : Finset (Fin n → α) :=
  univ.filter (fun x => triN x = M)

theorem mem_fibreOver {n : ℕ} {M : Multiset α} {x : Fin n → α} :
    x ∈ fibreOver n M ↔ triN x = M := by simp [fibreOver]

/-- Composing a tuple with `f` maps its multiset by `f`. -/
theorem triN_comp {n : ℕ} (f : α → β) (x : Fin n → α) :
    triN (f ∘ x) = (triN x).map f := by
  rw [triN, triN, Multiset.map_map]

/-- **The fibre depends only on the multiplicity profile.**  An embedding of the
value type does not change the count. -/
theorem card_fibreOver_map (n : ℕ) (f : α ↪ β) (M : Multiset α) :
    (fibreOver n (M.map f)).card = (fibreOver n M).card := by
  classical
  refine (Finset.card_bij (fun x _ => (f ∘ x : Fin n → β)) ?_ ?_ ?_).symm
  · intro x hx
    rw [mem_fibreOver] at hx ⊢
    rw [triN_comp, hx]
  · intro x _ y _ hxy
    funext i
    exact f.injective (congrFun hxy i)
  · intro y hy
    rw [mem_fibreOver] at hy
    have hmem : ∀ i, ∃ a, f a = y i := by
      intro i
      have hy' : y i ∈ M.map f := hy ▸ entry_mem_triN y i
      obtain ⟨a, _, ha⟩ := Multiset.mem_map.mp hy'
      exact ⟨a, ha⟩
    choose x hx using hmem
    have hfx : (f ∘ x : Fin n → β) = y := funext hx
    refine ⟨x, ?_, hfx⟩
    rw [mem_fibreOver]
    apply Multiset.map_injective f.injective
    rw [← triN_comp, hfx, hy]

/-! ### The two counts, decided on the smallest type carrying the profile -/

/-- `6!/(3!3!) = 20`. -/
theorem card_fibreOver_33 :
    (fibreOver 6 (Multiset.replicate 3 true + Multiset.replicate 3 false)).card = 20 := by
  decide

set_option maxRecDepth 100000 in
/-- `6!/(2!2!1!1!) = 180`. -/
theorem card_fibreOver_2211 :
    (fibreOver 6 (Multiset.replicate 2 (true, true) + {(false, true)}
      + (Multiset.replicate 2 (true, false) + {(false, false)}))).card = 180 := by
  decide

/-! ### Transport to `pairMultiset` -/

/-- The tripled case: `pairMultiset` of a constant `y`. -/
theorem pairMultiset_const {h : ℕ} (u : Fin h) :
    pairMultiset (fun _ : Fin 3 => u)
      = Multiset.replicate 3 (u, true) + Multiset.replicate 3 (u, false) := by
  simp [pairMultiset, Multiset.map_const']

/-- **The tripled case: `20`.** -/
theorem card_fibre_pairMultiset_const {h : ℕ} (u : Fin h) :
    (fibreOver 6 (pairMultiset (fun _ : Fin 3 => u))).card = 20 := by
  classical
  have hf : Function.Injective (fun b : Bool => ((u, b) : Elt h)) :=
    fun a b hab => congrArg Prod.snd hab
  let e : Bool ↪ Elt h := ⟨_, hf⟩
  have hmap : (Multiset.replicate 3 true + Multiset.replicate 3 false).map e
      = pairMultiset (fun _ : Fin 3 => u) := by
    rw [pairMultiset_const]
    simp [e, Multiset.map_replicate]
  rw [← hmap, card_fibreOver_map 6 e, card_fibreOver_33]

/-- The doubled case: `pairMultiset` of `![u, u, v]`. -/
theorem pairMultiset_two {h : ℕ} (u v : Fin h) :
    pairMultiset ![u, u, v]
      = (Multiset.replicate 2 (u, true) + {(v, true)})
        + (Multiset.replicate 2 (u, false) + {(v, false)}) := by
  simp [pairMultiset, Multiset.replicate]
  rfl

/-- **The doubled case: `180`.** -/
theorem card_fibre_pairMultiset_two {h : ℕ} {u v : Fin h} (huv : u ≠ v) :
    (fibreOver 6 (pairMultiset ![u, u, v])).card = 180 := by
  classical
  have hf : Function.Injective
      (fun p : Bool × Bool => ((if p.1 then u else v, p.2) : Elt h)) := by
    rintro ⟨a1, a2⟩ ⟨b1, b2⟩ hab
    have h2 : a2 = b2 := congrArg Prod.snd hab
    have h1 : (if a1 then u else v) = (if b1 then u else v) := congrArg Prod.fst hab
    have : a1 = b1 := by
      cases a1 <;> cases b1 <;> simp_all
    simp [this, h2]
  let e : Bool × Bool ↪ Elt h := ⟨_, hf⟩
  have hmap : ((Multiset.replicate 2 (true, true) + {(false, true)})
      + (Multiset.replicate 2 (true, false) + {(false, false)})).map e
      = pairMultiset ![u, u, v] := by
    rw [pairMultiset_two]
    simp [e, Multiset.map_replicate]
  rw [← hmap, card_fibreOver_map 6 e, card_fibreOver_2211]

/-! ### The injective case, in the same idiom

`FibreCount.card_fibreN_injective` gives `n!` for an injective tuple; here it is
phrased against `fibreOver (pairMultiset y)` so that all three cases read
uniformly.  The witness is `pairMultiset y` listed in its grouped order. -/

/-- The grouped listing of `pairMultiset y`. -/
def pairTuple {h : ℕ} (y : Fin 3 → Fin h) : Fin 6 → Elt h :=
  ![(y 0, true), (y 1, true), (y 2, true), (y 0, false), (y 1, false), (y 2, false)]

theorem triN_pairTuple {h : ℕ} (y : Fin 3 → Fin h) :
    triN (pairTuple y) = pairMultiset y := rfl

theorem pairTuple_injective {h : ℕ} {y : Fin 3 → Fin h} (hy : Function.Injective y) :
    Function.Injective (pairTuple y) := by
  intro i j hij
  fin_cases i <;> fin_cases j <;>
    simp_all [pairTuple] <;>
    exact absurd (hy hij) (by decide)

/-- **The three-distinct case: `720`.** -/
theorem card_fibre_pairMultiset_injective {h : ℕ} {y : Fin 3 → Fin h}
    (hy : Function.Injective y) :
    (fibreOver 6 (pairMultiset y)).card = 720 := by
  have h1 : fibreOver 6 (pairMultiset y) = fibreN (pairTuple y) := by
    rw [fibreOver, fibreN, triN_pairTuple]
  rw [h1, card_fibreN_injective (pairTuple_injective hy)]
  rfl

/-! ### Summary

    injective y  (three distinct pair-types)   →  720
    two-equal y  (one doubled)                 →  180
    constant y   (one tripled)                 →   20

which, divided by the `6 / 3 / 1` many `y` naming the same multiset, is the
`120 / 60 / 20` of `Char0Count.E_closed_form_of_split`'s hypothesis.

**What is still open** is therefore no longer a fibre value but the same
*assembly* step `D3Assembly` performs for `D₃`: summing `#fibreOver (triN x)`
over `Balanced h` and splitting by the type of `y`.  The extra wrinkle relative
to `D₃` is that here the sum is over `y`, not over `x`, so the `6 / 3 / 1`
overcount has to be divided out explicitly. -/

end Proxigap
