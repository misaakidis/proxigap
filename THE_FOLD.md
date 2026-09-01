# THE_FOLD
### The campaign's central operation, and its laws: perfect reconstruction, the comb, the degree register, the stabilizer dichotomy, and the aliasing spread

**2026-09-01, F lane, round F001–F002.** The fold `x ↦ x²` is the operation every
part of this campaign runs through — FRI's round, the tower's step, the block-spin
RG, the sampler's decimation — and it had no owning document. `THE_TORSION.md`,
`THE_OBJECTS.md`, `THE_ADDRESS_ROWS.md`, `THE_FILTRATION.md` and `THE_PHYSICS.md`
all exist; this one closes the gap.

Everything below is `[T]` — derived and measured this session, exactly where
exactness is available. Harnesses: `experiments/f001_degree_register.py` (ℂ),
`experiments/f001b_degree_register_exact.py` (exact over `𝔽_p`),
`experiments/f002_fold_aliasing.py`. Tags: `[T]` proved + measured · `[M]`
measured only · `[DERIV]` a reading over proved content · `[OPEN]`.

**Depends-on:** the polyphase identity `f(x) = A(x²) + xB(x²)` (R139);
`GEOMETRIC_PRIZE.md` §15.1 (the rung coordinate); `objects.md` §B4 (the
half-distance barrier); `QUANTUM_ALGOS.md` QA-4 (the bond-dimension bound);
`QFT_AND_FACTORING.md` §1 (the qubit factorisation).

---

## 1. The two halves, and the conservation law `[T]`

Write the fold's halves on `μ_{n/2}`, `y = x²`:

> `foldT f(y) = f(x) + f(−x)`  ·  `foldO f(y) = (f(x) − f(−x)) / 2x`

so that `foldT f = 2A` and `foldO f = B` in `f(x) = A(x²) + xB(x²)`. Then

> ### **`2‖f‖² = ‖foldT f‖² + 4‖foldO f‖²`** — exact. Measured to `5.9e-16` over `v = 2…10`, 200 random `f` each; reconstruction from `(foldT/2, foldO)` to `6.3e-16`.

**Corollary.** `f ↦ (foldT f, foldO f)` is a linear isomorphism
`H_n → H_{n/2} ⊕ H_{n/2}`, unitary up to explicit constants. **`foldT` alone is a
partial trace, not a dissipation.** The identity follows from
`l2Sq_defect_eq_odd_energy` and `isEvenFn_iff_foldO_eq_zero` (both already
sorry-free in `Proxigap/univ/Completeness.lean`) together with `|x| = 1` on `μ_n`
— and that modulus is the only place the archimedean completion enters. At the
place `p`, exactness is Maschke (2 invertible mod `p`) and there is no defect to
account for in the first place.

`[DERIV]` The "information-loss" reading of the fold is therefore the norm of a
register the formalisation constructs and then declines to carry. The recorded
Hofmann–Schneider / Page-curve collision (`handoff_quantum_layer.md` §6) is a
partial trace, not a loss; what survives of it is the standing open question
*"no map from energies to evolutions"* — a coarse-graining is not a time
evolution. Graded as a reading, not a result.

## 2. The fold is a comb filter pair `[T]`

On pure frequencies `χ_i(x) = x^i`, measured exactly at `n = 64`:

| | `i` even | `i` odd |
|---|---|---|
| `foldT χ_i` | `2·χ_{i/2}` | **exactly 0** |
| `foldO χ_i` | **exactly 0** | `χ_{(i−1)/2}` |

`foldT` sums samples separated by half the domain — transfer function
`1 + z^{−n/2}`, the response of a cavity with round-trip delay `n/2`. Even
harmonics pass with gain 4, odd harmonics are annihilated with exact nulls, and
`foldO` is the complementary comb.

> ### **The fold is a two-channel perfect-reconstruction filter bank (a quadrature-mirror pair); the tower is a multiresolution analysis; `A(z²) + zB(z²)` is the polyphase decomposition.** §1's conservation law is that bank's power-complementary condition.

**Fence.** The comb has two tooth values, `4` and `0`: **one bit of frequency
selectivity per fold**. The filters are FIR with no poles — the flattest possible
two-channel split, not a resonator. "Resonance" is exact as *filter* language and
a pun as *physics*-resonance: there is no pole, no width, and no matching
condition that can fail. S121 §5 generated a resonance-quantization prediction
from this structure and refuted it in-round.

