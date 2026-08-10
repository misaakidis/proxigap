# SPEC: THE CODE CRYSTAL

*A self-contained description of the object this program studies, assembled for someone who has not
read the corpus. Every line is tagged: **[P]** proved here, **[M]** measured exactly (rational or
cyclotomic arithmetic), **[C]** conjectured, **[S]** sourced from literature, **[R]** retracted (listed
so it is not re-derived). Prize instance in §11.*

---

## 1. THE OBJECT

Let `𝔽 = 𝔽_q`, let `n` be a power of `2` with `n ∣ q−1`, and let `ℒ = μ_n ⊆ 𝔽^*` be the group of
`n`-th roots of unity. Fix `k = ρn`.

> **`𝒞 = RS[μ_n, k] = \{(P(x))_{x∈μ_n} : \deg P < k\}`** — a Reed–Solomon code on a **smooth**
> (`2`-power multiplicative) evaluation domain.

Auxiliary objects used throughout:

- **`𝒞^⊥ = RS[μ_n, n−k]`**, MDS with minimum weight `k+1`. **[P]**
- **Syndrome coordinates.** Writing `f = Σ_j a_j x^j`, the coset `f + 𝒞` is exactly `(a_k,…,a_{n−1})`,
  a point of `𝔽^{n−k}`. **[P]**
- **The parity-check matrix is Vandermonde**: its columns are `(1,x,x^2,…,x^{n−k−1})` for `x ∈ μ_n` —
  **`n` points on the rational normal curve in `𝔽_q^{\,n−k}`.** **[P]**
- **`Λ(𝒞,δ,f) := \#\{c ∈ 𝒞 : d(c,f) ≤ δn\}`**, and **`Λ(𝒞,δ) := \max_f Λ(𝒞,δ,f)`**.
- `d := δn`, `Δ := 1−ρ−δ` (distance to capacity), `g := nΔ = n−k−d`, `u := 1/Δ`, `h := n/u = g`,
  `Q := \log_2 q`, `β := \log_2(ε^*|𝔽|)`.

**Characteristic is odd.** `n ∣ q−1` with `n` a `2`-power forces `q` odd; the domain is incompatible
with characteristic `2`. **[P]**

## 2. SYMMETRY

- **`T_ζ : f(x) ↦ f(ζx)`** for `ζ ∈ μ_n` — on syndromes, **diagonal: `a_j ↦ ζ^{\,j}a_j`**. **[P]**
- **`R : f(x) ↦ x^{k−1}f(1/x)`** — on syndromes, **reversal: `a_j ↦ a_{\,n+k−1−j}`**, so `R`-fixed
  means **palindromic**. **[P]**
- **`⟨T,R⟩ = D_n`, the dihedral group of order `2n`, and `Λ` is `D_n`-invariant.** **[P]**
- **Over a prime field, `D_n` together with scalars is the ENTIRE monomial automorphism group**: the
  only `x ↦ x^m` preserving degree `< k` are `m = ±1`, and `\mathrm{Gal}(𝔽_q/𝔽_p)` is trivial. **[P]**
- **Stabiliser formulas.** Linear: `\gcd(\mathrm{supp}(a) ∪ \{n\})`. Projective (the correct one, since
  the incidence count is scalar-invariant): `\gcd(\{j−j_0\} ∪ \{n\})`. **[M]**
- **`D_{2^{20}}` has `62` conjugacy classes of subgroups** — `21` cyclic, `41` dihedral. **[P]**

## 3. THE TWO DESCENTS

| | map | quotient by | acts | image | iterates |
|---|---|---|---|---|---|
| **fold** | `x ↦ x^{h}` | `μ_h ≤ μ_n` | **freely** | `μ_u`, a group | **yes — a tower of `\log_2 n` steps** |
| **Chebyshev** | `x ↦ x + x^{−1}` | `⟨R⟩` | **not freely** (fixes `±1`) | `Y`, `|Y| = n/2+1`, not a group | **no — one step** |

