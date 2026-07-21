# Lit sweep #32: Quantitative toric MM, vanishing sums mod p, DM counting, RS↔MM bridge

*2026-07-21. Follow-up to #31. Same discipline: theorem numbers; answered / partial / **[NOT FOUND]**; paper-states vs inferred. Closed topics skipped (Voloch/Koymans, Evertse ESS, GUV 6.9, KSV, deep holes, GS/Johnson, Weil-on-μ_n, generic capacity, energy, MacWilliams).*

---

## Executive summary

| Q | Exact ask? | Headline |
|---|---|---|
| **1** Quantitative toric MM | **Partial** | Isolated torsion bounds **independent of order `n`**, but constants explode in ambient dim `r`; poly(`n`) with `r=Θ(n)` **[NOT FOUND]**; split-prime reduction count **[NOT FOUND]** |
| **2** Vanishing sums mod `p` | **Partial** (structure/weights FOUND; counting **[NOT FOUND]**) | Lam–Leung `W_p(m)`; Dvornicich–Zannier Conway–Jones mod `ℓ`; completely-split case is where weight classification **fails** |
| **3** DM / F-sets → counting | **Partial** | Finite/`Frob`-trivial ambient → structure collapses to finite set; automaton corollaries = decidability, **not** poly(`n`) counts **[NOT FOUND]** |
| **4** RS↔MM bridge; Kalev mechanism | Bridge **[NOT FOUND]**; Kalev mechanism **FOUND** | No published RS-list / unit-eq / MM link; Kalev uses **derivatives**, not PV powers; squaring ≠ PV relation |

**For the programme:** char-0 toric MM gives finiteness of isolated torsion points with bound depending on `(r,deg)` only — useless when `r=Θ(n)`. Mod-`p` vanishing-sum literature classifies **weights**, not block-free fibres. No prior art packages syndrome fibres over `μ_n` as Manin–Mumford.

---

## Q1 — Quantitative toric Manin–Mumford

### What the literature bounds (paper states)

Toric MM / Laurent: if `V ⊂ 𝔾_m^r` contains no positive-dimensional torsion coset, then `V ∩ (torsion)^r` is **finite**. Quantitative work bounds either:
- `N_tor(V)` = **number of maximal torsion cosets** in `V`, or
- the number of **isolated** torsion points (`0`-dimensional maximal cosets).

These bounds are **independent of the order** of the torsion points (hence independent of `n` for points of order dividing `n`).

| Cite | Statement |
|---|---|
| Beukers–Smyth, *Cyclotomic points on curves*, Millennium NT I (2002) | Curve in `𝔾_m^2`: ≤ `22 vol_2(Δ)` isolated torsion points (Newton polytope); ≤ `11 (deg f)^2` for plane curves |
| Ruppert, J. reine angew. Math. **435** (1993) | Algorithm + conjecture: ≤ `c_r ∏ d_i` for multidegree |
| Aliev–Smyth, Forum Math. **24** (2012) | Explicit (constructive) bounds on `N_tor(r,d)`; Evertse–Schmidt baseline `N_tor(r,d) ≤ (11d)^{r^2} · …`; conjecture ≤ `c_r vol_r(Δ)` for isolated points |
| David–Philippon; Amoroso–David / Amoroso–Viada | Polynomial-in-`δ` bounds for isolated torsion / small-height points; exponents involve ambient dimension heavily |
| **César Martínez**, Crelle (arXiv:1509.05898), **Thm 1.3** | `deg(V_tors^j) ≤ c_r δ^{r−j}` with `c_r = ((2r−1)(r−1)(2^{2r}+2^{r+1}−2))^{r·dim V}` |
| Same, **Thm 1.4 / Cor 1.5** | Proves Aliev–Smyth & Ruppert conjectures: isolated torsion ≤ `c̃_r vol_r(Δ)` |
| Schmidt; Rémond | Earlier `N_tor` bounds via ESS / thickness |

