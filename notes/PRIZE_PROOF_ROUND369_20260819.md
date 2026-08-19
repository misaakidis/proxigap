# THE PRIZE — ROUND 369 (analytic, with the kissing-ledger run landing mid-round): **the sporadics are not symmetry species — every set peels into a rung-below crystal times a pair-free core, and the vanishing condition becomes a rung-below condition for a core-modified word** — **(369-A, the peeling identity, exact)** write `T = F ⊔ \bigsqcup_b\{x_b,-x_b\}` with `F` **pair-free** and `X = \{x_b^2\} ⊂ μ_{n/2}`; then `\prod_{t∈T}(1+tz) = E_F(z)\prod_b(1-x_b^2z^2)`, so `\;e_j(T) = \sum_{i≥0}(-1)^i e_i(X)\,e_{j-2i}(F)\;` — **the pairs enter only through their squares, one rung below, and the core supplies the coefficients**; **(369-B, the species classification)** hence `\{e_j(T)=0\}` is fibred over cores, and each fibre is a **rung-below family for a modified word**: `|F| = 0` gives `e_{j/2}(X) = 0` for `j` even (*the same problem at `n/2`*) and **nothing at all** for `j` odd (*the whole crystal is in the family*); `|F| = 2` gives `e_{(j-1)/2}(X)\,e_1(F) = 0`, and `e_1(F) ≠ 0` for a pair-free pair in char `0`, so it gives `\;e_{(j-1)/2}(X) = 0\;` — **again the same problem at `n/2`**; `|F| ≥ 4` gives `\sum_i(-1)^ie_i(X)e_{j-2i}(F) = 0`, the rung-below family for the word modified by the core's odd symmetric functions — **exactly INSIGHT 16's `Z_1(q(S)W)`, with the core playing the rôle of `q`**; **(369-C, at the prize)** `n = 256`, `m = 126`, `j = 63` **odd**: the `|F| = 0` stratum is *automatic*, so the middle family **contains the entire crystal** `\binom{128}{63} = 2^{124.15}`, and the `|F| = 2` stratum is `\;\{X ⊂ μ_{128} : |X| = 62,\ e_{31}(X) = 0\}\;` — **the middle-index problem again, one rung below, verbatim self-similar**; **(369-D, measured — the kissing-ledger run)** the char-`0` balance criterion `e_j(T) = 0 \iff N_r(T) = N_{r+n/2}(T)` is **exact at every two-power order and index tested** (`n = 8, 16`, all `j`, zero discrepancy) and fails at `n = 12, 20, 24` exactly where an odd prime fits; and at `n = 16, m = 6, j = 3` the **dihedral group explains only `51 \%`** (rotation `56` ∪ reflection `168` = union `200`, family `392`, **residual `192`, of which `160` have trivial dihedral stabiliser**) — **so the sporadics carry no symmetry**, and the core stratification (`56 + 240 + 96`) is what organises them; **(369-E, correction)** R368's "reflection prediction" used `\tfrac n4\binom{n/2}{m/2}`, which is the `m = n/2` formula; at the prize shape it is `\tfrac n2\binom{(n-2)/2}{(m-2)/2}`, so the excess factors read `1.70, 2.33, 3.36, 5.97, 6.11, 9.03×` at `n = 12,…,32` (the conclusion — still growing — is unchanged); **(369-F, `ε_{\rm pg}`)** the proximity gap is **not a rung** — the hierarchy `ε_{\rm pg} ≤ ε_{\rm ca} ≤ ε_{\rm mca}` climbs the *rank/interleaving* axis while `list → MCA` climbs the *rung/tree* axis — but the user's instinct is right in the precise sense that **the two notions part company exactly on the rank-`0` stratum, which *is* rung `0`'s stratum**: at rung `0` every witness set is rank `0`, `pg` keeps those sets and `mca` deletes them, and `ca` asks only for one common one

**2026-08-19.** Analytic; the only computation is the kissing-ledger run launched before the
standing instruction, which completed during the round. Parents: INSIGHTS 15/16, R360, R363,
R365-A, R366-G, R368.

---

## 1. 369-A — the peeling identity

