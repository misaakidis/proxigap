# The ghost dichotomy — a geometric reductio that closes in char 0, and its single failure point

*2026-07-26. Answering directly: is there a proof of the form "a ghost must behave like *this*, and
*that* contradicts the geometry"? **Yes — and it is complete in characteristic 0, in five lines, using
only circle geometry.** Mod `p` exactly one of its three ingredients dies, and which one is
identifiable and quantifiable. Script: `experiments/ghost_dichotomy.py`. Companions:
`torsion_coset_formulation.md` (Prop D), `ultrametric_lattice_harmonic.md`,
`exc_as_a_newton_fibre_count.md`.*

---

## 0. Definitions

A **ghost** is a collision: distinct 3-multisets `A ≠ B ⊂ μ_n` with

```text
e₁(A) = e₁(B) ,        e₂(A) = e₂(B) .
```

Since `−1 ∈ μ_n` for `n = 2^v`, the first condition says the six signed terms
`ζ^{a₁},ζ^{a₂},ζ^{a₃},−ζ^{b₁},−ζ^{b₂},−ζ^{b₃}` are **six elements of `μ_n` summing to zero**.

---

## 1. The dichotomy — characteristic-free `[THM]`

> **(G1) Ghosts are disjoint.** If `A ∩ B ≠ ∅`, delete a shared element. The remaining
> 2-multisets have equal `e₁` and equal `e₂`; but a monic quadratic `X² − e₁X + e₂` is *determined*
> by its coefficients, so they are equal, forcing `A = B`. ∎

> **(G2) Ghosts are not both antipodal-type.** Call `T` *antipodal-type* if `T = {u, −u, s}`. Then
> `e₁(T) = s` and `e₂(T) = u(−u) + s(u−u) = −u²`. If `A = {u,−u,s}` and `B = {v,−v,t}` are both
> antipodal-type ghosts then `s = t` and `u² = v²`, so `v = ±u` and `B = A`. ∎

Both proofs use only "a quadratic is determined by two coefficients" — the `k=2` rigidity, which is
the line/conic fact and holds for every odd `p` as well as over `ℂ`.

`[VERIFIED]` on **every** window prime at `n = 16, 32, 64`: zero ghosts sharing an element, zero
ghosts with both sides antipodal-type. (Ghosts with *exactly one* antipodal side do occur — 32 of 64
at `p=1217`, 256 of 1088 at `p=7937`.)

---

## 2. The reductio closes in characteristic 0 `[THM]`

> **(G3) Circle geometry.** For `n = 2^v`, every vanishing sum of `n`-th roots of unity decomposes
> into **antipodal pairs** (`G1`/Lam–Leung: the minimal vanishing sum has length 2). So the six terms
> above split into three pairs, each summing to `0`. Each pair is either
>
> - **(i)** `ζ^{a_i} + (−ζ^{b_j}) = 0`, i.e. `a_i = b_j` — then `A` meets `B`, contradicting **(G1)**; or
> - **(ii)** an antipodal pair *inside* `A` (and then, by counting, also inside `B`) — so both are
>   antipodal-type, contradicting **(G2)**.
>
> Either way, contradiction. **Hence there are no characteristic-0 ghosts.** ∎

That is Proposition D / Thm L, proved purely geometrically: *ghosts would have to cancel in antipodal
pairs on the circle, and antipodal cancellation is incompatible with both invariants matching.*

### Verification, and why both conditions are needed `[VERIFIED]`

| `n` | 6-term vanishing multisets | all antipodal? | `C(n/2+2,3)` | equal-`e₁`-only ghosts | all antipodal-type? | ghosts (both conditions) |
|---|---|---|---|---|---|---|
| 8 | 20 | yes | 20 | 48 | yes | **0** |
| 16 | 120 | yes | 120 | 448 | yes | **0** |
| 32 | 816 | yes | 816 | 3840 | yes | **0** |

Two readings:

- The vanishing-multiset count is *exactly* `C(n/2+2,3)` — choosing a 3-multiset of antipodal pairs
  from the `n/2` available. The classification is exhaustive, with nothing left over.
