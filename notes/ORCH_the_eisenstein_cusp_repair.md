# The conjecture published in `open_problem.md` is FALSE as literally stated — the missing term is
# the crystal, the correct form is a MAX not a PRODUCT, and the repair is forced by Siegel–Weil

*My own work, prompted by eight links on modular forms, unimodular lattices and isospectrality.
Script: `experiments/orch_eisenstein_cusp_split.py` — exact brute force at 100+ small cells, plus
the counterexample family in closed form. A sonnet scanner is separately verifying the Sunada /
Gassmann / Milnor statements at source; §4 is written to be checked against it.*

---

## 1. The finding

`open_problem.md` publishes, as a self-contained open problem:

> **Conjecture (smooth-domain list bound).** For all `p`, `s | p−1`, `m ≤ s` and `1 ≤ w ≤ m`,
> `max_z X_z ≤ (m s)^{O(1)} · max(1, A)`, `A = C(s,m)/p^w`.

**This is false with those quantifiers, and the counterexample is three lines.**

Take `s = 2^v`, `m = s/2`, `w = 1`, and any prime `p ≡ 1 (mod s)` with `p > C(s, s/2)`. Since
`ζ^{i+s/2} = −ζ^i`, every union of `s/4` **full antipodal pairs** has size `s/2` and power sum `0`.
Hence

  `X_0 ≥ C(s/2, s/4) ≈ 2^{s/2}`,  while  `A = C(s,m)/p < 1`.

So the conjecture asserts `2^{s/2} ≤ (ms)^{O(1)} = 2^{O(log s)}`. Computed exponents:

| `s` | `log₂ C(s,s/2)` | `log₂ X_0` | `log₂(ms)` | exponent `c` required |
|---|---|---|---|---|
| 32 | 29.16 | 13.65 | 9 | 1.52 |
| 128 | 124.17 | 60.67 | 13 | 4.67 |
| 512 | 507.17 | 251.67 | 17 | 14.80 |
| 4096 | 4089.67 | 2042.17 | 23 | **88.79** |

> **The required exponent grows without bound. No absolute `O(1)` exists, so the conjecture as
> literally quantified is refuted — by the same antipodal family that supplies the prize's own
> extremal construction.**

**Scope, stated plainly.** This does **not** touch the prize. `open_problem.md`'s own prose already
says the interesting regime is `s ≈ √p, w ≥ 2, m = Θ(s)`, and my counterexample sits at
`s ≈ log₂ p, w = 1` — outside it. What is broken is the **written statement**, in a document the
repo publishes as *"a self-contained open problem in additive combinatorics."* Someone reading it as
written can refute it in an afternoon and believe they have done something. That is worth fixing.

**Verified at 100+ small cells** (`p ∈ {97,193,257,353}`, `s ∈ {16,32}`, `m ≤ 10`, `w ≤ 3`): the
block-family count is a genuine lower bound on `max_z X_z` everywhere, exact in 14 cells, and
exceeded (by small mod-`p` sporadics) at the rest.

---

## 2. The repair, and it is forced by the links

The right correction is not a bigger polynomial. **The structured family is not a perturbation of
the average; it is a separate term, and it must sit outside the polynomial.**

> ### Proposed statement.
> `max_z X_z ≤ max( (ms)^{O(1)} · A , L_cry(s,m,w) )`, where
> `L_cry(s,m,w) = max_{D ≥ d₀(w), D | s, D a 2-power} C(s/D, ⌊m/D⌋)`
> is the exact characteristic-zero count of whole-`D`-block unions, `d₀(w)` the least 2-power
> exceeding `w`.

- Not refuted by §1: at `(s, s/2, 1)` the second term **is** `C(s/2, s/4)`, so the bound is tight.
- **Still has full content at the prize**: `d₀(4096) = 8192`, `s/D = 128`, `L_cry = C(127,64) =
  2^123.17`, and the prize needs `≤ 2^128`. The repaired conjecture asserts exactly that, with the
  4.83 bits of margin intact.

**Why `max` and not `·`, quantitatively.** With the terms multiplied, the polynomial slack alone
swamps the prize:

| form | value at the prize | vs `ε*|F| = 2^128` |
|---|---|---|
| `(ms)^c · A` (published) | `2^{39.01c − 56.49}` | implies the prize **iff `c ≤ 3.28`** |
| `(ms)^c · L_cry` | `2^{39.01c + 123.17}` | implies the prize **iff `c ≤ 0.124`** — i.e. never |
| `max( (ms)^c·A , L_cry )` | `2^{123.17}` for `c ≤ 4.5` | implies the prize, margin 4.83 bits |

