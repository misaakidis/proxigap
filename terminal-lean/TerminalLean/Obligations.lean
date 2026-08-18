/-
TerminalLean.Obligations: the terminal proof chain, T1–T5.

The two grand challenges ([ABF26] p. 5) are step functions of δ, so a
resolution names the largest safe grid point `j/n` and proves the attack at
`(j+1)/n` (grid semantics are forced: R332 §4).  At the prize instance
(`n = 256`, `k = 128`) the agreement thresholds are

  `s = 129`  ↔  δ = 127/256  (the attacked grid point), and
  `s = 130`  ↔  δ = 126/256  (the candidate answer grid point).

Ledger (rounds R331/R332; `notes/PRIZE_PROOF_ROUND331_20260819.md`,
`…ROUND332_20260819.md` of the parent repo):

  T1  list attack at 129   — proved on paper (R125: 2^{243.66} distinct
                             codewords of the word `w = x^{n-1} + x^k`).
  T2  MCA attack at 129    — proved-grade on paper (331-C: quotient/deep-hole
                             line from T1's list, ≥ 2^{243.59} bad γ,
                             unconditional; = [KKH26] App. A + Claim B.1).
  T3  list safety at 130   — OPEN (the S2 program: rank-0 strata of one-row
                             systems, set→codeword conversion 288-B).
  T4  MCA safety at 130    — OPEN (all pencils, rank-exactly-1 count ≤
                             allowance; known extremal: the antipodal pencil
                             at C(128,65) = 2^{124.15}; strictly contains T3
                             via quotient lines).
  T5  m-interleaved safety at 130, constant m — OPEN (rank-0 of m-row
                             systems; GGR11 is provably insufficient here).

If T3–T5 land: δ*_list(m) = δ*_mca = 126/256 for this instance.  Branch
rule: should T4's extremal question instead produce a pencil above the
allowance at 130, the MCA answer reverts to 125/256 and T4 moves to
threshold 131 — same program, one rung down.
-/
import TerminalLean.Instance

namespace TerminalLean

namespace PrizeField

variable (P : PrizeField)

/-- The attacked grid point: agreement `129` ↔ `δ = 127/256`. -/
def sAttack : ℕ := 129

/-- The candidate answer grid point: agreement `130` ↔ `δ = 126/256`. -/
def sAnswer : ℕ := 130

/-! ### The five obligations -/

/-- **T1** (attack, list, δ = 127/256): some word's list at agreement ≥ 129
exceeds `ε*·|F|`.  Paper status: PROVED (R125). -/
def T1 : Prop :=
  ∃ w : P.Domain → P.Fp,
    P.ExceedsAllowance (listSizeAt (P.code : Set (P.Domain → P.Fp)) P.sAttack w)

/-- **T2** (attack, MCA, δ = 127/256): some line has more than `ε*·|F|` bad
challenges in the sense of Definition 4.3.  Paper status: proved-grade,
write-up owed (331-C; CA-level badness transfers to MCA by Fact 4.5). -/
def T2 : Prop :=
  ∃ f₁ f₂ : P.Domain → P.Fp,
    P.ExceedsAllowance (mcaBadCount (P.code : Set (P.Domain → P.Fp)) P.sAttack f₁ f₂)

/-- **T3** (safety, list, δ = 126/256): every word's list at agreement ≥ 130
is within `ε*·|F|`.  OPEN — the S2 program's target. -/
def T3 : Prop :=
  ∀ w : P.Domain → P.Fp,
    P.WithinAllowance (listSizeAt (P.code : Set (P.Domain → P.Fp)) P.sAnswer w)

/-- **T4** (safety, MCA, δ = 126/256): every line has at most `ε*·|F|` bad
challenges at agreement ≥ 130.  OPEN — the per-pencil rank-1 bound; strictly
contains T3 (quotient lines). -/
def T4 : Prop :=
  ∀ f₁ f₂ : P.Domain → P.Fp,
    P.WithinAllowance (mcaBadCount (P.code : Set (P.Domain → P.Fp)) P.sAnswer f₁ f₂)

/-- **T5** (safety, `m`-interleaved list, δ = 126/256), one statement per
constant `m`.  OPEN; the attack side is inherited from T1 through the
diagonal (`listSizeAt_le_mListSizeAt`). -/
def T5 (m : ℕ) : Prop :=
  ∀ u : P.Domain → Fin m → P.Fp,
    P.WithinAllowance (mListSizeAt (P.code : Set (P.Domain → P.Fp)) m P.sAnswer u)

/-! ### Resolutions, on the grid -/

/-- The grand list-decoding challenge (`m = 1`) resolved at `δ* = 126/256`. -/
def ListResolvedAt126 : Prop := P.T1 ∧ P.T3

/-- The grand MCA challenge resolved at `δ* = 126/256` — the candidate
answer after R331's audit (the two challenges coincide at this `n`). -/
def McaResolvedAt126 : Prop := P.T2 ∧ P.T4

/-- The grand list-decoding challenge at interleaving `m` resolved at
`δ* = 126/256`. -/
def MListResolvedAt126 (m : ℕ) : Prop :=
  (∃ u, P.ExceedsAllowance
    (mListSizeAt (P.code : Set (P.Domain → P.Fp)) m P.sAttack u)) ∧ P.T5 m

/-- The branch rule's other arm: MCA resolved at `δ* = 125/256`, live only
if some pencil beats the allowance at threshold 130. -/
def McaResolvedAt125 : Prop :=
  (∃ f₁ f₂, P.ExceedsAllowance
      (mcaBadCount (P.code : Set (P.Domain → P.Fp)) P.sAnswer f₁ f₂)) ∧
  (∀ f₁ f₂, P.WithinAllowance
      (mcaBadCount (P.code : Set (P.Domain → P.Fp)) (P.sAnswer + 1) f₁ f₂))

/-! ### Grid-covering corollaries (why one attacked point suffices) -/

/-- A list attack at threshold `s` is an attack at every smaller threshold
(= every larger radius). -/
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

/-- T1 hands every constant `m ≥ 1` its interleaved attack side. -/
theorem mList_attack_of_T1 {m : ℕ} (hm : 0 < m) (h : P.T1) :
    ∃ u, P.ExceedsAllowance
      (mListSizeAt (P.code : Set (P.Domain → P.Fp)) m P.sAttack u) := by
  obtain ⟨w, hw⟩ := h
  refine ⟨fun i _ => w i, lt_of_lt_of_le hw (Nat.mul_le_mul_left _ ?_)⟩
  exact listSizeAt_le_mListSizeAt _ hm _ w

end PrizeField

end TerminalLean
