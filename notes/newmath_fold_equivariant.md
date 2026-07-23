# ATTEMPT B — fold-equivariant trace formula: Swan flow under [2], equivariant thinning of the 4^k wild characters

*2026-07-23, Opus NEW-MATH agent (Attempt B). Charge: attempt the H^1 analog of T1's
fold rigidity (log p per level, the campaign's one proven rigidity) — (1) a Swan-per-fold
law under the norm/square map, (2) equivariant reduction of the 4^k wild characters under
the available symmetries, (3) chain both along the tower, (4) numeric tests. Grounded in:
`lemma_x_strategy_audit.md` §C (break count, C=4 sharp), `monodromy_layer2_attack.md`
§2/§5/§8 (F_3, torus rule, stripe AGG), `a0_monodromy_family.md` (A0(1)–(5)),
`V_two_pushforward_proof_attempt.md` + `V_minus1_distinctness_theorem.md` ([2]_* bookkeeping,
[−1]-distinctness [THM]), `FLAGSHIP_PROOF_LEDGER.md` §1/§6 (T1, C1). Scripts:
`experiments/newmath_fold_swan_conservation.py`, `experiments/newmath_fold_equivariant_orbits.py`
(predictions registered in docstrings BEFORE first run; one registered prediction falsified
and corrected — recorded in §5). Tags per RESEARCH_METHODOLOGY.md §3. NO COMMIT.*

---

## §0. FRONT-LOADED VERDICT

> **REDUCES-to-known-wall — with three small proved lemmas and one new exact identity as
> positive residue.** The two halves of the attempt resolve as follows.
>
> **(1) Swan flow: there IS an exact Swan-per-fold law, and it is a CONSERVATION law.**
> The fold `[2]: x ↦ x²` is tame (p odd), and per fold level: **breaks halve, rank
> doubles, Swan is invariant** — and, stronger, `H^i_c(𝔾_m, [2]_*𝓖) ≅ H^i_c(𝔾_m, 𝓖)`
> exactly (finite pushforward is exact and proper). So the fold converts slope into rank
> at constant Swan, and **dim H^1_c is a fold invariant**: chaining log₂ n levels
> composes identity maps. The H^1 analog of T1's log-p-per-level does not exist, and the
> reason is precisely nameable (**BREAKS-AT: two-budget absence** — T1 needs an
> archimedean ceiling *against* a 𝔭-adic floor on an integer; the ℓ-adic side has one
> budget, Swan, and it is conserved). Bonus: the `½` in the banked
> `Swan_∞(F^{⊗2k}) = ½(4^k − C(2k,k))` **is one fold factor** (§2.4).
>
> **(2) Equivariant reduction: the relevant sector is provably NOT exponentially thin.**
> The wild (error-carrying) sector equidistributes across ALL isotypic components of the
> word-rotation group `C_{2k}` to within `2^k = √(4^k)` (Lemma E, proved + verified exact
> to k = 12); the FULL Schur–Weyl symmetry only relocates the exponential into
> multiplicities — the exact conservation identity
> `Σ_m [C(2k,m) − C(2k,m−1)]·(k−m) = ½(4^k − C(2k,k))` (Lemma S, proved + verified exact
> to k = 300) — and the largest single Schur piece still carries `Θ(4^k/√k)` of the Swan.
> The Q4-resonant torus sector is exactly a `1/d` fraction (E4, exact). Total equivariant
> gain: `poly(k)·d·n` — polynomial, already priced into the corpus's stripe/threshold
> accounting.
>
> **(3) Chained: factor 1 (Swan) × poly (equivariance) = poly.** The residual object
> after every fold/equivariant reduction is the per-sector aggregate Weil error
> `‖W_σ‖²_error` of `monodromy_layer2 §8.3` — the re-encoding is exact and lands on
> Missing Lemma X / the d-uniform large sieve at `#sheaves ≈ conductor`. C1 unchanged.
>
> **(4) Numerics: all structural predictions PASS; one registered prediction was
> FALSIFIED and yielded a new exact identity** — the k=1 fold cross-term is not a
> generic weight-3 object but EXACT: `X_j = −p(ρ^{−j}(i) + ρ^{−j}(−i))` (weight ≤ 2,
> verified 1e−10; zero for p ≡ 3 mod 4). The k=2 fold patterns show the first genuine
> cohomological errors, all at `≤ p^{2.58}` under r=2 Frobenius amplification — the two
> fold pieces `{F, [−1]^*F}` do NOT conspire (the baby case of the open joint
> `2^κ`-distinctness, evidence not proof).

---

## §1. Objects and conventions

- `F_j` = the rank-2 t-line Gauss-pair sheaf, trace `T_j(t) = Σ_{a∈F_p^×} ρ^j(a)ψ(a+ta²)`,
  `ρ` of order `d | p−1`; structurally `F_j = FT_ψ(N_j)`, `N_j = [2]_*(L_{ρ^j} ⊗ L_ψ)`
  (`a0_monodromy_family.md`). ∞-slopes `1/2`; at ∞ the local wild structure is Ind through
  the tame quadratic cover of a break-1 character (Kloosterman-type; `lemma_x_strategy_audit`
  critic C.1) `[GROUNDED]`.
- The fold is `[2]: 𝔾_m → 𝔾_m`, `x ↦ x²` — finite, étale of degree 2 over `𝔾_m`, totally
  TAMELY ramified over 0 and ∞ (p odd). Deck group `{1, [−1]}`. This is the sheaf-side face
  of the crystal fold `μ_n → μ_{n/2}` (`V_two_pushforward_proof_attempt.md`).
- Wild-inertia model of `F^{⊗2k}` (k copies `F`, k copies `F^∨`) at ∞, after one unfold
  (`[2]^*`, coordinate `a`, `a² ~ t`): the `4^k` characters `ψ(c·s(ε)·a)⊗(tame)`,
  `ε ∈ {±1}^{2k}`, `s(ε) = Σεᵢ`; wild ⇔ `s ≠ 0`; tame count `C(2k,k)` `[GROUNDED,
  lemma_x_strategy_audit C.2]`.

---

## §2. Swan flow under the fold

### 2.1 Lemma B1 (fold-slope law) `[THM — standard local ramification theory, new instantiation]`

Let `f = [2]` at a totally tamely ramified point (0 or ∞; e = 2, p odd), `𝓖` an ℓ-adic
sheaf near the point.

> **(i) Pullback:** breaks double, rank is preserved, `Swan(f^*𝓖) = 2·Swan(𝓖)`.
> **(ii) Pushforward:** each break λ upstairs yields two breaks λ/2 downstairs; rank
> doubles; **`Swan(f_*𝓖) = Swan(𝓖)`**.

*Proof.* `L/K` the tame quadratic (totally ramified) extension of local fields,
`G_L ⊂ G_K` index 2. The wild inertia subgroups coincide (`[L:K] = 2` prime to p), and the
Herbrand function of `L/K` is `ψ_{L/K}(u) = 2u` for `u > 0`, so
`G_K^{(v)} ∩ G_L = G_L^{(2v)}` for `v > 0`: a break-λ character over L sits at break λ/2 in
K-upper-numbering. (i): restriction rescales the other way, λ ↦ 2λ, rank fixed. (ii):
`Ind_{G_L}^{G_K}V` restricted to the (common) wild inertia is `V ⊕ V^g` (Mackey, g the
nontrivial coset; conjugation preserves breaks): breaks `{λᵢ/2}` each twice,
`Swan_K(Ind V) = Σᵢ 2·(λᵢ/2) = Swan_L(V)`. ∎ (Cf. Katz, *GKM* Ch. 1; Serre, *Corps
Locaux* VI conductor–discriminant, tame case.)

### 2.2 Lemma B2 (the fold is invisible to H^•_c) `[THM — elementary]`

`[2]` is finite, hence proper and `R[2]_* = [2]_*` exact:

> `H^i_c(𝔾_m, [2]_*𝓖) ≅ H^i_c(𝔾_m, 𝓖)` for all i, exactly. ∎

### 2.3 Corollary B3 (the Swan-per-fold law is a CONSERVATION law) `[THM]`

Per fold level the flow on `(slope λ̄ = Sw/rk, rank R, Swan)` is
> **`(λ̄, R, Sw) ↦ (λ̄/2, 2R, Sw)`** — the fold converts slope into rank at constant Swan;
> after r levels: `λ̄/2^r`, `2^r R`, Sw and every `dim H^i_c` unchanged.

So the answer to the task's question "does Swan at level n/2 relate to level n by an exact
factor?" is YES — **the exact factor is 1**. The hoped-for H^1 analog of T1 (a per-level
gain composing along the tower) is refuted with proof: **BREAKS-AT: two-budget absence.**
T1's per-level log p is the tension of an archimedean ceiling `(2k)^{n/4}` against a
𝔭-adic floor `v_p ≥ ⌈w/2⌉` on the INTEGER `Res(Φ_n, f_D)`; `tr(Frob|H^1_c)` is a fixed-weight
algebraic number with no integrality to valuate, and its complexity budget (Swan = the
error-eigenvalue count) is fold-conserved by B2/B3. Composition along the tower composes
identity maps.