> **Two consequences worth recording separately.**
> **(i)** The published conjecture implies the prize **only if its unspecified `O(1)` is at most
> `3.28`.** As posed with an unquantified constant it does not imply the prize at all — the prize is
> `128` bits against a `log₂(ms) = 39.01`-bit unit, so the exponent budget is under four.
> **(ii)** Any repair that multiplies the crystal term by a polynomial is **vacuous at the prize**,
> because `(ms)^{0.124}` already exhausts the entire 4.83-bit margin. The crystal term has to be
> exact.

---

## 3. Why the links force this shape: Siegel–Weil, Eisenstein, cusp

This is where the eight links earn their place, and it is an exact structural match, not a rhyme.

For a genus of quadratic lattices, the **Siegel–Weil formula** says the *average* theta series over
the genus is an **Eisenstein series** — the mass-formula term, computable in closed form from local
densities. Any *individual* lattice's theta series is that Eisenstein series **plus a cusp form**,
and the cusp part is where all the arithmetic lives.

Our object decomposes identically. Write the fibre count by Fourier inversion:

  `X_z = (1/p) Σ_t Ŝ(t) e_p(−t·z)`,  `Ŝ(t) = [y^m] ∏_{a∈μ_s} (1 + y·e_p(t·a))`.

- **`t = 0` gives `Ŝ(0) = C(s,m)`, hence the term `A = C(s,m)/p^w`.** That is the Eisenstein part:
  the annealed average, the mass formula, the term the published conjecture keeps.
- **Everything else is the cusp part** — and in our setting it does not average away, because the
  crystal is an actual configuration, not a fluctuation.

> **The published conjecture is the Eisenstein term alone. The crystal is the cusp term. The bug is
> that the statement was written with the mass formula and without the deviation from it.**

The analogy also says why we cannot bound the cusp part by classical means. For cusp forms the
sharp bound is **Ramanujan–Petersson / Deligne**: `|a(n)| ≤ d(n)·n^{(k−1)/2}` — square-root
cancellation, proved through Weil II on a Kuga–Sato variety. Our object is **arithmetically frozen**
(`μ_n` is split finite étale with trivial Frobenius — banked, `ETALE.FRAME.EXPLANATORY`): the
fluctuation is not the trace of Frobenius on anything, so there is no cohomology to apply Weil II
to. **The one theorem that bounds cusp coefficients is unavailable for the one reason the corpus has
been recording all along.**

And even if it were available it would not suffice. Square-root cancellation in `Ŝ(t)` yields
`max_z X_z ≈ √C(s,m)`, and at the prize's reduced instance `√C(256,129) = 2^{125.83}` against a
truth of `2^{123.17}` and a budget of `2^{128}`. **Square-root cancellation is the right order and
the wrong resolution** — it lands inside the 4.83-bit window from above, which is exactly the
"tightness" failure mode the ledger already names.

---

## 4. Isospectrality — a named machine for building our falsifier, and it is provably inapplicable

`Λ_max` is literally the answer to *"how many drums share this sound?"*: the maximum number of
mutually **isospectral** configurations, where the spectrum is the truncated power-sum vector. So
the question is whether the standard machine for manufacturing isospectral non-isometric objects
applies.

It does not, and the reason is one word.

**Sunada's theorem** builds isospectral non-isometric quotients from two **Gassmann-equivalent**
(almost-conjugate) subgroups `H₁, H₂ ≤ G`: `|H₁ ∩ C| = |H₂ ∩ C|` for every conjugacy class `C`.
This is the same mechanism that produces **arithmetically equivalent number fields** — distinct
fields with identical Dedekind zeta functions.

> **In an abelian group every conjugacy class is a singleton**, so the Gassmann condition reads
> `|H₁ ∩ {g}| = |H₂ ∩ {g}|` for every `g`, i.e. **`H₁ = H₂`**. Our domain group is `μ_n`, cyclic.
>
> **Therefore no Gassmann pair exists on our domain, and Sunada's construction produces nothing.
> A sporadic, if one exists, is not of Sunada type.**

That is the same shape as this session's Lie-type kill and it has the same cause: the available
symmetry is abelian, and every classical machine for manufacturing exceptional coincidences needs
non-commutativity. *(Statement (b) is out for source verification; the argument is one line and I
give it above rather than asserting it on authority.)*

**Milnor's 16-dimensional pair** (`E₈⊕E₈` and `D₁₆⁺`) sharpens the contrast usefully. Their theta
series coincide **because they are forced to**: theta of an even unimodular lattice of rank `n` is a
level-1 modular form of weight `n/2`, and `dim M₈(SL₂(Z)) = 1`, so there is no room for them to
differ. Coincidence by dimension count of the invariant space.

**We have no such forcing.** Our relation lattice is `Rel₀ = span{ e_i + e_{i+s/2} }`, rank `s/2`,
Gram matrix `2·I`, determinant `2^{s/2}` — even, and **as far from unimodular as a lattice of that
rank can be** (discriminant group `(Z/2)^{s/2}`). Its theta series is `θ₃(2τ)^{s/2}`, level 4, where
the spaces are not one-dimensional. **No dimension count forces any coincidence here**, which is
precisely why sporadics have to be hunted rather than deduced.

