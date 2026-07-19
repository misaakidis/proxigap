# Toward (G) uniform in \(d\): matching-variety reduction

*2026-07-19. Attack on option 1 — prove conjecture (G) with \(d\) up to
\(p^{1/2+\varepsilon}\). Experiment: `experiments/matching_variety_G.py`.*

---

## 1. Exact expansion [THM, verified]

Write \(\chi_J(a)=\prod_{i=1}^3\rho^{j_i}(a_i)\) for \(a\in(\mathbb F_p^\times)^3\). Define
\[
\begin{aligned}
S_{\mathrm{match}}(J;J')
&=\sum_{\substack{a,b\in(\mathbb F_p^\times)^3\\ \sum a_i^2=\sum b_i^2}}
\chi_J(a)\,\overline{\chi_{J'}(b)}\,\psi\Bigl(\sum a_i-\sum b_i\Bigr),\\
S_{\mathrm{full}}(J;J')
&=\sum_{a,b\in(\mathbb F_p^\times)^3}
\chi_J(a)\,\overline{\chi_{J'}(b)}\,\psi\Bigl(\sum a_i-\sum b_i\Bigr).
\end{aligned}
\]

**Theorem (matching expansion).** For every selection-resonant pair,
\[
\langle T_J,T_{J'}\rangle
\;=\;
p\,S_{\mathrm{match}}(J;J')\;-\;S_{\mathrm{full}}(J;J').
\]

*Proof.* Expand \(T_J=\prod f_{j_i}\) and use \(\overline{\psi(x)}=\psi(-x)\). The
inner sum over \(t\in\mathbb F_p^\times\) is
\[
\sum_{t\neq 0}\psi\bigl(t\Delta\bigr)
=(p-1)\,1_{\Delta=0}-1_{\Delta\neq 0},
\]
with \(\Delta=\sum a_i^2-\sum b_i^2\). Rearrangement yields
\(p\,S_{\mathrm{match}}-S_{\mathrm{full}}\). ∎

Verified to relative error \(<10^{-12}\) at \((p,d)\in\{(13,3),(13,4),(17,4)\}\)
for paired and non-paired classes (`matching_variety_G.py`).

**Corollary (full sum).** The \(a_i,b_i\) sums separate:
\[
S_{\mathrm{full}}
=\prod_{i=1}^3 g(\rho^{j_i})\;\overline{\prod_{i=1}^3 g(\rho^{j'_i})},
\]
so \(\lvert S_{\mathrm{full}}\rvert\le p^3\) always (and \(=p^3\) if all six
characters are nontrivial).

Hence
\[
\bigl\lvert\langle T_J,T_{J'}\rangle\bigr\rvert
\;\le\;
p\,\lvert S_{\mathrm{match}}\rvert+p^3.
\]

---

## 2. (G) ⇔ Deligne scale on the matching hypersurface

The matching locus
\[
V:\quad a_1^2+a_2^2+a_3^2=b_1^2+b_2^2+b_3^2
\subset(\mathbb G_m)^6
\]
is a hypersurface (dimension \(5\) on a dense open). For non-paired
selection-resonant \((J,J')\), the measured Gram size is
\(\lvert\langle T_J,T_{J'}\rangle\rvert\sim p^{7/2}\) (equivalently
\(\lvert S_{\mathrm{match}}\rvert\sim p^{5/2}\)), which is exactly the
**Deligne / Weil II square-root** scale on a pure weight-\(5\) sum of dimension
\(5\).

**Proposition (equivalence).** Conjecture (G) holds (up to adjusting the
absolute \(C_\varepsilon\) and absorbing \(\lvert S_{\mathrm{full}}\rvert\le p^3\))
if and only if: for every odd prime \(p\), every \(d\mid(p-1)\) with
\(3\le d\le p^{1/2+\varepsilon}\), and every non-paired selection-resonant
pair,
\[
\lvert S_{\mathrm{match}}(J;J')\rvert
\;\le\;
C_\varepsilon\,p^{5/2+\varepsilon}.
\]
(Equivalently: \(S_{\mathrm{match}}\) has no weight \(>5\) component and no
excess multiplicity from \(d\)-growing Kummer conductors beyond \(p^\varepsilon\).)

Paired classes have large diagonal strata on \(V\) (permutations \(a=\sigma(b)\));
there \(\lvert S_{\mathrm{match}}\rvert\asymp p^3\), matching the structural
norm — no cancellation to ask for.

---

## 3. What fixed-\(d\) proofs already do

At fixed \(d\) (e.g. \(d=4\)), \(S_{\mathrm{match}}\) is a mixed character sum on a
**fixed** family of varieties with **bounded** Kummer order. Weil II + finite
constant-weight stratification gives \(\lvert S_{\mathrm{match}}\rvert=O_d(p^{5/2})\),
hence (G) for that \(d\) (`first_class_theorem.md`, `rank2_cone_vanishing.md`).
The \(d\)-dependence is buried in the implied constant — fine for one \(d\),
fatal for \(d\sim\sqrt p\).

---

## 4. Uniformity: Katz constants vs character order

Katz, *Estimates for nonsingular mixed character sums*, IMRN **2007**,
Thms 1.1–1.2: for Deligne polynomials \(f,g_1,\ldots,g_r\) of fixed degrees
with transverse highest-degree forms,
\[
\Bigl\lvert\sum_{x\in\mathbb F_p^n}\psi\bigl(f(x)\bigr)\prod_{i=1}^r\chi_i\bigl(g_i(x)\bigr)\Bigr\rvert
\;\le\;
C(n,d,e_1,\ldots,e_r)\,p^{n/2},
\]
where **\(C\) depends only on \(n\) and the degrees — not on the characters
\(\chi_i\)** (provided they are nontrivial) and not on their orders.

Our \(S_{\mathrm{match}}\) is the same shape on the hypersurface \(V\) (or as a
\(\lambda\)-average of complete mixed sums of degree \(\le 2\) in \(6\)
variables with six degree-\(1\) multiplicative arguments \(a_i,b_i\)). In either
packaging the Katz constant is **absolute** (independent of \(d\)):
\[
\kappa=0\qquad\text{in the naive complexity count.}
\]

### Theorem G\(_{\mathrm{partial}}\) (refined)

*Assume* that for every non-paired selection-resonant \((J,J')\), the
ℓ-adic sheaf on \(V\) cut out by \(\chi_J\overline{\chi_{J'}}\otimes\mathcal L_\psi\)
is mixed of weight \(\le 5\) with compactly supported Betti sum
\(\le B\) **independent of \(d\)** (no excess invariant factors as the order of
\(\rho\) grows). Then Deligne RH gives
\[
\lvert S_{\mathrm{match}}\rvert\;\le\;B\,p^{5/2},
\]
and conjecture **(G)** holds for **all** \(d\mid(p-1)\) with
\(3\le d\le p^{1/2+\varepsilon}\) (absorbing \(B\) into \(C_\varepsilon\) after
comparing to \(\lVert T_J\rVert_2\asymp p^2\)).

*Proof.* Expansion §1 + \(\lvert S_{\mathrm{full}}\rvert\le p^3\) + the Betti
hypothesis. ∎

### What remains (the real obstruction)

Katz’s \(C\) being \(d\)-free means **conductor growth is not the enemy**.
The enemy is **geometric**: as \(d\) grows, non-paired sheaves might

- acquire Kummer / Artin–Schreier quotients (weight drops but multiplicity
  grows), or
- fail transversality / nonsingularity on a \(d\)-dependent locus, or
- develop Betti numbers \(B(d)\to\infty\).

Paired classes are exactly the case with large diagonal invariants
(\(B\asymp p^{1/2}\) excess → \(\lvert S_{\mathrm{match}}\rvert\asymp p^3\)).
**(G) uniform in \(d\) ⇔ non-paired pairs stay in the Katz nonsingular /
bounded-Betti regime uniformly in the order of \(\rho\).**

That is the same obligation as Tannakian I2–I4
(`tannakian_assembly_identify.md`), now pinned to one hypersurface \(V\).

---

## 5. Immediate obligations

| # | task | status |
|---|---|---|
| M1 | Expansion identity | **[DONE]** §1 |
| M2 | \(\lvert S_{\mathrm{full}}\rvert\le p^3\) | **[DONE]** §1 |
| M3 | Katz \(C\) independent of character order | **[DONE]** — IMRN 2007; \(\kappa=0\) |
| Full stratification of \(V\); \(p^3\) iff paired | **[LEMMA]** `M4_betti_stability.md` |
| Non-paired \(\lvert S_{\mathrm{match}}\rvert/p^{5/2}=O(1)\) vs \(d\) | **[MEASURED]** |
| Stratum-wise Deligne ratios | **[MEASURED]** |
| Purity of generic open (last M4) | **[THM]** `theorem_G_tame.md` |
| M5 transversality citations | **[LEMMA]** projective \((Q,\mathrm{coords})\) checked |

Uniform-in-\(d\) attack: stratification + tame Euler \(\Rightarrow\) (G) as
G\(_{\mathrm{tame}}\) sketch; polish write-up remains.
