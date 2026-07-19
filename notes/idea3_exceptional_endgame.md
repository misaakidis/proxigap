# Idea 3: the Serre-exceptional endgame — sparsity tested

*2026-07-19. Tests the premise the proposed architecture rests on: an explicitly
enumerable exceptional-prime set, `δ*` by census on it, asymptotic theorem off it.
That is only a dichotomy if the set is **thin**.
`experiments/targetE_exceptional_set.py`.*

---

## 1. Which definition of "exceptional"?

Two readings differ enormously:

- **(a)** `excess > 0` — any collision beyond characteristic zero;
- **(b)** `excess > k·N_3` — excess exceeds the annealed scale `N_3 = s^6/p²`.

**(b) is the reading the theorem actually needs**: `R_3 = (1+o(1))(D_3+N_3)`
already *budgets* for `N_3`, and the measured mean excess is `≍ N_3`
(`targetE_excess.md` §6.3). Excess at the typical scale is not an anomaly, it is
the annealed term.

## 2. Measurement — fraction of prize-window primes that are exceptional

| `s` | #primes | **(a)** `k=0` | `k=1` | `k=3` | **`k=10`** | `k=30` | `max/N_3` |
|---|---|---|---|---|---|---|---|
| 16 | 8 | 0.25 | 0.12 | 0.12 | **0.00** | 0.00 | 3.9 |
| 24 | 13 | 0.23 | 0.08 | 0.00 | **0.00** | 0.00 | 1.7 |
| 32 | 13 | 0.38 | 0.31 | 0.23 | **0.00** | 0.00 | 6.4 |
| 40 | 17 | 0.41 | 0.35 | 0.24 | **0.00** | 0.00 | 6.3 |
| 48 | 27 | 0.41 | 0.30 | 0.15 | **0.00** | 0.00 | 5.8 |
| 56 | 22 | 0.50 | 0.32 | 0.14 | **0.00** | 0.00 | 3.5 |
| 64 | 22 | **0.73** | 0.59 | 0.27 | **0.05** | 0.05 | **67.6** |

### 2.1 Definition (a) is refuted as a basis for the architecture

> **`excess > 0` is a constant — indeed a *rising* — fraction**: `0.25, 0.23,
> 0.38, 0.41, 0.41, 0.50, 0.73` as `s` goes `16 → 64`. On this reading a majority
> of prize-window primes are "exceptional" at `s = 64`, and the trend is upward.
> **"Finite certification on the list" is not finite in any useful sense.**

### 2.2 Definition (b) at `k ≥ 10` is sparse — and that rescues the architecture

`0.00` at every level but `s = 64` (`0.05`). So the primes carrying a *large*
excess are rare.

> **Idea 3's architecture survives, but only under reading (b).** The dichotomy
> must be
>
> - **off the list**: `excess = O(N_3) = O(s²)` — an *asymptotic bound*, **not**
>   `excess = 0`;
> - **on the list**: `excess ≫ N_3`, sparse, certified by census.

### 2.3 A constraint idea 3 did not specify

§2.1's rising `k=0` fraction implies that **asymptotically almost every prime has
*some* excess**. So the off-list theorem cannot be "no exceptional collisions"; it
must be a *size* statement tolerating the annealed term. That is a real shape
constraint on the final theorem, and it was not part of the proposal.

## 3. Honest scope — two caveats that matter

1. **The `0.00` entries are weak evidence.** With 8–27 primes per row, `0.00`
   means "none in this sample", i.e. `< 1/n` — at `s = 24` that is only `< 7.7%`.
   **Sparsity at `k = 10` is suggested, not established**; it needs windows an
   order of magnitude wider, which is exactly the sampling lesson this session
   already learned the hard way (`targetE_spikes_are_a_tail.md` §6).
2. **The whole spike phenomenon leans on one point.** `max/N_3` is `1.7 – 6.4`
   at every level except `s = 64`, where it is `67.6` — the `p = 7937` point that
   §§8–11 of `targetEprime.md` dissect. Wider windows do show others
   (`s = 96, p = 5857`), but within *this* window the effect is essentially one
   prime. **Much of this session's spike analysis rests on a single data point**,
   and that should be said plainly.

## 4. What was **not** tested: enumerability

Idea 3's other half — that the exceptional set is *explicitly enumerable* as the
primes dividing a listed poly-size family of resonance invariants — is
**untested**. Testing it needs the forward direction: enumerate all weight-6
invariants with `|N(x)| ≤ H` at a given `s` *a priori*, take the primes dividing
those norms, and check that the observed bad primes all appear. I did not do this;
at `s = 16` it is `≈ 10⁶` orbits each needing a degree-8 resultant, which is the
cheapest case and still substantial.

**That forward test is the decisive one for idea 3**, and it is the natural next
experiment. §11.5 of `targetEprime.md` supplies the shape of what would be
listed: at `p = 7937` the dominant object is a *single* element whose unit orbit
covers 10 of 34 collision orbits.

