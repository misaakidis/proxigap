# THE CLOSED LOOP: the residual `N` attacked directly — and it yields the SHARPEST ELEMENTARY FORM OF THE
# WALL the program has, plus the first PROVED structural constraint on accident vectors.
# **Theorem 106 (trace quantization — the wall is `N ≤ 1023`, [P]): at the critical rung `3^m/p = 2^{−49.3}`,
# so Theorem 73 (`p(N+1) = 3^m + u\mathrm{Tr}(η)`) gives `\mathrm{Tr}(η) = \tfrac pu(N+1) − \tfrac{3^m}u`.
# Three consequences, all exact. (i) `\mathrm{Tr}(η) > 0` is FORCED — the trace's sign is not open.
# (ii) `\mathrm{Tr}(η) ≥ (p−3^m)/u = |G|(1−2^{−49.3})` is a PROVED LOWER BOUND, and the equidistribution
# model predicts exactly `F(−1) = |G|(α−β)^m = |G|`: the model's value IS the forced floor, so half of
# "the model is accurate" is a theorem with no loss. (iii) The wall `|\mathrm{Tr}(η)| ≤ pB/u` collapses to**
# > **`N \;≤\; B−1 \;=\; 1023`** — **the trace is quantized in units of `p/u ≈ |G|`, `N` is its quantum
# > number, and the wall says only that the quantum number is at most `1023`.**
# **The wall is therefore not "a cancellation estimate": it is a bound on an INTEGER COUNT whose expected
# value is `3^m/p = 2^{−49.3}`. One-sided, integer-valued, with `1023` accidents of pure slack over an
# expectation of essentially zero.**
#
# **Theorem 107 (the norm form — accidents are heavy, and sometimes impossible, [P+M]): let
# `V_v(x) = Σ_{j<m}v_jx^j` and `\mathcal N(v) := \mathrm{Norm}_{ℚ(ζ_u)/ℚ}V_v(ζ_u) = ∏_{ζ^{u/2}=−1}V_v(ζ)`.
# Because `u` is a `2`-power and `\deg V < m = φ(u)`, the Ramanujan sums `c_u(j−k)` vanish for
# `0<|j−k|<u/2`, giving EXACTLY `Σ_ζ|V_v(ζ)|^2 = m\,w(v)`, `w(v) = ` Hamming weight `= \|v\|_2^2`. Hence by
# AM–GM, and with conjugate roots pairing,**
# > **`0 \;<\; \mathcal N(v) \;≤\; w(v)^{m/2}`  for every `v ∈ \{0,±1\}^m∖0`.**
# **Four corollaries. (a) SPARSITY FLOOR: `p \mid \mathcal N(v)` forces `w(v) ≥ p^{2/m}` — at the critical
# rung EVERY ACCIDENT VECTOR HAS HAMMING WEIGHT `≥ 16`. This is the first proved structural constraint the
# program has on the accident set, and in coding language it is a minimum-distance bound for the ternary
# kernel code. (b) EMPTINESS THRESHOLD: `N(p,ω) = 0` identically whenever `p > m^{m/2}`. (c) GALOIS
# INVARIANCE: `N(p,ω) = N(p,ω^a)` for every `a` coprime to `u` — the accident count does not depend on
# which primitive `ω` is chosen. (d) `ω`-FREE FORMULA: double accidents need `w ≥ p^{4/m} = 2^{7.88} = 236 > 128 = m`,
# IMPOSSIBLE at the critical rung, so** `m\,N(p) = \#\{v∈\{0,±1\}^m∖0 : p \mid \mathcal N(v)\}` **exactly —
# the residual is a pure count of ternary points on a fixed degree-`m` positive form, with no auxiliary
# choice.** **[M]: all four verified by exhaustive enumeration of the `6560` ternary vectors at `u=16` —
# max norm `2401 = 7^4` against ceiling `4096`; all norms positive; `N(p,ω)` identical across all `8`
# primitive `ω` at every accident prime; `mN(p) = \#\{p\mid\mathcal N\}` at all ten primes `p ≥ 97` and
# FAILING at `p = 17` — exactly and only where `p^2 ≤ 2401` permits double accidents, as (d) predicts.**
#
# **Theorem 108 (THE LOOP IS CLOSED — no further reformulation can gain, [P]):
# `N \to \mathrm{Tr}(η) \to W(0) \to F(−1) \to N` is a cycle of INVERTIBLE maps with explicitly known
# coefficients (Thm 73 affine; `W(0)=\mathrm{Tr}(η)` and `F(−1)=\mathrm{Tr}(η)` identities). Every node
# therefore carries exactly the same information, and any statement provable at one node is provable at
# all. THE BIT-GAIN OF REFORMULATION ALONG THIS CYCLE IS PROVABLY ZERO. Progress requires attaching a
# genuinely NON-INVERTIBLE input — an inequality, not an identity. Theorem 107 is the round's first such
# input in many rounds.**
#
# **AND THE FOURTH REGIME CATCH — this time caught by the banked rule, not by being burned. The `u=16`
# census (`1391` admissible primes, only `11` with `N>0`, all `p<1000`) is not evidence that accidents are
# rare: `N=0` is FORCED there by Thm 107(b). The `u=32` census (`380` primes, `100\%` with `N>0`, mean
# `R = Np/3^m = 0.9898`, `\max R = 1.766`) sits on the OTHER side of the governing ratio `3^m` vs `p`
# (`3^{16} ≫ p` there, `3^{128} ≪ p` at the prize). It confirms the model's MEAN in the many-accident
# regime and says NOTHING about the tail `\Pr[N ≥ 1024]` that the wall needs. Reported as a mean check, not
# as support for the wall.**
#
# **BIT-GAIN 0.0000 on the wall — but a proved sparsity floor, an `ω`-free formula, and a proof that the
# program's reformulation cycle is exhausted.**