## 3. The degree register — and where the `+1` lives `[T]`

Under `ℂ[μ_{2^v}] ≅ (ℂ²)^{⊗v}` the degree lives in the frequency register and its
binary expansion is a qubit configuration. Measured over every degree at
`v = 3…8`, three random `β` each — 1512 folds, 0 failures:

> ### **`deg → ⌊deg/2⌋ = deg >> 1`, exactly, always. The dimension `k = deg+1 → ⌈k/2⌉` — a shift *plus a rounding*.**

So **`deg` is the covariant coordinate of the fold and the dimension is not**, and
the `+1` is precisely the term that breaks the covariance. It fires exactly when
`deg` is even, hence

> **rounding debt of a tower = the number of 0-bits in `deg`.**

This is §2 restated: the fold is a one-bit frequency comb, so it right-shifts the
frequency index. Same fact, two languages.

## 4. The stabilizer dichotomy `[T]`

`RS_deg` is the span of frequencies `{0,…,deg}`. Its projector is a stabilizer
projector iff that set is an affine subspace of `𝔽₂^v` iff `deg+1` is a power of
two iff **`deg` is all-ones in binary**. `QFT_AND_FACTORING.md` §1 states the
projector for *rate `2^{−r}`* — that is exactly the all-ones case, and **for every
other degree the code is not a stabilizer code.** Verified on all degrees below
`2^14`, 0 violations:

> ### **non-stabilizer levels of the tower = `bitlen(deg) − leadrun(deg)`** (the index of the topmost 0-bit, +1; zero iff all-ones).

| `deg` | binary | rate | non-stab levels | roundings |
|---|---|---|---|---|
| 126 | `1111110` | 0.4961 | 1 | 1 |
| **127** | **`1111111`** | **0.5000** | **0** | **0** |
| 128 | `10000000` | 0.5039 | 7 | 7 |
| 129 | `10000001` | 0.5078 | 7 | 6 |
| 191 | `10111111` | 0.7500 | 7 | 1 |
| 255 | `11111111` | 1.0000 | 0 | 0 |

The all-ones degrees are `1, 3, 7, …, 127` — precisely the power-of-two rates.
**The prize's tower `127→63→31→15→7→3→1→0` is a stabilizer code at every level
with zero rounding anywhere, and one coefficient either side destroys it.** Rate
`1/2` is the maximal degree at which the whole tower stays inside the stabilizer
family.

## 5. The rank law, and where the entanglement handle dies `[T]`

Exact Gaussian elimination over `𝔽_p`, `μ_{2^v} ⊂ 𝔽_p^×` (`p = 257`, `12289`) —
2958 cuts. One mismatch, at the non-generic locus a small field makes reachable
(`p = 257`, `deg = 26`, `k = 4`); 40/40 redraws give the predicted value, and it
is clean over `p = 12289`.

> ### **rank at cut `k` = `min(deg+1, 2^k, 2^{v−k})`.**

A cut is *informative* — rank below the maximum possible — only while
`deg+1 < 2^{min(k, v−k)}`. Largest informative degree, verified `v = 6, 8, 10, 12,
14, 16`: **`2^{⌊v/2⌋} − 2`**, i.e. rate below `≈ 2^{−⌈v/2⌉} = 1/√n`.

> ### **At the prize (`v=8`, `deg=127`) all seven cuts saturate.** QA-4's `bond dimension ≤ deg+1` remains a correct no-go for quantum advantage and is **vacuous as a structural handle at rate 1/2**: codeword states there are maximally entangled across every place-value cut, so entanglement cannot separate codewords from non-codewords. Any area-law or entanglement-counting attack is dead at the prize's parameters. `[negative, decisive]`

**The ε-rank compression is archimedean and absent in characteristic `p`.** Same
states, same middle cut, `v = 10`:

| `deg` | exact rank over `𝔽_12289` | ℂ ε-rank @1e-9 | @1e-6 | @1e-3 |
|---|---|---|---|---|
| 7 | 8 | 6 | 5 | 3 |
| 15 | 16 | 8 | 6 | 4 |
| 31 | 32 | 9 | 7 | 5 |
| 63 | 32 | 12 | 9 | 6 |

`QUANTUM_ALGOS.md` recorded this as a numerical wrinkle and fenced it as not a
claim about algebraic rank. The exact side upgrades the fence: the compression is
the clustered Vandermonde on the archimedean circle, and **it does not exist in
char `p`** — not "we cannot tell", but "it is not there". R170's rule applies
verbatim: never certify the arithmetic half with a smooth `ℓ²` object.

