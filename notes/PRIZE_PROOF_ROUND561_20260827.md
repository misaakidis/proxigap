# PRIZE ROUND 561 — the eigenline residue through the sine calculus: the **circularity criterion** (the residue is one norm question), the self-similar descent with Wronskian divisibilities, the floor endgame solved, and the sign channel in closed form

**2026-08-27. Horizon route, symbolic; the residue attacked with L1–L3.** Not closed — but
compressed to **one sentence**, with the floor fully classified and the sign channel made
explicit. All new identities verified (scratchpad `r561_eigenline.py`).

---

## 1. The sum companion and the product `[P; verified]`

R551 had the difference; the sum is also exact (definitional, any configuration):

> `u_A + ζ_hu_B = 3p_2(U) − 2(x² + ζ_hy²)`, hence with the difference `u_A − ζ_hu_B = N(s)`:
> `4ζ_h·u_Au_B = \big[3p_2 − 2x² − 2ζ_hy²\big]² − \big[x² − ζ_hy²\big]²` — **both symmetric
> functions of the unit pair are explicit quadratic moments of the configuration.**

## 2. The circularity criterion — the residue in one sentence `[P]`

On the residue, `C_A = 2u_A` and `C_B = 2ζ_hu_B` with `u`'s units, so `|N(C_A)| = |N(C_B)| =
2^{φ(h)}` **exactly** — and elements of pure 2-power norm are the circular family (B156(d):
sine-products up to units). Conversely these norm equations rebuild the units. Hence:

> ### **The eigenline residue holds iff the two explicit quadratic moments `3p_2(U) − x² − 3ζ_hy²` and `3p_2(U) − 3x² − ζ_hy²` are both circular (norm `±2^{φ(h)}`).** One Diophantine question per conductor, entirely inside the sine calculus: *can both quadratic moments of a mixed pair-free configuration of mass ≥ 10 be sine-products?* The three instruments (code min-weights, flatness, the sign channel) now aim at this single target.

## 3. The self-similar descent `[P; split algebra verified]`

Splitting the eigenline equation `2σ_3(x) = C_A x` one more level (components `x = x_0 + ζ_hx_1`,
`C_A = C_0 + ζ_hC_1` over conductor `q = h/2`; `σ_3`-components verified):

> `C_0·N_{h/q}(x) = 2\big(σ_3(x_0)x_0 − ζ_q²σ_3(x_1)x_1\big)`, `C_1·N_{h/q}(x) = −2\big(σ_3(x_0)x_1 − ζ_qσ_3(x_1)x_0\big)` — **the relative norm divides the twisted Wronskians of the grand-sheets**: the equation reproduces its own shape at every level (the fold's self-similarity acting on the residue itself).

And ambiguity propagates down the norm tower for free (`σ_3(N(x)) = N_{h/q}(u_A)·N(x)`), ending
at the floor, where `σ_3` is an **involution** and the endgame is completely solved:

> ### floor cocycle: `v·σ_3(v) = (−1)^{a+m}` for `v = ±ζ_8^aη^m` (verified all `a, m`) — solvability ⟺ **`a + m` even**, and the solution set of `σ_3(X) = vX` is a single `v`-twisted `ℤ[\sqrt{−2}]`-line (Hilbert 90 for the quadratic step). The residue's floor data is: two twisted lines, cocycle-parity constraints, and the height-boxed Pell indices (B162).

## 4. The sign channel in closed form `[P]`

The level-`q` components of the difference identity give the **mod-2 relations**
`u_0 − ζ_qU_1 ≡ N_{h/q}(x)` and `u_1 − U_0 ≡ −N_{h/q}(y) \pmod 2` (components `u_A = u_0 + ζ_hu_1`,
`u_B = U_0 + ζ_hU_1`), with leading digits pinned by the sheet parities:
`\mathrm{digit}_0(U_1) = 1 + [α\ \mathrm{odd}]`, `\mathrm{digit}_0(u_1) = 1 + [β\ \mathrm{odd}]`.
This is R557's "first sign-sensitive rung at depth `h`" obtained the fold's way — **depth
converted into components** — the chart's self-similarity retrieving the sign channel without
computing deep digits.

## 5. Status and fences

The residue is **not closed**; it is now: §2's circularity question (+ §3's floor lines + §4's
congruences as necessary conditions). At conductors where the syzygy certificates already ran
(`m ≤ 7`, `(6,3)` etc.) everything is consistent; the terminal arena's instance is the
conductor-256 case of §2. All identities in §§1–4 are proved and machine-verified as marked; §2's
"circular ⟺ 2-power norm" uses B156(d)'s classification (exact). **The prize is not proved.**

## 6. Next

**(a)** The circularity question at the terminal conductor: bound the mass of configurations
whose quadratic moments are circular — try L2 on the moments themselves (a circular element's
norm tower is sines; the moments' towers are computable) and the flatness instrument (a circular
element has flat spectrum shadows); **(b)** the two finite computations (B159(v), B162's box);
**(c)** the assembly write-up.
