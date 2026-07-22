# Diamantane as a two-part MDL code, and its place in the Kolmogorov landscape

*2026-07-22, research agent (IT/Kolmogorov register). Charge: read Diamantane's output as a
literal Rissanen two-part code and locate it in the Kolmogorov-complexity landscape (structure
function, sophistication, logical depth), against the actual literature. Terminology precedence:
science-general + information theory FIRST (Amendment 4), so this note lives at the top of the
precedence ladder and uses the standard IT terms without apology. Grounded in and not contradicting:
`it_lens_for_fri_starks.md` §3.3 (the incompressibility lens), `SESSION_2026-07-22_dialogue_captures.md`
§1 (the honest compression comparison — Diamantane does NOT beat entropy, it pays an opacity price
≈2), `crystal_lessons_optimality.md` lesson 1 (ground state = O(1) description). Canon terms per
`paper_terminology_policy.md` Amendments 1–6 and `paper_scoping.md` §0.*

*Tag key: [VERIFIED source] = definition confirmed this session against the cited literature;
[ANALOGY] = a faithful correspondence we assert, not a theorem; [OPEN] = a gap or a claim not yet
established; [VERIFIED corpus] = re-used from an in-repo audit. Diamantane = the lossless compressor
of §9.1, `M ↦ E_w(M) + condensate index` (Amendment 5).*

---

## 0. VERDICT (read first)

**What the MDL reading is now: a PRECISE ANALOGY, correct at the level of the decomposition and
sharp about its own limits — neither a new theorem nor an empty re-dressing.** Specifically:

1. **The two-part identification is exact and citable.** Diamantane's output *is* a Rissanen (1978)
   crude two-part code: the **condensate index is the model `L(M)`**, the **syndromes are the
   data-given-model `L(D|M)`**. This is faithful to Rissanen's own definition, not a loose metaphor.
   [VERIFIED source + ANALOGY]

2. **The single strongest citable connection** is the pairing of two established results:
   (a) the information crystal sits at the **sophistication `= O(1)`** / minimal-sufficient-statistic
   corner of the **Vereshchagin–Vitányi Kolmogorov structure function** — its structure function
   reaches the sufficiency line at model complexity `O(1)` (this is `crystal_lessons` lesson 1 stated
   in the standard IT object); and (b) the gap between Diamantane's length and the source entropy —
   the **opacity price** — is the **cost of linearity**, citable to **Ancheta's syndrome-source-coding**
   (linear/syndrome source codes achieve entropy for the *matched symmetric* source; a fixed universal
   linear syndrome map on a mismatched sparse `𝔽_p` source pays a bounded rate premium). This turns
   "opacity price" from ours-alone into a statement with a literature home.

3. **Theorem-shape status: NOT a theorem.** The candidate "structure function drops to its floor at
   `O(1)`, all remaining bits random (the gas)" is the *right shape* but is exactly as unprovable as
   the structure function is uncomputable, and its "all remaining bits random" half **is Conjecture C1**
   (arithmetic self-averaging). The MDL framing relocates C1 into a named landscape; it does **not**
   supply proof leverage — it inherits the `it_lens` §2 barrier (IT delimits, cannot decide the interior).

4. **Bennett's logical depth is the wrong axis, and its wrongness is itself the confirmation of the
   name.** Bennett's own two canonical *shallow* (low-depth) objects are the **perfect crystal** and
   the **gas** — precisely the corpus's condensate/gas two-fluid split. Depth does not separate the
   crystal from noise; **sophistication / the structure function does.** [VERIFIED source]

5. **Paper placement.** One measured paragraph earns §9.1 (Diamantane beside Shannon AND Kolmogorov):
   the two-part identification + sophistication-`O(1)` + opacity-price-as-cost-of-linearity. The
   tag-by-tag ledger, the NML non-counterpart, the logical-depth discussion, and the structure-function
   plateau picture of C1 go to **Appendix B**. DRAFT paragraph in §5 below.

---

## 1. The object, in the standard IT frame