Every `T ⊆ μ_n` splits **uniquely** as `T = F ⊔ \bigsqcup_{b=1}^{r}\{x_b,-x_b\}` with `F` pair-free
(`F ∩ -F = ∅`). Put `X = \{x_b^2\} ⊂ μ_{n/2}`, `|X| = r`. Then

> `\;\prod_{t∈T}(1+tz) \;=\; E_F(z)\cdot\prod_{b}(1+x_bz)(1-x_bz) \;=\; E_F(z)\cdot\prod_b(1-x_b^2z^2),`

and reading off `z^j`:

> ### `\;e_j(T) \;=\; \sum_{i≥0}\,(-1)^i\,e_i(X)\,e_{j-2i}(F).`

The pairs contribute **only through their squares**, which live on `μ_{n/2}` — the domain one rung
below. This is the same `x \mapsto x^2` that folds FRI and that R366 identified as the tree's
bottom-cell quotient, and the same pair-free core that R365-A used to index the `γ`-image. **One
decomposition serves the family, the image, and the fold.**

## 2. 369-B — every species is a core-modified rung-below family

Stratify `ℱ_j = \{T : |T| = m,\ e_j(T)=0\}` by the core:

| core | condition on `X ⊂ μ_{n/2}`, `|X| = (m-|F|)/2` | reading |
|---|---|---|
| `|F| = 0`, `j` **even** | `e_{j/2}(X) = 0` | **the same problem, one rung below** |
| `|F| = 0`, `j` **odd** | `0 = 0` | **automatic** — the whole crystal is in the family |
| `|F| = 2` | `e_{(j-1)/2}(X)\,e_1(F) = 0`, and `e_1(F) ≠ 0` | **the same problem, one rung below** |
| `|F| = 4` | `e_{\lfloor j/2\rfloor}(X)e_1(F) = e_{\lfloor j/2\rfloor-1}(X)e_3(F)` | rung below, **two-term modified word** |
| `|F| = 2f` | `\sum_i(-1)^ie_i(X)\,e_{j-2i}(F) = 0` | rung below, word modified by the core's odd `e`'s |

*(`e_1(F) ≠ 0` for a pair-free `F` of size 2 because `u+v=0` would make `F` a pair — char `0`,
two-power order, R366-G.)*

> ### **This is INSIGHT 16 realised for the middle family.** "The ladder collapses onto rung 1" said `Z_a(W) = \bigcap_q Z_1(q(S)W)`; here the modifier `q` is *named*: it is the pair-free core, and the collapse is onto the **same index one rung below**, not merely onto rung 1. And it is INSIGHT 15 — "the degeneracy of each rung is the next rung" — with the tower now explicit: `\;ℱ_j^{(n)} = \bigsqcup_{F}\ ℱ^{(n/2)}\bigl(\text{word modified by }F\bigr).`

**Consequence for the growth.** The sporadic excess R368 measured is not one missing species: it is
the **sum over the ternary cube of cores** of rung-below families. That is why no fixed symmetry
group could ever account for it, and why the excess grows faster than any single construction.

## 3. 369-C — at the prize, the recursion is exactly self-similar

`n = 256`, `m = |T| = 126`, middle index `j = 63` — **odd**. Then:

* **`|F| = 0`:** `e_{63}` of a union of `63` antipodal pairs is `\sum_i(-1)^ie_i(X)e_{63-2i}(∅)`, and
  `63-2i = 0` has no solution, so `e_{63}(T) = 0` **identically**. The middle family therefore
  **contains the whole crystal**, `\binom{128}{63} = 2^{124.15}`.
* **`|F| = 2`:** the condition is `e_{31}(X) = 0` with `X ⊂ μ_{128}`, `|X| = 62` — and `31 = 62/2`
  is again the **middle** index. *The prize's own middle-family question reappears at `n = 128`.*
* **`|F| = 2f ≥ 4`:** `\{X ⊂ μ_{128} : |X| = 63-f,\ \sum_i(-1)^ie_i(X)e_{63-2i}(F) = 0\}` — the
  rung-below family for a word carrying `f` core coefficients.

