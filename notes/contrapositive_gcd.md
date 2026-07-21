# The contrapositive/gcd mechanism: the gcds ARE small, and the mechanism still does not bound K

*2026-07-21. Idea under test: instead of counting how often `p` divides, use that `p` dividing many
things forces `p ∣ gcd(g_1,…,g_k)`; if `k` independent tuples provably had gcd `< p ≍ n²`, then `k`
is bounded. Deliverable ordered as instructed: **decisive measurement first**. Scripts:
`experiments/orbit_gcd.py` (exact cyclotomic norms via negacyclic determinants, Bareiss). Adversarial
standard; the direction-of-inequality and no-sum-over-`p` checks are done explicitly in §4.*

**Invariant chosen.** For an accident tuple `z=(a,b)∈μ_n^6` (exponent vector, char-0 object), set
`F_1(z)=Σa_i−Σb_j`, `F_2(z)=Σa_i²−Σb_j²  ∈ ℤ[ζ_n]` and
```
    g(z) := gcd( N(F_1(z)), N(F_2(z)) ) ∈ ℤ,     N = absolute norm ℚ(ζ_n)/ℚ.
```
`g(z)` is **fixed, independent of `p`**, and `𝔭∣F_i ⟹ p=N(𝔭)∣N(F_i)`, so **`p ∣ g(z)`** for every
accident. (Justification for this choice over the ideal-gcd norm `N((F_1,F_2))`: the latter is sharper
but needs ideal arithmetic in `ℤ[ζ_n]`; the norm-gcd is exactly computable as a determinant and is an
*upper* relaxation, so a smallness measurement on it is conservative — if the norm-gcd is small the
ideal-gcd norm is smaller. The `φ(n)` loss noted in `avg_over_p_gcd_attempt.md` is a *counting* loss
and does not affect the gcd-size question asked here.)

---

## 0. THE DECISIVE MEASUREMENT (reported first)

Exact, over the accident orbits at each prime (`orbit_gcd.py`):

| p | n | K (essentially-distinct orbits) | type A | type B | `gcd(g_i)/p` | **odd(gcd)/p** |
|---|---|---|---|---|---|---|
| 257 | 16 | 1 | 1 | 0 | 256 = 2⁸ | **1** |
| 1249 | 32 | 2 | 2 | 0 | 1024 = 2¹⁰ | **1** |
| 1217 | 32 | 4 | 2 | 2 | 4 = 2² | **1** |
| 4481 | 64 | 2 | 0 | 2 | 4 = 2² | **1** |
| 4673 | 64 | 2 | 0 | 2 | 8·7873 | **7873** |
| 4289 | 64 | 0 | — | — | — | — |

> **The gcds are SMALL. `gcd(g_1,…,g_k) = p · 2^j` with the 2-power coming from the ramified prime
> above 2 (structural, benign — `2` is totally ramified in `ℚ(ζ_{2^v})`, so every norm of a sum of
> `2`-power roots of unity carries it). After stripping the 2-part, the shared factor is exactly `p`
> in 4 of 5 cases**, with one prime (`p=4673`, `K=2`) carrying one additional large factor `7873`.
> That single exception is *consistent with independence*: the heuristic probability that two tuples
> share any prime `≥n²` is `≈0.10` at `n=64` (§2), so one occurrence in five `K=2` samples is
> unremarkable.

So the mechanism's premise — *the orbits do not share structure beyond `p`* — **measures favourably**.
This is the Job-2 branch. §§2–4 attempt the argument and explain why it nevertheless does not close.

**Correction to the orbit count.** `variance_of_excess.md` records `Exc(p)=n·K(p)` with `𝔼[K]∼n`; that
`K` counts orbits of *ordered 6-tuples*. Factoring out the `6·6=36` relabelings inside the two triples
gives the **essentially-distinct** orbit count `K_ess = Exc/(36n)`, which is what a gcd argument can
use (relabelings give the *same* `g`). Measured `K_ess = 0,1,2,2,2,4` — i.e. `K_ess ≈ n/36`, a handful,
not `∼n`. Every count below is `K_ess`.

---

## 1. Job 1 — the invariant, and why the measurement is the right one

`g(z)` is computed exactly: for `n=2^v`, `Φ_n(x)=x^h+1` with `h=n/2`, and `N(f(ζ_n))` is the
determinant of multiplication-by-`f` on `ℤ[x]/(x^h+1)` — an `h×h` negacyclic integer matrix, evaluated
by fraction-free (Bareiss) elimination. No floating point, no factoring of huge integers required for
the gcd itself. Sizes: `|N(F_i)| ≤ 6^{n/2}`, e.g. `≈10^{25}` at `n=64`.

