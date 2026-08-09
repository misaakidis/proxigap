# Escaping the fixed point: the box becomes a convex body, and the prize's knife edge
# is Minkowski criticality

*My own work, continuing `ORCH_bourbaki_reformulation.md`. Scripts:
`experiments/orch_difference_collapse.py`, `experiments/orch_criticality_parameter.py`.*

## 0. What "escape" has to mean

Theorem C said the fold dévissage has the box as a fixed point: each step trades one
(linear map, `{±1}`-box) instance for a smaller one **times another of the same species**. An
escape is therefore not a better tower. It is a **functor to a category in which the box is a
structure**, or an invariant that strictly decreases even though the species does not.

## 1. The obvious escape is impossible, and this is a theorem

The box's defect is that it is not a group. Suppose it could be given one, compatibly — i.e. some
group law on the configuration set making `σ` a homomorphism. Then the fibres of `σ` would be
cosets of `ker σ`, hence **all of equal size**, hence `Λ ≡ Λ_max` on the image: exactly flatness,
exactly the annealed answer.

> **Measured false.** At `(32, 6, p=97, q=2)` the fibre sizes are not constant — `Λ_max = 160`
> against a mean of `96.3`. So no compatible group structure exists on the box.

This is worth stating because it converts "we cannot find a group structure" from a failure of
imagination into a **prohibition**: the non-flatness that *is* harith is precisely the obstruction
to the escape one would want. The two are the same object.

## 2. The genuine species change: differences

Take any fibre `σ^{-1}(z)` and any `c₀` in it. Every other member gives `d = c − c₀` with
`σ(d) = 0` and `d ∈ {−1,0,1}^n`, and distinct members give distinct `d`. Hence **for every `z`**:

> `Λ(z) ≤ N₀ := #{d ∈ {−1,0,1}^n : σ(d) = 0}`.

**The max is gone.** It is bounded by one total count, of an object that is *pointed* (contains 0)
and *symmetric* (closed under `d ↦ −d`) — a genuine structure, unlike the box.

And that object is not combinatorial. Since `σ` is linear over `Z`,

> `L := {d ∈ Z^n : σ(d) ≡ 0 mod p}` is a **lattice** of index `p^q` in `Z^n`, and
> `N₀ = #(L ∩ B)` with `B = [−1,1]^n`.

**The box has become a convex body and the syndrome a lattice.** This is the geometry of numbers,
and its bounds are uniform over translates — `#((x+L) ∩ B) ≤ ∏_i (1 + 2/λ_i(L,B))` for the
successive minima `λ_i` — so they bound *every* fibre at once. No max, no `ℓ²`.

## 3. What the crude form costs — measured, and it is bad

`Λ_max ≤ N₀`, with `N₀` computed as the exact set of realised differences (the sharpest form of
this inequality), `p = 97`, `q = 2`:

| cell | pop | `Λ_max` | `N₀` | `N₀/Λ_max` |
|---|---|---|---|---|
| (16,4) | 1,820 | 4 | 157 | 39× |
| (16,5) | 4,368 | 4 | 493 | 123× |
| (16,6) | 8,008 | 5 | 541 | 108× |
| (16,7) | 11,440 | 6 | 589 | 98× |
| (32,4) | 35,960 | 10 | 80,377 | 8,038× |
| (32,5) | 201,376 | 33 | 1,816,057 | **55,032×** |

> **The loss grows with `n`.** The escape is real but this inequality is the wrong one.

**Diagnosis, and it is exact.** `Λ_max` is the largest set of configurations whose *pairwise*
differences all lie in `D₀ = L ∩ B`. That is a **clique number** in the Cayley-type graph
`Cay(box, D₀)`, and `Λ_max ≤ N₀` is the trivial *clique ≤ degree* bound. Cliques are legitimately
max-free and sum-free — but the classical bounds for them (Delsarte LP, Lovász `ϑ`, Hoffman ratio)
are exactly the Johnson-scheme machinery R135 and R138 already closed. **That exit is shut.**

The other exit — successive minima — is not the clique bound and is not shut.

## 4. The prize's knife edge is Minkowski criticality

> **CORRECTION (made when running the §6 experiment, and it is load-bearing).** As first written
> this section said Minkowski's second theorem "gives only `∏λ_i ∈ [1, n!]`". That is **wrong**.
> With `K = [−1,1]^n` and `det L = p^q` the second theorem gives `∏λ_i ∈ [p^q/n!, p^q]`, and since
> `log₂(n!) ≫ n` the lower end is **vacuous** (at `n = 2²⁰` it is `2^{−1.8×10⁷}`). Minkowski's
> *first* theorem is likewise never applicable here: it would need `vol(K) > 2^n det L`, i.e.
> `p^q < 1`. **No Minkowski theorem is at a threshold at `ρ = 1`.** What is at a threshold is the
> **Gaussian heuristic**: `vol(K)/det(L) = 2^n/p^q = 1`, i.e. the *expected* number of lattice
> points in the box is exactly 1 — the zero vector and nothing else. The rest of this section is
> corrected to that reading, which is the honest one and is the one the §6 experiment tests.

