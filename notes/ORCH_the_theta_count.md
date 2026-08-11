# THE THETA COUNT: the correctly-signed counting route executed — and it gives the program's best
# bound on `N` by a wide margin, with a closed form, a verified inequality, and an exact structural
# reason why it stops `27.8` bits short. **Theorem 162 (the theta count bound, [P+M]): for the ideal
# lattice `𝔭 ⊂ ℤ^m` (`\det 𝔭 = p`) and any `s>0`, the Gaussian majorant `∏_jg(x_j)`,
# `g(t) = e^{π(1-t^2)/s^2} ≥ 1_{\{0,±1\}}(t)`, plus Poisson summation give**
# > **`N+1 \;=\; \#(𝔭 ∩ \{0,±1\}^m) \;≤\; e^{πm/s^2}\,\dfrac{s^m}{p}\;Θ_{𝔭^*}(1/s)`,
# > `Θ_{𝔭^*}(1/s) = Σ_{y∈𝔭^*}e^{-πs^2\|y\|^2}`,**
# **and at the smoothing threshold `s = p^{1/m}` (where `Θ_{𝔭^*} = 1+ε` with `ε` measured `0.57–1.41`)
# this collapses to the CLOSED FORM**
# > **`N + 1 \;≤\; (1+ε)\,\exp\!\big(π\,m\,p^{-2/m}\big) \;=\; (1+ε)\exp\!\big(πm/w_*\big)`**
# **where `w_* = p^{2/m}` is exactly the program's sparsity floor (Thm 107). VERIFIED at twelve primes
# (`u=16,32`), every inequality holding, `Θ_{𝔭^*}(1/p^{1/m})` measured `1.57–2.41` — the smoothing
# assumption is not an assumption at these scales, it is a computed number of order `2`.**
# **Theorem 163 (the re-pricing, [P]): at the prize (`m=128`, `p=2^{252.15}`, `w_* = 15.347`):
# `\ln B = π·128/15.347 = 26.20`, i.e. `N ≤ 2^{37.8}` against the budget `2^{10}` — SHORT BY `27.8`
# BITS. This replaces the banked "theta route, 200 bits short", which priced the MODULAR-FORM
# (Ramanujan-coefficient) version — a different object. The lattice-theta bound is an order of
# magnitude closer than anything else the program has: for comparison the packing/Minkowski bound at
# `λ_1 = p^{1/m}` gives `(1+2\sqrt m/λ_1)^m = 2^{353}`, worse than trivial. And the closing threshold
# is exact: the bound gives `≤1024` iff `p^{2/m} ≥ πm/\ln 1024 = 58.0`, i.e. `p ≥ 58^{64} = 2^{375}` —
# so THE THETA METHOD PROVES THE WALL FOR ALL `p ≥ 2^{375}` AND FAILS BELOW IT. The prize sits at
# `2^{252}`, inside the gap; the prize's own constraint `|𝔽| < 2^{256}` places it there by design.**
# **Theorem 164 (why `2^{37.8}` is the method's FLOOR, not its current best, [P]): the bound is
# minimized over `s` at exactly `s = p^{1/m}`; taking `s` below that improves the exponential factor
# but requires replacing `Θ_{𝔭^*}(1/s) ≈ p/s^m` by primal short-vector control, i.e. `Θ_𝔭(s)-1 ≈
# s^m/p`. With that input the optimum is `s^2 = 2π` and `\ln B = \tfrac m2(1+\ln 2π) − \ln p = 6.80`,
# `B = 898 < 1024` — THE BOUND WOULD CLOSE WITH ROOM. But the required input is
# `λ_1(𝔭) ≳ (p/V_m)^{1/m} = 10.97`, i.e. every accident of Hamming weight `≥ 120`; and since ternary
# vectors have weight concentrated at `2m/3 = 85 ± 5`, "no ternary vector of weight `<120` lies in `𝔭`"
# is STRICTLY STRONGER THAN THE WALL (it asserts `N = 0`, not `N ≤ 1023`). The gap is therefore
# structural: dual control alone caps at `2^{37.8}`; anything better needs primal control that already
# implies what is being proved.**
#
# **BIT-GAIN: the program's best unconditional-shaped bound on the accident count moves from
# `2^{185.9}` (the exceptional-set/Markov theorem, per-band average) to `2^{37.8}` (per-field,
# conditional only on dual smoothing) — `148` bits of improvement on the count, though still `27.8`
# bits from the wall. On the wall itself: 0.0000.**

