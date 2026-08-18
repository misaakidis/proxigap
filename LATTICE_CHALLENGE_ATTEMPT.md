# A CHALLENGE WE CAN ACTUALLY ATTEMPT
### The TU Darmstadt **Ideal Lattice Challenge** — and the fact that its basis *is* our relation lattice

**2026-08-18, round 312.** Instruction: *find a challenge online and suggest how to attempt.*

> **UPDATE (QUANTUM_ALGOS round 1, 2026-08-18).** A1, A2 and A3 have now been **run**; results in
> [`IDEAL_LATTICE_CHALLENGE.md`](IDEAL_LATTICE_CHALLENGE.md). Three things below did not survive:
> §6's "do not enter" recommendation (the SVP hall is *empty* at `d = 52, 58, 70` and the bar is
> per-instance, so 51% of `d = 52` seeds clear it); §4's A2, which **refutes T4** rather than
> confirming it; and §A3's `e^\gamma` normalised-minimum reading, corrected there. §2's basis
> identity is now **verified on downloaded files** rather than read from the paper.

---

## 1. The challenge

**TU Darmstadt Ideal Lattice Challenge**, `latticechallenge.org/ideallattice-challenge/`
(Plantard–Schneider, *Creating a Challenge for Ideal Lattices*, ePrint 2013/039).

Three sibling challenges are hosted at the same site; only one is a match, and one is currently shut:

| challenge | instances | match for us |
|---|---|---|
| **Ideal Lattice Challenge** | ideal lattices from `Φ_n(x)`, `d = 52 \dots 1024` | **exact structural match — see §2** |
| SVP Challenge | Goldstein–Mayer random lattices, `d = 140\dots300` | none: no ring, no norm, no units |
| LWE Challenge | **plain** LWE, `n = 40\dots120`, `α = 0.005\dots0.070` | none: generic `A`, not ring-LWE |
| the original Lattice Challenge | `q`-ary/SIS lattices, `d = 500\dots2000` | right *regime*, wrong structure — **and submissions are currently disabled** (the site states it was accepting incorrect solutions) |

### The rules, exactly

Determinant is fixed at `\det ≈ 2^{10d}`, so `\det^{1/d} = 1024` in every dimension.

- **SVP Hall of Fame**: submit `v ≠ 0` with `\|v\| ≤ 1.05\cdot \mathrm{GH}(L)`, where
  `\mathrm{GH}(L) = \Gamma(d/2+1)^{1/d}\pi^{-1/2}\det^{1/d}`; you enter if your vector is the
  **shortest in dimension `d`**.
- **α-SVP Hall of Fame**: submit `v` with `\|v\| ≤ d\cdot\det(L)^{1/d}`; same "shortest in `d`" rule.
- Any seed `s` may be used — the generator is downloadable and **entering is allowed with any lattice
  of that dimension**, not only the published `s = 0`.

| `d` | `\det^{1/d}` | GH | `1.05\,\mathrm{GH}` (SVP target) | `d\det^{1/d}` (α-SVP target) | `δ_{\mathrm{SVP}}` |
|---|---|---|---|---|---|
| 52 | 1024 | 1877 | 1970 | 53 248 | 1.01267 |
| 64 | 1024 | 2066 | 2169 | 65 536 | 1.01180 |
| 128 | 1024 | 2870 | 3013 | 131 072 | 1.00847 |
| **180** | 1024 | 3383 | **3553** | 184 320 | 1.00693 |
| **796** | 1024 | 7025 | 7376 | **815 104** | 1.00248 |

**Current records** (fetched 2026-08-18): SVP HoF `d = 180`, norm **3536** (Lin Wang et al.); then
`d = 176`, 3471 and `d = 172`, 3419 (Leizhang Wang, Yuntao Wang, Baocang Wang). α-SVP HoF `d = 796`,
norm **761 113** (Ziyu Zhao, Jintai Ding, Bo-Yin Yang); then `d = 750`, 718 314.
Both records sit just under their thresholds (`3536 < 3553`; `761113 < 815104`) — these are
*barely-solved* instances, which tells you how much slack is left: none.

---

## 2. The identity — this is our lattice

Plantard–Schneider Algorithm 1 builds the basis, for `Φ_n` of degree `d` and `α` a root of `Φ_n`
mod `\det`:

```
        [  det                ]                    def relation_lattice(p, alpha, h):
        [ -a^1    1           ]                        B = [[0]*h for _ in range(h)]
   B =  [ -a^2       1        ]                         B[0][0] = p
        [  .           .      ]                         for i in range(1, h):
        [  .             .    ]                             B[i][0] = (-pow(alpha,i,p)) % p
        [ -a^(d-1)         1  ]                             B[i][i] = 1
                                                            return B
   Ideal Lattice Challenge, Algorithm 1            our experiments/prize_round311_algE_lll_*.py
```

> ### **They are the same matrix.** The challenge's ideal lattice is `\;(\det,\;ζ-α)\subset ℤ[ζ_n]\;`; our relation lattice is `\;(p,\;ζ-α)\subset ℤ[ζ_{256}]`. Same construction, same congruence condition `\det ≡ 1 \pmod n`, same primitive-root search for `α`. We have been working on a Darmstadt challenge instance for months without knowing it.

