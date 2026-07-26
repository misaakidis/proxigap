# Reciprocals, occupancy, Fermat–Catalan — three verdicts, one of them a correction

*2026-07-26. Three suggested lenses, each tested rather than asserted. §1 is a small `[THM]` that
cuts a search space by a factor `n`. **§2 is a correction: the measured basis of Theorem H is
consistent with pure chance, and the occupancy model predicts `h_max ≤ 2` FAILS for large `n`.**
§3 is an analogy that explains the log, plus a closed lane. Script:
`experiments/reciprocals_occupancy.py`.*

---

## 1. Sums of reciprocals — the free coefficient, in reciprocal form `[THM, VERIFIED]`

On `μ_n`, `1/x = x^{n−1}`, and for a 3-multiset `p_{−1}(A) := Σ 1/x = e₂/e₃`. So for a collision
(`e₁, e₂` equal, `e₃` different, `c := e₃(B) − e₃(A) ≠ 0`):

```text
p_{−1}(A) − p_{−1}(B)  =  e₂ · c / (e₃(A) e₃(B)) ,
p₃(A) − p₃(B)          =  −3c        (first differing power sum) ,
p_{n−1}(A) ≠ p_{n−1}(B)              (last differing power sum) .
```

> **`e₃ ∈ μ_n`.** It is a product of three elements of `μ_n`. Hence **Formula 10's constant `c` is a
> difference of two `n`-th roots of unity**, and the realizing constants can be scanned over `μ_n`
> alone:
> ```text
> h = #{ λ ∈ μ_n : X³ − e₁X² + e₂X − λ splits completely over μ_n } .
> ```

That is a **factor-`n` reduction** of Formula 10's search space (`n` candidates, not `p`).
`[VERIFIED]` at `(16,257), (32,1217), (64,4481)`: `e₃ ∈ μ_n`, `c ∈ μ_n − μ_n`, the reciprocal
formula, `p₃ = −3c`, and `h` recovered exactly by the `μ_n`-only scan.

---

## 2. Coupon collector / occupancy — **Theorem H is not well-evidenced** `[MEASURED + HEURISTIC]`

Collisions are balls in bins: `M = C(n+2,3)` multisets thrown into `N = p²` bins `(e₁,e₂)`. Poisson
with `λ = M/N` gives `E[#buckets with exactly k] ≈ N λ^k/k!`, so

```text
E[#(h ≥ 3)]  ≈  M³ / (6 p⁴)   ≈  n/1296   at the window floor p = n² .
```

### 2.1 The evidence for `h_max = 2` is a 30% coincidence

| `n` | window primes | `E[#(h ≥ 3)]` |
|---|---|---|
| 16 | 15 | 0.045 |
| 32 | 23 | 0.085 |
| 64 | 49 | 0.303 |
| 128 | 68 | 0.786 |
| **total** | **155** | **1.219** |

Observed: **0**. And `P(0 | Poisson mean 1.22) = 0.295`.

> **Observing no triple bucket anywhere in the computer-assisted range is exactly what chance
> predicts.** So `verify_thmH_window.py`'s "15+23+49+68 primes, 0 exceptions" is **not** evidence of
> a structural mechanism — the expected number of exceptions over that whole range is only `1.2`.

### 2.2 The model predicts Theorem H is false for large `n`

`E[#(h≥3)]` at `p = n²` grows linearly in `n`:

| `n` | 256 | 512 | 1024 | **2048** | 4096 | 16384 | 65536 |
|---|---|---|---|---|---|---|---|
| `E` at `p=n²` | 0.20 | 0.40 | 0.80 | **1.59** | 3.17 | 12.6 | 50.6 |
| `E` at `p=4n²` | 0.0008 | 0.0016 | 0.0031 | 0.0062 | 0.012 | 0.049 | 0.198 |

> `[HEURISTIC]` The occupancy model predicts `h ≥ 3` buckets appear **inside the window** from
> `n ≈ 2¹¹` onward, concentrated near the window **floor** `p ≈ n²`. So **Theorem H (`h_max ≤ 2`) is
> predicted to be FALSE for large `n`**, and the `n ≤ 128` verification is in the wrong regime to see
> it. This is *not* a disproof — H remains formally open — but the burden of evidence has flipped.

### 2.3 Calibration, and why the raw model is wrong in detail

Below the window at `n = 64`, predicted vs measured `#(h≥3)`:

| `p` | 193 | 257 | 449 | 577 | 641 | 769 | 1217 | 2689 |
|---|---|---|---|---|---|---|---|---|
| `E` | 11510 | 3661 | 393 | 144 | 94.6 | 45.7 | 7.3 | 0.31 |
| measured | 4224 | 2176 | 192 | 256 | **0** | **0** | **64** | **64** |

