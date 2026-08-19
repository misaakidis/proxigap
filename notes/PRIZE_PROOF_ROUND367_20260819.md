# THE PRIZE — ROUND 367 (analytic; no computation run): **how FRI and the SNARKs actually consume the two challenges — they are the two additive terms of one soundness error, and they are the *largest fibre* and the *number of fibres* of one and the same map** — **(367-A)** [ABF26] Lemma 6.8 gives the round-by-round knowledge soundness of the toy protocol as `\;\bigl(\varepsilon_{\rm mca}(𝒞,δ) + |Λ(𝒞^{≡2},δ)|/|𝔽|,\ (1-δ)^t\bigr)`, so **both grand challenges are terms of one bound**, both must be `≲ 2^{-128}`, and that is why the two prizes carry the same `ε^*`; **(367-B)** the *rôles* are distinct and non-interchangeable: MCA is what lets the extractor pull a codeword `u ∈ Λ(𝒞, f_1+γf_2, δ)` back to a **pair** `(u_1,u_2)` agreeing on the **same** set `S` (so it can erasure-decode `f_1,f_2` from `S` and carry the linear constraint across), which CA cannot do (Remark 6.7); the **list bound** is what makes the union bound over candidate pairs finite — each pair kills at most one `γ` by the polynomial identity lemma, so `|Λ|/|𝔽|` is *also* a count of bad challenges divided by the field — **the entire soundness error is one count of bad `γ`**; **(367-C, FRI)** a FRI round **is** a line: `f(x) = f_e(x^2) + x f_o(x^2)` and the fold is `f' = f_e + γ f_o` on `ℒ^2 = μ_{n/2}`, i.e. `ℱ_{\rm lines}` with `(f_1,f_2) = (f_e,f_o)` — and the folding map `x \mapsto x^2` is exactly the quotient by the bottom cell `\{x,-x\}` of R336's `𝔮`-tree, so **the FRI folding tree *is* the tree**, R366's "height of cell-closure" *is* "how many FRI rounds the agreement set survives intact", and MCA's *same-`S`* clause is precisely the recursion invariant that lets round `i+1`'s conclusion be pulled back to round `i`; **(367-D, the money)** the query term forces `t = λ/\log_2\frac1{1-δ}`, and the argument size is `t·(256\log n + 62 s)` bits ([ABF26] §6.4), so at `ρ = 1/2` moving from unique decoding (`δ = 1/4`, `t = 308`) to the prize's answer (`δ = 126/256`, `t = 131`) is a **`2.35×` smaller proof** — that is the entire commercial content of the prize; **(367-E, the unification)** for the monomial family at rung `a`, with `ℱ` the vanishing locus and `Φ = \pm e_a` the address map, `\;\textbf{list} = \max_γ|Φ^{-1}(γ)|,\quad \textbf{MCA} = |Φ(ℱ)|,\quad |ℱ| = \sum_γ|Φ^{-1}(γ)|\;` — **three functionals of one map**, and choosing the word `x^{s_0} - σx^{s_0-a}` slides the fibre from `0` to `σ`, which is exactly the maximisation over words the list challenge performs; **(367-F)** [ABF26]'s own antipodal construction (Cor. C.6/C.7: *"if `r = 2t`, all unions of `t` antipodal pairs; if `r = 2t+1`, fix `α_0` and take `t` pairs"*) is therefore **the largest fibre**, and R365-A's ternary decomposition gives every fibre exactly — `\;|Φ^{-1}(\text{core }F)| = \binom{P-|F|}{(r-|F|)/2},\ P = n/2\;` — whose maximum is at `|F| ∈ \{0,1\}`, i.e. **the paper's two cases are precisely the two maxima, so that lower bound is optimal among fibres** (char 0, two-power domain); **(367-G)** and the campaign's `2.85` bits is a **list-side** number — `2^{127}/\binom{128}{65} = 2^{127-124.15}` — which is why setting R362/R363's MCA gaps against it was the wrong comparison: the MCA side's own margin is `26.6` bits (R365-C)