Diamantane compresses a **`w`-sparse configuration** — in the melting-curve regime (`log p ≫ log n`)
the honest source model is a `w`-sparse *vector* over `𝔽_p`: `w` positions in `[n]` and `w` nonzero
values in `𝔽_p^×` (`SESSION_2026-07-22_dialogue_captures.md` §1). Its output has two parts:

```
   Diamantane(M)  =  [ condensate index ]  +  [ E_w(M) ]
                  =  [   O(1) bits      ]  +  [ 2w · log₂ p bits ]
                        the MODEL              the DATA-GIVEN-MODEL
```

- **Condensate index (model).** Which structured stratum `M` belongs to: which coset-exchange class
  / which pattern of full `μ_{d₀}`-cosets. Because a perfect crystal is *unit cell + lattice rule*
  (`crystal_lessons` lesson 1), this selector is `O(1)` — it does not grow with `n`. It is the
  ground-state descriptor. [VERIFIED corpus: crystal_lessons lesson 1]
- **Syndromes (data-given-model).** The `2w` power sums `E_w(M) = (p_1,…,p_{2w})`, each an element of
  `𝔽_p`, so `2w·log₂ p` bits. `2w` (not `w`) because reconstructing `w` (position,value) pairs needs
  both an error-*locator* and an error-*evaluator* — designed distance `2w+1`, textbook BCH/RS
  (Berlekamp–Massey / Peterson). [VERIFIED corpus + STANDARD textbook]

The source entropy is `H ≈ w·log₂ p` in that regime; Diamantane emits `≈ 2w·log₂ p`. **The factor ≈2
is the opacity price** (`dialogue_captures` §1: measured 5–11× at deployment points where `log p` is
not yet ≫ `log n`; → 2 asymptotically; the route from 2 toward 1 is the `v=1` half-threshold law,
conditional on C1). This note must not, and does not, claim Diamantane beats the entropy floor.

---

## 2. The classical notions, each against its source

For each notion: the source definition [VERIFIED source], then Diamantane's counterpart [ANALOGY]
with its honesty caveat.

### 2.1 Rissanen two-part codes (MDL) — the clean hit

**Source (Rissanen 1978, "Modeling by shortest data description").** The crude two-part MDL code
length is `L(M) + L(D|M)`: the description length of the model plus the length of the data *encoded
with the help of the model*; the best hypothesis minimizes the sum. [VERIFIED source: Scholarpedia
"Minimum description length"; Wikipedia MDL — "L(M) + L(D|M)", Rissanen inspired by Solomonoff–
Kolmogorov–Chaitin.]

**Diamantane's counterpart.** Exact: condensate index `= L(M)`, syndromes `= L(D|M)`. [ANALOGY, strong]
Two honesty caveats that keep it faithful:
- Diamantane is a **crude** two-part code (an explicit model index + an explicit data code), *not* a
  refined/one-part MDL (see 2.2). That is a feature: the paper *wants* the model made explicit (it is
  the committed layer for Crystalline), and crude two-part MDL is exactly "model made explicit."
- `L(D|M) = 2w·log₂ p` is **not** the minimal `K(D|M)`; it is ≈ 2× it. So Diamantane is the minimal
  code *in the restricted class* {explicit model index, linear syndrome data map}, not the minimal
  two-part code überhaupt. The excess is the opacity price (2.5). **This is the single most important
  fidelity caveat in the note** and must survive into the paper.

### 2.2 Refined MDL / NML — Diamantane has NO counterpart, and that is the right answer

