# THE DIVISIBILITY HALF: what closes the cone arithmetically, and why it misses the strip by 1.6%
**2026-08-13.** Last round proved the height half is exactly a ray-on-sphere problem and that the
sphere is *spent* — the cone is not empty at the strip's floor by a factor of two, so every
remaining bit is arithmetic. This round attacks that arithmetic half directly. The answer has
three parts: (1) there is an **exact identity** turning the dual count into a sum over the
**primal** code, one term per codeword — so "closing the cone arithmetically" has a precise
meaning; (2) the polynomial method **closes the primal completely** (no ternary codewords at all,
everywhere in the strip) but is quantitatively hopeless — it needs `M/D ≳ 2^173.6` where the strip
supplies at most `510`; (3) the *heuristic* Fourier route, **calibrated on measurement**, needs
`M/D ≥ 803` and therefore `δ ≥ 0.49751` — which is **above the banked ceiling 0.49608, by 1.6% of
the strip's width**. The circle method misses the whole strip, and misses it narrowly.
Code `experiments/divisibility_half_20260813.py`, data `notes/data_divisibility_half.txt`.
HANDOFF untouched.

---

## 1. The identity: the dual count is a sum over the primal code

Domain `μ_M ⊂ 𝔽_p^*`, nodes `x_c`, `z_c := x_c²`, and `D` odd-moment constraints
`Σ_c η_c x_c^{2j+1} = 0` for `j < D` (this is the `A(I, ⌈h/2⌉)` factor of Theorem H). Fourier
inversion over `𝔽_p^D` gives, exactly:

> **(F)**  `W(M,D) = p^{−D} · Σ_{f : deg f < D} Π_c 2cos(2π f(z_c)x_c / p)`.

The index set is exactly the **primal** code `C = RS_D(z)` — the same code whose *dual* we are
counting signed points of. `f = 0` contributes the annealed main term `2^M/p^D`; every other
codeword is an error term weighted by a Littlewood product. **"Closing the cone arithmetically"
means: kill every `f ≠ 0`.** Verified against brute-force meet-in-the-middle counts:

| `p` | `M` | `D` | `W` (exact) | `W` (via **F**) | rel err | annealed |
|---|---|---|---|---|---|---|
| 97 | 32 | 1 | 44,278,048 | 44,278,048.0 | 1.7e−16 | 44,278,013.4 |
| 97 | 32 | 2 | 615,200 | 615,200.0 | 1.9e−16 | 456,474.4 |
| 193 | 32 | 2 | 169,856 | 169,856.0 | 1.7e−16 | 115,304.2 |
| 257 | 32 | 2 | 113,856 | 113,856.0 | 2.6e−16 | 65,027.0 |

Note the last column: the true count sits **35%** above annealed at `p = 97, D = 2` and 75% above
at `p = 257`. That excess *is* the accident mass, and (F) says exactly where it comes from —
the nonzero codewords of `C`.

## 2. The polynomial method: the primal is closed, unconditionally

> **Theorem (PM).** Let `f ≠ 0`, `deg f < D`, `v_c := f(z_c)x_c ∈ 𝔽_p`, `|v_c|` the least absolute
> representative. Then for every `B` with `2B < p`,
> `T_B := #{c : |v_c| ≤ B} ≤ 2(B+1)(2D−1)`.

*Proof.* `v_c² = f(z_c)²z_c`, so `|v_c| ≤ B` forces `Ψ(z_c) = 0` where
`Ψ(z) := Π_{b=0}^{B}(z f(z)² − b²)`, `deg Ψ ≤ (B+1)(2D−1)`. The distinct `z`-values among such
nodes number `T_B/2` (each `z` has two `x`-preimages, and the condition depends only on `z`). If
`T_B/2 > deg Ψ` then `Ψ ≡ 0`, so `z f(z)² ≡ b²` for some `b` — impossible: that polynomial has
**odd** degree `2D−1 ≥ 1`. ∎

