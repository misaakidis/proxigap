# THE TERNARY UNITS: the (RIG) probe executed — and it REFUTES the hypothesis as stated, exposes a
# structure the program had missed in plain sight, restates the hypothesis in the form (BOT) actually
# needs, and measures the restated version favorably. **Measurement 147 (the reconstruction, [M]):
# the shortest log-flat units of `ℚ(ζ_{256})` were reconstructed as exact ring elements (integer
# combinations tracked through LLL + descent; coefficients recovered by inverse DFT with round-off
# `10^{-13}`; unit-ness verified by exact tower norm `= ±1`). ALL FOUR ARE TERNARY VECTORS —
# coefficient max `1`, weights `7`–`27`. The champion (`\|{\rm Log}\,ε\|_∞ = 2.165`) is a WEIGHT-7
# ternary vector.** **Theorem 148 (the ternary unit sector, [P] — obvious once seen: the cyclotomic
# generators are cube elements BY CONSTRUCTION, `η_a = (1−ζ^a)/(1−ζ) = 1 + ζ + ⋯ + ζ^{a-1} ∈
# \{0,1\}^m` (window vectors), and the sparse-window quotients `(1−ζ^{tb})/(1−ζ^b) = Σ_{j<t}ζ^{jb}`
# extend the family: the crystal's units are ternary-rich at every level, infinitely up the tower.**
# **CONSEQUENCE — (RIG) AS STATED IS FALSE, trivially: take `v = 1`; then `εv = ε` is a near-flat
# unit mapping a ternary vector to a ternary vector. The hypothesis the proof tree's (BOT) leaf
# actually needs is the ORBIT-COUNT form:**
# > **(RIG′): for any generator `γ` of `λ^t𝔭` (a bottom-stratum accident), the number of units
# > `ε ∈ 𝒪^×/μ` with `εγ` ternary is `≤ 3`.**
# **The trivial counterexamples to (RIG) do not touch (RIG′): they dress the unit `1`, not a
# norm-`2^tp` generator. Measurement 149 (the closure fragility, [M]): among ALL `2016` pairwise
# products of the 63 window units — the direct model of "ternary object dressed by ternary unit" —
# NOT ONE is ternary: `0/2016`, minimum off-ternary count `3`, median `127` of `128` coordinates
# blown. The cube's unit sector is MULTIPLICATIVELY FRAGILE: rich in elements, empty in products.
# One multiplication and you leave the cube, essentially always and usually completely — which is
# exactly the behaviour (RIG′) needs, now with a mechanism (negacyclic convolution spread) and a
# first measurement (`0/2016`).**
#
# **BIT-GAIN 0.0000. A hypothesis corrected before it could mislead a proof, a structure found
# (the units live in the cube), and the corrected hypothesis measured favorably at depth 2.**

*Round output. **[P]** proved, **[M]** measured (`experiments/rigidity_probe.py`: tracked LLL,
exact reconstruction, action on test vectors; `experiments/unit_closure.py`: the 2016-pair product
census). Continues the proof tree's (BOT) branch (`ORCH_the_proof_tree.md`); corrects the (RIG)
statement of `ORCH_the_unit_window.md` §3 and `DEEP.md` §7.6.2. No subagents used.*

---

## 1. Measurement 147 — the reconstruction **[M]**

Integer combinations were tracked through the lattice reduction and the randomized descent, and the
resulting units evaluated at all 128 embeddings via `(\log|·|, \arg)` accumulation (safe against
overflow), inverse-DFT'd to coefficients, rounded, and verified:

| sup-log | combo `\ell_1` | coeff max | coeff `\ell_2` | round-off | norm |
|---|---|---|---|---|---|
| 2.826 | 2 | **1** | 3.9 | `1.4·10^{-14}` | `±1` ✓ |
| 2.826 | 1 | **1** | 4.1 | `2.3·10^{-14}` | `±1` ✓ |
| 3.277 | 2 | **1** | 5.2 | `2.7·10^{-14}` | `±1` ✓ |
| **2.165** | 8 | **1** | **2.6** | `1.4·10^{-13}` | `±1` ✓ |

Every near-flat unit found is a ternary vector; the flattest known unit of the field is ternary of
weight `≈7`. Acting on weight-16 test vectors (the flat champion and six random), the off-ternary
counts were `4`–`27` — never `0`, but small enough to warn that "rigidity" could not be a
qualitative impossibility. The next observation says why.

## 2. Theorem 148 — the units live in the cube **[P]**

`η_a = (1−ζ^a)/(1−ζ) = 1 + ζ + ⋯ + ζ^{a-1}`: a `\{0,1\}`-window — *every* cyclotomic generator is
a cube element, at every level of the tower; and `(1−ζ^{tb})/(1−ζ^b) = Σ_{j<t}ζ^{jb}` gives the
sparse-window family. **The crystal's unit group is generated inside the ternary cube.** This was
in plain sight all along (the program manipulated `η_a` for three rounds without noticing its
coefficients), and it recolors the bottom stratum: the cube is not merely *visited* by the unit
group — the unit group is *born* there. The frustration dichotomy gets its sharpest form: the cube
contains, side by side, the norm-`±1` sector (units — geometry) and the would-be norm-`2^tp` sector
(accidents — matter), and the wall's bottom stratum asks whether the second sector's unit-orbit
returns to the cube.

