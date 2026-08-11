# THE CORPUS ANSWERS: mining the older track's 833 claims against our four open problems returns
# one structural finding that reorganizes the perimeter, three closures, two silences, and one
# stepping stone. **The finding: our open problem (A), the accident orbit count `ω_m`, and our open
# problem (D), the non-aligned sector beyond Johnson, have the SAME analytic core — thin-subgroup
# equidistribution — and the older track arrived at that same open inequality independently, on a
# different object.** Two of our four residuals are one problem in two costumes. **[S]**
#
# Concretely: our `ω_m` sum `(1/p)Σ_t ∏_j (1 + 2cos(2πtω^j/p))` is Katz Mellin-equidistribution
# *restricted to a thin subgroup*; the full-group statement is a theorem (Katz, *Convolution and
# Equidistribution*), the thin-subgroup statement is unproved. `JOHNSON.V.REGIME` independently
# identifies the entire above-Johnson window as a large-monodromy / thin-subgroup-equidistribution
# question. **One inequality, reached from two directions, by two tracks that share no objects.**
# That raises my estimate that it is the genuine crux and lowers my estimate that a reformulation
# dodges it.

*Adjudication of the curator's read-only mining pass over the pre-existing corpus.
**[S]** scanner-sourced, **[P]** proved, **[M]** checked this round. The fence the brief imposed —
that a technique's death on their object does not automatically transfer to ours — was applied by
the agent per row and is preserved here, with one mechanism correction of my own.*

---

## 1. THE STRUCTURAL FINDING

| our open item | corpus row | what it says |
|---|---|---|
| **(A) `ω_m`** | `V.MELLIN` | the product-over-a-subgroup-orbit sum **is** Mellin equidistribution for the Artin–Schreier sheaf on `G_m`, restricted to a thin subgroup; full-group is Katz's theorem, thin-subgroup is open |
| **(D) non-aligned sector** | `JOHNSON.V.REGIME` | the above-Johnson window is a large-monodromy / thin-subgroup-equidistribution question |

**So (A) and (D) are the same analytic problem.** Our own `ORCH_the_line_dichotomy.md` already observed
that (C) has "the same shape as the list side's residual — a family-wise count against pointwise
structure"; this sharpens that from a shape to an identification for two of them. The practical
consequence is a re-ranking: **a single thin-subgroup equidistribution result would close two of our
four residuals, not one.** That changes its expected value considerably, and it should be priced as
one target rather than two.

Second, weaker item, recorded as empirical and not extrapolated: `V.K34.PASS` measured their thin
family sitting near Weil strength (`p^{k−1+1/2}`) at `k = 3, 4` — evidence that thin-subgroup sums
often behave near-optimally in practice, absent proof. **[S]** Suggestive only.

## 2. CLOSURES — routes I will not attempt, with the transfer question answered per row

**Geometry of numbers / successive minima / Minkowski — CLOSED, and I am correcting the mechanism.**
`NEG.DIFFERENCE.COLLAPSE` (TERMINAL) kills it for them because their successive-minima profile was
**measured flat at `λ_i = 1`**, collapsing the bound to the trivial `3^n`. The agent graded this
generic. **I agree with the verdict and not with the reason.** Our profile is *not* flat at 1: our
own Theorem 11 bounds **every** nonzero lattice vector, giving `λ₁ ≥ p^{2/u} = 2.217`. The route
still dies, by a different mechanism — the box is too big relative to `λ₁`:

| quantity **[M]** | value |
|---|---|
| `(1 + 2R/λ₁)^d` with `R = √126`, `λ₁ ≥ 2.217`, `d = 128` | `2^{444.9}` |
| trivial bound `3^d` | `2^{202.9}` |
| minima profile needed for a `2^{128}` bound | `λ_i ≳ 22.4` typical |
| gap | **factor ~10 in the profile** |

So the honest statement is: **geometry of numbers fails for us because Theorem 11's floor is a factor
~10 short of what the counting bound needs, not because our minima are degenerate.** That matters —
it names exactly what a revival would have to supply (lower bounds on the *higher* minima `λ_i`, not
just `λ₁`), where their row leaves no opening at all.

**Truncated circle method — CLOSED, generic.** `SAMPLING.CIRCLE.METHOD` (REFUTED): any `O(1)`-arc
truncation is bounded by (arcs)×(annealed). Transfers. Do not truncate; full equidistribution is
required — which is §1's statement again.

