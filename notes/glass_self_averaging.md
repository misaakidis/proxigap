# The glass self-averaging dichotomy, made rigorous: crystal defects sparse, glass defects dense

*2026-07-22, research agent. Charge: make the glass self-averaging dichotomy of
`glass_processor.md` theorem-grade — the claim that the crystal processor satisfies its
C1-analogue (input-defect family sparse, classified, bounded) while the neural glass
provably violates its own (adversarial examples dense). Method: verify the
adversarial-density / inevitability corpus at source, then state both sides as parallel
formal statements with the imperfections of the parallel treated head-on. Companions:
`glass_processor.md`, `glass_reading_of_self_averaging.md`, `llm_crystal.md`,
`adversarial_parameter_mining.md` (the crystal side: sparse/classified/bounded/un-minable),
`fiat_shamir_quench.md` (the worst-case-over-states vs typical-over-samples asymmetry — the
same axis), `lit_sweep26_self_averaging.md`, `paper_terminology_policy.md` (canon:
quenched/annealed, self-averaging, glass = non-self-averaging, condensate/gas, defect,
melting curve). Tags per line. Scratch: `scratchpad/lit_extractions.md`.*

---

## 0. VERDICT — read first

> **The dichotomy is theorem-grade as a CONDITIONAL statement on the input axis, with citable
> results on both sides — but only after two corrections to the `glass_processor.md` framing:
> (i) it must be stated on the input axis (defect = exceptional INPUT), not against
> arithmetic-self-averaging-C1 (defect = exceptional PRIME), which lives on the orthogonal
> parameter axis; (ii) the glass "violation" is conditional on the data measure being
> isoperimetric / non-concentrated and the model not being overparametrized to the Bubeck–Sellke
> `p ≳ nd` regime. Under those stated conditions both sides are proved.**

**The two parallel statements, one line each** (both on the input axis, adversary chooses the
worst input; disorder = the input, observable = per-input robustness):

- **C1-crystal (input axis) [PROVED at reachable scale, C1-conjectural asymptotically]:** the
  received words with anomalously large list size form a *sparse, exactly classified, bounded*
  family — the condensate (coset-exchange configurations, counted exactly by `C(t+u,t)`); off it
  the list size is `O(1)` (gas), so worst-input ≈ typical-input up to a sparse classified bounded
  family.
- **C1-glass (input axis) [PROVED FALSE under isoperimetry]:** the inputs `x` with a nearby
  adversarial example, `{x : r(x) ≤ ε}`, have measure `≥ 1 − exp(−Ω(dε²)) → 1` — *dense, not
  sparse; model-independent, hence unclassified; unbounded in effect* (Gilmer Thm 5.1; Shafahi
  Thm 1–2; Fawzi Thm). The exceptional-input family fills the space instead of vanishing.

**The single settling question [OPEN]:** *does the Bubeck–Sellke law of robustness permit a
sparse-exceptional-input regime at realistic scale?* Concretely: is there a (data distribution,
architecture) at realistic `(n, d, p)` with `p = Õ(nd)` that interpolates with an `O(1)` Lipschitz
constant and zero error — so that the isoperimetry inevitability bounds go vacuous and the
input-defect family becomes sparse, classified, bounded? The law says such overparametrization is
*necessary* (a lower bound `Lip ≥ Ω̃(√(nd/p))`); it does not say it is *sufficient*. Whether ANY
glass can self-average over inputs turns on closing that necessary→sufficient gap.

**Randomized smoothing [ANALOGY-PRECISE, adopted]:** smoothing certifies the *annealed* classifier
`g(x)=argmax_c P(f(x+ε)=c)`, not the *quenched* base `f`. The certified radius
`R=(σ/2)(Φ⁻¹(p_A)−Φ⁻¹(p_B))` is proved by the *same* Gaussian isoperimetric inequality that dooms
the quenched classifier in Gilmer/Shafahi/Fawzi — one inequality, read as an upper bound on the
quenched object's robustness (inevitability) and a lower bound on the annealed object's (the
certificate). "Annealed certification" is faithful and I adopt it; "annealed **melting curve**" I
*reject* for the certified-radius formula itself (it is an order-parameter certificate, not a phase
boundary in the disorder), while noting the `σ`-family does trace a robustness-vs-temperature
tradeoff curve (§3).

