# THE ANALYTIC SKELETON: one formula for every instance —
# **`δ*_𝒞 = 1 − ρ − H(ρ)/min(log₂|𝔽|, 2·log₂(ε*|𝔽|))`**, quantized to the dyadic grid.
# It reproduces all four prize rates, is **independent of `n` and `k` separately**, and exhibits the
# prize as sitting exactly on a **phase boundary** at `ε* = |𝔽|^{−1/2}`. The exact construction curve
# `L(u) = u/2 − 1 − ½log₂(πu/4)` reproduces the banked `123.18` and `250.67` to two decimals. The
# arithmetic (`X_p`, sporadics) is **not the object — it is the error term of this formula.**

*The critique is accepted: the program had drifted into one instance's arithmetic. This round
rebuilds the statement as equations in `(ρ, ε*, |𝔽|)` with `n` appearing only through a quantization.
**[verify]** marks hand arithmetic; one small discrepancy against a banked constant is flagged rather
than smoothed.*

---

## 1. THE MASTER FORMULA

Two ceilings on `δ*`, both derived earlier this session, both now written as equations rather than
numbers. Write `Q := log₂|𝔽|`, `β := log₂(ε*|𝔽|)` (the budget exponent), and let `Δ := 1 − ρ − δ` be
the **distance to capacity**.

- **Annealed ceiling** (`Λ ≥ E_f`, max ≥ mean): `n[H(δ) − Δ·Q] ≤ β` forces, near capacity where
  `H(δ) → H(ρ)`, **`Δ ≥ H(ρ)/Q`.**
- **Construction ceiling** (coset family at index `u`, `Δ = 1/u`, `log₂Λ_u ≈ (u/2)H(ρ)`): budget
  `(u/2)H(ρ) ≤ β` forces **`Δ ≥ H(ρ)/(2β)`.**

Hence

> **`δ*_𝒞 = 1 − ρ − H(ρ)/min(Q, 2β)`**, with `1/Δ` **quantized down to the dyadic grid** (the
> evaluation domain is a `2`-power subgroup, so only dyadic `u` occur):
> **`u* = 2^{⌊log₂(min(Q,2β)/H(ρ))⌋}`, `δ*_𝒞 = 1 − ρ − 1/u*`.**

**All four prize rates from the one formula** (`Q = 256`, `β = 128`, so `min = 256`): **[verify]**

| `ρ` | `H(ρ)` | `256/H(ρ)` | `u*` | `δ*_𝒞 = 1−ρ−1/u*` |
|---|---|---|---|---|
| `1/2` | `1.000000` | `256.00` | `256` | **`0.49609375`** |
| `1/4` | `0.811278` | `315.55` | `256` | `0.74609375` |
| `1/8` | `0.543564` | `470.96` | `256` | `0.87109375` |
| `1/16` | `0.337290` | `759.13` | `512` | `0.935546875` |

> **`n` and `k` do not appear.** `δ*` depends only on the rate, the budget, and the field — `n` enters
> *only* by having to contain the dyadic subgroup (`u* ∣ n`). **Prediction, sharp and checkable:
> `δ*_𝒞` is the same for `n = 2^{10}` and `n = 2^{20}` at fixed `ρ, ε*, |𝔽|`.** The paper asks for
> `δ*_𝒞` "for every choice of `𝔽, ℒ, k`"; if this is right, the answer is a function of three
> numbers, not of the code.

## 2. The exact construction curve

Leading order is not enough to check against banked values, so with the Stirling correction (and at
`ρ = 1/2`, where `H'(1/2) = 0` kills the first-order term):

> **`log₂ Λ_u = u/2 − 1 − ½log₂(πu/4)`.**

| `u` | formula | banked |
|---|---|---|
| `256` | `128 − 1 − 3.826 = ` **`123.17`** | `123.18` ✓ |
| `512` | `256 − 1 − 4.326 = ` **`250.67`** | `250.67` ✓ |

**[verify]** Two independently banked constants reproduced by one closed form.

> **RESOLVED by exact computation (`EXPT_the_two_sided_lp_collapses.md` §11), and against my own
> diagnosis.** Stirling gives `u_c = 265.7052`; **exact binomials give `265.7106`** — a shift of
> `0.0054`, not `2.4`. **Stirling was right; the banked `268` is simply wrong** (`log₂C(133,67) =
> 129.1385`, i.e. `1.14` bits over budget, so `268` is not the crossing under either method). My
> guess that "the `2.4` gap wants the exact binomial" is refuted. **Corrected constant:
> `u_c = 265.711`.** Nothing downstream moves — both floor to the dyadic `256`.
> Spot checks, exact: `log₂C(127,64) = 123.1714` (banked `123.18`), `log₂C(255,128) = 250.6728`
> (banked `250.67`). ✓

