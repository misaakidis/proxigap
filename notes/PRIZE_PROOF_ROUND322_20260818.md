# THE PRIZE — ROUND 322 (computed + correction): **the deep linear sections are degenerate — `1001` agreement sets, `1` codeword** — the window-constrained search found a word with `1001 = C(14,4)` complements satisfying both rung-2 conditions, and the direct count gives **one distinct codeword**; the mechanism is exact and is R307-A's again: the word's top window `u` is a **rank-`r` Prony sequence**, the `r` conditions collapse to `V_T(μ_i) = 0`, i.e. `1/μ_i ∈ T`, so the family is `\{T ⊇ \{x_1,\dots,x_r\}\}` of size `C(n-r,|T|-r)` — **verified: the common points of all `1001` complements are exactly the two Prony reciprocals** — and such a word is simply at Hamming distance `r` from the code; hence **321-C/D is corrected: the maximal linear section counts agreement SETS, `\sum_c C(|A_c|,s)`, not codewords**, and bounding it does *not* bound the list

**2026-08-18.** Instruction: continue. R321 named the next computation — impose the window
constraint. Done; it produced a larger number and a correction that removes the route.

---

## 1. The computation

At `n = 16, k = 8, s = 10` the two conditions are `\langle u^{(1)},v(T)\rangle = \langle
u^{(0)},v(T)\rangle = 0` for the two **overlapping cyclic windows** `u^{(1)} = (w_9..w_{15})`,
`u^{(0)} = (w_8..w_{14})` of one word. Randomised search over that constrained family
(3000 trials, solving for `u` through three chosen complements):

> **best found: `|\{T\}| = 1001` of `8008`** — against `300` for unconstrained codim-2 sections and
> `0` for a random one. `1001 = C(14,4)`.

## 2. 322-A — and it is one codeword

Reconstructing the word from the witness `u = (w_8..w_{15})` and counting **distinct** codewords by
direct interpolation:

| | value |
|---|---|
| agreement sets `S` passing both conditions | **1001** |
| **distinct codewords** | **1** |
| points common to *every* one of the 1001 complements | **`\{α^1, α^{10}\}`** — exactly two |

> ### **322-A.** The deep section is **degenerate**: `1001 = C(14,10)` agreement sets, all of them subsets of a single `14`-point agreement locus. The word is at Hamming distance `2` from the code. **Section depth is not list size.**

## 3. 322-B — the mechanism, exactly, and it is Prony rank again

Write `V_T(y) := \sum_d(-1)^de_d(T)y^d = \prod_{x∈T}(1-xy)`. Then `\langle u^{(j)},v(T)\rangle =
\sum_d u_{d+j}\,[y^d]V_T`. If the window `u` is a **rank-`r` Prony sequence**,
`u_d = \sum_{i=1}^{r}A_i\mu_i^{\,d}`, then

> `\langle u^{(j)},v(T)\rangle \;=\; \sum_i A_i\mu_i^{\,j}\,V_T(\mu_i),`

and the `r` conditions `j = 0,\dots,r-1` form a Vandermonde system in `(V_T(\mu_1),\dots,V_T(\mu_r))`,
nonsingular for distinct `\mu_i` and nonzero `A_i`. Hence

> ### **322-B.** `\;\text{conditions} \iff V_T(\mu_i) = 0 \ \forall i \iff \mu_i^{-1} ∈ T \ \forall i.` The family is `\{T ⊇ \{\mu_1^{-1},\dots,\mu_r^{-1}\}\}`, of size `C(n-r,\,|T|-r)`, and the word is at Hamming distance `r` from the code. **Verified**: the `1001` complements all contain exactly `\{α^1,α^{10}\}`, and `C(14,4) = 1001`.

R307-A's **bond dimension = Prony rank** appears for the third time in this campaign, here as the
*degeneracy classifier*: **low Prony rank of the word's top window = trivially deep section = no
list.**

## 4. 322-C — the corrected bookkeeping, and what the real object is

Two agreement sets give the same codeword iff both sit inside `A_c := \{x : w(x) = c(x)\}`. So

> `\#\{T \text{ passing the conditions}\} \;=\; \sum_{c∈\mathcal C} \binom{|A_c|}{s}, \qquad |Λ(w)| \;=\; \#\{c : |A_c| ≥ s\}.`

> ### **322-C.** The linear-section count is the **binomial transform** of the agreement-weight profile, and the list size is the profile's **support above `s`**. Maximising the section count maximises `\binom{|A_c|}{s}` — i.e. rewards words *close to* the code — while the prize asks for the support. **The two are opposite extremes of the same sum, which is exactly R136's excess-profile bookkeeping.**

Checks against known data: R125's word has `715` sets and `715` **distinct** codewords — the
non-degenerate extreme, every `A_c` of size exactly `s` — which is why it is an attack. The witness
here has `1001` sets and `1` codeword — the degenerate extreme.

## 5. Corrections to 321

- **321-C/D is corrected.** "Maximal linear section" is the *set* count `\sum_c\binom{|A_c|}{s}`,
  not the list. The measured `300` (unconstrained) and `1001` (window-constrained) are section
  depths; the second is now known to be one codeword, and the first was never checked.
- What survives from 321 intact: **321-A** (the condition, derived and verified two ways) and
  **321-B** (R125 as a corollary). The reframing of the *question* survives only with the binomial
  deconvolution attached.

---

## Fences

- All measurements are `n = 16`, `p = 65537`, exhaustive over the `8008` complements; the witness
  word's codeword count is by direct Lagrange interpolation, independent of the condition formula.
- The `300` from 321 was **not** re-examined for degeneracy. It is very likely the same phenomenon
  and should be assumed degenerate until checked.
- 322-B is proved for windows that are *exactly* rank-`r` Prony sequences; a general window is not
  of that form, and the classification of near-Prony windows is not done.
- The search is randomised (3000 trials) and reports a **lower** bound on the section depth. No
  claim is made that `1001` is maximal.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** This round closed a route rather than opening one: deep linear sections
are cheap and mean nothing, because they are words sitting next to the code. The quantity that
matters is the **support** of the agreement-weight profile, not its binomial transform — and the
Prony rank of the word's top window is what separates the two.
