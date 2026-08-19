# THE PRIZE — ROUND 390 (analytic; the dust worked one rung before, as instructed): **the CA rung does cancel the dust — the dust's own closeness (the entire all-`γ`-close structure that made the line correlated) is eaten exactly by pair agreement on the co-support, so the zero-codeword channel contributes at most `n - s = 126` stray challenges in total; every surviving stray is pinned to a *nonzero* codeword, at most `⌊126/3⌋ = 42` strays can share one codeword (the aggregated voting bound), and the strays inject into the rung-`1` bad set of the same dust line (`\mathrm{Bad}_{130} ⊆ \mathrm{Bad}_{129}` — one rung before, monotonically); folding the stray anatomy one level down: outside the dust's support, agreement lives only on the codeword's zero set, graded by the tree — full zero-pairs are the codeword pair's joint zeros (its own CA structure one level down), and singleton zeros are roots of the fold norm form `P_c(x^2) = c(x)c(-x)`, nonzero by a parity-of-degrees argument, hence `≤ 127`; what remains of the dust lemma is a pure codeword count — the dust-adjacency count — whose dimension-count heuristic is `< 1`: the lemma is generically vacuous and its entire content is, once again, the structured exceptions** — **(390-A, the cancellation)** after translation the pair vanishes on `T_0^c` (`≥ 130` points), so any witness containing only co-support points has the pair agreeing on it (both words match the zero codeword): the mutual clause deletes the dust's own closeness *wholesale* — the zero-codeword channel certifies only `γ ∈ \{-u(t)/v(t) : t ∈ T_0\}`, at most `126` challenges; **(390-B, the aggregation)** strays sharing a nonzero codeword `c`: each point `t ∈ T_0` with `v(t) ≠ 0` votes for at most one `γ` (`u(t)+γv(t) = c(t)` is affine), and each stray needs `≥ 130 - z_{\rm out}(c) ≥ 3` votes, so at most `⌊126/3⌋ = 42` strays per codeword — `\;\#\text{strays} ≤ 126 + 42\cdot\#\{\text{stray codewords}\}`; **(390-C, one rung before)** `\mathrm{Bad}_{130} ⊆ \mathrm{Bad}_{129}` (witnesses persist), so the dust lemma is implied by the rung-`1` census of dust lines — the CA rung, where the collapse machinery and the rung-`1` dictionary are native; **(390-D, the fold anatomy)** outside `T_0` a stray's agreement set is contained in `\mathrm{zeros}(c)`, and under the fold: full zero-pairs `= \{y : c_e(y) = c_o(y) = 0\}` (`≤ 63` when either part is nonzero), singleton zeros `=` simple roots of `\;P_c(y) = c_e(y)^2 - y\,c_o(y)^2`, which cannot vanish identically (`\deg c_e^2` even, `\deg y c_o^2` odd) — the level-down norm form of the codeword, `≤ 127` roots; **(390-E, the residue after cancellation)** the **dust-adjacency count**: `\;\#\{c ∈ 𝒞∖0 : z_{\rm out}(c) ≥ 4,\ c \text{ matches some member on } ≥ 130 - z_{\rm out} \text{ points of } T_0\} ≤ 2^{121}\;` implies the dust lemma outright; its dimension count is `p^{128 - z - k + 1} ≤ p^{-1} < 1` at the binding boundary `z + k = 130`: **generically empty — the content is the structured exceptions**, i.e. exactly the prime-free census the ledger already names

**2026-08-19.** Analytic; no computation. Executes the user's instruction: work one rung before
(the CA rung) to cancel the dust. Sources: the dust reduction (synthesis §5), the paper's
dichotomy and rung-1 dictionary, 380 (the fold), 331-A1.

---

## 1. 390-A — the CA rung cancels the dust's own channel [proved]

The translated pair `(u, v)` vanishes on `T_0^c`, `|T_0^c| ≥ 130`. For the zero codeword the
member `u + γv` agrees on `T_0^c` — the very closeness that made the line correlated. But on
any witness `S ⊆ T_0^c` (or with `S ∩ T_0` inside the member's zero set *and* the pair's), the
**pair agrees** (both words match `0`), so the mutual clause deletes it: this is CA doing the
cancelling, verbatim. What survives of the zero-codeword channel is a witness containing a
point `t ∈ T_0` with `u(t) + γv(t) = 0 ≠ u(t)`: such `γ = -u(t)/v(t)` — at most
`|T_0| ≤ 126` challenges in all. *(Witnesses partially inside `T_0` that dodge via a nonzero
matching codeword are routed to 390-B by definition.)* The dust does not merely shrink at the
CA rung: **its whole `2^{130}`-member closeness structure contributes `≤ 126` strays.**

