/-
Proxigap: the **norm-per-rung** rigidity theorem and the **fold×Witt v=1 law**
— statement-only pinning of two promoted results.

This file records, as machine-checked *statements* (via `proof_wanted`, so the
repo's 0-`sorry` discipline is preserved: nothing is added to the environment
and no `sorryAx` is emitted), the two theorems promoted in the 2026-07-21
brainstorm-directions session:

* **[THM] large-`p` rigidity, norm-per-rung form** — `notes/audit_norm_per_rung_PROMOTED.md` §1.
  Above the per-rung threshold `log₂ p > A_r`, a mod-`p` collision at level `w`
  on the 2-power (prize) domain `μ_n` forces exactly the char-0 coset-exchange
  structure: the indicator difference is `n/d₀ = 2^u`-periodic, so every fibre is
  a single `μ_{d₀}`-coset-exchange class of size `C(t+u, t)` and the block-free
  stratum is `E_w`-injective.  Uniform closed forms: unconditional
  `(3/(4γ))(1+log₂K)`, absorbed `(1/(2γ))(1+log₂K)` under `K ≤ w³/54`.

* **[THM] fold×Witt v=1 law** — `notes/witt_level3_and_fold_interlock.md` §1.
  At *exactly half* the rigidity threshold, `(1/(4γ))(1+log₂K)` absorbed /
  `(3/(8γ))(1+log₂K)` unconditional, no block-free colliding pair is a level-2
  exception: the joint Witt syndrome `(E_w, dE_w)` is injective on the block-free
  stratum, equivalently every such pair has a window coordinate `j` with
  `v_p(F_j(D))` **exactly 1**.  The mechanism is the fold identity
  `F_{2j'}(D) = 2·F̄_{j'}(D̄)` composed with a **doubled** p-adic harvest
  (`v_p(N₁) ≥ 2⌈w₁/2⌉`) against the unchanged archimedean cap `|N₁| ≤ (2k₁)^{n₁/4}`.

## What is pinned, and at which altitude

The *conclusions* of both theorems are combinatorial (coset exchange / syndrome
injectivity) and are pinned faithfully.  The *engine* of both proofs is the
norm-vs-archimedean inequality

    p^{⌈w_r/2⌉}  ≤  |N_r|  ≤  (2 k_r)^{n_r/4}      (rigidity, single harvest)
    p^{2⌈w_r/2⌉} ≤  |N_r|  ≤  (2 k_r)^{n_r/4}      (v=1 law, doubled harvest),

whose contradiction with the phase threshold is the load-bearing step.  That
inequality is elementary (`ℤ`/`ℕ` only) and is pinned exactly as
`rigidity_norm_contradiction` / `vEqOne_norm_contradiction`.  Thresholds are
stated in **4th-power-cleared integer form** (`p^{4⌈w_r/2⌉} > (2k_r)^{n_r}`,
resp. `p^{8⌈w₁/2⌉} > (2k₁)^{n₁}`) so the file needs no real-analysis import and
no `Real.logb`; the log₂ closed forms above are the same inequalities solved for
`log₂ p`.

## Reuse map (scoping cross-checks, for `notes/` bookkeeping)

* The coset-exchange *conclusion* reuses `Proxigap.CharZeroGeneral.ind` verbatim
  — the integer indicator difference is characteristic-independent — and the
  target periodicity is literally the conclusion of `CharZeroGeneral.main`
  (char 0).  The new content is the char-`p` → char-0 *lift* gated by the norm
  bound.
* The rung **descent** reuses `CharZeroGeneral.{twisted_fold, period_halve,
  tower}`, NOT `Proxigap.Rung`.  `Rung.rung_agr` folds the *agreement count*
  (`agr = 2·agr⁽²⁾ + S`); the norm descent folds the *power-sum / Fourier*
  coefficient.  These share only the antipodal `x ↦ -x` pairing skeleton
  (`Rung.{pairEven, pairOdd, sq_preimage_eq, someSqrt}`), which is reusable for
  the archimedean Parseval split but not for the main descent.
* `window_fold_identity` is a geometric-series cancellation, a direct sibling of
  `CharZeroGeneral.twisted_fold`.

## Imports

Targeted (the repo OOMs on `import Mathlib`).  `CharZeroGeneral` supplies the
field / `IsPrimitiveRoot` / `Finset` / `ind` layer; `Batteries.Util.ProofWanted`
supplies the `proof_wanted` command; `Nat.Log` supplies `Nat.log 2 w = ⌊log₂ w⌋`.
`Proxigap.Rung` is referenced only conceptually (reuse map above), not imported —
this file uses no `Rung` definition.  Not root-wired (do not add to `Proxigap.lean`).
-/
import Proxigap.CharZeroGeneral
import Batteries.Util.ProofWanted
import Mathlib.Data.Nat.Log

