# THE PRIZE — ROUND 321 (computed): **the residual condition, derived correctly and verified — `|Λ(w)|` counts the complements `T` whose symmetric-function vector is orthogonal to `s-k` cyclic windows of the word**, `\;\sum_{d=0}^{|T|}(-1)^de_d(T)\,w_{(m-|T|+d)\bmod n} = 0\;`, which reproduces R320's direct interpolation exactly (`715/0` for R125's word, `0/0` for a random one) and yields R125's complement product as a one-line corollary; so the all-words quantifier becomes **"bound the maximal linear section of the symmetric-function image of `\binom{μ_n}{n-s}`"** — and that image has **enormous** sections: measured at `n = 16` rung 2, a genuinely random codimension-2 space contains **`0`** of the `8008` points while spans of five points of the variety contain up to **`300`**, with the free (product) condition alone giving `16` classes of size `≈504`

**2026-08-18.** Instruction: brainstorm and continue. R320 left the rung-2 bookkeeping refuted and
unrepaired; this round repairs it, by deriving rather than guessing and verifying at every step.

---

## 1. 321-A — the condition, correctly

`c` agrees with `w` on `S` iff `\deg(w \bmod Z_S) < k`. Multiply by `Z_{S^c}` and use
`Z_SZ_{S^c} = x^n-1`:

> `\deg(w \bmod Z_S) < k \quad\Longleftrightarrow\quad \deg\bigl(Z_T\,w \bmod (x^n-1)\bigr) < k+n-s, \qquad T := S^c.`

Expanding the cyclic product with `Z_T[i] = (-1)^{|T|-i}e_{|T|-i}(T)`:

> ### **321-A.** `\;|Λ(w)| \;=\; \#\Bigl\{\,T ⊂ μ_n,\ |T| = n-s \;:\; \sum_{d=0}^{|T|}(-1)^d e_d(T)\,w_{(m-|T|+d)\bmod n} = 0 \ \text{ for } m = n-1,\dots,k+n-s \,\Bigr\}.`
>
> Equivalently: the vector `v(T) := \bigl(1,\,-e_1(T),\,e_2(T),\dots,(-1)^{|T|}e_{|T|}(T)\bigr)` must be **orthogonal to `s-k` overlapping cyclic windows of the word**.

**Verified** (`n=16, k=8, p=65537`), against R320's independent direct-interpolation counts:

| word | `s = 9` | `s = 10` |
|---|---|---|
| `w = x^{15}+x^8` (R125) | **715** | **0** |
| random `w` | **0** | **0** |

and the intermediate form `\deg(Z_Tw \bmod x^n-1) < k+n-s` gives the same four numbers.

## 2. 321-B — R125's family as a one-line corollary

At rung 1 (`s = k+1`, `|T| = n-s`, one condition at `m = n-1`) with `w = x^{n-1}+x^k`:

> `\sum_d(-1)^de_d(T)w_{k+d} \;=\; w_k - e_{|T|}(T)\,w_{n-1} \;=\; 1 - \textstyle\prod_{x∈T}x \;=\; 0.`

R320-B's complement product, now a **corollary of the general form** rather than a separate
observation — and it shows why the bonus is one-shot: only `e_{|T|}(T)` is a product of roots of
unity, so only the window that isolates the **last** coordinate of `v(T)` is `μ_n`-cheap.

## 3. 321-C — the all-words quantifier, restated geometrically, and measured

321-A says the word enters only through an `(s-k)`-dimensional space of linear forms. So:

> ### **321-C.** The all-words quantifier is **the maximal linear section**: `\;\max \#\{\,T : [v(T)] ∈ Λ\,\}` over codimension-`(s-k)` subspaces `Λ` of window type, where `[v(T)] ∈ ℙ^{\,n-s}` runs over the `\binom{n}{n-s}` complements.

Measured at `n = 16`, rung 2 (`|T| = 6`, `8008` points in `ℙ^6`, codimension 2):

| subspace | points contained |
|---|---|
| a genuinely **random** codim-2 space (sanity check) | **0** of 8008 |
| span of five points **of the variety** (120 trials) | up to **300** |
| the free condition alone, `\prod_{x∈T}x = \text{const}` | 16 classes, max **504** (`C(16,6)/16 = 500.5`) |

> **[CORRECTED IN ROUND 322.]** The section count is `\sum_c\binom{|A_c|}{s}` — agreement **sets**,
> not codewords. The window-constrained search then found `1001` sets that are **one** codeword (a
> word at Hamming distance 2 from the code), with the mechanism identified exactly: a rank-`r` Prony
> top window forces `\mu_i^{-1} ∈ T`. Deep sections are degenerate and do **not** bound the list.
> 321-A and 321-B stand. See `notes/PRIZE_PROOF_ROUND322_20260818.md`.

> ### **321-D.** The sanity check is the point: a random codimension-2 space meets the variety in **nothing**, while sections through its own points meet it in **300 of 8008**. **The symmetric-function image of `\binom{μ_n}{n-s}` has enormous linear sections, and that — not any property of words — is the mechanism that makes long lists possible.**

This is also the frame the campaign's existing census results were written for: 295-A (extremal
functionals are two-point evaluations on `ℙ^1`) and 280-A (degenerate branch divisors) are exactly
statements about **which** linear spaces cut this variety deeply. They now have a problem to be
about.

---

## 4. Status of the reduction

| step | status |
|---|---|
| `|Λ(w)| =` complement count with `s-k` window conditions | **derived and verified** (321-A) |
| R125's `C(n,s)/n` family | **corollary** (321-B) |
| one free condition, one-shot | **explained**: only `e_{|T|}(T)` is `μ_n`-valued |
| all-words `=` maximal linear section | **restated exactly** (321-C) |
| the maximal section, bounded | **OPEN — this is now the whole problem** |

---

## Fences

- **The `300` is a lower bound from random sampling, and it is for an *unconstrained* codimension-2
  subspace.** The real conditions require the two linear forms to be **overlapping cyclic windows of
  a single word**, a constrained family, which was **not imposed**. So `300` does **not** exhibit a
  word with `|Λ| = 300`; it bounds how deep linear sections can be in principle. Imposing the window
  constraint is the next computation and it has not been done.
- The sanity check (random codim-2 space → `0` points) rules out the obvious implementation error
  and is why the `300` is reported at all.
- All measurements are `n = 16`, `p = 65537`, exhaustive over the `8008` complements.
- 321-A is verified at two rungs and two word types against an independent method; it is not proved
  in general, though the derivation is elementary and complete.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** But the all-words quantifier is no longer a statement about all words:
after 321-A the word is `s-k` linear forms, and the question is **how deeply a window-type linear
space can cut one explicit rational variety** — which is what the campaign's census machinery was
built to answer, and which the sampling says can be deep.
