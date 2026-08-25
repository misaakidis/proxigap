# PRIZE ROUND 485 — the renormalization in one formula `(a,u) ↦ (a+u)/2`, the exact copy chain, and the two kernels that remain when the collision law exits the critical path

**2026-08-25. Analytical/symbolic.** Telescoping from the horizon with "all rungs equally rigid".
Three results: **(1)** the per-stratum renormalization law collapses to a single formula, mass- and
condition-exact at every rung, every stratum, every rate; **(2)** it yields a proved **chain of
exact set containments** from any rung down to the *free* image — the attack's parametric skeleton;
**(3)** re-running the safety budget with this law shows the safety half can be closed by a **union
bound plus family anticoncentration** — no image/collision statement needed — so the collision law
(item 68) **leaves the critical path**, and exactly two elementary kernels remain.

---

## 1. The renormalization law `[P]`

Stratify rung `a` at length `n` (rate `ρ = 2^{−τ}`) by the carry size `u = |U_0|` (`u ≡ a ≡ m
(mod 2)`, B83). Mass bookkeeping is automatic: `m = n − n/2^τ − a`, `m_1 = (m−u)/2`, and
`m_1 = n/2 − n/2^{τ+1} − a′` **forces**

> ### `a′ = (a+u)/2` — **stratum `u` of rung `a` descends to (a banded form of) rung `(a+u)/2` at half the length.** Mass, condition count, and certificate all agree.

Checks against everything proved: `u = 0`: `a ↦ a/2` (item 57; at `a = 2` this is rung 1 — the
*free* stratum, the crystal image). `u = 1`: `a ↦ (a+1)/2` (R484). `u = 2`: `a ↦ a/2 + 1` (`a = 2`:
B63's fixed point `2 ↦ 2` ✓; `a = 4 ↦ 3` ✓ — R484's "dependent row" is exactly the condition-count
correction this formula predicts). The Sylvester–Habicht rank calculus (B84) supplies the
independence of the surviving conditions at the checked ranks, with determinants `±∏(u+u′) ≠ 0`.

Two structural corollaries:

- **Descent never lowers the rung**: `a′ = (a+u)/2 ≥ ⌈a/2⌉`, with equality only at minimal carry.
  Deep-carry strata land at *higher* rungs, whose censuses are exponentially smaller. **The
  recursion is a contraction in the (rung, length) lattice toward safe territory; only the shallow
  strata are marginal, and those are exact copies.**
- **The rung ladder and the carry grading are conjugate**: descending one level trades carry for
  rung. *The carry you generate at this level is the rung you occupy below* — the Merkle statement,
  as a formula.

Galois reading (one line): the polyphase split is the trace/anti-trace decomposition for
`Gal(ℚ(ζ_n)/ℚ(ζ_{n/2})) = ⟨x ↦ −x⟩`: **verify reads the trace (it descends); build writes the
anti-trace (it stays).**

## 2. The exact copy chain — the attack skeleton `[P at the alive pencils]`

At `u ≤ 2` the descended system is not merely banded but the **verbatim binomial** rung-`a′`
problem, and the certificate coefficient is a unit times the level-down certificate (`u = 0, 1`:
coefficient `±1`; `u = 2`: B63). Hence, at every alive pencil:

> ### `Bad(a, n) ⊇ (unit)·Bad(⌈a/2⌉,\ n/2)` — an exact set containment, mass- and pencil-compatible.

Instance bookkeeping (`ρ = ½`): `Bad(3,256) ⊇ ±Bad(2,128)` (`u=1`; `m: 125 ↦ 62 = m(2,128)` ✓;
alive rung-3 pencils `j ≡ 2 (4)` map **onto** the alive odd rung-2 pencils `j/2` at `n/2` ✓);
`Bad(4,256) ⊇ Bad(2,128)` (`u=0`); `Bad(2,N) ⊇` **the free image** (`u=0` at `a=2` descends to rung
1 — no condition). *(Parity subtlety, checked: at rung 3 the `u=1` stratum of an odd-`j` pencil
would collapse to `cert ≡ 0`, but those pencils have empty families by double Lucas — the copy and
the aliveness select the same parity.)* Iterating:

> ### `Bad(a, n) ⊇ Bad(2,\ n/2^{⌈\log_2 a⌉−1}) ⊇ (unit)·J\big(n/2^{⌈\log_2 a⌉}\big)`,

`J(N)` = the free image of one elementary symmetric function on subsets of `μ_N` (the `4, 20, 2004,
66{,}581{,}060` object). With one-sidedness (item 3: `|Bad|` monotone along the rung ladder) this
squeezes the census between **consecutive bracket copies**: the dyadic brackets `(2^s, 2^{s+1}]` are
the census's natural quantization, each bracket edge a square root.

**Consequence for two-sidedness at deployed lengths.** If the answer rung sits just past a bracket
edge, `a^* = 2^{s}+1`-shaped, then the attack at `a^*−1 = 2^s` inherits the copy **one bracket up**
— a census that is the *square* of the safe one. The 7-bit tightness of the instance (`n = 256`,
where `a^* ∈ {2,3,4}` and the brackets are degenerate) is an artifact of small `n`; parametrically
the attack margin at the answer point is enormous, and the exactness burden shifts to the
*within-bracket* factor only.

