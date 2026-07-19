# Core problem: the Gram matrix of twist tensors

*2026-07-19. One statement. Everything else is reduction or specialization.
No outreach, no congruence zoo, no digit-sum door. Primers:
`primer_monodromy_mellin_V.md`; reductions: `jacobi_kernel_w2.md`,
`moment_assembly_w2.md`.*

---

## The object

Fix an odd prime \(p\) and \(d\mid(p-1)\). Let \(\rho\) have order \(d\), and write
\[
f_j(t)\;=\;\sum_{a\in\mathbb F_p^\times}\rho^j(a)\,\psi(a+t a^2),\qquad
t\in\mathbb F_p^\times,\quad j\in\mathbb Z/d\mathbb Z.
\]
For a triple \(J=(j_1,j_2,j_3)\in(\mathbb Z/d\mathbb Z)^3\) set
\[
T_J\;:=\;f_{j_1}\,f_{j_2}\,f_{j_3}
\]
(pointwise product on \(\mathbb F_p^\times\)). Index triples up to permutation by
multisets; write \(J\sim J'\) when they define the same multiset. The only
linear constraint that matters is the **selection rule**
\[
\sum j_i\;\equiv\;\sum j'_i\pmod d
\]
(otherwise \(\langle T_J,T_{J'}\rangle=0\) exactly, by the torus action).

## The statement (seed form of (V) at \(w=2\), \(k=3\))

View \(\{T_J\}\) as vectors in \(\mathbb C^{\mathbb F_p^\times}\). Their
**Gram matrix** on each selection-rule block is **diagonally dominant at
square-root scale**:

> **Theorem (G).** There is an absolute \(C_\varepsilon\) such that for every
> odd prime \(p\), every \(d\mid(p-1)\) with \(3\le d\le p^{1/2+\varepsilon}\),
> and every selection-resonant pair,
> \[
> \bigl|\langle T_J,T_{J'}\rangle\bigr|
> \;\le\;
> C_\varepsilon\,
> p^{\varepsilon}\,
> \frac{\lVert T_J\rVert_2\,\lVert T_{J'}\rVert_2}{(p-1)^{1/2}}
> \qquad\text{whenever }J\not\sim J',
> \]
> while for \(J'\sim J\) one has the structural norm
> \(\langle T_J,T_J\rangle=\lVert T_J\rVert_2^2\).

**Proof:** [`theorem_G_tame.md`](theorem_G_tame.md) — selection rule reduces
\(S_{\mathrm{match}}\) to Katz sums on the smooth projective quadric
(\(\lvert S_{\mathrm{match}}\rvert\le B p^{5/2}\), \(B\) independent of \(d\)).

Equivalently, in Mellin space (\(C3_J=\mathrm{Mellin}(T_J)\), cyclic convolution
of the Gauss-pair spectra \(M_j=g(\rho^j\chi^2)g(\overline\chi)\)):
\[
\bigl|\langle C3_J,C3_{J'}\rangle\bigr|
\;\ll_\varepsilon\;
p^{\varepsilon}\,
\frac{\lVert C3_J\rVert_2\,\lVert C3_{J'}\rVert_2}{(p-1)^{1/2}}
\qquad(J\not\sim J').
\]
(The two forms are Plancherel-equivalent; constants are pinned in
`moment_assembly_w2.md`.)

**One-line content:** the twist tensors \(\{T_J\}\) are a
**nearly orthonormal system** — off-diagonal Gram entries sit a full
\(\sqrt{p-1}\) below Cauchy–Schwarz — **uniformly in the twist order \(d\)**
up to the prize regime \(d\sim\sqrt p\).

## Why this is the core

| layer | status relative to (G) |
|---|---|
| \(k\le w\) moments of \(P\) | elementary / Lean — not (G) |
| dense collapse \(\xi\mapsto t=\xi_2/\xi_1^2\) | proved |
| Mellin \(f_j\;\mapsto\;M_j=g\cdot g\) | proved |
| \(F_3^{\mathrm{dense}}=\langle C3_J,C3_{J'}\rangle/\mathrm{const}\) | proved |
| **(G)** | **[THM]** `theorem_G_tame.md` |
| \(k=3\) seed at \(d\le p^{1/4-\varepsilon}\) | **[THM]** B2_weak `prove_A3_pert.md` |
| \(k=3\) seed at \(d\sim\sqrt p\) | **[OPEN]** B2_assemble |
| \(k>3\) from \(k=3\) | **[OPEN]** A3 |
| \(w>2\), \(w=\Theta(s)\) | **[OPEN]** A4 / prize |

So (V) at the first cohomological stratum is classwise (G) [proved], plus
**coherent assembly** of the Gram at prize \(d\) [open]. Next:
`prove_A3_pert.md`, then A3 / B4.

**Boneh / prize meaning.** (G) is the analytic seed on the **Vinogradov route**
to the proximity prize (MCA / list size above Johnson for smooth RS). Chain:
[`boneh_to_gram.md`](boneh_to_gram.md). Matching-variety proof:
[`theorem_G_tame.md`](theorem_G_tame.md).

## Geometric reading (optional, same statement)

Let \(\mathcal F_j\) be the sheaf on \(\mathbb G_m\) with trace \(f_j\), and
\(\mathcal G_J=\mathcal F_{j_1}\otimes\mathcal F_{j_2}\otimes\mathcal F_{j_3}\).
Then (G) is the statement that Mellin transforms of non-isomorphic
(permutation) tensors are near-orthogonal, uniformly in \(d\). Proved via
matching variety + Katz (`theorem_G_tame.md`); Tannakian language is
equivalent packaging (`tannakian_assembly_identify.md`).

## What deliberately stays out of the statement

- Congruence cases \(p\bmod 8\), \(d=4\) rank splits — corollaries of (G), or
  tests, not the definition.
- Single-\(L\)-function Newton polygons (BFZ) — wrong object.
- Joint Larsen for the \(\xi\)-plane family \(\{T_j(\xi)\}\) — equivalent door
  to the same cancellation; not needed to *state* (G).
- Expert outreach — orthogonal to formalization.

## Formal shape (for Lean / paper)

```text
Def.  f_j, T_J, selection block, Gram matrix G_{J,J'} := ⟨T_J, T_{J'}⟩
Thm.  (G)_ε :  |G_{J,J'}| ≤ C_ε p^ε ‖T_J‖₂ ‖T_{J'}‖₂ / √(p−1)
               for J ≁ J', all d | (p−1), 3 ≤ d ≤ p^{1/2+ε}
               [proof: theorem_G_tame.md]
Open.  B2_assemble (prize R_3) ⇒ A3 ⇒ Vinogradov (B4)
             ⇒ |Λ| / N_t input (B5) ⇒ MCA (B0–B1)
             [B2_weak already: d ≤ p^{1/4−ε}]
```

Prize-face wiring: [`boneh_to_gram.md`](boneh_to_gram.md).
Assembly gap: [`prove_A3_pert.md`](prove_A3_pert.md).
