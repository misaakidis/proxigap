# Briefing for a new agent — 2026-09-18 (supersedes nothing; read after `BRIEFING_FOR_A_NEW_AGENT_20260917.md`)

*An orientation document for one session's work (2026-09-18). Status tags as in `AGENTS.md`. Everything
is in two notes and two harnesses (commits `bb96b091`, `dc630559`, `fe154db6`, `05b2aaee`); `corpus/` was not touched.
**The prize is not proved. `(K1)` is not proved.***

- `notes/THE_SECTION_FREE_FRAME_20260918.md` + `experiments/ns1006a_section_free_frame.py` (`PASS A1–A4`) — the general-line problem.
- `notes/THE_TOTAL_DEPTH_LAW_20260918.md` + `experiments/ns1006b_total_depth_law.py` (`PASS L0–L9`, ~45 s) — upper bounds on valuations.

## 0. Five things that will cost you a round

1. **`(K1)` is not the prize.** `(E0)` is an equality: `ε_mca·|𝔽| = \max_ℓ\#\{γ : u+γw ∈ W_T,\ ℓ ⊄ W_T\}`, `W_T` the span of `t`
   moment vectors. `(K1)` is the base case of the monomial-line route only. The fold of a monomial line is
   **not** monomial once the piercing set has unpaired points, so the general-line problem is the only
   fold-closed statement (FRAME §5¾, §5⁹⁹⁹⁄₁₀₀₀).
2. **A monomial-pair maximum is not the census.** At `(n,k,a) = (32,24,2)` a two-term line carries `26 245`
   certificates against `520`, because the window condition lands on `e_t(T) = ∏T ∈ μ_n` (price `\log n`, not
   `\log|𝔽|`). Always search two-term lines; use a large prime (`p = 1179649`), since at `p = 12289` the accident
   term `\binom nt/p^{a−1}` is `≈ 74` and swamps the structure (FRAME §4, §5⅝).