*Round output. **[P]** proved, **[M]** measured (`experiments/norm_form.py`: exhaustive norm-form census at
`u=16`; `experiments/residual_u16.py`, `experiments/residual_u32.py`: accident censuses by
meet-in-the-middle). Attacks the residual `N` at `z=−1` identified in `ORCH_the_two_phases.md` §3.
No subagents used.*

---

## 1. Theorem 106 — trace quantization, and the wall as `N ≤ 1023` **[P]**

Theorem 73: `p(N+1) = 3^m + u\,\mathrm{Tr}(η)`. Solve:

> **`\mathrm{Tr}(η) \;=\; \dfrac pu\,(N+1) \;-\; \dfrac{3^m}u`.**

At the critical rung `p = 2^{252.15}`, `3^m = 2^{202.88}`, so `3^m/p = 2^{−49.27}` and the second term is
negligible against the first. Three exact consequences:

**(i) The sign is forced.** `u\mathrm{Tr}(η) = p(N+1) − 3^m ≥ p − 3^m > 0`. **`\mathrm{Tr}(η) > 0`
always** — the sign question that occupied several rounds is, at the critical rung, closed by arithmetic.
(At small rungs with `3^m > p` the sign genuinely varies; that is the other side of the ratio.)

**(ii) The model's prediction is a proved lower bound.** `\mathrm{Tr}(η) ≥ (p−3^m)/u = |G|(1−2^{−49.3})`
where `|G| = (p−1)/u`. And the equidistribution model of Thm 104 predicts
`F(−1) = |G|(α−β)^m = |G|·1^m = |G|`, since `α−β = 1` exactly (the Kronecker mean).

> **The model's predicted value at `z = −1` is precisely the `N = 0` floor, and that floor is a theorem.**
> Of the two-sided statement "the model is accurate at `z=−1`", the *lower* half holds exactly, with no
> loss and no hypothesis. Only the upper half is open. This is the cleanest thing the round produced
> about the `z=−1` catastrophic cancellation of Thm 105: the collapse from `C^m` to `1` is not merely
> predicted, it is *forced from below*.

**(iii) The wall.** The budget is `|\mathrm{Tr}(η)| ≤ pB/u` with `B = 2^{10} = 1024`. Substituting:

> ### THE WALL, ELEMENTARY FORM
> `|p(N+1) − 3^m| ≤ pB \iff N + 1 ≤ B + 3^m/p \iff` **`N(p,ω) \;≤\; 1023`.**

The trace is **quantized**: `\mathrm{Tr}(η) ≈ (N+1)\cdot p/u`, in units of `p/u ≈ |G| = 2^{244.15}`, and
`N` is the quantum number. The `10` bits of genuine slack identified in `ORCH_the_moment_ceiling.md` §2 are
exactly `\log_2 B`, and they are exactly the room between `N = 0` and `N = 1023`.

> **The wall is a bound on an integer count with expectation `2^{−49.3}`, allowed to be as large as
> `1023`.** It is one-sided (the lower side is automatic), integer-valued, and free of any cancellation
> language. Every analytic reformulation the program has built — `Z(t)`, `W(t)`, `F(z)`, the Mellin
> family, the moments — reduces to this.