**Corollary (primal closure).** At `B = 1`: `C` has **no nonzero ternary codeword** as soon as
`M > 8D − 4`. In the prize geometry `M_ℓ = n/2^ℓ` and `D_ℓ = ⌈h/2^{ℓ+1}⌉`, so
`M_ℓ/D_ℓ = 2n/h = 2/(1−ρ−δ)` is **level-independent**, and `M > 8D−4` ⟺ `δ > 1−ρ−1/4`. At `ρ=1/2`
that is `δ > 0.25`, and the strip starts at `0.40625`: the corollary holds **throughout the strip,
at every level, with a factor 2.7 to 64 of room**. Zero violations of (PM) in an exhaustive sweep
over all `p^D` polynomials at eight configurations up to `p^D = 912,673`.

(PM) is **sound but lossy.** Its no-ternary line is `D ≤ (M+4)/8`; an exhaustive probe past that
line (`p=17, M=16, D=3,4,5`; `p=113, M=16, D=3`) finds **still no ternary codewords**. And on the
second moment `S₂(f) := Σ_c |v_c|²` it is weak by a factor **27× to 145×** against the measured
minimum (panel C).

So the asymmetry between the two sides of the code is total and provable: the **primal**
(dimension `D`) has no ternary codewords at all; the **dual** (dimension `M−D`) is where all
`≈ 3^M/p^D` of them live. That matches the naive counting heuristics `p^D(3/p)^M ≈ 0` and
`3^M/p^D`, and it is why every attempt to attack the count *through the primal* has to be
quantitative, not existential.

## 3. The closure ledger, and the constant that decides it

Write `avail := −log₂ max_{f ≠ 0} Π_c |cos(π v_c/p)|` (bits of decay the worst codeword suffers)
and `needed := D log₂ p` (bits the union over the `p^D` codewords costs). Closure ⟺ `avail >
needed`. Measured exhaustively:

| `p` | `M` | `D` | avail | avail/`M` | needed | closes | `c` fit | min `S₂` / random | / (PM) |
|---|---|---|---|---|---|---|---|---|---|
| 97 | 32 | 2 | 6.85 | 0.214 | 13.20 | no | 1.224 | 0.325 | 26.9 |
| 97 | 32 | 3 | 4.70 | 0.147 | 19.80 | no | 1.084 | 0.224 | 51.5 |
| 193 | 64 | 2 | 25.82 | 0.404 | 15.18 | **yes** | 1.225 | 0.528 | 43.3 |
| 257 | 64 | 2 | 25.21 | 0.394 | 16.01 | **yes** | 1.212 | 0.528 | 76.7 |
| 641 | 128 | 2 | 68.84 | 0.538 | 18.65 | **yes** | 1.211 | 0.644 | 145.4 |
| 769 | 256 | 2 | 170.61 | 0.666 | 19.17 | **yes** | 1.219 | 0.739 | 60.0 |
| 12,289 | 1024 | 1 | 916.36 | 0.895 | 13.59 | **yes** | 0.913 | 0.926 | 133.4 |

**My pre-registration was wrong and the correction is the result.** I registered "the worst `f`
decays at close to the typical 1 bit per node, so the threshold is `M > D log₂ p`." It does not:
`avail/M` runs 0.15 → 0.90 and is scale-dependent. What *is* stable is the extreme-value law

> **(E)**  `avail = M − c·√(M·D log₂ p)`,  measured `c = 1.212` (six of seven configs in
> [1.08, 1.23]; the `D = 1` outlier gives 0.913),

which is exactly the maximum of `2^{D log₂ p}` samples of a sum of `M` terms of mean `−1`. (E)
turns the closure condition `M − c√(ML) > L`, `L := D log₂ p`, into

> `M/D > κ·log₂ p`  with  `κ = ((c + √(c²+4))/2)² = 3.15` at `c = 1.212`, i.e. **`M/D ≥ 803`**.

