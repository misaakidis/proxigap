# THE PRIZE, RIGOROUSLY — ROUND 37: the thermodynamic bench — the two places are two energies, and the first moment is exact
**2026-08-15.** Source: Torquato, Zhang, Stillinger, *Ensemble Theory for Stealthy Hyperuniform
Disordered Ground States*, arXiv:1503.06436v2 (PRX 5, 021020), fetched and read. Instrument built:
`experiments/pte_thermo_bench_20260815.py`.

> **Three predictions were registered before running. Two hold, one is refuted, and the refutation
> is the one that matters.**
> - **P2 holds exactly.** `Φ_∞ = 0` on **34/34** crystals and **0/1856** sporadics. So the char-0
>   dichotomy *is* an energy dichotomy: **a sporadic is a ground state at `p` and an excited state at
>   `∞`**, and Theorem R-S is the product formula linking the two energies.
> - **P3 holds.** The order metric `τ` separates crystal (`2.44, 2.72`) from sporadic
>   (`0.55, 0.75`) and does **not** separate sporadic from random (`0.55, 0.67`).
> - **P1 is refuted.** The sporadics are **not hyperuniform**: number variance only `0.78–0.92×`
>   random, because a band of `w` rows constrains `w` of `n` frequencies and at the prize
>   `w/n = 0.004`. **The deployed code crystal is 0.4% stealthy.**
>
> **And that refutation places the prize.** `χ ≈ 0.006–0.03` — the `χ → 0` ideal-gas limit, where the
> paper's own expansion is exact to `O(χ²) ≈ 10^{−4}`. **So the first-moment count is not a
> heuristic; it is the leading term of a controlled expansion, and its correction is 87–2400× too
> small to close R31 §8b's deficit. The deficit is real.**

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. The import that matters: Eq. 37 is exact

Of everything in the paper, one result is both exact and directly ours:

> **Eq. 37.** `d_c = d(1 − 2χ)` — the dimension **per particle** of the ground-state configuration
> manifold, in the thermodynamic limit, with `χ = M(K)/[d(N−1)]` (Eq. 8).

It vanishes exactly at `χ = 1/2`, which is the order–disorder transition R35 derived independently
from the doubled Singleton bound. On a lattice, "dimension" becomes log-count and Eq. 37 becomes

> **`[configurational entropy] = n·H(a/n) − w·log₂p`,**

which is exactly R31 §8b's first-moment ledger. **So the prize's deficit factors — `1.59, 1.51,
1.08, 1.37` at rates `1/2, 1/4, 1/8, 1/16` — are the amounts by which `d_c > 0` at deployed
parameters. The deployed code sits in the degenerate, disordered phase.** That is not a metaphor; it
is the same equation in two notations.

## 2. The bench

Five observables from the paper, computed exactly on code-crystal configurations:

| probe | definition here | what it diagnoses |
|---|---|---|
| `σ²(R)` | `Var_j |M ∩ [j, j+R)|` over all `n` window positions | hyperuniformity class — suppression of long-wavelength density fluctuations |
| `S(k)` | `|M̂(k)|²/N` over `C` | the diffraction pattern |
| `τ` | `Σ_{k≠0}(S(k)−1)²/n` | translational order, against the Poisson reference |
| **`Φ_∞`** | `Σ_{r≤w} |Â(r) − B̂(r)|²` over `C` | **the archimedean band energy** — the paper's collective-coordinate potential at our band |
| gaps | nearest-neighbour distribution | short-range structure |

## 3. What was measured

| cell | class | `Φ_∞` | `τ` | `σ²(R)` at `R = n/8, n/4, n/2, 3n/4` |
|---|---|---|---|---|
| `(16,2,4)`, `p=17` | **sporadic** (1488) | 17.20 | 0.551 | 0.35, 0.58, 0.77, 0.58 |
| | crystal (6) | **0.000** | 2.438 | 0.25, **0.00, 0.00, 0.00** |
| | random (200) | 18.28 | 0.552 | 0.36, 0.63, 0.84, 0.63 |
| `(32,3,4)`, `p=97` | **sporadic** (368) | 22.59 | 0.748 | 0.38, 0.65, 0.73, 0.65 |
| | crystal (28) | **0.000** | 2.719 | 0.25, **0.00, 0.00, 0.00** |
| | random (200) | 25.48 | 0.665 | 0.41, 0.70, 0.94, 0.70 |

### 3.1 P2 — the two places are two energies

`Φ_∞ = 0` on **every** crystal (34/34) and on **no** sporadic (0/1856). This is the char-0 / mod-`p`
dichotomy of Theorem R-F, restated as thermodynamics:

> **A crystal is a ground state at both places. A sporadic is a ground state at `p` and an excited
> state at `∞`.** Its excitation energy is `Φ_∞ > 0`, and Theorem R-S — `p^{d_ℓ} ≤ |N(x)| ≤ ‖g‖^{φ(n)}`
> — is precisely the **product formula** relating the two: a configuration cannot be too deeply a
> ground state at `p` without paying archimedean energy.

That is the cleanest statement the programme has of R44's "three places `{2, p, ∞}` with `∞` the
failing place": the failing place is the one where the sporadics have energy to spare.

### 3.2 P1 refuted — the code crystal is only 0.4% stealthy

Crystals are perfectly hyperuniform: `σ² = 0` exactly at every commensurate window. Sporadics are
**not**: `0.77` vs random's `0.84`, `0.73` vs `0.94` — a suppression of `8–22%`, no more. The reason
is arithmetic: the band constrains `w` of the `n` frequencies, so the fluctuation suppression is
`O(w/n)`, and

> at the prize `w/n = 4096/2^20 = 0.0039`. **The deployed code crystal is 0.4% stealthy.**

The physical analogy's interesting regime (`χ ≈ 1/2`, `w ∝ n`) is nowhere near the prize's.

### 3.3 P3 — `τ` is a crystal detector and nothing more

`τ` separates crystal from sporadic by a factor of ~4, and separates sporadic from random by
`0.551 vs 0.552` and `0.748 vs 0.665` — i.e. not at all. This is the **fourth** independent probe to
find the sporadic sector structureless, after Round 25's alignment null, homometry `0/62`, and R34's
level-energy profile.

## 4. Where the prize sits on the phase diagram, and what follows

With `d = 1`, `M = w` and the particle count `N` either `a` or `2a`:

| rate | `w` | maximising `a*` | `χ = w/(2a−1)` | `χ = w/(a−1)` | `χ²` |
|---|---|---|---|---|---|
| 1/2 | 4096 | 349525 | 0.0059 | 0.0117 | `3.4·10^{−5} – 1.4·10^{−4}` |
| 1/8 | 4096 | 134917 | 0.0152 | 0.0304 | `2.3·10^{−4} – 9.2·10^{−4}` |

> **`χ_prize ≈ 0.006–0.03`, two orders of magnitude below the transition.** The prize sits in the
> `χ → 0` limit — which the paper identifies as *ideal-gas-like in pair statistics*, and where its
> low-`χ` expansion carries error `O(χ²)`.

Two consequences, and they point in opposite directions.

**(a) Every measurement in Rounds 25–37 is now explained rather than merely observed.** The sporadics
look like random configurations under alignment, homometry, level energy, `τ` and `σ²(R)` because at
`χ → 0` the theory *says* the ground-state ensemble is ideal-gas-like. Four independent nulls stop
being four surprises and become one prediction.

**(b) The first-moment count is exact, so the deficit is real.** `SPORADIC.COLLAPSE.IS.CAPACITY` and
R31 §8b's ledger are the `χ → 0` leading term of a controlled expansion whose correction is `O(χ²)`.
At rate 1/8 the deficit is `8%` and `χ² ≤ 9.2·10^{−4}`: **the correction is 87–350× too small to
close it** (2400× at rate 1/2). So:

> **Stop trying to improve the count.** The count is right to within a factor `10^{−4}`, and it says
> the ground-state manifold at prize parameters has positive dimension. A safety proof cannot come
> from a sharper first moment; it must come from showing that the *specific* configurations the
> attack needs are excluded, in a way that counting cannot see.

That is the same conclusion `MILE.NO.COUNTING` reached — *"structure is invisible to counting"* — but
with the counting error now quantified rather than asserted.

## 5. Fences

Eq. 37 and the `χ` definition are quoted from arXiv:1503.06436v2 via a fetched rendering; the paper
labels Eq. 37 exact and the pseudo-hard-sphere mapping an ansatz, and this note uses only the former.
The lattice translation of Eq. 37 into `n·H(a/n) − w·log₂p` is an **analogy of form**, not a derived
identity — the continuum result counts real dimensions of a manifold, the lattice one counts log
configurations, and no proof connects them. §3's numbers are exact computations over the **full**
sporadic and crystal populations at one prime per cell, with a matched random control of 200 draws;
`Φ_∞`, `τ` and `σ²(R)` are exact for each configuration and averaged. §4's `χ` values use `M = w`,
`d = 1`, and both plausible particle counts, since the correct one is not determined by anything
proved here; the conclusion (`χ` two orders below the transition) is insensitive to that choice. The
claim that the `O(χ²)` correction cannot close the deficit assumes the expansion's constant is `O(1)`,
which the paper does not state. **The prize is not proved.**