Two structural facts the measurement exposes:
- **`p` always divides every `g_i`** (asserted in-script; the assertion passes) — so
  `gcd ≥ p` *always*, and the informative quantity is `gcd/p`, never `gcd` itself. Any framing that
  hopes to "show `gcd < p`" for accident tuples is vacuous by construction; see §4.
- **Type A accidents** are those with `F_2(z)=0` *identically* in `ℤ[ζ_n]` (a char-0 quadratic
  identity — the doubling map collides the exponent multisets). For these `N(F_2)=0`, the ideal gcd is
  `(F_1)`, and the accident requires **one** divisibility (`p∣N(F_1)`), not two. Measured split:
  `1/0, 2/0, 2/2, 0/2, 0/2` (A/B) — Type A dominates at `n=16,32` and is absent at `n=64`.

---

## 2. Job 2 — the argument attempted, and how many orbits it would need

Under an independence model: `log g_i ≈ (n/2)log 6 ≈ 0.9n`, so `g_i` has at most
`0.9n/log(n²) = 0.9n/(2\log n)` prime factors `≥ n²`; the number of primes near `n²` is
`≈ n²/(2\log n)`. Hence
```
    P(two tuples share a prime ≥ n²) ≈ (0.9n/(2\log n))² / (n²/(2\log n)) = 0.81/(2\log n),
```
`≈ 0.15, 0.12, 0.10, 0.08, 0.07` for `n=16,32,64,128,256`, and for `k` tuples
`P ≈ (0.9n/(2\log n))^k / (n²/(2\log n))^{k-1}`, which is `≈10^{-3}` at `k=3, n=64` and falls fast.

> **So independence predicts `K_ess = O(1)` — indeed `K_ess ≤ 2` typically, `k=3` already at the
> `10^{-3}` level.** Measured `K_ess = 0,1,2,2,2,4`. **The measurement is consistent with the
> independence model** at these sizes (the one `K_ess=4` case, `p=1217`, is the outlier the model puts
> at `≈10^{-4}` — but see §4: we conditioned on `p` being an accident prime, so this is a selection
> effect, not evidence).

**Resulting bound, if the argument were available.** Proving "any `k` essentially-distinct orbits have
`odd(gcd(g_1,…,g_k)) < n²`" would give `K_ess < k`, hence
```
    Exc(n;p) = 36 n K_ess < 36 k n,
```
i.e. `Exc ≪ n` — far stronger than `conj:SA`'s `Exc ≤ Cn³`. The needed `k` is small: `k=3` or `4`
would suffice given the measured `K_ess`.

---

## 3. Job 3 — the shared structure, and the structured/generic split

The shared structure beyond `p` is of two kinds, both identified:

1. **The ramified 2-power** (`gcd/p = 2^j`, `j=2..10`). This is *not* accident structure: `2` is
   totally ramified in `ℚ(ζ_{2^v})` and divides every `N(F_i)`. It is harmless for the mechanism —
   strip it and work with `odd(gcd)`. (It does mean the naive form "show `gcd < p`" can never be run;
   the correct target is `odd(gcd)` has no prime `≥n²` other than `p`.)
2. **Type A accidents** (`F_2 ≡ 0` identically) — the genuine structured sub-family. These live on the
   char-0 locus `\{Σa_i²=Σb_j²\}∩\text{tors}`, which is *positive-dimensional* (unlike the joint locus,
   which `CharZeroVacuity` shows is empty for `2`-power `n`). They satisfy only **one** congruence
   `p∣N(F_1)`, so they are `≈p`-times more frequent than generic accidents — exactly the clustering
   that produces the overdispersion recorded in `variance_of_excess.md`.

> **The structured/generic split recurs here, in the same shape the paper uses.** Type A is the
> structured part (one condition, char-0 positive-dimensional locus, separately countable in char 0);
> Type B is the generic part (two independent congruences). The mechanism should be applied only to
> Type B, with Type A bounded by a char-0 count divided by `p`. The measurement shows Type A **vanishes
> at `n=64`** and Type B survives — so at prize scale the generic part is the whole story, which is
> favourable for the split.

---

## 4. Job 4 — direction of the inequality, and the honest verdict

