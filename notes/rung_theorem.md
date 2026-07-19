# The Rung Theorem (two-word descent identity)

*2026-07-18. Submission-grade statement and proof for the descent step of
`descent_certificate_roadmap.md` §2/§4.5. Status: [THEOREM] (elementary,
self-contained). Verified member-by-member: `verify_rung32.py` (even
words, 6/6), `verify_rung2w.py` (arbitrary words, 8/8 + subcritical),
`verify_rung_curve.py` (enumerator, digit-exact ×6; descent census
\(\Lambda_{12}(64,5)=1\)). Independently re-derived and re-run in
`lit_verify_dyadic_object.md` R1–R2; no prior art found (Q1).*

## Setting

Let \(p\) be an odd prime, \(n\) an even integer with \(n\mid p-1\), and
\(\mu_n\subset\mathbb F_p^\times\) the order-\(n\) subgroup. Squaring maps
\(\mu_n\) onto \(\mu_{n/2}\) two-to-one with fibers \(\{x,-x\}\),
\(x\neq-x\) (char \(\ne2\)). Fix \(m\ge1\) and let
\(P_{<d}\subset\mathbb F_p[X]\) denote polynomials of degree \(<d\).

For an arbitrary received word \(r:\mu_n\to\mathbb F_p\) define its
**pair split** \(r_e,r_o:\mu_{n/2}\to\mathbb F_p\) by
\[
r_e(y)=\tfrac{r(x)+r(-x)}2,\qquad
r_o(y)=\tfrac{r(x)-r(-x)}{2x}\qquad(y=x^2),
\]
for either square root \(x\) of \(y\); both are well defined (replacing
\(x\) by \(-x\) fixes both formulas), and \(r(x)=r_e(x^2)+x\,r_o(x^2)\)
identically. Note \(r_e,r_o\) are *words*, not necessarily polynomials.

For \(c\in P_{<m}\) write the **coefficient split**
\(c(x)=q_0(x^2)+x\,q_1(x^2)\) with
\(q_0\in P_{<m_0}\), \(q_1\in P_{<m_1}\),
\(m_0=\lfloor(m-1)/2\rfloor+1\), \(m_1=\lfloor(m-2)/2\rfloor+1\)
(collect even/odd-degree coefficients); \(c\mapsto(q_0,q_1)\) is a
bijection \(P_{<m}\to P_{<m_0}\times P_{<m_1}\).

Set \(A:=q_0-r_e\) and \(B:=q_1-r_o\) (functions on \(\mu_{n/2}\)), and
\[
\mathrm{agr}^{(2)}:=\#\{y\in\mu_{n/2}:A(y)=B(y)=0\},\qquad
S:=\#\{y\in\mu_{n/2}:A(y)^2=y\,B(y)^2,\ (A(y),B(y))\neq(0,0)\}.
\]

## Theorem (rung identity)

For every word \(r\), every \(c\in P_{<m}\), and every threshold \(a\):
\[
\mathrm{agr}_n(c,r)\;=\;2\,\mathrm{agr}^{(2)}\;+\;S,
\qquad\text{hence}\qquad
\Lambda_a(n,m;r)\;=\;\#\bigl\{(q_0,q_1):2\,\mathrm{agr}^{(2)}+S\ge a\bigr\}.
\]

*Proof.* Fix \(y\in\mu_{n/2}\) and a square root \(x\). Then
\(c(\pm x)-r(\pm x)=A(y)\pm x\,B(y)\). (i) Both vanish iff
\(A(y)=B(y)=0\) (add and subtract; \(2x\) is invertible): the fiber
contributes \(2\) agreements. (ii) Exactly one vanishes iff
\(A=\mp xB\) with \((A,B)\neq(0,0)\); squaring gives \(A^2=yB^2\).
Conversely, if \(A^2=yB^2\) with \((A,B)\neq(0,0)\), then \(B\neq0\)
(else \(A=0\)), so \(A/B\in\{x,-x\}\) selects exactly one sign for which
\(A\pm xB=0\) — both vanishing would force \(B=0\). The fiber
contributes \(1\). (iii) Otherwise it contributes \(0\). The three cases
are exclusive and exhaustive, and the count is independent of the choice
of \(x\). Summing over the \(n/2\) fibers proves the agreement identity;
the census statement follows from the bijectivity of
\(c\mapsto(q_0,q_1)\). \(\square\)

