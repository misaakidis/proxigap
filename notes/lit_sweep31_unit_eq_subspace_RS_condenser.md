# Lit sweep #31: Char-p unit equations, Subspace-mod-p, RS lossless condensers

*2026-07-21. Executed the user’s five-target brief. Dead-ends skipped. Per target:
exact / partial / **[NOT FOUND]**; paper-states vs infer.*

---

## Executive summary

| Target | Exact ask? | Headline |
|---|---|---|
| **1** Char-p unit equations | **Partial** (2-term counting FOUND; split/`μ_n⊂𝔽_p` / `k`-term counting **[NOT FOUND]**) | Exceptional locus = G-isotrivial / Frobenius; completely-split torsion case is the degenerate end |
| **2** Quantitative ESS for torsion | **Partial** (char-0 bounds FOUND, depend only on `k`; poly(`n`) uniform in `k` on `μ_{2^v}` **[NOT FOUND]**) | Evertse ≤ `(k+1)^{3(k+1)²}` |
| **3** Subspace Theorem mod `p` | **Negative FOUND**; positive analogue **[NOT FOUND]** | Finiteness fails; structure up to Frobenius replaces ESS |
| **4** RS lossless impossibility | **Partial** (GUV 6.9 construction-specific); general / `μ_n` **[NOT FOUND]** | “Provably impossible” ≠ “no better analysis” |
| **5** KSV `P^♯` | **FOUND** (arXiv:2005.05315 is the right paper) | Lowest-degree homogeneous part; not a normalised model |

**For the programme:** the completely-split case (`μ_n ⊂ 𝔽_p`, Frobenius trivial on `μ_n`) sits in the **exceptional / isotrivial** regime of the char-`p` theory — the engine that replaces the Subspace Theorem does **not** deliver a poly(`n`) nondegenerate count there. Char-0 torsion bounds are exponential in `k²`, useless when `k=m=Θ(n)`.

---

## Target 1 — char-`p` / function-field unit equations

### Voloch (2-term) — **FOUND**

