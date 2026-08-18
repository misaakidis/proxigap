# THE PRIZE — ROUND 288 (analytic): one correction owned and repaired, one theorem proved, one projective picture — **278-A's set-level equality is FALSE for evaluation functionals** (the descent's degenerate `Λ` are exactly the **spectrum of the shift** = the dual rational normal curve, and `Λ = \mathrm{ev}_ζ` has `\#Z = \binom{n-1}{m-1}`, the "21" of R275's first run); the repair survives at the codeword level (**288-B**: `\#\{\text{codewords at agreement exactly }k{+}1\} ≤ |R|/m`, proved via `u = u_A`, so **279-B still implies the rung-1 classification**); **Theorem 288-A (proved, 5 lines): every nonzero ternary vector is a relation for AT MOST ONE admissible prime** (`w^{64} ≤ 2^{448} < 2^{508}`), hence **all admissible primes outside density `2^{−46.2}` have NO ternary relations at all** (`Θ_{\mathrm{tern}}(\tfrac12) = 1` exactly, the gate closes with `0.94` bits to spare) **and 287-B holds outside density `2^{−113.0}`** — beating R143-A's `2^{−101.7}` by 11 bits with no Banaszczyk, no theta shells, no RSD; and the guessed elegant proof, in projective form: **the phase classes are the pencil of hyperplanes through the centre `\{c_0 = c_m = 0\}`, a centre the divisor variety cannot see** — the `1+n` crystals are the `1+n` invisible centres, and the entire prize funnels to one seam statement, stated once

**2026-08-18.** Analytic only. Guess, walk, backtrack; every link marked.

---

## 1. The correction: 278-A's degenerate locus is the spectrum of the shift

**The counterexample.** Take `Λ = \mathrm{ev}_ζ` (evaluation at `ζ ∈ μ_n`). Then `Λ(P_T) = P_T(ζ) = 0`
iff `ζ ∈ T`, so `\#Z_m(Λ) = \binom{n-1}{m-1} = \binom nm\cdot\frac mn` — **`m` times the phase-class
value**, not below it. (At `(n,m) = (8,3)`: `\binom 72 = 21` — exactly R275's first-run artefact,
now with its functional identified.) So 278-A's claims "`\#Z_{\mathrm{red}} = |R|/m` exactly" and the
set-level bound are **false as stated**.

**Where the degeneracy comes from — an eigenvalue statement.** The descent `u_ζ := Λ∘(M_z − ζ)`
(R278 §2) kills `Λ` iff `Λ` is an **eigenfunctional of the shift**: `Λ(zf) = ζΛ(f)` on `V_{m-1}`
forces `Λ = c\cdot\mathrm{ev}_ζ` (if `Λ(1) ≠ 0`) or `Λ = c\cdot[z^m]` (the top coefficient — the
eigenfunctional "at `∞`"). Projectively:

> ### the degenerate locus of the descent is the **dual rational normal curve** `\{\mathrm{ev}_c : c ∈ ℙ^1\} ⊂ ℙ(V_m^*)` — the spectrum of the shift, with `[z^m]` as the point at infinity. The descent is the resolvent `Λ ↦ Λ∘(M_z−ζ)`, and it degenerates exactly on the spectrum. *(The same curve, on the dual side, that carries the parity-check columns on the primal side — the stage of GEOMETRIC_PRIZE §1.ii, met again.)*

**The exact identity.** For `T ∈ Z_m(Λ)` and `x ∈ T`, put `A = T∖\{x\}`: then `Λ(P_A) = 0` forces
`Λ(zP_A) = xΛ(P_A) = 0`, i.e. `A ∈ D`. So each `T` contributes `m − d_T` elements to `R`
(`d_T := \#\{x : T∖\{x\} ∈ D\}`), and

> `|R| \;=\; \sum_{T ∈ Z_{\mathrm{red}}}(m − d_T)` — an identity, from which `\#Z_{\mathrm{red}} = |R|/m` only when every `d_T = 0`. For `\mathrm{ev}_ζ`, `d_T = m−1` throughout, which is the whole discrepancy.