**Placement [DERIV]:** Appendix-B remark at most (a precise, cited robustness-lens analogy in the
key of `fiat_shamir_quench.md`), transporting no technique to the `μ_n` paper; the full development
(glass processor, recrystallization compiler) is sequel material. The one body-adjacent sentence is
already the paper's subject: STARK soundness is set by the *worst-case* list size `Λ_max`, and C1 is
what makes worst ≈ typical.

---

## 1. The literature, verified at source (this session)

Five results, each with the exact statement, the notion of "dense/inevitable" it actually proves,
the geometry/measure assumptions, and the proved-vs-folklore line. All [VERIFIED at source] this
session via ar5iv full text unless noted; extractions in `scratchpad/lit_extractions.md`.

### 1.1 Gilmer et al., *Adversarial Spheres* (ICLR 2018 workshop, arXiv:1801.02774) [VERIFIED at source]

**Exact statement (Thm 5.1).** Consider *any* model on the concentric-spheres dataset. Let
`p ∈ [0.5, 1.0)` be its accuracy on the inner sphere and `E` the misclassified set, so `μ(E)=1−p`
in the uniform measure. Then the average distance to the nearest error obeys
`d(E) ≤ O(Φ⁻¹(p) / √n)`, where `Φ⁻¹` is the inverse standard-normal CDF and `d(E)` is the mean
`ℓ₂` distance from correctly-classified points to the nearest error.

**What "dense" it proves.** A *tradeoff*, not unconditional density: a model with a *constant*
error fraction `μ(E)=Θ(1)` has `Φ⁻¹(p)=Θ(1)`, hence `d(E)=O(1/√n)` — the typical correctly-classified
point sits `O(1/√n)` from a misclassified one. The bound is *vacuous as `μ(E)→0`* (`Φ⁻¹(1)=∞`): a
perfectly accurate model is not forced to be non-robust. The honest headline is the corollary
*"the only way to reduce adversarial frequency is to reduce generalization error."*

**Assumptions.** Uniform measure on two concentric `n`-spheres; **spherical isoperimetric inequality**
(Figiel–Lindenstrauss–Milman 1977), by which a spherical cap maximizes mean distance-to-error at
fixed measure. **Model-independent, purely geometric.**

**Folklore vs proved.** Proved: error ⇒ nearby errors on the sphere. Folklore beyond it: that this
transfers verbatim to concentrated real image data (it needs the uniform-sphere geometry).

### 1.2 Shafahi et al., *Are adversarial examples inevitable?* (ICLR 2019, arXiv:1809.02104) [VERIFIED at source]

**Exact statement (Thm 1, sphere).** On the unit sphere `S^{n−1}` with `m` classes of density `ρ_c`,
`sup ρ_c = V_c`, and classifier region fraction `f_c ≤ ½`: a uniformly random point satisfies, with
probability `≥ 1 − V_c (π/8)^{1/2} exp(−(n−1)ε²/2)`, at least one of — (1) it is misclassified, or
(2) it admits an `ε`-adversarial example in geodesic distance. Thm 2 gives the cube `[0,1]^n` /
`ℓ₂` analogue `≥ 1 − U_c exp(−2πε²)/(2πε)`; Thm 3 the sparse `ℓ₀` version.

**What "inevitable" it proves.** For fixed modest `ε` and large `n` the bound `→ 1`: *almost every*
point is either already wrong or `ε`-close to wrong — provided the data density is bounded
(`U_c=sup ρ_c` not too large). This is a **measure** statement (typical point), stronger than a
worst-case one.

**Assumptions.** Bounded density `U_c`; **classical (Lévy) spherical isoperimetric inequality** via
the half-sphere `ε`-expansion (Lemma 2), cube via Gaussian measure. **Escape hatch, stated by the
authors:** the bound is vacuous when `U_c` is *exponentially large* — i.e. when the data
concentrates on a thin / low-dimensional subset (the manifold hypothesis). Inevitability is thus
*conditional on the data not being too concentrated.*

**Folklore vs proved.** Proved: inevitability *for non-concentrated distributions*. The escape hatch
is explicit in the paper and is exactly why "adversarial examples are inevitable, full stop" is
folklore — the theorem is conditional on `U_c`.

