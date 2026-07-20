# Discussion log: the √p wall, lenses, FRI/STARK meaning, smoothness attempts (2026-07-20)

*Running record of the post-report Q&A. Companion to `layer2_agent_report_2026-07-20.md` and
`layer2_brainstorm_2026-07-20.md`. Tags as usual; ~50% historical retraction rate means
[DERIV] is [DERIV].*

## 1. Is √p a citable, literature-established barrier for our shifted/mixed sums?

**Yes, with two precisions.** (a) It is a *technique* barrier, not a truth barrier: no known
method gives nontrivial bounds for shifted/mixed sums over multiplicative subgroups at
`|H| ≍ √p` (Bourgain's Problem-5 circle: `Σ_{x∈H}χ(x+a)` open at `|H| ≤ √p`; Karatsuba-type
methods start at `p^{1/2+ε}`; BGK sum-product reaches `p^δ` for *unshifted additive* sums only).
Citable as: "the shifted/mixed subgroup regime at `|H| ≍ √p`, open since the sum-product era."
(b) Our core is a **6th moment**, not the pointwise P5 sum — it *shares* the wall (all three
renormalizations are exactly neutral there, see §4) but is not proven equivalent
(`core_object.md` §B(iii): "shares the wall; not proven to BE it"). Claim the wall for the
*pointwise* ingredient (missing input II); claim only "same-wall analogy" for `R_3` itself.

**"We probed it O(1) and it worked" — correct, and that is the right reading.** Three
measurements: non-paired class constants `C ≤ 3` flat across `p = 257..4093`; excess
`= O(1)·N_3 ≍ p` (not `p^{3/2}`); this session's census at the exactly-critical Fermat prime
(`p=65537, n=256=√p`): `max_ν|W(η,ν)|/n ≤ 0.25`, zero bad frequencies at `θ=0.35` on every
tested row. The statement is measured-TRUE with room; the wall is proof technology only. This
is also why direction A (bad-frequency census) is coherent: it re-expresses the ask so that the
provable moments (ℓ⁴) certify the measured pointwise behavior up to O(1) exceptions.

## 2. ℓ² vs ℓ∞ — what each is, what we have

The whole program sits on one distribution function: `|P(t,u)|` (equivalently `|W|`, `N(u,v)`).

| norm | object | status |
|---|---|---|
| ℓ² | `R_1`-level; `Σ|P|² = s·p²` | trivial/exact |
| ℓ⁴ | `R_2 = 2s²−s`; `Σ_ν|W(η,ν)|⁴ = p·T₂^η ≤ p·E(μ_n)` | **[Lean]** / **[THM]** (MRSS) — the last *proved* rung |
| ℓ⁶ | `R_3 ≤ Cs³` | **THE target** |
| ℓ∞ | `max|P| ≤ θs`, `max N(u,v) = O(1)` | the P5-shaped wall; would imply everything |

ℓ²-machinery (Cauchy–Schwarz, MacWilliams, frame potential, every large sieve) provably
reproduces the triangle bound exactly (report §3b — the "assembler thesis" re-proved from the
sieve side). ℓ∞ is unprovable by any known route (§4). The target ℓ⁶ sits strictly between;
the census trick (brainstorm A) is the interpolation: Chebyshev on the proved ℓ⁴ bounds the
ℓ∞-*exceptional set* by O(1) per frequency row, which is all the `E[R_k]` expansion needs at
`κ ≳ log p`. Moral: stop trying to climb to ℓ∞; mine the ℓ⁴→(ℓ∞ minus exceptions) interpolation.

## 3. Meaning for FRI and STARK design — what capacity is safe

(Per corpus P17: **(V)/Layer 2 gates the worst-case LIST challenge, not deployed FRI soundness**
— the protocol face FRI consumes is the strictly weaker MCA face. Do not quote Layer 2 as a
deployed-soundness gate.)

- **Provable today (smooth domains): the Johnson radius** `δ ≤ 1−√ρ` (BCIKS 2020 proximity
  gaps + correlated agreement). Deployed FRI security proofs live here.
- **Slightly beyond Johnson**: deterministic MCA at `O(1/n)` past Johnson with `ε_mca =
  O_{r,h}(K⁶/q)` (ePrint 2026/1432); FRI above Johnson via threshold halving at ~2× queries
  (2026/858).
- **Capacity boundary: provably UNSAFE.** Worst-case proximity gaps FAIL at
  `δ = 1−ρ−Θ(1/log n)` on smooth domains (KKH 2026/782), and the up-to-capacity conjectures
  are disproved (2025/2046). Any STARK parameterization whose query count assumes
  capacity-style list behavior (ethSTARK-type "toy problem" conjectures) rests, at the
  boundary, on a refuted assumption.
- **Interior band** (constant gap below capacity): open both ways, measured true
  (`Λ_max ≤ poly·A` in exact small-scale enumeration, `objects.md`). Closing Layer 2 would
  prove the interior LIST bound on smooth domains — upgrading "conjectured + measured" to
  "theorem" for worst-case lists, i.e. de-risking interior-band parameter choices; it would
  NOT rescue the `1/log n` boundary strip (provably bad) and is not needed for Johnson-regime
  deployments.

