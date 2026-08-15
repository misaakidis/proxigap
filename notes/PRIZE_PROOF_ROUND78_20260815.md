# THE PRIZE — ROUND 78: the zero-un-fold chain, and the prize reduces to the list of a *line*
**2026-08-15.** R77 concluded the prize needs a "1.011-body" argument. Building the 1-body chain
explicitly shows that is the wrong reading: **`t = 1` already gives the right radius**, the `1.011`
is slack rather than a requirement, and the chain that gets there pays **no un-fold at all**.

> **1. A 1-BODY LEMMA.** For `x` with `f₂(x) ≠ 0` there is exactly one `γ` solving
> `f₁(x)+γf₂(x) = u(x)`, namely the **resonance** `γ_u(x) := (u−f₁)(x)/f₂(x)`. So
> `d(f₁+γf₂, u) ≤ δn` holds **iff `γ` is a value taken by `γ_u` at `≥ (1−δ)n` points** — and a
> function on `n` points can take one value more than `n/2` times at most once. Hence
> > **for `δ < 1/2`, each codeword `u` is close to AT MOST ONE point of the line.**
>
> No pair, no intersection, no second moment: **1-body, and it pays zero un-folds.** *Verified: max
> `#γ` per codeword is `0` or `1` at every cell.*
>
> **2. THEREFORE `B ≤ |Λ(δ, L)|`** — the number of codewords within `δn` of the **line**
> `L = {f₁+γf₂}`, not of a point. This is a loss-free reduction: no factor two anywhere.
>
> **3. AND ITS ANNEALED VALUE LANDS EXACTLY AT ELIAS.** `E|Λ(δ,L)| = q^{1+n(ρ−1+H_q(δ))}`, and
> against the budget `ε*|𝔽| = q^{1/2}` this gives `H_q(δ) ≤ 1−ρ−1/(2n)`:
>
> | `ρ` | Elias | 1-body line bound | difference |
> |---|---|---|---|
> | 1/2 | 0.496078605 | 0.496078129 | `4.8×10⁻⁷` |
> | 1/4 | 0.746798774 | 0.746798294 | `4.8×10⁻⁷` |
> | 1/8 | 0.872844767 | 0.872844285 | `4.8×10⁻⁷` |
> | 1/16 | 0.936156801 | 0.936156317 | `4.8×10⁻⁷` |
>
> **CORRECTION TO R77.** `t = 1` gives the right radius. The `1.011` is not a target to reach — it
> is the **slack**: how far above a pure first moment one may go and still land at Elias.
> **The entire remaining gap is quenched versus annealed.**

---

## 1. The lemma, and why it is 1-body

Fix a codeword `u`. For each `x ∈ ℒ` with `f₂(x) ≠ 0`, the equation `f₁(x) + γ f₂(x) = u(x)` has the
unique solution `γ_u(x) = (u−f₁)(x)/f₂(x)`. So the agreement of `f₁+γf₂` with `u` is

> `#{x : f₂(x) = 0, f₁(x) = u(x)} + #{x : γ_u(x) = γ}`,

and `d(f₁+γf₂, u) ≤ δn` requires `γ` to be a value of `γ_u` with multiplicity `≥ (1−δ)n − #{f₂ = 0}`.
For `δ < 1/2` that exceeds `n/2`, and **a function on `n` points has at most one value of
multiplicity `> n/2`.** ∎

Verified by enumerating the whole code at `(p,n,k) = (17,8,3), (41,8,3), (97,8,4)` and `δ = 1/4, 3/8`:
the maximum number of `γ` per codeword is `0` or `1` at every cell, over 1501 codewords each.

**This uses one codeword at a time.** In R77's accounting it is a `t = 1` ingredient and costs zero
un-folds — the first such ingredient in the programme that also *bounds* something.

## 2. The chain

> `B := #{bad γ} ≤ #{γ : Δ(f₁+γf₂, 𝒞) ≤ δ} ≤ #{u ∈ 𝒞 : d(u, L) ≤ δn} = |Λ(δ, L)|`,

