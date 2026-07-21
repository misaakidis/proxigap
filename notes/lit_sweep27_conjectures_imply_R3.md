# Lit sweep #27: Do standard conjectures imply \(R_3(\mu_n)\ll n^3\) at \(n\asymp\sqrt p\)?

*2026-07-21. Object.* At critical density \(n=2^v\asymp\sqrt p\),
\[
R_3(\mu_n)=\#\{(a,b)\in\mu_n^3\times\mu_n^3:\textstyle\sum a_i=\sum b_i,\;\sum a_i^2=\sum b_i^2\}
=p^{-2}\sum_{t,u}\Bigl|\sum_{a\in\mu_n}e_p(ta+ua^2)\Bigr|^6,
\]
diagonal \(D_3=6n^3-9n^2+4n\). Target: \(R_3\le Cn^3\) (equivalently excess \(O(n^3)\), or
random-order sixth moment). Ask: does any **standard, independently motivated** open
conjecture imply this (or a power saving over trivial \(R_3\ll n^4\))?

**Decisive summary.** **No.** Across GRH, Elliott–Halberstam, Lindelöf/subconvexity,
sum-product conjectures, energy conjectures, Manin–Mumford/GCD, Katz growing-family
equidistribution, and named random-model conjectures: none is documented to imply
\(R_3\ll n^{3+o(1)}\). Several do not even imply a power saving over \(n^4\) for the
**mixed** sum \(W(t,u)=\sum_{a\in\mu_n}e_p(ta+ua^2)\). Fourth-moment / energy control is
**provably insufficient** for the sixth moment. The only statements that *predict*
the target are heuristics / the project’s own Conj:SA — not external named conjectures.

