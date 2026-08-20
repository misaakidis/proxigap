/-
# TerminalLean.Chain.Crystal — B15 and B16: the antipodal enumerator

**What this file says, in plain mathematics.**  CHAIN B15's content is two
statements, and the file states the second one as a constant it never proves:

1. **containment** — every antipodal (cell-closed) configuration lies in
   **every** odd family;
2. **the count** — there are exactly `C(h, m/2)` of them.

Together: `Ξ₀ = C(h, m/2) ≤ |ℱ_j|` for every odd `j`, so *the family census is
tight from below and no argument can push the family count down*.

`C(h, m/2)` is the one constant the chain uses everywhere — it is C9's census
row, C7's budget denominator, C10's `n_max` edge, and the normalizer of the
image budget — so it is worth having in-file rather than quoted.

**Why it is cheap here.**  In the `K × Bool` model of `Chain/Carry`, a
cell-closed configuration is *literally* `fullCells P` for a set of cells `P`;
the count is then the bijection `T ↔ pairedCells T` onto the `r`-subsets of
cells, and the containment is `esymmOn_fullCells` read at an odd index (a full
cell contributes only even powers, B13).  Both are a few lines, because the
model already knows what a cell is.

**B16** is then one rewrite: cell-closed *witnesses* number `C(h, s/2)` and
cell-closed *supports* `C(h, m/2)`, and `s/2 + m/2 = h` makes these the same
integer.  What the file states twice under two names is one constant.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.CarryCount
import TerminalLean.Chain.Digital

namespace TerminalLean.Chain

open Finset

variable {K : Type*} [DecidableEq K] [Fintype K] {R : Type*} [CommRing R]

/-! ### The crystal: cell-closed configurations -/

