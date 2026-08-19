# THE PRIZE — ROUND 386 (analytic; a theorem): **T4 for the dyadic pencil holds at every admissible prime outside an explicit exceptional set of at most `2^{182.5}` primes (relative density `≤ 2^{-58}`)** — with two corrections that made it provable: the census over sporadic cores is *multiplicative* (each core spawns a shifted ternary copy), so the true demand is `N_0(p) ≤ 2^{26.4}`, not `2^{126}`; and the `L^1` identity is unconditionally `\;‖T_{1/2}‖_1 = p\,(1 + Ξ_p)\;` — "`= p` exact" *is* cleanliness — so `Ξ_p` is a genuine per-prime observable whose per-size first moments, combined with one-vector-one-prime, deliver the theorem — **(386-A, the identity, unconditional)** expanding the positive product termwise, `\;\sum_{r ∈ 𝔽_p} \prod_{j<128}\bigl(1{+}\cos(2π r γ^j/p)\bigr) = p\bigl(1 + Ξ_p\bigr)`, `\;Ξ_p = \sum_{w ≥ 1} N_w\,2^{-w}`, `N_w` = the number of half-window ternary vectors of weight `w` in `𝔭` — the arithmetic arm *is* one `L^1` norm, measured against its clean value `p`; **(386-B, one vector, one prime)** `|N(D_ε)| ≤ w^{64} ≤ 128^{64} = 2^{448} < 2^{508} ≤ p\,p'`: each nonzero half-window ternary vector lies in `𝔭` for **at most one** admissible prime (288-A, re-used); **(386-C, the census composition, corrected and proved)** for the dyadic pencil at rung `2`, `\;\#\text{bad }γ \;\le\; (1 + N_0(p))\cdot\tfrac{3^{64}+1}{2}\;` with `N_0(p) = \sum_{f} N_f(p)` the sporadic-core count — so T4-dyadic at `p` follows from `\;N_0(p) ≤ 2^{26.4}\;` (census `≤ 2^{126.84} < 2^{127}`); **(386-D, the theorem)** allocating per-size budgets `B_f ∝ \binom{128}{f}2^f` with `\sum_f B_f = 2^{26.4}` and applying the per-size first moment `\sum_p N_f(p) ≤ \binom{128}{f}2^f` (by 386-B): the primes with `N_f > B_f` for some `f` number at most `\;63\cdot 3^{128}/2^{26.4} = 2^{182.5}\;` — **for every other admissible prime (all but density `≤ 2^{-58}` of the `≈ 2^{241}` admissible primes), T4 holds for the dyadic pencil**; **(386-E)** the named-prime residue is now the lightest it has ever been: not emptiness, not `Ξ ≤ 0.918`, but `\;N_f(p) ≤ B_f\;` — an explicit dirt allowance of up to `≈ 2^{19}` ternary vectors per shell

**2026-08-19.** Analytic; constants verified numerically. Corrections to 385 noted there.
Sources: 288-A (the norm window), 385 (corrected), 383-B/C, the ladder; PNT in progressions
for the density remark only.

---

## 1. 386-A — the unconditional identity

Expand the nonnegative product over the half-window orbit (`1 + \cos θ = 1 + \tfrac12 e^{iθ} +
\tfrac12 e^{-iθ}`), sum over `r ∈ 𝔽_p`, and collect by the ternary coefficient vector:

> `\;\sum_{r}\ \prod_{j<128}\bigl(1 + \cos(2π r γ^j/p)\bigr)\;=\;p\Bigl(1 + \sum_{0 ≠ ε\ \text{ternary}} 2^{-w(ε)}\,\bigl[\,𝔭 \mid D_ε\,\bigr]\Bigr)\;=\;p\,(1 + Ξ_p).`

Unconditional, every admissible prime. The clean case `Ξ_p = 0` is where the ledger's
"`‖T‖_1 = p` exact" lives; in general `Ξ_p` is the per-prime **dirt observable** — the
even-half 287-B sum — and everything below treats it as such.

## 2. 386-B — one vector, one prime [288-A, re-used]

For `0 ≠ ε ∈ \{0,\pm1\}^{128}`: `D_ε ≠ 0` (basis), and Parseval + AM–GM give
`|N(D_ε)| ≤ w(ε)^{64} ≤ 2^{448}`. Two admissible primes dividing `D_ε` would force
`p p' ≤ |N(D_ε)|`, but `p p' ≥ 2^{508}`. So each vector dirties at most one admissible prime,
and `\;\sum_{p\ \text{admissible}} N_f(p) \;\le\; \binom{128}{f}\,2^f\;` for every `f`.