**The one difference is the only one that matters.**

| | challenge | the prize |
|---|---|---|
| `d` | 52 … 1024 | 128 |
| `Φ_n` | many indices, incl. `x^d+1` | `Φ_{256} = x^{128}+1` |
| `\det^{1/d}` | `1024` (**10 bits per dimension**) | `3.978` (**2 bits per dimension**) |
| algebraic floor `λ_1 ≥ \det^{1/d}` | 1024 | 3.978 → `λ_1^2 ≥ 15.83` ✓ |
| `\mathrm{GH}` | 2870 at `d=128` | 11.15 → `λ_1^2 ≈ 124` ✓ |
| `\mathrm{GH}/\text{floor}` | 2.80 | 2.80 — *identical, it depends only on `d`* |
| target | `≈\mathrm{GH}` | **at the floor** (`\|v\|^2 = 16`) |

Both of our published constants fall straight out: the floor `15.83` and the random-lattice scale
`≈118.6` (`124.3` with the exact `\Gamma` form rather than the `\sqrt{d/2πe}` asymptotic).

> **This is why the prize is a different problem from the challenge even though it is the same lattice.** The challenge asks for a vector at `\mathrm{GH}`, a factor `\Gamma(d/2+1)^{1/d}\pi^{-1/2} = 2.80` **above** the algebraic floor. We must prove there is nothing **at** the floor. The challenge lives where the floor is slack; we live where it is tight. Everything about which tools work follows from that one line.

---

## 3. Which of our levers survive contact with the challenge

Honest, lever by lever. (`T1`–`T5` as numbered in `LATTICE_TRANSFER.md`.)

| lever | on the challenge | why |
|---|---|---|
| **T1** norm window | **partially — as a *check*, not an attack** | gives `λ_1 ≥ 1024` unconditionally, but the target is `≈2870`; a `2.8\times` slack means it never prunes. It *does* give a free correctness test — see §5 |
| **T2** fold-MITM | **no** | needs a small alphabet. Challenge targets have entries of size `≈\mathrm{GH}/\sqrt d ≈ 250`; the fold MITM would cost `500^{d/2}` |
| **T3** log-unit CVP | **no, in practice** | CDPR/Biasse–Song give approx factor `2^{\tilde O(\sqrt d)}`, hopelessly worse than the `δ = 1.0069` the HoF demands. Also the challenge ideals are prime of norm `2^{10d}` — almost surely non-principal |
| **T4** flatness objective | **untested, and this is the one worth testing** | it is a *scoring* change, not an asymptotic gain. It costs one FFT per candidate. It has never been run on any instance but our own |
| **T5** counting law | **no** | `(3/4)^h` is about ternary alphabets; irrelevant at `\det^{1/d} = 1024` |
| **free `2d`-orbit** | **yes, but already standard** | negacyclic rotation is an isometry (`α^{d} = -1`, verified). Ideal-lattice sieves have used this since the 2013–14 Gauss-sieve work |

**Conclusion, stated plainly: we have no edge on the posted Hall of Fame.** Entering the SVP HoF
means beating `d = 180` at `δ = 1.0069`; entering α-SVP means beating `d = 796` at `δ = 1.0084`.
Both require a production sieve (G6K/fplll) and weeks of compute, and none of our five levers changes
that arithmetic. Anyone who tells you otherwise has not computed the slack.

---

## 4. What to attempt instead — three experiments the challenge makes possible

The challenge's real value to us is not its leaderboard; it is that it hands over **hundreds of
instances of our own lattice, with ground truth attached, generated by someone else**. That is a
test bench we did not have.

### A1 — Confirm the identity, end to end *(hours)*

Download `d = 128` with `Φ_{256}` (and `d = 64` with `Φ_{128}`), parse the basis, and check it is
literally `relation_lattice(\det, α, d)` by recovering `α` from row 2 and verifying every subsequent
row is `-α^i`. Then run our own tooling on it unchanged.

**Why it matters:** it converts every claim in `LATTICE_TRANSFER.md` from an analogy into a fact about
a public instance, and it gives us an external, independently generated cross-check of our basis
construction — the same role R282's character sum played for the fold-MITM this round.

### A2 — The T4 A/B test: does flatness beat length? *(the decisive one)*

This is the only untested transferable idea we have, and the challenge is the right place to kill or
confirm it.

```
For d in {52, 56, 60, 64} and seeds s = 0..19  (the generator allows any seed):
   run identical LLL/BKZ preprocessing
   then two local searches with the SAME budget:
      (L)  score candidates by  ||v||
      (F)  score candidates by  Delta(v) = (d/2) log2 ||v||^2 - log2 |N(v)|      [one FFT]
   record: best norm reached, and time to reach 1.05*GH
```

Ground truth is available: at `d ≤ 64` exact SVP is cheap, so we know the answer we are racing to.
20 seeds × 4 dimensions is enough for a signed result.

