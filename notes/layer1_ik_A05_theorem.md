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

**The nontriviality condition — RETRACTED as discharged, 2026-07-20.**

I claimed this was discharged by an `ord₀` argument. **It is not.** Checking the
hypothesis against a source (below) shows I stated the argument against the wrong
form of the theorem.

*What the source says.* [Winger, *A proof of Weil's bound on general character
sums*, Thm 1.1] — `χ` nontrivial of order `d`, `f` with `m` distinct roots in
`F̄_q`, `deg g = n`, and **`Y^d − f(X)` and `Z^q − Z − g(X)` absolutely
irreducible**; then `|Σ_x χ(f(x))ψ(g(x))| ≤ (m+n−1)√q`. The **distinct-roots**
form is confirmed — that is what would give `(i+k)√p` — but the hypothesis is
absolute irreducibility of `Y^d − f`, not the weaker thing I wrote.

*Why my argument fails.* Merging the three characters into a single `ω` of order
`p−1` makes the hypothesis `Y^{p−1} − F` absolutely irreducible, which requires
`F` to be a non-`e`-th-power for **every prime** `e ∣ p−1` — not merely a
non-`(p−1)`-th power. My `ord₀(F) = c₁` gives that only if some prime `e ∣ p−1`
fails to divide `c₁`. At the very primes I ran it does not:

    p = 1009,  p−1 = 1008 = 2⁴·3²·7,  d = 4,  j = 1
    c₁ = j(p−1)/d = 252 = 2²·3²·7        — divisible by 2, 3 and 7, i.e. by every
                                            prime dividing p−1

So the `r = 0` place supplies **no** obstruction, and the argument is vacuous
exactly where I ran it.

*What is actually needed.* The multi-character form — `Σ_r Πχ_l(f_l(r))` with the
hypothesis that the **product character is nontrivial**, which is what the
`(1,2)` proof invokes ("three-point multiplicative character sum with nontrivial
product"). Under that form the local component at `r = 0` is `ρ^j ≠ 1` and the
argument does work. But **I have not located a precisely citable statement of the
multi-character version**; secondary sources confirm it exists ("bounds hold
under the condition of the nontrivial product character") without a theorem I can
point at.

**A second attempt, also failed.** Merging instead with `n = lcm` of the *actual*
character orders makes the exponent condition automatic (for each prime `e ∣ n`
some `a_l` has `e`-valuation `0` — verified exhaustively over 59 318 order
triples, zero failures), and the binomial criterion is confirmed from a source:
*X^n − α is irreducible if α is not a `p`-th power for each prime `p ∣ n`, plus
`α ∉ −4K⁴` when `4 ∣ n`* (Lang, *Algebra* VI.9.1; the `4 ∣ n` clause is vacuous
over an algebraically closed base). But turning "not an `e`-th power" into a
statement about places requires knowing which places exist, and **my check of
that fails at `(1,2)`, where the result is a theorem** — e.g. `j=1, c=2, t=760`
gives every available order even, so the test reports `F` a square. Since the
`(1,2)` bound is proved, the test is wrong, not the mathematics: choosing `n` as
the lcm over-counts when the composite character has smaller exact order, and one
must reduce to that exact order first.

**Three consecutive errors in this one argument** — an inverted divisibility test,
counting roots in `𝔽_p` where Weil counts them in `𝔽̄_p`, and now an `n` that is
too large. I am stopping here rather than producing a fourth. The next person
should either read how the `(1,2)` proof discharges its Layer 3 (it asserts the
multi-character form directly: *"a three-point multiplicative character sum with
nontrivial product obeys Weil/Schmidt"*) or cite the multi-character theorem.

**Status: the Weil step is OPEN, not discharged.** The empirical picture is
unchanged and strong (`max|J|/√p ∈ [1.99, 2.98]`, never near the `≈√p ≈ 32` a
trivial product would give), but that is evidence, not the hypothesis.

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
| Weil nontriviality | theorem | **OPEN** (§4b) — needs the *multi-character* form; my `ord₀` argument was against the single-character one and is vacuous |
| conclusion `A0(5)` | theorem | **conditional** on that step |

## 6. Not established

- **The single-character criterion is now confirmed against a source** (Winger
  Thm 1.1): distinct-roots form, hypothesis `Y^d − f` absolutely irreducible.
  Checking it is what exposed the error above — the caveat flagged in `b60beaf`
  ("used from memory, should be checked") was warranted, and the check failed.
- **The multi-character form is still uncited.** That is the one the proof needs.
- Everything else in §§2–4b — Layer 1, the selection rule, Layer 2, the inner
  `b`-sum identity — is exact algebra, machine-verified to `10⁻¹¹`–`10⁻¹⁴`, and
  is unaffected.
- `e = gcd(i,p−1)` makes the threshold `p > (e(i+k))²` depend on `p` through `e`;
  since `e ≤ i` this is harmless, but the bound is not literally `p`-uniform as
  written.
- Nothing here touches `A0(1)` or `A0(4)`.
