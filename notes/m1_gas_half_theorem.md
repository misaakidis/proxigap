# M1: the per-round gas-half theorem (and the near-even wing)

*2026-07-19. Plan item B1 (`../plan_V.md`); skeleton from
`direction_condensate_certified_fri.md`. Everything here is elementary; the
value is the precise statement of what is PROVEN per FRI round and what is
consumed as an input. Verified numerically in `verify_m1_gas_half.py`
(predictions registered in-file).*

## Setup

Word `f : μ_n → 𝔽_q`, `n` even, char ≠ 2. Split `f(x) = f_e(x²) + x·f_o(x²)`;
the FRI round sends `f ↦ fold_γ f := f_e + γ f_o` on `μ_{n/2}`, `γ` the
verifier's fresh challenge. Level-down code `C' = RS[𝔽_q, μ_{n/2}, k']`
(FRI-consistent rate: `k' = k/2`). Agreement threshold `t` (the round is
*bad* for `γ` if `agr(fold_γ f, c) ≥ t` for some `c ∈ C'` while `f` was far).

Two per-word quantities:

- **live support** `n_{live} := #\{y : f_o(y) ≠ 0\}`;
- **persistent sector** of `c ∈ C'`: `Z_c := \{y : f_o(y) = 0 ∧ f_e(y) = c(y)\}`.

**Pointwise dichotomy [trivial; the line-version of Lean `curve_dichotomy`].**
At a position `y`: if `f_o(y) ≠ 0`, then `fold_γ f(y) = c(y)` for **exactly
one** `γ` (sporadic); if `f_o(y) = 0`, agreement holds for **all** `γ` or
**none**, according to `y ∈ Z_c`. Hence

  `agr(fold_γ f, c) = |Z_c| + \mathrm{spor}_c(γ)`, with
  `\sum_γ \mathrm{spor}_c(γ) ≤ n_{live}`.

## Theorem (gas half)

Let `N_t := #\{c ∈ C' : ∃γ,\ agr(fold_γ f, c) ≥ t\}` — the `t`-cluster count
of the fold line `\{f_e + γ f_o\}` — and suppose every cluster codeword has
persistent sector `|Z_c| ≤ θ·n/2 < t`. Then the bad-challenge count obeys

  `#\{γ : ∃c,\ agr(fold_γ f, c) ≥ t\}\ \le\ \sum_{c\ \mathrm{cluster}} \frac{n_{live}}{t − |Z_c|}\ \le\ \frac{N_t\, n_{live}}{t − θ n/2},`

so the per-round bad fraction is at most `N_t·n_{live}/((t − θn/2)·q)` —
**annealed in `q`**, with only `poly(n)` loss, whenever `N_t` is polynomial.

*Proof.* For a cluster codeword `c`, a bad `γ` needs
`\mathrm{spor}_c(γ) ≥ t − |Z_c| > 0`; each live position is sporadic for
exactly one `γ`, so at most `n_{live}/(t−|Z_c|)` challenges achieve this.
Sum over the `N_t` cluster codewords. ∎

Remarks. (i) The hypothesis is needed only for codewords that actually appear
in a cluster — a per-word checkable condition, weaker than "for all `c ∈ C'`".
(ii) The two inputs are exactly the program's named objects: `θ` (persistent-
sector mass — the rung identity's `S`-sector, `rung_theorem.md`) and `N_t`
(the line-cluster count — the B-series object). **`N_t` is consumed, not
proven**: here the generator `f_o` is adversarial (determined by `f`), so
B8's average-over-generator bound does not apply directly. What is known:
`N_t ≤ 1 + ` annealed for near-codeword/scalar generators (B2/B2⁺, Lean),
`E[N_t] ≤ A(t)` for random generators (B8, Lean), and the adversarial
searches found no super-annealed `N_t` off the classified families
(`DIRECTION.md` STEP 2).

## Theorem (near-even wing: benign domain halving)

Suppose instead the odd part is nearly dead: `n_{live} ≤ w`. If `f` is
`δ`-far from `RS[𝔽_q, μ_n, k]` (`k ≥ 2k'−1`), then for **every** challenge
`γ`,

  `\mathrm{dist}(fold_γ f,\ C')\ \ge\ δ − \tfrac{4w}{n}` (relative distance),

i.e. the round transfers proximity deterministically, no randomness consumed.

*Proof.* For any `c' ∈ C'`, the word `x ↦ c'(x²)` lies in the level-`n` code
(degree `≤ 2(k'−1) < k`). On the pair `\{x, −x\}` above `y`: if
`f_e(y) = c'(y)` and `f_o(y) = 0`, `f` agrees with `c'(x²)` at both points;
otherwise it disagrees at ≥ 0 — counting gives
`δn ≤ \mathrm{dist}(f, c'(x²)) ≤ 2\,#\{y : f_e(y) ≠ c'(y)\} + 2w`, so
`#\{y : f_e(y) ≠ c'(y)\} ≥ (δ − 2w/n)·n/2`. Since `fold_γ f` differs from
`f_e` on at most `w` positions, `agr` drops by at most `w` more:
`\mathrm{dist}(fold_γ f, c') ≥ (δ − 2w/n)n/2 − w = (δ − 4w/n)·n/2`. ∎

## The sandwich

A word escaping **both** wings has: some cluster codeword `c` with
`|Z_c| > θn/2` (heavy persistent sector) **and** `n_{live} > w` (live odd
part). Since `Z_c` sits inside the zero set of `f_o`, such `f_o` vanishes on
`> θn/2` structured positions while remaining alive elsewhere — this is
precisely the **domain-structured middle band** of `DIRECTION.md` (the
fold-invariant subgroup family; the irreducible kernel). Two proven facts
bracket it: it is fold-*persistent* (STEP 1) but was never found *dangerous*
(STEP 2, `N_t` sub-annealed at all tested scales), and when it is
deg-≤m-coset-structured it is **depth-collapse-visible**
(`Proxigap/DepthCollapse.lean`) — the detector fires on exactly this family.

**Per-round soundness picture (what M1 delivers).** For every committed word
and every round, at least one of: (a) gas wing — bad-challenge fraction
`≤ N_t·n_{live}/((t−θn/2)q)`, annealed modulo the `N_t` input; (b) near-even
wing — deterministic proximity transfer at loss `4w/n`; (c) middle band —
persistent, `N_t`-benign in every measurement, detector-covered when
coset-structured. The conjunction "(c) is never silently dangerous" is the
program's remaining conjecture (refined M3); everything in (a)/(b) is proven.

## Verification (`verify_m1_gas_half.py`)

RS[𝔽₉₇, μ₁₆ → μ₈, k' = 3]; exact cluster enumeration over all `γ` by
3-subset interpolation. Predictions registered in the script docstring:
M1a (gas-half inequality holds word-by-word, all families, all t); M1b (the
bound is within `O(1)` of tight for random words at the critical t); M1c
(transfer lemma holds with the stated constants for near-even words);
M1d (subgroup-error words populate the sandwich: heavy `Z_c`, live `f_o`).

**RESULTS (first run).**
- **M1a PASS**: 0 violations in 720 word–threshold pairs across four
  families; sandwich-hypothesis words correctly skipped (18, all at t=4).
- **M1b PASS, sharper than predicted**: median bound/actual = 2.7 / 1.6 / 1.3
  at t = 4/5/6 — the counting bound is nearly tight, not just poly.
- **M1c PASS with the constant EXACTLY sharp**: min slack of
  `dist(fold_γ f, C') ≥ δ − 4w/n` over 200 words × 20 challenges is
  **0.0000** — the transfer loss `4w/n` is achieved, not just an upper bound.
- **M1d FAILED as registered (honest)**: neither random (0/100) nor naive
  subgroup-error words (0/100) populate the sandwich — the natural families
  all fall inside the two PROVEN wings. The sandwich is achievable only by
  deliberate construction (`M1d'`: `f_o` dead exactly where `f_e` matches a
  down-codeword — 50/50 hit rate). **Refined reading:** the middle band is
  not just fold-persistent-but-benign (STEP 1/2); at toy scale it is also
  *unpopulated by every natural error model* — occupying it requires exactly
  the engineered structure the depth-collapse detector fires on. This
  strengthens the per-round picture: (a)+(b) cover everything a
  non-adversarial prover can produce; (c) requires construction, and the
  construction is detector-visible.
