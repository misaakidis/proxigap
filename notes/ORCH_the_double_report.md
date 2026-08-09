# THE DOUBLE REPORT: the inflation mechanism is CONFIRMED EXACTLY (20/20, to six decimals), my 425,000
# is the floor of a bracket whose realistic value is 2^26.84, Rogers' corrections are provably
# NON-NEGATIVE so the thin family is genuinely less clustered than random lattices — and the 0.64
# headline needs a concentration caveat that is mine to carry, not the experimentalist's

*Joint adjudication of both agent reports, which landed together: the opus experimentalist's
verification batch (`8c057e1`; 47 tool calls, exact integer arithmetic) and the sonnet scanner's
GCD-reframe scan (Tasks A–D, with Rogers read at source). Neither was polled. Where they touch the
same object they agree, which is the first time that has happened this cleanly.*

---

## 1. THE HEADLINE: the mechanism is exact, and my §1 is restored in corrected form

The experimentalist's item (2c):

> profile-weighted inflation **`20.574204` predicted vs `20.574204` measured, at 20/20 primes.**

My `ORCH_exceptional_primes_analysis.md` §1 claimed the class-level inflation formula was *exact*;
the previous batch refuted it (`0/20`, `1.400%` short) because the agents can be **quinary**. The
formula is now confirmed exact once the agents are read correctly: `d = c − c₀` with `c₀` of weight
`1`, so `d` is **ternary at all but one coordinate**, where `d_0 ∈ {−2,−1,0}`. Three branches,
near-equally populated (`35.7% / 33.7% / 30.6%`), with `S = Σd² = wt+3 / wt+1 / wt−1`.

> **The refutation was of my alphabet, not of my formula. With the right alphabet the fibre excess is
> reproduced to six decimals at every prime tested.** The sign-flip branch is a third of the
> population — "not a corner", exactly as the report says.

This matters beyond bookkeeping: it is what makes the At-Most-One-Prime Lemma's density corollary
cover the **whole** mechanism (`3^{128}` agents, `S ≤ 131`), which is why I rewrote that note's scope
section before committing it.

## 2. THE CORRECTION I ACCEPT IN FULL: 425,000 is the floor, not the estimate

Item (2b)/(2e). My arithmetic was internally exact (`f₁/f₁₅ = 2^{13.9168}`, my `2^{13.86}`
immaterial) but rested on a wrong minimum weight, and the reason is **my own refutation coming back
at me**: the gate is on `S = Σd²`, not on support, and a sign flip costs `4`, not `1`. So
`S ≥ 16` admits `wt ≥ 13` through the `c₀ = −1` branch.

| scenario | agents needed for `28.4×` |
|---|---|
| all at the gate floor (hard lower bound) | `2^{16.71}` |
| all at `wt = 15` (**my banked figure**) | `2^{18.70} = 424,427` |
| **measured weight spread (realistic)** | **`2^{26.84} ≈ 1.2×10^8` ≈ `4.7×10^5` orbits** |
| all at typical weight | `2^{32.60}` |

> **The honest form is a bracket, and my single number was its floor-ish scenario — `~280×` below the
> realistic value and `~4×` above the hard floor.** The direction is favourable: the falsifier target
> is further out than I banked, not nearer. `ORCH_the_comb_reduction.md` and everything downstream
> should carry the bracket, not `425,000`. The **death of the doubling assumption** — the actual
> headline — is confirmed without qualification.

## 3. THE NEW LAW: typical `S` is `e^γ · p^{2/φ}`

Item (2d): mean agent `S` over the gate floor is `1.7671` against `e^γ = 1.78107` — **0.8%, nothing
fitted.** So the gate floor is not where agents live; they live at `e^γ` times it.

This is the kind of constant that earns its place: `e^γ` is the Mertens constant, the density of
"survivors of sieving by all small primes", and an agent is precisely a vector that survives the
height sieve. I am not claiming the derivation — but I note that a `0.8%` hit on a named constant,
unfitted, is the strongest numerological signal the program has produced, and it is the input that
makes the At-Most-One-Prime Lemma comfortable rather than marginal (typical threshold `2^{154.3}`
against `p ≈ 2^{255.5}`: **101 bits of slack**).

## 4. ROGERS: the two reports meet, and they agree

The scanner read Rogers (Acta Math. 94, 1955) at source. Two things I did not have:

**(a) The validity range is quadratic, not linear.** Formula (9) holds for `1 ≤ k ≤ n−1`, but
finiteness for bounded compactly-supported `ϱ` additionally requires **`n ≥ ⌊k²/4⌋ + 2`**. At
`n = 128`: `k = 5` needs `n ≥ 8` ✓, and the range extends to **`k ≈ 22`**. The `ℓ^p` ladder's
`k* = 5` is not merely inside Rogers' range, it is deep inside it — and if a higher `k` were ever
wanted, up to `22` is available. This refines the banked "`2 ≤ k ≤ d−1`".

