# THE RADIAL COORDINATE: three radial/angular splittings, only one of which is live — and it turns
# the maximality gap into a BOUNDED-DEPTH computation. **First, a retraction: last round's §5.2 open
# sub-item ("sharpen `max|Res|` via Mahler measure") was already proved and closed in
# `ORCH_the_sparsity_floor.md`, which gets `a^{u/4} = 2^{446.5}` where my Theorem 21 got the weaker
# `a^{u/2} = 2^{893}`. The radial refinement I proposed as new is the banked sparsity floor, and the
# handoff's dead-end #1 — "190.5 bits short" — IS that computation.** Second, three results: **the
# field's radial part is gauge** (the coset representative and the whole odd part of `𝔽_p^*` are
# invisible to the problem); **the accident count does not see `ω`** (Galois-equivariance — which
# closes a route I myself floated last round); and **λ-depth = shell depth**, `v_λ(ζ^i−1) = 2^{v₂(i)}`,
# which identifies last round's λ-adic filtration with the fold tower's radial coordinate. Third, the
# payoff: the λ-filtration of the interior minor **terminates** on the clean cells — at `u = 16` the
# profile is `8008, 8008, 3976, 1960, 936, 440, 184, 56, 56, …`, hitting the 56 lifts exactly at depth
# 7 — so **the one open item in maximality becomes a uniform λ-depth bound**, measured `D = 2, 6, 12`
# at `u = 8, 16, 32`.
#
# **BIT-GAIN 0.0000.** No bound moves. One route is closed with proof, one of my own proposals is
# retracted as already-done, and the maximality gap changes category.

*Round output, prompted by "can the radial/angular domains move the bound?". **[P]** proved,
**[M]** measured this round. §6 lists what is not claimed.*

---

## 0. RETRACTION, first

`ORCH_the_minor_locus.md` §5.2 named a sub-item:

> *"Sharpen `max|R(X)|` from `a^{u/2}` to the truth… governed by the Mahler measure… If the true
> exponent is below 2 bits per conjugate at `u = 256`, the accident sector at the prize is empty and
> open item (A) closes outright."*

**That work is already done, and it closed the other way.** `ORCH_the_sparsity_floor.md` proves,
by exactly the Parseval-plus-AM-GM argument I was proposing:

> `|Norm(V(ζ))|² = ∏_j|V(ζ^j)|² ≤ ((2/u)Σ_j|V(ζ^j)|²)^{u/2} = m^{u/2}`, so `|Norm(V(ζ))| ≤ m^{u/4}`,

giving the threshold **`a^{u/4}`**, where my Theorem 21 gave `a^{u/2}`. Mine was weaker by a factor 2
in the exponent — `2^{893.1}` against `2^{446.5}`. And the handoff's dead-end #1, "`(u/4)·log₂m < log₂p`,
i.e. `446.5 < log₂|𝔽|`, short by 190.5 bits", is precisely the evaluation of the sharp bound at the
prize rung.

So: **the radial direction of the accident problem is closed, quantitatively, and was closed before
this round.** Theorem 21 stands as a reformulation (accidents ⟺ resultant divisibility, and the
`p > threshold` exclusion), but its numerical threshold is superseded, and §5.2's "open sub-item"
is withdrawn. I should have checked the sparsity floor note before proposing it.

## 1. Three radial/angular splittings — they are not the same, and only one is live

| where | "radial" | "angular" | status |
|---|---|---|---|
| **in the field** `𝔽_p^* ≅ μ_{2^v} × μ_m` | the odd part `μ_m` | the 2-part `μ_{2^v}` ⊇ `ℒ` | **gauge — invisible** (Thm 22) |
| **in `ℤ[ζ_u]`** | the norm `|N(X(ζ))|` (size) | which prime `𝔭 ∣ p` (embedding) | radial **closed** (§0); angular **new** (Thm 23) |
| **in the index group `ℤ/2^κ`** | the shell `v₂(i)` | the unit `i/2^{v₂(i)}` | = the fold tower = **the λ-filtration** (Thm 24) |

Conflating these is easy and costly — the first is trivial, the second is dead, the third is where
the value is. Naming them separately is most of the answer.

## 2. Theorem 22 — the field's radial part is a gauge **[P]**

**Theorem 22.** Let `ℒ = c·μ_n ⊂ 𝔽^*`. The map `x ↦ c^{−1}x` induces an `𝔽`-linear bijection
`RS[𝔽, c·μ_n, k] → RS[𝔽, μ_n, k]` (it sends `f(x)` to `f(cx)`, which has the same degree) and it is a
coordinate permutation of the evaluation vector, hence an isometry for Hamming distance. Therefore
`δ*`, `Λ(𝒞^{≡m}, δ)` and `ε_mca(𝒞, δ)` are **independent of the coset representative**.