## 4. Prize scale: where the two thresholds land

`n = 2^20`, `p ≈ 2^255`, `M/D = 2/(1−ρ−δ)` at every level.

| route | required `M/D` | required `δ` (`ρ=1/2`) | vs banked strip `[0.40625, 0.49608]` |
|---|---|---|---|
| naive heuristic `M > D log₂p` | 255 | 0.49216 | would close the top 4.4% |
| **calibrated heuristic (E)** | **803** | **0.49751** | **above the ceiling — closes nothing** |
| unconditional (PM) | `2^173.58` | `1−ρ−2^{−172.6}` | closes nothing, by 172 bits |

The strip supplies `M/D ∈ [21.3, 510.2]` — from `21.3` at the freeze floor to `510.2` at the
ceiling. The calibrated Fourier route needs `803`. **It misses, and it misses by
`+0.00143` in `δ`, which is 1.6% of the strip's width.**

**Sensitivity, because the verdict rides on one fitted constant.** The route would reach the
banked ceiling iff `κ ≤ 2.001`, i.e. iff `c ≤ 0.7075` — and `κ = 2` is the clean threshold
`M > 2·D log₂ p`. Measured `c = 1.212` is **1.71× too large**; all seven configurations lie above
`0.7075`. For the strip to open by this route, `c` would have to fall by 42% under a `10³`-fold
extrapolation in `M` and a 19-fold one in `log₂ p`. That is the single number in this note worth
re-measuring at larger scale.

## 5. The answer to the question

**What closes the cone arithmetically is square-root cancellation for the twisted moment map
`c ↦ f(z_c)x_c` on `μ_M` — nothing else, and nothing available supplies it.**

- **Weil is structurally unavailable**, not merely weak: `|μ_n| = n = 2^20 = p^{0.078}`, far below
  the `p^{1/2}` at which Weil-type bounds say anything. This is the same wall the whole program
  has met from the other side.
- **The polynomial method is the only unconditional substitute**, and it delivers a *complete*
  qualitative closure of the primal (§2) with a quantitative loss of ~165 bits in `M/D`.
- **The measured truth sits at the random model**, not at the (PM) bound: `min S₂` is 0.22–0.93 of
  `M p²/12` and 27–145× above what (PM) proves. The arithmetic is behaving randomly; we simply
  cannot prove it.
- **Even granting the randomness in full**, the calibrated threshold lands `0.00143` above the
  banked ceiling. This is the sharpest negative result of the program: not "the circle method is
  far away" but **"the circle method is 1.6% short, uniformly across the strip and across levels."**

Where that points: the level-independence of `M/D` means no recursion depth helps — every level
fails at the same `δ`. Gains must come from replacing the union over all `p^D` codewords with
something structured (the `f`'s are not adversarial; they are a code, and (F) is a sum over it
with signs). The correlations *between* codewords — the second moment of (F) rather than the
triangle inequality on it — are the one place in this route where the missing 1.6% could live.

**Fences.** §1's identity is exact (verified to `2.6·10^{−16}` at four configurations). §2's (PM)
is proved above and checked with zero violations over `~1.5M` exhaustive polynomials; the primal
corollary's applicability across the strip is exact arithmetic on `M/D = 2/(1−ρ−δ)`. §3's law (E)
is an **empirical fit at `M ≤ 1024`, `D ≤ 3`, `log₂p ≤ 13.6`**, extrapolated to `M = 2^20`,
`D ~ 5·10^4`, `log₂p = 255`; the constant `c` is the load-bearing assumption and §4 states the
exact sensitivity. §4's ceiling `0.49608` and floor `0.40625` are carried from `PRIZE_ASSEMBLY`.
The heuristic route's verdict is conditional on both (E)'s extrapolation and on square-root
cancellation itself, which remains unproved. Nothing here advances the prize; the strip remains
open. HANDOFF untouched per instruction.
