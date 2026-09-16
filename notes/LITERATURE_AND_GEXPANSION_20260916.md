# Literature review, and a proved exact valuation on a stratum

*2026-09-16. Harness `experiments/ns1003em_gexpansion.py` (8 s, `PASS M1 … M5`). Scratch
`rstar.py`, `rstar2.py`, `gw.py`, `big.py`.*

**The conjecture is not proved.** What follows is an honest literature review, one new theorem that
settles a stratum, and two negative findings that narrow where a full proof could come from.

---

## 1. Literature review

The object is: `h = 2^k`, `ζ = ζ_{2h}`, `T ⊂ ℤ/2h` an **antipodal transversal** (fold-injective: at
most one of `c`, `c+h`), and `e_j(T)` the elementary symmetric function of `{ζ^c : c ∈ T}`. The
question is an **upper bound on `v_𝔭(e_j(T))`** at the prime above 2.

### 1.1 What exists, and what it settles

| line | what it gives | why it is not enough |
|---|---|---|
| **Lam–Leung**, *On vanishing sums of roots of unity* (J. Algebra 224 (2000)) — and Conway–Jones, Mann before it | The **complete** answer at `v = ∞`: a vanishing sum of `N`-th roots of unity has length in `ℕp_1 + … + ℕp_r`; at `N = 2^m` the relation module is spanned by `ζ^c + ζ^{c+h}`. | It is an *exact-zero* statement. There is **no analogue for any finite threshold** — nothing says when `2 \mid x` or `8 \mid x`. |
| **Littlewood's factorisation**, and its modern treatments — Albion–Ayyer–Rains–Warnaar, *Universal characters twisted by roots of unity* (arXiv:2212.07343, Algebraic Combinatorics 2023); Ayyer–Kumari, *Factorization of classical characters twisted by roots of unity* (J. Algebra 2022) | `s_λ` at variables `\{ζ_t^j x_i\}` **vanishes unless the `t`-core of `λ` is empty**, and otherwise factors through the `t`-quotient. This is exactly the shape of a vanishing criterion for Schur minors. | It needs the variable set to be a **full orbit** under `μ_t`. Ours is a **transversal** — one element from each pair `\{x, −x\}` — i.e. the opposite extreme. The theorem does not apply, and I found nothing that covers transversals. |
| Cyclotomic integers of small norm — Cassels; Calegari–Morrison–Snyder, *Cyclotomic integers, fusion categories, and subfactors* (Comm. Math. Phys. 2011) | Strong control of cyclotomic integers by their **house** / archimedean size. | Archimedean. This session's `ns1003eg`/`ns1003eh` prove the hard configurations have **equal** absolute value at every archimedean place, so this cannot separate them. |
| "Upper bounds for cyclotomic numbers" (e.g. arXiv:1903.07314, arXiv:1109.6539) | Bounds on *cyclotomic numbers* in the finite-field sense `(a,b)_e`. | A different object that happens to share a name. |
| 2-adic valuation literature — Stirling numbers (arXiv:0707.3104, arXiv:1812.04539), quadratic sequences (arXiv:2012.10332) | Exact 2-adic valuations of named integer sequences. | Integer sequences, not cyclotomic integers indexed by a transversal. |
| Stickelberger, Ax–Katz, McEliece, Adolphson–Sperber, Newton polygons | The standard `p`-adic toolkit. | **All bound valuations from below.** We need an upper bound. This is the structural reason the toolkit is the wrong shape, and it is worth stating once: no classical theorem in this area bounds a valuation above. |

### 1.2 The verdict

**The exact question is not in the literature.** The closest true statements are Lam–Leung
(complete, but only at `∞`) and Littlewood (the right shape, but for full orbits). The gap between
them — *a quantitative Lam–Leung for transversals* — is the open problem this campaign has been
circling, and naming it that way is the most useful thing the review produces.

---

## 2. The g-expansion `[P]` + `[T]`

Put `g_c := 1 − ζ^c`, so `ζ^c = 1 − g_c` and `g_0 = 0`. With `A := 1 + u`,

