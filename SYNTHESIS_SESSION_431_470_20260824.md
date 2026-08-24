# SYNTHESIS — rounds 431–470 (2026-08-20 → 2026-08-24)

**What this session did, in one sentence.** It built the end-to-end proof chain in the digital
framing, then — by writing the safety half out in full and then *measuring* it — replaced the
program's target twice: binding is an **evaluation**, not a bound; and abundance is not its
replacement but one end of a **single trade-off along the carry grading**, whose shallow end is now
proved exactly and whose open region is the intermediate **widths**.

Artifacts: `CHAIN.md` (ledger, B1–B61/C1–C21), `CHAIN_PAPER.md` (forward-only spine, 69 items),
`THE_BEAUTIFUL_CHAIN.md` rev 2 (capstone), `notes/PRIZE_PROOF_ROUND431…469`, `notes/LEAN_HANDOFF`,
`notes/PRIZE_STATUS_20260823`, experiments R436/R438/R455/R464/**R470**. **The prize is not
proved.**

---

## 1. The chain became end-to-end

The digital work had begun mid-route (at the pencil `ℱ_j`) with no path from `ε_mca`. Two items
close it:

- **The locator dictionary** — `R_S(f)` = the top `a` coefficients of `V_T·f̂ mod Z_𝒟`:
  certification is one convolution of the word with its error locator.
- **The binomial-line formula** — for `(x^{s−1+j}, x^κ)`: witness ⟺ `e_j = ⋯ = e_{j+a−2} = 0`,
  `cert = (−1)^{j+a}e_{j+a−1}`. Verified exhaustively at seven parameter settings.

Corollary in one line: **MCA at rung `a` is the list problem at rung `a−1` with the freed
coordinate as the challenge** — the two grand challenges are one census read at adjacent indices.

## 2. The session's central correction: the safety half was pointed backwards

For a binomial line the bad set *is* the certificate's image, so

> ### `|Bad| = |ℱ_j| / ⟨\text{fibre}⟩` — exactly.

Equivariance already gives every free orbit a fibre of `g = gcd(j+1,n)`. So if fibres were
*exactly* the symmetry orbits — the "collision law / binding" target the program had been chasing
since R437 — then `|Bad| = |ℱ_j|/g` **exactly**, which at the instance is `2^{133.75} > 2^{127}`:
proving binding would have proved the **attack**. **Binding cannot be the target, because it is an
evaluation rather than a bound.**

**R470's correction to the correction.** The successor claim — "safety needs collision *abundance*"
— was then audited by measuring the fibre **stratum by stratum**, exhaustively at `n = 8, 16, 32`
(`experiments/prize_round470_stratum_fibres.c`). It is only half right. Along the carry grading
`t = m/2 − #\{\text{full cells}\}` at `n = 32`:

```
t        0      1      2      3      4      5      6      7
family  11440  70560 299648 280960  41728  11776   7168      0
image    2004     36   3476   4564   4808   1440    896      0
fibre    5.71  1960.  86.2   61.6    8.68   8.18   8.000     —      (g = 8)
```

Fibre **falls monotonically** in `t` and hits `g` **exactly** at the deep end: binding is not false,
it is a *theorem* there. And the deep strata carry the census — `t ≥ 4` holds 8.4 % of the family
but **44.9 % of the bad set**, the crystal 1.6 % and 12.6 %. So:

> ### `|Bad| ≤ Σ_t |ℱ^{(t)}|/\text{fibre}(t)` — **one trade-off along the carry grading.**
> Abundance where the family is large (shallow), a **family bound** where the certificate is rigid
> (deep), and an **empty** top stratum. Neither horn is the mechanism; the grading is.

And the abundance, where it exists, is now *proved* rather than hoped for. The condition and the
certificate read **complementary parities** of the carry word, so at `t = 1` the odd half is a
single term — a unit — which divides out:
> `e_j(T) = 0 ⟺ e_{(j−1)/2}(πP) = 0`, then `cert = e_{(j+1)/2}(πP)`: **the `t = 1` stratum *is* the
> whole problem at order `n/2`**, with `|ℱ^{(1)}_n| = 4\binom f2|ℱ_{n/2}|` and
> `image(t{=}1)_n = Bad_{n/2}` *as a set*. `[M]` exact at both orders (`240`, `70{,}560`; `4`, `36`;
> fibres `60.000`, `1960.000`).

The free placement of the unpaired pair is invisible to both functionals — that is the whole of the
abundance at that width. And the recursion **contracts** (36 of 15,900), so the census mass sits in
the strata that are *not* copies: widths `≥ 2`.

## 3. What the Merkle framing turned out to *be* (not resemble)

- **The tree is a ripple-carry adder**: `U = 1_T ⊕ σ_h1_T` (sum bit = carry word),
  `P = 1_T ∧ σ_h1_T` (carry bit = paired part), iterated. `[M]` 500/500.
- **A configuration is its carry tree**: `E_T(z) = ∏_b D_{U^b}(A_b)`, canonically.
- **The certificate is a carry-free positional numeral** of its configuration in radices `(2, ε)`;
  root-first reconstruction is Hensel lifting, possible only because the ultrametric has no carries.
- **Verification has a formula**: the polyphase matrix `M_U = [[A, yB],[B,A]]` with
  `det M_U = V_{Ū}(y)` — the folded carry word's own locator; full verification is the telescoping
  product, and the exception list is the **pole set of the inverse chain**. As engineering: a
  two-channel FIR filter bank, binding = perfect reconstruction up to the listed poles.
- **The rungs are the steps of a continued fraction**: at the horizon end
  `D_e² − yD_o² = (1−y^h)/∏_{i≤a}(1−b_iy)` is a Pell equation with `gcd(D_e,D_o) = 1`, and each
  Euclidean step is one build-and-verify pair — *why* all rungs are equally rigid.
- **Commit and verify**: the horizon is the Merkle root (`e_m = ∏T`); building (origin→horizon) is
  free and enumerative — families; verifying (horizon→origin) is rigid and quantized — images.
  **The fold swaps the two ends**: fully pair-free at level 0 is nearly fully paired at level 1.

## 4. The census, as it now stands

```
origin end   t = 0 crystal C(h,m/2) exact, image = the UNCONDITIONED level-down image
             (4, 20, 2004 — computed twice, at both levels)                                  [P+M]
             t = 1 = the whole problem at order n/2, exactly (R470)                          [P+M]
             t = a−2 square stratum: TOTAL sibling collapse (pair-freeness ⟹ nonsingular)    [P]
middle       widths >= 2: the band COUPLES level-down coefficients — where the mass sits      [O]
horizon end  fully pair-free: EMPTY (0 of 1,966,080 at n=32); PROVED whenever the missing
             cells lie at odd 2-adic distance, at every pencil                             [P/M]
             near-horizon: fibre = g EXACTLY, so these need a family bound, not a fibre one [M]
budget       both routes put rung 2 over the allowance at n = 256 ⟹ a* >= 3                  [M]
```

Supporting laws: **each rung of ascent buys one level of descent** (so rung 3's census is rung 2's
one level down — ~60 bits of room where rung 2 has 2.85); the **free-image law**
`J(M) ≈ 2^M/(2M)` from the four-link telescope `4, 20, 2004, 66{,}581{,}060`, giving the minimal
stratum a shrinking `0.63/\sqrt M` share of the crystal; and the **two telescopes** (building halves
the level and pays siblings; verifying halves index *and* level and pays increments).

## 5. The answer point, corrected

> `a^* = max(2, \text{least rung whose census fits the allowance})`.

Geometry, Lucas and the fold's fixed point give `a ≥ 2` — safety is *conceivable* from rung 2 — but
the **census decides the value**, and the two were conflated. At the instance rung 2 is marginal
(2.85 bits) and the measured census drifts `+1.1` bits per doubling **on 2-powers only** (the old
"no trend" reading averaged over R1-forbidden non-2-power orders). R470 adds an independent route —
`|Bad|/\text{image}(t{=}0) = 2^{0}, 2^{0.85}, 2^{2.99}` at `n = 8, 16, 32` — and **both routes put
rung 2 over the allowance at `n = 256`** (`2^{127.96}` and `2^{129.4}` against `2^{127}`). So one of
the three bracketed radii is eliminated: `a^* ≥ 3`, the rung-2 line is an attack at the instance, and
the remaining work sits at rung 3 — the *easier* rung, where a **lossy** classification suffices.

## 6. Method: five vacuity theorems, and what they leave

Counting is vacuous (pigeonhole; overlap at every rate; the second moment at capacity); digital
bounds cannot produce `ε`; and — new this session — **the certificate is a `𝔮`-unit** (its leading
digit is `C(m,j+1)`, odd on every alive pencil), so **no depth, norm, volume or theta bound can
touch the census**. Archimedean convexity is out; *tropical* convexity (Newton polygons) applies to
the conditions, never to the output. What remains admissible: identities and combinatorial
structure — which is what the whole session used.

## 7. Corrections owned (the immune system working)

| what | how caught |
|---|---|
| `B9`'s closed form carried a spurious `(−1)^ν` | inherited from `CHAIN_PARAMETRIC`; invisible mod 2, caught by an `m=1` check |
| `B8`'s per-configuration symmetry is char-0 only | scope audit |
| `B20`'s closed asymptotic | falsified by the chain's own measurements |
| complement inversion at full precision | a field identity used in a local ring; repaired to **half precision** + the universal product law |
| the census drift's "no trend" | rested on non-2-power orders, which R1 forbids |
| a Frobenius step through ring-valued weights | prediction falsified 0/504; became the fifth vacuity theorem |
| the capstone's headline ("binding") | inverted by §2; corrected in revision 2 |
| the *successor* claim ("safety needs abundance") | measured per stratum: fibre `= g` exactly at the deep end, which carries 45% of the bad set — corrected to the carry-grading trade-off |

Twice a correction became the next theorem (the universal product law; the exact descent recursion).

## 8. Where to resume

1. **The even-distance horizon case** — for even `c`, `h_j` is `2×` a level-down value, and two
   levels up nothing is missing, so the recursion should terminate. Smallest open statement in the
   chain.
2. **Width 2** — the first band that *couples*:
   `e_3(U)e_{(j−3)/2}(πP) + e_1(U)e_{(j−1)/2}(πP) = 0`, and the image of
   `e_4(U)e_{(j−3)/2} + e_2(U)e_{(j−1)/2} + e_{(j+1)/2}` on that locus. Two explicit terms, one
   level down from where the problem appears. This is now the smallest open statement in the chain,
   and it displaces the vaguer "middle strata" item.
3. **A family bound at the deep end** — where fibre `= g` exactly, so `|Bad^{(t)}| = |ℱ^{(t)}|/g` and
   only counting helps: the origin-end technique applied at the far end (§5 of R470: the banded
   census at the width attractor).
4. **Untried, named**: Strassmann/Weierstrass as systematic rigidity; the boolean triple
   (Möbius–Reed–Muller, compression/shifting, the lattice's `sl₂`); induction on the *moment index*
   rather than the level.
5. **The prime** — one decidable TIV certificate; its rigidity half is classical on this domain
   (Kronecker + Turyn + Amoroso–Dvornicich), so only the forcing is ours.
6. **Clerical** — the Lean spine (`notes/LEAN_HANDOFF_20260820.md`) and the paper from
   `CHAIN_PAPER.md`.

## Fences

Every `[P]` item in the chain is unconditional in its stated scope; no hardness assumption or
conjecture-conditional step appears anywhere (audited, C20). The census drift rests on two/three clean
data points per route and is honestly a *bracket*, not a determination — though the two routes now
agree in direction. The horizon end is empty by
measurement and proved on half its configurations. **The prize is not proved, and the answer point
at the instance is bracketed between three adjacent radii.**
