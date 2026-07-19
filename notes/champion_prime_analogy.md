# The champion-prime analogy: apt for one component, wrong for the other

*2026-07-19. I invoked "champion primes" loosely in `targetE_spikes_are_a_tail.md`
§2 as the model for our spike primes. Checking it properly: the analogy is right
about one of the two components in `targetE_tail_law.md` §4 and wrong about the
other, and the distinction explains why Target E is hard.*

---

## 1. The definitions, checked

For `E/ℚ` and a prime `p` of good reduction, `a_p = p + 1 − #E(𝔽_p)`, with
Hasse's `|a_p| ≤ 2√p`. Then:

- **champion prime**: `a_p = −⌊2√p⌋` — `#E(𝔽_p)` as **large** as Hasse permits;
- **trailing prime**: `a_p = +⌊2√p⌋` — as **small** as permitted;
- **extremal prime**: `|a_p| = ⌊2√p⌋`, i.e. either of the above.

My earlier usage was imprecise (I used "champion" for the general extremal
notion). Counting results exist for both the CM and non-CM cases; the point is
that the literature asks **how often**, never **which**.

## 2. What the analogy gets right

1. **Both are point-count error terms.** `a_p` for `#E(𝔽_p)`; `excess(p,s)` for
   `R_3(𝔽_p)`.
2. **No congruence characterisation of the extreme primes.** For elliptic curves
   this is the settled view — extremality is governed by an equidistribution law,
   and "which `p`" is simply the wrong question. Our H1–H4 in
   `targetEprime.md`/`targetE_p5857.py` failed for exactly this reason.
3. **The right question is frequency, not identity.** That is what redirected
   this work from "what is special about 5857" to a tail law, which was the
   productive move.

## 3. What it gets wrong — the main term does not grow

The decisive structural difference:

| | elliptic curves | our `R_3`, at **fixed `s`** |
|---|---|---|
| main term | `p + 1` — **grows with `p`** | `D_3(s) = 6s³` — **independent of `p`** |
| error scale | `√p`, growing | none; `excess → 0` as `p → ∞` |
| ceiling | **Hasse `2√p`, a theorem** | none available |

At fixed `s`, `R_3(𝔽_p) → R_3(ℂ)` and the excess vanishes for all but finitely
many `p` (`route1_character_attack.md` §2). There is no fluctuation around a
growing main term at all — the excess is a **degeneration**: finitely many
nonzero algebraic numbers in `ℤ[ζ_s]` happening to fall into `𝔭`.

**My own band data shows precisely this signature.** A Weil-type error would grow
with `p`; the observed count per dyadic band is flat (`26, 55, 20, 22, 25, 22` at
`s=64`) and the sizes do not grow. **Flat-per-band is the divisibility
signature, not the Sato–Tate one.**

So for that component the right analogues are not champion primes but:

- primes dividing a fixed finite set of nonzero algebraic integers;
- **Serre's exceptional primes** — for non-CM `E/ℚ` the mod-`ℓ` representation is
  surjective for all but finitely many `ℓ`: a *finite exceptional set*, not an
  equidistribution tail;
- Zsygmondy/Wieferich-type divisibility questions.

## 4. The synthesis: each analogy owns one component

`targetE_tail_law.md` §4 measured two components, and they map onto the two
analogies exactly:

| component | dominant when | analogy | why |
|---|---|---|---|
| **birthday**, `Poisson(s^5/36p²)` | `p ≈ s²` (**the prize point**) | **champion primes / Sato–Tate** — apt | at `s ≈ √p` the main term `6s³ ≈ 6p^{3/2}` *does* grow with `p`, so this genuinely is fluctuation around a growing main term |
| **algebraic**, `𝔭 \| (x,y)` | `p ≫ s²` | **exceptional primes / divisibility** — apt | fixed `s`, main term constant, flat per dyadic band |

**The `fixed s, p → ∞` limit and the `s ≈ √p` diagonal are different limits**, and
my band scans (`p` from `0.5s²` to `24s²` at fixed `s`) mostly probe the first
while the prize lives on the second. That is worth stating plainly because it
means the flat-band evidence in `targetE_tail_law.md` characterises the component
that is *not* the prize-critical one.

## 5. Why this makes Target E hard — and what it would take

If the excess were purely champion-prime-like, Target E would follow from a
**proven ceiling**, as Hasse bounds `a_p` unconditionally. We have no such
theorem, and §3 says we should not expect one, because part of the excess is not
a Weil error term at all.

Concretely:

- **The birthday component is fine.** `Poisson(λ)` with `λ ≍ s` concentrates:
  `max` over `N` primes is `λ + O(√(λ log N))`, giving `excess = Θ(s²)` — which
  **is** Target E.
- **The algebraic component is the obstruction.** It needs a bound on how many of
  the `≈ s^5` near-relations can have a *given* `p ≈ s²` dividing their norm —
  i.e. **Target E′**, which is divisor-counting for cyclotomic integers, not
  Weil theory.

> **So the analogy's real payoff is diagnostic**: it says which half of the
> problem is a standard equidistribution question (and therefore fine) and which
> half is a divisibility question with no ceiling theorem behind it. The second
> is where Target E actually lives.

## 6. Scope

- §1's definitions are checked against the literature; my earlier usage of
  "champion" for the general extremal notion was imprecise and is corrected here.
- §4's assignment of components to regimes is **inference from the measured band
  data plus the structural observation about main terms**, not a proof.
- §5's "birthday component is fine" assumes the Poisson model in the regime where
  it calibrates; `targetE_tail_law.md` §6 records that this calibration is good at
  `s=32` and weaker at `s=64`.

**Sources.**
- [Champion Primes For Elliptic Curves (Hedetniemi, Clemson thesis)](https://open.clemson.edu/all_theses/1339/)
- [Extremal primes for elliptic curves with complex multiplication (James–Pollack)](https://www.sciencedirect.com/science/article/pii/S0022314X16302670)
- [Extremal Primes for Elliptic Curves (James et al.)](https://www.math.clemson.edu/~kevja/PAPERS/ExtremalPrimes-FinalVersion.pdf)
- [Extremal primes of elliptic curves without complex multiplication (arXiv:1807.05255)](https://arxiv.org/abs/1807.05255)