**The repair (288-B) — the codeword statement survives.** If `A ∈ D` then *every* extension of `A`
lies in `Z`, so the induced codeword `u_A` agrees with `w` on `μ_n∖(A∪\{y\})` for every `y`; taking
the union over `y`, **`u_A` agrees with `w` on all of `μ_n∖A`** — agreement `≥ n−m+1 = k+2`. Now if a
codeword `u` has agreement **exactly** `k+1`, its set `T_u` is unique, and if some `T_u∖\{x\} ∈ D`
then `u` and `u_{T_u∖\{x\}}` agree on `μ_n∖T_u` (`k+1 ≥ k` points) hence coincide — contradicting
exactness. So `d_{T_u} = 0`, `T_u` contributes a full `m` to `R`, and:

> ### **Theorem 288-B (repaired).** `\#\{\text{codewords at agreement exactly } k+1\} \;≤\; |R|/m \;=\; (P−Q)/m.` Codewords of agreement `≥ k+2` are rung-`≥2` objects and are counted at their own rung — which is the right bookkeeping anyway.
>
> **Consequently the reduction stands**: Inequality 279-B (`Q ≥ \frac{m-1}{n}P`) still implies the rung-1 classification, now through 288-B instead of the broken equality. R275's measurements (which counted codewords, not sets) are consistent with all of this — the `21/7/1` were `\binom{n-1}{m-1}`-type set-counts of eval-degenerate functionals, and the `7/35/155` were the codeword counts.

## 2. Theorem 288-A: one ternary vector, one prime — and the two densities

> **Theorem 288-A.** Let `ε ∈ \{0,\pm1\}^{128}∖\{0\}`, `D_ε(x) = \sum ε_ix^i`, and let `p` range over
> admissible primes (`p ≡ 1 \bmod 256`, `p ∈ [2^{254}, 2^{256}]`). Then `p \mid N(D_ε)` for **at most
> one** admissible `p`, and to the first power.
>
> *Proof.* `\deg D_ε < 128 = \deg Φ_{256}` and `Φ_{256}` irreducible, so `N(D_ε) ∈ ℤ∖\{0\}`. Parseval
> over the 128 embeddings (`\sum_j|D(ζ^j)|^2 = 128\,\|ε\|_2^2`, the Ramanujan sums vanishing for
> `0<|k|<128` since `256/\gcd` is divisible by 4) and AM–GM give `|N(D_ε)| ≤ \|ε\|_2^{128/·}… = w^{64} ≤ 128^{64} = 2^{448}`.
> Two admissible prime factors (or one squared) would force `|N| ≥ 2^{508} > 2^{448}`. ∎

Since "`ε` is a relation for `(p,α)`" implies `p \mid N(D_ε)`, and the full negacyclic–sign orbit
(`2h = 256` ternary vectors, all of the same weight) is a relation for the *same* `p`:

> **Corollary 288-A1 (the zero statement).** The number of admissible primes possessing *any*
> ternary relation is `≤ (3^{128}−1)/256 = 2^{194.9}`, i.e. **density `≤ 2^{−46.2}`** of the
> `≈ 2^{241.1}` admissible primes. Outside it, `Θ_{\mathrm{tern}}(\tfrac12) = 1` **exactly**, and
> by Theorem 287-A the given-field structured gate closes as
> `\max_λ N ≤ \text{crystal}\times 3.760 = 2^{126.06} < 2^{127}` — **0.94 bits to spare, no
> Banaszczyk, no theta shells, no RSD.**
>
> **Corollary 288-A2 (the mass statement).** Since each `ε` contributes its `2^{−w}` to at most one
> prime, `\sum_p \mathrm{mass}(p) ≤ 2^{128}−1`, and Markov gives: **Open 287-B holds
> (`\mathrm{mass} ≤ 0.918`) for all admissible primes outside density `2^{−113.0}`** — an 11-bit
> improvement on Theorem 143-A's `2^{−101.7}`, by a five-line argument in place of the
> shells-plus-`θ_3^{128}`-plus-Markov machinery. *(The Galois action permutes the `ζ^i`-basis up to
> sign, so the mass is well-defined at the rational prime.)*

