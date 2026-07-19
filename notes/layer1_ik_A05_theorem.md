# `A0(5)` for general `(i,k)`: the algebraic layers, proved — and what is left

*2026-07-20. `layer1_ik_distinctness_and_scatter.md` §1 measured the `A0(5)`
analogue; §5 there said "evidence, not proof — the `(i,k)` analogue of Step A is
still missing". This does the algebra. Step A turns out to be **unnecessary**,
the factorisation generalises exactly, and a new selection rule appears. What
remains is one Weil nontriviality condition, stated precisely.*
`experiments/layer1_ik_A05_layers.py`.

---

## 1. Step A is not needed

`a0_distinctness_theorem.md` uses `det 𝓕_j` to cut the twist scan down to two
candidates `χ ∈ {ρ^m, ρ^m η}`, because its Weil bound was set up per-candidate. I
do not know `det 𝓕^{(i,k)}_j`. But the bound below holds for **every nontrivial
`χ`**, so the reduction is unnecessary: scan all `p−2` of them. This removes the
determinant from the hypothesis list rather than generalising it.

## 2. Layer 1, general `(i,k)` `[THEOREM, verified 8·10⁻¹¹]`

For `χ` nontrivial, `Σ_{t≠0}\overline{χ}(t)ψ(tv) = χ(v)g(\overline{χ})` (`v≠0`)
and `Σ_{t≠0}\overline{χ}(t) = 0`. Expanding `T_j\overline{T_{j'}}` and summing
`t` first — the `a^k = b^k` terms drop on the second identity — gives

> **`D_χ = g(\overline{χ})·B`,  `B = Σ_{a,b≠0} ρ^j(a)ρ^{−j'}(b) ψ(a^i − b^i) χ(a^k − b^k)`**

Identical in form to the `(1,2)` case; `i` and `k` enter only inside `ψ` and `χ`.
Verified as an exact identity over **all** nontrivial `χ` at `(i,k) = (1,2),
(1,3), (2,3), (1,4), (3,4), (2,5)` and `p = 401, 1009`: max residual `8·10⁻¹¹`.

*(The trivial `χ` is excluded — there the `a^k=b^k` terms do not drop. That is
the `A0(2)` case, exactly as in the original proof. Chasing this was what
initially made the identity look false for `k ≥ 3`.)*

## 3. A selection rule `[THEOREM, 0 violations]`

Substituting `a = rb`:

    B = Σ_r ρ^j(r) χ(r^k − 1) · Σ_b [ρ^m χ^k](b) ψ(b^i(r^i − 1)),   m = j − j'.

The inner `b`-sum is over a map `b ↦ b^i` that is `e`-to-1, `e = gcd(i, p−1)`, so
it carries a factor `Σ_{ζ∈μ_e} [ρ^m χ^k](ζ)`, which is `e` if `ρ^m χ^k` is
trivial on `μ_e` and **`0` otherwise**. Hence

> **`B_χ = 0` unless `ρ^{j−j'}χ^k` is trivial on `μ_{gcd(i,p−1)}`.**

Tested over every nontrivial `χ` in all twelve rows above: **0 violations**. This
is the same mechanism as `layer1_m2_selection_rule.md` §3, and it explains why
the `(2,3)` and `(3,4)` scans returned `B = 0` for most `χ`.

## 4. Layer 2 and the target bound

When the rule permits, writing `ρ^m χ^k = θ^i` and expanding `1_{i\text{-th powers}}`
gives `e` Gauss sums, so `B = Σ_{ξ^e=1} g(θξ)·J_ξ` with

    J_ξ = Σ_r ρ^j(r) · χ(r^k − 1) · \overline{θξ}(r^i − 1),

a **one-variable multiplicative character sum** with at most `1 + k + i` singular
points (`r = 0`, the `k`-th roots of unity, the `i`-th roots of unity). Weil then
gives `|J_ξ| ≤ (i+k)√p`, hence `|B| ≤ e(i+k)·p` and

> **`|D_χ| ≤ e(i+k)·p^{3/2}`,  `e = gcd(i,p−1)`.**

Since a rank-1-twist isomorphism forces `|D_χ| = p(p−1) ∼ p²`, this excludes one
for `p > (e(i+k))²` — a fixed threshold, uniform in `d` and in `j, j'`.

**`|B|/p` measured against the bound** (max over all nontrivial `χ`):

| `(i,k)` | `(1,2)` | `(1,3)` | `(2,3)` | `(1,4)` | `(3,4)` | `(2,5)` |
|---|---|---|---|---|---|---|
| max `\|B\|/p` | 1.97 | 2.63 | 3.14 | 2.85 | 4.18 | 4.16 |
| bound `e(i+k)` | 3 | 4 | 10 | 5 | 21 | 14 |

Never violated; loose by `1.5–5×`.

## 5. What is actually left

The algebra of §§2–4 is proved and machine-verified. **The remaining gap is the
Weil nontriviality condition**: `|J_ξ| ≤ (i+k)√p` requires the product character
`ρ^j · χ · \overline{θξ}`, composed with the maps `r, r^k−1, r^i−1`, to be
nontrivial on the function field. At `(1,2)` the original proof discharges this
by an explicit computation (the product collapses to `ρ^{j'} ≠ 1`). **I have not
done the general-`(i,k)` analogue**, and it is not automatic — it is exactly
where boundary cases (`ν` trivial, `χ` trivial) lived in the `(1,2)` proof.

So the honest status is:

| step | `(1,2)` | general `(i,k)` |
|---|---|---|
| Step A (determinant) | theorem | **not needed** (§1) |
| Layer 1 factorisation | theorem | **theorem** (§2), verified `8·10⁻¹¹` |
| selection rule | — | **theorem** (§3), 0 violations |
| Layer 2 Gauss collapse | theorem | **derived** (§4), not yet verified numerically |
| Weil nontriviality | theorem | **OPEN** — the one remaining input |
| conclusion `A0(5)` | theorem | **conditional on the above** |

## 6. Not established

- §4's Layer-2 identity is derived on paper; unlike §2 it has **not** been
  machine-verified term by term. Only its consequence (`|B| ≤ e(i+k)p`) has been
  checked, and a weaker true bound would also pass that test.
- The nontriviality condition of §5 is the whole remaining content. Until it is
  discharged, `A0(5)` for `(i,k) ≠ (1,2)` is **not a theorem** — it is a
  reduction to one classical check, plus strong numerics.
- `e = gcd(i,p−1)` makes the threshold `p > (e(i+k))²` depend on `p` through `e`;
  since `e ≤ i` this is harmless, but the bound is not literally `p`-uniform as
  written.
- Nothing here touches `A0(1)` or `A0(4)`.
