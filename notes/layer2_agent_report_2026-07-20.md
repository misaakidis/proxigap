# Layer-2 frontier report: degenerate stratum closed, frame-potential face corrected, missing input sharpened

*2026-07-20, specialist session on `handoff_2026-07-20_layer2_frontier.md`. Deliverables: (1) a
**theorem** correcting the frame-potential face (the unrestricted form is FALSE at critical
density); (2) a **proposition** closing sub-target (a) — the summed degenerate/resonant-class
bound, reducing Layer 2 to the generic stratum with explicit constants; (3) the missing input in
its sharpest three forms, with a proof that ℓ²/large-sieve machinery reproduces the triangle
bound exactly, and two small new lemmas sharpening lead (2). Numerics in
`experiments/layer2_report_census.py` (verifications V1–V3 registered in-file; run with
`--report`; tables reproduced below). Corpus tags
respected: everything labeled [THM] here is proved in-note or cited to a banked/published source;
[DERIV] and [MEASURED] mean what they always mean. Nothing below claims the core is closed.*

Conventions. `T_j(t) = Σ_{a∈𝔽_p^×} ρ^j(a) ψ(a + t a²)`, `ρ` of order `d = (p−1)/s`, `s = 2^v`,
`T_J(t) = Π_{i≤κ} T_{j_i}(t)`. The **t-line correlation** is `F̃(J;J') = Σ_{t≠0} T_J(t)·conj(T_{J'}(t))`,
so `F_κ^dense = ((p−1)/p²)·F̃` (`layer1_all_k_680.md`). **Admissible**: `Σj ≡ Σj' (mod d)`.
**Multiset-paired**: `J' = permutation of J` (the `moment_assembly_w2.py` classifier; carries `D_κ`).
**Even-paired**: every value-multiplicity across the `2κ` absorbed slots even AND admissible
(the `M1_goursat_2kappa.md` §9.4 classifier; the exact scope boundary of banked Layer 1).
NP-classes (the Layer-2 target set) = admissible, not multiset-paired. Note NP ⊋ (Layer-1 scope):
the difference is stratum R below.

---

## 1. [THM] The unrestricted frame-potential face is FALSE at critical density

The handoff (face 3) and `core_object.md` ("open core, sharpest form") state Layer 2 as
"`Σ_{J,J'} |⟨C3_J,C3_{J'}⟩|² ≤ (1+o(1))·(diagonal)`". With `J,J'` ranging over all of `(ℤ/d)³`
this is **provably false** for `d ≫ p^{1/3}`, in particular at critical density `d ≍ √p`.

**Theorem 1.** Let `k(t,t') = Σ_{j mod d} T_j(t)·conj(T_j(t'))` (Gram kernel of the twist family).
Then, exactly,

    FP := Σ_{J,J' ∈ (ℤ/d)³} |F̃(J;J')|²  =  Σ_{t,t'≠0} |k(t,t')|^6            (Parseval in J)

and `FP ≥ (1−O(1/p))·d^6 p^7`, while every "diagonal" (multiset-paired, even-paired, or
`Σ_J ||C3_J||^4`) is `≤ C_0·d^3 p^8` with `C_0` absolute. Hence

    FP / diagonal  ≥  c·d³/p  → ∞   whenever d³/p → ∞.

Since `|⟨C3_J,C3_{J'}⟩| = const(p)·|F̃(J;J')|` (Mellin Parseval, the constant cancels in the
ratio), the same holds in the `C3_J` normalization.

