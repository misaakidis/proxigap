# LANE S — SCOUT. "Is this already in the corpus?"

*Memory file of the scout lane. Read-and-search only; no experiments, no enumeration, no commits.
Writes only here. Opened 2026-09-20.* **The prize is not proved.**

## S0. The method: the fold test, run twice

From `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` §222 and §223, the two audits that caught
re-derivations. §222: *"before proving, ask which object of NS1001/NS1003/O026 the statement becomes
after the fold."* §223 refines it: *"The fold test should therefore be run twice — once through the
fold (row space, blocks, conductor `h`) and once through the place (archimedean face: sine products,
hump areas, `L^2`/Euclidean geometry, Galois averages)."*

Pass 1 — **through the fold**: position space → row space; holes → blocks; period `M` → conductor `h`;
profiles → records; locator → indicator in `𝔽_2[ℤ/h]`; clique → coset of `μ_{M/2^t}`.
Pass 2 — **at the archimedean place**: → sine product `Φ`, hump areas, `‖·‖^2 = \mathrm{mean}_σ|σ(x)|^2`
(Galois average = Euclidean norm of the coefficient vector), energies, constant-modulus data, field descent.

**Coverage warning, standing.** `proxigap-corpus` `coverage`: 2026-09-14 **12.2%** of 222 commits cited;
2026-09-07 45.3%; 2026-08-31 7.7%; 2026-08-24 **2.4%**; 2026-08-17 21.7%; 2026-08-10 9.9%;
2026-08-03 **2.0%**; 2026-07-27 **2.0%**; 2026-07-20 **1.3%**; 2026-07-13 **1.5%**. The MCP marks
2026-08-24, 2026-08-03, 2026-07-27, 2026-07-20, 2026-07-13 `sampled_not_swept`: *"In a sampled stretch,
absence of a result means UNSEARCHED, not absent."* Domains: `D.coding` 314 claims, `D.cyclotomic` 112,
`D.padic` 101, `D.combinatorics` 79, `D.lattice` 47 — the satellite domains are lightly covered.
**§205–§224 sit in the thinnest recent bucket.** A "not found" from me on an August-or-earlier
statement is *unsearched*, not *absent*, and I say which it is.

---

## S1. Concordance

Columns: **object** | **where** | **one-line statement (corpus wording where quoted)** | **coordinate system**.
Abbreviations: O = `notes/PRIZE_PROOF_O026_20260902.md`; N1 = `notes/PRIZE_PROOF_NS1001_20260906.md`;
N3 = `notes/PRIZE_PROOF_NS1003_20260907.md`; ORTH = `notes/THE_ORTHOCENTRE_THEOREM_20260918.md`;
LG/LA/LC/LI = `notes/lanes/LANE_*.md`.

### S1.1 The fold, the ruler, the spectral gap

| object | where | statement | coordinates |
|---|---|---|---|
| **shell closure / spectral-gap theorem** — *the strongest banked form* | **N3 §65** | *"`\hat f(i) = 0 ⟹ \hat f(bi) = 0` for every odd `b`; the zero set of `\hat f` is a union of `2`-adic shells `\{i : v_2(i) = s\}`"*; `a` consecutive vanishing frequencies force period `n/2^{⌊\log_2a⌋}`. Five lines, every `ℚ`-valued `f`, every window | Fourier on `ℤ/2^m`, characteristic 0 |
| same, over `𝔽_{p^f}` | N3 §66 | Frobenius closure: the exact number of levels the field loses, three residue classes | finite field |
| §65(c): why (K) is different | N3 §65(c) | mod `𝔭` the propagation lands on `σ_b^{-1}𝔭` | ramified prime |
| **the ruler** `g(d) = 2^{v_2(d)}` | ORTH §143, §151; O :465, :872 | depth of a chord `1−ζ^d`; archimedean partner `\|1−ζ^d\| = 2\sin(πd/h)` | position space |
| ruler identity in the chain ring | ORTH §221.1 | `1 + z^d = u^{2^{v_2(d)}}(\text{unit})` | `𝔽_2[ℤ/h]` |
| **power-sum ruler** | ORTH §168 Cor | `T` is a union of cosets of `μ_{2^s}` `⟺ p_{2^i}(T)=0`, `i = 0..s−1` — one power sum per fold | position space |
| window theorem | ORTH §192 | a run of vanishing records longer than twice its head forces "islands plus cliques"; (R) at every rung `2M/3 < a ≤ M`, no hypothesis on `T` | position space |
| **depth `=` fold** | ORTH §221.1 | `v_u(1_A) ≥ M − 2^t ⟺ A` is `μ_{M/2^t}`-invariant | `𝔽_2[ℤ/h]`, clique profiles |
| two-point depth law (the *record* analogue) | **N3 §68** | `2 \mid e_j(T) ⟺ v_2(j+1) + v_2(a−b) ≥ \log_2h + 1` | records |
| fold = second moment; moment tower = fold tower | N3 §49(c) | `p_2 = e_1(2T)`; `‖p_r‖^2 = ½Σ_v(m_v−m_{v+h})^2` | archimedean |
| fold is the norm of the Kummer step | N3 §120 | `E_T(X)E_T(−X)`; forgets the section in one step | tower |
| depth-`d` butterfly | N3 §42 | `E_T(X) = ∏_{c<2^d}E_{V_c}(ζ^cX)`, mass conserved, every part fold-injective | tower |

### S1.2 Vanishing sums of roots of unity (Mann, Conway–Jones, Lam–Leung)

| object | where | statement | coordinates |
|---|---|---|---|
| **citation audit — read this first** | `notes/audit_refs_listdecoding.md` §2 | *"for `n = 2^v`, what Lam–Leung give is: every vanishing sum has EVEN WEIGHT. That is a weight statement, not a structure statement."* The *structural* claim ("an ℕ-combination of antipodal pairs") is **stronger than Lam–Leung** and the corpus has its own four-line proof (§2.3). `Proxigap/CharZeroGeneral.lean` does **not** depend on Lam–Leung `[VERIFIED by grep]` | citation hygiene |
| Lam–Leung at `p = 2`, the complete answer at `v = ∞` | `notes/BRIEFING_FOR_A_NEW_AGENT_20260917.md` :155, :340 | `Σ N_cζ^c = 0` **iff** `N_c = N_{c+h}`; forces `A_j^V ≡ 0` in `𝔽_2[x]/(x^h−1)` as a *necessary* condition | group algebra |
| the open form | same, :160, :426 | *"a quantitative Lam–Leung"* — Lam–Leung is complete **only at `v = ∞`** | valuation |
| safety(1) / the point cloud is never balanced | N3 §38(c), §49(a) | fold-injective `T` never has `e_1 = 0` (Lam–Leung) | archimedean + algebraic |
| `\|c\| ≤ 4` for the finer layer | **O §139** | the finer layer closes over the ring: Lam–Leung forces the pair-free part of `T''` to have **at most two points** | ring / descent |
| the valuation method, `(0,2)` minor | O §149 | the `(0,2)` minor identity on the augmented twist with vanishing first power sum | Plücker / records |
| **(K1) *is* a vanishing sum of roots of unity** | **N3 §124** | the Walsh coefficients of §123 are the roots `ζ^{σ(S)}` themselves, so every record is a subset sum | flip cube / Walsh |
| census of a two-term line `= 3^{N/2}` (distinct subset sums) | N3 §31, :150, :512 | *"`\#\{\text{distinct subset sums of }μ_N\} = 3^{N/2}`"* — both halves of the prize are one count | subset sums |
| Conway–Jones: where it is and is **not** used | `notes/alon_bourgain_read_in_full.md` :33 | `[CORRECTION TO THE SWEEP]` *"Mann is never cited, and Conway–Jones is **not** used for Theorem 3.1"* | literature audit |
| Conway–Jones count `= 0` at 2-power `n` | `notes/archimedean_smart_sharpening.md` :189; `notes/baker_fixed_embedding.md` :93 | the subspace/S-unit count is the Conway–Jones vanishing-sum count, zero for 2-power `n` | char 0 |
| the Mann count (degenerate/non-degenerate dichotomy) | `notes/BC_GEOMETRY_20260814.md` :70 | stated there; **2026-08-10 bucket, 9.9% cited — treat as lightly swept** | geometry |

### S1.3 The group algebra `𝔽_2[ℤ/h]` (chain ring, radical filtration, uniserial, rank)

| object | where | statement | coordinates |
|---|---|---|---|
| **radical filtration `=` the digits** | **N3 §116(a)** | the Hopf reading; `Λ`'s antipode `=` complement identity | `𝔽_2[ℤ/h]` |
| uniserial cyclic modules, Loewy layers | **N3 §110(g)** | first rung `=` uniserial cyclic `𝔽_2[G]`-module of length `h/8+1` (proved at `d = h/2`, measured at `d = h/4`) | displacement calculus |
| chain ring, normal form `u^j·(\text{unit})` | N3 §64, §122 | Dirichlet sums in `𝔽_2[ℤ/h]`; exact value `z^{h−4}(1+z^2)`; `Ψ(a,B) = u^{M−2}[M+2a]·(\text{unit})` | `R = 𝔽_2[u]/(u^h)` |
| the two remaining kernel laws; **rank `≤ h/8 + 2`** | **N3 §67** | reflection is `R_H = 0`, pairing is translation by `h/2` | chain ring |
| depth-2 sections are a subspace of codim `h/8+2` | N3 §63 | | chain ring |
| chain ring stated as such | `notes/JORDAN_AND_PENCIL_20260917.md` :18; `notes/MASS_LAW_FROM_THE_UNIT_20260916.md` :15 | `𝔽_2[x]/(x^h−1) = 𝔽_2[w]/(w^h)`, `w = 1+x` | group ring |
| **literature verdict** | `notes/LITREVIEW_physics_20260831.md` :80–:83, :160, :532 | depth `=` **Jennings/Loewy radical filtration** (Jennings 1941); chain ideal `(z^D)` `=` repeated-root cyclic code (CMSvS 1991, van Lint 1991); subgroup-norm ideal `z^{h−2^t}` `=` relative norm/trace element. Coset classification marked **🔴 "Known in substance"** | modular rep theory |
| the carry law, half-arc form | **N3 §55** | `4 \mid e_j(T) ⟺ Σ_{S:ΣS \bmod n ∈ [0,h)}u^{ΣS} ≡ u^{h/2}Σ_{(S_1,S_2)}u^{(ΣS_1+ΣS_2)/2}` in `𝔽_2[ℤ/h]` | half-arc shadows |
| the escape-digit law; the fold is a ring homomorphism; **three-term carry** | **O §38** | (F) fold stability; (R) dual numbers `R_{2h} = R_h[W]/(W^2)`; `a_k/2 ≡ m_k/2 + \mathrm{wrap}_k + L(ε̂)_k \bmod 2`; the wrap is `Q \bmod (2, x^h+1) = [⌊σ/h⌋ \text{ odd}]` | `(ℤ/4)[x]/(x^{2h}−1)` |
| **the cocycle ratio** | **O §39** | the first two digits of the antipodal law, up to exceptional depths | parity halves |
| twisted sampler coboundary | **O §56** | the lift operator `L` is the sampler coboundary `1 + σ_3` twisted by `(e_2+1) + e_1F`; **no universal orbit certificate** `[P+M]` | group ring |
| kernel in closed form; twisted cocycle | O §41, §42 | generators, carries, product carry; fibres, a core, and the twisted cocycle | kernel |

### S1.4 Polyphase / block rank and self-piercing

| object | where | statement | coordinates |
|---|---|---|---|
| **self-pierced `⟺` dependence** | **O §137(a)** | coset-free set is self-pierced iff a lacunary polynomial vanishes on the points it lacks; any `q+1` coset interpolants are dependent | row space |
| `[X]` on §137(c) | **O §138** | coset-free self-pierced sets **do** exist (unions of half-cosets); the block matrix factors through **two MDS codes**; the two-code criterion §138(b): `Σ_{ψ≠0}\|S_i\| ≥ M+1` | row space |
| **polyphase rank `≤ q`** | **O §144(b)** | level-`k` unions; the full-block record gap; §144(c) (A1′) as a rank statement | polyphase |
| level-`k` twist forced only under rank one | **N1 §5** | *"a quadratic pencil forces a level-`k` twist only if its `2^k` polyphase residues mod `q` have rank one"*; at level 2 no 4-point twist is forced | polyphase mod `q` |
| the block theorem | **O §136** | for a word on one residue class mod `M` at rung `M+1`, the certificate is a function of the periodic part unless the twist's record blocks are linearly dependent — **field-independent** | blocks |
| the block theorem for every census-bearing word | O §150 | rank-one pattern word with arbitrary row direction | blocks |
| Plücker coordinates of the descended set | O §141, §142 | pierced by a half-coset twist iff one `2×2` minor of the even/odd record matrix of `T'' ⊆ μ_{2N}` vanishes | Plücker |
| full spark at prime-power order | O §105 | the joint-depth law `[P]+[finite]` | spark |
| the row rung | N3 §78, §79 | a set with the `2`-adic difference profile of an interval is full-spark; a fold is interval-like iff `2`-adically balanced at every level, complement-dual | row side |
| DFT minors are rectangular Schur functions | **N3 §77** | `(TOE)`'s minors are `s_{((q+1)^j)}(ζ^S)` | Schur / DFT |
| flatness (position-space form of §137(a)) | ORTH §219.1 | the locator constant on a virtual clique | position space |

### S1.5 Pencils of block locators, (SPLIT), the fold theorems