### 1.3 Fawzi–Moosavi-Dezfooli–Frossard–Soatto, *Adversarial vulnerability for any classifier* (NeurIPS 2018, arXiv:1802.08686) [VERIFIED at source]

**Exact statement.** Data generated as `x = g(z)`, `z ∼ 𝒩(0, I_d)`, generator `g` with modulus of
continuity `ω` (`‖g(z)−g(z′)‖ ≤ ω(‖z−z′‖₂)`); classes `P(C_i) ≤ ½`. Then for *any* classifier,
`P(r_in(x) ≤ η) ≥ 1 − √(π/2) exp(−ω⁻¹(η)²/2)`, where `r_in(x)` is the in-distribution robustness
radius. For `L`-Lipschitz `g`: adversarial norm `η ∝ L`, typical image norm `≥ √(d−1)`, so
`d ≫ L²` forces vulnerability.

**What "for any classifier" it proves.** Both classifier- and model-architecture-independent: the
vulnerability comes from the *data manifold's* smooth low-dimensional latent structure via
concentration, not from the classifier. **Gaussian isoperimetric inequality** (`A` of Gaussian
measure `Φ(a)` has `η`-neighborhood `≥ Φ(a+η)`).

**Assumptions / escape.** Smooth generator (`g` Lipschitz), high latent dimension `d ≫ L²`. Escape:
a very non-smooth generator (large `L`) or a low latent dimension.

**Folklore vs proved.** Proved: under a smooth high-dimensional latent model, no classifier escapes.
The 2016 predecessor (Fawzi–Moosavi-Dezfooli–Frossard, NeurIPS 2016, *Robustness of classifiers:
from adversarial to random noise*) is the earlier **curvature-bound** line — robustness controlled by
decision-boundary curvature — cited here as the isoperimetry result's ancestor, not the inevitability
theorem itself.

### 1.4 Bubeck–Sellke, *A Universal Law of Robustness via Isoperimetry* (NeurIPS 2021 outstanding paper; J. ACM 2023; arXiv:2105.12806) [VERIFIED at source]

**Exact statement (formal theorem).** For a function class with `p` parameters and Lipschitz
parametrization, and data satisfying `c`-isoperimetry (Def. 1.1: any `L`-Lipschitz `f` has
`P[|f−𝔼f| ≥ t] ≤ 2 exp(−dt²/(2cL²))`), any `f` that fits `n` data points *below the noise level*
(empirical `MSE ≤ σ² − ε`) must have
`Lip(f) ≥ Ω̃((ε/σ) √(nd/p))`   (Ω̃ hides log factors).

**What it proves.** Not a density statement — a **model-size ↔ robustness tradeoff**: smooth
(`O(1)`-Lipschitz) interpolation *requires* `p ≳ nd` parameters, i.e. **overparametrization by the
ambient dimension `d` is NECESSARY for robustness.** With `p ≲ n` (classical interpolation) the
Lipschitz constant is forced up to `Ω̃(√d)`, matching the `O(1/√d)` adversarial scale of §1.1–1.3.

**Assumptions / the escape route.** `c`-isoperimetric data; fitting below noise (label noise present).
The lower bound is `Ω̃(√(nd/p))` — **it decreases with `p` and goes vacuous (`Ω̃(1)`) exactly at
`p ≈ nd`.** So the law *permits* a robust glass, but only a very wide one. It is a **necessary**
condition, not sufficient (Wu–Bubeck-line follow-up, *A Law of Robustness beyond Isoperimetry*, 2023,
weakens the assumption to arbitrary distributions with `Ω(√(n)/p)`, suggesting `p = Ω(n)` may already
help). **This is the glass's one open escape from the dichotomy.**

### 1.5 Cohen–Rosenfeld–Kolter, *Certified Adversarial Robustness via Randomized Smoothing* (ICML 2019, arXiv:1902.02918) [VERIFIED at source]