namespace Proxigap.NormPerRung

open Finset

/-! ### Threshold predicates (4th-power-cleared, integer form)

For `n = 2^(T+u)`, window `w`, symmetric-difference size `k = |M Δ M'|`, prime
`p`, and rung index `r`, write `n_r = n/2^r`, `w_r = ⌊w/2^r⌋ = w / 2^r`,
`k_r = ⌊k/2^r⌋ = k / 2^r`, and `⌈w_r/2⌉ = (w_r + 1)/2` (Nat division).  The
rung's driving inequality `p^{⌈w_r/2⌉} > (2 k_r)^{n_r/4}` becomes, after raising
both sides to the 4th power (monotone, base ≥ 1) and clearing the `/4`, the
integer inequality below. -/

/-- Per-rung driving inequality of `audit_norm_per_rung_PROMOTED.md` §1
(single p-adic harvest): `(2 k_r)^{n_r} < p^{4⌈w_r/2⌉}`. -/
def RigidityRung (n w k p r : ℕ) : Prop :=
  (2 * (k / 2 ^ r)) ^ (n / 2 ^ r) < p ^ (4 * ((w / 2 ^ r + 1) / 2))

/-- The full per-rung rigidity threshold: the driving inequality holds at every
rung `0 ≤ r ≤ ⌊log₂ w⌋` for which the folded difference is still nontrivial
(`k_r ≥ 2`).  The uniform closed forms `log₂ p > (3/(4γ))(1+log₂K)`
(unconditional) and `log₂ p > (1/(2γ))(1+log₂K)` (absorbed, `K ≤ w³/54`) are this
predicate solved for `log₂ p`; the binding rung is the mid-rung `w_r = 2`, and
the last rung never binds (audit §1, item iii). -/
def RigidityThreshold (n w k p : ℕ) : Prop :=
  ∀ r, r ≤ Nat.log 2 w → 2 ≤ k / 2 ^ r → RigidityRung n w k p r

/-- The **fold** phase of `witt_level3_and_fold_interlock.md` §1, on the rung-1
(antipodally-symmetric) locus: the *doubled* p-adic harvest replaces the exponent
`⌈w₁/2⌉` on `p` by `2⌈w₁/2⌉`, i.e. `8⌈w₁/2⌉` after 4th-power clearing, on the
folded parameters `n₁ = n/2`, `w₁ = ⌊w/2⌋`, `k₁ = k/2`.  This is *exactly half*
the rigidity threshold in `log₂ p`. -/
def FoldPhase (n w k p : ℕ) : Prop :=
  (2 * (k / 2)) ^ (n / 2) < p ^ (8 * ((w / 2 + 1) / 2))

/-! ### The arithmetic engine (norm vs archimedean cap)

The single load-bearing inequality of both proofs, isolated to `ℤ`/`ℕ`.  `N` is
the integer norm `N_r = Res(Φ_{n_r}, f) = ∏_{c ∈ (ℤ/n_r)ˣ} f(ζ^c)`
(`= N_{ℚ(ζ_{n_r})/ℚ}(f(ζ_{n_r}))`); block-freeness gives `N ≠ 0` (Claim A: not
all window syndromes vanish in char 0), `hharvest` is the p-adic lower bound at
the totally split prime `𝔭 ∣ p` (`e = f = 1`, so `v_𝔭 = v_p` on `ℤ`), and `hcap`
is the archimedean upper bound (Parseval + AM–GM over the `n_r/2` odd factors). -/

/-- **Rigidity engine [THM, audit §1 points (i),(ii),(iv)].**  A single p-adic
harvest `p^{⌈w_r/2⌉} ∣ N` on a nonzero norm, capped archimedean by
`(2k_r)^{n_r/4}`, contradicts the rung threshold — forcing `N = 0`, hence
`Φ_{n_r} ∣ f`, hence the descent one rung down. -/
proof_wanted rigidity_norm_contradiction {n w k p r : ℕ} (hp : 2 ≤ p)
    (N : ℤ) (hN : N ≠ 0) (hk : 1 ≤ k / 2 ^ r)
    (hcap : N.natAbs ≤ (2 * (k / 2 ^ r)) ^ ((n / 2 ^ r) / 4))
    (hharvest : (p : ℤ) ^ ((w / 2 ^ r + 1) / 2) ∣ N)
    (hrung : RigidityRung n w k p r) : False

