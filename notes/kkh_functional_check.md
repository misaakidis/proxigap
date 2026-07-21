# KKH scalars-vs-codewords: is `Λ₀ = 2^{(1/2)(1/η)}` reproducing KKH like-for-like?

*2026-07-21. Source check requested for the `[EXACT]` claim in `lambda0_growth.md` §4 (flagged
PROVISIONAL by the coordinator): "`Λ₀ = 2^{(1/2)(1/η)}` reproduces KKH's `2^{Ω(1/η)}` EXACTLY".
Our `Λ₀` counts **fibre elements = list codewords**. Does KKH's `2^{Ω(1/η)}` count list
codewords (like-for-like) or **bad scalars / evaluation points** (a different functional)? This
is the "two functionals compared as one" pattern that has caused retractions here.*

---

## Verdict

**DOWNGRADE the `[EXACT]` tag to a numerical (rate) coincidence.** On the best source available
in the repo — Kambiré `2604.09724`, which by its own abstract "flesh[es] out a sketch by Krachun
and Kazanin ... making all bounds and parameter choices explicit" — **KKH's headline
`2^{Ω(1/η)}` counts distinct SCALARS `z` on a line, not list codewords.** So `Λ₀` (list
codewords) and the KKH headline quantity are **different functionals**, and their agreement is a
coincidence of *exponential rate* `2^{Θ(1/η)}`, not an identity of counted objects.

- **KKH proper (ePrint 2026/782, *Failure of proximity gaps close to capacity*) is NOT in the
  repo.** `refs/` has no `782`. The corpus's reading-list item for it (`minimal_reading_list.md`
  C3, "Remark 5: list-size lower bounds") is an **unchecked** TODO (line 294) — i.e. unverified
  recall, not read.
- What CAN be source-settled is Kambiré `2604.09724` (`refs/kambire_2604.09724.pdf`), the explicit
  companion. Its main theorem is a **scalar count** (§1 below). `[VERIFIED against source]`
- The corpus's own literature note already describes KKH's quantity correctly as
  "`2^{Ω(1/η)}` **close points**" (`lit_2026_proximity_papers.md` line 154) — points on the line
  = scalars `z`, consistent with Kambiré and *inconsistent* with the "close codewords" gloss that
  `lambda0_growth.md` §4 admits was "this note's own reading, not checked against the KKH source."

**Leave the identification PROVISIONAL.** To upgrade it one would have to read 2026/782 Remark 5
directly and confirm it states a genuine **list-size** (codeword-count) lower bound of the same
`2^{Ω(1/η)}` magnitude — separate from the scalar count. That PDF is not in the repo.

---

## 1. What Kambiré's `2^{Ω(1/η)}` actually counts `[VERIFIED against source]`

`refs/kambire_2604.09724.pdf`, Theorem 1 (verbatim structure):

> For every `C > 0` and rate `ρ ∈ (0, ½)`, there exist infinitely many `(n,k)`, a prime `p < n^A`
> with `p ≡ 1 (mod n)`, `D = ⟨ω⟩` (`ω` a primitive `n`-th root), `C = RS[𝔽_p, D, k]`, and
> `f, g ∈ 𝔽_p^D` such that with `δ = (1 − k/n) − Ω(1/log n)`:
> ```
>      | { z ∈ 𝔽_p : Δ(f + z·g, C) ≤ δ } |  ≥  n^C ,     and     Δ([f,g], C²) > δ.
> ```

The counted set is **`{ z ∈ 𝔽_p : f + z·g is δ-close to the code }`** — distinct **scalars** `z`
parametrising points on the affine line `L = {f + z·g}`. This is a *proximity-gap-failure* count
("many points of the line are individually close, yet the line is not correlated-close"), not a
list size.

**How the `n^C` arises (proof, §"Counting the Number of Sums"):** with `H = ⟨ξ⟩ ⊆ D` of order
`s`, `f = X^{rm}`, `g = X^{(r−1)m}`, each `λ ∈ H^{(+r)} := { Σ_{i=1}^r e_i : e_i ∈ H distinct }`
gives a close point `f + λ·g` (the polynomial factors through `r` cosets of `H`). So the count is
```
      |H^{(+r)}|  =  # DISTINCT r-element subset-sums of the subgroup H
```
— the **size of the image (support) of a restricted sumset** — and a quantitative Linnik theorem
supplies a prime `p ≡ 1 (mod n)` at which these sums stay distinct, so `|H^{(+r)}| ≥ n^C`.

## 2. Why this is a *different functional* from `Λ₀`