**2026-08-19.** Analytic; **no computation run**. Sources: [ABF26] §1, §6 (Lemma 6.8, Remark 6.7,
Lemma 6.13/Remark 6.14, §6.4, Cor. C.6/C.7), `LANDING.md` §1. Campaign inputs: R336 (the tree),
R361-A, R364-B, R365-A/D, R366.

---

## 1. 367-A — the two challenges are two terms of one bound

[ABF26] Lemma 6.8, for the toy protocol `T[𝒞,t]` (which is the distilled core of BaseFold, WHIR
and [NA25; BCFW25]):

> `\;\text{RBR knowledge soundness error} = \Bigl(\underbrace{\varepsilon_{\rm mca}(𝒞,δ)}_{\text{Grand MCA Challenge}} + \underbrace{\frac{|Λ(𝒞^{≡2},δ)|}{|𝔽|}}_{\text{Grand List Challenge}},\ \underbrace{(1-δ)^t}_{\text{queries}}\Bigr).`

Both terms are compared against the same target `2^{-128}`; hence the prize's `ε^*` is the same
number in both challenges, and hence `|Λ| ≤ ε^*|𝔽|` in the list challenge against `ε_{\rm mca} ≤ ε^*`
in the MCA challenge — **the list is measured in codewords, MCA in field elements, and the bound
divides the first by `|𝔽|` to put them on one scale.**

## 2. 367-B — why each is needed, and why they are the same *kind* of object