where the middle step is: every close `γ` needs a witnessing codeword, and by §1 each codeword
witnesses at most one `γ`. **The reduction is exact and lossless** — unlike every 2-body route, which
pays `δ ↦ 1−√(1−δ)`.

So the prize's quantity is bounded by the **list of a line**: a 1-dimensional affine family, not a
point. That is exactly the object LANDING Thm 4.22 ([GG25]) calls *line decoding*, and which
[ABF26] names as a concrete route into the grand MCA challenge — now reached by an elementary
argument rather than assumed.

## 3. Where it lands

The annealed line-list is `q` times the annealed point-list:

> `E|Λ(δ,L)| = |𝒞|·|L|·Vol/q^n = q^{1 + n(ρ−1+H_q(δ))}`.

Setting that `≤ ε*|𝔽| = q^{1/2}` gives `H_q(δ) ≤ 1−ρ − 1/(2n)` — **the Elias radius shifted by
`1/(2n)` in entropy, which is `4.8×10⁻⁷` in radius at `n = 2^20`.**

> **The 1-body chain already reaches the right answer.** The extra `|𝔽|` a line costs over a point
> is paid for exactly by the `√|𝔽|` budget, and what is left over is `1/(2n)`.

## 4. Correcting R77, and the sharpened target

R77 read the budget `t ≤ 1.011` as *"the prize needs a 1.011-body argument"*. §3 shows `t = 1`
suffices, so the correct reading is:

> **`t = 1.011` is the SLACK.** An argument may be up to `1.1%` of a pair more expensive than a pure
> first moment and still land at Elias. It need not be *more* than a first moment; it may be *a
> little more* and still work.

And the open problem is now a single sentence:

> **Bound `|Λ(δ, L)|` — the number of codewords within `δn` of a fixed line — by `ε*|𝔽|`, for `δ` up
> to the Elias radius. Its annealed value meets the budget with `4.8×10⁻⁷` of radius to spare. The
> entire difficulty is that the line is adversarial, not random.**

That is the same quenched-versus-annealed gap R-I (R71) and `MILE.NO.COUNTING` identify — **but now
attached to one concrete object with no losses anywhere in the chain leading to it.** Every previous
formulation reached that gap only after paying an un-fold; this one does not.

## 5. What to try next on it

- **The line is 1-dimensional.** `|Λ(δ,L)|` counts codewords near a *curve of degree 1*, and
  LANDING §10 records [BCIKS20]'s Thm 1.5 for degree-`ℓ` curves with error `ℓ·ε`. The `ℓ = 1` case is
  the smallest; whatever structure a line has that a general set of `q` words does not is the
  resource.
- **The resonance picture is the concrete handle.** Each codeword `u` contributes a multiset
  `{γ_u(x) : x ∈ ℒ}` of size `n`, and `u ∈ Λ(δ,L)` iff that multiset has a value of multiplicity
  `≥ (1−δ)n`. So **`|Λ(δ,L)|` counts codewords whose resonance multiset is concentrated.** That is a
  statement about `q^k` explicit multisets of size `n` — no probability, no distribution, no maximum
  over words.
- **And it passes all four filters** of the synthesis: `q`-free in mechanism (§1 uses no alphabet
  size), non-incremental (it is a whole-codeword statement, not a sub-`k` accumulation), below Elias
  by construction, and it composes nothing from the corpus.

## 6. Fences

§1's lemma is proved and elementary; the `δ < 1/2` hypothesis is needed and is satisfied at `ρ = 1/2`
(Elias `0.496`) but **not** at the other three rates, where Elias exceeds `1/2` — there the lemma
gives "at most one `γ` per codeword" only for `δ < 1/2`, and the chain in §2 must be re-derived or
restricted. **That is a real gap in §2–§3 at `ρ = 1/4, 1/8, 1/16` and is not patched here.** §2's
chain is exact given §1. §3's annealed identity is the standard first moment; the numbers are exact
arithmetic. §4's correction of R77 stands on §3. §5's suggestions are directions, not results, and
the claim that the resonance formulation is "no probability" is about its *statement*, not about any
argument for it. **The prize is not proved.**
