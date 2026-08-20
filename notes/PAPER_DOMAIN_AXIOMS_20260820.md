# What the program needs from the domain — the axioms, and the sufficiency audit

**2026-08-20.** Companion to `PAPER_PART{1,2,3}_CHAINS`. Answers: *is the whole paper a property
of domain smoothness?* — **No, and the split is sharp: the answer point is domain-free, and the
safety half is entirely the domain's.** Below: the master identity (universal), the single
property that "smooth" really names, the four uses, and the sufficiency / necessity /
non-vacuity audit in the style of the Part 1 chain.

---

## 0. The split

| half | statement | needs the domain? |
|---|---|---|
| **existential (attack)** | capacity `≤ (n-κ-2)/n` | **no** — a line meets every hyperplane (408-B); the attack is linear algebra |
| **collapse** | `ε_{pg} = ε_{ca}` | **no** — subtraction and `\binom ns < |𝔽|` |
| **universal (safety)** | few bad `γ` at `δ^\ast` | **yes** — and through exactly four uses, all consequences of one property |

**So the answer point `δ^\ast` is a theorem of Part 1**: it is where the syndrome subspaces
`V_S` first acquire codimension `2`, which a line can miss. The domain decides only whether the
bound *at* that point is provable.

## 1. The master identity is universal [proved; verified]

> ### For **any** finite domain `D ⊆ 𝔽`, `\;\sum_{S ⊆ D} t^{|S|}L_S(x) \;=\; \prod_{s∈D}\bigl(1+t(x-s)\bigr) \;=\; t^{\,n}\,Z_D\!\bigl(x + \tfrac1t\bigr),\qquad Z_D(X) = \prod_{s∈D}(X-s).`

The window family *always* has a closed-form generating function; **the domain enters only
through its vanishing polynomial `Z_D`.** Extracting coefficients, with `Z_D = \sum_j a_j X^j`:

> ### `\;\sum_{|S| = r} L_S(x) \;=\; \sum_j a_j \binom{j}{\,r-n+j\,}\,x^{\,r-n+j}\;` — **the moment has exactly as many terms as `Z_D` is sparse.**

*(Verified: a generic `4`-point domain gives dense moments `x^3 - \tfrac{30}4x^2 + \dots`; `μ_n`
gives monomials.)*

## 2. Smoothness = sparsity of `Z_D`

For `Z_D = X^n - c` (two terms) the moment collapses to a **monomial**:

> ### `\;\sum_{|S|=r} L_S(x) = \binom nr x^{\,r}\quad(r<n),\qquad\text{hence}\qquad \sum_{|S|=r}μ_h(L_S) = \binom nr\,\widehat h(r).`

**That is what "smooth" names, quantitatively: the domain's vanishing polynomial is sparse, so
the window family's moments are monomials — one binomial coefficient times one Fourier
coefficient.** Everything else the program uses is a consequence:

| use | what it gives | source |
|---|---|---|
| **U1 sparse moments** | the certificate's moments collapse; second moments are resultants `\prod_s(s^2-bs+c) = (α^n-1)(β^n-1)` | 409-A |
| **U2 `Z_D` factors dyadically** (`X^n-1 = (X^{n/2}-1)(X^{n/2}+1)`) | the fold; the code descends `RS[μ_n,κ] \to RS[μ_{n/2},κ/2]`; multiplicativity commutes with folding | 405-B, 408-E |
| **U3 roots of a binomial form a group** | equivariance of the certificate map; dihedral Möbius stabiliser of order `2n` with `1+n` involutions; orbits and fixed loci — *the classification* | 405-A, R364, R177-B |
| **U4 `n = 2^k`** | the `2`-adic tower and the three places; the antipodal involution iterates; the ternary alphabet `\{0,\pm\}` per cell | R387, 402-A |

## 3. The axioms

> **Definition (smooth domain).** `D ⊆ 𝔽^\times` is *smooth of dyadic type* for the code
> `RS[𝔽, D, κ]` if
> **(A1)** `Z_D(X) = X^n - c` (equivalently `D` is a coset of a multiplicative subgroup of order `n`);
> **(A2)** `n = 2^k`;
> **(A3)** `κ = n/2^{\,t}` for an integer `t ≥ 1` (rate compatibility).

