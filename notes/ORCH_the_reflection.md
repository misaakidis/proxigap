# THE REFLECTION. Three retractions, then the repair. **§3 of `ORCH_the_square_root_point.md` is false
# for an elementary reason I should have caught: `χ(0) = 1`, so `S_j(0) = A_j^⊥` identically and
# `θ_j(0) = 1`.** Redoing the accounting for `Λ` instead of the relaxation `N_δ` gives required saving
# **`θ = 0.99994`, not `1/2`** — the cancellation needed is essentially **total**, and since at `f = 0`
# every shell is maximal while `Λ = 1`, **no per-shell bound on `S_j` can ever suffice.** That is the
# surviving theorem. The repair to the symmetry side is better than the thing it replaces: the group
# is not the torus but the **dihedral** group `⟨T, R⟩`, `R : f(x) ↦ x^{k−1}f(1/x)`, i.e.
# **`a_j ↦ a_{n+k−1−j}` — palindromic syndromes.** `R` is inversion on the circle, so **the extremal
# received word is REAL, not rotation-symmetric.** And since a `2`-power domain forces odd
# characteristic, for a prime field **`D_n` is the entire monomial automorphism group** — the dihedral
# conjecture is the complete symmetry statement, and it would reduce the prize to **`62` conjugacy
# classes.**

*Adjudicating `EXPT_the_symmetry_conjecture_is_false_for_the_torus.md` (agent's work, exact rational
and cyclotomic arithmetic). The measurement is decisive against me in three places and I take it.
**[verify]** marks my hand arithmetic.*

---

## 0. RETRACTIONS

| claim | where | verdict |
|---|---|---|
| "`Λ` sees only `nΔ` of the `n` dual shells" | `square_root_point` §1 | **FALSE for `Λ`.** True of `N_δ`. `Λ/\|𝒞\| = Σ_j ν_j S_j` with `ν_j ≠ 0` for essentially all `j`. |
| "`Λ ≤ N_δ`, so bound `N_δ`" | §2 | **Correct as an inequality, useless as a programme.** `N_δ(0) = C(n,δn) = 2^{1048519}` while `Λ(0) = 1`. The relaxation is maximally lossy at structured `f` — i.e. exactly where the prize lives. |
| "the prize is `\|S_j(f)\| ≤ (A_j^⊥)^{1/2+ε}`" | §3 | **FALSE.** `χ(0)=1 ⟹ S_j(0) = A_j^⊥`, so `θ_j(0) = 1` exactly, in every measured cell. Would need `L ≥ 2^{1048547.75}` against the claimed `2^{156.25}` — short by `2^{1048391.5}`. |
| "the extremal word has maximal torus stabiliser" | §4 | **FALSE.** `42/50` cells at `n=8`; the `8` failures are `(q, d=3)` for every `q` of characteristic `≠ 3`, where **every** maximiser has trivial stabiliser and the gap *grows* with `q` (`Λ₃ = 7` fixed, symmetric branch `→ 2`). Also fails at `n=16, d=7` (`Λ ≥ 715` vs `672`). |

**Verified, and it matters:** §1's *identity* is exact — `109/109` checks in `ℤ[ζ_p]` at three cells.
One correction: `A_{n−d}^⊥ = C(n,d)(q^{g}−1)`, not `C(n,d)q^{g}`. All three `[verify]` items of that
note check out to 4–6 digits (`2097095.508`, `1083365.49`, `θ = 0.4999890`).

## 1. THE MISS, owned

`S_j(f) = Σ_{y∈𝒞^⊥, wt(y)=j}χ(y·f)`. At `f = 0` every term is `χ(0) = 1`. So `S_j(0) = A_j^⊥` — the
trivial bound is *attained*, with zero cancellation, at the one word where the truth is smallest. Any
statement of the form "`|S_j(f)| ≤ (\text{small})` for every `f`" is therefore dead on arrival. I
built a "canonical form" on top of a quantifier that its own boundary case refutes, and the check is
one line.

**Where the loss actually sits.** `N_δ(f) = Σ_{e}C(n−wt(e),\,δn−wt(e))` weights each list element by
how many `δn`-sets contain its support. A single element of weight `0` contributes `C(n,δn)`. So the
step `Λ ≤ N_δ` is not slightly lossy — at `f ∈ 𝒞` it is lossy by `2^{1048519}`. **No bound on the
character sum can repair a relaxation that is already false by `2^{10^6}` before the sum is touched.**

