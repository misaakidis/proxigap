# Optimizing with our own objects: the exact conic-family second moment, and why it stalls at `s^{11/3}`

*2026-07-20. "Think how to optimize based on our own theorems and objects" — i.e.
beat the generic (density-blind) Stepanov `s^{11/3}` using our exact structure
(`R_2=2s^2-s`, the collision conic, char-0 rigidity). **Outcome: a genuine new
exact identity for the conic-family second moment, tying our `R_2` to the subgroup
additive energy `E_2^+`; but it does not beat `s^{11/3}`, because it is a
*second-order* object and `R_3`'s difficulty is intrinsically *third-order*. Honest
negative, with the precise reason.** Verified:
`experiments` (scratch `secondmom.py`, 5/5 exact).*

## The new exact identity (ours)

`N(u,v) = #(μ_s^2 ∩ C_{u,v})`, `C_{u,v}: r^2+rr'+r'^2 = u(r+r')−v`. Two `μ_s^2`-points
`(r,r'),(ρ,ρ')` share a conic **uniquely** unless `r+r'=ρ+ρ'` *and*
`r^2+rr'+r'^2=ρ^2+ρρ'+ρ'^2` — and since `r^2+rr'+r'^2=(r+r')^2−rr'`, that forces
`rr'=ρρ'`, i.e. the **same pair**, which lies on a line of `p` conics. Counting:

> **Identity.** `\displaystyle \sum_{u,v} N(u,v)^2 = s^4 + R_2\,p − E_2^+(μ_s)`,
> where `R_2 = 2s^2−s` (the moment-curve energy, our exact object) and
> `E_2^+(μ_s) = #\{(r,r',ρ,ρ')∈μ_s^4 : r+r'=ρ+ρ'\}` is the **ordinary subgroup
> additive energy** (`≈ s^{5/2}`, Heath-Brown–Konyagin).

**Verified exact, 5/5** (`(p,s)=(41,8),(73,8),(101,10),(257,16),(401,20)`).

*(Correction, in the corpus's honest style: I first predicted `s^4 + R_2(p−1)`,
conflating `R_2` with the subgroup energy. The computation showed the `same-X`
term is `E_2^+(μ_s)`, not `R_2`. The corrected identity is above; the initial guess
was wrong by `E_2^+−R_2`.)*

## Why it does not beat `s^{11/3}`

At the prize `p≈s^2`: `\sum_{u,v}N^2 = s^4 + R_2 p − E_2^+ ≈ s^4 + 2s^4 − s^{5/2}
= 3s^4`. Dispersion (Chebyshev) then bounds the rich conics,
`#\{(u,v): N≥K\} ≤ 3s^4/K^2`, and a dyadic layer-cake for `R_3 = \sum N_{\mathrm{trip}}^2`
(`N_{\mathrm{trip}} ≤ N`) gives at best `R_3 ≲ s^4\log s` — **worse** than
`s^{11/3}` — or, combined with the per-conic Stepanov `N ≤ s^{2/3}`, exactly
recovers `s^{11/3}`. No gain. The obstruction is sharp:

> **The second moment `\sum N^2` is dominated by the *trivial* term `R_2 p ≈ 2s^4`**
> — the `p` conics through each single pair — which says nothing about the *rich
> full-fibre* conics that drive `R_3`. A pair on `p` conics contributes `p` to
> `\sum N^2` but **zero** full fibres. So the second moment of the *conic* (pair)
> count is uninformative for the *triple* (full-fibre) count `R_3`.

## The structural reason (and what it would take)

`R_3` is a **third-order** object: it counts *pairs of triples* matching in two
moments (full fibres of the pencil). Our exact objects — `R_2`, `E_2^+`, and the
conic second moment above — are all **second-order** (pairs). The moment ladder
already showed this: `R_3 ≤ \sqrt{R_2 R_4}` needs the *fourth* moment `R_4`, and
`R_4`'s only unconditional bound (Young) is `2s^6`, feeding back to `s^4`. Every
route through our second-order data returns `s^4` (Thm 3) or, via the per-curve
Stepanov, `s^{11/3}`.

To beat `s^{11/3}` one needs a genuinely **third-order full-fibre-sensitive**
input: either an exact/near-exact *third* moment `\sum_{u,v} N_{\mathrm{trip}}^{}·(\text{full-fibre weight})`
(which is `R_3` itself, or the open excess), or the density-aware method the
Stepanov ceiling note flags. Our second-order arsenal, however elegant, is
provably one order short.

## What is genuinely gained

- A **new exact identity** `\sum N^2 = s^4 + R_2 p − E_2^+(μ_s)` linking our
  moment energy `R_2`, the subgroup additive energy `E_2^+`, and the conic family
  — a clean structural fact, and a template (the same "unique conic unless same
  pair" dichotomy) for higher moments.
- A **precise no-go**: second-order dispersion cannot beat `s^{11/3}` (trivial-term
  domination), so the remaining gap is *exactly* the third-order/density content.
  This rules out an entire class of "use `R_2` cleverly" attempts.

## Status

| item | status |
|---|---|
| `\sum_{u,v}N^2 = s^4 + R_2 p − E_2^+(μ_s)` | **[THEOREM]**, verified 5/5 (corrects an initial mis-guess) |
| second-order dispersion beats `s^{11/3}`? | **No** — `\sum N^2` trivial-term-dominated (`R_2 p`) |
| best bound from our own objects | **`R_3 ≤ Cs^{11/3}`** (via the conic + CZ), not improvable by second-order data |
| the residual gap to `s^3` | **third-order / density content** — our exact second-order objects are one order short |
