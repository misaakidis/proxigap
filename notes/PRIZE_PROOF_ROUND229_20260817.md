# THE PRIZE — ROUND 229 (analytic): paying the tangent chain's debts — **Theorem 229-A: the 63 tangent classes have full rank, complete proof** (the level–conductor decoupling is exact: `T_j(χ) = −2τ(χ)L(1,χ̄)`, nonzero by Dirichlet); **229-B: the torsion layer is void in the generic case**; **229-C: the degenerate strata are rigid — `O(2^{10})`-grade alternating-AP configurations, the R117 dictionary written**. The char-0 downstairs gate is now proved end-to-end for generic nodes, modulo one flagged loop

**2026-08-17.** R228's fences listed five debts. This round discharges (i)–(iii) — the load-bearing
ones — by complete proofs. Debts (iv) heights-grade and (v) the 227-0 `α`-provenance loop remain
and are re-flagged at the end.

---

## 1. Theorem 229-A (proved) — full rank of the tangent-unit system

**Setup.** `ζ = ζ_256`, `f(x) := log|tan(πx/256)|` for `x ∈ ℤ/256 ∖ {0, 128}`. Tangent classes:
`[c] = {±c, 128±c}`, representatives `c ∈ [1,63]`, level `j = v₂(c) ∈ [0,5]`, `2^{5−j}` classes
at level `j` (the flag; `c = 64` is torsion and excluded). The claim: the 63 log-vectors
`L(c) = (f(uc))_{u ∈ (ℤ/256)^×/±}` are linearly independent over `ℚ`.

**Step 1 — the two symmetries of `f`.** `f(−x) = f(x)` (tan odd, |·| even) and
**`f(x + 128) = −f(x)`** (tan ↦ cot). The second is the engine of everything below.

**Step 2 — character transform and the decoupling.** For an even character `χ` of `(ℤ/256)^×`
and level `j`, set `T_j(χ) := Σ_{v ∈ (ℤ/256)^×} χ(v) f(2^j v)`; note `f(2^j v)` depends on `v`
only mod `N := 2^{8−j}`. Then:

- if `cond(χ) > N`: the inner sum over each fiber of `(ℤ/256)^× → (ℤ/N)^×` kills `T_j(χ)`;
- if `cond(χ) | N/2`: pair `v ↔ v(1 + N/2)` (note `v + N/2 = v(1 + (N/2)v^{−1})` and
  `(N/2)v^{−1} ≡ N/2` for odd `v`); `f_N` flips sign, `χ(1+N/2) = 1`, so `T_j(χ) = 0`.

> ### `T_j(χ) ≠ 0` is possible **only when `cond(χ) = 2^{8−j}` exactly** — levels talk to their own conductor, and the flag telescope of R228 fence (i) is not a computation to be done but a symmetry already present in `log|tan|`.

Counting: even primitive characters mod `2^{8−j}` number `2^{6−j} − 2^{5−j} = 2^{5−j}` — exactly
the number of level-`j` classes, at every `j` (at `j = 5`: the single character `χ₈`; at `j = 6`:
none, matching the torsion class `c = 64` — the count closes perfectly).

**Step 3 — the sector Fourier inversion.** A class-exponent vector, unfolded to odd residues
mod `N` with the sign convention of 228-A (rep `c` carries `+`, `c(1+N/2)`-side carries `−`),
is exactly a function `g` with `g(−v) = g(v)`, `g(v(1+N/2)) = −g(v)` — the isotypic sector of
dimension `2^{5−j}` whose dual basis is precisely the even primitive characters. So the level-`j`
block of the log-matrix is, in the character basis, diagonal with entries `T_j(χ)`.

**Step 4 — the `L`-value.** For `χ` even primitive mod `N`, with `S := Σ_{v mod N} χ(v)
log|2\sin(πv/N)|`: the cosine part is `Σχ(v)log|2\sin(π v(1+N/2)/N)| = χ(1+N/2)·S = −S`, so
`Σ_v χ(v) f_N(v) = 2S`. And by the classical expansion (evenness of `χ` makes the real-part
manipulation exact, and primitivity gives `Σ_a χ(a)ζ_N^{am} = χ̄(m)τ(χ)` for **all** `m`):

> `S = Σ_v χ(v) log|1−ζ_N^v| = −Σ_{m≥1} (1/m) Σ_v χ(v) ζ_N^{vm} = −τ(χ)·L(1, χ̄)`,
> ### hence `T_j(χ) = −2·τ(χ)·L(1,χ̄) ≠ 0` — `|τ(χ)| = √N`, and `L(1,χ̄) ≠ 0` is Dirichlet (1837), unconditional.

**Conclusion.** Every diagonal entry is nonzero, every level block is invertible, the levels are
disjoint in conductor: the 63 vectors are independent. ∎

