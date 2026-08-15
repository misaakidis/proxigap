# THE PRIZE, RIGOROUSLY — ROUND 21: the fold-descent dichotomy, and the kill criterion fires
**2026-08-15.** Executing Round 20's registration: the `Λ_o` defect filtration, with its
pre-registered kill criterion.

> **The prize is not proved.** The registered item resolves, negatively and completely: the fold's
> descent on locators is the **norm of a quadratic extension**, and it is *exactly vacuous off the
> aligned sector* — the descended surplus is negative by `≈L/2` at every rate — while on the
> aligned sector it halves the surplus exactly. **So the `Λ_o` filtration cannot carry an
> induction: the kill criterion registered in Round 20 fires** (U1). Two structural theorems
> survive it: the whole `γ`-dependence of the problem lives in `≤ σ` polynomial parameters of
> total degree `≤ σ` (U2, Kronecker minimal indices), and every linear relation among bad locators
> feeds the *single-word* Hankel kernel (U3).

`HANDOFF.md` untouched per instruction.

---

## 1. Theorem U1 — the fold descent is a norm, and it is vacuous off the aligned sector

Write `Λ = Λ_e(X²) + XΛ_o(X²)` and `Λ* := Λ(−X)`. Then `ΛΛ* = S(Λ)(X²)` with
`S(Λ) = Λ_e² − YΛ_o²` (Round 20 T3): **`S` is the norm of the quadratic extension
`𝔽[Y] ⊂ 𝔽[Y][√Y] = 𝔽[X]`**, and the smooth tower is the tower of quadratic extensions.

> **Theorem U1.** Multiplying the key equation `Λ·w ≡ ω (mod X^L)` by its conjugate gives
> > `S(Λ)(Y)·W(Y) ≡ Ω(Y) (mod Y^{⌈L/2⌉})`,  `W(Y) = w(X)w(−X)`, `Ω(Y) = ω(X)ω(−X)`.
>
> Since squaring a multiset of size `t` gives a multiset of size `t`, **`deg S(Λ) = t`** — it
> halves only on the paired part. Hence the descended surplus is
> > `⌈L/2⌉ − t = σ − ⌈L/2⌉ < 0`,
>
> i.e. **the norm descent is vacuous**. On the aligned sector (`Λ_o = 0`, so `Λ = Λ_e(X²)`) the key
> equation instead splits *by parity* into two key equations at level `n/2` with locator degree
> `t/2`, length `L/2` and surplus **`σ/2`** — the exact descent of Round 18 R1.

**Verified.** Descended surplus at the four corrected thresholds:

| rate | `L` | `t` | `σ` | `deg S(Λ)` | `⌈L/2⌉` | descended surplus |
|---|---|---|---|---|---|---|
| 1/2 | 524288 | 520175 | 4113 | 520175 | 262144 | **−258031** |
| 1/4 | 786432 | 782335 | 4097 | 782335 | 393216 | **−389119** |
| 1/8 | 917504 | 913407 | 4097 | 913407 | 458752 | **−454655** |
| 1/16 | 983040 | 980991 | 2049 | 980991 | 491520 | **−489471** |

and on the aligned side, 6/6 pullback pairs at `q=97, n=16, k=4, σ=2` have their base bad-set
contained in the lifted one.

> **The kill criterion fires.** Round 20 registered: *"if the defect does not drop under `S`, no
> induction exists and the filtration is decoration."* The sharper truth is that the defect is
> irrelevant — **the descent carries no information at all off `Λ_o = 0`**, because `S` preserves
> the degree of the locator except on antipodal pairs. The `Λ_o` filtration is closed as a route.

## 2. Theorem U2 — all of the `γ`-dependence lives in `σ` polynomial parameters

The bad set is the kernel of the pencil `A + γB`, `A,B : 𝔽^{t+1} → 𝔽^σ` (Round 20 T1).

