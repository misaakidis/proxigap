# THE PRIZE — ROUND 225 (analytic): the frame survey — **Theorem 225-A** (pure packing gives an unconditional exotic-count bound `2^{128}`-grade: the gate's open content is now *exactly ≤ 30 bits of algebra over packing*), the **uncertainty-stability frame** at 2, the **slice-rank frame** on the transfer tensor, and **GRH ⟹ (G2)**-plausibly via effective Hecke

**2026-08-17.** "Explore frames." Six frames assessed against the two gates; one yields a new
unconditional partial theorem, two are promising and unexplored, one is priced dead, and one
plausibly closes the upstairs gate under a standard hypothesis.

## 1. The coding/packing frame — Theorem 225-A (proved) and the 30-bit gap

The gate family is `33`-separated (D5, corrected): two skeletons of size 63 share
`≤ (126−33)/2 = 46` elements, so their **47-subsets are distinct**:

> ### `N ≤ C(256,47)/C(63,47) ≈ 2^{128}`-grade — **an unconditional bound on the exotic count, from intersection-packing alone**, no algebra used. ∎

Against the budget `N ≤ 2^{98}`: **the gate's entire open content is now ≤ 30 bits of improvement
over pure packing**, to be extracted from the structure packing ignores — the 16 pinning
conditions, the antichain/extension-isolation (220-A), the obstruction vector (220-B), and the
balance grading (218). This is the sharpest quantification of the gate to date: a coding-theory
baseline exists, and the algebra owes thirty bits. (Recorded honestly: the *pre-audit* separation
65 would have given `2^{80}` and closed the gate outright — one more consequence of R214's
factor-2 correction, and a measure of how close the packing frame is.)

## 2. The uncertainty-stability frame at the place 2 — promising, unexplored

R171 §4 proved the relevant landscape: on `ℤ/2^k` the only uncertainty principle is
Donoho–Stark's product bound, **whose equality cases are exactly the subgroup cosets — the
crystal**. (G1) asserts precisely that near-extremal concentration forces near-coset structure:

> **(G1) is a stability version of Donoho–Stark on the chain ring.** Quantitative uncertainty
> principles are an active classical literature; on cyclic 2-groups the extremal analysis lives
> in `𝔽₂[u]/(u^{2^k})` — R186's fully-explicit chain ring, where the campaign already owns the
> flag, the CA, and the spectra. This frame has not been tried and fits the proved structure
> exactly.

## 3. The slice-rank frame on the transfer tensor — unexplored, structurally apt

The split locus is *recursively a product* (192-A: `T = T⁻ × T⁺` through CRT, down the tower),
and the incidence count is the zero-set of a bilinear form on that product — the exact shape
where **Croot–Lev–Pach / slice-rank** methods beat counting: tensor rank bounds on structured
subsets of product sets, immune to the mean-one obstruction (rank, like dimension, does not
fluctuate with `p`). The transfer tensor's slice rank through the tower is computable in
principle from the Hankel structure (199-A). Untried; the second genuinely new candidate.

## 4. The expander/spectral frame — priced dead

Bounding the incidence graph's second eigenvalue reduces to the character sums of R185, where the
sparse cancellation was **measured** at `3.4×` against the needed `√` — the expander mixing lemma
inherits the mean-one wall. Closed with a reason.

## 5. The effective-Hecke frame for (G2) — plausibly standard under GRH

(G2)'s content is the distance from the field's point `−\log c(𝔭)` to the unit lattice — i.e.
whether `𝔭` (or its class-power) has a **nearly-balanced generator**. That is equidistribution of
Frobenius in a ray-class/log-unit setting: **effective Chebotarev–Hecke** territory
(Lagarias–Odlyzko), clean under GRH, unconditional with worse constants:

> Under GRH-for-Hecke-L-functions of `ℚ(ζ_{256})`, the Hecke point of all but an explicitly
> small set of admissible primes is `ρ_{typ}`-typical — **(G2) plausibly reduces to standard
> conditional analytic number theory**, making the upstairs half "GRH-standard" rather than
> exotic. The unconditional version is exactly the effective-equidistribution constant chase of
> R210-B. *(Route named at literature level; not executed.)*

## 6. The survey table

| frame | gate | status after this round |
|---|---|---|
| intersection packing (coding) | G1 | **NEW: unconditional `2^{128}`; gap = 30 bits of algebra** |
| Donoho–Stark stability on the chain ring | G1 | promising, untried, fits proved structure |
| slice rank / CLP on the transfer tensor | G1 | promising, untried, mean-one-immune |
| expander mixing | G1 | dead (inherits R185's measured wall) |
| effective Hecke / GRH | G2 | plausibly standard under GRH; = R210-B unconditionally |
| unit equations (R219) | both | fundamental form, tower constants |
| effective Berkovich (R221) | G1 | right home, effective version open |
| quantitative Bilu (R221) | G2 | polynomial constants, observable-norm gap |

## Fences

225-A's packing computation is the classical constant-weight-code argument at the corrected
separation 33; the `2^{128}`/`2^{80}` figures are Stirling-grade. §2 and §3 are frame
identifications with the fit argued from proved campaign structure — no theorem is claimed in
either. §5's GRH route is stated at literature level (Lagarias–Odlyzko-type effective Chebotarev)
and would need the log-unit-torus version pinned before any claim; "plausibly" is load-bearing.
**No bound moved. The prize is not proved — but the downstairs gate now owes exactly thirty bits
over a proved baseline, and two fresh frames plus one standard-conditional route are on the
table.**