## 3. The correction, owned — and the restatement

**(RIG) as stated — "no near-flat unit maps a ternary vector to a ternary vector" — is FALSE:**
`v = 1` (or any monomial, or any window unit) is ternary and `εv = ε` is ternary. The falsification
is trivial *and was missed when the hypothesis was written two rounds ago*; caught here because the
probe reconstructed actual coefficients instead of reasoning about them. What (BOT) needs never was
(RIG); it is:

> **(RIG′) — the orbit-count form:** for `γ` with `(γ) = λ^t𝔭` (norm `2^tp`), the set
> `\{ε ∈ 𝒪^×/μ : εγ\ \text{ternary}\}` has at most `3` elements.

The trivial counterexamples dress the *unit* `1`; (RIG′) concerns dressings of a *norm-`2^tp`*
generator, where every candidate `ε` must both sit in the log-window (M125: `2^{18}` candidates)
and survive the convolution.

## 4. Measurement 149 — closure fragility **[M]**

The direct depth-2 model of (RIG′): a ternary object dressed by a ternary unit. All `\binom{63}2 +
63 = 2016` products `η_aη_b`:

```
ternary products: 0 / 2016
off-ternary coordinates: min 3, median 127, max 127
```

> **The cube's unit sector is multiplicatively fragile: rich in elements, empty in products.** One
> negacyclic convolution suffices to leave the cube in every observed case — usually catastrophically
> (127 of 128 coordinates), never by less than 3. The mechanism is convolution spread: a product of
> two windows is a tent, not a window; integrality is preserved, ternarity is not.

Reconciliation with the small-`u` record: at `u=32`, dressings *do* re-enter the cube (multiple
accidents per prime — Thm 126's own measurement). No contradiction: those are wet-regime primes and
the multipliers there are general small ring elements with cleared denominators, not units. In the
critical rung's bottom stratum the multiplier is *exactly* a unit, and the `0/2016` fragility is
the directly relevant datum. Favorable — and, as always, one regime and one depth: products of
*three* windows, or window-times-sparse-window, remain unmeasured, and (RIG′) is a counting
hypothesis, not yet a theorem.

## 5. The proof tree, amended

The (BOT) leaf of `ORCH_the_proof_tree.md` now reads:

```
├─ (BOT) strata w = 16, 17:  <= 3 orbits
│        reduced (Thms 111, 124, 126) to unit-orbit counting.
│        open inputs:  (W)    Weber h+(256) = 1      [open; believed]
│                      (RIG′) unit-dressings of a     [open; RESTATED this
│                             norm-2^t·p generator      round; depth-2 model
│                             re-enter the cube <= 3    measured 0/2016]
│        note: (RIG) v1 is FALSE (units are themselves ternary — Thm 148);
│        the ternary unit sector is infinite up the tower but
│        multiplicatively fragile (M149).
```

`DEEP.md` §7.2/§7.6 inherit the same correction: the "no soft photon dresses ternary to ternary"
line must be read in orbit-count form — soft photons *are* ternary; what they cannot do (measured,
not yet proved) is dress a *massive* ternary state into another one.

## 6. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 148 (the cyclotomic generators are window vectors; the sparse-window family;
the unit group is generated inside the cube).

**Measured [M]:** M147 (exact reconstruction of the four flattest known units — all ternary,
champion weight 7 at sup-log 2.165; round-off `10^{-13}`, norms `±1` exact); M149 (unit-product
closure `0/2016`, min off-count 3, median 127).

**Refuted and owned:** (RIG) v1 — falsified by `ε·1 = ε`, a counterexample visible from the
definition; missed at registration two rounds ago, caught by the first computation that touched
actual coefficients. Banked lesson (the search-rule's sibling): *before registering a hypothesis,
evaluate it on the degenerate inputs.* Restated as (RIG′), which the trivial examples do not touch.

**Not claimed:** that (RIG′) is true (depth-2 measured `0/2016`; depth-3 and mixed families
unmeasured; the u=32 wet-regime re-entries show quantitative counting is genuinely required); that
the weight-7 champion is the flattest ternary unit (search-based).

**Method note.** The round set out to gather evidence for a hypothesis and instead disproved its
statement, found the structure that disproves it (the units were in the cube the whole time,
labeled `η_a`, manipulated by name for three rounds), restated the hypothesis in the form the proof
tree actually consumes, and measured the restated version at its first nontrivial depth — `0` of
`2016`. The net motion is forward: (BOT) now rests on a hypothesis that is *correctly stated*,
mechanically grounded (convolution spread), and measured where it matters, instead of on a cleaner-
looking claim that was false. The program's oldest habit — reconstruct the object before trusting
the sentence about it — earned its keep again.
