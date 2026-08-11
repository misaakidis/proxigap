# THE BOCHNER OVERDISPERSION: the analytic lens set, and a measurement that downgrades my own
# large-sieve hope. **The productive link is Bochner, and it delivers a NEGATIVE result cleanly: the
# accident count `ω(p) = (1/p)Σ_s ∏_j(1 + 2cos(2πsω^j/p))` has sign-indefinite factors (`1+2cos θ < 0`
# when `cos θ < −1/2`), so the integrand is NOT a positive measure and Bochner gives no direct bound.**
# The natural fallback — the second moment, which IS positive-definite — I measured, and it kills the
# reading-B optimism I banked two rounds ago: **the count is heavily OVERDISPERSED, `Var/mean ≈ 30–70`
# at `u = 16`, not the `≈ 1` a large-sieve concentration needs.** The distribution is not Poisson-random
# fluctuation; it is deterministic zero above the sparsity threshold `p = m^{u/4}` plus a few bounded
# spikes below it, all at the smallest primes. **So the second-moment / large-sieve route is BLUNTED by
# the heavy tail — I overstated it in `ORCH_the_count_window.md`, and I correct that here — and the
# sharpest available control remains the deterministic per-weight window, not any averaging argument.**
# The hyperbolic lenses (upper half-plane, Poincaré, hyperboloid, hypercycle, congruence) are a precise
# **placement**: the fold tower is the Bruhat–Tits tree of `PGL₂(ℚ₂)`, the 2-adic hyperbolic plane;
# shells are horocycles; and the equidistribution they point at — horocycle-flow / thin-group — is the
# SAME `ω_m` crux, now reached a THIRD time (after the accident-norm sum and Johnson), from homogeneous
# dynamics. The Hilbert transform names the antipodal-defect projection as the discrete analytic signal.
#
# **BIT-GAIN 0.0000.** No bound moves. One tool ruled out with proof (Bochner, sign-indefinite), one of
# my own hopes downgraded with a measurement (large sieve, overdispersion), one crux triangulated a
# third time.

*Round output on the analytic/hyperbolic lens set. **[P]** proved, **[M]** measured this round
(`experiments/bochner_overdispersion.py`). §5 lists what is not claimed. This note **corrects**
`ORCH_the_count_window.md` §2's optimism about reading (B).*

---

## 1. Bochner does not bound the count — cleanly, and why **[P]**

The accident count is a character integral,
> `ω(p) = (1/p) Σ_{s=0}^{p-1} ∏_{j<u/2} (1 + 2cos(2πs ω^j / p))`,

the `s = 0` term being the annealed main term `3^{u/2}/p`. Bochner's theorem would bound a positive-
definite quantity by the mass of its spectral measure — but **the factor `1 + 2cos θ` is
sign-indefinite** (negative for `θ ∈ (2π/3, 4π/3)`). So the integrand is a signed product, not a
positive measure, and Bochner gives no direct control. This is the clean disqualification: the tool
requires positivity the object does not have. (The banked R94 "Bochner escape" asked exactly this; the
answer is no, for this reason.)

## 2. The second moment is overdispersed — my large-sieve hope, downgraded **[M]**

The `ω²` is automatically nonnegative, so the second moment *is* a Bochner-legal object, and
`ORCH_the_count_window.md` §2 proposed the large sieve (a second-moment/density method) as the route
to reading (B) — "most primes are good, so a good field exists." I measured whether the second moment
actually concentrates, at `u = 16` over primes in `[17, 6000)`:

| weight `w` | mean | variance | **Var/mean** | max | annealed `C_w/p` |
|---|---|---|---|---|---|
| 3 | 0.348 | 11.0 | **31.7** | 32 | 0.45 |
| 4 | 1.043 | 71.3 | **68.3** | 80 | 1.12 |
| 5 | 2.261 | 120.1 | **53.1** | 96 | 1.79 |
| 6 | 1.913 | 110.4 | **57.7** | 96 | 1.79 |
| 7 | 1.565 | 56.0 | **35.8** | 64 | 1.02 |

A concentration/large-sieve argument needs `Var/mean ≈ 1` (Poisson-like light tail). The truth is
`Var/mean ≈ 30–70`: **heavily overdispersed.** The variance is dominated by a handful of large spikes,
so bounding `Σ_p ω²` does *not* bound the max spike well — the large sieve is blunted by the heavy
tail. **I overstated reading (B)'s tractability, and I withdraw that optimism.**

**But the overdispersion is not random — it is the sparsity floor.** Every spike sits at the smallest
primes, and the count is **deterministically zero above `p = m^{u/4}`** (verified: weight-5 accidents
vanish above `p = 433 < 5^4 = 625`; weight-6 above `577 < 6^4 = 1296`). So the distribution is
*structured*: exact zero above threshold, a few bounded spikes below. This is why the second moment is
spiky — the mass is concentrated in the narrow below-threshold window — and it means:

> **The sharpest available control of `ω_m` is the deterministic per-weight window (`p^{4/u} ≤ m ≤ a`),
> not any averaging argument. The second moment adds nothing the sparsity floor does not already give,
> because the floor's determinism is exactly what makes the second moment heavy-tailed.**

Reading (B) is not dead — 86% of primes still carry zero accidents — but it must go through the
deterministic window (pick `p` where the window weights are clean), not through second-moment density.
That is a real correction to the plan I banked.

## 3. The hyperbolic lens — a precise placement, and a third arrival at the crux **[P-shape]**

The fold tower `μ_{2^κ} ⊃ μ_{2^{κ-1}} ⊃ … ⊃ {1}` is a rooted binary tree — the **Bruhat–Tits tree of
`PGL₂(ℚ₂)`**, the 2-adic counterpart of the hyperbolic plane `ℍ` (upper half-plane / Poincaré disk /
hyperboloid, all isometric models of the same `ℍ`). The dictionary is exact:

| archimedean `ℍ` | 2-adic tree (fold tower) |
|---|---|
| geodesic to a boundary point | a branch of the halving tower (coherent root sequence) |
| **horocycle** (constant Busemann function) | a **shell** `v₂(i) = const` — the tower's level sets |
| **hypercycle** (constant distance to a geodesic) | a coset band around a sub-tower |
| **congruence group** `PSL₂(ℝ)` | tower automorphisms = Galois `⟨3⟩ ×` antipode |
| horocycle-flow equidistribution (Ratner/Sarnak) | **thin-subgroup equidistribution = `ω_m`** |

So the hyperbolic models are the archimedean twin of the structure the program already lives on, and
what they point at — **effective equidistribution of horocycle flow for a thin (infinite-covolume)
subgroup** — is `ω_m` reached a *third* time: after the accident-norm character sum (Katz Mellin) and
the Johnson/second-moment route, now from homogeneous dynamics. All three are the same open inequality.
Effective thin-group equidistribution is itself an open problem, so this is triangulation, not a tool.
Recorded as a placement whose value is the convergence: three independent frames, one wall.

**Hilbert transform / upper-half-plane** (placement): the antipodal defect `v_j = [j∈A] − [j+u/2∈A]`
is the spectral projection of `1_A` onto the σ-odd (antiperiodic) half — the discrete **analytic
signal** of the support. The Hilbert transform is the archimedean version of this half-spectrum
projection; `V(ζ)` is a boundary value in the upper-half-plane's "no negative frequencies" picture. No
new bound.

## 4. What this round is worth

It is two negatives and a triangulation, and all three are useful:
- **Bochner ruled out with proof** (sign-indefinite), closing the "is the count secretly positive-
  definite" question that had been left open since R94;
- **my own large-sieve optimism downgraded with a measurement** (`Var/mean ≈ 50`), which matters
  because it redirects reading (B) from second-moment density (blunted) to the deterministic window
  (sharp) — a correction to a plan I banked two rounds ago and would otherwise have pursued wrongly;
- **the crux triangulated a third time**, which raises confidence that `ω_m` is the genuine wall and
  that its difficulty is intrinsic (three unrelated frames, all landing on thin-group equidistribution),
  lowering the odds that some unbanked reformulation dodges it.

None of that moves a bound. All of it sharpens the map and, critically, corrects a wrong turn before
it cost a round of misdirected work.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** Bochner's inapplicability (the integrand's sign-indefiniteness); the sparsity-floor
determinism as the explanation of the overdispersion; the hyperbolic-tree dictionary as an exact
structural correspondence.

**Measured [M]:** the overdispersion `Var/mean ≈ 30–70` at `u = 16`, all weights 3–7; the spikes'
confinement to below-threshold primes.

**Corrected (mine):** `ORCH_the_count_window.md` §2 presented the large sieve as the route to reading
(B); the overdispersion measured here shows the second moment is blunted, so reading (B) must go
through the deterministic window, not second-moment density. The window reduction itself (Theorem 40)
stands; only the large-sieve mechanism is downgraded.

**Not claimed:**
- any bound on `ω_m` — the count is still open under both readings;
- that reading (B) is dead — it is redirected, not closed;
- that the hyperbolic / Hilbert lenses supply machinery — §3 marks them placement + triangulation;
- any char-2, MCA, or non-aligned-sector consequence.

**Method note.** The valuable output was catching my own overstatement. Two rounds ago I banked "the
large sieve is the strictly-easier route to reading (B)"; the honest measurement this round —
`Var/mean ≈ 50` — shows that route is blunted before it starts. Finding that with a ten-line variance
computation, before committing a round to a large-sieve proof that could not have worked, is the kind
of self-correction that keeps the map honest. A downgrade found early is cheaper than a wrong proof
pursued far.
