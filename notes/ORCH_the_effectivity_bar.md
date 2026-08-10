# THE EFFECTIVITY BAR: OEIS says the object is uncatalogued (six sequences, one Pascal artifact,
# nothing else) — and Bugeaud–Evertse–Győry turns out to bound the S-part of a **norm form** from
# above, exactly our shape. It is vacuous for us by a factor of `~7000` in the exponent, and worse,
# it is **ineffective by construction**. Third ruling in three rounds on what KIND of theorem we are
# allowed to use.

*Adjudication of the OEIS-fingerprint + largest-prime-factor scan. A confirmed heuristic, a clean
catalogue negative with a free cross-check inside it, and one near-miss whose failure mode is the
useful part. Numbers marked **[verify]** are hand-derived.*

---

## 1. OEIS: not catalogued, and the failure is informative

Six measured integer sequences submitted as term lists (genuine primary lookups — the agent worked
around a `403` by going through the proxy):

| sequence | source | result |
|---|---|---|
| orbit counts `X_p/2m` at `m = 32`, 23 primes | `data_orbit_verdict.txt` | **no results** |
| raw `X_p` at `m = 32` | `orbit_verdict_m32_state.json` | **no results** |
| nonzero `X_p` at `m = 8` | `data_exceptional_primes.txt` | **no results** |
| fibre profile `f_t = C(16−t,(17−t)/2)` | `data_orbit_verdict.txt` | **A001700** — `C(2n+1,n+1)` |
| moment sums `Σ X_p^{(k)}`, `k = 1…5`, `m = 16` | `data_exceptional_primes.txt` | **no results** |
| the same at `m = 32` | `data_orbit_verdict.txt` | **no results** |

plus three secondary candidates, all empty. The single hit is the artifact the brief told it to flag:
`f_t` is a slice of Pascal's triangle by construction, so matching a central-binomial restatement
carries no information.

> **Answer to the question asked: no. The object has not been met under another name.** Every sequence
> carrying actual arithmetic content — the raw `X_p`, the orbit counts, the moment sums — is absent
> from OEIS.

**And there is a free cross-check hiding in the raw data.** The `m = 32` values are
`64, 128, 0, 0, 0, 0, 128, 0, 64, 64, 384, …` — **every one a multiple of `64 = 2m`** — and the `m = 8`
values `384, 64, 64, 32, 16, …` are all multiples of `16 = 2m`. That is the rotation orbit acting
freely, visible directly in numbers collected for an unrelated purpose, at both scales. The freeness
I proved last round from `p ∥ N(σ_v)` is what the data has been showing all along. **[verify]**

## 2. The near-miss, and it is a good one

**Bugeaud–Evertse–Győry, "S-parts of values of univariate polynomials, binary forms and decomposable
forms at integral points"** (arXiv:1708.08290). A **decomposable form** factors into linear forms over
its splitting field; a **norm form** is the irreducible case. Our `N(σ_v) = ∏_u σ_u(Σ v_i ζ^i)` is
precisely a norm form of a cyclotomic field. Their Theorem 2.7 / Corollary 2.8(i), for such a form of
degree `n` in `m` variables satisfying a non-degeneracy condition:

  `[F(x)]_S ≪_{F,S,ε} |F(x)|^{1 − 1/(n(m−1)) + ε}`

**This is an upper bound on the largest prime factor of a norm-form value** — the exact shape the
previous round said the fibre profile needs, in the exact category our object lives in. Nothing else
found comes close: the classical Erdős/Hooley/Tenenbaum line is single-variable and gives *lower*
bounds, and Corvaja–Zannier is about `(ab+1)(ac+1)`, not forms.

**And it is vacuous for us, by a wide margin.** At `n = m = 128` the saving is
`1/(n(m−1)) = 1/16256 = 6.15 × 10^{−5}`, so the bound reads `p ≪ |N|^{0.999938}`, i.e.
`p ≪ 2^{447.97}` against our `p ≈ 2^{255.5}`. We need `p ≤ |N|^{0.57}`, a saving of `0.43`.

> **The theorem is `~7000×` too weak in the exponent** (`0.43 / 6.15 × 10^{−5}`), and it weakens as
> `1/(nm)` — precisely the wrong direction for a problem whose whole difficulty is that `n` and `m` are
> both `128`. **[verify]** I did not check whether our form satisfies its non-degeneracy hypothesis;
> there is no point.

## 3. THE RULING: the nearest toolkit is barred by kind, not by strength

The more important fact is *why* that bound is shaped as it is. It is proved through Evertse's and
van der Poorten–Schlickewei's finiteness theorems for **S-unit equations** — the Subspace Theorem
family, the same machinery behind Corvaja–Zannier, and the agent confirms it is **ineffective**: no
explicit constant, by construction.

> **The prize needs an effective bound with an explicit `2^{128}`. The natural home of "largest prime
> factor of a norm form" is a subject whose theorems are ineffective on principle. So that entire
> toolkit is unusable for us — not because it is too weak, but because it is the wrong *kind* of
> theorem.**

**Third such ruling in three rounds**, and the pattern is now worth naming:

| round | literature | right shape? | why barred |
|---|---|---|---|
| Cheng–Wan | beating Johnson ⟹ fast discrete log | yes | **algorithmic**, not combinatorial |
| Roth, Thm 1–3 | Singleton-type bounds at our radius | yes | **necessary conditions** — bounds `L` from below |
| Bugeaud–Evertse–Győry | `P⁺` of a norm form, from above | yes | **ineffective**, and `7000×` too weak |

> **Three times the literature has had the right shape and the wrong kind. That is not bad luck; it is
> what it means for a quantity to be genuinely uncomputed. The bound has to be built here, it has to
> be effective, and it has to carry an explicit constant.** Every future scan should be filtered
> against those three failure modes before I spend a round on the result.

## 4. Confirmed: the Dickman heuristic I used is correct, on exactly our range

From Jakimczuk (*Notes on Number Theory and Discrete Mathematics* 19 (2013), read in full):
`#{k ≤ n : P⁺(k) > k^α} = (1 − ρ(α))n + O(n/log n)`, with `ρ(1/2) = 1 − log 2`. With the classical
`ρ(u) = 1 − log u` on `1 ≤ u ≤ 2`, the density is `−log α = log(1/α)` — **my heuristic, confirmed** —
valid for `1/2 < α ≤ 1`, which is where at most one prime factor can exceed `x^α`. Our
`α ≈ 0.57–0.62` sits inside. Below `1/2` there is no elementary closed form; we never go there,
because `α > 1/2` is exactly At-Most-One-Prime.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. One question is closed, one candidate is eliminated with a
reason, one heuristic is confirmed, and a filter is installed.

Owned this round: the **OEIS negative** — six measured sequences, the only hit a construction
artifact, so the object is uncatalogued — together with the **free cross-check** inside the raw data
(every measured `X_p` divisible by `2m`, at `m = 8` and `m = 32`, confirming the freeness proved last
round); the identification of **Bugeaud–Evertse–Győry as the right-shaped theorem** (upper bound on
the `S`-part of a norm form) and its **elimination on two grounds** — a `1/(n(m−1))` saving that is
`~7000×` too small and worsens in our parameters, and ineffectivity by construction; the resulting
**effectivity bar**, with the three-round pattern named and turned into a scan filter; and the
**confirmation of the `log(1/α)` density** at source, on precisely the range At-Most-One-Prime puts us in.

**Not claimed:** the `[verify]` arithmetic; that no effective bound could exist — only that the located
one is ineffective and vacuous; and any progress on the maximum fibre, which is the prize and is
untouched.
