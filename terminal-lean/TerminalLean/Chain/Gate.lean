/-
# TerminalLean.Chain.Gate — THE_PROOF §8: the row law and the window law

**What this file says, in plain mathematics.**  `THE_PROOF.md` §8 ("*the gate:
the staircase is Lucas*") turns the question "*which strata are alive?*" into
one Pascal row:

> **Row law.**  Alive readouts at mass `m` are the odd entries of row `m−1`;
> trailing-ones `(m−1) = v₂(m)`, so they form runs of length **exactly**
> `2^{v₂(m)}`.
>
> **Window law.**  The rung-`a` window — `a` consecutive readouts — is fully
> alive **iff `2^{⌈log₂a⌉} ∣ m`**, iff the mass folds cleanly `⌈log₂a⌉` times.

Both are proved here, from `Chain/Lucas.odd_choose_iff` (`C(m,j)` is odd iff
every bit of `j` is a bit of `m`) plus two bit computations about `m − 1`:

| THE_PROOF | statement | Lean |
|---|---|---|
| §8 row law, ⇐ | a run of length `2^{v₂(m)}` starts at `0` | `alive_run` |
| §8 row law, ⇒ | no run is longer | `le_two_pow_of_run` |
| §8 row law | the two together | `run_law` |
| **§8 window law** | a rung-`a` window is alive iff `2^{⌈log₂a⌉} ∣ m` | `window_law` |

**The mechanism.**  `m = 2^v·q` with `q` odd, so `m − 1` has bits `0 … v−1` set
and bit `v` **clear**.  Alive indices are the submasks of `m − 1`; the free low
bits give a run of length `2^v`, and bit `v` stops it — because among any
`2^v + 1` consecutive integers one has bit `v` set, and `(d + 2^v)/2^v` is
`d/2^v + 1`, of the opposite parity.  *That single clear bit is the gate.*

**Why the chain wants it.**  §9's staircase is `β(a,n) = β_free(n/2^{⌈log₂a⌉}) +
O(1)`: the gap pins `⌈log₂a⌉` mass digits, each pinned digit halving the census.
The window law is what says *which* `a` can be pinned at a given mass — the
`v₂`-lattice that carries the census, and the reason the answer sits at a
bracket-entry rung `a^* = 2^{s^*−1}+1`.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Lucas
import Mathlib.Data.Nat.Log

namespace TerminalLean.Chain

/-! ### The two bits of `m − 1` -/

private theorem sub_one_div_pow {P k : ℕ} (hP : 0 < P) (hk : 0 < k) :
    (P * k - 1) / P = k - 1 := by
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have h : P * (k' + 1) - 1 = (P - 1) + P * k' := by
    have hmul : P * (k' + 1) = P * k' + P := by ring
    omega
  rw [h, Nat.add_mul_div_left _ _ hP, Nat.div_eq_of_lt (by omega)]
  omega

/-- Below the 2-adic valuation, every bit of `m − 1` is **set**: `m` ends in `v`
zeros, so `m − 1` ends in `v` ones. -/
theorem testBit_sub_one_of_lt {m v i : ℕ} (hm : 0 < m) (hv : 2 ^ v ∣ m) (hi : i < v) :
    (m - 1).testBit i = true := by
  have hdvd : 2 ^ (i + 1) ∣ m := dvd_trans (pow_dvd_pow 2 (by omega)) hv
  obtain ⟨k, hk⟩ : ∃ k, m = 2 ^ i * k := (dvd_trans (pow_dvd_pow 2 (by omega : i ≤ v)) hv)
  have hkpos : 0 < k := by
    rcases Nat.eq_zero_or_pos k with rfl | h
    · simp at hk; omega
    · exact h
  have hkeven : 2 ∣ k := by
    obtain ⟨c, hc⟩ := hdvd
    have : 2 ^ i * k = 2 ^ i * (2 * c) := by rw [← hk, hc]; ring
    exact ⟨c, Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos i) this⟩
  rw [Nat.testBit_eq_decide_div_mod_eq, hk]
  rw [sub_one_div_pow (Nat.two_pow_pos i) hkpos]
  simp only [decide_eq_true_eq]
  omega

/-- At the 2-adic valuation the bit of `m − 1` is **clear** — the gate. -/
theorem testBit_sub_one_self {m v : ℕ} (hm : 0 < m) (hv : 2 ^ v ∣ m)
    (hv' : ¬ 2 ^ (v + 1) ∣ m) : (m - 1).testBit v = false := by
  obtain ⟨q, hq⟩ := hv
  have hqpos : 0 < q := by
    rcases Nat.eq_zero_or_pos q with rfl | h
    · simp at hq; omega
    · exact h
  have hqodd : ¬ 2 ∣ q := by
    rintro ⟨c, rfl⟩
    exact hv' ⟨c, by rw [hq]; ring⟩
  rw [Nat.testBit_eq_decide_div_mod_eq, hq]
  rw [sub_one_div_pow (Nat.two_pow_pos v) hqpos]
  simp only [decide_eq_false_iff_not]
  omega

/-! ### The row law -/

/-- **Row law, the run exists** (THE_PROOF §8).  At mass `m` with `2^v ∣ m`, the
first `2^v` readouts are all alive: `C(m−1, t)` is odd for every `t < 2^v`.
*The low `v` bits of `m − 1` are free.* -/
theorem alive_run {m v : ℕ} (hm : 0 < m) (hv : 2 ^ v ∣ m) {t : ℕ} (ht : t < 2 ^ v) :
    Odd ((m - 1).choose t) := by
  rw [odd_choose_iff]
  intro i hi
  refine testBit_sub_one_of_lt hm hv ?_
  by_contra hcon
  have : t < 2 ^ i := lt_of_lt_of_le ht (Nat.pow_le_pow_right (by norm_num) (by omega))
  rw [Nat.testBit_eq_false_of_lt this] at hi
  exact Bool.false_ne_true hi

/-- **Row law, no longer run** (THE_PROOF §8).  A run of `a` consecutive alive
readouts forces `a ≤ 2^{v₂(m)}`: bit `v` of `m − 1` is clear, while among any
`2^v + 1` consecutive integers one has bit `v` set. -/
theorem le_two_pow_of_run {m a v d : ℕ} (hm : 0 < m) (hv : 2 ^ v ∣ m)
    (hv' : ¬ 2 ^ (v + 1) ∣ m) (hrun : ∀ t < a, Odd ((m - 1).choose (d + t))) :
    a ≤ 2 ^ v := by
  by_contra hcon
  rw [Nat.not_le] at hcon
  -- the two ends `d` and `d + 2^v` are both in the run
  have h0 := (odd_choose_iff (m - 1) (d + 0)).1 (hrun 0 (by omega))
  have h1 := (odd_choose_iff (m - 1) (d + 2 ^ v)).1 (hrun (2 ^ v) hcon)
  have hclear := testBit_sub_one_self hm hv hv'
  -- both must have bit `v` clear …
  have hb0 : d.testBit v = false := by
    by_cases h : d.testBit v = true
    · exact absurd (h0 v (by simpa using h)) (by rw [hclear]; simp)
    · simpa using h
  have hb1 : (d + 2 ^ v).testBit v = false := by
    by_cases h : (d + 2 ^ v).testBit v = true
    · exact absurd (h1 v h) (by rw [hclear]; simp)
    · simpa using h
  -- … but `(d + 2^v)/2^v = d/2^v + 1`, so their parities differ
  rw [Nat.testBit_eq_decide_div_mod_eq] at hb0 hb1
  rw [Nat.add_div_right _ (Nat.two_pow_pos v)] at hb1
  simp only [decide_eq_false_iff_not] at hb0 hb1
  omega

/-- **The row law** (THE_PROOF §8): the alive readouts at mass `m` come in runs
of length **exactly** `2^{v₂(m)}`. -/
theorem run_law {m a v : ℕ} (hm : 0 < m) (hv : 2 ^ v ∣ m) (hv' : ¬ 2 ^ (v + 1) ∣ m) :
    (∃ d, ∀ t < a, Odd ((m - 1).choose (d + t))) ↔ a ≤ 2 ^ v := by
  constructor
  · rintro ⟨d, hd⟩
    exact le_two_pow_of_run hm hv hv' hd
  · intro ha
    exact ⟨0, fun t ht => by
      simpa using alive_run hm hv (lt_of_lt_of_le ht ha)⟩

/-! ### The window law -/

/-- `2^k ∣ m` exactly below the valuation. -/
private theorem pow_dvd_iff_le {m v k : ℕ} (hv : 2 ^ v ∣ m) (hv' : ¬ 2 ^ (v + 1) ∣ m) :
    2 ^ k ∣ m ↔ k ≤ v := by
  constructor
  · intro hk
    by_contra hcon
    exact hv' (dvd_trans (pow_dvd_pow 2 (by omega)) hk)
  · intro hk
    exact dvd_trans (pow_dvd_pow 2 hk) hv

/-- **The window law** (THE_PROOF §8).  A rung-`a` window — `a` consecutive
readouts — is fully alive **iff the mass folds cleanly `⌈log₂a⌉` times**:

`(∃ d, ∀ t < a, C(m−1, d+t) odd) ↔ 2^{⌈log₂ a⌉} ∣ m`.

*Lucas runs and carry-free renormalization are the same condition in two
charts.* -/
theorem window_law {m a v : ℕ} (hm : 0 < m) (hv : 2 ^ v ∣ m) (hv' : ¬ 2 ^ (v + 1) ∣ m) :
    (∃ d, ∀ t < a, Odd ((m - 1).choose (d + t))) ↔ 2 ^ Nat.clog 2 a ∣ m := by
  rw [run_law hm hv hv', pow_dvd_iff_le hv hv', Nat.clog_le_iff_le_pow (by norm_num)]


/-! ### The sign law and the corner-carry law

Two more rows of §8, both corollaries of what is already here. -/

/-- **The sign law** (THE_PROOF §8).  At an **even** mass the sign bit
`C(m−2, d−1)` forces the elimination index `d` to be **odd**: `m − 2` is even,
so its bit `0` is clear, so no submask of it has bit `0` set.

*"The live eliminations are exactly the odd-`d` ones."* -/
theorem sign_law {m d : ℕ} (hm : 2 ∣ m) (hd : 1 ≤ d) (halive : Odd ((m - 2).choose (d - 1))) :
    Odd d := by
  rw [odd_choose_iff] at halive
  rcases Nat.even_or_odd d with he | ho
  · -- `d` even ⟹ `d − 1` odd ⟹ bit `0` of `d − 1` is set, which `m − 2` cannot match
    exfalso
    have hb : (d - 1).testBit 0 = true := by
      rw [Nat.testBit_zero]
      rw [Nat.even_iff] at he
      simp only [decide_eq_true_eq]
      omega
    have := halive 0 hb
    rw [Nat.testBit_zero] at this
    simp only [decide_eq_true_eq] at this
    obtain ⟨c, hc⟩ := hm
    omega
  · exact ho

/-- **The corner-carry law** (THE_PROOF §8).  At a corner — mass equal to rung —
the window is alive **iff the rung is a power of two**: `2^{⌈log₂a⌉} ∣ a` forces
`a = 2^{⌈log₂a⌉}`.  *"A corner `m = a` is carry-free iff `a = 2^k`."*

An immediate corollary of the window law, at `m = a`. -/
theorem corner_carry_free {a v : ℕ} (ha : 0 < a) (hv : 2 ^ v ∣ a) (hv' : ¬ 2 ^ (v + 1) ∣ a) :
    (∃ d, ∀ t < a, Odd ((a - 1).choose (d + t))) ↔ ∃ k, a = 2 ^ k := by
  rw [window_law ha hv hv']
  constructor
  · intro hdvd
    refine ⟨Nat.clog 2 a, le_antisymm ?_ (Nat.le_of_dvd ha hdvd)⟩
    exact Nat.le_pow_clog (by norm_num) a
  · rintro ⟨k, rfl⟩
    rw [Nat.clog_pow 2 k (by norm_num)]


/-! ### The answer rung is a bracket entry

THE_PROOF §9 puts the answer at `a^* = 2^{s^*−1}+1` — the *first* rung of its
dyadic bracket.  That is exactly the statement `⌈log₂a^*⌉ = s^*`, and through
the window law it says: **at the answer rung the mass must fold cleanly `s^*`
times.** -/

/-- `⌈log₂(2^{s−1}+1)⌉ = s`: the bracket-entry rung is the first one needing
`s` folds. -/
theorem clog_bracket_entry {s : ℕ} (hs : 1 ≤ s) : Nat.clog 2 (2 ^ (s - 1) + 1) = s := by
  refine le_antisymm ?_ ?_
  · rw [Nat.clog_le_iff_le_pow (by norm_num)]
    have : (2 : ℕ) ^ (s - 1) + 1 ≤ 2 ^ (s - 1) + 2 ^ (s - 1) := by
      have : 1 ≤ (2 : ℕ) ^ (s - 1) := Nat.one_le_two_pow
      omega
    calc (2 : ℕ) ^ (s - 1) + 1 ≤ 2 ^ (s - 1) + 2 ^ (s - 1) := this
      _ = 2 ^ (s - 1 + 1) := by ring
      _ = 2 ^ s := by rw [show s - 1 + 1 = s by omega]
  · have hlt : (2 : ℕ) ^ (s - 1) < 2 ^ (s - 1) + 1 := by omega
    have := (Nat.lt_clog_iff_pow_lt (by norm_num : 1 < 2)).2 hlt
    omega

/-- **The answer rung's gate** (THE_PROOF §8 ∘ §9).  At the bracket-entry rung
`a^* = 2^{s−1}+1` the window law reads: the rung-`a^*` window is fully alive
**iff `2^s ∣ m`** — the mass must fold cleanly `s` times, one more than the
previous bracket demands. -/
theorem answer_rung_window {m s v : ℕ} (hs : 1 ≤ s) (hm : 0 < m) (hv : 2 ^ v ∣ m)
    (hv' : ¬ 2 ^ (v + 1) ∣ m) :
    (∃ d, ∀ t < 2 ^ (s - 1) + 1, Odd ((m - 1).choose (d + t))) ↔ 2 ^ s ∣ m := by
  rw [window_law hm hv hv', clog_bracket_entry hs]

end TerminalLean.Chain
