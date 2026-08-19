# THE PRIZE — ROUND 378 (analytic; the places and the ascent from the horizon): **"archimedean" was never a third geometry — it *is* the Euclidean face; the program has exactly three places (`2` = ultrametric tree, `∞` = Euclidean crystal, `p` = the evaluation), every object casts one shadow per place; the images are *derived one level deeper* in the tree, *read one coordinate above* the family, *valued* at the `p`-place, and *bounded* at the `∞`-place; and the whole ladder is the jet expansion of the horizon configuration — at rung `0` everything is clear because the `0`-jet is an identity (max `=` mean, the graph edgeless), and ascending one rung is taking one more contact derivative** — **(378-A)** the number field `ℚ(ζ_n)` has three relevant places, and they are the campaign's three geometries: the `2`-adic place (`𝔮`, the tree/ultrametric — kissing `0`, exactness), the **archimedean place = the Minkowski/Euclidean embedding** `ι : ℤ[ζ] → ℂ^{n/2} ≅ ℝ^n` (the crystal `ι(𝔭)`, theta, kissing numbers, 377-B's half-line, the norm windows — one face, two names), and the `p`-adic place at the named prime (where the challenges are evaluated); **(378-B, the answer to "above or below")** for the rung-`a` binomial line: the family is the rung-`(a-1)` locus, the certificate is **the next jet coordinate read on it**; at the dyadic rungs the computation **descends one level**: the image at rung `2^h` is parametrized by the ternary cube of dimension `n/2^{h+1}` — *the next level's object* (rung `1`: family at level `0`, image the level-`1` cube `\{-1,0,1\}^{n/2}`; rung `2`: family the level-`1` crystal, image the level-`2` cube `\{-1,0,1\}^{n/4}`) — so: **derived one level below, read one coordinate above, valued at `p`, bounded at `∞`, exact at `2`**; **(378-C, from the horizon)** at rung `0` (`s = κ`, the interpolation radius) the syndrome is empty and everything is an identity: every window interpolates every word, the count is `\binom{n}{κ}` for every word and every syndrome — **max `=` mean (H1), the word invisible, the conflict graph edgeless: the initial configuration**; the rung is the **order of contact** with this configuration (R289: descent `=` finite differences), the address vector is the **`a`-jet** of the word along the window, the family is the **zero-jet locus**, the certificate map is the **first non-prescribed jet coordinate**, and each ascent differentiates once more — the entire challenge landscape is the Taylor expansion of the horizon, with the three places dividing the labour: the tree computes jets exactly on its stratum, the Euclidean face bounds them (half-lines, norms, theta), the `p`-place evaluates them

**2026-08-19.** Analytic; no computation. Answers: why "archimedean" (it is the Euclidean face,
renamed); where images live (one level deeper, one coordinate above, at `p`, bounded at `∞`);
and rebuilds the ladder from rung `0`. Sources: R289–R291 (H1, contact order), R336 (two primes
+ the embedding), R364–366, 374–377, paper §§10–14.

---

## 1. 378-A — three places, three shadows, no fourth geometry

| place of `ℚ(ζ_n)` | the geometry | what lives there | what it contributes |
|---|---|---|---|
| `v = 2` (`𝔮 = (1-ζ)`) | ultrametric tree | cells, boundary tower, fold/FFT circuit | **exactness**: kissing `0`, unique lift, the ladder's strata |
| `v = ∞` (the `n/2` complex embeddings — **the Minkowski/Euclidean embedding**) | Euclidean space `ℝ^n` | the crystal `ι(𝔭)`, theta, kissing numbers, norm windows (335-C/374-C), **377-B's half-lines** | **bounds**: cancellation about centres of gravity, `\|N(\cdot)\|` windows, shell masses |
| `v = p` (the named split prime) | the challenge line `𝔽_p` | the evaluated addresses, the bad-`γ` sets, the capacities | **the question**: value equidistribution and its exemptions |

"Archimedean" in 377-B named the middle column — the same face where the crystal and every
kissing number of the campaign have always lived. There was never a third geometry: complex
conjugation is an isometry of the Euclidean embedding, and the half-line theorem says the middle
jet occupies a **half-dimensional slice of the Euclidean face**, per product class. Each object
of the program casts one shadow per place; each theorem lives at the place where its
cancellation happens; K5 is precisely the question of how faithfully the `p`-shadow reflects the
other two.