**Exact statement (Thm 1).** Define the smoothed classifier `g(x)=argmax_c P(f(x+ε)=c)`,
`ε ∼ 𝒩(0, σ²I)`. If `p_A` lower-bounds `P(f(x+ε)=c_A)` for the top class and `p_B` upper-bounds the
runner-up, then `g(x+δ)=c_A` for all `‖δ‖₂ < R`, with
`R = (σ/2)(Φ⁻¹(p_A) − Φ⁻¹(p_B))`.

**Mechanism.** Neyman–Pearson lemma on Gaussians — i.e. **Gaussian isoperimetry**, the same tool as
§1.3. **The certified object is `g`, the smoothed (averaged) classifier, not the base `f`.** This is
the pivot for §3.

**Folklore vs proved.** Proved and tight for the smoothed classifier. The standard caveat: the
guarantee is Monte-Carlo (an abstention/confidence procedure estimates `p_A, p_B`), and it certifies
`g`, so a certified `g` is *not* a certificate about the deployed `f` unless `f` is replaced by `g`.

---

## 2. The dichotomy, stated honestly

### 2.1 The axis correction (the load-bearing honesty)

`glass_processor.md` sets "the crystal's defect family is sparse/classified/bounded (exceptional
primes; mining study)" against "the glass's defect family is dense (adversarial examples)." Those two
defect families live on **different axes**, and pretending otherwise is the dishonest move
[DERIV]:

| | disorder variable | chooser | observable | corpus home |
|---|---|---|---|---|
| **parameter axis** | the prime `𝔭` (crystal) / the seed `θ` (glass) | nature | `Λ_max(𝔭)`; a capability | `gas_death_capacity_law.md` (C1); `llm_crystal.md` (seed self-averaging) |
| **input axis** | received word `w` (crystal) / input `x` (glass) | adversary | per-input list size `L(w)`; per-input robustness `r(x)` | delineation/condensate; `fiat_shamir_quench.md` Q1 |

- **Arithmetic self-averaging (C1 proper)** is a *parameter-axis* statement: `Λ_max(𝔭) ≈` annealed
  prediction over the prime ensemble, up to the sparse classified bounded **exceptional primes**
  (`adversarial_parameter_mining.md`: `Λ_max = 2`, un-minable, `p ≤ (2n)^{n/(2w)}` ceiling).
- **"Adversarial examples are dense"** is an *input-axis* statement: at *fixed* weights, the
  exceptional **inputs** fill the space.

So `glass_processor.md` compares the crystal's *parameter-axis* defect family to the glass's
*input-axis* defect family. The rigorous dichotomy puts both on the **input axis**, where the
crystal has its own defect family (heavy-list received words = the condensate) and the comparison is
apples-to-apples. On the *parameter axis* there is **no dichotomy**: the crystal conjecturally
self-averages over primes (C1), and the glass plausibly self-averages over seeds (macroscopically
equivalent models from different SGD quenches — `llm_crystal.md`). Both may hold; neither is the
adversarial-example phenomenon.

**Restatement of the true parallel (the fiat-Shamir frame):** on the input axis the *adversary*
chooses the worst input (worst received word for the STARK — governed by `Λ_max`; worst perturbation
for the classifier — governed by worst-case robustness). Input self-averaging is what makes
worst-input ≈ typical-input. The crystal has it (up to the condensate); the glass does not.

### 2.2 C1-crystal (input axis) — the delineation/self-averaging analogue [PROVED at reachable scale; C1 asymptotically]

- **Disorder variable.** The received/committed word `w ∈ 𝔽_q^D` (equivalently its syndrome),
  chosen adversarially (worst case) or drawn from a measure over received words.
- **Observable.** The per-input list size `L(w) = |{codewords within relative distance δ of w}|`;
  worst case `Λ_max = max_w L(w)`.
- **Statement.** There is a **sparse, exactly classified, bounded** family `Φ_struct ⊂ {received
  words}` — the **condensate** (coset-exchange configurations, `|Φ_struct|` counted exactly by the
  binomial `C(t+u, t)`) — such that *off* `Φ_struct` the list is `O(1)` (the **gas**), and *on* it
  the list is bounded and exactly enumerated. Hence worst-input ≈ typical-input up to a sparse
  classified bounded family.
- **Exceptional-family clause.** *Sparse* (density `→ 0` among received words); *classified*
  (structured coset-exchange forms, `systematic-absence lemma`); *bounded* (`Λ_max = 2` at
  exceptional primes, `O(1)` generic — `adversarial_parameter_mining.md` §2).
