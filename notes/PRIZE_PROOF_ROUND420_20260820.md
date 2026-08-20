# THE PRIZE — ROUND 420 (analytic/geometric; Johnson and Elias–Bassalygo, seen digitally — they are the archimedean place's complete theorem, and that is both what makes them special and where they stop): **the classical bounds are not weak theorems awaiting a sharper count; they are **complete** — they extract everything the place `∞` contains and are tight at the flat configuration — and the digital framing says exactly why they end where they do: **(i)** Johnson's engine is a Gram/convexity inequality on inner products of indicator vectors, referring to the code through one number (`λ = κ-1`) and to the domain not at all, so it lives entirely at `∞`; **(ii)** the Johnson radius is a **crossing between two places** — the code's algebraic agreement cap `ρn` (a degree bound, char-free) against the archimedean baseline `s^2/n` — and `ρn < s^2/n \iff \text{radius} < 1-\sqrtρ`, so past it the archimedean place is not weak but **silent**; **(iii)** in the campaign's own coordinate the separation is a factor of `n`: Johnson is non-vacuous iff the rung satisfies `a > n(\sqrtρ-ρ)` (`\ge 54` at the prize) while **capacity sits at `a = 2`**; **(iv)** the `\sqrt{}` is a price — a degree-`2` statistic costs exactly one square root, `ρ \mapsto \sqrtρ`, and identities cost nothing, which is 411 quantified; **(v)** geometrically Johnson prices **angles**, and an ultrametric has none — every triangle is isosceles, every point of a ball is its centre, so "these `M` points are pairwise within `r`" bounds nothing: **packing is free and only branching costs**, and the ultrametric replacement for the overlap bound is the Flip Lemma, which yields rigidity rather than packing; **(vi)** Elias–Bassalygo `=` Johnson `∘` volume, and our chain keeps both ingredients but changes the scale — the subtraction lemma for the list step and the **level-1** window space for the count — because **one fold halves the entropy exponent** (`\log_2\binom{256}{130} = 251.6 \to \log_2\binom{128}{65} = 124.15`), the single move a single-scale bound structurally cannot make; **(vii)** the same bound recurs in the arithmetic half — **the weight floor IS Johnson for the ideal lattice** (convexity, sharp at the spectrally flat configuration, saturated past it), so 405-D's flatness dichotomy and 411's blindness theorem are one phenomenon at two places; and **(viii)** the punchline, which prices the prize exactly: `\log_2\binom{n/2}{n/4} = n/2 - \tfrac12\log_2(πn/4)`, so at `n = 256` the census is `128 - 3.85 = 124.15` against an allowance of `127` — **the entire safety margin of the prize is the Stirling correction of a central binomial coefficient, less the one bit by which `|𝔽|` falls short of `2^{256}`** — and the cliff `n ≈ 262` is the same equation solved for `n`** — **(420-A the place)**; **(420-B the crossing)**; **(420-C the rung separation)**; **(420-D the price of a square root)**; **(420-E no angles in a tree)**; **(420-F EB versus the fold)**; **(420-G the weight floor is Johnson)**; **(420-H the margin is Stirling)**

**2026-08-20.** Analytic/geometric; no experiments. Arithmetic displayed is exact. Companion to
`LANDING_DIGITAL` §§3–5 and to 409-B / 410-A / 411-A/B, which this round explains rather than
extends.

---

## 1. 420-A — both bounds live at exactly one place

The three places divide labour: `𝔮` supplies structure, `∞` supplies size, `p` asks the question.
Johnson's engine is the convexity/Gram inequality

`\sum_x\binom{m_x}{2}\le\binom M2λ` against `\sum_x m_x \ge Mαn`, giving `M \le \dfrac{α-ρ}{α^2-ρ}`,

an `ℓ_2` statement about inner products of indicator vectors. It refers to the code through one
number (`λ = κ-1`), to the domain not at all, and to the characteristic not at all.
Elias–Bassalygo is Johnson composed with a volume, `|𝒞| \le q^n L/\mathrm{Vol}(r)`.

> ### Johnson and Elias–Bassalygo are the sharpest statements obtainable from `∞` alone. That is what makes them special, and it is also their ceiling.

