# Lit sweep #6: structure-plus-remainder METHODS for fiber counts (√q-free)
# (methodology only — orthogonal to object sweeps #1–5)

*2026-07-19. Do **not** re-search the RS / \(E_w\) / \(\Lambda_{\max}\) object;
five sweeps already place that object as **[NOT FOUND]**.  
Parents: [`core_object.md`](core_object.md) two-fluid, [`lit_sweep5_list_interior_maxfiber.md`](lit_sweep5_list_interior_maxfiber.md) attack L1,
[`first_principles_accidental_energy.md`](first_principles_accidental_energy.md).  
Object dead ends **not** re-reported (Zhu–Wan; GPP; Lai–Wan; Nguyen; Li–Wan;
Bazzi; list recovery; GM-MDS; BGM/GZ/AGL; Bonneau; MacWilliams; RS list-size
papers as such).*

---

## Target method shape (context only)

\[
X_z=\#\{M\subset\mu_n:|M|=m,\,E_w(M)=z\},\qquad
w=m-k,\quad
A(m)=\binom{n}{m}q^{k-m}.
\]
Condensate (antipodal / Sivek–Lam–Leung vanishing-sum configurations) is
**exactly enumerable**. Need a technique proving
\[
\max_z X_z^{\mathrm{gas}}
\;\le\;
\mathrm{poly}(n)\cdot A(m)
\quad\text{or}\quad
\sum_z\mathbb E\bigl[X_z^{\mathrm{gas}}(X_z^{\mathrm{gas}}-1)\bigr]
\;\le\;
\mathrm{poly}(n)\,A(m)^2,
\]
with **no** Weil / character-sum error of size \(\sqrt{q}\) (vacuous past annealed
cutoff). Domain: \(\mu_{2^v}\subset\mathbb F_p^\times\), huge index, \(p=\mathrm{poly}(n)\).

---

## Regime discipline

| Failure mode | Flag |
|---|---|
| Error \(\sqrt{q}\) or \(\mathrm{poly}(q)\) | **[BREAKS: √q]** |
| Needs full-field / random / exp-large domain | **[BREAKS: domain]** |
| Method exists but no known transfer to \(E_w\) on \(\mu_{2^v}\) | **[PLAUSIBLE, pending]** / **[NOT FOUND]** |

---

## Q1 — Polynomial method / slice rank for solution / fiber counts

### Croot–Lev–Pach / Ellenberg–Gijswijt / Tao slice rank — [PLAUSIBLE, pending] wrong *output shape*

**Method.** Bound the size of a subset \(A\subseteq\mathbb F_p^n\) with few nontrivial
solutions to a fixed linear system by the slice rank of an associated indicator
tensor (symmetric CLP formulation).

**√q-free?** Yes — algebraic rank, no Weil.

**Transfer to \(E_w\) fibers.** Slice rank bounds **configuration-free set size**,
not max fiber size of a polynomial map on \(m\)-subsets. Domain is product space
\(\mathbb F_p^n\), not \(\mu_{2^v}\). No published use found that writes
\(\max_z X_z\le\mathrm{Cond}+\mathrm{poly}\cdot A\). Could at best certify that a
*large* gas fiber forces algebraic structure — inverse to the needed upper bound.
**Not** the residual-second-moment tool.

### Sauermann / Mimura–Tokushige slice-rank variants (distinct / high-rank solutions) — [BREAKS: domain] + wrong shape

**Method.** Upgrade slice rank to force distinct variables or high-rank solution
tuples in linear systems over \(\mathbb F_p^n\).

**Transfer.** Still set-size / existence, still \(\mathbb F_p^n\). Does not upper-bound
symmetric-map fibers on a cyclic multiplicative subgroup.

### Combinatorial Nullstellensatz / Alon–Füredi — [PLAUSIBLE, pending] degree-limited only

**Method.** Nonvanishing / covering bounds from polynomial degree; controls zeros
of a single polynomial on a grid.

**√q-free?** Yes.

**Transfer.** \(E_w(M)=z\) is a system of \(w\) equations in \(\binom{n}{m}\)
indicators — not a single low-degree polynomial on a product grid of size poly(\(n\)).
No fiber-size theorem of the Cond+poly·avg shape found via CN alone.

### Value-set / image-size polynomial bounds (Mullen–Wan–Wang; Smith; Zan–Cao) — [BREAKS: domain]