- **Status.** The **delineation** (structured part exactly enumerated) is a theorem; the uniform
  boundedness of the residual gas is **C1**, measured at reachable scale (`n=32`: `Λ_max=2`,
  non-compounding in the interleaving width `m`) and conjectural asymptotically. Tag: [PROVED at
  reachable scale] + [C1-conjectural].

### 2.3 C1-glass (input axis) — proved false under isoperimetry [PROVED FALSE, CONDITIONAL]

- **Disorder variable.** The input `x` drawn from the data measure `μ` (on the sphere, cube, or a
  smooth generative manifold).
- **Observable.** Per-input robustness `r(x) =` distance to the nearest misclassified/adversarial
  point; the **defect set** is `E_ε = {x : r(x) ≤ ε}`.
- **The C1-analogue that WOULD hold if the glass self-averaged over inputs.** There is a sparse,
  classified, bounded family of vulnerable inputs `E` such that off `E`, `r(x) = Ω(1)`
  (adversarial examples rare and structured).
- **What isoperimetry proves — the NEGATION.** Under (i) `μ` isoperimetric / bounded density `U_c`,
  and (ii) a classifier of nonzero error or bounded complexity, the defect set has measure
  `μ(E_ε) ≥ 1 − exp(−Ω(d ε²)) → 1` (Gilmer Thm 5.1 as the error–robustness tradeoff; Shafahi Thm 1–2;
  Fawzi Thm). The exceptional-input family is **dense** (measure `→ 1`, not `→ 0`), **model-independent**
  (hence *unclassified* — it is not a structured subvariety but a generic near-boundary shell), and
  **unbounded in effect** (`r(x) = O(1/√d)`, shrinking with dimension). Every clause of the
  sparse-classified-bounded requirement is violated.
- **Status.** [PROVED FALSE] under the stated measure+model assumptions; [CONDITIONAL] on those
  assumptions (see §2.4).

### 2.4 Where the parallel is imperfect — head-on

Three imperfections; each is stated, and what would have to be proved to close it is named [DERIV]:

1. **Input space vs parameter space (resolved by the axis correction, §2.1).** The rigorous
   dichotomy is input-axis on both sides. The residual imperfection: the crystal's input-axis control
   (§2.2) is itself partly C1-conjectural asymptotically, whereas the glass's input-axis *failure*
   (§2.3) is proved outright. So the dichotomy is *"proved-failure (glass) vs proved-at-scale +
   conjectural-asymptotically (crystal)"* — clean at reachable scale, and asymptotically it rests on
   C1 for the crystal half. **To close:** prove C1 (the paper's standing conjecture).

2. **Measure vs worst-case — and it cuts in the crystal's favor.** The crystal's `Λ_max` is a
   *worst-case* max over words; the isoperimetry results are *measure* statements (the *typical* `x`
   is vulnerable). These **compound against the glass**: the glass fails even the weaker
   average/typical version (`μ(E_ε)→1`), a fortiori the worst case, while the crystal controls even
   the worst case. So the measure-vs-worst-case gap does not rescue the glass — it deepens the
   dichotomy. **No gap to close here;** the note is that the two sides are not measured by identical
   functionals, and the crystal is being held to the *stronger* standard.

3. **The Bubeck–Sellke escape — the glass may yet self-average (§1.4).** The isoperimetry
   inevitability bounds assume a classifier of bounded complexity / nonzero error / bounded density.
   The law of robustness says an `O(1)`-Lipschitz interpolator (which *would* make `E_ε` sparse:
   `r(x) ≥ margin/Lip = Ω(1)`, not `O(1/√d)`) is *permitted* — but only at `p ≳ nd`. A wide-enough
   glass with zero error escapes Gilmer (vacuous at `μ(E)=0`) and is allowed by Bubeck–Sellke. **To
   close (the settling question, §4):** show either that `p = Õ(nd)` interpolation with `O(1)`
   Lipschitz constant is *achievable* at realistic scale on real data (dichotomy has an escape — some
   glasses self-average over inputs), or that it is *not* (necessary→sufficient gap fails; the
   dichotomy is unconditional in practice).

---

## 3. Randomized smoothing as annealed certification

### 3.1 The mapping onto the quenched/annealed dictionary [ANALOGY-PRECISE]

Canon (`paper_terminology_policy.md` §2d; `lit_sweep26_self_averaging.md` §A1): *annealed* averages
the disorder inside the observable (`log 𝔼Z`); *quenched* fixes the disorder and reads the observable
(`𝔼 log Z`). Randomized smoothing is exactly the annealed operation applied to a classifier over a
Gaussian noise disorder:

| smoothing object | disorder role | quenched/annealed |
|---|---|---|
| base classifier `f(x)` | disorder `ε` fixed at `0` | **quenched** classifier |
| noise `ε ∼ 𝒩(0,σ²I)` | the averaging ensemble | the annealing bath |
| smoothed `g(x)=argmax_c P(f(x+ε)=c)` | disorder averaged *inside* the decision | **annealed** classifier |
| certified radius `R=(σ/2)(Φ⁻¹(p_A)−Φ⁻¹(p_B))` | — | a lower bound on the *annealed* object's robustness |

**The certificate is about `g` (annealed), never about `f` (quenched)** [VERIFIED at source, §1.5].
Cohen–Rosenfeld–Kolter do not make the quenched classifier robust; they *change the certified object*
to its annealed average. In the corpus's terms: smoothing pays for a robustness certificate by moving
from `𝔼log Z` to `log 𝔼Z`.

### 3.2 The single-isoperimetry point (the precise, non-obvious content) [DERIV]

The same **Gaussian isoperimetric inequality** appears on both sides of the dichotomy:

- as an **upper** bound on the *quenched* classifier's robustness — the inevitability theorems
  (Fawzi §1.3, Shafahi-cube §1.2, and the `Φ⁻¹` of Gilmer §1.1 are all Gaussian/spherical isoperimetry);
- as a **lower** bound (certificate) on the *annealed* classifier's robustness — Cohen's `R` via
  Neyman–Pearson on Gaussians (§1.5).

Smoothing does not *beat* isoperimetry; it *uses* the very inequality that dooms the quenched
classifier to certify the annealed one. That the inverse-Gaussian-CDF `Φ⁻¹` is literally the shared
symbol — `d(E) ≤ O(Φ⁻¹(p)/√n)` (quenched upper bound, Gilmer) and `R=(σ/2)(Φ⁻¹(p_A)−Φ⁻¹(p_B))`
(annealed lower bound, Cohen) — is not a coincidence: they are the two faces of one isoperimetric
profile. This is the cleanest instance in the whole glass reading of the annealed/quenched split
being *the same object twice*, exactly as `fiat_shamir_quench.md` found for the FS energy barrier.

### 3.3 The "melting curve" verdict — rejected for the formula, admitted for the family [DERIV]

The task asks whether the certified-radius formula is faithfully an "annealed melting curve." I
**reject the phrase for the formula itself** and admit a weaker reading:

- **Reject:** the corpus's *melting curve* is a **phase boundary in the disorder** — the freezing
  threshold in the prime `𝔭` where the arithmetic structure crystallizes (`glass_reading_of_self_averaging.md`
  §2). Cohen's `R` is not a phase boundary; it is an **order-parameter certificate** (a lower bound on
  a robustness order parameter) at fixed disorder. Calling the formula a melting curve would conflate a
  certificate with a phase transition.
- **Admit:** the one-parameter *family* `{g_σ}` indexed by the smoothing width `σ` (a
  temperature-like annealing-bath width) traces a genuine **robustness-vs-temperature tradeoff curve**:
  `R(σ)` grows with `σ` while the base accuracy `p_A(σ)` degrades, giving an interior optimum. That
  curve is melting-curve-*shaped* (an order parameter vs a temperature, with a transition-like
  optimum), and one may say "smoothing traces an annealed robustness curve in the smoothing
  temperature `σ`" — but it is a *different* curve from the arithmetic melting curve (order parameter
  vs smoothing temperature, not structure vs disorder), and the two must not be identified. Net:
  **"annealed certification" faithful and adopted; "annealed melting curve" only as a flagged
  robustness-temperature analogy, never as a name for `R`.**