| object | where | statement | coordinates |
|---|---|---|---|
| **(SPLIT), original** | **O §121(c)** | *"For a two-generated module `\{Au_1 + Bu_2\}` of degree-`t` polynomials with `\gcd(u_1,u_2)=1`, bound the number of monic members that split completely over `μ_n`"* | module |
| targeting (SPLIT): apolarity | O §122 | apolarity names the pair; the code's distance is the bracket; the energy-defect theorem | binary forms |
| **block-locator pencil ⟹ full fibres of one rational function** | **N1 §15(b)** | if the block locators of a family lie in one pencil, the blocks are the full fibres of **one rational function of degree `M`**; names `(SPLIT)`: *"how many members of a pencil of degree-`M` polynomials split completely over `μ_n`?"* — degree count leaves room for `n/M = 128` | blocks |
| `M = 2` settled | N1 §15(c) | Lang / Ihara–Serre–Tate with Beukers–Smyth (`126 > 88`) | torsion points |
| general `M` short by `≈ 1.4` | N1 §15(d) | closed for full fibres only later, by Theorem R | degree count |
| **the two-place coupling** | **N1 §16** | for blocks in one pencil the `2`-adic distance profiles satisfy `P_{B_j}(x) − P_{B_j}(x')` independent of `j`; archimedean shadow = equality of chord-product ratios across blocks; *"both places are available here, unlike at the finite place of the prize field"* | both places |
| block rigidity symbolically | N1 §19 | blocks are fibres of one degree-`M` rational function; the half-polygon locator | symbolic |
| the affine branch is the self-reciprocal pencil | N1 §20 | when block products are distinct | reciprocity |
| **Theorem R (the fold is the only rich pencil)** | **ORTH §183** | block rigidity by the half-turn descent; the correspondence curve of a rich pencil *is* the geometric series; needs **14 fibres**, Newton polygon + a torsion-point theorem | position space |
| four fibres + `ψ_3`-equivariance | ORTH §193 | a transverse pencil with four polygon fibres is the fold | equivariance |
| **Theorem `R^{rel}`** | ORTH §222.1, §206.3 | `ψ` of degree `m = M/k` with `p` full polygon fibres each inside a fibre of `X^M`; `p ≥ 2k ⟹ ψ(ωx) = ψ(x)`. **§223: classical as a statement (Lüroth, §208.1); new as an *effective* form** | relative, `⟨any⟩` |
| the Galois correspondence behind all of them | ORTH §208.1, §223.2(ii) | *"every proved fold statement in the chain is an effective form of it, and the thresholds (`14` fibres, four fibres, `2k` relative fibres) are three prices for the same conclusion"* | `ℂ(x)/ℂ(x^n+x^{-n})` |
| pencil descent | O §126 | a rung-`a` pencil is two rung-`a/2` pencils on its pair-base sharing the certificate, twisted by the pair-free part | descent |
| null sets, cliques, quotient criterion | N1 §11–§14 | divided differences and monochromatic cliques; relative to a null `(k+1)`-set the colouring is a pencil of degree `≤ t+a−2` | colouring |

### S1.6 The archimedean face

| object | where | statement | coordinates |
|---|---|---|---|
| **the archimedean face of a record** | **N3 §32** | the Galois average of `\|e_j\|^2` is an exact combinatorial energy, `\log`-free and enumeration-free | Galois average |
| **`L^2` = Euclidean** | **N3 §47** | *"Parseval **is** the ramified residue"*; `‖x‖^2 := \mathrm{mean}_c\|σ_c(x)\|^2 = Σ_ix_i^2` — the Galois average is the Euclidean norm of the coefficient vector | `ℤ[ζ_n] = ℤ^h` |
| **the extremal sine product** | **N3 §48(a)** | `Φ(φ) = ∏_t\sin\frac{φ−θ_t}2`, real, *"extremal for the zero count — the maximum a degree-`d` real trigonometric polynomial can have"*, with `e_{k−j}(T) = ±c\,\widehatΦ(j−k/2)`. **Core problem, geometric form:** *"An extremal sine product whose zeros are `2`-power roots of unity, no two antipodal, has full Fourier support"* | circle |
| **hump areas** | **N3 §48(b)** | the middle coefficient is an alternating sum of hump areas; *"the coset is the unique configuration making the hump areas equal"* — the enemy is equal humps | circle |
| the third value identity | N3 §48(d) | `[P]+[T]`; **untried on flatness** (ORTH §224 says so) | `L^2` |
| three centres of gravity; the bell; **energies** | **N3 §49** | log-landscape balanced exactly always (Jensen, Mahler measure 1) — the wrong quantity; point cloud never balanced; signed wave balanced iff `e_{k/2} = 0`. §49(d): **`‖e_j‖^2 = R_j − R'_j = ½Σ_v(N_j(v)−N_j(v+h))^2`**, the antipodal imbalance of the `j`-th mass distribution; total wave energy `W(T) = Σ_j‖e_j‖^2 = 2^k + Σ_{l≥2}2^{k−2l}(D_l − D'_l)` with `D_l, D'_l` the numbers of **disjoint** equal-sum / antipodal-sum pairs of `l`-subsets; coset has `W = 2`; `[M]` `W(T) ≥ 2^{k−1}`. §49(f): **`ℤ[ζ_{2^m}]` is cubic — there is no hidden geometry over `\barℚ`** | archimedean / lattice |
| additive energy = fourth moment | N3 §40 | `Σ_c\|σ_c(p_1)\|^4 = H·E(T)`; safety(4): mass of an exact zero of `e_4` is at most 57 | moments |
| **field descent** | **N3 §45** | Schmidt's theorem (JAMS 1999; LNM 1797); *"field descent consumes exactly the constant-modulus datum"*. `[X]` **§44(c)(ii)'s "precisely the regime field descent was built for" is retracted**; it does **not** apply to the `\min(p,q) ≥ 4` two-term cases | constant modulus |
| constant-modulus form marked `[X]` | N3 §42(g) (at :805–:808) | *"It is `N_V` itself that must be pinned, not merely its modulus profile."* `[X]` for the constant-modulus form | modulus profile |
| the constant-modulus obstruction is a **finite difference-set list** | N3 §50(e) | `⟨3⟩`-invariance of the modulus profile; relative difference sets of the Turyn–Schmidt school; up to affine equivalence `[0], [0,2], [0,1,3]` at `N = 8` | difference sets |
| half-arc functional / half-plane functional | N3 §51(a), §55(b) | the idiom "an arc indicator weighting a group-algebra element of `𝔽_2[ℤ/h]`"; equality case is the coset | `𝔽_2[ℤ/h]` |
| the uncertainty principle | N3 §50 | (K1) is "Chebotarev at prime-power order"; Chebotarev's minor theorem **is** Tao's `\|\mathrm{supp}f\| + \|\mathrm{supp}\hat f\| ≥ p+1`; **false** at 2-power order (the combs violate it), **restored on the fold-injective locus** | uncertainty |
| the archimedean constraints; flatness | O §75 | a mean identity, safety at rung 2, a second proof of §73, and flatness | archimedean |
| arc lemma | O §88 | local safety at every conductor; *why compression is not a proof route* | arcs |
| the trigonometric picture | O §91 | inscribed triangles with reciprocal resultants, silver and golden; elementary parity proof of the digit-1 kills | trigonometry |
| the even-arc lemma / arc law | ORTH §219.3, §220 | parity at the archimedean place; `Σ_sz^{δ(s)}Ψ_s = 0` in `𝔽_2[ℤ/M]`. §223: **real form is N3 §48(a), credit it**; the *idiom* is N3 §51(a)/§55(b); the **parity** is what is new | both |

### S1.7 Censuses