*Proof.* (i) Parseval: expand `Σ_{J,J'}|Σ_t T_J conj T_{J'}|²` and use
`Σ_{J∈(ℤ/d)³} T_J(t) conj T_J(t') = k(t,t')³`; verified to `2.5e−16` at `p=97, 257`.
(ii) The diagonal slice: `k(t,t) = Σ_j |T_j(t)|² ≥ 0` and, exactly,
`Σ_{t≠0} |T_j(t)|² = p(p−1) − p·ρ^j(−1) − p` for `j ≠ 0` (insert
`Σ_t ψ(t(a²−b²)) = p·1_{a=±b} − 1` and `Σ_a ψ(2a) = −1`), so
`Σ_t k(t,t) = d p²(1 − 3/p + O(1/p²))` (measured ratio to `dp²`: `0.9699` at `p=97`, `0.9886`
at `p=257`, matching `1−3/p`). By the power mean over the `p−1` values of `t`,
`Σ_t k(t,t)^6 ≥ (Σ_t k(t,t))^6/(p−1)^5 ≥ (1−O(1/p))·d^6 p^7`, and `FP` dominates its `t=t'`
slice because every term is nonnegative. (iii) Any diagonal: `|T_j(t)| ≤ 2√p + 1` pointwise
(Weil, rank ≤ 2 weight ≤ 1, all `j`, incl. the rank-1 `j=0`), so `||v_J||² = Σ_t |T_J(t)|² ≤ 65 p^4`
(p ≥ 29), `|F̃| ≤ 65p^4` for every class; multiset-paired pairs number `≤ 6d³`, even-paired pairs
`≤ 6d³ + 9d²` (Lemma B1 below), so each diagonal is `≤ 30000·d³p^8`. ∎

Measured: `FP/Σ_paired|F̃|² = 6.59` (p=97, d=12), `5.56` (p=257, d=16) `≈ 0.36·d³/p`; along
prize primes (`p=65537, d=256`: `0.36·d³/p ≈ 92`) the ratio diverges.

**What survives.** The *admissible-restricted* second moment is the correct face:
`FP_adm = (1/d)Σ_{m mod d} Σ_{t,t'} |k_m(t,t')|^6` with
`k_m(t,t') = d Σ_{c∈c_m μ_s} Σ_{b≠0} ψ(b(c−1) + b²(tc²−t'))` (coset Gram kernels; the `m=0`,
`c=1` term is the only `p`-size term — all other `(m,c)` give complete quadratic Gauss sums of
modulus `≤ √p`). Measured `FP_adm/Σ_paired = 1.267 (p=97) → 1.176 (p=257)`, non-paired share
`0.21 → 0.15`, decreasing [MEASURED]. So the admissible FP face is plausibly true — but only at
**constant level**, and my slice lower bound shows it can never beat the paired term by more
than a constant: it is exactly borderline at `d ≍ √p`. Handoff face 3 should be re-stated with
the admissible restriction, or dropped in favor of the first-moment form.

---

## 2. [THM modulo banked inputs] Sub-target (a): the summed degenerate/resonant bound

Stratify the NP-classes at `κ=3` (six slots `(j_1,j_2,j_3;j'_1,j'_2,j'_3)`):

- **R (resonant)** = NP ∩ even-paired (all multiplicities even; outside Layer-1 scope);
- **C (coincidence)** = NP ∖ R with some repeated value among the six slots or some slot `= 0`;
- **G (generic)** = NP with all six values distinct and nonzero.

**Lemma B1 (classification of R; proved + verified).** For `κ=3`, `R` is empty when `d` is odd;
for `d` even, every class in `R` is, up to reordering within `J` and within `J'`,

    J = (a, a, b),   J' = (a + d/2, a + d/2, b),      a, b ∈ ℤ/d,

and `#R ≤ 9d²`. *Proof.* All-even multiplicities on six slots force the combined multiset
`{x,x,y,y,z,z}` (values not nec. distinct). Splits into `|J| = |J'| = 3` with
`multiset(J) ≠ multiset(J')` leave exactly the shape `J=(x,x,y), J'=(y,z,z)` (incl. the
degeneration `y=x`); admissibility gives `2x ≡ 2z`, `z ≠ x`, so `z = x + d/2`, which requires
`d` even. Orderings: `≤ 3·3` per `(a,b)`. ∎ (Verified exhaustively at `p=97` and `p=257`:
`1152 ≤ 9·144`, `2112 ≤ 9·256`, **zero** shape violations.) These are precisely the
matched-coset resonances of `prove_B2_assemble.md` §3.1, and the sheaf-side reason they carry
main terms is `det 𝓕_{a} ⊗ (det 𝓕_{a+d/2})^∨ = L_{ρ^{−d}} = 𝟙` geometrically
(`det 𝓕_j = c_j·L_{ρ^{2j}} ⊗ L_{ψ(−1/4t)}`, the wild factor `j`-independent,
`a0_monodromy_family.md`) — the `2j`-fold ambiguity, not any `𝓕_j ≅ 𝓕_{j+d/2}` twist
(refuted, `A0_is_katz_tiep_family.md`).

