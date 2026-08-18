# THE FINDINGS, ADJUSTED FOR FACTORING
### Free choice of ring, degree, alphabet and transform — and what survives

**2026-08-18, round 315.** Instruction: *you don't have to use our ideal lattice, take our findings
and adjust them as needed.*

Taken seriously: the ring, the degree `d`, the modulus, the alphabet and the transform size were all
treated as free. Here is what came out.

> ### **315-A. Our lattice, third incarnation.** With `(p, α) \to (N, m)` the relation lattice *is* the **NFS base-`m` polynomial-selection lattice**: `\{(c_0,\dots,c_d) : \sum c_i m^i ≡ 0 \bmod N\}`, same matrix, `\det = N`, dimension `d+1`. **Verified.** And it gives us nothing: LLL returns coefficients of size `\log_2 m` — *exactly* base-`m`'s, `0.00` bits of gain, measured at six parameter sets. The classical base-`m` polynomial already sits at the Minkowski floor `\det^{1/(d+1)} = m`.

> ### **315-B. The sign is wrong, and that is the whole story.** Our objective is the AM–GM defect `Δ(v) = \tfrac d2\log_2\|v\|_2^2 - \log_2|N(v)|`. Every lever we built **minimises** it: T1's window, T3's "shortest = flattest", T4's hill-climb, the prize's requirement `|N(D_ε)| ≥ p` at tiny `\|ε\|`. **Factoring needs the opposite.** NFS's relation collection and polynomial selection both want `|N(a-bα)|` *small* for a given size — i.e. **`Δ` as large as possible**. Same functional, opposite extremum. Adjusting the ring cannot change a sign.

---

## 1. The third incarnation, and why it pays nothing

Three problems, one matrix:

| | modulus | root | dimension | what the short vector means |
|---|---|---|---|---|
| the prize | `p ≈ 2^{255}` | `α`, order 256 | 128 | a ternary relation — must **not** exist |
| Ideal Lattice Challenge | `\det ≈ 2^{10d}` | `α`, root of `Φ_n` | `d` | the challenge answer |
| **NFS polynomial selection** | `N` | `m ≈ N^{1/(d+1)}` | `d+1` | a polynomial `f` with `f(m) ≡ 0 \bmod N` and small coefficients |

`experiments/prize_round315_nfs_polyselect_20260818.py` builds it and reduces it:

| `\log_2 N` | `d` | `\log_2 m` | base-`m` `\max|c_i|` | **LLL** `\max|c_i|` | gain | `f(m) ≡ 0`? |
|---|---|---|---|---|---|---|
| 96 | 3 | 23.79 | 23.79 | 23.79 | **0.00** | ✓ |
| 96 | 5 | 15.98 | 15.98 | 15.98 | **0.00** | ✓ |
| 128 | 5 | 21.30 | 21.30 | 21.30 | **0.00** | ✓ |
| 159 | 5 | 26.43 | 26.43 | 26.43 | **0.00** | ✓ |
| 192 | 5 | 32.00 | 32.00 | 32.00 | **0.00** | ✓ |
| 192 | 7 | 23.92 | 23.92 | 23.92 | **0.00** | ✓ |

Every reduced row satisfies `f(m) ≡ 0 \bmod N` — the identification is right. And all three columns
coincide: `λ_1 = \det^{1/(d+1)} = m`, so **T1's floor is *achieved*, in closed form, for free.**

That is the exact opposite of our situation. In the prize the floor `p^{2/h} = 16` is the thing we
must show is **not** achieved, and 108 bits of realizability separate us from knowing. In polynomial
selection the floor is achieved by writing `N` in base `m` — a schoolchild's algorithm. Reduction has
nothing to add, which is precisely why real polynomial selection (Kleinjung; Bai–Bouvier–Kruppa–
Zimmermann) optimises **root properties and skewness**, not coefficient size, and varies the lattice
rather than reducing it. *(Citations flagged, unverified.)*

---