## 5. Verdict

| component of idea 3 | status |
|---|---|
| exceptional set thin under `excess > 0` | **refuted** — rising fraction, `0.73` at `s=64` |
| exceptional set thin under `excess ≫ N_3` | **supported, weakly** — `0.00`–`0.05`, small samples |
| dichotomy architecture is viable | **yes, under reading (b)** |
| off-list theorem must be `O(N_3)`, not `excess = 0` | **new constraint** (§2.3) |
| exceptional set explicitly enumerable | **`[UNTESTED]`** — the decisive check (§4) |

**Net**: the architecture is coherent and the sparsity premise survives under the
right definition, with the caveat that the evidence is thin and one data point is
doing a lot of work. The enumerability half — the part that would actually make it
a *decidable* dichotomy — remains unexamined.

---

## 6. The forward test, attempted — and a correction to my own §8.1

*`experiments/targetE_forward_test.py`, `s = 16` (degree 8, the only feasible
level).*

### 6.1 What the enumeration showed

All weight-6 invariants at `s = 16` were enumerated exactly: `29953` distinct
coefficient vectors (as multiset pairs `A, B ∈ μ_16³`, deduplicated after reducing
`ζ^{j+8} = −ζ^j`). Then:

| norm bound `H` | invariants with `\|N(x)\| ≲ H` |
|---|---|
| `10⁵` | 29904 / 29953 — **99.8%** |
| `2000` | 17408 / 29953 — **58%** |

> **Small norms are the rule, not the exception.** The forward test as posed
> degenerates: a norm cut that keeps most of the family cannot produce a sparse
> prime list.

### 6.2 Why — and where my §8.1 argument was sloppy

`targetEprime.md` §8.1 argued the spike invariants are exceptional because
`|N(x)| ≤ 6^{φ(s)}` while the observed norms were tiny. **That compares against
the maximum, which is the wrong baseline.** Each conjugate `σ_k(x)` is itself a
sum of six roots of unity, of *typical* modulus `√6`, so

    typical |N(x)| ≈ 6^{φ(s)/2},   not  6^{φ(s)}.

Re-running the comparison against the right baseline:

| `s` | max `6^{φ(s)}` | **typical `6^{φ(s)/2}`** | observed | **obs / typical** |
|---|---|---|---|---|
| 16 | `1.7·10⁶` | `1.3·10³` | `1.08·10⁴` | **8.3 — ABOVE typical** |
| 32 | `2.8·10¹²` | `1.7·10⁶` | `2.95·10⁵` | 0.18 |
| 64 | `8.0·10²⁴` | `2.8·10¹²` | `3.17·10⁴` | **1.1·10⁻⁸** |

> **§8.1's conclusion survives at `s = 64`** — the resonance norms are eight
> orders of magnitude below *typical*, which is a genuine anomaly and does not
> depend on the sloppy baseline. **But the same reasoning applied at `s = 16`
> gives the wrong answer**: there the bad prime's invariant has norm *above*
> typical. The "exceptionally small norm" signature is a **large-`s`
> phenomenon**, not a universal one, and §8.1 should have said so.

### 6.3 Consequence: the forward test is feasible only where it is uninformative

- At `s = 16` there is **no norm separation** to exploit (§6.1–6.2), so the
  enumerable-list premise has nothing to bite on.
- At `s = 64`, where the separation is real (`10⁻⁸` of typical), enumeration means
  `~10¹⁰` weight-6 invariants of degree 32 — **out of reach here**.

> **The forward test is uninformative where it is feasible and infeasible where it
> is informative.** That is a genuine methodological obstruction, not a scheduling
> problem, and it is the honest outcome of attempting idea 3's decisive check.

### 6.4 The asymptotic reading is favourable, though

Resonance norms scale like `2^k·p ≈ s²`, while typical norms scale like
`6^{φ(s)/2} = 6^{s/4}`. **The gap grows super-exponentially in `s`.** So the
small-norm family really should become vanishingly sparse for large `s` — which is
what idea 3 needs — while being invisible at the small `s` that are computable.

**This is testable in principle at `s = 32`** (degree 16, `obs/typical = 0.18` —
separation beginning to appear), which is the natural next step and was not
attempted here.

## 7. Revised verdict on idea 3

| component | status |
|---|---|
| thin under `excess > 0` | **refuted** (§2.1) |
| thin under `excess ≫ N_3` | **supported, weakly** (§2.2) |
| off-list theorem must be `O(N_3)` | **new constraint** (§2.3) |
| small-norm signature is universal | **refuted** — large-`s` only (§6.2) |
| forward test / explicit enumerability | **`[BLOCKED]`** — §6.3 |
| asymptotic separation grows | **`[PLAUSIBLE]`** — `s²` vs `6^{s/4}` (§6.4) |
