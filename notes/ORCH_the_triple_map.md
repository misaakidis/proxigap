# THE TRIPLE MAP: the sign cancellation attacked directly — and BOTH the sign and the magnitude turn out
# to be governed by the SAME map, `×3` on the coset group. **Theorem 77 (the coboundary form) [P+M]: with
# `P(c) := ∏_{j<m}\sin\!\big(π(cω^j \bmod p)/p\big) > 0` — well-defined on the coset group
# `G = 𝔽_p^*/⟨ω⟩` (verified) — every conjugate of the period unit is a RATIO OF `P` AT `3c` AND `c`:**
# `|σ_c(η)| = P(3c)/P(c)`, **verified for every coset at four primes. The magnitude is a multiplicative
# COBOUNDARY for the map `T: c ↦ 3c` on `G`.** The mechanism is the Dirichlet kernel written as a sine
# ratio, `1+2\cos(2πa/p) = \sin(3πa/p)/\sin(πa/p)`: the ternary alphabet *is* tripling. And `P` is the
# archimedean avatar of the ramified prime: `2^{2m}P(c)^2 = |σ_c(π_F)|` for `π_F = N_{ℚ(ζ_p)/F}(1−ζ_p)`,
# with `∏_{c∈G}P(c)^2 = p/2^{p−1}` (verified) — so `N_{F/ℚ}(π_F) = p`. **Corollary 77.1: `\mathrm{Norm}(η)
# = ±1` is now STRUCTURAL — a coboundary telescopes — and it telescopes SEPARATELY ON EVERY `×3`-CYCLE:
# `∏_{i<L}|σ_{3^ic}| = 1` for each cycle of `T`. The single global norm constraint refines into `|G|/L`
# independent ones, and this explains Theorem 75's kill at the root: the norm is uninformative because it
# is a telescoping identity, not an estimate.** **Theorem 78 (the sign is a CARRY parity) [P+M]:
# `\mathrm{sign}\,σ_c(η) = (−1)^{D(c)}`, `D(c) = Σ_{j<m}\big\lfloor 3(cω^j \bmod p)/p \big\rfloor` — and
# `⌊3a/p⌋` is exactly the CARRY when tripling `a` mod `p`. So the sign is the parity of the total carry of
# tripling the orbit — the program's banked carry principle (P4, Kummer at 2) reappearing at base 3, on
# the accident side, where Theorem 69 had proved the binary engine blind. Verified at every coset, every
# prime.** **Theorem 79 (moments ARE the alphabet ladder — the second lead retired) [P+M]:
# `9^m + u·\mathrm{Tr}(η^2) = p·W(p)`, `W` the quinary accident count weighted by `(1,2,3,2,1)` — verified
# exactly at two primes. The `r`-th moment of the period unit is the `(2r+1)`-alphabet weighted count, so
# the moment method IS the banked alphabet ladder, which floors at `√p`. The scanner's surviving lead #2
# (per-prime low-moment evaluation) therefore cannot beat `√p` either.**
#
# **THE WALL, FINAL FORM: `\displaystyle \mathrm{Tr}(η) = Σ_{c∈G} (−1)^{\mathrm{carry}(c)}\,e^{\,h(3c)−h(c)}`
# with `h = \log P` — an ERGODIC SUM FOR `×3` ON `G`, weighted by a coboundary, signed by a carry parity.
# Both scanner leads are now retired on evidence; the replacement target is Furstenberg-flavoured `×3`
# dynamics, which the program reached independently three times (Conjecture F, the middle third, the
# carry) before it became forced.**
#
# **BIT-GAIN 0.0000. No bound moves. The wall is now a single named dynamical object, and the two
# literature routes into it are provably closed.**

*Round output. **[P]** proved, **[M]** verified exactly (`experiments/coboundary.py`: `u = 16`,
`p ∈ {97, 353, 881, 2113}` — `P` coset-well-defined, `|σ_c| = P(3c)/P(c)` at every `c`, carry-parity sign
at every `c`, `∏P^2 = p/2^{p−1}`; moment identity at `p ∈ {97, 353}`). Direct attack on the sign
cancellation of `ORCH_the_sign_problem.md`.*