**Cite.** J.F. Voloch, *The equation `ax+by=1` in characteristic `p`*, J. Number Theory **73** (1998), 195–202 (preprint: [web.ma.utexas.edu/.../axby.pdf](https://web.ma.utexas.edu/users/voloch/Preprints/axby.pdf)).

**Paper states (Thm 2).** Let `K` be a field of char `p>0`, `G ≤ K^*×K^*` with `dim_ℚ(G⊗ℚ)=r` finite. Then `ax+by=1` has at most
\[
p^r(p^r+p-2)/(p-1)
\]
solutions in `G`, **unless** `(a,b)^n ∈ G` for some `n≥1` (“G-trivial”).

**Exceptional / degenerate locus (paper states).**
- **G-trivial:** `(a,b)^n ∈ G` — then Frobenius produces infinitely many solutions in function fields.
- **G-isotrivial / G-bad / G-awful** (internal to the proof): equation equivalent to one with coefficients in `K^p`, or defined over a finite field after a `G`-automorphism.

This **is** the Frobenius-orbit / `p`-power-dependence case (paper + later expositions).

### Koymans–Pagano — **FOUND** (removes `p` from the bound)

**Cite.** P. Koymans, C. Pagano, *On the equation `x+y=1` in finitely generated multiplicative groups in positive characteristic* (see Leiden theses / talks; bound `31·19^{r+1}`).

**Paper states.** At most `31·19^{r+1}` solutions unless `(a,b)^n ∈ G` with `(n,p)=1` (or inequivalent non-trivial solutions ≤ `31·19^r` depending on formulation). Answers Voloch’s conjecture that the bound need only depend on rank `r`.

### `k`-term structure (not counting) — **FOUND**

| Cite | What it states |
|---|---|
| Derksen–Masser, *Linear equations over multiplicative groups, recurrences, and mixing I*, Proc. LMS (2012) | Effective structure: `V(G)` is a finite union of sets involving ≤`n−1` Frobenius operators and linear cosets; exceptional when `V` is `G`-isotrivial |
| Moosa–Scanlon (F-sets); Ghioca | Structure of intersections as F-sets / Frobenius-twisted cosets |
| Abramovich–Voloch | Mordell–Lang in char `p`: counterexamples only when essentially defined over a finite field |

**Paper states (Derksen–Masser):** size of solutions **cannot** be bounded uniformly in `V` for fixed `G` (explicit examples). So even the structure theory warns against uniform-in-coefficients counting of the ESS shape.

### Completely split / `μ_n ⊂ 𝔽_p` — **[NOT FOUND]** as a counting theorem

**What matches.**
- `G = μ_n^k ⊂ 𝔽_p^*` has **ℚ-rank `0`** (pure torsion).
- Frobenius acts as the identity on `μ_n` (since `x^p=x` for `x∈𝔽_p`), so Frobenius orbits on `μ_n` are **singletons**.

**Inference (flagged):** the Voloch/Derksen–Masser **exceptional locus** (G-isotrivial / defined over a finite field / Frobenius) is exactly the regime containing the completely-split problem. The positive counting theorems are designed for the **non-isotrivial** / positive-rank / function-field setting. They do **not** paper-state a poly(`n`) bound on nondegenerate solutions of `k`-term unit equations in `μ_n ⊂ 𝔽_p`.

**Counting bounds for nondegenerate `k`-term unit equations in char `p` with:**
- (a) uniformity in coefficients,
- (b) controlled `k`-dependence,
- (c) covering the finite-field completely-split case,

**[NOT FOUND].** Closest: 2-term Voloch/Koymans (excludes G-trivial); Derksen–Masser structure without uniform size.

**Power-sum systems** `Σ_{i∈M} x_i^j = z_j` (`j=1..w`) are **systems** of unit-equation type, not a single linear equation — even further from Voloch’s theorem. Transfer **[NOT FOUND]**.

---

## Target 2 — quantitative ESS for torsion (roots of unity)

### Best char-0 bounds — **FOUND**

| Cite | Bound on `#` nondegenerate solutions | Depends on |
|---|---|---|
| Schlickewei, *Equations in roots of unity*, Acta Arith. **76** (1996) | `≤ 2^{4(n+1)!}` | `n=#`terms only |
| **Evertse**, *The number of solutions of linear equations in roots of unity*, Acta Arith. **89** (1999), **Theorem** | `≤ (n+1)^{3(n+1)^2}` | `n=#`terms only |
| Conway–Jones, Acta Arith. **30** (1976) | better for rational coeffs | — |
| Mann (1965); Lam–Leung, J. Algebra **224** (2000) | vanishing-sum **weights**, not solution counts of general unit equations | primes dividing `m` |

**Paper states (Evertse):** bound depends **only on the number of terms**, not on the order of the roots of unity; works in any char-0 field. Nondegeneracy = no vanishing proper subsum (matches your coset-subsum hypothesis in spirit).

### Poly(`n`) uniformly in `k`, restricted to `μ_n` with `n=2^v` — **[NOT FOUND]**

- Evertse’s bound is **super-exponential in `k`**, independent of the ambient order `N` of roots of unity. When `k=m=Θ(n)` it is useless.
- Restricting unknowns to lie in a **fixed** `μ_n` can only **decrease** the count, but no theorem found that upgrades this to `≤ n^{O(1)}` **uniformly in `k`**.
- **Lam–Leung:** for `m=2^a`, vanishing sums have even weight — structural, not a poly(`n`) census of nondegenerate unit-equation solutions.
- **2-power-specific quantitative ESS:** **[NOT FOUND]** beyond Lam–Leung / project char-0 vacuity.

---

## Target 3 — Subspace Theorem mod `p` / rank-1 analogues

### Negative / structural — **FOUND**

**Paper/talk states (Koymans exposition of Voloch):**
> “Can one still hope to show there are finitely many solutions? **No**” — example `t^{p^k}+(1−t)^{p^k}=1` in `𝔽_p(t)`.

**Paper states (Derksen–Masser):** classical ESS/Subspace finiteness is **false** in char `p`; replaced by descent involving Frobenius and isotriviality.

**Nearby (different object):**
- Corvaja–Zannier, JEMS: gcd estimates / subgroup equations over finite fields (curve case) — **not** a Subspace Theorem.
- Bombieri–Gubler: number-field / height treatment of Subspace; no FF substitute delivering ESS.
- Diophantine approximation in char `p`: Roth analogue **fails** (Osgood / Voloch deformation literature).

### Positive analogue (nondegenerate unit-equation finiteness over `𝔽_p` / completely split primes) — **[NOT FOUND]**

No paper found that states: “there is a Subspace-Theorem analogue over finite fields giving ESS-type finiteness for nondegenerate unit equations.” Explicit surveys emphasise **replacement by Frobenius structure**, not a literal analogue.

**For reductions mod a completely split prime** (`n|p−1`, roots in base field): **[NOT FOUND]** as a positive theorem; the split case is the isotrivial/finite-field end where char-`p` theory is weakest for counting.

---

## Target 4 — impossibility of RS as lossless condenser

### Construction-specific obstruction — **FOUND**

**Cite.** Guruswami–Umans–Vadhan, ECCC TR06-134 / J. ACM **56** (2009), **Theorem 6.9**.

**Paper states:** for **their** natural RS condenser `C` (successive evaluations of a degree-`<n` polynomial), if `p|(q−1)`, there exists a source (pth powers) for which the output support is tiny — so entropy rate and output/input min-entropy ratio are forced to constants `<1`. Defects are **inherent to that construction**, not artifacts of analysis.

### General impossibility (any RS-based / power-map condenser cannot be lossless) — **[NOT FOUND]**

- Kalev–Ta-Shma (APPROX/RANDOM 2022): lossless condensers from **multiplicity codes** — alternative algebraic engine, not an RS lower bound.
- Ta-Shma–Umans–Zuckerman; Capalbo–Reingold–Vadhan–Wigderson: constructions / spectral barriers, not RS-impossibility.
- Post-2020 FRI/Basefold/DeepFold literature uses multiplicative FFT domains and **assumes** list-decodability conjectures — does **not** prove or disprove losslessness of a GUV-style RS condenser on `μ_n`.

**Distinguish carefully:**
| Claim | Status |
|---|---|
| “No better analysis of GUV’s RS map is known to make it lossless” | True (GUV 6.9) |
| “Plain RS cannot yield any lossless condenser” | **[NOT FOUND]** / contradicted in spirit by PV (RS variant) being lossless |
| “RS condenser on multiplicative subgroups / FFT domains cannot be lossless” | **[NOT FOUND]** |

---

## Target 5 — KSV / arXiv:2005.05315 and `P^♯`

### Identity of the paper — **FOUND**

**arXiv:2005.05315** *is* S.V. Konyagin, I.E. Shparlinski, I.V. Vyugin, *Polynomial Equations in Subgroups and Applications* (also in *Analysis at Large*, Springer 2022). Not a different paper.

### Exact definition of `P^♯` — **FOUND** (paper states)

From (1.7)–(1.8) of the ar5iv text:

> For irreducible `P(X,Y)=Σ_{i+j≤d} a_{ij} X^i Y^j`, define  
> `d^♯ := min{ i+j : a_{ij}≠0 }`  
> and  
> `P^♯(X,Y) := Σ_{i+j=d^♯} a_{ij} X^i Y^j`  
> — the **lowest-degree homogeneous part** (not the highest).

**Normalised model?** The paper does **not** define `P^♯` after a change of coordinates or “normal form.” It is intrinsic to the given affine model. (Scalings `P(λX,μY)` appear separately as the set `𝒫` for `G`-independence.)

### Theorem 1.2 hypotheses (paper states)

- `P` irreducible, `deg_X=m`, `deg_Y=n`;
- **`P^♯` has at least two monomials**;
- subgroup order `t` with `½ p^{3/4} h^{-1/4} ≥ t ≥ max{h², c₀(m,n)}`;
- `h` many `G`-independent scalings;
- bound `Σ_i #\{(u,v)∈G²: P_i(u,v)=0\} < 12mn(m+n) g h^{2/3} t^{2/3}`.

**Consequence for `b²+bc+c²+b+c+1`:** lowest degree is `0`, so `P^♯≡1` (one monomial) — hypothesis fails. Torus automorphisms that raise degree can change `P^♯` (project lead); that is **outside** what the paper states about normalisation.

---

## Programme implications

1. **Do not expect** Voloch/Koymans/Derksen–Masser to bound block-free fibres in `μ_n ⊂ 𝔽_p` — that is the isotrivial/split end where their counting fails or is excluded.
2. **Char-0 ESS** (Evertse) controls the torsion equation in `ℂ` with bound exponential in `k²` — explains char-0 vacuity of *types*, not mod-`p` poly(`n`) gas counts at `k=Θ(n)`.
3. **Subspace-mod-`p`:** literature’s answer is structural replacement, not an analogue — consistent with Target A emptiness.
4. **RS lossless:** still open as a general question; only GUV’s specific map is proved lossy.
5. **`P^♯`:** confirmed lowest-degree; no hidden normalisation in KSV.

---

## Bibliography (anchors)

1. Voloch, JNT 73 (1998) / axby.pdf.
2. Koymans–Pagano (positive-char unit equation, bound `31·19^{r+1}`).
3. Derksen–Masser, Proc. LMS (2012); Moosa–Scanlon; Ghioca.
4. Evertse, Acta Arith. 89 (1999); Schlickewei, Acta Arith. 76 (1996).
5. Conway–Jones, Acta Arith. 30 (1976); Lam–Leung, J. Algebra 224 (2000).
6. GUV, J. ACM 56 (2009), Thm 6.9.
7. Kalev–Ta-Shma, APPROX/RANDOM 2022.
8. Konyagin–Shparlinski–Vyugin, arXiv:2005.05315, Thm 1.2 & eqs. (1.7)–(1.8).