## 2. THE CORRECTED ACCOUNTING — and the theorem that survives

Redo §3's computation for `Λ` rather than `N_δ`. The trivial bound is unchanged,
`Σ_j |ν_j| A_j^⊥ ≈ 2^{2097085.5}`, but the requirement drops by the factor `q^{\,nΔ} = 2^{1048576}`
that made the old ratio look like a square root:

> **required saving `θ = \dfrac{2097085.5 − 128}{2097085.5} = 0.99994`.** **[verify]**
> **The cancellation the prize needs is essentially total, not square-root.**

And total cancellation is exactly what happens generically — at `f = 0` the sum collapses from
`2^{2097085}` to `1`. So:

> **Theorem (no per-shell bound suffices).** At `f = 0`, `|S_j(f)| = A_j^⊥` for every `j`, and
> `Λ(f) = 1`. Hence there is **no function `L(·)` such that `|S_j(f)| ≤ L(A_j^⊥)` for all `f` implies
> any nontrivial bound on `Λ`.** All of the cancellation carrying `Λ` from `2^{2×10^6}` down to `O(1)`
> is **inter-shell**, in the alternating coefficients `ν_j` of the ball indicator.

This is the sharp form of `ORCH_the_all_or_nothing.md` §4a — *cancellation is Möbius, not field* — and
it now has a boundary case proving it rather than a structural argument suggesting it. **It also
closes the last route that treated the prize as an exponential-sum estimate.** The window identity
remains exact and usable, but only through the inversion

> **`Λ(f) = Σ_{t=0}^{δn} (−1)^{δn−t}\,C(n−t−1,\ δn−t)\,N_t(f)`,**

which is the binomial inversion of `N_t = Σ_w B_w C(n−w, t−w)`. Each `N_t` has its own window of width
`n−k−t`; the union over `t ≤ δn` is the whole spectrum, which is why §1's slogan fails for `Λ`.

## 3. THE REFLECTION — the repair, and it is the right group

`RS[μ_n,k]` admits `R : f(x) ↦ x^{k−1}f(1/x)`. It preserves degrees `< k`, permutes the domain by
`x ↦ x^{−1}`, and on syndrome coordinates (writing `f = Σ_j a_j x^j`, the coset being
`(a_k,…,a_{n−1})`) acts by

> **`R : a_j ↦ a_{\,n+k−1−j}`** — reversal of the syndrome window about `(n+k−1)/2`.
> **`R`-invariant syndromes are the palindromic ones.**

With the rotations `T_ζ` this generates the **dihedral group `D_n = ⟨T,R⟩` of order `2n`**, and `Λ` is
`D_n`-invariant. The measurement: **`50/50` cells at `n = 8`**, and at `n = 16` the dihedral
enumeration supplies the best-known `Λ` at every radius, improving the record from
`(1,4,32,673,8762)` to **`(1,6,34,715,12870)`** — values that `40{,}000` random cosets and `137`
hill-climbs never reached. **Only symmetry finds the record; search does not.** (And `Λ_8 = 12870 =
LP₂` exactly, confirming that packing is the truth at capacity.)

**Why this is not an ad-hoc extra generator.** `ℒ = μ_n` with `n` a `2`-power forces `n | q−1`, hence
**`q` is odd** — the prize's domain is incompatible with characteristic `2`. For a prime field (the
standard STARK choice) `\mathrm{Gal}(𝔽_q/𝔽_p)` is trivial, and the only maps `x ↦ x^m` preserving
degree `< k` are `m = ±1`. So:

> **For a prime field, `D_n` (with scalars) is the *entire* monomial automorphism group of
> `RS[μ_n,k]`.** The dihedral conjecture is therefore the complete "extremal ⟹ symmetric" statement,
> not a patch — the torus version was simply the wrong half of the group.

> **THE DIHEDRAL CONJECTURE.** `Λ(𝒞,δ) = \max_{H ≤ D_n} Λ_H(δ)`, the maximum over subgroups of the
> full automorphism group. Since `Λ` is conjugation-invariant and `D_{2^{20}}` has `21` cyclic plus
> `41` dihedral conjugacy classes of subgroups, this reduces the prize from a maximum over
> `q^{\,n−k} = 2^{1.34×10^{8}}` syndromes to **`62` cases.** **[verify]**