| object | where | statement | coordinates |
|---|---|---|---|
| **five-set identity / five-set pencil** | **O §162(b)** | for any five points (any field, no polygon needed), `C_F = A_F(X^2) + XB_F(X^2)`; the best quadratic design at layer 2. **Extremal census at 8193** | layer 2 |
| the known census figure | ORTH §208.5 `[X]`, LA A5.3 | `[X]` on `2.62 C_1`: **the known census is `2.74 C_1`**, margin factor `4.85` (chain note §3). ORTH :697 records `1.35\binom{128}{62}` = `124.515` bits, margin `2.34` bits | census |
| **`π`-pencil** | **O §164** | `[X]` on §163(b)'s Cauchy–Schwarz reduction; corrected layer-2 residue; explicit moment inequality. **Open audit flag (lanes README, A9.3):** §164(a)'s "`π`-pencil second at `0.94`" may be its layer 2 alone; if it sits on its own main family the `π`-pencil is the known extremal line (`≈ 4 C_1`) | layer 2 |
| **ideal pencils, the `μ`-curve, hubs** | **O §167** | pencil with kernel `q·𝔽[Y]_{≤60}`; forced twists at all layers are the pair-free subsets of the 256 curve points whose product returns to the hub; the certificate is a class modulo the kernel | `μ`-curve |
| ideal pencil census as subset-product ratios | ORTH §213 | `γ ↔ ∏_{y∈J'}\frac{z−y}{z'−y}` — the census of an ideal pencil is the number of distinct subset-product ratios (O §167's product) | coding frame |
| non-ideal pencils; degenerate loci | O §168 | every pair part `S` induces a small pencil on the twist space; self-similar census | pencils |
| the shift recursion | O §169, §170 | exact anti-concentration for linear captures; layer-1 census as polygon roots of a quadratic; Möbius rigidity of the record ratio; **where the recursion stops** | recursion |
| layer-1 census is a Littlewood–Offord problem | O §163 | `[X]` on §146(a)'s "harmless" | LO |
| (L2) for the second record | O §153, §154 | quadratic Littlewood–Offord; the energy bound closes it (fourth moment of the embeddings) | LO / energy |
| the layer theorem, effectivity form | O §161 | census at 8193 `≤ Σ_j(\text{pair parts of size }6…)` | layers |
| signed relation counts at `n = 128` | O §171 | `[D]`, `λ(s) = (y_1−s)/(y_2−s)` modulo a 61-bit prime | counting |
| the periodic side of O2, closed | O §116 | the lines every periodic set pierces, the Galois shells, ground truth at conductor 16 | periodic |
| the constant of Step B | ORTH §210(iv), §217(c) | how many moving bases one ideal line can carry (**hubs, O §167**) — *"the one place where the conjectured answer can fail"* | Step B |

### S1.8 (★′) and the TIV lattice statements

| object | where | statement | coordinates |
|---|---|---|---|
| **(★′)** | **O §157** | the attack at 8192 on a generic-absence lattice statement: no box vector in an explicit **84-dimensional** lattice; generic with 61 bits of margin; box `2^{193.6}` | ideal lattice |
| (★′) as a cube packing | ORTH §140(iii) | two centres of gravity give the same `γ` iff a box vector lies in `Λ_g` | lattice packing |
| the cost | ORTH §197, §214 | a computation `≈ 2^{55}` nodes (`[X]` on `2^{54}`→`2^{39}` by a Hölder cut in §214), **to be run only on request** | enumeration |
| **TIV at rung 3 is a theorem** | **O §101** | three power sums of a pair-free set equidistribute over the subgroup, by Bourgain–Glibichuk–Konyagin and Bourgain's Mordell estimate | exponential sums |
| TIV improved by the geometry | O §102 | two error sources (shadow, signs); explicit constants for `h > \sqrt p` | geometry |
| **the audit: where TIV does *not* reach** | **O §103** | the prize's residue is the rung-1 class product, and it lives in the sparse regime where §§101–102 do not reach | sparse regime |
| TIV-freeness structurally | O §104 | the residue at the arena is a short-vector statement in one prime ideal lattice; **the only certificate is Minkowski's** | Minkowski |
| the modular residue identified | O §113 | `1 + \#\mathrm{TIV} = (3^L + 2L\mathrm{Tr}_{K/ℚ}(u_0))/p`, `u_0` a unit of the Gauss-period field | Gauss periods |
| per-prime decision | O §107 | BabyBear, KoalaBear, Goldilocks are TIV-free at their arena rank; **the 256-bit prize fields stay open at rank 128** | deployed fields |
| the prize is (R)+(K)+`Δ`+(★′) | ORTH §187(?)/:2819 | *"So the prize is: **(R) `+` (K) `+` "`Δ(ℓ) ≥ 0.170` for every line" `+` (★′)**"* | chain |
| O1/O2/O3 | `PRIZE_GRAPH.md` :190–:192 | O1 safety(3) **closed** in the ℤ-form (O §79 at 2-powers, §86 at every `p^a`); O2 closed form at O §109; **O3 cleanness/TIV at the named prime identified but OPEN** | graph |
| `K.lattice.tiv_is_an_ntru_object` | MCP `negative_ledger` / `ask` | **SUPERSEDED** by `K.lattice.ring_sis_not_ntru` — never cite the NTRU framing | ledger |
| `K.coding.margin_17_5_bits` | MCP `ask` | **REFUTED** — "the census margin at the prize instance is 17.5 bits" may **not** be used as support | ledger |

---

## S2. The five statements of §205–§224 I would most expect to be banked somewhere not yet checked

§222 searched: N1 §15–§16; N3 §64–§68, §110, §116, §122; O §137–§138, §144; the MCP.
§223 searched: N3 §48, §51(a), §55(b), §54–§55, §67, §110(g); O §137(d), §138(b)(c), §144(b).
**Never searched by either audit:** O §38–§39, §41–§42, §56, §75, §88, §91, §105, §127, §147, §149, §153–§154,
§158–§171; N3 §32, §34, §40, §47, §49, §77–§82, §91, §123–§126; N1 §5, §11–§14; the lane files; and the whole
2026-07/2026-08 `sampled_not_swept` stretch.

### 1. §221.2 — the carry as a `1`-cocycle, and the conjugation formula. **Expect: already banked, twice.**
§223's table says *"the Galois-position carry `⌊gs/n'⌋` was not found | **stands** (name collision to note)"* —
but it only compared against N3 §54–§55.
- **`notes/lanes/LANE_G_GEOMETRY.md` G8** (2026-09-20, same lane system): *"`κ(k,l) = ⌊(k+l)/M⌋` — **the monodromy
  of the fold is the carry cocycle** of `0 → ℤ → ℤ → ℤ/M → 0`"*, with the holonomy `D(ω)`, `ω = ζ_n^{n'}`, and the
  residual gauge group `μ_M`. The lanes README already logs it as a round-1 result: *"holonomy `=` carry cocycle (G8)"*.
  Same cocycle, position space instead of Galois-orbit space.
- **O §38** carries the same floor: the wrap is proved to be `Q \bmod (2, x^h+1) = [⌊σ/h⌋ \text{ odd}]`, i.e. the
  crossing number; **O §39 is literally "THE COCYCLE RATIO"**; **O §56** identifies the lift operator as *"the sampler
  coboundary `1 + σ_3` twisted by `(e_2+1) + e_1F`"* and closes with *"**no universal orbit certificate**"* `[P+M]` —
  a fence §221.3's minor reduction should be read against. **Where to look: LANE_G G8; O §38(W), §39, §41–§42, §56.**

### 2. §224.2–§224.4 — the energy identity and the `E_k`/`R_k` counts. **Expect: banked in N3 §49(d).**
§224 cites N3 §32, §47, §48(c) and stops. But §49(d) states *"`‖e_j‖^2 = R_j − R'_j = ½Σ_v(N_j(v)−N_j(v+h))^2` is the
**antipodal imbalance of the `j`-th mass distribution** `N_j`"* — which is §224.2's `‖e_j‖^2 = A_j(0) − A_j(n/2)` in
the corpus's own notation — and defines *"`D_l`, `D'_l` the numbers of **disjoint** equal-sum / antipodal-sum pairs of
`l`-subsets"*, which is §224.4's `E_k` / `R_k` verbatim, inside the closed form `W(T) = 2^k + Σ_{l≥2}2^{k−2l}(D_l−D'_l)`.
§49(d) even records *"the `l = 1` term is **exactly zero by fold-injectivity**"*. The "far from Sidon" corollary is the
same shape as **O §127(c)**'s range *"from `u^r` (Sidon-like sets) to `u^{2r−1}` (progressions)"*, where the corpus
already says *"the middle records are governed by the additive energy of the pair-free part"*.
**What may genuinely survive:** the *modulus symmetry* `e_j\bar e_j = e_{M−j}\bar e_{M−j}` itself, which is a flatness
consequence, not a general identity. **Where to look: N3 §49(d), §34(f), §40; O §127(c).**

### 3. §211 — "the census is a line cut by the secant hyperplanes of `128` points on a rational normal curve."
**Expect: banked, in a poorly-swept stretch.** The whole frame exists in the 2026-08-13/16 geometry cluster:
`notes/GEOMETRY_BRAINSTORM_DECISIVE_20260814.md` :16 (*"members are the **t-secant flats of `n` marked points on the
rational normal curve**"*, with a dictionary row *"`δ`, `t = ⌊δn⌋` | secant order | which secant variety `σ_t` of the
packet we test membership of"*); `notes/FROM_SCRATCH_GEOMETRY_20260813.md` :49–:62 (*"quantify the secant
non-genericity of 2-power torsion packets on the rational normal curve"*); `notes/BC_GEOMETRY_20260814.md` :6, :18, :29;
`notes/FLAT_LATTICE_20260814.md` :31, :107 (osculating flats); `notes/ORCH_the_square_root_point.md` §2;
`notes/BRAINSTORM_five_lenses_20260813.md` §5 (Cayley–Bacharach rigidity); and
`notes/CHECK_MMP_SINGULARITIES_20260816.md` :18 records *"**R95 identified `Syn_t` as secants of the rational normal
curve**"*. Coverage for those buckets is 9.9% (2026-08-10) and 21.7% (2026-08-17), with 2026-08-03 at 2.0% and
`sampled_not_swept` — so the MCP will *not* find this for you; grep will.
**Where to look: the six notes above, plus `notes/LITREVIEW_PROMPT_20260814.md` :56–:57 and
`notes/LITREVIEW_20260814_claims_CA_to_CF.md` :251, :265 for what the literature sweep already concluded.**

### 4. §211/§213 — interleaved decoding and the "product code with a Fourier-twisted metric" frame.
**Expect: partly banked in the descent/rs-mca material.** `notes/descent_certificate_roadmap.md` :126–:150 already
derives *"the descent target for general words is the **2-interleaved RS code at level `n/2`** — exactly the
interleaved-list objects of the rs-mca [harness]"*, with an interleaved-agreement indicator
`2·\mathbf1\{A(y)=B(y)=0\}` and the observation that *"the condensate lives in the interleaved sector, as the structure
predicts"*. `notes/deployment_reachability_amortization.md` :62, :122 and
`notes/cluster_count_covered_cells_degree_stratified.md` :243–:274 price interleaved MCA (680 Thm 4.7 makes it free)
and record the `r`-fold Lemma-2.10 cost. **Not found** anywhere: the words "Metzner" or "Kapturowski" — that specific
radius `d'−2` appears only in ORTH §211 and `notes/HANDOFF_20260920_LANES.md`, so the *identification with
Metzner–Kapturowski* looks genuinely new; the *interleaved frame* does not.
**Where to look: `notes/descent_certificate_roadmap.md`, `notes/coding_reframe.md`, `notes/rs-mca/`,
`notes/deployment_reachability_amortization.md`; and LANE_I for what the coding lane has already re-derived.**

### 5. §224.1 / §219.2 — the constant-modulus datum (`\|σ(κ)\| = 1` for every `σ`) as the input field descent wants.
**Expect: the corpus has already fenced this, with an `[X]`.** §224 ends *"§45's field descent, whose hypothesis is
precisely a **constant modulus datum** — which item 1 now supplies"*, as an untried next step. But **N3 §42(g)** (at
:805–:808) marks exactly this `[X]`: *"It is `N_V` itself that must be pinned, not merely its modulus profile"* —
*"`[X]` for the constant-modulus form"*; **N3 §45(b)** retracts §44(c)(ii)'s *"precisely the regime field descent was
built for"* and concludes *"Therefore Schmidt's field descent does not apply to the `\min(p,q) ≥ 4` two-term cases"*;
and **N3 §50(e)** reduces the obstruction to *a finite difference-set list* (`⟨3⟩`-invariance of the modulus profile;
`[0], [0,2], [0,1,3]` at `N = 8`). §224's datum is a *different* constant-modulus statement (about `κ`, not `N_V`), so
this may not be a duplicate — but it must be stated against those three fences, not as a fresh opening.
**Where to look: N3 §42(g), §44(c)(ii), §45, §46, §50(e).**

### Also worth a check before anyone claims them
- §216's `δ^* = (1−ρ) − 1/[G:H^*] − 1/n = ½ − 1/128 − 1/2^{20}`: check `notes/degree_capacity_dichotomy.md` and the
  2026-08 "answer point" rounds; **not yet searched by me**.
- §215's *"the program is about a pair (code, symmetry group)"* and the secant-variety census for any linear code:
  same 2026-08 geometry cluster as item 3.
- §206's *"what the rank cannot see: padding"*: compare **N1 §5** (level-`k` polyphase rank one) and **O §143** (unaligned
  sets, pierced iff the completion by the defect is pierced at rung `M+1−m`) before calling padding/core new.

---

## S4. Fold test on the §226 draft (geometry lane G15; envelope criterion and twist dichotomy)

Swept for this: O026 §123–§124, §137–§138, §143–§150, §161–§171; N1 §5, §11–§16; N3 §31–§35, §47–§50, §53;
ORTH §190, §199, §206, §212, §217; **all five lane files**. `[P]` items checked against both passes.

### Item 1 — the envelope criterion (`c` forced `⟹ \dim μ_2(Λ_c) ≤ 2`). **BANKED.**
It is **`LANE_G_GEOMETRY.md` G6.1 one level down, with the same proof.** G6.1 already states
> *"The map `Σ_c/K_0 → F^2`, `V ↦ (\hat UV/c, \hat WV/c)`, is injective:* **`\dim Σ_c/K_0 ≤ 2`**"

against the draft's *"`ν ↦ (α, β)` is injective on `U = μ_2(Λ_c)`, which bounds its dimension by `2`"*. Same
injectivity-into-`F^2` argument, `μ_2(Λ_c)` in place of `Σ_c/K_0`. The draft's own header names G6.1 as the fold
image and then claims *"New: the criterion itself"* — **those two contradict each other**; the criterion is not new.
The ambient object (`Σ_c`, the transversal flats of the scroll) is **ORTH §190.1**.

**Mis-attribution to correct.** *"`=` O026 §124(a) in row space"* is **wrong**. §124(a) is the **rank-one lemma** —
*"`u(W)` and `v(W)` are linearly dependent for every `W ∈ 𝒲`. Then either `v = λu` ... or `u = ℓ_1·δ` and `v = ℓ_2·δ`"* —
a pointwise-dependence **dichotomy** yielding a common direction, not a dimension bound on a flat's image. §124(a)
is what **G6.6** invokes (with G2.1), not what item 1 uses. ORTH §190.2 carries the standing attribution note:
*"(Attribution, added in §192: O026 §124 already has the rank-one lemma for classes; what follows is its form for
arbitrary quadric-dense flats.)"*

**Place pass — overstated.** *"rank `≤ 2` is §48(b)'s equal humps"* is **not verified**. N3 §48(b) says *"the coset is
the unique configuration making the hump areas equal"* — an extremal **equality case**, not a rank condition. The
analogy may be worth making; as written it reads as an identification and should not.

### Item 3 — the dichotomy (`e_2 ≤ 4j+3` or `O(j/n_2)` of the size-`2j` twists forced). **IDIOM BANKED, INSTANCE NEW.**
*"This is the first **global** bound on the twisted layer"* **overstates.** Two things precede it:
- **O026 §147(b)** is already global in complete-system form: *"A twist forced on the pair parts of any `(m+2)`-label
  sub-polygon is forced everywhere, by a quadratic-pencil kernel (or, for `\|c\| ≥ 6`, ...)"*;
- **G6.6** is already its counting form — the lane's own text says so: *"the general-line form of O026 §147(b)
  ('forced on a full sub-polygon `⟹` forced everywhere'), **with a count instead of a complete system**"*, at `D = 2`.

New: the **`D = 3`** instance (cubic `3×3` minors of `[μ_2(WZ^{2i})]`) and the **`e_2 ≤ 4j+3`** threshold; `O(j/n_2)`
follows from G2.1, which G2 itself records as *"not found"* in the corpus. Fair claim: *the first global bound at
cubic order, and the first that is a bound on the envelope rank.* Not *the first global bound*.

### Item 5 — `(D′₂-dom′)`, domination by a comb line on a sub-polygon. **NOT FOUND (swept 5 notes + 5 lane files).**
No domination statement for a twisted census exists in O026, N1, N3 or ORTH in any coordinates. It is the geometry
lane's own line — **G14.2 `(D′₂-dom)` → G15.5 `(D′₂-dom′)`** — and is correctly carried as `[C]`, with G12.5's
"non-increasing in `e`" correctly retracted `[X]`.
**The `e^* = 2` half is banked and better-sourced than the draft says:** O026 §167 (hubs, the `μ`-curve) *and*
**`LANE_A_ALGEBRA.md` A5.2**, which already identifies the five-set pencil as the ideal pencil
`\ker = B_F·F[Y]_{≤r−2}` and reconciles its layer-2/layer-3 counts with O026 §167(b)/(c). Cite A5.2 alongside §167.
**Unverified by me:** the claim that *"the proof outline of §217.IV already assumes"* the domination — I did not
confirm that §217.IV assumes it in this form; the lane should quote the sentence or drop the appeal.

### Consistency
§225.10's census correction is consistent with **A5.3** (`2.74 C_1 = 1.348·\binom{128}{63}`, not `2.62 C_1`).
Item 4's `[X]` is sound: it retracts the lane's own G12.5, and the `Θ_j`-vs-`𝔉_j` distinction is real.

---

## S5. Standing sweep A — the `j ↔ M−j` reflection of record energies (R2.1). **HALF BANKED.**

R searched N3 §31/§32/§47/§48/§49 and O026 §137/§138/§144 and found nothing. It is in **three places R did not
check**, as the *self-inversive / reversal / duality* symmetry:
- **N3 §30(d)** (:244): *"by the reversal symmetry `e_{k−j} = e_k\overline{e_j}` one may always take the gap with
  `g ≤ (k−L)/2`"*; and (:250) *"the reversal symmetry maps `j ↦ k−j`"*.
- **N3 §35(c)**, the two-block squeeze: *"`E_T` is self-inversive, `e_{k−j} = e_k\overline{e_j}`, so the gap
  `[g+1,g+L]` drags its mirror `[k−g−L, k−g−1]` along"*.
- **N3 §53**, the duality row of the table: *"**duality** `e_{k−j} = e_k\bar e_j` | complementation `S ↦ V∖S` on the
  cube: `ΣS ↦ ΣV − ΣS` | layer `j ⟺` layer `k−j`; the mirror bound `L ≤ k−2g−1` of §35 | yes"*.

`e_k(T)` is a root of unity up to sign, so `\|σ(e_k)\| = 1` at every `σ` and the banked identity gives
**`\|σ(e_{k−j})\| = \|σ(e_j)\|`, i.e. `e_j\bar e_j = e_{k−j}\bar e_{k−j}`, for every set** — reflection of the energy
profile about `k/2`, with **no flatness hypothesis**. So:
- §224.1's second input, *"the mirror gives `e_{2M−j} = ε\bar e_j`"*, **is** this banked identity at `k = \|T\| = 2M`
  and must cite N3 §30(d)/§35(c)/§53, not appear as an unattributed "mirror";
- the **energy reflection about `k/2` is not new** — it is a one-line corollary of a banked identity;
- what **survives as new** is the *halving*: composing the banked mirror with flatness (`e_{M+j} = κe_j`,
  `\|σ(κ)\| = 1`) moves the axis from `M` to **`M/2`**, giving `e_j\bar e_j = e_{M−j}\bar e_{M−j}` on `j = 1..M−1`.
  That axis-halving is the flatness content; state §224.1 as *"flatness halves the banked reflection axis"*.

**Verdict for R2.1: half banked.** The identity is banked (three places); the halved axis stands.

## S6. Standing sweep B — the lane files are now indexed

Sizes: G 663 lines, C 714, A 685, R 273, I 165. Section maps held by this lane; the entries that have already
caught or nearly caught a re-derivation:

| lane section | what it holds | already used against |
|---|---|---|
| **G6.1** | `\dim Σ_c/K_0 ≤ 2`, transversal flats | **§226 item 1** (above) |
| **G6.6** | twist form of G2.1 + O026 §124(a) = counting form of §147(b) | **§226 item 3** (above) |
| **G8** | *"the monodromy of the fold is the carry cocycle"*, `κ(k,l) = ⌊(k+l)/M⌋` | **§221.2** (S2 item 1) |
| G2.1/G2.2 | hypersurface and flat censuses; *"not found"* in the corpus | §226 item 3 |
| G3, G4, G5 | global rank-one; rank-one at a hole; two rich holes ⟹ global carrier | (D′), junk lines |
| G13 | verification of Theorem `R^{rel}` | ORTH §222.1 |
| G14.2, G15 | `(D′₂-dom)`, `(D′₂-dom′)` | **§226 item 5** |
| **A5.2/A5.3** | five-set pencil `=` ideal pencil; census correction to `2.74 C_1` | §226 item 5; §225.10 |
| **A10** | verification of §224 — *"three items correct, one count wrong, one hypothesis missing"* | §224 |
| A11 | the `π`-pencil audit, **settled: it is the known extremal line** | closes lanes README A9.3 |
| A7 | (Rank₂): what each algebraic tool gives | (Rank₂) |
| **C9.4** | *"§224.1 is formal `[P]` `⟨any⟩`"* — field tag of the very identity in S5 | §224.1 |
| C9, C11 | field-tag audit of §219–§224; the window stratum as failure of shell closure at `𝔓` | field tags, (GR_r) |
| C5 | (★′) as an ideal-lattice statement | (★′) |
| I1 | the coding dictionary | §211–§213 |
| R1, R3 | reviews of §221/§224 and of §225 | the gate |

**Rule adopted:** every fold test now runs the lane files *before* O026/N1/N3. Three of the four re-derivations
caught so far were banked one **lane** over, not one **note** over.

---

## S7. Small-conductor extremality: the scaling audit

*Prompted by Lane A's A12: the hub mechanism is `Θ(1)`, the constant-term mechanism `Θ(n')`, crossover
`n'_\times = 44.6`; O026's verifications were at `n' = 16, 32, 64`, all below it. The question for every claim
below is not its value but **what it scales with**.*

