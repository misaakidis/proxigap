# PRIZE STATUS — what is pending, and what machinery is already built

**2026-08-24. Supersedes `notes/PRIZE_STATUS_20260823.md`** (whose §1 deployed-length table and §2
"not pending" list stand; its §3 pending list is reorganized here by R470–R471).

Read against [ABF26]'s two grand challenges (`LANDING.md` §1): four rates
`ρ ∈ \{1/2,1/4,1/8,1/16\}`, `ε^* = 2^{−128}`, regime `k ≤ 2^{40}`, `|𝔽| < 2^{256}`, and **two-sided**
in each case — one must name `δ^*` *and* prove `ε_mca(δ) > ε^*` for every `δ > δ^*`.

---

## 1. The headline: what is pending is **one quantity, evaluated twice**

The chain reduces both challenges to a single number — the size of the certificate's image at a
given rung:

> `|Bad(a)| = Σ_t |ℱ^{(t)}(a)| / \text{fibre}(t)`,  and `δ^* = 1 − ρ − a^*/n` where `a^*` is the least
> rung with `|Bad(a^*)| ≤ ε^*|𝔽|`.

Two-sidedness is then **the same census read at two adjacent rungs**:

```
    |Bad(a* − 1)|  >  ε*|F|      the ATTACK      (gives  delta* <= 1 - rho - a*/n)
    |Bad(a*)|     <=  ε*|F|      the SAFETY      (gives  delta* >= 1 - rho - a*/n)
```

and by the level-down law (*each rung of ascent buys one level of descent*, item 57) these two are
the same computation one level apart. **This is the single most useful thing to know about the
current state**: the old status listed "the forcing" (safety) and "intermediate-rung attacks"
(exactness) as separate items #1 and #3. They are not separate. Both are the width census below.

## 2. Not pending — unconditional today

- **The reduction**, end to end: `ε_mca` → binomial lines → locator dictionary → the census
  (items 1–15, 26; bridges A9, B6). Verified exhaustively at seven parameter settings.
- **The attack half, every rate and every length** (item 66 + the ladder): the product word with its
  quotient line kills rung 1 outright; the ladder kills every dyadic rung below `a^*`. Explicit, no
  genericity, no prime condition, at the exact `ε^*` threshold.
- **A proved lower bound on the census**: the antipodal stratum lies *entirely* in the family
  (`E_T` is even in `z`, so every odd `e_j` vanishes identically), so `|ℱ| ≥ \binom{h}{m/2}` and
  `|Bad| ≥ |\text{image}(t{=}0)|` — the unconditioned level-down image. `[P]` *(its numerical value
  at the instance rests on the fitted free-image law `J(M) ≈ 2^M/(2M)`, `[M]` four points.)*
- **The census's two ends** (R470): width 0 = the level-down image, exactly; **width 1 = the whole
  problem at order `n/2`**, exactly, family and image and fibre `[P]`; the top stratum **empty**
  (`[M]` exhaustive at `n = 16, 32`; `[P]` whenever the two missing cells sit at odd 2-adic
  distance).
- **Method constraints**: five vacuity theorems, plus their graph/set forms (R471 §6). No hardness
  assumption or conjecture-conditional step appears anywhere (audited, C20).

## 3. Pending — one lemma, in plain words, plus write-outs

**The blocker, said simply.** Group error supports by how they meet the sibling pairs `{x, −x}` that
the FRI fold merges. Two extremes are settled:

- **fully paired** (`σT = T`): the locator is a polynomial in `X²`, so the consistency condition is
  automatic and the forced `γ` is a coefficient of the *folded* locator — **the same problem at half
  the length**, and its count telescopes exactly.
- **fully unpaired**: the condition asks for a vanishing sum of distinct `2^ν`-th roots of unity with
  no antipodal cancellation — **impossible**. Empty.

Real error supports are **mixtures**. For a mixture with `t` unpaired sibling pairs the condition
becomes *one linear relation* among `t` consecutive coefficients of the folded locator, weighted by
the odd symmetric functions of the unpaired positions. And:

