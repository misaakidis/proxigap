/-
# TerminalLean.Chain.PartA — the reduction's remaining items: A2, A4, A15, A16

**What this file says, in plain mathematics.**  `Filtration`, `MCA` and `List`
already carry most of CHAIN Part A — the grid dictionary (A1), antitonicity
(A3), span (A5), subtraction (A6), the certificate map (A7) and the collapse
(A13).  Four items were missing, and they are here.

### A2 · capacity is an integer

`δ*_x(𝒞,ε*) := max{δ ∈ {0,1/n,…,1} : ε_x(𝒞,δ) ≤ ε*}`.  Because the count is
**nonincreasing in the threshold `s`** (A3, `mcaBadCount_antitone`) and is
already inside any nonzero allowance at `s = n` (A4 below), the safe thresholds
form an up-set with a *least* element.  The challenge therefore asks for an
integer `s`, equivalently a rung `a` — and, per A3, *a resolution is two
adjacent entries of one monotone vector*: the least safe `s₀`, and `s₀ − 1`
where the allowance is exceeded.

### A4 · existence

`ε_mca(𝒞, 0) = 1/|𝔽|` exactly.  The `≤` half — all that A2 needs, and all that
discharges [ABF26]'s proviso "`|𝔽|` sufficiently large" — is one line from A7:
at `δ = 0` the only witness set is the whole domain, and a single set names at
most one bad challenge.  (The matching `≥` needs an explicit line and is not
proved here.)

### A15/A16 · the vacuity theorems

CHAIN's own summary: *"A15–A18 are not failed attempts but theorems that
constrain the method: the census must be **exact** and it must be
**algebraic**."*

* **A15** — the only domain-free bound is `|Bad| ≤ |Wit| ≤ C(n,s)`
  (`Filtration.ncard_certifiedSet_le_choose`), and at the answer point it
  exceeds the allowance by ~124 bits.  Machine-checked below at the instance.
* **A16** — the Fisher/Johnson double count needs `s²/n > s−1`; at every rate
  `≤ 1/2` the reverse holds, for every length.  **No design-theoretic argument
  can finish.**  Proved parametrically below.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.MCA
import TerminalLean.Instance
import Mathlib.Data.Nat.Choose.Basic

namespace TerminalLean.Chain

open TerminalLean

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### A4 — existence -/

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **A4 (the `≤` half).**  At `δ = 0` — threshold `s = n` — a line has at most
**one** bad challenge, so `ε_mca(𝒞,0) ≤ 1/|𝔽|`.

*Proof.*  A witness set of size `≥ n` is the whole domain, so the witness family
of A7 has at most one member; and by 331-A1 each member names at most one bad
challenge. ∎ -/
theorem mcaBadCount_full_le_one (C : Submodule F (ι → F)) (f₁ f₂ : ι → F) :
    mcaBadCount (C : Set (ι → F)) (Fintype.card ι) f₁ f₂ ≤ 1 := by
  classical
  refine le_trans (mcaBadCount_le_ncard_witness C _ f₁ f₂) ?_
  have hsub : {S : Finset ι | Fintype.card ι ≤ S.card ∧
      ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ ∧
      ∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)}
      ⊆ ({Finset.univ} : Set (Finset ι)) := by
    intro S hS
    have hle : S.card ≤ Fintype.card ι := by
      simpa [Finset.card_univ] using Finset.card_le_univ S
    exact Set.mem_singleton_iff.2 (Finset.eq_univ_of_card S (le_antisymm hle hS.1))
  calc _ ≤ ({Finset.univ} : Set (Finset ι)).ncard :=
        Set.ncard_le_ncard hsub (Set.finite_singleton _)
    _ = 1 := Set.ncard_singleton _

/-! ### A2 — capacity is an integer -/

