# The FRI/STARK reading: folding is an RG flow, and why proximity gaps do **not** transfer

*2026-07-26. What the Conj:SA work says to the protocol side, and — the more useful direction —
what the proximity-gap literature's own techniques say back. One clean derivation (§1–2), one
practical reclassification (§3), and two honest negatives (§4) that together explain, from the
STARK side, why the last logarithm is hard. Companions: `what_math_must_be_invented.md`,
`rotation_coincidence_picture.md`, `fold_as_shortening.md`, `fri_deployment_benchmark.md`,
`ethstark_absolute_bits.md`, `multiround_union_soundness_audit.md`.*

---

## 1. Folding squares the agreement `[DERIV]`

Work in **relative agreement** `e = 1 − δ` rather than relative distance. The FRI fold sends `f` on
`μ_N` to `f'` on `μ_{N/2}` with `f'(y)` depending on `f` at **both** square roots `±x` of `y`. So
`f'` agrees with the folded codeword at `y` only if `f` agreed at both preimages:

```text
                    e  ⟼  e²          (generic error pattern) .
```

Everything follows from that one line.

**(a) Johnson is the square root of capacity.** For rate `ρ`,
```text
capacity :  δ = 1 − ρ        ⟺   e = ρ ,
Johnson  :  δ = 1 − √ρ       ⟺   e = √ρ .
```
So `e_Johnson² = ρ = e_capacity`:

> **One folding step maps the Johnson radius exactly onto the capacity radius, at every rate and
> every scale.** This is the corpus's overshoot identity `2δ_J − δ_J² = 1 − ρ`
> (`fold_as_shortening.md`) in its natural coordinate — there it looks like an algebraic accident,
> here it is `(√ρ)² = ρ`.

**(b) The whole open frontier is one RG step wide.** Define **fold-time** `t` by `e = ρ^{t/2}`.
Then `t = 1` is Johnson, `t = 2` is capacity, and the fold `e ↦ e²` is exactly `t ↦ 2t` — so the
single step `t: 1 → 2` traverses the *entire* frontier. The above-Johnson-to-capacity problem is
therefore the **interior of one folding step**, and every radius in it is a *fractional* `t`. That
reframes the open problem: it is not "a gap between two radii", it is **the width of one
renormalisation step**, and no reduction that moves by whole steps can land inside it. That is
exactly why `fold_as_shortening.md` and the shortening variants were foreclosed — they are
step-quantised and the target is sub-step.

**(c) `δ = 0` is a repelling fixed point.** `d/dδ(2δ−δ²)|_0 = 2`. Errors *amplify* under folding;
that **is** the FRI soundness mechanism, stated as a dynamical system. The fixed points are `e = 1`
(codeword, attracting) and `e = 0`.

---

## 2. Why Johnson costs exactly half the bits per query `[DERIV]`

Soundness per query scales as `log₂(1/e)`. With `e = ρ^{t/2}`:

```text
bits per query  =  log₂(1/e)  =  (t/2)·log₂(1/ρ) .
```

| radius | `t` | bits/query (at `ρ = 1/4`) |
|---|---|---|
| Johnson `δ_J = 0.5` | 1 | **1.000** |
| corpus's proved `δ* = 0.578` | 1.245 | **1.245** |
| capacity `δ_cap = 0.75` | 2 | **2.000** |

> **Capacity is exactly `2×` Johnson in bits per query — because folding squares agreement and
> Johnson is the square root of capacity.** The ledger's "½ bits/query at Johnson, full bits at
> capacity" is not an empirical ratio; it is `t = 1` versus `t = 2`.

And the corpus's proved strip is `t = 1.245`: **24.5 % of one renormalisation step past Johnson.**
That is the honest size of the arithmetic surplus, in the units the flow supplies.

---

## 3. What the Conj:SA work says to the protocol side

### 3a. The conditionality is weaker than the corpus advertises `[DERIV, see `what_math_must_be_invented.md` §0]`