Set `ρ := q·log₂|F| / n`. Then `ρ = 1` says `covol(L) = vol(B)`: the expected number of nonzero
short vectors is `Θ(1)`. That is the density at which sporadics stop being forced by volume and
start being an arithmetic question.

> **At the prize, `q·log₂|F| = 4096 × 256 = 1,048,576 = n` exactly, so `ρ = 1` on the nose.**

> **CORRECTION 2026-08-09: two different quantities were being called `ρ`.** This note previously
> reported *"at the middle layer `ρ = 1.000010`"* directly after defining `ρ := q·log₂|F| / n`.
> Under that definition `ρ` is **exactly 1** at the prize. The `1.000010` is
> `q·log₂|F| / log₂C(n, n/2) = 1,048,576 / 1,048,565.674`, which uses the **layer size** rather than
> `n` as the denominator. Both numbers are right; they are not the same quantity, and the note read
> as though they were. Call the second one `ρ_layer` and keep them apart.

So the knife edge the program identified by counting — `q` is *defined* by `q log₂|F| = n` — is
the **critical-determinant curve of the congruence lattice against the cube**, at the largest
layer `m = n/2`. That is *why* the prize sits there: it is the one place where the geometry of
numbers stops deciding. (The residual `ρ_layer − 1 ≈ 10⁻⁵` is the Stirling correction
`½log₂(πn/2)`; it is **not** the paper's `Θ(1/log|F|) = 1/256` gap, and I am not identifying the
two.)

**Consequence for what must be proved.** `λ₁ < 1` ⟺ a nonzero ternary zero-syndrome vector exists
⟺ a sporadic exists — this is the banked *"a sporadic is a nonzero point of an index-p lattice
whose char-0 counterpart is the origin"*, restated as a minimum. But at criticality `∏λ_i ≥ 1`
with `n` factors, so `λ₁` alone is hopeless: harith needs **most `λ_i ≥ 1`**, i.e. a statement
about the **shape of the successive-minima profile**, not about its first entry. That is the
object, and nobody in this program has computed it.

## 5. A reclassification of the program's own data

Sorting measured cells by `ρ`:

| cell | `ρ` | phase |
|---|---|---|
| (32, 6, q=2, p=97) | 0.67 | subcritical — excess |
| (32, 6, q=2, p=257) | 0.81 | subcritical |
| (32, 8, q=3, p=97) | 0.85 | subcritical |
| (64, 32, q=8, p=97) | 0.87 | subcritical |
| **(32, 8, q=3, p=193)** | **0.98** | **critical** |
| **(32, 6, q=2, p=929)** | **1.00** | **critical** |
| (16, 4, q=2, p=97) | 1.22 | supercritical — empty |
| (64, 8, q=8, p=7937) | 3.23 | supercritical |

> **Most of the census sits at `ρ < 1`.** That is the structural reason every norm-ledger result
> in this program *"explains excess rather than absence"* — subcritical lattices have many short
> vectors by volume alone, and no arithmetic is needed to produce them.

And the two cells nearest criticality at `n = 32` are **`p = 929` at `(32,6,w=2)` and `p = 193` at
`(32,8,w=3)`** — which are, from the two rounds immediately preceding this note, exactly the two
primes measured **cold with `E[N] > 1`**. The phase parameter and the anomaly land on the same
cells. `ρ` does not separate hot from cold by itself (`257` at `ρ = 0.81` is cold), which is
consistent with the banked two-axis picture: `ρ` is the size axis, the ideal norm is the shape
axis.

## 6. Registered, falsifiable, unrun

**Compute the successive-minima profile `λ₁ ≤ … ≤ λ_n` of `L = {d : σ(d) ≡ 0 mod p}` against the
cube, at matched cells on both sides of `ρ = 1`, and test: does harith correspond to a flat
profile?** Concretely, the prediction is that at `ρ < 1` the profile is bottom-heavy (many minima
below 1, many short vectors, excess) and that approaching `ρ = 1` it flattens. At `n = 16, 32`
this is exact-computable; LLL suffices for a first read. **If the profile does not flatten, this
route is dead and should be recorded as such.**

## 7. Standing

**BIT-GAIN 0.0000.** Nothing is proved about `Λ_max` or `δ*`. §2's collapse is an inequality the
program already owns under the name *gas ceiling*; what is new here is the measurement of its
loss, the identification of that loss as *clique-versus-degree*, and the observation that the
surviving exit is the minima profile rather than the clique bound.

The lattice framing is partly banked (R68 heights/Mahler measure, R96 the log-unit lattice, and
the "short lattice point" description of a sporadic). **What I have not found banked is `ρ`** —
the reading of the knife edge as `covol(L) = vol(B)` and the sorting of the corpus's cells by
phase. If that reading is already in the ledger under another name, this note is a redescription
and should be graded as one.

Against the fixed point: §1 shows the box cannot be made a group, §2 shows it can be made a
**convex body**, and the body is a structure the fold does not act on. That is an escape from the
species — bought, so far, at a cost that grows with `n`, with one untested route left.