- **Descent theorem.** `RS[μ_n,k]` is the `ζ^{−it}`-**twisted `h`-fold interleaving** of
  `RS[μ_u, ρu]`: writing `c(x) = Σ_{t<h}x^{t}c_t(x^{h})`, membership is a per-coset length-`h` DFT
  criterion. **[P]**, verified at toy scale `300/300` on three tests. **[M]**
- **Information-set lemma.** No nonzero codeword vanishes on `u/2` full cosets; each `u/2`-subset of
  cosets carries **exactly one** coset element. **[P][M]**
- **`𝒞^R ≅ RS[Y, ≈k/2]`**, `\dim 𝒞^R = k/2` exactly. **[P]**
- **Rate is the invariant of both descents**, provided `Y` is counted with **orbifold weights**
  (`(n−2)/2·1 + 2·\tfrac12 = n/2`, not the naive `n/2+1`): `(k/2)/(n/2) = ρ` exactly. **[P]**
- **Group-theoretic form (fibrifold):** `1 → μ_h → D_n → D_u → 1` for every `h ∣ n`, **non-split**,
  and the non-splitness is exactly the descent's twist. **[P]**

## 4. CRYSTALLOGRAPHY

- **Dimension `1`**; lattice `ℤ/n`; reciprocal lattice the exponents; **one crystal system, one Bravais
  class, two point groups, two space groups** in `d=1`, the latter being *"the group of integers and
  the infinite dihedral group"*. **[S]**
- **Point group: order `2`** (inversion). **Space group: the finite dihedral form `D_n`.** **[P]**
- **The `n`-fold symmetry is a TRANSLATION, not a rotation** — the crystallographic restriction never
  applies. **[P]** Forcing the rotation reading: `ψ(n) ≤ d` needs `d ≥ φ(2^{20}) = 2^{19} = k`, with
  realising lattice `ℤ[ζ_n]` (rank `k`) and real subring `ℤ[ζ_n]^+` (rank `k/2` = the palindromic
  syndrome dimension). **[P]**
- **`α ↦ −α` is a CENTRING** (a translation, index-`2` sublattice); **`α ↦ α^{−1}` is the POINT
  GROUP**. The construction is centrosymmetric but **not** mirror-symmetric. **[P]**
- **`\hat B_j = 0` for `1 ≤ j ≤ k` is a systematic absence**; centring is the sourced cause. **[P][S]**
- Fold `≡` reduced-zone scheme: `j = hm+t`, `t` the momentum, `m` the band index; the twist is the
  Bloch phase. **[P]**
- **Fibrifolds classify `219` affine space group types, `184` reducible / `35` irreducible. Ours is
  reducible at every one of its `20` levels.** **[S][P]**

## 5. EXACT IDENTITIES

1. **Spectral.** `\hat B_j = |𝒞|·S_j(f)`, `S_j(f) = Σ_{y∈𝒞^⊥,\,wt(y)=j}χ(y·f)`; `= 0` for
   `1 ≤ j ≤ k`. **[P]**
2. **Poisson / master.** `Λ(𝒞,δ,f) = |𝒞|Σ_{y∈𝒞^⊥}\widehat{1_B}(y)χ(−y·f)` with
   `\widehat{1_B}(y) = q^{−n}[z^d](1+(q−1)z)^{n−wt(y)}(1−z)^{wt(y)−1}`. **[P]**
3. **All-or-nothing** *(any linear code, any field)*:
   `Σ_{y∈𝒞^⊥,\,y|_T=0}χ(y·f) = |𝒞^⊥(T)|·𝟙[∃e ∈ f+𝒞,\ \mathrm{supp}(e) ⊆ T]`. The dual character
   sum **does not oscillate**. **[P]**
