# The mechanisms, not the pigeonhole: the D=1 story is now complete, and the lift to the prize is three testable legs
**2026-08-14.** Requested: step back to our own geometric understanding, identify structures and
theorems to check, aim at a fundamental proof that *explains* the phenomenon — no pigeonhole,
every mechanism named. This note does three things. **(1)** It assembles, and today completes, the
full mechanistic account of the `D=1` dual count `W(M,1,p)` — four pillars, each now proved or
exhaustively verified, none of them a counting trick. **(2)** It reports two new results proved
and verified this round: the **Orbit Theorem** (which explains the measured `A = 32·orbits`
quantization *and* the anomalous `A(17) = 3600` in one stroke) and the **empty spectrum at
`M = 8`** (the Liouville mechanism crushing the accident sector to literally nothing, verified
against every admissible field below 20,000). **(3)** It states the lift to the prize as a
three-legged architecture — tangent / fold-descended / accident — with one laptop experiment
aimed at each leg. Inline data: `notes/data_orbit_census.txt`, `notes/data_deviation_m8.txt`.
Laptop scripts: `experiments/laptop/exp{5,6,7}_*.py`. HANDOFF untouched.

---

## 1. The D=1 mechanism, complete — four pillars, no pigeonhole anywhere

`W(M,1,p) = #{η ∈ {±1}^M : Σ η_c ω^c ≡ 0 mod p}`, `ω` a primitive `M`-th root mod `p`. Every
feature of this count that the program has measured all season now has a named cause:

**Pillar I — Structure: Lam–Leung.** The field-independent floor is the set of *char-0 vanishing
signed sums of `M`-th roots of unity*: `char0(M) = #{η : Σ η_c ζ_M^c = 0 in ℤ[ζ_M]}`. The
classification of vanishing sums of roots of unity is the Lam–Leung theorem
(`refs/lam-leung_math-9511209.pdf` — in the repo since the early corpus). For `M = 2^a` the
minimal vanishing sums are exactly the **antipodal pairs** `ζ^c + ζ^{c+M/2} = 0`, so the char-0
sector is precisely the shift-by-`M/2`-invariant patterns — *"the floor is the fold" is Lam–Leung
at the prime 2.* The closed form `char0(M) = T(m)^{2^{a−1}}` is the quantitative refinement, and
`T(m)`'s super-multiplicativity (`T(15) = 146,854 ≫ T(3)·T(5)`) measures the cross-relations
between different primes' comb lattices — the relation module of the coset arrangement.

**Pillar II — Finiteness: Liouville.** An accident is a nonzero value `v = Σ w_c ζ^c ∈ ℤ[ζ_M]`
(ternary `w ≠ 0`) that vanishes mod a prime `𝔭 | p`. Its archimedean height is bounded in every
embedding (`|v|_σ ≤ M/2`), so `1 ≤ |Norm(v)| ≤ (M/2)^{φ(M)/2}`; `p | Norm(v)` then forces
`p ≤ (M/2)^{φ(M)/2}`. **This is a Liouville inequality — the same tension that powers
transcendence proofs: a quantity cannot be simultaneously p-adically zero, archimedean-bounded,
and nonzero.** The finite accident spectrum, `P_max`, and the terminating audits are all this one
inequality. No pigeonhole: the finiteness is *forced by height*, not extracted from counting.

**Pillar III — Symmetry: the Orbit Theorem (new today, proved + census-verified).** See §2.

**Pillar IV — Density: Burg/Fisher–Rao.** Across the prime axis, accident density follows the
large-deviations rate function of the value distribution — the log-det Bregman geometry of
`INFLATED_CONE`/`GAUSS_CIRCLE`, the measured extreme-value constant `c = 1.212`, the per-octave
impurity tail. (Established earlier; unchanged today; the one pillar that is asymptotic rather
than exact.)

So the complete `D=1` sentence reads: **structure from Lam–Leung, finiteness from Liouville,
multiplicity from the orbit action, density from the rate function.** The pigeonhole appears
nowhere.

## 2. New result: the Orbit Theorem, and the p = 17 anomaly explained

> **Theorem.** Let `M = 2^a` and let `G = ℤ/M × {±1}` (order `2M`) act by
> `(t,s)·η_c = s·η_{c+t}`. The accident set at any `p` is `G`-stable, and by the aperiodicity
> theorem (`OP911_APERIODICITY_MECHANISM`) every stabilizer is contained in `{id, (M/2, −1)}`.
> The `(M/2,−1)`-fixed accidents are exactly the **antisymmetric** patterns
> `η_{c+M/2} = −η_c` — equivalently, the witnesses whose pairing vector `w` has full support.
> Writing `b(p)` for their number and `t(p) = b(p)/M` (each antisymmetric orbit has size `M`):
>
> **`A(p) = 2M·f(p) + M·t(p)`** with `f, t ∈ ℤ≥0`. Hence `M | A(p)` always, and
> `2M | A(p) ⟺ t(p)` even.

*Proof.* Stabilizer `(t,+1)`: `η` has period `t`; any proper period divides `M/2`, forcing
`w = 0` — excluded. Stabilizer `(t,−1)`: `η_{c+2t} = η_c`, so `2t ≡ 0 (mod M)`; `t = 0` is
impossible (`η = −η`), leaving `t = M/2`, whose fixed points are the antisymmetric class. Both
directions of the antisymmetric ⟺ full-support-`w` identification are one-line computations. ∎

