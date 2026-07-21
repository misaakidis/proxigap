# Correction 16, and a new unconditional inequality from within-block injectivity

*2026-07-21. Prompted by the question "is there an information-theory theorem that bounds from the
upper point of view?" — the answer is **yes**, and my claim to the contrary the previous turn was
wrong. Working it out yields the first genuinely new inequality of the campaign: weak, but
unconditional and from a source not on the exhausted list. Also records why iterating it is exactly
the residue, and what the superfluidity framing gives.*

---

## 1. Correction 16 — "IT bounds entropy from below" is false

`entropy_primes_assessment.md` §2 asserted: *"Information theory bounds entropy from below … and
upper bounds on entropy have exactly one source: exhibiting a short description."*

**Wrong.** Information theory bounds entropy from *above* routinely, and that is the whole point of
the **entropy method** in combinatorics:

- **subadditivity** `H(X,Y) ≤ H(X) + H(Y)`,
- **Shearer's lemma** `H(X) ≤ (1/r)·Σ_S H(X_S)` for an `r`-cover,
- **Han's inequality**.

These *are* upper bounds on entropy, and they are used precisely to bound combinatorial counts
from above. I had assessed this route separately and correctly (`INFORMATION_THEORY_LENS.md` §3:
applied to (R4) it sees only the distance property and caps at Johnson) — and then, a few turns
later, argued from a false premise that no such tool exists. The conclusion drawn there (the
decoder framing) survives on its own terms, but the reasoning that produced it does not.

## 2. The new inequality — and it is a *conditioning* the entropy method had not been given

The right conditioning is not coordinate subsets but **blocks**, using within-block injectivity:

> **[THM]** Fix blocks `0,…,B−2` arbitrarily. Then `y_{B−1} = z − Σ_{j<B−1} y_j` is determined, and
> by within-block injectivity on proper subsets (verified 5/5) the subset `S_{B−1}` is determined.
> This holds **for every `z`**, so it bounds the max, not an average:
> ```
>       Λ_max  ≤  2^{(B−1)·d₀}  =  2^{\,n − d₀} .
> ```

**[VERIFIED]** against the trivial bound `log₂C(n,n/2) ≈ n`:

| `n` | `γ` | `d₀` | bound | trivial | bits saved |
|---|---|---|---|---|---|
| `2^5` | 1/8 | 8 | `2^24` | `2^29.2` | 5.2 |
| `2^10` | 1/8 | 256 | `2^768` | `2^1018.7` | **250.7** |
| `2^16` | 1/8 | 16 384 | `2^49152` | `2^65527.7` | **16 375.7** |

The saving is exactly `d₀ = 2γn = Θ(n)` bits, and it holds **in the open window, where Johnson does
not apply** (at `ρ=1/2`, Johnson needs `γ > √ρ(1−√ρ) = 0.207`; our window is `γ ≤ 1/8`).

**Why this counts as a fifth source.** It is not interpolation, not degree/root-counting, not
positivity, not an external algebraic relation. It is **determinism**: a sub-object is *forced* by
the rest plus the constraint. That is a real, distinct mechanism for an upper bound.

**And why it is nonetheless weak.** At `n=32, w=2, m=8` it gives `2^28 = 268 435 456` against a
measured `Λ_max = 28`. It saves `Θ(n)` bits where we need to save `Θ(n) − O(log n)`. **Exponential
improvement on trivial; still exponential.**

## 3. Iterating it is exactly the residue

The obvious next step: eliminate `k` blocks rather than one. Fixing `B−k` blocks leaves `k` blocks
whose syndromes must sum to a determined value, so the count is the `k`-fold representation number
of the sets `Y_j`. That is `O(1)` **iff** the `Y_j` have no additive structure, since the random
prediction is `(2^{d₀})^k / p^w ≤ 1` whenever `k·d₀ ≤ w·log₂p` — i.e. `k ≤ log₂ n`.

Since `B ∈ {4,…,10}` and `log₂ n ≫ 10`, **every block could be eliminated if the `Y_j` behaved
randomly**, giving `Λ_max = O(1)`. Which is precisely the counting-generic prediction.

> **So: the determinism source gives one step unconditionally, and iterating it to all `B` steps is
> exactly equivalent to the residue.** The inequality is real; the iteration is the problem.

This is the cleanest statement yet of where the difficulty sits: not in finding a mechanism, but in
the additive structure of `B` explicit sets — where `Y_0` is already known to be **maximally
dissociated** (exactly one `0/1` relation, verified), i.e. as structureless as it could be, which
is what makes the random prediction plausible and unprovable at the same time.

## 4. Superfluidity: what the framing gives

**The Landau criterion `v_c = min_p ε(p)/p` is a minimum over modes.** Our `γ_c` has that shape:
the condensate at level `d` is `C(n/d, m/d)`, largest at the smallest admissible `d` (namely `d₀`),
so `γ_c` is set by the *worst mode* — a genuine Landau-type minimum rather than a single balance.
Worth recording as structure; it does not move the value, which stays `γ_c = H(μ)/(2log₂n)`
(verified scale-free).

**The unstable range** (`γ < γ_c`) is where the condensate is super-polynomial — KKH's regime,
already known false, with "growth rate" `2^{H(μ)/(2γ)}` playing the role of the imaginary part of
the Bogoliubov spectrum. **Saturation** in the physical instability corresponds to the trivial bound
`C(n,m)`, which caps everything.

So the superfluidity picture reproduces what we have and adds one structural observation (the
min-over-modes form of `γ_c`). Consistent with the session's rule: the framing is faithful where it
is an exact correspondence, and adds nothing where it is vocabulary.

## 5. Net

- **Correction 16:** IT does bound entropy from above (subadditivity/Shearer/Han); my previous
  turn's premise was false.
- **[THM, new]** `Λ_max ≤ 2^{n−d₀}` unconditionally, at every `z`, in the open window where Johnson
  does not apply. From a fifth source — **determinism** — not on the exhausted list.
- **[DERIV]** Iterating it over all `B` blocks yields `Λ_max = O(1)` **iff** the `Y_j` lack additive
  structure — i.e. iterating is the residue.
- Superfluidity contributes the min-over-modes reading of `γ_c`; no new bound.