## 3. The master conjecture, as an equation

> **`log₂ Λ_𝒞(δ) = max( n[H(δ) − (1−ρ−δ)Q] , H(ρ)/(2(1−ρ−δ)) , 0 ) + o(n)`**
>
> — the list exponent is the larger of the **annealed** exponent and the **construction** exponent.

This is the corpus's self-averaging/"no glass phase" hypothesis (C1) written as a formula instead of
a slogan: *the truth equals the max of the typical and the structured.* It is one equation, it covers
every `(ρ, δ, Q, n)`, and `δ*` is where it crosses `β`. **Scope:** stated for `δ` near capacity where
the coset family is active; near the Johnson radius the construction term degenerates (`u` small) and
the conjecture says nothing useful.

## 4. THE PHASE DIAGRAM — and the prize sits on the boundary

The two ceilings exchange dominance:

> `H(ρ)/Q ≷ H(ρ)/(2β)` ⟺ `2β ≷ Q` ⟺ **`ε* ≷ |𝔽|^{−1/2}`.**

| regime | binding ceiling | the enemy is |
|---|---|---|
| `ε* > \|𝔽\|^{−1/2}` | annealed | **random** received words |
| `ε* < \|𝔽\|^{−1/2}` | construction | **structured** (coset) words |
| `ε* = \|𝔽\|^{−1/2}` | both, equal | **the transition** |

And the prize's parameters are `ε* = 2^{−128}`, `|𝔽| = 2^{256}` — **exactly `|𝔽|^{−1/2}`, the budget
being precisely the birthday bound `√|𝔽|`.**

> **The prize is posed at the phase boundary.** That is why both a random word and the coset word
> matter at `δ*` and neither dominates; why the corpus's square-root/rate-½ motif keeps recurring;
> and why the problem is hard — at a transition, *both* mechanisms must be controlled, and neither
> can be neglected as lower-order. Off the boundary the problem would be much easier in either
> direction.

## 5. Repositioning the arithmetic

This is the part of the critique that bites hardest, and it is right.

> **`X_p`, sporadic primes, the cyclotomic unit `ε_p`, the power saving `θ = 0.188` — none of these
> are the object. They are the ERROR TERM of §3's formula:** the amount by which the truth can exceed
> `max(annealed, construction)`. The analytic skeleton is the main term; the arithmetic is the
> remainder estimate.

That reordering changes what a proof looks like. It is not "bound `X_p` for every prime and then
assemble a `δ*`". It is:

1. **Main term** — establish §3's formula as an upper bound with an explicit remainder. Analytic:
   entropy, capacity, the two competing exponents.
2. **Remainder** — show the remainder cannot reach `β − max(...) = 4.82` bits at the prize point.
   *This* is where `X_p` lives, and it is one bounded quantity in one place, not the subject.
3. **Quantization** — the dyadic floor, from the smoothness of `ℒ`.

Steps 1 and 3 are general and analytic. Step 2 is arithmetic and is the only step that needs a prime
in it. **The program has been doing step 2 first, without step 1 written down.** It is written down
now.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. The statement is rebuilt as equations.

Owned this round: the **master formula** `δ* = 1 − ρ − H(ρ)/min(Q, 2β)` with dyadic quantization,
reproducing all four prize rates and showing **`δ*` is independent of `n` and `k`** — a sharp,
checkable prediction; the **exact construction curve** `u/2 − 1 − ½log₂(πu/4)`, reproducing the banked
`123.18` and `250.67`, with the `u_c` discrepancy flagged; the **master conjecture** as a single
equation for `log₂Λ(δ)` covering all parameters; the **phase diagram** with `ε* = |𝔽|^{−1/2}` as the
transition and the observation that **the prize is posed exactly on it**; and the **repositioning of
the arithmetic as the remainder term** of an analytic main term, with the three-step proof shape that
follows.

**Not claimed:** the master conjecture (it is C1, the program's standing open hypothesis, now merely
written properly); the `n`-independence beyond the two ceilings (both are `n`-free as radii, but the
*remainder* may not be); the `[verify]` arithmetic; and the `u_c` reconciliation.

**Delegated (opus experimentalist, appended to its live batch — no interruption, and per standing
rule no Fable at any tier):** test the `n`-independence prediction directly — compute `δ*` (or the
best available bracket) at `n = 2^{10}, 2^{12}, 2^{14}` with `ρ = 1/2` and matched `(ε*, |𝔽|)`, and
report whether the dyadic `u*` and hence `δ*` are invariant. **That is a test of the analytic skeleton
itself, and it does not require the prize's field size** — matched smaller `(ε*, |𝔽|)` pairs on the
same phase boundary `ε* = |𝔽|^{−1/2}` will do, which makes it computationally reachable.