**Proposition B (summed degenerate/resonant bound, κ=3).** For every `p` and every `d ≥ p^{1/4}`,

    Σ_{(J;J') ∈ R ∪ C}  |F̃(J;J')|   ≤   C_deg · d^4 p^{7/2},

with `C_deg ≤ 585 + 975·15 + [C₀-peeling constant] < 1.6·10^4` explicit, where:

1. **Stratum R by trivial bound × counting — no cancellation input at all.**
   `|F̃| ≤ (p−1)(2√p+1)^6 ≤ 65 p^4` pointwise (Weil per factor), `#R ≤ 9d²`, so
   `Σ_R |F̃| ≤ 585·d² p^4 = 585·d^4 p^{7/2} · (√p/d²) ≤ 585·d^4 p^{7/2}` for `d ≥ p^{1/4}`.
   (This is where "NP concentrates = the additive O(1)": in moment units the R-total is
   `≤ 585·p³/d^4 · (p−1)/... ≍ p` at `d ≍ √p` — exactly the measured `N_3`-scale excess of
   `layer2_premise_audit.md`. The concentration statement is thus *proved as an upper bound*:
   R cannot contribute more than `O(p)` to `R_3 − D_3` at critical density.)
2. **Stratum C ∖ {0-slots} by banked Layer 1 × counting.** A repeated value is one linear
   condition on the 5 free coordinates of an admissible pair: `#C ≤ 15·d^4` (patterns
   `C(6,2) = 15`). These classes are not even-paired, hence inside banked Layer-1 scope
   [`layer1_explicit_C0.md`: `|F_3^dense| ≤ 4³p^{5/2}`, d-uniform, repeated indices included]:
   `|F̃| ≤ (p²/(p−1))·64·p^{5/2} ≤ 65·p^{7/2}`, so `Σ ≤ 975·d^4 p^{7/2}`.
3. **0-slot classes by banked peeling.** `T_0(t) = η(t) g_η ψ(−1/4t) − 1` exactly; the corpus
   peels these by the rank-1 closed form (`layer1_all_k_680.md:63`) [banked]; their count is
   `≤ 6d^4`, and the peeled bound is again `≤ C·p^{7/2}` per class. *This is the only part of
   Proposition B whose constant depends on a banked write-up rather than an argument
   reproduced here.*

For `d ≤ p^{1/4}`: the **whole** Layer-2 target is already banked (`B2_weak`), so no case is
lost. ∎

**Corollary.** Layer 2 at `κ=3` is equivalent to the **generic-stratum** bound

    |Σ_{(J;J') ∈ G} F̃(J;J')|  ≤  C·d^4 p^{7/2},

i.e. all six twist-classes distinct and nonzero, `𝓖_J`, `𝓖_{J'}` irreducible with joint
`SL₂^{×6}` monodromy (GKR + banked distinctness), every per-class bound already square-root.
The degenerate/resonant sub-target (a) of the handoff is **closed** in summed form.

**General κ [DERIV].** The same stratification gives: coincidence strata
`≤ C(κ)·d^{2κ−2}·C^κ p^{κ+1/2}` (t-line), within the `d^{2κ−3/2} p^{κ+1/2}` budget for
`d ≥ p^{1/4}`; the R-stratum classification generalizes (all-even splits with at least one
non-crossing pair; count `O_κ(d^{κ−1})`, trivial bound `4^κ p^{κ+1}` per class, inside budget
for `d ≥ p^{1/4}` once `κ ≥ 3`). Not written out slot-by-slot here; the κ=3 case above is
complete.

---

## 3. Why the generic stratum is irreducible, and what exactly is missing

**3a. [THM] The admissible total is a positive count — no phase-cancellation formulation exists.**
Exactly (orthogonality of `ℤ/d`-characters, both verified in-session):

    Σ_{admissible (J;J')} F̃(J;J')  =  Σ_t Σ_{σ mod d} |B_σ(t)|²  =  d^5 · Σ_{m mod d} Σ_t |P_m(t)|^6,

where `B_σ = Σ_{Σj=σ} T_J`, `P_m(t) = Σ_{a: ρ(a)=ω^{−m}} ψ(a+ta²)` (coset Weyl sums), and all
cosets carry identical `R_3` (dilation `a ↦ c_m a` is a bijection of solutions). So
`Σ_G F̃ = (positive 6th moment) − (paired main terms) − (Prop. B strata)`: the MA4 "scattered
phases" of individual classes are constrained to sum to a small *positive* excess. Any proof
must be an upper bound on a positive count; equidistribution heuristics enter only through the
size of the fluctuation of `Σ_t |P_m|^6` about `6s³`.

**3b. [THM, computation] ℓ²/large-sieve machinery reproduces the triangle bound exactly — lead (1)
cannot work as packaged.** For fixed `J`, Cauchy–Schwarz over the `d²` admissible `J'` gives
`|Σ_{J'} F̃| ≤ d·(Σ_{J'}|F̃|²)^{1/2}`; the measured (and random-phase) size
`Σ_{J'}|F̃|² ≍ d²·p^7` returns `|Σ_{J,J'}F̃| ≤ d^5 p^{7/2}` — the triangle, with zero gain.
This is structural: the classes behave like independent phases at second order (MA4), so
**no ℓ² inequality — Kowalski's Frobenius large sieve, duality, FKM second moments — can see the
`d`-saving**; the sieve constant `Δ ≥ #family = d³ ≥ p` swamps the `t`-line of size `p`.
Higher Gram-moment ladders (`tr E³`) require exactly the triple cross-correlations being sought.
The saving, if it exists, lives in the *signed first moment* of the positive decomposition 3a,
i.e. in the 6th-moment fluctuation itself. Conclusion for lead (1): a "large sieve for
conductor-scaling families" of the needed strength **cannot be an ℓ² statement**; the only
viable shapes are (i) effective Katz C&E along the coset (a Weyl-sum/rate statement, [NOT FOUND],
sweeps 15/16/19), or (ii) the pointwise input 3c below.

**3c. Lead (2) sharpened: the missing input is one pointwise sub-trivial subgroup bound.**
`conditioned_Rk_route.md` §3 [DERIV] reduced the tower-regime (`κ = Θ(n)`, `n = s ≍ √p`)
conditioned-energy lemma to: **beat the trivial bound by any fixed constant** for the mixed sum

    W(η,ν) = Σ_{r∈μ_n} e_p(η r² + ν r):     max_{(η,ν)≠(0,0)} |W(η,ν)| ≤ θ·n,  θ < 1 fixed,  n ≍ √p.

Three new observations (this session):

- **[THM] The pure sectors are done, with power saving.** For `ν = 0`:
  `W(η,0) = 2Σ_{c∈μ_{n/2}} e_p(ηc)`, and the orbit trick
  `|S|^4 · |H| ≤ Σ_{b∈ηH}|S(b)|^4 ≤ p·E(H) − |H|^4` with Heath-Brown–Konyagin
  `E(H) ≪ |H|^{5/2}` gives `|W(η,0)| ≪ p^{1/4} n^{3/8} ≍ n·p^{−1/16}` at `n ≍ √p`; same for
  `η = 0`. So `θ = O(p^{−1/16}) → 0` on both axes — only the **mixed** sector is open.
- **[THM, trivial but organizing] Twisted-dilation invariance.** For `h ∈ μ_n`:
  `W(ηh², νh) = W(η,ν)` (reparametrize `r → h^{−1}r`). The mixed parameter space fibers into
  `≍ p²/n` orbits of size `n`; the open statement is one bound per orbit. This is the
  transformation structure of the object (cf. §4), and it is why the sum is genuinely
  "critical": the symmetry group has exactly the size of the saving sought.
- **[THM, computation] Completion-in-`ν` provably stalls at `θ = 1`.** For any `k`:
  `Σ_ν |W(η,ν)|^{2k} ≤ p·T_k(μ_n)` (η-twisted unsigned energy), and even at the conjectural
  truth `T_k ≍ n^{2k}/p` the resulting max bound is `|W| ≤ n` exactly. The completion cost
  equals the equidistribution gain at every `k` — the pointwise statement cannot be recovered
  from `ν`-moments. (This is the precise sense in which the residual is "Bourgain-P5-shaped":
  pointwise, not moment.)

**Verdict on lead (2):** fully reduced (for the tower regime) to the boxed pointwise bound;
[NOT FOUND] in the literature (sweep 18 + this session: HBK/BGK/Shkredov techniques all use
multiplicative invariance of the *phase*, which here is broken pointwise and restored only as
the orbit symmetry above — a bilinear/Vinogradov-style attack on the orbit space
`{(ηh², νh)}` is the natural next attempt). At `κ=3` proper the route is circular (re-derives
3a), so lead (2) advances the tower/fold track, not the `R_3 ≤ Cs³` face directly.

**3d. The single missing input, final form.** Everything above compresses the open core to
either of:

  (I) **Coset C&E rate**: for the family `{𝓖_J}` on the admissible coset (size `d² ≍ p`),
      a Weyl-type bound `|Σ_{J∈coset} tr Λ(θ_J)| ≪ d^{2−δ}` for the low irreps `Λ` of
      `SL₂^{×3}` — Katz C&E Ch. 27 machinery *restricted from the full character group
      (size p−1) to an index-`s` coset* [NOT FOUND; the exact gap of sweeps 15/16].
  (II) **Pointwise sub-trivial mixed subgroup sum** (3c box) — suffices for the tower regime;
      [NOT FOUND].

Either would be a publishable theorem independent of this program. Both are strictly harder
than anything banked; neither is implied by the measured data.

---

## 4. Composition/transformation inventory (response to the direction question)

Transformations now known to act on the object system, with what each preserves:

| map | action | status / what it buys |
|---|---|---|
| fold `a ↦ a²` | `ρ → ρ/2`, arity `2^κ` | [THM] the unifying operation; loss-free diagonally; joint half = Layer 2 itself |
| mirror `[−1]^*` / duality | `𝓕_j ↦ 𝓕_{−j} ⊗ L` | [THM] `[−1]`-distinctness; halves classes via `(J,J') ↦ (−J,−J')` |
| Mellin / cyclic convolution | `T_j ↦ M_j = g·g`; tensor ↦ `C3_J` | [THM] kernel layer closed; assembly = the open core |
| Hasse–Davenport duplication | collapses `j=0` kernels to rank 1 | [THM] powers `first_class_theorem`; rank-2 sectors resist |
| coset dilation `a ↦ c_m a` | permutes cosets | [THM] all cosets carry identical `R_κ` (used in 3a) |
| twisted dilation `(η,ν) ↦ (ηh², νh)` | orbits of the mixed `W` | [THM, new] organizes lead (2); the open bound is per-orbit |
| Cayley/Möbius `c ↦ (c−1)/(c+1)` | diagonal Gram kernel phase `ψ(−(c−1)/(4t(c+1)))` on `μ_s` | [DERIV, new] `k(t,t)` and `k(t,t')` are rational-phase subgroup sums; connects to shifted-subgroup / Bourgain–Glibichuk–Konyagin objects |

What is *missing* is a transformation that changes density `ρ = s/√p` without the `2^κ` arity
cost — every known composition (fold, dilation, mirror, Mellin) either preserves `ρ` or pays in
arity exactly what it gains in density. The Cayley-line objects (last row) are the one family
not yet swept against the literature: `k(t,t') = d[g_η·Σ_{c∈μ_s} η(tc²−t')·ψ(−(c−1)²/(4(tc²−t'))) − s + O(1)]`
is a **rational-function-with-character subgroup sum at `|H| ≍ √p`** — pointwise square-root
cancellation in `c`, uniform in `(t,t')`, would make the admissible frame potential provably
near-diagonal at constant level (`|k| ≪ d√(ps)` ⟹ `FP_adm off-slice ≤ p²·(d√(ps))^6 = d^6 s³ p^5 ≪ d^6 p^7`).
Suggested next lit sweep: Bourgain "Mordell-type" / Ostafe–Shparlinski rational exponential sums
over subgroups, at `|H| ≍ p^{1/2}` — weaker thresholds (`|H| ≥ p^{1/4+ε}`) exist there and the
needed uniformity is only in two parameters.

## 5. Measured tables (session, `resonance_census.py`)

| p (s,d) | max non-paired `|F̃|/p^{7/2}` | `|Σ_NP F̃|/(d^4p^{7/2})` | triangle`/(d^5p^{7/2})` | `FP/Σ_paired` | `FP_adm/Σ_paired` |
|---|---|---|---|---|---|
| 97 (8,12) | 2.34 | 0.823 | 0.818 | 6.59 | 1.267 |
| 257 (16,16) | 2.30 | 0.608 | 0.851 | 5.56 | 1.176 |

Generic-stratum triangle: `0.065 (p=97) → 0.156 (p=257)` of `d^5p^{7/2}` (growing toward the
constant; the `d`-saving must beat it). Coincidence-stratum triangle: `5.0 → 6.7` of
`d^4p^{7/2}` (constant, as Proposition B predicts). Resonant stratum R: all classes ≤ `0.26·p^4`
at `p=97` (consistent with `μ ≥ 1` main terms masked by `O(p^{7/2})` errors at small `p`).

## 6. Status ledger

| item | tag |
|---|---|
| Parseval `FP = Σ|k|^6`; trace formula `Σ_t k(t,t) = dp²(1−3/p+O(p^{−2}))` | **[THM, verified 2e−16]** |
| Theorem 1: unrestricted FP face false for `d³/p → ∞` | **[THM]** — handoff face 3 needs the admissible restriction |
| admissible FP face at constant level | [MEASURED, plausible]; `(1+o(1))` impossible against paired by slice bound |
| Lemma B1: R-stratum = `(a,a,b);(a+d/2,a+d/2,b)`, `#R ≤ 9d²` | **[THM, verified exhaustively ×2]** |
| Proposition B: `Σ_{R∪C}|F̃| ≤ C_deg d^4 p^{7/2}` for `d ≥ p^{1/4}` (else B2_weak) | **[THM modulo banked Layer-1 + 0-slot peeling]** |
| Corollary: Layer 2 ⟺ generic stratum only | **[THM-derived]** — sub-target (a) closed |
| 3a positivity identity `Σ_adm F̃ = d^5 Σ_{m,t}|P_m|^6` | **[THM, elementary]** |
| 3b: ℓ² sieves ≡ triangle (lead (1) dead as packaged) | **[THM, computation]** |
| 3c: pure sectors of `W(η,ν)` at `θ = O(p^{−1/16})`; orbit invariance; ν-completion no-go | **[THM]** (HBK cited) |
| the two final missing inputs (I)/(II) | **[OPEN] / [NOT FOUND]** |

**Honest scope.** Proposition B inherits the banked Layer-1 caveat (`M1_goursat_2kappa.md` §6.2:
GKR hypotheses checked against a stated form — still the flagged residual gap) and the banked
0-slot peeling; stratum R needs neither. Theorem 1 and §3 are self-contained. Nothing here
crosses the generic-stratum wall; the core remains open, now with a strictly smaller and
sharply-bounded frontier: `d^5` generic classes, positive-count formulation, missing input (I)
or (II).
