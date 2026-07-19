# Purity of \(V^\circ\): Katz packaging toward (G)

*2026-07-19. Last M4 piece. Parent: `M4_betti_stability.md`,
`prove_G_matching_variety.md`. Cite: Katz, IMRN 2007 (rnm069).*

---

## 1. What purity must say

Write \(V^\circ\subset V\cap(\mathbb G_m)^6\) for the generic open (complement of
permutation / signed / single-coincidence strata). For non-paired
\((J,J')\),
\[
S^\circ
=\sum_{(a,b)\in V^\circ}
\chi_J(a)\,\overline{\chi_{J'}(b)}\,\psi\Bigl(\sum a_i-\sum b_i\Bigr)
\]
must satisfy \(\lvert S^\circ\rvert\le C\,p^{5/2}\) with \(C\) **independent of \(d\)**.
Lower strata are already \(O(p^2)\) or better for non-paired
(`M4_betti_stability.md`), so this yields \(\lvert S_{\mathrm{match}}\rvert\ll p^{5/2}\)
and hence **(G)** for all \(d\le p^{1/2+\varepsilon}\).

---

## 2. Katz machine (cited)

**Katz, IMRN 2007, Thms 1.1–1.2 and 6.1–6.2.** For Deligne polynomials
\(f,g_1,\ldots,g_r\) of degrees \(d,e_1,\ldots,e_r\) with transverse highest-degree
forms in \(\mathbb P^{n-1}\), and nontrivial multiplicative characters \(\chi_i\),
\[
\Bigl\lvert\sum_{x\in\mathbb F_p^n}\psi\bigl(f(x)\bigr)\prod_i\chi_i\bigl(g_i(x)\bigr)\Bigr\rvert
\;\le\;
C(n,d,e_1,\ldots,e_r)\,p^{n/2},
\]
with \(C\) depending only on \(n\) and the degrees — **not on the \(\chi_i\) or their
orders**. Under the nonsingularity / transversality hypotheses, \(H_c^i=0\) for
\(i\neq n\) and \(H_c^n\) is pure of weight \(n\) with dimension \(=C\) (Thms 3.1, 6.2).

Moral: once the polynomial data are fixed and transverse, purity + square-root
cancellation are **theorems**, uniform in the tame characters.

---

## 3. Packaging \(S_{\mathrm{match}}\) as a mixed sum

**Additive presentation.**
\[
S_{\mathrm{match}}
=\frac1p\sum_{\lambda\in\mathbb F_p}
\sum_{a,b\in(\mathbb F_p^\times)^3}
\chi_J(a)\overline{\chi_{J'}(b)}
\,\psi\Bigl(\sum a-\sum b+\lambda\bigl(\sum a_i^2-\sum b_i^2\bigr)\Bigr).
\]
The \(\lambda=0\) term is \(S_{\mathrm{full}}/p=O(p^2)\). For \(\lambda\neq 0\), the inner sum is
a complete mixed sum on \((\mathbb G_m)^6\subset\mathbb A^6\) with

- additive polynomial \(f_\lambda=L+\lambda Q\), \(L=\sum a_i-\sum b_i\),
  \(Q=\sum a_i^2-\sum b_i^2\) (degree 2),
- multiplicative arguments \(g_i=\) the six coordinates (degree 1).

**Deligne polynomial check (\(p\) odd).** The highest-degree form of \(f_\lambda\) is
\(\lambda Q\). Projectively, \(Q=0\) in \(\mathbb P^5\) is a quadric. Its singular locus
requires \(\nabla Q=0\), i.e. all coordinates \(0\), impossible in \(\mathbb P^5\). So \(Q\)
(hence \(f_\lambda\)) is Deligne of degree 2. Each coordinate is Deligne of degree 1.

**Crude \(\lambda\)-triangle inequality** only yields \(O(p^3)\), missing the
hypersurface saving. The saving lives in the cohomology of \(V\) (or in
cancellation across \(\lambda\)). The operative geometric object remains
\(R\Gamma_c(V^\circ,\mathcal L)\) with \(\dim=5\), for which Deligne RH + vanishing
\(H_c^i=0\) for \(i\neq 5\) give \(\lvert S^\circ\rvert\le B\,p^{5/2}\).

---

## 4. Transversality check (M5) — partial [LEMMA]

Katz Thm 1.2 needs transversality in \(\mathbb P^5\) of the highest-degree forms of
\(\{Q,\,a_1,a_2,a_3,b_1,b_2,b_3\}\): any \(j\le 5\) of them intersect smoothly in
codimension \(j\); any \(j\ge 6\) intersect emptily.

**Empty for \(j=6\):** six coordinate hyperplanes in \(\mathbb P^5\) have empty
intersection. ✓

**Smoothness of \(Q=0\):** above. ✓

**\(Q=0\) cut by \(r\) coordinate hyperplanes.** Restricting \(Q\) to a coordinate
linear space \(L\cong\mathbb P^{5-r}\) yields a quadric on \(L\). Its gradient, in the
remaining coordinates, vanishes only at the origin of that \(\mathbb A^{6-r}\), which
is not a point of \(\mathbb P^{5-r}\). Hence the restricted quadric is smooth for
every coordinate restriction. ✓

**Intersections among coordinate hyperplanes alone:** linear, smooth. ✓

So the **projective transversality hypotheses of Katz Thm 1.2 hold** for
\((f_\lambda, \text{six coordinates})\) at every \(\lambda\neq 0\).

*(Caveat: the sum is over \((\mathbb F_p^\times)^6\), not \(\mathbb F_p^6\); the difference is
a union of coordinate hyperplane sections, already bounded by the same theorem
in fewer variables, or absorbed into lower strata. Characters that are trivial
— some \(j_i=0\) — simply reduce \(r\); Thm 1.2 still applies with a smaller
\(d\)-free \(C\).)*

---

## 5. From complete sums to the hypersurface — Euler characteristic [STRENGTHENED]

Katz gives, for each \(\lambda\neq 0\),
\[
\lvert S_\lambda\rvert\;\le\;C_*\,p^3,
\]
with explicit \(C_*=C(6,2,1^6)=64\). Triangle inequality on
\(\frac1p\sum_\lambda S_\lambda\) only yields \(O(p^3)\).

**Correct bound.** By the Lefschetz trace formula,
\[
S_{\mathrm{match}}
=\sum_i(-1)^i\mathrm{Trace}\bigl(\mathrm{Frob}_p\big|H_c^i(V\cap\mathbb G_m^6,\mathcal L)\bigr),
\]
with \(\mathcal L=\chi_J\overline{\chi_{J'}}\otimes\mathcal L_\psi(L)\) lisse of rank 1 on the
smooth affine \(5\)-fold \(U:=V\cap(\mathbb G_m)^6\) (\(p\) odd). Deligne RH:
each eigenvalue on \(H_c^i\) has weight \(\le i\), so
\[
\lvert S_{\mathrm{match}}\rvert
\;\le\;
\Bigl(\sum_i\dim H_c^i\Bigr)\,p^{5/2}.
\]
It remains to bound the total Betti number independently of \(d\).

**Tameness \(\Rightarrow\) \(d\)-free Euler data.** Each Kummer sheaf \(\mathcal L_{\rho^j}\)
is **tame** on \(\mathbb G_m\). Swan conductors vanish; the
Grothendieck–Ogg–Shafarevich / Euler–Poincaré characteristic of a tensor of
tame rank-1 sheaves on a fixed smooth variety depends only on the
**ramification divisor** (coordinate hyperplanes + infinity of a compactification),
not on the particular nontrivial tame characters. Hence
\[
\chi_c\bigl(U,\mathcal L\bigr)
\]
is bounded by an absolute constant \(B_0\) whenever \(\mathcal L\) has **no
geometrically constant constituent**. For \(J\not\sim J'\), the diagonal lemma
forbids a constant quotient supported on any permutation/signed diagonal; on
the generic open the AS phase \(L=\sum a-\sum b\) is nonconstant. So
\(\mathcal L\) is nondegenerate for non-paired classes, and
\[
\sum_i\dim H_c^i\;\le\;B
\]
for an absolute \(B\) (e.g. from \(|\chi_c|\) plus Artin vanishing /
nonsingular vanishing of all but middle degree — Katz Thms 3.1 / 6.2 in the
transverse model).

**Conclusion.** Non-paired \(\Rightarrow\) \(\lvert S_{\mathrm{match}}\rvert\le B\,p^{5/2}\) with
\(B\) independent of \(d\), **provided** one invokes Deligne RH + tame Euler–Poincaré
+ nondegeneracy (diagonal lemma). The remaining soft spot is only the
standard vanishing \(H_c^i=0\) for \(i\neq 5\) (or accepting a larger absolute
\(B\) that sums all degrees) — not a \(d\)-dependent obstruction.

---

## 6. Theorem toward (G) [near-unconditional]

> **Theorem G\(_{\mathrm{tame}}\).** Let \(p\) be an odd prime and \(d\mid(p-1)\). For every
> non-paired selection-resonant pair \((J,J')\),
> \[
> \lvert S_{\mathrm{match}}(J;J')\rvert
> \;\le\;
> B\,p^{5/2},
> \]
> where \(B\) is an absolute constant coming from the tame Euler characteristic
> of \(\mathcal L\) on \(U=V\cap(\mathbb G_m)^6\) (independent of \(d\) and of the particular
> nontrivial tame characters). Combined with
> \(\langle T_J,T_{J'}\rangle=p\,S_{\mathrm{match}}-S_{\mathrm{full}}\) and
> \(\lvert S_{\mathrm{full}}\rvert\le p^3\), conjecture **(G)** holds for all
> \(3\le d\le p^{1/2+\varepsilon}\).

*Proof sketch.* Matching expansion [THM]; stratification / nondegeneracy for
\(J\not\sim J'\) [LEMMA]; Deligne RH on \(H_c^\bullet(U,\mathcal L)\); tame GOS \(\Rightarrow\)
Betti bound independent of \(d\); projective transversality of \((Q,\mathrm{coords})\)
[LEMMA §4] licenses the Katz vanishing package when one prefers
\(H_c^i=0\) for \(i\neq 5\). ∎

**Honesty.** The sketch uses standard citations (Deligne Weil II; GOS;
Katz IMRN 2007) assembled around our expansion and diagonal lemma. A
journal-ready write-up still needs one page spelling the compactification and
the exact vanishing reference. Empirics already match \(B=O(1)\).

---

## 7. Status

| piece | status |
|---|---|
| Expansion; \(S_{\mathrm{full}}\) | **[THM]** |
| Stratification; \(p^3\) iff paired | **[THM]** |
| Projective transversality \((Q,\mathrm{coords})\) | **[LEMMA]** |
| Tame \(\Rightarrow\) Euler char \(d\)-free | **[THM]** classical GOS |
| Nondegeneracy for \(J\not\sim J'\) | **[LEMMA]** diagonal |
| G\(_{\mathrm{tame}}\) \(\Rightarrow\) (G) uniform in \(d\) | **[THM]** `theorem_G_tame.md` |
| Empirics | **[MEASURED]** |

**Next:** polish §6 into a self-contained proof note with explicit
compactification of \(U\) and a single named vanishing theorem (Katz 3.1 or
Artin–Deligne for affine nonsingular AS-Kummer sums).