The only per-level action left on the H^1 side is on the FAMILY index: the crystal fold
keeps the even twist indices (`F_{2j'}(D) = 2F̄_{j'}(D̄)`, T2's identity) — a factor-2
family thinning per level, composing to `n` over the tower = the `μ_n` Fourier/sector
decomposition = polynomial, already in the stripe bookkeeping. `[DERIV]`

### 2.4 Lemma B4 (the ½ in the break count IS one fold) `[DERIV, unification]`

Unfold once: `[2]^*(F^{⊗2k})|_{wild ∞} = ⊕_{ε} L_{ψ(c·s(ε)a)}⊗(tame)`, upstairs Swan
`= #{ε : s(ε) ≠ 0}·1 = 4^k − C(2k,k)`. By B1(i) the downstairs Swan is half:
`Swan_∞(F^{⊗2k}) = ½(4^k − C(2k,k))`. The critic's break-count lower bound
(`lemma_x_strategy_audit` C.2) is Lemma B1 applied once; the Gauss-pair slope `1/2` itself
is `L_ψ`'s break 1 seen through the one fold inside `N_j = [2]_*(L_{ρ^j}⊗L_ψ)`. The
two-sided wall constant C = 4 is thus fold-stable by construction: folding cannot move it
(B3). No pun: "fold" here is literally the same map `[2]` in both T1's crystal and the
sheaf's local structure — but the invariant it moves (valuation vs Swan) is different, and
that difference is the whole point.

---

## §3. Equivariant reduction: is the relevant sector exponentially thin? NO — proved.

The symmetries genuinely available on the trace objects: (i) word rotation
`C_{2k}` (cyclic on tensor slots; on the wild model it rotates `ε`, fixing `s(ε)`);
(ii) the full Schur–Weyl / slot-permutation symmetry (superpolynomial order); (iii) the
`μ_n`/torus grading = the Q4 sector rule `Σj ≡ Σj'` (stripe `W_σ`, `monodromy_layer2 §8`);
(iv) the fold tower = one `ℤ/2` (χ₂-eigenspace) per level, composing to (iii). The
multiplicities must total `4^k`; a win requires the error-carrying sector to be
exponentially small. It is not, in any of them:

### 3.1 Lemma E (isotypic equidistribution of the wild sector) `[THM + COMPUTED]`

For every character `χ_ℓ` of `C_{2k}` acting on `{±1}^{2k}`:
```
  | mult_{χ_ℓ}(wild) − (4^k − C(2k,k))/2k |  ≤  2^k .
```
*Proof.* `mult = (1/2k)Σ_m χ̄_ℓ(m)·Fix_wild(m)`; a rotation by m fixes exactly the
`g = gcd(m,2k)`-periodic words: `2^g` of them, `C(g,g/2)` balanced (g even). For `m ≠ 0`,
`g ≤ k`, so `Fix ≤ 2^k`; the `m = 0` term gives the main term. ∎
Every `C_{2k}`-isotypic slice of the wild sector carries `(1+O(k·2^{−k}))·4^k/2k`
— **projection buys exactly the group order, never an exponential**. Verified exactly
(Burnside vs direct enumeration k ≤ 6; deviations ≤ 2^k through k = 12; max/min − 1 =
5.0e−4 at k = 12). The balanced/tame orbit side is where the cycle-lemma `(k+1)` Catalan
ratio lives — the MAIN term's bookkeeping, not the error's.

### 3.2 Lemma S (Schur–Swan conservation: the full symmetry only relocates the exponential) `[THM + COMPUTED exact]`

`F` rank 2 ⇒ `F^{⊗2k} = ⊕_{m=0}^{k} (Sym^{2k−2m}F ⊗ det^m)^{⊕ b_m}`,
`b_m = C(2k,m) − C(2k,m−1)` (ballot numbers). `det F` is tame at ∞ and
`Swan_∞(Sym^{2k−2m}F) = k − m` (the `2k−2m+1` characters `ψ(c·s·a)`, `s` even, one tame).
Swan additivity then demands, and telescoping proves:
```
  Σ_{m=0}^{k} b_m·(k−m)  =  ½(4^k − C(2k,k))          (verified exact, k ≤ 300)
```
*Proof.* `Σ_m (k−m)(C_m − C_{m−1}) = Σ_{m=0}^{k−1} C(2k,m) = ½(4^k − C(2k,k))` (Abel). ∎
**Reading:** even under the LARGEST symmetry the distinct conductors collapse to poly(k)
(`Sw ≤ k` per piece) but the multiplicities `b_m` carry the `4^k` straight back into the
trace error — Strategy A's kill (`lemma_x_strategy_audit` §1), now as an exact identity.
The largest single piece `b_m(k−m)` still holds `Θ(4^k/√k)` of the Swan (measured
fraction `0.187 → 0.025` from k = 2 to 256, `≈ 0.4/√k`): **no thin "relevant piece"
exists**; the exponential is conserved — only parked in (#pieces) × (multiplicity) ×
(conductor).

### 3.3 Torus/Q4 sector `[THM trivial + COMPUTED]`

`#{(J,J') ∈ ((ℤ/d)³)² : Σj ≡ Σj'} = d⁵` exactly (enumerated d ≤ 12): the Q4-resonant
sector is exactly a `1/d` fraction — polynomial thinning; within a sector the measured
incoherence (`AGG/strict = O(1)`, §8.2) already shows the cancellation is REAL but lives
in the per-sector Weil error, which no further symmetry grades.

### 3.4 Answer to the task's question

Effective dimension after equivariant projection: **`4^k/poly` — genuinely, provably, not
smaller on the relevant piece.** The Q4-resonant sector is NOT exponentially thin: the
wild sector is the BULK (`1 − Θ(k^{−1/2})` of everything), it spreads flat across every
isotypic slice (Lemma E), the Schur relocation conserves it (Lemma S), and the torus cuts
`1/d` (E4). The thin set is the tame/balanced MAIN term — the side the campaign already
owns.

---

## §4. Chaining fold × equivariance along the tower

Per level: Swan factor 1 (B3) × family factor 2 (even-index selection). Over `log₂ n`
levels: `1^{log n} × n = n`, then × `2k` (rotation) × `d` (sector). Total reduction of the
error budget: `4^k → 4^k/(2k·d·n)` — at the needed `k ~ w log p` this is
`N²/poly`, still exponential in k. The chained object after ALL reductions is exactly the
per-sector aggregate error `‖W_σ‖²_error` at `#constituents ≈ conductor` — i.e. the
identical wall of `monodromy_layer2 §3.4/§8.3`, reached from the fold side. **The exact
re-encoding step: B2 makes the tower composition the identity on `H^1_c`, so all leverage
must come from isotypic thinning, and §3 proves the thinning is polynomial.** What remains
is √-cancellation of `tr(Frob)` WITHIN one sector — Missing Lemma X (KMS κ=3 face,
`lemma_x_strategy_audit` C.3). C1 status unchanged.

---

## §5. Numerics (predictions registered in docstrings before first run)

`experiments/newmath_fold_equivariant_orbits.py` `[COMPUTED, exact]`:
- E0 totals + Burnside-vs-enumeration (k ≤ 6): PASS exact.
- E1 (Lemma E): deviations ≤ 2^k for all k ≤ 12; max/min − 1: 0.046 (k=6) → 5.0e−4 (k=12). PASS.
- E2 (Lemma S): exact integer identity for ALL k ≤ 300. PASS.
- E3: largest Schur piece ≥ 4^k/(8k²) everywhere (actual ≈ 0.4·4^k/√k). PASS.
- E4: resonant count = d⁵ exactly (d = 3, 5, 8, 12). PASS.

`experiments/newmath_fold_swan_conservation.py` `[MEASURED]`, grid p ∈ {29..241}, d = 4, 6:
- S0 banked-identity calibrations (A0(1); trace identity; r=2 analog over `F_{p²}` with
  `ρ∘N`, `Σ|T⁽²⁾|² = q(q−1) − q`): PASS to ≤ 1e−13.
- S1 fold-L² bookkeeping `Σ|U|² = Σ|T|² + X − |T(0)|²`: PASS to machine precision (the
  trace-level face of B2).
- **S2 registered prediction FALSIFIED in its lower bound — and the failure is a small
  discovery.** `X_j = Σ_t T_j(t)conj(T_j(−t))` is not a generic 4-eigenvalue weight-3
  object; the t-sum forces the torus `a² + b² = 0`, giving the EXACT evaluation
  > `X_j = −p·(ρ^{−j}(i) + ρ^{−j}(−i))` (p ≡ 1 mod 4, i² = −1); `X_j = 0` (p ≡ 3 mod 4).
  Weight ≤ 2 — the k=1 fold cross-term is exact torus combinatorics BELOW Deligne scale
  (mechanism of A0(1)/(2); consistent with the corpus's "k ≤ w is exact, no cohomology").
  Verified to 1e−10 over all 28 grid cells, including the exact zeros (p ≡ 5 mod 8, d=4,
  j odd) and the `|X| = 2p` cells (p ≡ 1 mod 16). The structural claim (no p² term = no
  fold conspiracy at k=1) PASSES, now exactly. `[THM, one-line orthogonality + MEASURED]`
- S3 (k=2 fold patterns, r=1): at p ≥ 97 the 6 multiset-matched σ-patterns sit at
  exponent [2.98, 3.14]; all 10 mismatched at ≤ 2.66 (separation ≥ +0.33; sub-threshold
  p = 61 domains reach 2.77, recorded not scored). PASS.
- S4 (r=2 Frobenius amplification, cancellation-proof): max mismatched-pattern
  `exp_2 = 2.58` (p = 29, 41, 53) — **no hidden weight-6 conspiracy of the fold pieces
  `{F_j, [−1]^*F_j}`**: the smallest joint case of `V_two_pushforward`'s open
  `2^κ`-distinctness, confirmed at eigenvalue level. Evidence, not proof; the full joint
  statement at critical density is untouched. PASS.

---

## §6. Ledger

| # | claim | tag |
|---|---|---|
| 1 | fold-slope law: `[2]_*` halves breaks, doubles rank, conserves Swan; `[2]^*` doubles both breaks and Swan | `[THM — standard, instantiated; proof §2.1]` |
| 2 | `H^i_c(𝔾_m, [2]_*𝓖) ≅ H^i_c(𝔾_m, 𝓖)`: dim H^1_c is a fold invariant | `[THM]` |
| 3 | Swan-per-fold law EXISTS and equals conservation (factor 1); no H^1 analog of T1's log-p/level; BREAKS-AT: two-budget absence | `[THM + DERIV]` |
| 4 | the ½ in `Sw_∞(F^{⊗2k}) = ½(4^k−C(2k,k))` = one fold; slope-1/2 = folded `L_ψ`; C = 4 fold-stable | `[DERIV]` |
| 5 | Lemma E: wild sector equidistributes over `C_{2k}`-isotypics to within `2^k`; equivariant gain = group order only | `[THM + COMPUTED, k ≤ 12]` |
| 6 | Lemma S: `Σ b_m(k−m) = ½(4^k − C(2k,k))` — Schur relocates, conserves; largest piece `Θ(4^k/√k)` | `[THM + COMPUTED exact, k ≤ 300]` |
| 7 | Q4-resonant sector = exactly `1/d` of pairs (d⁵ of d⁶); NOT exponentially thin | `[THM trivial + COMPUTED]` |
| 8 | chained total gain = `2k·d·n` = polynomial; residual = per-sector `‖W_σ‖²_error` = Missing Lemma X; C1 unchanged | `[DERIV]` |
| 9 | NEW exact identity: `X_j = −p(ρ^{−j}(i)+ρ^{−j}(−i))` (0 if p ≡ 3 mod 4) — k=1 fold cross-term is weight ≤ 2, exact; found via a falsified registered prediction | `[THM + MEASURED 1e−10]` |
| 10 | k=2 fold patterns: mismatched ≤ p^{2.58} under r=2 amplification — fold pieces non-conspiring (baby joint case; evidence not proof) | `[MEASURED]` |
| 11 | net: REDUCES-to-known-wall at the per-sector Weil error; no commit | `[VERDICT]` |