3. **B130's "extremality fails" is the additive term.** A line picks up `≈ 2N/a` arbitrary sets by linear
   algebra plus `≤ t+1` sparse-line certificates; at `n = 16` that exceeds the census. It is `O(n)` and
   irrelevant at prize scale (FRAME §2–§4; `[D]` for the reading, B130's own lines not re-run).
4. **No statement about single zeros can be the fundamental one.** "Every cancellation is forced by a
   symmetry" is false: `\{0,2,6\} ∪ \{±1,±3,±4\} ⊂ ℤ/16` has `e_2 = 0` with no symmetry (pairs on the bisectors of a set).
   The fundamental statement has to be about bulk (FRAME §5⁹⁹⁄₁₀₀).
5. **Do not induct on `|T|`.** One-point forms of both new laws are false, with witnesses (LAW §4, L3).
   Induct on the binary tree (even/odd split), which preserves pair-freeness.

## 1. The most fundamental statement `[C]`

> **(PERIOD)** On `μ_{2^m}`, a window of `L` vanishing coefficients in `∏_{τ∈T}(X−τ)·s(X)` is bought in bulk only by a
> period longer than the window: all but `\mathrm{poly}(n)` of the sets achieving it on one line with distinct `γ` are
> `T = F ⊔ π_M^{−1}(\hat T)` for one common `M = 2^μ ≥ L`, `|F| ≤ M − L`; reflection and the norm discount `O(1)` conditions.

(PERIOD) + Lam–Leung's count `[P]` + the mod-`p` accident count (`(K2)`, a lattice computation) is the whole
prize, both sides. `(K1)` is neither implied nor needed. Evidence: exact searches at `n = 16, 32` only. At
the horizon `(16,8,3)` every one of `23` piercing sets on the best line is bought by period, reflection or
norm (FRAME §5⅞; these are R278's torsion cosets, seen on a non-coordinate line).

**What is proved toward it.** Separation lemma and triple lemma (close sets ⇒ sparse line ⇒ `≤ t+1`
certificates); three far conditions are independent; the window-against-period identity (`a ≤ M` ⇒ the `a`
conditions collapse to rung `1` of the folded code); and the two fold theorems:
- **Theorem 5** `[P]` — a gap of length `L` in `E_T`, `T = A ⊔ ±P`, forces `≈ (L−|A|)/2 − 1` consecutive zeros in the
  record polynomial of `P` one conductor down (Bezout on the even/odd parts of `E_A`; valid over the split prime).
- **Theorem 6** `[P]` — if `T` pierces `s` at rung `a`, then `V = T^2` pierces both parity lines `s_e, s_o` at the same `γ`
  at rung `(a−|A|)/2` in `RS[μ_{n/2}, k/2]` (multiply by `\mathrm{adj}` of the twist). *Every unpaired point costs half a rung.*
  Verified `600/600`.

So **(PERIOD) for monomial lines `⟸ (K1)` + Theorem 5**, and for general lines the one missing statement
is *the independence of the cone conditions (each unpaired site's error is isotropic for `e_1^2 − ye_0^2`) from
the folded window conditions* — one transversality statement per fold. No framework supplies it:
Manin–Mumford sees the structure but has no Galois leverage (the line's field contains the torsion) and
no bound at dimension `≍` order; higher-order MDS needs generic points; Littlewood–Offord is `(K2)`.

**Unified form (FRAME §5⁹⁹⁹⁹⁄₁₀₀₀₀).** Both open lemmas are one statement, **(LIFT)**: *at every fold, the `α` conditions carried
by the singly occupied sites are independent of the conditions already imposed one conductor down.* Its
valuation form is (BF) below and gives `(K1)`; its counting form gives (PERIOD); the base of both inductions is
rung `1`, i.e. Lam–Leung over `\barℚ` and `(K2)` at the named prime. Lifting adds exactly `α = |A|` conditions `[P]`, and the
twist is invertible because `A` is pair-free. **To close: (LIFT) in two forms, and `(K2)`.**

## 2. The keystone, as an upper bound `[C]` with proved cases

> **(TD)** pair-free `T`: `Σ_{0<j<n}v(e_j(T)) ≤ Ω(T) = Σ_{a<b}2^{v_2(t_a−t_b)} = v\big(∏(x_a+x_b)\big)`  — implies `(K1)`.

Source: Orlando's formula `∏_{a<b}(x_a+x_b) = \det[\text{Hurwitz}(e_j)]`, diagonal `= ∏e_j`. `Ω` is section-free and equals
`\binom n2 + Σ_r2^{r−2}(c_r − n)`, `c_r` the collision energy of `T \bmod 2^r` (energy at subgroup frequencies only).
Forms, all with `0` violations where tested: butterfly **(BF)** `D(S⊔U) ≤ D(S)+D(U)+|S||U|`; truncated **(TD_s)** for
every `s`; **(TD₂)** sign-free over `𝔽_2[q]` for any distinct integers (all `65 519` subsets of `[0,16)`); **(TD₄)** for
*every* subset when `s ≤ 2h = v(4)`, sharp; **(QK1)** `z ≤ \max(0, 2w−1)` vanishing records against antipodal pairs,
all subsets of `ℤ/16`. Survived a break attempt at conductor `128`.

**Proved:** the no-tie formula `v(e_j(A⊔ζB)) = \min(v(P_j+Q_j), 1+v(Q_j))` (the only source of upper bounds found);
(BF) for `|B| = 1` and for `2+2`; hence (TD) and `(K1)` with explicit depth for `|T| ≤ 4` and all caterpillar sets;
**Theorem 3**: every `|B|` consecutive records of `A⊔ζB` contain one of depth `≤ 1 + v(a_j) + Ω(B)`; **Theorem 4**: (TD_s)
is trivial for `n ≥ 3s`; digit locality (digits below `2^ℓ` depend only on class sizes mod `2^ℓ`) and the first
digit in closed form (`\mathrm{ord}\,e_j = 1 ⟺ \binom nj` even and `|U|\binom{n−1}{j−1}` odd).

**Measured structure:** `D` is a function of the binary tree shape on `18/19` shapes at `h = 8`; depth profiles
are section-independent on `296/300` folds at `h = 16`, `120/120` at `h = 32`; `D` is constant under relative
rotation of the two half-circles in `12/13` butterflies.

**The remaining lemma:** `P_j + Q_j` is the record of the multiset `A ⊎ B` one conductor down (pairs allowed)
minus a term of order `π'`. (TD₄) is the closed statement to induct on; beyond `s = 2h` pair-freeness must enter.

## 3. Closed this session — do not re-run

Schur `Q`-functions / Hall–Littlewood at `ζ_p` (= NS1003 §53's ladder); the evaluation-side expansion (pure
cancellation); the characteristic-2 "square recursion" (Frobenius rescaling); tropical dominance of the
Hurwitz diagonal (false at `n = 4`); leading Hurwitz minors (false); per-octave law `Z_s ≤ W_s` (false);
multiset (TD) (sparse exceptions, e.g. `\{1,1,i,i\}`); deletion monotonicity for (QK1) (false); the
multiplicative fold `E(X)E(−X)` for any descent (doubles rate *and* error; trivial below Johnson);
hafnian `J!\,e_J = \mathrm{haf}[x_a+x_b]` (true, not a Pfaffian, not an engine); weighted `(K1_{loc})` with `2`-adic unit
weights (no counterexample, no leverage).

## 4. Next actions, in order

1. **Break attempts first**: (TD), (QK1), (BF) at `2h = 256` on coset-structured small sets and near-full
   folds, with the packed-ring tool. Three earlier laws died between `h = 16` and `128`.
2. **(BF) mod 4 for arbitrary `A, B`** — the first version where statement and hypothesis are both closed.
3. **The second digit in closed form** on size-trees, and "carries ≤ pairs" at level 1 (LAW §3¹⁰²³⁄₁₀₂₄).
4. **Transversality of the cone conditions** at one fold, at `n = 32`: for a fixed line, count lifts of a
   folded piercing `V` to `T` with `α` unpaired points and compare with `|𝔽|^{−α/2}` (FRAME §5⁹⁹⁹⁄₁₀₀₀).
5. Re-price the margin at `a^*` over **all** structured lines (two-term, norm-discounted, reflective).

## Fence

Every `[P]` above has its proof in the two notes; every count is exact in its stated range and no
further. (PERIOD), (TD) and (QK1) are conjectures. The scratch scripts named in the notes are not in the
repository. **The prize is not proved.**
