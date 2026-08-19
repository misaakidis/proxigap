# THE PRIZE — ROUND 348 (analytic, framing): **chaos, and why Lorenz is the wrong attractor** — our fold is a **power map**: Julia set the *smooth* unit circle, uniformly expanding, a **full** 2-shift with no pruning, no attractor, measure of maximal entropy = Haar, and backward orbits (= the FRI domain) equidistributing to it — **the anti-Lorenz case, and that is exactly why the skeleton is solved** (no chaotic set to lose information into ⟹ the fold recursion is lossless; Maschke in dynamical clothing); a Lorenz attractor is the structural opposite on all three counts (**singular** hyperbolicity with an equilibrium inside, a **pruned** subshift on a branched manifold, an SRB measure on a fractal attractor) and there is nothing to import from it — the two-lobe/two-chirality picture is aesthetic only; **where chaos genuinely enters is the other side**: the seam *wants* mixing (R338's lemma is a mixing statement, and its naive form is **proved false**), so the live toolkit is **arithmetic** chaos — expansion and subgroup non-concentration in `𝔽_p`, not strange attractors; and the honest dynamical analogue of our difficulty is not an attractor at all but the **parameter problem**: `143-A` is our "almost every parameter" theorem exactly as Lyubich/Avila–Moreira give a.e.-parameter dichotomies for the quadratic family, and the prize asks about **one named parameter** — the selection problem *is* dynamics' parameter problem, which is why it has resisted 348 rounds

**2026-08-19.** Analytic; no computation run. Instruction: what about chaos and Lorenzian
attractors? Tags: **[cited]**, **[fresh]** = this round's comparisons and the parameter-problem
identification, elementary but unaudited; **[flagged]** = attribution from memory.

---

## 1. What we actually have: the power map [cited: R170]

`f(z) = z^2` is one of the three exceptional families whose Julia set is **smooth** (power maps,
Chebyshev, Lattès). For us:

| feature | value | consequence |
|---|---|---|
| Julia set | the unit circle — **smooth, not fractal** | no strange geometry downstairs |
| hyperbolicity | **uniformly** expanding, `\|f'\| = 2` everywhere | constant Lyapunov exponent `\log 2`; no critical/singular point in the dynamics |
| symbolic dynamics | the **full** 2-shift (binary expansion), **unpruned** | the dyadic tree is complete; every cell splits, always |
| entropy | topological `\log 2`; measure of maximal entropy = **Haar** | the exact entropy ledger of `R-§13` ("emit one, drop the ruler") |
| the domain | `f^{-k}(1)`, the **backward orbit** of the fixed point | equidistributes to Haar (Brolin–Lyubich); = Fekete points, `\mathrm{disc}(x^n-1) = ±n^n` |
| attractor | **none** (the Julia set is everything; no basin structure inside it) | **nothing to lose information into** |

> ### That last row is the theorem in disguise. *"The fold recursion is exact and lossless"*
> (Maschke downstairs, R136/R139) and *"a power map has no chaotic set to lose information
> into"* (R170) are the same statement in two languages. Our skeleton is solved **because** our
> dynamics are the least chaotic possible for degree 2 — and a bonus: the involution quotient is
> the **Chebyshev** map `T_2` (R170), so the domain hits *two* of the three exceptional families
> at once. *(The third, Lattès, is conspicuously absent — it is the elliptic case; a "Lattès
> prize" would be a torsion-point problem on an elliptic curve rather than on `𝔾_m`. **[fresh,
> speculative]**)*

## 2. Lorenz, structurally compared — and why nothing imports

| | our fold | geometric Lorenz attractor |
|---|---|---|
| hyperbolicity | **uniform** | **singular**: contains an equilibrium; unbounded return-map derivative at the discontinuity |
| symbolic dynamics | **full** shift, no pruning | **pruned** subshift; kneading/pruning-front data decides which sequences occur |
| invariant set | the whole circle, smooth | a **fractal attractor**, SRB measure, positive-codimension basin |
| information | **conserved** (lossless fold) | **contracted** into the attractor — the defining behaviour |
| periodic orbits | the torsion points, one orbit per level | knotted; Birman–Williams templates on a branched manifold |

> **Verdict.** The two systems differ on every structural axis, and on the one that matters most
> — information loss — they are **opposites**. There is no Lorenz technology (SRB measures,
> Lyapunov spectra, templates, kneading theory for pruned shifts) that applies: our Lyapunov
> exponent is a constant, our attractor is everything, our shift is full. The tempting picture
> — two lobes ↔ the two attack chiralities (boundary-hiding / cover-pulling), two Fatou basins
> of the Newton form (R170) — is an **aesthetic** resemblance and is flagged as such; the
> chiralities are already classified exactly by branch divisors (280-A), with no dynamics needed.

## 3. Where chaos genuinely enters: we *want* it, on the other side

The fold is anti-chaotic; the **coding map** is where the fractal geometry lives:

> `ε \mapsto \sum_i ε_i α^i \bmod p` — the IFS `x \mapsto (x+ε)/α` with ternary digits, a
> self-similar set **with overlaps** (R167–169, R346's verdict). Its literature *is* dynamical:
> Bernoulli convolutions, Garsia entropy, transversality, Hochman's exponential separation,
> Shmerkin's `L^q` — and the open endpoint `q → ∞` is the prize (R347 §1(IV)).

And the seam's own lemma is a **mixing** statement: R338 asks whether the rotation `-α` mixes the
ternary value sphere `V ⊂ 𝔽_p` — i.e. whether the arithmetic dynamics is chaotic *enough* to
decorrelate `T` from `T∘ι`. So:

- **chaos is the desired property, not the obstruction**; the clean prime is the "mixing" one;
- 338-B **proves the naive form false** (pointwise square-root cancellation fails by `17` bits —
  the ternary cube's own trivial quadruples force spikes), so what is wanted is an `L^1`-tail
  mixing statement, not a sup-norm one;
- the live toolkit is therefore **arithmetic chaos** — expansion/sum-product in `𝔽_p`,
  Bourgain–Gamburd-type spectral gaps, BGK subgroup non-concentration — and our subgroup has size
  `p^{≈1/32}`, **far below every unconditional threshold** (338-E) **[flagged]**. Not strange
  attractors: **expanders**.

## 4. The right dynamical analogue: the **parameter problem** [fresh]

The sharpest comparison is not to any attractor but to how dynamics handles *families*.

> For the real quadratic family, the a.e.-parameter dichotomy is a theorem (Lyubich;
> Avila–Moreira): almost every parameter is regular or stochastic. **Deciding a specific
> parameter** — is *this* `c` stochastic? — is out of reach except for special algebraic values.
> **[flagged: attributions from memory]**
>
> ### Our situation is the same sentence with "prime" for "parameter": **143-A** proves the
> dichotomy for all but density `2^{-101.7}` of admissible primes — our a.e.-parameter theorem —
> and the prize names one prime. **The selection problem *is* dynamics' parameter problem**, and
> that is a much better explanation of 348 rounds of resistance than any attractor picture: the
> obstruction is not that our system is complicated (it is the simplest possible), but that the
> question is *pointwise in the parameter*, where the entire technology of the field is
> measure-theoretic.

Two consequences, both practical:

1. **Expect no structural breakthrough from dynamics.** The field's own pointwise questions
   (individual Bernoulli convolutions, individual quadratic parameters, Furstenberg-type
   `\times2,\times3` at a point) are open for the same reason. This is a *reference class*, not a
   dead end: it tells us the residual difficulty is generic to the mathematics, not an artifact
   of our formulation.
2. **The two known ways past a parameter problem** are exactly the two the campaign already has:
   an **algebraic-special parameter** (a value where the dichotomy is decidable in closed form —
   for us, a prime with a proof-grade certificate, 301-A) or a **new invariant** that computes at
   a point (for us, `(H)`'s `64`-bit mass input, R339). Nothing else in dynamics has ever worked
   on such a question **[fresh, a judgement]**.

## 5. Status

```
have        power map: smooth Julia set, uniform expansion, full 2-shift, no attractor, Haar =
            MME, backward orbit = the domain. "Lossless fold" = "no attractor" (R170/R136).
            Bonus: the involution quotient is Chebyshev -- two of three exceptional families.
Lorenz      structurally opposite on all axes (singular hyperbolic, pruned, SRB on a fractal,
            information-contracting). Nothing imports. The two-lobe picture is aesthetic.
chaos in    the coding map (IFS with overlaps) -- Bernoulli-convolution country; and the seam's
            lemma IS a mixing statement, whose naive form 338-B proved FALSE. Toolkit =
            arithmetic chaos (expansion, subgroup non-concentration), not attractors.
analogue    THE PARAMETER PROBLEM: 143-A is our a.e.-parameter dichotomy; the prize names one
            parameter -- exactly the quadratic family's open pointwise question.
OPEN        unchanged: (H)/287-B; T3; T4; T5; PrizeFieldInhabited.
```

## Fences

§1's rows are R170's, restated; the three-exceptional-families classification and Brolin's
equidistribution are standard and **flagged** (cited from memory, not re-verified). The Lattès
remark is speculative and tagged. §2's comparison uses the *geometric Lorenz model*'s standard
description — singular hyperbolicity, pruned symbolic dynamics, Birman–Williams templates —
**flagged**; the verdict "nothing imports" is a judgement about applicability, not a theorem.
§3's mixing reading is R338's, with its proved no-go cited exactly; the BGK threshold claims
remain flagged from 338-E. §4's Lyubich / Avila–Moreira attributions are **flagged** (from
memory); the identification "selection problem = parameter problem" is an analogy at the level of
logical shape (a.e.-statement proved, pointwise statement open), offered as a reference class and
explicitly **not** as a transfer of technique. No computation was run; nothing here bounds
anything.

**The prize is not proved.** But the dynamical question is answered: we are not chaotic where it
would hurt — the fold is a power map and loses nothing, which is precisely why everything below
the root is solved — and we are not chaotic *enough* where it would help, since the seam is a
mixing statement whose naive form is provably false. Lorenz is the wrong picture; the right one
is a family whose almost-every-parameter theorem we already have, and one parameter we cannot
evaluate.