/-- **v=1 law engine [THM on the rung-1 locus, witt §1].**  Identical to the
rigidity engine except the harvest is *doubled* (`p^{2⌈w₁/2⌉} ∣ N`, the depth-2
accident on every odd folded window coordinate), which is why the phase threshold
may be halved and the contradiction still bites.  Its truth is the assertion "no
block-free colliding pair is a level-2 exception at the fold phase." -/
proof_wanted vEqOne_norm_contradiction {n w k p : ℕ} (hp : 2 ≤ p)
    (N : ℤ) (hN : N ≠ 0) (hk : 1 ≤ k / 2)
    (hcap : N.natAbs ≤ (2 * (k / 2)) ^ ((n / 2) / 4))
    (hharvest : (p : ℤ) ^ (2 * ((w / 2 + 1) / 2)) ∣ N)
    (hphase : FoldPhase n w k p) : False

/-! ### The window fold identity (reused antipodal split)

`F_j(D) = ∑_{k<n} d_k ζ^{jk}` is the `j`-th window (Fourier / power-sum) syndrome
of the integer difference `d`.  On the antipodally-symmetric locus (`d` of period
`n/2`), the even-index syndrome halves onto the folded domain. -/

/-- **Fold identity [THM, witt §1; verified 16/16 on the measured cell].**  For
`d` of period `n/2` (antipodally symmetric),
`F_{2j'}(D) = 2 · F̄_{j'}(D̄)` with `ω = ζ²` a primitive `(n/2)`-th root and `D̄`
the folded difference.  A geometric-series cancellation, sibling of
`CharZeroGeneral.twisted_fold`; the factor `2` is a p-unit (`hchar`), so
`v_p(F_{2j'}(D)) = v_p(F̄_{j'}(D̄))` and a depth-2 accident transfers to the
folded odd coordinate. -/
proof_wanted window_fold_identity {F : Type*} [Field F] (hchar : (2 : F) ≠ 0)
    {T u : ℕ} {ζ : F} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    (d : ℕ → ℤ) (hsym : ∀ x, d (x + 2 ^ (T + u - 1)) = d x) (j' : ℕ) :
    (∑ x ∈ range (2 ^ (T + u)), (d x : F) * ζ ^ (2 * j' * x))
      = 2 * ∑ x ∈ range (2 ^ (T + u - 1)), (d x : F) * (ζ ^ 2) ^ (j' * x)

/-! ### Main theorem: large-`p` rigidity is coset exchange -/

/-- **[THM] Norm-per-rung rigidity, coset-exchange form**
(`audit_norm_per_rung_PROMOTED.md` §1).

Let `n = 2^(T+u)`, let `2^T = d₀` be the least power of two exceeding `w`
(`hw`, `hmin`), let `F` have characteristic the prime `p` and carry a primitive
`n`-th root `ζ` (existence needs `p ≡ 1 mod n`).  Two `m`-subsets `A, B ⊆ ℤ/n`
that **collide at level `w`** in characteristic `p` (equal power sums
`p_1, …, p_w`) and satisfy the `RigidityThreshold` have indicator difference
invariant under translation by `n/d₀ = 2^u` — i.e. `B` is obtained from `A` by
exchanging complete `μ_{d₀}`-cosets.

This is the char-`p` lift of `CharZeroGeneral.main`: the threshold is exactly the
input needed to run the char-0 tower (`CharZeroGeneral.tower`) after harvesting
`Φ_{n_r} ∣ f` at each rung from `rigidity_norm_contradiction`.  Uniform in `m`
and in the collision value `z`. -/
proof_wanted rigidity_coset_exchange {p : ℕ} (hp : p.Prime)
    {F : Type*} [Field F] (hchar : ringChar F = p)
    {T u w : ℕ} {ζ : F} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A B : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u)))
    (hB : B ⊆ range (2 ^ (T + u))) (hcard : A.card = B.card)
    (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w)
    {k : ℕ} (hk : (A \ B ∪ B \ A).card = k)
    (hthr : RigidityThreshold (2 ^ (T + u)) w k p)
    (hcol : ∀ j, 1 ≤ j → j ≤ w →
      ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b)) :
    ∀ x, Proxigap.CharZeroGeneral.ind (2 ^ (T + u)) A B (x + 2 ^ u)
        = Proxigap.CharZeroGeneral.ind (2 ^ (T + u)) A B x

