# Literature sourcing sweep: extreme values, resonance method, clinging counts, carry signs

**Scope.** Third sweep, targeted on the post-Theorem-84/85/86 form of the wall
(`notes/ORCH_the_hard_cap.md`, `notes/ORCH_the_holonomy.md`): bound
`Tr(η) = Σ_c σ_c`, `σ_c = ∏_{j<m}(1+2cos(2π cω^j/p))` over `(p−1)/u` cosets, given
the hard cap `|σ_c| ≤ 3^m` (51.3 bits below budget), exact bulk calibration
(mean-log 0, variance `mπ²/9`), sub-Gumbel measured tails, and the reduction of the
wall's failure mode to `≈2^{51}`-fold sign-aligned near-cap clinging. Four threads:
(1) distribution/extremes of `L(1,χ)` as the flagship truncated-Euler-product
ensemble; (2) the resonance method as a potential attack on the wall's TRUTH;
(3) small-ball/level-set counts for orbit points in short intervals — the clinging
count one level down; (4) sign/carry equidistribution along orbits.

## Executive summary

**Thread 3 produced the sweep's first genuinely usable per-prime theorems across all
three sweeps.** Two results in the small-subgroup concentration literature bound
exactly the clinging objects, unconditionally, at every prime, in our parameter
regime (`u = 2m` tiny, `log u ≍ log log p`): (a) Bourgain–Konyagin–Shparlinski
(2011/2012) bound the number of orbit points of ANY single coset within distance
`k` of `0` by a count of smooth numbers `Ψ(k, p_{s+1})`, where `s` is determined by
`binom(r₀+s, s) ≤ u`, `r₀ = ⌊log(p/2)/log k⌋` — for `u=256` and windows below
`≈ p^{1/32}` this makes deep per-coset clinging (all or most of the `m` points in
the window) **provably impossible at every prime**; (b) Cilleruelo–Garaev (2014)
prove `J ≲ H` for the number of pairs `x,y ≤ H` with `x/y` in a small approximate
subgroup — and `J` is **literally the second moment `Σ_c |I ∩ cU|²` of the clinging
counts over the coset space**, giving `#{cosets with ≥ k points in a length-H
window} ≲ H/k²` per prime, valid down to windows of length `p^{1/n−ε}` for any
fixed `n` — which at the critical rung covers the near-cap window `H ≈ 3^{−m}p =
2^{49}` (take `n=5`). These do not close the wall (they control POSITIONAL
clinging, not the sign-aligned SIGNED sum), but they are the first published
theorems that bound the wall's own named failure-mode quantity per-prime.
Threads 1 and 2 return structural lessons rather than tools: the `L(1,χ)` ensemble
is the perfect analogy (truncated Euler product, doubly-exponential/Gumbel-like
tails proved by per-family moments, extreme values `e^γ log log q`) but its
unconditional PER-CHARACTER upper bound is still exponentially far from the truth
(`log q` vs `log log q`) — i.e., the flagship field has the same "per-instance gap"
disease as our wall, unsolved after a century; and the resonance method is a
genuine WARNING: it is engineered to force many moderately-large aligned values
using only first/second moments of the family — both of which our ensemble
possesses (Thm 73/86) — so a resonance construction adapted to the `σ_c` family is
the most plausible published-technology route to DISPROVING the wall, and nothing
in its known implementations obviously fails here. Thread 4: nothing found — no
cancellation theorem for ±1 sequences defined by carries along multiplicative
orbits exists at any density; the closest results (Katz vertical Sato–Tate,
Mauduit–Rivat digit sums, Stewart's digit lower bounds) all live one structural
step away.

---

## Thread 1 — Distribution and extreme values of L(1,χ)

**The family-tail theorem (Granville–Soundararajan).** A. Granville & K.
Soundararajan, *The distribution of values of `L(1,χ_d)`*, GAFA 13 (2003) 992–1028
(+ errata GAFA 14 (2004) 245–246). Let `Φ_x(τ)` = proportion of fundamental
discriminants `|d| ≤ x` with `L(1,χ_d) > e^γ τ`. They prove (as reproduced with
this exact display in Lamzouri, arXiv:0810.2292, eq. (1)): **uniformly for
`τ ≤ log₂ x`,
`Φ_x(τ) = exp(−(e^{τ−C₁}/τ)(1+O(1/τ)))`** — the doubly-exponential
(Gumbel-family) tail conjectured by Montgomery–Vaughan (1970s random-Euler-product
model), proved by computing large complex moments of `L(1,χ_d)` over the family.
The model: `L(1,X) = ∏_p (1−X(p)/p)^{−1}` with iid random `X(p)`; the effective
truncation is at `p ≲ log q·(stuff)` — the number of "active" Euler factors is
`≈ π(log x)`, the exact analogue of our `m`-fold truncation. Answers to the three
key questions:

- **(a) Proven tail per family:** the display above — but it is an AVERAGE over
  the quadratic family `d ≤ x` (or over characters mod `q` in later per-modulus
  variants), obtained from family moments; the uniformity ceiling `τ ≤ log₂ x` is
  exactly the point where the moment method loses control. Beyond that range only
  much weaker bounds exist.
- **(b) Tail shape and mechanism:** Gumbel-like (doubly exponential), driven by
  the rare event "`X(p) ≈ +1` for all `p ≤ e^τ`" — i.e., THE TAIL IS A CLINGING
  EVENT: `L(1,χ)` is extreme iff `χ(p) = +1` (`χ(p)` "clings to 1") for all small
  primes simultaneously. The structural identity with our tail (σ_c large iff all
  orbit points cling to `0 mod 1`) is exact and worth having on record.
- **(c) Counting extreme characters per single modulus:** the per-modulus analogue
  exists in restricted form. Littlewood (GRH): `|L(1,χ)| ≤ (2e^γ+o(1))log₂ q` for
  EVERY primitive `χ mod q`; Chowla unconditionally produced `L(1,χ_d) ≥
  (e^γ+o(1))log₂|d|` infinitely often; Y. Lamzouri, *Large values of `L(1,χ)` for
  k-th order characters and applications to character sums*, Math. Ann. (2017),
  arXiv:1503.07196, produces per-order families with `|L(1,χ)| ≥ (e^γ+o(1))log₂ q`
  (read: the extreme values are REAL, not model artifacts, and appear within a
  single character group). Lamzouri's arXiv:0810.2292 (Distribution of values of
  L-functions at the edge, 2010) extends the GS tail machinery to many families
  via a general random-Euler-product theorem (his Theorem 1: for random products
  with iid factor classes, `Φ(τ) = exp(−e^{τ−C}/τ·(1+o(1)))`-type asymptotics).
