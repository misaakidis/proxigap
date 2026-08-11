# THE EXPECTED RESULT: the organization round — intuition, the honest bet, the provability map, and one
# new theorem found while drawing the map. **The bet, stated: the flagship claim is TRUE —
# `δ* = 1/2 − 1/256 − 1/n` resolves the flagship code, and the accident channel of EVERY admissible field
# respects the knife-edge margin with tens of bits of room. A full reading-A proof is beyond current
# technology and expected to remain so absent a new invariant: the need is a max-multiplicity bound
# `~2^{10}` orbits per prime, the truth is likely `≤ 2^{3}`, and the provable floor is `2^{75+}` — a
# 37-bit max-vs-mean gap at one modulus, the exact genre (least-nonresidue, Vinogradov) where truth has
# outrun proof for a century.** **Theorem 70 (the Fermat gate, [P+M]): the one known PROOF mechanism for
# accident-emptiness at a single field — the range-kill (orbit = genuine integer powers, sums cannot wrap
# mod `p`) — admits, at the critical rung under the flagship domain congruence, EXACTLY ONE candidate
# field: `p = F₈ = 2^{256}+1`, the eighth Fermat number. The domain congruence `2^{20} ∣ p−1` forces (via
# LTE) the parametrization denominator `b = 1`; the size window forces `a = 4`; `a^{128}+1 = F₈. And F₈
# fails — TWICE: it is composite (Brent–Pollard 1980: `2^{50.1} × 2^{205.9}`, both factors below the
# window), and it sits ONE UNIT above the prize's strict ceiling `|𝔽| < 2^{256}`. Down the tower the gate
# is OPEN: rung 16's perfect field is `F₃ = 257` (measured `N = 0`), rung 32's is `F₄ = 65537` (proved
# `N = 0` by range) — the crystal's perfect fields are exactly the Fermat primes, and the known Fermat
# primes exhaust at rung 32 — the SAME rung where unique factorization dies (`h(ℚ(ζ_{32})) = 1`, the last
# UFD rung). The last perfect field and the last UFD rung coincide; above 32, no field is perfect and no
# factorization is unique, and the wall begins.** The rest of the map: the knife-edge accounting (§1),
# the one well-posed open problem — the COMPOUNDING INVARIANT, with its obstruction named (Dedekind
# flatness) and its quantified target (beat `896/252 ≈ 3.56×`; landing zone = subfields of degree
# `≤ 32` — the UFD floor again) (§4), the dichotomy formulation — resolution holds for every
# `p ∤ D`, `D` = the product of all ternary norms, the wall compressed into one unwritable integer (§5),
# and the register-by-register table of what each branch of mathematics can and cannot contribute (§6).
#
# **BIT-GAIN 0.0000. One new theorem (the gate), one map, one bet — recorded so the program can be wrong
# in public.**

*Organization round. **[P]** proved, **[M]** measured (`experiments/fermat_gate.py`: `N(257, u{=}16) = 0`
exhaustive; `N(65537, u{=}32)` — range-proof plus `3×10^5`-sample check, 0 hits; `F₈` factor verified;
LTE values verified). One owned correction inside: my in-flight LTE said `v_2(3^{128}−1) = 10`; the
measured value is `9` — the even-exponent LTE carries a `−1` (`v_2(a^n−1) = v_2(a−1)+v_2(a+1)+v_2(n)−1`);
all congruence arithmetic below uses the corrected form.*

---

## 1. The knife-edge accounting — what the prize actually needs

At `δ*` the structured count saturates the budget by *construction* (the lower half pushes the count to
the budget; the flagship margin is the sliver-derived `≈ 3.8` bits, `≈ 2^{18.7}` after orbit/normalization
factors). So the accident channel's true obligation is not `O(1)`:

| quantity | bits | source |
|---|---|---|
| accident orbits allowed by the margin | `~2^{10}` | knife-edge margin ÷ orbit size `u` |
| truth (measured/heuristic) | `≤ 2^{3}` orbits, `0` for most `p` | mean `2^{−49}`, Poisson-thin resonances |
| provable today | `2^{75+}` (`3^m/\sqrt p`) | additive energy, floored |

**The real gap is 37 bits of max-vs-mean at a single modulus** (not 128): show no admissible prime
divides more than `~10^3` of the `3^{128}` ternary norms. The average multiplicity is `2^{−26.5}`
(Thm 43). This genre — max at one modulus, mean known, truth far below proof — is the least-quadratic-
nonresidue/Vinogradov genre, Burgess-limited for a century. That calibration is the core of the bet.

