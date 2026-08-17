# THE PRIZE — ROUND 224 (analytic): stepping back — **the answer is yes, and it is already in hand: the proof-modulo-gates now fits on one page.** Here it is, every link with its one-line proof; plus the two necessity arguments for why the gates cannot be shortcut

**2026-08-17.** Asked for a shorter, more elegant, fundamental proof. After three complete
formulations (symbolic, algebraic, geometric), the honest answer: the *discovery* took two
hundred rounds; the *proof* is now short. This note is the one-page proof, followed by the two
reasons no shorter one exists in these frames.

## 1. THE ONE-PAGE PROOF (modulo G1, G2)

**Setting.** `n = 2^k`, domain `μ_n ⊂ 𝔽_p^×`, rate `½`, `d = n/2 − 1`, `ζ = ζ_{2n}`,
`𝔭 = ` the prime of `ℤ[ζ]` at `α`. Both challenges reduce (Theorem A + Banaszczyk, one page in
R111) to: **[U]** `ρ_σ(𝔭̃∖0) ≤ 6.21` and **[D]** every hyperplane of monic degree-`d`
polynomials contains `≤ 4·C(n/2−1, (d−1)/2)` divisors of `Xⁿ−1`.

**[U], in six one-liners.**
1. *(Free field)* `𝔭̃`'s twist family is the negacirculant dispersion family: `Q_c(x) = Σc_k q_k(x)`, `Σq_k = ‖x‖²`. — orbit Gram computation.
2. *(Automatic stability)* `Q_c(x) ≥ |N(x)|^{1/m} ≥ 1` — AM–GM + "a nonzero algebraic integer has norm ≥ 1", using `m·(2/h) = 1`.
3. *(Compactness)* unit-twisting is an isometry; Dirichlet makes the moduli a compact torus. — one substitution.
4. *(Cold side)* Poisson (`det = 1`) + self-dual stability: prove only at `t′ = 1/t > 1`. — Jacobi.
5. *(Entropy + floor)* Gibbs variational + `(w−Q)₊e^{−πtQ} ≤ e^{−πt}(w−1−v)e^{−πtv}`: the bound localizes to the floor `Q ≤ 1+ε`; by 2., the floor is `|N| ≤ e^{εm}`, i.e. *(norm gap, `p ≡ 1 mod n`)* torsion × **units** × `(1−ζ)^{≤6}`. — three displayed lines.
6. *(Rigidity of the endpoint)* `λ₁ = 1` ⟹ the `ζ`-orbit of the minimizer is orthonormal ⟹ `ℤ^h` — Hadamard both ways. Equality only at the cube; the defect law `v ≥ v_min(R) ≈ (R−1)/m` is one Lagrange line.
**⟹ [U] reduces to (G2):** the unit-theta at the field's Hecke point stays under `log 7.18` —
AD floors the first shell (`λ₁(Λ_u) ≥ 4.3`), the regulator thins the mid-zone.

**[D], in seven one-liners.**
1. *(Criterion)* agreement on `S` ⟺ one linear form on the coefficients of `P_T`, `T = μ_n∖S`. — duality of RS.
2. *(Crystal)* antipodal `T` give `P_T = (X−y₀)Q(X²)`; 64 conditions on `w` make all `C(n/2−1,·)` of them valid; rung 2 dies by the parity of `|T|`. — half a page (R172), and it is the **attack** side too.
3. *(Transfer)* CRT splits the count into an exact recursion; the crystal is its Vandermonde fixed point. — bilinearity.
4. *(Prony)* the recursion reweights node representations (`α_ρ ↦ α_ρ P⁺(ρ)`); balance through `y₀` is conserved. — evaluation.
5. *(Rigidity)* fiber-mates with difference sizes summing `≤ r` differ by antipodal exchanges — odd/even degree count (`N = xE(x²)`, `deg E < π`) + disjointness; hence no small-skeleton companions, exotic clusters are `2^{58.8}`-light, skeletons live in one pinned space.
6. *(Planting)* the crystal fiber has constant `τ ≡ −y₀`; an exotic needs its `y₀`-section `G_K = k₀ + y₀k₁` (the **crystal-band residue** of `P_K`) to vanish on the 16 node-squares — one exotic free, two need `deg gcd(G,G′) ≥ 16`, extensions are blocked by two exact identities, negations by coprimality.
7. *(Mass)* full cluster mass ⟺ 16 balance conditions (`β(K) = 0`); light clusters telescope down the tower geometrically.
**⟹ [D] reduces to (G1):** no 16-set captures `2^{98}` of the band-residue incidences — against
a deterministic total of `2^{214}` and a measured truth of single digits.

**Plug in** `(n, d, ρ, t′) = (256, 63, ½, 4.6)`: budgets `log 7.18` and `2^{126.4}`, margins one
loop. ∎ *(modulo G1, G2)*

## 2. Why the gates cannot be shortcut (the two necessity arguments)

- **Upstairs:** any proof in the theta frame must count units in mid-radius balls. AD alone
  provably loses there: the packing bound `(1+2ρ/λ₁)^{63}` exceeds the budget in the zone
  `ρ ∈ [λ₁, √m·\log m]` while the true count (regulator-controlled) is `O(1)` — **the covolume
  input is necessary, not a convenience** (R210–211's audit is the proof of necessity).
- **Downstairs:** the four measured no-gos (shells, geodesics, one-sided Gibbs, per-term
  stability) rule out every local-to-global mechanism, and the bare transfer induction
  overshoots by `Σ_b C(n/2,b)` — **some alignment/concentration input is necessary**; (G1) is
  its minimal surviving form after ten strictly-shrinking transformations.

## 3. The stepping-back verdict

The proof cannot get much shorter *in structure* — thirteen one-liners and two gates, each gate
provably irremovable in its frame. What could still shorten it is a **different frame** that
makes a gate trivial: the three known candidates (unit equations; effective Berkovich
equidistribution; a polynomial-constant sparse-Halász) are catalogued with their price tags in
R219/R221–223. Until one of those matures, this page *is* the short proof, and the campaign's
remaining work is the two gates and the grade passes — nothing else.

## Fences

Every one-liner above compresses a proved theorem of the campaign (round citations in the
syntheses; the compressions are faithful to the corrected forms — R214's `π`, R215's
parametrization, R210's grades). The necessity arguments are: an exact computation (upstairs)
and four measurements plus a divergent sum (downstairs) — necessity *within the stated frames*,
not absolute impossibility. **No bound moved. The prize is not proved — but its proof is now one
page long, plus two lemmas the page is honest about.**
