# The proof path for Conj:SA — one map, all lenses

*2026-07-26. Step-back synthesis of the `c1_pi_newton_identity.md` thread against the standing
corpus. No new results here; this is the map. Every claim carries its tag and its home.
Companions: `c1_pi_newton_identity.md` (the working note), `c1_fold_sieve.md`,
`c1_chebotarev_exc.md`, `c1_automatic_norms.md`, `general_crystal_theorems_G1-G4.md`.*

---

## 0. The target, correctly stated

**Conj:SA.** `Exc(p) ≤ C·n³` for `p ≡ 1 (mod n)`, `p ∈ [n², 4n²]`.

Full-window censuses (`c1_exc_full_window.py`), *complete* windows, not sampled:

| `n` | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| primes | 15 | 23 | 49 | 68 | 133 |
| **max `Exc/n³`** | 0.141 | 0.141 | **0.281** | 0.0396 | 0.0282 |
| at `p` | 337 | 1217 | 7937 | 33409 | **65537** |

> **`Exc = Θ(n³)`, not `o(n³)`.** `K ≍ n²/4` is *one full Aut-orbit*
> (`c1_chebotarev_exc.md:169`). The conjecture is about a **constant**, and every `≪` target in
> the campaign — `W(n) ≪ n`, `P(q|Nβ) ≪ 1/q`, `K ≪ n²` — was the wrong *shape* of claim.

`[CORRECTION 2026-07-26 — the "Fermat maximiser" pattern was largely an artifact.]` I twice
claimed the extremes sit on structurally special primes (`257 = F₃`, `65537 = F₄`, `7937`).
Two of the three do not survive checking:

- **`Exc ~ baseline/p²`**, so the raw max over a window is **biased toward the smallest prime in
  it**. At `n=256` the maximiser `65537 = 2¹⁶+1 = n²+1` is *exactly* the smallest window prime
  (window starts at `65536`) — its Fermat-ness is confounded with the bias.
- At `n=16` the maximiser is **`337`, not `257`**; `257` (the Fermat one) has `Exc = 144`, a
  quarter of `337`'s `576`.

Normalising by the Poisson baseline `C(M,2)/p²`, `M = C(n+2,3)`, the raw and clustering
maximisers **disagree at half the sizes**:

| `n` | raw max | clustering | clustering max | clustering |
|---|---|---|---|---|
| 16 | 337 | 5.46 | 337 (same) | 5.46 |
| 32 | 1217 | 5.30 | **4001** | **28.62** |
| 64 | **7937** | **30.81** | **7937 (same)** | **30.81** |
| 128 | 33409 | 5.02 | **63361** | 13.05 |

> **`7937` survives as genuinely exceptional** — maximal by *both* measures, and its clustering
> `30.8` is the highest observed anywhere. The Fermat pattern does not survive. Use the
> **clustering ratio**, not raw `Exc`, when asking which primes are anomalous.

---

## 1. The reduction chain

```text
Exc(p) = n · K_orb(p)                                    [THM banked, c1_chebotarev_exc.md:45]
K(p)   ≤ (#v₂ values at p) × (max Aut-orbit ≤ n²/4)      [THM, ideal factorization]
⟹ Conj:SA  ⟸  #v₂ values at a hot prime = O(1)
```

**`[REVISED per review + §4 correction]`** The obligation is **`T = O(1)` Aut-orbits per hot
prime**, and `#v₂ ≤ T` follows immediately. The pieces are *not* three co-equal pillars:

| | ingredient | role | status |
|---|---|---|---|
| **A** | **`T = O(1)`** orbits per hot prime | **the obligation** | **`[OPEN]`** |
| B | orbit size `≤ n²/4`, "one (rarely two) types" | packages `T` into `K` | **`[EMP]`** `c1_chebotarev_exc.md` §6 — *not* a theorem |
| C | `v₂ = k₀` and its exact law | **supporting**: gives `#v₂ ≤ O(log T)` independently of A | `[THM]` |

C is an *alternate* route to the same bound, not a third input: given A, `#v₂ ≤ T` needs no
`k₀` theory at all. And B is measurement — if several large orbits co-host one `v₂`, the
inequality needs fibre control regardless, which is A again.

**One open obligation (A), one empirical package (B).** Route-relative: this is the Exc-orbit
route; the `W_auto`/F7/`W_both` program is optional here, **not** refuted.

---

## 2. The factorization that made it tractable

A window-ready `α` has `N(α) = ±2^{v₂}·p`: a **pair of coordinates**, and the thread's central move
was separating them.