**Adele ring** re-enters a banked row (R44 / Tate's thesis, R192's three-places consolidation) and
adds nothing new; recorded, not explored.

---

## 5. Source verification, and a name collision that would have cost a round

*The scan has since returned. Recorded here because two of its findings change what §4 is worth.*

**All three statements confirmed at source.** Sunada's theorem as I stated it (Ann. of Math. 121
(1985) 169–186). The Gassmann/abelian collapse — confirmed, with my one-line derivation judged
correct and simpler than the literature's; and **strengthened**: DiPasquale's theorem says a
*nontrivial* Gassmann triple requires `|G|` divisible by **at least five primes counted with
multiplicity**, with an explicit example of order `32`. So the kill in §4 is not merely "abelian
fails" — the mechanism needs a group far from anything acting here. `dim M₈(SL₂(Z)) = 1` confirmed
from the dimension formula; Milnor 1964 (via Witt) confirmed verbatim from arXiv:2110.09457.

> **THE NAME COLLISION.** A coverage grep finds `Sunada` in 3 files and `isospectral` in 3 files,
> and a careless reader banks both. **Every one of those six hits is a different object.** The
> `Sunada` hits are all *Sunada's other theorem* — a regular graph is Ramanujan iff its Ihara zeta
> satisfies a Riemann-hypothesis analogue. The `isospectral` hits all mean *reduced density matrices
> with equal characteristic polynomials*. **The corpus has never engaged Sunada's isospectral-
> manifold construction, Gassmann triples, arithmetic equivalence, or theta-series coincidences**;
> `Gassmann`, `arithmetically equivalent`, `hear the shape`, `theta series`, `Siegel–Weil` and
> `genus of lattices` are all at **zero files**. This is the second homonym trap of the session
> (after `sporadic`), and it is the more dangerous one, because here the grep returns non-zero.

**The literature gap is real, and it is not a lead.** A targeted search found **no paper** framing
"two subsets of `μ_s ⊂ F_p^×` with equal first-`w` power sums" as an isospectrality or
arithmetic-equivalence question. The nearest genuine matches — Lam–Leung's finite-field vanishing
sums (`math/9605216`) and Kumar–Senthil Kumar's `ℓ`-th power sums (`1503.07281`) — are **already
banked** (`notes/vanishing_sums_literature_verdict.md`, `notes/vanishing_sums_scan.md`), and neither
handles the `0/1` (distinct-elements) restriction that is the entire difficulty. Nothing new.

**One link was off-target, and saying so is the report.** `arXiv:2106.08101` is Irsigler–Grass,
*"The quantum annealing gap and quench dynamics in the exact cover problem"* (quant-ph, 2021) — a
simulation paper with no theorem, on random Ising instances of exact cover, unrelated to vanishing
sums, lattices or list decoding. Its *shape* is nonetheless our problem's shape: infer a worst-case
bottleneck (the minimum annealing gap) from a cheap non-equilibrium observable (quench data), via a
neural network fitted on simulated instances. **That is exactly the move the prize forbids.** A
fitted predictor has relative error; the prize has `4.83` bits of absolute margin at `2^123`, and the
ledger's tenth failure mode (TIGHTNESS: *"4.83 bits admits no approximate method"*) prices it. The
paper is a clean illustration of the banked kill, not a route.

## 6. Standing

**BIT-GAIN 0.0000.** No upper bound on `Λ_max` is proved.

Owned: a **refutation of the conjecture the repo publishes as its self-contained open problem**, by
an elementary antipodal family, with the required exponent computed and shown to diverge; a
**proposed repair** (`max` of an Eisenstein term and an exact crystal term) that survives the
counterexample and still carries the prize's 4.83-bit margin; two quantitative facts about the
published statement — that it implies the prize **only if its `O(1)` is at most 3.28**, and that any
repair *multiplying* the crystal term by a polynomial is **vacuous at the prize** (`(ms)^{0.124}`
exhausts the whole margin); the **Siegel–Weil reading** that names the bug structurally (mass
formula kept, cusp deviation dropped) and names why the classical cusp bound is unavailable
(no Frobenius to apply Weil II to) and insufficient even if it were (`√C = 2^{125.83}`, inside the
window); and a **kill with a reason for Sunada's machine** — abelian domain ⟹ Gassmann equivalence
collapses to equality — together with the observation that Milnor's forcing has no analogue because
our relation lattice is not unimodular and its theta series has level 4.

**Not claimed.** The refutation in §1 does not weaken the prize, and I say so twice. The repair in
§2 is a proposal, not a theorem — it is exactly as open as before, restated so that it is not
trivially false. The unresolved question is unchanged: whether ≈5 independent non-antipodal mod-`p`
zero-sums exist among 256th roots of unity.
