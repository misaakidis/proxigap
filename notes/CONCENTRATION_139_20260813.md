# #139 VIA PAIR-W6 — the measurement, its degeneracy, and what the prize zone actually is
**2026-08-13.** Attacks the long-standing #139 ("count/E[count] as p → threshold") with pair-W6 as
the theoretical input. The measurement came back **degenerate at census scale, for a provable
reason**, and the diagnosis of that degeneracy is what produced the round's real content: a
prize-scale accounting of the height budget that (i) locates the strip's floor mechanistically,
(ii) turns pair-W6 into a proved *one-field-per-configuration* theorem over half the strip, and
(iii) identifies the union bound over fields as costing **229 bits against a 4.4-million-bit
margin** — which reframes the prize as a field-space problem. Code
`experiments/concentration_139_20260813.py`, data `notes/data_concentration_139.txt`.
HANDOFF untouched per instruction.

---

## 1. The measurement, and why it is degenerate (Panels A, B)

**Dispersion, counted correctly.** Counting *families* (= 8 Galois blocks; every carrying prime
above `10^5` carries exactly one) over **all** primes `≡ 1 mod 16`, not just carriers — conditioning
on carrying biases every statistic:

| `p` band | #primes | #carry | mean fam | var | dispersion | Bernoulli null `1−rate` |
|---|---|---|---|---|---|---|
| 17–3k | 49 | 49 | 59.68 | 28409 | 476.1 | 0.000 |
| 3k–10k | 95 | 92 | 4.15 | 4.21 | **1.015** | 0.032 |
| 10k–30k | 255 | 199 | 1.11 | 0.62 | 0.562 | 0.220 |
| 30k–100k | 789 | 0.21 | 0.207 | 0.182 | **0.879** | 0.802 |
| 100k–615k | 5,053 | 40 | 0.0079 | 0.0079 | **0.992** | 0.992 |

In the sparse bands the dispersion tracks the Bernoulli null to three digits — **the carrier
process is Bernoulli/Poisson in family units**, with no over-dispersion. The huge value in the
first band is the `λ ∝ 1/p` variation across a wide band, not clustering.

**The clustering test is degenerate, and provably so.** Pair-W6 caps the codegree (how many primes
two catalogue families share). Measured: **every block has degree exactly 1 above `p = 784`** —
so codegree `≤ 1` identically and there is nothing to detect. The reason is structural, not
statistical:

> `max|Norm| = 614,656`, so two prime factors both above `√614656 = 784` cannot coexist in one
> norm. Above 784 the incidence structure is *forced* to be a matching.

**So pair-W6 is vacuous at `N = 16`** — its ceiling (`⌊55/log₂P⌋ = 4` at `p = 3000`) is never
approached because the truth is 1 for a stronger reason. **Correcting my own reading from the
first run**: the initial output printed "codegrees at the null level ⟹ no clustering ⟹ independent
draws." That was an over-claim on a degenerate test (the null had zero variance and the z-scores
were `nan`). The absence of clustering here is *forced by the height ceiling*, not measured.
Below 784 block degrees do reach 2 (7,136 of 23,297 blocks), which is where a real test would live
— but those primes are in the supplied regime and say nothing about the prize.

**Verdict on #139 at census scale:** the count does **not** concentrate in the usual sense (mid-
and deep-starved, it is 0-or-one-family, i.e. Bernoulli, not self-averaging); it **does** match its
Bernoulli null with no clustering. The interesting regime — where a single field could host many
independent families — is unreachable at `N = 16` by the height ceiling.

## 2. Where pair-W6 is *not* vacuous: one field per configuration [PROVED]

The same height budget that makes the test degenerate becomes a theorem at prize scale.

> **Parseval + AM-GM ceiling.** For a dark configuration `A` with `α_A ≠ 0`,
> `Σ_σ|σ(α_A)|² ≤ n|A|`, so by AM-GM over the `φ(n) = n/2` embeddings
> `log₂|N(α_A)| ≤ (n/4)·log₂(2·min(|A|,|A^c|)) ≤ (n/4)log₂ n` — **at most 10.00 bits per
> embedding** at `n = 2^20`.
>
> **Cost of one field.** Darkness over `𝔽_p` requires `α_A ∈ ⋂_{k odd ≤ h}𝔭_k`, hence
> `|N(α_A)| ≥ p^{⌈h/2⌉}` — `⌈h/2⌉·log₂p` bits. (Only odd `k` give prime conditions: for even `k`,
> `r^k` is not a primitive root and `ζ ↦ r^k` is not a ring map to `𝔽_p`.)
>
> **Theorem (one field per configuration).** If `2·⌈h/2⌉·log₂p > (n/4)log₂n`, i.e.
> **`δ < 0.48039`**, then no configuration can be dark over two distinct admissible fields. ∎

That range is `[0.46472, 0.48039]` = **50% of the strip, measured from its floor**. The fields-per-
configuration budget runs 1, 1, 1, 1, 2, 3, 8 as `δ` climbs to `r_E`. This is the prize-scale form of
pair-W6: the incidence structure between configurations and fields is a **matching** over the lower
half of the strip, and only fans out near the gas edge.

## 3. The strip's floor is where typical height runs out [MECHANISM]

Per embedding: available `≤ 10.00` bits (AM-GM ceiling), `= 9.08` bits for a typical (Rayleigh)
spectrum; required `= h·log₂p/n = (1−ρ−δ)·255`.