## 2. 378-B — where the images live: the four prepositions

For the rung-`a` binomial line, with the ladder's own dimensions as the proof:

| rung `a` | family (locus) | image (parametrized by) | image dimension |
|---|---|---|---|
| `1` | all `s`-sets — level `0` | pair-free cores — **level `1`** | ternary cube `\{-1,0,1\}^{n/2}` |
| `2` | the antipodal crystal — level `1` | quotient cores — **level `2`** | ternary cube `\{-1,0,1\}^{n/4}` |
| `2^h` | cell-closed at height `h` | quotient cores — **level `h{+}1`** | `\{-1,0,1\}^{n/2^{h+1}}` |

> ### The image is always **the next level's object**: *derived one level below* (deeper in the tree — the quotient's cores), *read one coordinate above* the family (the next jet), *valued at the `p`-place* (torsion cosets on the challenge line, 364-B), *bounded at the `∞`-place* (half-lines, norm windows), *exact at the `2`-place* (the strata). The peeling recursion says the same of the sporadics: their ledger is also indexed one level below — family and image descend together, one reading conditions, the other reading values.

## 3. 378-C — the ascent from the horizon

**Rung `0` — the initial configuration.** `s = κ`: the syndrome space is `0`-dimensional. Every
window interpolates every word; the window count is `\binom nκ` for *every* word and every
syndrome — **max `=` mean as an identity** (H1; R289–R291), the word invisible, the certificate
map nowhere defined (everything correlated), the conflict graph **edgeless**: a perfect packing,
the strong antichain of decoding supports. Everything is clear because there is nothing yet to
measure: the `0`-jet of every word along every window is the same.

**Ascending.** One rung up adds one syndrome coordinate — by 376-A, one Fourier coefficient of
the indicator; by R289, one order of **contact** with the horizon configuration. Inductively:

> ### the address vector at rung `a` is the **`a`-jet** of the word along the window; the family is the **zero-jet locus** (contact of order `a` with the initial configuration); the certificate map reads the **first non-prescribed jet coordinate**; and the capacities ask how much mass the Taylor expansion of the horizon retains at each order. Rung `1` is the first derivative (the full spectrum coordinate `p_1 = \widehat{\mathbf 1}_S(1)`, total certificate map, the `2^{201.87}` census); rung `2` is the second (the answer point); Johnson (`a = 53`) is the order at which pair-collision counting changes sign; capacity (`a → κ`) is where the expansion exhausts the code.

The division of labour along the ascent: the **tree** supplies the exact strata of each jet
locus (availability: only power-of-two orders have cell-closed contact); the **Euclidean face**
bounds each jet (377-B: the middle jet is real after half-phase twist; 335-C/374-C: jet
collisions at `p` obey norm windows); the **`p`-place** evaluates. The horizon is where all
three shadows coincide trivially — and every open item of the ledger is a statement about how
far up the expansion the coincidence can be forced to persist.

## 4. Status

```
378-A  three places = the three geometries; archimedean = Euclidean (one face, two names);
       377-B re-fenced as a Euclidean statement (clarification notice added to R377).
378-B  images: derived one level BELOW, read one coordinate ABOVE, valued at p, bounded
       at infinity, exact at 2 -- with the ladder's dimensions as proof.
378-C  the ladder is the jet expansion of the horizon: rung = contact order, family =
       zero-jet locus, certificate = next jet, H1 = the identity that makes rung 0 clear.
OPEN   unchanged; located: the safety lemma asks that the p-shadow of the order-2 jet
       image not exceed its Euclidean and tree shadows by more than 2.2-2.85 bits.
```

## Fences

378 is a framing round: it proves nothing new and corrects one word (377's "archimedean" fence,
now explicitly the Euclidean face — notice added there). The jet language is R289's contact
order made explicit through 376-A's spectrum identification; "jet" is used in the elementary
sense (leading coefficients of the interpolant), no differential geometry is invoked. H1 is
cited (R289–R291), not re-proved. The four prepositions of 378-B summarize proved statements
(the ladder's dimensions, 364-B, 377-B, the strata); they add no new bound. No experiments run.

**The prize is not proved.** But the geography is now exact: three places, one initial
configuration, and a Taylor expansion whose order-two coefficient — evaluated at one prime,
bounded at infinity, stratified at two — is the entire remaining question.
