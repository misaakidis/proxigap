# THE PRIZE — ROUND 93: the deep hole IS the transposition, and my crystal-hole bridge is false
**2026-08-16.** Candidate (b) from `WHAT_WILL_PROVE_THE_PRIZE`, tested. One unification survives;
the bridge I proposed does not. Script `experiments/prize_round93_crystal_hole_20260816.py`.

> **A. THE UNIFICATION (holds).** KKH's line is `u₀ = u/V`, `u₁ = 1/V` with `V(x) = x^m − z^m`.
> For `z ∉ μ_n`, `V` is nowhere zero on `μ_n`, so **multiplying by `V` is a Hamming isometry**, and
>
> > **`V·(u₀ + λu₁) = u + λ·1`** — a line in the direction of the **all-ones vector**, tested
> > against the code `V·𝒞`.
>
> That is *exactly* R86's transposition (Cor 86.3, with `f₂ = u₁ = 1/V`, so `𝒞/f₂ = V·𝒞`).
> **The deep-hole construction and the transposition are the same object.** Two of the four
> surviving candidates were one candidate.
>
> **B. THE BRIDGE (false).** I proposed: `V = x^m − z^m` is constant on `μ_m`-cosets (a *crystal*
> hole), so perhaps every large agreement set is `μ_m`-closed — which would put the configuration
> at resolution `s = n/m`, hand it to R83's ceiling, and extend the corpus's single-pole collapse
> lemma to the open `m ≥ 2` case. **Measured false.** At `p=17, n=8, k=4, m=2` with a crystal
> centre and threshold `5`: **17 bad `λ`, of which only 1 has a `μ_2`-closed maximal agreement
> set.**
>
> **C. AND THE ALGEBRA SAYS WHY.** Since `V` is nowhere zero, the agreement set is
> `S = {x ∈ μ_n : V(x)c(x) − u(x) − λ = 0}` — **the zero set of a polynomial**, hence bounded by
> its degree and *not* constrained to respect fibres. Fibre-closedness in KKH is a property of
> **their chosen family**, not of the hole.
>
> **D. THE RESIDUE THAT IS WORTH KEEPING.** The same identity gives a clean necessary condition:
> `|S| ≤ max(m+k−1, deg u)`, so an attack at radius `δ` needs
>
> > **`deg u ≥ (1−δ)n = k + w`** (or a hole of multiplier degree `m ≥ w+1`).
>
> **KKH saturates this exactly**: `deg u = rm = 532480 = (1−δ)n` at the flagship, against
> `m+k−1 = 528383`. The centre carries the whole attack.

---

## 1. The unification

`u₀ + λu₁ = (u+λ)/V`. Multiplying by `V` — a diagonal map with all entries nonzero, hence a
Hamming isometry of `𝔽^{μ_n}` — sends this to `u + λ·1`, and sends `𝒞` to `V·𝒞` (a GRS code).
So counting `λ` for which `u₀+λu₁` is `δ`-close to `𝒞` is *identical* to counting `λ` for which
`u + λ·1` is `δ`-close to `V·𝒞` — R86 Corollary 86.3 with `f₁ = u`, `f₂ = 1/V`.

> **Consequence for the candidate list.** `WHAT_WILL_PROVE_THE_PRIZE` §5 listed "line decoding"
> and "deep-hole classification" as distinct candidates (a) and (b). Candidate (b) *is* the
> transposition, which R86 already derived and R86 §4 already showed cannot be closed by any
> two-body argument. **The surviving list is shorter than I wrote it.**

## 2. The bridge, refuted

`V(x) = x^m − z^m` depends only on `x^m`, so it is constant on `μ_m`-cosets. If that forced large
agreement sets to be `μ_m`-closed, R83's Theorem 83.4 would apply and the single-pole collapse
lemma would extend to all crystal holes. Exhaustive test (`p=17, n=8`, crystal centre `u = x^{2m}`
as KKH's is, all `p^k` codewords, all `λ`):

| `k` | `m` | threshold | #bad `λ` | **#with closed agreement** | verdict |
|---|---|---|---|---|---|
| 2 | 2 | 3 | 12 | 6 | fails |
| 2 | 2 | 4 | 8 | 6 | fails |
| 2 | 4 | 3,4 | 17 | **17** | holds |
| 3 | 2 | 4 | 17 | 13 | fails |
| 3 | 4 | 4 | 17 | **1** | fails |
| **4** | **2** | **5** | **17** | **1** | **fails badly** |

At the prize's rate (`k=4`, `ρ=1/2`) **16 of 17 bad `λ` have non-closed maximal agreement sets**.
Non-closed witnesses are explicit, e.g. `λ=0, S=[0,3,4,5,6]` at `(k,m)=(4,2)`.

**Why.** `V` nowhere zero ⟹ `S = {x : V(x)c(x) = u(x)+λ}` is the zero set in `μ_n` of the
polynomial `P_{c,λ} := Vc − u − λ`. A polynomial's zero set has no reason to be a union of fibres:
agreement on a *partial* fibre just means `c` hits the prescribed value `γ_y = (u_y+λ)/V_y` at some
points of `ψ^{-1}(y)` without being constant on it. **Fibre-closedness is a property of the family
KKH constructs, not of the hole they use.**

> **Scope note for R83.** Theorem 83.4 applies to attacks whose *witnesses* are `μ_m`-closed. This
> round shows that using a crystal hole does **not** by itself put an attack in that class. R83
> fenced this ("attacks with arbitrary agreement sets are entirely unconstrained by it"), and the
> fence is doing real work — it is not a formality.

## 3. What survives: a degree condition on the centre

From `S = {x ∈ μ_n : P_{c,λ}(x) = 0}` with `P_{c,λ} ≢ 0`:

> **`|S| ≤ deg P_{c,λ} ≤ max(m + k − 1, deg u)`.**

So an attack reaching agreement `(1−δ)n = k + w` needs

> **`deg u ≥ k + w`, or a hole with `m ≥ w + 1`.**

At the flagship (`n=2^{20}, k=2^{19}, m=4096, w=8192`): `m + k − 1 = 528383` and
`(1−δ)n = 532480`, so the hole cannot carry it — and `deg u = rm = 532480` **exactly meets the
bound**. KKH's centre is degree-saturated; there is no slack in it.

This is a genuine one-body constraint of the kind R86 §4 asked for (it looks at a single `(c,λ)`,
never at a pair), but it constrains the *attack's shape*, not the count of bad `λ`, so it does not
by itself bound `ε_mca`.

## 4. Fences

§1 is exact algebra. §2's refutation rests on `n = 8`, which is small enough that the code is
near-saturated at these thresholds (agreement `k+1` is the interpolation regime) — so the
*counts* in the table are not meaningful, **but the existence of non-closed maximal agreement sets
is**, and §2's algebraic explanation is parameter-free, which is why I record the bridge as false
rather than as unsupported. The `m=4` rows holding is consistent: there `n/m = 2` and a
`μ_4`-closed set of size 4 is a single coset, so closure is nearly forced by size alone. §3's
degree bound is elementary and exact; its flagship instantiation uses the corpus's KKH parameters.
**A negative round: one candidate merged into another, one proposed bridge refuted, one necessary
condition banked. The prize is not proved.**