## 2. 420-B — the Johnson radius is a crossing between two places

| quantity | value | place |
|---|---|---|
| the **code's** agreement cap | `ρn` | algebraic — a degree bound, char-free |
| the **random baseline** | `s^2/n` | archimedean — a second moment |

`ρn < s^2/n \iff ρ < α^2 \iff \text{radius} < 1-\sqrtρ`.

> ### The Johnson radius is not a phenomenon; it is where an algebraic constraint stops beating an archimedean prediction. Below it the code forces *sub-random* overlaps and convexity converts the surplus into a list bound. Above it the surplus is negative and **the second moment forbids nothing**.

Capacity is above it. So at capacity `∞` is not weak — it is **exhausted**, and only `𝔮` remains.

## 3. 420-C — in rung coordinates the separation is a factor of `n`

Johnson is non-vacuous iff `s > \sqrt{κn}`, i.e. iff the rung `a = s-κ` satisfies

> `a > n\bigl(\sqrtρ - ρ\bigr)` — `0.207n,\ 0.25n,\ 0.229n,\ 0.188n` at rates `1/2, 1/4, 1/8, 1/16`.

At the prize that is `a \ge 54`. **Capacity sits at `a = 2`.**

> ### Johnson is a theorem at rung `Θ(n)`; capacity is the smallest rung that can work at all. The two are separated by `\sim n/10` in the single parameter the digital framing runs on — the same integer that is the codimension of `V_S`, the spectral-gap length, the count of free cells, and half the quadric's rank.

## 4. 420-D — the square root is a price

The second moment is a degree-`2` statistic, so its crossing condition is quadratic, `α^2 > ρ`.
That is the entire content of the `\sqrt{}`.

> ### A moment method of degree `2` costs exactly one square root, `ρ \mapsto \sqrtρ`. Identities cost nothing. Capacity `1-ρ` is the no-loss radius; Johnson `1-\sqrtρ` is what you pay for replacing an identity by a variance.

This is 411's "at capacity only identities work", priced.

## 5. 420-E — Johnson prices angles; an ultrametric has none

Johnson's inequality is the Euclidean packing fact that unit vectors with bounded pairwise inner
products are few. Its ultrametric analogue is **false**:

> In an ultrametric space every triangle is isosceles, balls are nested or disjoint, and every
> point of a ball is its centre. So *"these `M` points are pairwise within `r`" imposes no bound on
> `M` at all* — they may fill a ball.

> ### There is no ultrametric Johnson bound. **Packing is free; only branching costs.** What replaces "how many points can be pairwise close" is "how often does the tree split" — an entropy, not an angle.

Hence the substitution, precisely:

> ### Johnson does geometry on the **words** (Euclidean, and at capacity featureless). This program does geometry on the **addresses** and the **values** (a tree, never featureless). The ultrametric replacement for "two agreement sets cannot overlap too much" is the **Flip Lemma** — "two configurations with the same cell-set cannot differ `𝔮`-adically by too little" — which yields **rigidity**, not packing. That is why the template is *subtract and rigidify* rather than *count and pack*.

## 6. 420-F — Elias–Bassalygo versus the fold

