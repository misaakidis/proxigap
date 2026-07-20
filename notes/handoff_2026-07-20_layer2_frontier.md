# Handoff — the smooth-domain prize at the Layer-2 frontier (2026-07-20)

*Consolidates the 2026-07-20 session. Purpose: state the open core in its sharpest form, list what
is proved around it, and record every route tried and why each stops — so the next attempt starts at
the true frontier, not by rediscovering it. Canonical objects: `objects.md`; full catalog:
`core_object.md §C` + "Session 2026-07-20 (part 2)"; ledger: `RESULTS.md`.*

## The one open statement (many equivalent faces, all open)

Prove any ONE of these (all equivalent, all open):

1. **Additive:** `R_3 = Σ_{u,v}N(u,v)² ≤ C s³` for `μ_s=μ_{2^v}`, `s≈√p` (worst case over `p`).
   `D_3=6s³−9s²+4s` exact `[Lean]`; the open part is the excess `R_3−D_3` (measured `≤0.3s³`, `=0` at
   most primes).
2. **Spectral:** `R_3=(1/p²)Σ_{t,u}|P(t,u)|^6`, `P=Σ_{a∈μ_s}e_p(ta+ua²)`; equivalently the third
   central moment `E[(|P|²−s)³] ≤ Cs³`, or `|P|/√s → complex Gaussian`.
3. **Monodromy / Layer 2:** `|Σ_{(J;J')\ non-paired}F_κ| ≤ d^4 p^{7/2}` (one `d` below the triangle
   `d^5`), i.e. the **frame potential `Σ_{J,J'}|⟨C3_J,C3_{J'}⟩|²` is near-diagonal** — a **large sieve
   over the tensor family `{𝓖_J=𝓕_{j_1}⊗𝓕_{j_2}⊗𝓕_{j_3}}`, uniform in `d` at critical density `√p`**.
4. **Isogeny descent:** the `2^κ` cross-`J` pieces of `[2]_*𝓖_J` stay jointly independent down the fold
   tower (loss-free `[2]`-descent).

All four are the same critical-density (`ρ=s/√p=1`) statement; it **shares Bourgain's Problem 5 wall**
(`Σ_{x∈H}χ(x+a)` at `|H|≈√p`, open) but is not proven equal to it — a same-wall analogy, and a large
sieve where **the family size scales with the conductor**, which is the true frontier.

## What is PROVED (the core is fully surrounded)

- **Diagonal `[2]`-descent unconditional:** `[2]_*𝓕_j=𝓕_j⊕𝓕_j^{[−1]}` has `SL₂×SL₂` (Layer 1 A0(2)
  Katz–Tiep + `[−1]`-distinctness `V_minus1_distinctness_theorem.md` + Goursat). `[THM]`
- **Per-class Layer 1:** `|F_κ|≤C^κ p^{κ−1/2}`, `d`-uniform (A0(1)–(5) + FKM + GKR). `[THM]`
- **Assembly `(J,J')↦(−J,−J')` symmetry** (halves the classes). `[THM, verified]`
- **The `(ℤ/2)^κ`-symmetric pieces of `[2]_*𝓖_J`** handled by `[−1]`-distinctness — only cross-`J`
  pairs remain. `[THM-derived]`
- **Exact formulas:** `R_2=2s²−s`, `D_3`, `E_ℂ=15s³−45s²+40s`, locator `Λ_max=|list|`, char-0
  antipodal baseline (`ConverseBase.vanishing_iff`). `[Lean]`
- **Relative-norm identity** `excess ⟺ N(α)=α_0²−ηα_1²≡0` (fold as exact norm). `[THM, verified]`
- **Fold reduces density:** `ρ→ρ/2`, connecting `ρ=1` (open) to sparse `ρ→0` (MM-proved). `[VERIFIED]`
- **Sparse & large-`s` regimes:** MM `R_3≤s^{4−1/9}` (`s≪√p`); `B2_weak` (`d≤p^{1/4}`). `[CITED/THM]`
- **Best current bounds at critical:** `R_3≤Cs^{11/3}` (Corvaja–Zannier); `6s³+O(s^{18/5})` (record).

## Routes tried, and WHERE EACH STOPS (do not re-run these)

| route | stops at | why |
|---|---|---|
| moment inequalities (central moment) | pointwise `max|P|≤√(s log p)` | = assembler/C–S wall = quadratic Bourgain P5 |
| on-average Stepanov + orbit-quantization | `s^{18/5}` | fixed exponent vs Gaussian tail; orbit = constant not exponent |
| relative norm / resultant (Idea 4) | Kambiré resultant | dual direction, circular for fixed `p`; term-growth |
| `[2]`-pushforward monodromy | joint `2^κ` distinctness | = Layer 2 (summed), diagonal only proved |
| `D_χ` distinctness engine on tensors | per-class (triangle `d^5`) | per-class ≠ summed; no `d^5→d^4` |
| coding-theory subspace-design | folded code only | `b`-factor un-bundling metric loss; plain `μ_s` fails (Kambiré) |
| FRI-fold re-analysis | plain-code curve-decodability | folds to plain words, not bundled `FRS_b` |
| Stickelberger / `𝔭`-adic | excess is a `𝔭`-adic unit | valuations carry no size info |

**All converge on the summed / second-moment / large-sieve step.** Confirmed absent from the literature
by two independent sweeps (lit_sweep15/19: FKM large sieve is packaged for *fixed* families, not
families that grow with the conductor; Katz Convolution-and-Equidistribution predicts cross-orthogonality
but is not packaged for `C3_J`).

## The precise thing that would break it

A **large sieve / almost-orthogonality bound for the triple Gauss-pair convolutions `{C3_J}` (equiv.
the tensor sheaves `{𝓖_J}`), uniform in `d` at `d≈√p`**, giving `Σ_{J,J'}|⟨C3_J,C3_{J'}⟩|² ≪` diagonal.
The generic classes are non-degenerate (should give per-class Layer 2 via Deligne weight); the binding
open part is (a) the **degenerate/resonant classes** (repeated indices, `𝓖_J` reducible, where `NP`
concentrates = the additive `O(1)`), and (b) the **`d`-uniformity** as `#sheaves ≈ conductor`. Either a
new large-sieve technique for conductor-scaling families, or the parameter-uniform conditioned
additive-energy lemma (`lit_sweep18`, Fourier + subgroup-exp-sums), would close it.

## Honest scope

Measured true (`R_3/s³→6⁻` on average, excess `≤0.3s³` worst, phases equidistribute); no counterexample
on the plain `μ_s` domain exists (BCIKS `2025/2055` conjecture our object, Conjecture 1.12, and find
none). So the target is almost certainly TRUE and the task is proof, not discovery. But it is a genuine
research-frontier open problem; no banked or external tool crosses the large-sieve wall.
