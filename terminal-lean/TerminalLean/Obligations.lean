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

  T1  list attack at 129   — proved (`t1`, via O1 / `r125FamilyCount`:
                             `w = X^{255} + X^{128}` has `≥ 2^{136}`
                             codewords at agreement 129);
  T2  MCA attack at 129    — proved-grade on paper (331-C: quotient/deep-hole
                             line built from T1's list, `≥ 2^{243.59}` bad
                             `γ`, unconditional); needs O2;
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

Each `T·` below is a `def … : Prop`.  T1 is asserted (`t1`); T2–T5 are not.
Nothing in this repository proves the prize.
-/
import TerminalLean.Instance
import TerminalLean.Pencil
import TerminalLean.Filtration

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
`≥ 129` exceeds the allowance `ε*·|F|`.  **Proved** (`t1`, via O1). -/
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


/-! ### The chain below the leaves — and its completeness

The ledger so far states the challenge-shaped obligations T1–T5.  Two of
them (the attack sides) sit on machinery this library has already proved,
so they are *not* leaves: this section names the genuine leaves beneath
them and proves the compositions.  The full chain:

```
O1  R125FamilyCount     some word has ≥ 2^136 codewords at agreement 129
                        (proved: `r125FamilyCount` — R125's product-fiber
                         family, counted at the 2^136 threshold)
        │  T1_of_R125FamilyCount   (proved; uses p < 2^256)
        ▼
T1  list attack @129 ────────────────────────────┐
        │  mList_attack_of_T1 (proved)           │
        ▼                                        ▼
   m-interleaved attack @129            ListResolvedAt126 = T1 ∧ T3

O2  Separation          some word and off-domain z realise ≥ 2^136
                        DISTINCT bad values -q(z)
                        (paper: from O1's witness via [ABF26] Claim B.1's
                         averaging over z, with ~116 bits to spare;
                         formalizing the averaging = the T2 pack)
        │  T2_of_Separation   (proved below; through `Pencil`)
        ▼
T2  MCA attack @129 ─────────────────► McaResolvedAt126 = T2 ∧ T4
```

The safety leaves T3/T4/T5 are not decomposed further *here*: their
paper-side decomposition (the S2 program, the cleanliness gate 287-B, the
per-pencil rank bound) lives in a different mathematical layer — the
arithmetic of `ℤ[ζ₂₅₆]` — and is a formalization package of its own.
`resolved_of_obligations` below certifies that the five leaves suffice. -/

/-- **O1 — R125's family, in count form**: some word has at least `2^136`
codewords at agreement `≥ 129`.  Proved (`r125FamilyCount`): the word
`w = X^255 + X^128` has at least that many distinct interpolants from
127-sets of product 1.  The paper's actual fibre is
`C(256,127)/256 = 2^{243.66}`; the `2^136` threshold keeps 107 bits of
margin unused, which is all `T1_of_R125FamilyCount` needs. -/
def R125FamilyCount : Prop :=
  ∃ w : P.Domain → P.Fp,
    2 ^ 136 ≤ listSizeAt (P.code : Set (P.Domain → P.Fp)) sAttack w

/-- O1 closes T1: `2^128 · 2^136 = 2^264 > 2^256 > p`.  (The first genuine
use of the regime bound `upper`.) -/
theorem T1_of_R125FamilyCount (h : P.R125FamilyCount) : P.T1 := by
  obtain ⟨w, hw⟩ := h
  refine ⟨w, ?_⟩
  calc P.p < 2 ^ 256 := P.upper
    _ ≤ 2 ^ 128 * 2 ^ 136 := by norm_num
    _ ≤ 2 ^ 128 * listSizeAt (P.code : Set (P.Domain → P.Fp)) sAttack w :=
        Nat.mul_le_mul_left _ hw

