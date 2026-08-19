# THE PRIZE — ROUND 377 (analytic; the user's three pointers made theorems): **sporadics do cancel about their centre of gravity — the multiplicative one: for *every* `m`-subset of the circle the middle coefficient lies on the half-phase line of the product (`e_{m/2} ∈ u·ℝ`, `u^2 = ∏T`), so the char-`0` middle image is confined to `n` lines through the origin, a rank-halved twisted-real locus; the vanishing bands of every family are mirrored (`e_{m-i} = e_m·e_i(T^{-1})`, field-free); orbit sums of every address coordinate vanish (first moments cancel — only pair correlations survive); and the sporadic ledger is classified by kissing data one rung below: shell counts of the ternary cube times level-below families, with the first shell the middle problem at `n/2`** — **(377-A, field-free)** the inverse-set identity `\;e_{m-i}(T) = e_m(T)\,e_i(T^{-1})\;` holds over every field, so every vanishing family `\{e_i = 0,\ i < a\}` is **inversion-invariant** and automatically satisfies the **mirror band** `e_{m-i} = 0, i < a` — band-stop at both ends of the spectrum, for free; **(377-B, char 0, new — the half-line theorem)** on the unit circle inversion is conjugation, so `\;e_{m-i} = e_m\,\overline{e_i}\;`; at `i = m/2` this self-refers: writing `∏T = ζ^k ∈ μ_n` and `u = ζ_{2n}^k` (`u^2 = ∏T`), the quantity `e_{m/2}/u` is **real** — `\;e_{m/2}(T) ∈ u\cdot ℝ\;` for *every* `T`, sporadic or not: the imaginary part **cancels about the multiplicative centre of gravity**, the middle image lies on `n` half-phase lines indexed by the product class, i.e. in a **rank-halved** twisted-real sublattice of `ℤ[ζ_{2n}]`; **(377-B′)** 363-A re-proved as *two gravity lines*: a reflection-symmetric `T` satisfies `e_i = c^i\overline{e_i}` for every `i` (its own line, `w^2 = c^i`), and with both poles `∏T = -c^{m/2}`, so at the middle the reflection line (`w^2 = c^{m/2}`) and the conjugation line (`u^2 = -c^{m/2}`) are at `45°` — **distinct lines meet only at the origin**, hence `e_{m/2}(T) = 0`; **(377-C, trivial and foundational)** for `n ∤ j`, `\;\sum_{r} e_j(ζ^rT) = e_j(T)\sum_r ζ^{rj} = 0\;` — **every address coordinate sums to zero over each rotation orbit**: first moments of sporadic contributions cancel identically, and any counting argument must live at pair correlations (INSIGHT 25, now a displayed identity); **(377-D, the classification)** by the boundary tower, the sporadic ledger at level `k` is exactly `\;\bigsqcup_f (\text{shell } f \text{ of the ternary cube } \{-1,0,1\}^{n/2}) × (\text{level-below family for the core-modified word})\;` — multiplicities `\binom{n/2}{f}2^f` are the cube's shell counts (kissing-number data), the first admissible shell at the prize (`f = 2`, parity) is **the middle problem at `n = 128` verbatim** (369-C), and the reflection-structured part carries R177-B's `1+n` involution multiplier — *directly identifiable one rung below, classified by kissing numbers*, exactly as instructed

> **CLARIFIED IN ROUND 378 (2026-08-19).** "Archimedean" in 377-B's fence names no third
> geometry: the archimedean place *is* the Euclidean face — the complex embeddings are the
> coordinates of the Minkowski embedding where the crystal, theta, and kissing numbers have
> always lived. 377-B is a Euclidean statement (it halves the dimension of the middle image's
> Euclidean home); the three faces and their division of labour are laid out in R378.

**2026-08-19.** Analytic; no computation. The user's three pointers (gravity cancellation;
one-rung-below identification; kissing classification) each land as a theorem or an exact
identity. Sources: INSIGHT 8/25, R320, R363, R369, R374, paper §§13–15.

---

## 1. 377-A — mirrored bands, over every field [proved]

For `T` a set of `m` **invertible** elements, `\prod_{t∈T}(x - 1/t) = (-1)^m e_m(T)^{-1} x^m
\prod(1/x - t)\cdot(\dots)` gives the classical
`\;e_i(T^{-1}) = e_{m-i}(T)/e_m(T)`, i.e.

> `\;e_{m-i}(T) \;=\; e_m(T)\, e_i(T^{-1})\;` — field-free.

Consequences: `T \mapsto T^{-1}` preserves every vanishing family (`e_i(T) = 0 \iff
e_{m-i}` … with `e_i(T^{-1}) = 0`), and membership in `\{e_i = 0, i < a\}` forces the **mirror
band** `\{e_{m-i} = 0, i < a\}` — implied, not independent, but it symmetrizes the spectrum of
every family member and halves the search space of any classification.

## 2. 377-B — the half-line theorem [char 0, new]

On `μ_n ⊂ ℂ`, `T^{-1} = \overline T`, so 377-A reads `\;e_{m-i} = e_m\,\overline{e_i}\;`. At
`i = m/2` (m even) this is self-referential:

> **Theorem.** Let `T ⊂ μ_n`, `|T| = m` even, `∏T = ζ^k`, and `u = ζ_{2n}^k`. Then
> `\;\overline{\bigl(e_{m/2}(T)/u\bigr)} = e_{m/2}(T)/u\;`: the middle coefficient satisfies
> `\;e_{m/2}(T) ∈ u\cdot ℝ.`
>
> *Proof.* `\overline{e_{m/2}/u} = \overline{e_{m/2}}\,u = (e_{m/2}/e_m)\,u = e_{m/2}\,u/u^2
> = e_{m/2}/u`. ∎

So the middle value of *every* `m`-set — the sporadics included — has its imaginary part
**cancelled about the multiplicative centre of gravity** (the product = the `m`-th power of the
geometric centroid): the char-`0` middle image lies on the `n` half-phase lines
`ζ_{2n}^k ℝ`, equivalently in the rank-halved twisted-real sublattices
`ζ_{2n}^k\,\mathcal O_{ℚ(ζ_{2n})^+}` — a **one-real-parameter family per product class**, not a
two-dimensional one. This is an exact invariant of the middle image, available to any future
image bound; it is also the cleanest explanation yet of the *measured* severity of the
middle pencil's distinct-`γ` collapse.

## 3. 377-B′ — 363-A as two gravity lines [re-proof]

A `σ_c`-symmetric `T` obeys `e_i(T) = c^i\,\overline{e_i(T)}` for every `i` (apply 377-A to
`σ_c(T) = T`, `T^{-1} = \overline T`): each coefficient lies on its own line `w_i ℝ`,
`w_i^2 = c^i`. With both poles, `∏T = -c^{m/2}`, so the conjugation line at the middle has
`u^2 = -c^{m/2}` while the reflection line has `w^2 = +c^{m/2}`: the lines differ by a factor
`\sqrt{-1}` — **distinct lines through the origin intersect only at the origin**, hence
`e_{m/2}(T) = 0`. (The same statement as 363-A; the geometry — two centres of gravity, two
cancellations, one intersection — is the user's picture, verbatim.)

## 4. 377-C — orbit sums vanish: cancel, don't average, displayed

For `n ∤ j`: `\;\sum_{r=0}^{n-1} e_j(ζ^r T) = e_j(T)\sum_{r} ζ^{rj} = 0.` Every address
coordinate — hence every sporadic contribution to it — **sums to zero over each rotation
orbit**, in `ℂ` and over `𝔽_p` alike. First moments carry no information; the census lives at
pair correlations (`|e_j|^2`-type sums), which is where every successful campaign argument
(280-A, 281-A/B, 284-A) actually operated. INSIGHT 25, now one line of algebra.

## 5. 377-D — the kissing classification, assembled

By the boundary tower (374-A), the level-`k` sporadic ledger is exactly

> `\;\bigsqcup_{f ≥ 1}\ \underbrace{\{\text{cores of size } f\}}_{\text{shell } f \text{ of } \{-1,0,1\}^{n/2};\ \#=\binom{n/2}{f}2^f} \ \times\ \underbrace{\{\,X : L_F(e(X)) = 0\,\}}_{\text{level-below family, core-modified word}}.`

The multiplicities are the **shell counts of the ternary cube** — kissing-number data of one
lattice cube; the first admissible shell at the prize (`f = 2`, by parity) is the **middle
problem at `n = 128`, verbatim** (369-C: `X ⊂ μ_{128}`, `|X| = 62`, `e_{31}(X) = 0`); and the
reflection-structured sub-ledger carries R177-B's `1 + n` involutions as its multiplier
(363-B). *Directly identifiable one rung below; classified by kissing numbers* — with the
standing caveat of 374-D: the classification is exact, and the missing bound must still be
taken on the **image**, where 377-B now contributes a new exact constraint.

## 6. Status

```
377-A  field-free: e_{m-i} = e_m e_i(T^{-1}); families inversion-invariant; mirrored bands.
377-B  NEW (char 0): e_{m/2}(T) in u*R, u^2 = prod(T) -- the middle image confined to n
       half-phase lines / a rank-halved twisted-real lattice; imaginary part cancels about
       the multiplicative centre of gravity, for EVERY T.
377-B' 363-A re-proved as the intersection of two gravity lines (45 degrees apart).
377-C  orbit sums of every address coordinate vanish; first moments carry nothing.
377-D  sporadic ledger = ternary-cube shells x level-below families; first shell = the
       middle problem at n/2; reflection part carries the 1+n multiplier.
OPEN   unchanged: the per-stratum image bound (now with 377-B's half-line invariant
       available) + the w~64 shell; T3/T4/T5, K5, kernel certificate.
```

## Fences

377-A is classical (folklore-adjacent; stated for its organizing power). 377-B is archimedean:
it lives in the complex embeddings and constrains the char-`0` image; mod a split prime the
residue field admits no "real line", so the constraint transfers only through the lattice
structure (the twisted-real sublattice reduces to all of `𝔽_p`) — it is an input to char-`0`
image bounds, **not** a mod-`p` count. 377-B′ changes no statement of 363-A, only its proof.
377-C is trivial and is recorded because the campaign's method doctrine rests on it. 377-D is
a classification, not an enumeration bound; 374-D's image-forcing stands. No experiments run.

**The prize is not proved.** But the sporadics now carry three exact structures at once: their
first moments vanish on every orbit, their middle values live on `n` half-phase lines through
the origin, and their ledger is graded by the shells of one ternary cube whose first shell is
the same problem one rung below.
