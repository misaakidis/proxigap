# INSIGHTS — the phase session: what δ* is, what FRI should do about it, and what
# coding theory gets out of it

*Consolidated readout of one session's work (2026-08-12), written to be usable by someone who has
not read the rounds. Sources for every number are the notes named inline; the two papers added this
session are digested in `refs/DIGEST_cs25_2025-2046.md` and `refs/DIGEST_ggsw26_2607.08516.md`.*

---

## 1. The one-paragraph version

The MCA break radius `δ*` of a Reed–Solomon code is the **minimum of two mechanisms**, and they are
**phases of one system**. The **GAS** is annealed covering: random words swallowed by the code's
balls, arithmetic-free, governed by one exchange rate — *each agreed position costs `log₂|B|` bits
of coincidence, paid out of the word's `nH₂(δ)` bits of positional entropy* (CS25; their own form:
the attack fires when the agreement gap `n−f−k ≤ n/log₂q`). The **CRYSTAL** is the coset/comb
construction: Lam–Leung-rigid, dyadic, hoarding codewords at special centers. Whichever breaks
farther below capacity binds. At the prize's four rates the split is clean: **`ρ = 1/2` is gas,
`ρ = 1/4, 1/8, 1/16` are crystal.** The corrected conjecture is therefore not a number but a **rate
schedule in the base-field bit-size**:

> **`δ*(𝒞) = min(gas, crystal) − 1/n`**, with dyadic structure only in the crystal phase.

The entropy-form ceiling (`H_q(δ) ≤ 1−ρ−η`) is **CS25's**, published Dec 2025. What is ours is the
`min` with the crystal branch, the phase boundary, and the instantiation of the crystal attack for
prime fields with smooth domains.

## 2. Why only rate ½ is gas — and why that is not a coincidence

The gas wins iff `H₂(δ) > u*·log₂p/n ≈ 0.985`. Only **maximal entropy** clears that bar, and entropy
is maximal exactly at the **self-dual rate** `ρ = 1/2`. At the symmetric rate the word-gas pressure
peaks and the crystal sublimates; at lower rates the horizon retreats behind the lattice's own Bragg
radius and the arithmetic (Lam–Leung, the extinction tower) becomes the physics.

`H₂` at the break: **0.99995** at `ρ=1/2` against **0.816 / 0.556 / 0.346** at `1/4, 1/8, 1/16`.

## 3. Why the crystal cannot condense the gas — the MDS hard-sphere argument

We measured it and then explained it. **Measurement** (`ACC.CONCENTRATION`): exhaustive per-word
enumeration of all `C(16,8) = 12870` interpolants, seven primes sweeping the annealed count across
its crossover, smooth vs random domain, 2500 words/cell. Result: `Pr[X>0] = 1 − e^{−E}` to within a
few percent, **everywhere, both domains**, with the one outlier dying on an independent-seed
re-check. **Mechanism**: RS is MDS, so any two codewords differ in `≥ n−k+1` places — *hard spheres
of diameter half the box*. Pair correlations cap at `(k−1)/n`, the second moment closes, the gas is
ideal.

> **The same Singleton rigidity that makes the code a perfect crystal makes its covering statistics
> Poisson.** The comb pile-ups are real, but they sit at special centers of vanishing measure and
> cannot move a random word's probability.

This is also why the program's decade-long hunt for observed condensation (`N = 0` where `E[N] > 1`)
kept coming back empty.

## 4. `δ*` and `c` as objects

- **`c` (the sublattice index) is a scale spent in two Fourier-dual currencies**: resolution
  `q = c−1` in reciprocal space (pinned structure factors), entropy `C(n/c − 1, t)` in real space.
  Their product is pinned, `c·(n/c) = n` — a discrete uncertainty relation, and not by analogy: a
  union of cosets of `μ_c` **is** a comb, the Donoho–Stark equality case. **The construction's trade
  is Poisson summation.**
- **`c` lives on a chain** (`c | n = 2^t`), the same 2-adic depth coordinate as the `v₂`-shells and
  the fold tower. So the margin has **no small denominations**: you need 1 grid point, the coins come
  in 4096s, and the smallest coin costs half your entropy.
- **`δ*` is an integer in disguise.** Exactly: `δ_{C.7}(s) = (1−ρ) − 1/s` equals the
  Shangguan–Tamo radius `δ_ℓ = (ℓ/(ℓ+1))(1−ρ)` **iff `ℓ+1 = (1−ρ)s`**. So `δ*`, the block count,
  and the ST20 rung are **one integer in three charts**, and `c` is its reciprocal.

## 5. For FRI and deployed STARKs

**(a) The binding parameter is `|B|`, the field the *domain* lives in** — not the extension where
sampling happens. `δ*` is a schedule in `log₂|B|`, which is why the prize paper's own KoalaBear
instantiation breaks at `δ = 0.468` while prime-field instances break near `0.496`: same mechanism,
different exchange rate.

