# EXTERNAL LEVERAGE SWEEP — do M1–M6 contribute anything outside the prize?

**2026-08-16.** Companion to `notes/SUBAGENT_LISTDECODING_SWEEP_20260816.md`. Charge: for each of
the programme's six general-purpose tools, find the closest existing result and say plainly whether
ours is new, known, or subsumed. Same tags: **[THM]** = in a named source, **[DERIV]** = derived
here, **[MEASURED]** = computed here, **[UNVERIFIED]** = could not check at source.

> **Verdict up front.** Two are **known results with citations** (M1, M3) — one of them subsumed by a
> stronger published *iff*. One has a **known mechanism** (M4). One is **not algorithmically useful**
> and I can say exactly why (M5). One is a **real but modest improvement** inside an existing
> construction line (M6). **Only M2 looks like a genuine open contribution**, and it needs a
> normalisation correction before it is even well-posed.

**Ranked, most-likely-a-contribution first: M2 > M6 > M4 > M5 > M1 ≈ M3.**

| | claim | verdict | closest existing result |
|---|---|---|---|
| **M2** | det-normalised Gaussian-mass maximality for balanced integral lattices | **plausibly new; open** | Regev–Stephens-Davidowitz conjecture (det = 1 case), **proved ≤ rank 32** by Kominers arXiv:2606.01347 (2026) |
| **M6** | explicit word, exact closed-form list size on `μ_n` | **new but modest** — 20× over [KKH26] Cor C.7 at one rung | [KKH26]/[ABF26] App. C; Cheng–Wan arXiv:0802.1220 Thm 2 |
| **M4** | kissing bound `≤ 512` via Amoroso–Dvornicich | **mechanism known**; instance routine | Gargava–Serban–Viazovska arXiv:2308.15275 (Bogomolov + `ω_K`) |
| **M5** | RS decoding ⟶ incidence criterion | **not algorithmically useful**; reason below | `SSS(d)` NP-hardness [GGG16]; Berlekamp–Welch |
| **M1** | `ρ_σ(A)ρ_σ(B) ≤ ρ_{σ√2}(A+B)ρ_{σ/√2}(A∩B)` | **KNOWN** — 3-line corollary | **Stephens-Davidowitz thesis, Claim 1.3.1** |
| **M3** | ideal lattices are balanced | **KNOWN and SUBSUMED** by a stronger *iff* | **Fukshansky–Petersen**, *On well-rounded ideal lattices*, IJNT **8**(1) (2012) 189–206 |

---

## M1 — the lattice Gaussian inequality: **known**, and it has a name

### The closest existing result

**Noah Stephens-Davidowitz, *On the Gaussian Measure Over Lattices* (PhD thesis, NYU), Claim 1.3.1**
(read at source, `cs.nyu.edu/media/publications/stephens-davidowitz_noah.pdf`, p. ~20):

> **Claim 1.3.1.** For any lattice `L ⊂ ℝⁿ`, primitive sublattice `L₀ ⊆ L`, and parameter `s > 0`,
> `ρ_s(L) ≤ ρ_s(L₀)·ρ_s(L/L₀)`, **with equality iff `L ≅ L₀ ⊕ L/L₀`.**

### M1 is a corollary. Verdict: **known.**

**[DERIV]** Take `L := A ⊕ B ⊂ ℝ^{2h}` and `L₀ := {(a,a) : a ∈ A∩B}`, the diagonal.

1. `L₀` is **primitive** in `L`: `span(L₀)` is the diagonal subspace, and `L ∩ {(x,x)} = {(a,a) : a ∈ A, a ∈ B} = L₀`. ✓
2. `L₀ ≅ (A∩B)` scaled by `√2` (since `‖(a,a)‖ = √2‖a‖`), so `ρ_s(L₀) = ρ_{s/√2}(A∩B)`. ✓
3. `L/L₀` = orthogonal projection of `L` onto the antidiagonal; `(a,b) ↦ ((a−b)/2, −(a−b)/2)` has norm
   `‖a−b‖/√2`, so `L/L₀ ≅ (A+B)` scaled by `1/√2` and `ρ_s(L/L₀) = ρ_{s√2}(A+B)`. ✓
4. `ρ_s(L) = ρ_s(A)ρ_s(B)`. ✓