/-- **A2/A3, abstractly.**  A nonincreasing `ℕ`-valued count that is within the
allowance somewhere has a *least* safe threshold, below which the allowance is
exceeded everywhere.  This is why "the largest `δ` such that …" is a
well-posed **integer** question on the grid, and why a resolution is two
adjacent entries of one monotone vector (A3). -/
theorem exists_least_safe_threshold (count : ℕ → ℕ)
    (allow n : ℕ) (hn : count n ≤ allow) :
    ∃ s₀, s₀ ≤ n ∧ count s₀ ≤ allow ∧ ∀ s, s < s₀ → allow < count s := by
  classical
  have hex : ∃ s, count s ≤ allow := ⟨n, hn⟩
  exact ⟨Nat.find hex, Nat.find_le hn, Nat.find_spec hex,
    fun s hs => not_le.1 (Nat.find_min hex hs)⟩

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **A2 · the capacity of a line is an integer.**  For any line of a linear
code and any allowance `≥ 1`, there is a least threshold `s₀ ≤ n` at which the
bad-challenge count is within the allowance; every smaller threshold exceeds it.
The capacity `δ* = 1 − s₀/n` is that grid point.

The allowance hypothesis `1 ≤ allow` is CHAIN A4's proviso `A ≥ 0`
(`ε* ≥ 1/|𝔽|`): below it no threshold at all is safe, and the capacity does
not exist. -/
theorem exists_capacity_threshold (C : Submodule F (ι → F)) (f₁ f₂ : ι → F)
    {allow : ℕ} (hallow : 1 ≤ allow) :
    ∃ s₀, s₀ ≤ Fintype.card ι ∧
      mcaBadCount (C : Set (ι → F)) s₀ f₁ f₂ ≤ allow ∧
      ∀ s, s < s₀ → allow < mcaBadCount (C : Set (ι → F)) s f₁ f₂ :=
  exists_least_safe_threshold _ allow (Fintype.card ι)
    (le_trans (mcaBadCount_full_le_one C f₁ f₂) hallow)

/-! ### A15 — the pigeonhole is vacuous -/

set_option maxRecDepth 8000 in
/-- **A15 · vacuity I.**  At the prize instance the *only* domain-free bound —
`|Bad| ≤ C(n, s)` (`Filtration.ncard_certifiedSet_le_choose`) — is
`C(256,130) ≈ 2^251.6`, while the allowance `ε*·|𝔽| = p/2^128` is below `2^128`
for every admissible `p`.  So the bound overshoots by more than 123 bits:
**at the answer point the pigeonhole says nothing.**

Stated against `2^128` rather than the nominal `2^A = 2^127`, so that it is
independent of where `p` sits in `(2^254, 2^256)`. -/
theorem pigeonhole_vacuous : 2 ^ 128 ≤ Nat.choose 256 130 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

/-- **A15 in the library's own terms.**  The pigeonhole bound *exceeds the
allowance* at the prize's answer threshold, for every admissible prime: it is
on the attack side of `WithinAllowance`, hence useless for safety. -/
theorem pigeonhole_exceedsAllowance (P : PrizeField) :
    P.ExceedsAllowance (Nat.choose 256 130) :=
  lt_of_lt_of_le P.upper
    (by calc (2 : ℕ) ^ 256 = 2 ^ 128 * 2 ^ 128 := by norm_num
      _ ≤ 2 ^ 128 * Nat.choose 256 130 := Nat.mul_le_mul_left _ pigeonhole_vacuous)

/-! ### A16 — overlap counting is vacuous, at every rate -/

/-- **A16 · vacuity II, parametrically.**  Non-correlation bounds the pairwise
intersection of two witnesses only by `s − 1`, while the Fisher/Johnson double
count needs `s²/n > s − 1`.  For **every** threshold `2 ≤ s ≤ n − 2` (`n ≥ 5`)
the *reverse* inequality holds:

`s² < n(s − 1)`.

So the double count's hypothesis fails outright — **no design-theoretic
argument can finish**, at any rate and any length.  This is CHAIN A16's "at
every rate", and the range is *sharp*: at `s = n − 1` the inequality reverses
(`(n−1)² > n(n−2)`).  The prize's answer threshold `s = 130`, `n = 256` is
comfortably inside.

