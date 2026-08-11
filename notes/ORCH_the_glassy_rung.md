# THE GLASSY RUNG: the bottom of the weight ladder attacked with the archimedean–2-adic coupling — the
# weight-16 stratum splits into THREE PARITY SUB-STRATA with explicit flatness gates, and the annealer
# says the hardest gate sits BELOW THE GROUND STATE. **Theorem 114 (the flatness squeeze, [P]): for a
# weight-16 accident at the critical rung, `\mathcal N(v) = 2^tp` (Thm 111), so the geometric mean of
# `x_ζ := |V(ζ)|^2` is `G_0^2 = (2^tp)^{2/128}` while the arithmetic mean is EXACTLY `w = 16` and the
# variance is EXACTLY `Δ` (the negacyclic autocorrelation energy). Cartwright–Field
# (`\mathrm{AM}−\mathrm{GM} ≥ σ^2/2b`) plus the bootstrap `b ≤ w+\sqrt{mΔ}` gives the closed-form gates**
# > **`t=1: Δ ≤ 151`  `t=2: Δ ≤ 71`  `t=3: Δ ≤ 19`** — against the support-free mean `E[Δ] = 240`.
# **And `t` is decided by PARITIES (the 2-adic Mahler digits of `v`): `t ≥ 2 ⟺ Σ_j\binom j1 v_j` even,
# `t ≥ 3 ⟺` additionally `Σ_j\binom j2 v_j` even. Each 2-adic digit of coincidence HALVES the archimedean
# room: the `λ`-adic and archimedean constraints are directly coupled, and the coupling has a sign — more
# `2`-adic depth forces more flatness. At `w = 17` the same chain gives `Δ ≤ 1509` against mean `272`:
# VACUOUS. The squeeze lives on rung 16 alone — one rung of quasi-perfection, then free.**
# **Theorem 115 (the mean identity, [P+M]): for EVERY support, `\mathbb E_{\text{signs}}[Δ] = w(w−1) −
# 2n_{m/2}`, where `n_{m/2}` is the number of support pairs at negacyclic distance `m/2` (those
# self-cancel through `ζ^{m/2} = ±i`). Measured over `2×10^5` random weight-16 vectors at `m=128`: mean
# `238.17` vs predicted `240 − 2·120/127 = 238.11`. The gates are therefore deviations to `63\%`, `30\%`,
# and `8\%` of the mean, and measured `P[Δ ≤ 151] = 2.2\%`, `P[Δ ≤ 71] = P[Δ ≤ 19] = 0` in `2×10^5`
# samples.**
# **Theorem 116 (the Bernasconi identification + THE ANNEALER'S VERDICT, [P+M]): minimizing `Δ` over
# signs on a fixed support is a sparse negacyclic LOW-AUTOCORRELATION (Bernasconi/LABS) problem — the
# canonical glassy Hamiltonian, golf-course landscape, no known nontrivial lower bounds (the merit-factor
# problem). Annealed over supports and signs (`10` restarts, `2.5×10^5` steps): best per restart
# `40,50,50,52,52,54,54,56,56,58` — GROUND SCALE `Δ_{\min} ≈ 40`. Verdict on the gates: `t=1` (`151`)
# passable with room; `t=2` (`71`) passable; **`t=3` (`19`) NOT REACHED — the best state found in the
# entire search is `2×` above the gate. REGISTERED CONJECTURE: `Δ_{\min}(w{=}16, m{=}128) > 19`, which
# would kill the `t=3` sub-stratum unconditionally — a PRIME-FREE, finite, purely combinatorial kill
# target, the first the program has produced.**
# **AND THE FRUSTRATION DICHOTOMY [M]: the annealer's ground state has
# `\mathcal N = 2^2·257^3·7681·c` with `c` a `208`-bit cofactor — `257` and `7681` are BOTH `≡ 1 \bmod
# 256`, exactly the minimal split primes of Theorem 111. Flat vectors have norms rich in small split
# primes; an accident needs odd part equal to ONE `252`-bit prime. The two demands pull opposite ways:
# flatness is achieved by `2`-adically structured, split-smooth vectors, and primality of the norm is
# precisely the destruction of that structure. The bottom rung is frustrated in the spin-glass sense —
# which is the metastability reading made concrete.**
#
# **BIT-GAIN 0.0000 on the wall. Gained: the bottom rung's three-way parity split with explicit gates,
# a support-free mean identity, a measured ground scale, and one registered prime-free kill target.**