### S7.0 The corpus already owns the diagnostic — it was simply not applied to the censuses
- **ORTH §132(i)** does the crossover computation explicitly: *"The sparse count is polynomial (`≈ N^2/a`), the
  periodic one exponential (`3^{n/2M}/(n/M)`, M6); they cross near `n/M ≈ 12` at `n = 32` and `n/M ≈ 36` at the
  prize — **no game at `(16, 8)` can see the regime the prize lives in**."* Same shape as A12, one year of
  sections earlier.
- **O026 §118(c)**: *"The exhaustive method scales as `C(n,t)^2` and stops at conductor 16. The theorem this data
  supports is §117(d)'s gap theorem; **the data cannot replace it**."*
- **O026 §165** is the corrective model: it went to **conductor 256** (all `170,688,000` pair-free 4-twists) and
  §162(b)'s count *needed correcting* — *"§162(b)'s correction is now exact."*

**So the rule is already in the corpus.** The defect is that §162–§169 quote §132's own warning's opposite.

### S7.1 Tier 1 — load-bearing now, same crossover class. Treat every one as suspect.

| # | section | checked at | quoted at | scales with `n'`? |
|---|---|---|---|---|
| 1 | **O026 §162(a)** five-set extremal | *"conductors `N = 16, 32, 64`"* (61-bit primes) | `n' = 128` | **yes** — hub `Θ(1)` vs constant-term `Θ(n')`, crossover `44.6` (A12). **Already caught.** |
| 2 | **O026 §164** the `π`-pencil | *"verified exhaustively at conductor 32 (16 labels, pair parts of size 6, all `29 120` pair-free 4-twists)"* | `n' = 128` | **yes**, same mechanism. Lane A **A11** settled it: the `π`-pencil **is** the known extremal line |
| 3 | **O026 §167 / §168** hubs | §167: *"identity checks over a 41-bit prime at conductor 32 ... `5000/5000` twists, five-hub sub-twists `5/5`"*; §168 fence: *"five points per genuine quadratic line at conductors 16, 32, running at 64"* | all layers, `n' = 128` | **yes** — the hub count is the `Θ(1)` mechanism, so a *completeness* claim for hubs is exactly what a small conductor cannot see. **§226 item 5's `e^* = 2` half rests on this** |
| 4 | **O026 §169(d)** layer-3 hubs | *"conductor 32 ... the description is complete at conductor 32 through layer 4"* | general layers | **yes**, same as #3 |
| 5 | **O026 §163** layer-1 census | *"subset-product fibres at conductors 16 and 24 (exhaustive), relation counts `R_2` at conductors 32 and 128"* | `n' = 128` | partly — `R_2` was taken to 128; the fibre statement was not |

### S7.2 Tier 2 — the archimedean / (Rank₂) side, moderately load-bearing

| # | section | checked at | quoted at | scales? |
|---|---|---|---|---|
| 6 | **N3 §49(d)** total wave energy | `W_{\min}(k)` table *"identical at `n = 16` and `n = 32`"*, `k ≤ 8`; `[M]` `W(T) ≥ 2^{k−1}` *"tight at `k = 6,7,8`"* | every `k` | **yes, doubly** — `2^{k−1}` is exponential in `k = \|T\|`, and `\|T\|` grows with the conductor; measured only to `k = 8`. §224's energy route leans here |
| 7 | **N3 §48(b)** equal humps | *"Verified to `4` digits at `n = 16, 32`"*; the coset example is `V = \{0,4,8,12\} ⊂ ℤ/16` | the extremality claim §223 used | the *identity* is proved; the **uniqueness** ("the coset is the unique configuration") is the measured part |
| 8 | **N3 §49(g)** ground state | *"verified `n = 16`, `k = 2,4,6,8`"* | general | self-caught: at `n = 32, k = 8` *"the correlation runs the wrong way"* — §49(g) already says distance from the ground state is **not** the monovariant |
| 9 | **N3 §50(e)** constant modulus | *"`0` disagreements at `N = 8, 16, 32`"*; difference-set list `[0],[0,2],[0,1,3]` at `N = 8`, four classes at `N = 16` | §224's next step | **yes** — the list is indexed by `N` and grows; "tiny" is an `N ≤ 16` observation |
| 10 | **N3 §51(c)** integer weights | *"all `84 128` products at `n = 8`"* | the parametric family | yes |

### S7.3 Tier 3 — precedents already self-caught (evidence the class is real, not hypothetical)
- **O026 §120(b) `[X]`**: *"the terminal family is binomial, `≥ 2^{27.6}` at `N = 64` against `3^{N/4} = 2^{25.4}`;
  **the correct exponent is `0.52N`**"* — `3^{N/4} = 2^{0.396N}` against `2^{0.52N}`: two exponents that cross, caught
  only by going to `N = 64`. The purest instance of the class.
- **N3 §50(b) `[X]` (2026-09-15)**: *"the restoration clause is FALSE, **and false at both conductors cited**"* —
  exhaustive over `ℤ/8` (80 sets) and `ℤ/16` (6560 sets).
- **O026 §12(c)**: *"`m ≤ 5` holds exhaustively at `h = 16` but is **not** universal: `m = 8` occurs at `h = 32, 64`"*;
  **§18** retracts L1 (*"Exhaustive at `h = 16`"*) for `t ≥ 4`.
- **ORTH §66**: *"only `2`- and `3`-term lines were searched ... the monomial-pair maximum is far below the census at
  another toy (`520` vs `26 245`)"* — "Proth shape `=` extremal" carries its own caveat.

### S7.4 What I recommend as a standing rule
Every extremality or census constant should carry, beside its conductor of verification, **the exponent or power of
`n'` it scales with**, and a one-line crossover estimate against the competing mechanism — the calculation ORTH
§132(i) and Lane A A12 both already do. Where that is absent, the constant is `[M]` at its conductor and nothing more.

