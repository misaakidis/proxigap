# Physics transfers, redone with the Hamiltonian in hand

*2026-07-26. Supersedes my first pass, which claimed "no Hamiltonian, no temperature, no
correlation function" and on that basis dismissed three of four transfers. **That was wrong** —
`our_hamiltonian.md` has an exact machine-verified Hamiltonian and `ENTROPY_ROUND2_CORRECTIONS.md`
banks `k` as inverse temperature exactly. Redone below. Tagging per
`ENTROPY_ROUND2_CORRECTIONS.md`'s own rule: **exact correspondences are reliable, shared vocabulary
is not — check which kind before building.***

---

## 0. What we actually have `[DERIV, VERIFIED — our_hamiltonian.md]`

```text
H(δ) = Σ_{j=1}^{w} |S_j(δ)|²  =  Σ_{i,i'} K(i−i') δ_i δ_{i'} ,    δ ∈ {−1,0,1}^n on ℤ/n
J(m) = 2 Σ_{j=1}^{w} cos(2πmj/n)  =  the Dirichlet kernel of width w
```

- a **diluted spin-1 chain on the ring**, translation-invariant (⟸ cyclicity of `μ_n`);
- **ground states `H=0` are exactly the collisions**; `Λ_max` = worst-case ground-state degeneracy;
- **`k` is inverse temperature exactly**, `Z(k) = Σ_z e^{−kE(z)}`; `Λ_max` is a **`T=0`** quantity;
- residual entropy `= log₂ n`, **non-extensive** `[MEASURED]`.

---

## 1. Ising / Dyson — I had the reference class wrong

My first pass invoked "1D Ising has no transition". **Wrong class.** That theorem is for
*nearest-neighbour* couplings. Ours is long-range: the Dirichlet kernel has envelope

```text
|J(m)|  ≤  2/|sin(πm/n)|  ~  2n/(πm)        ⟹   α = 1 .
```

Dyson / Fröhlich–Spencer for 1D `J ~ |m|^{−α}`: transition for `1 < α ≤ 2`, none for `α > 2`, and
**`α = 1` is the marginal Thouless / Anderson–Yuval–Hamann case** — the famous one, with a
discontinuous order parameter, connected to the Kondo problem.

> **So dimensionality does not forbid a transition here.** Our model sits at the marginal exponent
> where 1D long-range chains are known to order.

**Two caveats that matter.** (i) `J` is **oscillating and sign-changing** (RKKY-like ⇒
**frustrated**), so Dyson's ferromagnetic classification does not apply directly. (ii) A log-log
fit of `|J|` gives `α ≈ 0.38–1.06` across `(n,w)` — the oscillation makes the fit unstable; the
envelope argument is the reliable one. `[MEASURED / DERIV]`

**The interesting tension this exposes:** a *frustrated* long-range chain is the natural home of a
**spin glass** — yet the measured residual entropy is `log₂ n`, non-extensive. Frustration without
glassiness. That is precisely what C1 asserts, and the reason is arithmetic rigidity (norm
rigidity, Frobenius), not thermodynamics.

---

## 2. The tightest correspondence — third law, already banked

Extensive `T=0` residual entropy is the signature of a **glass**; `O(1)` or `O(log N)` is a
**crystal**. The corpus measures residual entropy `= log₂ N_max = log₂ n`. So

> **C1 ("no glass phase") ⟺ the residual entropy stays non-extensive.**

That is `natural_crystal_self_averaging_conjecture.md`'s "crystal, not glass", now with the
statistical-mechanics statement it corresponds to. `[EXACT correspondence]`

Note the standing caution from `ENTROPY_ROUND2_CORRECTIONS.md`: this bounds ground-state
**degeneracy**, not ground-state **energy** (`log Λ_max`) — which is the open residue.

---

## 3. The correction that matters: I reinvented the melting curve, badly

With a Hamiltonian, an order-parameter study varies the **coupling** at fixed system size. Our
coupling is `γ = w/n`, and the corpus already has

```text
γ_c  =  H(μ) / (2C log₂ n)          [banked, entropy balance]
```

with crossing `γ_c` called **melting**. So the transition in this problem already exists, is named,
and has a critical value.

> **`PROOF_PATH_conj_SA.md` §4d/§4e varied `n` instead of `γ`** — the finite-size confound — and
> produced a worse, unconfirmed version of a curve the corpus has had all along. The right
> order-parameter experiment is `Λ_max(γ)` at **fixed** `n`. That is the melting curve.
> `[CORRECTION]`

This also explains the window-exponent failure structurally: varying `n` moves the system size and
the coupling together, so no clean onset could appear.

---

## 4. Landau pole — a role-match, now that the RG is explicit

G4 is the canonical RG flow (the fold tower). Under one fold, `n → n/2` at fixed `w`, so

```text
γ = w/n   doubles per RG step:   γ_m = 2^m γ_0 ,
```

reaching `O(1)` after `m* = log₂(1/γ₀)` steps — a **finite-scale breakdown of the controlled
description**, which is the structural role a Landau pole plays.

Honest limits: the functional form differs (discrete doubling vs `Λ = m·exp[1/(β₂g)]`), and unlike
QED there is no artifact question — the doubling is exact (Lemma D's sibling). So: **role-match,
not formula-match.** `[ANALOGY — structural]`

---

## 5. Long-range order — now a concrete measurement, not vocabulary

With `H` in hand, LRO is the non-decay of `⟨δ_i δ_{i+r}⟩`. And our two fluids are literally that:

- **condensate** = a full `μ_d`-coset ⇒ the configuration is `d`-**periodic** ⇒ the two-point
  function does not decay;
- **gas** = isolated sites ⇒ decays.

> **Proposed experiment (cheap, not yet run):** compute `⟨δ_i δ_{i+r}⟩` over the ground states
> (collisions) at a hot prime and read off the condensate period `d` directly from the
> correlation function. This measures the two-fluid split as an order parameter rather than a
> classification, and would say whether hot primes are condensate- or gas-dominated.

---

## 6. Molecular binding — still no

Binding energies are Sense A of `crystal_groups_and_information.md` (physical point group → Nye
response tensors → transducers), which that note says licenses transducers and explicitly **not**
coding. `H` has no binding scale; its ground states are exact zeros. `[NO-BRIDGE]`

---

## 7. Scorecard

| transfer | first pass | corrected |
|---|---|---|
| Ising 1D forbids a transition | "airtight" | **wrong class** — ours is long-range `α=1`, the marginal Thouless case |
| third law / residual entropy | "no Hamiltonian, doesn't transfer" | **exact**, and it *is* C1: non-extensive ⟺ crystal not glass |
| the transition is in `n` | proposed as criticality | **wrong variable** — it is `γ`, and it is the melting curve |
| Landau pole | "no transfer" | **role-match** via `γ` doubling per RG step |
| long-range order | "vocabulary only" | **measurable** — proposes the two-point function experiment |
| molecular binding | no | no |

Two of four verdicts reversed by reading the corpus's own Hamiltonian note first. The lesson is
the one already banked: *check whether the correspondence is exact before dismissing it, as well
as before believing it.*