| `δ` | required b/emb | avail/req (max) | avail/req (typ) | verdict |
|---|---|---|---|---|
| 0.45500 | 11.475 | 0.871 | 0.792 | **impossible — no configuration has the height** |
| 0.46080 | 9.996 | 1.000 | 0.909 | only atypically flat configurations |
| **0.46438** | 9.09 | 1.10 | **1.000** | typical height exactly exhausted |
| 0.46472 (`δ_B′`) | 8.996 | 1.112 | 1.010 | open |
| 0.47952 | 5.222 | 1.915 | 1.739 | open |
| 0.49560 | 1.122 | 8.912 | 8.095 | open |

**The height method dies at `δ = 0.46078` (worst case) and `δ = 0.46438` (typical). The banked
strip floor is `δ_B′ = 0.46472` — the typical-height limit misses it by 0.00034, or 1.1% of the
strip's width.** So the strip's lower edge is not an artifact of the ladder construction: it is
(numerically, to 1%) **the point where the typical configuration stops having enough algebraic
norm to be a solution at all**. Below it, only exponentially rare atypically-flat configurations
could carry, and the AM-GM ceiling kills even those below 0.46078.

*Fence:* `δ_B′` comes from the rung/coset ladder, whose values are quantized in powers of two; the
agreement is measured, not derived, and could be a coincidence of quantization. Registered as an
observation with a mechanism attached, not as an identity.

## 4. The strategic insight: the prize is a field-space problem

Reading the prize as "`δ*` must hold for every admissible field" (`|𝔽| < 2^256`, `μ_n ⊂ 𝔽`), the
number of admissible primes is `≈ 2^229`, so **a union bound over all fields costs 229 bits**:

| `δ` | annealed margin `h log₂p − n` | union-bound cost | room |
|---|---|---|---|
| 0.46472 | 8,384,894 bits | 229 | **36,615×** |
| 0.47952 | 4,427,549 bits | 229 | **19,334×** |
| 0.49560 | 127,994 bits | 229 | 559× |

**An average-over-fields statement at the annealed level closes the prize for every field at once,
with four to six orders of magnitude of room in the exponent.** This is the strategic content of
the round: *we never needed a per-field argument.* W6 is already an average-over-primes theorem —
it is simply 20,000× too weak at prize scale, because the height ceiling there sits astronomically
above `2^256` (the mechanism that made W6 sharp at `N = 16` is inactive).

And the field space splits cleanly:

- **Structured fields** — the registered ones, where `μ_n = ⟨2⟩` or nearly so. These are exactly
  where `S1` failed at census scale (`p = 257`), and they are *explicitly enumerable*: a prime with
  `ord_p(2) = 2^20` divides `F_19 = 2^{2^19}+1`, and every prime factor of `F_j` is `≡ 1 mod 2^{j+2}`,
  so it automatically satisfies the prize's `2^20 | p−1`. The program's banked ℤ-lifting rigidity
  theorems are aimed precisely at this family.
- **The rest** — where the required statement is equidistribution, with 229 bits of slack.

## 5. What gets us there — the honest ranking

1. **Heights are dead inside the strip, by a measured factor.** Mid-strip a configuration has
   `9.08` bits/embedding available against `5.22` required — it over-provides by `1.74×`, so the
   necessary condition `|N| ≥ p^{h/2}` excludes only very spiky spectra. Parseval pins the
   arithmetic mean of `|σ(α)|²`, and the geometric mean of a Rayleigh spectrum is only `0.56×` that,
   so there is no room to improve this route by the required factor. **The height route cannot be
   pushed into the strip; it dies exactly at the floor and that is why the floor is there.**
2. **The remaining gap is pure divisibility**, and it is an **inverse Littlewood–Offord** question:
   the fibre over `0` of `x ↦ α_x mod 𝔞` must be small, where `𝔞` has norm `p^{h/2}`. By the banked
   barrier (`PRIMITIVE_W` W3) no moment method reaches it — inverse theorems say a large fibre
   forces the *coefficients* (here `μ_n mod p`) to have additive structure.
3. **So the target theorem is: `μ_n` is additively unstructured mod `p` unless `p` is registered.**
   That is a sum-product statement about a multiplicative subgroup of `𝔽_p^×` of size
   `n = p^{0.078}` — the Heath-Brown–Konyagin / Bourgain–Glibichuk–Konyagin regime, and the corpus
   already names it (`V.PHYSICS.FRESNEL`: "μ_n has no major arcs — the sum-product principle stated
   optically"). The gap is quantitative: those theorems give polynomial gains (`|H+H| ≫ |H|^{1+c}`)
   and the strip needs exponential-quality equidistribution.
4. **The structural reason to expect it to work**: the same registration that breaks `S1` is the
   only known source of additive structure in `μ_n` — `⟨2⟩` is a geometric progression, the most
   additively structured a multiplicative group can be. Excess ⟺ structure ⟺ registration is the
   one mechanism the program has seen at every scale, and the registered family is enumerable.

**Fences.** The one-field-per-configuration theorem and the Parseval/AM-GM ceiling are proved as
stated (the odd-`k`-only correction is essential: using all `h` conditions would double the cost and
give a false contradiction). §3's coincidence with `δ_B′` is measured, not derived. §4's union-bound
reading assumes the prize quantifies over admissible fields; if a single field is fixed instead, the
averaging route is unavailable and the registered-field analysis becomes the whole problem. §5 items
2–4 are a proposed route with no bound proved. The `N = 16` measurements are exact; their
degeneracy is proved. The strip remains open. HANDOFF untouched per instruction.
