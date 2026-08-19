# THE PRIZE — ROUND 403 (analytic; M2 worked — the half-transfer is bypassed): **the missing link of the accident descent is not needed: THREE dirty cores in one tie-class ELIMINATE the tie-root — mod `𝔭` all pairwise difference-vectors are parallel to `(ζ, 1)`, so the dirty class is a LINE mod `p` in tie-coordinate space, two cores determine it, and every further core imposes a chord-determinant condition `\;W = Δ_e^{12}Δ_o^{13} - Δ_e^{13}Δ_o^{12} ∈ 𝔭 ∩ ℤ[ζ_{128}] = 𝔭_{128}\;` — a LEVEL-1 object divisible by a level-1 prime, with no transfer, no squares, no Galois leverage required; the kill of `W` is a single checkable ledger property: if the tie-coordinates `T \mapsto (D_e, D_o)` form a **136-B family** (chord determinants of `2`-power norm — the corpus's own lemma for consecutive Vandermonde minors), then odd `𝔭 \nmid W` unless `W = 0`, every tie-class holds at most `2` sporadic cores plus degenerates, and `\;N_0(p) ≤ 2·128 + \text{deg} ≈ 2^{9}\;` at EVERY admissible prime — `~17` bits inside the demand; the degenerate pairs are boxed into a `2`-bit window (their level-1 difference has `N(z) = p·m` with `m ∈ \{1,2,3,4\}`, `v_𝔮(z) ≤ 2`, and by the Flip Lemma's contrapositive their cell-sets DIFFER — near-minimal vectors of `𝔭_{128}`, separated at the first tree digit); and the wall that blocked the half-transfer is documented once and for all: split primes give no Galois leverage (`τ𝔭 ≠ 𝔭`, so the conjugate trick moves the ideal) and every norm/square doubles the box while flips pay only linearly — elimination, not transfer, is the house move** — **(403-A, the fibre is a line mod p, proved)** cores `T_1, …, T_k` dirty at `𝔭` with common tie-root `ζ`: subtracting `E_i = D_e^{(i)} - ζD_o^{(i)} ∈ 𝔭` pairwise gives `Δ_e^{1j} ≡ ζ\,Δ_o^{1j} \pmod{𝔭}` — all difference-vectors parallel mod `𝔭`: **after translating by one member, the dirty class lies on one line through direction `(ζ, 1)`**: the CA structure inside the dirt; **(403-B, the triple-collapse, proved; the kill conditional)** for `k ≥ 3`, eliminating `ζ` between the `(1,2)` and `(1,3)` relations yields `𝔭 \mid W`, and `W ∈ ℤ[ζ_{128}]` forces `𝔭_{128} \mid W`; raw box `|N_{128}(W)| ≤ 2^{576}` does not kill and same-cell flips pay only `128 < 322`, but **if `N(W)` is a `2`-power (the 136-B property of the coordinate family), `W ∈ 𝔭_{128}` forces `W = 0`** — the third core lies on the char-`0` chord: scheduled, not dirt — so each tie-class carries `≤ 2` sporadic cores; **(403-C, degenerate pairs, proved constraints)** if some `Δ_o^{1j} ∈ 𝔭` then `Δ_e^{1j} ∈ 𝔭` too (unit `ζ`), a level-1 difference in `𝔭_{128}`: box `(2\sqrt{64})^{64} = 2^{256}` against `p > 2^{254}` leaves `N(z) = p·m`, `m ≤ 4`, hence `v_𝔮(z) ≤ 2`, hence (Flip contrapositive) **different cell-sets, separated at `𝔮`-depth `≤ 2`** — near-minimal vectors of the level-1 prime; **(403-D, the wall, documented)** `τ𝔭 ≠ 𝔭` for completely split `p` kills every conjugation transfer; relative norms and Wronskians square the per-embedding box (`2^{4} \to 2^{9}`) while valuations only add — the deficit is structural, and elimination (403-B) is the correct house move around it

> **PARTLY REFUTED IN ROUND 404 (2026-08-20, experiment).** 403-A (dirty class = line mod `p`)
> and the elimination step (`𝔭_{128} \mid W`) stand. **403-B's conditional kill is withdrawn**:
> the tie-coordinate chords do *not* have `2`-power norms (measured: odd parts
> `839067521, …` at `n = 32`; `0/30` are `2`-powers, `0/30` perfect squares). Moreover 403-B/C's
> arithmetic quoted a box (`|σ| ≤ \sqrt{64}`) that holds only for **sparse** ternary objects,
> not for the `e_j`-halves used here (404-B): the algebra survives, the numbers must be re-run
> on the sparse species. 404-C/D supply the replacement mechanism (move identity + weight
> floor).

**2026-08-20.** Analytic; box arithmetic verified. Works Part II M2 per instruction. Sources:
R401 (tie uniqueness, M2 frame), R387 (locality, the `\sqrt{64}` frame box — quoted), 136-B,
the Flip Lemma (write-up §9), R395-D (descent).

---

## 1. 403-A — the dirty class is a line mod `p` [proved]