**Method.** Upper-bound \(|f(\mathbb F_q^n)|\) from degree / Newton polytope when \(f\)
is not bijective — algebraic, often √q-free.

**Transfer.** Controls **image** size (spread), which by pigeonhole only controls
*average* fiber — exactly the DSH polarity already flagged in `core_object.md`.
Does not bound max fiber of \(E_w\) on \(\mu_n\).

### Slice rank / CLP used to upper-bound fiber sizes of elementary-symmetric maps — [NOT FOUND]

---

## Q2 — Circle method major / minor arcs (abelian / function-field)

### Classical / finite-field / function-field circle method (Hardy–Littlewood; Vinogradov; Sawin 2024 Waring over \(\mathbb F_q[T]\)) — [BREAKS: √q]

**Method.** Split frequencies into major arcs (structured main term) and minor arcs
(remainder); bound minor arcs by exponential sums.

**Error.** Function-field refinements (Sawin) replace Weyl differencing by Katz
singular-locus estimates — still **square-root cancellation** modulated by singularity
dimension. Stratification of exponential sums (Kowalski et al.) same wall.

**Transfer.** Indicator expansion of \(E_w(M)=z\) via additive characters on
\(\mathbb F_p^w\) produces exactly the forbidden \(\sqrt{q}\) gas error past cutoff.

### “Higher-order Fourier” circle method (Tao) — [PLAUSIBLE, pending]

**Method.** Control minor-arc / uniformity contributions by Gowers \(U^{s}\) norms
instead of classical Weyl inequalities; major arcs = nilsequence / polynomial-phase
structure.

**√q-free?** In principle yes if the \(U^s\) bound is combinatorial / inverse-theoretic
rather than Weil. In practice applications still often route through exponential sums.

**Transfer.** Needs an inverse theorem for the counting form of colliding \(m\)-sets
with equal \((e_1,\ldots,e_w)\) on \(\mu_{2^v}\). No such minor-arc package found for
symmetric-function fibers. Closest: Gowers inverse on bounded-torsion groups
(Jamneshan–Shalom–Tao) — domain-friendly for \(2\)-groups, but for **additive**
patterns on \(\mathbb Z/2^v\mathbb Z\), not \(E_w\) on the embedded \(\mu_n\subset\mathbb F_p\).

### Combinatorial (non-character) minor-arc bound for subset-sum / symmetric counts on \(\mu_{2^v}\) — [NOT FOUND]

---

## Q3 — Structure theorems / arithmetic regularity / Gowers

### Green–Tao arithmetic regularity + counting lemma (arXiv:1002.2028; Altman non-flag 2209.14083) — [PLAUSIBLE, pending]

**Method.** Decompose \(f=f_{\mathrm{nil}}+f_{\mathrm{sml}}+f_{\mathrm{unf}}\)
(nilsequence / structured + \(L^2\)-small + Gowers-uniform); count linear patterns
via the nilsequence piece; uniform piece contributes near the average.

**√q-free?** Yes — no Weil; errors are Gowers / \(L^2\).

**Transfer.** Native to **linear** forms on \([N]\) or abelian groups. \(E_w\) fibers
are **nonlinear** conditions in the \(\mathbb F_p\)-embedding of \(\mu_n\). Would need
a regularity lemma for functions on \(\mu_n\) controlling elementary-symmetric /
power-sum observables — not in GT10. Flag condition / complexity issues for the
counting lemma compound the gap.

### Peluse–Prendiville polynomial Szemerédi / nonlinear Roth inverse theorems — [PLAUSIBLE, pending]

**Method.** Inverse theorems: if a polynomial configuration count exceeds the
average, the weighting function correlates with structured phases; degree-lowering
reduces Gowers degree until Fourier / \(U^1\) control.

**√q-free?** Yes (combinatorial / analytic on \(\mathbb Z/N\mathbb Z\)).

**Transfer.** Closest published “count − average ⇒ structure” toolkit for
**polynomial** configurations. Still: configurations live in \(\mathbb Z/N\), not
as fibers of \(E_w:\binom{\mu_n}{m}\to\mathbb F^w\). A transfer would rephrase
equal-\(E_w\) collisions as a polynomial system on discrete logs — heavy and
unproven. Best Q3 candidate if Q4 stalls.

### Hypergraph containers (Balogh–Morris–Samotij; Saxton–Thomason) — [PLAUSIBLE, pending]