### S7.5 The two thin spots, first pass
- **§216 (`δ^* =` capacity `−` symmetry): partly banked.** The decomposition `δ^* = 1 − ρ − a^*/n` is in
  `notes/BRIEFING_FOR_A_NEW_AGENT_20260917.md` :104, `notes/CHAIN_PARAMETRIC.md` :23 and :132 (*"`δ^* = 1 − ρ − 2/n`
  is the radius at which the problem is SELF-SIMILAR"*), `notes/DELTA_SANDWICH_20260813.md` :38 (*"`δ_N = 1 − ρ − 1/N`"*)
  and `notes/BRAINSTORM_PACKING_SPHERES_HOLES_20260816.md` :63 (*"`δ^* ≤ 1 − ρ − 2/256 = 0.4921875` is pinned from
  *both* sides against coset-structured attacks"*). **New in §216:** reading `a^*/n` as `1/[G:H^*] + 1/n` — index of
  the critical subgroup plus one point. The *formula* is not new; the *symmetry reading* may be.
- **§215 ((code, symmetry group)):** thin. Hits only in `notes/ORCH_the_exponentiated_list.md` and
  `notes/targetE_resultant_and_fold.md`; **not yet read**. Flagged, not swept.
- **The `sampled_not_swept` stretch** (2026-07/08, `1.3–2.4%`): two of the five §216 hits above are in it
  (`DELTA_SANDWICH_20260813`, `BRAINSTORM_PACKING_SPHERES_HOLES_20260816`), which is the point — grep found them, the
  MCP would not have. **Absence of an MCP hit in that stretch remains worth nothing.**

---

## S8. Fold test on the §228 draft (Lane A's Step B reduction)

### Item 1 — the census `C_0Σ_jw_jN_j`, `w_j = (r)_j(n'−r)_j/(n')_{2j}`. **HALF BANKED — and in this lane's own file.**
The weight is **`LANE_A_ALGEBRA.md` A5.1 divided by `C_0`**. A5.1 (round 1) already gives the completion counts
*"aligned base ... `\binom{n'−p−1}{r−e−1}` completions; one root, unaligned base: `\binom{n'−p}{r−e}`; a root in
every clique: `\binom{n'−p}{r−e}`"* — which is exactly item 6's `w(p,e) = \binom{n'−p}{m−e}/\binom{n'}{m}`, hence
`w_j` at `p = 2e`. Per-family instances are in **O026 §167(b)**: `5·C(124,60) = 0.317·C(128,62)` (`j = 2`) and
`7·C(122,59) + C(121,58) ≈ 0.12·C(128,62)` (`j = 3`) — the draft's `(2h+1)w_h + v_{h+1}` at `h = 2, 3`.
**Do not conflate with O026 §145(b)**, *"Number of twisted sets, by `\|c\| = 2j`: `C(128, 62−j)·C(66+j, 2j)·4^j`"* —
that is a closed `j`-indexed formula too, but it counts **twisted sets**, not completions per pair part.
**New: the grading by `j` and the `≈(ρσ)^j` asymptotic**, not the binomial ratio.

### Item 2 — "the minimal hub has `2\,\mathrm{codim}K + 1` points, so five is parametric". **BANKED, AS A PROOF, AND CONDUCTOR-FREE.**
**O026 §167(b)** `[P]`: *"a hub of size `2j+1` needs `q ∣ B_F` with `\deg B_F = j`: **two conditions**, so for `j = 2`
the unique hub of `q = B_F` is `F` itself (plus accidents), for `j = 3` a hub is a 7-set whose cubic `B_F` has a
rational root `ρ` with `q = B_F/(Y−ρ)`, and larger hubs are accidents."*
**This is a degree count, so the Tier 1 conductor-32 flag on §167 does *not* bite it** — the `Θ(1)` minimality half
survives, and with it Lane G's `e^* = 2` half. Two precisions the draft must carry:
- §167's own fence leaves the other half open: *"the completeness of hubs as the structural solutions is the
  `(α)`/`ℂ`-classification"* — so "hubs are all of it" is **not** proved;
- §167(b)'s extremality is **scoped**: *"So **among ideal pencils** the five-set pencil is extremal"*. The corpus
  error was dropping "among ideal pencils" when quoting it. §167(b) itself was correct.

### Item 5 — (Step B-2) as "the residue of O026 §169–§170". **CORRECT, with one gap to carry.**
§170(b) `[P]` proves the equality clause's characterisation: *"the constant-term mechanism is characterized: it is
the unique way for the record-ratio map to be dihedral on a positive fraction of pair parts without collapse"*, via
*"`φ∘Y\|_{𝔽[Y]_{≤59}} = 0 ⟺ φ ∈ \mathrm{span}([Y^0],[Y^{61}],[Y^{62}])` — the constant-term functionals, exactly"*;
§169(a) bounds a linear capture of the shift by `1/(N+1−n)` otherwise. So the open residue **is** the polygon
incidence in `\mathrm{PGL}_2`, as the draft says.
**Gap to carry:** §170(b) marks its own `ℂ` step unproved — *"over `ℂ` this forces the dihedral form by the parity
principle on the cross-ratio identity — **stated, not proved here**"*, and *"over `𝔽_r` maps with `≥ 4` incidences
outside the dihedral group are the accidents"*. (Step B-2) therefore inherits a `[C]` step and an `𝔽_r` accident
term; it is not purely a counting statement over `ℂ`.

### Item 6 — `j_I = j_A − 1` and `w(p,e) ≈ ρ^eσ^{p−e}`. **`w(p,e)` is A5.1 (see item 1); `j_I = j_A − 1` NOT FOUND.**
The index shift is not in O026, N1, N3, ORTH or any lane file but I7.1 itself. It stands. The attribution of
`w(p,e)` to "coding lane, I7.1" should read "A5.1, restated in I7.1".

### I7.2 — exact equidistribution of subset sums, `\gcd(s,N) = 1`. **IDIOM BANKED AT PRIME MODULUS; FOUND IN ONE PLACE, NOT THREE.**
I swept N3, O026, N1, ORTH, the lane files and `notes/subset-sum-law.md`. The **only** corpus instance of the
translation argument is **NS1003 §51(f)**: *"`Σ(p,p)` is a theorem for every `p`: `Σ_uN_j(u) = \binom kj` with
`p ∤ \binom kj` for `k < p`, and **for `V = ℤ/p` translation makes `N_j ≡ \binom pj/p**`"* — the same proof
(translation acts freely on the fibres) at **`N = p` prime**. The draft's generalisation to composite `N` under
`\gcd(s,N) = 1`, and its multiplicative form on `μ_N`, are **new**. I expected three places and found one; that is a
real gap in the concordance, not a thorough negative — the `sampled_not_swept` stretch was not searched for it.

### Consistency
Item 3's crossover narrative matches S7 exactly. Item 4's exclusivity is `⟨any⟩` and needs only `r ≥ 4` — not checked
against a corpus source; flagged, not swept.

---

## S9. STANDING ENTRIES (inherit these)

### S9.1 Programme policy, adopted after S7
> **Every census constant carries (i) its conductor of verification, (ii) the power of `n'` (or `h`, `M`) it scales
> with, and (iii) a one-line crossover estimate against the competing mechanism.** Absent (ii) and (iii) it is `[M]`
> at its conductor and nothing more. The diagnostic is ORTH §132(i) and O026 §118(c); the corrective model is
> O026 §165 (go to the prize conductor and re-check).

### S9.2 The Tier 1 suspect list (re-derive parametrically before any use)
| # | section | checked at | used at | scaling |
|---|---|---|---|---|
| 1 | O026 §162(a) five-set extremal | `N = 16, 32, 64` | `n' = 128` | hub `Θ(1)` vs constant-term `Θ(n')`; crossover `44.6`. **Caught** |
| 2 | O026 §164 `π`-pencil | conductor 32 | `n' = 128` | same; Lane A **A11** settled it is the extremal line |
| 3 | O026 §167/§168 hubs | conductor 32 (41-bit prime); §168 *"16, 32, running at 64"* | all layers | **minimality is a degree count and survives (S8 item 2); completeness does not** |
| 4 | O026 §169(d) layer-3 hubs | *"complete at conductor 32 through layer 4"* | general layers | as #3 |
| 5 | O026 §163 layer-1 census | fibres exhaustive at 16, 24 | `n' = 128` | `R_2` went to 128; the fibre statement did not |

Tier 2 (archimedean) and Tier 3 (precedents) are in **S7.2** and **S7.3**. The single most useful precedent is
**O026 §120(b) `[X]`** — `3^{N/4} = 2^{0.396N}` against the true `2^{0.52N}`, two exponents that cross, caught only at
`N = 64`.

### S9.3 Rules of this lane
1. Run the **lane files first**, then O026/N1/N3 (four of five re-derivations so far were banked one lane over —
   and S8 items 1/6 were banked in the drafting lane's *own* file).
2. Quote scope, not just the claim: §167(b)'s *"among ideal pencils"* is the whole difference between right and wrong.
3. A `[P]` that cites a conductor is an `[M]`. A `[P]` that cites a degree count is conductor-free.
4. "Not found" in the `sampled_not_swept` stretch (2026-07/08, `1.3–2.4%`) means **unsearched**.

---

## S10. Fold test on §232 (Match) and §230 (the §170(C) reduction)

### S10.1 §232 — is the involution stated as a general lemma anywhere? **THE MECHANISM IS BANKED TWICE; THE MATRIX FORM IS NOT.**
The draft's fold line — *"O026 §139, §149 and NS1003 §54–§55 use the same involution **ad hoc, instance by
instance**"* — is **too generous to itself**. Two places state it for a whole family:
- **O026 §94 (the parity sieve) `[P]`**: *"**every** pair equation `(E_j)`, `(O_j)` of §80(a) ... is a vanishing sum
  of `K = Σ_rC(p_1,r)C(p_2,j−r)` roots of unity of 2-power order with coefficients `+1`. **So its exponents pair
  antipodally**"*, yielding *"(a) `K` is even; (b) the exponent total `T` ... is even"* — *"pure counting, **uniform
  in the rung and the conductor**."* A sieve over a family, with conductor-free invariants extracted from the
  involution. That is the same move at the level of *parities*.
- **NS1001 §17(b)/§18**: the mechanism is named — *"a vanishing `ℤ`-sum of roots of unity, hence by the strong
  antichain a **perfect antipodal matching** of monomials; on the level-`j` quotient ... this matching must again be
  antipodal"* — and listed as one of *"four places"* the smooth domain enters the block frame, with its solutions
  classified: *"the only known ones are the **cosets** (every level) and the **dihedral pairs** (`M = 2`)"*.

**What survives as new, and it is the substance:** (i) the **matrix form** `L_π` with rows `A_k − A_{π(k)}`, making
the solution set a union of cosets of kernels of *fixed, `m`-free* matrices; (ii) the **Smith + Hadamard** bound on
elementary divisors and the threshold `m_0`; (iii) the **rank dichotomy** and the invariant `ρ − N`. None found.
- (a) the `m`-free threshold: **not found**. *Name collision to note:* ORTH's fence has *"the Hadamard bound on `Ω`"*
  (§6¾) — a determinant bound on a different object; do not let the two share a name.
- (b) the dichotomy: **not found**.
- (c) "degenerate iff the kernel contains the symmetry vector": **not found as stated**, but it is NS1001 §17(b)'s
  content at one instance (*"cosets ... and the dihedral pairs"* are precisely the symmetric solutions). **Idiom
  banked at one instance; the uniform statement stands.**
**Item 4's use of `ρ − N` as a *measurement*** (`−5` for (Rank₂-flat), so no matching argument can ever close it) is
new and, in this lane's view, the most valuable line in the draft.

### S10.2 §232 — the Lam–Leung form. **THE MATHEMATICS IS RIGHT; THE CITATION IS WRONG, AND THE CORRECTION BITES.**
`notes/audit_refs_listdecoding.md` §2.2, verbatim: Lam–Leung's Cor 5.6 gives only *"every vanishing sum has EVEN
WEIGHT ... a statement about the weight set, and nothing more"*; the structural form is *"a **strengthening** of the
Main Theorem"*, which **Remark 5.3 explicitly raises and declines** (*"such a representation is not possible in
general, if `r ≥ 3`"*). **Verdict quoted:** *"the corpus is citing a strengthening of the Main Theorem, not the Main
Theorem. **The conclusion is true; the attribution is wrong.**"* It is saved only because `m = 2^v` has `r = 1` — and
*"they never state the `r = 1` case as a theorem."*
**So:** the draft's claim is true, and its own proof line (*"`ζ^{n/2} = −1` and the `ℤ`-basis `\{ζ^a\}_{a<n/2}`"*) **is
already the correct four-line proof** of §2.3 — it should cite that, not Lam–Leung. One technical note: §2.3 is stated
for coefficients `c_i ≥ 0`, so the `ε ∈ \{±1\}^K` form needs the rewriting `−ζ^a = ζ^{a+n/2}` first; the draft does
this implicitly and should say so. **Fix the citation, keep the proof.**

### S10.3 §230 item 2(c) — the four-way identification. **RIGHT, AND IT IS FIVE DIRECTIONS, NOT FOUR.**
The identification is sound: the incidence line `xy\,a_0 − (x+y)a_1 + a_2 = 0` is the secant of the degree-2 Veronese
through the marked points, and a rational normal curve at `d = 2` is a conic whose secant hyperplanes are secant
lines — so §170(C) is §211.3/§215.1 at `m = 2`. **But two corpus entries must join the same concordance slot:**
- **NS1001 §8 (:194) already has both 2(a) and 2(b)**: *"`ℓ(V_{\{a,b\}}) = ℓ_2 − (a+b)ℓ_1 + ab\,ℓ_0 = 0` is, for
  `ℓ_0 ≠ 0`, the **Möbius involution** `b = (ℓ_1a − ℓ_2)/(ℓ_0a − ℓ_1)` on `Ω` (**at most `⌊N'/2⌋` pairs**)"* — the same
  quadratic form, already recognised as an involution, already counted. The draft presents (a) and (b) as new.
- **NS1001 §16(c)** supplies the missing link *and* a result: *"`M = 2`: Lang's conjecture for curves decides
  `[P as marked]`. A degree-2 rational function is the quotient by a **Möbius involution** `σ`"* — with §15(c)
  settling `M = 2` by Lang / Ihara–Serre–Tate with Beukers–Smyth (`126 > 88`). **So the degree-2 case of (SPLIT) is
  already decided in the corpus**, subject to §16(c)'s own caveat: *"the `22d^2` bound is stated for curves over `ℚ`;
  for a pencil over `ℚ(ζ_n)` the involution has cyclotomic coefficients."*

> **Concordance action taken:** one slot, five entries — O026 §170(C); ORTH §211.3/§215.1 (secant census);
> NS1001 §15(b)/§15(c) `(SPLIT)` and §16(c) (`M = 2` decided); ORTH §222.1 `R^{rel}` at degree 2; NS1001 §8 (the
> involution and its pair count). **Before anyone runs the twelve-term matching by hand, check whether §15(c)/§16(c)
> already decides (Inv)** — that is the cheapest open move in either draft.

### S10.4 Conductors that crept in
- §232 item 5 is the draft's own conductor audit and is **consistent with S7/S9.2**: `m_0 = 17` and `30` against
  measurements at `16, 32, 64` — a second, independent route to the Tier 1 verdict. Good.
- §230 is conductor-free as claimed; `n_2 = 2n'` and `≤ 2n'^2` lines are parametric.
- **One to watch:** §232's table gives `ρ` for four instances as computed numbers. Under **S9.1** each needs its
  scaling recorded — they are `m`-free by construction, so the entry is "`m`-free, `D = 1`", but it should be
  *written*, not left implicit.

---

## S11. (Rank-core) vs (K): the `⟨0⟩`-to-`𝔽_p` degeneration, its vocabularies, and the literature

### S11.1 Seven vocabularies for one phenomenon (more than the five or six expected)
| name | where | the statement in that dialect |
|---|---|---|
| **shell closure / Frobenius closure** | **N3 §65(c), §66** | *"Shell closure is **Galois**. Over `𝔽_p` there is no Galois over the prime field ... `\hat f(i) ≡ 0 \bmod 𝔭` propagates to `\hat f(bi) ≡ 0 \bmod{σ_b^{-1}𝔭}` — a **different prime** above `p`."* §66 makes the loss exact: *"the exact number of levels the field loses"* |
| **aliases** | **LANE_C C3.4**, ORTH §132, §140 | `T` is an alias iff `\mathrm{rank}_{𝔽_r}𝐑_T < \mathrm{rank}_K𝐑_T`; **a non-alias core *is* a characteristic-`0` core**, so every set-only `⟨0⟩` theorem transfers free and *"the entire residue is the alias term"* |
| **accidents** | O026 §§123–154; §167's `(α)`; NS1001 §7(d) | accidental coincidences mod `𝔭`; *"there are more accident integers than primes"* |
| **cleanness / TIV** | O026 §103, §108, §113; `PRIZE_GRAPH.md` **O3** | *"cleanness/TIV at the named prime — identified ... OPEN"* |
| **(IB) / (IB′) rank-drop** | **O026 §153, §161** | see S11.2 — the one place it is already a **rank** statement |
| **good reduction (GR_r)** | LANE_C C10 | (K) as *"a good-reduction hypothesis on the prime"*, *"a different kind of statement from (F)"* |
| **the ineffective threshold `P_0`** | **NS1001 §9** | see S11.3 |

### S11.2 Has anyone asked whether (K) is a rank/rigidity statement? **YES — once, and in exactly the right form.**
**O026 §153/§161** already convert the `𝔽_r` side from a count into a rank drop:
> *"A necessary **rank condition** is explicit: the wedge lattice spanned by `E_{T''} ∧ O_{T''}` over `ℤ[ζ]` has full
> rank `1953` mod `𝔭` **iff `p ∤ D_∧ := \gcd` of the norms of its maximal minors** — the **cleanness of the wedge
> family at `𝔭`**"*; and §161: *"After the pencils of §123 the field-side content is **no longer a short ternary
> vector**: (IB′) is a **rank-drop** of a ..."*, with (IB′) `⟺ d_2(C_𝒱) > \lvert𝒱\rvert − 2^{127.88}`, the **second
> generalized Hamming weight** (and *"Håstad-hard to approximate"*).

That is precisely the coordinator's split: a **rigidity statement over `ℤ[ζ]` (full rank) degenerating into a
divisibility threshold at one prime (`p ∤ D_∧`)**. So the programme's `𝔽_r` side has **not** been attacked only by
size — but the rank framing was reached once, for (IB′)/cleanness only, and **never generalised to (K)**, never
connected to (Rank-core), and never followed up. Lane C's *"the wall is degree, not size"* is consistent with it.

### S11.3 NS1001 §9 is the split stated as a theorem, with the threshold ineffective
§9(b): the `⟨0⟩` bound is one first-order sentence, so by completeness of `ACF_0` and compactness it holds over
`\bar𝔽_p` **for all `p > P_0`** — *"`P_0` is **ineffective** (compactness), or effective but astronomical through an
effective Nullstellensatz"*. §9(d): *"the ideal-dependence is a **small-prime phenomenon**"*, and *"**The prize's
named 256-bit fields are below every known bound on `P_0`**"*. **So (K) already has a one-line characterisation in
the corpus: the prize prime is below the ineffective threshold.** Rigidity on the tower, threshold at one prime —
§239.3's split, banked, in model-theoretic dress.

### S11.4 Literature: Tate–Voloch is **NOT FOUND** in the corpus, and it is a *theorem* in our case
Swept `notes/`, root `*.md`: **no hit** for "Tate–Voloch", **no hit** for "Hrushovski". "Scanlon" appears once, as
*"Moosa–Scanlon F-sets"* (`notes/ess_shadow_framing.md` :635), in the **char-`p` unit-equation** frame, not this one;
Mordell–Lang appears only as *"Abramovich–Voloch isotrivial"*, *"Ghioca's effective or quantitative isotrivial"*,
*"Bell–Ghioca–Tucker, effective Mordell–Lang mod `p`"* — all in that same file, all listed as **not dispatched**
(*"that sweep #31's brief did not cover"*). Every "Voloch" hit elsewhere is **García–Voloch** (points of curves in
multiplicative subgroups, Stepanov-type) — a different theorem; **name collision to note.**

**`[S]` The statement, checked at source.** Tate and Voloch conjectured that the `p`-adic distance from torsion
points of a semi-abelian variety over `ℂ_p` to a subvariety `X` is uniformly bounded below: there is `N` depending
only on `X` such that every torsion point `ζ` either lies on `X` or has proximity `λ(ζ, X) ≤ N`. **Tate and Voloch
proved it when the semi-abelian variety is an algebraic torus** — our case, `μ_n ⊂ 𝔾_m^N`. Scanlon proved the
semi-abelian case over `\barℚ_p` by model theory plus Sen's theorem on Hodge–Tate Galois representations.

**Why this matters, and the one caveat `[D]`.** The shape is exactly (K): *torsion points either lie on the
subvariety or are `p`-adically far from it*. But **TV's constant depends on `X`**, and (K) needs uniformity over the
line (the subvariety varies) and an *effective* constant at a *named* prime. So TV is the right theorem in the wrong
quantifier order — which is the same gap as §9's ineffective `P_0`, now with a second, geometric route to it. **This
is a genuine untried pointer, and its absence from the corpus is itself the finding.**

### S11.5 Coverage caution
The rank framing (§153/§161) sits in the 2026-08-31 bucket (**7.7%** cited) and the vocabularies span 2026-07 to
2026-09. **§9, §65, §153, §161 and C3.4 I read directly**, so those are positives. The **negative** on Tate–Voloch /
Hrushovski is a grep over `notes/` and the root, which is reliable for a *name*; but the `sampled_not_swept` stretch
(2026-07/08, `1.3–2.4%`) may hold the *idea* under another name, and I did not search it for the idea.

---

## S12. Deconvolution / the gapped multiple (§244). **THE FRAMING IS BANKED IN THREE PLACES; ONE INSTANCE WAS REFUTED.**

### S12.1 O026 §109(e) — asked, named, declared decisive, never proved
§109(b) already states §244's reframing verbatim:
> *"In gap language: **`γ ∈ \mathrm{Bad}(ℓ)` iff some `V_T·(F_1 + γF_2)` has a gap of length `a` at degrees
> `[t, t+a−1]`** — **a lacunary product of the line's polynomial with a cyclotomic locator**."*

§109(e) then asks the deconvolution question outright and prices it:
> *"A proof of (S₂) must be an inequality of the form: for every `G` on the line,
> `\#\{T ⊆ μ_n, \lvert T\rvert = t : V_T·G` has an `a`-gap at `[t, t+a−1]\}` divided by the fibre is `≤ 2^A` — **a bound
> on gapped multiples of a fixed polynomial by cyclotomic locators**, which is §99's non-lacunarity question **with a
> multiplier**: `G = 1` is non-lacunarity itself. **That is the one theorem the prize still needs on the safety
> side**, and it is the same object as the Chebotarev-type conjecture, one level up."*

**What was proved: nothing.** §109's fence: *"(d) as a statement; **O2 `[C]`**"*, and *"(S₂) is open"*. The question
was asked on 2026-09-02 and named as the whole residue.

### S12.2 O026 §137(c) — the roles-reversed instance, and it was **refuted**
§137(c) states Claim A and identifies it: *"a **gapped multiple of the locator of `S`**, **§109(e)'s object with the
roles reversed** (the set is `S`, the 'word' is the cofactor of degree `< qM`)"*, with expected codimension `M−q−1`.
> **`[X]` Claim A is false** — §138(c): *"a union of `k ≥ 4` half-cosets in distinct `μ_M`-cosets is coset-free and
> self-pierced"*. It survives only as (A1′), §138(e).

**This is the most useful thing in the sweep after §109(e).** The corpus holds a **counterexample to the naive
gapped-multiple theorem**, and its shape is *half-cosets* — the same enemy as (Rank₂-flat) and §138's finer layer.
Any general deconvolution theorem must admit half-coset unions as genuine exceptions; a proof attempt that does not
is already refuted. **Lane A should be given §138(c) before it proves anything.**

### S12.3 Where it was dropped
§109(e) (2026-09-02) named it → §137(c) restated it as Claim A → §138(c) **refuted** Claim A → the line then became
the *finer layer* (§138(e) (A1′), §139–§150: half-coset twists, Plücker minors, the valuation method). **The general
question was replaced by one instance's repair and never resumed.** Nothing has cited §109(e) since.

### S12.4 Two further banked statements of the same question — one with a method
- **NS1003 §65(b)** states §244's distinction verbatim: *"For a general line the piercing condition is **not a
  spectral gap of an indicator** but **the non-lacunarity of `E_S(X)H(X)`** for a pair-free `S` and a polynomial `H`
  of degree `< \lvert S\rvert` — (TOE), §99 — because the error **values** enter."* This is the sentence §244 is built
  on, banked 2026-09-07.
- **NS1002 §27** — *"THE GAP THEOREM (O2ℤ) IN EXACT FORM, AND **THE FOLD DESCENT FOR GAPS** — the even/odd split of a
  **product** turns one gap at conductor `n` [into gaps one level down]"*. **This is a method for the product
  question, not merely a statement of it**, and §27 ties it to §99's non-lacunarity conjecture (*"proved for `j ≤ 3`
  and enumerated to `N = 32`"* — note the conductor, per **S9.1**). NS1002 is **not** in this lane's indexed corpus
  and should be added; it is the only place a *technique* is applied to a gap in a product.

### S12.5 The termwise escape — banked, and creditable
**O026 §109(c)**: for the coordinate line `c_2 = e_k` the syndrome is the unit vector `s(c_2) = (0,…,0,1)`, *"so `T`
is pierced iff `e_{m−a+1}(T) = ⋯ = e_{m−1}(T) = 0`"* — the conditions become **termwise conditions on the records**,
i.e. a gap of the *set*. And §109(e) names the degeneration exactly: *"**`G = 1` is non-lacunarity itself**."*
So the corpus does note the escape, in the right mechanism (unit syndrome vector ⟹ no deconvolution to do). **§244
should credit §109(c)/(e) for it.** What §244 adds is the *name* (deconvolution) and the observation that this is
**why** the solved cases were solvable — a reading, not a new fact.

### S12.6 The lacunary-polynomial literature: **NOT CITED, AND NOT REJECTED**
Swept `notes/` and root. **Filaseta: not found. Schinzel's lacunary chapter: not found** (the single "Schinzel" hit,
`notes/c1_pi_newton_identity.md` :249, is BHV/Carmichael/Ward/Schinzel/Stewart on **primitive divisors of Lucas
sequences** — a different theorem). **Zannier on lacunary factors / composite polynomials: not found.** Every
"Zannier" hit is **Corvaja–Zannier** (unit equations, subgroup–curve intersections) or **Dvornicich–Zannier**, and the
latter is recorded as *disabled* here: `notes/CHECK_MMP_SINGULARITIES_20260816.md` — *"`n ∣ p−1` forces `p` to split
completely; **Dvornicich–Zannier's engine dies**"*. That is a rejection of a *different* Zannier result and **must
not be read as a rejection of the lacunary literature**.
> **Verdict for Lane A: there is no banked rejection to save it a round — the field is untouched.** The absence is
> itself the finding, and it is consistent with S12.3: the general question was never pursued, so its literature was
> never searched.

### S12.7 Coverage
§109, §137, §138, NS1003 §65, NS1002 §27 I read directly — positives. The literature negative is a name-grep over
`notes/` and the root, reliable for names; the `sampled_not_swept` stretch (2026-07/08, `1.3–2.4%`) could hold the
*idea* under another vocabulary, and I did not search it for the idea. **NS1002 was outside my indexed corpus until
now** — a gap in this lane's own concordance, now recorded.

---

## S13. Fold test (twice) on §246, and NS1002 indexed

### S13.1 Item 2(a), the vacuity lemma. **CONTENT BANKED AS A RECORDED NEGATIVE; THE ONE-LINE PROOF IS NOT.**
The unit argument (`Λ(0) ≠ 0 ⟹ Λ ∈ F[[z]]^×`) is **not found** in O026/NS1001/NS1002/NS1003/ORTH or the lane files.
But the *observation* is banked twice, in Hankel/Prony vocabulary, and as a **negative**:
- `notes/C1_convergence_and_bounds_map.md` :203 — *"RS-locator/resultant (Prony-Hankel): **VACUOUS past UD** (Hankel
  minor fits window **IFF `a ≥ UD radius`**); works only where `‖Γ‖ ≤ 1` already covers"*, tagged
  **`[THM negative — stronger ingredient, vacuous]`**, sourced to `STATUS_high_degree §T2`;
- `notes/BRAIN_poly_tensor_platonic_20260813.md` :71, :182 — *"The obstruction is **truncation**: Prony uniqueness
  wants a full [window]"*, *"**Prony cannot unique-continue through a short window**."*
**So the priority marker does belong in §246** — but as *"the corpus recorded this as a vacuity in 2026-08 and
expelled the route"*, not as a fresh remark. Both notes are in the `sampled_not_swept` stretch, which is why they
never surfaced.

### S13.2 Item 1 — the key-equation identification. **NEW AS A NAMING; THE SUBSTANCE OF 1′ IS A BANKED EXPULSION.**
*"key equation"*, *"Berlekamp–Massey"*, *"Fitzpatrick"*, *"solution module"*: **not found** in the five main notes.
Only the scroll geometry was there (§199.4, §211.3), so **item 1 is correctly credited as a reading** — with one
correction: §211.3's `ε_i` are indeed the Kronecker minimal indices, so *that* identification is a reading of the
corpus's own letter, fair to claim.
**But item 1′ is not new.** *"The census lives precisely where the key equation stops determining its own solution"*
is `C1_convergence`'s *"VACUOUS past UD"* exactly, and there is a **recorded expulsion of the route**:
> `notes/BRIEF_R304_what_route_D_needs.md` :39–40 — *"Check whether the corpus already expelled this (**R65's Prony
> scan, R185's "Prony boundary"**) before spending anything on it. **This is the import lane and it is expelled.**"*
§246 should cite this so nobody re-imports Prony/BM expecting a theorem. The draft's valence is the opposite of the
corpus's (it reads the boundary as "where the difficulty is visible"; the corpus read it as "why the tool is
vacuous") — both are right, and saying so is the useful move.

### S13.3 Item 4 — Padé and §206.5. **§206.5 SAYS IT; THE IDENTIFICATION IS LANE C's C18.1; ONE CAUSAL CLAIM IS BACKWARDS.**
§206.5 is *"What the rank cannot see: padding"*: `T_0` a union of `k' = 2q−1 ≥ 5` **half-cliques** in distinct
cliques, `P` any `M/2` points completing no clique — *"the half-coset union `T_0` is a certificate one half-octave
higher, at the rung `M + M/2`, and by monotonicity every `T_0 ⊔ P` is then a certificate at the rung `M` **with the
same `γ`**"*. The draft's reading is right, and the Padé identification is **C18.1 verbatim** (*"§206.5's
cores-and-padding dichotomy **is** Padé uniqueness"*) — credited in the header, but it should be cited at the point
of use.
**`[X]` The causal claim is backwards.** C2's table tags padding `⟨any⟩` with the reason *"`⟨any⟩` `[P]` (a
**construction**)"* — because the padding is *exhibited*, not because of Padé. "Which is why padding was `⟨any⟩` from
the start (C2)" is a post-hoc rationalisation; C18.1 makes the same slip. Say instead: *Padé explains what C2
recorded.*
> **The observation §246 misses, and it unifies three of its items.** §206.5's padding-invisible object and
> §138(c)'s self-pierced object are **the same configuration** — a union of half-cosets in distinct `μ_M`-cosets.
> Padé uniqueness says why: *the core is the reduced denominator and padding is the filter's nulls*, so the
> half-coset union **is** the core and padding cannot change it. **Items 2(b), 4 and 6's "bounded correction"
> obligation are one phenomenon, not three.** That is the strongest line available to the section.

