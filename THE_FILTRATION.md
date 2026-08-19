# THE FILTRATION
### `ε_pg ≤ ε_ca ≤ ε_mca` and rungs `0, 1, 2` are one matrix: the three errors are three questions about two strata, and the rungs are when the strata are born
**2026-08-19.** Synthesis of R331 (rank strata), R361-A/D (pencil realization, Wronskian), R364–R369
(equivariance, closed forms, the tree, the peeling), `terminal-lean/TerminalLean/MCA.lean`, and
[ABF26] §1/§4/§6. One new result (§2's pigeonhole collapse `ε_{\rm pg} = ε_{\rm ca}` at the prize) is
proved here.

---

## 1. The matrix

Threshold `s_0 = k + a` (rung `a`), a set `S` with `|S| = s_0`, a line `\{f_1 + γf_2\}`. Let
`R_S(f) ∈ 𝔽^a` be the **residue**: the coefficients in degrees `k, …, s_0-1` of the interpolant of
`f|_S` — the obstruction to `f` agreeing with a codeword on `S` (`R_S(f) = 0` iff it does). The
**window matrix** is

> `\;W_S = \bigl[\,R_S(f_1)\ \big|\ R_S(f_2)\,\bigr] ∈ 𝔽^{a×2},\qquad γ \text{ certified by } S \iff W_S\binom1γ = 0.`

| rank `W_S` | meaning | census rôle |
|---|---|---|
| **0** | the pair jointly agrees on `S`; **every** `γ` certified | the *correlated* stratum |
| **1** | **exactly one** `γ` certified (`badGamma_unique`, 331-A1) | the *certificate* stratum |
| **2** | no `γ` certified | invisible |

> ### **Birth by rung.** `\mathrm{rank}\,W_S ≤ \min(a, 2)`: the rank-`r` stratum first exists at rung `r`. Rung `0`: `W` has no rows — everything is rank `0`. Rung `1`: `W` is `1×2` — rank `2` impossible, certification *generic*. Rung `2`: `W` is `2×2` — full rank generic, certification costs one condition (`\det W_S = 0`, R361-D's Wronskian).

## 2. The three errors are three questions about two strata

All three notions are evaluated at the *same* `δ` — they do not move along the rung axis. They
differ in what they ask about the two nontrivial strata (grid form, no proximity loss, lines):

| notion | the question it asks | turns on |
|---|---|---|
| `ε_{\rm pg}` | does certified mass force **all** `γ` certified? | rank `0` (which certifies all `γ` for free) |
| `ε_{\rm ca}` | does certified mass force a **common set**? | "common `S`" `\iff` a rank-`0` witness exists (the span argument: the line `(S,δ)`-close `\iff` both `f_1, f_2` are) |
| `ε_{\rm mca}` | **how many** `γ` have a rank-`1` witness at all? | the pure rank-`1` census; Definition 4.3's mutual clause = *delete rank `0` from the witness list* |

The paper's chain `ε_{\rm pg} ≤ ε_{\rm ca} ≤ ε_{\rm mca}` and the supports of the two gaps:

* `ε_{\rm mca} - ε_{\rm ca}` is supported on **correlated lines with stray witnesses**: a rank-`0` set
  exists (so `ca` is satisfied through it), yet some `γ` also has a rank-`1` witness elsewhere —
  `mca` counts it, nothing else does.
* `ε_{\rm ca} - ε_{\rm pg}` would need a line with **no** rank-`0` set on which *every* `γ` is
  nevertheless certified — and that is impossible at the prize:

> ### **Pigeonhole collapse (proved).** If `\binom{n}{s_0} < |𝔽|`, then on any line with no rank-`0` witness, not every `γ` can be certified — each certified `γ` restricts to a witness of size exactly `s_0` (agreement is monotone), and by `badGamma_unique` two challenges never share one, so `γ \mapsto S_γ` is injective into at most `\binom{n}{s_0}` sets. Hence the violating configurations of `pg` and `ca` coincide, and `\;ε_{\rm pg} = ε_{\rm ca}\;` (no-loss, lines). At the prize `\binom{256}{s_0} ≤ \binom{256}{128} = 2^{251.67} < 2^{254} ≤ p` — **true at every rung**, so the trichotomy is a dichotomy: `\;ε_{\rm pg} = ε_{\rm ca} ≤ ε_{\rm mca}`, with the entire daylight on the correlated-with-defects stratum.

And on the **monomial stratum** all three coincide: for the pencil `(x^{s_0}, x^{s_0-a})` the second
residue `R_S(x^{s_0-a})` has its degree-`k` coefficient `= 1` for *every* `S`, so the rank-`0` stratum
is empty and the three censuses are one — R366-D's closed form counts all of them (369-F).

**Machine-checked ends** (`terminal-lean/TerminalLean/MCA.lean`): `mcaBadSet_eq_empty_of_pairAgrees`
(all-rank-`0` ⟹ empty census — the rung-`0` end), `mcaBadSet_eq_empty_of_right_mem` (`f_2 ∈ 𝒞` ⟹
empty — the degenerate-line end), `mcaBadCount_le_ncard_witness` (the rank-`1` census bound —
the working middle).

## 3. The rungs are when the strata are born — the prize table

Rate `1/2`, `n = 256`, `δ_a = (128-a)/256`, allowance `ε^*|𝔽| = |𝔽|·2^{-128}`, monomial stratum:

| rung | `δ` | strata present | what certification costs | rank-`1` census | verdict at `p ≈ 2^{255}` |
|---|---|---|---|---|---|
| **0** | `128/256` | `\{0\}` | — (everything interpolates) | own stratum: **empty** (mutual clause vacuous); threshold-`0` inherits rung-`≥1` witnesses | trivial |
| **1** | `127/256` | `\{0,1\}` | **free** — rank `2` cannot exist; every set certifies one `γ` | `\dfrac{3^{128}-1}{2} = 2^{201.87}` (`p`-independent) | **fails by `74.9` bits** — for every `\|𝔽\| < 2^{329.9}` |
| **2** | `126/256` | `\{0,1,2\}` | **one condition** (`\det W_S = 0`) — generic sets certify nothing | structured locus only: antipodal `\dfrac{3^{64}-1}{2} = 2^{100.44}` exact; max over pencils `≈` crystal `2^{124.15..124.76}` (six orders, 368-D) | **passes** iff `\|𝔽\| > 2^{252.2..252.8}` — margin `2.2`–`2.85` bits |

> ### **Why the answer sits at rung `2`.** A line has two words, so rung `2` is the first rung where the window matrix can be full-rank — the first place a generic set certifies *nothing* and only the structured family pays. Below it, certification is free and the census is `p`-independent and enormous; the allowance grows with `|𝔽|`; and within the prize's regime `|𝔽| < 2^{256}` the crossing is pinned between rungs `1` and `2`. The designers' field sits `2.2`–`2.85` bits past the rung-`2` floor `2^{252.2..252.8}` — INSIGHT 1's "one bit, placed deliberately," with the placement now visible: **`p` was chosen between the birth of rank `2` and the death of the allowance.**

## 4. The two challenges are the two censuses

* **List** (for the pair) = the **rank-`0` census**: `Λ(𝒞^{≡2},δ)` counts the sets where both
  residues vanish. * **MCA** = the **rank-`1` census**: bad `γ` per certificate set. * Rank `2`
  contributes nothing. The toy protocol's soundness ([ABF26] Lemma 6.8; R367-A) is exactly

> `\;\text{error} = \underbrace{\frac{\text{rank-0 census}}{|𝔽|}}_{\text{list term}} \;+\; \underbrace{\frac{\text{rank-1 census}}{|𝔽|}}_{\text{MCA term}} \;+\; \underbrace{(1-δ)^t}_{\text{queries}},`

and on the monomial stratum both censuses are functionals of one address map `Φ = \pm e_a` on the
rung-`(a-1)` family: **rank `0` = the fibre** (over the word's own address), **rank `1` = the
image** (365-D/367-E). The shared answer point `126/256` is the same map read twice.

## 5. Consequences and predictions

* **Affine `ℓ`-spaces** (`ℓ+1` words): `W_S ∈ 𝔽^{a×(ℓ+1)}`, `a` equations in `ℓ` unknowns — generic
  solvability iff `a ≤ ℓ`, so full rank is born at rung `ℓ+1` and the answer point should sit at
  `\;δ^* = \tfrac12 - \tfrac{ℓ+1}{n}\;`: **one rung per batched word** *(derived, not measured)*.
* **Power curves** (one `γ`, degree `ℓ`): at rung `1` the certification equation has degree `ℓ` in
  `γ` — up to `ℓ` bad challenges per set (331-A1 weakens to `≤ ℓ`); non-generic from rung `2` via
  resultants, so the answer stays at rung `2` with the census inflated by `≤ ℓ` — the literature's
  familiar `\log_2 ℓ`-bit batching loss, located *(derived, not measured)*.
* **Where the remaining daylight lives.** `ε_{\rm mca} - ε_{\rm ca}` at the prize = correlated lines
  with stray rank-`1` witnesses. Below Johnson that stratum is what [BCIKS20; Hab25; BCHKS25]
  bound; above Johnson it is exactly the open T4 zone. The filtration does not shrink the open
  items — it says *where they are*: everything open about MCA is a rank-`1` count on a rung-`2`
  locus.

## 6. Status

```
matrix     W_S = [R_S(f1) | R_S(f2)];  certified gamma = kernel with first coordinate 1.
strata     rank 0 = correlated (all gamma), rank 1 = certificate (one gamma), rank 2 = nothing.
birth      rank r first exists at rung r; full rank at rung 2 = a line's two words.
errors     pg: does mass force all?   ca: does mass force a common set (= rank 0)?
           mca: pure rank-1 census (mutual clause = delete rank 0).
collapse   PROVED: C(n,s0) < |F|  =>  eps_pg = eps_ca (no-loss, lines).  True at every rung
           of the prize (2^251.67 < p).  Trichotomy -> dichotomy.
ladder     rung 1 census (3^128-1)/2 fails by 74.9 bits; rung 2 = structured locus passes by
           2.2-2.85 (max pencil ~ crystal, measured) or 26.6 (antipodal, exact).
challenges list = rank-0 census = fibre;  MCA = rank-1 census = image;  soundness = their sum.
OPEN       unchanged -- and located: T4 = the rank-1 census of the rung-2 locus over all
           lines; T3/T5, (H), char-p, O1/O2, sporadic cores as before.
```

## Fences

The residue/window formalism is for RS codes with the grid convention (`|S| ≥ s_0` integral), as
throughout the campaign; `badGamma_unique` is proved for any linear code. The pigeonhole collapse
is proved for **lines** and the **no-loss** definitions ([ABF26] §4.1 allows a proximity loss
between hypothesis and conclusion; with loss the argument needs the loss taken in the witness
size, not redone here). "Common `S` ⟺ rank `0`" uses the paper's span remark, which needs
`|𝔽| ≥ 3`. The rung-`2` census "`≈` crystal" is six small orders (368-D), **not a bound** — the
pass at rung `2` *is* obligation T4, restated, not discharged. The rung-`1` failure is
unconditional for the monomial stratum (the census is a lower bound over all lines). §5's two
predictions are derived from the matrix shape and not measured; the `ℓ`-space one ignores how the
structured census itself deforms with `ℓ`. Rung-`0`'s inheritance of larger witnesses is the union
refinement of R369-F.

**The prize is not proved.** But the hierarchy of errors and the ladder of rungs are one object:
three questions about two strata of one `a×2` matrix, whose strata are born at rungs `0`, `1`,
`2` — and the prize is the census of the stratum born last, taken at the first rung where it
exists, in a field chosen two bits past the floor.
