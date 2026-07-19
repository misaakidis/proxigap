# A3 / B2 assembly: from (G) to \(R_k\)

*2026-07-19. After G_tame (`theorem_G_tame.md`). Honesty pass on B2, then
A3-pert reduction. Parents: `target_A3_propagation.md`, `moment_assembly_w2.md`,
`jacobi_kernel_w2.md`, `monodromy_w2_execution.md`.*

---

## 0. Setup

\[
P=\frac1d\sum_{j=0}^{d-1}T_j,\qquad
R_k=\frac1{p^2}\sum_{\xi}\lvert P(\xi)\rvert^{2k},\qquad
d=\frac{p-1}{s}.
\]
Expanding the \(k=3\) moment,
\[
R_3
=\frac1{d^6}\sum_{J,J'\,:\,\lvert J\rvert=\lvert J'\rvert=3}
F_3(J;J'),
\qquad
F_3(J;J')
=\frac1{p^2}\sum_{\xi}
\prod_{i=1}^3 T_{j_i}(\xi)\,
\prod_{i=1}^3\overline{T_{j'_i}(\xi)}.
\]
Selection rule: \(F_3=0\) unless \(\sum j_i\equiv\sum j'_i\pmod d\).
Dense part (`jacobi_kernel_w2.md`):
\[
F_3^{\mathrm{dense}}(J;J')
=\frac{p-1}{p^2}\,\langle T_J,T_{J'}\rangle
\]
with \(T_J=\prod_i f_{j_i}\) on \(\mathbb F_p^\times\). Sparse axes (fold / linear /
origin) are closed-form and \(O(s^3)\)-priced at \(s\sim\sqrt p\).

By G_tame, for every **non-paired** selection-resonant pair,
\[
\bigl\lvert\langle T_J,T_{J'}\rangle\bigr\rvert
\le B\,p^{7/2}+p^3
\qquad\Rightarrow\qquad
\bigl\lvert F_3^{\mathrm{dense}}(J;J')\bigr\rvert
\le C\,p^{5/2}.
\]
Paired classes are structural norms (\(\lvert F_3^{\mathrm{dense}}\rvert\asymp p^3\))
and assemble into the diagonal \(D_3\sim 6\,s^3\).

---

## 1. Triangle inequality is not enough at \(d\sim\sqrt p\)

Let \(\mathcal N\) be the set of non-paired selection-resonant ordered pairs
(\(\lvert\mathcal N\rvert\le d^5\)). Triangle inequality + G_tame give
\[
\biggl\lvert\frac1{d^6}\sum_{(J,J')\in\mathcal N}F_3^{\mathrm{dense}}(J;J')\biggr\rvert
\;\le\;
\frac{C\,p^{5/2}}{d}.
\]
Compare to the diagonal scale \(s^3\asymp p^3/d^3\):
\[
\frac{\text{triangle error}}{s^3}
\;\ll\;
\frac{d^2}{\sqrt p}.
\]
| regime | \(d\) | triangle relative error |
|---|---|---|
| **weak** | \(d\le p^{1/4-\varepsilon}\) | \(o(1)\) — **closes B2** |
| prize | \(d\sim\sqrt p\) | \(O(\sqrt p)\) — **useless** |

So G_tame alone does **not** give \(R_3=(1+o(1))(D_3+N_3)\) in the prize
window by summing absolute values. The earlier “[THM] B2 = assembly+(G)” label
was a schema, not a triangle proof. Empirics still see non-paired mass only
\(2\)–\(5\%\) of \(R_3\) (`monodromy_w2_execution.md`) and \(\eta(p)\to 0\)
(`b4_moment_ratio.py`) — so the coherent sum cancels far past the triangle
bound. That cancellation is the remaining seed obligation.

---

## 2. Theorem B2\(_{\mathrm{weak}}\) [THM]

> **Theorem.** There is an absolute \(C_\varepsilon\) such that for every odd
> prime \(p\), every \(d\mid(p-1)\) with \(3\le d\le p^{1/4-\varepsilon}\), and
> \(s=(p-1)/d\),
> \[
> R_3=(1+O_\varepsilon(p^{-\varepsilon/2}))\bigl(D_3+N_3\bigr)
> \]
> after the usual exact accounting of sparse axes (origin \(N_3=s^6/p^2\), fold,
> linear). Equivalently \(\eta(p)\to 0\) in this \(d\)-range.

*Proof.* G_tame bounds each non-paired dense \(F_3\). Triangle inequality as in
§1 gives relative error \(O(d^2/\sqrt p)=O(p^{-2\varepsilon})\). Paired dense
classes sum to \(D_3\) up to the exact combinatorial diagonal (assembly identity
+ selection; \(k\le 2\) is elementary and pins the constant shape). Sparse axes
are \(O(s^3)\) with explicit main terms absorbed in \(D_3+N_3\). ∎

This is the first unconditional range where (G) \(\Rightarrow\) seed (V) at
\(k=3\). It is short of the prize \(d\sim\sqrt p\), but it is a real theorem.

---

## 3. Gap B2\(_{\mathrm{assemble}}\) (prize seed)

> **Target.** Prove
> \[
> \biggl\lvert\sum_{(J,J')\in\mathcal N}F_3(J;J')\biggr\rvert
> \;\ll\;
> d^{3+\delta}\,p^{5/2}
> \]
> for some \(\delta>0\) (ideally \(\delta=1/2\), random-phase), uniformly for
> \(d\le p^{1/2+\varepsilon}\).

Then \(d^{-6}\) times this is \(o(s^3)\) throughout the prize window, and
\[
R_3=(1+o(1))\bigl(D_3+N_3\bigr)
\qquad(d\sim\sqrt p)
\]
— full B2 / seed (V) at \(k=3\).

**Equivalent forms.**

1. **Random-phase / \(\ell^2\) assembly.** Phases of non-paired \(F_3\) are
   equidistributed enough that the coherent sum is \(\sqrt{\lvert\mathcal N\rvert}\)
   times the typical size (MA4 phase scatter is evidence).
2. **Operator norm.** Off-diagonal Gram \(E\) of \(\{C3_J\}\) on each selection
   block satisfies \(\lVert E\rVert_{\mathrm{op}}\ll p^{5/2+\varepsilon}\)
   (not the trivial \(\lvert\mathcal N\rvert\cdot\max\)).
3. **A3-mono seed.** Joint Larsen for \(\{T_j\}\) implies both B2_assemble and
   all higher \(R_k\) at once (`monodromy_w2_problem.md`).

---

## 4. A3-pert (lift seed \(\to\) all \(k\))

Assume B2_assemble (or B2_weak in its range), so
\[
\eta(p)=\frac{\lvert R_3-(D_3+N_3)\rvert}{D_3+N_3}\to 0.
\]

> **Target (A3-pert).** There is a function \(C(k)\) (e.g. \(k^{O(k)}\) or
> \(e^{O(k)}\)) such that
> \[
> R_k\le C(k)\,(D_k+N_k)
> \qquad\text{for all }k\le(\log p)^{O(1)},
> \]
> whenever \(\eta(p)\) is smaller than an absolute threshold \(\eta_0\).

**Mechanism (tilted Halász / moment comparison).** The empirical measure of
\(\xi\mapsto\lvert P(\xi)\rvert^2/s\) has third moment controlled by \(R_3\). A
tilted large-deviation assembler (`lens_ag_combinatorial.md` §4.2; plan P11)
converts poly-bounded low moments into poly-bounded high moments without exact
Gaussianity — provided the relative seed error \(\eta\) is small. Empirics:
\(\eta:0.19\to 0.04\) as \(p:73\to 577\) at \(s\sim\sqrt p\)
(`experiments/b4_moment_ratio.py`); ratios \(R_k/(D_k+N_k)\in[0.4,1.0]\) for
\(k\le 6\) with no growth in \(k\) at larger \(p\).

**Blocker for writing the theorem today:** a published / self-contained
comparison lemma that takes \(\eta\le\eta_0\) plus elementary \(R_1,R_2\) and
returns \(R_k\le C(k)(D_k+N_k)\) for the **subgroup** exponential sum \(P\)
(not \(\pm 1\) cube Halász). The combinatorial skeleton is standard; the
write-up must track the moment-curve matching variety for \(w=2\).

---

## 5. Status board

| claim | status |
|---|---|
| G_tame \(\Rightarrow\) each non-paired \(\lvert F_3\rvert\ll p^{5/2}\) | **[THM]** |
| B2\(_{\mathrm{weak}}\) (\(d\le p^{1/4-\varepsilon}\)) | **[THM]** this note |
| B2\(_{\mathrm{assemble}}\) (coherent sum at \(d\sim\sqrt p\)) | **[OPEN]** — `prove_B2_assemble.md` |
| B2_MM (\(R_3\ll s^{4-1/9}\)) | **[THM]** Mansfield–Mudgal — poly slack |
| A3-pert (seed \(\to\) all \(k\)) | **[OPEN]** — needs comparison lemma + B2_assemble |
| A3-mono (joint Larsen) | **[OPEN]** — closes B2_assemble and A3 together |
| Empiric \(\eta\to 0\), \(R_k/(D_k+N_k)=O(1)\) | **[MEASURED]** |

**Proceeding.** B2_assemble = seed Vinogradov on \(\mu_s\) (Door A from G_tame
refuted). Live: upgrade Mudgal, A3-mono, or poly-slack A3-pert.

**Not to do.** More fixed-\(d\) Gram classes; claim full B2 from G_tame by
triangle inequality.