/-- The **antipodal family** (CHAIN's *crystal*) at size `2r`: the
configurations with no unpaired point — carry grade `t = 0`. -/
def crystal (r : ℕ) : Finset (Finset (K × Bool)) :=
  (Finset.univ.powersetCard (2 * r)).filter fun T => unpairedPart T = ∅

theorem mem_crystal {r : ℕ} {T : Finset (K × Bool)} :
    T ∈ crystal r ↔ T.card = 2 * r ∧ unpairedPart T = ∅ := by
  rw [crystal, Finset.mem_filter, Finset.mem_powersetCard]
  exact ⟨fun h => ⟨h.1.2, h.2⟩, fun h => ⟨⟨Finset.subset_univ _, h.1⟩, h.2⟩⟩

/-- A cell-closed configuration **is** its paired part, doubled. -/
theorem fullCells_pairedCells_of_crystal {r : ℕ} {T : Finset (K × Bool)}
    (hT : T ∈ crystal r) : fullCells (pairedCells T) = T := by
  have h := union_decomp T
  rw [(mem_crystal.1 hT).2, Finset.union_empty] at h
  exact h

/-- **B15, the count.**  `Ξ₀ = C(h, m/2)`: there are exactly `C(h, r)`
cell-closed configurations of size `2r`, one for each `r`-set of cells. -/
theorem card_crystal (r : ℕ) :
    (crystal r : Finset (Finset (K × Bool))).card = Nat.choose (Fintype.card K) r := by
  classical
  have hpc : ((Finset.univ : Finset K).powersetCard r).card = Nat.choose (Fintype.card K) r := by
    rw [Finset.card_powersetCard, Finset.card_univ]
  rw [← hpc]
  refine Finset.card_nbij' pairedCells fullCells ?_ ?_ ?_ ?_
  · -- a cell-closed configuration has exactly `r` paired cells
    intro T hT
    obtain ⟨hcard, hemp⟩ := mem_crystal.1 (by simpa using hT)
    have hd := card_decomp T
    rw [hemp, Finset.card_empty] at hd
    rw [Finset.mem_coe, Finset.mem_powersetCard]
    exact ⟨Finset.subset_univ _, by omega⟩
  · -- doubling an `r`-set of cells gives a cell-closed configuration of size `2r`
    intro P hP
    rw [Finset.mem_coe, Finset.mem_powersetCard] at hP
    rw [Finset.mem_coe, mem_crystal]
    refine ⟨by rw [card_fullCells, hP.2], ?_⟩
    have : fullCells P ∪ (∅ : Finset (K × Bool)) = fullCells P := Finset.union_empty _
    have h := unpairedPart_union (P := P) (U := (∅ : Finset (K × Bool)))
      (by intro p hp; simp at hp) (by intro p hp; simp at hp)
    rwa [this] at h
  · intro T hT
    exact fullCells_pairedCells_of_crystal (by simpa using hT)
  · intro P _
    have : fullCells P ∪ (∅ : Finset (K × Bool)) = fullCells P := Finset.union_empty _
    have h := pairedCells_union (P := P) (U := (∅ : Finset (K × Bool)))
      (by intro p hp; simp at hp)
    rwa [this] at h

/-! ### B15, the containment -/

variable [DecidableEq R]

/-- The index-`j` family in the cell model. -/
noncomputable def cellFamily (β : K → R) (m j : ℕ) : Finset (Finset (K × Bool)) :=
  (Finset.univ.powersetCard m).filter fun T => esymmOn (ptOf β) T j = 0

/-- **B15, the containment.**  Every cell-closed configuration lies in **every**
odd family — because a full cell contributes only even powers of `z` (B13), so
the odd coefficients of `E_T` vanish identically.  No hypothesis on `β`, no
characteristic assumption: in this model it is a parity fact. -/
theorem crystal_subset_cellFamily (β : K → R) (r i : ℕ) :
    crystal r ⊆ cellFamily β (2 * r) (2 * i + 1) := by
  intro T hT
  obtain ⟨hcard, -⟩ := mem_crystal.1 hT
  rw [cellFamily, Finset.mem_filter, Finset.mem_powersetCard]
  refine ⟨⟨Finset.subset_univ _, hcard⟩, ?_⟩
  rw [← fullCells_pairedCells_of_crystal hT, esymmOn_fullCells, if_neg (by omega)]

/-- **B15, complete.**  `Ξ₀ = C(h, m/2) ≤ |ℱ_j|` for every odd `j`:

*the family census is tight from below, and no argument can push the family
count down.*

Containment (`crystal_subset_cellFamily`) and count (`card_crystal`) composed —
which is what CHAIN B15 asserts and what C7's budget, C9's census row and
C10's `n_max` edge all rest on. -/
theorem card_crystal_le_cellFamily (β : K → R) (r i : ℕ) :
    Nat.choose (Fintype.card K) r ≤ (cellFamily β (2 * r) (2 * i + 1)).card := by
  rw [← card_crystal r]
  exact Finset.card_le_card (crystal_subset_cellFamily β r i)

/-! ### B16 — one constant, two names -/

/-- **B16.**  Cell-closed *witnesses* and cell-closed *supports* are
complementary, so `C(h, s/2) = C(h, m/2)`: the two constants the file carries
under two names are one integer.  Here it is the complement bijection on cells,
`P ↦ Pᶜ`, counted through `card_crystal`. -/
theorem card_crystal_compl {r : ℕ} (hr : r ≤ Fintype.card K) :
    (crystal (Fintype.card K - r) : Finset (Finset (K × Bool))).card
      = (crystal r : Finset (Finset (K × Bool))).card := by
  rw [card_crystal, card_crystal, Nat.choose_symm hr]

/-! ### Reduction only *adds* solutions — the prime-side risk is one-directional

Because `crystal_subset_cellFamily` needs **no hypothesis on the ring**, it holds
over `𝔽_p` verbatim (`μ_n ⊆ 𝔽_p^×` with `n ∣ p−1` gives `x^{c+h} = −x^c`, which
is all B13 uses).  Together with `cellFamily_subset_map` below — a vanishing in
`ℤ[ζ_n]` reduces to a vanishing mod `𝔭` — the two bounds on the mod-`p` family
are **asymmetric**:

```text
  LOWER   |ℱ_j^(p)| ≥ |ℱ_j^(0)| ≥ Ξ₀ = C(h, m/2)     unconditional, no cleanness
  UPPER   |ℱ_j^(p)| ≤ |ℱ_j^(0)|                       only under cleanness
```

Safety needs the **upper** one.  So the whole prime-side risk points one way, and
K3's operative content is *"no **new** solutions mod `𝔭`"* — a strictly stronger
reading than "the reduction is faithful", and the one that matters: an accident
that *adds* family members is dangerous and is invisible to C4's weight floor,
while one that *removes* image values is harmless (and coexists with primes that
are clean in C2's sense).

The lower bound is therefore a **free correctness test**: any census measurement
coming in below `C(h, m/2)` at an odd pencil is a bug, in the code or in the
model.  *(Checked at `n = 16`, `κ = 4`, `m = 10`: crystal `C(8,5) = 56`,
char-0 `|ℱ₁| = 56` — the family **is** the crystal there — and the rows for
`p = 17, 97, 193, 257` are `472, 136, 72, 56`, the last attaining the bound.
No entry, at any index or prime, falls below characteristic zero.)* -/

omit [DecidableEq K] [Fintype K] [DecidableEq R] in
theorem ptOf_map {S : Type*} [CommRing S] (φ : R →+* S) (β : K → R) (p : K × Bool) :
    φ (ptOf β p) = ptOf (fun k => φ (β k)) p := by
  obtain ⟨k, b⟩ := p
  cases b <;> simp [ptOf]

omit [DecidableEq K] in
/-- **Reduction adds, never removes.**  A ring homomorphism carries solutions to
solutions, so the family can only grow: `ℱ_j(β) ⊆ ℱ_j(φ ∘ β)`.  With
`φ : ℤ[ζ_n] ↠ 𝔽_p` this is the unconditional half of the prime-side
comparison — no cleanness, no genericity, no hypothesis on `p`. -/
theorem cellFamily_subset_map {S : Type*} [CommRing S] [DecidableEq S] (φ : R →+* S)
    (β : K → R) (m j : ℕ) :
    cellFamily β m j ⊆ cellFamily (fun k => φ (β k)) m j := by
  intro T hT
  rw [cellFamily, Finset.mem_filter] at hT ⊢
  refine ⟨hT.1, ?_⟩
  have hfun : (fun c => φ (ptOf β c)) = ptOf (fun k => φ (β k)) := funext (ptOf_map φ β)
  have h := esymmOn_map φ (ptOf β) T j
  rw [hfun, hT.2, map_zero] at h
  exact h.symm

omit [DecidableEq K] in
theorem card_cellFamily_le_map {S : Type*} [CommRing S] [DecidableEq S] (φ : R →+* S)
    (β : K → R) (m j : ℕ) :
    (cellFamily β m j).card ≤ (cellFamily (fun k => φ (β k)) m j).card :=
  Finset.card_le_card (cellFamily_subset_map φ β m j)

omit [DecidableEq R] in
/-- **The unconditional lower bound, after reduction.**  `Ξ₀ = C(h, m/2)` bounds
the family below over the *target* ring too — the crystal survives any
reduction, so no cleanness hypothesis is needed on this side.  This is the free
correctness test described above. -/
theorem card_crystal_le_cellFamily_map {S : Type*} [CommRing S] [DecidableEq S]
    (φ : R →+* S) (β : K → R) (r i : ℕ) :
    Nat.choose (Fintype.card K) r ≤ (cellFamily (fun k => φ (β k)) (2 * r) (2 * i + 1)).card :=
  card_crystal_le_cellFamily _ r i

end TerminalLean.Chain