> ### So the middle family at the prize is `\;\bigl|\text{crystal}\bigr| + \#\{\text{cores of size }2\}\cdot\bigl|\text{middle family at } n=128\bigr| + \sum_{f≥2}(\ldots)`, and **bounding it is a self-referential problem**: the same question, one rung down, plus core-modified corrections. That is the exact shape of obligation T4-b/O1's generalisation, and it is the first time the campaign has had a recursion for it rather than a census.

## 4. 369-D — what the run says

**(i) The balance criterion is exact at two-power orders.** For `n = 8, 16` and every `j`, the
integer criterion `N_r(T) = N_{r+n/2}(T)` and the field condition `e_j(T) = 0` select **the same
sets**, with zero field-only excess (`p ≈ 10^9`). At `n = 12, 20, 24` they differ, always in the
direction the theory predicts (`μ_q`-relations for an odd prime `q` small enough to fit): e.g.
`n=24, m=10, j=2` gives `1668` field-vanishing against `0` balanced.

**(ii) The sporadics have no symmetry.** At `n = 16, m = 6, j = 3` (the prize shape):

```
rotation species (antipodal)      56  = C(8,3)          [cell-closed, the crystal]
vertex-reflection species        168  = 8 * C(7,2)      [R363's axes]
overlap                           24
union                            200
FAMILY                           392
RESIDUAL                         192  (49.0%)  of which 160 have TRIVIAL dihedral stabiliser
```

Half the family is invisible to the whole dihedral group, and four fifths of *that* half has no
symmetry whatsoever. The core stratification accounts for it without reference to symmetry:
`|F| = 0` gives `56` (all antipodal `T`, `j` odd); `|F| = 2` gives `240` (condition `e_1(X) = 0`,
i.e. `X` antipodal in `μ_8`: `4` choices of `X`, `\binom62·2^2 = 60` cores each); `|F| ∈ \{4,6\}`
gives the remaining `96`, where the condition is the genuinely modified one
`e_3(F) = e_1(X)e_1(F)` — *a membership condition: the ratio `e_3(F)/e_1(F)` must land in `μ_{n/2}`.*

> ### **That is the sharpest form of "the sporadics come from the rung below": they are the cores whose symmetric-function ratio is a root of unity of the half-domain.**

## 5. 369-E — correction to R368's reflection prediction

R368 compared the middle family against `\tfrac n4\binom{n/2}{m/2}`. That formula is R363-B's, derived
at `m = n/2`; at the prize shape (`m = n/2-2`) the reflection count is
`\tfrac n2\binom{(n-2)/2}{(m-2)/2}` (both poles, plus `(m-2)/2` free `σ_c`-orbits), which the run
confirms exactly at `n = 16` (`168 = 8\binom72`) and `n = 32` (`80080 = 16\binom{15}6`). Corrected:

| `n` | 12 | 16 | 20 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|
| reflection prediction | 30 | 168 | 840 | 3960 | 18018 | 80080 |
| family | 51 | 392 | 2820 | 23640 | 110047 | 723280 |
| **excess** | `1.70×` | `2.33×` | `3.36×` | `5.97×` | `6.11×` | `9.03×` |

R368's qualitative conclusion (the excess is the growing term) is unchanged and slightly stronger.

## 6. 369-F — is `ε_{\rm pg}` at rung 0?

**Two different axes.** The rung `a = s_0-k` is a *tree height* (R366): how deep the agreement set
must be cell-closed. The hierarchy `ε_{\rm pg} ≤ ε_{\rm ca} ≤ ε_{\rm mca}` is not a movement along that
axis at all — all three are evaluated at the *same* `δ`, hence the same rung. What varies is which
**rank stratum of the window matrix** is counted (R331):

| stratum of a witness `S` | meaning | `pg` | `ca` | `mca` |
|---|---|---|---|---|
| **rank 0** | the *pair* agrees on `S` — `(f_1,f_2)` is `(S,δ)`-close to `𝒞^{≡2}` | **kept** | — | **deleted** |
| rank 1 | exactly one `γ` is certified by `S` (331-A1) | kept | kept | kept |
| rank 2 | certifies nothing | — | — | — |

