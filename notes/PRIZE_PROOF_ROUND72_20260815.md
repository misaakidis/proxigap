# THE PRIZE — ROUND 72: PROFILE ENTROPY — information theory rebuilt on the smooth domain's filtration
**2026-08-15.** R71 proved the obstruction is about **scalar** entropy: `H` says nothing about `H_∞`,
so no Shannon inequality reaches the safety half. This round builds the object that is not a scalar,
proves two exact facts about it, and reports honestly that its central conjecture is **untested** —
together with the closed-form reason why.

> **THE CONSTRUCTION.** The smooth domain is not a set; it is a **filtered group**
> `μ_1 < μ_2 < μ_4 < ⋯ < μ_n`, a canonical chain of length `m = log₂n` that a general domain does not
> have. So define entropy **on the chain**: for `S ⊆ ℤ/2^m` and `X` uniform on `S`,
>
> > `H_j(S) := H(X mod 2^j)`,  and the **profile** `h(S) := (h_1,…,h_m)`, `h_j := H_j − H_{j−1} ∈ [0,1]`.
>
> **Shannon entropy is the `ℓ¹` norm of the profile**: `Σ_j h_j = log₂|S|`. R71's lemma is about that
> scalar. **The profile is a vector — that is the opening.**
>
> **TWO EXACT FACTS (verified).**
> **(1) The two shapes.** A coset `μ_d` has profile `(0,…,0,1,…,1)` — `log₂d` ones at the **top** of
> the chain. A random set of the same size has `(1,…,1,0,…,0)` — the same ones at the **bottom**.
> **Same `ℓ¹` norm, mirror-image profiles.** Scalar entropy is blind to the distinction; the profile
> sees it with no arithmetic.
> **(2) The fold acts by shift.** Folding deletes the bottom level, so it shifts the profile. Measured:
> `μ_16` runs `__####` → `__###` → `__##` — shape preserved. A random 16-set runs `++++..` → `__#__`
> (down to 2 elements) → **empty**. That is R61's `α → α` versus `α → α²`, read off the profile.
>
> **AND THE CONJECTURE IS UNTESTED.** *"A large syndrome fibre consists of top-loaded sets"* could not
> be tested: **at every enumerable cell the largest fibre lies within Poisson fluctuation — there is
> no atom to test.** What is confirmed is weaker and already known.

---

## 1. Why a profile and not a number

R71's lemma is exact and its scope is exact: it forbids arguments using *only Shannon functionals of
the distribution*, because those are averages of `−log p` and averages do not see atoms. The escape
must therefore use something that is **not** a functional of the distribution alone.

The smooth domain supplies exactly one such thing for free: **a canonical filtration**. A random
evaluation domain has no subgroup chain and no profile; `μ_{2^m}` has a unique maximal one, of length
`m` (R62 §5). So *the profile is the information-theoretic object that exists only because the domain
is smooth* — which is the right shape for a tool aimed at this problem, since smoothness is what
makes it hard (R70).

## 2. The two shapes, exactly

For `S ⊆ ℤ/2^m` the level-`j` marginal is the distribution of the bottom `j` bits.

- **Coset `μ_d`** = exponents whose bottom `m − log₂d` bits vanish. So `H_j = 0` for
  `j ≤ m − log₂d` and `H_j = j − (m − log₂d)` above: profile `(0,…,0,1,…,1)`.
- **Random `S`, `|S| = d`** spreads over `min(2^j, d)` residues: `H_j ≈ min(j, log₂d)`, profile
  `(1,…,1,0,…,0)`.

Measured at `n = 64` (`#` = 1 bit, `_` = 0, low level on the left):

| set | `\|S\|` | `ℓ¹` norm | profile |
|---|---|---|---|
| coset `μ_4` | 4 | 2.0000 | `____##` |
| coset `μ_16` | 16 | 4.0000 | `__####` |
| random, 4 | 4 | 2.0000 | `##____` |
| random, 16 | 16 | 4.0000 | `++++..` |

**Identical `ℓ¹` norms; opposite orientation.** This is the crystal/gas distinction as a *shape*, and
it is invisible to every scalar entropy.

## 3. The conjecture, and the honest result

**Conjectured.** An atom of the syndrome distribution — a fibre far above the mean, which is exactly
what the prize's `H_∞` must exclude — consists of top-loaded sets. If true, atoms are fold-invariant,
hence classified in characteristic zero by R-C, and the min-entropy question becomes arithmetic
rather than probabilistic.

**Tested at eight enumerable cells, and the result is: no atom exists to test.**