| coordinate | governed by | status |
|---|---|---|
| **`v₂`** (2-adic) | Theorem N′ — `𝔽₂` polynomial arithmetic | **CLOSED**, five equivalent lenses |
| **odd** (the prime) | shared primitive divisor / fibre count | **OPEN** = Lemma E |

Measured consequence (§2m): the odd coordinate **saturates at `O(1)` primes** (3 at `n=64`, two
independent seeds identical), while `v₂` spreads over `O(log n)` values. **The hard coordinate is
the finite one; the growing one is exactly computable.** That is the most favourable split
available.

---

## 3. Coordinate 1 — `v₂`. Closed, five ways.

All five are the same theorem seen from different sides:

| lens | statement | home |
|---|---|---|
| **`𝔽₂` root multiplicity** | `v₂ = v_{(x+1)}(f mod 2)` — multiplicity of `x=1` | §2s **the source form** |
| π-adic Newton polygon | `v₂ = min_k(k + φ(n)v₂(S_k))`, `S_k` binomial moments | §0 Theorem N |
| submask / Lucas | `v₂ = min{k : Σ_{e ⊇₂ k} f_e odd}` | §0 Cor N′ |
| bit-automaton | synthetic division by `x+1`; `≤2^{\|E\|}` states, `n`-independent | §2r |
| Reed–Müller / decreasing monomial | `v₂ ≥ a ⟺ f mod 2` in a downset code | §3 |

Why it collapses: over `𝔽₂`, `Σ_k C(e,k)x^k = (1+x)^e`, so the superset transform *is* `x ↦ 1+x`;
and `n = 2^v` makes `x^n−1 = (x+1)^n`, so `𝒪/(2) = 𝔽₂[x]/(x+1)^n` with `𝔭₂ ↔ (x+1)`.

**Corollaries that came free:**

- **Lemma D = Frobenius.** `f(x²) = f(x)²` in char 2, so folding doubles `v₂` (§2s). One line.
- **`base(m) + R_m`** is a *consequence*, not a route (§2b) — recovered exactly on the corpus's own
  `Fold_33` locus, `n=16` exhaustive.
- **`★' = NC + L` needs no hypothesis.** Theorem N covers the `4+4` escapes and all four named
  counterexamples where unconditional `★'` is false (§1).
- **`R_2(n) = {2^j : 0 ≤ j ≤ v₂(n)−4}`** falls out (§1).
- The `k₀` law is **exact rationals** — `1/2, 1/4, 15/128, 17/256, 15/512, 15/1024, 0, …` — with a
  structural zero at `j=7` (§2r).

---

## 4. Coordinate 2 — the odd part. Open, and NOT where §4 originally said.

> ### `[CORRECTION 2026-07-26 — (E5′) is FALSE, and the reviewer's cautions are accepted]`
>
> **(E5′) refuted.** Attempting to prove the unit-twisted RdBS disproved its premise. At `n=16`,
> of **5632** window-monoprime members of `S`, **448 (8%)** admit a **non-torsion** cyclotomic-unit
> multiple back in `S`. (Care needed: `u_c = (1−ζ^c)/(1−ζ)` is torsion exactly for `c ≡ ±1`, since
> `u_{n−1} = −ζ^{−1}`; excluding those, hits remain at `c = 3,5,7,9,11,13`.) Breakdown by prime:
> `257 → 192`, `881/401/337/433 → 64` each — and `257 = F₃` is `n=16`'s extremal prime.
> So **unit-rigidity on the window stratum simply fails**; "unit-twisted RdBS" is *not* the
> remaining input.
>
> **The reviewer was right on all four counts**, and the corrections compound:
> 1. *`E5′ ⇒ T = O(1)` was compressed.* They are related, not identical — and now we know the
>    antecedent is false while the consequent may well hold. The real obligation was always
>    **`T = O(1)` directly**.
> 2. *`#v₂ = O(1)` does not rest on three pillars.* If `T = O(1)` then `#v₂ ≤ T` immediately; the
>    `k₀` law (§3) is **supporting structure and an alternate `O(log T)` bound**, not an
>    independent input. §1's table overstated it.
> 3. *The orbit package is empirical.* "One (rarely two) orbits per type, size `≤ n²/4`" is
>    `c1_chebotarev_exc.md` §6 **measurement**, not theorem. If several large orbits co-host one
>    `v₂`, the inequality needs fibre control anyway — i.e. `T` again.
> 4. *"Only remaining input" is route-relative.* It means *for this Exc-orbit route*. The
>    `W_auto` / F7 / `W_both` program is **strategically optional here, not refuted** — and §6.4
>    already corrected `W = Θ(n)` in its favour.
>
> **What survives, and it is useful.** Weber's class-number problem: for `K = ℚ(ζ_{2^v})` the
> cyclotomic units have index `h⁺` in the full unit group, and `h⁺ = 1` is **known** for the whole
> computational range (`n ≤ 256`) and conjectured in general. So every unit is `±ζ^j ×` cyclotomic,
> and the fibre is a computation over an **explicit family** rather than an abstract unit group.
> That is what makes `T` measurable at all.
>
> **Provisional evidence that `T = O(1)` may still hold.** At `n=16`, `q = 257` carries 192 hit
> *vectors*; the Aut-orbit (scaling × translation) has size `n·φ(n)/2 = 64`, giving `≈3` orbits —
> `O(1)`-consistent. So `(E5′)` fails while the count that matters may not. `[MEASURED, thin]`
>
> **Status of Conj:SA on this route: conditional on `T = O(1)`, with the orbit-size and
> one-type-per-`v₂` package still partly empirical.** Not "everything but a classical RdBS twist".

