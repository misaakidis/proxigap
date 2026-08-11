# THE RESONANCE PROBE: the most credible published threat to the wall's TRUTH, actually run — and it
# comes up 75 bits short. **Theorem 87 (the resonance bound for the period family, [P+M]): the resonance
# method admits a CLOSED FORM on this family. Take the resonator supported on the BINARY SUB-BOX
# `A := \{S(v) : v ∈ \{0,1\}^m\}`, `S(v) = Σ_j v_jω^j` — chosen because differences of `A` land in the
# ternary spectrum AUTOMATICALLY (`S(a)−S(b) = S(a−b)`, `a−b ∈ \{0,±1\}^m`), so orthogonality evaluates
# every pair. Then**
# `\displaystyle \max_{c≠0}σ_c \;≥\; \frac{Σ_{c≠0}σ_c|R(c)|^2}{Σ_{c≠0}|R(c)|^2} \;≥\; |A|\cdot\frac{p−3^m}{p−|A|}, \qquad |A| = 2^m.`
# **Verified at five primes: the inequality holds in every case, and the ratio converges to the closed
# form as `p/3^m` grows (`176.62` vs `174.91` at `p = 20161`, within `1\%`), so the formula is exact to
# `O(3^m/p) = 2^{−49}` at the prize rung. AT THE CRITICAL RUNG THE METHOD FORCES `\max_cσ_c ≥ 2^{128}` —
# which is `74.9` BITS BELOW THE HARD CAP `3^m = 2^{202.9}` and `126.2` BITS BELOW THE TRACE BUDGET
# `2^{254.15}`. The threat is real technology, correctly aimed, and quantitatively harmless.**
# **Theorem 88 (why resonance is structurally weak here, [P]): a resonator can only be supported on a
# DIFFERENCE-CLOSED subset of the spectrum — otherwise the pairs do not resonate — and the largest natural
# such subset of a ternary box is its binary sub-box. The shortfall is therefore exactly the
# ternary-over-binary entropy `(3/2)^m = 2^{74.9}`: resonance sees `\{0,1\}^m` where the problem lives on
# `\{0,±1\}^m`. The 74.9-bit deficit is not slack in the implementation — it is the alphabet.**
# **Theorem 89 (the threat is sealed, [P]): resonance CANNOT refute the wall without sign coherence. The
# trace is EXACTLY pinned by the accident count (`p(N+1) = 3^m + u\mathrm{Tr}(η)`, Thm 73), so a lower
# bound on `\max|σ_c|` or on the measure of large `|σ_c|` is consistent with ANY value of `N` — large
# positive and negative conjugates coexist freely. To force `N` large one needs many large conjugates of
# the SAME SIGN, and the carry sign is provably not a character (`48–50\%` multiplicativity violations,
# `ORCH_the_hard_cap` §4). The threat is blocked at precisely the address where every route the program
# has taken is blocked — sign coherence.** **NEW STANDING LEAD (from the sweep, Thread 3): the first
# UNCONDITIONAL PER-PRIME theorems in three sweeps. Bourgain–Konyagin–Shparlinski (arXiv:1103.0567, IMRN
# 2012), Thm 1, in explicitly our regime (`\log t ≍ \log\log p`): a coset holds at most `Ψ(k, p_{s+1})`
# points within height `k` — at `k ≈ p^{1/32}` that is `O(\log^2k) ≈ 25` points, so deep positional
# clinging is IMPOSSIBLE at every prime. Cilleruelo–Garaev (arXiv:1404.5070), Thm 1(i): their `J` is
# LITERALLY `Σ_c|[1,H] ∩ cU|^2` — the second moment of clinging counts over cosets — giving
# `Σ_c(\text{cling})^2 ≲ H` down to `H ≈ 2^{49}`, hence `\#\{c : \text{cling} ≥ κ\} ≲ H/κ^2` per prime.**
#
# **BIT-GAIN 0.0000. The wall's TRUTH survived its most credible published challenge, by 75 bits, with
# the shortfall identified as structural rather than incidental — and the program acquired its first
# per-prime clinging theorems.**

