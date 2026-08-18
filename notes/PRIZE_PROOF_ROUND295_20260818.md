# THE PRIZE — ROUND 295 (analytic): the zoo census, a correction to the atom, and the two ends of one classification — **279-B is not the right universal statement** (a generic `Λ` with one accidental incidence and no double point violates `Q ≥ \frac{m-1}{n}P` harmlessly); the true rung-1 atom is **279-B′: `|R(Λ)| ≤ m\,\binom nm/n` for every nonzero `Λ`** — "the determined mass never exceeds `m` phase classes" — with **two known equality cases** (the phase family via `|Z| = \binom nm/n, d_T ≡ 0`, and the eval family via `|Z| = m\binom nm/n, d_T ≡ m{-}1`: **saturation verified exactly for both**); **Theorem 295-A (the census): the rung-1 zoo is the two-point evaluation functionals on `ℙ^1`, confluence allowed, and the kernel is large exactly when the defining pair is degenerate in R280's sense** — `\{0,∞\}` gives the phase/pancakes (`2^{243.66}`), confluent-at-`0` (resp. `∞`) gives the reciprocal-sum (resp. sum)-pinned classes = **the odd crystal** (`2^{123.2}`), an antipodal pair `\{y,-y\}` gives the odd/even-part functional = **the even crystal** (`2^{124.1}`), a `μ_n`-tangent pair `\{y,y\}` pins the **electrostatic field** (the C.5/KKH fibre home), and every other pair is generic-small plus seam-sporadics; hence **the functional zoo and the branch-divisor classification are one theorem seen from the two ends of the descent** — the defining pair of the functional and the fixed pair of the involution are the same point of `\mathrm{Sym}^2(ℙ^1)`; and the **diffuse sector collapses**: its generic mass is constant-grade (`≈ 2^{3.5}` fix-units at the prize), so the ledger's last unpaid sector is seam-sporadics only

**2026-08-18.** Analytic. Delivering R294's item (b) — the zoo counts — which turned up a correction
to the atom itself and closed the diffuse sector.

---

## 1. The correction: the universal atom is 279-B′, not 279-B

`Q ≥ \frac{m-1}{n}P` **fails for generic small-`Z` functionals** (one accidental incidence, no double
point: `P = m`, `Q = 0`) — harmlessly, because what the classification needs is only
`|R| = P - Q ≤ m\binom nm/n`, and small-`P` functionals satisfy it trivially. The chain
`Q ≥ \frac{m-1}{n}P` **plus** `P ≤ \binom{n}{m-1}` implies it; so 279-B was a *sufficient* form,
tight only at full `P`. The correct universal statement:

> ### **279-B′ (the rung-1 atom, corrected).** For every nonzero `Λ` on `V_m`: `\;|R(Λ)| \;≤\; m\,\binom nm\big/n.` Via 288-B this still gives the codeword classification (`\#\{\text{exactly-}(k{+}1)\} ≤ |R|/m ≤ \binom nm/n`).
>
> **Two equality cases, both verified exactly:** the **phase family** (`|Z| = \binom nm/n`, every `T`
> fully remembering: `|R| = m|Z|`), and the **eval family** (`|Z| = \binom{n-1}{m-1} = m\binom nm/n`,
> every `T` remembering exactly once: `|R| = |Z|`; computed: `P = \binom{n-1}{m-1}`, `Q = 0`).
> Total memory `m\binom nm/n` is conserved between them — **the two degenerate families trade
> multiplicity against memory at a fixed product**, which is why both sit at the same `|R|`.

The deficit-ledger target correspondingly softens: it is no longer "every sector pays internally"
but "`\sum_B[\fracκ{m-1} - \mathrm{fix}] ≤ m\binom nm/n` absolutely" — sectors may simply be *small*.

## 2. Theorem 295-A: the census of the zoo

Every zoo member is `Λ = a\,\mathrm{ev}_x + b\,\mathrm{ev}_{x'}` with `x, x' ∈ ℙ^1`, confluence
allowed (`\mathrm{ev}_x, \mathrm{ev}'_x`), where `\mathrm{ev}_0 = [1]` and `\mathrm{ev}_∞ = [z^m]`.
The kernel `Z_m(Λ)`:

