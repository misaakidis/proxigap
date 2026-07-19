# Lit sweep #7: higher-order energies & joint power-sum equidistribution on \(\mu_s\subset\mathbb F_p^\times\)
# (converged kernel method — BOTH grand challenges)

*2026-07-19. Method for the **converged** object (restricted RS list on \(\mu_s\) /
\(E_w\) max-fiber / fold-invariant condensate). Object sweeps #1–5 already
**[NOT FOUND]** the object; sweep #6 searched structure-remainder templates.
This brief centers **moment / energy / equidistribution** tools that prior
sweeps did not.  
Parents: [`core_object.md`](core_object.md), [`rung_theorem.md`](rung_theorem.md),
[`lit_sweep5_list_interior_maxfiber.md`](lit_sweep5_list_interior_maxfiber.md),
[`lit_sweep6_structure_remainder_methods.md`](lit_sweep6_structure_remainder_methods.md),
[`xagent_handoff_2026-07-19.md`](xagent_handoff_2026-07-19.md).  
Object dead ends **not** re-reported.*

---

## Target (from the reduction — context only)

After exact factorization + collision-separation, control **all moments** of
\(E_w\)-fiber counts on subsets of \(\mu_n\) (condensate subtracted):
\[
\sum_z X_z^{2r}
\;\le\;
\mathrm{poly}(n,r)\cdot\max(1,A)^{2r}\cdot q^{w},
\qquad
X_z=\#\{M\subset\mu_n:|M|=m,\,E_w(M)=z\}.
\]
\(r{=}1\) reduces to pairs of \((w{+}1)\)-sets with matching first-\(w\) power
sums; \(w{=}1\) is additive energy \(E_+(\mu_n)\) — **[proved]** near-annealed
(Heath–Brown–Konyagin / Gauss). Open kernel: general \((r,w)\).

**Quantity-dependent √q.** Mid-band *tiny* fiber counts \(X_z\ll 1\) make
\(\sqrt{q}\) vacuous; **large** moment quantities
\(P=\binom{n}{m}^2/q^w\) (and higher) make \(\sqrt{q}\) (or \(\mathrm{poly}(n)\sqrt{q}\))
**negligible**. Character-sum routes may reopen for moments.

### Regimes (both matter)

| Regime | Scale | Typical tools |
|---|---|---|
| **Large** | \(n=2^{21}>\sqrt{p}\) (\(p\sim 2^{31}\)) | Gauss / Weil / full-field Fourier |
| **Small** | \(s=O(\log n)\ll\sqrt{p}\) (condensate / reserve boundary) | Stepanov / sum-product / MRSS |

---

## Q1 — Higher-order additive energies \(E_k\) of multiplicative subgroups

