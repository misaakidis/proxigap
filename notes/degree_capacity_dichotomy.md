# The degree–capacity dichotomy: CONFIRMED, with corrected scales

*2026-07-21. Checks the coordinator's structural dichotomy. **Verdict: CONFIRMED**, by a stronger
mechanism than proposed, but with **one scale in the original statement corrected** (the method's
domain is not "exactly the KKH strip" — it lies strictly inside it). All four break-attempts fail;
attempt (d) turns out to *exist* (the fold really is an unbalanced rung) but runs the wrong way.
Numerics: `experiments/degree_capacity_check.py` (lemma verified 5/5 exactly). Treated with the same
scepticism I applied to my own S-descent claim.*

---

## 1. The Fourier lemma — verified, and stated precisely

> **Lemma (coefficient extraction).** Let `p` be prime, `μ_n ⊂ 𝔽_p^×`, `m,w ≥ 1`, `c ∈ 𝔽_p^w`.
> With `p_j(M) = Σ_{a∈M} a^j` (the **power sums**) and `f_t(a) = Σ_{j=1}^{w} t_j a^j`,
> ```
> #{M ⊆ μ_n : |M| = m, p_j(M) = c_j (1≤j≤w)}
>     = p^{−w} Σ_{t∈𝔽_p^w} e_p(−t·c) · [T^m] Π_{a∈μ_n} (1 + T e_p(f_t(a))).
> ```

**Proof (one line).** `Π_a(1+Te_p(f_t(a))) = Σ_{M⊆μ_n} T^{|M|} e_p(Σ_{a∈M}f_t(a))`, and
`Σ_{a∈M}f_t(a) = Σ_j t_j p_j(M)`. So `[T^m]Π = Σ_{|M|=m} e_p(t·p(M))`, and averaging
`p^{−w}Σ_t e_p(t·(p(M)−c))` detects `p(M)=c`. ∎

**Verified exactly** (`degree_capacity_check.py`, 5/5): `(p,n,m,w)` = `(17,8,3,1)`, `(17,8,3,2)`,
`(17,8,4,2)`, `(13,6,3,2)`, `(17,8,2,2)` — direct fibre count equals the Fourier expression to
`10^{−15}` (e.g. `direct=3, fourier=3.000000+6.5e−17i`).

**Two precisions the coordinator asked for.**
- It is the **first `w` power sums** `p_1,…,p_w`, not the top-`w` elementary symmetric functions.
- **The identity needs no hypothesis relating `p` and `w`** — it is pure character orthogonality.
  The `p > w` caveat enters only in the *translation* `E_w ↔ (p_1,…,p_w)` by Newton's identities
  (which needs `1,…,w` invertible). At prize parameters `p ≈ n² > w ≈ n`, so it holds. ✓
- The relevant sums are therefore **Weil sums over `μ_n` of polynomials of degree exactly `w`**,
  confirming the coordinator's framing.

## 2. The parameter geometry — confirmed

`m=(1−δ)n`, `k=ρn`, `w = m−k = (1−δ−ρ)n`. Verified:

| `ρ` | Johnson `δ_J=1−√ρ` | `w/n` at Johnson `=√ρ(1−√ρ)` | capacity `1−ρ` | `w/n` at capacity |
|---|---|---|---|---|
| 1/16 | 0.7500 | 0.1875 | 0.9375 | 0 |
| 1/8 | 0.6464 | 0.2286 | 0.8750 | 0 |
| 1/4 | 0.5000 | 0.2500 | 0.7500 | 0 |
| 1/2 | 0.2929 | 0.2071 | 0.5000 | 0 |

So `w=0` **exactly at capacity** ✓ and `w=√ρ(1−√ρ)n = Θ(n)` **at Johnson** ✓ (max `n/4` at `ρ=1/4`).
Across the interior band `w/n` runs from `√ρ(1−√ρ)` down to `0`.

**CORRECTION to the original statement (the one scale that was wrong).** The coordinator wrote that
`w=O(1)` is "exactly the strip where KKH prove the statement FALSE." It is not — the two scales
differ by `n/log n`:

