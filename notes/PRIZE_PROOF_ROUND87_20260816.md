# THE PRIZE — ROUND 87: the max-class law, and R83 §4's table derived from one recursion
**2026-08-16.** R86 §6 asked for a **one-body** bound on the transposed count, using the only
structure that costs nothing: the group `μ_n`. Running R80's E10/E11 parity split into R85's
ternary reduction gives it, in closed form. Script
`experiments/prize_round87_maxclass_recursion_20260816.py`.

> **THEOREM 87.1 (the max-class law).** For `n = 2^a`, `ζ ∈ 𝔽_p` of order `n`, and
> `M(n,s,q) := max_λ #{S ⊆ μ_n : |S| = s, p_r(S) = λ_r for r = 1..q}`:
>
> > **`M(n,s,q) = C(n/d₀, s/d₀)`, where `d₀ = 2^{⌈log₂(q+1)⌉}` is the least power of two
> > *exceeding* `q`** — attained at `λ = 0` by the `μ_{d₀}`-crystal — **whenever `d₀ ∣ s`**,
> > and provided each level's lattice has no nonzero ternary vector.
>
> When `d₀ ∤ s` the crystal does not exist and we are in **R66's rounding gap** — the object
> R81/R84 swept 252 cells of and found populated at exactly 2.
>
> **Measured: 31/31 exact, 0 failures**, across `n ∈ {8,16}`, `q ∈ {1,2,3}`, all `s`, at
> `p = 65537` and at `p = 257`; `argmax = 0` in every one. The other 71 rows are rounding-gap rows.
>
> **And it reproduces all four rows of R83 §4 from a single principle** — the table that had been
> an ad-hoc enumeration is now a corollary.

---

## 1. The derivation

**The parity split (R80 E10/E11).** With `d_i := 1_S(i) − 1_S(i+n/2) ∈ {−1,0,1}` and
`m_i := 1_S(i) + 1_S(i+n/2) ∈ {0,1,2}`, and using `ζ^{n/2} = −1`:

> `r` **odd**: `p_r(S) = Σ_{i<n/2} d_i ζ^{ri}` — sees **only** the ternary vector `d`;
> `r` **even**, `r = 2r'`: `p_{2r'}(S) = Σ_{i<n/2} m_i (ζ²)^{r'i}` — the band data of the **folded
> multiset**.

So of the `q` conditions, `⌈q/2⌉` constrain `d` and `⌊q/2⌋` descend to level 1.

**The crystal branch.** By R85's Theorem 85.1 the fibre over `d` has size `C(n/2−z, (s−z)/2)`,
`z = ‖d‖₀`, strictly decreasing in `z`; so the maximal fibre is `d = 0`. There `m_i ∈ {0,2}`, i.e.
`m = 2·1_T` for `T ⊆ μ_{n/2}` with `|T| = s/2`, and the surviving `⌊q/2⌋` conditions become the
band conditions of `T`. Hence

> **`M(n,s,q) = M(n/2, s/2, ⌊q/2⌋)`** (for `s` even),  bottoming at `M(n',s',0) = C(n',s')`.

**The depth.** `q ↦ ⌊q/2⌋` reaches `0` after `J = ⌈log₂(q+1)⌉` steps, so `M = C(n/2^J, s/2^J)` with
`2^J = d₀`. ∎ (modulo the ternary criterion at each level)

**The direct check on the answer.** A union of `μ_d`-cosets has `p_r = 0` unless `d ∣ r`, so it
satisfies `r = 1..q` **iff `d > q`** — exactly `d₀`. The two derivations agree, which is the
consistency the recursion needed.

## 2. A correction to my own first derivation