### The original framing (superseded above, kept for the derivation)

**Observation B `[THM]`.** `β = f(ζ²)`, so `N_n(β) = N_{n/2}(f)²` — Thm H in one line — and the
`both` fold-OK condition becomes

```text
q | Res(Φ_{2^v}, f)   and   q | Res(Φ_{2^{v−1}}, f)
```

i.e. **one prime dividing two consecutive cyclotomic factors of the same `f`**; equivalently, `f`
vanishes mod `q` at both `ω` and `ω²`. That is the corpus's "ideal privacy" / Zsygmondy-mirror
axiom (`submission_stark_prime_admissibility.md` §806), now in minimal form.

**Lemma E, corrected (E5′) `[OPEN]`.** *Restricted to the window-monoprime stratum, the only units
`u` with `α, uα ∈ S` are torsion.* Equivalently `S → {ideals}` is injective up to translation ×
scaling, **on that stratum**.

The window restriction is load-bearing: without it (E5) is **false**, by the translate family
`f_t = 1_A − 1_{A+t} = (1−ζ^t)γ_A`, whose `φ(n)/2` odd-`t` members share one ideal
(verified: `|N| = 34` for all 8 odd `t` at `n=16`; `898` for all 16 at `n=32`).

**What must be proved:** classify

```text
Σ_{A'} ζ^{a'} − Σ_{B'} ζ^{b'}  =  u·( Σ_A ζ^a − Σ_B ζ^b ),   |A|=|B|=|A'|=|B'|=3,  u a unit.
```

At `u = 1` this is a vanishing sum of 12 roots of unity, which **G1 settles** for `n = 2^k` (lattice
generated by antipodal pairs; Rédei–de Bruijn–Schoenberg, Lam–Leung). So the gap is exactly a
**unit-twisted RdBS for 2-power `n`** — one level up in machinery the corpus already owns.

---

## 4b. Can anything bypass Conj:SA entirely?

### Automata: no, and this is now structural rather than case-by-case

An automaton has a **fixed finite state set**. The `v₂` coordinate is decided by the 2-adic
digits of the exponents — a fixed alphabet, `≤2^{|E|}` states, `n`-independent (§2r), and by
Christol the associated data is algebraic over `𝔽₂(x)`. The odd coordinate asks whether
`q = odd(N(α))` is **prime and in `[n², 4n²]`** — a property of a number of size `≈ n²`, needing
`Θ(log n)` bits to name. **No fixed finite automaton decides a predicate whose alphabet grows with
the input**, so the dividing line is not incidental:

> **Automata are exactly matched to the 2-adic coordinate and structurally unsuited to the odd
> one.** The `𝔽₂`-powerlessness proved for Lemma E (§2s) is the special case; the general reason is
> that char-2 data is finite-state and char-0/`q` data is not.

The same argument disposes of Reed–Müller, BDD, transfer-matrix and Christol-style attacks on the
odd coordinate: all are finite-state in disguise.

### Two bypasses that are real

**(i) Scope — real, but it does NOT cost nothing.** `[CORRECTED 2026-07-26]` An earlier version of
this section called scoping a free bypass. That is wrong, and the reason matters:

> **The deployment payoff *is* the fold line, and the fold line is exactly what C1 gates.**

`FLAGSHIP_PROOF_LEDGER.md:333-343`: the covered strip is worth *"~30% fewer queries in ethSTARK's
own units (104→74 @ 100 bits), **conditional on C1 for the deployment-relevant fold line**
(soundness conversion), unconditional for the low-degree sector."*