`E_T(u) = ∏_{c∈T}(1 + ζ^c u) = ∏_c (A − u\,g_c) = Σ_r (−u)^r A^{t−r} e_r(g)`,

and reading the coefficient of `u^j`:

> **(\*)** `e_j(T) = Σ_{r=0}^{j} (−1)^r C(t−r,\,j−r)\; e_r(g)`.

Verified coefficient-wise on all 41 848 layers of every fold-injective `T` at `n = 8, 16` (M1).
Two exact facts make it usable:

> **(V)** `v(g_c) = 2^{v_2(c)}` for `c ≠ 0` — because `ζ^c` is a primitive `2^{k+1−v_2(c)}`-th root
> of unity and `v(1 − ζ_{2^m}) = h/2^{m−1}`.
>
> **(L)** By Lucas, `C(t−r, j−r)` is **odd** ⟺ `(j−r) \;\&\; (t−j) = 0`. **The mask `t−j` does not
> depend on `r`** — that is what makes the next definition well posed.

---

## 3. The theorem `[P]`

> ### (RSTAR)
> Let `T ⊂ ℤ/2h` be fold-injective, `t = |T|`, `0 < j < t`, and `o := \#\{c ∈ T : c \text{ odd}\}`.
> Let
> `r^* := \min\{r ≥ 0 : (j−r)\,\&\,(t−j) = 0\}` (it exists — `r = j` always works).
>
> **If `C(o, r^*)` is odd and `r^* < h`, then `v(e_j(T)) = r^*`.**
>
> In particular `e_j(T) ≠ 0` and `8 ∤ e_j(T)`: **(K1) and (DEPTH2) both hold there, at depth 0.**

**Proof.** Split `(\*)` into three ranges.

- `r < r^*`. By minimality of `r^*`, `C(t−r, j−r)` is even, so `v₂ ≥ 1` and that term has valuation
  `≥ h + v(e_r(g)) ≥ h > r^*`.
- `r > r^*`. Every `g_c` with `c ≠ 0` has `v(g_c) ≥ 1`, so a product of `r` distinct ones has
  valuation `≥ r`; hence `v(e_r(g)) ≥ r > r^*`, and the binomial factor only adds.
- `r = r^*`. Here `C(t−r^*, j−r^*)` is odd, so the term is `e_{r^*}(g)` up to sign. In
  `e_{r^*}(g) = Σ_{|S| = r^*} ∏_{c∈S} g_c` a term has valuation `Σ_{c∈S} 2^{v_2(c)} ≥ r^*`, with
  **equality iff every `c ∈ S` is odd** — so the minimising `S` are exactly the `r^*`-subsets of the
  odd elements, and there are `C(o, r^*)` of them. Each minimal term is `\text{unit}·π^{r^*}`, and
  the residue field is `𝔽_2`, so every one of those units is `1 \bmod π`: their sum is
  `C(o, r^*) \bmod π`, nonzero exactly when `C(o, r^*)` is odd. Hence `v(e_{r^*}(g)) = r^*`.

The minimum over `r` is therefore attained **uniquely**, at `r = r^*`, with value `r^*`; the
ultrametric gives `v(e_j(T)) = r^*`. ∎

The degenerate case `r^* = 0` is `C(t,j)` odd, where `C(o,0) = 1` and the theorem returns `v = 0` —
so **(RSTAR) contains the `C(t,j)`-odd free gate** as a special case, and the free gate is the
`r^* = 0` slice of a one-parameter family.

### 3.1 Coverage, and its decay `[T]`

The strongest run is scratch `rstar2.py`, **exhaustive at `h = 8` and `h = 16`**:

| `h` | 8 | **16** | 32 | 64 |
|---|---|---|---|---|
| scan | exhaustive | **EXHAUSTIVE** | sampled | sampled |
| layers | 10 206 | **143 489 070** | 63 795 | 25 932 |
| **fires** | 76.7 % | **70.4 %** | 61.9 % | 57.3 % |
| **wrong** | 0 | **0** | 0 | 0 |
| max `v` where it fires | 3 | 7 | 15 | 31 | `= h/2 − 1` exactly |
| max `v` where it does not | 8 | 30 | 50 | 106 |

