# THE PHASE DIAGRAM OF δ*: gas versus crystal — the flagship conjecture is refuted by the
# prize paper's own Theorem 4.18 at rate 1/2, and stands, crystal-ruled, at the other three rates

*The synthesis round: what is actually going on. The MCA break radius is the minimum of two
competing mechanisms, and they are phases of one system. The **GAS** is annealed covering —
random words engulfed by the code's balls, governed by CS25's bound (= the prize paper's own
**Theorem 4.18**, formula verified **verbatim** against `2026-680.pdf` and **calibrated**
against the paper's own Table 6: predicted `0.4678` vs printed `0.468`). It is continuous,
arithmetic-free, and controlled by one exchange rate: each agreed position costs `log₂|B|`
bits of coincidence, paid from the word's `nH₂(δ)` bits of positional entropy. The
**CRYSTAL** is the coset/comb construction — Lam–Leung-rigid, dyadic, arithmetic — hoarding
codewords at special centers. The prize's four rates split cleanly between the phases:*

> **`ρ = 1/2` is the unique gas-phase rate.** The corpus's flagship conjecture
> `δ* = 1/2 − 1/256 − 1/n` is **REFUTED** for every prime field with `p < 2^{255.955}`:
> at the conjectured safe point, `ε_ca ≥ 1 − 2^{−15,209}` (critical rung) — maximally
> broken, by a theorem printed in the prize paper. **At `ρ = 1/4, 1/8, 1/16` the crystal
> rules and the corpus conjecture stands**, including the staircase's registered
> `u*(1/16) = 512` prediction.

Script `experiments/phase_diagram.py`, data `notes/data_phase_diagram.txt`.
Sources verified this round: Thm 4.18 verbatim (`2026-680.pdf` lines 1145–1157), Table 6
(lines 1959+, reproduced to `4×10^{−4}`), the paper's own admission at line 1949 (*"we are
not able to apply the [KKH26] lowerbound … we do not know a large family of sets F so that
Λ_F is large"* — the gap **Thm 187 fills**). **No corpus claims (hold in force).**

---

## 1. The two phases, exactly

**GAS (Thm 4.18, [CS25] Thm 3).** `ε_ca(C,δ) ≥ 1 − |𝔽|·|B|^{n(1−ρ−δ)}·g(δ(1−δ)n²/|B|)/C(n,δn)`.
Break condition, in one line: agreement-gap `b = n(1−ρ−δ)` is broken when
`b·log₂|B| ≲ nH₂(δ) − 128`. **The base field's bit size is the price of a coincidence; the
binomial entropy is the purse.** Continuous in `b`, blind to the arithmetic of `p`, blind to
smoothness — exactly what the quenched/annealed measurement saw (`Pr = 1 − e^{−E}`, smooth
= random).

**CRYSTAL (the coset tower + Thm 186′/187).** Break at the dyadic gap `n/u*` with
`C(u*/2−1, ρu*/2)` codewords piled on one comb center, mod-p-completed by the harith closure
(`Λ_max ≤ f_1(1+2^{−8.6})`, no wall needed). Dyadic, Lam–Leung-rigid, and *this is the
attack the paper says it cannot instantiate* — Thm 187's pigeonhole supplies the "large
`Λ_F`" it lacks, for prime fields with smooth domains.

**The binding mechanism is whichever breaks farther below capacity** (larger gap). Computed
exactly at the critical rung:

| `ρ` | gas gap | crystal gap | phase | corpus `δ*` conjecture |
|---|---|---|---|---|
| **1/2** | **4156** | 4096 | **GAS** | **REFUTED** (`p < 2^{255.955}`) |
| 1/4 | 3393 | 4096 | CRYSTAL | stands |
| 1/8 | 2284 | 4096 | CRYSTAL | stands |
| 1/16 | 1423 | 2048 | CRYSTAL | stands — the staircase's registered prediction survives |

And in the field direction at `ρ = 1/2`: gas break `j` = 520115 / 520132 / 520162 / 520178
at `log₂p` = 251.17 / 252.15 / 254 / 255; the crystal's 520192 takes over at
`p > 2^{255.955}`, where the corpus safe point 520191 survives both attacks. **The phase
boundary crosses the prize's parameter box through its interior** — through the flagship
rate and just inside the field ceiling.

## 2. Why rate 1/2, and only rate 1/2, is gas

`H₂(1−ρ−ε)` at the break: `0.99995` at `ρ=1/2` against `0.816 / 0.556 / 0.346` at the
lower rates. The gas gap is `nH₂/log₂p`; the crystal gap is the dyadic `n/u*`. The gas wins
iff `H₂ > u*·log₂p/n ≈ 0.985` — **only maximal entropy clears that bar, and entropy is
maximal exactly at the self-dual rate.** The corpus spent a hundred rounds calling `ρ = 1/2`
the critical line's avatar; here is that avatar doing arithmetic: at the symmetric rate the
word-gas pressure peaks and the crystal sublimates. One more decimal of irony: the
staircase's "continuum crossing `u_c = 265.7`" was this gas bound trying to be noticed —
`n/4156 = 252.3 ≈ log₂p`, the continuous crossing, no dyadic rounding — filed two sessions
ago as a curiosity about a construction.

## 3. Why the crystal cannot condense the gas — the frames pay their way

**Crystals.** The measured concentration is not luck; it is the MDS property. Any two
codewords differ in `≥ n−k+1` places — **hard spheres of diameter half the box**. Pair
correlations in the covering count are capped at `(k−1)/n` shared coordinates, the second
moment closes, and the gas is ideal. *The same Singleton-equality rigidity that makes the
code a perfect crystal makes its covering statistics Poisson.* The crystal cannot form
droplets because its atoms cannot approach. This is the banked flat-band/no-free-couplings
fact wearing thermodynamic clothes, and it is why R309's hunt for observed condensation
(`N = 0` with `E[N] > 1`) kept coming back empty: within the crystal's own phase (special
centers, low rates) the pile-ups are real; as a mechanism for defeating *random-center*
statistics at the entropic rate they are measure-zero.