## 2. The structural no-go: every lever is a function of the norm map

T1, T2, T3, T4 are all statements about `N_{K/ℚ}(v)`. Factoring `N` by any of them means solving

> `N_{K/ℚ}(v) = N` for `v ∈ O_K`, in **two inequivalent ways**

— and that *would* factor, cleanly: two elements of norm `N` generate distinct ideals `(v) = 𝔭𝔮`,
`(v') = 𝔭'𝔮'`, and the ideal `\gcd` is an HNF computation, polynomial time, returning an ideal of
norm `p` or `q`. The mathematics is sound. **The obstruction is that solving the norm equation
already needs the answer**, and adjusting `d` walks you along a road that is entirely built:

| degree | the norm form | what solving it actually is | status |
|---|---|---|---|
| `d = 2`, `D < 0` | `a^2 + |D|b^2 = N` | **Cornacchia** — needs `\sqrt{-D} \bmod N`, which needs the factorisation | circular |
| `d = 2`, `D > 0` | `a^2 - Db^2` small | **CFRAC** (Morrison–Brillhart) — *not* circular; it is a real factoring algorithm, `L_N[1/2,\sqrt2]` | known, superseded |
| `d = 2`, forms | two representations `N = a^2+b^2 = c^2+d^2` | **Euler's method** — needs `\sqrt{-1}\bmod N` | circular |
| `d = 5, 6` | `b^{d}f(a/b)` smooth | **NFS**, `L_N[1/3]` | the state of the art |
| `d ≥ 3` general | `N_{K/ℚ}(v) = N` | Simon / Fieker–Jurk–Pohst — **take the factorisation of `N` as input** | circular |
| `d = 128`, `Φ_{256}` | ours | `\|v\|^2 ≥ N^{2/128} = 2^{32}` for a 2048-bit `N`; fold-MITM costs `(2^{20})^{64} = 2^{1280}` | hopeless |

> **The optimum of that road is `d = 5`–`6`, and it is fixed by the anti-flatness tradeoff**: raising
> `d` shrinks the coefficients (`N^{1/(d+1)}`) but the norm `b^df(a/b)` acquires more factors of the
> sieve-region size, so smoothness falls. `L_N[1/3]` is where the two curves cross. **Our toolkit's
> natural home on this road is already occupied, and by construction we optimise the wrong side of
> the tradeoff.**

---

## 3. What actually survives the adjustment

One candidate, honestly ranked, plus what it is up against.

### 3.1 `Δ` as a polynomial-selection objective *(live, untested, strong baseline)*

Polynomial selection scores candidates by **Murphy's E**, an estimate of the expected number of
smooth `F(a,b)` over the sieve region. Its "size" term is an average of `\log|F(a,b)|` over the
region — *an average of a log-norm*, which is exactly the object `Δ` is built from. And **skewness**
— the standard reweighting `(a,b) \to (a/s, bs)` — is a flatness parameter: it equalises the
contributions of the embeddings, which is the AM–GM balancing our `Δ` measures.

So the adjusted proposal is: **score polynomials by `-Δ` (maximised anti-flatness over the sieve
region) and compare against Murphy's E on a fixed corpus.**

Honest assessment of the odds: **low.** Murphy's E has been tuned against real factorisations for
twenty-five years, it already contains the size term, and it also contains the root/`α` term that
`Δ` knows nothing about. The most likely outcome is that `Δ` is a coarser version of half of E. But
the test is cheap and well-defined (CADO-NFS provides both the corpus and the baseline), and a
negative is worth having in writing.

### 3.2 `314-A`, restated in factoring's own terms *(solid, and it is a decomposition, not an attack)*

Round 314 measured: for order `r = 2^e m` with `m` odd, Shor's state has bond dimension exactly `m`.
In factoring's vocabulary that is a statement about the division of labour:

> **Shor = quantum order-finding (the odd part `m` — where all the entanglement is) + classical Miller extraction (the 2-part `2^e` — `\gcd(a^{r/2}\pm1, N)`).**