**Zero violations in 143 million layers at `h = 16`.** And the maximum valuation the theorem ever
returns is exactly `h/2 − 1` at every conductor tested — always far below `h`, hence always depth 0.

But **the coverage decays with the conductor**, 77 → 70 → 62 → 57 %. So this is a stratum theorem,
not a route to the conjecture by itself. And the deepest record at every conductor is *necessarily*
in the complement, because where (RSTAR) fires the depth is 0.

The complement is exactly **`C(o, r^*)` even**: the minimal terms of `e_{r^*}(g)` cancel in `𝔽_2`
and the valuation moves up. That is the same 2-adic degeneracy as everywhere else in this problem —
residue field `𝔽_2`, so tied leading digits always cancel.

### 3.2 The second digit, on the all-odd stratum `[P]` + `[T]`

§3.1's gap is the sub-problem "compute `v(e_r(g))`". Here is its next digit, derived rather than
fitted.

For `c` **odd**, `1 − ζ^c = π·u_c` with `u_c = [c]_ζ = 1 + ζ + ⋯ + ζ^{c−1}` a **cyclotomic unit**;
so if every element of `T` is odd then `e_r(g) = π^r e_r(u)` exactly. Expanding `ζ = 1 − π`:
`[c]_ζ = c − C(c,2)π + O(π²)`, and `c` odd means `c ≡ 1 \bmod π^h`, so

> `u_c ≡ 1 − m_c π \pmod{π²}`, where `m_c = C(c,2) \bmod 2` is **the second bit of `c`**.

Each `c` lies in `C(o−1, r−1)` of the `r`-subsets, so

> `e_r(u) ≡ C(o,r) − π·C(o−1,r−1)·M \pmod{π²}`, with `M = \#\{c ∈ T : c ≡ 3 \bmod 4\}`,

and therefore

