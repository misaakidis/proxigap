# THE PRIZE — ROUND 136: the analytic-combinatorics pass — three exact identities, one small theorem, and two placements that say where the enemy actually lives

**2026-08-16.** Asked to run generating functions, complex counting, eigenvalues, power series,
frequencies, sums of sums, congruences/coefficients, harmonics, geometric series, partial fractions
over the problem. Everything below is either **verified exactly** or explicitly a placement.

> **A. THE AGREEMENT GENERATING FUNCTION DECOMPOSES EXACTLY** (verified over all tested `w` at
> `(n,k,p) = (8,4,17), (8,4,41)`, full codeword enumeration, exact rational arithmetic):
>
> For `A_w(z) := Σ_{c∈𝒞} z^{agree(w,c)}` and `N_j(w) := #{j`-subsets on which `w` is interpolable`}`:
>
> 1. **MDS universality.** `N_j(w) = C(n,j)·p^{k−j}` for **every** `w`, for all `j ≤ k`.
> 2. **Mean + excess.**
>    ### `A_w(z) = p^{k−n}(z+p−1)^n + Σ_{j>k} E_j(w)·(z−1)^j`, `E_j := N_j − C(n,j)p^{k−j}`.
>    All word-dependence lives in the **excess polynomial**, supported on degrees `(k, n]`.
> 3. **The alternating tail functional** (binomial tail inversion; for `j > k` each subset is
>    claimed by at most one codeword, so `N_j = Σ_c C(agree(w,c), j)` with no double count):
>    ### `|Λ_{≥τ}(w)| = Σ_{j≥τ} (−1)^{j−τ} C(j−1, τ−1)·N_j(w)`.
>    **Safety at rung `t` touches only `N_j` for `j ≥ k+t`** — the lower excesses (including
>    R125's `2^{243.66}` at `j = 129`) drop out identically.
>
> **B. TWO-ADIC PURITY OF UNIQUE INTERPOLATION (a two-line theorem).** Every `k×k`
> consecutive-column minor of the `μ_{2^m}`-DFT is a Vandermonde `∏_{i<j}(x_i−x_j)` on the chosen
> nodes; in `ℚ(ζ_{2^m})` only 2 ramifies, so every `1−ζ^c` has 2-power norm (verified: all 15
> values at `n=16` are `2, 4, 16, 256`), hence **every such minor has algebraic norm `±2^t` and
> never vanishes mod any odd `p`.** MDS-ness of the prize code with a 2-adic certificate — and the
> sharp consequence: **the char-`p` accidents cannot live in the Vandermondes.** They live in the
> *Schur/elementary-symmetric values* `e_l(B)`, `B ⊂ μ_n` (non-consecutive-column minors =
> Schur × Vandermonde), which is exactly where R125's criterion put them.
>
> **C. THE CRYSTAL IS ARCHIMEDEAN-REGULAR** (all `C(16,8) = 12870` minors over `ℂ`, measured):
>
> | antipodal pairs in the node set | 0 | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|---|
> | min `\|det\|` | **0.0577** | 0.296 | 3.50 | 22.4 | **43.9** |
> | median | 163 | 180 | 237 | 334 | **512.0000** |
> | max | 2088 | 2129 | 2272 | 2624 | **4096.0000** |
>
> **Antipodal node-sets are the best-conditioned, not the worst** — medians and maxima land on
> exact powers of 2 (the `2^4·V_{even}(x²)·V_{odd}(x²)` factorisation). The near-singular
> archimedean minors are the *unstructured* ones. So the crystal is invisible to archimedean
> conditioning: **the attack is a mod-`p` coincidence phenomenon on maximally well-conditioned
> objects** — which reorients the char-0-transfer idea: what must be transferred is Schur-value
> vanishing (Lam–Leung's territory), not matrix degeneracy.

---

## 1. Complex counting and Gauss periods: why the lattice was necessary, measured

The syndrome count has the exact complex-analytic form (verified to `3e−15`):

> `N(λ) = [x^s] (1/p) Σ_t e_p(−λt) ∏_{v∈μ_n}(1 + x·e_p(tv))`, and
> `log ∏ = Σ_m (−1)^{m+1}(x^m/m)·η(mt)` with **`η(u) = Σ_{v∈μ_n} e_p(uv)` the Gauss periods** —
> the power-series/Newton form of "sums of sums".

So max-vs-mean over syndromes is *equivalent* to cancellation in Gauss periods of the tiny subgroup
`μ_n`, `n = polylog(p)`. Measured:

| `(n, p)` | `max_{t≠0}|η(t)|` | `√n` | trivial `n` |
|---|---|---|---|
| (8, 17) | 2.56 | 2.83 | 8 |
| (8, 41) | **4.53** | 2.83 | 8 |
| (16, 97) | **6.93** | 4.00 | 16 |

**No square-root cancellation.** This is the measured face of a known wall: Bourgain–Glibichuk–
Konyagin needs `|H| ≥ p^δ`; for `|H| ~ log² p` nothing nontrivial holds, and extreme periods exist.
At `(16, 97)` the triangle-inequality bound on max−mean (`70.3`) nearly matches the truth (`65.3`)
— at small `p` the exponential-sum route is close to sharp *and* close to useless, and at the
prize's `p = 2^{255}` the `t`-sum has `2^{255}` terms whose cancellation **is** the lattice
computation. This is the precise sense in which the theta/Banaszczyk route of R111 was forced:
the harmonic-analysis route re-derives the problem, in the regime where its own literature stops.

## 2. The partial-fraction / geometric-series face of safety

The Gram matrix of the prize's evaluation columns is the **Dirichlet kernel mod `p`**:
`(F^*F)_{x,y} = Σ_{d<k}(x̄y)^d = (1−(x̄y)^k)/(1−x̄y)` — a geometric partial sum at ratios in `μ_n`.
Three placements follow (recorded, not proved):

- **Uncertainty/Slepian.** Codewords are band-limited signals mod `p`; safety = "few band-limited
  signals concentrate on 125 of 256 samples" — a **robust finite-field uncertainty principle**.
  For `ℤ/2^m` the Donoho–Stark equality cases are subgroup-coset indicators × modulations — **the
  crystal is the DS equality case**, and the prize asks that DS equality cases be the only
  near-violators, quantitatively, mod `p`.
- **RIP and the deterministic `√`-barrier.** Random sample sets give RIP (the generic capacity
  results); structured sets fail exactly on the crystal atoms. Johnson = the coherence/Gershgorin
  (pairwise-eigenvalue) bound; **past-Johnson for an explicit domain = deterministic RIP past the
  square-root bottleneck** — the Bourgain–Dilworth–Ford–Konyagin–Kutzarova problem, open in `ℝ`
  since ~2011. The safety half sits on the finite-field cousin of a notorious open problem; its
  known partial tool (additive energy of the column set — here energy of `μ_n`, a theorem-rich
  subject for `|H| ≥ p^δ`) fails in our size regime for the same reason §1 does.
- **Sharp-cutoff holonomy = higher Dedekind sums.** Replacing the Gaussian in R134's identity by a
  box gives `(1/p)Σ_t ∏_i D_B(tαⁱ/p)` with Dirichlet kernels — products of sines/cotangents:
  **Zagier's higher-dimensional Dedekind sums** with weight vector the geometric progression
  `(1, α, …, α^{h−1})`. Zagier reciprocity swaps `p ↔ weights`; for a *geometric* weight vector the
  reciprocity image is again geometric-with-twist — a self-similarity that might telescope.
  Untested; one afternoon of computation at small `p` would say if the reciprocity closes.

## 3. Eigenvalues: the transfer-operator / quantum-cat-map form

R134's holonomy sum is a trace: `ρ_σ(𝔭) = (1/p)·Tr(J·M^h)` with `M = (convolution by Gaussian
weights) ∘ (Koopman of c ↦ αc)` and `J` = parity. In the frequency basis `M` is a Gaussian-weighted
jump process on frequencies twisted by the multiplication map — **a quantised cat/torus map**, and
`h = 128 ≈ ½log₂p` is the **Ehrenfest time** of that map. The residual says: *no strong scarring at
the Ehrenfest time*; the crystal/instanton is the scar candidate. This puts the problem next to
Kurlberg–Rudnick's quantised torus automorphisms (where the objects are Weil-representation
exponential sums) — a genuine literature, and the same verdict as §1: the tools there are
exponential-sum bounds of exactly the kind that stop at our parameter sizes. `‖M‖ ≤ θ(q)` recovers
the trivial bound; everything beyond is `G`–`P` non-commutativity.

## 4. Self-duality at the prize's rate

`Σ_{x∈μ_n} x^a = n·[n|a]` gives `𝒞^⊥ = x·RS[μ_n, n−k]` exactly; at `ρ = 1/2` therefore
**`𝒞^⊥ = x·𝒞` — the prize sits at the self-dual rate of the MacWilliams involution**, so the
Krawtchouk/coset-tail problem maps to itself under Fourier. Nothing is gained for free, but every
future inequality can be checked for MacWilliams-self-consistency, and `ρ = 1/2` joins the list of
edges the prize is designed to sit on (with `n ≈ log₂|𝔽|`, R135 §3, and `δ*` at 2.85 bits).

## 5. What this round changes

- **Bookkeeping**: safety now has an exact, minimal parametrisation — the excess profile
  `(E_{k+1}, …, E_n)`, with rung `t` reading only `j ≥ k+t` through the alternating functional.
  The R135 LP cone is precisely "`A_a ≥ 0`" in this language — the two rounds are one framework.
- **Location of the enemy**: not in Vandermondes (2-adically unit, §B), not in archimedean
  conditioning (§C), not reachable by tiny-subgroup exponential sums (§1) — it is the mod-`p`
  arithmetic of Schur values on `μ_n`-subsets. That is the sharpest "what the domain must supply"
  statement yet, and it is the same object on both halves (`e_l(B)` in R125's criterion; ternary
  relations in `𝔭`).
- **Dead-ends made precise**: harmonic analysis and quantum-chaos routes re-derive the problem at
  exactly the parameter regime where their literatures stop (§§1, 3).

## 6. Fences

§A verified by full enumeration at two parameter sets (four/three words each), exact rationals; the
decomposition (ii) is equivalent to (i) + binomial inversion, so its content is (i) — stated so the
note does not oversell; the displayed excess dicts truncated Fractions to ints in printing (display
only; checks used exact values). §B's norm computation is at `n=16` numerically plus the
ramification argument; the theorem is classical in substance ("only 2 ramifies"), packaged for this
use. §C is a complete enumeration at `n=16` over `ℂ`; the power-of-2 medians are exact to printed
precision; interpretation ("accidents live in Schur values") is derived, not itself measured at the
prize. §1's period maxima are exact scans over all `t`; the BGK-regime statement is the subagent-
confirmed literature picture from earlier rounds. §2's three placements and §3 are placements —
named literatures, no new bounds; the Dedekind-reciprocity telescoping is explicitly untested.
§4's duality computation is exact and elementary. **No bound on the prize is improved. The prize
is not proved.**