> ### `t = 1`: the weight is **one** nonzero number — invertible, so it divides out, and the mixture still reduces to the half-length problem, exactly. `[P]`
> ### `t ≥ 2`: there are **two or more** weights. Their **ratio** is a free parameter, nothing divides out, and we cannot yet say how much the forced `γ` varies along the relation. `[O]`

*One number can be divided out; two numbers have a ratio.* That is the whole obstruction.

Its consequence is the thing that actually blocks the prize: our **lower** bound on `|B|` comes from
the fully-paired supports, our **upper** bound must cover the mixtures too, and the two do not meet.
So `δ*` is pinned to an *interval* of grid points rather than a point — and [ABF26] demands the point
*plus* the matching attack above it. The mixtures are not a rounding term: measured exhaustively,
they carry ~8× the fully-paired contribution at `n = 32` and the ratio grows with `n`, so they
*decide* which grid point is the answer.

## 3′. The same, itemized

### [1] The width-≥2 census `[O]` — *the one open mathematical statement*

In R471's coordinates, with `ν(U), η(U)` the carry word's odd/even polyphase halves and `w(P)` the
level-down window:

> family `⟨ν(U), w(P)⟩ = 0`;  certificate `cert = e_{(j+1)/2}(πP) + ⟨η(U)_{≥2}, w(P)⟩`.

**Two faces, by width:**

| face | regime | what is needed | why the other face's tool fails |
|---|---|---|---|
| **(a) small width** (`t = 2, 3, …`) | fibre large, family large | bound the **image**: how far does `⟨η, w⟩` move as `w` runs over `ν^⊥`? | a family bound is hopeless — 80 % of the family lives here |
| **(b) the width attractor** (`t` near `2t`/`2t+1`, item 30) | fibre `= g` **exactly** | bound the **family** — the crystal technique at the far end | no fibre help exists; binding is a theorem there |

Measured shares at `n = 32` (why both faces are load-bearing): widths 2–3 hold 80 % of the family
and 51 % of the bad set; the attractor widths hold 8 % of the family and **45 %** of the bad set.

*Smallest concrete instance:* **width 2 as a `ℙ¹`-incidence** — `[e_1(U):e_3(U)] = [w_2 : −w_1]`,
certificate `e_{(j+1)/2}(πP) + e_2(U)w_1 + e_4(U)w_2` on that locus. Two projective coordinates,
one functional, and not a count — so no vacuity theorem applies.

*Also inside this item, as its cleanest sub-case:* the **even-distance horizon residue** (R469 §3) —
for even `c`, `h_j` is `2×` a level-down value and two levels up nothing is missing, so the
recursion should terminate.

**What this item blocks:** *both* sides. Safety at `a^*`, and the exactness attack at `a^*−1`.

### [2] The field condition — **a hypothesis, not an open item** `[re-scoped 2026-08-24]`

The architecture is: prove the theorem **parametrically**, for every smooth domain and every field
satisfying one stated condition (★), and instantiate at the end. Under that architecture the field
is *not* pending work — the chain states (★) and the reader checks it.

> **(★)** the forced coefficient does not vanish in the residue field — equivalently, the error
> locator's relevant coefficient has no short ternary vector in its ideal.

Why this is a legitimate single condition rather than a hidden gap: (i) it is **unconditional above
the weight floor** (`p > 2^{2n/d}`-type bound; every field with characteristic above it satisfies
(★) automatically, by orthogonality + AM–GM), so (★) is non-vacuous and holds for almost all
primes; (ii) below the floor it is a **decidable** finite statement about one lattice, so a reader
with a named field can check it; (iii) its rigidity half is classical on this domain (Kronecker,
Turyn self-conjugacy, Amoroso–Dvornicich). **Blocks: nothing.** It is a line in the theorem
statement.

### [3] The list side's universal half `[O]`

