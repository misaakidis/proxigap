# THE PRIZE — ROUND 185: the Li–Wan sieve in the mean-one regime — its key quantity is **the campaign's Theorem A**, the sparse cancellation is **sub-square-root** (measured), and the extremal fiber is the crystal again

**2026-08-17.** Exploring Cheng–Wan / Li–Wan for the mean-one regime. The exploration terminates
in a precise place.

## 1. What the sieve reduces to

For a domain `D ⊆ 𝔽_p` and prescribed sum `b`, the `k`-subset count is **exactly**

`N(k,b) = (1/p)·Σ_a e_p(−ab)·S_a(k)`,  `S_a(k) = e_k( e_p(ax) : x ∈ D )`

— the `k`-th **elementary symmetric function of the character values**. Verified to `10^{−14}`
(`experiments/prize_round185_liwan_20260817.py`). Everything Li–Wan does is a bound on `S_a(k)`.

**This is the campaign's own machinery.** R134's holonomy identity
`ρ_σ(𝔭) = (1/p)Σ_c ∏_i θ₃(cαⁱ/p)` is the same object — a character average of a product over the
domain — with `θ₃` in place of `∏(1+Tζ)`. **Theorem A *is* the Li–Wan expansion for this domain.**

## 2. Why the sieve works densely and cannot work sparsely — exactly

- **Dense** (`D = 𝔽_p^*`, Li–Wan's setting): `∏_{x≠0}(1 + T e_p(ax)) = (1+T^p)/(1+T)`, so
  **`S_a(k) = (−1)^k` exactly** — total cancellation, for free, from telescoping over *all* roots of
  unity. Then `max_b N = O(1)`: the mean-one answer, handed over.
- **Sparse** (ours, `D = μ_{256}`, `|D| = 256 ≪ p`): the product is a generic degree-`|D|`
  polynomial. No telescoping. Measured at `n = 16`, `k = 8`, `p = 10177`:

| quantity | value |
|---|---|
| trivial bound `C(16,8)` | 12,870 |
| square-root benchmark `√C` | 113.4 |
| **measured `max_{a≠0} \|S_a(k)\|`** | **3,796.7** ( = `0.295·C` ) |
| mean / median `\|S_a\|` | 78.1 / 9.35 |
| **dense case would give** | **1** |

> ### The sparse cancellation is only a factor **3.4**, not the factor 113 of square-root cancellation, let alone the factor 12,870 the dense telescoping supplies free. **There is no square-root cancellation to be had here** — the character values are 256 of the `p` roots of unity, and their elementary symmetric functions do not collapse.

## 3. A second, independent loss: the bound is incoherent

Even granted `max_a|S_a|`, the triangle-inequality assembly
`max_b N ≤ (1/p)[C(n,k) + (p−1)max_a|S_a|]` gives **3,797.6 against a true max of 70 — loose by
54×**. The reason is visible in the data: at `b = 0` the sum `Σ_{a≠0}S_a(k) = 699{,}520` is **88 %
of `(p−1)·mean|S_a|`**, i.e. the character sums are almost perfectly *aligned* there.

> **The extremal fiber is constructive interference at `b = 0`, not a single large `|S_a|`.** So a
> uniform bound on `|S_a|` is the wrong instrument twice over: it is too weak per character, and it
> throws away the coherence that actually produces the maximum.

## 4. The extremum is the crystal — recovered independently

`max_b N(8,b) = 70` at `b = 0`, and **`70 = C(8,4)`**: the 8-subsets of `μ_16` summing to zero are
exactly the unions of 4 antipodal pairs — by Lam–Leung the only vanishing sums of 2-power roots of
unity are `±` pairs — so the extremal family is the **middle layer of the Boolean lattice on the 8
pairs**. That is R183 §1's crystal-is-Sperner's-layer, arriving here through a completely different
formalism, with no extra mod-`p` coincidences (measured 70, predicted 70).

## 5. Verdict

The Cheng–Wan/Li–Wan sieve is **not an unexploited tool for this problem**:

- its expansion is exactly Theorem A, which the campaign has had since R111 and verified to `10^{−15}`;
- what the sieve *adds* (careful handling of the distinct-coordinate constraint) the campaign
  already has;
- what it *needs* (cancellation in `S_a(k)`) comes free only for dense `D`, and measurement says
  the sparse case has **sub-square-root** cancellation — there is nothing to extract;
- and even a perfect per-character bound would be 54× loose, because the maximum is a coherence
  phenomenon.

So "mean one" is not a regime the sieve has yet to be pointed at — it is the regime in which the
sieve's only source of power (telescoping over the full multiplicative group) is absent. **The
literature thread that R172 §6 opened and R184 §4 followed closes here, with the obstruction
measured rather than asserted.** What remains is what the campaign already had: bound
`ρ_σ(𝔭∖0)`, i.e. the residual.

## Fences

§1's identity is exact and verified. §2–§4 are one prime, `n = 16`, `k = 8`, full enumeration of
all `C(16,8)` subsets and all `p` characters — a single small instance; the *qualitative*
dense/sparse dichotomy is structural (the telescoping identity is exact), the *quantitative*
"3.4× not 113×" is measured at that instance only. §4's Lam–Leung input is classical and the
count matches exactly. §5's conclusion is about this sieve, not about character-sum methods in
general. **No bound moved. The prize is not proved.**
