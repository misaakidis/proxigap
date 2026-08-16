# THE PRIZE — ROUND 124: the C.5 ladder is not tight — a search finds a structure 20× larger, and it is a domain effect
**2026-08-16.** With R122/R123's working model, the obvious question is whether the corpus's
construction is *optimal*. It is not. A best-improvement search over words finds, on `μ_16`, a list
**twenty times** the C.5/crystal value at the same radius — and generic domains do not have it. If
the same holds at the prize's binding rung, the `2.85`-bit deficit is consumed and `δ*` drops a rung.

> **A. THE MEASUREMENT.** `n=16, k=8, p=65537`, agreement `r`, `δ = 1−r/n`:
>
> | `r` | `δ` | regime | mean list | **`μ_16`, best search** | `μ_16`, C.5 word | random domains |
> |---|---|---|---|---|---|---|
> | **9** | **0.4375** | band | `0.175` | **715** | **35** | **8, 8, 8** |
> | 10 | 0.3750 | band | `1.9×10^{−6}` | **6** | 3 *(m=2 word)* | 1, 2, 2 |
> | 11 | 0.3125 | band | `1.6×10^{−11}` | 1 | 0 | 1, 1, 1 |
>
> **B. IT IS ROBUST AND EXACT.** 25 independent best-improvement runs from corrupted codewords:
> **15 converge to exactly 715**, the rest to 5, 8, 45, 46, 47, 156, 159. And the 715 is
> arithmetically clean:
>
> > **all 715 codewords have agreement *exactly* 9; each is the interpolant of `C(9,8)=9` of the
> > 8-subsets, so they account for `715×9 = 6435 = C(16,8)/2` — exactly half of all 8-subsets.
> > And `715 = C(16,9)/16 = C(n,k+1)/n` exactly.**
>
> **C. IT IS VERIFIED, NOT AN ARTEFACT.** Every one of the 715 was independently re-interpolated
> from its own first `k` values and checked to be a genuine codeword (**0 failures**), checked to
> have agreement `≥ 9` (**0 failures**), and checked pairwise to agree on `≤ k−1 = 7` positions as
> MDS requires (**max 7**). The value is the same at `p = 6529, 65537, 786433`, so it is not
> background (which is `1.75, 0.175, 0.0145` there).
>
> **D. AND IT IS A DOMAIN EFFECT.** `μ_16` gives `715`; three random `16`-subsets give `8`. A factor
> **89**. The C.5/crystal word captures `35` of the `715` — **5%**.

---

## 1. Why this matters for the prize

The corpus's `δ* ≤ 0.4921875` comes from the C.5 ladder: at the binding rung the family is
`C(128,65) = 2^{124.15}` and the attack needs `2^{127}` — short by `2.85` bits, a factor `7.2`.

> **If the true maximum exceeds the C.5 value by a factor `≥ 7.2` at that rung, the attack succeeds
> and `δ*` drops to `0.48828125`.**

At `n=16` the measured excess over C.5 is **20×** at `δ = 1−ρ−1/n` and **2×** at `δ = 1−ρ−2/n`
(6 against 3), the latter being the rung analogous to the prize's binding one. `2 < 7.2`, so nothing
is proved — but the corpus's number rests on the ladder being *tight*, and it demonstrably is not.

**This is the first time in this session that the attack side might move.** Every prior round tried
to *confirm* `δ* ≤ 0.4921875` by showing no coset attack beats it; this one says the coset attacks
are not the best attacks.

## 2. What the structure is — I do not know

Facts about the maximising word `w`:

- 16 distinct values, so no degeneracy;
- agreement `0` with every monomial `x^j`, `j = 8..15` — it is not a C.5 word or a near-miss of one;
- the list is **not** closed under the multiplicative shift `c(x) ↦ c(αx)` (0 of 715), so it is not a
  cyclic orbit;
- the list is *flat*: every element has agreement exactly `9`, none has `10`.

The clean count `C(n,k+1)/n` says the defining condition — `w|_A` extends to degree `< k`, one linear
condition on each `(k+1)`-set `A` — holds for exactly `1/n` of the `C(n,k+1)` sets, rather than the
`1/p` a generic word gives. **A word whose interpolation obstruction takes only `n` values, uniformly,
would do exactly this**, and that is the obvious thing to look for; I have not found it.

The `1/n` does not extend: at `r = k+2` the analogous guess `C(16,10)/16²= 31.3` is wrong (measured
`6`), so `C(n,k+1)/n` is a fact about the first rung, not a law.

## 3. What to do next

1. **Identify `w`.** The count `C(n,k+1)/n` is too clean to be accidental. Finding the closed form
   would turn a search result into a construction, and a construction can be evaluated at `n=256`.
2. **Measure the excess at `δ = 1−ρ−2/n` for larger `n`.** That is the prize's binding rung; `n=16`
   gives `2×` and `n=24` is reachable (`C(24,12) = 2.7×10^6` interpolations). If the excess grows
   with `n`, the `7.2` is in danger.
3. **Re-examine R83/R94 with this in mind.** Their `δ*` bound assumed the coset families were the
   whole story. They are a lower bound on the attack, not an upper bound.

## 4. Fences

§A's numbers are exact for each word tested; the "best search" column is a **lower** bound on
`max_w|Λ|`, so the true excess over C.5 can only be larger. The C.5 column at `r=9,11` uses `m=1`
words maximised over `λ_1` (16 domain values + 25 random), which by R124's construction equals
`max_λ N_r(λ)` — the `r=9` value `35` agrees with the independent DP for that quantity, a
cross-check; the `r=10` entry `3` is R123's `m=2` word, a different construction. §B's `15 of 25`
is one seed; the identity `715 = C(16,9)/16` and `6435 = C(16,8)/2` are exact arithmetic on the
measured list. §C's verification re-derives each codeword independently but from the same `vals`
table, so it rules out bookkeeping errors, not a systematic error in the interpolation tensor — the
`8` obtained on random domains at the identical code path is the control that makes that unlikely.
§1's "if the excess is `≥ 7.2` the attack succeeds" is arithmetic on the corpus's own numbers, **not**
a demonstration that any such excess exists at `n=256`; the measured excess at the analogous rung is
`2`, which is *below* `7.2`. §2 is an admission of ignorance. **Nothing about the prize is proved,
and `δ* ≤ 0.4921875` is not refuted — it is shown to rest on an assumption (ladder tightness) that
is false at `n=16`. The prize is not proved.**