So scoping yields the unconditional subset — base code at deployed sizes, low-degree sector, frozen
strip, T1's `log p` per decimation, T3's `1/(fγ)` — and **surrenders precisely the headline
number**. C1 is load-bearing for deployment, not merely mathematically interesting.

**Two figures, do not conflate them:**

| quantity | value | note |
|---|---|---|
| query-count reduction, ethSTARK units @100 bits | `104 → 74` ≈ **29%** | the "~30%" |
| recovery *fraction of the factor-2* | **15–27%** (≈18% at `ρ=1/2`, peak ≈27% near `ρ=1/4`) | `fri_deployment_benchmark.md:107` |
| same, at `ρ=1/16` (Stone/Cairo-like) | **~5–7%** | thin end |

The benchmark's own `[NIT — F5/F6]` already **corrected "~25–30% recovery" down to "~15–27%"** — so
if "≈30%" is being carried as the *recovery fraction*, that is the pre-correction figure. As a
*query count* at that one operating point, `104→74` stands.

**And the generality point stands independently.** Conj:SA is a statement about arithmetic
self-averaging over a prime ensemble. Its interest does not reduce to the FRI corollary, and
scoping the paper's claims does not retire the mathematics — it only limits what the paper asserts
while the question stays open.

**(ii) Weaker boundary — Jo's, and it costs the contribution.** Past-Johnson soundness has a
general route (Jo, ePrint 2026/1432) that never mentions `Λ_max`. Taking it bypasses C1 completely
and gives up precisely the *arithmetic surplus* that is this work's contribution. Available, not
free.

### One bypass that is NOT available: per-prime certification at scale

"If C1 is false, certify per prime" is only as good as the cost of certifying. `Exc(p)` is
`Θ(n³)` — that is its **output size**, measured — so no algorithm computes it faster, and at a
deployed `n = 2^{20}` that is `2^{60}` operations. Certification therefore requires *bounding*
`Exc(p)`, which is the same mathematics as C1, for one prime instead of a column. **It is not a
computational escape.** `[DERIV]`

---

## 4c. `T` measured directly — normalization pinned, obligation weaker than I claimed

Rather than infer `T` from aggregates (which I mis-normalized three times), enumerate the
`(Σ,Σ²)`-collisions at a hot prime and group them under the **explicit** group
*scaling `e↦ce`* × *translation `e↦e+t`* (`experiments/c1_T_orbit_count.py`).

| `n` | `p` | colliding pairs | **`T` = #Aut-orbits** | orbit sizes |
|---|---|---|---|---|
| 16 | 337 | **16** | **1** | {16} |
| 16 | 257 | 8 | 1 | {8} |
| 32 | **1217** | **64** | **2** | {32, 32} |
| 32 | 1249 | 32 | 1 | {32} |
| 32 | 1409 | 0 | 0 | — |
| 32 | 2113 | 32 | 1 | {32} |
| 64 | **7937** | **1088** | **18** | {64×16, 32×2} |
| 64 | 14657 | 160 | 3 | {64×2, 32} |
| 64 | 15809 | 224 | 4 | {64×3, 32} |

### Normalization, settled

The colliding-pair counts **16, 64, 1088** reproduce `c1_chebotarev_exc.md`'s published
`K_class(16,337)=16`, `K_class(32,1217)=64`, `K_class(64,7937)=1088` **exactly**. So

> **`K_class(p)` = the number of colliding pairs**, not an orbit size — and `T` is the number of
> Aut-orbits among them. My earlier readings (`K_class ≈ |Aut-orbit|`, hence `T ≈ 1` or `T ≈ 4Exc/n²
> ≈ 72`) were both wrong; the direct count settles it and agrees with the corpus at every
> checkpoint.

### The obligation is `T = O(n)`, not `T = O(1)`

Measured orbit sizes are `≤ n` (8, 16, 32, 64 — never `n²/4`). So `K_class ≤ T·n`, and with
`Exc = c·n·K_class`,

```text
Exc(p)  ≤  c · T · n²        ⟹        Conj:SA  ⟸  T = O(n).
```

`[CORRECTION]` §1 and §4 asked for `T = O(1)`. **`T = O(n)` suffices**, and the measured values
sit far below it: `T ≤ 18` against `n = 64`.

### But it is a restatement, not yet a bound

`T = O(n)` together with orbit size `≥ n/2` (measured) gives `K_class = O(n²)`, which *is*
Conj:SA. So the reduction is only as good as an **independent** bound on `T`. The cleanest open
form the thread has produced:

> **Bound the number of Aut-orbits of `(Σ,Σ²)`-collisions at a hot prime.**

That is `T` with no normalization ambiguity left, and it is directly computable at any `(n,p)`.

### `[CONTINUATION 2026-07-26]` Theorem O — orbit sizes are 2-powers `[THM]`

See `c1_T_orbit_structure.md`. Translations always preserve collisions; the translation-stabilizer
of a 3-multiset pair has size `∈ {1,2}`; hence translation-orbits have size `∈ {n, n/2}`. Extra
scalings (`c = 1+n/2`, …) may merge orbits, producing Aut-orbit sizes `∈ {n/2, n, 2n}`. Sharp
reduction:

```text
Exc(p) ≤ (9/2)·T(p)·n²    and    Conj:SA  ⟺  sup T/n < ∞.
```

**Complete hot-prime census at `n=128` (30/30):** `max T/n = 1/16`, mean `T = 2.13`, bulk at
`T=1`. **Not scattered.** At `n=256` top-5: `max T/n = 0.094` (at Fermat `65537`). Global max
remains `T/n = 0.281` at `7937`. **Measured `T ≤ n/2` on every hot prime tested** — the
ideal-count shaped bound that would close Conj:SA with `C = 9/4`, still unproved.

### The spike is exceptional again

At `n=64`: `T = 18` for `7937` against `3` and `4` for `14657`, `15809`. Typical `T` runs
`1, 1, 2, 1, 1, 3, 4` across `n = 16…64` — plausibly `O(1)` or `O(log n)` — with `7937` a `4–6×`
outlier, the same exceptional-prime signature as `Exc/n³` (§0) and the `Fermat` maximisers.

---

## 4d. `T/n` is the order parameter — and there is a second phase transition

### `T ≈ n/16`

Direct orbit counts extended to `n=128` (`c1_T_orbit_count.py`):

| `n` | `p` | `T` | **`T/n`** |
|---|---|---|---|
| 16 | 337 / 257 | 1 / 1 | **0.0625** / 0.0625 |
| 32 | 1217 / 1249 / 2113 | 2 / 1 / 1 | **0.0625** / 0.031 / 0.031 |
| 64 | **7937** / 15809 / 14657 | **18** / 4 / 3 | **0.281** / 0.0625 / 0.047 |
| 128 | 33409 / 63361 | 8 / 5 | **0.0625** / 0.039 |

> **`T/n = 1/16` exactly at the leading prime for `n = 16, 32, 128` — and `4.5×` that at `n = 64`.**

So `T = Θ(n)`, not `O(1)`, with constant `1/16`. That **exactly meets** §4c's obligation
`T = O(n)`, and restates Conj:SA in its cleanest form yet:

```text
Conj:SA   ⟺   T/n  is bounded.
```

An integer-valued orbit count divided by `n`, sitting at `1/16` three times out of four.

### The second transition: an onset in `n`, distinct from condensate/gas

The two-fluid split is a *decomposition at fixed `n`*. There is a separate transition **in `n`**,
and its location is predicted independently of any of the observables.

**Mechanism.** A window-ready `α` needs `|Res(Φ_{n/2},f)| ≥ q ≈ n²`. The typical value is
`exp(0.607·φ(n/2)) = exp(0.152n)` (six unit vectors, `E[log|σα|] = 0.607`, Rayleigh). So the
control parameter is **exponential over polynomial**:

| `n` | 8 | 16 | 32 | **64** | 128 | 256 |
|---|---|---|---|---|---|---|
| `typ\|Res\| / q` | 0.053 | 0.044 | 0.125 | **4.0** | `1.7×10⁴` | `1.1×10¹²` |
| `φ` measured | — | 0.015 | 0.138 | **0.43** | →1 | →1 |

```text
crossing  0.607·(n/4) = ln(n²)   ⟹   n_c = 52.1 ,
```
and **`n = 64` is the first power of two above it.** Because one side is exponential and the other
polynomial, the crossover is violently sharp — a decade per doubling below, four decades per
doubling above.

**Five observables peak at `n=64`:**

| observable | 16 | 32 | **64** | 128 | 256 |
|---|---|---|---|---|---|
| `max Exc/n³` | 0.141 | 0.141 | **0.281** | 0.040 | 0.028 |
| `T` (top prime) | 1 | 2 | **18** | 8 | — |
| `T/n` | 0.063 | 0.063 | **0.281** | 0.063 | — |
| leader / runner-up `Exc` | 4.0 | 2.0 | **4.6** | 1.4 | — |
| `φ` (eligible fraction) | 0.015 | 0.138 | **0.43** | →1 | →1 |