### S13.4 Item 6 — a **fourth** name, and a recorded failure of exactly this shape
**ORTH §132(ii)** states (Loc) in the dual and names it:
> *"Every line found is an intersection of spaces `W_S`, and its bad points are facets: in the dual, **a space
> spanned by a few locators that contains many more**. **That is the (R)-question in its barest form**, and the
> four-simplex line says its answer is **not "symmetry only"**, even at toy size."*

So the count is **five** names, not four: (Loc) = (MC-sharp) (G16.5) = G10.3's stability = (Deconv′) = §132(ii).
**And the recorded failure is there too:** §132's four-simplex line — `\{0,1,8,10,12,15\}, \{0,3,6,10,11,13\},
\{1,4,6,9,13,14\}, \{2,6,7,8,13,15\}`, 24 bad points, *"identical at `p = 12289, 65537, 1179649`, every certificate
a facet, **and the configuration has no affine symmetry `k ↦ gk + c` at all**"*. **This is a second family of
exceptions (Loc) must absorb, and unlike §138(c)'s half-cosets it is asymmetric** — so "bounded correction" cannot
be read as "symmetric configurations only". §246 should carry both obligations, not one. *(Per **S9.1**: §132 is at
`(16,8)` and §132(i) itself warns no game there sees the prize regime — so it constrains the shape of (Loc), not its
constant.)*

### S13.5 Second pass (a): through the fold. **SURVIVES, AND THE COORDINATOR'S GUESS IS EXACTLY RIGHT.**
The vacuity lemma is degree- and field-free, so it descends unchanged. And the half-coset exception **is** the
obstruction one level down, for a stated reason: a half-coset of `μ_M` is a **coset of `μ_{M/2}`**, so after the
quotient by `μ_2` §138(c)'s counterexample becomes an ordinary coset union — the expected answer at the next level.
§206.5 already states the mechanism (*"a certificate one half-octave higher, at the rung `M + M/2`"*), and §206.1's
pull-back lemma is the transport. **Confirmed; cite §206.1 and §206.5 for it.**

### S13.6 Second pass (b): the archimedean place. **NOT APPLICABLE, FOR THE DRAFT'S OWN REASON — WITH ONE EXCEPTION.**
NS1003 §32/§47/§48 weigh **sets** (`\mathrm{mean}_σ\lvertσ(e_j(T))\rvert^2`, hump areas, the sine product). Item 2(c)
is precisely the statement that the syndrome coefficients are *"arbitrary field elements, line-dependent, not
set-only"* — so there is no Galois average to take and the second pass returns empty **for a recorded reason**, which
is the right way to report it.
**The exception is item 8(ii)**, and it has corpus neighbours the draft does not cite: **NS1002 §22** (*"THE FIRST
BRANCH IS THE SELF-INVERSIVE PENCIL"*) and **NS1002 §23** (*"THE BLASCHKE RADIUS IS PINNED FROM BOTH SIDES"*). The
"classical ambiguity is for us a symmetry" remark is the archimedean content of this section, and NS1002 §22–§23 is
where the corpus already works with self-inversive pencils and Blaschke factors.

### S13.7 Archival: NS1002 indexed, and §27 is **not** alone
`notes/PRIZE_PROOF_NS1002_20260906.md`, §21–§28 (the whole note). Techniques bearing on a gap in a **product**:
| § | title | bearing |
|---|---|---|
| **§27** | *"THE GAP THEOREM (O2ℤ) IN EXACT FORM, AND **THE FOLD DESCENT FOR GAPS** — the even/odd split of a product turns one gap at conductor `n` [into gaps one level down]"* | the method the coordinator wants |
| **§28** | *"**THE PARITY CRITERION FOR NON-LACUNARITY** — a vanishing record forces its own binomial coefficient to be even"* | **§27's immediate neighbour and the `G = 1` case**: a *criterion*, not a statement. §27's companion, and it gives *"(i) Every multiset of size `k = 2^a − 1` is non-lacunary — all `\binom kj` are odd — for every `n`"* |
| **§21** | *"THE MASTER CONGRUENCE OF A TILING PENCIL — reducing `X^n − 1` modulo the pencil's own numerator"* | a third product technique (division by the unknown factor), untried here |
| §22, §23 | self-inversive pencil; **Blaschke radius pinned from both sides** | the archimedean neighbours of item 8(ii) |
| §26 | block family `=` pairwise-disjoint-support minimum-weight codewords | the coding idiom |
**Answer: §27 is the sharpest, but §28 is its companion (the `G = 1` boundary case, with a proved family) and §21 is
a second, independent product technique.** All three should go into the task. §27 also ties itself to §99's
non-lacunarity conjecture, *"proved for `j ≤ 3` and enumerated to `N = 32`"* — **record the conductor, per S9.1.**
NS1002 is now in this lane's indexed corpus (main notes: O026, NS1001, **NS1002**, NS1003, ORTH, five lane files).

### S13.8 Coverage
§206, §132, §138, NS1002 §21–§28 and the lane files I read directly. S13.1/S13.2's sources are in the
`sampled_not_swept` stretch (2026-08-13, 2026-08-17; `1.3–9.9%` cited) — they are **positives**, found by grep, and
their neighbourhood is otherwise unsearched, so more of the Prony/BM history may exist.

---

## S14. The July Littlewood–Offord / Halász machinery against (Loc)

### S14.1 Q1 — the dictionary. **THE IDENTIFICATION HOLDS, WITH ONE SHIFT AND ONE HARD CAVEAT.**
Three parameters, carefully:
- **Halász `w`** (`halasz_w2_proof.md`) — the number of moment-curve coordinates, `v_a = (a,a^2) ∈ 𝔽_p^2`: the
  **dimension of the target**, i.e. the number of *simultaneous* linear conditions on the sign vector.
  **`[X]` Name collision inside that file:** §6.3 also uses `w` as the **rung** (*"the arity is `m = k + w`"*,
  `w = ηs`). Two different `w`s in one note — fix before quoting it.
- **G2.2's `c`** — the codimension of the flat `Σ ⊂ F[Y]_{≤m}`: the number of conditions. **Same role as Halász's
  first `w`.**
- **O026 §169's `d`** — the number of *evaluation points in one functional*, `φ = Σ_{j≤d}c_j\,\mathrm{ev}_{u_j}`. A
  different axis: `d` is the support of one condition, `c` the number of conditions. But §169 cuts its flat by
  `φ, φ∘Y, φ∘Y^2, …`, and there the two are tied, with the LO residue living in dimension **`d−1`**:
  §169's `d ≥ 3` residue is *"`v_1^2 − v_0v_2 = −Σ_{j<k}a_ja_k(u_j−u_k)^2` ... **a conic** in the ratio space
  `(a_1 : … : a_d)`: the residue is a **Littlewood–Offord problem for `d−1` subset-product ratios on a conic**."*

> **So `w = c = d − 1`.** §169's solved case `d = 2` (*"`P_n ≤ 1/(N+1−n)`"*) is `w = 1`; and **§169's open `d = 3`
> conic is exactly the `w = 2` Halász problem that `halasz_w2_proof.md` proved on 2026-07-19.** The coordinator's
> hypothesis is right, off by the one index shift.

**`[X]` But the transfer does not give (Loc), and this is the decisive point.** Halász is a **direct** (upper) bound
on a max fibre; **(Loc) is an *inverse* theorem** — that only *coordinate* flats attain the coordinate-flat count.
The direct half of (Loc) is already proved unconditionally by **G2.2**, so Halász adds nothing there.
**Where it does import: §169's `d ≥ 3` residue, which is a direct bound.** That is a real, previously unnoticed
supply line — G24 names §169(a) but never reaches for the July proof of its `d = 3` case.
Two further mismatches to carry: (i) Halász is the **±1-cube** model, (Loc)/§169 is **fixed-size subsets** —
`halasz_w2_proof.md` **§6** is in-house the bridge (*"Signed → constant weight: closing fixed `w`"*); (ii) the bound
carries a **`p^w` prefactor** and needs `p = \mathrm{poly}(s)`.

### S14.2 Q2 — standing of `halasz_w2_proof.md`. **LIVE, `[P]`, WITH ITS OWN STATED CEILING. NO `[X]` FOUND.**
Proved 2026-07-19; two harnesses (`verify_halasz_w2_bound.py`, `verify_decoupling_w2.py`). Its §6.3 *"honest scope"*
limits it, and nothing later supersedes it:
- *"**Does NOT close the prize.** The prefactor is `p^w` ... For a **constant gap** `η = Θ(1)` ... `p^w` is
  super-polynomial and **the bound is vacuous**."* — it *"resolves list-decoding within `O(1/s)` of capacity, not to
  within a constant of it."*
- *"`\mathrm{poly}(s)` requires `p = \mathrm{poly}(s)` (true for deployed fields ... **false for adversarially huge
  `p`**)"*; constants loose (*"overshoots the true `≈ 1/p^2` by `~s^2`"*); *"the **rate**, not the degree, is the
  content."*
**For (Loc) at small codimension we are in the fixed-`w` regime, which is the regime it closes** — so the ceiling
that killed it for the prize's list problem does **not** obviously bite here. That is the lead worth pursuing.

### S14.3 Q3 — which July walls are in our way (the `delta_N` comparison, redone for (Loc))
| sweep #10/#11 `[NOT FOUND]` | blocks (Loc) / the `d`-point bound? |
|---|---|
| **#10(4) poly-count of sign condensates** — *"number of `T ⊆ μ_s` for which `\{r_j\}` lie in a small GAP/Bohr set"* | **YES — this is (Loc)'s inverse half almost verbatim**, and it is recorded as genuinely absent. §10's own verdict: inverse LO *"classifies **coefficient vectors**, not the number of subgroup-supported exceptions."* **The one real wall.** |
| #10 dedicated max-fibre theorem for all `T` at `\lvert T\rvert = Θ(s)` | **NO — closed in-house at fixed `w`**: §6.3 says it closes *"the `w≥2, k=Θ(s)` max-fiber that lit sweeps #8–#11 recorded as `[NOT FOUND]`"* |
| #10 uniform **annealed** bound | **NO — we need far less.** (Loc) needs a factor `≈ (m/ν)^c` (a *constant* per codimension at rate `½`); Halász already gives `O(1/s^2)` |
| **#11 B** joint fibre of two *signed* forms, *"genuine absence"* | **NO — strictly harder**, exactly as `delta_N_vs_sweeps_10_11.md` concluded for `δ_N`: §169 has **one** functional and its shifts on subsets, not two independent signed forms |
| #10 Vinh, *LO in finite fields* | **`[NOT FOUND]` because the paper does not exist** (*"no matching title ... under that name"*) — never cite it |
**Net: one of four walls applies, and it is the inverse half.** The direct half is either proved in-house or
over-supplied.

### S14.4 Q4 — has §205–§246 ever cited this machinery? **NO. Zero citations.**
*"Halász"* / *"halasz"*: **zero** occurrences in `THE_ORTHOCENTRE_THEOREM_20260918.md` and **zero** in every lane
file. *"Littlewood–Offord"* appears in the lane files only through **O026 §153/§163/§169** — never through
`lit_sweep10`, `lit_sweep11`, `halasz_w2_proof.md`, `lit_sweep18` or `fold_moment_recursion.md`.
> **Finding for the round's record: the orthocentre programme (§205–§246, ten lane rounds) has not once cited the
> July anti-concentration machinery, including a `[P]` theorem of its own that proves the `w = 2` case of the very
> bound G24 now names as its single bottleneck.** Cause is legible: all six files sit in the
> `sampled_not_swept` stretch (2026-07-13/07-20, **1.3–1.5%** cited), so the MCP never surfaced them and the
> concordance had no entry. **S9.3 rule 1 should be extended: lane files first, then the main notes, then the
> `lit_sweep*` / `*_proof` files of the sampled stretch.**

### S14.5 Q5 — inverse LO and GAPs in `ℤ/2^m`. **NO, NOT EXACTLY — AND THE GAP HAS AN IN-HOUSE BRIDGE.**
Nguyen–Vu (`lit_sweep10` :67): *"if `ρ(\boldsymbol a) ≥ n^{-C}` over `ℤ`, then all but `εn` coordinates lie in a
proper symmetric GAP of bounded rank."*
In exponent coordinates `μ_n ↔ ℤ/2^m`: a **coset of `μ_M` is an arithmetic progression with power-of-two common
difference — a rank-1 GAP.** But the converse fails: a bounded-rank symmetric GAP in `ℤ/2^m` is a sum of boundedly
many progressions with **arbitrary** steps, and an ordinary **interval** is a rank-1 GAP that is *not* a coset of any
`μ_M`. **So the inverse-LO conclusion is strictly weaker than (Loc)'s: "GAP of bounded rank" ⊉ "coordinate flat".**
> **The bridge exists in-house and is the thing to check: ORTH §194** — *"the window and the exponent set must pack,
> **an interval tiles only with a sublattice (the fold)**"*. That is precisely "GAP `⟹` coset, under a packing
> hypothesis". Two caveats: Nguyen–Vu is over `ℤ` (Nguyen–Wood Thm 7.3 is the `ℤ/pℤ` form, and needs `p ≫ n^C`),
> and §194's packing hypothesis must be supplied by the problem, not assumed.
**So Q5's answer is "no, but the missing implication is banked".** That is the shape of the remaining work: not a
new theorem, a transfer with one in-house lemma.

### S14.6 Index additions
Now in this lane's indexed corpus: **NS1002 §21** (the master congruence), **§27** (the fold descent for gaps),
**§28** (the parity criterion for non-lacunarity) — see S13.7 — plus, new this round, the July anti-concentration
cluster: `halasz_w2_proof.md` `[P]`, `lit_sweep10_Littlewood_Offord_signlayer.md`,
`lit_sweep11_condensate_joint_LO.md`, `lit_sweep18_conditioned_R_k.md`, `delta_N_vs_sweeps_10_11.md`,
`fold_moment_recursion.md`, `lens_ag_combinatorial.md` §5.

### S14.7 Coverage
All files in S14 I read directly. The cluster is in the thinnest stretch of the whole corpus (2026-07-13/07-20,
`1.3–1.5%` cited), so **more July machinery of this kind is likely and unsearched** — in particular
`fold_moment_recursion.md` and `lit_sweep18_conditioned_R_k.md`, which I indexed but did not read.

---

## S15. Fold test (twice) on §247 (the fold descent as a machine) and §248 (the central-limit reading)

### S15.1 Q1 — minimal indices under the fold. **PARTIALLY BANKED, AND ITEM 4's HEADLINE IS BANKED OUTRIGHT.**
Not in O026/NS1001/NS1002/NS1003/ORTH. **It is in the 2026-08 round notes**, which no lane has indexed:
- **`notes/PRIZE_PROOF_ROUND21_20260815.md`** — *"total degree `≤ σ` (**U2, Kronecker minimal indices**)"* and :62
  *"**minimal indices sum to `≤ σ`**; with `t+1−σ ≈ 10^6` kernel directions and `Σε_j ≤ σ`"*. So **`Σε` as the
  governing bounded quantity is banked**, as an inequality rather than a conservation law.
- **`notes/SESSION_SYNTHESIS_20260815.md`** :44 — *"**U1–U3** (R21) | **the fold descent is a norm** and is vacuous
  off the aligned sector; Kronecker minimal indices `⟹` 4098 dimensions and one rational curve"*.
  **`[X]` §247 item 4's headline — *"Splitness descends as a **norm**"* — is R21's U1–U3, 2026-08-15.** Credit it.
- **`notes/SYSTEMATIZATION_410_430.md`** :76 (`LAY.FOLD`, R429-B) and `notes/CHAIN_PARAMETRIC.md` :98 —
  *"layer `r`'s minimal index `= 2^{ℓ−r} − 1`; **the layer stack is the fold tower**"*: a per-level formula for the
  minimal index under the fold, for one family.
- **NS1001 §8** :210 — the scroll *"of dimension `a`, degree `a`, in `ℙ^{2a−1}` when the pencil is generic: **all
  Kronecker minimal indices equal**"*.
> **Verdict: the *objects* (Kronecker minimal indices, their sum, their behaviour under the fold) are banked in four
> places; the *conservation law* — `Σε_i = n−N` exactly, at every level, with the rank doubling — is not found.**
> Claim the conservation, not the framework, and cite R21 for the norm.
*(Coverage: R21 is 2026-08-15, `SYSTEMATIZATION` 2026-08-24 — the `2.4–9.9%` buckets. The 2026-08 **round notes**
are a systematic blind spot of this lane's concordance; see S15.7.)*

### S15.2 Q2 — how many carries? **THREE OBJECTS, SEVEN NAMES. The typology is right; the novelty is not.**
The draft's three are genuinely distinct cohomological types. But each already has older aliases:
| type | draft's name | older aliases in the corpus |
|---|---|---|
| **`H^2`, extension** | the sheet carry `c(b,b') = 2^{m−1}[b+b' ≥ 2^{m−1}]` | **O026 §38(W)** — the **wrap**, *"`Q \bmod (2, x^h+1)` is the crossing number"*, `[⌊σ/h⌋ \text{ odd}]`; **NS1003 §51(e)** — the carry **`q(S̄) = ⌊ΣS̄/h⌋`**; **NS1003 §53** — the *"**carry dichotomy** (THE_PROOF §6)"* row |
| **`H^1`, Galois** | `κ_g(s) = ⌊gs/n'⌋` (§221.2 / G8) | **O026 §39** — *"**THE COCYCLE RATIO**"*; **O026 §56** — the lift operator as *"the sampler **coboundary** `1 + σ_3` twisted by `(e_2+1) + e_1F`"* |
| **split-pair** | NS1003 §54–§55 (Lucas) | — (distinct; S10.1 already checked this) |
> **Blocking finding, stated plainly: the `H^2` carry is not new — it is O026 §38's *wrap*, which the corpus has used
> since 2026-09-02, and NS1003 §51(e)'s `q(S̄)`.** The two are the same cocycle, §38's being the multi-term
> evaluation (`⌊Σ/h⌋` is the accumulated 2-cocycle along a sum). **What *is* new is the identification with the
> extension class of `1 → μ_2 → μ_n → μ_{n/2} → 1` and the observation that it is non-zero because `μ_n` is cyclic.**
> I find **no** earlier computation of that class and no earlier identification of the sheet group with an extension
> class. So: keep item 4's cohomological reading, drop any implication that the carry itself was unnamed, and say
> "three types, seven names, one of them newly identified as an extension class".

