# THE PRIZE — ROUND 134: the residual as a ℤ/p lattice gauge theory — the holonomy expansion, the instanton accounting, and what would make reverse Minkowski √log n

**2026-08-16.** Asked to expand the problem in complex/polar terms, take inspiration from lattice
field theory (Wingate, *Introduction to Lattice Field Theory*, BUSSTEPP notes, `/tmp/lft_notes.pdf`),
and identify what would improve the reverse-Minkowski constant to a square root. The LFT reading
produces an exact identity, a clean dictionary, one refuted guess, and a sharp statement of where
the √ would have to come from.

> **A. THE HOLONOMY IDENTITY (exact, verified to `1e−15`).** Fourier-dualising the single mod-`p`
> constraint that cuts `𝔭` out of `ℤ^h` decouples the `h` sites and introduces a `ℤ/p` holonomy `c`:
>
> ### `ρ_σ(𝔭) = (1/p) Σ_{c=0}^{p−1} ∏_{i=0}^{h−1} θ₃(c·αⁱ/p ; q)`
>
> with `θ₃(x;q) = Σ_r q^{r²}e^{2πirx}` and `q = e^{−π/σ²}`. Verified by direct enumeration at
> `n = 8, 16`, six parameter sets, relative error `≤ 4e−8` (limited by the enumeration box, not the
> identity).
>
> - The `c = 0` term is `θ(q)^h/p` — **the Gaussian-heuristic value is the trivial-holonomy sector.**
> - The whole residual (Open 111-A / the RSD application) is the statement that the **nontrivial
>   holonomies do not beat the trivial one** — in gauge language, the model sits in the
>   **trivial-holonomy (confined) phase**.
> - By Poisson, `∏_i θ₃(cαⁱ/p) ≈ σ^h e^{−πσ²D(c)}` with **action**
>   `D(c) = Σ_i ‖cαⁱ/p‖²` (distance to nearest integer). The instantons are the small-action
>   holonomies, and `D(c)` is exactly the squared length of the dual-lattice vector indexed by `c`.
>
> **B. THE ℤ/n SYMMETRY OF THE INSTANTON GAS.** The summand is invariant under `c ↦ αc`
> (the product shifts cyclically and `θ₃` is even), so nontrivial holonomies come in **orbits of
> size `n = 256`**. The kissing number `512 = 2·256` of R114-A is **exactly two orbits** (`±`), and
> unit rigidity (Amoroso–Dvornicich) is the statement that the minimal-action instanton is
> **one orbit up to sign**.

---

## 1. The dictionary (what an "ideal lattice field" is)

| lattice field theory (Wingate §§4–6, 9) | this problem |
|---|---|
| sites of a 1-D chain, `h = 128` of them | the Galois embeddings `σ_i` (coefficient slots) |
| field variable at a site | the phase of `σ_i(β)` — **the polar/complex expansion**: `σ_i(β) = ρ_i e^{iθ_i}`, radial part = R98's archimedean object (Mahler measure), angular part = the new content |
| spatial translation of the chain | **the Galois action / multiplication by `ζ`** (negacyclic shift) — Galois *is* the spacetime symmetry |
| antiperiodic boundary conditions (fermionic; Wingate §9) | `x^h + 1`: the sign in the negacyclic shift. **The involution that creates the crystal is literally an antiperiodic BC** |
| gauge field / Wilson-line holonomy (§6) | the `ℤ/p` variable `c` dual to the ideal constraint |
| partition function `Z` | `ρ_σ(𝔭)`, by §A verbatim |
| action of a holonomy sector | `D(c) = Σ_i ‖cαⁱ/p‖²` |
| instantons | short vectors of the dual lattice |
| 't Hooft twisted boundary conditions cost free energy | **Banaszczyk / reverse Minkowski** (`ρ_σ(L+t) ≤ ρ_σ(L)`) |
| strong-coupling/character expansion (§6.2) | the theta/Fourier expansion in `c` |
| the trivial-holonomy phase | the Gaussian heuristic `θ^h/p` being the truth |

The prize statement in this language: **the deployed FRI domain is a 1-D lattice fermion chain of
128 sites with a ℤ/p Wilson line; the attack asks whether the twisted sectors ever dominate the
partition function, and safety asks the same for every external source `w`.**

## 2. The instanton accounting — measured, and where it localises the difficulty

`D(c)` measured (`experiments/prize_round134_holonomy_20260816.py`):

| `n` | `h` | `p` | `min_{c≠0} D` | mean `= h/12` | ratio |
|---|---|---|---|---|---|
| 8 | 4 | 1009, 1033 | 0.0387, 0.0397 | 0.334 | 0.116, 0.119 |
| 16 | 8 | 1009, 1153 | 0.2488, 0.2021 | 0.667 | 0.373, 0.303 |
| 32 | 16 | 1153, 1217 | 0.6990, 0.7034 | 1.334 | 0.524, 0.527 |

The ratio `min D / mean D` **grows with `h`** (0.12 → 0.30 → 0.52): the action concentrates, and if
`min D ≥ c·h` at the prize (extensivity), the instanton gas is exponentially suppressed —
`e^{−πσ²·ch}` per orbit against only `p` holonomies — and the trivial phase wins, i.e. the RSD
conclusion holds. **But the provable bound on `min D` is the dual certificate**
`D(c) ≥ (N𝔭*)^{2/h}/p² = p^{−1/64} = 0.0634` — *not* extensive, off by the same ~136-bit AM–GM
defect as everything else (`e^{64γ} = 2^{53.3}` of it is the generic AM–GM gap, the rest is the
norm-vs-count slack). **The gauge picture does not create a new tool; it localises the entire
difficulty into one sentence: *prove the holonomy action is extensive in `h`*** — which is the dual
short-vector problem again. What it adds is the symmetry accounting of §B and the correct intuition
for *why* the statement should be true (concentration of `D`), which the measured ratios support.