**Reading.** Below `n_c` the window-`both` stratum is starved — `W_both(16) = 0`, one slot under
the ceiling (§2f). Above it the event is generic (`φ → 1`) and the extremes smooth out (leader/
runner-up `1.4` at `n=128` versus `4.6` at `n=64`). **At `n_c` the event is marginal and
fluctuations are maximal** — which is what a critical point looks like, and it reframes the
`7937` story: near criticality one prime dominates; away from it the distribution is smooth.

**This subsumes the "exceptional prime" reading rather than competing with it.** `7937` is genuinely
exceptional, but the reason a single prime can carry a `4.6×` lead at `n=64` and only `1.4×` at
`n=128` is criticality, not the prime.

**Caveats.** Four to five points; `n` runs over powers of two so the transition can never be
resolved — the data jumps `32 → 64` straight over `n_c = 52.1`. The clustering ratio
(observed / Poisson baseline `C(M,2)/q²`, `M = C(n+2,3)`) is noisier: `5.5, 5.3–28.6, 16–31, 4.8–13`
— softening at `n=128` but not cleanly peaked. `[MEASURED / DERIV]`

---

## 4e. What the transition is — and what it is not `[INTERPRETIVE, fenced]`

### Why `n = 64` is special: it isn't, intrinsically

With control parameter `C(n) = typ|Res(Φ_{n/2},f)| / q = exp(0.152n)/n²`, criticality is `C = 1`:

| `n` | 8 | 16 | 32 | **64** | 128 | 256 |
|---|---|---|---|---|---|---|
| `C(n)` | 0.053 | 0.045 | 0.127 | **4.1** | `1.7×10⁴` | `1.2×10¹²` |
| `\|ln C\|` | 2.94 | 3.11 | 2.07 | **1.41** | 9.75 | 27.8 |

> **`n = 64` is simply the power of two nearest `C = 1`, from above.** Nothing about 64 matters;
> the specialness is an artifact of sampling `n = 2^v` across a threshold at `n_c = 52.1`. Were
> `n` free to range, the transition would sit at 52 and 64 would be unremarkable.

(The constant checks out: `α` is six unit vectors, `σα` is approximately 2-D Gaussian, `|σα|` is
Rayleigh with `E[R²]=6`, so `E[ln R] = ln√3 + (ln2−γ)/2 = 0.6073`.)

### What "criticality" means here — precisely, and it is a crossover not a phase transition

Two quantities compete: the **typical size of an algebraic norm** (exponential in `n`) and the
**size of the primes required to divide it** (polynomial in `n`). Three regimes:

| regime | `C` | what controls the count |
|---|---|---|
| **subcritical** | `≪1` | **forbidden by size.** `|Res| < q` almost always, so `q ∤ Res` for arithmetic-free reasons. `W_both(16) = 0`; one slot under the ceiling (§2f) |
| **critical** | `≈1` | **the upper tail only.** Just the atypically large `\|Res\|` participate, so counts are governed by **extreme-value statistics**, not by the mean |
| **supercritical** | `≫1` | **equidistribution.** Size is no obstacle; frequency follows the Poisson/birthday baseline |

The enhanced fluctuation at `n = 64` is the middle regime: the count is carried by the few `f`
whose `|Res|` is atypically large, so one prime dominates (leader/runner-up `4.6`) — and by
`n = 128` the bulk participates and the lead collapses to `1.4`.

> **It is a crossover, not a phase transition.** There is no non-analyticity and no thermodynamic
> limit; the sharpness comes entirely from exponential-versus-polynomial. Calling it a phase
> transition would overclaim. `[DERIV]`

### What physical phenomenon does it point to? — none that transfers

`[PUN GUARD, RESEARCH_METHODOLOGY.md §3]` The honest answer is that the question presupposes a
transfer that is not licensed. The mechanism is arithmetic: an **archimedean height ceiling
crossing a prime window**. "Exponential beats polynomial at a crossing, and near the crossing the
tail dominates" is generic — which is exactly why it is *not* evidence for any particular physical
system.

The one correspondence that is more than a word:

> **Condensation in sums of heavy-tailed random variables** — the regime where a sum stops being
> carried by its bulk and is carried by its largest term. That is a real, defined statistical
> transition (random-allocation / zero-range-process condensation), and it matches the observed
> behaviour of `Σ_p Exc(p)` over the window: one term dominating at `n=64`, bulk-dominated at
> `n=128`. `[ANALOGY — statistical, not physical]`

