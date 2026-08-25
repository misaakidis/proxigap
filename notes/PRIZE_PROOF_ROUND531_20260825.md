# PRIZE ROUND 531 — the other vectors: the bridge generalizes to a gcd, batching costs `\log_2ℓ` bits, the binary fold is optimal, and multiplicity codes cost a bracket

**2026-08-25. Analytical; one ledger correction.** Four structural questions raised by "why
ternary?", worked out. Three are new theorems of the same elementary kind as the bridge; the
fourth **changes a number we have been quoting** — the safety margin at `δ*` is
`14.6 − \log_2ℓ` bits, not `14.6`, and for a realistic AIR that is under five.

---

## 0. Why ternary, for the record `[P — identification]`

Ternary is not fundamental; it is **binary seen through the involution**. A configuration is a
*set* (binary indicator), the domain carries `x ↦ −x`, and reducing mod `X^{n/2}+1` sends the
pair `(i, i+n/2)` to `c_i = [i∈T] − [i+n/2∈T] ∈ \{−1,0,+1\}`. Four states per antipodal class
(`∅ / + / − /` pair) read as **three** values, because `∅` and pair both read `0`.

> **Ternary is what one level sees; the fourth state is what it defers.** `4^{n/2} = 2^n`
> configurations, `3^{n/2}` values, and the ratio is exactly the carry the fold recovers next
> level.

So the alphabet follows from two facts only — *the configuration is a set*, and *the fold has
order 2*. §§2–3 are what happens when each is changed.

## 1. The batching curve: the bridge becomes a gcd `[P — one line]`

AIR batches `ℓ` columns with powers, `g_γ = Σ_jγ^jf_j` — a rational curve, not a line. With
`P_i(γ) := λ_i(g_γ) = Σ_jγ^jλ_i(f_j)` of degree `≤ ℓ−1`:

> ### all `P_i ≡ 0` ⟺ **correlated agreement**; `\gcd(P_0,…,P_{a−1})` of degree `d` ⟺ **exactly `d` bad challenges** (its roots); `\gcd = 1` ⟺ none.

At `ℓ = 2` the `P_i` are linear and "gcd nonconstant" is exactly "all proportional", i.e.
`\mathrm{rank}\,M ≤ 1` — **B128 recovered as the special case**. The certificate is the shared
root.

**Correction to a claim made in discussion**: I asserted that `ℓ > a` collapses the analysis
because `\dim(L∩W_S) ≥ ℓ−a`. That is wrong — *dimension* is not the quantity; the *fraction* is.
With `ℓ` independent challenges the bad set is `\ker` of the `a×ℓ` matrix, fraction
`p^{−\mathrm{rank}}`, dominated by rank-1 configurations at `1/p` each — identical to the line
case. Independent challenges neither help nor hurt.

## 2. What the powers optimization costs `[P — upper bound]`

The difference is entirely in the *powers* variant: a rank-1 configuration contributes up to
`ℓ−1` roots instead of one.

> ### Using one challenge and its powers, rather than `ℓ` independent challenges, costs up to `\log_2ℓ` bits of soundness.

*(Conservative: attaining `ℓ−1` needs all `a` syndrome polynomials proportional to a single
degree-`(ℓ−1)` polynomial — many coincidences. Valid as an upper bound, likely loose.)*

**And it bites at `δ*`** — this is the ledger correction:

| columns `ℓ` | census × rung-union × batching | margin vs `2^{128}` |
|---|---|---|
| 1 | `2^{113.4}` | +14.6 bits |
| 64 | `2^{119.4}` | +8.6 |
| 1 024 | `2^{123.4}` | **+4.6** |
| 4 096 | `2^{125.4}` | **+2.6** |

We had this as "alignment multiplicity" on the list side and never priced it into the budget. It
is a **third term** alongside the census and the rung union. One bracket down (`a = 8193`)
restores it: **+54.3 bits at `ℓ = 1024`, +52.3 at `ℓ = 4096`.**

## 3. The fold radix: binary is optimal `[P — three lines]`

For a `p`-ary fold the reduction sends a block of `p` positions to its differences
`(x_1−x_p,…,x_{p−1}−x_p)`. Two vectors collide iff their difference is constant, which for
`\{0,1\}^p` means exactly the pair (all-zeros, all-ones). So the alphabet has `2^p − 1` values
and

> ### `c_p = \log_2(2^p−1)/p` — `p=2`: **0.7925**; `p=3`: 0.9358; `p=4`: 0.9767; `p=8`: 0.9993; `p→∞`: 1.

> ### **The binary fold minimizes the census; every larger radix is worse.**

*Mechanism*: the collapse is always exactly two states out of `2^p`, so the **fraction** of
information deferred to the next level is greatest at `p = 2` (a quarter) and vanishes as `p`
grows. Binary defers the most, and deferred information is information this level's census does
not carry. FRI's `2^τ`-fold is `τ` binary folds — at the optimum; a genuine odd-radix fold on a
`p`-smooth domain would pay.

## 4. Multiplicity codes cost a bracket `[P]`

If the disagreement carries multiplicities `0..m` (folded RS / Guruswami–Sudan style), the
per-class alphabet is `\{−m,…,m\}` and `c = \log_2(2m+1)/2`:

| `m` | `c` | `a*` | deficit |
|---|---|---|---|
| 1 | 0.7925 | 4 097 | 0.0039 |
| 2 | **1.1610** | **8 193** | 0.0078 |
| 3 | 1.4037 | 8 193 | 0.0078 |

**Multiplicity 2 costs exactly one bracket.** Our constant is the multiplicity-1 constant and
must not be reused for a multiplicity variant.

## 5. Coset domains are free `[P]`

FRI evaluates on `g·μ_n`; then `e_a(gT) = g^a·e_a(T)`, a unit scaling, so the value set is
scaled and the census is unchanged. No effect.

## 6. Three independent reasons converge on one setting

The classical safety margin, the post-quantum analysis (R529), and now the batching multiplicity
all point to the same operating point: **one bracket below `δ*`** (`a = 8193`). It costs under
1.5 % in proof size and it is the only setting at which all three ledgers are comfortable.

## Fences

§0 is an identification; §§1, 3, 4, 5 are elementary and proved as displayed. §2's `ℓ−1` is a
**worst-case upper bound**, likely loose, and its margin table inherits the census's standing
statuses (the structured branch is a proved lower bound and a conditional upper bound — the
relation theorem is still open). The correction in §1 is to a claim made in discussion only,
never banked. Nothing here touches the open item. **The prize is not proved.**
