# Live routes to B2_assemble / seed (V)

*2026-07-19. After Door A refuted (`prove_B2_assemble.md` §3). Three live
doors; what each needs; what is already a theorem.*

---

## Regime map [THM]

Write \(s\mid(p-1)\), \(d=(p-1)/s\), \(R_3=\#\{(a,b)\in\mu_s^6:\sum a_i=\sum b_i,\sum a_i^2=\sum b_i^2\}\).

| regime | tool | conclusion |
|---|---|---|
| \(s\ge p^{3/4+\varepsilon}\) (\(d\le p^{1/4-\varepsilon}\)) | B2_weak (G_tame + triangle) | \(R_3=(1+o(1))(D_3+N_3)\) **[THM]** |
| \(s\ll p^{1/2}\) | Mansfield–Mudgal | \(R_3\ll s^{4-1/9}\) **[THM]** |
| \(s\sim\sqrt p\) (prize) | — | sharp \(R_3\sim s^3\) **[OPEN]** |
| \(p^{1/2}\ll s\ll p^{3/4}\) | neither B2_weak nor MM | **[OPEN]** for Vinogradov \(R_3\) power saving |

Prize sits at the MM edge. The annulus above \(\sqrt p\) remains open for **Vinogradov** \(R_3\); classical additive \(E_3(\mu_s)\) *is* covered there (Shkredov FFA 2014 asymptotic; MRSS Thm 6.5 for \(E_2\)) — see `lit_sweep20_pointwise_FF_circle_annulus.md`.

---

## Route 1 — Mudgal upgrade (combinatorial)

### Bottleneck (from arXiv:2310.02950)

MM reduce \(J_3(A)\ll|A|^{4-1/9}\) to an **incidence bound** between the grid
\(A\times A\) and a family of modular hyperbolae
\[
h_{m,n}:\quad xy\text{ linked to }(m,n)\in V
\]
(Lemma 3.1 / §4). The saving \(1/9\) is exactly the quality of that incidence
estimate (Rudnev–Wheeler / Stevens–de Zeeuw style over \(\mathbb F_p\)).

Trivial incidence \(\Rightarrow\) \(J_3\ll|A|^4\); full Szemerédi–Trotter quality
in \(\mathbb R\) would push toward \(J_3\ll|A|^{3+\varepsilon}\) (cf. diameter-free
Mudgal PLMS 2022 over \(\mathbb R\): \(J_{3,2}(A)\ll|A|^{3.5+\varepsilon}\)).

### Target (subgroup-structured incidences)

> **Target MM\(_{\mu}\).** For \(A=\mu_s\) with \(s\sim\sqrt p\), prove
> \[
> I\bigl(\mu_s\times\mu_s,\,H\bigr)
> \;\ll\;
> s^{2+\theta}
> \]
> for the MM hyperbola family \(H\), with \(\theta<1\) small enough that the
> MM reduction yields
> \[
> R_3=J_3(\mu_s)\;\ll\;s^{3+\varepsilon}.
> \]
> Ideally \(\theta\) such that \(R_3=(1+o(1))(D_3+N_3)\).

**Why \(\mu_s\) is not an automatic win.** Multiplicative energy
\(E_\times(\mu_s)=s^3\) is **maximal** (every product in \(\mu_s\) has \(s\)
representations); random sets of size \(s\) have \(E_\times\sim s^2\)
(`experiments` probe below). So \(\mu_s\times\mu_s\) is *more* structured for
multiplicative incidence geometry than a typical \(A\times A\). The hope is
instead **additive** unstructure of \(\mu_s\) (MRSS / HBK near-annealed
\(E^+\)) when the hyperbola condition is rewritten additively, or a direct
character-sum attack on \(J_3(\mu_s)\) that bypasses general-\(A\) incidences.

**Checklist.**
1. Specialize MM Lemma 3.1 to \(A=\mu_s\); hyperbolae
   \((m-x)(m-y)=(m^2-n)/2\).
2. Either improve that incidence with additive structure of \(\mu_s\), **or**
   abandon incidence and expand \(J_3(\mu_s)\) via \(\xi\)-orthogonality + Weil /
   Burgess on \(P(\xi)\) (classical exponential-sum route).
3. Record any intermediate exponent \(4-\delta\) with \(\delta>1/9\) as
   B2_MM\(^+\).

**Status.** Attack note; no new exponent yet. Honesty: subgroup
multiplicative structure **hurts** naive incidence transfer; the live content
of Route 1 is “use additive unstructure / character sums,” not “plug \(\mu_s\)
into MM.”

---

## Route 2 — A3-mono / joint Larsen

### Target JL [formal]

Inputs already in hand (`monodromy_w2_problem.md`, Lean \(R_2\)):

- \(M_4(P)\to 2\) exactly (complex Gaussian signature);
- torus selection rule; Hasse–Davenport on the twist coset;
- \(T_0\) abelian (rank 1) — Gaussianity lives in **interference**;
- G_tame: triple products \(T_J=\prod f_{j_i}\) near-orthogonal on \(\mathbb G_m\)
  (order-6 joint information about \(\{f_j\}\)).

> **Target (Joint Larsen / FKM).** From the exact low-order joint moments of
> \((T_0,\ldots,T_{d-1})\) (and optionally G_tame), prove the family is jointly
> independent in the Fouvry–Kowalski–Michel sense up to pairing + selection
> resonances, and deduce
> \[
> R_k=(1+o(1))\bigl(D_k+N_k\bigr)
> \qquad\text{for all }k\le(\log p)^{O(1)},
> \]
> uniformly for \(d\le p^{1/2+\varepsilon}\).

This closes **B2_assemble and A3 at once**.

### Equivalent cohomological face

\(R_k=\#V_k(\mathbb F_p)\) for the subgroup-restricted matching variety; need
no accidental top-dimensional component beyond diagonal + annealed. Or: Jacobi
sum expansion of the diagonal system with exponents \(d,2d\) — show non-resonant
character tuples cancel at Deligne scale (lit sweep #14 gap).

### Blocker (honest)

No single sheaf has large monodromy (\(T_0\) abelian). Need a **joint** criterion
that is not in Katz’s single-sheaf Larsen package. G_tame is progress on the
assembly Gram but does not name the monodromy group of \(\{T_j\}\).

**Status.** Problem statement sharp; proof **[OPEN]**. Circulation target for
Katz-school input (`monodromy_w2_problem.md`).

---

## Route 3 — Poly-slack Halász [partial THM]

### Fixed \(w\) does not need \(R_3\) [THM]

`halasz_w2_proof.md`: the signed and tilted \(w=2\) Halász bounds use **only**
the diagonal-exact \(R_2=2s^2-s\). Markov on the 4th moment closes
\(\rho_\pm,\rho_{\mathrm{tilt}}=O(1/s^2)\), hence
\[
\Lambda_{\max}\le O(1/s^2)\cdot\binom{s}{m}(s+1)
\]
at fixed rate (Lean decoupling). **B2_assemble is not an input to the fixed-\(w\)
list theorem already proved.**

Moral: Route 3 is for *beyond* fixed \(w\) (growing \(w\), or sharper constants
that consume \(R_3,R_4,\ldots\)), not for re-proving fixed \(w\).

### What MM slack buys when higher moments enter

Suppose a layer-cake band uses Markov on the \(2k\)-th moment:
\[
\#\{\lvert P\rvert\ge\tau\}
\le p^2 R_k/\tau^{2k}.
\]
With \(R_k\le C s^{2k-2-\delta}\) (MM-style) and \(\tau=\Theta(s)\),
\[
\#
\le C\,p^2 s^{-2-\delta}.
\]
Diagonal-exact \(R_k\sim s^k\) would give \(p^2 s^{-k}\). Slack costs a factor
\(s^{k-2-\delta}\) in that band. For \(k=3\), \(\delta=1/9\): cost \(s^{1-1/9}\)
vs sharp — the same slack as \(R_3/D_3\).

> **Schema (poly-slack Halász).** If \(R_k\le C_k s^{2k-2-\delta}\) for all
> \(k\le K(w)\), the tilted Halász sum for the \(w\)-moment curve satisfies
> \[
> S\le p^w\cdot\mathrm{poly}_\delta(s)
> \]
> (exponent depending on \(\delta,w\)), hence
> \[
> \Lambda_{\max}
> \le
> s^{O_{w,\delta}(1)}\max(1,A)
> \]
> whenever the layer-cake still converges. At \(\delta=1/9\) and \(w=2\), this is
> no better than the \(R_2\)-only theorem. At \(w=\Theta(s)\), convergence needs
> \(\delta\) close to the full Vinogradov gap (essentially B2_assemble for many
> \(k\)).

### Useful corollary for the prize annulus

> **Corollary (MM list input).** Along \(s\ll\sqrt p\), B2_MM supplies
> \(R_3\ll s^{4-1/9}\) as a usable (non-sharp) energy for any assembler that
> tolerates \(s^{1-1/9}\) slack. Fixed-\(w\) Halász does not need it; growing-\(w\)
> or \(R_3\)-sensitive assemblers do.

---

## Priority

| priority | route | why |
|---|---|---|
| 1 | **Character-sum / additive attack on \(J_3(\mu_s)\)** | MM incidence is hostile to subgroups (max \(E_\times\)); expand \(R_3\) via \(P(\xi)\) |
| 1b | **MM\(_{\mu}\) with additive rewrite** | only if hyperbola incidence can use \(E^+(\mu_s)\) |
| 2 | **Joint Larsen** | single-shot; closes A3 too |
| 3 | **Poly-slack** | fixed \(w\) already closed without \(R_3\); secondary for \(w=\Theta(s)\) |

---

## Status board

| item | status |
|---|---|
| Regime map | **[THM]** this note |
| Fixed-\(w\) Halász independent of \(R_3\) | **[THM]** `halasz_w2_proof.md` |
| B2_MM / B2_weak | **[THM]** |
| Target MM\(_{\mu}\) | **[OPEN]** Route 1 checklist item 1 — not attempted |
| Route 1 character-sum branch (priority 1) | **[DONE]** `route1_character_attack.md` — exact reduction; no new exponent |
| Route 1 (a): \(R_3(\mathbb C)=(1+o(1))D_3\) | **[THM]** `route1a_char0_theorem.md` — exact: \(R_3(\mathbb C)=D_3+[3\mid s](4s^2-12s)\) |
| Route 1 (b) = **Target E**: excess \(=o(s^3)\) at \(p\approx s^2\) | **[MEASURED, split]** `targetE_excess.md` — TRUE on average (mean excess \(\asymp N_3\)); NOT supported in the worst case (\(\max_p\) excess \(=\Theta(s^3)\), no decay) |
| B2_assemble as uniform \((1+o(1))(D_k+N_k)\), **prize regime** (\(s=2^v\)) | **[PLAUSIBLE]** `prize_quantifiers_over_p_s.md` — \(\max_p\) excess \(\asymp 4.5s^2=o(s^3)\), \(s=16..256\) |
| B2_assemble for **general** \(s\) | **[QUESTIONED]** `targetE_excess.md` §4 — worst case unexplained off powers of two |
| why \(s=2^v\) is better behaved than general \(s\) | **[IN DOUBT]** `targetE_spikes_are_a_tail.md` §4.2 — may be an undersampling artifact |
| Target E tail law | **[MEASURED]** `targetE_tail_law.md` — two components: birthday Poisson(\(s^5/36p^2\)) + an algebraic term flat per dyadic band |
| **Target E′** (the sharpened form): # orbits with \(p \mid N(\Sigma a-\Sigma b,\ \Sigma a^2-\Sigma b^2)\) | **[OPEN]** — norm-divisibility for cyclotomic integers; replaces "which primes are bad" |
| Target JL | **[OPEN]** Route 2 |
| Growing-\(w\) poly-slack convergence | **[OPEN]** Route 3 schema |
| Door A from G_tame | **[REFUTED]** |