Three fences on that:

1. **Terminology collision.** The corpus already uses **condensate** for the `μ_d`-coset structure
   (`Λ_max = Λ₀ + gas`), a *decomposition at fixed `n`*. This is a different object — a
   *tail-domination regime in `n`*. Do not merge the two names.
2. **Nothing transfers.** No theorem from the heavy-tail literature applies here without proof;
   the correspondence describes a shape, not a mechanism.
3. **Not thermodynamics.** No temperature, no free energy, no order parameter that is non-analytic.
   The retracted BCS-gap and freezing-transition puns (`ENTROPY_ROUND2_CORRECTIONS.md`) are the
   precedent for why this stays labelled.

> ### `[SUPERSEDED 2026-07-26 — wrong variable. See physics_transfers_with_the_hamiltonian.md §3]`
>
> This whole subsection varies **`n`**. With `our_hamiltonian.md`'s Hamiltonian in hand, the
> order parameter must vary the **coupling** at fixed system size, and our coupling is
> **`γ = w/n`**, whose critical value `γ_c = H(μ)/(2C log₂ n)` is already banked — crossing it is
> what the corpus calls **melting**. So the transition in this problem already exists and is named;
> §4d/§4e reinvented a worse, unconfirmed version by varying the system size instead. That also
> explains the window-exponent failure structurally: varying `n` moves size and coupling together,
> so no clean onset could appear. Keep the arithmetic below (the ceiling, `φ`); discard the
> criticality framing.

### `[TEST RUN 2026-07-26 — the controlled test FAILS to confirm the crossover]`

The window-exponent test was proposed as the decisive check: scanning primes in `[n^k, 4n^k]`
moves `n_c(k) = k·ln n / 0.152`, so raising `k` should move the onset right. Run
(`experiments/c1_window_exponent.py`), with fixed prime-budget and clustering-normalised maxima:

**At 30 primes per cell it looked like a clean confirmation** — `k=3` (`n_c = 88`) gave
*0 hot* at `n = 16, 32, 64` and turned on only at `n = 128`; `k=4` (`n_c = 128`) gave 0 hot
throughout `16…64`. Exactly the predicted on/off.

**At 400 primes per cell the pattern dissolves:**

| `k=3`, hot rate | `n=32` | `n=64` | `n=128` |
|---|---|---|---|
| 400-prime sample | **0.0025** (1 hot) | **0.0000** | **0.0050** (2 hot) |

Non-monotone, and the one hot prime below the predicted threshold is `p = 65537` at `n=32` —
a *Fermat* prime again. So the `k=3` behaviour is a **low, roughly flat background rate**, not a
threshold; the 30-prime "on/off" was small-sample noise. `[MEASURED]`

**What survives and what does not:**

| claim | status |
|---|---|
| the ceiling arithmetic (`n=16` has one slot; `W_both(16)=0`) | **holds** — exact computation, not statistics |
| `φ` progression `0.015 → 0.138 → 0.43 → 1` | **holds** — it is just `typ\|Res\|` vs `q` |
| `max Exc/n³` peaks at `n=64` | **holds** as a measurement |
| **that the `n_c ≈ 52` crossover *causes* that peak** | **NOT CONFIRMED** — the intervention that should have moved the peak did not |

So the eligibility crossover is real arithmetic, but the causal story linking it to the `n=64`
anomaly is **unsupported**. Demote §4d/§4e from "mechanism" to "hypothesis, tested, not
confirmed". The `n=64` peak may still be `7937` being exceptional (clustering `30.8`, the highest
seen) rather than criticality.

**The defensible one-liner:** *an exponential archimedean ceiling crosses the polynomial prime window at `n_c ≈ 52`, which
demonstrably controls **eligibility** (`φ`); whether it also explains the `n=64` peak in
`Exc/n³` and `T` is a hypothesis that the `k`-variation test **failed to confirm**, so the
competing reading — `7937` is simply exceptional — remains open.*

---

## 5. The lens table — what each reaches, and what it cannot