## 3. 386-C — the census composition [proved; corrects 385-B]

At the named prime, the rung-`2` dyadic family is: pair-free cores `F` with `ΣF ≡ 0 \pmod 𝔭`
(`F = ∅` the scheduled stratum; `N_0(p)` sporadic ones by 383-B's injectivity), each completed
by `(130-|F|)/2` free pairs. The certificate is `-\tfrac12 p_2(S) = -\tfrac12\bigl(2\sum
\tilde B + p_2(F)\bigr)`: per core, the completions sweep at most `\tfrac{3^{64}+1}{2} =
2^{100.44}` values (the ternary count on the quotient — fewer for larger cores); the sporadic
copies are *shifts* and may not overlap the scheduled copy, so multiplicatively:

> `\;\#\text{bad }γ\ \le\ \bigl(1 + N_0(p)\bigr)\cdot 2^{100.44},\qquad\text{and}\qquad
>  N_0(p) ≤ 2^{26.4}\ \Longrightarrow\ \#\text{bad }γ ≤ 2^{126.84} < 2^{127}.`

*(385-B's "`N_0 ≤ 2^{126}`" forgot the copies; corrected in place there.)*

## 4. 386-D — the theorem

> **Theorem.** Let `B_f = 2^{26.4}\cdot\binom{128}{f}2^f\big/3^{128}` (so `\sum_f B_f =
> 2^{26.4}`). The set of admissible primes for which `N_f(p) > B_f` for some `f` has size at
> most
> `\;\sum_{f\ \mathrm{even}} \binom{128}{f}2^f\big/B_f \;=\; 63\cdot 3^{128}\,2^{-26.4}
>  \;=\; 2^{182.5}.`
> For **every** admissible prime outside this set, `N_0(p) = \sum_f N_f(p) ≤ 2^{26.4}`, hence
> by 386-C the dyadic pencil satisfies T4's bound at that prime:
> `\;\#\text{bad }γ ≤ 2^{126.84} < 2^{127} = ε^\ast|𝔽|.`
>
> *Proof.* Markov per size from 386-B's first moment; sum the exceptional counts; compose with
> 386-C. ∎

By PNT in progressions the admissible primes number `≈ 2^{241.1}`, so the exceptional set has
relative density `≤ 2^{-58.7}`. The exceptional set is explicit: primes dividing `N(D_ε)` for
some ternary `ε` with `N_{w(ε)}`-budget violation — the campaign's bad-prime set, now with the
census-sufficient thresholds.

## 5. 386-E — where this leaves the ledger

```
proved     T4 for the dyadic pencil at ALL admissible primes outside an explicit set of
           <= 2^182.5 primes (density <= 2^-58).  Composition: ladder (scheduled) +
           injectivity (sporadics = cores) + one-vector-one-prime + per-size Markov.
residue    the NAMED prime: N_f(p) <= B_f -- an explicit dirt allowance (~2^19 vectors per
           shell), the weakest cleanliness demand ever on the ledger (previously: emptiness,
           or the weighted gate <= 0.918).
open       the same program for general forms (the middle pencils, via modified words and
           their transversal ledgers); T3's fibre form; T5; the kernel certificate.
```

## Fences

386-C's multiplicativity is an upper bound (sporadic copies counted disjoint; overlaps only
help, and larger cores have strictly smaller copies — the stated margin `0.16` bits is
therefore conservative). 386-D is unconditional as a count of exceptional primes; only the
*density* remark uses PNT in progressions. The theorem is per-pencil: it closes the dyadic
pencil's T4 at almost every prime, not T4 itself (general lines route through the modified-word
program, where the analogous composition needs each form's transversal ledger). The named
prime remains a per-instance statement, as it must — but its demand is now a bounded dirt
allowance rather than emptiness, checkable in principle by the certified-computation route
(301-A) at thresholds `2^{19}`-per-shell instead of zero. No experiments run.

**The prize is not proved.** But for the first time a safety statement at the answer radius is
a *theorem* for almost all admissible fields: the dyadic pencil cannot beat the allowance
except at primes that personally host a budget-violating ternary vector — of which there are
at most `2^{182.5}` in a sea of `2^{241}`.
