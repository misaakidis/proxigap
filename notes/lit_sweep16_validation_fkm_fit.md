# Sweep #16 validation — and the FKM Prop 1.1 fit: Layer 1 is one vanishing statement

*2026-07-19. Validation pass on `lit_sweep16_CE_FKM_largesieve.md` (load-bearing
citations replayed from source PDFs), plus the finding the sweep under-reported:
FKM's **Proposition 1.1** — not Corollary 1.6 — is the exact assembler for our
per-class bounds, for ALL classes at once, d-uniformly.*

## Validation results

**PASS (quoted correctly, verdicts stand).**

| item | check |
|---|---|
| FKM Cor 1.6 | Verbatim from the PDF: "*there exists a constant `C = C(k,c)` depending only on `c` and `k`*"; bountiful = middle extension, pure weight 0, rank ≥ 2, monodromy `SL_r`/`Sp_r`, trivial `Aut_0`; normal-tuple definitions as quoted. Conductor-only dependence CONFIRMED — the verdict's load-bearing claim is solid. |
| Katz Witt II | Thms 1.1/1.2 read from the PDF: joint equidistribution of `(θ_Λ, θ_{Λ²})` (and the more general power-tuple version), `Λ` primitive even Witt-vector characters, `q → ∞`, `PU(n−1)^# × PU(n−1)^#`. Ambient and averaging-set caveats as the sweep stated. |
| Katz C&E Ch. 27 shape | Consistent with the book's structure (uniformity `C ≥ gen.rk, #Bad`; `1/√k_i` Weyl rates over the full character group). |

**UNDER-REPORTED (the important find).** The sweep discussed Cor 1.6 (k-tuples
of `PGL_2`-translates of ONE bountiful sheaf) and flagged as a gap that "FKM
does not average over the twist lattice". True for Layer 2 — but the sweep
missed that **Proposition 1.1 takes an arbitrary k-tuple of DIFFERENT
middle-extension sheaves**:

> **FKM Prop 1.1 (verbatim).** *Let `k ≥ 1` and let `𝓕 = (𝓕_i)` be any
> `k`-tuple of ℓ-adic middle-extension sheaves on `𝔸¹_{𝔽_p}` such that the
> `𝓕_i` are of weight 0, and let `𝓖` be an ℓ-adic middle-extension sheaf of
> weight 0. If `H²_c(𝔸¹ × 𝔽̄_p, ⊗_i 𝓕_i ⊗ D(𝓖)) = 0` then
> `|Σ_x K_1(x)⋯K_k(x)\overline{M(x)}| ≤ C√p`, where `C ≥ 0` depends only on
> `k` and on the conductors of the `𝓕_i` and of `𝓖`.*

## The fit (exact, including the bookkeeping)

Our per-class sum is *literally* a Prop 1.1 sum: with `𝓕_{j}` the rank-2
sheaf of `T_j(t) = Σ_a ρ^j(a)ψ(a+ta²)` (weight-normalized `K_j = T_j/√p`),

  `F(J;J') = \frac{p−1}{p^2}\,Σ_t \,Π_i T_{j_i}\,Π_i \overline{T_{j'_i}}
  = \frac{(p−1)\,p}{1}\;Σ_t K_{j_1}K_{j_2}K_{j_3}\overline{K_{j'_1}K_{j'_2}K_{j'_3}} / 1` — 

i.e. `k = 6`, three factors and three duals, no `PGL_2` translates, `h = 0`.
The weight ledger matches on the nose:

- Prop 1.1 bound `|Σ_t ΠK| ≤ C√p` ⟺ `|F| ≤ C\,p^{5/2}` — **exactly the
  measured weight-5 law**, with `C = C(6, conductors)`;
- FKM Cor 1.7's diagonal main term `m(γ)\,p` ⟺ `F_{\mathrm{paired}} ∼ p^3` —
  **exactly the measured paired quantization** (`exp = 3.00`);
- the conductors of the `𝓕_j` (rank 2, tame at `0, ∞`, one wild point of
  bounded Swan) are `O(1)` **uniformly in `d`** — the Kummer twist order never
  enters a conductor.

**Consequence — Layer 1 collapses to one statement.** For every non-paired
tuple, `d`-uniformly:

> **(H²-vanishing obligation.)** `H²_c\big(𝔸¹_{\overline{𝔽}_p},\;
> 𝓕_{j_1}⊗𝓕_{j_2}⊗𝓕_{j_3}⊗D(𝓕_{j'_1})⊗D(𝓕_{j'_2})⊗D(𝓕_{j'_3})\big) = 0.`

Given this, FKM Prop 1.1 *is* Layer 1 — every class, every `d`, absolute
constant. The four-tool per-class kit (Thms 1, 2, D, D′) becomes the
**verified base cases** of this single statement rather than the strategy.
`H²_c` of a tensor of middle extensions is nonzero only when the tensor has a
trivial (constant-sheaf) quotient, so the obligation is a **Goursat–Kolchin–
Ribet computation for the one-parameter family `{𝓕_j}`**: identify the
geometric monodromy of `𝓕_j` (Katz GKM territory: Kummer-twisted
quadratic-phase Fourier transforms; expect `SL_2`/`GL_2`-big generically,
with possible dihedral/special cases at small-order twists), and show
non-paired six-fold tensors contain no trivial subquotient. Our known exact
relations slot precisely into FKM's bookkeeping:

- the conjugation `T_{d−j}(t) = ρ^j(−1)\overline{T_j(−t)}` is a
  special-involution-type relation (`γ: t ↦ −t` with complex conjugation) —
  the `r`-normal-tuple formalism is *built* for exactly this;
- the rank-1 degenerate `𝓕_0` (and any abelian slots) must be peeled by the
  closed forms — which is exactly what Theorems 1/2/D′ already do; consistent
  with our experience that 0-slots always needed explicit expansion.

## What remains, sharply

| layer | status after this validation |
|---|---|
| Layer 1, all classes, d-uniform | = **one GKR/H²-vanishing computation** for `{𝓕_j}` (bounded, classical, Katz-style); FKM Prop 1.1 is the citable assembler; base cases proved |
| Layer 2 (coset sum over `∼d^5` tuples) | **genuinely open** — sweep #16 confirms [NOT FOUND] in all five strands; best precedent Katz Witt II (joint laws of power-tuples, wrong ambient); the outreach ask stands |

The sweep's verdict ("FKM + GKR, not effective C&E, not large sieve") is
**confirmed and strengthened**: the FKM half is not merely promising — it is
a verbatim fit whose only missing input is the monodromy of one explicit
sheaf family. The next mathematical action of Track A is that monodromy
computation; the next circulation action is unchanged (Layer 2 ask).
