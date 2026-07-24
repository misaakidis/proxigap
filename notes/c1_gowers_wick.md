# Wick/Gowers attack — dual mass norms miss SOFT; phases are the obstruction

*2026-07-24. Script: `experiments/c1_gowers_wick.py`.
Parents: `c1_m_cancellation.md`, `c1_hc2_dual.md`. C1 [OPEN].*

---

## 1. Combinatorial identity  [DERIV]

With `A = fft2(G)` (unnormalized),

    Σ_{ξ₁+ξ₂+ξ₃+ξ₄=0} A_{ξ₁}…A_{ξ₄}  =  p⁶ Σ_s G(s)⁴.

Proof: expand `A_ξ = Σ_{|S|=m} χ_ξ(φ(S))`, `φ=(Σa,Σa²)`; the frequency
sum forces `φ(S₁)=φ(S₂)=φ(S₃)=φ(S₄)`. So fourth moments of fibre counts are
**4-fold collision counts** of m-subsets under `φ`.

Centering `X=G−μ` and removing DC (`B=A|_{00=0}`) yields

    S₄(B) = Σ_{sum ξ=0} B_ξ₁…B_ξ₄,   E₄ = S₄ − 3 S₂²,

as in `c1_hc2_dual.md`. HC₂ mid-band ⇔ `E₄ ≤ 3 S₂²` off SOFT.

---

## 2. Dual mass / Gowers probes  [EMP]

On `B_M` (mixed frequencies), compare liquids vs `(24,7,73)`:

| probe | liquid `(24,8,73)` | SOFT `(24,7,73)` | separates? |
|---|---|---|---|
| `E₄ᴹ/S₂ᴹ²` | 0.31 | **3.82** | yes |
| `Σ\|B_M\|⁴ / S₂ᴹ²` | 0.0039 | 0.0038 | **no** |
| `R₄ᴹ` | 0.250 | 0.248 | **no** |
| `phCancel=\|S₄(B)\|/S₄(\|B\|)` | 0.047 | **0.081** | mild |
| mid-band corr(`E₄ᴹ`, L4) | — | — | **0.20** |
| mid-band corr(`E₄ᴹ`, phCancel) | — | — | **0.37** |

Raw combinatorial `Σ G⁴ / (Σ G²)²` is also nearly identical for SOFT vs its
liquid neighbor (`1.96e-4` vs `1.91e-4`) — centering + Wick subtraction is
what amplifies the spike.

**Theorem-shaped negative statement:** SOFT_B does **not** have anomalously
concentrated dual mass (`|B|` profile looks liquid). The Wick excess is a
**phase / argument** phenomenon among M-frequencies (4-wise character sums),
consistent with M-ifft carrying 97.9% of N̄ at the max site.

---

## 3. What this forces for a proof

Cannot prove (MC) by:

- dual IPR / orbit mass (already refuted),
- dual L⁴ / R₄ / Gowers-U² mass of `|B|`,
- Newton maj on `|B_O|` alone.

Must control

    Σ_{ξ₁+ξ₂+ξ₃+ξ₄=0, ξ∈M}  exp(i(θ_{ξ₁}+θ_{ξ₂}+θ_{ξ₃}+θ_{ξ₄})) |B_{ξ₁}|…|B_{ξ₄}|

with `θ_ξ = arg B_ξ`. Here `B_ξ = [t^m] ∏_{a∈μ_n}(1 + t ψ(ξ·(a,a²)))`, so
`arg B_ξ` is the net phase of the m-subset character sum — Newton–Girard
of the Gauss-sum walk `π_k(ξ)`.

**P0 (refined):** bound the **angular Gowers form** / 4-linear phase sum on
M under `F<0.9`, or prove that `arg B_ξ` behaves like independent uniform
on dual orbits except at classified alignments (`(24,7,73)`).

---

## 4. U-statistic avenue (parallel)

Since `Σ G⁴` counts 4-tuples with equal `φ`, write

    κ₄ ∝ (centered 4-collision excess of the U-statistic φ on m-subsets).

Hoeffding decomposition of that U-statistic into degree ≤4 kernels on
`μ_n`; apply hypercontractivity on the cube `{0,1}^n` (weight-m slice) to
those kernels. This avoids dual phases but needs explicit kernel bounds.
Same empirical target: `κ₄ ≤ 3(Fλ)²`.

---

## 5. Status

| claim | status |
|---|---|
| `Σ A⁴ = p⁶ Σ G⁴` | **[DERIV]** |
| dual L⁴ / mass Gowers separates SOFT | **[REFUTE]** |
| SOFT = phase Wick failure on M | **[EMP]** reinforced |
| prove angular / U-stat HC₂ | **[OPEN] P0** |

C1 [OPEN].