*Round output. **[P]** proved, **[M]** verified (`experiments/resonance.py`: five primes `9377 … 20161`;
the resonance inequality holds at all five; ratio/closed-form `= 2.21, 1.92, 1.48, 1.17, 1.010` as
`p/3^m` grows `1.43 → 3.07`). Adjudicates `notes/SCAN_extreme_values_literature.md` (third sweep), which
flagged the resonance method as the most credible threat and recommended exactly this probe.*

---

## 1. Theorem 87 — the resonance method, run **[P + M]**

**The setup.** `σ_c = ∏_{j<m}(1+2\cos(2πcω^j/p)) = Σ_{v∈\{0,±1\}^m} e_p(c·S(v))` — a Dirichlet
polynomial in `c` whose frequency multiset is the ternary spectrum `\{S(v)\}`. For a resonator
`R(c) = Σ_{n∈A}e_p(cn)`, orthogonality over `c ∈ 𝔽_p` gives exactly

> `Σ_{c∈𝔽_p} σ_c|R(c)|^2 = p·Σ_{(n,n')∈A^2} \#\{v : S(v) = n'−n\}`, and `Σ_c|R(c)|^2 = p|A|`.

**The choice that makes it evaluate.** Take `A = \{S(v) : v ∈ \{0,1\}^m\}` — the binary sub-box. Then
for *any* pair `(n,n') = (S(a),S(b))`, `n'−n = S(b−a)` with `b−a ∈ \{0,±1\}^m`: **every pair is
resonant**, so the double count is `≥ |A|^2`. Removing the `c = 0` term (`σ_0 = 3^m`, `|R(0)|^2 = |A|^2`):

> **`\displaystyle \max_{c≠0}σ_c ≥ \frac{Σ_{c≠0}σ_c|R|^2}{Σ_{c≠0}|R|^2} ≥ \frac{|A|^2(p−3^m)}{|A|(p−|A|)} = 2^m\cdot\frac{p−3^m}{p−2^m}.`**

**Verified [M]** (`u = 16`, `m = 8`, `|A| = 256 = 2^m` — `S` injective on the binary sub-box at all five
primes):

| `p` | ratio measured | closed form | `\max σ_c` | `\max ≥` ratio |
|---|---|---|---|---|
| 9377 | 174.65 | 79.04 | 819.7 | ✓ |
| 12097 | 230.21 | 119.69 | 1568.7 | ✓ |
| 15361 | 220.08 | 149.14 | 1435.0 | ✓ |
| 17921 | 192.02 | 164.63 | 1217.1 | ✓ |
| 20161 | 176.62 | 174.91 | 762.7 | ✓ |

The measured ratio *exceeds* the closed form (spectrum collisions make the pair-count a strict
undercount at small `p/3^m`) and converges to it as `p/3^m → ∞` — `1.010` at `p = 20161`. At the prize
rung `p/3^m = 2^{49}`, so the closed form is the ratio.

**At the critical rung (`m = 128`):** `\max_{c≠0}σ_c ≥ 2^{128}(1−2^{−49})`.

> **`2^{128}` vs the hard cap `3^m = 2^{202.88}`: 74.9 bits below.**
> **`2^{128}` vs the trace budget `pB/u = 2^{254.15}`: 126.2 bits below.**

## 2. Theorem 88 — the shortfall is the alphabet, not the implementation **[P]**

A resonator contributes only through *pairs* `(n,n')` whose difference lies in the target's spectrum;
a support set that is not difference-closed wastes most of its mass. For a box alphabet the maximal
difference-closed subset available as a *support* is the binary sub-box (`\{0,1\}^m`, differences
`\{0,±1\}^m` = the full spectrum, perfectly matched). Hence the method's reach on this family is `2^m`,
against a cap of `3^m`:

> **The `74.9`-bit deficit is exactly `(3/2)^m` — the ternary-over-binary entropy. Resonance sees
> `\{0,1\}^m` where the problem lives on `\{0,±1\}^m`.** No refinement of the resonator's coefficients
> changes the exponent; only a fundamentally different amplification could, and the no-go ledger
> (`ORCH_the_fold_descent.md` Thm 50) already priced amplification schemes on this box as losing.

## 3. Theorem 89 — the threat is sealed at the sign **[P]**