4. **Window.** `q^{g}N_d(f) = C(n,d) + Σ_{j=k+1}^{\,n−d}C(n−j,d)S_j(f)`, where
   `N_d(f) = Σ_e C(n−wt(e),\,d−wt(e)) ≥ Λ(f)`. Support is exactly `g` shells. **[P]**, verified
   `109/109` in `ℤ[ζ_p]`. **[M]** *(Applies to `N_d`, **not** to `Λ` — see **[R]** in §9.)*
5. **Subset incidences.** `Σ_w B_w C(n−w,r) = C(n,r)q^{(k−r)^+}`, and
   `\hat F_r(y) = q^{−r}C(n−wt(y),\,r−wt(y)) ≥ 0` for `F_r(x) = C(n−wt(x),r)`. **[P]**
6. **Product `≡` Chernoff `≡` MacWilliams.** For `g_z(x)=z^{wt(x)−d}`, the substitutions
   `X+(q−1)Y = q`, `X−Y = qz` give `|𝒞|·\mathrm{cost}(g_z) = Σ_w A_w z^{\,w−d}`. **[P]**
7. **MDS dual weights.** `A_j^⊥ = C(n,j)(q−1)Σ_{i≤j−k−1}(−1)^iC(j−1,i)q^{\,j−k−1−i}`; in particular
   `A_{n−d}^⊥ = C(n,d)(q^{g}−1)`. **[P][M]**
8. **Zero-sum subsets.** The number of zero-sum `m`-subsets of `μ_{2^s}` is `C(2^{\,s−1},m/2)` for `m`
   even, `0` for `m` odd. **[P]** *(Cross-check against OEIS A103306 outstanding.)*

## 6. FORMULAS

| name | formula |
|---|---|
| **master formula** | `δ^*_𝒞 = 1 − ρ − H(ρ)/\min(Q,\,2β)`, quantised to `u^* = 2^{⌊\log_2(\min(Q,2β)/H(ρ))⌋}` **[C][M]** |
| **annealed** | `2^{\,n[H(δ)−ΔQ]} = C(n,d)q^{−g}`; equals the **exact tilted saddle** of the MDS weight enumerator **[P]** |
| **construction (rotation)** | `Λ^{\rm rot}_u = C(u/2−1,\,u/4) = \tfrac12 C(u/2,\,u/4)`; asymptotically `\log_2 Λ_u = u/2 − 1 − \tfrac12\log_2(πu/4)` **[P]** |
| **construction (dihedral)** | `Λ^{\rm dih}_u = 2C(u/4−1,\,u/8) = \mathbf{C(u/4,\,u/8)} = 2Λ^{\rm rot}_{u/2}` — *the mirror costs exactly one octave*; the `2` is the number of cone points **[P]**; the sequence `2,6,70,12870` is **OEIS A037293** `= C(2^m,2^{m−1})` **[S]** |
| **packing = LP value** | `C(n,k)/C(k+g,\,g)`; `\log_2 = n[H(ρ) − (1−δ)H(ρ/(1−δ))]`; overshoot fraction `1 − (1/u)\log_2(eu/2)` **[P][M]** |
| **subset certificates** | `Λ ≤ C(n,r)q^{(k−r)^+}/C(n−d,\,r)`, strictly minimised at `r = k` = packing **[P]** |
| **product-certificate floor** | every `g = ⊗u` gives `\max_f Σ_c g(c−f) ≥ 2^{\,nρδQ}` **[P]** |
| **moment-ladder order** | `r^* = (n\log_2 q + \log_2 p)/(β − L)` **[P]** |
| **second moment** | `E[Λ^2] = E[Λ](1 + 2^{−979401})` at the prize ⟹ `Λ` **Poisson** on syndrome space **[P]** |

## 7. WHAT IS PROVED

- **Lower half.** `\log_2Λ_𝒞(δ) ≥ \max(n[H(δ)−ΔQ]−o(n),\ (u/2)H(ρ),\ 0)`. **[P]**
- **The construction half of the prize is CLOSED**: `Λ ≥ E_f = C(n,j)/q^{\,n−k−j}` gives
  `Λ(520193) ≥ 2^{199.5} > 2^{128}` outright. **[P]**
