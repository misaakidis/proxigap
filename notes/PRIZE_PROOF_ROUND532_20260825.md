# PRIZE ROUND 532 — the base evaluated exactly: `c = \log_23/2`, not `H(μ)`. R519/B122's constant **retracted**; the `ρ = ½` row loses its special status

**2026-08-25. Analytical + exhaustive verification; one retraction.** The base constant is an
**exact integer count**, not an entropy. R519 identified the right object and drew the wrong
number from it; this round fixes the number, retracts the claim, and records the consequences.
The answer point does not move.

---

## 1. The base census is `3^{N/2}` — exactly `[P; verified exhaustively]`

Reduce mod `X^{N/2}+1`: a subset `B ⊆ μ_N` maps to its **ternary difference vector**
`c_i = [i∈B] − [i+N/2∈B] ∈ \{−1,0,+1\}`. Since `\{1, ζ, …, ζ^{N/2−1}\}` is a `ℤ`-basis of
`ℤ[ζ_N]`, distinct ternary vectors have distinct values, and every ternary vector is realized.

> ### `|\{e_1(B) : B ⊆ μ_N\}| = 3^{N/2}` — an exact integer. Verified: **81** at `N = 8` (`= 3^4`), **6561** at `N = 16` (`= 3^8`), with zero collisions.

Hence the base constant per point:

> ### `c = \log_2 3 / 2 = 0.792481` — exact, and **rate-independent for `ρ ≤ ½`**.

## 2. The retraction `[correction to R519 / B122]`

B122 states `c = H(μ)` — "full entropy", with `β_{free}(N) = H(μ)N − Θ(\log N)` and
"fibre = the unit orbit". **All three are wrong**, and the error is a single conflation:

| | family (configurations) | image (values) |
|---|---|---|
| count | `4^{N/2} = 2^N` | `3^{N/2} = 2^{0.7925N}` |
| fibre | — | `2^{\#zeros(c)}` — **exponential**, average `2^{0.2075N}` |

The fibre of `e_1` is `2^{\#zeros}` (each antipodal class with `c_i = 0` may be both-in or
both-out), **not** the polynomial unit orbit. And there is no `Θ(\log N)` defect at all — the
count is an exact integer, with no Stirling term. R519's §1 had the right object (it named the
ternary cube); §§3–4 inflated `3^{N/2}` to `2^N`.

**Supporting evidence, new this round — the structured count is exactly `p`-independent:**

| object | measured |
|---|---|
| antipodally-closed zero-sum subsets of `μ_{16}` | **255 at every prime** (97, 193, 257, 353, 449, 577) |
| `μ_4`-cosets in `μ_{32}` (admissible at `a = 4`, `|T| = 4`) | **8 at every prime** (97, 193, 257) |
| coset certificate values at `(n{=}32, a{=}4, |T|{=}8)` | **25 at every prime** (97, 193, 257, 353) |

A clean build never wraps, so its arithmetic never touches `p`. That is why the clean census is
an exact integer identical at every prime — and it is the sharpest confirmation the constant is
combinatorial, not entropic.

## 3. Scope: the mass constraint `[fence]`

`3^{N/2}` assumes every ternary vector is realizable, which needs `|B| ≥ \#\text{nonzeros}`:

`M/(N/2) = 2(1−ρ) − 4a/n ≥ 1`

| `ρ` | ratio | effect |
|---|---|---|
| ½ | 0.992 | binds **trivially** — excludes only the all-nonzero vectors, `2^{64}` of `3^{64}`, relative `2^{−37}` |
| ¼ | 1.492 | not binding |
| ⅛ | 1.742 | not binding |
| ¾ | 0.492 | **binds hard** — `c` is strictly smaller and must be recomputed |

So `c = \log_23/2` is valid for `ρ ≤ ½` (covering the menu); above `½` the constant changes and
is **not computed here**.

## 4. Consequences `[P given §1; statuses inherited]`

**The answer point does not move.** `s^* = ⌈\log_2(cn/A)⌉ = ⌈12.6644⌉ = 13`, so `a^* = 4097` and
every `δ^*` stands.

**The `ρ = ½` row loses its *special* status.** Since `n/A = 2^{13}` exactly, the fractional part
is `−\log_2 c = 0.3356`, so `2^{−\text{frac}} = c` and

> ### margin `= A(1−c) = 26.56` bits exactly (`14.6` after the rung union, `14.6 − \log_2ℓ` after batching — B134).

The resonance that made that row a two-case statement is gone: it becomes **exactly as
conditional as `ρ = ¼` and `⅛`, no more**. (This does *not* close it — the census's upper bound
is still open; it removes the row's edge-case character only.)

**"Safety needs no ★" (said in discussion) is withdrawn.** The structured *image* is bounded
unconditionally by `3^{N/2}`; the **total** census is not, and its residue is TIV-flavoured — so
safety touches the same object after all.

## Fences

§1 is proved (two lines) and verified exhaustively at `N = 8, 16`. §2 is a **retraction of a
banked claim** (B122), with the p-independence measurements as positive support. §3's scope is
stated, and `ρ > ½` is explicitly left uncomputed. §4 inherits the census's standing statuses:
**the structured branch is a proved lower bound and only a conditional upper bound** — the
relation-theorem residue is untouched. **The prize is not proved.**