## 2. Theorem 107 — the norm form: accidents are heavy **[P + M]**

For `v ∈ \{0,±1\}^m∖0` put `V_v(x) = Σ_{j<m}v_jx^j` and

> **`\mathcal N(v) := \mathrm{Norm}_{ℚ(ζ_u)/ℚ}\big(V_v(ζ_u)\big) = ∏_{ζ:\,ζ^{u/2}=−1}V_v(ζ) \;∈\; ℤ`.**

Since `\deg V_v < m = φ(u)` and `Φ_u` is the minimal polynomial of `ζ_u`, `V_v(ζ_u) ≠ 0`, so
`\mathcal N(v) ≠ 0`. The primitive roots pair into conjugates (`u ≥ 4` has no real primitive root), so
`\mathcal N(v) = ∏_{m/2\ \text{pairs}}|V_v(ζ)|^2 > 0`: **the norm form is positive definite on nonzero
ternary points.**

**The exact second moment.** `Σ_ζ|V_v(ζ)|^2 = Σ_{j,k}v_jv_k\,c_u(j−k)` with `c_u` the Ramanujan sum. For
`u = 2^s` and `0 < |d| < u/2` we have `\gcd(u,d) = 2^t` with `t ≤ s−2`, so `u/\gcd ≥ 4` and
`μ(u/\gcd) = 0`. Since `|j−k| ≤ m−1 < u/2`, all off-diagonal terms vanish:

> **`Σ_ζ|V_v(ζ)|^2 \;=\; φ(u)\,Σ_jv_j^2 \;=\; m\,w(v)`**, `w(v) := \#\{j : v_j ≠ 0\} = \|v\|_2^2`.

**AM–GM on the `m` factors `|V_v(ζ)|^2`:**

> ### `0 \;<\; \mathcal N(v) \;≤\; w(v)^{m/2} \;≤\; m^{m/2}`

**(a) Sparsity floor.** An accident is a `v` with `V_v(ω) ≡ 0 \bmod p`, i.e. `\mathfrak p \mid V_v(ζ_u)`
for the prime `\mathfrak p` above `p` determined by `ω`; hence `p \mid \mathcal N(v)`, and since
`\mathcal N(v) > 0`, `p ≤ \mathcal N(v) ≤ w(v)^{m/2}`. Therefore

> **every accident vector satisfies `w(v) ≥ p^{2/m}`.** At the critical rung
> `p^{2/m} = 2^{2·252.15/128} = 2^{3.940} = 15.34`, so **`w(v) ≥ 16`.**

In coding language: the ternary kernel code `\{v : Σv_jω^j ≡ 0\}` has **minimum weight `≥ p^{2/m}`**. This
is the program's first *proved* structural constraint on the accident set — all previous statements about
accidents were counts or heuristics. It kills every sparse accident outright.

**(b) Emptiness threshold.** If `p > m^{m/2}` then `p > \mathcal N(v)` for all `v`, so no accident exists:
**`N(p,ω) = 0` identically.** At `u = 16` the ceiling is `8^4 = 4096`; at `u = 32`, `16^8 = 2^{32}`; at the
critical rung, `128^{64} = 2^{448}`, against `p = 2^{252.15}` — **the prize sits `196` bits BELOW its
emptiness threshold**, so nothing forbids accidents there.

**(c) Galois invariance.** `σ_a: ζ_u ↦ ζ_u^a` permutes the primes above `p` and fixes `ℚ`, and
`σ_a(V_v(ζ)) = V_v(ζ^a)`. Hence `V_v(ζ) ≡ 0 \bmod \mathfrak p \iff V_v(ζ^a) ≡ 0 \bmod σ_a\mathfrak p`, so
**`N(p,ω) = N(p,ω^a)` for every `a` coprime to `u`.** The accident count depends only on `p`; write `N(p)`.

**(d) The `ω`-free formula.** If `v` were an accident for two distinct primes `\mathfrak p_1 ≠ \mathfrak p_2`
above `p`, then `p^2 \mid \mathcal N(v) ≤ m^{m/2}`, forcing `w(v) ≥ p^{4/m} = 2^{7.88} = 235.6`. But
`w ≤ m = 128`. **Contradiction — no double accidents at the critical rung.** Therefore

> **`m\,N(p) \;=\; \#\{v ∈ \{0,±1\}^m∖0 \;:\; p \mid \mathcal N(v)\}`  exactly.**