**Remarks.** (1) No hypothesis on \(r\), on the parity of \(a\), or on
\(m\). (2) Char \(2\) is excluded (the pair split needs \(2^{-1}\)).
(3) The descent target is the pair \((q_0,q_1)\) against the pair word
\((r_e,r_o)\): a **2-interleaved RS census at level \(n/2\)** with the
weighted threshold \(2\,\mathrm{agr}^{(2)}+S\ge a\).

## Corollary 1 (even-word rung; verified form)

If \(r(-x)=r(x)\) then \(r_o=0\), and:
- the **even sector** \(q_1=0\) has \(S=0\) and
  \(\mathrm{agr}_n=2\,\mathrm{agr}_{n/2}(q_0,r_e)\), giving the exact
  bijection
  \(\Lambda^{\mathrm{even}}_a(n,m;r)=\Lambda_{\lceil a/2\rceil}(n/2,m_0;r_e)\)
  (the ceiling handles odd \(a\): even-sector agreement counts are even);
- the **mixed sector** \(q_1\neq0\) is the norm-form (curve) census
  \((r_e-q_0)^2=y\,q_1^2\), with the E-type refinement below.

This is the statement verified at \((32{\to}16)\) and used for the
descent computation of \(\Lambda_{12}(64,5)\).

## Corollary 2 (iteration = FFT decimation)

Iterating the theorem \(j\) times expresses \(\Lambda_a(n,m;r)\) as a
weighted census of \(2^j\)-tuples (the stride-\(2^j\) coefficient blocks
of \(c\)) against the \(2^j\)-tuple word (the depth-\(j\) pair splits of
\(r\)) on \(\mu_{n/2^j}\), with a full fiber worth \(2^j\) agreement
units and partial fibers paying norm-form conditions at each level. Total
coefficient dimension is preserved (\(=m\)); interleaving arity doubles
per rung. The per-rung certificate obligation is the \(S\)-sector census.

## Lemma (E-type bound; enumerator scope)

In the even-word mixed sector, an **E-type** fiber is
\(y\) with \(q_1(y)=0\) and \(q_0(y)=r_e(y)\) (worth \(2\) units). Since
\(q_1\neq0\) has \(\deg q_1\le m_1-1=\lfloor(m-2)/2\rfloor=:E_{\max}\),
a mixed member has at most \(E_{\max}\) E-type fibers, so
\(2\,\mathrm{agr}^{(2)}+S\ge a\) forces \(S\ge a-2E_{\max}\).

**Enumerator (scoped).** A mixed member is determined by \(m\) linear
conditions; the sign-subset enumerator over
\(\binom{n/2}{m}2^{m}\) S-point systems is **exhaustive whenever
\(a\ge m+2E_{\max}\)**. For \(m\le5\), \(E_{\max}\le1\) and the
implemented \(\binom{n/2}5\cdot2^5\) version (`verify_rung_curve.py`) is
exhaustive for \(a\ge7\). **For \(m\ge6\) the implemented version is NOT
exhaustive** (audit correction, `lit_verify_dyadic_object.md` R1); use
subset size \(m\) and the threshold \(a\ge m+2E_{\max}\), or enumerate
E-type patterns explicitly.

## Lean mechanization (T2 deliverable — DONE)

Mechanized in `Proxigap/Rung.lean` (builds, **0 `sorry`**), on an
`EnergyDomain G` (finite multiplicative subgroup of `Fˣ` with `-1 ∈ G`,
`1 ≠ -1`, hence char `≠ 2`) from `Proxigap.EnergyIdentity`.

