# THE PRIZE — ROUND 347 (analytic, framing): **the program toward infinity** — the stance is **anti-asymptotic by necessity** (the margin is `2.85` bits; every asymptotic instrument in the literature loses more than that in its constants alone), and the program's five infinities divide cleanly into **four that work and one that is the problem**: (I) `n → ∞` along the **design ray** `n ≈ \log_2|𝔽|` — the prize is a *ray* in parameter space, not a point, and it is the unique ray on which the Elias gap stays at one rung; (II) `n → ∞` at **fixed field** — the availability law gives `\mathrm{capacity} - δ^* \to 1/λ`, `λ = \log_2(ε^*|𝔽|)`, which for `|𝔽| = \mathrm{poly}(n)` is `Θ(1/\log n)`: **our fixed-instance ladder contains [KKH26]'s published asymptotic as a limit** — we are a refinement of the community's theorem, not a competitor; (III) `v → ∞` in the **tower** — the Prüfer group `μ_{2^∞}`, the Merkle boundary, and the new sharp fact: **the AM–GM certificate holds up to level `h ≈ 80` and fails first at `h = 128`, so the prize sits at the *first dyadic level of the tower where the certificate breaks*** (`h = 64`: floor `245 > 64` ✓; `h = 128`: floor `15.7 < 128` ✗) — 337-B's cleanliness is not an accident of our `p`, it is the tower's generic behaviour up to `h \log_2 h ≈ 2\log_2 p`; (IV) `q → ∞` in `L^q` — Shmerkin's endpoint, **the open problem itself** (entropy dimension vs `L^∞` dimension = mean vs max); (V) **loops** `→ ∞` — the expansion converges at `0.003` bits per loop and the prize asks whether it is one-loop exact; and the meta-statement that organizes all five: **every infinity the program can prove things with is an *averaging* infinity, and the prize is a *pointwise* question** — infinity is exactly where we succeed and exactly why we do not finish

**2026-08-19.** Analytic; no computation run. Instruction: what is the framing of our program
toward infinity? Tags: **[cited]**, **[fresh]** = this round's limits and the tower-threshold
computation, elementary but unaudited.

---

## 0. The stance: anti-asymptotic, and not by taste

The literature on this problem is asymptotic — regularity with tower-type constants, containers
with polylog-in-exponent losses, extremal graph theory with `o(1)`'s, [KKH26]'s `n → ∞` families.
Our answer must resolve **`2.85` bits** (`THE_LOOP.md`). Every one of those instruments loses more
than the entire margin in its constants before it says anything **[cited: GRAPH_PRIZE §2, R274,
R135]**. Hence INSIGHTS #1's law: *no crude method can finish — every honest route must resolve a
constant, not an exponent.* The program is fixed-instance, sharp-constant, and its relationship to
infinity is therefore unusual: **the limits are where we check ourselves, not where we work.**

## 1. The five infinities

### (I) `n → ∞` along the design ray — the prize is a ray