The residual is a **pure count of ternary lattice points on which a fixed positive degree-`m` form is
divisible by `p`** — no `ω`, no orbit, no choice. This is the "ideal/platonic" form of the accident count:
intrinsic to the cyclotomic field and the box, with the multiplicative-orbit language eliminated.

**Measured [M]** (`experiments/norm_form.py`, exhaustive over all `6560` nonzero `v` at `u=16, m=8`):

| check | prediction | result |
|---|---|---|
| `\max_v\mathcal N(v)` | `≤ 8^4 = 4096` | `2401 = 7^4` ✔ |
| `\mathcal N(v) > 0` | all | all `6560` ✔ |
| `N(p,ω)` across the `8` primitive `ω` | constant | constant at **every** accident prime ✔ |
| `mN(p) = \#\{p\mid\mathcal N\}` | holds when `p^2 > \max\mathcal N` | holds at all ten `p ≥ 97`; **fails at `p=17`** (`3072` vs `2560`) ✔ |
| min accident weight `≥ p^{2/m}` | floor | `3,4,5,5,5,7,6,5,5,6,7` vs floors `2.03…5.45` ✔ |

The failure at `p = 17` is the sharpest confirmation in the table: `17^2 = 289 ≤ 2401`, so double accidents
are *permitted* there and (d)'s hypothesis fails — and the identity breaks exactly and only there.

**Accident primes at `u=16`:** `\{17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881\}` — eleven, matching
the independent meet-in-the-middle census. Above `881`, no admissible prime divides any norm value, and
above `4096` none can.

## 3. Theorem 108 — the loop is closed **[P]**

The program's central quantity has been carried through five names. The maps between them:

| from | to | map | invertible? |
|---|---|---|---|
| `N` | `\mathrm{Tr}(η)` | `\mathrm{Tr} = (p(N+1)−3^m)/u` (Thm 73) | affine, **yes** |
| `\mathrm{Tr}(η)` | `W(0)` | `W(0) = Σ_cσ_c = \mathrm{Tr}(η)` (Thm 98) | identity, **yes** |
| `W(0)` | `F(−1)` | `F(−1) = Σ_c(−1)^{ν(c)}\|σ_c\| = \mathrm{Tr}(η)` (Thm 104) | identity, **yes** |
| `F(−1)` | `N` | invert Thm 73 | affine, **yes** |

> **Every edge of the cycle `N → \mathrm{Tr}(η) → W(0) → F(−1) → N` is a bijection with explicitly known
> coefficients. Hence all four nodes carry identically the same information, and a statement is provable
> at one iff it is provable at all. The bit-gain of reformulation along this cycle is exactly `0` — not
> empirically, but as a theorem.**

**Corollary (what can still move).** Anything hanging off the cycle is a *sufficient condition*, obtained
by attaching a non-invertible step, and the program has now audited every such step it built:

- parity–magnitude independence → an averaging statement (Thm 90); averages are blind to points (Thm 101);
- the mean-square identity → exact, then Cauchy–Schwarz loses precisely at `t=0` (Thm 98–100);
- the fourth and all higher moments → averages again (Thm 102);
- the global sup → `\|a\|_1`, the trivial bound (Thm 101(a));
- involutions / cyclic sieving at `z=−1` → refuted (Thm 95).

> **Progress requires a genuinely non-invertible input that loses in the harmless direction.** Theorem 107
> is exactly that — an inequality (`\mathcal N ≤ w^{m/2}`) that discards information about the *phases* of
> the conjugates and keeps only their magnitudes, and it buys a real constraint (`w ≥ 16`). It is the first
> such input the program has added since the hard cap.

## 4. The censuses, and the fourth regime catch **[M]**

**`u = 16` (`experiments/residual_u16.py`):** `1391` admissible primes up to `120000`; `11` with `N > 0`
(`0.8\%`), all below `1000`; `\max R = 2.148` at `p = 881`, `R := Np/3^m`.

> **This sample is uninformative, and Theorem 107(b) says why:** `N = 0` is *forced* for every
> `p > 4096`, and in fact for every `p > 881` here. Reading `0.8\%` as "accidents are rare" would have been
> the fourth regime mismatch — caught this time by applying the rule banked in
> `ORCH_the_moment_ceiling.md` §3 *before* interpreting, rather than after being burned.

**`u = 32, m = 16` (`experiments/residual_u32.py`), all `p` far below the `2^{32}` ceiling:**

```
primes tested: 380    N>0: 380 (100.0%)    N=0: 0
mean R = 0.9898       max R = 1.766        #R>2: 0    #R>3: 0
top:  p=32993 N=2304 R=1.766 | p=51137 N=1344 R=1.597 | p=55009 N=1056 R=1.349
window creep:  [97,5k) 1.023 | [5k,15k) 1.332 | [15k,30k) 1.184 | [30k,60k) 1.766
```