Substituting gives M1 exactly — **including the equality condition**, which becomes "`A ⊕ B` splits as
diagonal ⊕ antidiagonal". The corpus's proof (reparametrise by `u = a−b`, complete the square, apply
Banaszczyk) is the proof of Claim 1.3.1 specialised to this `L`; the "complete the square" step is
the orthogonal decomposition, and "Banaszczyk `ρ(L+t) ≤ ρ(L)`" is the same step Claim 1.3.1 uses.

**The two-width version is the same corollary** with the anisotropic form
`diag(σ₁^{−2}, σ₂^{−2})`: on the diagonal the form is `‖a‖²(σ₁^{−2}+σ₂^{−2})`, giving
`ρ_{(σ₁^{−2}+σ₂^{−2})^{−1/2}}(A∩B)`; on the form-orthogonal complement the induced form on `u = a−b`
is `‖u‖²/(σ₁²+σ₂²)`, giving `ρ_{√(σ₁²+σ₂²)}(A+B)`. Both match the corpus's statement. **[DERIV]**

### Why the "pair through sum-and-intersection" shape is not a novelty signal

The corpus is right that **Regev–Stephens-Davidowitz, *An Inequality for Gaussians on Lattices*,
SIAM J. Discrete Math. **31**(2) (2017) 749–757, arXiv:1502.04796** is a different statement — theirs is
`ρ(L+x)²ρ(L+y)² ≤ ρ(L)²ρ(L+x+y)ρ(L+x−y)`, translates of **one** lattice. **[THM, verified at source
via the paper's own abstract.]** But the sum-and-intersection shape is the *defining* structure of
this area, not an exotic one: SD's thesis **Lemma 2.2.1, attributed to Stuhler (1976)**, is

> `rank(L₁) + rank(L₂) = rank(L₁∩L₂) + rank(L₁+L₂)` and
> **`det(L₁∩L₂)·det(L₁+L₂) ≤ det(L₁)·det(L₂)`**

— i.e. **log det is submodular on the lattice of primitive sublattices**. That submodularity is what
builds the canonical filtration / Grayson polygon and underlies the whole stable-lattice programme.
M1 is its Gaussian shadow, and the Gaussian shadow is Claim 1.3.1.

**Does it say anything about smoothing parameters or discrete Gaussian sampling?** No new thing.
Any consequence of M1 is a consequence of Claim 1.3.1, which is a standard tool already used for
exactly those purposes (sublattice/quotient decompositions of discrete Gaussians). **I could not
find any use of the `A,B`-pair packaging specifically**, but since it is a substitution away, absence
of the packaging is not evidence of absence of the content.

**Verdict: known. Cite SD thesis Claim 1.3.1 (and Stuhler 1976 for the determinant analogue). Not a
contribution. The corpus's numerical verification (4,535 trials, 0 violations) is consistent with a
true theorem, as expected.**

---

## M2 — the det-normalised conjecture: **the one live candidate**, after a normalisation fix

### First, a correction: `det` must mean **covolume**, not Gram determinant

**[MEASURED]** I tested `det(L)·(Θ_L(q) − 1) ≤ Θ_{ℤ^h}(q) − 1` on root lattices under both readings
(`experiments` inline; correct Cartan matrices):

| lattice | `h` | Gram det | covol | `λ₁²` | max ratio, **covol** | max ratio, **Gram det** |
|---|---|---|---|---|---|---|
| `A₂` | 2 | 3 | 1.732 | 2 | 0.980 | **1.71 ✗** |
| `A₃` | 3 | 4 | 2.000 | 2 | 0.996 | **1.99 ✗** |
| `A₄` | 4 | 5 | 2.236 | 2 | 0.999 | ✗ |
| `D₄` | 4 | 4 | 2.000 | 2 | 0.997 | ✗ |

> **Under the Gram-determinant reading the conjecture is false already at `h = 2`.** Under the
> covolume reading every case holds with ratio `→ 1⁻`. Since the corpus reports "det 2 to 197" and
> max ratio 0.987, it must already be using covolume — but the note should say so, because the two
> readings differ by a square and one of them is refuted.

**[MEASURED]** Stress test on the natural extremal family `m·ℤ^h` (integral, balanced, covol `m^h`),
`h ∈ {3,4,5,8}`, `m ∈ {1,2,3,5}`, `q` from 0.3 to 0.999: **zero violations**, ratio `= 1` identically
at `m = 1` and `→ 1⁻` as `q → 1` for every `m`. So `ℤ^h` and its scalings form the equality locus.

### Why balance is exactly the right hypothesis — a structural reason, not just a counterexample

**[DERIV]** As `q → 1` (`σ → ∞`), `covol·(Θ_L−1) ~ σ^h − covol` and `Θ_{ℤ^h}−1 ~ σ^h − 1`, so the
ratio `→ 1⁻` for **every** integral lattice (`covol ≥ 1`). The inequality can therefore only fail at
**small** `q`, where `covol·κ(L)q^{λ₁²}` competes with `2h·q`. If `λ₁² ≥ 2` the left side vanishes
faster and there is no failure. If `λ₁² = 1`, `L` contains a norm-1 vector `v`, which is primitive
and splits orthogonally (`L` integral), so `L = ℤv ⊕ (v^⊥∩L)`; **balance then forces every successive
minimum to be 1, hence `L ≅ ℤ^h` and `covol = 1`.** So:

> **Balance's only job is to exclude integral lattices with `λ₁ = 1` that are not `ℤ^h`** — precisely
> the `Pℤ ⊕ ℤ^{h−1}` family the corpus identified as the obstruction. That is a satisfying
> confirmation that the hypothesis is not ad hoc.

### The literature, exactly

- **The `det = 1` case is Regev–Stephens-Davidowitz's conjecture**, and the corpus's attribution is
  right. Kominers states it: *"The integer lattice `ℤⁿ` is conjectured to maximize the Gaussian mass
  `Θ_L(t)` over the set of **stable** lattices in `ℝⁿ`, for every `t > 0`"*; Dadush conjectured the
  nearly-sharp reverse Minkowski inequality, **RSD proved it** (STOC 2017), and RSD established the
  sharp pointwise `Θ_Λ ≤ Θ_{ℤⁿ}` only *at extreme `t`*. **[THM, read at source.]**
- **The `det = 1` case is now largely PROVED.** **Scott Duke Kominers, *A Sharp Reverse Minkowski
  Inequality for the Gaussian Mass of Integral Unimodular Lattices Through Rank 32*,
  arXiv:2606.01347 (31 May 2026)**: `Θ_L(t) ≤ Θ_{ℤⁿ}(t)` for **every positive-definite integral
  unimodular `L` of rank `n ≤ 32`**, equality only at `ℤⁿ`; plus even unimodular rank 40.
  **[THM, read at source.]** **So the corpus's `h = 3..5`, `det = 1` numerics are subsumed.**
- Kominers also records the fact the corpus needs and that I re-derived independently:
  **every positive-definite integral unimodular lattice is stable** (a sublattice of an integral
  lattice is integral, so its Gram determinant is a positive integer). **So integrality is the right
  hypothesis to have chosen.**
- **The `det > 1` content is not subsumed, and I could not find it stated.** Note it is genuinely
  outside RSD's scope: rescaling `L` to covolume 1 via `d^{−1/h}L` destroys stability (a rank-`r`
  sublattice acquires covolume `≥ d^{−r/h} < 1`), so the stable-lattice conjecture does **not** apply
  to the rescaled lattice. The balance hypothesis is doing the work RSD's stability does. **[DERIV]**