I first wrote the recursion as `q ↦ q−1`, giving depth `q` and `d₀ = 2^q`. **That is wrong and the
measurement caught it**: at `(n,s,q) = (16,8,3)` the law predicted `C(2,1) = 2` and the exhaustive
count gave **6** — the maximisers being the `C(4,2) = 6` unions of *two* `μ_4`-cosets, not the two
`μ_8`-cosets. The even conditions descend as `⌊q/2⌋`, not `q−1`, because **half the conditions are
consumed at each level, not one**. Depth is `⌈log₂(q+1)⌉`, and `d₀` is R66/R82's own ground state —
which is the reading that should have been the prior, since R82 §3 had already derived
"`d ∣ n` closes, `d > w` darkens". Corrected law verified 31/31.

## 3. R83 §4's table, derived

At resolution `s_res = 256`, rate `ρ = 1/2`, family of `r`-subsets with `q` pinned symmetric
functions (`r = ρ·s_res + q + 1`):

| `q` | `d₀ = 2^{⌈log₂(q+1)⌉}` | `r` | `d₀ ∣ r`? | **`M = C(s_res/d₀, r/d₀)`** | R83 §4 measured |
|---|---|---|---|---|---|
| 0 | 1 | 129 | yes | `C(256,129) = 2^{251.66}` | `2^{251.66}` ✓ |
| 1 | 2 | 130 | yes | `C(128,65) = 2^{124.15}` | `2^{124.15}` ✓ |
| 2 | 4 | 131 | **no** | **rounding gap** | "no crystal at all" ✓ |
| 3 | 4 | 132 | yes | `C(64,33) = 2^{60.62}` | `2^{60.62}` ✓ |

**All four rows, from Theorem 87.1 alone.** The `q=2` row's absence — which R83 recorded as the
brute fact "131 is odd" — is now the statement that `d₀(2) = 4 ∤ 131`, i.e. that rung sits in the
rounding gap. The programme's two central objects, the **crystal ladder** and the **rounding gap**,
are the two branches of one law.

## 4. What it says about the prize's number

Each doubling of `d₀` costs the family a factor `≈ 2^{s_res/2}`. At `s_res = 256`,
`ε*|𝔽| = 2^{127}`:

- `q = 0`: `2^{251.66} ≥ 2^{127}` ✓ — the attack, `δ = 1−ρ−2/256 = 0.4921875`;
- `q = 1`: `2^{124.15}` — **short by 2.85 bits**;
- `q ≥ 2`: rounding gap, or `2^{60.62}` — short by 66 bits.

> **So the ladder stops at `q = 0` for an arithmetic reason that is now derived rather than
> tabulated, and the 2.85 bits at `q = 1` are the whole remaining margin.**

**And the counting optimum is unreachable, exactly.** Coset-structured radii are
`δ = 1−ρ−v/s_res` with `s_res ∣ n` a power of two. The GV/counting optimum has
`w = n(1−ρ−δ) = 4113`, and `4113 = 3²·457` is **odd**, so `s_res·4113/2^{20} ∈ ℤ` forces
`s_res = 2^{20} = n` — no coset structure at all. Hence within R83's scope the optimum at
`t* = 520175` cannot be hit, and the largest reachable radius below it is `t = 516096`:

> **the 4 079 coordinates R86 isolated are a divisibility obstruction, not a slack.**

## 5. Fences

Theorem 87.1's *lower* half (the crystal achieves `C(n/d₀,s/d₀)`) is elementary and unconditional.
Its *upper* half — that nothing beats the crystal — rests on the ternary criterion at each level,
which is **proved only for `p > (n/2)^{n/4}`** (R85 §D) and otherwise measured; at the prize's
`n = 256, p ≈ 2^{255}` the certificate is 193 bits short and the first moment gives `2^{−52.1}`.
The verification is exhaustive but small (`n ≤ 16`, `q ≤ 3`, `s < n`): 31 divisible rows, all exact.
§3's index bookkeeping inherits R83 §4's one-index ambiguity, stated there. §4's unreachability
argument is confined to **coset-structured** attacks — the full-resolution case `s_res = n` is
exactly the unstructured case the resolution bound never covered. **§2 records that my first
version of this round's own theorem was wrong and was caught by its own measurement. The safety
side is untouched; the prize is not proved.**