/-- **[THM] Rigidity, block-free corollary.**  If moreover `|A| < d₀ = 2^T`
(`A` cannot contain a full `μ_{d₀}`-coset, so the pair is block-free), then a
level-`w` collision above the threshold forces `A = B`: the block-free stratum is
`E_w`-injective.  The char-`p` analogue of `CharZeroGeneral.eq_of_collide_of_card_lt`. -/
proof_wanted rigidity_eq_of_blockfree {p : ℕ} (hp : p.Prime)
    {F : Type*} [Field F] (hchar : ringChar F = p)
    {T u w : ℕ} {ζ : F} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A B : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u)))
    (hB : B ⊆ range (2 ^ (T + u))) (hcard : A.card = B.card)
    (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w)
    (hsmall : A.card < 2 ^ T)
    {k : ℕ} (hk : (A \ B ∪ B \ A).card = k)
    (hthr : RigidityThreshold (2 ^ (T + u)) w k p)
    (hcol : ∀ j, 1 ≤ j → j ≤ w →
      ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b)) :
    A = B

/-- **[THM] Rigidity, list-size corollary (`Λ_max ≤ char-0 value`).**  Above the
threshold every collision fibre is a single coset-exchange class, so any family
`S` of distinct `m`-sets each colliding with a fixed `A` at level `w` has
`|S| ≤ C(B, ⌊B/2⌋)` with `B = n/d₀ = 2^u` the number of `μ_{d₀}`-cosets — the
characteristic-zero count.  (The exact fibre size is `C(t+u, t)`;
`Λ_max = C(2^u, 2^u / 2) = Λ₀ = C(2^u, m/2^T)` when `2^T ∣ m`;
`audit_norm_per_rung_PROMOTED.md` §1.) -/
proof_wanted rigidity_listSize_le {p : ℕ} (hp : p.Prime)
    {F : Type*} [Field F] (hchar : ringChar F = p)
    {T u w : ℕ} {ζ : F} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u)))
    (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w)
    (S : Finset (Finset ℕ))
    (hS : ∀ B ∈ S, B ⊆ range (2 ^ (T + u)) ∧ B.card = A.card ∧
      RigidityThreshold (2 ^ (T + u)) w (A \ B ∪ B \ A).card p ∧
      ∀ j, 1 ≤ j → j ≤ w → ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b)) :
    S.card ≤ Nat.choose (2 ^ u) (2 ^ u / 2)

/-! ### The fold×Witt v=1 law (packaged) -/

/-- **[THM] v=1 law, half-threshold form** (`witt_level3_and_fold_interlock.md` §1).

At the `FoldPhase` — exactly **half** the rigidity threshold in `log₂ p`,
`(1/(4γ))(1+log₂K)` absorbed / `(3/(8γ))(1+log₂K)` unconditional — no block-free
colliding pair is a level-2 exception.  Concretely: a block-free antipodally
symmetric colliding pair yields a folded difference whose integer norm
`N₁ = Res(Φ_{n₁}, f̄)` is nonzero (block-free), archimedean-capped by
`(2k₁)^{n₁/4}`, and — by the doubled harvest through `window_fold_identity` —
divisible by `p^{2⌈w₁/2⌉}`; `vEqOne_norm_contradiction` then rules it out.

Equivalent readings pinned in the docstring: the joint Witt syndrome
`(E_w, dE_w)` is injective on the block-free stratum; every block-free colliding
pair has a window coordinate with `v_p(F_j(D)) = 1` exactly (block-freeness
forbids all-vanishing; the phase forbids all-`≥2`).  The general-rung constant is
obtained by iterating the fold to the first rung with nonzero norm. -/
proof_wanted vEqOne_law {p : ℕ} (hp : p.Prime)
    {F : Type*} [Field F] (hchar : ringChar F = p)
    {T u w : ℕ} {ζ : F} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A B : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u)))
    (hB : B ⊆ range (2 ^ (T + u))) (hcard : A.card = B.card)
    (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w)
    (hsmall : A.card < 2 ^ T)
    (hsym : ∀ x, Proxigap.CharZeroGeneral.ind (2 ^ (T + u)) A B (x + 2 ^ (T + u - 1))
        = Proxigap.CharZeroGeneral.ind (2 ^ (T + u)) A B x)
    {k : ℕ} (hk : (A \ B ∪ B \ A).card = k)
    (hphase : FoldPhase (2 ^ (T + u)) w k p)
    (hcol : ∀ j, 1 ≤ j → j ≤ w →
      ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b)) :
    A = B

end Proxigap.NormPerRung