- **Adjacent, very active, 2026.** Two more preprints in exactly this line, **neither in the corpus**:
  *Equality in a Reverse Minkowski Shell Bound for Integral Lattices via Spherical Designs*,
  **arXiv:2605.25126**; *Majorization and Gaussian-Mass Maximality for Construction-A Lattices from
  Binary Self-Dual Codes*, **arXiv:2606.03482**. The second search summary reports a conjecture that
  *"the integer lattice maximizes the Gaussian mass among **integral** lattices of fixed rank"* —
  **that is the unweighted (`covol`-free) statement, which is strictly weaker than M2**, so M2 would
  be a strengthening of a conjecture someone is already making. **[UNVERIFIED — I read this in a
  search summary of arXiv:2605.25126/2606.03482, not at source. Check before relying on it; it is
  the single most important thing to verify about M2.]**

### Verdict and what a contribution would look like

**M2 is the only one of the six that looks like a genuine open contribution**, conditional on the
[UNVERIFIED] item above. It is a determinant-weighted strengthening of a live conjecture, with a
clean and *justified* side hypothesis, in an area with three 2026 preprints. Concretely:

- **The contribution would be**: state `covol(L)·(Θ_L(q) − 1) ≤ Θ_{ℤ^h}(q) − 1` for integral
  well-rounded `L`, prove the `q → 1` asymptotic (easy, done above), prove the small-`q` regime via
  the `λ₁ ≥ √2` dichotomy (done above), and attack the middle. **The middle is the whole problem**
  and I have no reason to think it is easy.
