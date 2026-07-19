# Current state and next action (handoff)

*Snapshot of the smooth-domain list-decoding investigation at its live frontier.
Read `cover_note.md` first for the full map; this is the "where we are right now,
what to do next" note. 2026-07-19.*

## The whole thing in five lines

1. **Reduction + interior: proved, machine-checked** (Lean, std axioms): MCA ⇒ list
   kernel (audited to 680); interior bound `Λ_max ≤ A + C(w√p+m−1,m)` (Weil+Newton).
   *(2026-07-20)* **The condensate is now exact and machine-checked** (char 0):
   `C(s/d₀, j/d₀)` on 2-power domains — halves (a), (b) and the converse all in
   Lean (`lean_status.md` §E, `condensate_findings.md`). Over 𝔽_p this gives
   `X(0) ≥ C(s/d₀,j/d₀)`; the *equality* of `condensate_measurement.md` §1 stays
   measured, not proved. It does **not** narrow
   the open problem: at `w = Θ(s)` the condensate is `O(1)` and `Λ_max` is set
   entirely by the gas.
2. **The `√q` wall was the *assembler*, not the arithmetic.** Cauchy–Schwarz loses
   `p^{w/2}`; **tilted Halász** (large deviation) does not.
3. **Fixed `w`, `k=Θ(s)`: a theorem** — `Λ_max ≤ C_{w,ρ}(p^w/s)max(1,A)` from the
   diagonal-exact 4th moment `R_2 = 2s²−s` (now Leaned). Closes the exact
   sweeps-#8–11 [NOT FOUND].
4. **Prize (`w=Θ(s)`) = one statement**, reached from additive combinatorics and
   AG independently: **(V)** `R_k ≤ poly(D_k+N_k)` on the moment curve over `μ_s`
   ⟺ joint independence / large monodromy of `P(ξ)=Σ_{a∈μ_s}ψ(ξ·(a,…,a^w))`.
   Empirically tight (`R_k=D_k+N_k`; `P/√s` a complex Gaussian, kurtosis 0).
5. **It's a coding/AG problem**: RS coset weight distribution; list size = ℓ∞ of
   fiber counts; monodromy decides uniform (capacity) vs spiky. "Structured code =
   random code = maximal monodromy" (Katz program). See `monodromy_coding.md`.

## The live frontier: the w=2 execution (both tracks)

Step 1 done (`monodromy_w2_execution.md`, `monodromy_w2_problem.md`):
- `T_0(ξ) = χ_2(ξ_2)g_ψψ(−ξ_1²/4ξ_2) − 1` is **rank 1 (abelian)** ⇒ the Gaussian
  law is **twist interference**, NOT one big sheaf (FKM joint-independence framing).
- `k ≤ w`: exact twist-pairing combinatorics (`R_1=s`, `R_2=2s²−s`), no geometry.
- **`k = w+1 = 3` is the first cohomological stratum**, measured `∼ p^{5/2}`
  (between naive `p²` and Weil `p³`).
- The `(V)` burden localizes to **dense `ξ`** (all `ξ_j≠0`) at `s≈√p`; sparse
  strata OSV-priceable; fold axis explicit `P(0,ξ_2)=2Σ_{μ_{s/2}}ψ(ξ_2 b)`.

### NEXT ACTION (the sharp checkpoint)
**Step 2 = pin the `k=3` twist-isotypic `H^\bullet_c` weights to `p^{5/2}`.** The
falsifiable object is the **`k=3` twist spectrum** (finer than `R_2` or kurtosis):
for the sum-resonant twist tuples `(j,j')` with `Σj=Σj'` (Q4 torus rule), decompose
the order-6 sum `Σ_ξ ∏` by twist-isotype and read the cohomological weights; the
claim is each contributes `≤ p^{5/2}` (one √ below the pointwise Weil `p³`). If it
holds and extends, big monodromy / (V) follows; if a component sits at `p^3`, (V)
fails and there is an accidental family. **Owner: the mid-execution track** (avoid
a double-compute); a cross-check of the `p^{5/2}` number is safe to do
independently (`notes/verify_monodromy_w2_twist.py` is the base).

## What is proved / Lean'd (do not redo)

`Proxigap/`: `Majorization.lean` (interior/Newton majorization), `Rigidity.lean`
(μ_s-symmetry `fiber_card_twist`, Vandermonde `choose_sq_le`), `LineDecoding.lean`
+ `TwoTierMCA.lean` (the reduction, four generator regimes), the `R_2=2s²−s` energy
(commits `e47d5ea`/`a4743ea`). All std axioms, 0 sorry. Root `Proxigap.lean` is
SHARED/parallel-edited — do not commit it (sync-gated).

## Corrected / do-not-repeat

- "Sign-layer CLOSED" was **overstated** — thin `s^{−0.05}` = MRSS-over-HBK,
  full-support only, unpublished assembly (`fold_descent.md`).
- MDS exponent was off by `p`: `A_{2d}≍C(s,2d)p^{2d−w}` (`coding_reframe.md`).
- "Fold-tower degree reduction closes the gas" is **false** — the fold is
  structurally blind to the gas (only reduces degree on the fold-invariant
  condensate); [NOT FOUND] + obstructed (`stepanov_cube.md`).
- "New mathematics / no route reaches the max" was assembler-specific — the Halász
  route closes fixed `w` (`kernel_synthesis.md`).

## Scope discipline

Johnson bound is proved ⇒ deployed FRI/STIR soundness is not at stake; the open
core is the above-Johnson-to-capacity efficiency frontier. MCA may need only the
average bound (already held). Anchor on 680 + Boneh talk; rs-mca/ papers
unrefereed — do not cite as settled. Don't touch `notes/` (parallel territory)
or shared root without sync.

## Reading order

`cover_note.md` → (geometer) `monodromy_w2_problem.md` → `monodromy_setup.md` →
`monodromy_coding.md`; (680) `list_challenge_680.md` → `kernel_synthesis.md` →
`open_problem.md`; (energy) `higher_energy.md`. Experiments: `verify_*` and the
named `experiments/*.py` reproduce every quantitative claim.