---

## 1. Theorem 77 — the coboundary form **[P + M]**

**The mechanism.** The ternary Fourier factor is a Dirichlet kernel, hence a sine ratio:
`1 + 2\cos(2πa/p) = \dfrac{\sin(3πa/p)}{\sin(πa/p)}`. Writing `S(a) := \sin(π(a \bmod p)/p) > 0` and
tracking the sign of the numerator's fold-over (§2), `|f(a)| = S(3a)/S(a)`. Multiplying along the orbit:

> **`|σ_c(η)| = \dfrac{P(3c)}{P(c)}`, `P(c) := ∏_{j<m} S(cω^j)`.**

**`P` lives on the coset group.** `P(cω) = P(c)`, because the shift replaces the factor `S(c)` by
`S(cω^m) = S(−c)` and `\sin(π(p−c)/p) = \sin(πc/p)`. So `P : G → ℝ_{>0}`, `G = 𝔽_p^*/⟨ω⟩`. *(Verified.)*

**`P` is the archimedean avatar of the ramified prime.** `|1 − ζ_p^a| = 2\sin(π a/p)`, and the full
`⟨ω⟩`-orbit is the `±`-double of `\{cω^j\}_{j<m}`, so `2^{2m}P(c)^2 = |σ_c(π_F)|` where
`π_F := N_{ℚ(ζ_p)/F}(1−ζ_p)` generates the prime of `F` above `p`. Consistently
`∏_{c∈G}P(c)^2 = p/2^{p−1}` — i.e. `N_{F/ℚ}(π_F) = p`, the classical `∏_{a=1}^{p−1}2\sin(πa/p) = p`.
*(Verified to `10^{−6}` at four primes.)*

**Corollary 77.1 — why the norm was uninformative, structurally.** A coboundary telescopes:
`∏_{c∈G}P(3c)/P(c) = 1` since `T: c ↦ 3c` is a bijection of `G`. So `\mathrm{Norm}(η) = ±1` is not a fact
about `η`'s size at all — it is an identity of the shape "a difference of a potential sums to zero."
**Sharper: it telescopes on every `T`-cycle separately —** for a cycle `c, 3c, …, 3^{L−1}c`,
`∏_{i<L}|σ_{3^ic}| = P(3^Lc)/P(c) = 1`. The one global constraint refines into `|G|/L` independent
cycle-constraints. This is the root explanation of Theorem 75: the entire Myerson–Duke–Habegger
machinery computes a telescoping identity, which is why it returned `0.0000` at 20/20 primes and why it
cannot see the trace.

## 2. Theorem 78 — the sign is a carry parity **[P + M]**

`\sin(3πa/p)` is positive or negative according to `⌊3a/p⌋` being even or odd (the numerator's argument
crosses `π` and `2π` at `a/p = 1/3, 2/3`). Hence, exactly:

> **`\mathrm{sign}\,σ_c(η) = (−1)^{D(c)}`, `D(c) := Σ_{j<m} \big\lfloor 3(cω^j \bmod p)/p \big\rfloor`.**

*(Verified at every coset at every prime tested.)* This refines the middle-third law (Thm 76): `⌊3a/p⌋ ∈
\{0,1,2\}` is `1` exactly on the middle third, so the parities agree — but the floor form is the better
object, because **`⌊3a/p⌋` is precisely the carry generated when tripling `a` modulo `p`.**

> **The sign of a conjugate is the parity of the total carry incurred by tripling the orbit.**

The program's banked **carry principle** (P4; Kummer's `v_2(\binom{}{}) = \#\text{carries}`, the engine
that closed maximality at the prime 2) thus reappears — at base 3, on the accident side, in the sector
Theorem 69 proved invisible to the `𝔽₂`-fibre. The two halves of the program use the same idea at
different primes; that they never met was a theorem (Thm 69), and this is the first object that speaks
both languages.

## 3. Theorem 79 — moments are the alphabet ladder: the second lead retired **[P + M]**

Squaring the Fourier factor gives the weight vector `(1,2,3,2,1)` on exponents `−2..2` (the ternary
autocorrelation), so the Theorem-73 derivation run with `F = f^2` yields