Every prime has accidents; the model mean is matched to `1\%`; `R` never exceeds `1.77`.

**What this is worth, stated honestly.** `R − 1 = (u\mathrm{Tr}(η) − p)/3^m` by Thm 73, so `R` is a direct
restatement of the trace — the measurement is *of the wall's quantity*, which is why it is the right thing
to census. But the governing ratio is `3^m` vs `p`:

| | `3^m` vs `p` | `\mathbb E[N] = 3^m/p` | what `R` measures |
|---|---|---|---|
| `u=32` census | `3^{16} ≫ p` | `≈ 10^3` | bulk concentration of a large count |
| **critical rung** | `3^{128} ≪ p` | `2^{−49.3}` | `R` is quantized: `0`, or `≥ 2^{49.3}` |

> **The census is on the wrong side.** In the many-accident regime `R` concentrates near `1` for the
> ordinary reason that a large Poisson count does; multiplicative concentration is *impossible* in the
> prize regime, where `N` is an integer with mean `2^{−49.3}` and a single accident already sends
> `R` to `2^{49.3}`. What the wall needs is the far tail `\Pr[N ≥ 1024]`, which `380` primes in the bulk
> regime cannot see. **Recorded as a confirmation of the model's mean, and as nothing more.**

The one transferable observation: `\max R` *fell* from `2.148` (`u=16`, but that sample is the forced one)
to `1.766` (`u=32`, `6×` more primes) — concentration not degrading as `m` doubles. Weak, and in the wrong
regime; noted, not leaned on.

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 106 (`\mathrm{Tr}(η) = \tfrac pu(N+1) − \tfrac{3^m}u`; forced positivity; the model
value `|G|` is the proved `N=0` floor, so the lower half of "the model is accurate at `z=−1`" is a theorem;
the wall `\iff N ≤ B−1 = 1023`); Thm 107 (`Σ_ζ|V_v(ζ)|^2 = mw(v)` exactly; `0 < \mathcal N(v) ≤ w(v)^{m/2}`;
sparsity floor `w ≥ p^{2/m}`, i.e. `w ≥ 16` at the critical rung; emptiness threshold `p > m^{m/2}`; Galois
invariance of `N(p,ω)`; no double accidents and the `ω`-free formula `mN(p) = \#\{p\mid\mathcal N\}`);
Thm 108 (the reformulation cycle is a cycle of bijections, so its bit-gain is exactly zero).

**Measured [M]:** the full `u=16` norm-form census — max norm `2401` vs ceiling `4096`, positivity,
`ω`-independence at every accident prime, the `ω`-free formula holding for `p ≥ 97` and failing at `p=17`
exactly where predicted, and the weight floor respected at all eleven accident primes; the `u=32` accident
census (`380` primes, mean `R = 0.9898`, `\max R = 1.766`).

**Owned:** the `u=16` census was about to be read as evidence and is not — `N=0` is forced there. The
`u=32` census is in the many-accident regime, opposite the prize, and bounds no tail. Both are labelled as
such in the note rather than in a later correction, which is the point of the banked rule.

**Not claimed:** any bound on `N`; that `\max R ≤ 1.77` persists (wrong regime, `u=32`); that the sparsity
floor `w ≥ 16` is anywhere near sharp (the `u=16` data shows floors of `2–5` against actual minima of
`3–7`, i.e. slack of `1.4–2×` — pattern (P-d) again); that AM–GM is the best available norm bound (it is
tight only when all `m` conjugates have equal modulus, which the measured `2401 = 7^4 < 4096` shows they
never do).

**Method note.** Attacking `N` directly did what three rounds of analytic route-elimination did not: it
produced a new *inequality*. The reason is Theorem 108 — the analytic reformulations are all bijections of
one another, so no amount of moving between them can gain, and the only productive move is to leave the
cycle by discarding information deliberately. Throwing away the phases of the `m` conjugates and keeping
only `Σ|V(ζ)|^2 = mw` costs everything about cancellation and buys a clean minimum-weight bound. That is
the shape of the next several rounds' work if there is to be any: find further non-invertible inputs that
lose in directions the wall does not care about. The wall itself is now stated in its smallest possible
form — *an integer count of ternary lattice points on a positive form is at most `1023`* — with the model
predicting `2^{−49.3}` and the lower half of that prediction already proved.