## 3. Isoduality — checked and refuted (a guess killed before it propagated)

The hope: if `p^{−1/128}𝔭` were **isodual** (isometric to its dual), the theta functional equation
would fold the parameter range in half at `s = 1` (Fricke), and any bound proved for `s ≥ 1` would
transfer to our `s = 0.539` for free — one of the two mechanisms by which `log n` could become
`√log n`. **It is false**: in the coefficient embedding the dual of `𝔭` works out to
`𝔭* = (1/p)·∏_{j≠1}𝔭_j` (the *complementary* product of the other 127 conjugate primes, norm
`p^{127}`), which no Galois symmetry maps to a single prime. `O_K` itself is self-dual here
(`ℤ^h`), but `𝔭` is not isodual, and the Poisson relation `θ_𝔭(s) ↔ θ_{𝔭*}(1/s)` just re-expresses
§A. (This also re-derives why R119's coprime pairing with the *conjugate* prime was the natural
move: `𝔭̄` is the isometric partner; the dual is not.)

## 4. What would make reverse Minkowski `√log n` — the precise question

The needed smoothing ratio is `η* ≲ 1.85`; RSD prove `≤ 10(log n + 2) = 68.5`; the truth for
`ℤ^{128}` is `1.243`. Three mechanisms, in decreasing order of plausibility:

1. **Kill the filtration depth.** RSD's `log n` is a union bound over the ~`log n` scales of the
   canonical filtration, each scale costing `O(1)`. For a **semistable** lattice (Theorem 132-A!)
   the canonical filtration has length 1 — the object the union bound ranges over is *trivial at the
   top scale*. The open question, stated exactly: **where in RSD's proof does the filtration get
   re-taken at each dyadic scale, and does semistability of the original lattice control the
   filtrations of its rescalings?** If semistability were scale-stable for ideal lattices (plausible
   — the `ζ`-isometry survives rescaling; the sublattices competing at scale `t` are still
   `ζ`-invariant-dominated), the `log n` factors would collapse. This is the sharpest known-unknown
   this round produces, and it is a question about a specific published proof.
2. **`L²` orthogonality across scales instead of `L¹`.** `√log n` is the signature of
   square-root cancellation — Littlewood–Paley/martingale structure across the filtration instead
   of a union bound. In LFT terms: `log n` is the tree-level sum over RG scales; `√log n` is the
   one-loop Gaussian fluctuation; exact `O(1)` is localization (only the trivial holonomy
   contributes — a BPS/supersymmetric cancellation). §B's `ℤ/n` orbit symmetry is precisely the
   kind of structure localization arguments want; nobody has run one on a theta series.
3. **Fricke folding** — refuted for `𝔭` (§3); would have needed isoduality.

The subagent's S4/S6 report stands: no post-2017 improvement of the constant exists, and HMTVZ's
local maxima of Gaussian mass are the obstruction in exactly our intermediate regime — consistent
with 1–2 being *hard* rather than *false*.

## 5. The arithmetic route, priced (complex/polar side)

Counting lattice points by AM–GM through the norm form (elements → ideals via unit rigidity, ideals
counted by norm, classes by equidistribution) gives, at the theta peak:

| step | value |
|---|---|
| `(σ²/π)^{64}·64!·W/p` (elements of one ideal, unit-rigid) | `2^{85.2}·κ` |
| ÷ class number `h⁻ = 2^{63.18}` (equidistribution of `[𝔭]`) | **`2^{22.0}·κ`** |
| target | `2^{2.64}` |
| true constant (`V_{128} = π^{64}/64!`) | `2^{−190.3}` vs our `W/h = 2^{−54.2}`: **136.1 bits lossy**, of which `e^{64γ} = 2^{53.3}` is the generic AM–GM defect |

So the polar/arithmetic route conditionally reaches `2^{22}` — **80 bits past R119** — but (a) it
needs ideal counts at `X = R^{128}/p` ranging over `2^1 … 2^{194}`, all far below `√|d_K| = 2^{448}`,
the **Landau range** where no effective count exists; (b) it needs equidistribution of the specific
class `[𝔭]`, not a density statement. Both are the same wall R115 hit. Recorded as the honest
price of the "primes on the complex plane" route: the geometry is willing, the error terms are not.

## 6. Fences

§A is an exact Fourier identity; the verification is at `n = 8, 16` only, with the stated numerical
box truncation. §B's orbit argument is a two-line proof (`θ₃` even + cyclic shift) and was checked
against kissing `= 512`. §1 is a dictionary, not mathematics; its value is that it produced §§2–4
and R135. §2's extensivity of `D` is **measured at three sizes and conjectured**, not proved; the
provable floor `p^{−1/64}` is exact. §3's computation of `𝔭*` is standard duality plus
`(p) = ∏𝔭_j`; I checked determinants (`det 𝔭* = p^{−1}`, `det L' = p^{127}`) but did not verify
the ideal identification numerically. §4.1 is a question about RSD's proof, which I have not
re-read at source this round — it is queued for the subagent when one may be spawned. §5's `κ`
carries the regulator and the counting constant and is not evaluated; the 136.1-bit defect is
arithmetic on stated quantities. **No bound on the prize is improved this round. The prize is not
proved.**