**Consequence.** The odd part `μ_m` of `𝔽_p^*` — the entire "radial" direction of the field — enters
the problem **only** through which primes are admissible (`2^κ ∣ p − 1`). It cannot be exploited by
choosing the domain. Any proposal of the form "pick a cleverer coset / exploit where `ℒ` sits
radially in `𝔽^*`" is answered here, once, for all such proposals. Elementary, but it is the kind of
idea that recurs, and this is the one-line kill.

## 3. Theorem 23 — the accident count does not see `ω` **[P] [M]**

Write `X(z) = Σ_{j<u} x_j z^j` for `x ∈ {−1,0,1}^u`, and `acc(p, ω) = #{x` nonstructural `: X(ω) ≡ 0
(mod p)}` for `ω` a primitive `u`-th root mod `p`.

**Theorem 23.** `acc(p, ω)` is independent of `ω`.

*Proof.* Let `t ∈ (ℤ/u)^*`. The reindexing `x ↦ x∘t^{−1}` is a bijection of `{−1,0,1}^u` preserving
weight, support size, and structurality (it permutes the coefficient positions, so it maps multiples
of `Φ_u` to multiples of `Φ_u`). And `X(ω^t) = Σ_j x_j ω^{tj} = (x∘t^{−1})^{\wedge}(ω)`. So it carries
the accidents at `ω` bijectively onto the accidents at `ω^t`. Since every primitive `u`-th root mod `p`
is `ω^t` for a unique `t ∈ (ℤ/u)^*`, all counts coincide. □

**Measured [M]:** at `u = 12`, for all 25 primes `p ≡ 1 (mod 12)` in `[200, 900)` and all four
primitive roots — **identical counts in every case** (`experiments/accident_angular.py`).

### 3.1 This closes a route, and it is one I floated last round

In the previous round I raised existence-by-averaging: *the construction gets to choose the field and
the generator, so a first-moment argument could exhibit a good one without proving equidistribution.*

**The `ω` half of that is worthless.** Every primitive root gives the identical count, so averaging
over `ω` is averaging a constant. There is no lucky generator. The only genuinely free parameter is
`p` itself, and averaging over `p` runs into §0's closed radial bound. I am recording this against my
own suggestion rather than letting it sit in the brainstorm pile.

### 3.2 An exact identity, replacing the character sum

Summing Theorem 23 over the `φ(u)` primitive roots:

> `φ(u)·acc(p) = Σ_{x nonstructural} deg gcd(X mod p, Φ_u mod p)`.

The right side has no oscillation in it at all — it is a degree count. That is the cleanest statement
of the accident count I have, and it is where any future attempt should start.

### 3.3 What Theorem 23 does **not** give — stated so it is not banked twice

Galois moves `ω`, so it does **not** act on the accident set at a *fixed* `ω`. Composing it with the
banked `μ_u` translation action gives a group of order `u·φ(u)` acting on pairs `(x, ω)`, but

`#orbits ≥ φ(u)·acc(p) / (u·φ(u)) = acc(p)/u`,

which is exactly the compression `μ_u` already supplied. **No additional orbit-count gain.** The
`2^{93.80}` heuristic class count does not improve.

## 4. Theorem 24 — λ-depth *is* shell depth **[P] [M]**

**Theorem 24.** In `ℤ[ζ_u]` with `λ = 1 − ζ`: `v_λ(ζ^i − 1) = 2^{v₂(i)}` for `1 ≤ i < u`.

*Proof.* If `v₂(i) = j` then `ζ^i` is a primitive `2^{κ−j}`-th root, so `ζ^i − 1` is an associate of
the uniformiser of `ℚ(ζ_{2^{κ−j}})`, whose ramification index in `ℚ(ζ_u)` is `2^j`. □
Verified at `u = 8, 16, 32, 64`, every `i`, no exceptions **[M]**.

**So the λ-adic filtration of `ORCH_the_minor_locus.md` Theorem 20 IS the radial shell filtration of
the fold tower**, reindexed: shell `j` sits at λ-depth `2^j`. The two structures the program had been
developing separately — the tower's `v₂` shells and this round's λ-layers — are one object.

**Corollary 24.1 (the radial reading of the λ² layer).** `T(A) = Σ_{i∈A} i ≡ |A_0| (mod 2)`, where
`A_0` is the odd-index shell. So Theorem 20's condition "`T(A)` even" says exactly:

> **the odd shell of `A` has even size.**

Verified identically over all 8008 subsets at `u = 16, a = 6` **[M]**. This is what the second λ-layer
"sees" radially — and it is the shell-0 statement, as Theorem 24 predicts (`λ`-depth 1 and 2 straddle
shells 0 and 1).

## 5. The payoff — the maximality gap becomes a bounded-depth computation **[M]**

