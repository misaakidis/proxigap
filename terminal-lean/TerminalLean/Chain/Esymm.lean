/-
# TerminalLean.Chain.Esymm — the generating function and the digit calculus

**What this file says, in plain mathematics.**  `CHAIN.md`'s Part B is written
entirely in the elementary symmetric functions `e_j(T)` of a configuration `T`
of domain points, packaged by the generating polynomial

```text
    E_T(z) = ∏_{c ∈ T} (1 + α_c z),        e_j(T) = [z^j] E_T(z).
```

Four identities are proved here, in **any commutative ring** — no field, no
prime, no domain structure, exactly as CHAIN Part B's scope box demands:

| CHAIN | statement | mechanism |
|---|---|---|
| — | `[z^j] E_T = e_j(T)` (`coeff_gen`), Pascal (`esymmOn_insert`) | the definition |
| **B25** | `Σ_{c∈T} α_c · e_j(T∖c) = (j+1)·e_{j+1}(T)` | the **derivative** of a product |
| **B33** | `e_j(T^δ) = Σ_{W ⊆ D} (−2)^{|W|}(∏_W α)·e_{j−|W|}(T̂∖W)` | one **move**: `(1+α_c z) − 2α_c z` |
| **B34** | the Block-2 generator `Φ_C(α) = α·e_{j−1}(T̂∖α)` | B33 truncated at `|W| ≤ 1` |