*Notation.* \(E_k(H)=\#\{(a_i),(b_i)\in H^k: \sum a_i=\sum b_i\}\)
(equivalently \(\sum_x r_H(x)^k\)). Annealed scale
\(\asymp |H|^{2k-1}+|H|^{2k}/p\).

### Heath–Brown–Konyagin / Konyagin \(E_2\) — [VERIFIED transferable] \(w{=}1\) only

**Statement.** For multiplicative \(\Gamma\subset\mathbb F_p^\times\) with
\(|\Gamma|\lesssim p^{2/3}\), \(E_2(\Gamma)\ll|\Gamma|^{5/2}\).

**Regime.** Small-to-medium (\(|\Gamma|\le p^{2/3}\)).

**√q for moments?** N/A (combinatorial / Stepanov). Relative to annealed
\(|\Gamma|^3/p+|\Gamma|^2\): nontrivial saving when \(|\Gamma|\ll\sqrt{p}\).

**Transfer.** Exactly the proved \(w{=}1\), \(r{=}1\) endpoint of the kernel.

### Murphy–Rudnev–Shkredov–Shteinikov (MRSS, JTNB 2019 / arXiv:1712.00410) — [VERIFIED transferable] \(w{=}1\)

**Statement.** For \(|\Gamma|\le\sqrt{p}\),
\(E_2(\Gamma)\ll|\Gamma|^{49/20}(\log|\Gamma|)^{1/5}\).

**Regime.** Small (\(\le\sqrt{p}\)) — matches condensate-scale subgroups.

**Transfer.** Best published \(E_2\) for the small-regime tower levels; already
used in Proxigap A.5.2−. Still \(w{=}1\) only.

### Large-subgroup \(E_2\) via Gauss / Weil — [VERIFIED transferable] \(w{=}1\)

**Statement.** For \(|\Gamma|\gg\sqrt{p}\), Fourier expansion of \(r_\Gamma\) plus
Gauss-sum bounds yields \(E_2(\Gamma)=|\Gamma|^3/p+O(|\Gamma|^2\sqrt{p}\,\mathrm{poly})\)
(order-of-magnitude: near annealed).

**Regime.** Large (\(n>\sqrt{p}\)).

**√q for THIS quantity?** Yes — error \(\ll|\Gamma|^2\sqrt{p}\) is \(o\) of main term
\(|\Gamma|^3/p\) when \(|\Gamma|\gg p^{3/4}\) roughly; at \(n\sim 2^{21}\), \(p\sim 2^{31}\)
the energy is astronomically above \(\sqrt{p}\). **Reopens** character sums for
large-regime moments.

### Schoen–Shkredov higher energies (JNT 2012; arXiv:1110.2986) — [PLAUSIBLE] structural, not sharp \(E_k(\Gamma)\)

**Method.** Develop \(E_k\) calculus (eigenvalue / magnification); applications
“particularly powerful” for multiplicative subgroups.

**Regime.** General abelian / \(\mathbb F_q\).

**Transfer.** Supplies inequalities relating \(E_k\) to doubling — useful scaffolding
for \(w{=}1\) higher \(r\). Does **not** deliver
\(E_k(\Gamma)\le\mathrm{poly}\cdot(|\Gamma|^{2k-1}+|\Gamma|^{2k}/p)\) for all fixed \(k\)
as a ready theorem for the kernel’s \(r\)-moments at \(w{=}1\).

### Shkredov higher-energy applications to subgroups (arXiv:1212.6414; IPAM notes) — [PLAUSIBLE]

**Statement.** Eigenvalue / Stepanov methods give nontrivial \(E_2(\Gamma)\) savings
and control \(E_3\) in structural arguments; e.g. implications of the form
“if \(E_2\) is as large as \(|\Gamma|^{5/2}\) then \(E_3\) is constrained.”

**Regime.** Medium subgroups (\(|\Gamma|\ll p^{3/5}\)–\(p^{2/3}\) type ranges).

**Transfer.** Helps \(w{=}1\), variable \(r\). Not joint \(w\ge 2\).

### Macourt–Shkredov–Shparlinski (CJM; arXiv:1701.06192) — [PLAUSIBLE] multiplicative energy of *shifts*

**Statement.** Collinear-triple bounds in subgroups ⇒ multiplicative energy of
shifted subgroups; applications to trinomial exponential sums.

**Regime.** Any-size subgroups (extensions beyond \(\sqrt{p}\)).

**Transfer.** Multiplicative energy of \(\Gamma+x\), not additive \(E_k(\Gamma)\), not
joint power sums. Methodological cousin (subgroup exponential sums).

### Near-annealed \(E_k(\Gamma)\) for all fixed \(k\ge 3\) on \(\mu_{2^v}\) — [NOT FOUND]

---

## Q2 — Joint power-sum / symmetric equidistribution (\(w\ge 2\)) — the real target

### Mudgal quadratic Vinogradov in finite fields (QJM 2024; arXiv:2310.02950) — [PLAUSIBLE] closest \(w{=}2\) count

**Statement.** For \(A\subset\mathbb F_p\), \(|A|\ll p^{1/2}\), \(s\ge 3\),
\[
J_s(A)=\#\{x\in A^{2s}:\textstyle\sum_{i=1}^s(x_i-x_{i+s})=\sum_{i=1}^s(x_i^2-x_{i+s}^2)=0\}
\ll |A|^{2s-2-1/9}.
\]
(Annealed lower order \(\gg|A|^{2s-1}/p+|A|^{2s-3}\).)

**Regime.** Small (\(|A|\ll\sqrt{p}\)) — applies to \(A=\mu_s\) as a special case.

**√q?** Combinatorial-geometric (incidences / modular hyperbolae) — √q-free.

**Transfer.** Exact shape for **ordered** \(2s\)-tuples with matching first **two**
power sums — the \(w{=}2\), high-\(r\) (many copies) Vinogradov moment on a small
subgroup. Gap to kernel: (i) ordered tuples vs unordered \(m\)-sets; (ii) saving
\(1/9\) vs full annealed; (iii) only \(w{=}2\), not general \(w\); (iv) small regime
only. Still the best published finite-field joint-\((p_1,p_2)\) bound that applies
to subgroups without change.

### Classical Vinogradov / Wooley efficient congruencing — [BREAKS: domain] as direct transfer

**Statement.** Sharp mean values for \(\sum x_i^j=\sum y_i^j\) (\(j\le k\)) over
integers in \([1,X]\).

**Regime.** \(\mathbb Z\), not \(\mu_s\subset\mathbb F_p\).

**Transfer.** Inspiration only; Mudgal is the finite-field quadratic avatar.
Higher-degree FF Vinogradov on subgroups — **[NOT FOUND]**.

### PTE constructions using multiplicative subgroups (e.g. ideal PTE over \(\mathbb F_p\)) — [BREAKS] wrong polarity

**Statement.** Construct multisets (often subgroup cosets) with matching power
sums up to degree \(n-1\).

**Transfer.** Produces **structured collisions** (condensate-like), not upper
bounds on collision counts. Useful as examples of what the condensate class
contains; does not bound the gas.

### Systems of symmetric / diagonal equations on large subsets (GPP lineage — method only) — [BREAKS: domain]

**Method.** Count \(k\)-subsets of \(D\subseteq\mathbb F_q\) with prescribed power
sums via AG point counts.

**Regime.** \(D\) large in \(\mathbb F_q\) — opposite of huge-index \(\mu_{2^v}\).

**Transfer.** Shape of the count is right; domain hypothesis fails (object sweeps).

### Joint fiber counts \(\#\{k\text{-subsets of }H: p_1=s_1,\ldots,p_w=s_w\}\) or their moments for \(w\ge 2\) on \(\mu_{2^v}\) — [NOT FOUND]

---

## Q3 — Moments / LD of level sets of polynomials on \(H\); quantity-dependent Weil

### Classical Weil on \(\mathbb F_p\) / Gauss sums — [VERIFIED transferable] large regime, large moments

**Statement.** \(|\sum_{x\in\mathbb F_p}\psi(f(x))|\le(\deg f-1)\sqrt{p}\) (additive);
multiplicative analogues similar.

**Regime.** Full field; for sums over large \(H\), complete-sum technology +
orthogonality.

**√q for THIS quantity?** For moment main term \(P=\binom{n}{m}^2/q^w\gg\sqrt{p}\),
**yes negligible**. For single mid-band fibers \(X_z\ll 1\), **vacuous**
(**[BREAKS: √q vacuous for THAT quantity]** — the old object wall).

**Transfer.** Expand \(\sum_z X_z^{2}\) (or \(X_z^{2r}\)) via additive characters on
\(\mathbb F_p^w\); main term = annealed; error controlled by exponential sums of
power-sum / elementary-symmetric phases over \(\mu_n\). **Primary route for large
\(n>\sqrt{p}\).**

### Ostafe–Shparlinski–Voloch — Weil sums over small subgroups (Math. Proc. Camb. Phil. Soc. 2024; arXiv:2211.07739) — [PLAUSIBLE] medium-small

**Statement.** For \(\deg f=n\ge 1\) and subgroup \(G\) of order
\(\tau\ge p^{3/7+\varepsilon}\), \(|S(G;f)|\ll \tau\,p^{-\eta_n(\varepsilon)}\)
(power saving beyond trivial, where classical Weil on the subgroup is trivial).

**Regime.** Medium-small (\(\tau\gtrsim p^{3/7}\)), **not** \(s=O(\log p)\).

**√q?** Improves on Weil; still trivial at condensate \(s\sim\log p\).

**Transfer.** Useful on intermediate tower levels; does not reach reserve-boundary
\(\mu_s\). For large moments at those sizes, savings help.

### Shkredov exponential sums over medium subgroups; Bourgain–Glibichuk–Konyagin short sums — [PLAUSIBLE]

**Regime.** Medium / \(p^\varepsilon\) subgroups.

**Transfer.** Feed into character-sum moment expansions when \(H\) is not tiny.
At \(s=\log p\), BGK-type bounds are the classical wall (nontrivial only for
\(p^\varepsilon\)).

### Divisor / top-coefficient fibers of factors of \(x^n-1\) — [NOT FOUND] as equidistribution theorem

(The reformulation \(M\leftrightarrow \prod_{a\in M}(X-a)\mid X^n-1\) is exact;
published LD for “top \(w\) coefficients of divisors of \(X^n-1\)” not found.)

### All-moment control of full fibers of a fixed low-degree polynomial restricted to \(\mu_s\) — [NOT FOUND] at prize \(s\)

---

## Q4 — Self-similar / fold-invariant structure

### Proxigap rung identity (`rung_theorem.md`) — [VERIFIED] internal, not lit transfer

**Statement.** Even/odd split under \(x\mapsto x^2\):
\(\mathrm{agr}_n=2\,\mathrm{agr}^{(2)}+S\); excess ratio on fiber-aligned
\(\mu_s\) preserved under fold (handoff STEP 1).

**Transfer.** This *is* the self-similarity of the condensate. External literature
does not supply the counting bound; the identity organizes induction on the tower.

### Self-similar groups / Grigorchuk / Nekrashevych — [BREAKS] wrong object

**Method.** Groups acting on rooted trees with section self-similarity.

**Transfer.** Metaphor only (binary tree ↔ \(2\)-power tower). No fiber-count
theorems for power sums on \(\mu_{2^v}\).

### Tensor-power / amplification tricks — [PLAUSIBLE] inequality amplifier

**Method.** Raise correlations to tensor powers to amplify structure vs noise.

**Transfer.** Could amplify a weak \(w{=}2\) saving (Mudgal \(1/9\)) toward annealed
in moment inequalities — speculative, not a published \(E_w\) result.

### Renormalization / Hopf-gebra arithmetic (Kreimer-style) — [BREAKS] wrong object

Number-theoretic renormalization of Dirichlet convolution — not subgroup power
sums.

### Published counting method for quantities invariant under the squaring endomorphism on \(\mu_{2^v}\) — [NOT FOUND]

---

## Q5 — Delta watch (2024–2026)

| Item | Bears on kernel? | Flag |
|---|---|---|
| Mudgal arXiv:2310.02950 / QJM 2024 quadratic Vinogradov FF | Yes — \(w{=}2\) small \(A\) | **[CONCURRENT]** top Q2 candidate |
| Ostafe–Shparlinski–Voloch Weil small subgroups (2024) | Medium-\(s\) character sums | **[CONCURRENT]** |
| Yip Acta Arith. 2024 additive decompositions of large subgroups | Structure of large \(H\), not fiber moments | **[BREAKS]** wrong quantity |
| Restricted sumsets in subgroups (Yip et al., CJM) | Sumset geometry | **[BREAKS]** |
| arXiv:2602.01781 energy distribution in FF | Multiplicative energy distribution | **[CONCURRENT]** watch |
| ePrint citing 680 / KKH on joint power-sum moments of \(\mu_n\) | — | **[NOT FOUND]** |

---

## (i) Ranked top-3 for the \(w\ge 2\) joint case

1. **Quantity-dependent character-sum / Weil–Gauss expansion of moments (Q3)** on
   **large** \(\mu_n\) (\(n>\sqrt{p}\)) — √q negligible vs \(P\); matches proved \(w{=}1\)
   route.
2. **Mudgal quadratic Vinogradov (Q2)** on **small** \(\mu_s\) — best published
   joint-\((p_1,p_2)\) bound that applies to subgroups; bridge ordered↔unordered
   and boost \(1/9\to\) annealed still needed.
3. **Higher-energy / Stepanov–eigenvalue package (Q1)** as \(w{=}1\) ladder +
   input to character-sum moments — supports \(r\)-moments at \(w{=}1\), feeds Q3.

*(Efficient congruencing on \(\mathbb Z\) ranked below — domain break. PTE
constructions = condensate examples only.)*

---

## (ii) Explicit [NOT FOUND] list

1. Near-annealed \(E_k(\mu_{2^v})\) for all fixed \(k\ge 3\) (higher \(r\) at \(w{=}1\)).
2. Moments of joint power-sum fibers
   \(\#\{M\subset\mu_s:|M|=m,\,p_1(M)=s_1,\ldots,p_w(M)=s_w\}\) for \(w\ge 2\)
   in either regime at poly-annealed strength.
3. Finite-field Vinogradov mean value of degree \(w\ge 3\) specialized to
   multiplicative subgroups.
4. Equidistribution of top-\(w\) coefficients of divisors of \(X^n-1\).
5. External self-similar / fold-invariant counting theorem for \(E_w\) fibers on
   the \(2\)-power tower (beyond Proxigap’s rung identity).
6. Any 2026 ePrint citing 680/KKH that closes (2).

---

## (iii) Synthesis

**Belief.** Joint power-sum equidistribution (\(w\ge 2\)) is **most likely reachable
by quantity-dependent character sums (Q3) in the large-subgroup regime**, with
**Mudgal-type Vinogradov / incidence geometry (Q2) covering the small-subgroup
regime**, and **Q1 higher energies** handling the \(w{=}1\) ladder and feeding
exponential-sum inputs — not by a pure sum-product \(E_k\) upgrade alone (that
stays at \(w{=}1\)).

**Why not “Vinogradov-first” globally?** Efficient congruencing is \(\mathbb Z\)-native;
the only FF quadratic theorem (Mudgal) needs \(|A|\ll\sqrt{p}\), i.e. small regime.
The prize full domain is *large* — exactly where Gauss/Weil moment expansions
already prove \(w{=}1\).

**First identity to try (and regime).**

**Lemma M1 (large regime, \(r{=}1\), \(w{=}2\)).** On \(\mu_n\subset\mathbb F_p^\times\) with
\(n>\sqrt{p}\),
\[
\sum_{z\in\mathbb F_p^2}X_z(X_z-1)
\;=\;
\frac{\binom{n}{m}(\binom{n}{m}-1)}{p^{2}}
\;+\;
O\bigl(\binom{n}{m}^{2}\,n^{O(1)}p^{-1/2}\bigr)
\]
after removing condensate pairs (fold-invariant / antipodal), via additive
orthogonality on \((p_1,p_2)\) and Weil/Gauss bounds on the resulting exponential
sums over \(\mu_n\). **Regime: large.** √q-error is negligible because the main term
is \(\asymp\binom{n}{m}^2/p^2\gg\sqrt{p}\).

**Then:** push \(w\) up by the same expansion; push \(r\) by Hölder / higher
moments of the same exponential sums; handle small \(s\) by Mudgal \(J_s(\mu_s)\)
+ unordered-set conversion + rung induction (`rung_theorem.md`) to move bounds
up the tower.

**Kill criteria.**
- Prove M1 (or \(w\)-general) ⇒ large-regime half of the kernel closes.
- Exhibit a small-\(\mu_s\) joint-\(w\) moment \(\gg\mathrm{poly}\cdot\) annealed
  interior to the band ⇒ forces a Mudgal-strength barrier or a new condensate
  class.