---

## 4. Verdict: theorem-grade? the settling question; placement

### 4.1 Is the dichotomy theorem-grade? [DERIV]

**Yes, as a conditional statement on the input axis, with citable results on both sides:**

- Glass side — [PROVED] under stated assumptions: Gilmer Thm 5.1 (uniform sphere, error–robustness
  tradeoff), Shafahi Thm 1–2 (bounded-density sphere/cube), Fawzi Thm (smooth generative manifold),
  Bubeck–Sellke (the `p≲n` non-robustness regime). Each is a real theorem with a real assumption
  (isoperimetric / bounded-density data, bounded-complexity or nonzero-error model). The
  exceptional-input family is *dense, model-independent, `O(1/√d)`-shallow* — violating every clause
  of sparse/classified/bounded.
- Crystal side — [PROVED at reachable scale] (delineation + condensate enumeration + census,
  `adversarial_parameter_mining.md`) and [C1-conjectural] asymptotically. The exceptional-input family
  is *sparse, exactly classified, `Λ_max=2`-bounded, un-minable*.

**Two honest qualifiers keep it from being unconditional:** (a) the glass failure is *conditional* on
non-concentrated data — real image data may sit on a low-dimensional manifold (large `U_c`), where the
inevitability bounds weaken; (b) the Bubeck–Sellke escape at `p ≳ nd` is open. So the *unconditional*
claim "no glass can ever self-average over inputs" is **not** theorem-grade — it is exactly the open
question below. The *conditional* dichotomy "under isoperimetric data and sub-`nd` parametrization,
crystal defects are sparse and glass defects are dense" **is** theorem-grade.

### 4.2 The single open question that would settle it [OPEN]

> **Does the Bubeck–Sellke law of robustness permit a sparse-exceptional-input regime at realistic
> scale?** Equivalently: is there a (data distribution, architecture) at realistic `(n, d, p)` with
> `p = Õ(nd)` that interpolates real data with an `O(1)` Lipschitz constant and near-zero error — so
> that the isoperimetry inevitability bounds go vacuous (`μ(E)→0` kills Gilmer; `Lip=O(1)` gives
> `r(x)=Ω(1)`, not `O(1/√d)`) and the input-defect family becomes sparse, classified, bounded?

The law supplies the *necessary* half (`Lip ≥ Ω̃(√(nd/p))`, so robustness *demands* `p ≳ nd`); the
open content is the *sufficient* half — whether reaching `p ≳ nd` on real data *delivers* the sparse
regime, or whether a second obstruction (data concentration, optimization, the necessary→sufficient
gap) keeps adversarial examples dense even there. Settling it decides whether the glass self-averaging
failure is a *universality-class* fact (no glass escapes) or a *scale* fact (wide-enough glasses
crystallize their input behavior) — and it is the precise technical form of the alignment/robustness
question `glass_processor.md` poses ("does the glass self-average?").

### 4.3 Placement [DERIV]

**Sequel material, with one Appendix-B remark harvestable now.** The theorem-grade content — the
annealed-certification mapping (§3, `[ANALOGY-PRECISE]`) and the two parallel input-axis statements
(§2) — is a precise, cited robustness-lens analogy in exactly the register the corpus already admits
for `fiat_shamir_quench.md`: Appendix B, no new statement about `μ_n`, transporting no technique. It
earns a *single remark* pairing the crystal's input-defect sparsity (delineation) with the glass's
input-defect density (isoperimetry), plus the observation that randomized smoothing certifies the
annealed classifier via the same isoperimetry that dooms the quenched one. The full program (glass
processor, glass-core/crystal-shell certification, the recrystallization compiler of
`glass_processor.md`) is **sequel material** — it is a research agenda, not a lemma about smooth
domains, and the settling question (§4.2) is open. Recommendation: one Appendix-B remark now; the rest
carried to the sequel note, gated on progress on §4.2.

---

