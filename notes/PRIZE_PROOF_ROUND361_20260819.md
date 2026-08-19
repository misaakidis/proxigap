# THE PRIZE — ROUND 361 (proved + measured): **the pencil realization theorem, and a new named obligation inside T4** — (361-A, **proved and verified `10/10` against brute force over all `γ ∈ 𝔽_p`**) for the monomial pencil `(x^{s_0}, x^{s_0-j})`, `1 ≤ j ≤ a`, `k = s_0-a`: `S` witnesses badness at `γ` **iff** `e_i(S) = 0` for every `i ≤ a` with `i ≠ j`, **and** `γ = (-1)^je_j(S)` — the mutual clause being automatic since `\deg x^{s_0-j} ≥ k` — so `\;\#\{\text{bad }γ\} = \#\{\text{distinct }(-1)^je_j(S)\}\;` over that family, an exact and computable description of a pencil's bad set; (361-B) measured at seven orders with `p`-independence confirmed at `10^6` and `10^9`: the **antipodal shape `j = a` dominates at `5/7` orders and ties at one — but *loses* at `n = 16`** (`41` against `49`), and the small-`p` inflation R142 warned of is reproduced exactly (`118 \to 70` at `n=16` between `p≈250` and `p≈10^6`); (361-C, **the finding**) therefore R331's identification of the antipodal pencil as T4's extremal candidate is **not automatic**: the competing pencil's family is `\{S : e_2(S) = 0\}`, and **bounding `\#\{S ⊂ μ_{256} : |S| = 130,\ e_2(S) = 0\}` is a necessary sub-obligation of T4 that the campaign has never named** — its heuristic value is `2^{-3.3}` and both *known* structured sources vanish at exactly the prize's parameters (a zero-sum `65`-subset of `μ_{128}` cannot exist, `65` being odd; `μ_4`-coset unions need `4 \mid 130`), yet `n = 16`'s measured `70` proves **unknown sources exist**, so the obligation is real and open; and (361-D) for a *general* pencil at rung 2 the two conditions are affine in `γ`, so solvability is the vanishing of one `2\times2` **Wronskian determinant** (R297's) and `γ` is then determined — hence **T4 at threshold 130 reduces to "the largest family cut by one linear condition on symmetric functions", which is S2's own rung-1 max-fibre object: T3 and T4 share their core**

**2026-08-19.** Proved + computed (`experiments/pencil_realization_20260819.py`,
`experiments/e2_family_20260819.py`). Continues R360-A from words to pencils, aimed at the
campaign's top-ranked open item.

---

## 1. 361-A — the pencil realization theorem

> **Theorem.** `ℒ = μ_n`, pencil `(f_1,f_2) = (x^{s_0},\,x^{s_0-j})` with `1 ≤ j ≤ a`,
> `k = s_0-a`, threshold `s_0`. Then `S` (`|S| = s_0`) witnesses badness at `γ` **iff**
> ### `\;e_i(S) = 0\ \ \forall\, i ≤ a,\ i ≠ j,\qquad\text{and}\qquad γ = (-1)^j e_j(S).`
> Consequently `\#\{\text{bad }γ\} = \#\{\,(-1)^je_j(S)\ :\ S \text{ in that family}\,\}` — a count
> of **distinct values**, per 331-A1.
>
> *Proof.* The interpolant of `(f_1+γf_2)|_S` of degree `< s_0` is `x^{s_0} + γx^{s_0-j} - V_S(x)`,
> whose coefficient at degree `s_0-i` is `(-1)^{i+1}e_i(S)` for `i ≠ j` and
> `(-1)^{j+1}e_j(S) + γ` at `i = j`. Degree `< k = s_0-a` is exactly the displayed system. The
> *mutual* clause is automatic: `f_2 = x^{s_0-j}` has degree `s_0-j ≥ s_0-a = k`, so `f_2` is its
> own interpolant on `S` and is not a codeword — the pair never jointly agrees. `∎`

**Verified `10/10`** against the definition itself — brute force over every `γ ∈ 𝔽_p` and every
`S` — at `(n,s_0) = (12,6), (16,8), (18,10), (12,8), (16,10)` and `j = 1,2`.

## 2. 361-B — the monomial-pencil landscape, measured

At `p ≈ 10^6` and `p ≈ 10^9` (identical, so the families are **structural**, not background):

| `n` | `s_0` | `\|\{e_1=0\}\|` (crystal) | `\|\{e_2=0\}\|` | bad `γ`, `j=2` | bad `γ`, `j=1` | winner |
|---|---|---|---|---|---|---|
| 12 | 6 | 24 | 18 | 13 | 13 | tie |
| 14 | 8 | 35 | 14 | **35** | 14 | `j=2` |
| **16** | 8 | 70 | **70** | 41 | **49** | **`j=1`** |
| 18 | 10 | 162 | 234 | **117** | 72 | `j=2` |
| 20 | 10 | 256 | 46 | **121** | 41 | `j=2` |
| 22 | 12 | 462 | 22 | **462** | 22 | `j=2` |
| 24 | 12 | 1420 | 1384 | **289** | 121 | `j=2` |

