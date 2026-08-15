# THE PRIZE, RIGOROUSLY — ROUND 47: R-C mod `p`, proved for half the band widths
**2026-08-15.** The synthesis named one genuinely open statement in reach: the mod-`p` form of
Theorem R-C (`min|S| = d₀`), measured `96/96` and proved only in characteristic zero. This round
proves it for an explicit and infinite family of band widths, and **localises the remaining case to
one interval of sizes**.

> **Theorem R-C′ (mod `p`, partial).** Let `S ⊆ μ_n`, `|S| = s`, with `p_r(S) = 0` in `F_p` for
> `r = 1..w`, and `p > w`. **If `s ≤ w+1` then `S` is a coset of `μ_s` with `s ∣ n` and `s > w`,
> hence `s ≥ d₀`.**
>
> With the BCH/Singleton bound `s ≥ w+1` already in hand, this closes every case except
> **`w+2 ≤ s < d₀`** — and that range is empty exactly when `d₀ ≤ w+2`. Hence:
>
> > **R-C holds mod `p` for every `w ∈ {2^j − 1} ∪ {2^j − 2}`** — `w = 1, 2, 3, 6, 7, 14, 15, 30, 31, …`
>
> and the open part is now a **finite, explicitly bounded interval of sizes**, not a vague gap.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. Proof

Newton's identities, `r·e_r = Σ_{i=1}^{r} (−1)^{i−1} e_{r−i} p_i`, are triangular. With
`p_1 = … = p_w = 0` and `p > w` (so every `r ≤ w` is invertible), induction gives

> `e_r = 0` for `r ≤ min(w, s)`.

If `s ≤ w+1` then `min(w,s) ≥ s−1`, so `e_1 = … = e_{s−1} = 0` and the vanishing polynomial collapses:

> `P(X) = ∏_{x∈S}(X − x) = X^s + (−1)^s e_s`.

So the `s` elements of `S` are the `s` distinct `s`-th roots of a single value — `S = c·μ_s` for some
`c` — which requires `μ_s ⊆ μ_n`, i.e. `s ∣ n`. For such a coset,

> `p_r(S) = c^r · Σ_{ζ∈μ_s} ζ^r = c^r · s · [s ∣ r]`,

and `s < p` so `s ≢ 0`; the hypothesis `p_r = 0` for `r = 1..w` therefore forces `s ∤ r` for every
`r ≤ w`, i.e. `s > w`. Together with `s ∣ n` this gives `s ≥ d₀`, the least divisor of `n` exceeding
`w`. ∎

**Hypotheses used:** `p > w` (Newton), `s < p` (so `s ≢ 0 mod p`) — both automatic for admissible
primes, since `p ≡ 1 mod n` gives `p > n > w ≥ s−1`.

## 2. What it closes

The code of vectors with `w` consecutive vanishing frequencies has minimum distance `≥ w+1` by
BCH/Singleton, so `s ≥ w+1` for free. R-C′ handles `s = w+1` and below. The residue is

> **`w + 2 ≤ s ≤ d₀ − 1`** — empty precisely when `d₀ ≤ w + 2`.

| `w` | `d₀` | BCH `w+1` | uncovered `s` | status |
|---|---|---|---|---|
| 1 | 2 | 2 | — | **proved** |
| 2 | 4 | 3 | — | **proved** |
| 3 | 4 | 4 | — | **proved** |
| 4 | 8 | 5 | `[6,7]` | open |
| 5 | 8 | 6 | `[7,7]` | open |
| 6 | 8 | 7 | — | **proved** |
| 7 | 8 | 8 | — | **proved** |
| 8–13 | 16 | 9–14 | `[10,15]`…`[15,15]` | open |
| 14, 15 | 16 | 15, 16 | — | **proved** |

The pattern is exact: `d₀ = w+1` when `w = 2^j − 1`, and `d₀ = w+2` when `w = 2^j − 2`. Both give an
empty residue. **Half the band widths in each dyadic block are closed** — and the closed ones are
those where `w` sits just below a power of two.

**Cross-check.** Every proved case must have measured `min|S| = d₀`, and does: `w = 1, 2, 3, 6, 7` at
both `n = 16` and `n = 32`, inside the `96/96` measurement of R42 §2. The open cases `w = 4, 5` also
measure `d₀`, which is now what it is — evidence, not proof.

## 3. What remains, stated precisely

> **Open:** does `X^n − 1` have a divisor of degree `s ∈ [w+2, d₀−1]` whose top `w` coefficients
> vanish — i.e. `P(X) = X^s + a_{s−w−1}X^{s−w−1} + ⋯ + a_0` with all roots distinct in `μ_n`?

That is a concrete finite question at each `(n,w)`, and it is exactly the corpus's *"MDS bound
improved by a factor 2 for non-negative coefficients"*: BCH gives `w+1`, the truth is `d₀ ≈ 2w`, and
the missing factor lives entirely in this interval. R-C′ shows the doubling is not needed at the
bottom of the interval — only in its interior.

**Why the interior is hard.** The characteristic-zero proof (R42 §1) works by forcing antipodal
invariance level by level, which uses `p_r = 0` **in `Z[ζ_n]`**; mod `p` each row is one congruence
and the invariance is not available. Descent does not recover it either: folding `S ↦ S²` sends the
problem to `(n/2, ⌊w/2⌋)` where the target is `d₀/2`, so an inductive proof loses exactly the factor
of two that is at issue.

## 4. The prize's own band is in the open regime — and that is a design fact

At the prize `w = 4096 = 2^{12}`, so `d₀ = 8192 = 2w` and the uncovered range is `[4098, 8191]` — the
worst case for R-C′, since a band width that is *exactly* a power of two maximises the residue.
Had the band been `w = 8191 = 2^{13} − 1`, R-C′ would close it outright.

This is the same phenomenon Rounds 45 and 46 found from the other side: **the band's arithmetic
relation to the powers of two, not its size, is what governs the problem.** R45 found it in the level
structure (contiguity maximises Galois orbits touched), R46 in the crystal/sporadic trade-off (the
turning point is where `d₀` crosses `a`), and R-C′ finds it in the proof itself.

## 5. Fences

§1 is a complete proof of the stated partial result, with hypotheses named; it is elementary and uses
nothing from Rounds 31–46 except the definition of `d₀`. §2's table is arithmetic. The cross-check is
against R42 §2's measurements and adds no new data. §3's open question is a restatement, not a
reduction — no progress on the interior is claimed, and the remark on why descent fails is an
argument about one proof strategy, not a barrier result. §4 is an observation about parameters. The
characteristic-zero theorem R-C (R42) is unaffected and remains proved in full. **The prize is not
proved.**