**The geometric reading, and it is the one the corpus has been circling.** `R` is `x ↦ x^{−1}`, which
on the circle is **complex conjugation**. `R`-fixed words are the **real** ones. So the finding is:
*the extremal received word is real, not rotationally symmetric* — the extremum sits on the real locus
of the circle, not at a point of high rotational order. That is why the antipodal/reflection motifs
kept recurring while the rotation-only searches kept missing the maximisers.

## 4. THE LIVE RISK — does the reflection improve the construction?

If reflection-symmetric words beat the coset family asymptotically, the construction curve rises, the
budget is crossed at a **smaller** radius, and **the banked `δ* = 520192/2^{20}` is too high.** The
evidence is mixed and small: at `n=16, d=7` reflection gives `715` against `672` (a factor `1.06`,
`0.09` bits), while at capacity the rotation branch wins outright (`12870` vs `9846`).

**My reading, stated as a prediction so it can be checked rather than assumed.** `R` is an involution,
so `R`-invariance makes the list `R`-stable and contributes at most a factor `2` to the count — there
is no exponential mechanism in a reflection, whereas the coset family's `2^{(u/2)H(ρ)}` is
exponential in the index. And imposing reflection *on top of* rotation shrinks the subset-sum family
rather than growing it. **So I expect reflection to be a bounded-factor tie-breaker and the
construction curve to stand to leading order — but this is a prediction, and the banked `δ*` is
hostage to it.**

## 5. Standing

**BIT-GAIN 0.0000.** Three retractions, one surviving theorem, one repaired conjecture on the right
group.

Owned this round: the **retraction of `ORCH_the_square_root_point.md` §§1(slogan), 2, 3, 4**, with the
elementary cause named (`χ(0) = 1`); the **corrected accounting** giving required saving `θ = 0.99994`
rather than `1/2`; the **theorem that no per-shell bound on `S_j` can suffice**, proved by the boundary
case `f = 0` where every shell is maximal and `Λ = 1`, which closes the treatment of the prize as an
exponential-sum estimate and confirms `ORCH_the_all_or_nothing.md` §4a from a case rather than an
argument; the **inversion** `Λ = Σ_t(−1)^{δn−t}C(n−t−1,δn−t)N_t` as the correct way to use the
(verified) window identity; the identification of **`R : a_j ↦ a_{n+k−1−j}`** as reversal of the
syndrome window, so that `R`-fixed means **palindromic/real**; the observation that a `2`-power domain
**forces odd characteristic**, hence that **`D_n` is the full monomial automorphism group over a prime
field** and the dihedral conjecture is the complete symmetry statement; and the **`62`-conjugacy-class
reduction** it would deliver.

Accepted from the measurement and banked: torus conjecture false (`42/50`, failures at `(q,d=3)` for
`char ≠ 3`, gap growing in `q`); dihedral `50/50` at `n=8` and best-known at `n=16`; random-seeded
hill-climbing converged to torus-asymmetric words `48/48` below capacity; the window identity exact
`109/109` in `ℤ[ζ_p]` with support exactly `n−k−t` shells; `A_{n−d}^⊥ = C(n,d)(q^g−1)`; the exact
stabiliser formulas (linear `= \gcd(\mathrm{supp} ∪ \{n\})`, projective `= \gcd(\{j−j_0\} ∪ \{n\})`);
record `Λ` at `n=16` now `(1,6,34,715,12870)` with `Λ_8 = LP₂`; `θ` is not a proxy for `Λ`
(`\mathrm{corr}` changes sign across `q`).

**Not claimed:** the dihedral conjecture; that reflection does not improve the construction (§4 is a
prediction, and the banked `δ*` depends on it); anything at `n = 32`, which was not run; the
`[verify]` arithmetic — `θ = 0.99994` and the `62` classes.

**To delegate (opus, same agent — its brief is a direct continuation):** the `n = 32` dihedral test,
which is the one scale where the rotation family is genuinely exponential (`u ∈ \{4,8,16\}`) *and*
reflections are available. Two questions, in order: **(i)** does `\max_{H ≤ D_{32}} Λ_H` equal the best
`Λ` findable by search, and **(ii)** does the reflection branch ever exceed the rotation branch below
capacity by more than a bounded factor? **(ii) is the one that can move `δ*`, and it is the only open
question in this note that could change a banked number.** The predecessor's `Λ_H` enumeration is
exact and cheap on symmetric classes even where global `Λ` is not — that is precisely the leverage
this conjecture buys, and it should be spent at `n = 32`.