**Census (`experiments/orbit_census_20260814.py`, all clauses exact at every prime):** at
`M = 16`, all 11 accident primes decompose exactly; **ten have `b = 0`** (pure free orbits,
`32 | A` — this is why the season's "orbit quantization `A = 32·#orbits`" measurement worked) and
**`p = 17` has `b = 16, t = 1` odd — which is *why* `A(17) = 3600 = 16·225` is divisible by 16
but not 32.** The one prime that never fit the quantization pattern is now the fingerprint of the
one nonempty antisymmetric class. At `M = 32`, both spot-checked primes (`262337` and
`P_max = 1,568,247,649`) have `b = 0` and `64 | A` — retroactively proving the m32 run's
pre-registered H3 rather than merely observing it.

## 3. New result: the M = 8 spectrum is empty — Liouville with no survivors

`experiments/deviation_m8_20260814.py`: the nonzero ternary norms at `M = 8` are exactly
`{1, 2, 4, 8, 9}` — every one 2- or 3-smooth, while the least admissible prime is 17. **The
congruence floor sits above the entire norm range, so the accident spectrum is identically
empty**: predicted zero deviation at every field, verified exhaustively — `W(8,1,p) = 16 =
char0(8)` for *all* ~500 primes `≡ 1 (mod 8)` below 20,000, zero mismatches, both inclusions.
First cell where the two-population law degenerates to pure comb *everywhere*: the height bound
does not merely make the spectrum finite; small enough cells have none at all.

**P_max scaling table** (all three closed cells): `P_max(8) = 1` (empty), `P_max(16) = 881 =
bound^{0.408}`, `P_max(32) ≈ 2^{30.55} = bound^{0.477}`. FORK (open, laptop-sized at `M = 64` by
sampling): exponent stabilizing at `1/2` supports a √(max-norm) law; still drifting refutes it.

## 4. The lift to the prize: the trichotomy architecture and its three testable legs

The prize question lives at general dimension `k`, where the object is MCA-bad *slopes*, not
`±1` patterns. The architecture that would carry the four pillars up is the **trichotomy**: every
MCA-bad slope of every line admits a witness that is

- **(T) tangent** — the pair is column-close and the slope is one of `≤ ⌊δn⌋` explicit ratios.
  *Status: proved below half the minimum distance* (Cho26 Theorem 10.1, elementary); above half
  distance it is exactly the open band.
- **(P) fold-periodic** — the witness support is a union of `μ_g`-fibres; badness *descends*
  along `x ↦ x^g` (Cho26 Theorem 9.4, proved for fibre-constant lines, with the dimension
  halving `k ↦ ⌈k/g⌉` — the fold tower), and the count telescopes to a bounded base. *Status:
  descent proved; the telescope's exactness is the measurable claim.*
- **(R) residual/accident** — neither; the class that must be governed by the finite spectrum
  (Pillar II lifted to `k ≥ 2`). *Status: open — this is precisely where the D=1 → general-k
  gap sits, and the honest reminder stands: all closed spectra are `D=1` objects.*

If the trichotomy is exhaustive with (R) tied to a finite spectrum, then for every prime beyond
an explicit `P_max`: `#bad ≤ ⌊δn⌋ + telescope(base) + 0` — polynomial, explicit, no pigeonhole —
which is Open Problem 9.11 on 2-power domains and, through the season's budget identity, the
two-sided prize statement at `δ_comb` for all but the finitely many listed fields, closed by
audit. **That is the elegant-proof shape. It is not proved; each leg has exactly one experiment
aimed at it below.**

## 5. The laptop series (committed, smoke-tested; forks pre-registered in each header)

- **`exp5_accident_list_bridge.py`** *(leg R; ~2–6 min/field)* — are accident words list-special
  at `k = 2`, and does Cho26's simple-pole converter (the one legitimate converter after Lemmas
  A/B) turn them into the program's first explicit aperiodic MCA witnesses? FORK A: accident
  list-profiles above `±1` controls ⟹ the spectrum reaches `k ≥ 2`; flat ⟹ the object-level
  identification dies (decisive either way). FORK B: aperiodic-witnessed bad slopes on
  accident-seeded pole lines.
- **`exp6_trichotomy_sweep.py`** *(legs T+R; ~5–15 min/field)* — the full census: every bad slope
  of every tested line classified T/P/R across the whole radius sweep at accident fields (97,
  113) and the control (257); Theorem 10.1's exactness checked in its proven regime (violations
  must be zero) and the band edge located; FORK-R: residual ≡ 0 at the control field ⟺ strong
  trichotomy; FORK-BAND: the first arrivals past the band edge — P (coset layer) or R?
- **`exp7_descent_telescope.py`** *(leg P; ~5–15 min)* — the telescope's induction step, with the
  dimension halving done right (first draft paired `k = 2` at both levels; the fold halves the
  degree — kept as a warning in the header): Theorem 9.4's bijection checked as *set equality* of
  slopes at rungs `(32,k=2)↔(16,k=1)` and `(16,k=2)↔(8,k=1)`, plus residual accounting. FORK-T:
  residual flat in `q` and rung ⟹ the telescope closes; growing ⟹ the leak is the new object.

## 6. Fences

The four pillars are established at `D = 1` only; nothing here proves the prize, and the
trichotomy is an architecture with one proved leg (T, below half distance), one
proved-mechanism-with-open-exactness leg (P), and one open leg (R). The Orbit Theorem and the
`M = 8` emptiness are unconditional and exhaustively verified as stated. The Lam–Leung
identification is a recognition of our `char0` object inside a classical theorem (strengthening
the foundations, not adding a new claim); the Liouville framing likewise renames the
bounded-norm audit mechanism, with the substance unchanged. Smoke tests only for the laptop
scripts — full runs are the laptop's. HANDOFF untouched per instruction.