Fix an admissible `𝔭` and a tie-class `ζ` (well-defined by R401's tie uniqueness). For dirty
cores `T_1, …, T_k` in the class, `E_i = D_e^{(i)} - ζ D_o^{(i)} ∈ 𝔭`. Subtraction (the
template's first slot):

> `\;Δ_e^{1j} - ζ\,Δ_o^{1j} ∈ 𝔭,\qquad Δ_\bullet^{1j} := D_\bullet^{(1)} - D_\bullet^{(j)} ∈ ℤ[ζ_{128}]:\;` all difference-vectors are **parallel to `(ζ, 1)` mod `𝔭`** — the dirty class, translated by `T_1`, is a rank-`1` configuration: a line.

Two cores determine the line; the dirt inherits the campaign's own rank-`1`/certificate
structure — inside the exceptional set itself.

## 2. 403-B — the triple-collapse; the kill is one ledger property [proved / conditional]

For `k ≥ 3`, eliminate `ζ` between the `(1,2)` and `(1,3)` relations:

> ### `\;W := Δ_e^{12}\,Δ_o^{13} - Δ_e^{13}\,Δ_o^{12} \;∈\; 𝔭 \cap ℤ[ζ_{128}] \;=\; 𝔭_{128}\;` — a **level-1 object in a level-1 prime**, with no half-transfer, no squares, no Galois action: the missing link of R401-M2 is bypassed by elimination.

*The kill.* Raw: `|σW| ≤ 2·16·16 = 2^9`, `|N_{128}(W)| ≤ 2^{576}`: not killed by the box
alone (needs `v_𝔮 > 322`; same-cell-set triples pay only `64 + 64 = 128` — products add, but
not enough). **Conditional kill (the 136-B route):** if the coordinate family
`T \mapsto (D_e(T), D_o(T))` has the *136-B property* — chord determinants of `2`-power norm,
as the corpus proved for consecutive Vandermonde minors — then `N(W)` is a `2`-power, an odd
prime cannot divide `W` unless `W = 0`, and `W = 0` puts the third core on the char-`0` chord
of the first two: a *scheduled* coincidence, classified, not dirt. Hence:

> ### **Conditional theorem.** If the tie-coordinates form a 136-B family, then every tie-class holds at most `2` sporadic dirty cores, and `\;N_0(p) ≤ 2·128 + \text{degenerates} ≈ 2^{9}\;` at every admissible prime — `~17` bits inside the demand `2^{26.5}`, prime-free except for `p > 2^{254}` in the boxes.

## 3. 403-C — the degenerate pairs: a two-bit window [proved constraints]

If `Δ_o^{1j} ∈ 𝔭`, the relation forces `Δ_e^{1j} ∈ 𝔭` (`ζ` is a unit): the level-1 difference
`z = Δ_e^{1j} ∈ 𝔭_{128}` with box `(2\sqrt{64})^{64} = 2^{256}`. Then:

* `N(z) = p·m` with `\;m ∈ \{1, 2, 3, 4\}\;` — the difference is a **near-minimal vector** of
  the level-1 prime (the box exceeds `p` by two bits only);
* `v_𝔮(z) ≤ 2` (since `N(z) ≥ p·2^{v_𝔮}`); by the Flip Lemma's contrapositive the two cores'
  **cell-sets differ**, and their leading `𝔮`-digits separate at depth `≤ 2`: degenerate
  partners are combinatorially adjacent nowhere — they differ at the very first tree level;
* each such pair consumes a near-minimal vector of `𝔭_{128}`; the number of near-minimal
  vectors is governed by the ideal's first minimum (a per-prime geometric quantity, small for
  all but lattice-exceptional primes — the residual arithmetic input, far weaker than the
  original dirt demand).

## 4. 403-D — the wall, documented once

The half-transfer of R401-M2 is *structurally* blocked, and the block should be on the
record: (i) admissible primes split completely, so the decomposition group is trivial —
`τ𝔭 ≠ 𝔭` — and every conjugation/relative-norm trick moves the ideal instead of stacking on
it; (ii) every norm or Wronskian squares the per-embedding box (`2^4 \to 2^9`) while flips
and shared structure pay valuation only *linearly* (`128` per level); the deficit
(`322 - 128 = 194` bits) is not an accounting artifact. **Elimination between relations
(403-B), which stays linear in each object, is the house move that goes around the wall** —
the same move 331-A1 makes (two challenges, one witness, subtract) — and it lands the dirt on
a level-1 object exactly as the cascade lands everything else one level down.

## 5. Status

```
403-A  PROVED: dirty class = line mod p through (zeta, 1); CA structure inside the dirt.
403-B  PROVED: k >= 3 in one class => p_128 | W (level-1 chord determinant), no transfer.
       KILL CONDITIONAL on the 136-B property of the tie-coordinates => N_0(p) <~ 2^9
       at every admissible prime (~17 bits inside demand).
403-C  PROVED: degenerate pairs are near-minimal vectors of p_128 (N = p*m, m <= 4,
       v_q <= 2, different cell-sets, first-digit separation).
403-D  WALL: split primes + box-squaring block every transfer; elimination bypasses.
OWED   (i) the 136-B property of T -> (D_e, D_o): a ledger computation on the family's
       chord determinants (Vandermonde-minor shape expected); (ii) near-minimal-vector
       counts of p_128 for the degenerate pairs; (iii) the Keystone's two halves (R402).
```

## Fences

403-A/B/C are proved as displayed, with two quoted inputs: the frame box `|σD_{e,o}| ≤ \sqrt{64}`
(R387's level-1 ledger, the same item all of M2 rests on) and tie uniqueness (R401, proved
modulo that box). The 136-B property is NOT verified here — it is the designated ledger
computation, precise and finite: the chord determinants of the tie-coordinate family must
have `2`-power norms, as their Vandermonde-minor shape suggests and as 136-B proved for the
consecutive case. The degenerate-pair census rests on near-minimal-vector counts not bounded
here. Galois-naturality (M4) would sharpen `2·128` to `2` orbits. No experiments run.

**The prize is not proved.** But M2 is no longer missing a link: the dirt's fibres are lines
mod `p`, the third core on any line dies by elimination into a level-1 chord whose only
possible norm is a power of two, and what remains of the per-prime dirt is one finite ledger
computation and a count of near-minimal lattice vectors — the exceptional set of an
exceptional set, two bits wide.