**Either outcome is worth having.** If `Δ` wins, T4 becomes a real contribution with an external
benchmark behind it. If it loses, `THE_ALGORITHM.md` §S-4 and `LATTICE_TRANSFER.md` §5 must be
retracted, and we would rather retract them ourselves.

### A3 — Answer the challenge paper's own open question *(the one where our framework is unusually well-placed)*

Plantard–Schneider write that it is *"an open question if different polynomials lead to"* different
hardness — they built the challenge across many cyclotomic indices precisely to find out. Our
machinery is built for exactly this normalisation: the AM–GM defect `Δ` and the ratio
`λ_1/\det^{1/d}` are index-independent quantities, and R170's measurement of the normalised minimum
(`≈ e^γ = 1.781` from below) is a *prediction* about all of them.

```
For every solved instance in the Hall of Fame and every instance we can solve ourselves:
   plot   lambda_1 / det^(1/d)   and   Delta(v_short)   against  d  and  against  the index n
   test:  is the normalised minimum index-dependent?  Does it track e^gamma?
   test:  are power-of-two indices (x^d+1) systematically different from the rest?
```

We have `λ_1^2/\det^{2/d}` measured at `1.06` (`h=8`) and `1.69` (`h=16`) from round 311, trending
toward `1.781`. The challenge supplies the same statistic at `d = 52\dots180` from independent data.
**If the trend holds across three hundred instances and many indices, that is a result about ideal
lattices, not about us** — and it is exactly what the challenge was built to collect.

---

## 5. One thing worth sending them, free

The site currently reports that the **original Lattice Challenge has submissions disabled because it
was accepting incorrect solutions.** For *ideal* lattices there is a one-line, unconditional
verification test that would have caught a whole class of such errors:

> For any nonzero `v` in an ideal lattice `I ⊆ ℤ[ζ_n]`,
> `\;\|v\|_2^2 ≥ |N(v)|^{2/d} ≥ N(I)^{2/d} = \det(L)^{2/d}`
> (Parseval plus AM–GM over the `d` complex embeddings).
> So **any submitted vector with `\|v\| < \det^{1/d} = 1024` is provably not in the lattice**, and
> `\log_2|N(v)|` — one `n`-point FFT — is an exact, real-arithmetic-free membership sanity check.

It costs microseconds, it has no false negatives, and it is independent of the basis. Small, but it
is a genuine contribution and it comes straight out of `I1`.

---

## 6. Recommendation

| | do it? | why |
|---|---|---|
| Enter the SVP HoF (`d > 180`) | **no** | needs G6K-class sieving at `δ = 1.0069`; our levers give a constant, not an exponent |
| Enter the α-SVP HoF (`d > 796`) | **no** | same, at dimension 800 |
| **A1 — confirm the basis identity** | **yes, first** | hours of work; makes every transfer claim concrete and externally checkable |
| **A2 — the T4 A/B test** | **yes, and it is the decisive experiment** | the only untested lever we have; the challenge provides ground truth and 20 seeds per dimension |
| **A3 — the normalised-minimum survey** | **yes, if A1 and A2 land** | answers the challenge paper's own open question with the statistic our campaign was built around |
| Send them the norm-floor check | **yes, cheap** | one FFT, no false negatives, and their sibling challenge is currently down for exactly this failure mode |

Ordering: **A1 → A2 → A3.** A1 is cheap and makes the rest honest. A2 either promotes T4 to a real
result or retires it. A3 is only worth doing on the back of the other two.

---

## Fences

- Challenge parameters, entry criteria and record values were fetched from `latticechallenge.org`
  and from ePrint 2013/039 on **2026-08-18**; the Hall of Fame pages carry no dates, so the records
  quoted are current-as-fetched and nothing more. The `halloffame.php` deep link 404s; figures come
  from the challenge index pages.
- The GH and threshold columns in §1 are **computed here** from the paper's stated formulas with
  `\det = 2^{10d}` exactly, not quoted from the site. They agree with both published records to
  within the stated slack, which is the only check performed.
- The basis identity in §2 is read from Algorithm 1 of ePrint 2013/039 as extracted from the PDF.
  **It has not yet been confirmed against a downloaded challenge file** — that is experiment A1, and
  until A1 runs, §2 is a reading of a paper, not a verified fact.
- No challenge instance has been downloaded, parsed, solved or submitted. Nothing in §4 has been run.
- The assessment in §3 is arithmetic on published thresholds, not an attempt. It could be wrong in
  the optimistic direction if some lever has an effect we have not modelled — but the burden is on
  the lever, and none of them has met an external instance yet.

**The prize is not proved.** But we now know that the object we have been circling for months is a
Darmstadt challenge instance with the determinant turned down by eight bits per dimension — and that
the challenge, which we cannot win, is the right place to find out whether our one untested idea is
real.

Sources: [Ideal Lattice Challenge](https://latticechallenge.org/ideallattice-challenge/index.php) ·
[SVP Challenge](https://www.latticechallenge.org/svp-challenge/) ·
[LWE Challenge](https://www.latticechallenge.org/lwe_challenge/challenge.php) ·
[Lattice Challenge](https://www.latticechallenge.org/) ·
[Plantard–Schneider, ePrint 2013/039](https://eprint.iacr.org/2013/039)
