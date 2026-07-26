# What is not blocked — with a correction to my own accounting, and one measurement that picks the lead

*2026-07-26. Answers "what technique isn't blocked yet?" after nine routes have been closed. First a
correction: **I have been quoting the wrong state of the art.** Then the three families that survive
all four constraints, and a measurement that makes one of them concrete.*

---

## 0. Correction: the exponent gap is `n^{2/3}`, not `n` `[CORRECTS my own framing]`

`THE_OBJECT_AND_THE_GAP.md` §2 says "the gap is exactly one factor of `n`", comparing the trivial
`h(z) ⩽ n` bound (`Exc = O(n⁴)`) against the target `O(n³)`. **That is the gap for routes to a
constant, not the gap in the exponent.** The pointwise Corvaja–Zannier bound gives
`h(z) ≪ |G|^{2/3} = n^{2/3}`, hence

```text
     Exc  ⩽  (max h)·(Σ h)  ≪  n^{2/3}·n³  =  n^{11/3}          (GAP_LEDGER M7, still UNBANKED)
     target                                   n³
     exponent gap                             n^{2/3}
```

`n^{11/3}` also beats the published general-set exponent `n^{35/9}` on our object. **It is short, it
is free, and it has been sitting unbanked all session.** Every "nine routes stop at `n⁴`" statement
should be read as *nine routes to a constant*; the exponent has been at `n^{11/3}` throughout.

---

## 1. The four constraints, restated

Any surviving technique must: **(C1)** produce a constant — degree/order counting, a positivity
certificate, or a contracting recursion; **(C2)** not be a classification; **(C3)** use `n = 2^v`,
not just `n` large; **(C4)** distinguish `μ_n` from an interval.

C4 is the newest and the most discriminating, and it points at what `μ_n` has that `[1,N]` lacks:
**`μ_n` is multiplicatively closed.** That is the only structural difference, and the `ℤ` logarithm is
precisely a divisor-function effect that multiplicative rigidity should kill.

---

## 2. Family A — sum–product / subgroup energy `[UNBLOCKED; exponents, not constants]`

The one family that satisfies **C4 by construction**: sum–product says a set cannot have both perfect
multiplicative and perfect additive structure, and `μ_n` has *maximal* multiplicative energy
(`E^×(μ_n) = n³`) while an interval has none. Concretely this is the line that could push the
pointwise `θ` below `2/3` for our conic, improving `n^{11/3}`.

| | |
|---|---|
| satisfies | C2 ✓, C4 ✓ (by construction), C3 ~ (subgroup bounds are `n`-uniform) |
| fails | **C1** — sum–product yields exponents, never constants |
| verdict | **the only route with a live prospect of a better exponent**, and it cannot close |

`[ACTION]` Heath-Brown–Konyagin, Konyagin, Shkredov, Rudnev–Shkredov energy bounds applied to our
*specific* conic rather than to general subgroup equations. Prior: moderate for `n^{3+θ}` with
`θ < 2/3`; nil for a constant.

---

## 3. Family B — `p`-adic and 2-adic valuation methods `[UNBLOCKED; the best fit]`

This is the only family aimed at **valuations** rather than sizes, and
`depletion_refuted_mahler_is_the_wrong_invariant.md` established that sizes are exactly the wrong
invariant: divisibility by `p` is a factorisation event, uncorrelated with magnitude.

**And it satisfies C3 by construction.** In `ℤ[ζ_{2^v}]` the prime 2 is totally ramified,
`(2) = (λ)^{φ(n)}` with `λ = 1−ζ`, and

```text
     v_λ( ζ^k − 1 )  =  2^{v₂(k)}          — a clean formula depending only on the 2-adic valuation
                                             of the exponent.  This exists ONLY for n = 2^v.
```

### 3a. The measurement that makes it concrete `[MEASURED — striking]`

For **every** collision pair over full windows, `gcd(Res(Φ_n,f), Res(Φ_{n/2},f)) = 2^a · p · (odd
cofactor)`:

| `n` | pairs | `v₂` of `gcd/p` | odd cofactor of `gcd/p` | fraction `= 1` |
|---|---|---|---|---|
| 16 | 24 | `{5: 16, 8: 8}` | `{1: 24}` | **100 %** |
| 32 | 320 | `{2:32, 3:32, 9:192, 10:64}` | `{1: 288, 97: 32}` | **90 %** |

> ### `[MEASURED]` **The gcd of the two adjacent cyclotomic resultants is `2^a · p` on the nose.**
> The entire odd part *is* the collision prime. A priori `|Res(Φ_n,f)| ⩽ 6^{n/2}` — an integer with
> up to `n log 6 / (2 log n)` prime factors — yet beyond powers of 2 the two resultants share
> **exactly one prime**, and that prime is the one causing the collision. The single exception
> (cofactor 97, at 32 of 320 pairs — one dilation orbit) is itself a small prime, not a large one.
>
> And `v₂` is **highly quantised** (`{5,8}`, `{2,3,9,10}`) — the signature of a 2-adic Newton polygon
> determined by the exponent structure of `f`.

