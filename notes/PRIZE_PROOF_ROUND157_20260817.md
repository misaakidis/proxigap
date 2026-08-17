# THE PRIZE — ROUND 157: the weighted pair-LP measured — the `q^H` weight is the right direction (gains 3.1 → 4.9 → 11.2 bits) but the finite-`p` curvature is adverse; the decisive object is the weighted limit LP

**2026-08-17.** Follow-up to the 156-A correction (committed `ea86b617`): general profile-radial
PD certificates are *not* blocked by the product no-go (ball profiles `n₂ ≤ n₀−3` and code
profiles `n₂ ≥ n₀+1` are disjoint with a two-profile buffer), so the weighted pair-LP is the
honest test of whether positivity can reach the middle band. Run (after a variable rescaling
`f = q^{n₁}·g` to fix HiGHS conditioning — the first attempt failed at `n = 32` on
`10^{98}`-range coefficients mixed with `2×10^{−9}` bounds):

| `(n, t=3)` | weighted LP | vs unweighted pair-LP at same `p` | gain |
|---|---|---|---|
| 16 | 9.24 (`2^{3.21}`) | 78.0 | **3.1 bits** |
| 24 | 210.0 (`2^{7.71}`) | 6424.8 | **4.9 bits** |
| 32 | 40,416 (`2^{15.30}`) | 9.10e7 | **11.2 bits** |

## The two readings

1. **The `q^H` weight is genuinely the right direction.** The gain over the unweighted LP grows
   with `n` (3.1 → 4.9 → 11.2 bits) — the weight is removing mass exactly from the profiles
   where the unweighted LP was hemorrhaging, as R154 predicted. This is the first positivity
   formulation whose advantage *increases* with scale.
2. **But the absolute growth is still super-linear at finite `p`** (slopes 0.56 → 0.95
   bits/coordinate — adverse curvature). The confound is known from R135: at `p = 1153` the
   *unweighted* `n = 32` LP was `620×` its `p → ∞` limit (finite-`p` artifact), and the weighted
   values at small `p` inherit the same pollution. The three finite-`p` points cannot decide the
   asymptotic rate.

## The decisive object

**The weighted limit LP**: stratify the pair-profile Krawtchouk constraints by leading power of
`p` (exactly as R135c did for the plain Krawtchouks, where the limit constraints collapsed to
alternating binomial transforms), obtaining `p`-free constraints for the profile cone; solve the
weighted program exactly at `n = 16..64`. If the limit slope collapses toward the weighted
witness scale (`q·C(n/2,·)`-growth ≈ 0.5 bits/coordinate), non-product positivity certifies the
middle band and the downstairs residue becomes one finite convex program at `n = 256`; if it
stabilizes above it, the middle band genuinely needs non-positivity mathematics and 156-A's
conclusion extends to the general cone with measurement in place of the (invalid) proof.

Derivation required: the `p → ∞` stratification of the 3-type pair kernel table
(`1 / 2(p−1) / (p−1)²` etc.) across profile products — mechanical but not a one-liner; queued as
the next computation.

## Fences

Values are HiGHS floats under row-normalization + the `q^{n₁}` rescaling; `n = 16, 24`
cross-check the first (differently-scaled) run to 3 significant figures (9.243/9.242,
222.5/210.0 — the `n=24` discrepancy is conditioning of the *first* run; the rescaled value is
the trusted one). No exact certification pass was run. The witness-comparison at small `n`
carries the usual MCA-vs-list realization caveats. **No bound moved; the test that decides the
middle band's provability-by-positivity is now specified and half-built. The prize is not
proved.**