```lean
-- Finset/Vieta style, cf. Proxigap/EnergyIdentity.lean.
-- evalRung q0 q1 x = q0.eval (x^2) + x * q1.eval (x^2)
-- squareDomain G = G.image (· ^ 2) is the half-level μ_{n/2};
-- someSqrt picks a root, sq_preimage_eq: fiber = {x, -x}.
theorem rung_agr {G : Finset F} (hG : EnergyDomain G)
    (q0 q1 : Polynomial F) (r : F → F) :
    agr G (evalRung q0 q1) r = 2 * agr2 G q0 q1 r + sectorS G q0 q1 r
```

Key lemmas as anticipated: `agr_eq_sum_fiberAgr` (two-to-one fiber sum over
`G` = sum over `squareDomain G` of fiber counts); the per-fiber trichotomy
`fiberAgr_trichotomy` (cases on `A = ±xB`); `EnergyDomain.two_ne_zero`
(`2⁻¹ ≠ 0`). Corollary 1's even sector is `rung_agr_evenWord_evenSector`:
`agr_G(q₀(x²), r) = 2·∑_{y} [q₀(y) = rₑ(y)]` for an even word.

## What this theorem does and does not give

Gives: an exact, unconditionally valid re-coordinatization of the census,
transporting the underdetermined prize band from level \(n\) to level
\(n/2\) at the cost of one finite \(S\)-sector census (empty in all
subcritical instances tested; two rungs deep). Does **not** give: any
bound on the \(S\)-sector by itself — that is the per-rung certificate
obligation, and its subcritical emptiness in general is the program's
isolated kernel (quantitative torsion/Kummer rigidity), for which no
external theorem exists (audit Q2/Q3).


## Kernel-equivalence lemma (added 2026-07-18) [DERIV]

Two kernel formulations are in use: **(A)** the joint-\(E_w\) max-fiber
bound at level \(n\), threshold \(a\); **(B)** the word-uniform
per-rung \(S\)-bound \(T(s_0):=\#\{(q_0,q_1):S\ge s_0\}\).

**(a) B \(\Rightarrow\) A (rung induction).** By the rung identity,
\(\Lambda_a(n)\le\Lambda^{\mathrm{int}}_{\lceil(a-s_0)/2\rceil}(n/2)
+T(s_0)\); iterating \(j\) rungs with thresholds
\(a_{i+1}=\lceil(a_i-s_0^{(i)})/2\rceil\),
\[
\Lambda_a(n)\;\le\;\Lambda_{\mathrm{base}}\;+\;\sum_{i\le j}T_i(s_0^{(i)}).
\]
Word-uniform per-rung S-bounds plus an exhaustible base give the
max-fiber bound. *This is the direction the prize needs.*

**(b) A \(\Rightarrow\) B (one line, plus the window).** Since
\(\mathrm{agr}_n=2\,\mathrm{agr}^{(2)}+S\ge S\), we have
\(\{S\ge s_0\}\subseteq\{\mathrm{agr}_n\ge s_0\}\), i.e.
\(T(s_0)\le\Lambda_{s_0}(n)\). Moreover, by the E-type bound
(\(\mathrm{agr}^{(2)}\le m_1-1\) for mixed members against even
words), such pairs have total agreement in the **low window**
\([s_0,\ s_0+2(m_1-1)]\).

**(c) The asymmetry (important).** At prize parameters the S-threshold
\(s_0=g+2\ll k\), so \(\Lambda_{s_0}(n)\) in (b) is in the vacuous
(below-dimension) regime: **at matched single thresholds only direction
(a) is useful**. The full equivalence holds quantified over all
thresholds and rungs — Kernel-A (all \(a\)) \(\Leftrightarrow\)
Kernel-B (all rungs, all \(s_0\)) — but the kernel's *minimal usable
form is the S-form*: a census of level-\(n\) list members confined to
the low-agreement window \([g{+}2,\ g{+}2{+}2(m_1{-}1)]\) with mixed
(lone-agreement) structure, precisely where no degree or dimension
argument applies. Any attack on the kernel must operate in that window.
\(\square\)
