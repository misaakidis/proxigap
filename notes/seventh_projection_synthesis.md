# Seventh-projection synthesis: the canonical conjecture and the anatomy of δ_N

*2026-07-21. Reconciles `rung_as_norm_divisibility.md`, `accident_valuation_profiles.md`,
`baker_fixed_embedding.md`, sweeps #25; corrects the coordinator's entry-level hypothesis
(refuted 0/1046) and C's Sinnott-citation scope per sweep #25 §1D. Companion to
`foldEC_scheme.md`/`foldEC_connected_calculus.md`/`foldEC_dichotomy_census.md` (sixth
projection) and the wall map in `layer2_discussion_log_2026-07-20.md` §9.*

## 1. The canonical conjecture (single statement)

> **(µ_excess = 0).** The prime-averaged excess measure along the cyclotomic ℤ₂-tower,
> `Ē(T) = Σ_v 𝔼_{𝔭: p≡1 (2^v), p≍4^v}[excess(μ_{2^v}; 𝔭)]·T^v`, is rational with dominant
> pole 1/8.

Implies `Σ_r ε_r = O(1)` in the fold ladder, hence `R₃ ≤ Cs³` (C ≈ 6) at critical density,
hence the sharp prize face — via the exact closure calculus (`foldEC_connected_calculus.md`)
from the unconditional anchor at `p^{2/3+ε}`. The diagonal and condensate measures ARE
rational, exactly (poles 1/8, 1/4, 1/2 — closed forms). Sweep #25: Sinnott's machinery
proves µ = 0 for class-group measures and has never been applied to divisibility-event
counts — the conjecture is a new instance of a standard shape, not a citation.
Falsifiable finite test dispatched: `excess_measure_coefficients.md` (in progress).

## 2. The anatomy of an accident (all facts exact, 1046 accidents, 7 primes)

Every excess solution factors as **(even layer) ⊗ (one sign-layer zero)**:

- **Even layer**: either Type A — the quadratic form vanishes IN CHAR 0 (a fold/doubling
  identity; enumerable, h⁺=1-territory) — or Type B — a genuine mod-p even-layer event
  (v_p(N F₂) = 2). Proportions vary with (n,p); both occur.
- **Sign layer**: exactly one rigid mod-p simple zero of the linear form: v_𝔭(F₁) = 1,
  one conjugate only, flat down the tower, level-0 entry, zero jumps. Iwasawa depth
  invariants are DEGENERATE (µ = λ = 0 pointwise); all (n,p)-variation is in the COUNT.
- Both forms cannot vanish char-0 (CharZeroVacuity, Lean); one can (Type A).
- Depth methods (Baker/Yu, Tate–Voloch gaps) are vacuous: accidents are already minimal-depth.
  The conjecture is a **multiplicity-one counting statement**, full stop.

## 3. What δ_N is (final form)

δ_N counts sign-layer completions: fixed even-layer data (c, c′) with Σc = Σc′, atoms
r_i = √c_i, δ_N measures the excess (over annealed) of sign choices ε with
`Σ ε_i r_i ≡ 0 mod 𝔭` while `Σ ε_i r_i ≠ 0 in ℂ`. Each event is `𝔭 | α` for one member α
of an explicit structured family of nonzero cyclotomic integers of weight ≤ 2κ.

**Heuristic census matches truth**: Type B needs two independent divisibilities on the
~n⁵ family → ~n⁵/p² ≍ n; Type A needs one divisibility on the thin char-0-enumerable
family → ≍ n²-scale. Total O(n²) ≪ n³ — exactly the measured excess. δ_N ≤ o(1) is
therefore the statement that **these divisibility events occur at their Cramér/random-model
density**: the prime p ≍ n² does not conspire with the 2-power torsion geometry beyond
the enumerated char-0 structure.

## 4. Where it sits in prime number theory

- NOT prime-distribution theory; it is **prime divisibility of structured algebraic
  integers at a fixed degree-1 embedding** — a two-form, fixed-embedding cousin of
  Titchmarsh-divisor / divisor-density problems, with the fixed-embedding constraint
  (norms lose exactly φ(n): `avg_over_p_gcd_attempt.md`) as the genuine novelty.
- The domain's 2-smoothness enters ONLY through the char-0 layer (Lam–Leung/antipodal
  enumerability, CharZeroVacuity, h⁺=1); the mod-p layer is a pure pseudorandomness
  statement, domain-agnostic.
- Seven projections, each closed by proof or exact refutation on the same residual:
  pointwise (η-ceilings; truth 0.20 < 1/4), ℓ²/sieve (≡ triangle), signed/symmetry
  (no Δ-flip), tilt/moment (circular at R₄), lag/connected (κ₆; one d banked, one open),
  fold-EC (dichotomy refuted; averaged θ only), norm-tower/valuation (depth trivial;
  count only). The wall is one object: **the count of simple sign-layer zeros, averaged
  over p — µ_excess = 0.**

## 5. Status ledger

| item | tag |
|---|---|
| closure calculus: µ_excess=0 ⟹ R₃ ≤ Cs³ | **[THM]** (anchor + rung identity, exact) |
| accident anatomy (Type A/B ⊗ simple sign zero) | **[THM/MEASURED, exact 1046/1046]** |
| depth triviality (Baker vacuous; Iwasawa invariants degenerate) | **[THM + exact]** |
| diagonal & condensate measures rational | **[THM, closed forms]** |
| µ_excess = 0 | **[OPEN — the conjecture]**; finite falsifiability test in progress |
| entry-level hypothesis; per-prime uniform θ; Sinnott-as-citation | **[REFUTED, on record]** |

## 6. CORRECTION (2026-07-21, post finite test — excess_measure_coefficients.md)

The finite test SURVIVES µ_excess = 0 (single-exponential growth, no super-rational signature,
recurrence-consistent) but **FALSIFIES the pole assignment 1/8**: the excess measure's dominant
pole is ≈ 1/4 (the annealed N₃ ≍ n²) — 1/8 belongs to the DIAGONAL, not the gas. Ē_v/8^v → 0
monotonically; even max-over-sampled-p excess/n³ → 0. §1 restated:

> **(µ_excess = 0, corrected).** Ē(T) is rational with every pole of modulus > 1/8;
> equivalently 𝔼_𝔭[excess_v] = o(8^v). Measured: dominant pole ≈ 1/4, i.e. averaged excess
> is ANNEALED-scale — the averaged prize inequality holds with room. The open gap is
> WORST-CASE over 𝔭 (max_p excess ≤ C·8^v), toward which the measured max also trends to 0
> relative to n³. Type-A and Type-B components both track 4^v; neither carries a 1/8 pole.

Coordinator's third on-record correction: §1's original pole was inherited from the closure
calculus's sufficient condition; the truth is strictly stronger on average. The paper should
state the averaged theorem-candidate at pole 1/4 and the worst-case conjecture separately.