Miller's 1976 reduction of factoring to computing `φ(N)` is exactly the classical half, and it works
by walking down the 2-part. **Our law says the split of the *work* matches the split of the *period*
exactly** — the free part is the part the classical step already handles. That is a clean structural
statement about a known algorithm. It is not a new one. *(Citation flagged: Miller 1976.)*

### 3.3 Nothing else

`T2` the fold, `T5` the counting law, the character-sum counter and the fold-MITM all need a small
alphabet and a linear relation to collide on. Factoring supplies neither: there is no linear
relation among `N`'s divisors to search for. The one linear-algebra step factoring *does* have —
the `𝔽_2` kernel of the exponent matrix in QS/NFS — is solved in polynomial time by block Lanczos,
so a meet-in-the-middle there is strictly worse.

---

## 4. The graveyard

Routes attempted across rounds 313–315, with the mechanism of death, so none is retried:

| route | dies because |
|---|---|
| de-entangle period finding as FRI de-entangles the code | FRI needs magnitudes (low-degree-ness); the period is in the phases. Recovers Griffiths–Niu, already standard |
| the fold on `ℤ[ζ_n]/(N)` | = Bach–Shallit; needs `Φ_k(p)` smooth, and `Φ_{256}(p) = p^{128}+1` is 131 000 bits |
| class group / Hallgren regulator | genuine quantum factoring, but a **peer** of Shor; we are again the consumer |
| SNFS via `Φ_n(2)` | used since 1988 |
| MITM on binary digits | factoring is not a knapsack — no linear relation to collide on |
| two representations of a norm | sound mathematics, but every degree's norm equation is either circular or is an algorithm that already exists (§2) |
| LLL on the polyselect lattice | base-`m` already achieves `λ_1`; measured gain **0.00 bits** (§1) |
| character-sum counting (R282) | costs `O(N)`; trial division costs `O(\sqrt N)` |
| Coppersmith adjacency | its lattice has no field, no units, no tower — T1–T4 are vacuous on it |

---

## 5. The answer

Adjusting the ring was the right thing to try, and it was tried. The result is that the freedom does
not reach the obstruction:

- **the lattice adjusts perfectly** — it becomes NFS's own polynomial-selection lattice (315-A);
- **the levers do not** — they are all functions of `Δ`, and factoring needs `Δ` maximised where we
  minimise it (315-B);
- **the degrees are all taken** — `d=2` is CFRAC, `d=5,6` is NFS, `d≥3` general is circular, and the
  optimum is already at the crossing point of the very tradeoff `Δ` measures.

> The findings adjust; the **direction** does not. Our campaign is built to prove that a small,
> flat, structured object **does not exist**. Factoring is built to find a large, ragged,
> anti-flat one that **does**. The machinery is the same; we are standing at the other end of it.

---

## Fences

- **315-A is verified** (six parameter sets, every reduced row satisfies `f(m) ≡ 0 \bmod N`, gain
  `0.00` bits). It is a small-`N` experiment (`96`–`192` bits, `d ≤ 7`); the conclusion
  "base-`m` achieves `λ_1`" follows from `\det^{1/(d+1)} = m`, so the measurement confirms an
  argument rather than standing alone.
- **315-B is an observation about signs, not a theorem.** It is a strong heuristic reason no
  adjustment helps; it is not a proof that none can.
- §3.1's proposal has **not been run**. Murphy's E is a tuned twenty-five-year baseline and the
  expected outcome is negative.
- Citations flagged and unverified this round: Kleinjung; Bai–Bouvier–Kruppa–Zimmermann; Murphy;
  Morrison–Brillhart; Cornacchia; Simon; Fieker–Jurk–Pohst; Miller 1976; Bach–Shallit; Hallgren.
- Nothing in rounds 313–315 factors anything, and nothing in them weakens RSA.

**The prize is not proved.** And the adjustment asked for has an answer: the lattice was willing, the
objective was not.