**The point of B33** (CHAIN: "*every `𝔮`-adic block is a truncation of this one
identity*").  Flipping a cell `c` to its antipodal partner replaces the factor
`1 + α_c z` by `1 − α_c z = (1 + α_c z) − 2α_c z`.  Distributing that single
subtraction over all flipped cells **is** the digit calculus: the term with
`|W| = w` carries a factor `(−2)^w`, so truncating the expansion at `w < r` is
exactly reading the identity modulo `2^r`.  Blocks 1 and 2 — the sign-blind
horizon and the mod-4 generator — are `blockOne` and `blockTwo` below, and they
are *corollaries of one line of algebra*, not separate arguments.

Method rule **R6** (CHAIN, head of B27–B37): every identity is exhibited as a
move, a symmetry or a valuation.  B25 is a move (differentiate one factor);
B33 is a move (B25's `b = −a`, iterated); the blocks are valuations of B33.

**How to read the Lean.**  `esymmOn α T j` is `e_j(T)`: the sum, over the
`j`-element subsets `W` of `T`, of the product of the weights `α_c`, `c ∈ W`.
`gen α T` is `E_T(z)`, with Lean's polynomial variable `X` for CHAIN's `z`.
`Finset.prod_add` is the distributive law for a product of binomials — the one
tool B33 needs.  `(2 : R) ∣ x` reads "`x` is divisible by 2": that is how a
congruence mod `2` is stated in a ring with no quotient built.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import Mathlib.Tactic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Data.Finset.Powerset

namespace TerminalLean.Chain

open Finset Polynomial

-- Standing context: `ι` indexes the *cells* of the domain (CHAIN Part 0's
-- addresses), `α : ι → R` assigns each cell its domain point, and a
-- configuration is a finite set `T` of cells.  Everything is a commutative
-- ring: Part B never leaves `ℤ[ζ_n]`, and nothing below uses more.
variable {ι : Type*} [DecidableEq ι] {R : Type*} [CommRing R]

/-! ### The two objects -/

/-- `e_j(T)` — the `j`-th elementary symmetric function of the domain points
`α_c`, `c ∈ T`.  CHAIN's standing notation (Part 0: "`e_j`, `h_j` the
elementary and complete symmetric functions"). -/
def esymmOn (α : ι → R) (T : Finset ι) (j : ℕ) : R :=
  ∑ W ∈ T.powersetCard j, ∏ c ∈ W, α c

/-- `E_T(z) = ∏_{c ∈ T}(1 + α_c z)` — the generating polynomial of CHAIN B9,
B13, B29.  Lean's `X` is CHAIN's `z`. -/
noncomputable def gen (α : ι → R) (T : Finset ι) : R[X] :=
  ∏ c ∈ T, (1 + C (α c) * X)

/-- The product expanded over subsets: `E_T = Σ_{W ⊆ T} (∏_W α)·z^{|W|}`. -/
theorem gen_eq_sum (α : ι → R) (T : Finset ι) :
    gen α T = ∑ W ∈ T.powerset, C (∏ c ∈ W, α c) * X ^ W.card := by
  classical
  -- Distribute the product of binomials, reading each factor as `C (α c)·X + 1`.
  have h : gen α T = ∏ c ∈ T, (C (α c) * X + 1) :=
    Finset.prod_congr rfl fun c _ => by ring
  rw [h, Finset.prod_add]
  refine Finset.sum_congr rfl fun W _ => ?_
  rw [Finset.prod_const_one, mul_one, Finset.prod_mul_distrib, Finset.prod_const,
    ← map_prod]

/-- **The generating function is the symmetric functions.**  `[z^j] E_T(z) =
e_j(T)` — the bridge that lets every identity below be proved by polynomial
algebra and then read off as a statement about `e_j`. -/
theorem coeff_gen (α : ι → R) (T : Finset ι) (j : ℕ) :
    (gen α T).coeff j = esymmOn α T j := by
  classical
  rw [gen_eq_sum, Polynomial.finsetSum_coeff, esymmOn, Finset.powersetCard_eq_filter,
    Finset.sum_filter]
  refine Finset.sum_congr rfl fun W _ => ?_
  rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
  by_cases h : W.card = j
  · rw [if_pos h.symm, if_pos h, mul_one]
  · rw [if_neg (fun hc => h hc.symm), if_neg h, mul_zero]

omit [DecidableEq ι] in
@[simp] theorem gen_empty (α : ι → R) : gen α (∅ : Finset ι) = 1 := by
  simp [gen]

/-- Removing one cell removes one factor — the telescoping step behind CHAIN
B34's product form ("*removing the factor `(1+αz)` and one telescoping*"). -/
theorem gen_insert {α : ι → R} {c : ι} {T : Finset ι} (hc : c ∉ T) :
    gen α (insert c T) = (1 + C (α c) * X) * gen α T := by
  rw [gen, gen, Finset.prod_insert hc]

/-- **Pascal for `e_j`.**  `e_{j+1}(T ∪ {c}) = e_{j+1}(T) + α_c·e_j(T)`: a
`(j+1)`-subset of `T ∪ {c}` either avoids `c` or contains it. -/
theorem esymmOn_insert {α : ι → R} {c : ι} {T : Finset ι} (hc : c ∉ T) (j : ℕ) :
    esymmOn α (insert c T) (j + 1) = esymmOn α T (j + 1) + α c * esymmOn α T j := by
  rw [← coeff_gen, ← coeff_gen, ← coeff_gen, gen_insert hc, add_mul, one_mul,
    Polynomial.coeff_add, mul_assoc, Polynomial.coeff_C_mul, Polynomial.coeff_X_mul]

omit [DecidableEq ι] in
@[simp] theorem esymmOn_zero (α : ι → R) (T : Finset ι) : esymmOn α T 0 = 1 := by
  simp [esymmOn]

omit [DecidableEq ι] in
/-- `e_l(T) = 0` beyond the size of `T`: there are no `l`-subsets.  (This is what
makes every convolution against a carry word *banded*.) -/
theorem esymmOn_eq_zero_of_card_lt (α : ι → R) {T : Finset ι} {l : ℕ} (h : T.card < l) :
    esymmOn α T l = 0 := by
  rw [esymmOn, Finset.powersetCard_eq_empty.2 h, Finset.sum_empty]

omit [DecidableEq ι] in
/-- `e_1(T) = Σ_{c ∈ T} α_c` — the leaf end of the stream (CHAIN's B55/paper 55:
"`e_1` is the sum, the shallowest mix; `e_m` the product, the hash of all
leaves"). -/
theorem esymmOn_one_eq_sum (α : ι → R) (T : Finset ι) : esymmOn α T 1 = ∑ c ∈ T, α c := by
  rw [esymmOn, Finset.powersetCard_one, Finset.sum_map]
  simp

/-! ### B25 — the balance identity is the derivative of a product

CHAIN B25 (`LANDING_DIGITAL §9`): *`Σ_{α∈T} α·e_{j−1}(T∖α) = j·e_j(T)` says
every solution is a vanishing sum of the domain's own roots of unity weighted
by its lower defects.*  The mechanism: an infinitesimal **move** of a single
point is a derivative, and the derivative of a product is the sum over which
factor was moved. -/

/-- The derivative of `E_T` is the sum, over cells, of `E_T` with that cell's
factor differentiated away. -/
theorem derivative_gen (α : ι → R) (T : Finset ι) :
    derivative (gen α T) = ∑ c ∈ T, C (α c) * gen α (T.erase c) := by
  classical
  rw [gen, Polynomial.derivative_prod_finset]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [Polynomial.derivative_add, Polynomial.derivative_one, Polynomial.derivative_C_mul_X,
    zero_add, gen, mul_comm]

/-- **B25 · the balance identity.**  `Σ_{c ∈ T} α_c · e_j(T ∖ c) = (j+1)·e_{j+1}(T)`.

Stated at `j+1` rather than at `j` because `e_{-1} = 0` has no home in `ℕ`;
this is CHAIN's `Σ_{α∈T} α·e_{j−1}(T∖α) = j·e_j(T)` for `j ≥ 1`, which is the
only case B25 uses (it is applied at a *vanishing* `e_j`, giving the vanishing
sum of roots of unity). -/
theorem balance (α : ι → R) (T : Finset ι) (j : ℕ) :
    ∑ c ∈ T, α c * esymmOn α (T.erase c) j = (j + 1 : ℕ) * esymmOn α T (j + 1) := by
  classical
  -- Read the previous lemma off at the `j`-th coefficient.
  have h := congrArg (fun p : R[X] => p.coeff j) (derivative_gen α T)
  simp only [Polynomial.coeff_derivative, Polynomial.finsetSum_coeff,
    Polynomial.coeff_C_mul, coeff_gen] at h
  rw [← h]
  push_cast
  ring

/-! ### B33 — the move expansion

CHAIN B33: *with gauge `T̂`, sign bits `δ` (a flip = an antipodal move),
distributing `1 + (1−2δ_c)α_c z = (1+α_c z) − 2δ_c α_c z`*,

```text
    e_j(T^δ) = Σ_{W ⊆ supp δ} (−2)^{|W|}·(∏_{c∈W} α_c)·e_{j−|W|}(T̂∖W).
```

`flip D α` is `T^δ`: the configuration that sends every cell of `D` to its
antipodal partner `−α_c` (on `μ_n` the antipode of `x` is `−x`) and fixes the
rest. -/

/-- The moved configuration: the cells of `D` go to their antipodes. -/
def flip (D : Finset ι) (α : ι → R) : ι → R := fun c => if c ∈ D then -α c else α c

@[simp] theorem flip_empty (α : ι → R) : flip ∅ α = α := by
  funext c; simp [flip]

theorem flip_mem {D : Finset ι} {α : ι → R} {c : ι} (h : c ∈ D) : flip D α c = -α c := by
  simp [flip, h]

theorem flip_notMem {D : Finset ι} {α : ι → R} {c : ι} (h : c ∉ D) : flip D α c = α c := by
  simp [flip, h]

/-- **B33, generating-function form** — the master identity, in any commutative
ring.  Each flipped factor contributes either its unmoved self `(1+α_c z)` or
the move `−2α_c z`; `Finset.prod_add` sorts the `2^{|D|}` outcomes by the set
`W` of cells that actually moved. -/
theorem gen_flip (D T : Finset ι) (hDT : D ⊆ T) (α : ι → R) :
    gen (flip D α) T =
      ∑ W ∈ D.powerset, C ((-2) ^ W.card * ∏ c ∈ W, α c) * X ^ W.card * gen α (T \ W) := by
  classical
  -- Split each factor into `move + unmoved`, the move being `0` off `D`.
  set f : ι → R[X] := fun c => if c ∈ D then C (-2 * α c) * X else 0 with hf
  set g : ι → R[X] := fun c => 1 + C (α c) * X with hg
  have hsplit : ∀ c, f c + g c = 1 + C (flip D α c) * X := by
    intro c
    by_cases h : c ∈ D
    · simp only [hf, hg, flip, if_pos h, map_mul, map_neg, map_ofNat]
      ring
    · simp only [hf, hg, flip, if_neg h, zero_add]
  have h1 : gen (flip D α) T = ∏ c ∈ T, (f c + g c) :=
    Finset.prod_congr rfl fun c _ => (hsplit c).symm
  rw [h1, Finset.prod_add]
  -- Only subsets of `D` survive: off `D` the move is the zero polynomial.
  have hzero : ∀ W ∈ T.powerset, W ∉ D.powerset →
      (∏ c ∈ W, f c) * ∏ c ∈ T \ W, g c = 0 := by
    intro W _ hWD
    rw [Finset.mem_powerset] at hWD
    obtain ⟨c, hcW, hcD⟩ := Finset.not_subset.1 hWD
    rw [Finset.prod_eq_zero hcW (by simp only [hf]; rw [if_neg hcD]), zero_mul]
  rw [← Finset.sum_subset (Finset.powerset_mono.2 hDT) hzero]
  refine Finset.sum_congr rfl fun W hW => ?_
  rw [Finset.mem_powerset] at hW
  have hfW : ∏ c ∈ W, f c = C ((-2) ^ W.card * ∏ c ∈ W, α c) * X ^ W.card := by
    have hmem : ∀ c ∈ W, f c = C (-2 * α c) * X := fun c hc => by
      simp only [hf]; rw [if_pos (hW hc)]
    rw [Finset.prod_congr rfl hmem, Finset.prod_mul_distrib, Finset.prod_const, ← map_prod,
      Finset.prod_mul_distrib, Finset.prod_const]
  rw [hfW, gen]

/-- **B33 · the move expansion**, coefficient form — CHAIN's own statement.

`e_j(T^δ) = Σ_{W ⊆ D} (−2)^{|W|}·(∏_{c∈W} α_c)·e_{j−|W|}(T̂∖W)`, the terms with
`|W| > j` being absent (CHAIN reads them as `e` at a negative index, i.e. zero;
here the guard is explicit, because `ℕ`-subtraction truncates instead). -/
theorem esymmOn_flip (D T : Finset ι) (hDT : D ⊆ T) (α : ι → R) (j : ℕ) :
    esymmOn (flip D α) T j =
      ∑ W ∈ D.powerset,
        if W.card ≤ j then
          (-2) ^ W.card * (∏ c ∈ W, α c) * esymmOn α (T \ W) (j - W.card)
        else 0 := by
  classical
  rw [← coeff_gen, gen_flip D T hDT α, Polynomial.finsetSum_coeff]
  refine Finset.sum_congr rfl fun W _ => ?_
  rw [mul_assoc, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow_mul']
  by_cases h : W.card ≤ j
  · rw [if_pos h, if_pos h, coeff_gen, mul_assoc]
  · rw [if_neg h, if_neg h, mul_zero]

/-! ### The blocks — B33 truncated

CHAIN B33: *every `𝔮`-adic block is a truncation of this one identity
(`|W| = 0`: the sign-blind horizon; `|W| ≤ 1`: mod 4; `|W| ≤ 2`: mod 8; each
flip costs one factor `2 = 𝔮^h`).* -/

/-- **Block 1 · the horizon.**  Signs are invisible mod `2`: no antipodal move
changes `e_j` modulo `2`.  (CHAIN B4: "*doubling a cell is squaring, so signs
are invisible in the first `h` digits*"; B35: "*the horizon*".)  This is the
arithmetic reason the digital theorem B10 is sign-blind. -/
theorem blockOne (D T : Finset ι) (hDT : D ⊆ T) (α : ι → R) (j : ℕ) :
    (2 : R) ∣ esymmOn (flip D α) T j - esymmOn α T j := by
  classical
  rw [esymmOn_flip D T hDT α j, ← Finset.add_sum_erase _ _ (Finset.empty_mem_powerset D)]
  have h0 : (if (∅ : Finset ι).card ≤ j then
      (-2 : R) ^ (∅ : Finset ι).card * (∏ c ∈ (∅ : Finset ι), α c) *
        esymmOn α (T \ ∅) (j - (∅ : Finset ι).card) else 0) = esymmOn α T j := by
    simp
  rw [h0, add_sub_cancel_left]
  -- Every remaining term carries a factor `(−2)^{|W|}` with `|W| ≥ 1`.
  refine Finset.dvd_sum fun W hW => ?_
  have hcard : W.card ≠ 0 := fun h =>
    (Finset.mem_erase.1 hW).1 (Finset.card_eq_zero.1 h)
  by_cases h : W.card ≤ j
  · rw [if_pos h]
    have hpow : (2 : R) ∣ (-2 : R) ^ W.card := by
      obtain ⟨r, hr⟩ : ∃ r, W.card = r + 1 := ⟨W.card - 1, by omega⟩
      rw [hr, pow_succ]
      exact dvd_mul_of_dvd_right ⟨-1, by ring⟩ _
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_right hpow _) _
  · rw [if_neg h]; exact dvd_zero 2

/-- The Block-2 generator of CHAIN B34, in its **move form**:
`Φ_C(α_c) = α_c · e_{j−1}(T̂ ∖ c)` — the coefficient of the single-flip term of
B33.  (CHAIN also gives a product form and a dual/tail form; the mechanism
behind those, "removing the factor `(1+αz)`", is `gen_insert` above.) -/
def blockGen (α : ι → R) (T : Finset ι) (j : ℕ) (c : ι) : R :=
  α c * esymmOn α (T.erase c) (j - 1)

/-- **Block 2 · the mod-4 identity, and B34.**  Truncating B33 at `|W| ≤ 1`:

`e_j(T^δ) ≡ e_j(T̂) − 2·Σ_{c ∈ D} Φ_C(α_c)   (mod 4)`,

with `Φ_C` exactly CHAIN B34's generator.  So *the whole mod-4 response of a
configuration to sign flips is carried by the single vector `(Φ_C(α_c))_{c∈D}`* —
which is what makes K1 ("the kernel law") a statement about the kernel of one
linear map. -/
theorem blockTwo (D T : Finset ι) (hDT : D ⊆ T) (α : ι → R) (j : ℕ) (hj : 1 ≤ j) :
    (4 : R) ∣ esymmOn (flip D α) T j - esymmOn α T j
        + 2 * ∑ c ∈ D, blockGen α T j c := by
  classical
  rw [esymmOn_flip D T hDT α j, ← Finset.add_sum_erase _ _ (Finset.empty_mem_powerset D)]
  have h0 : (if (∅ : Finset ι).card ≤ j then
      (-2 : R) ^ (∅ : Finset ι).card * (∏ c ∈ (∅ : Finset ι), α c) *
        esymmOn α (T \ ∅) (j - (∅ : Finset ι).card) else 0) = esymmOn α T j := by
    simp
  rw [h0]
  -- Separate the singletons (Block 2) from the rest (`|W| ≥ 2`, divisible by 4).
  set B : Finset (Finset ι) := D.powerset.erase ∅ with hB
  set Sing : Finset (Finset ι) := D.image (fun c => ({c} : Finset ι)) with hSing
  have hSB : Sing ⊆ B := by
    intro W hW
    obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 hW
    exact Finset.mem_erase.2 ⟨Finset.singleton_ne_empty c,
      Finset.mem_powerset.2 (Finset.singleton_subset_iff.2 hc)⟩
  rw [← Finset.sum_sdiff hSB]
  -- The singleton block is exactly `−2·Σ Φ_C`.
  have hinj : ∀ x ∈ D, ∀ y ∈ D, ({x} : Finset ι) = ({y} : Finset ι) → x = y :=
    fun _ _ _ _ h => Finset.singleton_injective h
  have hsingsum : ∑ W ∈ Sing,
      (if W.card ≤ j then (-2 : R) ^ W.card * (∏ c ∈ W, α c) *
        esymmOn α (T \ W) (j - W.card) else 0)
      = -2 * ∑ c ∈ D, blockGen α T j c := by
    rw [hSing, Finset.sum_image hinj, Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Finset.card_singleton, if_pos hj, blockGen, Finset.sdiff_singleton_eq_erase,
      Finset.prod_singleton]
    ring
  rw [hsingsum]
  -- The rest has `|W| ≥ 2`, hence a factor `4 = (−2)²`.
  have hrest : (4 : R) ∣ ∑ W ∈ B \ Sing,
      (if W.card ≤ j then (-2 : R) ^ W.card * (∏ c ∈ W, α c) *
        esymmOn α (T \ W) (j - W.card) else 0) := by
    refine Finset.dvd_sum fun W hW => ?_
    rw [Finset.mem_sdiff, hB, Finset.mem_erase, Finset.mem_powerset] at hW
    obtain ⟨⟨hWne, hWD⟩, hWns⟩ := hW
    have h2 : 2 ≤ W.card := by
      rcases Nat.lt_or_ge W.card 2 with h | h
      · exfalso
        have hone : W.card = 1 := by
          rcases Nat.eq_zero_or_pos W.card with h0 | h0
          · exact absurd (Finset.card_eq_zero.1 h0) hWne
          · omega
        obtain ⟨c, rfl⟩ := Finset.card_eq_one.1 hone
        exact hWns (Finset.mem_image.2
          ⟨c, hWD (Finset.mem_singleton_self c), rfl⟩)
      · exact h
    by_cases hle : W.card ≤ j
    · rw [if_pos hle]
      have hpow : (4 : R) ∣ (-2 : R) ^ W.card := by
        obtain ⟨r, hr⟩ : ∃ r, W.card = r + 2 := ⟨W.card - 2, by omega⟩
        rw [hr, pow_add]
        exact dvd_mul_of_dvd_right ⟨1, by norm_num⟩ _
      exact Dvd.dvd.mul_right (Dvd.dvd.mul_right hpow _) _
    · rw [if_neg hle]; exact dvd_zero 4
  convert hrest using 1
  ring

/-! ### B35 — the universal kernel is the antipodal symmetry

CHAIN B35: *for odd `j` the all-ones sign vector is always in the kernel — it
is the global involution `T ↦ −T`.*  Flipping **every** cell is the map
`α ↦ −α`, under which `e_j` picks up `(−1)^j`; so at odd `j` it maps the family
`ℱ_j = {T : e_j(T) = 0}` to itself, *for free, for every configuration*.  That
is the one kernel vector K1 may never hope to eliminate, and the reason CHAIN
states the kernel law as "rank `≤ 2t − 1`" rather than "rank `= 2t`". -/

omit [DecidableEq ι] in
/-- `e_j` only sees the weights on `T`. -/
theorem esymmOn_congr {α β : ι → R} {T : Finset ι} (h : ∀ c ∈ T, α c = β c) (j : ℕ) :
    esymmOn α T j = esymmOn β T j := by
  refine Finset.sum_congr rfl fun W hW => ?_
  exact Finset.prod_congr rfl fun c hc => h c ((Finset.mem_powersetCard.1 hW).1 hc)

/-- **The global involution.**  Flipping every cell multiplies `e_j` by `(−1)^j`:
`e_j(−T) = (−1)^j e_j(T)`. -/
theorem esymmOn_flip_self (α : ι → R) (T : Finset ι) (j : ℕ) :
    esymmOn (flip T α) T j = (-1) ^ j * esymmOn α T j := by
  rw [esymmOn, esymmOn, Finset.mul_sum]
  refine Finset.sum_congr rfl fun W hW => ?_
  obtain ⟨hWT, hcard⟩ := Finset.mem_powersetCard.1 hW
  have hstep : ∀ c ∈ W, flip T α c = (-1) * α c := fun c hc => by
    rw [flip_mem (hWT hc)]; ring
  rw [Finset.prod_congr rfl hstep, Finset.prod_mul_distrib, Finset.prod_const, hcard]

/-- **B35 · the universal kernel element.**  At an odd index the all-ones sign
vector is a symmetry of the family: `e_j(T) = 0 ⟺ e_j(−T) = 0`, unconditionally
— no gauge, no pairing, no hypothesis on `T`.  (CHAIN: "*the universal element
included*"; K1 must prove that *every* kernel vector is a symmetry, and this is
the one it gets for nothing.) -/
theorem universal_kernel {j : ℕ} (hj : Odd j) (α : ι → R) (T : Finset ι) :
    esymmOn (flip T α) T j = - esymmOn α T j := by
  rw [esymmOn_flip_self, hj.neg_one_pow, neg_one_mul]

theorem mem_family_flip_self {j : ℕ} (hj : Odd j) (α : ι → R) (T : Finset ι) :
    esymmOn (flip T α) T j = 0 ↔ esymmOn α T j = 0 := by
  rw [universal_kernel hj, neg_eq_zero]

end TerminalLean.Chain
