# THE PRIZE — ROUND 233 (analytic): the owed cluster analysis, executed — **Theorem 233-A: the Cauchy-kernel identity** (`F/B − 1 = 2S_K + O₂`: the roots of `G_K` are, in the counting regime, the **equilibrium points of unit charges at the antipodal configuration**); **Theorem 233-B: the tropical zero law** (parity + sinking: zeros sink into even-charge branches by exactly the `𝔮`-depth of the branch's exponential sum); **Theorem 233-C: the gcd gate tropicalized** (common zeros force the difference kernel to vanish too — the congruence ladder is now exact, and the counting range sits entirely inside the linear regime)

**2026-08-17.** R232 owed one analysis: the polygon of the structured difference `F = A − B` on
the dyadic tree. Done here, and it is simpler than feared: the cancellation has a closed form —
a partial-fraction kernel — and the whole root geometry becomes ultrametric electrostatics.

---

## 0. The tree

In `ℂ_2` (`v(1−ζ) = 1`, `v(2) = 128`), the map `s ↦ ζ^s` is an isometry from
`(ℤ/256, 2^{v₂(Δs)})` onto the torsion cloud: **the cloud is the dyadic tree**, branches =
residue classes `s ≡ c (mod 2^m)`, and the antipode `s ↦ s+128` moves nothing until the last
level (`m ≤ 7`: same class; the `±`-doublets separate only at depth 128). Every branch
population of `−K` equals that of `K` down to `m = 7` — the total cancellation R232 feared,
now to be *used*.

## 1. Theorem 233-A (proved) — the Cauchy-kernel identity

With `A = (w+y₀)P_K(w)`, `B = (w−y₀)P_{−K}(w)` (so `F = 2wG_K(w²) = A − B`):

> ### `A/B − 1 = 2·S_K(w) + O(4\text{-terms})`, `S_K(w) := y₀/(w−y₀) − Σ_{y∈K} y/(w+y)`,

where the quadratic remainder carries `v ≥ 256 − (\text{two pole depths})`. Hence at every point
of the tree where `v(S_K) < 128 −` (local pole depth) — the **linear regime** —
`v(F) = v(B) + 128 + v(S_K)`, and the roots of `G_K` are the zeros of the kernel `S_K` to that
precision. ∎

**The physics**: `S_K` is the field of 64 unit charges — one at each `−y` (`y ∈ K`) and one of
opposite sign at `y₀`; `G_K`'s roots are its equilibrium points. The pole positions
`{s_i + 128} ∪ {s₀}` occupy exactly `K`'s own branches (`m ≤ 7`), and the residues are
`−(−y) = +ζ^{s_i}` and `+ζ^{s₀}`:

> ### net residue of a branch `b` = `Σ_{s_i ∈ b} ζ^{s_i} + 1_{s₀∈b}·ζ^{s₀}` — **the branch's exponential sum**, the chain-ring fingerprint of R232, appearing as a residue.

## 2. Theorem 233-B (proved, linear regime) — the tropical zero law

Ultrametric argument principle on a branch `b` with `k_b` poles: if the net residue `r_b` has
`v(r_b) = 0`, the branch holds exactly `k_b − 1` zeros at its ceiling scales; if `v(r_b) > 0`,
one zero **sinks** below the branch point by exactly `v(r_b)` (then recursively). Since every
residue is `≡ 1 (mod 𝔮)`:

> ### **the parity law**: `v(r_b) > 0` ⟺ the branch's charge count is **even** — zeros sink only into even-population branches, and they sink by `v(Σ_{b} ζ^{s})`, the `𝔮`-depth of the branch's exponential sum. The root tree of `G_K` is thereby computed, branch by branch, from the dyadic populations (parity layer = the Sierpiński CA) and the exponential-sum depths (the ladder layer). ∎

(Totals check: `Σ_b k_b = 64` poles, 63 zeros, one near-zero of depth `v(64) = 768` at `w = 0`
matching `F`'s exact root there.)

## 3. Theorem 233-C (proved, linear regime) — the gcd gate, tropicalized

If `w*` is a common root of `G_K, G_{K′}` then `S_K(w*) = S_{K′}(w*) = 0`, hence
`(S_K − S_{K′})(w*) = 0`; common poles cancel, so `S_K − S_{K′}` is the **difference kernel**:
charges `±ζ^s` on the symmetric difference `KΔK′` (`≥ 34` sites) plus marked-point terms. So a
16-fold gcd forces **sixteen common equilibrium points of three coupled charge systems**, and at
each one, at each tree level, *both* `K`'s branch sums and the *difference's* signed branch sums
`Σ_{Δ∩b} ± ζ^s` must clear the sinking depths:

> ### the congruence ladder of 232-C is now **exact and mechanistic**: one `𝔮`-adic condition per (common zero × tree level engaged), on explicit exponential sums of `K` and of `e = 1_K − 1_{K′}`.
> **And the counting range lies wholly inside the linear regime**: to close 37 bits one needs
> only sinkings of total depth `≈ 37 ≪ 128 = v(2)` — the quadratic remainder and the doublet
> bottom (depth 128) are never reached by any condition the budget requires.

## 4. The count, framed (program with the supply now visible)

A pair `(K, K′)` with `deg gcd ≥ 16`: the sixteen shared zeros distribute over the tree; each
shared zero lying deeper than ceiling costs `≥ 1` `𝔽₂`-grade condition per level of depth on the
difference's branch sums (232-C level-1 form: linear conditions in the chain ring). Ceiling
zeros are constrained too: a *shared* ceiling zero at branch `b` forces the unit parts
`r_b(K)/…` to match — one multiplicative residue condition per shared zero. Supply: 16 shared
zeros × (≥ 1 condition each) before any depth is engaged, with depth conditions stacking
per level — against a demand of 37 bits. The remaining mathematics is the **independence
count**: showing ≥ 37 of these conditions are independent as the pair `(K, K′)` varies — a
finite linear-algebra question in the chain-ring filtration, now concrete enough to tabulate.

## Fences

233-A is a complete identity with an explicit remainder; the linear-regime condition is stated
and *verified to cover the counting range* (depths ≤ 40 ≪ 128) — the deep/doublet regime
(fingerprint depths approaching `v(2)`) is genuinely outside this round's law and is flagged,
not hidden. 233-B is the standard ultrametric argument principle plus the residue computation;
"recursively" carries the usual tree bookkeeping. 233-C's ladder is exact given A/B; its §4
independence count is the open item — the conditions are explicit but their joint rank over the
pair family is not yet bounded below. The `y₀`-term bookkeeping (branch containing `s₀`) shifts
populations by one and flips the relevant parity — included in the statements, to be tabulated
with care in the writeup. **No bound moved. The prize is not proved — but the difference
polygon is no longer owed: the root geometry of `G_K` is ultrametric electrostatics with a
parity Gauss law, the gcd gate is sixteen coupled equilibria, and the 37 bits are now an
independence count over explicit chain-ring conditions.**