*Round output. **[P]** proved, **[M]** measured (`experiments/labs_sampling.py`: `Δ` distribution at
`m=128`; `experiments/labs_anneal.py`: incremental simulated annealing + exact tower norms;
`experiments/accident_flatness.py`: flatness of real min-weight accident vectors at `u=32`). Continues
`ORCH_the_flatness_barrier.md` (Thms 109–113) into the most promising direction it opened: the coupling
of the `2`-adic and archimedean constraints at the bottom rung. No subagents used.*

---

## 1. Theorem 114 — the flatness squeeze, and the `2`-adic coupling **[P]**

Let `v` be a weight-`16` accident at the critical rung. By Thm 111, `\mathcal N(v) = 2^tp`, `t ∈ \{1,2,3\}`.
Put `x_ζ := |V(ζ)|^2` over the `m = 128` conjugates. The program's three exact facts about `x`:

| statistic of `\{x_ζ\}` | value | source |
|---|---|---|
| arithmetic mean | `w = 16` exactly | `Σx = mw` (Thm 107, Ramanujan sums) |
| variance | `Δ = Σ_{d≠0}\tilde A(d)^2` exactly | Thm 109 (fourth moment) |
| geometric mean | `\mathcal N^{2/m} = (2^tp)^{1/64} =: G_0^2` exactly | definition of the norm |

**Cartwright–Field** (`x ∈ (0,b]`): `\mathrm{AM} − \mathrm{GM} ≥ σ^2/(2b)`, i.e. `Δ ≤ 2b\,(w − G_0^2)`.
And a single conjugate's deviation is bounded by the whole variance: `(b−w)^2 ≤ mΔ`, so `b ≤ w+\sqrt{mΔ}`.
Substituting and solving the fixed point (`p = 2^{252.15}`):

| `t` | `G_0^2 = 2^{(t+252.15)/64}` | gap `w−G_0^2` | **gate `Δ ≤`** | as fraction of mean `240` |
|---|---|---|---|---|
| 1 | `15.512` | `0.488` | **`151`** | `63\%` |
| 2 | `15.681` | `0.319` | **`71`** | `30\%` |
| 3 | `15.852` | `0.148` | **`19`** | `8\%` |

Per-conjugate annulus at `t=1`: `b ≤ 16+\sqrt{128·151} = 155`, so `|V(ζ)| ≤ 12.5` (vs trivial `16`); and the
one-small-conjugate extremal gives `x_ζ ≥ 0.115`, `|V(ζ)| ≥ 0.34`. **Every one of the `128` conjugates of a
weight-16 accident lies in a fixed annulus; none may vanish even approximately.**

**The `2`-adic side of `t`.** `t = v_λ(V)` (`λ = 1−ζ`, `v_2(\mathcal N) = v_λ(V)` by Galois-stability of
`(λ)`). Expanding `V(ζ) = Σv_j(1−λ)^j` in powers of `λ` — the finite-difference/Mahler expansion —

> `V ≡ Σ_jv_j \;−\; λΣ_j\tbinom j1v_j \;+\; λ^2Σ_j\tbinom j2v_j \pmod{λ^3}`, and rational even integers
> have `v_λ ≥ 128`, so:
> **`t ≥ 1 ⟺ w` even (automatic); `t ≥ 2 ⟺ Σ_j jv_j` even; `t ≥ 3 ⟺` additionally `Σ_j\tbinom j2v_j` even.**

> **The trichotomy `t ∈ \{1,2,3\}` is decided by two parity bits — the second and third 2-adic Mahler
> digits of `v` — and each digit of coincidence roughly halves the archimedean room (`151 → 71 → 19`).**
> A generic sign pattern has each parity with probability `1/2`, so the three sub-strata carry `1/2`,
> `1/4`, `1/4` of weight-16 vectors, with gates in the *opposite* order of their sizes.

**Where the squeeze ends.** At `w = 17` (odd, so `t = 0`, `\mathcal N = p`): gap `= 17 − 15.345 = 1.655`,
fixed point `Δ ≤ 1509` against mean `w(w−1) = 272` — **vacuous**. The squeeze is a one-rung phenomenon:

> **the weight ladder's proved phase diagram: `w ≤ 15` — empty (Hadamard floor); `w = 16` — quasi-perfect
> glassy shell (this round); `w ≥ 17` — archimedeanly unconstrained (Thm 112's saturation).**

## 2. Theorem 115 — the support-free mean identity **[P + M]**

For fixed support and independent uniform signs, expanding `Δ = Σ_{d≠0}\tilde A(d)^2` and killing cross
terms: each unordered support pair contributes its two ordered images to slots `d` and `m−d` — distinct
slots except at `d = m/2`, where `ζ^{m/2} = ±i` makes the two contributions cancel identically. Hence

> **`\mathbb E_{\text{signs}}[Δ] \;=\; w(w−1) \;−\; 2\,n_{m/2}(\text{support})`** — independent of the
> support apart from its distance-`m/2` pair count, and `= w(w−1)` for generic supports.

**[M]** `2×10^5` random weight-16 vectors at `m = 128`: mean `238.17` against the predicted
`240 − 2·\mathbb E[n_{64}] = 240 − 2(120/127) = 238.11`; std `54`; quantiles (1/5/50/95%):
`142/164/232/336`; **`P[Δ ≤ 151] = 0.0217`; `P[Δ ≤ 71] = P[Δ ≤ 19] = 0` in the whole sample.**

*(The measurement corrected the draft of this theorem: I first wrote `\mathbb E[Δ] = w(w−1)` exactly, and
the sampled `238.17` exposed the missing distance-`m/2` self-cancellation before the claim was banked —
the deficit `1.89` matches `2·120/127` to three digits.)*

## 3. Theorem 116 — the Bernasconi identification and the annealer's verdict **[P + M]**

Minimizing `Δ` over signs on a fixed support is the **low-autocorrelation sequence problem**
(Bernasconi model / LABS, in its sparse negacyclic form): `Δ` is a 4-spin Hamiltonian in the signs, the
canonical golf-course energy landscape, famously glassy, and with **no known nontrivial lower bounds** —
the merit-factor problem, open since the 1970s. Consequences of the identification: (i) the bottom-rung
accident question inherits LABS's status — nobody can currently *prove* `Δ_{\min}` large; (ii) but LABS is
among the most heavily searched problems in combinatorial optimization, so *empirical* ground scales are
meaningful.

**[M] Annealed** (moves: sign flips + support relocations, incremental `O(w)` updates, `10` restarts):

```
best per restart: 40, 50, 50, 52, 52, 54, 54, 56, 56, 58        ground scale ~ 40
gates:  t=1: 151  << PASSABLE (2.2% of random vectors, far above ground)
        t=2:  71  << passable (ground states exist below)
        t=3:  19  << NOT REACHED — best found is 2x above the gate
```

> ### REGISTERED KILL TARGET
> **Conjecture: `Δ_{\min}(w{=}16,\ m{=}128,\ \text{ternary negacyclic}) > 19`.** If proved, the `t=3`
> sub-stratum (`\mathcal N = 8p`, one quarter of weight-16 sign patterns) is EMPTY at the critical rung —
> unconditionally, for every prime. This is a finite, prime-free statement about ternary sequences alone:
> the first sub-stratum kill target the program has produced that involves no arithmetic at all.

*(Honest status: an annealer bounds `Δ_{\min}` from above, never below; `40` is a ceiling on the truth.
The gap `40` vs `19` is a factor `2` — close enough that the conjecture needs a proof, not more search.
`Δ ≤ 71` (`t=2`) is on the other side of the ground state and cannot be killed this way.)*

## 4. The frustration dichotomy **[M]**

The annealer's best state (`Δ = 40`) has exact tower-norm factorization

> `\mathcal N = 2^2 · 257^3 · 7681 · c`, `c` a `208`-bit cofactor, `\log_2\mathcal N = 246.8` —

and `257 ≡ 7681 ≡ 1 \bmod 256`: **the flat ground state's norm is built from precisely the minimal split
primes of Theorem 111's table.** This is the expected structure — flatness pushes `\mathcal N` toward the
Hadamard ceiling (`2^{246.8}` vs max `2^{256}`), and a large norm achieved by a structured vector factors
into small split primes — but it is also the accident's problem in one picture:

> **an accident must be flat (this round's gates) AND have odd norm part equal to a single `252`-bit prime
> (Thm 111). Flatness is cheapest for `2`-adically structured, split-smooth vectors; norm-primality is
> exactly the absence of that structure. The two order parameters compete, and the bottom rung is
> frustrated in the spin-glass sense.** *(Heuristic reading, stated as such: the `208`-bit cofactor shows
> ground states are not fully smooth; the tension is a direction, not yet a theorem.)*

## 5. The `u=32` check — and why the squeeze is invisible there **[M]**

Min-weight accident vectors at `18` primes (`u=32`): median `Δ/w(w−1) = 0.805` — mildly flat, `20\%` below
the mean — but median `GM^2/AM = 0.605` against a random baseline `0.626`: **no strong anomaly.** The
reason is the calibration of the previous round: at `u=32` the minimum weights run `≈1.7×` the floor
`p^{2/m}`, so `w/G_0^2 ≈ 1.7` and the Cartwright–Field gap is huge — the gates are vacuous at every
tested prime, exactly as the phase diagram predicts (`w ≥ 17`-type regime). **The squeeze is specific to
the bottom rung, where `w/G_0^2 = 16/15.5 → 1`; small-`u` data cannot exhibit it, and this is a regime
statement, not a failure of the theory.** The one visible trace: rows pushed furthest below typical weight
(`w = 4,5` at large `p`) do show `GM^2/AM = 0.72–0.83`, well above baseline `0.63` — forced flatness
appearing exactly where the floor begins to bind.

## 6. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 114 (the three gates `Δ ≤ 151/71/19` by Cartwright–Field + bootstrap; the conjugate
annulus; `t` decided by the Mahler parity digits `Σ\binom j1v_j`, `Σ\binom j2v_j`; vacuity at `w ≥ 17`;
the one-rung phase diagram); Thm 115 (`\mathbb E_{\text{signs}}[Δ] = w(w−1) − 2n_{m/2}`, support-free);
Thm 116's identification (sign-minimization of `Δ` = sparse negacyclic Bernasconi/LABS).

**Measured [M]:** `Δ`-distribution at `m=128` (`2×10^5` samples: mean `238.17` matching the identity to
three digits, `P[Δ≤151] = 2.2\%`, zero samples at the `t=2,3` gates); annealed ground scale `Δ ≈ 40` with
restart spread `40–58`; the ground state's split-prime norm `2^2·257^3·7681·c`; the `u=32` accident-vector
census (median `Δ/w(w−1) = 0.805`, gates vacuous there as predicted).

**Registered:** the kill conjecture `Δ_{\min}(16,128) > 19` for the `t=3` sub-stratum — prime-free,
finite, currently supported by a `2×` gap between gate and annealed ground state.

**Owned in-flight:** the draft mean identity omitted the distance-`m/2` self-cancellation; the sampler
caught the `1.9`-unit deficit before the claim was banked.

**Not claimed:** any bound on `N`; that the annealed `40` is the true `Δ_{\min}` (it is an upper bound on
it); that the frustration dichotomy is a theorem (the cofactor is not smooth; it is a measured tendency);
that the weight-16 stratum matters to the heuristic count (it does not — `E[N]`'s mass sits at typical
weight `≈85`; the value of the bottom rung is that it is where *unconditional* structure theorems are
provable, and any future adversarial construction must either live there under these gates or pay the
counting costs of higher weight).

**Method note.** The direction chosen was the coupling the flatness round exposed: the same vector `v` is
constrained archimedeanly (AM–GM on its conjugates) and `2`-adically (the `λ`-expansion), and the two
constraints share the parameter `t`. Following that coupling produced a phase diagram with exactly one
interesting rung, and on that rung a three-way split where the `2`-adic digits price the archimedean room.
The annealer then did what theory cannot yet: it located the empirical ground state between the `t=2` and
`t=3` gates, converting one quarter of the bottom rung into a concrete, prime-free conjecture. The glassy
identification cuts both ways and the note says so — LABS's openness means the conjecture is hard, but
LABS's search maturity means the `2×` gap is believable. The pattern of the last three rounds holds: the
productive moves all leave the invertible cycle (Thm 108) by discarding information — phases first
(Hadamard), and now everything but two parity bits and a variance.