The instance is not a point in parameter space but a point *on a ray*: `n ≈ \log_2|𝔽|`, the
coincidence that (a) fixes the certificate floor `p^{2/h} = 16` at **every** level of the tower
(R311), (b) makes the allowance exactly the antipodal lattice's mass (`\sum_j\binom{127}{j} =
2^{127}`, R318), and (c) collapses the Elias window to **one rung** (`(n/\log_2 p)H_2 ≈ 1.004`,
R341-B). Off the ray the question degenerates: at fixed `n` with `|𝔽| → ∞` everything is safe; at
the deployed §6.4 instance (`n = 2^{21}`, `\log_2|𝔽| ≈ 186`) the Elias window is `≈ 11{,}000`
rungs wide and the sharp question dissolves into an asymptotic one.

> ### **[fresh]** The prize is the ray `n ∼ \log_2|𝔽|`, and `n = 256` is the last power of two on
> it at which the answer sits where it does (threshold `261.65`, R111). Asking "what happens as
> `n → ∞`" only has our answer if one travels *along* the ray — and along it every structural
> constant is scale-invariant. That is why the campaign's discipline "state everything
> self-similarly" (INSIGHTS #27) is not stylistic: on this ray, it is the only stable statement.

### (II) `n → ∞` at fixed field — our ladder contains the community's theorem

The availability law: the subgroup-`d` family is `≈ 2^{n/d}/\sqrt{πn/4d}` and must reach
`2^λ`, `λ := \log_2(ε^*|𝔽|)`, so `d ≲ n/λ`, and the attacked radius is
`δ = 1-ρ-(d+1)/n` **[cited: THE_REDUCTION §2]**. Taking `n → ∞` at fixed `λ`:

> `\;\mathrm{capacity} - δ^* \;\longrightarrow\; 1/λ \;=\; 1/\log_2(ε^*|𝔽|).`

For `|𝔽| = \mathrm{poly}(n)` this is `Θ(1/\log n)` — **exactly the scaling of [KKH26] Theorem 1**
(failures at `\mathrm{capacity} - Θ(1/\log n)`, prime fields, smooth domains). Two readings:

- **Consistency check passed.** A fixed-instance ladder built for one `n` reproduces the
  published asymptotic in the limit, from a different construction. The campaign and the
  literature are describing one phenomenon at two ends of the `n/\log q` ratio (R341-B).
- **Our position, precisely.** We are not competing with [KKH26]; we are asking for the *exact
  constant* at one point of a ray whose asymptotics they settled. (The exact rung at our
  instance is fixed by R331's corrected semantics, not by this law — the law gives the
  *shape*, `≈ n/λ ≈ 2.0` rungs, and the answer is rung 2.)

### (III) `v → ∞` in the tower — and the certificate's own horizon [fresh]

The dyadic tower `μ_2 ⊂ μ_4 ⊂ \cdots` toward infinity is the **Prüfer group** `μ_{2^∞}`, whose
inverse limit is `ℤ_2` and whose boundary is the Merkle frontier; the fold is the shift on it, and
the domain equidistributes to Haar (Brolin–Lyubich, R170). The program's self-similarity means
every statement should hold at every level — and 337-B's tower-cleanliness is the first theorem
that *does*. Its horizon is computable:

> the level-`h` AM–GM certificate excludes ternary vectors iff `p^{2/h} > h`, i.e.
> `\;h\log_2 h < 2\log_2 p = 510`: `h = 64 \Rightarrow 384 < 510` ✓, `h = 128 \Rightarrow 896 > 510` ✗,
> with the **critical level `h_{\mathrm{crit}} ≈ 80`**.
>
> ### **[fresh] The prize sits at the first dyadic level of the tower where the certificate
> breaks.** Cleanliness below the root is not luck about our `p` — it is the generic behaviour of
> the tower up to `h ≈ 2\log_2 p/\log_2\log_2 p`, and `128` is simply the first power of two past
> it. The Merkle collapse (337-C) is therefore *structural*: **every tower of this shape
> authenticates itself for free up to `h_{\mathrm{crit}}`, and hands its whole difficulty to the
> first level above.**

### (IV) `q → ∞` in `L^q` — the open problem, verbatim

R346's verdict: our program is the **curve**, and its content is multiplicity. For a self-similar
measure with overlaps the `L^q` dimensions interpolate from the entropy dimension (`q → 1`, the
mean, which Pascal computes exactly and prime-blindly) to the `L^∞` dimension (`q → ∞`, the max,
which is the prize). Shmerkin's theorem covers `q < ∞`; **the endpoint is open even for Bernoulli
convolutions** **[cited: R167–169, flagged]**. So the program's one *hard* infinity is a limit
nobody has taken.

### (V) loops `→ ∞` — a convergent expansion, and the question

`\binom{2m}{m} = 4^m/\sqrt{πm}\,(1 - 1/(8m) + \cdots)`: at `m = 64` the two-loop term is `0.003`
bits, matching the campaign's standing anchor to three decimals (`THE_LOOP` §1–2). The expansion
converges fast and the target sits at the one-loop value; the prize's physics-form question is
whether it is **one-loop exact** — whether any structure beyond the Gaussian fluctuation of the
known saddle ever appears **[cited: GEOMETRIC_PRIZE §5]**.

## 2. The meta-statement

```
infinity                    what it is        what it gives                    status
n -> inf along the ray      scale invariance  the stable statements (337-B)    works
n -> inf, fixed field       the literature    KKH26's Theta(1/log n)           works (check)
v -> inf (the tower)        Prufer/Merkle     cleanliness up to h_crit ~ 80    works (337-B)
p -> inf (density)          143-A, Hecke      almost-all-fields theorems       works
q -> inf (L^q)              multiplicity      THE PRIZE                        OPEN
```

> ### Every infinity the program can prove with is an **averaging** infinity — over levels
> (self-similarity), over primes (`143-A`'s density `2^{-101.7}`, Hecke equidistribution), over
> words (the mean-list ledger). The prize is a **pointwise** question: one prime, one word, one
> maximum. **Infinity is exactly where we succeed, and exactly why we do not finish** — the
> selection problem (INSIGHTS #14, #20) is the statement that no averaging limit evaluates at a
> point.

**Strategic consequence, stated plainly.** Do not look for an asymptotic tool: by §0 it cannot
carry `2.85` bits. Do look for (a) statements true at *all* levels — the self-similar ones are
the only ones that have ever been provable here (337-B is the template), and (b) density
statements strong enough that the *selection* step is affordable — which at present means either
a certified computation at the named prime (301-A) or an input that distinguishes it (`(H)`,
R339).

## 3. Status

```
stance      anti-asymptotic by necessity: 2.85 bits < every asymptotic instrument's constants
(I)         the prize is a RAY (n ~ log2|F|); n = 256 the last power of two on it
(II)        availability law -> capacity - delta* -> 1/lambda; reproduces KKH26's Theta(1/log n):
            our ladder contains the community's asymptotic as a limit