(CHAIN A17 explains why: for random `s`-sets the expected overlap is exactly
`s²/n`, so at capacity the second moment forbids nothing.) -/
theorem overlap_counting_vacuous {n s : ℕ} (hn : 5 ≤ n) (hs : 2 ≤ s) (hsn : s + 2 ≤ n) :
    s * s < n * (s - 1) := by
  obtain ⟨t, rfl⟩ : ∃ t, s = t + 1 := ⟨s - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  rcases Nat.lt_or_ge t 2 with h | h
  · have ht : t = 1 := by omega
    subst ht
    omega
  · have hnt : t + 3 ≤ n := by omega
    nlinarith [Nat.mul_le_mul_right t hnt]

/-- **A16 at the prize instance**, as an instance of the parametric statement:
`s = 130`, `n = 256`, `16900 < 33024`. -/
theorem overlap_counting_vacuous_prize : 130 * 130 < 256 * (130 - 1) :=
  overlap_counting_vacuous (by norm_num) (by norm_num) (by norm_num)


/-! ### A12 — the answer point, parametrically

`Obligations.gridThreshold_attack/_answer` pin the prize's two radii to their
integer thresholds by arithmetic on `256`.  The dictionary behind them is
parametric, and CHAIN A12's `δ* = 1 − ρ − a/n` is one instance of it: *the grid
point whose threshold is `s` is the radius `(n − s)/n`.* -/

/-- **The grid dictionary, parametrically.**  On a domain of size `n`, the
radius `δ = (n − s)/n` is exactly the grid point with agreement threshold `s`.
(At `n = 0` both sides are `0`, since `ℚ`-division by zero is `0`.) -/
theorem gridThreshold_sub_div {ι : Type*} [Fintype ι] {n s : ℕ}
    (hn : Fintype.card ι = n) (hs : s ≤ n) :
    gridThreshold ι (((n : ℚ) - s) / n) = s := by
  have h : ((1 : ℚ) - ((n : ℚ) - s) / n) * (Fintype.card ι : ℚ) = ((s : ℕ) : ℚ) := by
    rw [hn]
    rcases Nat.eq_zero_or_pos n with rfl | hpos
    · have : s = 0 := by omega
      subst this
      norm_num
    · have hn0 : (n : ℚ) ≠ 0 := Nat.cast_ne_zero.2 (by omega)
      field_simp
      ring
  rw [gridThreshold, h, Nat.ceil_natCast]

/-- **A12 · the answer point, parametrically** (CHAIN: `δ* = 1 − ρ − a/n`,
*domain-free*).  With `κ = ρn` the dimension and `a` the rung, the radius
`1 − κ/n − a/n` is the grid point whose agreement threshold is `s = κ + a`.

The prize's two rows are the instances `a = 1` (`δ = 127/256`, `s = 129`) and
`a = 2` (`δ = 126/256`, `s = 130`), proved separately in `Obligations`. -/
theorem gridThreshold_answer_point {ι : Type*} [Fintype ι] {n κ a : ℕ}
    (hn : Fintype.card ι = n) (hs : κ + a ≤ n) :
    gridThreshold ι (1 - (κ : ℚ) / n - (a : ℚ) / n) = κ + a := by
  rcases Nat.eq_zero_or_pos n with rfl | hpos
  · -- the empty domain: both sides are `0`
    have hκ : κ = 0 := by omega
    have ha : a = 0 := by omega
    subst hκ; subst ha
    rw [gridThreshold, hn]
    norm_num
  · have hn0 : (n : ℚ) ≠ 0 := Nat.cast_ne_zero.2 (by omega)
    have hrw : (1 : ℚ) - (κ : ℚ) / n - (a : ℚ) / n = ((n : ℚ) - ((κ + a : ℕ) : ℚ)) / n := by
      push_cast
      field_simp
      ring
    rw [hrw, gridThreshold_sub_div hn hs]

end TerminalLean.Chain