**(a) No step sums over `p`. ✓** Everything above is at a single fixed prime: the invariants `g_i` are
char-0 objects, the gcd is taken over orbits *at one `p`*, and the conclusion `K_ess<k` is per-prime.
**The mechanism genuinely escapes the Fubini circularity** that killed the mean route
(`avg_over_p_gcd_attempt.md`) and the variance route (`variance_of_excess.md`, "`Σ_{P≠P'}m(P,P')` is a
Fubini identity"). That much is a real gain and worth recording.

**(b) `p ∣ gcd` is necessary, so the gcd is never small for accidents — by construction.** This is the
fatal direction problem, and it is not repaired by the favourable measurement:

> To bound `K_ess` one needs an **a priori** theorem: *for any `k` essentially-distinct orbits in the
> family, `odd(gcd(g_1,…,g_k))` has no prime factor `≥n²`.* But the `k` accident orbits at `p` are `k`
> essentially-distinct orbits whose `odd(gcd)` **is** divisible by `p ≥ n²`. So the theorem is **false
> as stated for every `k ≤ K_ess(p)`**, and it is **true exactly for `k > max_p K_ess(p)`**. Proving it
> for a given `k` is therefore *logically equivalent* to proving `K_ess < k`. **It is a
> reformulation, not a bound.**

**(c) The independence hypothesis cannot be tested without reintroducing the sum over `p`.** The
observed agreement with the independence model in §2 is measured *conditional on `p` being an accident
prime* — a selection on the very event in question. To test independence honestly one would compare
`#\{p : K_ess(p)≥k\}` against the model across the prime ensemble — and that comparison is exactly the
Fubini move. So §2's consistency is **not evidence** for the mechanism.

**(d) What the mechanism would need.** An a priori bound on `odd(gcd)` for `k` cyclotomic-norm pairs in
"general position," with an explicitly checkable notion of general position that does **not** reference
`p`. That is precisely a GCD theorem for values of two forms at torsion points — the Corvaja–Zannier /
Levin-type statement whose mod-`p` analogue is **[NOT FOUND]** (`lit_sweep23_Laurent_GCD.md` item 3;
Silverman's char-`p` obstruction). **Same wall, reached from a new direction.**

---

## 5. Verdict and ledger

**The decisive measurement is favourable and the mechanism still does not close.** The gcds *are*
small — `odd(gcd(g_i)) = p` exactly in 4 of 5 primes, the rest being the ramified `2`-power — so there
is no hidden shared structure inflating the gcd, and the structured (Type A) sub-family is identified
and vanishes by `n=64`. What fails is not the arithmetic but the logic: `p ∣ gcd` is *necessary*, so
the gcd is large for accidents by definition, and the a priori gcd bound that would convert this into a
bound on `K_ess` is equivalent to the bound itself.

| item | tag |
|---|---|
| `g(z)=gcd(N(F_1),N(F_2))` fixed, `p∣g(z)` for every accident | **[THM, elementary]** |
| exact norms via negacyclic determinant (Bareiss); `p∣g_i` asserted and passing | **[verified]** |
| **`gcd(g_i)=p·2^j`; `odd(gcd)/p = 1` in 4/5 primes (one extra factor 7873 at `p=4673`)** | **[MEASURED, exact]** |
| `K_ess = Exc/(36n)` = 0–4 (not `∼n`; the note's `K` counts relabelings) | **[MEASURED]** — correction to `variance_of_excess.md` |
| independence model predicts `K_ess=O(1)`; measurement consistent — **but selection-conditioned** | **[MEASURED, not evidence]** |
| Type A (`F_2≡0`, one condition, char-0 positive-dimensional) vs Type B; A vanishes at `n=64` | **[MEASURED]** |
| mechanism avoids any sum over `p` | **[verified ✓]** — genuine gain over the mean/variance routes |
| mechanism yields a bound on `K_ess` | **[REFUTED]** — the a priori gcd theorem is equivalent to the target |
| a priori `odd(gcd)` bound for `k` orbits in `p`-free general position | **[OPEN / NOT FOUND]** — mod-`p` CZ/Levin GCD |

**Honest scope.** Sample sizes are small (`K_ess ≤ 4`; five accident primes at `n ≤ 64`) because
essentially-distinct orbits are genuinely few at accessible sizes; the gcd measurement is exact but
thin, and the one `odd(gcd)/p = 7873` case shows the "only `p` is shared" pattern is not universal.
Nothing here bounds `Exc`. The positive contributions are: the invariant and its exact evaluation, the
decisive smallness measurement, the `K_ess` correction, the Type A/B split with its char-0
interpretation, and the confirmation that this route — unlike the previous three — is at least
Fubini-free, with its own distinct (and equivalent-to-target) obstruction.

*Artifacts:* `experiments/orbit_gcd.py`. Companions: `variance_of_excess.md` (free-orbit lemma,
overdispersion), `avg_over_p_gcd_attempt.md` (mean route circularity),
`accident_valuation_profiles.md` / `baker_fixed_embedding.md` (Type A/B anatomy, multiplicity-one),
`lit_sweep23_Laurent_GCD.md` (the [NOT FOUND] mod-`p` GCD).