Resonance produces lower bounds for `\max_c|σ_c|` and (in Soundararajan's stronger form) for the measure
of `\{c : |σ_c| ≥ e^V\}`. Neither can refute the wall:

- The trace is **exactly pinned**: `p(N+1) = 3^m + u\,\mathrm{Tr}(η)` (Thm 73). A population of large
  `|σ_c|` is consistent with *any* `N`, since large positive and negative conjugates cancel freely — and
  the ensemble is mean-zero in `\log` (Kronecker) with `Σ_cσ_c` pinned to its floor at accident-free
  primes (measured exactly, `ORCH_the_hard_cap` §2).
- To force `N` large, resonance would have to produce many large conjugates **of the same sign**. The
  sign is the carry parity, provably **not a character** (48–50% multiplicativity violations), and
  carries a nontrivial holonomy class (Thm 82) — there is no multiplicative mechanism for resonance to
  couple to.

> **The most credible published threat to the wall's truth is blocked at exactly the address where every
> route toward *proving* the wall is blocked: sign coherence.** The symmetry of that obstruction — it
> defeats attack and defence alike — is the strongest structural evidence yet that sign coherence is the
> true content of the problem, not an artifact of any one framing.

## 4. The new standing lead: per-prime clinging theorems **[S-sourced]**

The sweep's Thread 3 delivered the first *unconditional, per-prime* results in three sweeps, both in
exactly our parameter regime (subgroup order `u = 256`, `\log u ≍ \log\log p`):

- **Bourgain–Konyagin–Shparlinski**, arXiv:1103.0567 (IMRN 2012), Thm 1: for any coset `aG` and height
  `k`, `\#\{|x| : x ∈ aG,\ |x| ≤ k\} ≤ Ψ(k, p_{s+1})` with `s = s_0(k,t)` from
  `\binom{r_0+s}{s} ≤ t`, `r_0 = ⌊\log(p/2)/\log k⌋`. At `k ≈ p^{1/32}`: `s = 1`, bound
  `= Ψ(p^{1/32},3) = O(\log^2k) ≈ 25` points. **Deep positional clinging is impossible at every prime.**
- **Cilleruelo–Garaev**, arXiv:1404.5070, Thm 1(i): their solution count `J` for `x ≡ yr`, `x,y ≤ H`,
  `r ∈ U` **is literally `Σ_c |[1,H] ∩ cU|^2`** — the second moment of clinging counts over cosets —
  giving `Σ_c(\text{cling})^2 ≲ H` for `H < (p/u)^{1/n}`, covering `H ≈ 2^{49}` (the near-cap window) at
  `n = 5`; hence `\#\{c : \text{cling} ≥ κ\} ≲ H/κ^2` per prime, unconditionally.

**The gap to the wall, stated honestly:** these bound *positional* clinging (orbit points near `0`), not
the Birkhoff-sum level sets `\{c : \log|σ_c| ≥ V\}` that actually control the trace, and they say nothing
about sign coherence. They are the first tools that survive contact with our regime; converting
positional clinging into level-set control is the next well-posed task.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 87 (the resonance closed form and its numbers); Thm 88 (the deficit is `(3/2)^m`, the
ternary-over-binary entropy); Thm 89 (resonance cannot refute the wall absent sign coherence).

**Measured [M]:** the resonance inequality at five primes; convergence of the ratio to the closed form
(`1.010` at `p/3^m = 3.07`); `|A| = 2^m` exactly (binary sub-box injective).

**Not claimed:** that no resonator does better (only that difference-closure caps the natural family at
`2^m`, and that coefficient optimization cannot change the exponent); that BKS/Cilleruelo–Garaev imply
anything about level sets or signs yet (they bound positional clinging only); that the wall is true —
only that this attack on its truth falls 75 bits short.

**Method note.** The scanner recommended a numerical falsification probe as "cheaper than theory in
either direction." It turned out cheaper still: the family's structure gives the resonance optimization
a closed form, because the ternary spectrum is the difference set of the binary sub-box — so the probe
became a theorem. The result is the healthy kind of negative: the program's central conjecture was
handed the best available weapon aimed at it, and the weapon's reach was computed exactly, in bits, and
found short by the precise quantity `(3/2)^m`. A conjecture that survives a quantified attack with a
named margin is in better standing than one that has merely not been attacked.