**Uniform MM** (Kühne 2021; Dimitrov–Gao–Habegger; Gao–Ge–Kühne): uniformity for **curves in Jacobians** / abelian schemes — different ambient (fixed-dim abelian varieties), not `𝔾_m^r` with growing `r`.

### Dependence on order `n` vs ambient dim `r`

**Paper states:** the isolated-torsion count is bounded by a constant depending on `r` and `deg V` (or Newton volume) **only**. So for fixed `V`, the number of points of order dividing `n` outside positive-dim torsion cosets is `O_{r,deg}(1)` — better than poly(`n`), but the implied constant is the issue.

**Does any bound scale polynomially in `n` with `r = Θ(n)`?** **[NOT FOUND].**

- Martínez `c_r` already contains `2^{Θ(r²)}` factors raised to power `r·dim`; Aliev–Smyth / Evertse–Schmidt are worse.
- No paper found that replaces this by `n^{O(1)}` when ambient dimension grows with `n`.
- **Inference (flagged):** when the variety itself depends on `n` (e.g. power-sum equations in `m=Θ(n)` variables), one is not in the “fixed `V`, vary torsion order” regime these theorems address.

### Reductions mod a completely split prime

**Positive char MM (structure):** Scanlon, *A positive characteristic Manin–Mumford theorem*, Compositio **141** (2005) — Zariski closure of torsion intersection is a finite union of **special** subvarieties, with isotrivial / finite-field components handled carefully. Direct char-0 translation fails.

**Arithmetic pencils / reductions:** Corvaja–Masser–Zannier-style work (e.g. arXiv:2105.12027) treats reductions of Galois orbits of torsion as special cycles — **structure**, not a poly(`n`) count of `V(𝔽_p) ∩ μ_n^r`.

**Quantitative toric MM over `𝔽_p` / completely split `n|p−1` giving poly(`n`) isolated `μ_n`-points with growing `r`:** **[NOT FOUND].**

---

## Q2 — Vanishing sums of roots of unity mod `p`

### Weight-set structure in finite fields — **FOUND**

**Cite.** T.Y. Lam, K.H. Leung, *On vanishing sums of m-th roots of unity in finite fields*, arXiv:math/9605216 (MSRI 1996-028).

**Paper states:**
- Defines weight set `W_p(m)` = possible weights of vanishing sums of `m`-th roots in char `p`.
- **Thm 2.6:** if `m=ℓ^a` and `Φ_m` remains **irreducible** mod `p`, then `W_p(m) = ℕp + ℕℓ`, and minimal vanishing sums are (up to rotation) `p·1=0` and `1+α+⋯+α^{ℓ−1}=0`.
- **Remark 2.7:** irreducibility is **essential**. Counterexamples when `Φ_m` **splits completely** mod `p`: Ex. 2.1 (`p=11,m=5`: weight `3∈W_11(5)`), Ex. 2.4 (`p=31,m=3`: exotic weights). Completely-split case is exactly where the clean weight classification **fails**.
- When `m|(p−1)` (roots in `𝔽_p`): Thm 3.1 / Cauchy–Davenport analysis of sumsets `n∗H` for `H=μ_{m_0}⊂𝔽_p` — describes when large weights enter `W_p(m)`, not a census of configurations.

### Congruence vanishing in cyclotomic integers — **FOUND** (structure)

**Cite.** R. Dvornicich, U. Zannier, *Sums of roots of unity vanishing modulo a prime*, Arch. Math. **79** (2002), 366–370.

**Paper states (zbMATH summary / abstract):** if `Σ a_i ζ_i ≡ 0 (mod ℓ)` for a rational prime `ℓ`, with no proper subsum ≡0, then the same Conway–Jones constraints hold as for exact vanishing: `Q=lcm(ord ζ_i)` squarefree and `Σ_{p|Q}(p−2) ≤ k−2`.

This is a **constraint on orders/weights** of minimal relations mod `ℓ`, not a count of solutions in `μ_n ⊂ 𝔽_p`.

### Nearby objects (not the ask)