- **Cheapest next step**: run the corpus's 1,470-lattice sweep at `q` very close to 1 (`0.99`–`0.9999`),
  where my table shows the ratio is closest to 1. If a violation exists it lives there.
- **Naming**: the standard term for "balanced" is **well-rounded** (see M3). Use it — the literature
  will not find the statement otherwise.

---

## M3 — "ideal lattices are balanced": **known, and subsumed by a stronger `iff`**

### The closest existing result

**Lenny Fukshansky, Kathleen Petersen, *On well-rounded ideal lattices*, International Journal of
Number Theory **8**(1) (2012) 189–206; arXiv:1101.4442.** Read at source. Abstract:

> *"We consider lattices coming from full rings of integers in number fields, proving that **only
> cyclotomic fields give rise to well-rounded lattices**."*

Sequel: **Fukshansky–Henshaw, *On well-rounded ideal lattices — II*, arXiv:1207.2671.** Also
relevant: **Fukshansky–Sun, *On the geometry of cyclic lattices*, arXiv:1406.4470**, which shows
*cyclic* lattices are only *sometimes* well-rounded — the contrast that makes the cyclotomic case
non-vacuous.

### Verdict: **known and subsumed.**

- **"Balanced" is the standard term "well-rounded" (WR)**: `λ₁ = λ_h`, equivalently the minimal
  vectors span. The corpus should adopt the standard term.
- M3 proves *one direction* for cyclotomic ideals. **Fukshansky–Petersen prove the `iff`** (for the
  full ring of integers): WR ⟺ cyclotomic. The corpus's extension to arbitrary fractional ideals
  `𝔞` is the identical two-line `ζ`-orbit argument and is plainly inside the scope of that
  literature; I did not find a source stating it for all fractional ideals verbatim, but I would not
  claim it as new. **[UNVERIFIED for the general-fractional-ideal case; the `O_K` case is verified.]**
- The load-bearing hypothesis, worth stating precisely because the corpus's phrasing hides it: the
  argument needs **`μ(K)` to generate `K` over `ℚ`** — i.e. multiplication by `ζ` is an isometry in
  the canonical embedding *and* `1, ζ, …, ζ^{h−1}` is a `ℚ`-basis. That is exactly the cyclotomic
  condition, and Fukshansky–Petersen's `iff` says it is also necessary. **[DERIV]**
- The corpus's second observation — at AM–GM equality the `ζ`-orbit is orthogonal, so `βℤ[ζ]` is a
  scaled `ℤ^h` — is the standard equality analysis; I found no reason to think it is new.

**Not a contribution.** But it is a *useful* citation for the programme: it means M3 can be quoted,
not proved, and it supplies the "balanced" hypothesis M2 needs, for free, on exactly the lattices
the programme cares about.

---

## M4 — the kissing bound via Amoroso–Dvornicich: **mechanism known**

### The closest existing result

**Nihar Gargava, Vlad Serban, Maryna Viazovska, *Moments of the number of points in a bounded set for
number field lattices*, arXiv:2308.15275 (v2, Feb 2024).** Read at source (abstract + §5 headings).

> *"denoting by `ω_K` the number of roots of unity in `K`, we show that for lattices of large enough
> dimension the moments of the number of **`ω_K`-tuples** of lattice points converge to those of a
> Poisson distribution of mean `V/ω_K` … this convergence can also be achieved by increasing the
> degree of the number field `K` as long as `K` varies within a set of number fields with **uniform
> lower bounds on the absolute Weil height of non-torsion elements**."*