/-- The bad-value set of the quotient pencil at `z` for the word `w` — the
instance form of the set `Pencil` counts. -/
def badValues (w : P.Domain → P.Fp) (z : P.Fp) : Set P.Fp :=
  {γ : P.Fp | ∃ q : Polynomial P.Fp, q.degree < (128 : WithBot ℕ) ∧
    (∃ S : Finset P.Domain, sAttack ≤ S.card ∧
      ∀ i ∈ S, w i = q.eval (i : P.Fp)) ∧
    γ = -q.eval z}

/-- **O2 — separation** ([ABF26] Claim B.1's output at the instance): some
word and some off-domain point realise at least `2^136` *distinct* bad
values.  Paper status: follows from O1's witness by the averaging over `z`
(collision probability `≤ 127/(p-256)` between any two list elements), with
`≈ 116` bits to spare; the averaging argument is T2's remaining
formalization step, and this leaf is what it must produce. -/
def Separation : Prop :=
  ∃ (w : P.Domain → P.Fp) (z : P.Fp),
    (∀ i : P.Domain, (i : P.Fp) ≠ z) ∧ 2 ^ 136 ≤ (P.badValues w z).ncard

/-- O2 closes T2, through the machine-checked pencil: the quotient line at
`z` has at least as many bad challenges as there are distinct values. -/
theorem T2_of_Separation (h : P.Separation) : P.T2 := by
  obtain ⟨w, z, hz, hcount⟩ := h
  refine ⟨fun i => w i * ((i : P.Fp) - z)⁻¹, fun i => ((i : P.Fp) - z)⁻¹, ?_⟩
  -- `Pencil`'s counting form, instantiated at the prize:
  have hle := ncard_badValues_le (k := 128) (s := sAttack)
    P.val_injective hz (by norm_num [sAttack]) w
  calc P.p < 2 ^ 256 := P.upper
    _ ≤ 2 ^ 128 * 2 ^ 136 := by norm_num
    _ ≤ 2 ^ 128 * (P.badValues w z).ncard := Nat.mul_le_mul_left _ hcount
    _ ≤ 2 ^ 128 * mcaBadCount (P.code : Set (P.Domain → P.Fp)) sAttack
          (fun i => w i * ((i : P.Fp) - z)⁻¹) (fun i => ((i : P.Fp) - z)⁻¹) :=
        Nat.mul_le_mul_left _ hle

/-- Constructor for the branch arm, for ledger symmetry: its two conjuncts
are its leaves. -/
theorem mcaResolvedAt125_of
    (ha : ∃ f₁ f₂, P.ExceedsAllowance
      (mcaBadCount (P.code : Set (P.Domain → P.Fp)) sAnswer f₁ f₂))
    (hs : ∀ f₁ f₂, P.WithinAllowance
      (mcaBadCount (P.code : Set (P.Domain → P.Fp)) (sAnswer + 1) f₁ f₂)) :
    P.McaResolvedAt125 := ⟨ha, hs⟩


/-! ### The pigeonhole collapse at the prize (R370; `THE_FILTRATION.md`)

The general theory is `Filtration`; here it is instantiated.  On the prize
instance the field outnumbers the candidate witness sets at **every** grid
threshold — `C(256, s) ≤ C(256, 128) < 2^254 < p` — so for every line of
the prize code, at every radius (both `sAttack` and `sAnswer` included):
"all of `F_p` is close" is *equivalent* to "one common correlated witness
exists".  The proximity-gap and correlated-agreement errors coincide with
no proximity loss, and the hierarchy `ε_pg ≤ ε_ca ≤ ε_mca` of [ABF26] §1
is two numbers, not three. -/

set_option maxRecDepth 8000 in
/-- `C(256,128) < 2^254`: even the *largest* binomial coefficient of the
domain size is below the prize field's floor (`2^251.67` against `2^254`).
Kernel-checked: the identity `choose = descFactorial / factorial` turns the
Pascal recursion (astronomically many additions) into 256 multiplications
of literals, which `decide` hands to the kernel's bignum arithmetic. -/
theorem choose_256_128_lt : Nat.choose 256 128 < 2 ^ 254 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

/-- The pigeonhole room at the prize: `C(256, s) ≤ C(256, 128) < 2^254 < p`
for every threshold `s`. -/
theorem choose_lt_card (s : ℕ) :
    Nat.choose (Fintype.card P.Domain) s < Fintype.card P.Fp := by
  rw [P.card_domain, ZMod.card]
  calc Nat.choose 256 s ≤ Nat.choose 256 (256 / 2) := Nat.choose_le_middle s 256
    _ = Nat.choose 256 128 := by norm_num
    _ < 2 ^ 254 := choose_256_128_lt
    _ < P.p := P.lower

/-- **The pigeonhole collapse at the prize** (`ε_pg = ε_ca`, proved).  For
every line and every grid threshold of the prize instance: the line is
fully close **iff** it has a single common (correlated) witness set.  The
conclusion of the proximity gap and the conclusion of correlated agreement
are line-by-line equivalent — by 331-A1, a non-correlated set certifies at
most one challenge, and `C(256,s) < p` sets cannot certify `p` challenges. -/
theorem certified_collapse (s : ℕ) (f₁ f₂ : P.Domain → P.Fp) :
    certifiedSet (P.code : Set (P.Domain → P.Fp)) s f₁ f₂ = Set.univ ↔
      ∃ S : Finset P.Domain, s ≤ S.card ∧
        PairAgreesOn (P.code : Set (P.Domain → P.Fp)) S f₁ f₂ :=
  certifiedSet_eq_univ_iff P.code s f₁ f₂ (P.choose_lt_card s)

/-- The proximity-gap dichotomy at the prize, census form: every line's
close set is either all of `F_p` or exactly its Definition-4.3 bad set —
so on every non-correlated line the three errors are ONE census, and T4's
rank-1 count is simultaneously the `pg` and `ca` count of that line. -/
theorem certified_dichotomy (s : ℕ) (f₁ f₂ : P.Domain → P.Fp) :
    certifiedSet (P.code : Set (P.Domain → P.Fp)) s f₁ f₂ = Set.univ ∨
      certifiedSet (P.code : Set (P.Domain → P.Fp)) s f₁ f₂ =
        mcaBadSet (P.code : Set (P.Domain → P.Fp)) s f₁ f₂ :=
  certifiedSet_dichotomy P.code s f₁ f₂

/-! ### The completeness theorem -/

/-- **The chain is complete.**  Discharging the five leaf obligations — O1
(`R125FamilyCount`), O2 (`Separation`), T3, T4, T5 — resolves the grand
list-decoding challenge, the grand MCA challenge, and every constant-`m`
interleaved instance, all at `δ* = 126/256`, for any admissible field. -/
theorem resolved_of_obligations
    (h1 : P.R125FamilyCount) (h2 : P.Separation)
    (h3 : P.T3) (h4 : P.T4) (h5 : ∀ m, P.T5 m) :
    P.ListResolvedAt126 ∧ P.McaResolvedAt126 ∧
      ∀ m, 0 < m → P.MListResolvedAt126 m := by
  have t1 := P.T1_of_R125FamilyCount h1
  exact ⟨⟨t1, h3⟩, ⟨P.T2_of_Separation h2, h4⟩,
    fun m hm => ⟨P.mList_attack_of_T1 hm t1, h5 m⟩⟩

end PrizeField

/-- With an admissible field exhibited (`PrizeFieldInhabited`), the ledger
discharges to an absolute existence statement. -/
theorem exists_resolved_of_obligations (h0 : PrizeFieldInhabited)
    (h : ∀ P : PrizeField, P.R125FamilyCount ∧ P.Separation ∧
      P.T3 ∧ P.T4 ∧ ∀ m, P.T5 m) :
    ∃ P : PrizeField, P.ListResolvedAt126 ∧ P.McaResolvedAt126 ∧
      ∀ m, 0 < m → P.MListResolvedAt126 m := by
  obtain ⟨P⟩ := h0
  obtain ⟨h1, h2, h3, h4, h5⟩ := h P
  exact ⟨P, P.resolved_of_obligations h1 h2 h3 h4 h5⟩

end TerminalLean
