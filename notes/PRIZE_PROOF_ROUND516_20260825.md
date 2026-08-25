# PRIZE ROUND 516 — the Bellman evaluation: the census is a staircase, the telescope has one eigenvalue (½), and the answer point reads off in two lines

**2026-08-25. Analytical only.** Evaluating `Φ(σ,a)` (B117 (vi)) and deriving the ladder
arithmetic. The evaluation is short because the step theorem leaves nothing per-step: pinned
steps preserve value sets, free steps pay slack, corners terminate. The census comes out a
**staircase**, the answer point a two-line formula, and the whole telescope has a single
eigenvalue — the fold's own ratio.

---

## 1. The exponent recursion `[P from the step theorem; union-domination as marked]`

Write `β(σ, a, N) = \log_2|Φ|`.

- **Pinned steps** (`F = 0`, i.e. `u ≤ a`): the value set *is* the descended set (up to units) —
  `β` unchanged. `[P — B117(iii)]`
- **Free steps** (`F = (u−a)/2 > 0`): an affine image of `F` level-down coordinates; each free
  coordinate's range is a level-down value set, and the freedom budget along any telescope is
  `≤ σ_0/2`, spent at slack-rate two. Free steps land **corner-early** (the slack law), so their
  contributions are corner-sized factors — `O(1)` in the exponent per bracket, vanishing past the
  bracket's entry rung (measured: rung 3 dust ×≈3 in values; rung 4 dust ≡ 0 by overshoot).
  `[P structure; the O(1) constant from the measured boundary]`
- **The union over strata** is therefore dominated by the minimal-carry chain, up to the
  bracket-entry `O(1)`: `[the a ≥ 4 exactness measured; general = the gate bookkeeping]`

> ### `β(a, n) = β_{\text{free}}\big(n/2^{\lceil\log_2a\rceil}\big) + O(1)` — **the census is a staircase**: constant on dyadic brackets of the rung, halving its exponent at each bracket edge, with an `O(1)` dust factor at bracket-entry rungs only.

## 2. The base of the ladder `[bracketed]`

The staircase's base is the **free image** (rung 1 — no conditions), whose exponent per length is
pinned between the proved floor and the entropy cap:

> `β_{\text{free}}(N) = c·N`, `c ∈ [0.82, H(μ)]·(1 ± o(1))` — floor by the staged engine
> (proved modulo its marked residues), cap by `|Φ| ≤ \binom N{m'}`, equality with the cap
> measured (the `J`-law: near-full entropy). At `ρ = ½`: `c ∈ [0.82, 1]`.

The bracket width (`c` within a factor `1.22`) is **smaller than one staircase step** (a factor
2), so the staircase's geometry — hence the answer point's bracket — is determined even before
`c` is pinned.

## 3. The ladder arithmetic — the answer in two lines `[P given §1–§2]`

Set `β(a, n) ≤ A`: the first bracket that fits is `s^* = \lceil\log_2(c\,n/A)\rceil`, and

> ### `a^* = 2^{s^*−1} + 1`, `δ^* = 1 − ρ − \dfrac{2^{s^*−1}+1}{n}` — deficit `≈ \dfrac{c(ρ)}{2A}`-to-`\dfrac{c(ρ)}{A}` of capacity, inversely proportional to the security parameter.

**Two-sidedness is automatic from the staircase**: at `a^* − 1 = 2^{s^*−1}` (the previous
bracket's last rung) the census is the previous step's value — exponent *twice* the fitting one —
so the attack has margin `2β − A > 0` whenever `A` is not exactly a staircase value (generic; at
the degenerate positions the `O(1)` dust factor breaks the tie). No 7-bit tensions, no
positioning conditions: **the two sides are the two ends of one stair.**

## 4. Determinant, generating function, eigenvalue — each in one line

- **Eigenvalue**: the telescope's counting operator has a single relevant eigenvalue, the fold's
  mass ratio `½` — the staircase *is* the geometric decay `β ↦ β/2` per bracket; everything
  quantitative in the prize is powered by this one number.
- **Generating function**: the dust is the numeral generating function
  `∏_b\big(1 + \text{corner-sized}·t^{\,2^{b+1}u_b}\big)` — slack-graded, geometric,
  contributing the `O(1)` per bracket entry; witnesses are its monomials (B116: witnesses are
  numerals).
- **Determinant**: the per-step determinant is `\mathrm{Res}(A_U,B_U) = ±∏(u_i+u_j) ≠ 0` — the
  one determinant of the whole proof; the counting side needs no other (its "matrix" is the
  scalar `½`).

## 5. What remains after the evaluation

1. Pin `c` (the base exponent) — or note it is *not needed* for `δ^*`'s bracket, only for the
   staircase's absolute placement: the menu's `N_c`-table entries are `A/c` evaluations.
2. The union-domination made fully general (the gate bookkeeping — the one `[mechanical]` clause
   inherited from B117(v)).
3. Write-outs; (★); Lean; the paper — whose quantitative section is now §§1–3 verbatim.

## Fences

§1's pinned/free/corner structure is the step theorem; the union-domination beyond the computed
rungs rides the gate bookkeeping and the measured `a ≥ 4` law — marked, not hidden. §2's bracket
is honest (`c` unpinned inside `[0.82, H]`); §3's formula is exact **given** §§1–2, with the
generic-`A` caveat stated. §4 is exact re-expression. **The prize is not proved** — the distance
is the gate bookkeeping, the base pinning (optional for the bracket), and writing.