### S15.3 Q3 — O026 §165. **THE NAMING IS BANKED; THE TOOL IS NOT; THE VARIABLE IS NEW.**
§165 says, of its layer-2 residue, that it is what *"the polynomial method cannot give (§161(f)) and **which is the
inverse-Littlewood–Offord statement in this setting**."* So §165 **identifies the residue as an inverse-LO
statement** — it does not supply an inverse-LO theorem. Credit it as a *naming*, not as a tool, or the section
over-claims prior art in its own favour.
**Does §165 already use the sheet variables?** Close but no: it works with `±\sqrt{τ}` (*"the fixed points `±\sqrt τ`
are excluded and the antipodal couples are again 64"*) — square roots of the **twist invariant**, not the per-point
sign torsor on `T^2`. **`e_1(T) = Σ_{y∈T^2}ε_y\sqrt y` is not there.** §248 item 1's credit line is therefore
**correct as written**, with two refinements: say "named at §165" rather than "banked", and note §165 is a
**conductor-256** statement (per **S9.1**, record the conductor).

### S15.4 Q4 — §248 item 6's `δ_N` reading. **CONFIRMED, from the sweep's own text.**
`lit_sweep10` :42: *"**Subgroup coeffs — help or hurt?** Multiplicative structure of `\{r_j\} ⊂ μ_s` tends to
**help** anticoncentration: `R_k` is controlled by **additive energies of subsets of `μ_s`**, and at `s ∼ \sqrt p`
one has near-annealed `E^+(μ_s)`"*. That is exactly the draft's claim — `δ_N`'s atoms were subgroup elements with
published energy bounds, ours are chosen by the line. **The closing sentence rests on solid ground.** (And
`delta_N_vs_sweeps_10_11.md`'s own method — "which walls are for harder problems" — is the one S14.3 reused, so the
two readings are consistent.)

### S15.5 Q5 — NS1002 §21 and §28. **§28 IS BOTH: a second technique *and* a fifth verified family.**
**§28 `[P]`+`[T]`, unconditional.** *"`e_j(T) = 0 ⟺ N_j(v) = N_j(v + n/2)` for every `v`"*, hence *"for every divisor
`d` of `n/2` and every `v`, `\#\{A : \lvert A\rvert = j, ΣA ≡ v \pmod d\}` is **even**"*, hence **`e_j(T) ≠ 0`
whenever `\binom{\lvert T\rvert}{j}` is odd** — *"an unconditional theorem covering `2^{s(k)}` values of `j`"*, at
every prime-power conductor, where O026 §99 is only `[C]` (*"proved only for `j ≤ 3` and enumerated to `N = 32`"*).
> **Two consequences the drafts should take.**
> **(i) A fifth verified family for the `G = 1` boundary**, after the half-cosets and the moment flat — and it is
> *proved*, not measured, and carries **no conductor**.
> **(ii) §248 item 5's `[C]` target is already half-built.** The draft asks for *"an inverse theorem **for
> symmetry** of the subset-sum distribution"* and says *"`e_j = 0` is the **balance** `N_j(v) = N_j(v+n/2)`"*.
> **NS1002 §28(a) proves exactly that equivalence and extracts the first unconditional consequence from it.** The
> target should be stated as "strengthen §28(a) from a parity consequence to a structure theorem", which is a much
> better-posed problem than a fresh conjecture.

**§21** (*"reducing `X^n − 1` modulo the pencil's own numerator"*) **is a division technique but scoped to tiling
pencils** — it supports §27 rather than standing beside it. **So: §27 and §28 are the two independent techniques;
§21 is auxiliary.**

### S15.6 Second pass — the archimedean place. **ITEM 3 IS RIGHT AT `w = 1` AND MISSES ITS OWN `w = 2` CASE.**
The draft's own bookkeeping is correct (gate `=` second moment; Halász `=` `2w`-th), so *"NS1003 §32(a) **is** the
multiplicative-side Halász input"* is exact **at `w = 1`**: §32(a) is `Σ_u\lvertσ_ue_j(T)\rvert^2 = (n/2)(R_j − R'_j)`,
a second moment.
> **The `w = 2` analogue is banked and uncited: NS1003 §40(a)** — *"**The fourth moment is the additive energy**.
> Expanding `\lvert p_1(ζ^c)\rvert^4` and summing over the odd `c` ... `Σ_cF^4 = H(E−E')`"*, with *"its trivial lower
> bound `k^2` is all the argument needs"*. **That is Halász's Step 3 on the multiplicative side**, including the
> diagonal-exactness question the draft says breaks. §248 item 4 should be re-aimed: the multiplicative fourth
> moment exists (§40(a)); what is missing is its **diagonal-exactness for a Möbius step** (§171), which is exactly
> what item 4 already names. **So item 4's bottleneck is right and its supporting identity is one section away.**
Through-the-fold pass: §247 *is* the fold, so the pass is internal and vacuous by construction; §248 item 1's sheet
variable folds to §202's sheet group as claimed. Nothing further found.

### S15.7 A systematic gap in this lane's concordance, now recorded
S15.1's four hits are all in **2026-08 round notes** (`PRIZE_PROOF_ROUND*`, `SESSION_SYNTHESIS_*`,
`SYSTEMATIZATION_*`, `CHAIN_PARAMETRIC.md`) — a class of file this lane has never indexed, in buckets at
`2.4–9.9%`. Combined with S14.4's July cluster, the pattern is clear: **the concordance covers the five main notes
and the lane files, and misses the round-note and lit-sweep layers entirely.** **S9.3 rule 1 extended again:**
lane files → main notes (O026, NS1001, NS1002, NS1003, ORTH) → `lit_sweep*` / `*_proof` → **`PRIZE_PROOF_ROUND*`,
`SESSION_SYNTHESIS_*`, `SYSTEMATIZATION_*`**. Roughly 2 000 round-note commits remain unswept.

