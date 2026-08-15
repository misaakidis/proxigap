# SYNTHESIS — Rounds 45–57
**The arc that probed the band, refuted three of my own claims, and found the elementary translation
last.** Written to hand over. Read this, then `LANDING.md` (the published picture),
`SYNTHESIS_CRYSTALLOGRAPHY_ARC_20260815.md` (Rounds 30–44), then the round notes.

> **The prize is not proved.** This arc's net effect: **two theorems**, **three refutations — all of
> statements I had made myself**, and **three elementary reframings that reorganise most of the
> season's results**. The distinguishing feature is the correction chain: nearly every round in the
> second half corrected the one before it, and every catch came from taking a crystallographic
> procedure literally rather than approximately.

---

## 1. What was proved

| id | statement | round | verification |
|---|---|---|---|
| **R-C′** | `S ⊆ μ_n`, `p_r(S) = 0` for `r ≤ w`, `p > w`, **`s ≤ w+1` ⟹ `S` is a coset**, `s ∣ n`, `s > w`, hence `s ≥ d₀` | R47 §1 | proof; closes R-C mod `p` for all `w ∈ {2^j−1} ∪ {2^j−2}` |
| **trinomial reduction** | at `s = w+2` the vanishing polynomial is `X^s + aX + b`; over `ℂ` such a polynomial with all roots on `\|z\|=1` is self-inversive, forcing `a = 0` — hence a coset | R48 §1, §3 | proof; decision procedure in `O(p²)`; **0 splittings in 24/24 cells** |
| **the rigidity law** | for a band-vanishing configuration, `rank R = min(2w, s−1)`, `f = max(s−2w,1)`, `ss = max(2w−s+1,0)` | R57 §1 | **0 failures**, exhaustive over all band-vanishing cosets at `n = 16,32,64`, `w = 1..8` |

## 2. What was refuted — three of my own claims

This is the arc's real content, and it is worth reading in order.

1. **R-C mod `p` is FALSE** (R50). Witness, verified explicitly:
   `S = {17, 58, 115, 164, 172, 245} ⊂ μ_{256} ⊂ F_{257}^×` — six sites, `p_1..p_4 = 0`, `\|S\| = 6 < d₀ = 8`,
   not a coset; the root set of `X^6 + X + 111`. The corpus's `harith_conf`, carried as its smallest
   open rigidity statement and measured `96/96`, does not hold unqualified.
2. **R50's own first-moment criterion is FALSE** (R51). `n^s ≳ s!p^{s−2}` predicted `288` solutions at
   `(p,n) = (12289, 4096)` and `4.49` at `(12289,2048)`; **both are zero**. It had matched eleven
   cells only because ten had ratios below `0.3`.
3. **R51's replacement conjecture is FALSE.** I proposed *"no trinomial splits in a **proper**
   subgroup"* on 28 confirming cells, then broke it before attempting a proof. Witness at index 3:
   `S = {1, 110329, 185967, 263059, 341957, 671553} ⊂ μ_{2^{18}} ⊂ F_{786433}^×`, the root set of
   `X^6 + 10777X + 775655`.

**What survives all three:** the correct law appears to be the first moment taken over **rotation
orbits** — the powder-pattern count rather than the single-orientation count —

> **expected orbits `= n^{s−1}/(s!·p^{s−2})`**,

which stands at 6 for 6 cells including both counterexamples, and is astronomically below 1 at
deployed parameters. **It is a heuristic, and its two predecessors were also heuristics that failed.**

## 3. What was explained — the elementary reframings

None of these are new theorems. All three reorganise results the season already had, and the third
was the one flagged as missing all along.

**R55 — centring.** For a coset `c·μ_d`, `F(r) = c^r·d·[d ∣ r]`: the undergraduate centring
calculation verbatim, the same identity as BCC's `F = f(1 + (−1)^{h+k+l})`. So the crystals **are**
centred lattices, the reflection condition is `r ≡ 0 mod d`, the lattice types are the divisors of
`n`, and **`d₀` is the centring index** — the least centring that pushes the first allowed reflection
past the band. The prize's open question is then the standard first-course caveat: **are these
absences systematic, or accidental?** The textbook test — look beyond the band — separates the classes
cleanly (crystal absent at 10 of 13 reflections beyond the band; generic sporadic at 1 of 13).

**R57 — Maxwell counting.** The band imposes `w` **complex** constraints on `s` **real** positions,
hence `2w` real constraints. That is the entire explanation of the factor of two: Singleton counts
`w+1` because it prices a vanishing coefficient once; Maxwell counts `2w` because a real configuration
feels a complex constraint twice. **The corpus's "MDS bound doubled for non-negative coefficients" is
that doubling**, and it is about reality of the positions, not positivity. Consequence: `d₀ ≤ 2w`
always, so **every minimal crystal is a self-stressed framework** — it exists *because* its
constraints are redundant, and the redundancy is supplied by the centring.