**Method.** Every independent set of a sparse uniform hypergraph sits in one of
few “containers” that are almost edge-free — structure (containers) + sparse
pseudorandom residual; enumerative bounds without Fourier.

**√q-free?** Yes.

**Transfer.** Encode “\(m\)-sets with a fixed \(E_w\)-value forming a large fiber”
as independent sets in an auxiliary hypergraph whose edges forbid incompatible
partial configurations. Non-obvious hypergraph design; containers give
*enumeration of structured families*, not automatically
\(\max X_z\le\mathrm{poly}\cdot A\). Promising as a way to **list** condensate-like
clusters, then bound the rest by first-moment.

### Frieze–Kannan cut decomposition / weak regularity — [PLAUSIBLE, pending] wrong scale

**Method.** Matrix = sum of few cut matrices + small cut-norm error; counting via
cut-norm control — purely combinatorial / linear-algebraic.

**√q-free?** Yes.

**Transfer.** Would need a matrix whose entries encode \(E_w\)-agreements; index set
\(\mathbb F^w\) has size \(q^w\), catastrophic. Not usable at prize scale without a
compressed indexing.

### Gowers-uniform / regularity applied specifically to \(E_w\) fibers on \(\mu_{2^v}\) — [NOT FOUND]

---

## Q4 — Second moment with subtracted degenerate class

### Classical truncated / dependency-graph second moment (Janson; Alon–Spencer) — [VERIFIED transferable] *template*

**Method.** Write \(\mathbb E[X^2]=\mathrm{diag}+\sum_{\mathrm{dep}}+\sum_{\mathrm{indep}}\);
delete or cap a dependency class; bound the independent off-diagonal by
\((\mathbb EX)^2\cdot\mathrm{poly}\).

**√q-free?** Yes if dependence is combinatorial.