`(A1)` gives U1 and U3; `(A1)+(A2)` give U2 and U4; `(A3)` makes the fold preserve the family
(the even/odd parts have dimension `κ/2`). Nothing else about `D` is used anywhere in the chain.

## 4. Sufficiency, necessity, non-vacuity

**Sufficient.** Every step of the safety chain cites exactly one of U1–U4:
translation and the voted channel (none — Part 1); the window determinant and the Plücker form
(none); cylinders `=` vote (none); the norm identity and Case A/B (U2, U4); the coupling and the
one-window-one-pair lemma (U2, A3); the rung-halving schedule (U2, A3); the descent and the raw
closure (U2, A3); the classification of the scheduled stratum (U3, U4); the moments and the
resultant forms (U1). **The axioms suffice for the chain as written.**

**Necessary.** Each axiom is load-bearing, and its failure breaks a specific step:

* **drop A1** — `Z_D` becomes dense, so `\sum_{|S|=r}L_S` is a degree-`r` polynomial rather than
  a monomial: the first moment is no longer a single Fourier coefficient, the second moment is no
  longer a resultant, and (worse) `D` is not a group, so the certificate map has no equivariance
  and the bad set is not a union of orbits. **The classification — the ladder — has no meaning
  without A1.**
* **drop A2** — the antipodal involution does not iterate; there is no tower, hence no descent.
  Since the pigeonhole is *provably* vacuous at the answer radius (`\binom ns \gg |𝔽|`) and
  intersection counting is *provably* vacuous at every rate (409-B), the descent is the only
  known mechanism that can beat both. **Without A2 the program has no engine.**
* **drop A3** — the fold maps `RS[μ_n,κ]` outside the family (odd `κ`), so the descent leaves the
  category after one step.

**Non-vacuous.** (i) Such domains exist exactly when `n \mid |𝔽^\times|` — the prize's
`p ≡ 1 \bmod 256` is the instance; (ii) the answer point is *attained*: the attack (domain-free)
realises radius `(n-κ-1)/n`, so the theorems are not statements about an empty regime; (iii) the
bound being proved is not implied by the trivial counts — `\binom{n}{s} = 2^{251.6} \gg 2^{127}`,
so the pigeonhole alone says nothing; (iv) the exceptional set is not everything — the ladder
`2^{100.44}` sits `26.6` bits below the allowance.

## 5. What the domain is *not* needed for

The subtraction lemma; the rank stratification; the pigeonhole collapse; the counting forms; the
identification of `δ^\ast` as the first codimension a line can miss; the attack at every rate.
**All of Part 1 is domain-free** — which is exactly why the paper is structured with it first.
Nor is any arithmetic of `p` needed beyond `|𝔽| > \binom ns/ε^\ast`-type size conditions: the
field's only other role is the reduction principle's lattice condition (R405-C), isolated to one
statement.

## 6. The answer to the question

> **Is the whole paper a property of domain smoothness?** *The answer point is not — it is linear
> algebra in the syndrome space, true for every domain. The safety half is, and precisely: it
> needs the domain's vanishing polynomial to be sparse (A1), its order dyadic (A2), and its rate
> compatible (A3). Sparsity gives the moments; the dyadic factorisation gives the descent; the
> group gives the classification.*

## Fences

The master identity and the moment formula are proved and verified. The audit's "necessary"
column argues that each axiom's failure breaks a named step of *this* chain — it is not a proof
that no other chain exists without them (in particular A3 is a convenience of the dyadic
presentation, and A1 could in principle be weakened to "`Z_D` sparse" with more terms in every
moment). Non-vacuity items (i)–(iv) are established; (ii) quotes the attack (R372, proved). The
chain itself still depends on the open items of R409-E.

**The prize is not proved.** But the program's dependence on the domain is now itemised: three
axioms, four uses, and one sentence — *smoothness is the sparsity of the vanishing polynomial,
and everything the safety half needs is what that sparsity buys.*