## 2. 390-B — at most 42 strays per nonzero codeword [proved]

Fix a stray codeword `c ≠ 0` and let `γ_1, …, γ_k` be strays it serves, with witnesses `S_i`.
Off `T_0` the member vanishes, so `S_i ∖ T_0 ⊆ \mathrm{zeros}(c)`, giving
`|S_i ∩ T_0| ≥ 130 - z_{\rm out}(c) ≥ 130 - 127 = 3`. Each `t ∈ T_0` with `v(t) ≠ 0` solves
`u(t) + γv(t) = c(t)` for at most one `γ` — one vote per point — so
`\sum_i |S_i ∩ T_0| ≤ |T_0| ≤ 126` (pencils normalized so `v` has no zeros on the common
support; common zeros shrink `T_0`). Hence `k ≤ 126/3 = 42`:

> `\;\#\text{strays}(u,v) \;\le\; 126 \;+\; 42\cdot\#\{\text{stray codewords of } (u,v)\}.`

## 3. 390-C — one rung before, monotonically [proved]

A rung-`2` witness (`|S| ≥ 130`) is a rung-`1` witness (`|S| ≥ 129`):
`\mathrm{Bad}_{130}(u,v) ⊆ \mathrm{Bad}_{129}(u,v)`. So the dust lemma is implied by the
rung-`1` census of dust lines — the CA rung, where the pigeonhole collapse, the one-witness
lemma, and the rung-`1` dictionary (the certificate as a ratio of two linear functionals) all
operate natively. The reduction direction is honest: rung `1` is the *larger* set, but it is
the rung where every exact tool lives, and 390-A/B were proved with those tools.

## 4. 390-D — the fold anatomy of a stray [proved]

Off `T_0` the agreement set of a stray lies in `\mathrm{zeros}(c)`. Fold once
(`c(x) = c_e(x^2) + x\,c_o(x^2)`, `c_e, c_o ∈ RS_{64}(μ_{128})`):

| zero type of `c` outside `T_0` | level-down meaning | budget |
|---|---|---|
| full pair `\{x,-x\}` | `c_e(y) = c_o(y) = 0` — the codeword pair's **joint zeros**: its own CA-agreement with the zero pair, one level down | `≤ 63` (a nonzero half has `≤ 63` roots) |
| singleton | a simple root of the **fold norm form** `P_c(y) = c_e(y)^2 - y\,c_o(y)^2`, i.e. `P_c(x^2) = c(x)c(-x)` | `P_c \not\equiv 0` by parity of degrees ⟹ `≤ 127` roots |

The stray's budget off the dust is thus the codeword's own tree-graded zero structure — the
user's picture exactly: the dust cancels at the CA rung, and what is left to spend belongs to
the codeword, one level down.

## 5. 390-E — the residue: the dust-adjacency count [named, with its heuristic]

By 390-A/B the dust lemma reduces to:

> **(dust-adjacency count, open)** `\#\{c ∈ 𝒞 ∖ 0:\ c` has `≥ 4` zeros outside `T_0` and
> matches some member `u + γv` on `≥ 130 - z_{\rm out}(c)` points of `T_0\} \;\le\; 2^{121}`
> — which gives `\#\text{strays} ≤ 126 + 42\cdot2^{121} < 2^{127}`.

Dimension count: prescribing `z` zeros and `k` matches (with `γ` free) leaves
`128 - z - (k-1)` parameters against `k + z ≥ 130` conditions: density `p^{-1}` at the
boundary — **generically empty**. The lemma's entire content is therefore the *structured*
codewords that beat the dimension count — the same prime-free census (the middle families,
the residual strata) the ledger already names, now reached from the dust side and carrying
three new handles: the `≤ 126` zero-channel cap, the `42`-per-codeword aggregation, and the
fold-graded zero budget.

## Fences

390-A routes the mixed zero-codeword witnesses (partially inside `T_0`, dodging via a nonzero
matching codeword) into 390-B's count — stated, elementary, but the routing should be written
once carefully when this becomes a paper lemma. 390-B's normalization (`v` nonvanishing on the
common support) is the pencil's canonical form; degenerate pencils shrink `T_0` first. 390-C
is monotonicity, not progress by itself. 390-E's dimension count is a heuristic, exactly as
labelled; the structured exceptions are the open object, unchanged in content, improved in
handles. No experiments run.

**The prize is not proved.** But the dust behaved as predicted: at the CA rung its own mass
cancels to `126` challenges flat, each surviving stray must rent a nonzero codeword at
`≥ 3` votes a head with only `126` votes in the till, and the bill lands where every bill of
this campaign has landed — on the structured exceptions, now surrounded on one more side.