Their §5 is titled *"Upper bounds on moments using Weil heights"*, §5.1 *"Mahler measures and the
Bogomolov property"*, §5.5 *"General moments using the Bogomolov property"*, and they cite
**Amoroso–Dvornicich** by name. **[THM, verified at source.]**

### Verdict: **the mechanism is exactly theirs; M4's instance is a routine application.**

M4's three ingredients are GSV's three ingredients:
1. short vectors in an ideal lattice come in **`ω_K`-orbits** under multiplication by roots of unity
   (M4's bound is literally `512 = ω_K` for `K = ℚ(ζ_{256})`);
2. a **non-torsion** unit would produce a *second* orbit;
3. **Amoroso–Dvornicich's Bogomolov property for `ℚ^{ab}`** (`h(α) ≥ (log 5)/12`) rules that out once
   the height budget is small enough.

M4 is the deterministic, single-lattice, single-radius version; GSV is the distributional version
over families. **The corpus's arithmetic is sound and self-consistent** — I checked the AM–GM
ceiling independently: for `β ∈ ℤ[ζ_{256}]` with coefficient norm `‖β‖² = 16`, the canonical-embedding
norm is `128·16 = 2048` (all Ramanujan cross-terms `c_{256}(t)` vanish for `0 < |t| < 128`), and
AM–GM gives `|N(β)| ≤ (2048/128)^{64} = 16^{64} = 2^{256}`, so `|N(β)|/p ≤ 2^{1.45} < 3` for
`p ≥ 2^{254.55}` — hence `N(𝔞) ≤ 2`, as claimed. **[DERIV, checked.]**

### The reverse direction, worked out end to end

**It runs the useless way.** In `ℚ(ζ_{256})`, 2 is totally ramified: `(2) = (1−ζ)^{128}` and
`N(1−ζ) = Φ_{256}(1) = 2`, so **the unique prime above 2 is `(1−ζ)`, which is principal**. Hence any
`𝔞` with `N(𝔞) ≤ 2` is principal, and `(β) = 𝔭𝔞` forces **`𝔭` principal**. So:

> **[DERIV] `#{r ∈ 𝔭 : ‖r‖² = 16} > 0` ⟹ `𝔭` is principal.**

- **As an attack on PIP: no.** Producing such an `r` is SVP in a rank-128 ideal lattice at a radius
  close to `λ₁`; PIP in cyclotomics is **quantum polynomial time** (Biasse–Song, SODA 2016) and the
  short-generator recovery is **Cramer–Ducas–Peikert–Regev** (EUROCRYPT 2016). The reduction points
  from a hard problem to an easy one. **Breaks immediately, and quantitatively: exp(Θ(h)) vs poly.**
- **The useful direction is the contrapositive, and it is worth keeping**: if `[𝔭] ≠ 1` in
  `Cl(ℚ(ζ_{256}))` then the count is **0**, giving `λ₁(𝔭)² > 16` **for free, from the class group**.
  Since `h⁻(ℚ(ζ_{256}))` is astronomically large and `h⁺ = 1` conjecturally (Weber), *most* `𝔭` are
  non-principal, so the true count is generically 0 and **the bound 512 is generically vacuous**.
  A class-group certificate for a `λ₁` lower bound on an ideal lattice is the sort of thing
  Cramer–Ducas–Wesolowski (*Short Stickelberger class relations and application to ideal-SVP*,
  EUROCRYPT 2017) exploit in the opposite direction; I **could not establish** whether this exact
  certificate is stated anywhere. **[NOT FOUND]**
- **Bearing on ideal-SVP approximation factors: none that I can see.** The `2^{Õ(√n)}` factors of
  CDW and the `exp(Õ(√m))` of Pellet-Mary–Hanrot–Stehlé come from the unit/class-group geometry, not
  from kissing numbers at a fixed radius. M4 constrains one shell of one lattice.

**Not a contribution as a theorem. Possibly a small contribution as a *technique note* — "Bogomolov
gives deterministic per-lattice shell bounds, not just distributional ones" — but GSV already
carries the idea.**

---

## M5 — is the incidence criterion algorithmically useful? **No, and here is exactly why**

The criterion says `Λ = {B ⊆ μ_n, |B| = b : e(B) ∈ V}` for a codimension-`j` affine flat `V`. Four
candidate machineries, each with the precise place it breaks:

1. **Prony / Berlekamp–Massey on the `e_l`.** This is the natural algebraic decoder and it **is**
   Berlekamp–Welch. BM recovers an error locator of degree `t` from `2t` syndromes; here the number
   of available conditions is `n−k`, so BM succeeds iff `2t ≤ n−k`, i.e. `δ ≤ (1−ρ)/2` — **exactly
   the unique-decoding radius, and not one position further.** The criterion supplies `j` linear
   conditions on `(e_l(B))`, and `j ≪ 2b` in the whole open window, so the recurrence is
   under-determined by construction. **[DERIV]** This is the cleanest statement of why the
   reformulation cannot decode: *the `e_l` route is Berlekamp–Welch, and Berlekamp–Welch stops at
   `(1−ρ)/2` for information-theoretic reasons that the reformulation does not touch.*
2. **Meet-in-the-middle.** Splitting `μ_n = S₁ ⊔ S₂` makes `e(B) = e(B₁) ∗ e(B₂)` a **convolution**,
   so each condition is a *bilinear* form `⟨u(B₁), M v(B₂)⟩ = 0`. MITM needs an **equality** to sort
   and match; an orthogonality condition gives no such handle. No `2^{n/2}` algorithm follows.
   **[DERIV]**
3. **Gröbner / resultants.** Encoding `B` by 0/1 indicators gives a degree-`b` system in `n` boolean
   variables — generic cost `2^{Θ(n)}`, and the corpus's own R99 barrier (`SoS_ℂ`/`PC_ℂ` cannot
   capture divisibility) predicts degree lower bounds for exactly this shape.