| lens | reaches | verdict |
|---|---|---|
| `𝔽₂` polynomial / root multiplicity | `v₂`, completely | **works** — the source form |
| automaton / BDD | `v₂` + its exact law + `O(2^{\|E\|}\log n)` algorithm | **works** |
| Reed–Müller / decreasing monomial | `v₂ ≥ a` as code membership | **works**, structural |
| Newton polygon (π-adic) | `v₂` | **works** |
| Frobenius (char 2) | fold doubling (Lemma D) | **works** |
| norm tower | `β = f(ζ²)`, Thm H | **works** |
| G1 / RdBS vanishing sums | untwisted Lemma E | **works** (classical) |
| condensate + gas | root set `= μ_d ∪` isolated; fold OK ⟺ gas at order `n/2` | **works** (measured) |
| Chebotarev / `Exc` ensemble | the constant, `n = 16…256` | **works** (measured) |
| **`𝔽₂` on Lemma E** | — | **provably powerless** (§2s): mod 2, `f' = ūf` says only that valuations agree |
| **Amoroso–Dvornicich / Lehmer** | — | **fails**, quantified: gives `2^a p ≤ 5.24^{n/2}`, no contradiction; the AD threshold `0.134 ≪ log 6` |
| **ESS / S-unit equations** | — | **fails**: field-independent in the *field*, not the *rank*; ranging over all units forces rank `n/4−1` |
| **per-rep rate statistics** | — | **fails at `n≥64`**: stratum dominated by `O(1)` Norm types, so rates measure resampling (§2k) |

---

## 6. Dead ends closed this thread (the negative ledger)

Worth as much as the positives — each is effort no one needs to spend again.

1. `n=16`'s `0/5408` "exact rejection" is a **finite-size artifact** — one slot below the ceiling
   `6^{n/4}`; 1.5% of reps even clear `|Res| ≥ q` (§2f).
2. The `7×` excess **understates** by `1/φ ≈ 7`; conditioned on eligibility it is `≈45×` (§2h).
3. `1/q` fails in **opposite directions** at `n=16` and `n=32` — not a null that brackets (§2g).
4. `W(n) ≪ n` is **not** "empirically dead" — `Θ(n)` scaling is fine, the constant is ≈16–19; I
   asserted otherwise twice and was wrong twice (§2l).
5. Per-rep rates are the wrong statistic at `n=64` (§2k).
6. (E5) unrestricted is **false** — translate family (§2s).
7. `𝔽₂` methods cannot touch Lemma E (§2s).
8. AD/Lehmer and ESS both fail, for stated reasons (§2q).

---

## 7. Status ledger

| item | tag |
|---|---|
| Theorem N / N′ (`v₂` = root multiplicity) | **[THM]**, 6162 cases, 0 false |
| Lemma D (fold doubling = Frobenius) | **[THM]** |
| Observation B (`β = f(ζ²)`, Thm H) | **[THM]**, 1856/1856 |
| Ideal factorization `(α) = 𝔭₂^a𝔭_i` | **[THM]** |
| `k₀` exact law, `n`-independent | **[THM]** exact rationals; measured to 3–4 dp |
| odd coordinate saturates at `O(1)` primes | **[MEASURED]** 2 seeds, `n=64` |
| `Exc/n³ ≤ 0.29`, `n = 16…256` | **[MEASURED]** full windows |
| fold OK ⟺ gas element at order `n/2` | **[MEASURED]** 5408/5408 + 1490/1490 |
| **(E5′) unit-rigidity on the window stratum** | **[FALSE]** — 448/5632 at `n=16` (§4 correction) |
| **`T = O(1)` orbits per hot prime** | **superseded** — obligation is `T = O(n)` (§4c) |
| **Theorem O: orbit sizes `∈ {n/2,n,2n}`** | **[THM]** `c1_T_orbit_structure.md` |
| **`T/n ≤ 1/16` on all 30 hot primes at `n=128`** | **[MEASURED]`** complete census |
| **`T ≤ n/2` on every measured hot prime (`n≤256`)** | **[MEASURED]`** — closes Conj:SA if proved |
| Weber `h⁺ = 1` ⟹ units are cyclotomic | **[THM]** for `n ≤ 256`; conjectural beyond |
| orbit-size / one-type-per-`v₂` package | **[EMP]** `c1_chebotarev_exc.md` §6, not theorem |
| STARK query/bit gains under covered strip | **[MEASURED]`** `stark_improvements_measured.md` |
| Conj:SA | **[COND on `T = O(n)` + the EMP package]** |

---

## 8. If you want one sentence

*`Exc` is `Θ(n³)` with a constant; the constant is governed by a pair `(v₂, p)`; the `v₂`
coordinate is completely settled by an elementary `𝔽₂` fact — the multiplicity of `x=1` in
`f mod 2`; and what remains is a **counting** statement in characteristic zero — `T = O(1)`
Aut-orbits per hot prime — which is **not** unit-rigidity (that is false) but is at least a
computation over an explicit family, since Weber gives `h⁺ = 1` on the whole measured range.*
