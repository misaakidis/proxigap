# Lit sweep #30: External search prompt (Targets A–E)

*2026-07-21. Executed `notes/EXTERNAL_SEARCH_PROMPT.md` verbatim. Dead-ends listed there
skipped. Per-target: best match + exact/partial/**not found**; distinguish found vs inferred.*

---

## Executive summary

| Target | Exact ask answered? | Verdict |
|---|---|---|
| **A** | Higher-dim `#(V ∩ H^r) ≪ n^{d−δ}` | **[NOT FOUND]** (curve case known; dim≥2 counting on subgroup grids absent) |
| **B** | MV without `P(0,0)=0` | **Partial** — KMSV replaces by “lowest form ≥2 monomials”; still excludes nonzero constant term |
| **C** | RS cannot be lossless condenser | **Partial** — GUV Thm 6.9: *natural* RS condenser structurally lossy; not a general impossibility (PV is lossless) |
| **D** | `B_h[g]` of moment curve on `μ_n`, `w=Θ(n)` | **[NOT FOUND]**; Sidon `m`-subset folklore **partial** |
| **E** | Split BCH intermediate coset wt | **[NOT FOUND]** (Charpin line = binary / fixed-`t` / near covering radius) |

**Target A remains the central hole.** Nothing located that upgrades García–Voloch / Corvaja–Zannier / Makarychev–Vyugin from curves (or bivariate systems on `G²`) to absolutely irreducible `V` of dimension `d≥2` with a power-saving bound uniform in coefficients.

---

## TARGET A — `#(V ∩ H^r)`, dim `V ≥ 2`

### Curve case (known to the project) — **FOUND**

1. **García–Voloch**, *On sums of squares of units in finite fields*, JNT **30** (1988):
   for the Fermat curve / related, `#\{(x,y)∈G² : f(x,y)=0\} ≪ |G|^{2/3}` under size restrictions.
2. **Corvaja–Zannier**, *On the greatest common divisor of polynomials evaluated at multiplicative dependent algebraic integers*, JEMS **15** (2013), Corollary 2 (and main theorem on subgroup equations):
   for absolutely irreducible plane curves, solutions in a multiplicative subgroup `G⊆𝔽_p^*` obey roughly `|G|^{2/3}`-type bounds (Stepanov / gcd method).
3. **Makarychev–Vyugin**, *Solutions of polynomial equations in subgroups of `𝔽_p^*`*, Arnold Math. J. **5** (2019), Theorem 2:
   `#N_h ≪ |G|^{2/3}` for irreducible `P` of bidegree `(m,n)` with **`P(0,0)=0`**, under `|G| < ⅓ p^{3/4} h^{-1/4}`.

### Higher-dimensional counting on `H^r` — **[NOT FOUND]**

Sought: `#(V ∩ H^r) ≪ n^{d−δ}` for abs. irreducible `V⊆𝔸^r` of dim `d≥2`, small degree, `H≤𝔽_p^×` of order `n≈p^{1/2}`, **uniform in coefficients**; or main term `n^r/p^{codim}` plus error better than `p^{d−1/2}`.

**Closest adjacent results (wrong object or wrong quantifier):**

| Paper | What it proves | Why it misses |
|---|---|---|
| Bombieri–Masser–Zannier / Maurin (char 0 unlikely intersections) | finiteness / height bounds for `X ∩ H_m` in `𝔾_m^n` | char 0; Zariski/height, not `𝔽_p` grid counts |
| Scanlon, *A positive characteristic Manin–Mumford theorem*, Compositio **141** (2005) | Zariski closure of torsion on semiabelian varieties in char `p` | closure, not `#` on a fixed-order subgroup grid |
| Chang–Kerr–Shparlinski–Zannier, *Elements of large order on varieties over prime finite fields*, JTNB **26** (2014) | for fixed `V/ℤ`, almost all `p`, all but `C(V)` points of `V(𝔽_p)` have a coordinate of large multiplicative order | **complementary**: says points on `V` are *not* in small-order subgroups; does not bound `#(V ∩ H^r)` |
| Konyagin–Shparlinski–Vyugin (and Makarychev), *Polynomial Equations in Subgroups…*, in *Analysis at Large* (Springer 2022) / arXiv:2005.05315, Thm 1.2 | systems of **bivariate** equations on `G²` (still dim-1 curves / several cosets) | still ambient `G×G`, not `V` of dim≥2 in `H^r` |
| Vyugin–Shkredov, intersections of additive shifts of subgroups | Stepanov on `|G∩(G+a)∩⋯|` | additive shifts, not variety∩`H^r` |

**Stepanov for systems in `k≥2` subgroup variables on a higher-dim variety:** literature uses Stepanov for bivariate (or few) equations on `G²`; an extension giving power saving for `#(V∩H^r)` with `dim V≥2` and `r` large: **[NOT FOUND]**.

### Secondary — character sums on smooth quadrics ∩ `𝔾_m^r`

**Katz**, *Estimates for nonsingular mixed character sums*, IMRN (2007), Thms 1.1–1.2:
square-root cancellation `|Σ_{x∈k^n} ψ(f)χ(g)| ≤ C(#k)^{n/2}` for Deligne polynomials with transverse highest forms — sums over the **full affine space**, not over a multiplicative subgroup grid, and not restricted to a fixed quadric `V`.

Whether the specific quadric `Σ x_i² + Σ_{i<j} x_i x_j + Σ x_i + 1` (restricted to the torus) satisfies nondegeneracy of Katz / Adolphson–Sperber / Fu–Wan / Rojas-León **for all nontrivial character tuples**, yielding `O(p^{d/2})` on `V(𝔽_p)` or on `V∩H^r`: **not verified in the literature for this shape** — treat as **[NOT FOUND]** as a packaged theorem. (Inference: some character tuples may make the form degenerate; would need a case-by-case check.)

**Next place to look.** Shparlinski surveys on exponential sums over subgroups; Corvaja–Zannier follow-ups; any “higher-dimensional Stepanov” notes. Unlikely-intersections-over-`𝔽_p` (e.g. Shparlinski–Vyugin orbit papers) remain orbit-frequency, not fixed-`V`×`H^r` counts.

---

## TARGET B — Makarychev–Vyugin without `P(0,0)=0`

### Original hypothesis — **FOUND**

**Makarychev–Vyugin**, Arnold Math. J. **5** (2019), Theorem 2: requires irreducible `P` of bidegree `(m,n)` with **`P(0,0)=0`** and `deg_x P(x,0)≥1`, etc.

### Successor — **FOUND, but different obstruction**

**Konyagin–Shparlinski–Vyugin** (with Makarychev in related work), *Polynomial Equations in Subgroups and Applications*, Analysis at Large (Springer, 2022); arXiv:2005.05315, **Theorem 1.2**:

- Drops `P(0,0)=0`.
- Replaces it by: the **lowest-degree** homogeneous part `P^♯` (degree `min{i+j: a_{ij}≠0}`) **consists of at least two monomials**.
- Bound still `≪ t^{2/3}` on solutions in `G²` (sum over `h` `G`-independent scalings).

**Does this cover `b²+bc+c²+b+c+1=0`?** **No.**
For that polynomial the lowest degree is `0` (constant term `1`), so `P^♯ ≡ 1` — **one monomial**. Theorem 1.2’s hypothesis fails. Translation to kill the constant term destroys the multiplicative grid (as the prompt notes).

Makarychev–Vyugin **Corollary 1** treats `P_{\mathrm{hom}}(x,y)−1=0` (homogeneous minus one) as a special case — not the mixed quadratic+linear+constant shape.

**Explicit note of the obstruction in print:** papers state the `P^♯` (≥2 monomials) / `P(0,0)=0` hypotheses as technical; a published sentence “constant-term case is open because translation breaks subgroups”: **[NOT FOUND]** as a dedicated remark, but the hypothesis lists make the gap evident.

**Verdict.** Exact removal of `P(0,0)=0` for nonzero-constant curves: **not found**. Closest successor still excludes the project’s model equation.

---

## TARGET C — RS lossless-condenser impossibility?

### What GUV actually proves — **FOUND**

**Guruswami–Umans–Vadhan**, *Extractors and condensers from univariate polynomials*, ECCC TR06-134 (2006) / CCC / JACM lineage:

- **Main construction** (Thm 1.1 etc.): **Parvaresh–Vardy**-based condenser that is essentially **lossless** (loses only seed entropy +1 bit), entropy rate `1−α`.
- **Reed–Solomon analogue** (Thm 6.8): natural univariate / successive-evaluation map is a **lossy** condenser retaining a `(1−α)` fraction of min-entropy.
- **Theorem 6.9** (structural, citing GHSZ / Ta-Shma–Zuckerman style examples): for the RS construction `C` of (2), if `p|(q−1)`, there is a source of large min-entropy (pth powers of low-degree polynomials) whose output support lies in a set of size `w^m` with `w=(q−1)/p+1`, so output entropy rate is forced below 1 and output/input entropy ratio is a constant `<1`. **These defects are inherent to that construction**, not artifacts of the analysis.

### General impossibility? — **[NOT FOUND] / false as stated**

No theorem found that **every** condenser derived from plain Reed–Solomon (any encoding of messages as univariate polynomials + any evaluation pattern) **cannot** be lossless. Counterweight: PV codes are RS variants and **do** yield lossless condensers (GUV’s main theorem). Capalbo–Reingold–Vadhan–Wigderson (*Randomness conductors…*, STOC 2002) show the spectral `d/2` barrier for expanders is circumventable by non-spectral constructions — so Kahale-type barriers do not forbid lossless condensers in general.

**Distinction for the project.** GUV shows “natural RS condenser is provably lossy.” That is **not** “list size / `Λ_max` for RS on `μ_n` must be superpolynomial.” Lossless condensers ↔ very strong expansion; failure of one RS map to be lossless does not imply the open `Λ_max≤poly(n)` is false. Open problem status: still “not known how,” not “provably impossible.”

---

## TARGET D — moment curve / power-sum fibres on `μ_n`

### Main ask — **[NOT FOUND]**

Bound on `max_z #{ m-subsets of P_w summing to z }` for `P_w={(x,x²,…,x^w):x∈μ_n}`, with **`w` growing linearly in `n`**: no theorem located. Equivalent phrasings (Vandermonde varieties ∩ subgroup grids; Chow/symmetric-function fibres on `μ_n`; monic divisors of `X^n−1` in an affine flat) — same hole as lit sweeps #28 and the gas/`Λ_max` programme. Adjacent: sparse root counts (Bi–Cheng–Rojas etc.) bound roots of sparse polys, not fibres of the power-sum map.

### Sidon background ask — **partially FOUND (elementary)**

**Statement (standard).** If `S` is Sidon (`B_2[1]`) of size `k` in an abelian group, then for each target sum the number of unordered pairs is `≤1` (or `≤2` counting doubles). Hence the number of `m`-subsets with a fixed sum is at most on the order of `\binom{k}{m-2}` (choose `m−2` free elements; the last pair is uniquely determined by the residual sum, when it exists). The normalised form `≤ \binom{k}{m-2}/\binom{m}{2}` is the natural orbit-count under permuting the `m`-set; treat as **folklore / elementary**, not a named deep theorem.

**Near-attainment.** Singer / Bose–Chowla perfect difference sets and the parabola `{(x,x²):x∈𝔽_q}` in `𝔽_q²` are the classical extremal Sidon examples (O’Bryant, *A complete annotated bibliography…*, EJ Combinatorics DS11; Bose–Chowla; Erdős–Turán). Exact attribution of the `\binom{k}{m-2}/\binom{m}{2}` packaging: **[NOT FOUND]** as a single canonical citation; appears as a routine counting lemma in additive-combinatorics arguments. Erdős–Freud-type results on “`B_2` but not `B_3`” address higher additive energy, not this exact fibre bound.

**Does not reach `w=Θ(n)`.** Sidon controls only the `w=2` moment curve in the ambient additive group; the project needs `w=γn` power sums on `μ_n`.

---

## TARGET E — split BCH, intermediate coset weight

### Charpin–Helleseth–Zinoviev line — **FOUND, wrong regime**

- **Charpin**, *Weight distributions of cosets of two-error-correcting binary BCH codes…*, IEEE TIT **40** (1994).
- **Charpin–Zinoviev**, *On coset weight distributions of the 3-error-correcting BCH-codes*, SIAM J. Discrete Math. **10** (1997).
- **Charpin–Helleseth–Zinoviev**, *The coset distribution of triple-error-correcting binary primitive BCH codes*, IEEE TIT **52** (2006).

These determine full coset weight distributions for **binary primitive** BCH of designed distance `7` (3-error-correcting), length `2^m−1`, and relate to covering radius `ρ=5` (Helleseth 1978). Focus: weights near the covering radius / coset leaders / orphans.

### Match to the ask — **[NOT FOUND]**

Need: **ternary** `{−1,0,+1}` balanced vectors, **split** defining set in the **base field** (`n|p−1`), rate `→1`, designed distance `Θ(n)`, count at **intermediate** weight (strictly inside covering radius), maximised over cosets.

None of the Charpin–Helleseth–Zinoviev results address that. Assmus–Mattson / classical BCH enumerators: see lit sweep #28 — same mismatch. Intermediate-weight max-fibre for this split family: **[NOT FOUND]**.

---

## Cross-cutting

1. **Do not cite** GUV Thm 6.9 as proving `Λ_max` must be large — wrong implication.
2. **Do not cite** KMSV Thm 1.2 as removing the constant-term barrier for `b²+bc+c²+b+c+1` — `P^♯` still blocks.
3. **Target A** is confirmed empty for dim≥2; the programme’s dependence on a missing higher-dimensional subgroup-grid bound is accurate, not an oversight of obscure papers.
4. Dead-ends in the prompt (deep holes, GS/Johnson, Weil-on-`μ_n` at deg `Θ(n)`, generic RS list-decoding capacity, energy/CS, MacWilliams/MDS) were not re-swept.

---

## Bibliography (anchors)

1. García–Voloch, JNT 30 (1988).
2. Corvaja–Zannier, JEMS 15 (2013).
3. Makarychev–Vyugin, Arnold Math. J. 5 (2019).
4. Konyagin–Shparlinski–Vyugin, *Polynomial Equations in Subgroups…*, Analysis at Large, Springer 2022 (arXiv:2005.05315).
5. Chang–Kerr–Shparlinski–Zannier, JTNB 26 (2014).
6. Katz, IMRN 2007 (nonsingular mixed character sums).
7. Guruswami–Umans–Vadhan, ECCC TR06-134 / condensers from univariate polynomials.
8. Capalbo–Reingold–Vadhan–Wigderson, STOC 2002.
9. O’Bryant, EJ Combinatorics DS11 (Sidon survey).
10. Charpin–Helleseth–Zinoviev, IEEE TIT 2006 (and 1994/1997 precursors).
11. Internal: `lit_sweep28_BCH_ternary_near_min_weight.md`; `EXTERNAL_SEARCH_PROMPT.md`.