---

## S16. Fold test on §249, §250, §251

### S16.1 Q3 first — the §171 test. **PASSED, WITH ONE OVERSTATEMENT TO FIX.**
§171's table has **four rows and no fifth**:
| point | `R_2^±/\text{triv}` | §251's class |
|---|---|---|
| random | `0.996` | trivial (`𝔈^c`) — not an exemption |
| **odd polygon `(g, g^3)`** | **`1.488`** | **(E2)** ✓ |
| antipodal `(g, −g)` | `7.875` | (E3) |
| polygon `+` label `(g, g^2)` | `2.965`, *"degenerate (`λ(g^2) = 0`)"* | (E1) ✓ |
> **No unexplained entry. The classification survives its cheapest test**, and the `1.488` is exactly where the
> draft puts it — the `R_2^±` column of `(g, g^3)`, against the predicted `3/2`. ✓

**`[X]` But "predicts the table entry by entry" overstates, in two ways.**
1. **(E3) measures `7.875`, not `3/2`.** §251 predicts `R_2/D_2 → 3/2` for *both* (E2) and (E3), and then explains
   the excess qualitatively by the sign in `λ(−y) = −1/λ(y)`. §171's own text agrees on the *mechanism* (*"the
   signed relation set is the full orbit of the balanced one"*) — but a factor of `5.25` between prediction and
   measurement is an **explanation, not a prediction**. Say "predicts (E1) and (E2); accounts for (E3)".
2. **Only the `R_2^±` column is in scope.** §171 also measures `R_3^±` and `R_4^±` (`2.442`, `4.175` at `(g,g^3)`),
   and §251 item 8 concedes `k ≥ 3` is *"not done"*. So the claim covers one of three measured columns.
**Net: the falsifiable prediction is real and it holds — for (E1), (E2), and the `k = 2` column.**

### S16.2 Q1 — §249's composition. **NOT FOUND. But two *sharper* routes are banked, and item 6 understates itself.**
No prior statement of the form "half-turn symmetry of the subset-sum distribution on a window forces periodicity"
in O026/NS1001/NS1002/NS1003/ORTH or in the `PRIZE_PROOF_ROUND*` / `SESSION_SYNTHESIS_*` / `SYSTEMATIZATION_*`
class. **The composition is new.** Two corrections follow, and the first is the most valuable finding of the round:

> **`[X]` §249 item 6 gives away a factor of two that NS1003 §65 does not charge.** §65(ii) reads:
> *"If `\hat f` vanishes on `a` consecutive nonzero frequencies, **anywhere**, then `f` is periodic with period
> `n/2^{⌊\log_2a⌋}`, **and with period `n/2^{⌊\log_2a⌋+1}` when the window contains a multiple of `2^{⌊\log_2a⌋}`
> of exact valuation (as the top window `[1,a]` does)**."*
> **The anchored window is exactly the case §65 singles out for its sharp clause.** So item 6's conclusion should be
> `M = 2^{⌊\log_2e⌋+1}`, not `2^{⌊\log_2e⌋}` — and since `2^{⌊\log_2e⌋+1} > e`, that is **`M ≥ e+1`: the target
> exactly, with no factor-2 loss.** Item 6's remark *"the factor `2` is §65's own floor, not a loss of the
> argument"* is **wrong** — §65 removes that floor precisely on the anchored window.

> **Second, `§65` is not the only route, and the other one is anchored too.** **ORTH §168 Cor (the ruler)** —
> *"`T` is a union of cosets of `μ_{2^s}` `⟺ p_{2^i}(T) = 0` for `i = 0,…,s−1`"* — needs only the **dyadic** power
> sums `p_1, p_2, p_4, …`, all of which lie inside `[1,e]` whenever `2^{s−1} ≤ e`. **That yields the same
> `M = 2^{⌊\log_2e⌋+1}` from the same window, by a different and more elementary argument.** Two independent
> banked routes to the sharp conclusion; item 6 uses the blunt clause of one and cites neither alternative.

**Also correct, and worth keeping:** §65(ii)'s *"anywhere"* confirms that **the anchor is not needed by §65** — it is
needed by the **Newton transport** (item 5). §249's diagnosis of where the anchor bites is right; only its
accounting of the cost is not.

### S16.3 Q2 — §250 item 2. **THE VERDICT IS BANKED AS A NAMED TERM; THE MECHANISM IS NEW.**
*"MacWilliams-blindness"* is an **established corpus term**, not a new finding: `notes/audit_refs_listdecoding.md`
§1.3 is headed *"Consistency with **MacWilliams-blindness** — CHECKED, and they are NOT in tension"*, and its
verdict row reads *"**BGM is NOT in tension with MacWilliams-blindness; it supports it**"*, with :70 discussing what
*"the MacWilliams argument needs"*. So §250 should say *"the corpus's MacWilliams-blindness, explained"*, not assert
it as new.
**What is new and is the section's real contribution:** the **grading `\hat N_j(u) = e_j(T^u)` by `v_2(u)`**, and
the consequent *mechanism* — one shell versus all shells. I find no prior statement of that grading. Note also
`audit_refs_listdecoding.md` :98's own complaint — *"against MacWilliams-blindness, **which I did not find recorded
anywhere**"* — i.e. the term was in use with **no recorded derivation**. **§250 item 2 supplies exactly the missing
derivation, and should be framed as closing that gap.**
**The ratio `A_{2d}/P_d ≍ p^{2d−w}/2^{2d}`: not found by name** anywhere in `notes/`. If it is a lane measurement,
cite the lane; if it is in the round-note layer, it is unswept (S15.7).

### S16.4 Q4 — the fold identity `E(T) = M^3E(C)`. **NOT FOUND.**
Swept the energy material: NS1003 §40(a) (*"the fourth moment **is** the additive energy"*), §49(d) (the wave energy
`W(T) = 2^k + Σ_{l≥2}2^{k−2l}(D_l−D'_l)`), O026 §127(c). **The additive energy of `T` is a banked object; the
coset-union fold identity `E(T) = M^3E(C)` is not**, and neither is its corollary that the energy ratio is a
quotient invariant. Claim it. *(Per **S9.1**: it is an exact identity with no conductor — record it as such, and it
belongs on §250 item 8's own list of exact identities, where the draft already puts it.)*

### S16.5 Q5 — the no-coset lemma. **NOT FOUND.**
Swept NS1001 §8 (the Möbius involution with its `⌊N'/2⌋` pair count), O026 §170, G18, and the pencil sections.
No statement that `λ(Ω)` avoids every `μ_M`-coset for `M ≤ ν`. **New**, though elementary enough that it is
low-value to contest; its worth is item 2's *reading* — that the degeneracy is an **involution, not a subgroup** —
which corrects §248 item 5's chain guess and is the part to foreground.

### S16.6 Second pass, and a standing item
**Archimedean (the pass that mattered):** carried out in S16.2 — §65's hypotheses travel, its `a` consecutive
vanishing frequencies need **not** be anchored, and its floor is **sharper** than `2^{⌊\log_2e⌋}` on precisely the
anchored window. **Through the fold:** §250 item 2's grading *is* the fold pass, internally — `u = 2u'` is
`e_j((T^2)^{u'})`, so the statement is self-dual under the fold and survives by construction.
**`(★′)`:** still running; **the cross-check remains owed and unperformed by this lane.** Nothing in §249–§251
depends on it, so it is not blocking this round — recording it so it is not lost.

---

## S3. Standing notes

- **Do not cite** `K.coding.margin_17_5_bits` (REFUTED) or `K.lattice.tiv_is_an_ntru_object` (SUPERSEDED →
  `K.lattice.ring_sis_not_ntru`). `M.dirt_demand_26_4` is SUPERSEDED → `M.dirt_bound`.
- **Open quarantine item** (MCP): the size of the kernel `K` — `n^3/16` (O §40) against `n^3/2` (O §45–§46), *"a factor
  of 8 apart, in the same arc, both stated without noting the discrepancy"*. Unresolved; flag it if a lane leans on `|K|`.
- **Citation hygiene, load-bearing:** `notes/audit_refs_listdecoding.md` — Lam–Leung gives the *weight* statement
  (`W(2^v) = 2ℕ`, Cor 5.6), not the *structure*; Remark 5.3 says the structural representation **fails for `r ≥ 3`**.
  Cite the corpus's own four-line proof for the structure.
- The MCP `negative_ledger` returned **empty** for the technique string "archimedean / L2 / energy / sine product" —
  that is an *unindexed* technique name, not a clean bill; re-query with a narrower technique before relying on it.

**The prize is not proved.**