**MCA.** The extractor (Lemma 6.8's `E`) takes the verifier's `γ`, finds the largest `S` on which
`f` matches `f_1 + γf_2`, and **erasure-decodes `f_1, f_2` from `S`**. For that to produce the
*right* pair it must know that every `u ∈ Λ(𝒞, f_1+γf_2, δ)` splits as `u = u_1 + γu_2` with
`(u_1,u_2) ∈ Λ(𝒞^{≡2},(f_1,f_2),δ)` — a statement about a **common agreement set**. CA gives only
that the pair is close to *some* codewords, which does not transport the linear constraint
`⟨\bar f, v⟩ = μ_1 + γμ_2` back to `μ_1, μ_2` — Remark 6.7 says exactly this.

**List.** Having reduced to at most `|Λ(𝒞^{≡2},δ)|` candidate pairs, each *wrong* pair satisfies the
constraint for at most **one** `γ` (the constraint is affine in `γ`; polynomial identity lemma), so
the union bound costs `|Λ|/|𝔽|`.

> ### Both terms are therefore **counts of bad challenges over `|𝔽|`**. MCA counts the `γ` where the line looks close but the pair is not; the list counts the `γ` killed by a wrong-but-close pair, one per pair. The whole soundness error of the protocol is one census of bad `γ`.

That is the reason the campaign's machinery — 331-A1 (*each agreement set certifies one bad `γ`*),
R361-A (*a pencil's bad set is the image of an address map*) — applies to both sides at once.

## 3. 367-C — FRI: the round is a line, the fold is the tree

For `f : ℒ → 𝔽`, `ℒ = μ_n`, split into even and odd parts, `f(x) = f_e(x^2) + x\,f_o(x^2)`. The
verifier samples `γ` and the prover continues with

> `\;f'(y) = f_e(y) + γ\,f_o(y)\qquad\text{on } ℒ^2 = μ_{n/2}.`

* **The round is a line.** `\{f_e + γ f_o\}_{γ∈𝔽} ∈ ℱ_{\rm lines}` with `(f_1,f_2) = (f_e,f_o)`. One
  FRI round's soundness is exactly a CA/MCA statement for that line: if too many `γ` make `f'`
  `δ`-close to `RS[μ_{n/2},k/2]` while `(f_e,f_o)` is not jointly close, the round is unsound.
* **The fold is the tree's bottom cell.** `x \mapsto x^2` has fibres `\{x,-x\}` — the bottom cells of
  R336's `𝔮`-tree, and (R366) the *closest* pairs in the `2`-adic metric on `μ_n`. Folding `h`
  times is the quotient by `μ_{2^h}`.

> ### Hence R366's dictionary is a statement about FRI: **"the agreement set is cell-closed at height `h`" = "the agreement set survives `h` FRI folds as whole fibres"**, and the rung is the number of folds it survives. The list challenge at rung `a` demands one fold more than the MCA challenge does — and the pencil's second word is exactly the freedom that buys that fold.

* **Why *mutual*, in FRI's own terms.** The recursion needs the agreement set to be the *same* set
  across rounds: what round `i+1` proves about `f'` must be pulled back to `f`. "Same `S`" is the
  recursion invariant; that is precisely the clause MCA adds to CA, and precisely the clause
  Definition 4.3 encodes by deleting the correlated stratum.
* **Batching is the same object.** Before folding, a STARK batches many constraint polynomials by
  a random linear combination — again `ℱ_{\rm lines}` (or `ℱ_{\rm spaces}` / `ℱ_{\rm curves}`), with the
  same CA/MCA requirement. DEEP/STIR/WHIR add out-of-domain quotienting, where the **list bound**
  does the work of limiting how many codewords can pass the check.

## 4. 367-D — what the answer is worth

The query term `(1-δ)^t ≤ 2^{-λ}` forces

> `\;t \;=\; \Bigl\lceil \lambda \big/ \log_2\tfrac1{1-δ}\Bigr\rceil,` and [ABF26] §6.4 minimises `\;t·(256\log n + 62 s)\;` bits.

| regime | `δ` at `ρ = 1/2` | `t` for `λ = 128` | relative proof size |
|---|---|---|---|
| unique decoding | `1/4` | `308` | `2.35×` |
| Johnson | `1-\sqrt{1/2} ≈ 0.293` | `268` | `2.05×` |
| **the prize's answer** | `126/256 = 0.4922` | `131` | **`1.00×`** |
| capacity | `1/2` | `128` | `0.98×` |

**That is the entire commercial content of the prize**: proving the challenges at `δ^* = 126/256`
rather than settling for unique decoding is a `2.35×` reduction in proof size, and the gap between
the prize's answer and capacity itself is worth only `2 %` more. (The paper's own tables report
`79.75` KiB at `t = 128` for its `n = 2^{18}, s = 2^3` instantiation, and `161`–`172` KiB when only
the proven bounds are used — the same factor.)

## 5. 367-E/F — one map, three functionals; and the paper's construction is the maximum

At rung `a` on `μ_n`, monomial family: `ℱ = \{S : e_1 = ⋯ = e_{a-1} = 0\}`, `Φ = (-1)^ae_a`.
Choosing the word `x^{s_0} - σ x^{s_0-a}` shifts the vanishing requirement to `e_a(S) = σ`, so the
list challenge's maximisation over words *is* the maximisation over fibres:

> ### `\;\textbf{list}(δ) = \max_{σ}\bigl|Φ^{-1}(σ)\bigr|,\qquad \textbf{MCA}(δ)·|𝔽| = \bigl|Φ(ℱ)\bigr|,\qquad |ℱ| = \sum_σ\bigl|Φ^{-1}(σ)\bigr|.`

*(This refines R365-D, which recorded `list = |Φ^{-1}(0)|` — correct for the monomial word, but the
challenge quantifies over all words and therefore reads the **largest** fibre.)*

Now R365-A's decomposition names every fibre. With `P = n/2` antipodal pairs and `|S| = r`, a set
is described by its **pair-free core** `F` (a ternary word) plus a choice of which remaining pairs
are taken whole:

> ### `\;\bigl|Φ^{-1}(\textstyle\sum F)\bigr| = \binom{P-|F|}{(r-|F|)/2},\qquad \sum_{s ≡ r\,(2)}\binom Ps 2^s\binom{P-s}{(r-s)/2} = \binom{2P}{r}.`

*(Checked: `P=4, r=3`: `4·2·\binom31 + 4·8·\binom10 = 24+32 = 56 = \binom83`.)* The fibre size is
decreasing in `|F|`, so the **maximum is at `|F| = 0` (`r` even) or `|F| = 1` (`r` odd)** — and those
are, verbatim, the two cases of [ABF26] Corollary C.6/C.7:

> *"Partition `G` into antipodal pairs `\{α,-α\}` … If `r` is even, say `r = 2t`, let `ℱ` consist of all
> unions of `t` antipodal pairs … If `r` is odd, say `r = 2t+1`, fix `α_0` and let `ℱ` consist of `α_0`
> together with `t` antipodal pairs."*

> ### So the paper's antipodal lower bound is **not merely a construction — it is the largest fibre**, hence optimal among all words, in characteristic `0` on a two-power domain. And the MCA side is the *other* marginal of the same decomposition, `(3^P-1)/2`, which the literature has not computed.

## 6. 367-G — the `2.85` bits belongs to the list side

`\binom{128}{65} = 2^{124.15}` against `ε^*|𝔽| = 2^{127}` is `2.85` bits — a **max-fibre** (list)
computation. The MCA side of the same map at the same `δ` is the **fibre count**, `2^{100.44}`,
i.e. `26.6` bits (R365-C). R362/R363 measured MCA-side gaps and compared them against `2.85`; that
comparison was between different functionals of the same map. The corrected ledger:

```
delta = 126/256, n = 256, k = 128, p ~ 2^255, allowance eps* |F| = 2^127
   LIST  side   max fibre        C(128,65)      = 2^124.15   margin  2.85 bits
   MCA   side   number of fibres (3^64 - 1)/2   = 2^100.44   margin 26.60 bits
   family       total            C(128,65)·D    = 2^124.15   (D = 2^23.71 average fibre)
```

## 7. Status

```
367-A  the two challenges are the two additive terms of ABF26 Lemma 6.8's soundness error.
367-B  MCA = same-S pullback for the extractor (CA insufficient, Rmk 6.7); list = union bound,
       one bad gamma per candidate pair.  Both are counts of bad challenges over |F|.
367-C  FRI round = a line (f_e, f_o); FRI fold = the tree's bottom cell; rung = number of
       folds the agreement set survives; MCA's same-S clause = the recursion invariant.
367-D  t = lambda / log2(1/(1-delta));  delta* = 126/256 gives t = 131 vs 308 at unique
       decoding = 2.35x smaller proofs.  That is what the prize buys.
367-E  list = max fibre, MCA = #fibres, family = total -- three functionals of ONE map.
       (Refines R365-D: the list challenge maximises over words, i.e. over fibres.)
367-F  ABF26's own antipodal construction IS the largest fibre; fibre sizes are exactly
       C(P-|F|, (r-|F|)/2) and the maximum sits at |F| in {0,1} -- the paper's two cases.
367-G  the 2.85-bit margin is a LIST-side number; the MCA side's margin is 26.6 bits.
OPEN   unchanged: all-lines (not just monomial pencils), the sporadic non-cell-closed
       species, char-p defects, T3/T5, (H)/287-B, O1 in char p, PrizeFieldInhabited.
```

## Fences

367-A/B/D are readings of [ABF26] §6 and are quoted, not derived here; the `t` table applies the
paper's own query term at `ρ = 1/2` and ignores the (smaller) additive terms, so it is an
engineering illustration, not a soundness claim. 367-C's identification of the FRI round with
`ℱ_{\rm lines}` is standard; the identification of the folding map with the `𝔮`-tree's bottom cell is
the campaign's (R336) and is exact for `ℒ = μ_{2^k}`. 367-E holds for **monomial** words and
pencils only — general words are not of the form `x^{s_0} - σx^{s_0-a}` and general lines reduce to
R361-D's Wronskian locus; the three-functional identity is therefore a statement about the monomial
stratum, which is where both the paper's constructions and the campaign's attacks live. 367-F's
monotonicity of `\binom{P-s}{(r-s)/2}` in `s` is verified at the computed cases and is elementary,
but the optimality claim is *among fibres of this map in characteristic `0` on a two-power domain*
— it does not exclude non-monomial words, char-`p` defects, or interleaving `m ≥ 2`. 367-G's
arithmetic is exact; the MCA figure carries R365's conditionality on O1.

**The prize is not proved.** But the two grand challenges are now one object seen twice: FRI folds
the tree, each fold is a line, and the challenge `γ` is the defect of closing the agreement set one
level further. The list challenge asks how big the largest defect class is; the MCA challenge asks
how many defect classes there are. The literature has computed the first and constructed its
optimum without knowing it was optimal; the second is `(3^{n/4}-1)/2`.