**(b) Small-field families are the exposed ones.** For 31-bit bases (BabyBear, KoalaBear, M31) the
gas horizon at rate ½ sits near `1/2 − 1/31`. Any "conjectured soundness" configuration operating
inside that horizon has `ε_ca ≈ 1` at the batching step — the prize paper's Table 6 says this for
one setting; the schedule says it for all of them, per rate. CS25 make the same point via
`[FS25]`, and their `n−f−k ≤ n/log₂q` is the cleanest deployable form of the rule.

**(c) A design principle: horizon-aware folding.** FRI degrades distance per round while halving
`n`; the gas horizon moves with `(n, |B|)` each round. Budget **each fold against its own round's
gas radius** rather than against one global capacity conjecture. The conjecture to deploy against:
`ε_mca ≲ n/|𝔽|` for `δ ≤ min(gas, crystal) − 1/n`, and `≈ 1` beyond — replacing "up to capacity"
folklore with a boundary that has explicit attacks sitting on it from above.

**(d) The concrete numbers worth checking in production.** For the classic 252-bit StarkWare prime
(`2^{251} + 17·2^{192} + 1`) at `n = 2^20`, `ρ = 1/2`, the gas gap is ≈ 4178, putting `δ*` about 80
grid points **below** the dyadic value `1/2 − 1/256`. Small, but it is the kind of margin these
systems are configured against.

## 6. For coding theory

**(a) The damage-graded fibre method** (`ACC.DAMAGE`) is a standalone technique. The wall priced
every collision uniformly; the true damage of a weight-`t` collision is `f_t = C(m−t,(m+1−t)/2)`,
decaying ~1 bit per unit weight, while the shell count grows only ~0.30 bits per unit weight.
Multiplying the slopes turns a divergent-looking budget into a convergent sum. It both **instantiates
KKH-type attacks where the prize paper says it cannot** (its line 1949: *"we do not know a large
family of sets `F` so that `Λ_F` is large"*) and **excludes them elsewhere**.

**(b) Useful families are systematic extinctions** (`ACC.EXTFAMILY`). A `(G,r,q)`-useful family is
exactly a family of configurations with **prescribed low-order structure factors** (`p_j(S)` is the
diffraction amplitude of `1_S` at row `j`); the systematic way to prescribe them is a **sublattice**,
whose centering extinctions kill the low rows. One-line proof via
`∏_{α∈βT}(Y−α) = Y^c − β^c`. Corollary C.7 is the `c = 2` rung of a tower.

**(c) Every ST20 rung `ℓ ≥ 7` fails for `μ_{2^20}` at rate ½** (`ACC.RUNGLADDER`) — i.e. the smooth
evaluation configuration is very far from higher-order MDS. The ST20/higher-order-MDS route to `δ*`
is therefore **closed**, not merely hard.

**(d) The random/structured divide has a name now.** GGSW26 gets capacity-approaching proximity gaps
for random linear, random-evaluation RS, and LDPC ensembles, with `ε ≈ nℓ(1−R)/(ηq)`. In phase
terms: **random evaluation points have no crystal phase** — no sublattice, hence no useful family —
so only the gas obstructs them, and the gas is the well-behaved half. The prize's difficulty is
*entirely* the crystal, i.e. entirely the smoothness of `ℒ` that FFT-friendliness demands. Their
row-span-constrained LCL framework is offered as a general tool; **whether smooth domains satisfy such
a property is the sharpest form of the prize paper's own derandomization question (§7, direction 6)**,
and is open.

## 7. Where the prize actually stands

| piece | status |
|---|---|
| upper side, `ρ=1/2`, `p < 2^{255.955}` | broken at the gas radius — **CS25's theorem** (Thm 1/Cor 1) |
| upper side, top field sliver + other rates | crystal mechanism, Thm 187 — ours, conditional on `(DG)` |
| **lower side** — `ε_mca ≤ 2^{−128}` anywhere above Johnson | **completely open** |
| proven-safe radius at `ρ=1/2` | still `≈ 1 − √ρ = 0.293` (BCHKS25) |

**The open problem, located precisely.** Stratify centers by comb-correlation. The *generic*
stratum is annealed-dead below the gas radius; the *crystalline* stratum is harith-controlled. **The
prize is the middle strata** — centers partially correlated with the crystal — and what is needed is
an inequality that degrades the rigidity bound **continuously** in a center's distance from the comb,
so that the counting end and the rigidity end meet. That is where a genuinely new technique has to
be invented, and it now has a name and a shape.

## 8. Method lessons banked this session

- **Read the repo before believing a construction is new.** The extinction tower took a round to
  build and one grep to find already machine-checked in `Tower.lean`.
- **When two ladders index the same coordinate, compare them rung by rung.** `ROUTES.md` R2
  optimised radius and concluded about rungs; the conclusion was false.
- **Check the section header, not just the theorem.** CS25's Thm 3 lives under a standing `d ≥ 2`
  extension hypothesis; the flagship needed Thm 1 instead.
- **Calibrate against the source's own table before trusting an implementation.** Ours reproduced
  the prize paper's Table 6 to `4×10^{−4}`, which is what made the rest credible.
- **Evaluate a fit on the data it was fitted to** — `c ≈ 0.19` was refuted by the measurements
  printed beside it.
