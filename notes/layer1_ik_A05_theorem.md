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

## 4b. Layer 2 verified, and the nontriviality condition discharged

**Layer 2 is now machine-verified**, not merely derived. Checking
`B = Σ_τ g(θ_τ)·J_τ` term by term, including the `r^i = 1` correction (where the
`b`-sum is not a Gauss sum), over **all** nontrivial `χ` and all `τ`:

| `(i,k)` | `(1,2)` | `(1,3)` | `(2,3)` | `(1,4)` | `(3,4)` |
|---|---|---|---|---|---|
| max `\|B − Σg·J\|` | `6·10⁻¹²` | `8·10⁻¹²` | `7·10⁻¹²` | `7·10⁻¹²` | `7·10⁻¹²` |
| max `\|J\|/√p` | 1.99 | 2.87 | 2.88 | 2.98 | 2.55 |

The inner `b`-sum identity was verified separately to `7·10⁻¹⁴`. And no `|J|` is
anywhere near `p` — a trivial character product would give `|J|/√p ≈ √p ≈ 32`.

**The nontriviality condition.** Write every character as a power of a fixed
generator `ω` of order `p−1`. Then

    J_τ = Σ_r ω(F(r)),   F(r) = r^{c₁}·(r^k−1)^{c₂}·(r^i−1)^{c₃},

`c₁` the exponent of `ρ^j`. Weil's hypothesis is that `F` is not a `(p−1)`-th
power. **It never is**, because

> at `r = 0` both `r^k−1` and `r^i−1` equal `−1 ≠ 0`, so `ord₀(F) = c₁` exactly;
> and `(p−1) ∣ c₁ = j(p−1)/d` iff `d ∣ j`, excluded by `j ≢ 0`.

So `ω∘F` is ramified at `0`, hence nontrivial, and Weil applies. (A second,
independent guarantee: `χ` nontrivial gives `c₂ ≢ 0`.) The root count is
`≤ 1 + i + k` — fewer when `gcd(i,k) > 1` and roots coincide, which only helps —
so `|J_τ| ≤ (i+k)√p`.

**This discharges §5's open item.**

*A test I got wrong, recorded.* I tried to falsify the mechanism by forcing
`j ≡ 0 (mod d)` and expecting `|J|` to blow up. It did not (`0.10, 1.10, 2.02`).
The test was badly designed: `j = 0` removes one sufficient condition but `c₂`
and `c₃` still make the product nontrivial, so nothing had to blow up. It neither
confirms nor refutes the argument.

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
| Layer 2 Gauss collapse | theorem | **theorem** (§4b), verified `7·10⁻¹²` |
| Weil nontriviality | theorem | **theorem** (§4b) — `ord₀(F) = c₁ ≢ 0` |
| conclusion `A0(5)` | theorem | **theorem**, modulo classical Weil/Schmidt |

## 6. Not established

- **The Weil/Schmidt criterion is being used from memory**, in the form "`Σ_r
  ω(F(r))` is `≤ (#distinct roots − 1)√p` unless `F` is a `(p−1)`-th power". The
  `(1,2)` note cites Weil 1948 / Schmidt Ch. II for the same step, but this
  project has already been burned once by reconstructing a classical statement
  from memory rather than reading it (`2a3ea8c`: the Laumon slope rule, which
  came out backwards). **The criterion should be checked against the source
  before this is treated as settled.** Everything else here is either exact
  algebra or machine-verified.
- The argument gives `ω∘F` ramified at `0`; I have not separately confirmed that
  ramification at a single place is the exact form of the criterion, as opposed
  to a sufficient condition for it.
- `e = gcd(i,p−1)` makes the threshold `p > (e(i+k))²` depend on `p` through `e`;
  since `e ≤ i` this is harmless, but the bound is not literally `p`-uniform as
  written.
- Nothing here touches `A0(1)` or `A0(4)`.
