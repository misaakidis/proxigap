# THE PRIZE — ROUND 216 (analytic): **Theorem 216-A** (`G_K` is the residue of `P_K` modulo the crystal band — the gate is a band-residue statement), **Theorem 216-B** (co-planted exotics all lie in one codim-16 space: the gate becomes a **soft self-similar instance of the original problem**, sixty bits softer at sixteen times the codimension), and the final downstairs form: **a concentration gate on a deterministic incidence count**

**2026-08-17.** Attacking the gcd gate. It resolves into the campaign's own problem, softened —
plus one exact structural identification.

## 1. Theorem 216-A (proved) — `G_K` is the crystal-band residue

The map `P ↦ G_P` (`G = k₀ + y₀k₁` for fixed `y₀`) is **linear** with kernel
`{k₀ = −y₀k₁} = (x−y₀)·(\text{even polynomials})` — **exactly the crystal band of R172**. So

> ### `G_K` = the class of `P_K` in the 32-dimensional quotient by the crystal band,
> and the product identity `2w·G_K(w²) = (w+y₀)P_K(w) + (w−y₀)P_K(−w)` shows `G_K`'s roots are
> precisely the squares where `K`'s `g`-profile matches the marked point's — the fiber
> condition, the planting law (215-B), and R172's criterion are all the *same* band-residue
> statement. ∎

## 2. Theorem 216-B (proved) — co-planting is codim-16 membership

If `t` exotics are co-planted in one budget-critical fiber, all their `G`-polynomials vanish on
the fixed node-square set `S` (`|S| = 16`), i.e. **all their `P_K` lie in the single explicit
codimension-16 space** `𝔅(y₀, S) = (\text{crystal band}) + S(u)·(\text{deg} ≤ 15)`-lifted. Hence

> ### `#exotics per fiber ≤ N_{16} := \max_{y₀, S} \#\{±\text{-free split } K : P_K ∈ 𝔅(y₀,S)\}`, and the budget needs only **`N_{16} ≤ 2^{66}`**. ∎

**The self-similarity.** `𝔅` is a linear condition of codimension 16 on the split locus — the
*original incidence problem* (R172 §4: split points in a prescribed subspace), at sixteen times
the crystal's codimension and with a target **sixty bits softer** (`2^{66}` against the sharp
question's `2^{125}` at codim 1). The downstairs residue's terminal form is the problem itself,
sixteen levels deeper and enormously relaxed — the cleanest possible expression of the
campaign's recurring self-similarity.

## 3. The counting landscape (why this is the right final form)

- **Pair-witness unions fail**: there are `≈ 2^{374}` skeleton pairs — no per-pair subresultant
  union can beat `2^{241}` primes. (Recorded so the failed route is priced.)
- **The incidence count is deterministic**: for *every* `p`,
  `Σ_S N(y₀,S) = #\{(K, S) : S ⊆ \text{roots}(G_K)\} ≤ #K·C(31,16) ≤ 2^{187}·2^{27} = 2^{214}` —
  no probability, no heights. The residue is thus a **concentration statement**:

> ### **The concentration gate.** No single 16-point set `S` captures more than `2^{66}` of the `2^{214}` deterministic `(K,S)`-incidences — equivalently `N_{16} ≤ 2^{66}`, i.e. the incidence mass spreads over at least `2^{148}` of the available `S`-sets at the top.

Structure in its favour, each item proved or immediate: the all-paired `K` (which would give
`G = 0`, every `S` dividing) are excluded by `±`-freeness; negation pairs never share an `S`
(215-C); and a `K` contributes to only `C(#roots(G_K), 16) ≤ 2^{27}` sets — concentration would
require `2^{39}`-fold many *distinct, far-apart, `±`-free* configurations to align their
band-residues on one 16-set, against the mean-one heuristic of `≈ 0` and a measured landscape
(R176/R192) in which exotic alignment never exceeded single digits.

## 4. Status

```
DOWNSTAIRS:  twenty-three proved links → [the concentration gate: N₁₆ ≤ 2^{66}]
             → 183 → sharp list bound with one loop
UPSTAIRS:    unchanged (given field closes Hecke-typically; uniform at the knife edge)
```

Residue trajectory, final segment: gcd gate (R215) → **concentration gate** (R216) — from a
sharp statement about two polynomials to a soft statement about `2^{214}` incidences with
`2^{148}` of spreading room. Every reduction in the twenty-three-link chain is proved; the gate
is the one open item, and it is the original problem sixty bits below its own difficulty.

## Fences

216-A/B are complete proofs (linear algebra + the product identity; the co-planting implication
is 215-B applied `t`-fold). §3's deterministic count is exact; the concentration gate is
**open** — the "structure in its favour" items are proved but do not sum to a proof, and the
mean-one heuristic is (as always in this campaign) inadmissible as evidence. The `2^{66}` budget
figure inherits R214's corrected constants at grade precision. **No bound moved. The prize is
not proved — one concentration gate downstairs, one unit-theta evaluation upstairs.**
