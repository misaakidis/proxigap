# Lit sweep: cluster count \(N_t\) / RS+one-row coset weights

*2026-07-18. Adversarial research brief. Object: bound \(N_t\) for an adversarial RS line over smooth \(\mu_n\) (ABF 680 / GG25 line-decodability kernel). Dead ends from prior sweeps (Zhu–Wan, GPP, Lai–Wan, Nguyen, pencil-averaged lists, ∀-word FRI) not re-reported.*

Parent: [CORPUS.md](CORPUS.md). Related: [literature.md](literature.md), [ethereum_fri_pcs.md](ethereum_fri_pcs.md).

**Regime (mandatory).** \(n=2^{21}\), \(k=n/2\), KoalaBear \(p\approx2^{31}\), index \((p-1)/n\approx2^{10}\), challenge field \(q=p^6\approx2^{186}\). Annealed main term \(A(t)=\binom{n}{t}q^{k+1-t}\). Wolfram check: cutoff \(A(t)<1\) at \(t\approx1059856\) (\(q=p^6\)) and \(t\approx1116050\) (base \(p\)); Johnson agreement \(t_J\approx1482910\). Target past cutoff: \(N_t\le\mathrm{poly}(n)\). Any additive error \(\ge\sqrt{q}\) (\(\approx2^{93}\) bits at \(q=p^6\)) or \(\mathrm{poly}(q)\) is **vacuous** there.

---

## Q1 — Coset weights / deep holes / MDS cosets

### Li–Wan — Distance distribution in RS codes (IEEE TIT 2020; arXiv:1806.00152) — [BREAKS]