- **Each condition does a specific job.** With `e₁` alone there *are* char-0 ghosts (48, 448, 3840) and
  they are **exactly** the antipodal-type triples — case (ii), realised. The second condition
  `e₂ = −u²` is what removes them. So the reductio genuinely needs both, and `k=3` is the first case
  where the two conditions leave a free coefficient `e₃`.

---

## 3. Where it fails mod `p` — precisely one ingredient `[MEASURED]`

`(G1)` and `(G2)` survive verbatim. **`(G3)` does not:** the antipodal classification is a
characteristic-0 theorem, and in the completely-split case `n | p−1` there is no weight obstruction
(Lam–Leung mod `p`; `lit_sweep32` records that the classification fails exactly in the split case).

Counting six-term vanishing multisets of `μ_n`:

| `n` | `p` | condensate `C(n/2+2,3)` | measured mod `p` | gas `C(n+5,6)/p` | condensate + gas |
|---|---|---|---|---|---|
| 16 | 257 | 120 | 408 | 211 | 331 |
| 16 | 337 | 120 | 312 | 161 | 281 |
| 32 | 1153 | 816 | 2544 | 2016 | 2832 |
| 32 | 1217 | 816 | 2800 | 1910 | 2726 |

```text
char 0 :  only the CONDENSATE, O(n³), and the classification is exhaustive.
mod p  :  condensate + accidental GAS ≈ C(n+5,6)/p = O(n⁴)  — the gas dominates.
```

> **The reductio loses its finiteness exactly at the classification step.** That is the precise
> content of the corpus's "all collisions are accidental": a mod-`p` ghost is a gas member, not a
> condensate member.

---

## 4. What this gives, and what it does not

**Gives.**

1. A complete, five-line, purely geometric proof of char-0 vacuity — the reductio in the requested
   shape, with the contradicted geometry named (antipodal cancellation on the `2^v`-th root system).
2. **Two facts that are free in any attack**, since they hold mod `p`:
   `[THM]` **Corollary.** Ghosts are disjoint, and among any three pairwise-colliding triples **at
   most one is antipodal-type** (apply (G2) to each pair). This is a free constraint on the `h ≥ 3`
   configurations that Theorem H_dist must exclude.
3. A sharp localisation: only the vanishing-sum *classification* fails mod `p`, and the failure is
   quantified as condensate `O(n³)` → condensate + gas `O(n⁴)`.

**Does not give.** Conj:SA. A repair of (G3) would need a mod-`p` classification thin enough that
only `O(n³)` of the `≈ n⁴` gas members also satisfy the frequency-2 condition — which **is** Conj:SA
(equivalently Formula 11 branch (ii)). So there is no shortcut here, and I do not claim one.

`[HONEST SCOPE]` The value is diagnostic: it shows the reductio is not merely unavailable but fails at
one identified step, which rules out looking for a cleverer version of the *same* argument, and it
banks two free structural constraints.

---

## 5. Status

| item | tag |
|---|---|
| (G1) ghosts are disjoint | **[THM]** char-free; verified all window primes `n ≤ 64` |
| (G2) not both antipodal-type | **[THM]** char-free; verified all window primes `n ≤ 64` |
| (G3) antipodal classification ⇒ no char-0 ghosts | **[THM]** char-0 only |
| 6-term vanishing multisets `= C(n/2+2,3)`, all antipodal | **[VERIFIED]** `n = 8,16,32` exhaustive |
| equal-`e₁`-only char-0 ghosts are exactly the antipodal triples | **[VERIFIED]** `n = 8,16,32` |
| Corollary: among three pairwise-colliding triples, ≤1 is antipodal-type | **[THM]** free for H_dist |
| mod-`p` failure localised to (G3); condensate `O(n³)` + gas `O(n⁴)` | **[MEASURED]** 4 `(n,p)` |
| a repair of (G3) ⟺ Conj:SA | **[OPEN]** no shortcut |

**Script.**

```text
python3 experiments/ghost_dichotomy.py char0     # classification + Prop D, exhaustive
python3 experiments/ghost_dichotomy.py modp      # (G1),(G2) on all window primes
python3 experiments/ghost_dichotomy.py failure   # condensate vs gas
```