*Cross-links:* Sweeps [#7](lit_sweep7_energy_powersum_kernel.md),
[#13](lit_sweep13_growing_w_monodromy_V.md), [#23](lit_sweep23_Laurent_GCD.md),
[#24](lit_sweep24_VMVT_Hua_EC_decoupling.md), [#26](lit_sweep26_self_averaging.md);
`layer2_discussion_log_2026-07-20.md` (§1 √p wall).

---

## Notation / reduction facts (used below)

Write \(W(t,u)=\sum_{a\in\mu_n}e_p(ta+ua^2)\). At \(n\asymp\sqrt p\):
- trivial: \(|W|\le n\) \(\Rightarrow\) \(R_3\ll n^6/p^2+n^6\asymp n^4\);
- target \(R_3\ll n^3\) is equivalent (up to constants) to the off-diagonal sixth moment
  being \(\ll n^3\);
- **pointwise** \(|W|\ll n^{1/2+\varepsilon}\) for all \((t,u)\ne(0,0)\) would give
  \(R_3\ll_\varepsilon n^{3+\varepsilon}\) (near-target); this is the random-model \(\ell^\infty\)
  ask and is **stronger** than needed;
- completing + Weil for full-field / character expansions gives \(|W|\ll\sqrt p\) (order \(n\))
  — **trivial** at critical density;
- exact / near-exact **fourth** moment (\(R_2\), additive energy) is known in this regime;
  sixth is independent in general (Hölder does not upgrade \(\ell^4\to\ell^6\) without
  \(\ell^\infty\) or extra structure).

---

## Headline table

| # | Conjecture family | Implies \(R_3\ll n^{3+o(1)}\)? | Power saving over \(n^4\)? | Flag |
|---|---|---|---|---|
| 1 | GRH / Ankeny–Bach | **No** (no documented implication) | **[NOT FOUND]** for mixed \(W\) at \(\sqrt p\) | Ankeny→subgroup cancellation **[NOT FOUND]** |
| 2 | Elliott–Halberstam / LoD | **No** | **[NOT FOUND]** for this object | EH⇒least nonresidue (Tao) ≠ subgroup \(W\) |
| 3 | Lindelöf / subconvexity | **No** | **[NOT FOUND]** for \(\sum_{a\in\mu_n}e(f(a))\), \(f\) quad, \(\lvert\mu_n\rvert\sim\sqrt p\) | Completing still \(\sqrt p\) |
| 4 | Sum-product (conjectural exponents) | **No** for target | At best partial / different object | BGK already unconditional for **unshifted** \(\sum e(ax)\); mixed phase open |
| 5 | \(E^+(\mu_n)\ll n^{2+o(1)}\) | **Provably does not** (alone) | Improves fourth, not sixth | Energy conjecture informal; insufficient for \(R_3\) |
| 6 | Manin–Mumford / Vojta / GCD (mod \(p\)) | **No** | Mod-\(p\) GCD conjecture **[NOT FOUND]** | Char-\(p\) MM is theorem, wrong shape |
| 7 | Katz equidistribution with \(\#\)sheaves\(\sim\)conductor | **No** named form | Growing-family Deligne conjecture **[NOT FOUND]** | Horizontal ST ≠ this count |
| 8 | Cramér / Chowla–Elliott (FF) | Heuristic **predicts** target; not a theorem-implication | Prediction only | Named conjecture \(\Rightarrow R_3\sim D_3\) **[NOT FOUND]** |

---

## 1. GRH / Ankeny–Bach

### Exact external statements

- **GRH (Dirichlet):** nontrivial zeros of \(L(s,\chi)\) have \(\Re=1/2\).
- **Ankeny:** under GRH, least quadratic nonresidue \(n(p)\ll\log^2 p\).
- **Bach / GRH primitive roots:** least primitive root \(\ll\log^6 p\) (various sharpenings).
- **Tao (arXiv:1410.7073):** Elliott–Halberstam \(\Rightarrow\) Vinogradov’s \(n(p)=p^{o(1)}\) (non-multiplicative route to least nonresidue).

### Transfer to \(\max|W(t,u)|\) / \(R_3\)

GRH improves **short character sums** and **least residues** in \(\mathbb F_p\). The map
“small nonresidue \(\Rightarrow\) cancellation of \(\sum_{a\in\mu_n}e_p(ta+ua^2)\)” is **not** a
standard implication:

- \(\mu_n\) is a **long** subgroup (\(\lvert\mu_n\rvert\sim\sqrt p\)), not a short interval;
- the phase is **mixed additive-quadratic**, not \(\chi(a)\) or \(e(ax)\);
- completing + Weil already saturates at \(\lvert W\rvert\ll\sqrt p\sim n\).

**OSV** (arXiv:2211.07739) gives unconditional power saving for Weil sums over subgroups
near \(\sqrt p\) by AG+combinatorics — **not** by GRH.

**Verdict.** GRH **does not** (in any published deduction) imply \(R_3\ll n^{3+o(1)}\), nor
even \(\max|W|\ll n^{1-\delta}\). Ankeny/Bach-style consequences for **cancellation in
subgroup sums** (vs existence of small elements): **[NOT FOUND]**.

---

## 2. Elliott–Halberstam / level of distribution

### Exact statement

For every \(\theta<1\) and \(A>0\),
\[
\sum_{q\le x^\theta}\max_{(a,q)=1}\bigl|\psi(x;q,a)-x/\varphi(q)\bigr|\ll_A x(\log x)^{-A}.
\]
(Bombieri–Vinogradov = \(\theta=1/2-\varepsilon\).)

### Transfer

EH concerns **primes in APs**, averaged over moduli. Documented arithmetic consequences
include sieve limits and (Tao) least quadratic nonresidues — still **not** bounds on
\(W(t,u)\) or on the distribution of \(\mu_n\) as an additive set in short intervals in a
form that yields sixth moments.

No paper found deriving nontrivial estimates for
\(\sum_{a\in\mu_n}e_p(f(a))\) or \(R_3(\mu_n)\) from EH / EH-type LoD.

**Verdict.** **Does not imply** the target. Implication for character / mixed sums over
multiplicative subgroups: **[NOT FOUND]**.

---

## 3. Generalized Lindelöf / subconvexity

### Exact shape

Lindelöf: \(L(1/2+it,\chi)\ll_\varepsilon (q(|t|+1))^\varepsilon\). Subconvexity: exponent \(<1/4\)
in the conductor aspect (Burgess, Weyl, hybrid, etc.).

### Transfer

Subconvexity \(\Leftrightarrow\) short character-sum cancellation in classical ranges. For
**quadratic Weyl sums over intervals**, subconvexity / exponent pairs help below the
completing range. For **multiplicative subgroups of size \(\sqrt p\)** with phase
\(ta+ua^2\):

- the natural \(L\)-function presentation is not a single fixed-conductor Dirichlet
  \(L\)-function whose subconvexity is a standard conjecture implying \(\lvert W\rvert\ll n^{1-\delta}\);
- completing still returns \(\sqrt p\).

**Verdict.** **Does not imply** \(R_3\ll n^{3+o(1)}\). Published implication
“Lindelöf/subconvexity \(\Rightarrow\) bound on \(\sum_{a\in H}e_p(f(a))\) for
\(\lvert H\rvert\sim\sqrt p\), \(f\) quadratic”: **[NOT FOUND]**.

---

## 4. Sum-product / Erdős–Szemerédi / BGK conjectural exponents

### Exact external statements

- **Erdős–Szemerédi (conjectural):** \(\max(\lvert A+A\rvert,\lvert AA\rvert)\gg_\varepsilon\lvert A\rvert^{2-\varepsilon}\).
- **BKT / BGK (theorems):** for \(A\subset\mathbb F_p\), \(\lvert A\rvert\le p^{1-\gamma}\),
  \(\max(\lvert A+A\rvert,\lvert AA\rvert)\gg\lvert A\rvert^{1+\delta(\gamma)}\); consequence
  **Bourgain–Glibichuk–Konyagin:** for multiplicative \(H\) with \(\lvert H\rvert\ge p^\gamma\),
  \[
  \Bigl|\sum_{x\in H}e_p(ax)\Bigr|\ll\lvert H\rvert\,p^{-\nu(\gamma)}\qquad(a\not\equiv0).
  \]
  Unconditional nontrivial cancellation for **unshifted** additive phases, even for tiny \(H\).

### What conjectural optimal exponents would give

Even if \(\delta(\gamma)\) were optimal, the BGK pipeline targets \(\sum e(ax)\), not
\(\sum e(ta+ua^2)\). At \(\lvert H\rvert\sim\sqrt p\) the unshifted sum is already controlled by
Gauss/Weil at scale \(\sqrt p\sim\lvert H\rvert\) (borderline); the **open** object is the
**shifted/mixed** regime (Bourgain Problem 5 circle; cf. `layer2_discussion_log` §1).

Incidence strengthenings in the spirit of Mansfield–Mudgal could improve the exponent
\(4-1/9\) toward \(4-\delta\) under better sum-product / Szemerédi–Trotter analogues in
\(\mathbb F_p\), but **optimal SP is not known to reach \(R_3\ll n^3\)** (would need
essentially \(\lvert W\rvert\ll n^{1/2+\varepsilon}\) or a full decoupling / mean-value theorem).

**Verdict.** Conjectural SP exponents: **do not imply** the target. Partial plausible path
to **some** \(\delta>1/9\) in MM-type bounds: **unproved**. Mixed-phase consequence of
optimal SP: **[NOT FOUND]** as a stated theorem/conjecture implication.

---

## 5. Conjectural additive energy / higher energies

### Status of \(E^+(\mu_n)\ll n^{2+o(1)}\) at \(n\sim\sqrt p\)

Annealed scale: \(E^+(\Gamma)\asymp\lvert\Gamma\rvert^2+\lvert\Gamma\rvert^4/p\). At
\(\lvert\Gamma\rvert\sim\sqrt p\) this is \(\asymp n^2\). So
\[
E^+(\mu_n)\ll_\varepsilon n^{2+\varepsilon}
\]
is the **random-model / sum-product-compatible** expectation.

**Proved:** Heath–Brown–Konyagin \(E^+\ll n^{5/2}\) (\(\lvert\Gamma\rvert\le p^{2/3}\));
MRSS \(E^+\ll n^{49/20}(\log n)^{O(1)}\) at \(\lvert\Gamma\rvert\le\sqrt p\)
(arXiv:1712.00410 / JTNB 2019). Shkredov refinements in ranges.

**As a named conjecture.** The bound \(E^+\ll n^{2+\varepsilon}\) for subgroups at \(\sqrt p\) is
widely treated as the expected truth in the HBK–Shkredov–MRSS line, but it is **not** a
separately numbered classical conjecture (unlike EH or Lindelöf). For **general** sets,
\(E^+\ll\lvert A\rvert^{2+\varepsilon}\) is stronger than ES and often called over-ambitious
(cf. low-energy decomposition literature).

### Does energy + exact fourth moment give sixth?

**No — provably insufficient in general.**

- \(R_2\) / \(E^+\) control \(\sum_{t,u}\lvert W\rvert^4\) (fourth moment).
- \(R_3\) needs \(\sum\lvert W\rvert^6\).
- Hölder: \(\sum\lvert W\rvert^6\le\bigl(\max\lvert W\rvert\bigr)^2\sum\lvert W\rvert^4\). With
  \(\sum\lvert W\rvert^4\asymp p\cdot n^2\) and only \(\max\lvert W\rvert\le n\), one recovers only
  \(R_3\ll n^4\). To reach \(n^3\) this way one needs \(\max\lvert W\rvert\ll n^{1/2}\), i.e. the
  full pointwise ask — **strictly stronger** than \(E^+\ll n^{2+\varepsilon}\).
- Sparse large values of \(W\) can inflate the sixth moment while leaving the fourth near
  annealed (standard \(\ell^p\) phenomenon).

Higher-energy conjectures \(E_k(\mu_n)\ll n^{k+o(1)}\) for \(k=3\) are closer in spirit to
\(R_3\) (additive only) but **still miss the joint** \((\sum a,\sum a^2)\) constraint; the
programme’s \(R_3\) is Vinogradov \(J_{3,2}\), not pure \(E_3\).

**Verdict.** Conjectural \(E^+\ll n^{2+o(1)}\): **does not imply** \(R_3\ll n^3\).
Implication “energy conjecture \(\Rightarrow\) sixth-moment / Vinogradov bound”: **false**
without extra input. Named classical conjecture stating \(E^+(\mu_n)\ll n^{2+o(1)}\):
**[NOT FOUND]** (informal expectation only).

---

## 6. Uniform Manin–Mumford / Zilber–Pink / Vojta / GCD

### What exists

- **Char-0:** Laurent / Manin–Mumford for tori; Aliev–Smyth effective torsion
  (sweep #23); Corvaja–Zannier / Levin GCD bounds for \(S\)-unit expressions.
- **Char-\(p\):** positive-characteristic Manin–Mumford is a **theorem** (Scanlon;
  Pink–Roessler; Pillay line) about Zariski closure of torsion in semiabelian varieties —
  **not** a counting bound for \(\#\{x\in\mu_n: F(x)\equiv G(x)\equiv0\bmod\mathfrak p\}\).
- **Mod-\(p\) / FF analogue of Corvaja–Zannier GCD** controlling simultaneous vanishing of
  two forms on torsion: **[NOT FOUND]** as a stated conjecture (sweep #23; Silverman
  \(\mathbb F_q[T]\) GCD is large — obstruction to naive transfer).

### Transfer to \(R_3\)

\(R_3\) counts \(\mathbb F_p\)-points on a surface cut by two power-sum equations in
\(\mu_n^6\). Char-0 rigidity kills excess over \(\mathbb Q(\zeta_n)\); the excess is a
**reduction** phenomenon. No standard MM/Vojta/GCD conjecture is formulated so as to
bound that reduction count by \(O(n^3)\).

**Verdict.** **Does not imply** the target. Conjectural mod-\(p\) GCD / “Manin–Mumford
counting at conductor \(\sqrt p\)”: **[NOT FOUND]**.

---

## 7. Katz equidistribution / Sato–Tate for growing families

### What exists

- **Deligne / Katz:** equidistribution of Frobenius in monodromy groups as \(q\to\infty\) for
  fixed (or slowly growing) local systems; vertical Sato–Tate for Kloosterman, etc.
- **Horizontal Sato–Tate** for \(K(p,a)\) as \(p\) varies (Katz): open conjecture — about
  angles of Kloosterman sums, not \(R_3(\mu_n)\).
- **Large sieve for Frobenius** (Kowalski): needs large monodromy; typically averages over
  a family whose size is handled by the sieve — when \(\#\)sheaves \(\asymp\) conductor,
  classical large-sieve gains die (programme’s Layer-2 wall).

### Growing-family Deligne conjecture

A named conjecture of the form “equidistribution / square-root cancellation persists when
the number of sheaves is comparable to the conductor” aimed at sixth moments of incomplete
sums over \(\mu_n\): **[NOT FOUND]**.

**Verdict.** **Does not imply** the target. Plausible *desideratum* matching Conj:SA’s
spectral form (§13), but not an external standard conjecture with a citation.

---

## 8. Random-model heuristics elevated to conjectures

### What predicts \(R_3\sim D_3\)

If \(W(t,u)\) behaved like a complex Gaussian of variance \(n\) for nontrivial
\((t,u)\) (Cramér-type model for structured exponential sums), then
\[
p^{-2}\sum\lvert W\rvert^6 \sim D_3+O(n^2)
\]
at \(n\sim\sqrt p\) — i.e. the target.

### What is actually a named conjecture

| Name | Statement | Implies \(R_3\sim D_3\)? |
|---|---|---|
| Cramér model for primes | gaps / \(\pi(x+y)-\pi(x)\) | **No** (wrong object) |
| Chowla / Elliott | correlations of \(\lambda,\mu,f\) multiplicative | **No** direct; FF versions (Sawin–Shusterman et al.) still Möbius-type |
| Project Conj:SA | \(\Exc\ll n^3\) at critical density | **Yes** — but **not external** |
| FF Chowla predicting Vinogradov \(J_{3,2}(\mu_n)\) | — | **[NOT FOUND]** |

**Verdict.** Heuristics **predict** the target; **no** independently motivated named
conjecture (predating the problem) is recorded as asserting \(R_3(\mu_n)\sim 6n^3\) or
equivalent. Random-model \(\Rightarrow\) target is **plausible but not a theorem from an
external conjecture**.

---

## Cross-cutting: what *would* suffice (for orientation)

| Sufficient input | Status |
|---|---|
| \(\max_{(t,u)\ne0}\lvert W\rvert\ll n^{1/2+\varepsilon}\) | Open; stronger than target; √p wall |
| \(\sum\lvert W\rvert^6\ll n^3 p^2\) directly | = target |
| Full quadratic VMVT \(J_{3,2}(A)\ll\lvert A\rvert^{3+\varepsilon}\) for \(\lvert A\rvert\ll\sqrt p\) | Open; MM gives \(4-1/9\) only |
| Conj:SA / arithmetic self-averaging | Project coinage (sweep #26) |

None of these is implied by GRH/EH/Lindelöf/ES/MM in the literature.

---

## Programme implication

The critical-density sixth moment sits in a **technology gap** not filled by the classical
named conjectures of analytic number theory. Citing GRH or EH as “would imply list bounds”
would be **incorrect**. The honest external anchors are:

1. **openness of shifted/mixed subgroup sums at \(\lvert H\rvert\sim\sqrt p\)** (BGK handles
   unshifted only);
2. **Mansfield–Mudgal gap** \(n^{35/9}\to n^3\) for quadratic VMVT in \(\mathbb F_p\);
3. **insufficiency of fourth-moment technology** for sixth moments;
4. **Conj:SA** as a new, problem-shaped concentration statement (not a corollary of EH/GRH).

---

## Bibliography (anchors)

1. Ankeny; Bach — GRH least nonresidue / primitive root.
2. Tao, arXiv:1410.7073 — EH \(\Rightarrow\) Vinogradov least nonresidue.
3. Bourgain–Glibichuk–Konyagin — sum-product \(\Rightarrow\) unshifted subgroup exp sums.
4. Heath–Brown–Konyagin; Murphy–Rudnev–Shkredov–Shteinikov (arXiv:1712.00410) — \(E^+\).
5. Mansfield–Mudgal, arXiv:2310.02950 — quadratic VMVT sparse \(\mathbb F_p\).
6. Ostafe–Shparlinski–Voloch, arXiv:2211.07739 — Weil sums over small subgroups.
7. Scanlon / Pink–Roessler — positive-characteristic Manin–Mumford (theorem).
8. Katz — horizontal Sato–Tate for Kloosterman (conjecture; different object).
9. Sweep #23 — GCD mod \(p\) **[NOT FOUND]**; #26 — arithmetic SA coinage.