| Object | What it gives | Match? |
|---|---|---|
| Circulant rank over `𝔽_p` (MacWilliams–Mann–…) | `rank = n − deg gcd(f,x^n−1)` | Linear-algebraic; not subset-counting |
| Davenport constant `D(C_n)=n` | Zero-sum **products** in cyclic groups | Wrong operation (multiplicative vs additive root sums) |
| OEIS A103314 | `#` zero-sum subsets of `μ_n` **in ℂ** | Char-0; for `n=2^v` gives `2^{2^{v−1}}` — exponential, not a mod-`p` theorem |
| Char-0 Lam–Leung (J. Algebra 2000) | Weight set `ℕ`-span of prime factors of `m` | Done in #31; not mod `p` |

### Counting / structure of vanishing configurations in `μ_n ⊂ 𝔽_p` — **[NOT FOUND]**

No paper found that counts (or polynomially bounds) the number of distinct nondegenerate vanishing sums / prescribed-weight subsets of `μ_n ⊂ 𝔽_p` in the completely-split regime `n|p−1`. Closest: weight-set membership (Lam–Leung) and Conway–Jones-type constraints (Dvornicich–Zannier).

---

## Q3 — Derksen–Masser with finite-order Frobenius; counting corollaries

### Structure when ambient is finite / Frob has finite order — **Partial FOUND**

**Cite.** Derksen–Masser, *Linear equations over multiplicative groups, recurrences, and mixing I*, Proc. LMS (2012); II; Moosa–Scanlon F-sets; Derksen, Invent. Math. **168** (2007) (p-automata / SML).

**Paper states (DM I):** `V(G)` is an effectively computable finite union of sets involving ≤`n−1` Frobenius operators and linear cosets; isotrivial case handled via Moosa–Scanlon F-sets.

**When `G` is finite (pure torsion):** `V(G)=V∩G^{dim}` is a **finite set**. The infinite Frobenius-orbit pieces of the function-field theory cannot produce infinite families inside a finite group. Effectivity still holds (enumerate).

**When Frobenius acts with finite order** (on `𝔽_p`, Frob = identity on the base field; on `μ_n⊂𝔽_p`, Frob acts trivially): **Inference (flagged)** — F-set / Frobenius-twisted coset description collapses to ordinary torsion cosets / finite unions of cosets. DM do **not** paper-state a separate “finite-order Frobenius counting theorem” with a poly bound.

**Paper states (DM):** size of solutions **cannot** be bounded uniformly in `V` for fixed `G` (examples). So even the structure theory warns against ESS-style uniform counting.

### Automaton / p-automatic counting corollaries — **Partial; poly bound NOT FOUND**

| Cite | Paper states | Counting? |
|---|---|---|
| Derksen, Invent. Math. **168** (2007) | Zero sets of linear recurrences in char `p` are `p`-automatic / `p`-normal | Structure + decidability |
| Adamczewski–Bell, arXiv:1205.4091 | Vanishing coefficients of algebraic power series → `p`-automatic; emptiness / finiteness / periodicity **decidable**; automaton effectively produced | Decidability, not `|Z|≤poly` |
| Moosa–Scanlon / “F-sets and finite automata” (JTNB) | F-sets are F-automatic | Same |
| Recent automatic-complexity bounds (e.g. arXiv:2408.00750) | State-count upper bounds (often exp / tower in parameters) | Upper bounds on **automaton size**, not on geometric `#V(μ_n^k)` |

**Counting consequence of the form** “nondegenerate solutions of `k`-term unit equations in `μ_n⊂𝔽_p` number ≤ `n^{O(1)}` via automaton state count”: **[NOT FOUND].**

---

## Q4 — Prior art on the bridge; Kalev–Ta-Shma mechanism

### RS list-size / syndrome fibres ↔ unit equations / Manin–Mumford — **[NOT FOUND]**

Searched: “list decoding torsion points”, “Reed-Solomon roots of unity list size”, Kopparty subgroup evaluation, “power residue codes list decoding”, RS↔Manin–Mumford.