| `p` | `n` | `\|S\|` | #fibres | mean | max | Poisson max | atom? | largest at syndrome | CoM(max) | CoM(all) |
|---|---|---|---|---|---|---|---|---|---|---|
| 97 | 16 | 4 | 1609 | 1.13 | 4 | 7.7 | **no** | `(0,0)` | **0.8750** | 0.4918 |
| 193 | 16 | 4 | 1801 | 1.01 | 4 | 7.4 | **no** | `(0,0)` | **0.8750** | 0.4918 |
| 257 | 16 | 4 | 1801 | 1.01 | 4 | 7.4 | **no** | `(0,0)` | **0.8750** | 0.4918 |
| 193 | 32 | 4 | 23489 | 1.53 | 8 | 10.4 | **no** | `(0,0)` | **0.9000** | 0.4197 |
| 193 | 16 | 8 | 10817 | 1.19 | 6 | 9.0 | **no** | `(0,0)` | **0.6944** | 0.5572 |
| 97 | 16 | 8 | 6225 | 2.07 | 8 | 11.0 | **no** | `(25,0)` | 0.5456 | 0.5572 |
| 97 | 32 | 4 | 9345 | 3.85 | 10 | 15.3 | **no** | `(38,49)` | 0.4401 | 0.4197 |
| 97 | 32 | 5 | 9408 | 21.40 | 33 | 44.2 | **no** | `(9,27)` | 0.4438 | 0.4380 |

Two readings, and I want both on the record:

1. **The conjecture is untested.** Every "largest fibre" here is ordinary fluctuation, not an atom.
   Reporting the top rows as confirmation would be reading a signal into noise.
2. **What *is* visible is real but weaker**: whenever the largest fibre sits at **syndrome zero**, its
   profile centre of mass is `0.69–0.90` against a background of `0.42–0.56`; whenever it sits at a
   nonzero syndrome, the centre of mass matches the background exactly. **Top-loadedness marks the
   crystal, not size** — which is R61 restated in the new language, not new content.

## 4. Why the test could not be run — in closed form

The crystal fibre at size `s` has `C(n/d₀, s/d₀)` members (the coset unions); the mean fibre has
`C(n,s)/p^w`. So the atom ratio is computable with no enumeration:

> `log₂(atom ratio) = log₂C(n/d₀, s/d₀) + w·log₂p − log₂C(n,s)`.

| `n` | `w` | `s = n/8` | `s = n/4` | `s = n/2` |
|---|---|---|---|---|
| 16 | 2 | — | **+5.2** | **+2.9** |
| 32 | 2 | **+3.9** | −2.5 | −7.0 |
| 64 | 2 | −5.1 | −18.0 | −27.0 |
| 4096 | 2 | −1625 | −2447 | −3027 |
| **2^20** | **4096** | **+690 855** | **+193 904** | **−3 962** |

> **At the prize's own operating point the crystal is an atom of ratio `2^{975378}` at `s = d₀`,
> stays an atom for every `s < n/2`, and crosses to sub-average exactly at `s = n/2`.** At the small
> `n` where enumeration is possible, the atom regime has shrunk to a couple of sizes at `n = 16, 32`
> and vanished by `n = 64`.

**So the test is not reachable by enumeration, and that is not a defect of the experiment — it is the
reason the question is hard.** The atom exists only where the object is too large to enumerate, which
is exactly the regime the prize is stated in.

The corollary is worth stating on its own: **the crystal is sub-average at `s = n/2`** — the
self-dual point — matching the corpus's own remark that the crystal is empty near `520192`. So at
half-weight the crystal is not the thing to exclude; **whatever atom exists at `s ≈ n/2`, if any, is
not the crystal.** That is where the safety half lives, and it is where profile entropy would have to
be evaluated.

## 5. What this round is

A **framework proposal with two exact facts and one untested conjecture.**

- **New and exact**: the profile as a vector invariant of the smooth domain; `ℓ¹` = Shannon; the two
  mirror shapes; the fold as a shift on profiles. All verified.
- **New and useful**: the closed-form atom-ratio, which locates the crystal's atom regime exactly and
  shows the `s = n/2` crossover.
- **Not established**: that atoms are top-loaded. Untested, and untestable by enumeration.
- **The reason to keep it anyway**: it is the only object proposed in this arc that is *by
  construction* outside the scope of R71's lemma, because it is not a functional of the distribution
  alone — it uses the filtration, which exists only because the domain is smooth.

## 6. Fences

§2's two shapes are exact for exact cosets and asymptotic for random sets (the random profile is
`min(j, log₂d)` up to fluctuation; the measured `++++..` shows the boundary level fractional). §3's
Poisson-max comparison uses the crude estimate `λ + √(2λ ln F) + (ln F)/3`; a sharper criterion could
reclassify borderline rows, but not the four rows where max is under half the estimate. **The
conjecture is recorded as untested, and the `0.875`/`0.900` rows must not be quoted as confirming
it** — they confirm only that the zero-syndrome fibre is top-loaded, which R61 already established.
§4's atom-ratio identity assumes the crystal fibre at size `s` is exactly the coset unions of `μ_{d₀}`
of that size, which is R-C's characteristic-zero classification — mod `p` there may be more (R50/R51),
so the ratio is a **lower** bound on the true zero-fibre size. §5's claim that profile entropy escapes
R71 is a scope observation, not a theorem that it can prove anything. **The prize is not proved.**