**Statement.** For standard RS with \(D=\mathbb F_q\), received word from a polynomial \(f\) of degree \(k+m\), asymptotic count \(N(f,r)=\#\{g:\deg g<k,\;f+g\text{ has }r\text{ roots}\}\) with Weil error terms involving \(\sqrt{q}\); nontrivial only for small \(m\) (they note \(m\lesssim\sqrt{q}\)).

**Regime.** (i) Needs \(D=\mathbb F_q\), not \(\mu_n\) of huge index. (ii) Needs low-degree \(f\); our \(f_2\) is an **arbitrary** word, so \(D=\mathrm{RS}_k+\langle f_2\rangle\) is not an evaluation-code coset of a polynomial. (iii) Past annealed cutoff, \(\sqrt{q}\)-errors swamp \(A(t)\ll1\).

### Improved Li–Wan error bounds (arXiv:2205.02277) — [BREAKS]

Same object class; sharper constants, still Weil/\(\sqrt{q}\) and full-field polynomial words.

### Cheng–Murray deep-hole conjecture + successors (Wu–Hong, Li–Wan, Liao, Zhuang–Cheng–Li, Kaipa, Zhang–Wan–Kaipa, …) — [BREAKS]

**Statement.** Classify vectors at **covering radius** (deep holes) of GRS/standard RS; often \(D=\mathbb F_q\) or \(|D|\in\{q,q-1\}\); Kaipa etc. for large \(k\).

**Regime.** Deep holes = **maximum** coset weight / farthest vectors. Our past-cutoff \(N_t\) is a **low-weight** count in a coset of \(\mathrm{RS}_k+\langle f_2\rangle\) (\(\mathrm{wt}\le n-t\) with \(t\) only slightly \(>k\) when \(q=p^6\)). Wrong end of the distribution; wrong domain size; no arbitrary-row extension.

### Bonneau / Davydov–Marcugini–Pambianco (arXiv:2101.12722) — MDS coset weight distributions — [BREAKS] for the bound; [PLAUSIBLE] as bookkeeping

**Statement.** For MDS \([n,k,d]_q\), knowing \(B_v(V)\) for \(v\le d-2\) determines the full coset weight distribution; cosets of weight \(1\) and \(d-1\) have **universal** distributions depending only on \(n,d,q\).

**Regime.** Does not **bound** the low-weight coefficients — it takes them as input. Our \(N_t\) past cutoff **is** those low-weight coefficients for \(D\approx[n,k+1,n-k]\). Universal formulas for \(W=1,d-1\) do not control \(\sum_{w\le n-t}B_w\) at the annealed cutoff for **intermediate** \(W\). Useful as a MacWilliams-style identity layer **after** a low-weight bound exists.

**Proxigap use (2026-07-18).** With \(e_2=0\Rightarrow D\) MDS (B15): B16–B17 universal edges; B21 spectrum collapse for all \(W\le\tau\) (\(N_t\le1\) for \(t\ge k+W+1\)). Remaining open: high-band \(B_{d-W}+\cdots+B_{d-2}\) at annealed edge, and cosets with \(W>\tau\).

### Davydov et al. GDRS weight-2 cosets (arXiv:2605.10594) — [BREAKS]

Doubly-extended RS of length \(q+1\); classification when all weight-2 cosets share a distribution. Wrong length/domain; fixed small coset weight \(2\), not the cutoff window.

### Guruswami–Vardy — deciding deep holes coNP-complete — [VERIFIED] (negative usefulness)

Confirms specific-coset geometry is hard in general; no positive enumerator bound for our \(D\).

### “Würfel” / named RS+one-row coset enumerator at subgroup scale — [NOT FOUND]

No transferable theorem found under that or nearby names for \(\mathrm{RS}_k+\langle f_2\rangle\) on huge-index \(\mu_n\).

---

## Q2 — Concentration of coset weight enumerators

### Bazzi — Weight distribution of cosets of small codes with good dual properties (arXiv:1408.5681; IEEE TIT) — [BREAKS]

**Statement.** For **binary** linear \(Q\) whose dual has large bilateral minimum distance, almost all cosets have weight distribution near binomial; quantitative \(L_\infty/L_1\) decay in dual distance.

**Regime.** Binary; “small codes”; dual bilateral distance. Not \(q\)-ary RS on \(\mu_n\). Exceptional-set geometry ≠ our scalar-degenerate class \(f_2\in\mathbb F\cdot f_1\).

### Almost-all-cosets theorem matched to annealed + priced degenerates for RS+one-row on \(\mu_n\) — [NOT FOUND]

Small-scale census (“random lines = annealed”) has **no** cited quantitative companion whose exceptional set is exactly (or contained in) the scaling-automorphism degenerates.

### MDS “all cosets of weight \(W\) identical” (Bonneau lineage) — [BREAKS] as concentration

Gives equality of distributions within a weight class, not concentration of **all** cosets toward the annealed low-weight enumerator at cutoff.

---

## Q3 — List recovery with structured / affine input lists

### Classical list recovery (Guruswami–Sudan / Rudra / FRS) — [BREAKS]

Input lists \(S_i\subseteq\mathbb F\) of size \(\ell\), independently. On \(\mathcal L\setminus Z\), the **union over \(\gamma\)** of symbols is an affine line of size \(q\) — vacuous list-recovery instance. The structure is **one global \(\gamma\)** correlating all positions; that dialect is not classical list recovery.

### Guruswami–Indyk / rate limits for RS list recovery (e.g. Buffalo “Limits to list decoding RS”) — [BREAKS]

Rate \(\le1/\ell\) barriers for unstructured lists; no pencil/global-\(\gamma\) model.

### FRS/multiplicity “affine subspace of candidates” (GW13, KRZSW, …) — [BREAKS]

Output list lies in a low-dimensional affine space in **message** space — dual polarity to our “input lists along a pencil.” Wrong code family for smooth plain RS.

### Named “list recovery along a pencil” / “affine-correlated input lists” / union-of-lists over one-parameter word families — [NOT FOUND]

(Prior sweep: pencil-**averaged** list sizes also [NOT FOUND]; this sharper structured-input dialect remains [NOT FOUND].)

---

## Q4 — Curves (\(\ell>2\))

### GG25 (ePrint 2025/2054) — curve-decodability Def. 3.1; MCA via \((\ell,\delta,a,\ell n+1)\) — [VERIFIED]

**Statement.** \((\ell,\delta,a,\ell n+1)\) curve-decodable \(\Rightarrow\) \((\ell,\delta,a/q)\) MCA (Thm 3.5). Matches Boneh Q&A (\(Dn+1\) for degree-\(D\) curves). Proves curve-decodability for **subspace-design / random RS**, not smooth plain RS above Johnson.

**Cluster/coset analogue.** No bound on a curve-cluster count “\(\mathrm{RS}_k\) plus \(\ell\) arbitrary rows.” Reduction **consumes** such a bound; does not supply it. [VERIFIED] as relation theorem only.

### BCGM25 (ePrint 2025/2051) — all polynomial generators preserve MCA to Johnson — [VERIFIED]

Generator/MCA toolbox to Johnson; **no** cluster enumerator for adversarial words above Johnson.

### CGHLL26 (S-two 2026/532) App. A — [PLAUSIBLE, PDF pending]

Conjectures on prime-field list/line-decodability; cites KKH. Not a proved cluster bound.

### Locality of curve-decoding (arXiv:2607.08516) — [PLAUSIBLE, pending] / likely [BREAKS] for smooth

Casts curve-decodability as (row-span) LCL property; improves proximity-gap losses for codes where local-property machinery applies (random / subspace-design lineage). No evidence of a smooth-\(\mu_n\) cluster count.

### Curve-analogue of \(N_t\) (count for \(\mathrm{RS}_k+\mathrm{span}\{f_1,\ldots,f_\ell\}\)) — [NOT FOUND]

---

## Q5 — 2026 watch (delta only)

| Item | Flag | Note |
|---|---|---|
| Chai–Fan 2026/861 action–orbit | [CONCURRENT/not peer-reviewed] | Bypasses CA/list/\(N_t\); orbit symmetry on cyclic domain. Sparse unconditional; general → dominance conjecture. Not a coset-weight theorem. Pencil NT side-quest ≠ \(N_t\). |
| Chai–Fan 2026/858 | (prior) | Half-threshold CA; annealed \(M\), not quenched \(N_t\). |
| arXiv:2601.10047 FRS proximity via subspace designs | [BREAKS] | Capacity proximity for **folded** RS; wrong class. |
| arXiv:2605.10594 GDRS coset wt 2 | [BREAKS] | See Q1. |
| arXiv:2607.08516 locality of curve-decoding | [PLAUSIBLE, pending] | See Q4. |
| New result bounding \(N_t\) / RS+one-row low-weight coset enumerator on huge-index \(\mu_n\) | [NOT FOUND] | |
| Mixed word-quenched / challenge-annealed ensemble theorem for smooth RS | [NOT FOUND] | |
| Quenched \(N_x\le O^*(\binom{M-1}{k+1}/q)\) (seed extension, B14) | [NOT FOUND] | 2026-07-18: cofactor \(\phi(z)=A+Bf_2+Cf_1\); Bonneau consumes low weights, does not bound them; GS/generic-RS first moments are wrong ensemble |

---

## Closing

### (i) Top-3 most transferable (still not closes)

1. **GG25 Thm 3.5 / 680 Thm 4.22** — line/curve-decodability \(\Rightarrow\) MCA at **any** \(\delta\) — [VERIFIED]. Explains why \(N_t\) is the only open kernel once list-at-\(\delta+t/n\) is in hand.
2. **Bonneau MDS coset calculus** — [PLAUSIBLE] bookkeeping if a low-weight bound appears; not itself a bound.
3. **Li–Wan distance distribution** — closest named “count agreements in an RS coset,” but [BREAKS] on domain, polynomial word, and \(\sqrt{q}\) error.

### (ii) First-class [NOT FOUND] list

- Specific-coset low-weight bound for \(\mathrm{RS}_k+\langle f_2\rangle\) on huge-index \(\mu_n\) with error \(o(1)\) past annealed cutoff.
- Almost-all-cosets concentration toward \(A(t)\) with exceptional set ⊆ priced degenerates \(f_2\in\mathbb F\cdot f_1\).
- List recovery / value-distribution theorem for **globally \(\gamma\)-correlated** affine input lists (pencil-structured).
- Curve-cluster enumerator for \(\mathrm{RS}_k+\mathrm{span}\{f_0,\ldots,f_\ell\}\).
- Peer-reviewed 2026 theorem that bounds \(N_t\) (861 does not).

### (iii) Agent synthesis — most promising proof route for coset form (c)

*Not a citation.* Attack \(N_t\) as the **low-weight enumerator of one adversarial coset** of \(D=\mathrm{RS}_k+\langle f_2\rangle\) on \(\mu_n\), past the annealed cutoff where \(A(t)\ll1\). Avoid Weil/character-sum main lemmas (vacuous at \(q=p^6\)). Prefer: (1) exact combinatorial identities on agreement sets / locator prefixes (rs-mca-style pigeonhole already prices **list** floors; lift to **union-over-\(\gamma\)** with a collision or rigidity lemma that kills extra \(\gamma\)-clusters unless \(f_2\) is scalar); (2) fold/descent: show \(N_t\) is controlled by a condensate sector invariant under FRI plus a gas sector empty on average or per-field; (3) only after a true low-weight bound, invoke Bonneau to fill the rest of the coset spectrum. Rank (1) highest for a worst-case theorem; (2) highest for a FRI-native / prize-adjacent weakening. Do not expect deep-hole or full-field Li–Wan technology to transfer.