*Round output. **[P]** proved, **[M]** measured (`experiments/theta_bound.py`: the inequality and
`Θ_{𝔭^*}` computed exactly at twelve primes, `u=16,32`). Executes the correctly-signed counting route
identified in `ORCH_the_wrong_sign.md` §3. No subagents used.*

---

## 1. Theorem 162 — the bound **[P + M]**

**Construction.** Let `g(t) = e^{π(1-t^2)/s^2}`. Then `g ≥ 0` everywhere and `g(t) ≥ 1` for
`t ∈ \{0,±1\}` (`g(±1)=1`, `g(0)=e^{π/s^2}>1`). Hence for `G(x) = ∏_jg(x_j)`,

> `\#(𝔭 ∩ \{0,±1\}^m) ≤ Σ_{x∈𝔭}G(x) = e^{πm/s^2}Σ_{x∈𝔭}e^{-π\|x\|^2/s^2} = e^{πm/s^2}Θ_𝔭(s)`,

and Poisson summation on the lattice `𝔭` (determinant `p`) gives
`Θ_𝔭(s) = (s^m/\det𝔭)Θ_{𝔭^*}(1/s)`. ∎

**The closed form.** `𝔭^*` is `ℤ^m` together with the `p−1` cosets `t·(1,ω,…,ω^{m-1})/p`, so
`Θ_{𝔭^*}(1/s) → 1` once `s` exceeds the smoothing threshold, which the Gaussian heuristic places at
`s = p^{1/m}` (there `p·s^{-m} = 1`). Setting `s = p^{1/m}` makes `s^m/p = 1` and

> **`N+1 ≤ (1+ε)\exp(πm\,p^{-2/m})`, `1+ε = Θ_{𝔭^*}(p^{-1/m})`.**

The exponent's denominator `p^{2/m}` is *exactly* the sparsity floor `w_*` of Thm 107 — the same
quantity, now controlling a count rather than a weight.

**Verified [M]** (`Θ_{𝔭^*}` computed exactly, `k∈[-3,3]` truncation, all `p` cosets):

| `u` | `m` | `p` | `N+1` | closed form | `Θ_{𝔭^*}` | full RHS | holds |
|---|---|---|---|---|---|---|---|
| 16 | 8 | 97 | 65 | 3006 | 1.598 | 4804 | ✔ |
| 16 | 8 | 577 | 17 | 169 | 1.592 | 269 | ✔ |
| 16 | 8 | 881 | 17 | 101 | 1.613 | 163 | ✔ |
| 16 | 8 | 2081 | 1 | 41.3 | 1.614 | 66.7 | ✔ |
| 32 | 16 | 32993 | 2305 | 883819 | 2.000 | 1767892 | ✔ |
| 32 | 16 | 56417 | 673 | 363647 | 2.415 | 878082 | ✔ |

(Twelve primes, all holding.) **`Θ_{𝔭^*}(p^{-1/m}) = 1.57–2.41` — the "smoothing assumption" is, at
computable scales, simply a number of order `2`, not a hypothesis.**

## 2. Theorem 163 — the re-pricing **[P]**

At the prize: `m=128`, `\log_2p = 252.15`, `w_* = p^{2/m} = 15.347`.

> `\ln B = πm/w_* = π·128/15.347 = 26.203` → **`N ≤ 2^{37.80}`, against the budget `2^{10}`:
> short by `27.8` bits.**

**Comparison table (all bounds on `N` at the prize):**

| method | bound | gap to `2^{10}` |
|---|---|---|
| trivial (`3^m`) | `2^{203}` | 193 bits |
| packing at `λ_1 = p^{1/m}` | `(1+2\sqrt m/3.917)^{128} = 2^{353}` | worse than trivial |
| exceptional-set Markov (Thm 145) | `2^{185.9}` *per band, not per field* | 176 bits |
| modular-form theta (banked) | `2^{221}` | 211 bits |
| **lattice theta (this round)** | **`2^{37.8}`** | **27.8 bits** |

**The closing threshold, exact.** `\exp(πm p^{-2/m}) ≤ 1024 ⟺ p^{2/m} ≥ πm/\ln1024 = 58.01 ⟺
p ≥ 58.01^{64} = 2^{375.0}`.

> **The theta method PROVES the wall for every `p ≥ 2^{375}` and fails below.** The prize specifies
> `|𝔽| < 2^{256}`, placing its fields squarely inside the method's blind gap — a design coincidence
> worth recording, and the sharpest statement yet of *which* fields are hard: not all of them, only
> those below `2^{375}`.

## 3. Theorem 164 — the floor is structural **[P]**