## 5. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Gilmer Thm 5.1: any sphere model, `d(E) ≤ O(Φ⁻¹(p)/√n)`; spherical isoperimetry (FLM 1977); uniform measure; vacuous at `μ(E)→0` | [VERIFIED at source] |
| 2 | Shafahi Thm 1 (sphere): `≥ 1 − V_c(π/8)^{1/2}exp(−(n−1)ε²/2)`; Thm 2 cube; bounded density `U_c`; Lévy isoperimetry; escape = concentrated data | [VERIFIED at source] |
| 3 | Fawzi: `P(r_in≤η) ≥ 1 − √(π/2)exp(−ω⁻¹(η)²/2)`, `x=g(z)`, `z∼𝒩(0,I_d)`; Gaussian isoperimetry; classifier-independent; `d≫L²` | [VERIFIED at source] |
| 4 | Bubeck–Sellke: `Lip(f) ≥ Ω̃((ε/σ)√(nd/p))`; `c`-isoperimetry Def 1.1; `O(1)`-Lipschitz ⟹ `p≳nd`; NECESSARY not sufficient; escape at `p≈nd` | [VERIFIED at source] |
| 5 | Cohen Thm 1: `g=argmax_c P(f(x+ε)=c)`, `R=(σ/2)(Φ⁻¹(p_A)−Φ⁻¹(p_B))`; Neyman–Pearson/Gaussian; certifies `g` (annealed), not `f` | [VERIFIED at source] |
| 6 | `glass_processor.md` compares crystal parameter-axis defects (exceptional primes) to glass input-axis defects (adversarial) — different axes; rigorous dichotomy is input-axis on both sides | [DERIV] |
| 7 | C1-crystal (input axis): condensate sparse/classified, gas `O(1)`, `Λ_max=2` — PROVED at `n=32`, C1-conjectural asymptotically | [PROVED at reachable scale] + [C1-conjectural] |
| 8 | C1-glass (input axis): `μ(E_ε) ≥ 1−exp(−Ω(dε²))→1`, dense/model-independent/`O(1/√d)` — violates sparse-classified-bounded | [PROVED FALSE, under isoperimetry] |
| 9 | measure-vs-worst-case cuts in crystal's favor: glass fails even the typical version, crystal controls the worst case | [DERIV] |
| 10 | randomized smoothing = annealed certification; certifies `g` (`log𝔼Z`) not `f` (`𝔼log Z`) | [ANALOGY-PRECISE] |
| 11 | same Gaussian isoperimetry: upper-bounds quenched robustness (inevitability) AND lower-bounds annealed robustness (certificate); shared `Φ⁻¹` | [DERIV] |
| 12 | "annealed certification" adopted; "annealed melting curve" rejected for the formula, admitted only as a σ-family robustness-temperature analogy | [DERIV] |
| 13 | dichotomy theorem-grade as CONDITIONAL (input axis); unconditional "no glass self-averages" is OPEN | [DERIV] |
| 14 | settling question: does Bubeck–Sellke permit a sparse-exceptional-input regime at realistic scale (`p=Õ(nd)`, `O(1)`-Lipschitz, zero error)? | [OPEN] |
| 15 | placement: one Appendix-B remark now (annealed mapping + parallel statements); glass processor / recrystallization compiler = sequel | [DERIV] |

## Sources (this session, verified at source via ar5iv full text)
- Gilmer, Metz, Faghri, Schoenholz, Raghu, Wattenberg, Goodfellow, *Adversarial Spheres*, ICLR 2018 workshop, arXiv:1801.02774.
- Shafahi, Huang, Studer, Feizi, Goldstein, *Are adversarial examples inevitable?*, ICLR 2019, arXiv:1809.02104.
- Fawzi, Moosavi-Dezfooli, Frossard, Soatto, *Adversarial vulnerability for any classifier*, NeurIPS 2018, arXiv:1802.08686. (Ancestor: Fawzi, Moosavi-Dezfooli, Frossard, *Robustness of classifiers: from adversarial to random noise*, NeurIPS 2016.)
- Bubeck, Sellke, *A Universal Law of Robustness via Isoperimetry*, NeurIPS 2021 (outstanding paper), J. ACM 2023, arXiv:2105.12806. (Follow-up: Wu et al., *A Law of Robustness beyond Isoperimetry*, ICML 2023.)
- Cohen, Rosenfeld, Kolter, *Certified Adversarial Robustness via Randomized Smoothing*, ICML 2019, arXiv:1902.02918.
</content>