> **`9^m + u·\mathrm{Tr}(η^2) = p·W(p)`,  `W(p) := Σ_{k ∈ \{-2..2\}^m,\ Σ_j k_jω^j ≡ 0} ∏_j w_{k_j}`.**

**Verified exactly:** `p = 97` → `43052577 = 43052577` (`W = 443841`); `p = 353` → `43941793` both sides
(`W = 124481`). Generally the `r`-th moment of `η` is the weighted accident count for the alphabet
`\{-r..r\}`. **So the moment method is not a new route — it is the banked alphabet ladder** (`Q_j ≤
\sqrt{Q_{j+1}}`, floored at `√p`, `ORCH_the_anticlinging_attack.md` Thm 49 / the no-go ledger). The
scanner's surviving lead #2 (per-prime low-moment evaluation via point counts) inherits that floor and
cannot reach the budget. Both ranked leads of the second sweep are now retired on evidence.

## 4. The wall, final form — and why `×3` was inevitable

> **`\displaystyle \mathrm{Tr}(η) \;=\; Σ_{c∈G} (−1)^{\mathrm{carry}(c)}\; e^{\,h(3c)-h(c)}`, `h := \log P`,
> `\mathrm{carry}(c) = Σ_{j<m}⌊3cω^j/p⌋`.**
> An **ergodic sum for the `×3` map on the finite abelian group `G`**, with a coboundary weight and a
> carry-parity sign — to be bounded by `O(p/u)`, uniformly in `p`, while the unsigned sum is `≥ |G|` by
> AM–GM (Thm 75) and is measured `≈ 20×` larger at `u = 16`.

Both halves — magnitude and sign — are generated by tripling. That is not a coincidence but the
alphabet: `\{0,±1\}` has generating function `1+z+z^{-1}`, whose closed form is the `3`-fold sine ratio.
**The ternary box IS the `×3` map.** The program reached this structure three independent times before
it became forced: Conjecture F (finite-field Furstenberg transversality, guessed from analogy), the
middle-third arc (Thm 76, from the sign of the kernel), and now the carry (Thm 78, from the floor
function). Three arrivals at `×2×3`-flavoured dynamics is the strongest available signal that the wall's
home is there — and it is consistent with the literature's silence, since quantitative finite-field
transversality is precisely what both sweeps found does not exist.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 77 (coboundary form; `P` coset-well-defined; `2^{2m}P^2 = |σ_c(π_F)|`;
`N_{F/ℚ}(π_F) = p`) and Cor 77.1 (per-`×3`-cycle telescoping — `|G|/L` independent norm constraints —
and the structural explanation of Thm 75); Thm 78 (sign = carry parity, refining the middle-third law);
Thm 79 (moments = alphabet ladder, hence the `√p` floor applies to the moment route).

**Measured [M]:** all of Thm 77–78 at every coset of four primes; `∏P^2 = p/2^{p−1}` to `10^{−6}`;
Thm 79's identity exactly at two primes.

**Retired on evidence:** the second sweep's lead #2 (low moments), by Thm 79. With lead #1 killed last
round (Thm 75), **both** ranked recommendations of the second sweep are closed — each by an exact
identity showing the proposed tool computes something the program already owns.

**Not claimed:** any bound on the ergodic sum (the wall); that `×3` dynamics on `G` is tractable (the
literature says it is not — that is the honest state); that the carry connection yields leverage today
(it is an exact reformulation that re-contacts P4, and its value is direction, not a bound); any
relation between `π_F` and the compounding invariant (untested).

**Method note.** "Attack the sign cancellation directly" resolved by taking the sign's definition
literally: the sign came from a `\sin(3πa/p)` fold-over, so the natural move was to keep the sine rather
than the cosine — and the moment the Dirichlet kernel was written as a ratio, the magnitude collapsed
into a coboundary, the norm became a telescoping triviality (explaining the previous round's kill from
above rather than by measurement), and the sign became a carry. One substitution reorganized four
banked results into a single dynamical statement. The wall is exactly as hard as it was this morning;
it is now one object with one name, and the two roads the literature offered are provably closed rather
than merely unpromising.
