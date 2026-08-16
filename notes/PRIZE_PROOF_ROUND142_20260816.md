# THE PRIZE — ROUND 142: the two Grand Challenges have different answers — the list challenge sits one rung above MCA, and the reason is the one-shot fiber bonus

**2026-08-16.** Reading the official statement of both challenges side by side exposed a question
the corpus had never cleanly separated: does the MCA attack at `t = 2` *list-realise*? It does
not, and the consequence is a one-rung split between the challenges.

> **A. THE CLAIM.** `δ*_mca = 125/256` but `δ*_list(m=1) = 126/256` (both conditional as in
> `THE_ANSWERS.md`). The MCA attack at `t = 2` (`2^{251.66}` size-129 sets sharing a syndrome)
> does not convert into a list: a *list* element at agreement 130 against a word with top
> coefficients `(1, −λ, ν)` needs its set to satisfy **two** pinned symmetric conditions
> (`e₁ = λ` from the `x^{129}` match and `e₂ = ν` from the `x^{128}` match — the interpolant
> `w − ∏_{s∈S}(x−s)` must drop to degree `< 128`). So the `t = 2` list family is a **two-pinned
> class at `s = 130`** — the exact object of the two-level Theorem A/B (R140/141) — and under RSD
> it is `≈ 2^{61}`, not `2^{251.66}`.
>
> **B. MEASURED, BOTH DIRECTIONS.** At `n = 16`:
> - `p = 1153` (generic): **every** tested word — C.5 with matched `(λ, ν)` over hundreds of
>   pairs, R125 words, monomials — has an **empty** list at agreement `≥ 10`.
> - `p = 17`: best is **32** against background `C(16,10)/p² = 27.7` (and `p = 97`: 5 against
>   0.85). **R122's "35 = C(7,4)" is identified as the small-`p` background**, not a structured
>   family: the two-pinned thinning `C(n, s)/p²` is the whole story at generic primes.
>
> **C. WHY ONE RUNG EXACTLY.** The only known mechanism that wins a symmetric-function condition
> for free is R125's `μ_n`-fiber bonus (`e_b(B)` takes only `n` values), and it is **one-shot**
> (R125/R131). MCA needs no realisation, the list needs one word to realise everything — one free
> condition of difference = one rung.

---

## 1. What was written

`THE_ANSWERS.md` — the programme's formal answers to both Grand Challenges in the challenges' own
terms, with per-side status tags ([PROVED]/[RSD]/[OPEN]), the one-rung split and its mechanism,
the `m ≥ 2` conjecture with the fold-embedding evidence, and the one-table summary. It joins
`THE_REDUCTION.md` as a top-level document.

## 2. Consequences inside the programme

1. **The list challenge's safety margin at its rung is ~66 bits, not 2.85** — the tightness that
   defines the MCA challenge does not afflict the list challenge; all the knife-edge phenomena
   (the 2.85-bit deficit, the availability law) belong to MCA.
2. The `t = 2` list-safety statement inherits Theorem 141-A's machinery directly (two-pinned
   classes at `s = 130` instead of `s = 131` — same proof, even parity, `u = 0` allowed, crystal
   `≈ C(64,32)`-scale).
3. R122's constants table should carry the correction of §B: the C.7 `m = 1` constants at small
   `n` are background-dominated at small `p`; the corpus's use of them (reproducing C.7's paper
   values) is unaffected, but they are not evidence of a structured `t = 2` list family.

## 3. Fences

§A's degree computation is two lines and exact; the identification of the `t=2` list family with
two-pinned classes assumes the word's spectrum above `x^{130}` is zero — a word with *higher*
nonzero coefficients pins *more* conditions, only shrinking the family, so the bound direction is
safe; a word of degree exactly 129 pins one condition but then agreement 130 forces 130 zeros of
a degree-129 polynomial — impossible — so degree-130-with-two-pins is the extremal shape. §B
tested ~60 words at `p = 1153` and 289 `(λ,ν)` pairs at `p = 17, 97`; not all words, and `n = 16`
carries the usual smallness caveats — but the *mechanism* (§A) is proved, and the measurements
match its predictions in both regimes. The `m ≥ 2` section of `THE_ANSWERS.md` is explicitly
conjectural. The split claim is conditional exactly where `THE_ANSWERS.md` says. **The prize —
either challenge — is not proved.**