- **Packing is exact at capacity**: at `d = n−k`, `Λ = C(n,k)` for generic `f`, and the LP agrees.
  **[P][M]**
- **`LP(d=0) = 1` exactly**, matching the truth. **[M]**
- **Defect stability**: one-defect configurations are suppressed by `2^{1013874}` relative to the
  perfect fold-symmetric family. **[P]**
- **Diffraction is `f`-blind**: `|\hatρ| = |𝒞|q^{−n}1_{𝒞^⊥}` and `ρ⋆ρ = |𝒞|1_𝒞`, both independent of
  `f`. All information distinguishing cosets is in the **phases**. **[P]**

## 8. NEGATIVE RESULTS (do not re-attempt)

- **Second moment / Johnson**: vacuous at capacity; more sharply, the pair term is suppressed by
  `2^{−979401}`, so the exact second moment of the exact code is **blind** to the extremal spike. **[P]**
- **Incidence-moment method**: `r_{\max} = 1/(1 − Δ/(ρ|\ln ρ|)) → 1`; no admissible `r ≥ 2` at any
  rate. `r=2` becomes admissible exactly at the Johnson radius. **[P]**
- **The two-sided Delsarte LP collapses to packing.** `LP_2 = LP_1 = C(n,k)/C(n−d,k)` in `208/208`
  exactly-solved `ρ=1/2` cells; **constraint `|S_j| ≤ A_j^⊥` carries zero dual weight**; the LP value
  does not depend on `q` at all; overshoot is `Θ(n)` (`0.9669n` at the prize). **[M]**
- **Every product/tensor certificate** is worse than packing by `≈ 2^{6.7×10^7}`, depending on `u` only
  through `u(0)` and `\min_{t≠0}u`. Kills Chernoff and the Gauss-period family. **[P]**
- **MacWilliams with absolute values**, **combinatorial packing** (`2^{1013970}`), **all shape bounds**
  on the set-system form (`≈2^{0.96n}`). **[P]**
- **No per-shell bound on `S_j` can work**: at `f = 0`, `χ(0)=1` forces `S_j(0) = A_j^⊥` for every `j`
  while `Λ(0) = 1`. All cancellation is **inter-shell (Möbius)**, not field cancellation. **[P]**
- **Ewald sphere / Kikuchi lines / maximum entropy**: no analogue (no beam, no wavelength; MEM returns
  the annealed term). **[P][S]**
- **Geometric group theory**: `D_∞` is virtually cyclic, so growth is linear, it is amenable, and it is
  QI to `ℤ` — every invariant degenerate. **[P]**

## 9. RETRACTED (listed so they are not re-derived)

- **[R]** "The one-sided Delsarte LP is vacuous, permitting `Λ ≈ |𝒞|/2`." Refuted: `LP_1(8,4,9,0)=1`.
  Constraint (ii) is `k` *simultaneous* equalities, not one.
- **[R]** "Constraint (iii) is essential; any proof must use the two-sided LP." Refuted in the opposite
  direction — (iii) is inert.
- **[R]** "`Λ` sees only `nΔ` dual shells." True of `N_d`, false for `Λ`.
- **[R]** "The prize is `|S_j(f)| ≤ (A_j^⊥)^{1/2+ε}`." False at `f=0`.
- **[R]** "The extremal word has maximal **torus** stabiliser." False — `42/50` cells, failures at
  `(q,\,d=3)` for every characteristic but `3`, gap growing in `q`.
- **[R]** "No positive-definite certificate can prove the prize (because its value is `f`-independent)."
  Non-sequitur; an upper bound on a maximum need not vary with `f`.
- **[R]** `u_c = 268`. Correct value `265.711`; Stirling was accurate to `0.003` bits.
- **[R]** The char-`0` staircase count as a benchmark below `q ≈ 2^{u/2+1}` (the pigeonhole term
  `C(u,ρu+1)/q` dominates there). Correct at the prize; wrong at every computationally reachable scale.