| regime | `δ` | `w` |
|---|---|---|
| method's domain (`w=O(1)`) | `capacity − O(1/n)` | `O(1)` |
| **KKH-refuted strip** | `capacity − Θ(1/log n)` | **`Θ(n/log n)`** (e.g. `n=2^{20}` → `w ≈ 52\,429`) |
| open interior band | `1−√ρ < δ < capacity − Ω(1/log n)` | `Θ(n/log n) … √ρ(1−√ρ)n` |

The `w=O(1)` regime lies **strictly inside** (closer to capacity than) the refuted strip, since
`1/n ≪ 1/log n`. **The disjointness conclusion is unaffected and in fact strengthened** — the
method's domain is not merely at the refuted boundary, it is past it.

## 3. The mechanism is stronger than degree-degradation

Two facts, the first of which the original argument did not use:

**(i) Completed Weil is vacuous at critical density for EVERY `w ≥ 1`.** With `d=(p−1)/n`,
`1_{μ_n}=(1/d)Σ_{m}ρ^{nm}`, so `|Σ_{a∈μ_n}e_p(f(a))| ≤ (1/d)·d·(w+1)√p = (w+1)√p`, against the
trivial bound `n`. At `n≈√p` this is `≥ 2√p > n`. **Vacuous for all `w≥1`, independent of degree**
(verified: `n=2^{20}`, trivial `1\,048\,576` vs Weil `2\,097\,152`). So the degree question is
downstream of an already-vacuous baseline; the *only* technology beating trivial at `n≈√p` is the
OSV/BGK subgroup line.

**(ii) OSV's saving decays super-exponentially in the degree.** `η_d ≥ c(7ε/9)^{d−1}/(d−2)!`;
`η_2≈5.6·10^{−2}`, `η_4≈8.6·10^{−5}`, `η_8≈2.3·10^{−12}` (`tower_kappa_audit.md §8`). Usable only for
`d ≤ 3–4`, i.e. **`w = O(1)`**.

*(A third, hard obstruction exists but is not binding here: for `w > n/2` one can choose `t` making
`f_t ≡ 0` at `w` points — the `w×w` Vandermonde on distinct nonzero points is invertible — giving
`|S(t)| ≥ 2w−n`, so no nontrivial bound exists at all. This is vacuous for `w ≤ n/2`, which is where
the interior band lives, so (ii) is what binds there.)*

## 4. Break-attempts (a)–(d): all fail

**(a) Slack from needing only `[T^m]` rather than uniform control? NO.** The object is
`e_m({z_a})`, `z_a = e_p(f_t(a))`. But `log Π(1+Tz_a) = Σ_r (−1)^{r+1} T^r p_r/r` with
`p_r({z}) = Σ_a z_a^r = Σ_a e_p(r·f_t(a)) = S(rt)` — **the same degree-`w` Weil sums at scaled
coefficient vectors**. Every natural handle on `e_m` (Newton, log, generating function) routes
through `{S(rt)}_r`, all of degree `w`. A handle on `e_m` that bypasses them *is* the list bound —
circular. No slack.

**(b) Does the `t`-sum concentrate on low-degree/structured `f_t`? NO — and it is mildly
anti-helpful.** The genuine-degree-`w` stratum (`t_w≠0`) is a `(1−1/p)`-fraction of all `t`. The
low-degree stratum (`deg ≤ d`) is exponentially rare (`p^{d−w}`) — but still needs cancellation: its
trivial contribution is `≤ p^{−w}·p^d·C(n,m) = A·p^d ≫ A` for any `d ≥ 1`. So the strata where
bounds *exist* (small `d`) are exponentially rare in count, while the bulk carrying the mass has
degree `≈w` and is uncontrolled.

