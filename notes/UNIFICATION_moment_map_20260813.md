# THE UNIFICATION — one object, one principle, one threshold, one gap
**2026-08-13.** Answers "is there a more elegant, elementary, simple and generalized
categorization and proof chain?" for the *whole* program, not just the digests
(`SYNTHESIS_three_certificates` did that for the certificates alone).
Code `experiments/unification_moment_map.py`, data `notes/data_unification_moment_map.txt`
(all identities verified exactly: 0 mismatches over 6 exhaustive cells; the solution counts
reproduce `data_SBpp_minimal_count`'s census to the number).

> **Yes. The program collapses to four sentences.**
> 1. **One object:** the moment map `Φ_h : (2^{μ_n}, ⊔) → (𝔽_p^h, +)` — a monoid homomorphism.
> 2. **One principle behind every proved bound:** the **product formula**; each certificate in
>    the literature is a choice of *places*.
> 3. **One threshold:** **pigeonhole**. `r_E` is exactly where the binary slice of the domain
>    outnumbers the target group.
> 4. **One gap:** the product formula is a **first-moment** identity over places; the prize needs
>    the **second moment** (equidistribution). That is the entire remaining problem, and no
>    first-moment (height) argument can close it.

---

## 1. One object — the moment map, and why every lemma is now one line

For `p > h` the truncated logarithm is an isomorphism `1 + t𝔽_p[t]/(t^{h+1}) ≅ (𝔽_p^h, +)`, and

> **`log ∏_{a∈A}(1 − at) = −(p₁(A)t + p₂(A)t²/2 + ⋯ + p_h(A)t^h/h)`.**
>
> **Newton's identities ARE the logarithm** — the `e_i ↔ p_i` conversion the program has carried
> since the first reduction is nothing but `log` of the generating product, convergent because the
> denominators `≤ h` are invertible. Verified as an exact iff on 6 exhaustive cells, 0 mismatches.

So define **`Φ_h(A) := (p₁(A), …, p_h(A))`** — the composition of `a ↦ (a, a², …, a^h)` (the
**moment curve**) with summation. Then:

| old statement | in the new language | proof now |
|---|---|---|
| solution set `𝒮` | `ker Φ_h` on binary sets — **zero-sum subsets of the moment-curve image** | definition |
| **D2** (disjoint union, complement, nested difference; decomposition into minimals) | `Φ_h` is a monoid homomorphism; `Φ_h(μ_n) = 0` since `∏_{a∈μ_n}(1−at) = 1 − t^n` **exactly** | multiplicativity + one identity (verified untruncated) |
| **Theorem A** (crystal) | the coset kernel: `∏_{z∈μ_M}(1 − azt) = 1 − a^M t^M`, so every `M`-coset is in `ker Φ_h` for `h < M` | one identity (verified for all cosets, all `M`) |
| **D3** (reconstruction) | `∏_{a∈A∖C}(1−at) ≡ ∏_{c∈C}(1−ct)^{−1} (mod t^{h+1})` — invert a truncated power series | one line |
| **D1** (min weight) | shortest zero-sums on the curve | special case of D3 |
| **Theorem A′** (free indices) | delete coordinates of the target: `Φ` into `𝔽_p^{h−|F|}` | same object, smaller target |
| **the coset ladder** | the fibre decomposition of `Φ_M` over its last coordinate: `γ_B` **is** the deleted coordinate's value | same object, one level down |
| **L2 / KKH Lemma 1** | `Φ` restricted to the crystal is injective (image large) | attack side |
| **S-B / S-B″** | `ker Φ_h` contains nothing but the crystal (kernel small) | bound side |
| **`m₀ = O(1)`** | through each point of the sequence, `O(1)` **minimal zero-sum subsets** | the open target |

**The two sides of the prize are the injectivity and the kernel of one homomorphism.** The
"two-sidedness" the prize paper stipulates is literally the two-sidedness of a map being as
injective as counting permits.

**And the native literature has a name.** Minimal solutions are **minimal zero-sum sequences**
over `𝔽_p^h` — the objects of Davenport-constant theory. Olson: `D(𝔽_p^h) = h(p−1)+1`, so minimal
solutions have weight `≤ h(p−1)+1` unconditionally (vacuous at prize scale, but the *structural
home* is right); Savchev–Chen classifies long minimal zero-sums over `ℤ/p`; the `h = 1` case of
S-B″ is now a quotable stand-alone problem: **"how many minimal zero-sum subsets does a
multiplicative subgroup `μ_n ⊂ 𝔽_p^×` have?"** — and the `M = 2` crystal pairs `{a, −a}` are its
trivial solutions.

## 2. One principle — every certificate is a choice of places in the product formula

Every proved bound in this field shows *a structured determinant/resultant is nonzero* and then
spends **the product formula** `Σ_v log|R|_v = 0`: the hypotheses force valuation at some places,
so the remaining places must pay for it.

| certificate | field | place(s) the hypothesis loads | place(s) that pay |
|---|---|---|---|
| **Bézout / Johnson** (`[GS99]`, our F1) | `𝔽_q(x)` | zeros at the agreement points | the pole at `∞` (degree) |
| **monomial uniqueness** (`[ST20a]`, `[GLSTW]`, `[FKS20]`) | `𝔽(x₁,…,x_n)`, `α_i` free | — | a **Gauss/term-order valuation**: the unique extremal monomial survives the ultrametric inequality |
| **height** (`[KKH26]`, Theorems B/B′) | `ℚ(ζ_n)` | the `h` finite places above `p` (`p^h \| Res`) | the archimedean places (Parseval + AM–GM: `\|Res\| ≤ s^{n/2}`) |
| **Theorem C** | `ℚ(ζ_N)`, across fields | **one** finite place in each of many fields | the *same* archimedean budget, spent once |

Three remarks that make this more than taxonomy:

- **Theorems B and C are the same identity, sliced two ways.** B spends the archimedean budget
  against `h` places *within one field*; C spends it against one place *in each of `~2^{225}`
  fields*. That is why C beats the pointwise bound by `2^{200}`: the budget is per-integer, not
  per-field.
- **The prize's instance admits only the number-field row.** Fixed smooth `ℒ` kills the Gauss
  valuation (no free variables) and Bézout saturates at Johnson. This is the "three certificates"
  observation of `SYNTHESIS` §2, now with the reason visible: *the available places are determined
  by which fields the configuration lives in.*
- **GS99's "two degree budgets crossing at `t² = kn`"** is the product formula for `𝔽_q(x)` —
  zeros cannot exceed poles — which is why it is domain-blind and stops where it stops.

## 3. One threshold — pigeonhole, and the prize in one sentence

`r_E` was identified (`SBpp_gap_divisors` §1, verified to `10^{−16}`) as exactly the point where
`C(n,j)/p^h` crosses 1 — i.e. where the **binary weight-`j` slice of the domain outnumbers the
target group `𝔽_p^h`**. Below it, `Φ_h` *can* be collision-free on that slice (modulo the crystal);
above it, pigeonhole *forces* kernel. So:

> ### THE PRIZE, IN ONE SENTENCE
> **The moment map `Φ_h : {weight-`j` binary sets on `μ_n`} → 𝔽_p^h` is pigeonhole-sharp modulo
> the crystal:** its kernel is exactly the crystal until counting forces more (bound side, the open
> S-B″), and its restriction to the crystal is injective until counting forces collisions (attack
> side, proved as L2/Theorem C).

The measured threshold law (`SBpp_minimal_count` §3, exact 4/4) — *accidentals appear iff
`h·log₂p < n(1 − 1/M)`, i.e. iff the annealed total `2^n/p^h` overtakes the structured total
`2^{n/M}`* — is precisely pigeonhole-sharpness at the level of totals rather than slices.
**Entropy beats structure exactly when it must, and not a moment sooner.** That is the conjecture;
everything proved so far is consistent with it and nothing contradicts it.

## 4. One gap — first moment over places versus second

Why does the chain stop where it stops, in this language?

- The product formula is an **identity in the first moment**: it constrains `Σ_v log|R|_v` for
  *one* nonzero `R`. Used pointwise it gives Theorem B′'s `h·log₂p ≤ (n/2)log₂s`; used across
  fields it gives Theorem C. Both are exhausted.
- Pigeonhole-sharpness is a **second-moment statement**: it says the *number* of `R`'s landing at
  a prescribed value (the kernel count) matches its average. The distance between the two is the
  measured residual factor — `9.49` (or `6.5` on minimal solutions) against `1.00`.

> **The remaining mathematics, named once:** an equidistribution theorem for the moment map on a
> multiplicative subgroup — a *second-moment product formula*. First-moment height juggling cannot
> reach it, no matter how the places are sliced; that is not pessimism but bookkeeping: every
> first-moment argument bounds thresholds in `Θ(n·log s)` or `Θ(n·log 3)`, and the truth is
> `n·H₂(δ)`.

The one bright spot in that bookkeeping: **Theorem C shows second-moment-like gains are available
when a *family* is averaged** (there, over fields). The bound side forbids averaging over `p` — but
not over the *other* parameters still free at a fixed prize instance: the coset `ℒ` within
`𝔽_p^×/μ_n` (the prize fixes only smoothness), the level of the descent, and the window
`{1,…,h}` versus its dilates `{i·2^ℓ}`. Averaging the kernel count over the `n/M` dilated windows
is legal (they are conjugate under the Galois action already used in Theorem B) and is, in this
frame, the only untried lever that matches the shape of what worked.

## 5. The whole chain, restated in five moves

```
1. LINE → TUBE:        ε_mca on a line ≤ (list of the augmented code)/q            [T1, PROVEN]
2. TUBE → ZERO-SUM:    agreement set A ⟹ Φ_h(A) = 0  (Newton = log)                [PROVEN]
3. KERNEL IN CHAR 0:   ker Φ_h = the crystal  (∏(1−azt) = 1 − a^M t^M)             [PROVEN, one identity]
4. CHAR p vs CHAR 0:   product formula — within a field (B, B′) and across fields
                       (C); attack side closed at all four rates                    [PROVEN]
5. REMAINDER:          pigeonhole-sharpness of Φ_h  ⟺  S-B″  ⟺  m₀ = O(1)
                       = a second-moment product formula                            [OPEN]
```

Ceiling = `min(r_E, ladder rung)` with the rung proved at every rate for almost all fields; floor
= Johnson unconditionally, `0.463–0.469` in the model case; the open remainder is move 5 alone.

**Fences.** §1's identities are verified exactly but at `n = 16` only (they are classical and
hold generally; the verification is against implementation error, not mathematical doubt). §2 is a
categorization — it proves nothing new, but it is falsifiable in the useful sense: a certificate
that is *not* a choice of places would refute it (none of the five papers digested contains one).
§3's threshold law remains a 4-cell measurement. §4's closing suggestion (average over dilated
windows) is a direction, not a result.
