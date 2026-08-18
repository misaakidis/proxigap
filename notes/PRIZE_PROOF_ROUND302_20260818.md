# THE PRIZE — ROUND 302 (analytic): the rungs collapse onto rung 1 — **Theorem 302-A: `\;Z_a(W) \;=\; \bigcap_{q}\,Z_1\big(q(S)W\big)\;` over all polynomials `q` of degree `< a`, hence `\;|Z_a(W)| \;≤\; \min_{[s:t]}\big|Z_1\big((s+tS)W\big)\big|\;`** — the rung-`a` zero set is the *base* of an `(a{-}1)`-parameter family of **modified words**, so it is bounded by the *smallest* rung-1 count in the family; **corollary: rung-`a` extremality forces an entire `(a{-}1)`-plane of words inside the rung-1 zoo** — by S2's classification each modified word must itself be zoo-structured, and linear families inside the zoo are classifiable (eval words are **fixed points** of the shift-pencil, `(s+tS)(λμ^r) = (s+tμ)·λμ^r`; phase/four-point words stay few-slot; the crystal pencil carries its base); the **set-versus-codeword subtlety carried correctly**: for eval words the two rung-2 windows are *proportional* (`⟨c, SW⟩ = μ⟨c,W⟩`), so `Z_2 = Z_1` as **sets** (`2^{243}`-grade) while the **codeword** count is `1` — the prize counts codewords, and the 288-B bookkeeping is what converts; the architecture after this round: **the whole ladder = rung 1 (the S2 program) + planes-in-the-zoo (finite classification) + per-rung codeword bookkeeping** — and MCA's rung 3 requires a full 2-plane of zoo words, more rigid still

**2026-08-18.** Analytic. The rung-2 program, begun — and it turned out not to need its own suite.

---

## 1. Theorem 302-A: rung `a` is the base of a family of rung 1's

The rung-`a` conditions on a degree-`m_a` divisor `T` are `⟨c(T), S^lW⟩ = 0`, `l = 0,\dots,a-1`
(`S` = the sequence shift). Linear combinations: for every polynomial `q` of degree `< a`,
`⟨c(T), q(S)W⟩ = 0`. Hence, **exactly**:

> `\displaystyle Z_a(W) \;=\; \bigcap_{q\,∈\,ℙ^{a-1}} Z_1^{(m_a)}\big(q(S)W\big)`, and so
> ### `\;|Z_a(W)| \;≤\; \min_{q}\big|Z_1^{(m_a)}(q(S)W)\big|`: **the rung-`a` count is at most the smallest rung-1 count among the modified words `q(S)W`.** One small count anywhere in the family kills the rung. *(All at level `m_a` — which the S2 program covers, having been built at general `(n,m)`: the parameters-at-the-end discipline pays here.)*

**Corollary 302-B (planes in the zoo).** If `|Z_a(W)|` exceeds the generic scale, *every* member of
the `(a{-}1)`-parameter family `\{q(S)W\}` has a large rung-1 count — so by the rung-1
classification (S2), **every modified word is zoo-structured: rung-`a` extremality forces an entire
`(a{-}1)`-plane of words inside the rung-1 zoo.** The zoo is a union of low-dimensional strata, so
linear families inside it are classifiable:

| zoo stratum | behaviour under the shift pencil `s+tS` |
|---|---|
| **eval** (`W_r = λμ^r`) | **fixed point**: `(s+tS)W = (s+tμ)W` — the pencil is one word, repeated |
| **phase / few-slot** (`W` supported on `≤ r` slots) | support grows by at most one slot: stays few-slot (the four-point family of R299 §3 appears at the first step) |
| **crystal-type** | the *relation* `W_{2i+2} = y_0W_{2i+1}` is not literally preserved, but the **base is**: every member's `Z_1` contains the crystal family, since the crystal satisfies both original windows |

## 2. The set-versus-codeword subtlety, carried

For an eval word the two rung-2 windows are **proportional**: `⟨c, SW⟩ = μ\,⟨c, W⟩`. So
`Z_2 = Z_1` as *sets* — `2^{243}`-grade — while the *codeword* count is `1` (the word is at
distance 1 from the code; every `T` containing the error point yields the same codeword; R288's
correction, at rung 2). **The min-identity bounds set counts; the prize counts codewords**; the
conversion is the 288-B bookkeeping (exactly-agreement layers, the `u = u_A` argument), which must
be run per rung. The eval case shows the conversion is not optional — and also shows it is
mechanical.

## 3. The architecture after this round

```
rung a (sets)      <=  min over the (a-1)-plane of modified words of rung-1 counts   [302-A, exact]
rung-a extremal    =>  an (a-1)-plane inside the rung-1 zoo                          [302-B]
planes in the zoo  =   classifiable: eval = fixed points; few-slot = few-slot;
                       crystal = base-carrying                                       [finite]
codewords          =   per-rung 288-B bookkeeping (set counts -> exactly-agreement)  [mechanical]
MCA rung 3         =>  a full 2-plane of zoo words: more rigid; the class framing
                       (not one word) is the remaining structural difference          [S4's home]
```

> ### **The ladder has collapsed.** There is no rung-2 program, no rung-3 program: there is the rung-1 program (S2 — specified, two lemmas and a seam), a finite classification of linear families inside its zoo, and bookkeeping. Every higher rung is the base of a linear system of rung 1's, and extremality upstairs is rigidity downstairs. The remaining genuinely distinct object in the prize is S4's *class* framing (MCA counts syndrome classes, not one word's list) and its `+3.32` — everything list-shaped now funnels through one program.

## Fences

302-A is an identity (linearity of the conditions in `W`) and the min-bound is set-theoretic; both
are displayed. 302-B invokes the rung-1 classification **as specified** (S2 = D + M-as-budget +
seam, per R297–301) — it is conditional on that chain exactly as stated there, and "zoo-structured"
means membership in the census families up to the chain's error terms. The table's third row states
base-containment, not pencil-invariance, for the crystal — deliberately. §2's proportionality is a
two-line computation; the codeword conversion at rung 2 is *named* as 288-B-type bookkeeping and
has been executed only at rung 1 — running it at rung 2 is owed, mechanical or not. The MCA remark
is architectural: the class framing genuinely differs (R142) and nothing here touches the `+3.32`.
No computation was run.

**The prize is not proved.** But the ladder is gone: what stood as four separate rung-problems for
three hundred rounds is now one program, one finite classification of lines and planes inside one
zoo, and one ledger — with the seam where it always was, and nothing else left standing beside it.