Every deployment consumer tolerates `poly(n)`: T4's sole open sub-claim is *literally*
`|Γ| ≤ poly(n)`; the Lean bridge pays `< 5` bits of an 81–84 bit margin for a log; the query saving
is driven by the **radius**, not by the constant. So for a STARK reader the correct statement is
*"conditional on a polynomial bound that measurement puts at `O(1)`"*, not *"conditional on a hard
open conjecture"*. **This should be how the deployment section is phrased.**

### 3b. List size is a coincidence count `[THM, `rotation_coincidence_picture.md` §2]`

The dictionary, end to end:

| coding | arithmetic |
|---|---|
| evaluation domain `μ_n` | multiplicative grid |
| syndrome constraints (`w = 2`) | centroid + Eisenstein norm |
| a fibre of the syndrome map | a **rotation orbit about the `(1,1,1)` axis** |
| list size `Λ` | `#(orbit ∩ grid)` |
| "structured code = random code" (Katz) | the grid is in general position w.r.t. its own rotations |

Worth stating in the paper: **list-decoding above Johnson on a smooth domain is a coincidence-site
problem.** It gives the non-specialist reader a picture instead of a moment.

### 3c. The prime is a security parameter, not just a size `[MEASURED — and actionable]`

The exceptional family at `n = 32` (`{1217, 1249, 2113, 2273, 2657}`) is *classified*, and the
resultant discriminator was 5/5 predictive; `p = 7937` at `n = 64` is exceptional by **both** raw
and clustering measures (clustering `30.8`, the highest observed anywhere). Whatever the asymptotics,
the finite-`n` fact is that **two primes of the same size are not interchangeable.**

> **Concrete deliverable:** `linter/stark_lint.py` already exists and already emits verdicts backed
> by Lean theorems. A field-selection check — flag a candidate prime whose clustering ratio (not
> raw `Exc`) is anomalous — is a natural addition, and it is the only place in this corpus where
> the arithmetic reaches a user-facing artefact.
> **`[FENCE, binding]`** the exceptional families were found at `n ≤ 64` with `p ≍ n²`; deployed
> primes are `2^31`–`2^128` at `n` up to `2^24`, so this is **not** an extrapolation and must not be
> shipped as one. What is defensible is the *check*, computed at deployment parameters, not the
> transplanted list.

### 3d. Field gating

The arithmetic surplus is empty at 31-bit fields on long domains and revived on short codewords —
i.e. **M31/BabyBear-based systems cannot collect it at long domains; Goldilocks and 128-bit
extensions can.** (Numbers and the exact gating condition: `fri_deployment_benchmark.md`.) This is
a deployment-shaping consequence of the arithmetic, and it is independent of C1.

---

## 4. What the proximity-gap literature says back — one borrow, two negatives

### 4a. `[BORROW]` The degree-counting engine **is** Stepanov's method

BCIKS-style proximity gaps bound the bad parameters on an affine line by exhibiting them as the zero
set of a polynomial of controlled degree; Jo's `O(K⁶)` bad-parameter count is the same engine at the
boundary. **Stepanov's method is the same move**: construct an auxiliary polynomial vanishing to
high order on the bad set, bound the count by degree ÷ order.

This matters because of the shape constraint of `what_math_must_be_invented.md` §1: **degree
counting produces constants; estimates do not.** So the protocol literature already lives in the
one tool family that can reach our target, and the specific thing to borrow is not a theorem but a
*bookkeeping habit* — how BCIKS and Jo average their degree counts **over a family** of lines. Our
`§2c` lead needs exactly that: an averaged Stepanov over the `≈ n⁴`-member conic family, with power
saving `δ ≥ 2/9`.

### 4b. `[NEGATIVE, measured]` Our object has **no gap** — so the central technique cannot transfer

A proximity gap is a **dichotomy**: either almost all words on the line are `δ`-close, or almost
none; the intermediate regime is *empty*, because it is an algebraic set of bounded degree.

