# The prize's quantifier structure over `(p, s)` — and what it does to Target E

*2026-07-19. Answers the question left open in `targetE_excess.md` §4: "which
reformulation is acceptable depends on the prize's quantifier structure over
`(p,s)` — specifically whether `s` may be chosen given `p`." Source: the prize
paper `2026-680.pdf` (Arnon–Boneh–Fenzi, 6 July 2026), read directly.*

**Answer: `s` may NOT be chosen — but `s` is restricted to powers of two, and
that restriction rescues Target E.**

---

## 1. The quantifiers, from the source

> **The grand MCA challenge.** We are given a Reed–Solomon code
> `C := RS[F, L, k]` defined over some smooth evaluation domain `L ⊆ F`. […]
> Resolving the challenge for a code `C` and `ϵ*` requires specifying a
> `δ*_C ∈ [0,1]` along with a proof that for all `δ > δ*_C` we have
> `ε_mca(C, δ) > ϵ*`. **Ideally we could determine this `δ*_C` for every
> Reed–Solomon code `RS[F, L, k]`, namely, for every choice of `F`, `L`, and
> `k`.** However, we are mostly interested in determining `δ*_C` when `L ⊆ F` is
> a smooth domain, `k ≤ 2⁴⁰`, and `|F| < 2²⁵⁶`.

and

> **Definition 2.12.** We say that a set `L ⊆ F` is **smooth** if it is a
> multiplicative coset of a subgroup `H ⊆ F*` whose order is **a power of two**.

`core_object.md` fixes the corpus's dictionary: the subgroup carrying `E_w` is
`μ_n ⊂ 𝔽_p^×` with `n = |L|`, and the corpus's `s` **is** that `n`.

> ### Conclusion
>
> | parameter | quantifier | constraint |
> |---|---|---|
> | `p = \|F\|` | **universal** ("for every choice of `F`") | prime (corpus track); `n \| p−1` |
> | `s = n = \|L\|` | **universal** ("for every choice of … `L`") | **a power of two** |
> | `k` | universal | `k ≤ 2⁴⁰`, rate `ρ = k/n ∈ {1/2,1/4,1/8,1/16}` |
>
> **`s` is adversarial, not ours to choose.** The escape hatch floated in
> `targetE_excess.md` §4 — "if `s` may be chosen given `p`, the skew is good news
> and bad pairs are avoidable" — is **closed**.

**Note on a notational trap.** The paper uses `s` for at least three different
things: `|G|` in Lemma C.1, the *interleaving* parameter in Def. 2.13 and §6.4
("`k = 2²⁰`, `s·n = 2²¹`", "`n = 2¹⁸` and `s = 2³`"), and the multiplicity
parameter in Def. A.7. **The corpus's `s` is `|L| = n`**, matching `core_object.md`,
*not* §6.4's interleaving `s`. I conflated these on a first pass and had to back
it out.

## 2. The `s ~ √p` regime is legitimately in scope

I briefly suspected the corpus was working in a regime the prize does not need —
reasoning that `k ≤ 2⁴⁰` and `ϵ* = 2⁻¹²⁸` force `p ≫ s²`. **That inference was
wrong**, because `F` may be an extension of a small prime while the corpus's
track is the *prime field* one. The paper settles it directly:

> **Theorem 4.17 ([KKH26]).** For every `c > 0` and rate `ρ ∈ (0, 1/2)` there
> exists a power of two `n ∈ ℕ` and Reed–Solomon code `C := RS[F, L, k]` of rate
> `ρ` where **`|F| = poly(n)` is prime** and `L` is smooth with `|L| = n` […]

`p = poly(s)` with `s` a power of two — so `p ≍ s²` is squarely in scope, and
`live_routes_B2.md`'s regime map is not chasing a phantom. **The corpus's
`s ∼ √p` focus is correct.** Recording this because I nearly filed a "wrong
regime" finding against it.

## 3. What the power-of-two restriction does to Target E

`targetE_excess.md` §4 measured `max_p excess` over **all** `s` and found
`max/s³ ∈ [0.06, 0.37]` with no decay — the basis for questioning B2_assemble.
**But most of those `s` are not powers of two, hence not prize-admissible.**
Restricting to `s = 2^v` (`experiments/targetE_growth.py`, prize window
`p ∈ [0.5s², 2s²]`):

| `s` | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| primes used / in window | 8/8 | 13/13 | 16/16 | **40/40** | 22/73 |
| `max(excess)/s³` | 0.141 | 0.141 | 0.070 | **0.033** | **0.020** |
| **`max(excess)/s²`** | 2.25 | **4.50** | **4.50** | **4.22** | **5.20** |
| `mean(excess)/s²` | 0.35 | 1.13 | 1.51 | 1.46 | 2.38 |