> **Theorem U2 (Kronecker form).** Let `K_0 := ker A ∩ ker B`, `dim K_0 ≥ t+1−2σ`. Then
> 1. `K_0` is exactly the **jointly-explained** sector: `Λ ∈ K_0` is a locator for *every* slope, so
>    the whole plane is explained and `Λ` is excluded from `B`;
> 2. modulo `K_0` the kernels `K̄_γ` are `σ`-dimensional and pairwise meet in `0` — a **partial
>    spread** of `q+1` pages in a space of dimension `≤ 2σ` (the season's book, P-F1, rederived);
> 3. by Kronecker's theory the moving part is spanned by polynomial vectors `x_j(γ)` whose
>    **minimal indices sum to `≤ σ`**; with `t+1−σ ≈ 10^6` kernel directions and `Σε_j ≤ σ`, all
>    but `≤ σ` of them are **constant in `γ`**.
>
> So the entire `γ`-dependence of the prize is carried by `≤ σ = 2049` parameters of total degree
> `≤ σ`, against `t+1 ≈ 10^6` ambient dimensions. The map `γ ↦ K̄_γ` is a rational curve of degree
> `≤ σ` in the Grassmannian, and `B = #{γ : K̄_γ meets the image of Div_t in 𝔽^{2σ}}`.

This is the smallest the problem has ever been made: **4098 dimensions and one rational curve.**
What it does not supply is any control on the *image of `Div_t`* in those coordinates — which is
exactly what Round 19's S3 proved cannot come from equidistribution.

## 3. Theorem U3 — relations among bad locators feed the single-word kernel

> **Theorem U3.** Let `Λ_1,…,Λ_B` be the bad locators with slopes `γ_i`, and let `c` satisfy
> `Σ_i c_iγ_i^{l}Λ_i = 0` for `l = 0,…,j−1` while `Σ_i c_iγ_i^{j}Λ_i ≠ 0`. Then
> > `Σ_i c_iγ_i^{j}Λ_i ∈ ker H_v` — a formal locator for the *single word* `v = f₂`.
>
> *Proof.* Multiply the `i`-th key equation `Λ_i(u+γ_iv) ≡ ω_i` by `c_iγ_i^{j−1}` and sum: the
> `u`-term is `u·Σc_iγ_i^{j−1}Λ_i = 0` by hypothesis, so `v·Σc_iγ_i^{j}Λ_i ≡ Σc_iγ_i^{j−1}ω_i`,
> of degree `< t`. ∎ Such a `j` always exists, since the Vandermonde vectors `(γ_i^l)_{l<B'}` span
> the coordinate space of `supp(c)`.

*Untested:* no reachable cell has more than `t+1` bad locators, so no relation exists to test at
`n ≤ 32`. The proof is two lines and is recorded as a lemma, not as evidence.

## 4. State

**Closed this round:** the `Λ_o` filtration (U1, negatively and completely).
**Standing:** the safe half is proved on the structured sector (Round 18 R3); the generic sector is
open and every method class that could reach it is closed with an exact miss —
LP/weight-enumerator (R15), moments/union bound (R18 R4: `b + log₂C(n,t) ≤ 0`, false always),
pairwise/Johnson/gcd (R19 S2: needs `m ≥ √(kn)`), Fourier/equidistribution (R19 S3: discrepancy
`≥ C(n/2,t/2) = 2^{180809}`), and the tower induction (this round).

**What a proof would now have to be.** By U2 the problem is 4098-dimensional with one rational
curve of degree `≤ 2049`; by S3 no equidistribution statement about `Div_t`'s image in those
coordinates can be strong enough; by U1 no induction descends. **A proof must therefore exhibit an
invariant of the image of `Div_t` in `𝔽^{2σ}` that is not an equidistribution statement** — for
instance an algebraic identity satisfied by all `Λ ∈ Div_t` and violated by the spread pages. No
such invariant is known, and the season has produced none in twenty-one rounds.

## 5. Round 22 registration

1. **Invariants of `Div_t` mod `K_0`.** Compute, at reachable cells, the ideal of the image of
   `Div_t` in `𝔽^{2σ}` (small `σ`: `σ = 2` gives `𝔽^4`, `σ = 3` gives `𝔽^6`). Any polynomial
   vanishing on the image but not on a spread page is a new invariant, and the first genuinely new
   object since Round 16. *Kill criterion:* if the image's ideal is generated in degrees `≥ q`
   (i.e. only the trivial Frobenius relations), the route is dead.
2. **`σ = 2` fully.** With `dim V ≤ 4`, `Div_t`'s image and the `q+1` pages both live in `𝔽^4`;
   the whole question is a finite incidence problem, solvable exactly at small `n`. Do it, and read
   off whether the pages hit is governed by anything beyond counting.
3. **Do not re-attempt** (R15, R18, R19, R21): LP/weight enumerators; moments/union bounds; the
   pairwise/Johnson/gcd count; Fourier/equidistribution over `Div_t`; the tower/`Λ_o` induction.

## 6. Fences

U1 is a complete proof; its degree bookkeeping is arithmetic on the banked `(L,t,σ)` and its
aligned half is verified on 6 pullback pairs at one cell. U2 (1) and (2) are complete proofs;
(3) quotes Kronecker's minimal-index theorem for matrix pencils and is **not** re-proved here, and
the statement `Σε_j ≤ σ` is the generic bound — a degenerate pencil can concentrate the indices,
which only shrinks the moving part further. U3 is a complete proof and is **untested**. §4's
"what a proof would have to be" is a statement about the closed method classes, not a theorem.
**The prize is not proved.** `HANDOFF.md` untouched per instruction.