Two readings. The crystal grows smoothly (the proved enumerators; rate `0.382 \to 0.436`), while
`\{e_2 = 0\}` is **erratic** — large when `3 \mid n` or `4 \mid n`, and a *single scaling orbit* of
size `n` at `n = 14, 22`. And **R142's small-`p` warning reproduces exactly**: at `p ≈ 250` the
`j = 1` family at `n = 16` reads `118`, at `p ≥ 10^6` it reads `70` — the excess was background.

## 3. 361-C — a necessary sub-obligation of T4, previously unnamed

R331 nominated the antipodal pencil as T4's extremal candidate on the strength of the
free-condition law. 361-B shows the nomination is **not automatic**: at `n = 16` the `j=1` pencil
beats it. Since T4 quantifies over *all* pencils, the `j=1` shape must be bounded too, and by
361-A its bad set is at most its family:

> ### **New obligation (T4-b).** Bound `\;\#\{S ⊂ μ_{256} : |S| = 130,\ e_2(S) = 0\}\;` — the
> `j=1` pencil's family at the prize's answer point. If it exceeds `2^{127}`, **T4 fails and the
> MCA answer is `125/256`**, regardless of the antipodal pencil.

What is known, and it is thin:

- **Heuristic**: `\binom{256}{130}/p = 2^{251.7-255} = 2^{-3.3}` — essentially empty.
- **Both known structured sources vanish at exactly these parameters.** An antipodal `S` has
  `e_2 = -\sum_i x_i^2`, so `e_2 = 0` needs a zero-sum `65`-subset of `μ_{128}` — impossible,
  `65` being odd and the two-power crystal carrying only even sizes. And `μ_4`-coset unions
  (which have `e_1 = e_2 = e_3 = 0`) need `4 \mid 130` — false. *The same parity that kills the
  rung-2 crystal kills both.*
- **But unknown sources exist**: at `n = 16, s_0 = 8` the two known sources give `6` and `6`, and
  the measured family is **`70`**. So `58` members are unaccounted for, and no argument in the
  campaign bounds them.

## 4. 361-D — general pencils reduce to S2's object

For an arbitrary pencil at rung `a = 2`, the two membership conditions are affine in `γ`:
`L_i(S) + γM_i(S) = 0`, `i = 1,2`. A common solution exists iff

> `\;L_1(S)M_2(S) - L_2(S)M_1(S) = 0\;` — **one** condition on `S` (R297's `2\times2` Wronskian
> determinant, rediscovered here as the pencil's own locus) — and then `γ = -L_1/M_1` is
> determined, which is 331-A1 again.

> ### Hence **T4 at threshold 130 = "how large can the image of the `γ`-map be, over all pencils, on a locus cut by one condition on `S`"** — and the family side of that is exactly the **rung-1 maximum-fibre problem** the S2 program was built for. **T3 and T4 share their core**; they differ only in what is read off the fibre (a codeword count versus a value count).

## 5. Status

```
361-A  PROVED + verified 10/10 vs brute force: monomial pencils have an exact bad-gamma
       description; the mutual clause is automatic for j <= a.
361-B  MEASURED, p-independent: antipodal shape dominant (5/7) but NOT universal -- it loses
       at n = 16.  R142's small-p inflation reproduced exactly.
361-C  NEW OBLIGATION T4-b: bound #{|S| = 130, e_2(S) = 0} at n = 256.  Heuristic 2^-3.3;
       both known structured sources empty by the prize's own parity; unknown sources exist
       (n = 16 has 70 against 12 explained).  If it exceeds 2^127, T4 fails.
361-D  general rung-2 pencils: solvability = one Wronskian determinant condition, gamma then
       determined => T4 reduces to S2's rung-1 max-fibre object.  T3 and T4 share their core.
OPEN   T4-b (new, small, concrete); and the standing (H)/287-B, T3, T4, T5,
       PrizeFieldInhabited.
```

## Fences

361-A is proved in full and verified against the definition by exhaustive brute force over `γ` at
five parameter sets (small `p`, chosen so the brute force is feasible — the *theorem* is
`p`-independent). 361-B's tables are exhaustive over all `\binom{n}{s_0}` subsets; "structural"
means the counts agree at `p ≈ 10^6` and `10^9`, not that a structure has been identified — at
`n = 16` most of `\{e_2=0\}` is **unexplained**. 361-C's heuristic is the usual `\binom{n}{s}/p`
count and is not a bound; the two vanishing arguments are exact at `s_0 = 130` but do **not**
constitute a proof that the family is small — that is precisely the open obligation. 361-D's
determinant reduction is elementary linear algebra in `γ` and matches R297's Wronskian; the claim
that the family side "is" S2's object is a statement about the *shape* of the problem (one linear
condition, maximum fibre), not an identification of the two conditions. All small-`n` phenomena
carry the usual caveat; `n = 16` is the only two-power order tested at rung 2 and is the one where
the antipodal shape loses. No claim here bears on the standing open items.

**The prize is not proved.** But T4 now has an exact description of what a pencil's bad set *is*,
a measured landscape showing the antipodal candidate is dominant without being automatic, and one
new obligation small enough to state in a line: **how many `130`-sets in `μ_{256}` have vanishing
second symmetric function?**