4. **Incidence machinery.** Already excluded in the companion note §7: the incidence quantity is
   arithmetic-free, the ambient dimension is `b = 127`, and incidence theorems bound *total*
   incidences while this is a *max over flats*.

**And a hardness sanity check**: the decision version is `SSS(j)`, NP-hard for `j ≤ 3` with the
evaluation set as input ([GGG15], via [GGG16] arXiv:1611.03069). A general-purpose efficient
algorithm is therefore not expected. Note the corpus's hope — *"even a heuristic decoder would
matter, since a decoder implies a list bound"* — is true but collides with **Cheng–Wan** at the top
rung: an efficient decoder at `d = 1` (`δ = 0.4961`) would break discrete log. It does **not** collide
at `d = 3`, so a heuristic decoder at the prize's binding rung is not formally barred. **[DERIV]**

**What the criterion *is* good for**, and what it demonstrably delivered: **synthesis** (designing
words with large lists — that is M6) and **exact verification** of a claimed family. Both are
construction-side, not decoding-side.

**Verdict: not a contribution to algorithms. The Berlekamp–Welch identification in item 1 is worth
recording in the corpus as the reason, since it is sharper than "it's NP-hard".**

---

## M6 — the explicit word: **new, modest, and it does not answer Cheng–Wan**

### Verified independently

**[MEASURED]** I re-derived the claim from scratch (fresh code, `C(n,k)`-subset interpolation, no
corpus tooling):

| cell | `\|Λ(w, δ)\|` measured | `C(n, n−k−1)/n` | distinct `∏_{u∈B}u` over the list |
|---|---|---|---|
| `n=12, k=6, p=10009` | **66** | 66 ✓ | **1** |
| `n=16, k=8, p=65537` | **715** | 715 ✓ | **1** |

The third column is the load-bearing part and confirms the mechanism: **every element of the list
has the same complement-product**, i.e. the family is exactly one fiber of `B ↦ ∏_{u∈B}u`.

### Placement

- **Not of the [KKH26]/[ABF26] Cor C.5 form.** C.5's word is `Σ_{i≤q}(−1)^i λ_i x^{(r−i)m}`, whose
  exponents are *adjacent* (at `m=1`, `x^r − λ₁x^{r−1}`). M6's are `n−1` and `k` — far apart. It is a
  genuinely different word. **[DERIV]**
- **It is a real improvement at its rung.** At `n=16, k=8`, radius `δ = 1−9/16`: C.7 (antipodal,
  window `(r−2) < k ≤ r`, `r = 9`) gives `C(7,4) = 35`; M6 gives **715**. **20.4×.** Asymptotically
  `C(n/2−1,(r−1)/2) ≈ 2^{n/2}` versus `C(n,n/2−1)/n ≈ 2^n/n^{3/2}` — **the exponent doubles.**