## 9a. EXTERNAL STATE OF THE ART (added after literature reconnaissance)

- **The companion conjecture has FALLEN, on this exact domain.** Krachun–Kazanin–Haböck (eprint
  2026/782) / Kambiré (arXiv:2604.09724, April 2026) refute the BCIKS20 correlated-agreement conjecture
  at distance `η = Θ(1/\log n)` below capacity for `μ_n ⊆ 𝔽_p^*`, `n` a `2`-power, `p` prime, with a
  line `f+zg` having `≥ n^{C}` close values but no correlated agreement. **This is Prize Challenge 1
  (MCA). The spec's target is Challenge 2 (list size `Λ`), which stands** — the prize paper states the
  implication between them is open. **[S]**
- **Paper read in full. Their agreement sets ARE unions of cosets of `μ_m ≤ μ_n`, `m` a `2`-power** —
  the same subgroup tower. **[S]** So **a second structure exists on this domain that the corpus has
  not found.**
  - **RETRACTED (scanner, commit `80869a2`): the claim that their count "collapses to triviality as
    `ρ → 1/2`".** It rested on the `|H^{(+r)}| = C(s/2,r)` formula, which is **false by computation**:
    trivially wrong at `r = 1` (true value `s`, formula gives `s/2`), and at `r = s/2` the true values
    are `2, 5, 41, 3281, 21523361 = (3^{s/2}+1)/2` (OEIS A059917) against the formula's `1`. **[M-agent]**
  - Consequence A (`ρ = 1/2` is safe from that technique) — **OPEN**, was inferred from the retracted
    collapse.
  - Consequence B (`ρ = 1/4, 1/8, 1/16` brackets at risk) — **OPEN**, same reason. The
    saturation-deficit argument (`ORCH_the_saturation_deficit.md`) is now the only live reason to doubt
    those brackets, and it is independent of this family.
  - Still blocking any numerical comparison: their count is of good `z` values on a line (an MCA
    quantity), **not** a list size.
- **NEW AND UNRESOLVED — Corollary C.6 of the prize paper itself.** The prize paper's Appendix C
  proves, for smooth `ℒ` of size `n = ms`, `1 ≤ r < s`, `(r−1)m < k ≤ rm`:
  `|Λ(𝒞, δ_min − (rm−k+1)/n)| ≥ C(s,r)` — using **all** `r`-subsets, with **no subset-sum condition**
  (a vacuously `(G,r,0)`-useful family). At `Δ ≈ 1/u` that is `≈ 2^{uH(ρ)}`, the **square** of the
  corpus's `Λ^rot_u = C(u/2−1, ρu/2) ≈ 2^{(u/2)H(ρ)}` — which is structurally their **Corollary C.7**,
  the `(G,r,1)` antipodal-pair family, bought at the price of a degree window twice as wide. If C.6 is
  applicable at the prize `(n,k)`, budget `2^{128}` is crossed at `u = 128` not `256` and `δ^*` at
  `ρ = 1/2` becomes `0.4921875`, not `0.49609375`. **Must be adjudicated before any `δ^*` is quoted.**
  See `DIGEST_the_prize_paper.md` §8 (Appendix C) and §10.1. **[S]**
  - **RESOLVED, favourably (`ORCH_the_proof_architecture.md` §1): C.6 is PINCHED OUT at the prize
    `(n,k)`.** Since `m | k` exactly at every prize rate, C.6's window `(r−1)m < k ≤ rm` forces
    `r = ρs` and the trivial radius `1−ρ`; it cannot reach below capacity. The below-capacity family
    is **C.7 with `r = ρs+1`** — radius `1−ρ−1/s`, count `C(s/2−1, ρs/2)` — **which is the corpus
    construction symbol for symbol at all four rates.** No banked number moves. **[verify]**
