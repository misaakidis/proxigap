# PRIZE ROUND 536 — the list half: the same accounting one condition longer; **MCA binds at every rate**, so `δ^*` is set by MCA and the list follows — both bounds now verified

**2026-08-25. Analytical + verification, both directions.** The prize demands MCA *and* list
decoding. This round settles the relation between them: they are one accounting, one condition
apart, MCA is the stricter, and the list bound follows from the answer we already have. Both the
upper and lower bounds are verified at toy scale.

---

## 1. What the list is, in this frame `[P — identification]`

MCA sweeps a **line** and counts **values**: the gap is `a−1` conditions and the certificate `γ`
is the free parameter, recovered as the rank-1 ratio (B128).

List decoding fixes **one word** and counts **configurations**: all `a` functionals must vanish,
because with `f` fixed there is no free parameter left.

> ### **MCA pays for `a−1` conditions; the list pays for `a`.** Same bill, one line longer.

Hence `\mathrm{list}(f,a) = \#\{S : λ_S(f) = 0\} ≈ \binom{n}{k+a}/p^a`, and the threshold is where
the lie runs out of information to pay:

> ### `a_{\mathrm{list}} = H_2(1−ρ)\,n / \log_2|F|`

## 2. MCA binds at every rate `[P given §1 and B135]`

| `ρ` | `H_2(1−ρ)` | `a_{\mathrm{list}}` | `a_{\mathrm{DEEP}}` | `a^*_{\mathrm{MCA}}` | binds |
|---|---|---|---|---|---|
| ½ | 1.0000 | 4 096 | 4 096 | 4 097 | **MCA** |
| ¼ | 0.8113 | 3 323 | 3 322 | 4 097 | **MCA** |
| ⅛ | 0.5436 | 2 226 | 2 226 | 4 097 | **MCA** |

`δ^*_{\mathrm{MCA}} ≤ δ^*_{\mathrm{list}}` everywhere, one rung apart at `ρ = ½`. **So the
prize's answer is set by MCA and the list bound follows from it** — which is finally the
explanation for the chain's long-standing measurement `δ^*_{\mathrm{list}} = δ^*_{\mathrm{mca}}`:
they coincide at rate ½ and MCA is strictly stricter elsewhere.

**DEEP comes free.** Out-of-domain sampling has soundness error `\mathrm{list}/|F|`, hence needs
`\mathrm{list} ≤ 2^A` — which lands at the same rung. A system at `δ^*_{\mathrm{MCA}}`
automatically satisfies it.

## 3. Both bounds verified `[M]`

**Upper** — for a fixed `f`, count agreement sets directly (`n=16`, `k=8`, `p=97`):

| `a` | predicted `\binom{n}{k+a}/p^a` | measured |
|---|---|---|
| 1 | 117.9 | **121**, **98** (two random words) |
| 2 | 0.85 | **0**, **1** |

and the deep hole `x^k` has list **0** at both rungs (maximally far — no codewords near it),
while `x^{k+1}` has 64.

**Lower** — the attack word's list *is* the fibre of `e_1`. For `g_γ = x^{k+m} + γx^k` the claim
is that its codewords are exactly the spread sets over base sets `S'` with `e_1(S') = −γ`.
Measured at `n=16, k=8, m=2, p = 10^9+33`: fibres of size 3 gave **exactly 3** agreement sets, in
every case tested.

> ### So the attack word carries an explicitly-constructed list of size = the `e_1` fibre — `≈ 2^{N/6}` typically — needing no new machinery beyond B127.

## 4. One structural difference worth recording `[P]`

**MCA is structured-dominated; the list is generic-dominated.** MCA's census `3^{N/2}` is
`p`-independent — it comes from the periodic configurations, which satisfy the conditions for
free. The list has no such family: fixing `f` kills the freedom, so its count is the generic
`\binom{n}{k+a}/p^a`. Two different mechanisms whose thresholds nearly coincide, not one
mechanism seen twice.

## 5. The residue is shared, not doubled

The list's *upper* bound is the generic estimate — rigorous only below Johnson (where the
classical bound gives `O(n)`), and above it the same estimate the safety half depends on. So:

> ### **the list half is not a second open problem.** It is the same one, and closing the safety residue closes both.

## Fences

§1–2 are derivations from the generic estimate; §3's upper-bound check is at one toy size with
random words (a *typical*-case check, not worst-case), and the lower-bound check confirms the
fibre correspondence at small fibre sizes only. §2's table uses B135's constant for the MCA
column. §5 is the honest complement: the list's upper bound above Johnson inherits the standing
open residue. **The prize is not proved.**