- **But it is dominated at prize scale, by the corpus's own accounting.** R125 §1 records that at
  `j = 1` M6 gives `2^{244.66}` while R83's all-`(k+1)`-subsets family gives `2^{251.66}` at the same
  rung. So M6's value is at moderate `n`, and as a *mechanism* (one cheap symmetric function), not as
  the best construction at `n = 256`.
- **Exact counts are not unprecedented.** **Guruswami–Rudra** (IEEE-IT **52**(8) (2006) 3642–3649,
  Thm 6.1) also give an *exact* count — of degree-bounded polynomials taking values in a subfield —
  noting *"the result below in fact gives an exact estimation"*. So "exact, not just a lower bound"
  is a known standard in this literature; what is unusual in M6 is the **combination**: explicit
  closed-form word, exact count, on a **multiplicative subgroup with `n ≪ q`**, at constant rate.
  I could not find that combination anywhere. **[NOT FOUND]**

### Does it speak to Cheng–Wan's open problem? **No.**

**[CW08]** (arXiv:0802.1220) asks for *"a similar result with the information rate positive **and the
relative radius less than 1**"*. M6's relative radius is
`δ/δ_min = (1−(k+1)/n)/(1−ρ+1/n) = (n−2)/(n+2) → 1`. **So M6 has relative radius → 1 — the same
failure mode as Cheng–Wan's own Thm 2.** It does not answer their question. (The corpus's *crystal*
at relative radius `0.9766`, rate `1/2` is at a fixed relative radius `< 1` for fixed `n = 256`, but
that is a fixed-parameter statement, not the asymptotic family CW asked for; I flagged this
optimistically in the companion note §9.4 and am correcting it here — **CW's question is asymptotic
in `n`, and neither M6 nor the crystal gives an asymptotic family with relative radius bounded away
from 1.**)

### Verdict

**New, modest, real.** It is a strict quantitative improvement on a published construction
([KKH26] Cor C.7) at one rung, with an exact closed form and a clean group-theoretic mechanism. It is
publishable as a remark inside a paper about the prize; it is not a standalone contribution, and it
does not resolve the 2008 Cheng–Wan question.

---

## What I could not establish

1. ~~**[UNVERIFIED, and it is the decisive item for M2]**~~ **RESOLVED 2026-08-16 — both read at
   source; see `notes/SUBAGENT_SEMISTABILITY_20260816.md` §S4(a).** arXiv:2606.03482v2 (Kominers)
   states verbatim: *"Regev and Stephens-Davidowitz conjectured that the integer lattice maximizes
   Gaussian mass among **integral** lattices of a given rank"* — the **unweighted** form, and it is
   attributed to RSD. arXiv:2605.25126 is a shell-equality classification, not a `Θ` bound. **Neither
   states a covolume-weighted form. M2's status is unchanged and its verdict stands: the
   `det`-weighted strengthening is [NOT FOUND] in the literature, and it remains the one live
   candidate of the six.** New exact reference obtained for the unweighted conjecture's proved
   fragments: [RSD26] *A simple proof of a reverse Minkowski theorem for integral lattices*,
   **J. Number Theory 279 (2026) 256–266** (shell bound `N_{=k} ≤ 2C(n+2k−2,2k−1)`, integral
   lattices, no stability hypothesis).
2. **[UNVERIFIED]** Whether Fukshansky–Petersen or the sequel state well-roundedness for arbitrary
   fractional ideals (not just `O_K`). The `O_K` case is verified at source.
3. **[NOT FOUND]** Any source stating the class-group certificate of M4's contrapositive
   (`[𝔭] ≠ 1 ⟹ λ₁(𝔭)² > 16`) as such.
4. **[NOT FOUND]** Any prior explicit RS word on a multiplicative subgroup with `n ≪ q` whose list
   size is computed exactly in closed form.
5. I did **not** read [GV05], [GGG15], Biasse–Song, or CDPR at source; their scopes are taken from
   citing papers.
6. The corpus's own numbers for M1 (4,535 trials) and M2 (1,470 lattices) were **not** re-run beyond
   the targeted checks reported above.

**Nothing here proves anything about the prize. The prize is not proved.**