**Source.** Refined MDL replaces the two explicit parts by a single **normalized maximum likelihood
(NML)** code whose length is `−log P_NML`, carrying a **parametric complexity** term `COMP(𝓜) =
log Σ_y P(y | θ̂(y))` (the model's stochastic-complexity "volume"). NML is one of the four ways to
build a universal model (two-part, Bayes, predictive, NML). [VERIFIED source: Scholarpedia MDL;
Grünwald.]

**Diamantane's counterpart: none, deliberately.** [OPEN/none — and this is correct] Diamantane keeps
the two parts *separated and explicit* because the model part must be a committable object (the layer)
and the data part must be a *decoder input* (robustness: it IS a decoder; corruption below the melting
curve is corrected for free — `dialogue_captures` §1). NML would fold both into an opaque single stream
and destroy exactly the linearity/robustness/composability that is Diamantane's entire reason to exist
over an entropy coder. **Report:** do not claim an NML reading; claim the two-part reading and note NML
is the road not taken for principled (composability) reasons.

### 2.3 Kolmogorov structure function — where the crystal lives

**Source (Kolmogorov; Vereshchagin–Vitányi 2004, "Kolmogorov's structure functions and model
selection", IEEE-IT 50(12)).** For a finite string `x`,
```
   h_x(α)  =  min_S { log |S| : x ∈ S, K(S) ≤ α },
```
the least log-cardinality of a finite set (model) containing `x` among models of Kolmogorov complexity
`≤ α`. It is non-increasing in `α`. The **sufficiency line** is `L(α) = K(x) − α`; one always has
`α + h_x(α) ≥ K(x) − O(log)`, and a model is a **(minimal) sufficient statistic** when the two-part
length `K(S) + log|S|` reaches `K(x)` (the structure function touches the sufficiency line). Minimizing
the two-part / data-to-model code over models of bounded complexity always yields a best-fit model
(the "vindication of Kolmogorov's proposal"). [VERIFIED source: structure.pdf abstract; Vereshchagin–
Vitányi; ies snippets; formula form STANDARD/textbook.]

**Diamantane's counterpart.** [ANALOGY] The information crystal is an object whose structure function
**reaches the sufficiency line at `α = O(1)`**: there is a model of complexity `O(1)` — the condensate
/ lattice descriptor — that already captures all the structure, so `h_x` drops to `≈ K(x) − O(1)` at
`α = O(1)` and stays on the line thereafter. In the two-term picture of `THE_FORMULA.md`, `h_x` is the
**invisible-entropy / residual** content that no larger *explicit* model removes. Caveat: `x` here is a
finite `μ_n`-configuration, so "`K`" is the concrete finite description length in the coset language,
not literal (uncomputable) `K` — the same discipline `it_lens` §3.3 imposes on the incompressibility
lens. The correspondence is a *reading that predicts phenomenology* (the counting-generic diagnosis),
not a technique.

### 2.4 Sophistication (Koppel 1987; Vitányi, "Meaningful Information" 2006) — the theorem-shape

**Source.** Sophistication is the complexity of the *simplest model* achieving a (near-)minimal
two-part description: `soph_c(x) = min { K(S) : x ∈ S, K(S) + log|S| ≤ K(x) + c }` — the model-complexity
`K(S)` of a minimal sufficient statistic; it "captures the amount of structured, meaningful information."
Uncomputable. [VERIFIED source: Vitányi "Meaningful Information"; Koppel 1987; Antunes–Fortnow
"Sophistication revisited" — the min-K(S)-among-sufficient-statistics form.]

**Diamantane's counterpart — the candidate theorem-shape.** [ANALOGY, with an explicit rigor gap]
> **The information crystal has sophistication `O(1)`: its minimal sufficient statistic is the
> condensate index (the lattice ground state), and all remaining bits are incompressible (the gas).**

This is the crisp Kolmogorov-side statement of `crystal_lessons` lesson 1 + `it_lens` §3.3. Two honest
qualifications, both load-bearing:
- **Sophistication `O(1)` alone does not distinguish the crystal from a random string** — a Martin-Löf
  random string *also* has sophistication `O(1)` (its sufficient statistic is the trivial full set,
  `K = O(1)`). What separates them is *which* end: the random string's `O(1)` model is the trivial one
  (`log|S| = K(x) = n`, all data); the crystal's `O(1)` model is a **non-trivial lattice** and its
  `log|S|` (the syndrome content) is strictly smaller than the ambient. So the precise claim is "`O(1)`
  sophistication with a **non-trivial** ground-state model," i.e. the crystal is the *organized* `O(1)`-
  sophistication object, the gas the *random* one — both low-sophistication, differing by whether the
  model is trivial. (This is the Bennett point, 2.6, in structure-function dress.)
- **"All remaining bits incompressible" is Conjecture C1.** The gas being random-with-no-third-structure
  is precisely `THE_FORMULA.md` (R★) "there is no third term" = arithmetic self-averaging. So the
  theorem-shape is *conditional on C1*, and stating it unconditionally would contradict the corpus.
  **This is where the residue correctly lives** (`crystal_lessons` closing caveat).

### 2.5 The opacity price = the cost of linearity (the citable IT tradeoff)

**The question posed in the charge:** is the gap between Diamantane's length and the source entropy a
*known* IT tradeoff, making "opacity price" citable rather than ours-alone?

**Answer: yes, via syndrome-source-coding.** [VERIFIED source + ANALOGY]
- **Source (Ancheta 1976, "Syndrome-source-coding and its universal generalization," NASA/Notre Dame;
  IEEE-IT).** A source sequence is treated as an error pattern; its **syndrome** under a linear code is
  the compressed data. Syndrome-source-coding achieves "compressed digits per source digit arbitrarily
  close to the **entropy of a binary memoryless source**." Linear (syndrome) encoding achieving the
  source entropy is the matched-source case. [VERIFIED source: NTRS 19750019702 abstract; the
  syndrome-entropy line.]
- **The transport, honestly labelled.** Diamantane *is* syndrome coding: `E_w` is the syndrome map of
  the split narrow-sense BCH/RS code with defining set `{g^0,…,g^{2w}}`, and the sparse `M` is the
  "error pattern." Syndrome coding meets entropy when the code's coset-leader statistics **match** the
  source (the symmetric / BSC-matched case). Diamantane's syndrome map is **fixed and universal** (it is
  the FFT-friendly RS map, chosen for the domain, not tuned to the sparse-`𝔽_p` source), so it is
  *mismatched* and pays a bounded rate premium — the ≈2. [ANALOGY: the binary-symmetric-optimality is
  [VERIFIED source]; the exact factor-2 for the `𝔽_p` sparse source is the `2w`-syndromes-for-`w`-errors
  count [VERIFIED corpus], and the identification "premium = mismatch/linearity cost" is [ANALOGY].]
- **Net citable statement (paper-ready):** *linear syndrome source codes achieve the source entropy
  only for the matched (symmetric) source (Ancheta); Diamantane's fixed universal syndrome map on a
  mismatched sparse source pays the resulting linearity premium — this is the opacity price ≈ log n / 2H,
  and C1 is the statement that no price beyond it is owed.* [OPEN] The general theorem "a universal
  linear source code on an asymmetric `𝔽_p` source is bounded away from entropy by exactly the
  locator/evaluator factor" we did not find stated in this form; label the exact-factor claim [OPEN],
  cite Ancheta for the direction and the matched-case optimality only.

### 2.6 Bennett's logical depth — the apt near-miss that confirms the name

**Source (Bennett 1988/1995, "Logical Depth and Physical Complexity").** The `b`-significant logical
depth of `x` is the time a universal machine needs to generate `x` from a program at most `b` bits
longer than minimal — depth measures the *computation* buried in the object, not its size. Bennett's
canonical **trivially shallow** objects are the **random sequence, the string of zeros, the perfect
crystal, and the gas**; depth lives *between* order and randomness (the human body, the digits of π).
Slow-growth law: deep objects cannot be made quickly from shallow ones. [VERIFIED source: Bennett,
"Logical Depth and Physical Complexity"; the perfect-crystal-and-gas-are-shallow example is Bennett's own.]

**Diamantane's counterpart.** [VERIFIED source + ANALOGY] Diamantane's object is **logically shallow**:
the decode from (condensate index + syndromes) is polynomial-time (Berlekamp–Massey), so the object is
produced fast from its near-minimal program — low depth. This is *consistent and apt*: Bennett names the
perfect crystal **and** the gas as his two shallow examples, which are **exactly the corpus's condensate
and gas**. The moral for the paper: **logical depth does not separate the crystal from noise** — both are
shallow — so depth is the wrong axis; the separating axis is **sophistication / the structure function**
(2.3–2.4), where the crystal (non-trivial `O(1)` model) and the gas (trivial `O(1)` model) sit at the
*same low sophistication but opposite triviality*. The name "information crystal" is thus vindicated by
Bennett's own vocabulary, and the reason we reach for structure function rather than depth is precisely
Bennett's own classification.

---

## 3. The C1 connection in MDL terms

**"Shannon-optimal ⟺ C1", restated.** In MDL language: *the two-part model class is complete — no
third part of the code is missing.* Diamantane's code has a model part (condensate index) and a data
part (syndromes); "Shannon-optimal" means the data part, up to the opacity price, is the incompressible
residue — there is **no third code part** a better model would add. This is `THE_FORMULA.md` (R★) "there
is no third term" written in the register of codes: term 1 (capacity) and term 2 (invisible entropy) are
the *only* two contributions to `L(D|M)`; a "third term" would be a model of intermediate complexity
that shortens the data — i.e. a **dip in the structure function below the two-term envelope**, i.e. a
sufficient statistic that is *not* at `O(1)`. [ANALOGY]

**Does the structure-function framing add anything precise, or is it re-dressing? — Honest answer.**
It is a **re-dressing that buys a landscape position and a named question-type, but no proof power.**
Precisely:
- **What it genuinely adds (keep):** it *types* the conjecture. C1 becomes "the information crystal's
  Kolmogorov structure function has **no intermediate plateau** between `α = O(1)` (the ground-state
  model) and `α = K(x)` (the trivial model)" — the minimal sufficient statistic is at `O(1)` and there
  is no better-fitting model of intermediate complexity. That is a **standard model-selection question**
  (Vereshchagin–Vitányi), so C1 is placed in a recognized landscape rather than being sui generis — a
  real expository and prior-art gain (`paper_scoping.md` §3.2 already notes the *counting/average* form
  has no classical home; the structure-function form gives it a classical *frame* without claiming a
  classical *theorem*). [ANALOGY — expository]
- **What it does not add (be honest):** no technique. The structure function is as uncomputable as `K`;
  the "no intermediate plateau" statement inherits the `it_lens` §2 barrier verbatim (a distributional/
  individual-complexity object cannot be forced by entropy alone; the interior is arithmetic). It does
  **not** move C1 from conjecture toward theorem, and the paper must not suggest it does. The framing is
  a better *coordinate system*, not a *lever*.

**Ruling:** state the structure-function framing once, as the classical coordinate system for C1, and
immediately mark that it re-expresses rather than advances the conjecture. That honesty is itself in the
paper's declarative style.

---

## 4. Ledger of claims

| # | claim | tag |
|---|---|---|
| 1 | Rissanen two-part code = `L(M)+L(D|M)`, model + data-given-model | [VERIFIED source] |
| 2 | Diamantane = crude two-part MDL: condensate index = `L(M)`, syndromes = `L(D|M)` | [ANALOGY] |
| 3 | `L(D|M)=2w log₂p` is ≈2× minimal `K(D|M)`; Diamantane is minimal only in the linear/explicit class | [VERIFIED corpus + ANALOGY] |
| 4 | NML/refined MDL: single-part, parametric complexity `COMP`; Diamantane has no NML counterpart, by design (composability) | [VERIFIED source; counterpart OPEN/none — correct] |
| 5 | Structure function `h_x(α)=min{log|S|:x∈S,K(S)≤α}`; sufficiency line `K(x)−α`; sufficient statistic touches it | [VERIFIED source] |
| 6 | Crystal's `h_x` reaches the sufficiency line at `α=O(1)` (finite-description sense) | [ANALOGY] |
| 7 | Sophistication `= min K(S)` among (near-)minimal sufficient statistics (Koppel; Vitányi) | [VERIFIED source] |
| 8 | Crystal has sophistication `O(1)` with a **non-trivial** ground-state model; "remaining bits random" **is C1** | [ANALOGY, conditional on C1] |
| 9 | Opacity price = cost of linearity; syndrome coding meets entropy only for the matched/symmetric source (Ancheta) | [VERIFIED source (direction) + ANALOGY (transport); exact factor OPEN] |
| 10 | Bennett logical depth: crystal AND gas are his own canonical *shallow* examples; depth is the wrong separating axis | [VERIFIED source] |
| 11 | "Shannon-optimal ⟺ C1" = "no third code part" = no intermediate plateau in the structure function | [ANALOGY] |
| 12 | Structure-function framing types C1 in the Vereshchagin–Vitányi landscape but adds no proof power (inherits the it_lens §2 barrier) | [ANALOGY — expository; honest] |

---

## 5. Paper placement + DRAFT §9.1 paragraph

**Ruling.** §9.1 foundations gets **one paragraph** placing Diamantane beside Shannon and Kolmogorov in
the classical register: the two-part identification (Rissanen), sophistication `O(1)` (Kolmogorov /
Vereshchagin–Vitányi), and the opacity price as the cost of linearity (Ancheta). Everything else —
the tag-by-tag ledger (§4), the NML non-counterpart (2.2), the logical-depth discussion (2.6), and the
structure-function *plateau* picture of C1 (§3) — goes to **Appendix B** (the analogy ledger already
scoped in `paper_scoping.md` §4.4). The §9.1 paragraph asserts only [VERIFIED source] definitions and the
[ANALOGY] identifications, never the C1-conditional theorem-shape as fact.

**DRAFT — §9.1 paragraph (classical style; measured, declarative; final inclusion is the writer's call):**

> Diamantane's output is a two-part code in the exact sense of Rissanen: a model part — the condensate
> index, of constant length — followed by the data given the model — the `2w` syndromes. Read against
> Shannon, the code does not beat the source entropy; the `w`-sparse configuration carries about
> `w\log_2 p` bits and Diamantane emits about `2w\log_2 p`, a bounded premium we call the opacity price.
> That premium is the cost of linearity: a syndrome source code (Ancheta) attains the source entropy only
> for the source its coset structure matches, and Diamantane's syndrome map is the fixed, domain-forced
> Reed–Solomon map rather than one tuned to the source. Read against Kolmogorov, the same decomposition
> is a statement about the object rather than the coder: the information crystal is a string whose model
> part is of constant complexity, so its Kolmogorov structure function reaches the sufficiency line at
> model complexity `O(1)` — the crystal has sophistication `O(1)`, its minimal sufficient statistic being
> the lattice ground state and its residual bits carrying no further structure that a larger explicit
> model would remove. The two readings meet where the paper's conjecture sits: that the residual bits
> carry no further structure is precisely arithmetic self-averaging, and the assertion that the two-part
> code is complete — that no third part is missing — is that conjecture in the language of codes. (Logical
> depth, by contrast, does not separate this object from noise: a perfect crystal and a random gas are
> Bennett's two examples of trivially shallow objects alike, which is why the discriminating coordinate
> here is sophistication, not depth. The point is developed in Appendix B.)

---

## 6. Caveats and non-claims

- **Does not contradict `dialogue_captures` §1:** Diamantane does not beat entropy; the opacity price is
  real and ≈2 asymptotically; only the model part is `O(1)`, the data part is ≈2× the incompressible core.
- **The sophistication-`O(1)` theorem-shape is conditional on C1** and is stated as such; unconditionally
  it is the wrong claim (its "remaining bits random" half is the open conjecture).
- **The structure-function framing is a coordinate system, not a lever** (§3) — it inherits `it_lens` §2's
  delimit-cannot-decide barrier and must never be presented as advancing C1.
- **Exact-factor cost-of-linearity is [OPEN]:** Ancheta is cited for the matched-source optimality and the
  syndrome-coding direction; the claim that a universal linear `𝔽_p` map is bounded from entropy by
  exactly the locator/evaluator factor 2 is not sourced in that form.
- **Not re-fetched (PDF binaries did not parse via the fetch tool):** the exact displayed formulas in
  Vereshchagin–Vitányi and Bennett are STANDARD/textbook and confirmed at the prose/abstract level this
  session; a source re-audit of the displayed `h_x`, sufficiency-line, and sophistication formulas is a
  cheap follow-up if the writer wants formula-level [VERIFIED source] rather than definition-level.
