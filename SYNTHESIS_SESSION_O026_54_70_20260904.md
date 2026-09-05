# SYNTHESIS — O026 §§54–70 (2026-09-04): the odd/even split, both directions, the prime 3, and what would close the proof

> **CORRECTION (O026 §71, same day).** Target 1 below — "prove Teichmüller avoidance" — is **not a theorem to prove: the statement
> is false.** Quarter-lifts *can* be Teichmüller mod `𝔭₃²`; the first counterexamples are at `h = 32` (13 and 16 points, exactly
> 2048 of them, two free orbits), beyond the reach of the `h ≤ 16` exhaustion quoted below, which could only see `n ≤ 8`. None of
> them is phase, so §61's 3-adic unit law survives and the deep-branch law is now exhaustive at `h = 32`; but the deep-branch law
> is *not* a statement about sums of roots of unity alone — it needs the mod-2 phase hypothesis. See `notes/PRIZE_PROOF_O026_20260902.md`
> §71 and `experiments/o026bi_teichmuller_refuted.py`.
>
> **CORRECTION 2 (O026 §72).** Target 5 below — "the general unit-leaf theorem", i.e. §61(c)'s 3-adic unit law — is **also false**:
> a 62-point pair-free *phase* word at `h = 64` has `e₃ ∈ 𝔭₃` (and `e₃ ≠ 0`), so no leaf coordinate of its kill target is a unit
> at 3. The law is exhaustively true at `h ≤ 32` (all 20,645,233,664 phase words) and false at 64. **The 3-adic alternative "T" of
> §3 is closed**, and with it targets 1 and 5; target 2 survives only in its shallow-stratum form. Safety(3) is untouched
> (`e₃ ≠ 0`) and the chain reverts to G1 + G2 at the prime 2 — targets 3 and 4.
>
> **WHAT WAS GAINED (O026 §73).** On the full-like stratum (`p₂ = 0`, §§68–70's deep branch) `e₃(U) = 0 ⟺ σ₃(G) = G³` over `ℤ`,
> which would make the quarter-lift a root of unity — impossible for `n ≥ 2`. **Safety(3) is proved there, at every conductor**,
> in three lines. And §75 adds an archimedean instrument: the mean identity `Σ_τ|e₁|_τ²/h = |T|`, safety at rung 2, a second
> proof of §73, the flatness bound `‖e₁‖_∞² ≤ 3|T| + 2` on any exact zero, and `|A|, |B| ≥ 3`. §74 is the board after all this.
> `experiments/o026bj_three_adic_refuted.py`, `o026bk_fulllike_safety.py`, `o026bl_archimedean.py`.
> The whole arc is summarised in `SYNTHESIS_SESSION_O026_71_75_20260905.md`.

Companion to `SYNTHESIS_SESSION_O026_46_53_20260904.md` (the structure theorem, the bare-pair branch, the pair + quarter family,
Newton for the core). This note covers the second arc of the session: notes `notes/PRIZE_PROOF_O026_20260902.md` §§54–70,
harnesses `experiments/o026ax…o026bh` (all pass), `THE_BOOLEAN_CHART.md` §16 bullets. Reading rule of the corpus: a later
statement wins. **Safety(3) is not proved; the prize is not proved.**

## 0. In one sentence

The phase condition splits exactly into two identities on the halves, the kill is a carry of Newton, and an exact zero would be a
phase word lying in every prime ideal — so safety follows from non-vanishing at any one prime; at the prime 2 the residual is two
sentences (G1, G2) about the bottom address bit, and at the prime 3 every phase word enumerated is a unit, with the mechanism
(norm-2 cyclotomic factors) proved on the corner words and the whole deep branch reduced to one conjecture on sums of roots of unity.

## 1. The objects (as they now stand)

- **The ring and its digits.** `R_h = 𝔽₂[w]/w^h`; digit `k` of `f` is `#{s ∈ supp f : k ⊆ s}` (Lucas; the Sierpiński gasket);
  digits `k < 8` depend only on `S mod 8` with multiplicities mod 4; even digits of `f` are the digits of the halved multiset.
- **The halves.** `A = S_even/2`, `B = (S_odd − 1)/2 ⊆ ℤ/n`, `a = e₁(A)`, `b = e₁(B)`, `Ẽ = e₂(A) + y e₂(B)`. **`e₃(S) = 0 ⟺ c(a) = aẼ
  and y·c(b) = bẼ`** (§57); over ℤ, with signs, `σ₃(a) = a(a² − 3Ẽ)`, `σ₃(b) = b(b² − 3y⁻¹Ẽ)` (§60).
- **The lift operator.** `L = (1+e₂)·( ) + (1+σ₃) + e₁F`, `σ₃(w) = w + w² + w³`, `v(T_j) = 2^{v₂(j)}`; `L(e₁) = e₃ = 0`.
- **The kill target** `t = e₃(U₊)/2 mod 2`; `t₀ = [e₂ + e₂*]_{h−v}` with `e₂*` Newton's prediction from `e₁`; in pair coordinates
  `t₀ = κ_A + κ_B`, `t₁ = κ_B`, the carries of the two identities one digit past the conductor (§58).
- **Leaf coordinates.** `ℤ[ζ_{2h}]` is free over `ℤ[ζ₈]` on `ζ^j`, `j < h/4`; `e₃(T) = Σ ζ^j C_j`; phase = all `C_j` even; the born
  bound = a unit among the first six `w`-coordinates at 2; the 3-adic law = a unit leaf at 3 (§66).
- **The primes.** `𝔮 = (1−ζ)` above 2 (the digit tower); `𝔭₃` above 3, residue `𝔽_{3^{h/2}}`, in which `μ_{2h}` is the whole
  2-Sylow and `ζ ↦ ζ³` is the Frobenius; over `𝔽₃`, `x^h + 1 = (x^{h/2} + x^{h/4} − 1)(x^{h/2} − x^{h/4} − 1)`, so `𝔭₃`-membership
  is a quarter-fold with weights `(1,0,1,−1)`, `(0,1,−1,−1)` (§65).

## 2. The mechanisms, proved or measured

| # | mechanism | status | where |
|---|---|---|---|
| M1 | mass `≡ 2 (mod 4)`; halves of equal parity; `Ẽ` a unit; `α + β` odd; the proportionality identity constrains only the even digits, admits `(1, even)`, `(even, 1)`, kills `(6,1)` at digit 7 | `[P]`, `[finite]` | §57 |
| M2 | `Im L mod w⁶` has the explicit rank-two basis `⟨w² + (E₄+1)w⁵, w⁴+w⁵⟩` / `⟨w²+w³+(E₄+1)w⁵, w⁴⟩` on the shallow stratum; mod `w⁸` it is 8-local but the leads law is a tower property | `[P]` / `[finite]` | §57 |
| M3 | the kill is a carry: `t₀ = κ_A + κ_B`; on the shallow stratum the deep half carries 1, so `d* = 0` — **G1 is one bit** | `[P]` / `[M]` | §58 |
| M4 | reverse direction: an exact zero is a Newton eigenvector `σ₃(f) = f(f² − 3e₂)`, its ideal `⟨3⟩`-stable, `f² − 3e₂` a unit of relative norm 1; the exact split into signed pair-free halves | `[P + T]` | §60 |
| M5 | **prime-choice principle**: safety(3) ⟸ no phase word vanishes at one fixed prime ideal; **3-adic unit law**: `e₁…e₅` of all 156,160 phase words at `h = 16` are units at `𝔭₃` (24 zeros expected each); at 7, 17, 31, 97 zeros come at the random rate; the prime 3 is the Elias prime (`N(3) = 3^h` = the number of ternary words) | `[T]` / `[M]` | §61, §64 |
| M6 | verifier direction: the fold AIR `e_k(U²) = e_k² + 2(−1)^k Σ_{i<k}(−1)^i e_i e_{2k−i}`; the fold's kill target is the sextic `e₂e₄ + e₁e₅ + e₆` of the support; one octave up `F_ℤ(b) = y^{h/2}F₂(b) + sextic(T_b)`, so the born bound is mod-2 on the elementary form; the plain fold is an exact zero except on the shallow stratum | `[P]` / `[M]` | §62 |
| M7 | quarter-fold: `e₁ ∈ 𝔭₃` for some word ⟺ all quarter-orbits of size 0 or 3; **no phase shadow has a quarter-orbit of size 3** (censuses `h ≤ 32`, families 64) | `[P]` / `[M]` | §65 |
| M8 | leaf lemma (sizes 1, 2, 4 give 3-units); corner theorem; the 3-adic law **proved** on all words of mass 6 and 10 | `[P]` | §67–68 |
| M9 | full configurations have trivial fold (`e₁² = 2e₂`, a Pell locator); `e₃(F) = f³/2 − w(f)` with `w` the Frobenius carry at 3, a Witt cocycle with a halving law | `[P]` | §68–69 |
| M10 | the deep branch is `π⁻¹(ker c)`; `e₁(S) = (1+i)G`, `(1+i)^{q−1} ≡ −2 (mod 9)`; **`e₃(S) ∈ 𝔭₃ ⟺ G^q ≡ G (mod 𝔭₃²) ⟺ e₃(G) ≡ e₁(G)e₂(G)`**; proved for `n ≤ 3`; **Teichmüller avoidance** exhaustive at `h = 16` (0 of 390,592) | `[P]` / `[M]` | §70 |

## 3. The chain, and the three residual sentences

Safety(3) ⟸ `d* ≤ 5` on every mixed member (lifts double, §2) ⟸ deep stratum (§11, §46, §47 `[P]`) + shallow stratum + odd–odd.

- **G1 (shallow, 2-adic).** Every shallow member is a pair of odd difference plus `(n/16)·(ℤ/16 ∖ Z)`; equivalently `κ_deep = 1`;
  equivalently the Hilbert-90 witness `H = e₂ + e₁²` fails to lift to `R_{2h}` at its first free digit; equivalently the six
  digits of wrap map plus sextic on the elementary form never all vanish.
- **G2 (odd–odd, 2-adic).** No odd sets with `a² + a^{σ₃−1} = y(b² + b^{σ₃−1})` **and** `e₂(A) + y e₂(B) = a² + a^{σ₃−1}`.
- **T (3-adic, the alternative).** *Every phase word has `e₃ ∉ 𝔭₃`.* Its `e₃` clause alone implies safety(3) with no strata. Proved
  on corner words; on the deep branch equivalent to Teichmüller avoidance; open on the shallow and odd–odd strata, which are not
  full-like.

Both 2-adic residuals live in the odd (label) digits the proportionality identity does not constrain (§59). The 3-adic law sees
the label bit as the quadratic character. That is the reason the two primes are complementary.

## 4. What would close the proof — five concrete targets, in the order I would attack them

1. **Prove Teichmüller avoidance** (§70(d)): *a sum `G` of `n ≥ 2` roots of unity of `μ_{2h}` with distinct residues mod `h/2` has
   `w(G) = e₁e₂ − e₃ ∉ 𝔭₃`.* Known: `n ≤ 3` by the product formulas `w = x₁x₂(x₁+x₂)`, `w = (x₁+x₂)(x₁+x₃)(x₂+x₃)`. Handle: the
   halving law `w(G) = w(G_e) + ζ³w(G_o) + ζG_e²G_o + ζ²G_eG_o²` with `{1, ζ}` a basis over `𝔽₃(ζ²)`, so `w(G) ∈ 𝔭₃` iff both
   `w(G_e) ≡ −ζ²G_eG_o²` and `ζ²w(G_o) ≡ −G_e²G_o`. What is missing is an invariant of `w̄(G)/Ḡ³` along the tree (for `n = 2` it is
   `(c^{1/2} + c^{−1/2})^{−2}`, `c = x₁/x₂`). A proof closes the 3-adic law on the whole deep branch — a second, independent proof of
   the stratum §46 already closed at 2, and the template for the next item.
2. **Extend the norm-2 mechanism to the shallow stratum.** The shallow members are a pair `{r, r+d}` of odd difference plus a dilated
   `ℤ/16 ∖ Z`. Their `e₁` factors as `ζ^r(1 + ζ^d)·(…)` and `1 + ζ^d` is again of norm 2. Target: show that some leaf coordinate of
   `e₃` is `2 ×` (3-unit) by exhibiting the factor explicitly, as §67 did for the pair `1 + i`. If that works for the family, then
   **G1 is bypassed**: the 3-adic law on all shallow members plus §46/§47 at 2 plus G2 would prove safety(3) without classifying
   the shallow stratum. This is the single most valuable computation-guided derivation available.
3. **Search G2 at `h = 64`** with the Witt-digit equation as the filter (§55's "one computation that matters"), restricted by L2
   (`v(e₂(A)) ≤ H/2 − 4`) and by §57's parity law. A hit falsifies (MK); no hit at 64 with the structural filters would make the
   odd–odd stratum a finite exception set to prove by hand at the exceptional depths.
4. **The classification of shallow members (G1 proper)** as a quadratic system: for a valuation-1 half `X`, `e₂(Y) ≡ y⁻¹(Ẽ*_X + e₂(X))
   mod `W^{n−1}` prescribes `n − 1` quadratic equations in the indicator of `Y`; solve for `|X| = 6` at `h = 64` by linear algebra over
   `𝔽₂` after fixing the even digits. Any solution beyond the family is a new member; none would pin G1 at 64.
5. **The general 3-adic mechanism.** Prove that for every phase word some leaf coordinate `C_j` of `e₃` over `ℤ[ζ₈]` has the form
   `2 × (unit at 3)`. Evidence: the corner theorem, the mass-6 proof, and that at `h = 16` the number of unit leaves is never 0 and the
   residues cover every nonzero element. A grading by the 2-adic valuation of the leaf-triple terms (`v(e₁(full leaf)) = 3`,
   `v(e₂) = 2`, `v(e₃) = 3`, `v(e₁(pair)) = 2`) may isolate a leading term that is a 3-unit even when the coordinate is a sum.

Any one of items 2 + 3, or 5 alone, closes safety(3) given what is banked; item 1 is the proof of concept for 5.

## 5. Harness index (all pass)

`o026ax_split_operator.py` (§57) · `o026ay_winding_carry.py [64]` (§58) · `o026az_reverse_direction.py` (§60) ·
`o026ba_prime_choice.py [e45]` (§61) · `o026bb_verifier_direction.py` (§62) · `o026bc_quarter_fold.py` (§65) ·
`o026bd_leaf_coordinates.py` (§66) · `o026be_mass6_three_adic.py` (§67) · `o026bf_corner_law.py` (§68) ·
`o026bg_deep_branch_carry3.py` (§69) · `o026bh_teichmuller_avoidance.py` (§70) ·
`o026bi_teichmuller_refuted.py` (§71) · `o026bj_three_adic_refuted.py` (§72) · `o026bk_fulllike_safety.py` (§73) ·
`o026bl_archimedean.py` (§75).

**Safety(3) is not proved; the prize is not proved.**
