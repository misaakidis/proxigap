# Literature review — the physics and mathematics behind the 2-adic "no-dark-state" program

**2026-08-31, S lane.** Executed against the open web on 2026-08-31 from
`notes/PROMPT_LITREVIEW_physics_20260831.md`. Scope as instructed: the *tools*,
not the target statement. No RS / proximity-gap / SNARK literature; no
circulant-Hadamard genre.

**Literature only. Nothing here proves safety(3) and nothing here moves the prize.**

**Evidence discipline.** `[F]` = primary source fetched and read in this session ·
`[S]` = located by search, abstract/metadata level only · `[D]` = derived and
verified computationally in this session (script: `experiments/lit_checks_20260831.py`).
Page numbers marked `[S]` were not checked against the printed article.

---

## 0. HEADLINE — the six things that matter

> ### Five of our "home-grown results" are classical, one of them is classically **stronger than we state it**, and the physics half of the dictionary is a vocabulary, not a source of theorems. The single highest-value import is the 1991 repeated-root minimum-distance formula, which replaces the depth–weight bound and the uncertainty relation with a strictly sharper law — and which, combined with our own measured mass quantization, caps every phase member's depth at `h/2`.

1. **The depth–weight bound (#3) is known and weaker than what is known.**
   Castagnoli–Massey–Schoeller–von Seemann (1991) and van Lint (1991) give the
   *exact* minimum distance of `(z^D) ⊆ 𝔽₂[y]/(y^h−1)`. Our `v_z(m_A) ≤ h − h/|A|`
   is the un-rounded shadow of it. **The sharp law is**
   > `v_z(m_A) ≤ h − h/2^{v₂(|A|)}`, with equality **iff** `A` is a union of
   > cosets of the subgroup of order `2^{v₂(|A|)}`.
   >
   > *Only the 2-part of the support buys depth.* `[D]` exhaustive at `h = 8, 16`;
   > divisibility input re-verified at `h = 32`.
   **Immediate corollary for the corpus:** mass quantization (`|S| ≡ 2 mod 4`,
   measured robustly at `h = 16, 32, 64`) gives `v₂(|S|) = 1`, hence
   **`v_z(m_S) ≤ h/2` for every phase member** — where the current bound only
   yields `≈ h − h/6`. See §1, §12 row 3, §13 P1.

2. **The Fredholm alternative (#4) is a textbook permutation-module computation.**
   `coker(σ₃−1)` on `𝔽₂[ℤ/h]` is free on the `⟨3⟩`-orbits; the residual `⟨−1⟩`
   action splits them. `[D]` verified `κ = 2…8`: exactly `2κ−1` orbits, exactly
   **three** `−1`-fixed orbits — `{0}`, `{h/2}`, `{h/4, 3h/4}` — and `κ−2`
   swapped pairs. That *is* `𝔽₂[C₂]^{⊕(κ−2)} ⊕ 𝔽₂^{⊕3}`, on the nose. The
   physics name for the same statement is **Morris–Shore** (§4). See §2, §5.

3. **The jump law (#1) is one line of Lucas' theorem.**
   `(σ₃−1)z^n = z^n[(1+w)^n − 1]` with `w = z + z²`; the least `j` with
   `C(n,j)` odd is `j = 2^{v₂(n)}`; hence depth `= n + 2^{v₂(n)}`. `[D]` verified
   `n = 1…31`. The ambient framework is standard: `σ₃` is multiplication-by-3 on
   the multiplicative formal group, i.e. the cyclotomic character `3 ∈ ℤ₂^×`
   acting through the Nottingham group (§10).

4. **The dispersion relation is *not* the Vladimirov spectrum** — mark the claim
   down. Vladimirov's operator has symbol `|ξ|_p^α` and Kozyrev-wavelet
   eigenvalues `p^{α(1−j)}` in the *scale* index; our `E(n) = 1/|n|₂` is a
   depth-**gain** indexed by the mode number's own valuation, on a nilpotent
   operator in characteristic 2 with no `L²` spectral theory. The honest
   statement is a formal coincidence at `α = −1`. **Speculative.** (§3, §14.)

5. **The physics half of the dictionary buys vocabulary, not lemmas.** Morris–Shore
   gives the exact algebraic content of "dark state" (kernel of the coupling
   matrix, count `= |n_g − n_e|`) and it is our Fredholm alternative. The
   sharpest *no-go* template in that literature is the
   irreducibility/commutant criterion (Evans 1977, Frigerio 1978): **no dark
   state ⟺ trivial commutant** — a Schur's-lemma statement, and the one genuinely
   actionable proposal on this side (§13 P2). 't Hooft matching, Kitaev,
   Kramers and superselection contribute *proof shape* only; nothing transfers
   as a theorem. Say so in the paper.

6. **Two unexploited neighbourhoods.** (a) **Olson's 1969 Davenport-constant
   proof** is *literally* our method — a long sequence forced into a high power
   of the augmentation ideal, contradicted by the nilpotency degree — and it is
   the obvious template for the open "tower collision" item. (b) The line
   condition `(1+q)^h | Ẽ₃(q)` is a **mod-2 Prouhet–Tarry–Escott condition**;
   the Massey–Costello–Justesen *weight-retaining property* (1973) is the
   ready-made tool for the "spread / solo window / companion" laws. (§9, §13.)

---

## A. Terminology to adopt (and what to stop calling things)

| Our internal name | Established term | Source |
|---|---|---|
| depth / `z`-adic valuation | **radical (Jennings/Loewy) filtration** of `𝔽₂[C_{2^κ}]` | Jennings 1941 |
| chain ideal `(z^D)` | **repeated-root cyclic code** of length `2^κ`; an ideal of a **chain ring** | CMSvS 1991; van Lint 1991 |
| depth–weight bound | **minimum distance of a repeated-root cyclic code** | CMSvS 1991 |
| subgroup-norm ideal `z^{h−2^t}` | **relative norm / trace element** of a subgroup; boundary ideal of the Loewy series | Jennings 1941; Passman 1977 |
| Fredholm alternative | **coinvariants of a permutation module** (`H₀(⟨3⟩, 𝔽₂[X])` free on orbits) | Webb 2016 §6 |
| "mass modes + charge doublets" | the **`⟨3⟩`-orbit set with its residual `⟨−1⟩`-action** | `[D]` §2 |
| the sampler `σ₃` | **multiplication-by-3 on `Ĝ_m`**; the image of `3 ∈ ℤ₂^×` in the **Nottingham group** | Camina 2000; Fontaine–Wintenberger 1979 |
| jump law | the **depth/ramification-break calculus**; content = **Lucas' theorem** | Sen 1969; Lucas 1878 |
| dark state / no-dark-state | **Morris–Shore dark manifold**; no-go = **trivial commutant / irreducibility** | Morris–Shore 1983; Evans 1977 |
| block surgery | **anomaly matching + inflow** (index invariant under deformation, evaluated on a reference) | 't Hooft 1980; Callan–Harvey 1985 |
| the line condition | a **mod-2 Prouhet–Tarry–Escott** condition | Prouhet 1851; Borwein 2002 Ch. 11 |

---

## 1. Repeated-root cyclic codes of length `2^κ` — **the load-bearing target**

**Canonical references.**

- G. Castagnoli, J. L. Massey, P. A. Schoeller, N. von Seemann, *On repeated-root
  cyclic codes*, IEEE Trans. Inform. Theory **37**(2) (1991) 337–342. `[S]`
  Parity-check matrix via the Hasse derivative; minimum distance of a repeated-root
  cyclic code expressed through a simple-root code.
- J. H. van Lint, *Repeated-root cyclic codes*, IEEE Trans. Inform. Theory
  **37**(2) (1991) 343–345. `[S]`
- J. L. Massey, D. J. Costello, J. Justesen, *Polynomial weights and code
  constructions*, IEEE Trans. Inform. Theory **19**(1) (1973) 101–110. `[S]`
  The **weight-retaining property**: any `𝔽_q`-combination of `(x−c)^i` has weight
  at least that of its lowest-index term. This is the tool behind everything below,
  and behind our line laws (§9).
- S. D. Berman, *Semisimple cyclic and Abelian codes II*, Kibernetika **3** (1967)
  21–30. `[S]` Ideals of modular abelian group algebras as codes (RM codes for
  `C₂^m`); the ancestor of the whole subject.
- *Weight distribution of repeated-root cyclic codes with prime power lengths*,
  arXiv:2304.00762. `[F]` States the classical minimum-distance lemma with
  attribution and gives **explicit weight enumerators**, via a monomial
  equivalence to matrix products of MDS codes (their Thm. 6).

**The sharpest known theorem.** For `C_{i} = ⟨(x−1)^i⟩ ⊆ 𝔽_q[x]/(x^{p^s}−1)`:

> `d_i = (τ+1)p^t` where `1 ≤ τ ≤ p−1`, `0 ≤ t ≤ s−1`, and
> `p^s − p^{s−t} + (τ−1)p^{s−t−1} < i ≤ p^s − p^{s−t} + τ p^{s−t−1}`.

**At `p = 2`** (`τ ≡ 1` forced, `h = 2^κ`):

> `d_D = 2^{t+1}` for `h − 2^{κ−t} < D ≤ h − 2^{κ−t−1}`, i.e.
> **`d_D = 2^{⌈log₂ (h/(h−D))⌉}`** — our bound `h/(h−D)`, *rounded up to a power of 2*.

`[D]` Brute-forced against the true minimum weight for every `D` at `h = 4, 8, 16`
and for `D = 12…31` at `h = 32`: exact agreement, no exceptions.

**Divisibility.** `[D]` At `h = 8, 16` (all `D`) and `h = 32` (`D ≥ 12`), *every*
nonzero weight in `(z^D)` is divisible by `d_D`. The natural literature home is
Ward's divisible-code theory (H. N. Ward, *Weight polarization and divisibility*,
Discrete Math. **83** (1990) 315–326; *Divisible codes — a survey*, Serdica Math. J.
**27** (2001) 263–278 `[S]`); McEliece's classical divisibility theorem
(*Weight congruences for p-ary cyclic codes*, Discrete Math. **3** (1972) 177–192)
assumes `gcd(n,p) = 1` and does **not** cover our case, so the cleanest citation is
the matrix-product structure of arXiv:2304.00762. **Flag: verify or prove this step
before it is used in a proof** (§13 P1).

**Consequence — the sharp depth–weight law** (CMSvS + divisibility):

> **`v_z(m_A) ≤ h − h/2^{v₂(|A|)}`, equality iff `A` is a union of cosets of the
> order-`2^{v₂(|A|)}` subgroup.**

`[D]` Verified **exhaustively over all `2^h` subsets** at `h = 8` and `h = 16`,
bound *and* equality classification. Note the equality case is broader than
"coset": at `h = 16, |A| = 6` the extremal set is `{0,1,2} ⊕ {0,8}` — one of our
own **packets**.

**Verdict: SUBSUMES, and strictly sharpens.** Our #3 and #7 should be retired in
favour of the citation.

---

## 2. Modular group algebras / Jennings filtration

- S. A. Jennings, *The structure of the group ring of a p-group over a modular
  field*, Trans. Amer. Math. Soc. **50** (1941) 175–185. `[S]` The dimension-subgroup
  (Brauer–Jennings–Zassenhaus) filtration; for `G = C_{p^n}` the group algebra is
  **uniserial** — a chain ring — and the radical filtration is exactly our depth.
- D. S. Passman, *The Algebraic Structure of Group Rings*, Wiley 1977. `[S]`
- P. Webb, *A Course in Finite Group Representation Theory*, CUP 2016, Ch. 6
  ("Representations of p-groups in characteristic p and the radical"). `[S]`
  Contains, as routine material, the two facts we call #2 and #4.
- Symmetry of Loewy layers (`c_i = c_{s−i}`) and socle-series structure: standard;
  see the survey literature on the modular isomorphism problem (arXiv:2202.11412). `[S]`

**Verdict on #2 (chain ideals = subgroup-norm ideals): SUBSUMES (textbook).**
`z^{h−2^t} = Σ_{g ∈ 2^tℤ/h} y^g` is the relative norm element of the subgroup of
order `2^{κ−t}`; the ideal it generates is the span of that subgroup's coset
indicators. That the minimum-weight words of the boundary ideals are single cosets
is then immediate, not a theorem.

---

## 3. p-adic quantum mechanics and ultrametric analysis

- V. S. Vladimirov, I. V. Volovich, E. I. Zelenov, *p-adic Analysis and
  Mathematical Physics*, World Scientific, 1994. `[S]` The Vladimirov operator
  `D^α` = pseudodifferential operator with symbol `|ξ|_p^α`; self-adjoint,
  positive, point spectrum of infinite multiplicity.
- S. V. Kozyrev, *Wavelet theory as p-adic spectral analysis*, Izv. Math. **66**
  (2002) 367–376. `[S]` The `p`-adic wavelets `ψ_{j;n;k}` are an orthonormal
  eigenbasis of `D^α`, **eigenvalue `p^{α(1−j)}`**.
- A. Yu. Khrennikov, S. V. Kozyrev, *Pseudodifferential operators on ultrametric
  spaces and ultrametric wavelets*, Izv. Math. **69** (2005) 989–1003
  (arXiv:math-ph/0412062). `[S]` **The version we should actually be reading**:
  operators generalizing `D^α` on *general* ultrametric spaces with no group
  structure, diagonal in an explicit wavelet basis, eigenvalues computed.
- V. A. Avetisov, A. H. Bikulov, S. V. Kozyrev, V. A. Osipov, *p-adic models of
  ultrametric diffusion constrained by hierarchical energy landscapes*,
  J. Phys. A **35** (2002) 177–189. `[S]`
- B. Dragovich, A. Yu. Khrennikov, S. V. Kozyrev, I. V. Volovich, E. I. Zelenov,
  *p-adic mathematical physics: the first 30 years*, p-Adic Numbers Ultrametric
  Anal. Appl. **9** (2017) 87–121 (arXiv:1705.04758). `[S]` Survey; the right
  single citation for the framing.

**Is `E(n) = 1/|n|₂` the Vladimirov spectrum?** **No — related-only, and the
resemblance is superficial. `[speculative]`** Three obstructions: (i) the
Vladimirov eigenvalue is indexed by the *wavelet scale* `j` (the dual/frequency
variable), ours by the *mode index's own* 2-adic valuation; (ii) `α = −1` would be
fractional *integration*, not the positive-order operator of the physics; (iii)
`K = σ₃−1` is nilpotent over `𝔽₂` — there is no self-adjointness, no `L²`, no
point spectrum. The actual content of `E(n)` is Lucas' theorem (§0.3).
**Are our depth modes Kozyrev wavelets?** No: our modes are `z^n`, the associated
graded of a *uniserial* filtration (one line per degree), not a wavelet basis
(which is indexed by scale × position × character). **What is genuinely importable**
is the Khrennikov–Kozyrev *finite ultrametric* setting, which is the correct formal
home for S111's address ultrametric — as a language, at zero proof cost.

---

## 4. Dark states, CPT, EIT — **the one place the physics has a real theorem**

- J. R. Morris, B. W. Shore, *Reduction of degenerate two-level excitation to
  independent two-state systems*, Phys. Rev. A **27** (1983) 906. `[S]`
  **The Morris–Shore transformation.** For `N₁` ground and `N₂` excited levels with
  coupling matrix `V`, the system decomposes into independent two-state systems plus
  **`|N₁ − N₂|` dark (uncoupled) states**; dark states are precisely `ker V`.
- E. Arimondo, *Coherent population trapping in laser spectroscopy*, Progress in
  Optics **35** (1996) 257–354. `[S]`
- M. Fleischhauer, A. Imamoğlu, J. P. Marangos, *Electromagnetically induced
  transparency: optics in coherent media*, Rev. Mod. Phys. **77** (2005) 633–673. `[S]`
- N. V. Vitanov et al., *Two-state behavior in N-state quantum systems: the
  Morris–Shore transformation reviewed*, arXiv:1010.1235. `[S]`
- X. Zhao, L.-M. Kuang, J.-Q. Liao, *General dark-state theory for arbitrary
  multilevel quantum systems*, Phys. Rev. A (2025), arXiv:2510.05561. `[S]`
  Current state of the art: arrowhead-matrix method, bipartite-graph criterion for
  the existence of dark states in an arbitrary coupling configuration.

**The algebraic no-go conditions used in this literature.**
(i) *Kernel counting* (Morris–Shore): a dark state exists iff `ker V ≠ 0`; generic
`n_e ≥ n_g` gives none. **This is exactly our Fredholm alternative.**
(ii) *Selection rules* (Wigner–Eckart): a symmetric perturbation cannot connect
sectors carrying different conserved labels.
(iii) **Irreducibility / trivial commutant — the sharpest form:** the stationary
state of a Lindblad generator is unique (equivalently, no decoupled dark subspace)
**iff** the algebra generated by `{H, L_k}` has trivial commutant.
- D. E. Evans, *Irreducible quantum dynamical semigroups*, Comm. Math. Phys. **54**
  (1977) 293–297. `[S]`
- A. Frigerio, *Stationary states of quantum dynamical semigroups*, Comm. Math.
  Phys. **63** (1978) 269–276. `[S]`
- H. Spohn, *Quantum dynamical semigroups and approach to equilibrium*, Lett. Math.
  Phys. **2** (1977) 33–38. `[S]`
- B. Baumgartner, H. Narnhofer, *Analysis of quantum semigroups with GKS–Lindblad
  generators II*, J. Phys. A **41** (2008) 395303. `[S]`

**Verdict: MATCHES (template).** Nothing subsumes safety(3), but (iii) supplies a
proof *shape* we are not using and should try (§13 P2).

---

## 5. Superselection and topological protection

- G. C. Wick, A. S. Wightman, E. P. Wigner, *The intrinsic parity of elementary
  particles*, Phys. Rev. **88** (1952) 101–105. `[S]` The founding superselection paper.
- D. Giulini, *Superselection rules*, arXiv:0710.1516. `[S]` Modern survey.
- H. A. Kramers (1930); E. Wigner (1932) — Kramers degeneracy from an antiunitary
  symmetry with `T² = −1`.
- A. Yu. Kitaev, *Unpaired Majorana fermions in quantum wires*, Phys.-Usp. **44**
  (2001) 131–136 (arXiv:cond-mat/0010440). `[S]` Two ground states of opposite
  fermion parity, split by `O(e^{−L/l₀})`; protection by a **superselected parity**.
- W. P. Su, J. R. Schrieffer, A. J. Heeger, Phys. Rev. Lett. **42** (1979) 1698. `[S]`
- A. Kitaev, *Periodic table for topological insulators and superconductors*,
  AIP Conf. Proc. **1134** (2009) 22–30 (arXiv:0901.2686). `[S]`
- M. F. Atiyah, I. M. Singer, *The index of elliptic operators IV, V*, Ann. of
  Math. **93** (1971) 119–138, 139–149. `[S]` The **mod-2 index** — the only
  `ℤ/2`-valued index theorem, and the correct mathematical referent for
  "the bit must shine".

**The standard proof shape** for "a symmetric perturbation cannot lift a protected
mode" is uniformly: *a `ℤ/2`-valued invariant is (a) defined for the whole family,
(b) locally constant under symmetric deformation, (c) nonzero at a computable
reference point* — spectral flow / bordism invariance. That is precisely what
block surgery is doing, informally.

**Verdict: RELATED-ONLY / metaphor.** No theorem in this list transfers. The paper
should present TIV-as-topological-charge as an *organizing dictionary* and label it
as such; the load-bearing statement must be the mod-2 index shape, not the physics.

---

## 6. Anomaly matching and anomaly inflow

- G. 't Hooft, *Naturalness, chiral symmetry and spontaneous chiral symmetry
  breaking*, in *Recent Developments in Gauge Theories* (Cargèse 1979), NATO ASI
  B**59**, Plenum 1980, 135–157. `[S]` The matching template.
- C. G. Callan, J. A. Harvey, *Anomalies and fermion zero modes on strings and
  domain walls*, Nucl. Phys. B**250** (1985) 427–436. `[S]` **Inflow**: the anomaly
  of the localized modes is cancelled by a bulk current — "what leaves one block
  must enter its neighbour". This is the exact bookkeeping of our parity-coset move.
- E. Witten, *An SU(2) anomaly*, Phys. Lett. B**117** (1982) 324–328. `[S]`
  The mod-2 anomaly; the path integral is invariant **iff** the mod-2 index vanishes.
  The closest existing instance of "a `ℤ/2` obstruction, invariant under deformation,
  evaluated on a reference".

**Verdict: RELATED-ONLY (template), and the best template available.** Its usable
content for us is a *discipline*, stated as three obligations: define the index on
the whole configuration space (not per block), prove invariance once, evaluate once.
See §13 P5.

---

## 7. Sum rules

- W. Thomas, Naturwissenschaften **13** (1925) 627; W. Kuhn, Z. Phys. **33** (1925)
  408; F. Reiche, W. Thomas, Z. Phys. **34** (1925) 510. `[S]` The TRK/f-sum rule.
  Skeleton: `Σ_n f_n = 1` follows from the **double commutator** `[[H,x],x] = −ħ²/m`
  — i.e. from a *canonical commutation identity*, not from dynamics.
- R. Killip, B. Simon, *Sum rules for Jacobi matrices and their applications to
  spectral theory*, Ann. of Math. **158** (2003) 253–321. `[S]` The modern discrete
  (Case/Szegő) sum rules.
- V. Pless, *Power moment identities on weight distributions in error correcting
  codes*, Inform. and Control **6** (1963) 147–152; F. J. MacWilliams, Bell Syst.
  Tech. J. **42** (1963) 79–94. `[S]` **The coding-theoretic sum rules** — the
  finite-field analogue that actually exists.

**Discrete / finite-field / mod-2 analogues of TRK: none found.** The commutator
skeleton has no characteristic-2 counterpart in the literature (the trace of a
commutator vanishes identically, which trivializes the naive transcription).

**Verdict: RELATED-ONLY.** Recommendation: the open "sum rule" item (S-lane open
#2) should be *formulated* as a Pless-type power-moment identity for the drive —
that is the shape which has a literature — and the TRK language dropped from the
statement (keep it in the motivation).

---

## 8. Uncertainty principles in finite and local settings

- D. L. Donoho, P. B. Stark, *Uncertainty principles and signal recovery*,
  SIAM J. Appl. Math. **49** (1989) 906–931. `[S]` `|supp f|·|supp f̂| ≥ |G|`.
- T. Tao, *An uncertainty principle for cyclic groups of prime order*, Math. Res.
  Lett. **12** (2005) 121–127. `[S]` For `ℤ/p`: `|supp f| + |supp f̂| ≥ p+1`.
- R. Meshulam, *An uncertainty inequality for finite abelian groups*, European J.
  Combin. **27** (2006) 63–67. `[S]` Refines the classical bound **using the divisor
  structure of `|G|`** — structurally the same move as our power-of-2 rounding.
- S. Evra, E. Kowalski, A. Lubotzky, *Good cyclic codes and the uncertainty
  principle*, arXiv:1703.01080. `[F]` (authors and abstract verified) —
  positive-characteristic UP via the Mattson–Solomon transform.
- M. Borello, P. Solé, *The uncertainty principle over finite fields*,
  arXiv:2007.04159. `[F]` Three versions: **strong (no finite field satisfies it)**,
  weak (refined by asymptotic Plotkin), naive (the Donoho–Stark analogue, proved
  from the BCH bound).

**Is our `|A|·(h − v) ≥ h` a known uncertainty principle?** It is the
Donoho–Stark *form*, with "`|supp f̂|`" replaced by the co-depth `h − v`. But the
entire char-`p` UP literature above assumes `gcd(n, q) = 1` — the semisimple case,
where a Fourier transform exists. **Ours is the modular case, where the transform
degenerates completely**, and there the correct answer is not a product bound at
all: it is the CMSvS step function (§1). **Verdict: RELATED-ONLY, and superseded
in our setting.** The reframing worth keeping is the slogan: *in the modular case
the uncertainty principle is quantized — only the 2-part of the support counts.*

---

## 9. Additive combinatorics, zero-sums, reconstruction

- J. E. Olson, *A combinatorial problem on finite abelian groups I, II*, J. Number
  Theory **1** (1969) 8–10, 195–199. `[S]` `D(⊕ C_{p^{e_i}}) = 1 + Σ (p^{e_i} − 1)`.
  **The proof is our method**: work in `𝔽_p[G]`, push a long sequence into a high
  power of the augmentation ideal, contradict the nilpotency degree.
  **This is the single best methodological match in the whole review.**
- M. Kneser, *Abschätzung der asymptotischen Dichte von Summenmengen*, Math. Z.
  **58** (1953) 459–484. `[S]`
- P. Erdős, C. Ko, R. Rado, Quart. J. Math. Oxford (2) **12** (1961) 313–320. `[S]`
- J. Rosenblatt, P. D. Seymour, *The structure of homometric sets*, SIAM J.
  Algebraic Discrete Methods **3** (1982) 343–350. `[S]` Two sets have the same
  difference multiset iff their generating polynomials differ by a specific
  factorization move — the canonical "recovering a set from its sum/difference
  multiset" theorem.
- S. Skiena, W. Smith, P. Lemke, *Reconstructing sets from interpoint distances*,
  Proc. 6th ACM Symp. Comput. Geom. (1990) 332–339; expanded in the Goodman–Pollack
  Festschrift, Algorithms and Combinatorics **25** (2003) 597–632. `[S]` The
  turnpike/beltway problem.
- (3-decks at 2-power conductor: already banked — see `notes/LITREV_20260830_techniques.md`
  §2, Keleti–Kolountzakis. Not re-reviewed here.)
- **Prouhet–Tarry–Escott.** E. Prouhet, C. R. Acad. Sci. Paris **33** (1851) 225;
  P. Borwein, *Computational Excursions in Analysis and Number Theory*, Springer
  2002, Ch. 11. `[S]` PTE of degree `N` ⟺ `(x−1)^{N+1} | Σ x^{a_i} − Σ x^{b_j}`.
  **Our line condition `(1+q)^h | Ẽ₃(q)` over `𝔽₂` is exactly a mod-2 PTE
  condition**, and Prouhet's own solution is the 2-adic/Thue–Morse one. `[speculative
  as a source of new theorems; certain as a framing]`

**Divisibility of sumset counting polynomials by `(1+q)^N`:** no dedicated
literature found beyond the PTE framing and the coding-theoretic
weight-retaining property (MCJ 1973), which is the correct tool for the weight
consequences.

**Verdict: RELATED-ONLY for the statements; Olson SUBSUMES the method.**

---

## 10. The Nottingham group and wild ramification

- R. Camina, *The Nottingham group*, in *New Horizons in pro-p Groups*, Progr.
  Math. **184**, Birkhäuser 2000, 205–221. `[S]` The standard survey.
- B. Klopsch, *Automorphisms of the Nottingham group*, J. Algebra **223** (2000)
  37–56. `[S]` Classification of elements of order `p` by depth.
- S. Sen, *On automorphisms of local fields*, Ann. of Math. **90** (1969) 33–46. `[S]`
  **Sen's theorem** on how depths of `p`-power iterates are constrained — the
  general form of "the jump law" for iterates (ours is the jump law for the action
  on the filtration, which is more elementary).
- J.-M. Fontaine, J.-P. Wintenberger, *Le "corps des normes" de certaines
  extensions algébriques de corps locaux*, C. R. Acad. Sci. Paris **288** (1979)
  367–370. `[S]` Why `ℤ₂^×` acts on `𝔽₂((z))` at all: the field of norms of the
  cyclotomic tower.
- J. Lubin, *Torsion in the Nottingham group*, Bull. LMS **43** (2011) 547–560. `[S]`
- J.-P. Serre, *Local Fields*, GTM 67, Ch. IV (ramification filtration). `[S]`

**Placement of our `σ₃`.** `σ₃(z) = (1+z)³ − 1 = z + z² + z³` is
**multiplication-by-3 on the multiplicative formal group** `Ĝ_m`, i.e. the image of
`3 ∈ ℤ₂^×` under the cyclotomic embedding `ℤ₂^× ↪ 𝒩(𝔽₂)`, `u ↦ ((1+z)^u − 1)`.
It has depth 1. Two corpus facts drop out of the standard picture:
`⟨3⟩ = ker χ_{−2}` because `(ℤ/2^κ)^× = {±1} × ⟨3⟩` with `⟨3⟩ = {x ≡ 1,3 mod 8}`,
and the quotient `(ℤ/2^κ)^×/⟨3⟩` is `Gal(ℚ(√−2)/ℚ)` — the "protected charge" is
**genus theory at 2**, and should be cited as such (Washington, *Introduction to
Cyclotomic Fields*, Ch. 1–2). `[S]`

**Verdict: SUBSUMES (framework), matches (jump law).**

---

## 11. Equal-characteristic twins (Carlitz / `𝔽_q[t]`)

- D. Goss, *Basic Structures of Function Field Arithmetic*, Springer 1996, Ch. 3
  (the Carlitz module). `[S]`
- L. Carlitz (1935); D. Hayes, explicit class field theory for `𝔽_q(t)`. `[S]`

**Verdict: RELATED-ONLY, and I recommend dropping it.** The `(1+q)^h`-divisibility
on the integer line is governed by **Lucas/Kummer**, not by Carlitz `𝔽_q[t]`-arithmetic;
the Carlitz analogy is decorative here and costs a reader a page. `[speculative]`

---

## 12. LEMMA-CORRESPONDENCE TABLE

| # | Our result | Literature theorem | Verdict |
|---|---|---|---|
| 1 | Jump law `depth((σ₃−1)z^n) = n + 2^{v₂(n)}` | **Lucas' theorem** (least `j` with `C(n,j)` odd is `2^{v₂(n)}`), inside the standard Nottingham depth calculus (Sen 1969; Camina 2000) | **subsumes** — one line, elementary |
| 2 | Chain ideals are subgroup-norm ideals | Jennings filtration of `𝔽₂[C_{2^κ}]`; relative norm/trace elements (Jennings 1941; Passman 1977; Webb 2016 §6) | **subsumes** — textbook |
| 3 | Depth–weight bound `v ≤ h − h/|A|` | **CMSvS 1991 / van Lint 1991** min-distance formula: `d_D = 2^{⌈log₂(h/(h−D))⌉}` | **subsumes and strictly sharpens** |
| 3′ | "Equality iff `A` is a 2-power coset" | Same, plus divisibility (Ward 1990; arXiv:2304.00762). Correct statement: `v ≤ h − h/2^{v₂(|A|)}`, equality iff `A` is a **union** of cosets of the order-`2^{v₂(|A|)}` subgroup | **subsumes**; our version was also *incomplete* (packets are extremal too) |
| 4 | Fredholm alternative, `coker ≅ 𝔽₂[C₂]^{κ−2} ⊕ 𝔽₂³` | Coinvariants of a permutation module are free on orbits (Webb 2016 §6). `[D]`: `2κ−1` orbits of `⟨3⟩` on `ℤ/h`; `−1` fixes exactly `{0}, {h/2}, {h/4,3h/4}` | **subsumes** — textbook |
| 4′ | "mass modes + charge doublets" | **Morris–Shore** (1983): dark states `= ker V`, count `= |n_g − n_e|` | **matches** (the physics name for the same computation) |
| 5 | Safety = no solution of `(K+V)g = drive` | Dark-state no-go: **trivial commutant / irreducibility** (Evans 1977; Frigerio 1978; Spohn 1977) | **matches** (template only) |
| 6 | Block surgery, per-move transport lemmas | 't Hooft matching (1980); Callan–Harvey inflow (1985); Witten mod-2 (1982); AS mod-2 index (1971) | **related-only** (proof shape) |
| 7 | Uncertainty `|A|·(h−v) ≥ h` | Donoho–Stark 1989; Meshulam 2006; Tao 2005; Evra–Kowalski–Lubotzky 2017; Borello–Solé 2020 — all **semisimple** | **related-only**; superseded by row 3 in the modular case |
| 8 | Line condition `(1+q)^h ∣ Ẽ₃`; spread/solo/companion | MCJ **weight-retaining property** (1973); mod-2 **Prouhet–Tarry–Escott** (Prouhet 1851; Borwein 2002 Ch. 11) | **partially subsumes** (weight consequences); framing otherwise |
| 9 | Dispersion `E(n) = 1/|n|₂` | Vladimirov symbol `|ξ|_p^α`; Kozyrev wavelets (eigenvalue `p^{α(1−j)}`) | **related-only, speculative** — *not* the same object |
| 10 | TIV = topological parity charge | WWW superselection 1952; Kramers; Kitaev 2001 | **metaphor** — no theorem transfer |
| 11 | Moment-vanishing towers | **Olson 1969** (Davenport constant of `p`-groups via the augmentation-ideal filtration) | **related-only** for statements; **method subsumes** |
| 12 | Address ultrametric (S111) | Khrennikov–Kozyrev ultrametric pseudodifferential operators (2005) | **related-only** (usable language) |

---

## 13. FIVE PROPOSALS

**P1 — Retire the depth–weight bound and the uncertainty relation; import the
CMSvS weight law.**
*Enabling theorem:* Castagnoli–Massey–Schoeller–von Seemann (1991) + van Lint
(1991), plus the divisibility step (Ward 1990 / arXiv:2304.00762 Thm. 6).
*Replaces:* S113's depth–weight theorem, S113's "only cosets extremal", and S122's
uncertainty relation `|A|(h−v) ≥ h`.
*New statement:* `v_z(m_A) ≤ h − h/2^{v₂(|A|)}`; equality iff `A` is a union of
cosets of the order-`2^{v₂(|A|)}` subgroup.
*Payoff, immediately:* combined with the measured `|S| ≡ 2 (mod 4)`, **every phase
member satisfies `v_z(m_S) ≤ h/2`**. At `h = 64, |S| = 6` the old bound gives
`v ≤ 53`; this gives `v ≤ 32`. Any argument that currently spends work excluding
depths in `(h/2, h)` is spending it on an empty region.
*Cost/risk:* the divisibility step is `[D]`-verified, not `[T]`-proved, at
`h ≤ 32`. **Do this first**: either cite it out of the matrix-product structure or
prove it directly (the boundary-ideal argument gives half the exponent for free;
the missing factor of 2 is the whole job).

**P2 — Recast safety as a commutant computation (Schur), not a case analysis.**
*Enabling theorem:* Evans (1977) / Frigerio (1978) irreducibility criterion —
no decoupled dark subspace **iff** the algebra generated by the operators has
trivial commutant; Morris–Shore (1983) for the counting.
*Replaces:* the per-block "no solution on the occupied span" analysis that
S123–S127 performs three times.
*Concretely:* compute the commutant of the `𝔽₂`-algebra generated by
`{K = σ₃−1, mult(Ē₂+1), mult(Ē₁)·Frob}` acting on the occupied span. If it is
trivial, safety follows for *all* configurations at once, with no block
decomposition.
*Risk (state it):* the physics theorem is a `C*`-algebra statement; over `𝔽₂` the
algebra is non-semisimple and nilpotent-generated, so Schur's lemma gives
`End = 𝔽₂` on simples but says nothing directly about a non-simple occupied span.
**This is speculative and may fail** — but it is one computation, and a negative
answer localizes exactly which invariant subspace is the obstruction (which is
itself the missing "connectivity" statement).

**P3 — Derive the line laws from the weight-retaining property instead of by hand.**
*Enabling theorem:* Massey–Costello–Justesen (1973): any `𝔽₂`-combination of
`(1+q)^i` has weight at least that of its lowest-index term.
*Replaces:* S119's separately-proved line laws (spread `≥ h`, the solo window,
the companion law).
*Secondary:* frame the whole line condition as a **mod-2 PTE** problem (Prouhet
1851; Borwein 2002 Ch. 11). This does not obviously yield new theorems — mark it
framing — but it gives the reader a 170-year-old anchor for why an `h`-fold zero
at `q = 1` forces spread, and connects the Thue–Morse structure to our octave.

**P4 — Prove mass quantization by Olson's method.**
*Enabling theorem:* Olson (1969), *A combinatorial problem on finite abelian
groups I/II* — the Davenport constant of a `p`-group, proved in `𝔽_p[G]` by
forcing a long sequence into a high power of the augmentation ideal and colliding
with the nilpotency degree.
*Replaces:* open item #4 ("the tower collision — the moment tower vs the
depth–weight bound"). Our intended argument *is* Olson's; adopting his bookkeeping
(and citing it) should shorten it, and with P1's sharpened depth bound the
collision has more room.

**P5 — Make block surgery a single invariance lemma, not three transports.**
*Enabling theorem:* Atiyah–Singer mod-2 index (Index IV/V, 1971) + Callan–Harvey
inflow (1985), used as 't Hooft (1980) uses them.
*Replaces:* the per-move anomaly-matching lemmas of S124–S127.
*Concretely, the three obligations:* (a) define `ι(S) ∈ ℤ/4` on the **whole**
configuration space, not per block; (b) prove local constancy under the three
moves **once**, from the definition; (c) evaluate at the reference `BBB`.
Right now (a) is implicit and (b) is done three times with three different
arguments — which is exactly why S127 had to correct an inverted inflow bit.
This is a *restructuring* proposal, not a new theorem, and it is the cheapest
insurance against a fourth block type appearing at `h = 128`.

---

## 14. "LIKELY ALREADY KNOWN" FLAGS

| Claim | Flag | Reference | What to do |
|---|---|---|---|
| **Depth–weight bound** (#3) | 🔴 **Known, and known better** | CMSvS 1991, IEEE-IT 37(2) 337–342; van Lint 1991, 343–345 | Delete as a result; cite, and state the sharp form (P1). |
| **Coset classification** (#2, #3 equality) | 🔴 **Known in substance** | Jennings 1941; Passman 1977; Webb 2016 §6 (norm/trace elements, boundary ideals of the Loewy series) | Demote to a remark. Also **fix it**: extremal sets are *unions* of cosets, not single cosets. |
| **Jump law** (#1) | 🔴 **Elementary; standard shape** | Lucas 1878; Sen 1969; Camina 2000 | Keep as a computation with a one-line proof; do not present as a discovery. |
| **Fredholm alternative** (#4) | 🔴 **Textbook** | Permutation-module coinvariants (Webb 2016 §6); Morris–Shore 1983 for the physics name | Keep the explicit orbit description (`2κ−1` orbits; three `−1`-fixed) — that part is a *computation* and is worth stating — but not the theorem framing. |
| **Dispersion relation** (#5) | 🟠 **Not what we claimed** | Kozyrev 2002; Vladimirov–Volovich–Zelenov 1994 | Drop "this is the Vladimirov spectrum". Say: the depth-gain is `1/|n|₂` by Lucas; the `p`-adic-QM resemblance is an analogy. `[speculative]` |
| Uncertainty relation (#7) | 🟠 Known form, wrong regime | Donoho–Stark 1989; Meshulam 2006 | Replace by P1; keep the slogan about quantization. |
| TIV = topological charge (#6, S123) | 🟠 Dictionary, not theorem | WWW 1952; Kitaev 2001 | Label explicitly as a dictionary in the paper. |
| Block surgery calculus (#6) | 🟢 **No prior art found** | — | This, the lift equivalence, and the packet transport are where the novelty is. |

---

## 15. WHAT THE LITERATURE DOES **NOT** CONTAIN

Nothing found addresses, in any form: the target statement; the block
decomposition into lifts / packets / parity-coset blocks; the lift equivalence
("a lifted phase member is dark iff its base member is"); the packet transport
("one degree per octave"); or the index-flow law. Search was by concept, not only
by keyword, across coding theory, modular representation theory, `p`-adic
analysis, zero-sum combinatorics and reconstruction. **The novelty of the program
is in the surgery calculus, and the review confirms rather than threatens it — at
the price of five imported tools that must now be cited rather than claimed.**

---

## 16. Reproduction

All `[D]` claims: `experiments/lit_checks_20260831.py` (self-contained, ~2 min).
Checks performed —
(A) minimum weight of `(z^D)` brute-forced vs. CMSvS at `h = 4, 8, 16` (all `D`)
and `h = 32` (`D = 12…31`); (B) divisibility of all weights by `d_D`, same range;
(C) `max v_z` over **all** subsets of each size at `h = 8, 16` vs.
`h − h/2^{v₂(|A|)}`; (D) the jump law for `n = 1…31` at `h = 64`; (E) `⟨3⟩`-orbits
on `ℤ/h` with the residual `⟨−1⟩` action, `κ = 2…8`; (F) the equality-iff-union-of-
cosets classification, exhaustive at `h = 8, 16`.