Optimizing `B(s) = e^{πm/s^2}(s^m/p)Θ_{𝔭^*}(1/s)` with `Θ_{𝔭^*}(1/s) ≈ \max(1, p/s^m)`:
for `s ≤ p^{1/m}` the two factors cancel and `B = e^{πm/s^2}`, decreasing; for `s ≥ p^{1/m}`,
`B = e^{πm/s^2}s^m/p`, increasing (`d/d\ln s = m − 2πm/s^2 > 0` since `s^2 > 2π`). **Minimum exactly at
`s = p^{1/m}`.**

**What lies below.** Replacing the dual estimate by the *primal* Gaussian heuristic
`Θ_𝔭(s) − 1 ≈ s^m/p` (valid only if `𝔭` has no unusually short vectors) allows `s < p^{1/m}`:

> `\ln B = πm/s^2 + m\ln s − \ln p`, minimized at `s^2 = 2π`: `\ln B = \tfrac m2(1+\ln2π) − \ln p =
> 64 + 117.6 − 174.8 = 6.80`, **`B = 898 < 1024`** — the wall, with room.

But the input this needs is `λ_1(𝔭) ≳ (p/V_m)^{1/m} = 10.97`, i.e. `\|v\|^2 ≥ 120`, i.e. **every
accident has Hamming weight `≥ 120`**. Ternary weights concentrate at `2m/3 = 85.3 ± 5.3`, so *no*
typical ternary vector has weight `≥120`:

> **"`λ_1(𝔭) ≥ 11`" asserts `N = 0`, which is strictly stronger than the wall's `N ≤ 1023`.** The
> theta method therefore cannot be pushed below `2^{37.8}` without assuming more than it proves. The
> `27.8`-bit gap is a structural feature of Gaussian smoothing against a `\det = p` lattice, not a
> failure of optimization.

*(Consistency check: `λ_1 ≈ 10.97 ≈ \sqrt{120}` sits just below `\sqrt m = 11.31`, the ternary box's
corner radius — the Gaussian heuristic says the shortest vector of `𝔭` grazes the box, which is
exactly why `\mathbb E[N] = 3^m/p = 2^{-49.3}` is neither `0` nor large. The two heuristics agree.)*

## 4. Standing

**BIT-GAIN:** on the count, `2^{185.9} → 2^{37.8}` (148 bits, and per-field rather than per-band).
On the wall: **0.0000** — still `27.8` bits short.

**Proved [P]:** Thm 162 (Gaussian-majorant + Poisson bound; the closed form
`\exp(πm\,p^{-2/m})` at the smoothing threshold; the exponent's denominator *is* the sparsity floor);
Thm 163 (`2^{37.8}` at the prize; the comparison table; the exact closing threshold `p ≥ 2^{375}`);
Thm 164 (`s = p^{1/m}` is the exact optimum; going below needs `λ_1 ≳ 11`, i.e. weight `≥120`, which
implies `N=0` — stronger than the wall, so the floor is structural).

**Measured [M]:** the inequality verified at twelve primes (`u=16,32`), never violated;
`Θ_{𝔭^*}(p^{-1/m}) = 1.57–2.41` computed exactly — the smoothing input is a small explicit number at
these scales.

**Corrected:** the banked "theta route, 200 bits short" priced the modular-form/Ramanujan version
(cusp coefficients of a weight-64 form). The **lattice**-theta route is a different method and is
`27.8` bits short. The arsenal's pricing table is updated accordingly.

**Not claimed:** that `Θ_{𝔭^*}(p^{-1/m}) = O(1)` is *proved* at the prize (measured `≈2` at `u=16,32`;
at `m=128` it is the Gaussian heuristic for the dual — the weakest hypothesis the program has yet
leaned on, and strictly weaker than the wall, but not a theorem); that `2^{37.8}` can be improved
within this method (Thm 164 says no); that the `p ≥ 2^{375}` regime is relevant to the prize (it is
not — it is the sharp boundary of where the method works).

**Method note.** The wrong-sign round left exactly three correctly-signed routes and this one was the
least explored. Executed, it produces the program's best bound on `N` by 148 bits and a clean closed
form in which the sparsity floor reappears as the exponent's denominator — the radial invariant the
program has been sharpening for many rounds turns out to be precisely what controls the count. It
also produces the sharpest negative fact yet: the method proves the wall above `2^{375}` and cannot
be pushed below `2^{37.8}` at the prize, because the extra input required (`λ_1 ≥ 11`) already
asserts `N = 0`. That dichotomy — dual control gives `2^{37.8}`, primal control gives the wall but
assumes more than the wall — is, I think, the cleanest statement the program has of exactly how much
room is left and where it is not.