- **The sobering per-instance fact:** the best UNCONDITIONAL upper bound on a
  single `|L(1,χ)|` is still `≪ log q` (GS, *Upper bounds for |L(1,χ)|*, refine
  the constant `c` in `|L(1,χ)| ≤ (c+o(1))log q`, e.g. via smoothed
  Pólya–Vinogradov; the truth is believed `≍ log₂ q`) — after a century, the
  per-instance bound in the flagship ensemble remains EXPONENTIALLY far from the
  family-typical size, with GRH needed to close even half the gap. This is the
  exact analogue of our wall (per-prime bound vs first-moment truth), and it is
  open there too.

**Verdict: AVERAGED (family moments → doubly-exponential tails, uniformity capped
at `τ ≤ log₂ x`); per-instance unconditional bounds exponentially weaker than
truth — the analogy is perfect, including the disease.**

---

## Thread 2 — The resonance method

**The engine.** K. Soundararajan, *Extreme values of zeta and L-functions*, Math.
Ann. 342 (2008) 467–486, arXiv:0708.3990 (read in full). Mechanics (his §1, eq.
(1)): choose a "resonator" Dirichlet polynomial `R(t) = Σ_{n≤N} r(n) n^{−it}` and
compute two smoothed moments `M₁ = ∫|R|²Φ(t/T)dt`, `M₂ = ∫ζ(½+it)|R|²Φ(t/T)dt`;
then `max_{[T,2T]} |ζ| ≥ |M₂|/M₁`, and the whole method is maximizing a ratio of
two explicit quadratic forms in the free coefficients `r(n)`. Results: Theorem 1:
`max_{t∈[T,2T]} |ζ(½+it)| ≥ exp((1+o(1))√(log T/log₂T))`, AND — the part relevant
to us — a **measure/counting lower bound**: uniformly for `3 ≤ V ≤
(1/5)√(log T/log₂ T)`,
`meas{t ∈ [T,2T] : |ζ(½+it)| ≥ e^V} ≫ (T/(log T)⁴)·exp(−10V²/log₂(T)·(log 8V²/log V))`
(shape as printed in the paper) — i.e., the method forces not one but a POSITIVE
MEASURE of aligned large values, matching the Gaussian (Selberg) density up to
the constant in the exponent. Improvements: Bondarenko & Seip, *Large greatest
common divisor sums and extreme values of the Riemann zeta function*, Duke Math.
J. 166 (2017), via Gál-type GCD-sum estimates: `max ≥ exp(c√(log T·log₃T/log₂T))`;
Aistleitner's "long resonator" variant (2016); and — closest to our regime —
Aistleitner, Berkes & Seip-adjacent line culminating in **Aistleitner, Mahatab &
Munsch, *Extreme values of the Riemann zeta function on the 1-line*, IMRN 2019
(22) 6924–6932, arXiv:1703.08315: there exist arbitrarily large `t` with
`|ζ(1+it)| ≥ e^γ(log₂ t + log₃ t) + O(1)`**, via a long resonator exploiting
self-similarity — matching the Granville–Soundararajan conjectured maximum on the
1-line to the constant. The method transfers routinely to families (central values
of L-functions in Soundararajan's paper; `L(1,χ)` per modulus in later work): all
it needs is (i) a family over which first and "twisted first" moments of the
target are computable, and (ii) enough approximate multiplicative/frequency
structure to build a resonator supported on the target's large Fourier
coefficients.

**Application to `σ_c` — the honest assessment (this is a WARNING, not a tool).**
Our family satisfies the input requirements suspiciously well: `σ_c =
Σ_{v∈{0,±1}^m} e_p(c·S(v))` (`S(v)=Σv_jω^j`) is a finite "Dirichlet polynomial"
in `c` with known frequency multiset (the accident spectrum), the plain first
moment over `c` is EXACT (Thm 73), and the second moment is priced (Thm 86). A
resonator `|R(c)|²` supported on differences of spectrum points would compute
`Σ_c σ_c |R(c)|²` by pure orthogonality — the resonance ratio then forces
`max_c σ_c` (or a measure bound for `#{c : σ_c ≥ e^V}`) from below. Since the
hard cap kills the single-max threat, the dangerous output is Soundararajan-style
MEASURE bounds: a successful adaptation would produce provably many aligned large
conjugates — an attack on the wall's truth. What stands between the method and
the wall: (i) resonance productions live at the GAUSSIAN-BULK scale `V ≍
√(variance·log(family size))` — for us `√(2v₀m·ln|G|)` ≈ Gumbel scale — and the
measured ensemble is strongly SUB-Gumbel (0.63–0.68×, per ORCH_the_hard_cap),
i.e., the norm-constraint/gradient correlations (`log|σ_c| = h(3c)−h(c)`, a
coboundary increment — the exact structure Thm 77/82 identified) violate the
independence that resonance implicitly exploits; (ii) the wall only fails at
`V ≈ (log 3)m − 51.3·log 2 + log`-corrections with `2^{51}` sign-ALIGNED cosets —
resonance methods control `|σ_c|`-large sets, not sign-coherent sums, and the
carry sign is provably not a character (ORCH_the_hard_cap §4), blocking the
obvious coherence mechanism. **No published resonance implementation covers a
finite multiplicative-orbit product family like ours; the adaptation is neither
known to work nor known to fail. Recommended: run the resonance optimization
NUMERICALLY on the real family at u=16 as a falsification probe — cheaper than
theory in either direction.**

**Verdict: METHOD EXISTS, UNAPPLIED TO THIS FAMILY — flagged as the most credible
published-technology threat to the wall's truth; its known implementations force
bulk-scale (sub-cap, sub-budget) alignment only, and sign-coherence is the
unbridged gap in the threat as well.**

---

## Thread 3 — Small-ball / level-set counts for orbit points in intervals

**The per-coset clinging bound.** J. Bourgain, S. V. Konyagin & I. E. Shparlinski,
*Distribution of elements of cosets of small subgroups and applications*,
arXiv:1103.0567 (2011; published IMRN 2012) (read in full through the theorem
statements). Setting: `G ⊆ F_p^*` the subgroup of order `t | p−1`, coset `aG`,
integer height `|x| = min{|a'| : a' ≡ x (mod p)}` — i.e., DISTANCE TO 0, our
clinging window — and `U(k,t,a) = {x ∈ aG : |x| ≤ k}`. Their explicitly-stated
target regime is `log t = o(log p)`, "in particular `log t ≍ log log p`" — **our
`t = u = 2m = 256` at `p ≈ 2^{252}` is squarely inside it.** Define
`r₀(k) = ⌊log(p/2)/log k⌋` and `s₀(k,t) = max{s : binom(r₀(k)+s, s) ≤ t}`. Their
Theorem 1: for any `a ∈ F_p^*`,
**`#{|x| : x ∈ U(k,t,a)} ≤ Ψ(k, p_{s+1})`, `s = s₀(k,t)`**,
where `Ψ(x,y)` counts `y`-smooth integers `≤ x` and `p_j` is the `j`-th prime
(Theorem 2/Corollary 3: same with `Ψ(k,p_s)` for the subgroup itself or after
fixing one coprime point; Theorems 4–7: rational-height and higher-moment
variants). Numerically at our parameters: for `k ≈ p^{1/32}` (`r₀ = 32`),
`binom(33,1)=33 ≤ 256 < binom(34,2)` forces `s=1`, so a coset contains at most
`Ψ(p^{1/32}, 3) = #{2^a3^b ≤ 2^{≈8}} = O(log² k)` — around 25 — points within
`p^{1/32}` of the origin: **all-m-point (or even quarter-orbit) clinging at
windows `≤ p^{1/32}` is impossible at every prime, unconditionally.** The bound
degrades gracefully (through smooth-number counts with more admissible primes) as
the window grows toward `p^{1/4}`-ish, and is trivial by `k ≈ p^{1/2}`.

**The clinging second moment over cosets.** J. Cilleruelo & M. Z. Garaev,
*Congruences involving product of intervals and sets with small multiplicative
doubling modulo a prime*, arXiv:1404.5070 (2014; published Michigan Math. J. /
see also their GAFA 21 (2011) 892–904 companion on modular hyperbolas) (read in
full through Theorem 1 and Corollary 1). Theorem 1: let `U ⊂ F_p^*` with
`|U·U| < 10|U|` (any genuine subgroup qualifies), and let `J` = number of
solutions of `x ≡ yr (mod p)`, `x,y ∈ ℕ`, `x,y ≤ H`, `r ∈ U`. Then:
**(i) if for some constant integer `n`: `|U| < p^{n/(2n+1)}` and `|U|Hⁿ < p`,
then `J ≲ H` (i.e. `≤ H^{1+o(1)}`); (ii) if `|U| < p^{2/5}`:
`J ≲ H + |U|H²/p + |U|^{3/4}H/p^{1/4}`.**
The decisive observation for the program: `x,y` in the same window with `x/y ∈ U`
means `x,y` lie in the SAME coset of `U`, so
**`J = Σ_{cosets c} |[1,H] ∩ cU|²` — Theorem 1(i) IS the second moment of the
clinging counts over the coset space**, per prime, unconditional. Consequences at
our parameters (`|U| = u = 256`, always `< p^{n/(2n+1)}`): for any fixed `n`, the
bound holds for windows up to `H < (p/u)^{1/n}`; with `n = 5` this covers
`H = 2^{49} ≈ 3^{−m}·p` — the exact near-cap window scale — giving
`Σ_c (clinging count)² ≲ H` and hence
**`#{cosets with ≥ κ points within a length-H window} ≲ H/κ²` at every prime.**
Also relevant, same circle of ideas: Cilleruelo–Garaev GAFA 2011 (via lattice
points on conics/arcs): solutions of `xy ≡ λ (mod p)` in a box of side `M` number
`M^{o(1)}` when `M ≪ p^{1/4}` (sharp; extension to quadratic forms in Cilleruelo's
follow-up arXiv:1012.3569, Theorem 1: `≪ (M^{4/3}p^{−1/3}+1)M^{o(1)}`); Munsch &
Shparlinski, arXiv:1412.0440, extends the CG solvability results to wider
`(|U|, H)` ranges and approximate subgroups.

**What these do NOT give.** Both results control POSITIONAL clinging near a single
point (0). The wall's failure mode needs `2^{51}` cosets *sign-aligned near the
cap*, which is clinging of the whole orbit MEASURE toward `0 mod 1` (all `m`
points near 0, in the top-third sense) — the BKS/CG window bounds constrain
exactly that for deep windows, but the intermediate regime (each factor only
moderately large, `log σ_c` accumulating via many mild factors) is a level-set of
a BIRKHOFF SUM, not of a single window count, and no published result bounds
those level-sets along small multiplicative orbits. Still, these are the first
theorems in three sweeps that bound the program's own named quantity per-prime.

**Verdict: TRUE UNIFORM (PER-PRIME) BOUNDS FOUND — reported exactly above (BKS
Thm 1: smooth-number bound on per-coset window counts; CG Thm 1(i): `J ≲ H`
second-moment bound over cosets; CG GAFA 2011: `M^{o(1)}` box concentration below
`p^{1/4}`). They bound positional clinging, not the signed aligned sum; the gap
to the wall is the Birkhoff-sum level-set and the sign coherence.**

---

## Thread 4 — Sign equidistribution of products along orbits (carries)

Our sign: `ε(c) = (−1)^{#{j : \{cω^j/p\} ∈ (1/3,2/3)\}}` — parity of the orbit's
visit count to the middle third (where `1+2cos < 0`); proven non-multiplicative
(ORCH_the_hard_cap §4), holonomy class nontrivial (ORCH_the_holonomy).

- **Katz vertical Sato–Tate (the model result).** N. M. Katz, *Gauss Sums,
  Kloosterman Sums, and Monodromy Groups*, Ann. of Math. Studies 116, 1988: for
  fixed `p → ∞`, the Kloosterman angles `θ_p(a)`, `a ∈ F_p^*`, equidistribute on
  `[0,π]` w.r.t. the Sato–Tate measure `(2/π)sin²u du` — in particular the SIGNS
  of Kloosterman sums equidistribute over the family at fixed `p`. Mechanism:
  geometric monodromy of the rank-2 Kloosterman sheaf is Zariski-dense in `SL₂`
  (Deligne's equidistribution + Weil II gives power-of-p rates). Why it does not
  transfer: our `σ_c` is the trace function of the `3^m`-dimensional "ternary box"
  pushforward, a product of `m` rank-1-kernel evaluations along a FIXED small
  orbit — not a geometrically irreducible local system of bounded rank with big
  monodromy; no sheaf-theoretic treatment of such orbit-product families exists
  in the literature searched. (The horizontal analogue — sign of Kloosterman sums
  for fixed `a` over varying `p` — remains OPEN, a fair benchmark for how hard
  sign-equidistribution is once the family averaging is removed.)
- **Salié sums:** evaluate in closed form, `2√p·cos θ` with `θ` explicit (the
  sign reduces to an explicit quadratic-residue/square-root datum) — the one case
  where a sign along this kind of sum is "solved", and it is solved by exact
  evaluation, a mechanism unavailable to us (our Thm 73 IS the exact evaluation,
  and it moves the sign into the carry parity rather than resolving it).
- **Digit sums along orbits.** The Gelfond-problem literature (Mauduit & Rivat,
  *Sur un problème de Gelfond: la somme des chiffres des nombres premiers*, Ann.
  of Math. 171 (2010); and the digit-sums-of-squares companion) proves
  equidistribution mod 2 of base-q digit sums (= carry parities) along primes and
  squares — carries along ADDITIVE/polynomial sequences, with the crucial tool
  being additive-character analysis of the digit function; no multiplicative-orbit
  analogue exists. For carries along GEOMETRIC sequences the state of the art is
  lower-bound-flavored and exponentially weaker: C. L. Stewart's classical result
  (J. reine angew. Math. 319 (1980) 63–72, via Baker's method) gives the base-3
  digit-sum/nonzero-digit count of `2^n` only `> log n/(log log n + c)` — log-log
  strength after 45 years, effective but tiny; recent work (e.g. arXiv:1605.02839
  on digital sums of powers of 2) has not changed the order of magnitude. This is
  the honest calibration of how far the field is from "cancellation in carry
  parities along a multiplicative orbit": even the NONVANISHING count of such
  carries is only log-log-bounded.
- **Fermat quotients** (the other "digit datum along multiplicative structure
  mod p²"): distribution results (Ostafe–Shparlinski, Bourgain–Konyagin–
  Shparlinski et al.) concern vanishing/least-nonvanishing (`ℓ_p ≪ (log p)^{463/252}`,
  Bourgain et al.) — again nonvanishing-strength only, no ±1 cancellation
  theorems.

**Verdict: NOTHING FOUND — no cancellation theorem for ±1 sequences defined by
carries along multiplicative orbits mod p exists at any density. The solved
neighbors (Katz vertical Sato–Tate; Mauduit–Rivat) each use a mechanism
(big-monodromy sheaves; additive digit analysis) with no known analogue for
orbit-products, and the genuinely analogous problems (horizontal Kloosterman
signs; digits of `2^n`) are open or log-log-weak.**

---

## Closing: ranked leads

1. **Import the BKS/Cilleruelo–Garaev clinging bounds (thread 3) into the wall's
   ledger NOW.** These are per-prime, unconditional, in-regime, and bound the
   program's own named quantity: BKS Theorem 1 kills deep clinging outright
   (windows `≤ p^{1/32}`: at most `O(log²p)` orbit points per coset near 0, vs
   `m=128` needed), and CG Theorem 1(i) gives the second moment `Σ_c(count)² ≲ H`
   down to the near-cap window `H ≈ 3^{−m}p` (with `n=5` at the critical rung).
   Concrete next step: recompute the `2^{51}`-alignment failure mode against
   these two constraints and determine exactly which intermediate window scales
   (the Birkhoff-sum regime, factors moderately large rather than all-clinging)
   remain uncontrolled — that residual regime is now the whole wall.
2. **Run the resonance method as a falsification probe (thread 2).** The `σ_c`
   family meets the resonance method's formal input requirements (exact first
   moment, priced second moment, explicit frequency structure), so EITHER the
   optimization forces provably many large conjugates (bounding the wall's truth
   from the counterexample side) OR the norm-constraint/coboundary correlations
   demonstrably break the quadratic-form ratio — both outcomes are informative,
   and at `u=16` the whole computation is numerically trivial. This is the only
   thread whose outcome could move the program's beliefs about TRUTH rather than
   provability.
3. **Adopt the `L(1,χ)` moment-uniformity ceiling as the moment-ladder design
   constraint (thread 1).** GS's tail formula holds exactly as far as family
   moments are computable (`τ ≤ log₂ x`) and no further — the same structural
   ceiling as the program's quinary/moment ladder (Thm 86: each rung needs the
   next). The GS/Lamzouri machinery for pushing complex moments to their
   uniformity limit (Perron + short-Euler-product comparison) is the mature
   template if the program attempts to prove sub-Gumbel tails for `σ_c` out to
   the `2^{51}`-alignment scale; conversely, the century-old unconditional
   `log q` vs `log₂ q` per-instance gap in that field is fair warning about what
   moments alone can never deliver.

**Surprise worth recording.** The `L(1,χ)` extreme-value literature's tail events
are clinging events in the literal sense (`χ(p) = +1` for all small `p`
simultaneously), and its truncated-Euler-product model has exactly our
architecture: `≈ π(log q)` independent bounded factors vs our `m` orbit factors.
The correspondence `{χ(p)}_{p ≤ log q} ↔ {cω^j/p mod 1}_{j<m}` maps their solved
family-tail theory onto our coset ensemble term by term — but their per-instance
theory is in the same unsolved state as ours, for the same reason (no tool
converts family moments into per-instance bounds past the moment-uniformity
ceiling). The program's wall is, in this precise sense, the orbit-product twin of
a recognized open problem in classical analytic number theory — useful both as a
credibility calibration and as a warning about which routes are known dead ends.
