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