Every word, not only the monomial family, and every constant interleaving degree. Same law with
more windows (items 29, 33). MCA is interleaving-free by [Jo26]; the list challenge is not.
**Blocks:** the *second* grand challenge only.

### [4] Quantifiers and the lower rates `[route in place, not written]`

General lines and words at the operative rung (the banded category, items 29–31 — the reduction is
proved, the write-out is owed), and `ρ < 1/2`, where the collapse `ε_pg = ε_ca` is unavailable and
the census route runs alone (item 57's parity descent). **Blocks:** the four-rate menu as stated.

**Clerical:** the Lean spine (`notes/LEAN_HANDOFF_20260820.md`) and the paper from `CHAIN_PAPER.md`.

## 4. The cascade

```
[1]        =>  delta*_mca determined AND exact (two-sided), parametrically, under (*)
   + [4]   =>  all four rates as the menu states them
   + [3]   =>  the second grand challenge
```

**One statement of mathematics, and two write-outs.** Items [3] and [4] are not separate
mathematics — by items 29–31 (proved) every witness locus in the program lies in **one** category,
and [3]/[4] are that same category with more or wider windows. So:

> ### Everything still open is the *same* lemma, about *mixtures* — error supports that are neither fully paired nor fully unpaired under negation.

The prize is not proved.

## 5. What changed on 2026-08-24 (so the delta is auditable)

- **R470.** The safety target was re-aimed twice: binding is an *evaluation*, not a bound (R453);
  and abundance is not its replacement — fibre falls to `g` exactly at the deep end, which carries
  45 % of the bad set. The census is one trade-off along the carry grading. Width 1 proved exactly.
  Consequence for the band instance `n = 256`: both budget routes put rung 2 over the allowance, so
  `a^* ≥ 3` there `[bracket, from a 2–3-point extrapolation]`.
- **R471.** The strata are **incidence varieties**; width 1 is the degenerate case; the residue is
  one hyperplane and one functional. Old items #1 (the forcing) and #3 (intermediate-rung attacks)
  merge into item [1] above.

---

# THE MACHINERY — what is already built, and where to point it

Every tool below is proved (or exactly measured) and *reusable*. Grouped by which pending item it
attacks. This is the answer to "what can we reuse".

## A. Tools that should be aimed at item [1a] — the width-2 image

| tool | what it did | how it applies at width 2 |
|---|---|---|
| **The pairing lemma** (item 47a) — *one sign-reversing involution* | produced the carry grading, parity decoupling, the antipodal stratum and the level-down certificate, with **no algebra at all** | look for an involution on the incidence variety's edges that cancels the correction `⟨η, w⟩`. Licensed by the partition-matroid fact (B66): every relation here is a matching. |
| **The unit-divides-out mechanism** (B63) | closed width 1 — the sign component was 1-dimensional, hence a unit | find the *other* degeneracies: carry words whose `ν(U)` has low rank (cosets, progressions) renormalize the same way. Each such family is a closed sub-case. |
| **Isotypic separation** (B62) | the deck group splits condition from certificate | decompose the width-2 certificate first: the trivial part *is* the level-down certificate; only the sign part needs work. |
| **The polyphase matrix / Pell equation** (B61, B49, R468) | `det[[η,yν],[ν,η]] = V_{\bar U}` — verification is a telescoping product, exceptions are its poles | this **is** item [1a]: "how much can `η` vary with `ν` pinned" is the Pell fibre. At `t = 2` it is a two-parameter continued fraction — classical, and small. |
| **The digital theorem / Lucas** (B10, item 23) | `e_j(T) ≡ \binom mj \pmod 𝔮` — kills even-`j` pencils outright | reduce the width-2 condition mod `𝔮` *first*: the band's coefficients are Lucas-controlled, so most `(ν, w)` pairs are excluded before anything is counted. |
| **The lowbit valuation law** (R469) — `v_{𝔮_1}(h_j) = 2^{v₂(c)}(2^{v₂(j+1)}−1)` | proved the horizon end's odd case in **four lines** | the same shape governs the width-2 correction's depth; and it is the direct route to the even-distance residue. |
| **Move expansion / digit calculus** (B33, R431) | exact char-free `e_j(T^δ)` expansion; digits are derivatives | compute the correction's leading digit — if it is a unit, it cannot vanish, which is how the fifth vacuity theorem was found. |

## B. Tools for item [1b] — the family bound at the attractor

| tool | what it did | how it applies |
|---|---|---|
| **The width law** (item 30) — `ω′ = ⌊(ω−1)/2⌋ + t + 1`, attractor `\{2t, 2t+1\}` | the width stops growing, so the recursion terminates | it *locates* face (b): the attractor widths are exactly where `fibre = g` was measured. The family bound is the crystal count run at that width. |
| **Complement inversion + Frobenius** (R469 §1) — `e_j(T)² ≡ e_j(\bar T)`, `e_l(\bar T) = (−1)^lh_l(\text{missing})` | turned the horizon end's data into the `a` *missing* cells | at the attractor the "missing" data is small; the same inversion makes the family explicit in few parameters. |
| **Reciprocity** (item 28) — `e_{m−j}(T) = e_m(T)e_j(T^{−1})` | a bijection `ℱ_j → ℱ_{m−j}`, field-free | halves any census; pairs each attractor width with a shallow one. |
| **Shell rigidity / laminar dichotomy** (item 32, R471 §3.1) | null sets of integer vectors are 2-adic valuation shells; ties are pullbacks along `⌊\log_2 d⌋+1` folds | any two-configuration comparison is nested-or-disjoint — no cross terms, so induction runs on one index. |

## C. Cross-cutting tools — use on everything

- **Equivariance / grain** (item 27). `cert(ζT) = ζ^{j+a−1}cert(T)`: always quotient by
  `g = \gcd(j+a−1,n)` before doing anything. It is also the *floor* on every fibre, and the exact
  value at the attractor.
- **The free-orbit congruence** (B43): `|ℱ_j| ≡ \text{crystal} \pmod n`. A **checksum** on any claimed
  census — cheap, and it has caught errors.
- **The two telescopes** (R463) and the **free-image law** `J(M) ≈ 2^M/(2M)` (R464): the width-0
  image in closed form, i.e. the census's leading term.
- **The five vacuity theorems** (item 15′, R471 §6) as a **filter**: reject any proposed technique
  whose proof is a count — pigeonhole, overlap, second moment, expander mixing, incidence counting,
  Sperner/LYM, any norm/volume/theta bound. Every graph or set technique whose content is a
  *structure* (cover, isotypic split, laminar family, incidence variety, involution) is live.
- **The exact enumerator** (`experiments/prize_round470_stratum_fibres.c`), parametrized in `n`:
  exhaustive and exact in `ℤ[ζ_n]`, reports family/image/fibre per stratum. `n ≤ 32` exhaustively;
  `n = 64` needs the `t`-restricted variant.
- **R6 / R7 as working rules**: bank each round as `notes/*.md` + chain items; pin the mechanism
  (move / symmetry / valuation) rather than counting; start from the horizon, where residues cancel
  against the origin.

## D. Frozen and ready for Lean (no mathematics owed)

Per `notes/LEAN_HANDOFF_20260820.md`: Part A's core, the locator dictionary (A9), the binomial-line
formula (B6), move expansion (B33), B25+B35, B34, the digital theorem via `x ↦ 1` + Mathlib's
Lucas (B10), B27/B28, C6's exact `Nat` inequalities, B15/B16. R470's B63 is now also frozen and is
an unusually clean target — its proof is four lines of polynomial algebra.

## Fences

§2's "unconditional" list is unconditional **in its stated scope**; the numerical values at the
instance depend on `[M]` fits (the free-image law, the census drift), which are brackets rather than
determinations. §3's item [1] is genuinely open. **The prize is not proved.**