Design summary: pay Johnson (≈2× queries vs capacity assumptions) for proofs; interior-band
aggressiveness is currently a measured-true conjecture whose theorem-form is exactly this
program; never parameterize into the boundary strip.

## 4. The 2-smoothness attempt: both towers are exactly neutral [DERIV, elementary]

Attempted this session, outcome negative-but-structural. Two exact self-maps from 2-smoothness:

- **Down-tower (halving):** `μ_n = μ_{n/2} ∪ ζμ_{n/2}` splits
  `W_n(η,ν) = W_{n/2}(η,ν) + W_{n/2}(ηζ², νζ)` — two same-shaped sums over the half group.
  Iterating to the bottom is a trivial identity; all content is the phase interference between
  the two children per rung (= the [2]-descent / δ_N ask, again).
- **Up-tower (squaring substitution):** `W_n(η,ν) = ½ Σ_{y∈μ_{2n}} e_p(ηy⁴ + νy²)`, and after
  `j` steps `W_n = 2^{−j} Σ_{y∈μ_{2^j n}} e_p(η y^{2^{j+1}} + ν y^{2^j})`. The group grows to
  `2^j n > p^{1/2+ε}` where completion becomes nontrivial — but the completed/Weil budget is
  `deg·√p = 2^{j+1}√p`, and the prefactor is `2^{−j}`: net `2√p ≈ 2n` at `n ≍ √p`. **Exactly
  trivial at every rung `j`.** (The complete sum over `𝔽_p^×` of the sparse phase collapses
  back to `2^j` character-twisted `W`-sums of `2√p` each — the sparsity IS the subgroup;
  no free lunch.)

**Interpretation (worth keeping):** 2-smoothness makes the problem exactly self-similar — a
renormalization fixed point at `s = √p` (this is the same statement as the `s↔d` Fourier
self-duality, brainstorm E, seen multiplicatively instead of dually). So 2-smoothness cannot be
exploited by any argument that commutes with squaring/halving; it CAN be exploited only by a
"relevant operator" that breaks the self-similarity. Currently known symmetry-breakers: the
census (counts exceptions, not norms — brainstorm A); the anchored ladder (uses the *boundary
condition* B2_weak at `s ≥ p^{3/4}`, breaking scale-invariance at the top — brainstorm C);
per-prime computation (breaks it by fixing `p`). Filter future ideas through this: if an
approach is squaring-equivariant, it is neutral before it starts.

## 5. Sparse/special primes

Two readings, both relevant:

- **Sparse density regime** `s ≪ √p`: proved (MM `R_3 ≤ s^{4−1/9}`), not at issue.
- **Concrete prize fields** (low-Hamming `p`), ranked by our current tooling:
  - **BabyBear** `p = 15·2^27+1`: 2-part `2^27 ≈ p^{0.87} > p^{3/4}` — the B2_weak anchor
    exists; direction C's downward ladder applies; clean under the tier-2 per-field criterion.
    Friendliest field.
  - **Goldilocks** `p = 2^64−2^32+1`: 2-part `2^32 = √p` **exactly** — the top of its 2-tower
    IS the critical object; no dense anchor above; also fails the tier-2 FKM criterion
    (`8 ∈ μ_n`). Structurally the hardest field for this program.
  - **M31 (circle STARKs)** `p = 2^31−1`: 2-part of `p−1` is 2 — no smooth multiplicative
    domain at all; the FFT domain is the order-`2^31` subgroup of the **norm-1 torus**
    (`|T| = p+1`). Our entire μ_s theory needs the torus analogue (see §6).
  - Per-prime FFT certificates (brainstorm B) are cheapest exactly on these low-Hamming primes.

## 6. Other geometries: does moving the domain move the wall?

- **Torus / circle domain** (M31): the analogous object is a subgroup of the norm-one torus
  `T ⊂ 𝔽_{p²}^×`, `|T| = p+1`. The self-duality argument is group-agnostic: support `≈ √p` in
  a `p`-point ambient is the Fourier fixed point regardless of which 1-dim torus hosts it —
  expect the same wall, with thinner literature (torus Gauss sums = twisted Kloosterman).
  Circle-STARK soundness questions will hit a circle-Layer-2 of identical shape; nobody has
  written it down [NOT FOUND, untested claim — worth a sweep if circle STARKs matter to the
  prize scope].
- **Elliptic domains** (ECFFT): subgroup sums on `E(𝔽_p)` also go nontrivial only at
  `|H| ≥ p^{1/2+ε}` (Kohel–Shparlinski lineage) — same threshold, same reason. The wall is
  about half-dimensional support, not about `𝔾_m`.
- **Curve/geometry proof methods on the current domain**: Stepanov-on-curves is already the
  `s^{11/3}` (CZ) and `6s³+O(s^{18/5})` records, and provably caps (fixed exponent vs Gaussian
  tail). Monodromy IS the Weil-geometry lens, consumed by Layer 1.