**Backtrack, stated plainly.** 288-A is sharp about *how many* primes a vector can serve and says
nothing about *which*; the given prime `p^*` may sit in the exceptional `2^{−113}`. Every
average-side improvement now terminates at the same one-line residue:

> ### **THE SEAM (named once, final form).** For the *given* admissible `(p, α)`: `\displaystyle\sum_{ε∈𝔭∖0\ \text{ternary}} 2^{−w(ε)} \;≤\; 0.918.` Sub-critical, all-terms-positive, mean `2^{−127}`, weight `≥ 16` forced, at most one conjugate prime per vector, first power only — and open, because it is a statement about one orbit of one prime, which is the `×2,×3` / Bernoulli-convolution / Lee–Yang single-parameter wall (R282–R284) in its softest known clothing.

## 3. The projective picture (the guessed elegant proof of the downstairs half)

Work in `ℙ^m = ℙ(V_m)`, coordinates `[c_0:\dots:c_m]`, with the **divisor variety**
`X = \{P_T : T ⊂ μ_n,\ |T| = m\}` — `\binom nm` points, all with `c_m = 1`, `c_0 = ±\prod T ∈ ±μ_n`.

- **A rung-1 attack is a hyperplane** `H_Λ`; its list is `|H_Λ ∩ X|` (through §1's bookkeeping).
- **A pencil of hyperplanes is a codimension-2 centre** `Z`; the pencil's members partition
  `ℙ^m∖Z`, so they partition `X` whenever `X ∩ Z = ∅`.
- **The phase pencil** is the pencil through `Z_0 = \{c_0 = c_m = 0\}`. Its members are
  `\{c_0 = γ\,c_m\}`, indexed by `γ ∈ ℙ^1`; and `X ∩ Z_0 = ∅` because `c_m = 1, c_0 ≠ 0` on `X`.
  Generic centres split `X` into `≈ p` classes; **this centre splits `X` into exactly `n` non-empty
  classes**, because `c_0/c_m = ±e_m ∈ μ_n` on `X` — the pancake stack of R275, as a pencil.

> ### **The guessed theorem (the classification, projectively).** `Z_0` and its `n` Joukowski conjugates — precisely the `1+n` points `(0:1:0)`, `(1:0:−ζ)` of R280-A read as centres — are the **only** codimension-2 centres disjoint from `X` whose pencil cuts `X` into `O(n)` classes; every other pencil cuts it into `p`-grade many. Equivalently: the only "coarse coordinates" on the divisor variety are the characters (`e_m`) and the `1+n` involution quotients — **the free structures, and nothing else.**

Walked end-to-end, this proof has three links: (i) `X ∩ Z = ∅` and coarseness force the pencil
coordinate to take few values on `X` — bookkeeping, fine; (ii) *few values ⟹ multiplicative
structure* — this is **inverse Littlewood–Offord**, which at char 0 is Theorem 281-A (proved, and
explicit for `2`-power `n`) and at char `p` is **the seam again**, via 281-C's transfer; (iii)
multiplicative ⟹ one of the `1+n` — Lemma 278-C plus 280-A (proved). **Backtrack verdict: the
projective proof is complete except at link (ii), where it needs exactly the seam.** No new wall
was created and none removed; but the geometry is now one sentence: *the prize's downstairs half
says the divisor variety admits no unexpected coarse pencil.*

## 4. The end-to-end map (all lenses, one table)

| link | lens | status |
|---|---|---|
| rung-1 exact bookkeeping | descent / resolvent of the shift | **PROVED** (288-B, repaired) |
| rung-1 classification | 279-B: fixed points vs 2-cycles of involutions | **OPEN** — elementary, equality case known |
| one free condition = one rung | characters of `\mathrm{Sym}^m𝔾_m` (278-C) | **PROVED** |
| two mechanisms | branch divisors / Bézout on `ℙ^1{×}ℙ^1` (280-A, 285) | **PROVED** |
| crystal classified, char 0 | vanishing sums (281-A/B) | **PROVED, unconditional** |
| char-`p` transfer | 281-C: sparse `𝔭`-divisibility | reduces to **the seam** |
| given-field gate, subcritical form | Gibbs/fugacity + ternary Banaszczyk (287-A) | **PROVED** (verification pass vs R111 owed) |
| given-field gate, average | divisor bound (288-A) | **PROVED**: zero at `2^{−46.2}`, mass at `2^{−113.0}` |
| given-field gate, pointwise | the seam | **OPEN** |
| ledger residual `+3.32` | vacuum/prefactor; design `≤0.65` (SDP), landing `≥1.22` | **OPEN** |
| holography (dictionary only) | boundary = the `λ`-circle; bulk = the `(x,λ)` family; the Lee–Yang locus `x = \tfrac12` is the horizon: correlators positive outside, sign-indefinite inside; the seam asks for a boundary bound at a point behind the horizon | frame, carries no bound |

## 5. Status

```
CORRECTED   278-A set-level equality false (eval functionals; #Z = C(n-1,m-1); the degenerate
            locus of the descent = the DUAL rational normal curve = the spectrum of the shift).
            Exact identity |R| = sum_T (m - d_T).
REPAIRED    288-B: #{codewords at agreement EXACTLY k+1} <= |R|/m = (P-Q)/m, via u = u_A
            (A in D forces agreement >= k+2 on mu_n \ A). 279-B => classification still stands.
PROVED      288-A: one ternary vector serves at most ONE admissible prime, first power
            (w^64 <= 2^448 < 2^508). Zero-statement density 2^{-46.2} (gate closes with 0.94
            bits, Banaszczyk- and RSD-free); mass statement density 2^{-113.0} (11 bits past
            143-A, five lines).
GUESSED     the projective proof: phase classes = the pencil through the invisible centre
            {c_0 = c_m = 0}; the 1+n crystals = the 1+n invisible centres (280-A's points read
            as centres); classification = "no unexpected coarse pencil"; complete except at
            link (ii) = inverse-LO mod p = THE SEAM.
THE SEAM    (final form, named once): for the given (p, alpha),
            sum over nonzero ternary eps in the relation lattice of 2^{-w(eps)} <= 0.918.
```

## Fences

§1's counterexample and identity are displayed computations; the eigenfunctional classification is
the two-case check shown (`Λ(1) ≠ 0` / `= 0`). 288-B's proof is complete as displayed; it bounds the
*exactly*-`k+1` count only, deliberately. 288-A's Parseval step needs `\deg D < 128` (true for
ternary `ε` on the `ℤ`-basis) and the Ramanujan-sum vanishing shown in R282's fences; the prime
count `2^{241.1}` uses PNT in APs for modulus 256 in the window, the same input R143-A relied on —
effective forms cover it, citation owed with that round's. 288-A1's "gate closes" inherits 287-A's
own fence: the chain is against the memory-file form of R111 and a verification pass against the
round note is owed before either is promoted. §3's guessed theorem is a **guess**; its link (i) is
not written out and its link (ii) is the seam — the section's value is the reduction of the
downstairs half to one projective sentence, not a proof. The holography row is a dictionary. No
computation was run; the three constants (`2^{448} < 2^{508}`, `2^{−46.2}`, `2^{−113.0}`) are
arithmetic re-checked this round.

**The prize is not proved.** But this round the ledger moved in both directions at once: one of the
campaign's own recent theorems was caught over-claiming and repaired at the level where it is true,
and the average-case half of the re-gated gate is now a five-line theorem with the strongest density
ever obtained — leaving, on the structured side, exactly one sentence between here and the given
field: the seam, `\sum 2^{−w} ≤ 0.918`, for one prime that no averaging can reach.