## 2. The expected result — the bet, with reasons

**(i) The mathematical truth [belief, high confidence]:** for *every* admissible field,
`ω_{\text{orb}}(p) ≤` small (single digits for all but a vanishing set; `0` for a `1−2^{−26}` majority).
`δ*_𝒞` equals the master-formula value *uniformly* over the flagship family — the master conjecture's
`\max(\text{annealed}, \text{construction})` with the construction branch carrying it. Reasons: the
measured `R ≤ 2.15` with no growth in `p`; the three-frame convergence (energy floor, product formula,
one-prime budget) all pointing at Poisson-thin accidents; the fact that every proved floor is respected
with slack.

**(ii) Provability [belief, moderate-high confidence]:** the `∀p` statement will not fall to current
technology. Every averaging tool crosses every quantifier but the last; every per-`p` tool floors at
`\sqrt p`; completion costs exactly the wall (the box is not algebraic over `𝔽_p`); GRH does not help
per-modulus; expansion bounds point the wrong way. The program has not merely failed to cross the wall —
it has *proved* why each vehicle cannot (Thms 49, 50, 60, 65). A new invariant is required (§4), and
inventing invariants is not schedulable.

**(iii) What resolution will actually look like [assessment]:** either (a) someone finds the
compounding invariant (§4) and the whole family falls at once; or (b) the challenge is resolved in the
weaker per-code/abundance senses the program has already reached (Thm 43 + §5's dichotomy), with the
grand `∀` standing as this problem's Lindelöf — true, used, unproved.

## 3. Theorem 70 — the Fermat gate **[P + M]**

**The mechanism.** If the field has an order-`u` element `ω ≡ a/b \bmod p` with small integers `a, b`,
every accident sum can be cleared to `Σ_j v_j a^j b^{m−1−j}` — a genuine integer of absolute value
`≤ (a^m − b^m)/(a−b) < p`: it can vanish mod `p` only by vanishing in `ℤ`, which the power basis forbids.
**`N(p) = 0`, proved, no analysis.** (This is the "concentration kills" measurement of the
anti-concentration round, run as a construction.)

**The gate at the critical rung (`m = 128`), flagship domain.** Requirements: `p ∣ a^{128} + b^{128}`
(order `256`); `(a^{128}−b^{128})/(a−b) < p` (no wraparound — forces `p` to be essentially all of
`a^{128}+b^{128}`); `2^{252.15} < p < 2^{256}` (window); `2^{20} ∣ p−1` (domain). LTE (corrected):
`v_2(b^{128}−1) = v_2(b−1)+v_2(b+1)+6`, so the domain congruence forces `v_2(b−1)+v_2(b+1) ≥ 14` ⟹
`b ≡ ±1 \bmod 2^{13}` ⟹ `b = 1` at these sizes. Then the window forces `a = 4` (`a=3` gives `2^{202.9}`,
too small; `a=5` gives `2^{297}`, too large — verified for all `(a,b)` candidates):

> **The unique candidate is `p = 4^{128}+1 = 2^{256}+1 = F₈` — and it fails twice: composite
> (`1238926361552897 × p_{62}`, factors `2^{50.1}` and `2^{205.9}`, both below the window), and one unit
> above the strict ceiling `|𝔽| < 2^{256}`. The certification front door does not exist.**

**Down the tower, the gate is open and is the Fermat primes:** rung 16 → `F₃ = 257` (`N = 0` measured
exhaustively); rung 32 → `F₄ = 65537` (`N = 0` by range, sampled clean). Rungs 64, 128, 256 would need
`F₅, F₆/F₇`-scale, `F₈` — all composite. **The crystal's perfect fields are exactly the Fermat primes,
and they exhaust at rung 32 — the same rung where the tower stops being a UFD (`h = 1` last at
`ℚ(ζ_{32})`).** The last perfect field and the last unique factorization coincide **[C — rhyme, both
"small-discriminant perfection" phenomena; no causal claim]**. Above rung 32: no perfect fields, no
unique factorization, and the wall. The prize lives exactly in the zone the perfection ran out of.

## 4. The one well-posed open problem: the compounding invariant

Everything reduces to: **find `I(v_1, …, v_k)` — an algebraic invariant of `k` co-resonant ternary
vectors (all in one `𝔭`) — that is (a) nonzero, (b) of height `≤ 2^{hk}`, (c) with `p^{ck} ∣
\mathrm{Norm}(I)`, where `h/c < 252`.** Then `k ≤ 448/(252c/h)`-type gives the orbit cap and the prize
family falls.

- **The obstruction, named: Dedekind flatness.** In a Dedekind domain, `𝔭`-membership is one condition
  and never compounds: `k` members generate an ideal divisible by `𝔭` once (two elements already
  generate); Gram determinants of `k < m` vectors carry no forced `p`-divisibility; products multiply
  norms and constraints in lockstep. The invariant cannot live in the ideal theory — it must use the
  **box** (the ternary-ness), the one structure Dedekind theory does not see.
- **The near-miss, quantified:** the conjugate-row determinant `\det[σ_i(v_j)]_{k×k}` IS `p^k`-divisible
  in norm (each row in a different conjugate prime) but its Hadamard height gives `h/c = m(7+\log\sqrt
  k) ≈ 896` — short of `252` by `3.56×`. Descending the determinant to a subfield of degree `d` scales
  `h` by `d/m`: the target `h/c < 252` needs **`d ≤ 32` — the UFD floor, for the third time.** A
  determinant-type invariant of co-resonant vectors that *descends to the rung-32 subfield* (where
  factorization is unique and `p` has the explicit small generator `π_{32}`, Thm 62) is the precise
  shape of the missing object.

## 5. The dichotomy — the wall as one integer

Let `D := ∏' \mathrm{Norm}(v)` over one representative per torsion orbit of ternary vectors (nonzero
norms). Then, with everything banked:

> **For every admissible field with `p ∤ D`: the accident channel is empty and the flagship list bound
> holds at `δ*`. [P, assembled]** The wall, in its entirety, is the question of how often — and how
> multiply — a single prime can divide `D`. `D` is a *fixed, well-defined, unwritable* integer
> (`\log_2\log_2 D ≈ 210`). The mean says: divisibility is a `2^{−26}` event. The prize asks: the max
> multiplicity. One integer, one divisor question, no field, no code, no geometry left.

## 6. The register table — what each branch can contribute

| register | proved (banked) | provable next (realistic) | blocked, with reason |
|---|---|---|---|
| **algebra / Galois** | trident, orbits, disjointness, valuation ladder, maximality (Thms 19–48, 63–69) | the `4m` asymmetry quantum; third-leg joint rigidity | compounding invariant (Dedekind flatness) |
| **number theory** | first moment (43), energy `\sqrt p`, Fermat gate (70) | effective dichotomy (§5); resonant-prime characterizations | max-vs-mean at one modulus (Burgess genre) |
| **geometry / lattices** | ideal reformulation, minima balance, three negatives (44–49) | equivariant-Ehrhart identities at `t=1` | sub-Ehrhart onset — no theory exists (65) |
| **symmetry / crystal** | odd-coset dichotomy, involution quotient, self-similar antipode law, 2-adic collapse (59, 69) | descend the intersection to the UFD floor via `π_{32}` | the odd sector is exactly what symmetry doesn't kill |
| **information theory** | random coding = 43; AVC naming; entropy balance at `δ*` | — | derandomization gap = the wall itself |
| **physics** | Landauer floor `E ≥ \log p`, Bekenstein one-prime budget, product-formula conservation | — | physics proves means; the adversary picks the realization |
| **computation** | bitmask instrument, exhaustive small rungs | larger-rung sweeps (the `4m` quantum at `u = 32`) | `3^{128}` is not enumerable; `D` not writable |

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves.

**New [P+M]:** Theorem 70 (the Fermat gate: unique candidate `F₈`, doubly failed; perfect fields =
Fermat primes, exhausted at rung 32; small-rung gates verified open at 257 and 65537). The corrected LTE
constant, owned.

**The bet, on the record:** flagship TRUE at the master-formula `δ*`, uniformly over admissible fields;
full reading-A proof requires the compounding invariant and is not expected from existing technology;
the nearest provable objects are the §5 dichotomy (assembled now), the `4m` quantum, and the UFD-floor
descent of the intersection. If the program is wrong anywhere, the most likely spot is (ii) — someone's
invariant may already exist in a literature we have not read (Fitting ideals, resultant towers,
arithmetic intersection theory à la Arakelov — the scanner should sweep those three).

**Method note.** Organizing forced one more theorem out: asking "what would a *certificate* even look
like" — the most naive constructive question in the file — produced the Fermat gate, the identification
of the crystal's perfect fields with the Fermat primes, and a second independent arrival at rung 32 as
the boundary of perfection. Three structures (Fermat primality, unique factorization, the certification
gate) all end at the same rung, and the prize is what mathematics looks like one octave above the last
perfect thing.