## 3. The safety budget, re-run: union bound + anticoncentration suffices `[route + feasibility numbers]`

Give up all fibre information (`fibre ≥ 1`): `|Bad(a,n)| ≤ |ℱ(a,n)|`, and the family **partitions**
by `(U_0, T_1)` — the union bound over carry words is *exact* on families:

> `|ℱ(a,n)| = Σ_u Σ_{U} \#\{T_1 : \text{the descended banded conditions hold}\}`.

By §1 the descended system at stratum `u` has `(a+u)/2 − 1` conditions (minus the computed
merges/kills, which only help). If a **family anticoncentration lemma** holds —

> **(K-S)** for every non-degenerate band `q` of the nucleus, `P_{T_1}\big[⟨q, \text{window}(T_1)⟩ = 0\big] ≤ 2^{−α N}` at length `N`, with `α > 0` uniform over the finitely many band types —

then the sum closes with room. Feasibility at the instance (`a^* = 3`, `n = 256`, allowance
`2^{127}`): the `u = 1` term is the exact rung-2 copy at 128 (`≈ 2^{62}`); the `u = 3` term is
`≤ C(128,3)·2^3 · C(128,62) · AC^2 ≈ 2^{21.6+124.4−2·56} ≈ 2^{34}` (taking the *measured*
anticoncentration `2^{−56.5}`-ish, i.e. 24× uniform); deeper `u` decay geometrically (each unit of
`u` buys half a rung of extra conditions and pays only `\log n` bits of multiplicity). Total
`≪ 2^{127}` with **~50 bits to spare** — the slack absorbs the union bound, the forfeited grain
factor `g`, and any polynomial slop in (K-S).

> ### So the safety half needs **no image bound, no fibre bound, no collision law**. The degenerate bands (identically-zero on substrata — the pairing-lemma strata) are not exceptions but *transitions*: the condition is free there, the stratum descends further, and §1's formula re-books it at the next level. The finite-state machine tracks (rung, band type); (K-S) is applied only at non-degenerate steps.

## 4. The kernel inventory after this round

| kernel | statement | side | status |
|---|---|---|---|
| **K-A** (free binding) | the free image `J(N)` of one middle elementary symmetric function is `≥ 2^{βN}` — equivalently, distinct subsets have distinct `k`-th antipodal-imbalance vectors up to rotation and bounded fibre | attack | `k = 1`: **proved exactly** by shell rigidity — `e_1(V) = e_1(V′) ⟺` identical lone parts, so the image is `Σ_l C(h,l)2^l`-exactly; `k = r−1`: proved by reciprocity (`e_{r−c} = e_r·e_c(V^{−1})`); `k ↔ r−k` symmetric; **middle `k` open** (= R464's measured `J(M) ≈ 2^M/2M`) |
| **K-S** (family anticoncentration) | every non-degenerate nucleus band vanishes on at most a `2^{−αN}` fraction of configurations | safety | open; family-side only — exact counts exist at shallow strata, the kills (B76) and profile (B75) bound band values already, and no vacuity theorem addresses the family side |
| ~~item 68~~ (collision law) | fibres = symmetries + level-down ties | — | **exits the critical path**: needed only to pin the census exactly, not to decide `δ^*` |

Both kernels are elementary, parametric, and about *one level* (the tower is handled by §1's
contraction). K-A is a constructive injectivity — the builder's Merkle direction; K-S is a
one-in-`2^{αN}` rarity — the verifier's. **Building and verifying, one lemma each.**

## 5. Owed

1. **K-A, middle `k`**: the numeral/greedy injection (B55's positional-numeral mechanism at the
   free level — choose per-level cells whose move-increments `(v−v′)e_{k−1}(·)` occupy distinct
   `𝔮`-digit positions; the valuations `2^{v_2(Δ)} + v(e_{k−1})` are controllable by the lowbit
   law). Target: `J(N) ≥ 2^{βN}` unconditionally.
2. **K-S**: prove the width-1 case first — `P[e_i(T) = 0] ≤ 2^{−αN}` — by the family-side automaton
   (the descent forces per-level events with computable transition counts); then uniformity over
   the nucleus's band types.
3. The within-bracket factor (for exactness at non-edge answer rungs, if the menu's parameters land
   there).
4. General-rate (`τ > 1`) bookkeeping of §1–§2 (the formula is rate-uniform already; the alive-pencil
   maps need the base-`2^τ` version).

## Fences

§1 is proved (mass identity + B84's row calculus; the `u ≥ 3` descents are *banded*, not verbatim,
and are claimed only as such). §2's containments are proved at the alive pencils with the instance
bookkeeping checked line by line; the bracket/squaring consequence assumes the answer rung sits at
a bracket edge, which is *generic* but not proved for the menu's exact parameters. §3 is a route
with a feasibility calculation that uses one **measured** number (the anticoncentration constant);
(K-S) itself is open. §4's table is the honest reorganization. **The prize is not proved.**