**Transfer.** Exact shape of sweep #5 Lemma L1. Dependence relation for indicators
\(1_{E_w(M)=z}\): declare \(M\sim M'\) when \(M\Delta M'\) is condensate-structured
(vanishing power-sum / antipodal). Residual pairs: equal \(E_w\) ⇒ characteristic
polynomials of disagreement coincide at degree \(\le w\) — bound by enumerating
intersection sizes \(t=|M\cap M'|\) and free choices on \(\mu_n\), **without**
expanding into characters.

### Small subgraph conditioning (Robinson–Wormald; quantitative variants) — [VERIFIED transferable] *philosophy*

**Method.** When \(\mathrm{Var}(Y)\asymp(\mathbb EY)^2\) because of short structured
subgraphs, condition on those counts (Poisson); residual variance drops to
\(o((\mathbb EY)^2)\) and Chebyshev applies — structure explains the variance,
gas concentrates.

**√q-free?** Yes (configuration model combinatorics).

**Transfer.** Condensate ↔ “short cycles”; gas residual ↔ conditioned \(Y\). Does
not give a ready formula for \(E_w\), but is the cleanest published **two-fluid
variance** method. Use as the proof *outline* once the collision taxonomy exists.

### CSP / k-SAT reweighted second moment (Achlioptas–Moore lineage; independence-point analyses) — [PLAUSIBLE, pending]

**Method.** Reweight solution indicators so the independence point of the second
moment matches the product measure; kill clustered / degenerate correlations.

**√q-free?** Yes.

**Transfer.** Suggests *reweighting* \(m\)-sets (e.g. by intersection type with a
fixed condensate) before taking \(\mathbb E[X^2]\). Not algebraic-field native;
worth borrowing the independence-point diagnostic only.

### Balog–Wooley / additive-energy decompositions — [BREAKS: wrong object]

**Method.** Partition a set into low additive-energy + low multiplicative-energy
pieces (sum-product).

**Transfer.** Decomposes **sets**, not fiber counts of \(E_w\). Energy identities in
Proxigap (`first_principles_accidental_energy.md`) already play a related bookkeeping
role; BW does not supply the gas max-fiber bound.

### Design-theory pair-coverage variance / permanent fiber counts — [NOT FOUND] usable transfer

No design-theoretic variance bound found that yields
\(\mathrm{Var}(X_z^{\mathrm{gas}})\le\mathrm{poly}\cdot A^2\) for symmetric-function
fibers on \(\mu_{2^v}\).

### Combinatorial residual second moment for \(E_w\) on \(\mu_{2^v}\) after condensate deletion — [NOT FOUND] as a theorem

(The *method family* exists; the *instance* is the open step.)

---

## (i) Ranked top-3 methods for the gas term

1. **Truncated combinatorial second moment (Q4 / Janson-style)** — directly matches
   L1; √q-free by refusing character expansions; condensate = explicit dependency
   class already in hand (Sivek / Lam–Leung).
2. **Small-subgraph-conditioning outline (Q4)** — proof architecture for
   “structure explains \(\mathrm{Var}\); residual concentrates”; use after (1)’s
   taxonomy.
3. **Peluse-style polynomial inverse / Gowers control (Q3)** — best backup if
   pure combinatorics stalls on mid-band \(w\); √q-free in native setting; needs
   a new inverse theorem for equal-\(E_w\) collisions.

*(Containers as runner-up for enumerating structured clusters; slice rank and
classical circle method ranked below — wrong shape or √q.)*

---

## (ii) Explicit [NOT FOUND] list

1. Slice-rank / CLP bound on **max fibers** of elementary-symmetric / power-sum
   maps (vs configuration-free set size).
2. Finite-abelian / \(\mu_{2^v}\) circle method whose **minor arcs are combinatorial**
   (no Weil/Katz).
3. Arithmetic regularity / Gowers counting lemma for \(E_w\)-fiber observables on
   \(\mu_{2^v}\).
4. Published theorem: residual second moment of \(E_w\) fibers on \(\mu_{2^v}\) after
   subtracting Sivek–Lam–Leung condensate \(\le\mathrm{poly}\cdot A^2\).
5. Hypergraph-container encoding that yields \(\Lambda_{\max}^{\mathrm{gas}}\le\mathrm{poly}\cdot A\).

---

## (iii) Synthesis — try this first

**First method.** Prove the residual pair correlation by a **combinatorial collision
taxonomy** (Q4 truncated second moment), not slice rank and not circle method.

**Concrete for \(E_w\) on \(\mu_{2^v}\).** Fix interior \(m\), \(w=m-k\). For distinct
\(m\)-sets \(M,M'\),
\[
E_w(M)=E_w(M')
\quad\Longleftrightarrow\quad
\text{the degree-\(\le w\) characteristic polynomials of \(M\) and \(M'\) agree}
\]
(Newton–Girard). Partition pairs by intersection size \(t=|M\cap M'|\) and by
whether the signed disagreement \(M\Delta M'\) is a **condensate** configuration
(vanishing sum of roots of unity / antipodal — enumerate via Sivek–Lam–Leung) or
**gas**. Bound
\[
\#\{\text{gas pairs with }E_w(M)=E_w(M')\}
\;\le\;
\mathrm{poly}(n)\cdot\binom{n}{m}^2 q^{-2w}
\]
by counting: choose \(t\), choose the common part, then bound extensions whose
elementary-symmetric vectors match by the number of roots of a nonzero univariate
of degree \(\le w\) on \(\mu_n\) (at most \(w\) per equation, product over \(w\)
coordinates gives \(\mathrm{poly}(n)\) when \(w=\mathrm{poly}(\log n)\) or after
grouping) — **or**, more carefully, by double counting interpolating polynomials of
degree \(<m\) that realize both agreement patterns. Never write
\(1_{E_w(M)=z}=q^{-w}\sum_{\chi} \chi(E_w(M)-z)\).

**Why this dodges √q.** The only field operations are polynomial identity /
root-counting of degree-\(O(w)\) polynomials on a set of size \(n\), giving factors
\(n^{O(1)}\) or \(w^{O(1)}\), not \(q^{1/2}\). Character sums are the step that
imports Weil; omit that step.

**Belief.** The gas bound is **likely provable** by this Q4 route in the open
interior (consistent with sweep #5: boundary is the only proven bad point). Q1
slice rank is √q-free but aimed at the wrong extremal quantity; Q2 circle method
defaults to √q; Q3 regularity is the right *dichotomy language* but needs a new
inverse theorem — use it only if the collision taxonomy develops an uncontrollable
mid-range \(t\).

**Proxigap sync.** This is the **method** for the list-face gas term
(`core_object.md`, sweep #5 L1). MCA middle band remains independent, but the same
structure-plus-remainder pattern may later bound line-decoding residuals once the
list gas is under control.

**Energy / equidistribution follow-up (converged kernel).** Higher-order \(E_k\) and
joint power-sum moments on \(\mu_s\):
[`lit_sweep7_energy_powersum_kernel.md`](lit_sweep7_energy_powersum_kernel.md).