## 6. The aliasing spread `[T]`, and its scope `[fence]`

The protocol's fold projects `2 → 1`: it keeps `D_β = A + βB` and drops the
orthogonal combination. **FRI is succinct precisely because it discards §1's
purifying register at every round.** Aliasing is what that discard costs, and with
`e = f − c` for a fixed codeword `c`:

- **Support.** `π(x) = x²` is 2-to-1, so folded relative distance `≥ δ`, with
  equality exactly at fully antipodally-paired errors (measured `1.0000` at every
  δ tested); random errors go to `2δ − δ²`. Folding never shrinks relative
  distance.
- **Cancellation.** `A_e(y) + βB_e(y) = 0` iff `e(−x)/e(x) = −(β+x)/(x−β)` — one
  linear condition per aliased position. Measured: 962 of 963 doubly-corrupted
  positions admit exactly one killing `β` (the exception has `B_e(y) = 0`).
- **Adversarial alignment.** Solving that condition everywhere at once: for *any*
  target `β*` there is an error of relative weight `0.31` folding to weight
  **exactly 0** at `β*` and to full weight elsewhere. Verified 5/5.
- **The spread.** `β ↦ −(β+x)/(x−β)` is Möbius with determinant `−2x ≠ 0`, hence
  injective in `β`. Therefore:

> ### **The aliasing kernels `K_β = {e : e folds to zero at β}` are `|𝔽|` subspaces of dimension `n/2`, pairwise intersecting trivially — a partial spread. Every nonzero error lies in at most one.** Fold soundness follows with **no union bound**: advantage exactly `1/|𝔽|` per round from this mechanism.

**Scope fence, in rung coordinates.** All of §6 presupposes a single codeword `c`
to subtract, i.e. `δ < (1−ρ)/2`. In `GEOMETRIC_PRIZE.md` §15.1's coordinate
`a = n(1−ρ−δ)`, at the prize:

| capacity | Elias | `δ*_list` | `δ*_mca` | Johnson | **unique decoding** |
|---|---|---|---|---|---|
| rung 0 | rung 1 | **rung 2** | **rung 3** | rung 53 | **rung 64** |

So §6 lives at **rung 64** and the challenge lives at **rungs 2–3**. It does not
reach the community's provable region, let alone `δ*`. It is an independent
rederivation of `objects.md` §B4's classical half-distance barrier (`m₂ ≥ k`, the
interpolation floor) in filter-bank costume, and it fails for B4's reason: past
rung 64 there is no `c`, so there is no `e` whose subspace membership could be
tested. **There is no QMF theorem to lift.**

---

## Fences

- §§1–6 are measured at the stated ranges; §§1, 5 also hold exactly over `𝔽_p`,
  §§3, 4 are combinatorial and exhaustive at their ranges. None is in Lean, and
  §1 is a two-line corollary of theorems that are.
- §1's closing paragraph and §2's "resonance" verdict are `[DERIV]` — readings
  over proved content, in the class this corpus measures at ~30% survival. The
  identities above them are not in that class.
- §4's "exceptional point" is a statement about the register. **It bounds no
  proximity gap and carries no soundness consequence** — whether soundness tracks
  `bitlen(deg) − leadrun(deg)` is `[OPEN]` and untested. Deployed FRI pads to a
  power of two, so the count is 0 in practice.
- §5's rank law is generic in the coefficients; the `p = 257` mismatch is the
  non-generic locus, not a counterexample. The ℂ column is tolerance-dependent by
  construction.
- §6's `1/|𝔽|` is the contribution of *this* mechanism in the unique-decoding
  regime only. It is not a soundness theorem for FRI.
- Nothing here moves `δ*`. The negatives (§5's vacuity at rate 1/2, §6's rung-64
  ceiling) are the round's most valuable output: two attacks priced and closed
  before they were funded.

**The prize is not proved.** But the fold now has its own laws written down in one
place: it is a lossless two-channel bank whose halves are complementary combs, it
right-shifts the degree exactly and pays its rounding in the degree's zero-bits,
it keeps the whole tower inside the stabilizer family exactly at the prize's rate,
its entanglement says nothing at that rate, and its aliasing is a transverse
spread that stops sixty-one rungs short of the challenge.