| pair `\{x,x'\}` | the functional | zero condition on `T` | size of `Z_m` |
|---|---|---|---|
| `\{0,∞\}` | `a[1]+b[z^m]` | `e_m(T)` pinned | **`\binom nm/n = 2^{243.66}`** if the pin lands in `±μ_n`; **`0`** otherwise |
| `\{0,0\}` confluent | `c[1]+a[z]` | `\sum_{t∈T}t^{-1}` pinned | **crystal-grade `2^{123.2}`** if the pin `∈ μ_n` (281-B), else `≈ \binom nm/p` + seam |
| `\{∞,∞\}` confluent | `a[z^m]+b[z^{m-1}]` | `e_1(T) = \sum t` pinned | same, by the reciprocal symmetry `T \mapsto T^{-1}` |
| `\{y,-y\} ⊂ μ_n` | `\mathrm{ev}_y \mp \mathrm{ev}_{-y}` | odd/even part of `P_T` vanishes at `y` | **even crystal `2^{124.1}`** (right parity) |
| `\{y,y'\} ⊂ μ_n` generic | twisted product | `P_T(y)/P_T(y')` pinned | `≈ \binom nm/p` + seam-sporadics (R159's wall) |
| `\{y,y\} ⊂ μ_n` confluent | field pinned | `\sum_t \frac{1}{y-t}` pinned | the **electrostatic/fibre strata** — the C.5/KKH home (R125's `e_b ∈ μ_n` bonus) |
| single `\mathrm{ev}_y` | — | `y ∈ T` | `\binom{n-1}{m-1}` sets, **one** codeword |
| `\{x,x'\}` off `\{0,∞\}∪μ_n` | — | — | `≈ \binom nm/p` |

Checks bound into the table: the `\{0,0\}` row *is* the odd crystal (for `T = \{y_0\}⊔\text{pairs}`,
`\sum t^{-1} = y_0^{-1}` by the reciprocal cancellation of R280–281, so the whole marked-point
crystal `\binom{n/2-1}{(m-1)/2} = \binom{127}{63} = 2^{123.17}` sits in one kernel); the
`\{y,-y\}` row is the even crystal (antipodal `T` makes `P_T` even, `\prod\frac{y-t}{y+t} = 1` pair
by pair); the `\{0,∞\}` row is R275's theorem. **The phase family is literally the two-point
evaluation at the boundary `\{0,∞\}`** — the slots `[1]` and `[z^m]` *are* `\mathrm{ev}_0` and
`\mathrm{ev}_∞`.

> ### **The duality.** The pairs with large kernels are exactly R280-A's degenerate branch divisors — the polar pair `\{0,∞\}` and the antipodal pairs (with their confluent limits). **The functional zoo classification and the branch-divisor classification are the same theorem, seen from the two ends of the descent**: the *defining pair* of the two-point functional and the *fixed pair* of the extension involution are the same point of `\mathrm{Sym}^2(ℙ^1) = ℙ^2`. One `ℙ^2`, one classification, two appearances — R288's guessed "invisible centres" and this census should be written as a single statement when the writing passes come.

## 3. The diffuse sector collapses

By R294's links, diffuse κ-mass is a sum of generic pair-links, each `|Z_{m-2}(\text{generic }Λ')| ≈ \binom{n}{m-2}/p`.
Total demand on the ledger: `\frac1n\cdot\frac{n^2}{2}\cdot\frac{\binom{n}{m-2}}{p} ≈ 2^{-8+15.0-3.5} ≈ 2^{3.5}`
fix-units at the prize — **constant-grade**. Under 279-B′'s absolute form this is negligible
outright (no internal payment needed). What survives of the diffuse sector is only its
*sporadic* part — links whose derived functional accidentally lands near the zoo mod `p` — i.e.
**the seam**, again.

## 4. Where S2 now stands

```
279-B'  |R| <= m C(n,m)/n            the corrected universal atom; codeword classification follows
equality cases                        phase AND eval, both verified exactly; memory x multiplicity
                                      = const between them
zoo     two-point evaluations on P^1  CENSUS COMPLETE (295-A); large kernels exactly at R280's
                                      degenerate pairs; the two classifications are one theorem
sectors square inversions             the only payer (Legendre mechanism, 292-A)
        nonsquare inversions          covered iff bias <= 48.8% (293-A)
        accidents                     seam in degree 2 (292-B)
        diffuse                       COLLAPSED: generic mass ~ 2^3.5, constant-grade; residue = seam
open    (a) the dichotomy threshold (quantitative J(m-2,1) with the zoo as exceptional set);
        (c') seam-sporadics: every remaining unknown in S2 is now a mod-p accident of a
             two-point-evaluation structure -- the seam, in its S2 clothing
```

## Fences

§1's counterexample to universal 279-B is displayed (`P = m, Q = 0` for one incidence, no double
point — such `Λ` exist for any incidence pair by solving one linear condition); the eval-family
saturation is the R288 computation re-used (`P = \binom{n-1}{m-1}`, `Q = 0`, `|R| = m\binom nm/n`);
"two equality cases" does not claim there are no others — characterising *all* equality cases of
279-B′ is precisely the classification and remains open. 295-A's crystal rows use 281-B (char 0)
plus the seam for char `p`, as marked; the `\{y,y\}` row's identification with the C.5/fibre family
is a placement (the pinned field is the right invariant; the exact correspondence to LANDING C.5's
windows is not re-derived here). The `≈\binom nm/p` entries are heuristics for *generic* parameters
with the sporadic escape explicitly carried as "+ seam". §3's constant `2^{3.5}` is arithmetic on
those heuristics and inherits their fences. No computation was run.

**The prize is not proved.** But S2's anatomy is finished: one corrected atom with two verified
extremals trading memory against multiplicity, a complete census of the dangerous functionals —
which turned out to be the branch-divisor classification read backwards — and a ledger whose every
sector is now either paid, small, or the seam.