Our object has no such structure. `BRAINSTORM_2026-07-26_postmerge.md` §0.3 measures the 6th moment
as **bulk-dominated**: carried by a positive-density `≈ 37 %` of `(u,v)`, largest single value
`< 1 %`, scale-invariant in `√n` units — and the corpus banks the consequent exclusion that *no
sparse-exceptional-set argument can work*.

> **Proximity gap = a first-order transition (the order parameter jumps; intermediate states do not
> exist).**
> **Conj:SA = a law of large numbers (the bulk is Gaussian; the tail must be thin).**
>
> These are different physics. The technique that wins the first — exhibit the intermediate set as
> algebraic and show it is empty — is *provably unavailable* for the second, because the
> intermediate set here has positive density. Importing proximity-gap intuition to Conj:SA is a
> category error, and the corpus's "no glass phase" naming invites exactly that error.

### 4c. `[NEGATIVE, measured]` Correlated agreement has no analogue here

The single most powerful proximity-gap tool is **correlated agreement**: if many points of a line are
close to the code, they are close *with a common agreement set* — near-solutions are **aligned**.

The corpus measured the analogous question on our object and got the opposite answer
(`syndrome_gas_behavior_probe.md` / the pairwise probe banked in `main`): at `n = 32, m = 6`, fibre
partners are positioned relative to each other **exactly as two random `m`-subsets are** — mean
distance `4.90` vs `4.88`, at-minimum fraction `5.7 %` vs `5.73 %`, `0/800` pairs related by dilation
or automorphism. **Collisions are pairwise structureless.** So there is no correlated agreement to
exploit; the alignment that makes FRI's proof work is measurably absent.

---

## 5. The synthesis, and why the last logarithm is hard

FRI's soundness accounting is, at bottom, a **union bound** over queries and rounds. The
proximity-gap programme's achievement was to *replace* that union bound with a structural dichotomy,
which is what buys the constant-factor soundness the deployed systems rely on.

Our missing logarithm is **also** a union bound — over the `(u,v)`-plane
(`what_math_must_be_invented.md` §2: `max|S|² ≈ 2n ln p` is a Gaussian maximum over `p²` samples,
and even D2's `λ^{-6}` level-set bound leaves `log`-many equally-contributing dyadic bands).

> **FRI beat its union bound by finding a gap. We cannot, because §4b measures that there is no gap.
> Therefore the only remaining way to beat it is concentration — a sub-Gaussian tail
> `#{|S| ≥ λ√n} ≪ p²e^{−cλ²}`.**

That is the same conclusion `what_math_must_be_invented.md` §2 reached from the analytic side,
arrived at here from the protocol side by an independent route. Two independent derivations of the
same target is the strongest evidence available that the target is the right one.

---

## 6. Status

| item | tag |
|---|---|
| fold acts on relative agreement by `e ↦ e²`; Johnson `= √capacity` | **[DERIV]** |
| one fold maps Johnson exactly to capacity, every rate/scale (= the overshoot identity, in its natural coordinate) | **[DERIV]**, consistent with `fold_as_shortening.md` |
| the whole open frontier is the **interior of one RG step**; step-quantised reductions cannot land inside | **[DERIV]** — explains the shortening/fold foreclosures structurally |
| bits/query `= (t/2)log₂(1/ρ)`; capacity is exactly `2×` Johnson | **[DERIV]**, reproduces the ledger's "½ vs full bits" |
| corpus's proved strip `= 24.5 %` of one RG step past Johnson (`t = 1.245` at `ρ = 1/4`) | **[DERIV]** |
| deployment conditionality is on `poly(n)`, not on the constant | **[DERIV, `what_math_must_be_invented.md` §0]** |
| list size = coincidence count (full dictionary) | **[THM]** |
| prime-selection linter check | **[PROPOSED]**, with the no-extrapolation fence |
| proximity-gap dichotomy technique **cannot** transfer (no gap; bulk-dominated) | **[MEASURED-backed exclusion]** |
| correlated agreement has **no** analogue (pairwise structureless) | **[MEASURED]** |
| degree counting = Stepanov; borrow the *averaging over families* bookkeeping | **[DERIV]** — feeds `what_math_must_be_invented.md` §2c |