`ORCH_the_minor_locus.md` left exactly one gap: proving `𝒱_{i,k} = {lifts}` for the `i − k = 2`
family. Measure the λ-valuation profile of the minor, `S_t = {A : v_λ(W_{i,k}) ≥ t}`, at `u = 16`,
`a = 6` (8008 subsets, 56 lifts):

| `t` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | **7** | 8 | … |
|---|---|---|---|---|---|---|---|---|---|---|
| `|S_t|`, cells (2,0), (4,2), (6,4) | 8008 | 8008 | 3976 | 1960 | 936 | 440 | 184 | **56** | 56 | 56 |
| `|S_t|`, dirty cell (4,0) | 8008 | 8008 | 8008 | 8008 | 4872 | 3080 | 2312 | 1256 | 1256 | … (→296) |

**On the clean cells the filtration terminates: at depth 7 it has already reached the exact locus, the
56 lifts, and never moves again.** Each layer is close to a single `𝔽₂`-linear condition — the ratios
are `0.50, 0.49, 0.48, 0.47, 0.42, 0.30`. The dirty cells behave completely differently: the
filtration is still descending at depth 12.

So define `D(u) :=` the largest λ-valuation of `W_{k+2,k}` over **non-lift** subsets. Then
`v_λ(W) > D(u) ⟹ W = 0`, and the clean-locus claim follows from a uniform bound on `D`. Measured
**[M]**:

| `u` | `κ = log₂u` | cells checked | locus = lifts? | **`D(u)`** | trivial ceiling `u/2 − 1` |
|---|---|---|---|---|---|
| 8 | 3 | (2,0) | yes | **2** | 3 |
| 16 | 4 | (2,0),(3,1),(4,2) at `a=4`; (2,0),(4,2),(6,4) at `a=6` | yes (all six) | **6** | 7 |
| 32 | 5 | (2,0),(4,2) at `a=4` | yes | **12** | 15 |

`2, 6, 12` fits `D = (κ−1)(κ−2)`, which at the prize rung `u = 256` predicts **`D = 42`** against a
trivial ceiling of 127.

**This changes the category of the open problem.** The `i−k=2` clean-locus claim was a rigidity
question with no handle — last round it reduced to `p_3 = p_1³` and a modulus bound falling short of
Kronecker by `6^{1/3}`. It is now: *prove `v_λ(W_{k+2,k}) ≤ D` on non-lifts*, a **radial, finite-depth,
`𝔽₂`-linear-layer** statement of exactly the kind Theorem 20 already proves at depths 1 and 2. That is
the shape of a proof, and it is the answer to "can the radial geometry help": **not on the bound, but
on this.**

**Hypothesis that must be carried:** `a` even. At `u = 8, a = 3` the clean-locus claim is false — there
are no lifts at all and the locus is nonempty (`D = 4` there, and `𝒱_{2,0} ≠ {lifts}`) **[M]**. At
level 2 `a = u/2 − 2` is even, so the hypothesis holds where we need it, but it is not decorative.

## 6. Standing

**BIT-GAIN 0.0000.** `δ*` does not move, `Λ_max` does not move, the accident class count does not
improve, and no open item closes.

**Owned:** the retraction in §0 — I proposed as a new sub-item a Mahler-measure sharpening that the
program had already proved, in a form 446.5 bits stronger than the one I derived, and whose evaluation
is the handoff's own dead-end #1; and the withdrawal in §3.1 of my own choose-the-generator idea from
the previous round.

**Proved [P]:** Theorem 22 (coset representative is a gauge); Theorem 23 (accident count independent
of `ω`) and the identity in §3.2; Theorem 24 (`v_λ(ζ^i−1) = 2^{v₂(i)}`) and Corollary 24.1.

**Measured [M], not proved:** the Galois-equivariance instances (25 primes × 4 roots, `u = 12`); the
λ-profiles and the values `D = 2, 6, 12`; the shell reading of `T(A)`.

**Not claimed:**
- **the formula `D(u) = (κ−1)(κ−2)`** — three data points and a fit, nothing more. `D = 42` at the
  prize rung is an extrapolation, not a result, and the clean-locus claim is **still open**;
- that a uniform `D` bound is provable, only that it is the right target;
- that the radial direction moves any bound — §0 and §2 say it does not, and §3.3 says the angular
  symmetry does not compress the orbit count either;
- anything about thin-subgroup equidistribution, which is untouched and open.

**Method note.** This round's most useful output is negative and self-directed: two of my own recent
proposals were killed, one by a note the program wrote earlier and one by a two-line symmetry
argument. The check that found the first was reading `ORCH_the_sparsity_floor.md` before writing, not
after — which is the discipline the environment hazard in the handoff §0 already demanded for a
different reason.
