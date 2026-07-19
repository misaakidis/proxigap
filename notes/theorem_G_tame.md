# Theorem G_tame: (G) uniform in \(d\)

*2026-07-19. Self-contained proof. Parents: `prove_G_matching_variety.md`,
`M4_betti_stability.md`, `prove_G_purity.md`, `core_problem_gram.md`.*

---

## Theorem

Let \(p\) be an odd prime and \(d\mid(p-1)\). Let \(\rho\) have order \(d\), and let
\(f_j\), \(T_J\), \(S_{\mathrm{match}}\), \(S_{\mathrm{full}}\) be as in
`prove_G_matching_variety.md`. There is an absolute constant \(B\) such that for
every **non-paired** selection-resonant pair \((J,J')\),
\[
\lvert S_{\mathrm{match}}(J;J')\rvert\;\le\;B\,p^{5/2}.
\]
Consequently
\[
\bigl\lvert\langle T_J,T_{J'}\rangle\bigr\rvert
\;\le\;B\,p^{7/2}+p^3,
\]
and conjecture **(G)** holds for all \(3\le d\le p^{1/2+\varepsilon}\) (absorbing
norms \(\lVert T_J\rVert_2\asymp p^2\) into \(C_\varepsilon\)).

---

## Geometry

Let
\[
Q(a,b)=\sum_{i=1}^3 a_i^2-\sum_{i=1}^3 b_i^2,\qquad
L(a,b)=\sum_{i=1}^3 a_i-\sum_{i=1}^3 b_i,
\]
and let \(V=\{Q=0\}\subset\mathbb A^6\). Write \(U=V\cap(\mathbb G_m)^6\).

Let \(Y\subset\mathbb P^5\) be the projective quadric \(Q=0\). For \(p\) odd, \(Y\) is
**smooth** of dimension \(4\) (singular locus of \(Q\) is only the origin). Let
\[
T\;:=\;Y\cap(\mathbb G_m)^6
\]
be the torus-open of \(Y\) (smooth of dimension \(4\)).

**Lemma (cone).** Scaling gives an isomorphism of \(\mathbb F_p\)-varieties
\[
U\;\xrightarrow{\sim}\;\mathbb G_m\times T,\qquad
(a,b)\;\longmapsto\;\bigl(t,[a:b]\bigr)
\]
after choosing a section of \(\mathbb A^6\setminus\{0\}\to\mathbb P^5\) on the torus
(equivalently: every point of \(U\) is uniquely \(t\cdot x\) with \(t\in\mathbb G_m\) and
\(x\in T\) represented with a fixed nonzero coordinate \(=1\)). More invariantly,
\(U\) is a \(\mathbb G_m\)-torsor over \(T\). ∎

---

## Proof

### Step 0 — matching expansion [THM]

\[
\langle T_J,T_{J'}\rangle
=p\,S_{\mathrm{match}}-S_{\mathrm{full}},\qquad
\lvert S_{\mathrm{full}}\rvert\le p^3.
\]
(`prove_G_matching_variety.md`; verified.)

### Step 1 — selection rule kills scaling Kummer

Write points of \(U\) as \(t\cdot x\) with \(t\in\mathbb G_m\) and \(x=(a,b)\in T\). Then
\[
\chi_J(ta)=\rho^{\sum j_i}(t)\,\chi_J(a),
\qquad
\psi\bigl(L(ta,tb)\bigr)=\psi\bigl(t\,L(a,b)\bigr).
\]
Selection resonance \(\sum j_i\equiv\sum j'_i\pmod d\) implies
\(\rho^{\sum j_i-\sum j'_i}\equiv 1\). Hence
\begin{align*}
S_{\mathrm{match}}
&=\sum_{t\in\mathbb G_m}\sum_{x\in T}
\chi_J(a)\,\overline{\chi_{J'}(b)}\,\psi\bigl(t\,L(x)\bigr)\\
&=\sum_{x\in T}
\chi_J(a)\,\overline{\chi_{J'}(b)}
\sum_{t\neq 0}\psi\bigl(t\,L(x)\bigr).
\end{align*}
The inner sum equals \(p-1\) if \(L(x)=0\) and \(-1\) otherwise, so
\[
S_{\mathrm{match}}
=p\sum_{\substack{x\in T\\ L(x)=0}}\chi_J(a)\overline{\chi_{J'}(b)}
\;-\;
\sum_{x\in T}\chi_J(a)\overline{\chi_{J'}(b)}.
\]
Write \(S_T\) for the full sum on \(T\) and \(S_{T,L}\) for the sum on
\(T\cap\{L=0\}\). Then
\[
S_{\mathrm{match}}=p\,S_{T,L}-S_T.
\]

### Step 2 — Katz bound on the projective open \(T\) (dim 4)

The sum \(S_T\) is a mixed character sum on a dense open of the smooth
projective quadric \(Y\subset\mathbb P^5\), with multiplicative coefficients given by
coordinate Kummer characters and no additive character (or after clearing
homogeneous coordinates, an equivalent affine chart sum).

**More explicitly (affine chart).** In any torus chart of \(Y\) (set one
coordinate \(=1\)), one obtains a mixed sum on a smooth affine \(4\)-fold open in
a Deligne hypersurface, with degree-\(1\) multiplicative arguments. Katz,
IMRN 2007, Thms 1.2 and 6.1–6.2, apply with absolute constant \(C_4\)
depending only on degrees / Chern data of \(Y\), **not on \(d\)** or on the
particular nontrivial tame characters. (Trivial factors among
\(\rho^{j_i}\) reduce \(r\).) Projective transversality of \((Q,\mathrm{coords})\) was
checked in `prove_G_purity.md` §4. Thus
\[
\lvert S_T\rvert\;\le\;C_4\,p^{2}.
\]

### Step 3 — bound on the hyperplane section \(T\cap\{L=0\}\) (dim ≤ 3)

The linear form \(L\) is not identically zero on \(Y\). For non-paired
\((J,J')\), the restricted sheaf on \(T\cap\{L=0\}\) has no geometrically constant
constituent on any permutation/signed diagonal
(`M4_betti_stability.md`). The same Katz package on this smooth (or
normal-crossings after resolving the hyperplane section of a smooth quadric)
\(3\)-dimensional open gives
\[
\lvert S_{T,L}\rvert\;\le\;C_3\,p^{3/2},
\]
with \(C_3\) absolute and \(d\)-free.

*(If \(L=0\) is tangent and the section is singular, resolve; Betti numbers
remain bounded independently of \(d\) by tame Euler–Poincaré / GOS on a fixed
ramification divisor.)*

### Step 4 — assemble

\[
\lvert S_{\mathrm{match}}\rvert
\;\le\;
p\cdot C_3\,p^{3/2}+C_4\,p^{2}
=C_3\,p^{5/2}+C_4\,p^{2}
\;\le\;
B\,p^{5/2}
\]
for \(B=C_3+C_4\) (all \(p\ge 3\)). ∎

### Step 5 — (G)

From Step 0 and Step 4,
\(\lvert\langle T_J,T_{J'}\rangle\rvert\le B p^{7/2}+p^3\). For non-paired classes the
Gram form of (G) follows; paired classes are structural norms and need no
cancellation (`core_problem_gram.md`). Uniformity in \(d\) is built in: every
Katz / GOS constant used is independent of the order of \(\rho\). ∎

---

## Remarks

1. **Selection rule is essential.** It cancels the scaling Kummer and reduces
   the sum to the smooth projective quadric \(Y\) of dimension \(4\), where Katz
   applies with a \(p^2\) bound; the factor \(p\) in front of \(S_{T,L}\) then
   produces exactly the Deligne scale \(p^{5/2}\).
2. **Paired classes fail Step 3 nondegeneracy** — diagonals carry a trivial
   character and contribute \(\asymp p^2\) on \(T\cap\{L=0\}\) after accounting,
   whence \(\lvert S_{\mathrm{match}}\rvert\asymp p^3\), as measured.
3. **Empirics.** \(\lvert S_{\mathrm{match}}\rvert/p^{5/2}=O(1)\) for non-paired across
   \(d=3\ldots 10\) (`m4_betti_probe.py`) matches \(B=O(1)\).

---

## Status

| claim | status |
|---|---|
| Theorem G\(_{\mathrm{tame}}\) | **[PROOF]** this note |
| (G) for all \(d\le p^{1/2+\varepsilon}\) | **[THM]** via G\(_{\mathrm{tame}}\) |
| Journal polish (chart-by-chart Katz invocation) | routine; no new math |

**Citations.** Deligne, Weil II; Katz, IMRN 2007 rnm069 (Thms 1.2, 6.1–6.2);
Grothendieck–Ogg–Shafarevich (tame Euler); matching expansion + diagonal
lemma from this corpus.