- **Genuinely promising geometric move: the function-field model.** Replace `𝔽_p` by
  `𝔽_q(T)`-world where Katz-style monodromy computations are complete and "critical density"
  analogues of Mellin/coset equidistribution are often *theorems* (Keating–Rudnick school).
  Proving the exact `R_3` analogue there would (a) certify the truth mechanism, (b) expose
  which geometric input is missing in the number-field case. Registered as a brainstorm
  addendum (call it direction I). Not previously in routes-tried.

## 7. Session artifacts

- `notes/layer2_agent_report_2026-07-20.md` — Theorem 1 (FP-face correction), Proposition B
  (degenerate stratum closed), missing inputs (I)/(II), lead verdicts.
- `notes/layer2_brainstorm_2026-07-20.md` — directions A–H + priority queue.
- `experiments/layer2_report_census.py` — census + V1–V3 verifications (`--report`).
- This log.

## 8. Round-1 subagent verdicts (consolidated)

- **A (census): REFUTED as stated, replaced by a correct lever.** Frequency structure confirmed
  exact (no hidden independent frequencies; chain reproduces brute force err=0). But "O(1) bad
  factors per term" is FALSE (one bad ξ poisons up to 2k factors), and "O(1) bad ν per row" needs
  the conjectural E⁺(μ_n)=O(n²) (MRSS gives only p^{9/40}/θ⁴). Correct lever: ≥2(κ−k) unpicked
  atoms force UNSHIFTED Gauss factors Ĝ(η), bounded by BGK unconditionally (|H|≥√p) — giving
  E[R_k|Sol]=(1+o(1))·free for κ−k > 1/δ'(1/2), tight (ratio 1.0000 measured). The mixed-sum wall
  never enters; but the input is BGK, the parameter is κ−k, and the κ=3 prize face is UNTOUCHED.
  Needs: effective BGK δ'(1/2). `notes/censusA_conditioned_Rk_attempt.md`.
- **B (u-line): near-Sidon.** E⁺(B_c)=Θ(n²) measured; E⁺=Σ_δT(δ)², T = conic-grid count — same
  shape as the κ=3 prize face; Weil caps trivial; Thm 4 ray identity makes the c-average exact.
- **C (ladder): two-speed.** Uniform 1/8-rung reaches only s^{7/2}; rungs split 1/64 dense /
  1/8 critical; critical rung is signed-cancellation, not per-twist smallness. Field candidates
  3·2^30+1, 3·2^36+1, 9·2^33+1; Goldilocks anchor-less.
- Round 2 in flight: B on OSV 2211.07739 (may BE missing input II), C on Shkredov-annulus → R_3.

## 9. Endgame consolidation (rounds 2–4 + coordinator contributions)

**Coordinator's own findings this session** (beyond the report/brainstorm): the exact Parseval
chain `Σ_adm F̃ = d⁵Σ_{m,t}|P_m|⁶` and Gram-kernel identities (report §3a); the twisted-dilation
invariance `(η,ν)→(ηh²,νh)` and orbit invariant `u=ν²/η` reducing the mixed sector to
`Σ_r e_p(u·r(r+1))` (→ direction B); the bad-frequency census idea (REFUTED by agent A as
stated; replaced by the forced-Gauss/BGK lever — retraction recorded); the "signed rung =
half-period lag autocorrelation of the F-array" reformulation (→ `signed_rung_lag_correlation.md`,
exact, verified); the torsion reformulation `R₃ = #(V ∩ tors_n)` + candidate Thm L
(→ `prize_face_torsion_attempt.md`, banked via sweep #23).

**Final state after rounds 2–4:** OSV verified coefficient-uniform ⟹ missing input (II) CLOSED
(θ=p^{−1/54}); tower conditioned-R_k closed at w=2 everywhere (BGK), w=4 on [p^{3/7},√p];
tower RETRACTION: high-w bulk is a degree gap OSV cannot cross; annulus anchor UNCONDITIONAL
(R₃=(1+o(1))N₃ on (p^{2/3+ε},p^{3/4})); η≥1/4 doubly infeasible (ceilings 1/16, 1/8; truth
η≈0.20); κ=3 face not symmetry-protected (no Δ-flipping involution); tilt circular at R₃
(needs R₄); Thm L: char-0 excess = 0 for n > N₀ absolute [bankable, Aliev–Smyth]; residual =
mod-p two-form GCD, [NOT FOUND], with Silverman's char-p large-GCD as negative transfer
evidence. Field design: provable-domain candidates 3·2^30+1, 3·2^36+1, 9·2^33+1; Goldilocks
anchor-less. Sweeps #20–23 committed. The single open core, five projections: pointwise (dead),
ℓ² (≡triangle), signed (⅛-rung / (P,Q) joint phase), lag (6-point lag-Parseval), GCD (mod-p
two-form). All equivalent faces of 6th-order joint Gaussianity at the Fourier fixed point.