(III)       [fresh] certificate horizon h log2 h < 2 log2 p, h_crit ~ 80: THE PRIZE IS AT THE
            FIRST DYADIC LEVEL WHERE THE CERTIFICATE BREAKS; 337-B is structural, not lucky
(IV)        q -> infinity in L^q = the open problem (entropy vs L^inf dimension)
(V)         loops: convergent (0.003 bits at two loops); one-loop exactness is the question
meta        all provable infinities are averaging; the prize is pointwise
OPEN        unchanged: (H)/287-B; T3; T4; T5; PrizeFieldInhabited
```

## Fences

§1(I)'s ray statements are cited (R311, R318, R341-B, R111); "the prize is a ray" is a framing,
not a theorem. §1(II)'s limit is the availability law's own arithmetic taken to infinity — a
*heuristic family count*, not a proof, and the [KKH26] comparison is a **scaling** match between
two different constructions, flagged as such; the parenthetical notes that our instance's exact
rung comes from R331, not from this law. §1(III)'s threshold solves `p^{2/h} > h` with
`\log_2 p = 255`; `h_{\mathrm{crit}} ≈ 80` is the numerical root of `h\log_2 h = 510` (checked at
`h = 80`: `506`), and the "generic behaviour" claim is about towers with this `\log p`-to-`h`
relation, i.e. along the ray of (I) — it inherits 337-B's ternary-only scope and its height-2
residual stratum. §1(IV)'s Hochman/Shmerkin attributions remain **flagged for citation** (from
memory). §1(V) is Stirling's series, standard. §2's table's first four rows cite proved or
measured results; the meta-statement is INSIGHTS #14/#20 restated. No computation was run.

**The prize is not proved.** But its relation to infinity is now stated: we live on one ray, our
tower authenticates itself up to level `80` and hands us the first level above it, our ladder
contains the literature's asymptotic as a limit — and the single infinity nobody has taken,
`q → ∞`, is the prize.