- **SUPERSEDED THE SAME DAY — THE BANKED `δ* = 520192/2^{20}` IS REFUTED
  (`ORCH_the_product_pin.md`).** The **product-pin theorem**: `f = αx^{s−1}+βx^{ρs}` has
  `Λ = C(s, ρs+1)/s` EXACTLY at radius `1−ρ−1/s` (agreement sets ⟺ complements with pinned product,
  which lives in the GROUP `μ_s` — no Lam–Leung rigidity), level-exact, `q`-invariant, and lifts to
  every fold rung by `x ↦ x^g`. Verified `u=8 → 7` (exhaustive global max), `u=16 → 715` — **the
  banked "reflection record" `715 = C(16,7)/16` was this family**. At the prize:
  `Λ(𝒞, 0.49609375) ≥ C(256,127)/256 = 2^{243.66} ≫ 2^{128}`. **New bracket:
  `δ* ∈ [0.4921875, 0.49609375)`; at every rate `u*` halves.** The additive crystal
  (`C(u/2−1,ρu/2)`) is the rigid shadow; the multiplicative shell is the true scale. **[P][M][M-x]**
- **Provenance:** Kambiré's arXiv posting (9 Apr 2026) precedes the original authors' formal report
  (eprint 2026/782, 20 Apr 2026) by eleven days; the sketch by Krachun and Kazanin predates both.
  **eprint 2026/680 — the prize paper — is not cited in it.** **[S]**
- **Generic vs smooth is an exponential separation.** For *generic* RS codes, list sizes at the same
  distance from capacity are **linear in `u`** (Shangguan–Tamo; Goldberg–Shangguan–Tamo;
  Rudra–Wootters). Ours is `2^{u/2}`. **The prize's entire difficulty is non-genericity — i.e. the
  `2`-power subgroup structure.** **[S]**
- **Not in the literature:** the all-or-nothing identity (§5.3) under any name; any bound beating
  Johnson/MRRW at weight `≈n/2`, relative distance `≈1/128`; the construction `\tfrac12C(u/2,u/4)`;
  any general "symmetric extremiser" theorem — the sole case where symmetry-implies-optimal is proved
  is Cohn–Kumar in dimensions `8` and `24`. **[S]**
- **Confirmed externally:** §5.8's zero-sum count matches **OEIS A103306** exactly at `n = 8, 16, 32`.
  **[S]**
- The prize is real: **$1M, Ethereum Foundation, proximityprize.org**, with challenge statements
  matching this object (the page uses the phrase "smooth evaluation domain"). **[S]**

## 9b. SCOPE, SETTLED

- **`Λ(𝒞^{≡m},δ) = Λ(𝒞,δ)` exactly** for `m = 1..4` and every `δ ≤ 1−ρ` — exhaustive at `n=8`,
  `600/600` seeded at `n=16`. **Reduction:** for `|U| ≤ n−k` a coset has at most one element supported
  in `U`, so an `m`-tuple is determined by its joint error support, the count depends on the `m`
  syndromes only through `V = \mathrm{span}(s_i)`, and the maximum sits at `\dim V = 1`. **[M]**
  > **The `m = 1` corpus transfers at every rung. `Λ(𝒞,δ) ≤ ε^*|𝔽|` at `δ_{256}` settles the challenge
  > for every constant `m`.** Lemma 2.10's `2^{36.93}` is irrelevant against a truth of `1`.
- **`refl/rot` falls with `n`** at fixed `q`: `3.50 → 1.22 → 0.10` (`u=8`), `4.16 → 1.14` (`u=16`);
  residual uncertainty makes these upper bounds. **`δ^*` is not threatened by the reflection.** **[M]**
- **No nonzero syndrome is fixed by both a nontrivial rotation and a reflection** (`n+k−1 = 3n/2−1` is
  odd; `2r ≡ n+k−1 \bmod m` is unsolvable for even `m`). The dihedral conjecture's branches are
  **disjoint**. **[M]** *(Verified here for `R` itself; not checked for the class `T^{2a+1}R`.)*