**Black holes.** The gas radius is an **informational horizon**: outside it (`δ` above the
break) *every* word is within `δ` of the code — proximity carries zero information, the
crystal's interior structure is invisible, and the only observable is the covering fact
itself. The budget is an area law: `a·log₂|B| = nH₂ + 128` — coincidence cost equals
boundary entropy plus the security margin. The prize's `δ*` is the last radius at which
proximity is still a `2^{−128}`-rare signal — the photon sphere of the code. Inside the
crystal phase (`ρ < 1/2`, or the top field sliver) the horizon retreats behind the lattice's
own Bragg radius and the crystal shows through — which is precisely when the arithmetic
(Lam–Leung, harith, the extinction tower) becomes the physics.

**Information theory.** `½ − δ* = a/n` with `a ≈ (nH₂ + 128)/log₂|B|`: the identity the
corpus derived twice (construction-side with dyadic rounding; annealed-side continuously) is
Shannon's source-channel exchange: positional entropy buys coincidences at the base-field's
bit price. The paper's KoalaBear instantiation (`|B| = 2^{31}`) breaks at `0.468` and the
prime-field flagship at `0.496` **for the same reason at different exchange rates** — the
answer to the grand challenge is not a number, it is a rate schedule in `log|B|`.

## 4. What the prize now is, stripped

- **Upper side, flagship:** done twice over — gas (Thm 4.18, the paper's own) for
  `p < 2^{255.955}`, crystal (Thm 187) above. The corrected conjecture:
  **`δ*(C) = min(gas, crystal) − 1/n`**, a continuous function of `log₂|B|` with dyadic
  corrections only in the crystal phase.
- **Lower side, flagship:** prove `ε_mca ≤ 2^{−128}` just below the gas radius. Below it,
  random centers are annealed-dead (`E ≤ 2^{−128}`) and structured centers are
  harith-controlled (Thm 186′); the open sea is everything in between — arbitrary-function
  lines, the true MCA content, unchanged from the paper's Table-1 rows-3-4 gap, but with
  the target now correctly located at the *gas* radius, not the dyadic one.
- **The other three rates:** crystal-phase; the corpus's structural program (staircase,
  harith, extinction tower, Lam–Leung) is the right theory there, and its `δ*` conjectures
  stand, now two-sided-supported at the top by Thm 187's mechanism.

## 5. Standing

**Verified [P/source]:** Thm 4.18 verbatim from the prize paper; calibration against the
paper's own Table 6 (`0.4678` vs `0.468`); the paper's stated inability to instantiate the
KKH attack (line 1949).

**Computed [M]:** the phase table (§1); the field sweep at `ρ=1/2` (gas break 520115→520194
across the range, crossing the crystal's 520192 at `2^{255.955}`); `ε_ca ≥ 1 − 2^{−15,209}`
at the corpus's conjectured safe point at the critical rung.

**Concluded:** the flagship conjecture `δ* = 1/2 − 1/256 − 1/n` is **false** for prime
fields `p < 2^{255.955}` — by the prize paper's own cited theorem, with today's
quenched/annealed measurement as the mechanism's empirical confirmation; the same conjecture
**survives** at `ρ = 1/4, 1/8, 1/16` and in the top field sliver, where the crystal binds.

**Not claimed:** that CS25's proof has been read (the PDF is proxy-blocked; the theorem is
quoted and *used numerically* by the prize paper itself, which is citable-grade); that the
lower side is closed anywhere (it is the prize); anything about extension-field
instantiations beyond noting that `|B|`, not `|𝔽|`, sets the gas exchange rate — which is
why the paper's own concrete setting breaks at `0.468` while prime-field instances break at
`0.496`.

**The program's map after this round:** the crystal was never the wrong theory — it was the
theory of the wrong phase. At the flagship rate the gas rules and the answer is continuous
thermodynamics; at the other rates the crystal rules and the answer is arithmetic. The
prize, drawn as a phase diagram, has its hardest question exactly on the coexistence line —
where the program has been standing, without the diagram, all along.