**Delsarte / Cohn–Elkies LP — CLOSED for them, NOT transferred.** `NEG.DELSARTE` died because the LP
is provably *tight* on their sixth-moment object. That is a property of `R_3`, not of RS
list-decoding polynomials. **Does not transfer**; and the curator notes Delsarte was never tried
against RS list size in that corpus, so it is untried rather than closed for us.

**Per-coordinate property audit — UNCLEAR, not transferred.** `NEG.PROPERTY.AUDIT` (TERMINAL) kills a
whole class (Gauss sums, Stickelberger, MacWilliams, Krawtchouk, covering radius, deep holes,
higher-order MDS, Burgess–Pólya) on a bit-budget argument: `1.3e−4` bits per coordinate available, so
no per-coordinate family suffices. **That budget is theirs.** The argument *form* might transfer if
our needed saving is similarly sub-one-bit-per-coordinate, and I have not computed that ratio.
Recorded as unclear-leaning-specific, per the fence, rather than claimed either way.

**Littlewood–Offord — expired in part, and structurally relevant.** `NEG.LO` is REFUTED but its first
reason has *expired* (a 2026 small-`ℓ`, `𝔽_p`-native anticoncentration theory postdates the closure).
What matters to us is the structural note the corpus attaches: anticoncentration **does not eliminate
the sum, it moves it** from the target side to the dual side, landing on
`(1/p)Σ_t ∏_j|cos(πtv_j/p)|` — **the same shape as our `ω_m` sum**, with `t = 0` the annealed term
and everything else requiring subgroup equidistribution. So this is a third independent arrival at
§1's inequality, and a warning: an anticoncentration route to `ω_m` would relocate the difficulty,
not remove it.

## 3. SILENCES — two of our lanes are genuinely fresh

**(B) maximality** — every probe returned zero: Hankel rank, linear complexity, Berlekamp–Massey,
Padé, vanishing sums of roots of unity, Lam–Leung, cyclotomic rigidity, Prony, super-resolution. The
corpus has no opinion, so there is nothing to mistransfer and nothing to avoid. **[S]**

**(C) the MCA line count** — zero hits on correlated agreement, `ε_mca`, line decoding, proximity gap,
and on the prize paper itself. The older corpus never engages that challenge at all. Our line
dichotomy is novel relative to it.

Combined with §1, this sharpens the ranking from `ORCH`'s last brainstorm: **(B) is both the most
tractable and the only one with no prior art to inherit — it stays first.**

## 4. A STEPPING STONE FOR (D) THAT I HAD NOT PRICED

`JOHNSON.MILESTONE` (OPEN) names a calibrated intermediate target: **any unconditional
`Λ_max ≤ poly(n)` at a single `γ` strictly below the Johnson threshold `√ρ − ρ = 0.2071` at `ρ = 1/2`,
with monotonicity then propagating to every larger `γ`.** `CAP.WINDOW` records the open window as
`γ ∈ (0.032, 0.207)` and states plainly that **no unconditional past-Johnson result exists for any
specific RS evaluation set.**

Two things follow. First, our (D) is open corpus-wide and not merely in this thread — independent
confirmation that we localized a real wall rather than missed a known result. Second, (D) is **graded,
not binary**: there is a strictly easier target between Johnson and our `δ* = 0.4961` that would be a
genuine first-of-its-kind result without winning the prize. I had been treating (D) as a cliff. It is
a slope with a marked first ledge, and that ledge is worth knowing about even though reaching it does
not close the challenge.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. What moves is the map: four residuals become **three**
(with (A) ≡ (D) analytically), one route is closed with its mechanism corrected, one class is
explicitly *not* transferred, two lanes are confirmed fresh, and (D) acquires an intermediate target.

**Owned:** the mechanism correction on the minima row (their kill is flat minima; ours is a
factor-10 shortfall in Theorem 11's floor against the box radius — same verdict, different reason,
and only ours leaves an opening); the re-pricing of thin-subgroup equidistribution as a two-residual
target.

**Not claimed:** that thin-subgroup equidistribution is achievable; that the per-coordinate budget
argument transfers; that `V.K34.PASS`'s near-Weil measurement predicts anything at our scale; any
bound whatsoever.

**Method note, worth keeping:** the agent was instructed to grade every closure as generic or
object-specific and to say "unclear" when it could not tell. It used all three grades, including
"unclear" twice and an explicit refusal to transfer `NEG.DELSARTE`. That discipline is what made the
one mechanism error findable — a report that had simply said "closed" would have hidden it.