**And that stratum is rung `0`'s.** At rung `0` (`s_0 = k`, `δ = 1-ρ`, the horizon) *every* set of
size `k` interpolates *everything*, so every witness is rank `0`: the pair always agrees, the mutual
clause is vacuous, and the rung-`0` stratum contributes **no** bad `γ` to MCA — that is precisely
the content of `mcaBadSet_eq_empty_of_pairAgrees` in `terminal-lean`. The proximity gap keeps
exactly those sets. So:

> ### `ε_{\rm pg}` is not *at* rung `0`, but its entire excess over `ε_{\rm mca}` **lives on the rung-`0` stratum** — the correlated, jointly-agreeing sets. `ca` sits between: it does not delete them, it only demands one common witness.

**A corollary worth recording.** For the monomial pencils `(x^{s_0}, x^{s_0-a})` the second word has
degree `s_0-a = k`, so it is never a codeword and the pair *never* jointly agrees (R361-A) — the
rank-`0` stratum is **empty**. Hence on that family

> ### `\;ε_{\rm pg} = ε_{\rm ca} = ε_{\rm mca} = \dfrac{|Φ(ℱ)|}{|𝔽|},\;` and R366-D's closed form `\dfrac{3^{\,n/2^{h+1}}-1}{2}` counts **all three** at once.

Finally, a refinement of R366-D: the bad set at threshold `s_0` is the **union over all rungs
`a ≥ s_0-k`** of the rung-`a` contributions (larger witnesses are allowed). The ladder is decreasing
in `a`, and non-power-of-two rungs contribute nothing via the tree, so the dominant term is the
first one — but the statement is a union, not a single term.

## 7. Status

```
369-A  PROVED: e_j(T) = sum_i (-1)^i e_i(X) e_{j-2i}(F),  X = squares of T's antipodal pairs
       (one rung below), F = the pair-free core.
369-B  every species is a rung-below family for a core-modified word; |F| <= 2 gives the
       SAME index one rung below.  INSIGHTS 15/16 made explicit for the middle family.
369-C  at the prize (j = 63 odd): the crystal C(128,63) = 2^124.15 lies ENTIRELY in the
       middle family, and the |F| = 2 stratum is the middle problem at n = 128, m = 62.
       The obligation is self-referential; the campaign now has a recursion for it.
369-D  MEASURED: balance criterion exact at every two-power order/index tested; at
       n=16,m=6,j=3 the dihedral group explains 51%, residual 192 with 160 asymmetric.
       Sporadics = cores whose symmetric-function ratio lands in mu_{n/2}.
369-E  R368's reflection prediction corrected; excesses 1.70x .. 9.03x.
369-F  eps_pg is not a rung: pg/ca/mca vary the RANK stratum, list/MCA vary the RUNG.  The
       excess of pg over mca lives exactly on the rank-0 = rung-0 stratum.  On monomial
       pencils the rank-0 stratum is empty, so all three errors COINCIDE and R366-D's
       closed form counts all of them.
OPEN   the core-modified rung-below counts (this is now the whole of T4-b); char-p; and the
       standing T3/T5/(H)/O1/O2.
```

## Fences

369-A is an identity and needs no hypotheses. 369-B's `|F| ≤ 2` collapse uses `e_1(F) ≠ 0` for a
pair-free `F` of size 2, which is the two-power char-`0` classification (R366-G) — at other orders,
or in char `p`, a pair-free core can have vanishing `e_1` and the stratum is larger. 369-C's
self-similarity is exact **in char `0`**; it is a recursion, not a bound — it reduces the prize's
middle-family count to the same count at `n = 128` *plus* core-modified corrections whose sizes are
unknown, and the corrections are where all the measured growth lives. 369-D(i) is exhaustive at
`n = 8, 16` only; 369-D(ii)'s strata `56 + 240` are derived, the remaining `96` is inferred by
subtraction from the measured `392` and was **not** decomposed. 369-E's corrected excess is still
six small orders and not a bound. 369-F's coincidence of the three errors is for **monomial**
pencils only, and the union-over-rungs refinement does not change R366-D's numbers because the
ladder decreases, which is proved only on the cell-closed locus.

**The prize is not proved.** But the sporadics have stopped being anomalies: they are the same
family one rung below, read through a core-modified word, and the tower is the fold — which is why
no amount of symmetry classification was ever going to exhaust them.
