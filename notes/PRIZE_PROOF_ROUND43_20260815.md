# THE PRIZE, RIGOROUSLY — ROUND 43: crystallography's upper bound is the Johnson bound
**2026-08-15.** Claim put to me: *crystallography has the answer to the upper-bound problem as well.*
Tested rather than dismissed. **It does have an answer, and the answer is the Johnson bound** — the
same one coding theory already has, reached by a different route and reproducing it exactly.

> **The crystallographic uniqueness argument is OVERDETERMINATION**: a structure of `N` atoms is
> fixed by `N(N−1)/2` Patterson spacings against `N` unknown positions, so *"the unknown positions
> are significantly overdetermined by the data."* Written out for a list of codewords, that count is
> a second moment over the agreement sets — and it **reproduces `1−√ρ` exactly at all four prize
> rates**, to six decimal places.
>
> So the two fields' upper-bound machinery coincides at second order. **Crystallography does not
> supply the bound the prize is missing**, and past Johnson it has the same gap in the same place:
> its own route beyond is higher-order invariants — direct methods' triplets — which R38 measured
> and found empty.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. The overdetermination count, written out

Let `Λ = {c₁,…,c_L}` be the list at radius `t`, `A_i = {x ∈ ℒ : u(x) = c_i(x)}`, `|A_i| = n−t`, and
`d_x = #{i : x ∈ A_i}`. Two counts and one convexity step:

> `Σ_x d_x = L(n−t)`
> `Σ_x C(d_x,2) = Σ_{i<j} |A_i ∩ A_j| ≤ C(L,2)·(k−1)`, because `c_i − c_j` is a nonzero polynomial of
>   degree `< k` and has at most `k−1` zeros
> `Σ_x C(d_x,2) ≥ n·C(L(n−t)/n, 2)` by convexity
>
> ⟹ **`L·(nρ′² − k + 1) ≤ nρ′ − k + 1`**, with `ρ′ := (n−t)/n = 1−δ`.

The bound is finite **exactly** when `nρ′² > k−1`, i.e. `ρ′ > √ρ`, i.e. `δ < 1−√ρ`. That is the
Johnson radius, and the middle step — pairwise intersections of the agreement sets — is precisely the
Patterson: the set of pairwise relations, which is what crystallography measures and what it counts to
argue uniqueness.

**Verified at the prize's parameters** (`n = 2^20`), by bisecting for the `δ` at which the
denominator crosses zero:

| rate | Johnson `1−√ρ` | where the count blows up | match |
|---|---|---|---|
| 1/2 | 0.292893 | 0.292894 | **yes** |
| 1/4 | 0.500000 | 0.500001 | **yes** |
| 1/8 | 0.646447 | 0.646448 | **yes** |
| 1/16 | 0.750000 | 0.750002 | **yes** |

**On the constant.** In its unsimplified form the count gives a smaller list bound than
`LANDING` Cor 3.3's `1/(2ηρ)` — `147` against `1000` at rate 1/2, `η = 10^{−3}`; `375` against `8000`
at rate 1/16 — a factor `7–25×`. That is **not a new result**: it is the exact classical Johnson
bound against a simplified statement of the same bound, and the prize does not live in that constant.
It is recorded only so the comparison is not mistaken for an improvement.

## 2. Why this is the honest answer to the claim

The claim was reasonable and worth testing, and the test is informative in both directions.

**In favour:** crystallography genuinely does have an upper-bound technique for "how many structures
fit the data", it is a real theorem-shaped argument rather than a heuristic, and it lands on our
problem cleanly — the Patterson is the pairwise-intersection data, and the count is the standard one.

**Against:** it lands on the bound we already have. The coincidence is not accidental. Both arguments
are second-moment counts on pairwise data; the crystallographic one counts spacings against
positions, the coding one counts agreement-set overlaps against codeword degrees, and `k−1` zeros of
a degree-`<k` polynomial plays the role of the resolution limit. **Second-order data gives the
Johnson radius in both fields.**

## 3. Past Johnson: the same gap, in the same place

Crystallography's own move beyond pairwise data is exactly the one the coding literature would need:
**higher-order invariants.** The Patterson loses phase; direct methods recover it from **triplet
invariants** — the `Σ₂` relationship and the tangent formula — which are third-order. That is the
route, and this programme has already walked it:

- **R38** built the bispectrum, the first three-point statistic here, and measured it on the sporadic
  sector. A candidate signal (`16–39%` over random) was **refuted by the band-matched control**:
  shifted and scattered row sets gave equal or larger excess, up to `5.63` against the band's `1.78`.
  The third-order data carries no more information than the constraint count.
- **R33 §1.3** closed direct methods on magnitudes: positivity cannot forbid the flat conjugate
  profiles that real atomic configurations achieve (`S = 1.028` measured).
- **R40 §2.2** found the one place third-order structure does exist — the antisymmetric stratum, where
  the bispectrum vanishes *identically* — and it is forced by Theorem R-Y, not new information.

So the crystallographic route past Johnson is third-order, and third-order has been measured and is
empty on these configurations.

## 4. The one lead the search turned up

**Finite alphabet phase retrieval** (arXiv:2301.10647). Restricting a signal to a discrete alphabet
changes the uniqueness landscape: the solution set becomes **finite** rather than a continuum, with
cardinality bounded by combinatorial properties of the alphabet, and uniqueness needs far fewer
measurements than the generic case.

The shared principle is real — *discreteness makes the solution set finite* — but for us it is
already banked: that is **Theorem R-F** (R31 §5), which says the band ideal is zero or the sporadic
sector is a finite, computable line spectrum in `p`. And the inverse problem is not ours: phase
retrieval is given `|F̂|²` and seeks `F`, while we are given `F̂ = 0` on a band and count the `F`.
**Same shape, different problem — a confirmation, not a bound.**

## 5. Verdict

> Crystallography's answer to the upper-bound question is **overdetermination**, and overdetermination
> **is** the Johnson bound. It does not supply what the prize is missing. That is now checked rather
> than assumed, which is worth something: it means the missing ingredient is not a technique this
> programme failed to import, but a genuinely open problem — an upper bound on `|Λ(𝒞,δ)|` for smooth
> domains beyond Johnson, which `[BCHKS25]` Thm 1.9 names as the prerequisite and which nobody has.

## 6. Fences

§1's derivation is standard and is written out in full above; the numerical check bisects the
denominator `nρ′² − k + 1` and is exact arithmetic. The claim that it *is* the Johnson bound is the
statement that the radius coincides — which is verified — not that the two derivations are
historically the same. §1's constant comparison is against `LANDING` Cor 3.3 as quoted; the exact
Johnson bound is classical and no novelty is claimed. §3 cites measurements from R33, R38 and R40 and
adds none. §4's characterisation of finite-alphabet phase retrieval is from a fetched rendering of the
paper's abstract and theorem statements, **not from reading the proofs**, and the claim that its
principle is already R-F is an argument about shape, not a reduction. **The prize is not proved.**