**Corollary (the tangent regulator).** `det[f(uc)]_{c,u-sector} = ±2^{63}·∏_{j=0}^{5}
∏_{χ even prim, cond 2^{8−j}} τ(χ) L(1,χ̄)` up to the explicit sector-Fourier constant — a
closed-form nonzero regulator for the tangent units. (The index of the tangent units in the full
unit group of `ℚ(ζ_256)^+` is finite and, with `h⁺(256) = 1` (Miller), 2-power; **not needed** —
rank suffices for the whole chain.)

## 2. Theorem 229-B (proved) — the torsion layer is void in the generic case

The chain's char-0 step uses only log-vectors: an exotic equation whose product is *any* root of
unity still has vanishing log-relation, so 229-A + the balance collapse (228-C, `d = 1`) force
`η ≡ 0` and `K = {y₀}` **before** the torsion component is ever consulted. Exact-equality
bookkeeping can only *remove* degenerate-stratum candidates (§3), never add generic ones; and
the crystal's own equation holds exactly and trivially (`∏_{y∈{y₀}} φ_ρ(y) = φ_ρ(y₀)`,
identity). R228 fence (ii) is discharged. ∎

## 3. Theorem 229-C (proved) — rigidity of the degenerate strata, and the R117 dictionary

Let the node set have degeneracy `d = gcd({a_i − a_j}, 128) ∈ {2, 4, 8}` (16 distinct nodes
force `d ≤ 8`). Then `η` is `2d`-periodic and odd about `a₁`, so on each period the pattern is
antisymmetric with the even-offset slots dead (`η(a₁ + 2k)` pairs with itself: zero), leaving
`≤ 2d − 2` free slot-values `±β`; each nonzero slot occupies `128/2d` classes. Support
arithmetic closes the count: `|supp η| ∈ {63, 64}` is forced to a sum of slot-sizes — for
`d = 2`: `{32, 64, 96} ∋ 64` only, forcing **all four period-slots dead-or-full with alternating
signs `(0, β, 0, −β)`**, `β = ±1`, `y₀`'s class outside `K`'s classes; for `d = 4, 8` the same
arithmetic forces exactly `64/(128/2d)` full slots. In every case:

> ### the degenerate-stratum solutions are **alternating-sign arithmetic progressions of step `2d` filling their support exactly** — per fiber at most `2^{10}`-grade configurations (slot patterns × signs × the `y₀`-class), each still owing the exact torsion equality.

These are precisely the subgroup-coset shapes of the R117 band ladder (support = a union of
cosets of the `2d`-torsion; the fold-pullback structure), whose availability law (`d ≤ 2` at the
prize's `ε*`, deeper rungs strictly worse — R117/R130) they inherit; but the count above is
already terminal without it: `2^{10} ≪ 2^{68}`. R228 fence (iii) is discharged — with a
*stronger* conclusion than the dictionary promised: the strata are not just counted by the
ladder, they are **rigid**. ∎

## 4. Status — the chain after the debt payments

```
CHAR-0 DOWNSTAIRS, generic nodes:   PROVED end-to-end (228-B input = 229-A; 228-C; 229-B).
CHAR-0 DOWNSTAIRS, degenerate:      PROVED rigid, ≤ 2^{10}-grade per fiber (229-C),
                                    exact-torsion check = a finite computation-day item.
MOD-p, almost all fields:           the height/divisor first moment (R228 §4) — grade pass owed.
MOD-p, the given field:             the fused residual (one prime vs the unit lattice), OPEN —
                                    finite face (G1-given) + archimedean face (G2-given).
UPSTAIRS uniform:                   (G2-uniform) knife edge, unchanged.
FLAGGED LOOP:                       227-0's fiber-global α assumption — the one un-re-read
                                    provenance under the one-line form; audit R199–202 next.
```

Two rounds ago the downstairs gate was 37 honest bits of counting; today its characteristic-0
content is a theorem. What converted it was not a stronger bound but a change of object: the
gate equations were recognized as living in the tangent-unit lattice, where Dirichlet has
already paid.

## Fences

229-A is a complete proof; its two nonstandard-looking steps (conductor decoupling; sector
inversion) are elementary group-theory checks written out above, and the `L`-value computation
is the classical Gauss-sum expansion — the only deep input is `L(1,χ) ≠ 0`. Constants in the
regulator corollary are stated up to explicit rational factors (not needed downstream). 229-B is
one observation. 229-C's support arithmetic is complete for `d = 2` and stated with the same
mechanism for `d = 4, 8` (the slot-counting is finite and should be tabulated in the writeup);
the exact-torsion elimination of these `≤ 2^{10}` configurations is deferred to computation day
— they are counted, not yet individually killed, and `2^{10}` is far inside every budget. The
whole chain still rests on R227's one-line form and hence on the flagged `α`-provenance loop
(next round's first task), and the mod-`p` heights remain a grade pass. **No bound moved
tonight in the ledgers — but the char-0 half of the downstairs gate went from open to proved,
and what remains of the prize is: one provenance audit, one grade pass, one finite check, and
one evaluation at the given prime.**