EB `=` (Johnson's list bound) `∘` (a volume). The chain keeps both ingredients and changes the
scale of the second:

| step | Elias–Bassalygo | this program |
|---|---|---|
| list step | Johnson (archimedean) | subtraction lemma (exact, `𝔮`-free) |
| counting step | volume of a Hamming ball at level `0` | the **level-1 window space** |

And the level is the whole point, because the fold is a change of measure:

> ### `\log_2\binom{n}{s} = 251.6 \;\longrightarrow\; \log_2\binom{n/2}{s/2} = 124.15` — **one fold halves the entropy exponent.**

That is the square-root law the campaign kept meeting (`R_h = R_{h/2}^2 + \mathrm{Cross}`), and it
is the move a single-scale bound structurally cannot make: EB is single-scale because Johnson is,
and Johnson is because the archimedean place has no tower. The pigeonhole is vacuous by `124` bits
at level `0` and wins by `2.85` bits at level `1`.

> ### The program's whole counting strategy in one line: **refuse the archimedean bound, fold once, then count.**

## 7. 420-G — the same bound, in the arithmetic half

| | Johnson | weight floor (404-D) |
|---|---|---|
| space | Hamming / `ℓ_2` | canonical embedding |
| tool | convexity (Cauchy–Schwarz) | convexity (AM–GM) |
| statement | `M \le (α-ρ)/(α^2-ρ)` | `λ_1(I) \ge \sqrt d\,N(I)^{1/d}`, i.e. `w \ge p^{2/d}` |
| equality case | equidistributed / design configuration | **spectrally flat** (perfect sequence) |
| verdict past it | blind at capacity | saturated at factor `2`; the `128`-bit deficit is structural |

> ### **The weight floor *is* Johnson, for the ideal lattice.** Both are `∞`'s best theorem, both are sharp exactly at the maximally flat configuration, and both go blind for the same reason — which is why 405-D's flatness dichotomy and 411's blindness theorem are one phenomenon seen at two places.

## 8. 420-H — the margin is a Stirling correction

Put the places back together and the prize's number falls out of the identity

> ### `\log_2\binom{n/2}{n/4} \;=\; \dfrac n2 \;-\; \dfrac12\log_2\!\Bigl(\dfrac{πn}{4}\Bigr).`

At `n = 256`: `128 - 3.85 = 124.15`, against an allowance `\log_2(ε^\ast|𝔽|) = 127`. So

> ### `\text{margin} = \underbrace{3.85}_{\text{Stirling}} - \underbrace{1}_{|𝔽|\approx 2^{255},\ \text{not }2^{256}} = 2.85\ \text{bits}.`

The raw level-1 entropy is `n/2 = 128`, which **exceeds** the allowance. The entire safety margin
of the prize is the `-\tfrac12\log_2(πn/4)` correction of the central binomial coefficient, less
the bit by which the field falls short of `2^{256}`. And the crystal cliff is the same equation
solved for `n`: `\tfrac n2 - \tfrac12\log_2(πn/4) = 127 \Rightarrow n ≈ 262`.

> ### The object being measured is produced entirely by `𝔮` (the fold, the window space); the number measuring it is produced entirely by `∞` (Stirling); the target is set by `p`. **Three places, three jobs, one number.**

## 9. Status

```
420-A  Johnson and EB are complete theorems of the archimedean place alone.
420-B  The Johnson radius is a CROSSING: code's cap rho*n vs baseline s^2/n.  Past it the
       second moment is silent, not weak.
420-C  In rung coordinates: Johnson needs a > n(sqrt(rho) - rho) (>= 54 at the prize);
       capacity is a = 2.  Separated by ~n/10 in the framing's own parameter.
420-D  The sqrt is the price of a degree-2 statistic.  Identities cost nothing.
420-E  No ultrametric Johnson exists: packing is free, only branching costs.  The Flip
       Lemma is the replacement, and it gives RIGIDITY, not packing.
420-F  EB = Johnson o volume, single-scale.  One fold halves the entropy exponent
       (251.6 -> 124.15): refuse the archimedean bound, fold once, then count.
420-G  The weight floor IS Johnson for the ideal lattice; flatness = the equality case.
420-H  The prize's margin IS the Stirling correction of a central binomial coefficient,
       less one bit; the cliff n ~ 262 is the same equation solved for n.
```

## Fences

This round explains and prices existing theorems; it proves no new bound. 420-B/D restate
410-A/411-A/B; 420-C's inequality is exact arithmetic; 420-E's ultrametric facts are standard and
the "no ultrametric Johnson" claim is about the packing inequality specifically, not a
non-existence theorem for every conceivable ultrametric argument. 420-G is an identification of
two convexity bounds, not a formal reduction between them. 420-H's Stirling figure is the standard
asymptotic and is exact to the displayed precision at `n = 256`; the allowance `2^{127}` assumes
`p \approx 2^{255}` and moves one bit either way across the admissible window. No experiments run.

**The prize is not proved.** But the classical bounds are now placed rather than merely bypassed:
they are complete at `∞`, they end exactly where the archimedean surplus does, and the program is
what remains when that place is exhausted — a tree, in which packing is free, only branching
costs, and the only inference available is that a minimum was attained twice.