- **The extremal word is an isolated peak.** One syndrome-coordinate change drops `Λ` from `715` to the
  `109` background; `0.00%` survive at `h=3`; the random control is perfectly flat; the maximiser set
  at a construction-dominated cell is a **single `D_n`-orbit**. Sharpness tracks `Λ/\text{annealed}`.
  **First measured support for extremality (A1).** **[M]**

## 10. OPEN

- **THE PRIZE (upper half).** `Λ(𝒞, 520192/2^{20}) ≤ 2^{128}`, a maximum over **all** `f ∈ 𝔽^n`.
  Equivalently, in set-system form: **how large can a family of `(k+g)`-subsets of `[n]`, pairwise
  meeting in `≤ k−1` points, be — when it arises as the zero sets of a coset of `RS[n,k]`?** Every
  shape bound gives `2^{0.96n}`; the truth is `2^{123.17}`. **The clause "arising from an `RS` coset"
  carries the entire `0.96n` bits.**
- **Equivalently, geometrically:** no point of `𝔽_q^{\,n−k}` lies in more than `2^{128}` of the
  `C(n,δn)` `δn`-secant spans of the rational normal curve.
- **The dihedral conjecture [C].** `Λ(𝒞,δ) = \max_{H ≤ D_n} Λ_H(δ)` — the maximum over covers of the
  base orbifold, reducing a maximum over `2^{1.34×10^8}` syndromes to **`62` cases**. Evidence:
  `50/50` cells at `n=8`; supplies best-known `Λ` at every radius at `n=16` (records
  `(1,6,34,715,12870)`) that `40{,}000` random cosets and `137` hill-climbs never reached. **[M]**
- **Extremality (A1) [C].** That the max over `f` is attained on the coset/class family.
- **Master conjecture [C].** `\log_2Λ_𝒞(δ) = \max(n[H(δ)−(1−ρ−δ)Q],\ H(ρ)/(2(1−ρ−δ)),\ 0)+o(n)`.
  Small-cell evidence suggests the `\max` may be a `+`: at `n=16,q=17,u=8,d=6` the staircase coset has
  `26` elements `= 4` (construction) `+ 19.9` (annealed). **[M]**

## 11. THE PRIZE INSTANCE — every number in one place

`n = 2^{20}`, `k = 2^{19}`, `ρ = 1/2`, `d = 520192`, `g = nΔ = 4096`, `u = 256`, `Δ = 1/256`,
`q < 2^{256}`, `Q = 256`, `ε^* = 2^{−128}`, budget `2^{128}`.

| quantity | value |
|---|---|
| annealed `E[Λ]` | `2^{−56.49}` |
| `\mathrm{std}(Λ)` | `2^{−28.25}` |
| construction `C(127,64)` | `2^{123.17}` |
| **budget** | `2^{128}` — **slack `4.82` bits** |
| spike height | `2^{151.43}` standard deviations |
| measure of the extremal class | `≤ 2^{−302.9}` |
| dihedral construction at `u=256` | `2^{60.70}` |
| packing `=` LP | `2^{1013968.69}` (overshoot `0.9669n`) |
| product-certificate floor | `2^{66{,}584{,}576}` |
| moment ladder `r^*` | `≈ 5.57×10^7 ≈ 53n` |
| pair-term suppression | `2^{−979401}` |
| defect suppression | `2^{1013874}` |
| `u_c` (continuum crossing) | `265.711` |
| `φ(n) = k` | `524288` |
| `\mathrm{rank}\,ℤ[ζ_n]^+ = k/2` | `262144` |
| `|𝒞| = q^k` | `2^{134217728}` |
| `|𝔽^n| = q^n` | `2^{268435456}` |

**Four independent appearances of `1/2` at this instance:** the rate is `1/2`; the budget is the
birthday bound `ε^* = |𝔽|^{−1/2}` (the phase boundary `2β = Q`); `φ(n) = n/2 = k`; and `Δ = H(ρ)/Q`
puts the required cancellation at the square-root point. The first two are the same equation read
twice. **[P]**