Right order of magnitude in the collisional regime, badly wrong in detail — and the reason is
visible: **every measured count is a multiple of `64 = 2n`.** Collisions are clumped into Aut-orbits
(Theorem O: orbit sizes `∈ {n/2, n, 2n}`), so the counts are all-or-nothing rather than Poisson. The
occupancy model gives the correct *scale*; Theorem O supplies the *quantisation*.

### 2.4 Conj:SA is unaffected — only the H-route is

The fibre-count route (`exc_as_a_newton_fibre_count.md`) needs only

```text
Σ_buckets h(h−1) = O(n³) ,     and Poisson gives  ≈ M²/p² ≈ n²/36 ,
```

comfortably inside budget. So `Exc = O(n³)` survives even if `h_max` grows; what does **not** survive
is the specific `H° ⇒ Exc ≤ 6n(n+1)(n+2)` argument, whose constant depends on a *uniform* fibre
bound.

> **Direction consequence.** The `H_dist` / Lemma M◦ route is now doubly disfavoured: its target is
> predicted false for large `n`, and its own gate (M◦) is open. This independently reinforces the
> ranking in `BRAINSTORM_2026-07-26_postmerge.md`: **Formula 11 lifts** and the **level-set bound**
> above `H_dist`.

*(Aside: the coupon collector's own answer `N·H_N` is a harmonic number — the same borderline-log
family as `ultrametric_lattice_harmonic.md` §1 and Theorem A.)*

---

## 3. Fermat–Catalan — an analogy that explains the log, over a closed lane

Fermat–Catalan: `x^a + y^b = z^c` with `1/a + 1/b + 1/c < 1` has finitely many solutions. The
condition is exactly **hyperbolicity of the triangle group `Δ(a,b,c)`**; the taxonomy is

```text
Σ 1/exponent > 1  (spherical)  : parametrised families
Σ 1/exponent = 1  (Euclidean)  : borderline — rigid, log-many
Σ 1/exponent < 1  (hyperbolic) : finitely many
```

Our shell (`energy_shell_ellipse.md`) is the form `X² + 3Y²`, discriminant `−12` — the
**hexagonal/Eisenstein** lattice, whose triangle group is the **Euclidean** `(2,3,6)` or `(3,3,3)`:

```text
1/2 + 1/3 + 1/6 = 1 ,        1/3 + 1/3 + 1/3 = 1 .
```

> `[ANALOGY]` Our problem sits at the **Euclidean/borderline** value `= 1`, which is precisely the
> regime that produces a **logarithm** rather than finiteness or a power — matching Theorem A's
> measured `R₃([1,N]) = (2.13+o(1))N³ log N`. It also matches §2's picture: borderline means "rigid
> but not finite".

No formal implication is claimed; this is a taxonomy match, not a derivation.

**And the mechanism lane is closed.** Fermat–Catalan follows from `abc`, whose relevant machinery here
is `S`-unit equations / Evertse–Schlickewei–Schmidt — and **ESS is on the corpus's do-not-reopen
list**. Our collision *is* a 6-term unit equation, so this lane has already been walked and closed.

---

## 4. Status

| item | tag |
|---|---|
| `p_{−1} = e₂/e₃`; collision formula `e₂c/(e₃(A)e₃(B))`; `p₃ = −3c` | **[THM, VERIFIED]** |
| `e₃ ∈ μ_n` ⇒ `c ∈ μ_n − μ_n`; `h` scannable over `μ_n` only (factor `n`) | **[THM, VERIFIED]** |
| `E[#(h≥3)]` over all 155 window primes `= 1.22`; observed 0; `P = 0.295` | **[MEASURED]** |
| **Theorem H's measured basis is consistent with chance** | **[MEASURED]** — correction |
| occupancy predicts `h_max ≤ 2` fails for `n ≳ 2¹¹` near the window floor | **[HEURISTIC]** — not a disproof |
| measured `#(h≥3)` always a multiple of `2n` (Theorem O quantisation) | **[MEASURED]** |
| Conj:SA unaffected: `Σh(h−1) ≈ n²/36` under Poisson | **[HEURISTIC]** |
| Euclidean-borderline triangle group `↔` the log in Theorem A | **[ANALOGY]** |
| Fermat–Catalan `→ abc →` ESS lane | **[CLOSED]** already on do-not-reopen |

**Script.**

```text
python3 experiments/reciprocals_occupancy.py reciprocal
python3 experiments/reciprocals_occupancy.py occupancy
python3 experiments/reciprocals_occupancy.py extrapolate
```