### 3b. What this makes into a target

> **Conjecture (coprimality of adjacent cyclotomic resultants).** For a 6-sparse `±1` polynomial `f`
> with `f(1) = 0`, `gcd(Res(Φ_{2^v}, f), Res(Φ_{2^{v−1}}, f))` has `O(1)` odd prime factors.

If true, each `f` contributes `O(1)` window primes, and the window sum becomes a count over `f` of a
purely 2-adic quantity plus a bounded odd defect. **The 2-adic half is computable in closed form
(Newton polygon); the odd half is the residue.** That is the cleanest decomposition of the problem
found today, and unlike the Mahler route it is about factorisation, which is what the data says
matters.

`[HONEST]` This is not yet a proof strategy — it converts one unknown into another. But it is the
only remaining framing where (i) the tool is exactly 2-adic, hence `2^v`-specific, (ii) the target is
a factorisation statement rather than a size statement, and (iii) there is a strong, clean, measured
regularity to explain. **Nearest literature, unswept:** Newton polygons of sparse polynomials over
`ℚ_p`, the adelic tau conjecture line (Rojas), and `p`-adic root-counting for fewnomials.

---

## 4. Family C — theorems that would work and do not exist `[NAMED, unblocked because untried]`

1. **Point–line incidences with slopes restricted to a subgroup translate**
   (`rudnev_applied…` §4). The honest statement of what incidence geometry would need.
2. **An `O(1)` bound on `|C ∩ μ_{2^v}²|` for the Eisenstein conic family** — i.e. `θ = 0` for
   `n = 2^v`. False uniformly in `n` (the `ω`-construction), open in our regime, and equivalent to
   `h_max = O(1)`.
3. **A contracting recursion.** C1 permits one, and none has been found. Note *why*: the fold sends
   `n → n/2` at fixed `p`, so `c = p/n² → 4c` — **one fold leaves the window**. There is no tower to
   recurse down. That is a structural obstruction to the whole recursion family, and it is worth
   recording as such.

---

## 5. What is blocked, for the record

| route | blocked by |
|---|---|
| pointwise CZ/KSV | `θ = 0` false uniformly in `n` |
| averaged Stepanov (VM) | coset cap `h ⩽ (p−1)/\|G\| ≈ n` |
| classification / mod-`p` Lam–Leung | no Northcott ⟹ no rigidity, in principle |
| height / Mahler / Kraft / Lehmer | size uncorrelated with divisibility (measured); Lehmer has the wrong sign |
| Littlewood–Offord | vacuous at fixed `k = 6` |
| tower martingale | ignition increment `2 log n` |
| universal hashing | dimension count: 2 moment rows, `R₃` needs 3 |
| fold descent | `Exc ⩽ 64·A(n/2) = O(n⁴)`, the trivial bound |
| Delsarte / Cohn–Elkies majorant | supplies no information; the log is a Gaussian max over `p²` frequencies |
| incidence geometry / Rudnev | the incidence quantity is a double count, arithmetic-free |
| Pila–Zannier, Bilu, Beukers–Smyth | need Galois orbits or archimedean heights; `μ_n ⊂ F_p` has neither |

---

## 6. Status

| item | tag |
|---|---|
| **the exponent state of the art is `n^{11/3}`; the exponent gap is `n^{2/3}`** | **[CORRECTS my own framing]** |
| M7 (`n^{11/3}`, beating the published `n^{35/9}`) is still unbanked | **[ACTION — free]** |
| **A: sum–product / subgroup energy — satisfies C4 by construction; exponents only** | **[UNBLOCKED]** |
| **B: `p`-adic / 2-adic valuation — satisfies C3 by construction; aimed at factorisation** | **[UNBLOCKED — best fit]** |
| `v_λ(ζ^k−1) = 2^{v₂(k)}` in `ℤ[ζ_{2^v}]` — a `2^v`-only tool | **[DERIV]** |
| **`gcd(Res(Φ_n,f), Res(Φ_{n/2},f)) = 2^a·p` — odd cofactor 1 in 100 % / 90 % of all collision pairs** | **[MEASURED — striking]** |
| `v₂` is quantised (`{5,8}`, `{2,3,9,10}`) — a Newton-polygon signature | **[MEASURED]** |
| **one fold leaves the window (`c → 4c`) ⟹ no recursion tower exists** | **[DERIV — blocks the whole recursion family]** |
| C: restricted-slope incidences; `θ = 0` for `n = 2^v` | **[NAMED, nonexistent]** |