**(c)/(d) Does the fold trade `w` for `n` — the "unbalanced rung"? IT EXISTS, AND RUNS THE WRONG
WAY.** This was the one attempt with real content. Tracking the triple under a fold rung
(`rung_theorem.md` Cor. 2 + `boundary_term_S.md`): `n→n/2`, `k→k/2`, `m→(m−S)/2`, hence
```
w = m−k  ⟶  (w−S)/2 ,      ρ = k/n  ⟶  ρ  (invariant),      w/n ⟶ w/n − S/n .
```
So **`w/n` strictly decreases** (by `S/n ≈ δ(1−δ)` per rung, `S` measured in `boundary_term_S.md`)
while `ρ` is invariant: the fold **is** an unbalanced rung in `(w,n)`. But smaller `w` means **fewer
constraints, less rigidity**: the mean fibre size `A = C(n,m)/p^w` **grows** as `w` shrinks, and
`w→0` is `δ→capacity`, where the list is exponentially large (`w=0` ⟹ `m=k` ⟹ `Λ ≈ C(n,k)`).
The fold reaches `w=0` after `j* = (1−δ−ρ)/(δ(1−δ)) = O(1)` rungs, landing on a base case that is
trivial and useless. **It trades the analytically-hard regime for the combinatorially false one.**

*(This independently re-derives my `boundary_term_S.md` refutation: the `S`-descent exhausts its
budget in `O(1)` rungs precisely because it is driving `w→0`.)*

## 5. Verdict: DICHOTOMY CONFIRMED

> **The domain where subgroup-exponential-sum technology can say anything (`w = O(1)`, i.e.
> `δ = capacity − O(1/n)`) and the domain where the list statement is open and true
> (`1−√ρ < δ < capacity − Ω(1/log n)`, i.e. `Θ(n/log n) ≤ w ≤ √ρ(1−√ρ)n`) are DISJOINT — and the
> former lies strictly inside the KKH-refuted strip.**

**Consequence, stated plainly.** No improvement in subgroup exponential sums reaches the challenge.
This includes a *full* proof of `max|W| ≪ √(n log n)` (square-root cancellation at `w=1,2`): that
would settle `R_3` and the `w=2` face, which sits at `δ = capacity − 2/n` — deep inside the refuted
strip. The entire fixed-`w` line (`R_3`, the fixed-`w` Halász closure `Λ_max ≤ C_{w,ρ}(p^w/n^{3/2})
max(1,A)`) lives at `δ = capacity − w/n` with `w=O(1)`, i.e. **within `O(1/n)` of capacity**. This
sharpens `core_object.md` rung 6's "fixed-`w` does not reach `w=Θ(s)`" into a geometric statement:
fixed-`w` is not merely a weaker regime, it is the *wrong side of the refuted boundary*.

**Two honest limits on this verdict.**
1. It is a statement about **method reach**, not about truth. The Fourier lemma is exact and remains
   a valid framing; the interior-band statement may well be true. What is ruled out is the *route*
   "improve subgroup exponential sums ⟹ obtain the list bound."
2. It does **not** show the interior band is unreachable by other means — combinatorial arguments,
   or a direct handle on `e_m` not factoring through `{S(rt)}`, remain open. The dichotomy closes one
   programme's relevance, not the target.

## 6. Status

| item | verdict |
|---|---|
| Fourier coefficient-extraction lemma (power sums; no `p>w` needed for the identity) | **[THM, verified 5/5 exactly]** |
| `w=0` at capacity; `w=√ρ(1−√ρ)n` at Johnson; `w=Θ(n)` across the interior | **confirmed** |
| "`w=O(1)` is *exactly* the KKH strip" | **CORRECTED** — KKH strip has `w=Θ(n/log n)`; `w=O(1)` is `δ=cap−O(1/n)`, strictly inside it |
| Completed Weil over `μ_n` vacuous for all `w≥1` at `n≈√p` | **[THM, verified]** — stronger than degree-degradation |
| OSV usable only for `d ≤ 3–4` (`η_d` super-exponential decay) | **confirmed** (`tower_kappa_audit §8`) |
| (a) slack from `[T^m]` | **fails** — Newton/log route through the same degree-`w` sums; direct handle is circular |
| (b) concentration on structured `t` | **fails** — bulk is genuine degree `w`; rare low-`d` stratum still needs bounds |
| (c)/(d) unbalanced rung trading `w` for `n` | **exists but runs the wrong way** — `w/n` falls, rigidity falls, `A` grows, base is useless |
| **The dichotomy** | **CONFIRMED** (method domain ∩ open domain = ∅; method domain ⊂ refuted strip) |