> **(RSTAR-2)** `v(e_r(g)) = r` if `C(o,r)` is odd (this is (RSTAR)'s case);
> `= r+1` if `C(o,r)` is even **and** `C(o−1,r−1)·M` is odd;
> `≥ r+2` otherwise.

No exceptions in all **26 004** pairs `(T, r)` with `T` all-odd and fold-injective at `h = 4, 8, 16`
(13 496 / 3 668 / 8 840 in the three cases).

**Scope, stated plainly.** All-odd fold-injective `T` have `t ≤ h/2` — they live on the odd
sublattice — so this is a sub-family, not the general case. But it is the first digit past
(RSTAR), it is derived from the cyclotomic-unit expansion rather than fitted, and it shows the
sub-problem has an explicit digit expansion **driven by the binary digits of `c`**. That is the
shape a full solution of `v(e_r(g))` would have.

### 3.3 The ceiling of the whole route `[P]` + `[T]`

An upper bound on `v(e_j(T))` from `(\*)` needs the minimum over `r` of
`h·v_2(C(t−r,j−r)) + v(e_r(g))` to be **attained once** — then the ultrametric turns it into an
equality. That is the ceiling of the route, whatever anyone ever learns about `v(e_r(g))`:

| `h` | 4 | 8 |
|---|---|---|
| minimum **unique** | 136 (**100 %**) | 28 176 (**99.1 %**) |
| (RSTAR) fires | 80 (58.8 %) | 21 952 (77.2 %) |
| `v = min` when unique | 136/136 | 28 176/28 176 |

So the route reaches **about 99 %**, not (RSTAR)'s 77 %, and **the entire gap between them is the
single sub-problem "compute `v(e_r(g))`"** — the valuation of an elementary symmetric function of
`\{1 − ζ^c : c ∈ T\}`, whose factors have **explicitly graded** valuations `2^{v_2(c)}`. That is a
far more structured object than `e_j(T)` itself, and it is now the thing to attack.

The residual **0.9 %** at `h = 8` is where the minimum **ties**. There this route gives no upper
bound at all, by any method of computing `v(e_r(g))` — a hard ceiling, not a gap in effort.

### 3.4 `[X]` Two guesses for the complement, refuted

The complement needs `v(e_r(g))` in general. Its terms have valuation `Σ_a m_a 2^a`, determined by
the **level profile** `n_a := \#\{c ∈ T : v_2(c) = a\}`, which suggests two things. Both are false
(scratch `eg.py`):

1. **"`v(e_r(g))` depends only on `(n_a)`"** — true at `h = 4` (39 profiles, no clash), **false at
   `h = 8`**: two sets with the same profile give different valuations.
2. **"`v(e_r(g)) = W_r := \min\{W : N_r(W) \text{ odd}\}`"**, with `N_r(W)` read off
   `∏_a (1 + x y^{2^a})^{n_a} \bmod 2` — holds on 83 % at `h = 4` and 85 % at `h = 8`, and **is not
   even an upper bound**: `v > W_r` in 11 % resp. 6 % of cases. The reason is exactly the failure
   mode of this whole problem: a level below `W_r` with an **even** count does not vanish, it moves
   up — and it can land on `W_r` and cancel it.

Recorded so it is not re-tried.

---

## 4. Two negative findings

**(a) §93's criterion does not reach the deepest family `[T]`.** §93(c) proves: with
`W = \mathrm{span}\{β_v\} ⊆ 𝔽_2^2` and `γ` the ground band's digit, `γ ∉ W` ⟹ depth `≤ 2` for all
`2^{|V|}` sections. Computing `γ` and `W` on the wall fold `V = ℤ/h ∖ \{0,d\}` (scratch `gw.py`):

| `h` | 32 | 64 | 64 | 128 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|---|
| `d` | 16 | 16 | **32** | 16 | **64** | **128** | **256** |
| `γ` | (1,0) | (0,1) | **(0,0)** | (0,1) | **(0,0)** | **(0,0)** | **(0,0)** |
| `γ ∉ W` | yes | yes | **no** | yes | **no** | **no** | **no** |

For `d = h/2` — **the family where every depth maximum lives** — `γ = (0,0)`, which is in every `W`,
so the criterion is vacuous there at every conductor tested. §93's route as stated cannot prove
(DEPTH2) on the family that matters; it would need §93(c)'s case (ii), where `(r_2, r_3)` decide.

**(b) The `k = 9` climb confirms the flattening `[M]`.** Scratch `big.py`: `v_max = 1284` at
`h = 512`, i.e. `2.5078h`, with `3h − v_max = 252`. The excess over `5h/2` across `k = 6,7,8,9` is
`0, +4, +4, +4` — **a constant**, and the slack to `3h` is `32, 60, 124, 252`, doubling.

---

## 5. What is and is not settled

**Proved here:** the expansion `(\*)`, the facts (V) and (L), and (RSTAR) — an *exact* valuation
`v(e_j(T)) = r^*`, hence (K1), (DEPTH2) and depth 0, on a stratum covering roughly half to three
quarters of all layers at the conductors measured.

**Not proved:** (DEPTH2) remains a conjecture. **`[X]` (ZOS) — its generalisation from `Q = 1` to
all DFT minors, which is what would have carried S1c and S2 — was REFUTED later the same day**
(`notes/ONE_CONJECTURE_ZERO_OR_SHALLOW_20260916.md`, harness `ns1003ej` Z7): a pair-free `S` at
`h = 16` has a **nonzero** `5 × 5` minor divisible by 8. Everything proved in this note is at
`Q = 1` and is unaffected. (RSTAR)'s coverage decays with `h`, its
complement contains every deep record by construction, and §4(a) closes the one route the repo had
toward the deepest family. **(K1) alone would still not prove prize safety** —
`THE_OCTAVE_CHAIN.md` Finding 1 (`:1566`): the safety half also needs S1c, S1e, **S2 (general
lines — unowned)**, S3, S4.

## Fence

§1 is a survey with citations; no claim there is used as an input. `(\*)`, (V), (L) and (RSTAR) are
proved, using only: the binomial expansion, `v(1 − ζ_{2^m}) = h/2^{m−1}`, Lucas's theorem, and the
fact that the residue field is `𝔽_2`. §3.1 and §4 are `[T]`/`[M]` at the stated conductors.

**The prize is not proved.**
