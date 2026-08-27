# PRIZE ROUND 585 — THE ANTICHAIN GIVES THE DEPTH EXACTLY: `v_𝔮(e_j) = min_s(h·v₂(b_s) + s)` with NO ties possible, so the digit ladder's step count is a formula rather than a search, and Lucas is the `s = 0` term. Also: the signs first enter at digit level 1, and the round's honest verdict — **the ladder decides, it cannot prove**

**2026-08-27. Horizon route, R584 continued.** R584 left the interior-mass residue as "where parity
fails, `2 | e_j` — divide and recurse". This round works that out symbolically. The outcome is an
exact depth formula from the strong antichain, an exact account of where the signs enter, and a
structural verdict about what the digit ladder can and cannot do. Two of my own claims from the
working are corrected in §6. Verification: `experiments/r585_{antichain_depth,digit_ladder,stress,
next_level,next_level_cells,no_descent}.py`.

---

## 1. The digit expansion, exactly `[P]`

A configuration is a support plus signs: `u_s = s + h·ε_s`, `E = \{s : ε_s = 1\}`. For a `j`-subset
`A` of the support with `ΣA = qh + r` (`0 ≤ r < h`), `S_A ≡ r + h(q + |A∩E|)`, so the coefficient of
`e_j` at position `r` is

> ### `δ_r = Σ_{ΣA ≡ r (h)} (−1)^{⌊ΣA/h⌋ + |A∩E|}`

**Level 0 is sign-free.** Mod 2 every sign is `1`, so `δ_r ≡ N_r`, the subset-sum count — which is
R584's statement and R583's horizon proof, both explained: level 0 asks about the *support alone*.

**Level 1 is where the signs enter.** Writing `δ_r = N_r − 2N_r^−`, `δ_r/2 ≡ N_r/2 + N_r^−`, and
`N_r^−` depends on `E` through `|A∩E| \bmod 2` — R575's odd-cut functional.

> ### The signs first become visible at digit level 1. That is B160(iii)'s sign-blindness, R578's "the sub-`h` world is Boolean", and the `𝔽₂ → ℤ/4` lift — one line of arithmetic instead of three separate observations.

## 2. THE ANTICHAIN DEPTH FORMULA `[P; verified 2100 configs, n = 16, 32, 64]`

Write `e_j = Σ_{r<h}δ_rζ^r` and expand in the uniformiser `q = 1−ζ` via `ζ^r = (1−q)^r`:

`e_j = Σ_s b_s q^s`, `b_s = (−1)^s Σ_r C(r,s)δ_r` — equivalently `Σ_s b_sq^s = D(1−q)` for
`D(X) = Σ_rδ_rX^r`, so **`b_s` is the `s`-th Hasse derivative of the coefficient polynomial at
`X = 1`**, i.e. the coordinates of `e_j` in the uniformiser basis.

The term `b_sq^s` sits at depth `h·v₂(b_s) + s`. **These depths are pairwise distinct**: a tie needs
`h(v₂(b_s) − v₂(b_{s'})) = s'−s` with `|s'−s| < h`, forcing `s = s'`. So nothing can ever cancel —
the strong antichain, with no hypothesis whatever — and

> ### **`v_𝔮(e_j) = min_{s<h} ( h·v₂(b_s) + s )`, the minimum always uniquely achieved.**

**Lucas is the `s = 0` term.** `b_0 = Σ_rδ_r = C(m,j) − 2·(count above the half)`, so
`b_0 ≡ C(m,j) \bmod 2`; hence `C(m,j)` odd ⟹ `b_0` odd ⟹ `v_𝔮(e_j) = 0`. Not imported — derived.

## 3. The ladder's step count is a formula `[P]`

> ### halvings needed before a coefficient comes out odd `= min_s v₂(b_s)`, and the surviving coefficient sits at position `s`.

So the recursion is not a search: at each configuration the terminating level can be read off.

## 4. Measurements `[M]`

- **One halving always sufficed** on every parity-failing cell tested: `(10,3)`, `(8,4)`, `(10,5)`,
  `(12,6)`, `(12,2)` at `h = 16` — ≈3,800 configurations, `e_j` never zero, halvings needed always
  exactly 1.
- **The failure never descends.** Splitting a parity-failing support, *neither half fails* — 0% in
  all five cells. So the level-`k` failure is created by the coupling of two clean halves, not
  inherited; **there is no descent to run on the failure set.**
- **Stress test of "one halving suffices"** (= `v_𝔮(e_j) < 2h`) at `n = 32` (`2h = 32`), 40k random
  configurations: deepest `v` found `18` (`j=3`), **`26`** (`j=4`), **`26`** (`j=5`).

## 5. THE VERDICT: the ladder decides, it cannot prove `[the round's point]`

Termination is bounded — `v_𝔮(e_j) ≥ h·min_s v₂(b_s)` and the product formula gives
`v_𝔮(e_j) ≤ h·log₂C(m,j)`, so `min_s v₂(b_s) ≤ log₂C(m,j)`. **But `|N(e_j)| ≥ 1` presupposes
`e_j ≠ 0`, which is the theorem.**

> ### Every reformulation in this sequence — the `𝔽₂[w]/(w^h)` ladder, parity as a subset-sum count, the basis statement, the Frobenius descent, the signed-count form, and now the depth formula — is **exact**, and **none supplies an inequality**, because the inequality they need is equivalent to the conclusion. The digit ladder is a complete decision procedure with a computable stopping rule. It is not a proof, and no further change of coordinates will make it one.

**What would break the circle**: a bound on `v₂(b_s)` derived *directly* from the integers
`b_s = ±Σ_r C(r,s)(P_r − P_{r+h})`, without routing through `N(e_j) ≠ 0`. At the horizon that is
done for `s = 0` — R583's negation involution makes `b_0` odd. Off the horizon the involution is
unavailable (R584 §4: the horizon is the unique affine-invariant support) and no substitute exists.

## 6. Corrections owned

- **In-working:** I asserted `v_𝔮(e_j) ≤ h·v₂(C(m,j))` from the `s=0` term. **False** — `b_0` is only
  *congruent* to `C(m,j)` mod 2, not equal, so `v₂(b_0)` can exceed `v₂(C(m,j))`. Counterexample from
  §4: `n=32, j=4, m=8` has `v = 26` while `h·v₂(C(8,4)) = 16`.
- **Status of "one halving suffices"** (`4 ∤ e_j`): **conjectural**, margin `26/32` at the only
  stress-tested scale. The analogous `v_𝔮 ≤ h` was measured across three cells, believed, and
  refuted at `n=32, m=10` in R574 §6. This claim has the same shape and the same grade of evidence.

## 7. Fences

§1–§3 are proved; §2 verified at three conductors with zero failures. §4 is measurement at `h = 16`
and `n = 32` only, by random sampling, which does not reach extremes. §5 is a structural argument,
not a theorem about the prize. **Nothing here closes anything**: R583's horizon closure remains the
only complete result of this arc, and R582 §6(d)'s telescoping audit is still outstanding.

**The prize is not proved.**

## 8. Next

**(a)** the direct bound on `v₂(b_s)` of §5 — the only non-circular target left; **(b)** whether the
horizon's negation involution has any substitute at interior mass (R584 §7(c)); **(c)** the
telescoping audit.