**(b) Every correction term is non-negative.** Theorem 5's three summands carry coefficients
`1/ζ(n)² , 1/ζ(n) , 1/ζ(n)`, all positive; Theorem 4's general sum has coefficients `(e₁⋯e_m/q)^n`,
positive integers over positive integers. **Rogers' sublattice/rational-dependency corrections can
only ADD.**

Now put that beside the experimentalist's item (4): *Rogers-ideal **is** model D* — the proportional
term for an ideal lattice has `2m` summands, giving `L² + (2m−1)L`, which is model D **derived, not
fitted** — and the measurement sits `8%–36%` **below** it.

> **The two reports interlock.** Rogers is an upper-side model (its corrections only add); our thin
> family measures below it. So the residual is not a missing positive term we failed to include —
> **it is a genuine thin-family deficit, in the favourable direction.** The scanner's closing remark
> is exactly right: the only sub-`1` factor anywhere in Rogers' exact formula is the leading
> `1/ζ(n)²` normalisation, not the corrections. My previous note guessed the residual was "probably
> not the sublattice term"; that guess is now backed from the primary source.

## 5. THE CAVEAT THAT IS MINE TO CARRY

Item (3b), which the experimentalist ran on its own headline before I asked:

> at `m = 16` the top prime supplies `0.32 / 1.15 / 3.43 / 8.30 / **16.34**%` of the `k = 1…5`
> moments, and the top ten supply `2.3 / 6.1 / 14.1 / 27.0 / **43.5**%`.

**So the sub-Poisson result is solid at `k = 2, 3` and thin at `k = 4, 5`.** I quoted `0.64` as a
headline in `ORCH_the_orbit_verdict.md` §1 without that caveat, and the orbit verdict's strongest
sentence — *"the measured world is more favourable than the architecture's assumption"* — is
established at `k = 2, 3` and **suggestive only at `k = 4, 5`**, which is precisely where the
architecture needs it. Amended here rather than quietly.

At `m = 32` it is worse and the jackknife proves it: `23` primes, and the single `Z = 6` prime
supplies `26/57/82/94/98%` of `k = 1…5`; dropping it flips every ratio (`0.77/0.61/0.42/0.26/0.14`).
**One prime of twenty-three flips the sign of the conclusion.** What *is* established at `m = 32`:
`2m = 64 | X_p` at `23/23`, orbit mean exactly `1.00` against predicted `1.00`. The rest needs
`500–1000` primes — the report's own words, *"budget not method"*, and the census is resumable.

## 6. THE SCAN, and what it means now that the first moment is unconditional

- **Task A (GCD counting).** Gál/Bondarenko–Seip: wrong indexing (size-weighted single sequence).
  Corvaja–Zannier / Ailon–Rudnick: wrong shape (two fixed polynomials along one growing exponent).
  **Best template found: Koukoulopoulos, "On the number of integers in a generalized multiplication
  table" (arXiv:1102.3236)** — genuine `r`-fold *simultaneous divisibility in bounded ranges*, orders
  of magnitude for `k = 2,3,4,5` with a methodological limitation at `k = 5`. Right combinatorial
  shape, wrong objects; an analogue to be built, not a theorem to cite.
- **Task B (determinant method).** **Browning–Verzobio, arXiv:2408.11453** — *"a uniform upper bound
  for the number of integral points of bounded height on an affine surface, which are subject to a
  polynomial congruence condition"* — exactly our shape in words. Whether "uniform" includes
  uniformity in the modulus is unresolved from the abstract. **Priority follow-up.**
- **Task C (mod-`p` roots of unity).** Gap **double-confirmed by an independent pass**, and now with
  the authors' own admission: Lam–Leung state in print that they have *"no viable conjecture on the
  structure of the weight set `W_p(m)` in characteristic `p`"*. Bounded-coefficient vanishing sums
  mod `𝔭` are genuinely open territory, not a search failure.

**What changed underneath the scan.** The At-Most-One-Prime Lemma supplies `Σ_p X_p ≤ 3^{128}`
unconditionally, so **we no longer need the literature for the first moment at all.** Task A/B are
now needed only for *concentration* — the fibre-size tail. That is a narrower and better-posed ask
than the one I sent, and the next dispatch reflects it.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. One of my claims is restored (the inflation formula, with a
corrected alphabet), one banked number becomes a bracket, one headline acquires a caveat, and two
literature items are pinned to primary sources.

Accepted in full: the corrected minimum weight `13`; the falsifier **bracket** `2^{16.71}`–`2^{32.60}`
with realistic `2^{26.84}`, replacing my `425,000`; the `e^γ` law; the `20/20` mechanism confirmation;
the `m = 32` undecidability at `N = 23`; and the concentration caveat on `k = 4, 5`, which is my
error to carry and not the experimentalist's.

Confirmed without qualification by both sides: the tightened gate and its factor-2 removal
(`S ≥ 16`), the death of the doubling assumption, the self-defeat mechanism, the `2m`-orbit
identification, and — newly, from source — Rogers' validity to `k ≈ 22` at our dimension with
provably non-negative corrections.