| | `Λ₀` (ours) | KKH / Kambiré headline |
|---|---|---|
| object counted | `m`-subsets `M` with a fixed `E_w(M) = z` | scalars `z` with `f+zg` close |
| in sumset language | **max representation multiplicity** `max_z r(z)` of one value | **cardinality of the image** `|{z hit}|` of the sumset |
| direction wanted | bound it **from above** (small list) | make it **large** (many close points) |
| fixed vs ranging | fixed received word, codewords range | word ranges over the line, ≈1 codeword each |

These are **dual/opposite** readings of the same sumset. Kambiré's construction works precisely by
making the `r`-element sums **distinct** (multiplicity ≈ 1, via the Linnik prime), which maximises
the *image* `|H^{(+r)}|` — the exact opposite of a large *fibre*. This is the "direction mismatch"
already recorded in `THE_RESIDUE.md` §5 for restricted sumsets ("bounds support from below, we
need max from above") — now identified as the precise reason the KKH quantity is not `Λ_max`.

The link that does exist is an **implication, not an identity**: by BCIKS Thm 1.9 (proximity gaps
stop at the list-decoding radius, `THE_RESIDUE.md` §0), a gap failure at radius `δ` *implies* a
list-size lower bound at `δ` — but through an inequality with its own constants, not `=`.

## 3. Why the rate still matches (the coincidence is not mysterious)

Both quantities are **coset-combinatorial counts of the same `μ`-tower**, so both scale as
`2^{Θ(n/d₀)} = 2^{Θ(1/γ)} = 2^{Θ(1/η)}`:
- `Λ₀ = C(n/d₀, m/d₀) = 2^{(H(ρ)/2)(1/η)}` — ways to choose which `μ_{d₀}`-cosets lie in `M`.
- `|H^{(+r)}| = C(s, r) = 2^{s·H(ρ)}` with `r ≈ ρs` — number of distinct `r`-subset sums of `H`.

Same entropy `H(ρ)`, same coset arithmetic, hence the same exponential rate `log₂(·)·η → const`.
That the constants both come out `H(ρ)/2` for power-of-two `w` is a genuine structural echo (both
are `μ`-coset packings) — but it is a **rate identity of two different functionals**, which is
exactly why it must be tagged as such rather than as `Λ₀ =` KKH's count.

## 4. Corpus edit

`lambda0_growth.md` §4 / §6 ledger: change
`Λ₀ = 2^{(H(ρ)/2)/η}` reproduces KKH `2^{Ω(1/η)}` — **[EXACT]** — char-0 saturates KKH
to
> **[MEASURED — rate coincidence, functionals differ]** `Λ₀` (list codewords) and KKH's headline
> `2^{Ω(1/η)}` (distinct close *scalars* `z`, per Kambiré `2604.09724` Thm 1) share the exponential
> rate `2^{Θ(1/η)}` but count different objects (max fibre vs sumset image). The identification is
> a rate match, not a codeword-count identity. PROVISIONAL pending a direct read of 2026/782
> Remark 5, which corpus recall (unverified) claims states a genuine list-size lower bound.

The *scientific* content of `lambda0_growth.md` is unaffected: `Λ₀ = 2^{Θ(1/γ)} = O(1)` at
constant gap, poly for `γ ≥ c/log n`, super-poly in the KKH strip — all `[THM]` from the exact
binomial and independent of the KKH labelling. Only the "reproduces KKH EXACTLY" *interpretation*
is downgraded.

---

## 5. Logic-for-the-record: are (R) at `w=γn` and BCIKS Conj 1.12 at `w=1` comparable?

With "(R) ⟹ Conj 1.12" now retracted (`audit_TR25-169.md` A.0), the honest status is **no
provable implication in either direction, backed by disjoint parameter ranges — but this is not a
formal independence proof with explicit two-sided witnesses.** Forward: (R) lives at `w = γn`; the
cross-link to Conj 1.12 needs a `w = 1` bound, and the monotonicity theorem gives
`Λ_max(m,1) ≥ Λ_max(m,γn)` — the wrong way — while `Λ_max(m,1) ≈ C(n,m)/p` is exponentially large,
so (R) carries *no* information at `w=1` (this is a proof the route fails, not merely "none in
hand"). Reverse: Conj 1.12 concerns subgroups of order `b ≤ 10 log q` at `w=1`; (R) concerns
`μ_{2^v}` with `n ≈ √p` at `w = γn` — **disjoint subgroup-size ranges and a different `w`-slice**,
so neither is a special case of the other, and Conj 1.12 says nothing about `μ_{2^v}`. What is
*not* established is a strict logical independence (a model where one holds and the other fails,
exhibited on both sides): the incomparability is structural (parameter ranges + wrong-way
monotonicity), not a two-sided witnessed independence theorem. They are the same pseudorandomness
phenomenon read at `A ≫ 1` (`w=1`) vs `A ≪ 1` (`w=γn`), consistent with both being true at once.
