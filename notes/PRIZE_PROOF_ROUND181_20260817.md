# THE PRIZE — ROUND 181: RSD in the geometric frame — **the certificate *is* rank-1 stability**, `ℤⁿ` is the *worst* stable packer, and R170's `e^γ` is the same number seen from the other side

**2026-08-17.** `GEOMETRIC_PRIZE.md` §4 already carries the frame:
*"RSD = 'no accidental impurities in the gap' = 'among stable flat tori, the cubic torus is
hottest at every time'"* — Kac's question in the stable category. Pushing that gives four
insights and one measured mechanism.

## 1. Stability *is* packing — and the certificate is its rank-1 case

`Θ_L(t) = Σ_{x∈L} e^{−πt|x|²}` is the **heat trace** of the flat torus `ℝⁿ/L`. Stability says
every sublattice has covolume `≥ 1`; at rank 1 that reads

> a vector with `|x| < 1` would span a rank-1 sublattice of covolume `< 1` — so **stable ⟹ `λ₁ ≥ 1`**.

And the campaign's AM–GM certificate `‖d‖² ≥ p^{2/h}` is, after normalising `𝔭̃ = p^{−1/h}𝔭`,
**exactly `λ₁(𝔭̃) ≥ 1`**.

> ### The certificate and Theorem 132-A (semistability) are not two inputs. They are the rank-1 and full-rank cases of one condition — and the certificate is the *stability* hypothesis RSD needs, not a separate ingredient.

## 2. `ℤⁿ` is the **worst** stable packer, and RSD says worst packing ⟹ hottest

`λ₁(ℤⁿ) = 1` **exactly** — it sits on the stability floor. Every other stable lattice packs at
least as well. So RSD is a monotonicity statement in disguise:

> **among stable lattices, heat decreases as packing improves, and the floor of packing is the
> ceiling of heat.**

That is why `ℤⁿ` — a lattice nobody would call good — is the extremal object: it is the *tightest*
constraint-saturating case, not the best lattice.

## 3. Measured mechanism at rank 8: the heat deficit is the packing excess

Six split primes, `𝔭 ⊂ ℤ[ζ_16]`, full enumeration
(`experiments/prize_round180_idealRSD_20260817.py` + this round's correlation):

| `p` | `λ₁²(𝔭̃)` | kissing | `ℤ⁸` kissing | `Θ_{𝔭̃}/Θ_{ℤ⁸}` at `t=1` |
|---|---|---|---|---|
| 10177 | 1.095 | 16 | 16 | 0.9230 |
| 10273 | **1.490** | 16 | 16 | **0.7941** |
| 10289 | 1.291 | 16 | 16 | 0.8118 |
| 10337 | 1.388 | 16 | 16 | 0.8125 |

- `λ₁²(𝔭̃) ∈ [1.095, 1.490]` — **always `> 1`**, i.e. strictly better-packing than `ℤ⁸`;
- the **kissing number is identical** (16 = 16) — the ideal lattice does not have *fewer* short
  vectors, it has them *further out*;
- ### `correlation(λ₁², Θ-ratio) = −0.946`.

**The heat deficit is explained, almost entirely, by the packing excess at equal kissing number.**
The ideal lattice cools by pushing its first shell outward, not by thinning it.

## 4. `e^γ` is the same number, seen from the other side

`λ₁²(𝔭̃) = λ₁²(𝔭)/p^{2/h}` **is exactly R170's "certificate looseness"** — measured there as
`1.42, 1.47, 1.60, 1.90` at `h = 16`, straddling `e^γ = 1.781`, and here as `1.095–1.490` at
`h = 8`. So:

> ### R170 priced `e^γ` as an **obstacle** — the certificate cannot be sharpened past it. In the RSD frame the same `e^γ` is an **asset**: it is precisely the margin by which the prize's lattice out-packs the extremal `ℤ^{128}`, and by §3 it is what buys the heat deficit.

One number, opposite signs, depending on which side of the reduction you stand. That is the
sharpest thing this round has: the campaign's most-measured constant is simultaneously the cap on
the certificate route and the fuel for the RSD route.

## 5. The ℓ⁰ signature of the extremal

`ℤⁿ`'s short vectors are the coordinate cross `{±e_i}` — **support 1**, maximally ℓ⁰-sparse.
`𝔭`'s short vectors are torus-pinned (`GEOMETRIC_PRIZE` §1.iii) and dense: R169 measured the
threshold shape at **support 75 of 128**. So the RSD maximiser and the prize's lattice sit at
opposite ends of the ℓ⁰ spectrum, which is the R178 thread reappearing on the lattice side: *the
extremal is the sparse-short-vector lattice; ideal lattices are the dense-short-vector ones.*

## 6. What this suggests proving (not RSD)

The prize needs only `Θ_{𝔭̃}(t₀) ≤ 7.18·Θ_{ℤ^{128}}(t₀)` (R180), and §3 says the relevant
mechanism is local: the prize's lattice sits at `λ₁² ≈ e^γ = 1.78`, a *bounded* distance above the
stability floor. So the target is not the global conjecture but a **perturbative statement around
the maximiser**:

> **Conjecture 181-A (local RSD).** There are `δ₀ > 0` and `C` such that every stable lattice with
> `λ₁² ≥ 1 + δ` satisfies `Θ_L(t) ≤ Θ_{ℤⁿ}(t)` for `δ ≤ δ₀` — or, in the form the prize needs,
> `Θ_L(t₀) ≤ C·Θ_{ℤⁿ}(t₀)` with `C ≤ 7.18` for `λ₁² ≥ 1.78`.

At rank 8 the correlation `−0.946` is direct evidence for the mechanism. This is a smaller target
than RSD in every direction: local instead of global, one `t` instead of all, factor 7.18 instead
of 1 — and it is the shape the measurement actually supports.

## Fences

§1 is a proof (the rank-1 stability inequality) and an identification of two existing campaign
objects — **new as a statement, immediate as mathematics**. §2 is a restatement. §3 is six primes
at **rank 8**, full enumeration; the correlation is over six points and is a mechanism indication,
not a law. §4's identity `λ₁²(𝔭̃) = ` R170's looseness is exact; that `e^γ` is its large-`h`
centre is R170's heuristic, not proved. §5 is interpretation. §6's Conjecture 181-A is
**untested beyond rank 8** and unproved. **No bound moved. RSD is not proved. The prize is not
proved.**
