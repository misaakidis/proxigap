/-
# TerminalLean.Obligations — the terminal proof chain, T1–T5

**What this file says.**  Because distances are multiples of `1/n`, the two
grand challenges are step functions of the radius `δ`, so a resolution names
the largest *safe* grid point `j/n` and proves the *attack* at `(j+1)/n`
(grid semantics are forced, not chosen: R332 §4; the dictionary theorems of
`Basic` make the integer thresholds below mean exactly the paper's radii).
At the prize instance (`n = 256`, `k = 128`) the two relevant thresholds
are

  * agreement `s = 129` ↔ radius `δ = 127/256` — the attacked grid point;
  * agreement `s = 130` ↔ radius `δ = 126/256` — the candidate answer.

The ledger (rounds R331/R332 of the parent repo — see
`notes/PRIZE_PROOF_ROUND331_20260819.md`, `…ROUND332_20260819.md`):

  T1  list attack at 129   — proved on paper (R125: `2^{243.66}` distinct
                             codewords of the word `w = x^{255} + x^{128}`);
  T2  MCA attack at 129    — proved-grade on paper (331-C: quotient/deep-hole
                             line built from T1's list, `≥ 2^{243.59}` bad
                             `γ`, unconditional);
  T3  list safety at 130   — OPEN (the S2 program: rank-0 strata);
  T4  MCA safety at 130    — OPEN (all pencils, rank-exactly-1 count;
                             known extremal: the antipodal pencil at
                             `C(128,65) = 2^{124.15}`; contains T3);
  T5  m-interleaved safety at 130, per constant m — OPEN (GGR11 is provably
                             insufficient here; the attack side is inherited,
                             see `mList_attack_of_T1`).

If T3–T5 land, both grand challenges resolve at `δ* = 126/256` for this
instance; the branch arm `McaResolvedAt125` keeps the other possibility
honest, and `mcaResolved_exclusive` proves the two arms cannot both hold.

Each `T·` below is a `def … : Prop` — a *named statement*, asserted nowhere:
this is the library's honest frontier.  Nothing in this repository proves
the prize.
-/
import TerminalLean.Instance

namespace TerminalLean

namespace PrizeField

variable (P : PrizeField)

/-- The attacked grid point: agreement `129` ↔ `δ = 127/256`. -/
def sAttack : ℕ := 129

/-- The candidate answer grid point: agreement `130` ↔ `δ = 126/256`. -/
def sAnswer : ℕ := 130

/-- The `↔` in the two definitions above is now a *theorem*: with
`|ι| = 256` proved (`card_domain`), the attacked threshold is exactly the
grid threshold of the radius `127/256`.  Together with the dictionary
(`relDist_le_iff`, `mcaBadSetFrac_eq`), the integer `129` in T1/T2 *is* the
paper's `δ = 127/256`. -/
theorem gridThreshold_attack : gridThreshold P.Domain (127 / 256 : ℚ) = sAttack := by
  have h : ((1 : ℚ) - 127 / 256) * (Fintype.card P.Domain : ℚ) = ((129 : ℕ) : ℚ) := by
    rw [P.card_domain]; norm_num
  simp only [gridThreshold, h, Nat.ceil_natCast, sAttack]

/-- Likewise the answer threshold `130` *is* the paper's `δ = 126/256`. -/
theorem gridThreshold_answer : gridThreshold P.Domain (126 / 256 : ℚ) = sAnswer := by
  have h : ((1 : ℚ) - 126 / 256) * (Fintype.card P.Domain : ℚ) = ((130 : ℕ) : ℚ) := by
    rw [P.card_domain]; norm_num
  simp only [gridThreshold, h, Nat.ceil_natCast, sAnswer]

/-! ### The five obligations -/

/-- **T1** (attack, list, `δ = 127/256`): some word's list at agreement
`≥ 129` exceeds the allowance `ε*·|F|`.  Paper status: PROVED (R125). -/
def T1 : Prop :=
  ∃ w : P.Domain → P.Fp,
    P.ExceedsAllowance (listSizeAt (P.code : Set (P.Domain → P.Fp)) sAttack w)

/-- **T2** (attack, MCA, `δ = 127/256`): some line has more than `ε*·|F|`
bad challenges in the sense of Definition 4.3.  Paper status: proved-grade,
write-up owed (331-C; a CA-level attack, which transfers to MCA since every
CA-bad challenge is MCA-bad). -/
def T2 : Prop :=
  ∃ f₁ f₂ : P.Domain → P.Fp,
    P.ExceedsAllowance (mcaBadCount (P.code : Set (P.Domain → P.Fp)) sAttack f₁ f₂)

/-- **T3** (safety, list, `δ = 126/256`): *every* word's list at agreement
`≥ 130` is within the allowance.  OPEN — the S2 program's target. -/
def T3 : Prop :=
  ∀ w : P.Domain → P.Fp,
    P.WithinAllowance (listSizeAt (P.code : Set (P.Domain → P.Fp)) sAnswer w)

/-- **T4** (safety, MCA, `δ = 126/256`): *every* line has at most `ε*·|F|`
bad challenges at agreement `≥ 130`.  OPEN — the per-pencil rank-1 bound
(see `mcaBadCount_le_ncard_witness` for the machine-checked reduction to
witness-set counting); strictly contains T3 via quotient lines. -/
def T4 : Prop :=
  ∀ f₁ f₂ : P.Domain → P.Fp,
    P.WithinAllowance (mcaBadCount (P.code : Set (P.Domain → P.Fp)) sAnswer f₁ f₂)

/-- **T5** (safety, `m`-interleaved list, `δ = 126/256`), one statement per
constant `m`: every `m`-tuple word's interleaved list at agreement `≥ 130`
is within the allowance.  OPEN. -/
def T5 (m : ℕ) : Prop :=
  ∀ u : P.Domain → Fin m → P.Fp,
    P.WithinAllowance (mListSizeAt (P.code : Set (P.Domain → P.Fp)) m sAnswer u)

/-! ### Resolutions, on the grid -/

/-- The grand list-decoding challenge (`m = 1`) resolved at `δ* = 126/256`:
safety at the answer point *and* attack one grid point above. -/
def ListResolvedAt126 : Prop := P.T1 ∧ P.T3

/-- The grand MCA challenge resolved at `δ* = 126/256` — the candidate
answer after R331's audit (the two challenges coincide at this `n`). -/
def McaResolvedAt126 : Prop := P.T2 ∧ P.T4

/-- The grand list-decoding challenge at interleaving `m` resolved at
`δ* = 126/256`. -/
def MListResolvedAt126 (m : ℕ) : Prop :=
  (∃ u, P.ExceedsAllowance
    (mListSizeAt (P.code : Set (P.Domain → P.Fp)) m sAttack u)) ∧ P.T5 m

/-- The branch rule's other arm: MCA resolved at `δ* = 125/256` — live only
if some pencil beats the allowance at threshold 130, in which case safety
must hold at threshold 131 (`sAnswer + 1`). -/
def McaResolvedAt125 : Prop :=
  (∃ f₁ f₂, P.ExceedsAllowance
      (mcaBadCount (P.code : Set (P.Domain → P.Fp)) sAnswer f₁ f₂)) ∧
  (∀ f₁ f₂, P.WithinAllowance
      (mcaBadCount (P.code : Set (P.Domain → P.Fp)) (sAnswer + 1) f₁ f₂))

/-! ### Grid-covering corollaries (why one attacked point suffices) -/

/-- A list attack at threshold `s` is an attack at every smaller threshold
(= every larger radius).  **Proof.**  The count only grows as the threshold
drops (`listSizeAt_antitone`), so the strict inequality persists.  ∎ -/
theorem exceeds_listSizeAt_of_le {C : Set (P.Domain → P.Fp)} {s s' : ℕ}
    (h : s' ≤ s) {w : P.Domain → P.Fp}
    (hw : P.ExceedsAllowance (listSizeAt C s w)) :
    P.ExceedsAllowance (listSizeAt C s' w) :=
  lt_of_lt_of_le hw (Nat.mul_le_mul_left _ (listSizeAt_antitone C h w))

/-- An MCA attack at threshold `s` is an attack at every smaller threshold. -/
theorem exceeds_mcaBadCount_of_le {C : Set (P.Domain → P.Fp)} {s s' : ℕ}
    (h : s' ≤ s) {f₁ f₂ : P.Domain → P.Fp}
    (hw : P.ExceedsAllowance (mcaBadCount C s f₁ f₂)) :
    P.ExceedsAllowance (mcaBadCount C s' f₁ f₂) :=
  lt_of_lt_of_le hw (Nat.mul_le_mul_left _ (mcaBadCount_antitone C h f₁ f₂))

/-- T1 hands every constant `m ≥ 1` its interleaved attack side.
**Proof.**  Take T1's word `w`, repeat it into an `m`-tuple; the diagonal
embedding (`listSizeAt_le_mListSizeAt`) makes the interleaved count at
least the plain one, so it too exceeds the allowance.  ∎ -/
theorem mList_attack_of_T1 {m : ℕ} (hm : 0 < m) (h : P.T1) :
    ∃ u, P.ExceedsAllowance
      (mListSizeAt (P.code : Set (P.Domain → P.Fp)) m sAttack u) := by
  obtain ⟨w, hw⟩ := h
  refine ⟨fun i _ => w i, lt_of_lt_of_le hw (Nat.mul_le_mul_left _ ?_)⟩
  exact listSizeAt_le_mListSizeAt _ hm _ w

/-- Consistency of the branch rule: the two MCA arms are mutually
exclusive — T4 and a threshold-130 attack cannot both hold.
**Proof.**  T4 bounds the very count the other arm says exceeds the
allowance.  ∎ -/
theorem mcaResolved_exclusive : ¬ (P.McaResolvedAt126 ∧ P.McaResolvedAt125) := by
  rintro ⟨⟨-, h4⟩, ⟨⟨f₁, f₂, hx⟩, -⟩⟩
  exact absurd (h4 f₁ f₂) (not_le.mpr hx)

end PrizeField

end TerminalLean
