# Citation neighborhood (proximity / MCA hubs)

*2026-07-18. Reverse-cite map for hubs most relevant to Proxigap. Not a duplicate of [minimal_reading_list.md](minimal_reading_list.md) (annotated “what to learn”); this file ranks **who cites whom** and what is missing.*

**Method caveat.** Scholar / OpenAlex barely index 2025–26 ePrints. Graph rebuilt from ABF/KKH/BCHKS bibliographies + ePrint search + OpenAlex for Lam–Leung. Semantic Scholar API rate-limited (aborted).

Parent index: [CORPUS.md](CORPUS.md).

---

## Hubs

| Hub | Role for us |
|---|---|
| [BCIKS 2020/654](https://eprint.iacr.org/2020/654) | CA / proximity gaps up to Johnson |
| [Crites–Stewart 2025/2046](https://eprint.iacr.org/2025/2046) | kills capacity CA/MCA conjectures |
| [KKH 2026/782](https://eprint.iacr.org/2026/782) | smooth-subgroup capacity failure + roots-of-unity lemma |
| [BCHKS 2025/2055](https://eprint.iacr.org/2025/2055) (= ECCC [TR25-169](https://eccc.weizmann.ac.il/report/2025/169/)) | Johnson PG \(a\sim n\); Thm 1.9: PG past LDR ⇒ list past Johnson; beyond-J hardness on **additive** domains — not smooth \(\mu_n\) |
| [ABF 2026/680](https://eprint.iacr.org/2026/680) | prize survey / open problems |
| Lam–Leung (math/9511209) | condensate; ~215 OpenAlex citers, almost none FRI |

---

## Ranked by Proxigap interest

### 1. Capacity-kill / reduction (cite BCIKS + each other)

| Paper | Why |
|---|---|
| [Diamond–Gruen 2025/2010](https://eprint.iacr.org/2025/2010) | Independent capacity counterexample via ball-union volumes; rate→0 (≠ KKH smooth \(\mu_n\)) |
| [Kambiré arXiv:2604.09724](https://arxiv.org/abs/2604.09724) | Fleshes Krachun–Kazanin sketch; same additive-combinatorics lane as KKH |
| Crites–Stewart ↔ BCHKS Thm 1.9 | CA/PG past list radius ⇒ list-decoding past Johnson (same polarity as Lean `ListToMCA`); does **not** supply mid-\(W\) \(N_t\) |

### 2. Smooth-domain / MCA past Johnson (closest to kernel)

| Paper | Why |
|---|---|
| [Jo 2026/1432](https://eprint.iacr.org/2026/1432) | MCA past Johnson, \(O(1/n)\) radius — tiny, not prize \(\delta^*\) |
| [Jo 2026/891](https://eprint.iacr.org/2026/891) | Interleaving / curve-decodability stability for MCA |
| [GYXK arXiv:2607.10572](https://arxiv.org/abs/2607.10572) | List counterexamples ⇒ MCA error lower bounds |
| [Haböck 2025/2110](https://eprint.iacr.org/2025/2110) | MCA for RS up to Johnson via GS analysis of BCIKS |
| [Bordage–Chiesa–Guan–Manzur 2025/2051](https://eprint.iacr.org/2025/2051) | Polynomial generators preserve MCA to Johnson |

### 3. FRI soundness after the kill (cite Crites–Stewart / KKH / BCIKS)

| Paper | Why / caveat |
|---|---|
| [Chai–Fan 2026/858](https://eprint.iacr.org/2026/858) | Half-threshold CA; **annealed** list-size \(M\), not quenched \(E_w\) |
| [Chai–Fan 2026/861](https://eprint.iacr.org/2026/861) | Action–orbit; \(\mu_n\) for bad-challenge orbits, not additive energy |
| [SoK 2026/1367](https://eprint.iacr.org/2026/1367) | FRI→Basefold→STIR→WHIR taxonomy; who depends on which conjecture |

### 4. Optimal gaps for other code classes (cite BCIKS; wrong domain)

| Paper | Why / caveat |
|---|---|
| [Goyal–Guruswami 2025/2054](https://eprint.iacr.org/2025/2054) | Subspace-design / **random** RS to capacity — not fixed smooth \(\mu_{2^v}\) |
| [Gao–Cai–Xu–Kan 2025/870](https://eprint.iacr.org/2025/870) | List-decodability ⇒ proximity gaps (black-box); Johnson for punctured/folded |

### 4b. Algorithmic RS list (Nov 2025 wave; not MCA)

| Paper | Why / caveat |
|---|---|
| [Chatterjee–Harsha–Kumar ECCC TR25-170](https://eccc.weizmann.ac.il/report/2025/170/) | Deterministic GS list decoding to agreement \(\sqrt{(k-1)n}\) in \(\mathrm{poly}(n,\log\|F\|)\). Algorithmic derandomization — **does not** raise combinatorial \(\lvert\Lambda\rvert\) / \(N_t\) bounds; irrelevant to mid-\(W\) kernel. Tracked from Veridise CA primer checklist. |

### 5. Protocol / deployment citers of BCIKS

STIR / WHIR (ACFY); [Haböck Basefold 2024/1571](https://eprint.iacr.org/2024/1571); [Zeilberger Khatam 2024/1843](https://eprint.iacr.org/2024/1843); [GKL 2024/1810](https://eprint.iacr.org/2024/1810) (1.5-Johnson MCA); [S-two 2026/532](https://eprint.iacr.org/2026/532) App. A.5; [Fenzi–Sanso 2025/2197](https://eprint.iacr.org/2025/2197).

### 6. Treat skeptically

| Paper | Note |
|---|---|
| [Okamoto 2025/1712](https://eprint.iacr.org/2025/1712) | “Syndrome-Space Lens”; grandiose complete-resolution claims — independent check required |

---

## Condensate hub (Lam–Leung)

~215 OpenAlex citers: cyclotomic polynomials, Fuglede/tiling, Hadamard, group theory. **Almost none** in the RS/FRI lane. Crypto papers that use roots-of-unity combinatorics (KKH, BCHKS §7 lineage) typically prove **new** sum lemmas rather than citing Lam–Leung as a fiber theorem. No citing paper gives prize-regime quenched max-fiber of \(E_w\).

---

## Gap in the graph [NOT FOUND]

Among papers that cite BCIKS / Crites–Stewart / KKH / ABF, **none** do:

- pencil-annealed gas (average over \(\{f_0+\lambda f_1\}\)), or
- word-uniform quenched \(E_w\) max-fiber on smooth \(2\)-power domains.

Neighborhood is dense on **CA/MCA soundness and capacity failures**, sparse on the **condensate+gas kernel**.

---

## Ethereum / FRI-RS PCS

Systems whose prover PCS is FRI/RS (not pure KZG): see [ethereum_fri_pcs.md](ethereum_fri_pcs.md).

Cluster-count / coset-weight kernel (\(N_t\)): see [cluster_count_Nt.md](cluster_count_Nt.md).  
Mixed ensembles / coset normalization / persistent-sector RS: see [lit_sweep3_mixed_coset_subset.md](lit_sweep3_mixed_coset_subset.md).  
Restricted lists on agreement sets \(S\subset\mu_n\): see [lit_sweep4_restricted_list_Z.md](lit_sweep4_restricted_list_Z.md).  
List interior \(\Lambda_{\max}\) vs average: see [lit_sweep5_list_interior_maxfiber.md](lit_sweep5_list_interior_maxfiber.md).  
Structure-plus-remainder **methods** (√q-free gas bound): see [lit_sweep6_structure_remainder_methods.md](lit_sweep6_structure_remainder_methods.md).  
Converged-kernel **energies / joint power sums** on \(\mu_s\): see [lit_sweep7_energy_powersum_kernel.md](lit_sweep7_energy_powersum_kernel.md).
Signed-sum / Littlewood–Offord sign layer on \(\mu_s\): see [lit_sweep10_Littlewood_Offord_signlayer.md](lit_sweep10_Littlewood_Offord_signlayer.md).  
Condensate **counts** + joint sign+fold LO: see [lit_sweep11_condensate_joint_LO.md](lit_sweep11_condensate_joint_LO.md).  
Stepanov / \(E(A)\) collision + claim audit: see [lit_sweep12_Stepanov_E_collision.md](lit_sweep12_Stepanov_E_collision.md).  
Growing-\(w\) monodromy / (V): see [lit_sweep13_growing_w_monodromy_V.md](lit_sweep13_growing_w_monodromy_V.md).  
Diagonal / lacunary / Jacobi faces of \(M_k\): see [lit_sweep14_diagonal_lacunary_Jacobi.md](lit_sweep14_diagonal_lacunary_Jacobi.md).  
Assembly near-orthogonality (FF hypergeometric / Mellin / Gauss angles): see [lit_sweep15_assembly_hypergeometric_Mellin.md](lit_sweep15_assembly_hypergeometric_Mellin.md).
Cross-domain (elliptic curves/modular forms, coding theory, cryptography) sweep for the `R_3` 6th-moment / Target-E gap: see [lit_sweep19_cross_domain_R3_moment.md](lit_sweep19_cross_domain_R3_moment.md) — convergent with `lit_sweep9/11/13/17`, no new lead beats banked `s^{11/3}`.

---

## Short add-on reading order

1. Diamond–Gruen **2010** (vs KKH — different counterexample geometry)
2. Jo **1432** + **891**
3. GG **2054** (capacity *is* achievable — wrong domain class)
4. SoK **1367**
5. Skip Lam–Leung’s NT citation cloud