**R54, R56 — peak overlap and extinction groups.** Rows at one fold level are Galois conjugates and
impose one condition between them: **Theorem R-A is peak overlap**, which explains R45's band law in
a sentence. And crystallography's own answer to "do absences determine the symmetry?" is *no*, with a
number: the 230 space groups collapse to **99 extinction groups**. Setting that beside ours —
`1.22` bits undetermined of `7.85` there, `88 012` of `1 132 492` here — gives the sharpest statement
of the difficulty in the arc: **the band is proportionally *more* determining than crystallographic
absences (92% against 84%) and useless anyway, because the space it must determine is astronomically
larger.**

## 4. The band itself, probed

R45–R46, the only rounds that varied the *problem* rather than the configurations.

- Solution count is governed by two variables: **the number of fold levels touched** (Galois orbits,
  hence independent characteristic-zero conditions) and the **multiplicative order of the rows**
  (a row `r` sees only the quotient `μ_{n/gcd(n,r)}`). Together they pin the count to a factor of two.
- There is a **trade-off**: reaching level `ℓ` needs a row divisible by `2^ℓ`, whose order is at most
  `n/2^ℓ`. More levels forces weaker rows. `[1,w]` resolves it optimally — it hits every level and
  takes the highest-order representative of each — and at `(16,3,4)` it is **rank 1 of all 455**
  frequency sets by total solutions.
- **But crystals and sporadics are anti-correlated** (R46): median sporadics `0 → 0 → 8` as the level
  count goes `1 → 2 → 3`, and the fraction of sets with *zero* sporadics falls `1.000 → 0.782 →
  0.067`. Killing the crystal family does not pay — accidents replace it and there are more of them.
  **So the two grand challenges pull in opposite directions on band design**, and `[1,w]` is extremal
  for the total (the prize's statistic) but not for the sporadic count.

## 5. The correction chain

Recorded in order, because the pattern is the lesson.

| round | claim | corrected by |
|---|---|---|
| R45 | the band is *the* extremal frequency set | R46 — extremal for total, not for sporadics |
| R50 | the failure is confined to degenerate domains, criterion `n^s ≳ s!p^{s−2}` | R51 — criterion refuted at three cells |
| R51 | proper subgroups are safe | the next round — witness at index 3 |
| R52 | difference-map peak; the partial-pullback term refines 50% low | R53 — no background, and a classifier mislabel; withdrawn |
| R53 | global occupancies from a pooled fit | R54 — the pooling is the error; multi-phase is the right frame |
| R48 | the archimedean input has no finite analogue | R51 — the unit circle is a *proper* subgroup; that is the analogue |

Every catch came from following a crystallographic procedure exactly rather than approximately:
**background before peaks, admissibility before shape, phases before parameters, orbits before
instances.** The shortcuts are what failed, three times in the same way — measuring a *construction*
against a *random* ensemble, which is also how Round 30's first draft failed.

## 6. Where the prize stands

Unchanged in substance since R41.

| half | status |
|---|---|
| **attack** — `ε_mca(δ) > 2^{−128}` for all `δ > δ*` | **evaluated exactly** at `n = 2^{20}`, `b = 255`: `log₂B(t*+1) = 214.1 / 205.1 / 138.2 / 172.8` at the four rates, all above `127` |
| **safety** — `ε_mca(δ*) ≤ 2^{−128}` | **open**, gated on a smooth-domain list bound ([BCHKS25] Thm 1.9) |

**And the crystallographic route to that bound is now closed, checked three ways**: its upper-bound
technique *is* the Johnson bound (R43, reproducing `1−√ρ` to six decimals); three of its four proof
techniques are deployed and saturated and the fourth needs `ℤ` (R49); and its absence analysis is
explicitly a classification device, not a bound (R56).

## 7. What is left

1. **The symmetry-extended Maxwell rule** (Fowler & Guest 2000) — registered in R57 §5 and untried.
   It refines `f − ss = s − C` into an equation between group characters, splitting floppy modes and
   self-stresses by irreducible representation. It is the discipline's own tool for the discipline's
   own version of our question: **how much of a framework's self-stress is forced by symmetry, and how
   much is accidental?**
2. **The residue of R-C′**: `w+3 ≤ s ≤ d₀−1`, with an `O(p^{s−w−1})` decision procedure per cell.
   `s = w+2` is reduced to trinomials and clear in 24/24 cells; `s = w+1` and below are proved.
3. **Do not re-attempt**: the crystallographic route to the safety half (three independent closures);
   probing the sporadic sector (exhausted, R40); a first-moment criterion for where R-C fails (two
   have now been refuted — use the orbit form, and treat it as a heuristic).

**The prize is not proved.**