**What exists nearby (not the bridge):**
- FRI / BCIKS / ABF ePrint 2026/680 / Diamond–Gruen / `rs-mca`: smooth `μ_{2^v}` evaluation domains; list-size and MCA as **open** combinatorial problems — **no** appeal to unit equations or toric MM.
- Kopparty et al.: multiplicity codes, subspace polynomials, list decoding of **folded** RS / multiplicity — different algebraic engine.
- Power-residue / cyclic codes: classical weight distribution; not framed as Manin–Mumford.

**Explicit connection** “RS list size on multiplicative subgroups = counting torsion points on a power-sum / syndrome variety outside torsion cosets”: **[NOT FOUND]** as a published theorem or even a survey claim. (Programme packaging is distinctive here.)

### Kalev–Ta-Shma 2022 — mechanism dissected (**FOUND**)

**Cite.** I. Kalev, A. Ta-Shma, *Unbalanced Expanders from Multiplicity Codes*, APPROX/RANDOM 2022 (LIPIcs; ECCC TR22-073).

**Paper states (abstract / §1.1 comparison):**
- **GUV / Parvaresh–Vardy:** close the polynomial ring to a finite field; associate each message polynomial `f` with **related field elements** via the PV relations `f_i = f^{h^i}` (power maps in an extension). Losslessness analysis uses that algebraic dependence.
- **Kalev–Ta-Shma:** associate `f` with its **iterated Hasse/ordinary derivatives** `(f, f', …, f^{(s)})`. Analysis reduces to solving a **differential equation** `Q(T, f, f', …, f^{(s)})=0` over `𝔽_q`, using Kopparty’s multiplicity-code list-decoding techniques and classical differential-algebra (Ritt separants).

**Is the same relation inducible on a 2-power multiplicative subgroup by the squaring map?**

**Paper does not claim this.**  

**Inference (flagged), mechanism-level:**
- Squaring `x ↦ x^2` on `μ_{2^v}` is the standard FRI fold / dyadic projection — a group endomorphism, **not** the PV power map `f ↦ f^h` in a degree-`h` extension used to link several evaluations of related polynomials.
- Derivatives (Kalev) are differential, not multiplicative; squaring does not manufacture derivative relations.
- Therefore: squaring on `μ_{2^v}` does **not** reproduce either the PV algebraic relation or the Kalev differential relation. FRI’s fold and PV/Kalev condensers are different engines.

---

## Programme implications

1. **Toric MM** explains char-0 vacuity of *types* of torsion solutions (finitely many isolated points) but supplies no poly(`n`) bound when the number of variables is `Θ(n)`.
2. **Mod-`p` vanishing sums** are most developed exactly where `Φ_n` is irreducible — the opposite of completely split `n|p−1`. Split examples in Lam–Leung show exotic small weights; no counting theorem fills the gap.
3. **DM / automata** give algorithms and decidability in char `p`, not the quantitative gas bound.
4. **Bridge to coding theory:** open as literature; Kalev is a derivative-based alternate to PV, not a hint that squaring on FFT domains yields lossless RS condensing.

---

## Bibliography (anchors)

1. Beukers–Smyth (2002); Ruppert, Crelle 435 (1993); Aliev–Smyth, Forum Math. 24 (2012).
2. C. Martínez, arXiv:1509.05898 / Crelle — Thms 1.3–1.4, Cor 1.5.
3. Amoroso–Viada; David–Philippon; Kühne; Gao–Ge–Kühne (uniform MM — abelian, not toric-growing-`r`).
4. Scanlon, Compositio 141 (2005) (pos-char MM).
5. Lam–Leung, arXiv:math/9605216 — Thm 2.6, Rem 2.7, Ex 2.1/2.4.
6. Dvornicich–Zannier, Arch. Math. 79 (2002).
7. Derksen–Masser I/II; Moosa–Scanlon; Derksen Invent. 168 (2007); Adamczewski–Bell arXiv:1205.4091.
8. Kalev–Ta-Shma, APPROX/RANDOM 2022 / ECCC TR22-073.
9. ABF ePrint 2026/680; BCIKS; `rs-mca` (nearby, not MM-bridge).