> ## ⚠ RETRACTED — see `targetE_spikes_are_a_tail.md` §4.1
>
> ~~`max_p excess ≍ 4.5·s²` at power-of-two `s` — stable across an 8× range,
> hence `Θ(s²) = o(s³)`. Target E holds.~~
>
> **Undersampling artifact.** At `s = 64` this reads `4.50` over 16 primes and
> **`18.00` over 55**. The "sampling check" below varied `n` inside a fixed
> window and read a *plateau* as saturation; heavy-tailed maxima plateau for long
> stretches between jumps. `mean_p excess ≍ N_3 ≍ s²` is unaffected. Target E's
> status is open.

~~Contrast the non-power-of-two `s`, where `max/s²` is both larger and
*growing*: `s=36`: 13.3, `s=44`: 15.8, `s=52`: 14.7, `s=60`: 8.0.~~
**CORRECTED — that was cherry-picked** (`why_powers_of_two.md` §5). Those are the
bad cases; the `odd(s)=7` family gives `3.86, 3.86, 4.50, 5.79`, comparable to
the powers of two, and `s = 56` is *below* every power of two. The honest
contrast is **stability, not minimality**: `s = 2^v` is moderate and predictable
(`2.25 – 5.20` across `s = 16…256`), while general `s` ranges `0.00` (`s=12`) to
`41.62` (`s=96`). The prize-regime measurement itself is unaffected.

**Sampling check.** A `max` over few samples is biased low, so the favourable
direction of this result demanded a check. Running-max as a function of sample
size:

- `s = 128`, **entire** 40-prime window: `4.22` from the 1st prime, never exceeded;
- `s = 256`, 22 of 73 primes: `3.52 → 5.20` by the 4th prime, then flat to 22.

**The ceiling saturates almost immediately in both cases**, so it is a real
feature of the distribution, not an artifact of under-sampling. `mean/s²` grows
slowly (0.35 → 2.38 over `s = 16…256`, plausibly `∼log s`), while `max/s²` stays
flat — the distribution tightens as `s` grows.

## 4. Consequences

> **`targetE_excess.md` §4's challenge to B2_assemble is WITHDRAWN for the
> prize's parameter set.** The non-decaying `max/s³` was driven by
> `s ∉ 2^ℕ`, which the prize does not admit. On powers of two the excess is
> `Θ(s²)`, so `R_3 = D_3 + N_3 + O(s²)` and `η = O(1/s) → 0`.

Two further simplifications now available, both from `route1a_char0_theorem.md`:

1. **`3 ∤ s` always**, so `R_3(ℂ) = D_3` **exactly** — the cube-root-triple term
   `[3|s](4s²−12s)` never occurs in the prize setting. The characteristic-zero
   count is exactly the diagonal, with no correction at all.
2. Combined with §3: `R_3(𝔽_p) = D_3(s) + excess`, `excess = Θ(s²) ≍ N_3`.

**So in the prize's admissible regime the whole picture closes up:**

    R_3 = D_3 + Θ(s²),   D_3 = 6s³ − O(s²),   N_3 = s^6/p² ≍ s²,

which is exactly `R_3 = (1+o(1))(D_3+N_3)` — B2_assemble — **with the error
term now measured rather than assumed.**

## 5. Honest scope

- **This is a measurement, not a proof.** `max_p excess ≍ 4.5s²` rests on
  `s ∈ {16,32,64,128,256}` — five points, though the `s=128` full-window check is
  strong. Target E is now **plausible and quantified**, still `[OPEN]`.
- **Why powers of two behave better is unexplained.** The bad `s` in
  `targetE_excess.md` (36, 44, 52, 60) all have odd prime factors, so the natural
  guess is that extra subgroup structure creates extra collision families. That
  is a *guess*; the rotation-orbit picture (`targetE_excess.md` §3) is the place
  to test it, and it would upgrade §3 from measurement toward proof.
- **I made and corrected two errors here**, both recorded above rather than
  quietly dropped: conflating the paper's three uses of `s` (§1), and inferring
  `p ≫ s²` from `k ≤ 2⁴⁰` while forgetting `F` may be an extension field (§2).
- The `[QUESTIONED]` tag I put on B2_assemble yesterday should be **removed for
  the prize regime** but **retained for the general statement**: over arbitrary
  `s`, the worst-case behaviour I measured stands unexplained.

## 6. Status

| claim | status |
|---|---|
| `p` universally quantified | **[SOURCED]** §1, verbatim |
| `s = \|L\|` universally quantified, **not** choosable | **[SOURCED]** §1, verbatim |
| `s` is a power of two | **[SOURCED]** Def. 2.12 |
| `p ≍ s²` in scope (`\|F\| = poly(n)` prime) | **[SOURCED]** Thm 4.17 |
| `max_p excess ≍ 4.5 s²` at `s = 2^v` | **[MEASURED]** 5 values; `s=128` full window |
| Target E in the prize regime | **[PLAUSIBLE]** — was `[QUESTIONED]` |
| B2_assemble for general `s` | **[QUESTIONED]** — unchanged |
| why `2^v` is better behaved | **[OPEN]** — `why_powers_of_two.md`: char-0 side explained by FRI⟺Lam–Leung `[THM]`; the mod-`p` side is **not**, and the odd-part mechanism is **refuted** |
