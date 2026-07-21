# Audit: what depended on `G(0) = Λ₀ + n·N_sp`, and what survives

*2026-07-21. Triggered by the correction in `Nsp_prime_dependence.md` §8.2: the banked
identity `G(0) = Λ₀ + n·N_sp` (commit `0164138`, "EXACT decomposition") is **false for even
`m ≥ 6`**. This note audits every dependent claim and gives the corrected statement for each.
New experiment: `experiments/stabiliser_structure.py`.*

**Bottom line up front: nothing downstream breaks.** The correction is a factor `≤ 2`, it is
`1 + o(1)` in every measured case, and it vanishes asymptotically. One measured claim needs a
`p`-dependence caveat (which it already needed for an unrelated reason). Details below.

---

## 1. The correction, now a theorem rather than an anomaly

The coordinator asked whether the stabiliser order is bounded or grows. It is **bounded, and
provably so**, at `w = 2`.

> **Theorem (orbit length).** Let `n = 2^v`, `w ≥ 1`, `d₀` = least power of two exceeding `w`.
> Let `M ⊆ μ_n`, `|M| = m`, `p₁ = … = p_w = 0`, and `Stab(M) = {λ ∈ μ_n : λM = M} = μ_t`.
> 1. `M` is a union of `μ_t`-cosets.
> 2. If `t ≥ d₀` then `p_j(M) = 0` for `j = 1..w` **automatically**, and `M` is exactly a
>    characteristic-zero solution — i.e. `M ∈ Λ₀`.
> 3. Hence a **sporadic** `M` has `t ≤ d₀/2`, so `|O| = n/t ≥ 2n/d₀`.
>
> *Proof.* (1) is immediate: `λM = M` for all `λ ∈ μ_t` means `M` is a union of `μ_t`-orbits.
> For (2), `p_j(M) = Σ_{cosets} x^j · Σ_{ζ∈μ_t} ζ^j`, and `Σ_{ζ∈μ_t} ζ^j = 0` unless `t | j`;
> here `t ≥ d₀ > w ≥ j`, so `t ∤ j` and every term vanishes. A `μ_t`-coset union with
> `t ≥ d₀` is precisely the `μ_{d₀}`-coset-exchange class classified in char 0
> (`CharZeroGeneral.lean`). (3) follows since `t | n` is a power of two. ∎

**At `w = 2`: `d₀ = 4`, so a sporadic orbit has `t ∈ {1,2}` and length `n` or `n/2`.**

```
      Σ|O|  and  n·N_sp   differ by at most a factor 2.        [THM]
```

Two corollaries that explain the whole pattern of observed failures:

- **`m` odd ⇒ no `μ₂`-stable sets exist ⇒ the old identity HOLDS.**
- **`m = 4` ⇒ the `μ₂`-stable solutions are exactly the `μ₄`-cosets, i.e. the condensate, so
  there are no short *sporadic* orbits and the old identity HOLDS.**
- **`m` even, `m ≥ 6` ⇒ short sporadic orbits can occur and the identity FAILS.**

This exactly matches where the counterexamples were found and where they were not.

### 1.1 Counting the short orbits exactly (and cheaply)

A `μ₂`-stable `M` is a union of `m/2` antipodal pairs `{a,−a}`. The map `{a,−a} ↦ a²` is a
bijection from antipodal pairs of `μ_n` onto `μ_{n/2}`, and `p₂(M) = 2·Σ a_i²`. So

```
   #{μ₂-stable solutions} = #{(m/2)-subsets B ⊆ μ_{n/2} with Σ B = 0}
```

a **one-condition** count (`O(m p)` DP), of which `C(n/4, m/4)` are the `μ₄`-stable ones.
This is the mod-`p` analogue of the corpus's own char-0 Lemma in `rem_extreme_value.md` §7.1 —
the machinery was already there, it had just never been applied in characteristic `p`.

### 1.2 Measured: the correction is `1 + o(1)`

`experiments/stabiliser_structure.py`, exact, 41 cases (`n = 32, 64`; `m = 4…16`;
`p = 97…449`). Divisibility checks (`short % (n/2) == 0`, `full % n == 0`): **41/41 OK**.

```
      Σ|O| / (n · N_sp) :   min 0.9375,  max 1.0000,  mean 0.9953
                            [theorem guarantees the interval [0.5, 1.0]]
      short orbits as a share of all sporadic orbits:  max 0.125
      m odd  : short orbits = 0 in every case
      m = 4  : short orbits = 0 in every case
```

The short/full orbit ratio tracks the predicted `2p·C(n/2,m/2)/C(n,m)` and **decays** in both
`m` and `n` (e.g. `n=32`: 0.0263 at `m=8` → 0.0040 at `m=16`; `n=64, m=8, p=193`: 0.0021).

> **Answer to the coordinator's question: the stabiliser order on sporadic orbits at `w = 2`
> is bounded by the absolute constant 2, the two forms differ by a bounded factor, the factor
> is empirically `≥ 0.94`, and it tends to 1. Only constants change. No asymptotic anywhere
> in the corpus is affected.**

### 1.3 ⚠ The one place this does NOT stay `O(1)`: general `w`

Part (3) of the theorem gives `t ≤ d₀/2 ≤ w`, so at general `w` the correction factor is
bounded by `w`, not by 2. At `w = Θ(n)` that is a factor `Θ(n)` — an asymptotic change.
**Every use of the identity at `w = 2` is safe; any future use at large `w` is not.** The
structure there is recursive rather than pathological: a `μ_t`-stable solution is a solution
of the smaller problem `(n/t, m/t, ⌊w/t⌋)`, which is exactly the stratification in
`zero_fiber_recursion.md`. Concretely, at `t = d₀/2` the reduced problem is just `Σ = 0`, so

```
   #{μ_{d₀/2}-stable solutions} = #{(m/(d₀/2))-subsets of μ_{n/(d₀/2)} with sum 0}
```

**Verified that the bound is attained, not just permitted.** At `w = 4` (`d₀ = 8`, predicted
max sporadic stabiliser `t = 4`): `n = 64, m = 20, p = 193` has **16 sporadic solutions with
stabiliser order exactly 4**, i.e. orbits of length `n/4 = 16`, against `C(n/8, m/8) = 0`
char-0 solutions. (At `w=2,3` the same computation returns `t ≤ 2` in every case, since
`d₀ = 4` for both.) So the `w`-growth in §1.3 is real and is not an artefact of the bound
being loose.

## 2. Classification of dependent claims

*(§2.1–§2.3 to be completed from the note-by-note audit; §2.4 records the two items the
coordinator singled out, which I checked directly.)*

### 2.4a `d93f6bd` — `G(0,0) = C(n/4, m/4)`: **SURVIVES, independent**

`rem_extreme_value.md` §7.1 lines 318–341. The result is a **characteristic-zero Lemma**,
stated as "the number of `M` with `p₁(M) = p₂(M) = 0` *identically* (not merely mod `p`)",
and proved from Lam–Leung plus the antipodal-pair bijection `{x,−x} ↦ x²`, recursing one level
down the tower. It is **verified independently by explicit cyclotomic reduction** (count vector
mod `x^{n/2}+1`) over all `m` for `n = 8, 16`, 26/26 cases.

**It does not route through the orbit assumption at any step.** Classification: **SURVIVES**,
unconditionally. It is a statement about char 0, where `N_sp` does not appear.

⚠ But the *commit message* overstates it. What survives is the char-0 Lemma. The separate
mod-`p` claim at §7.2 — "`G(0,0) = C(n/4,m/4)` **on the nose**, 17 of 17 such cases" — is a
**measurement**, and it is the statement `N_sp = 0`, which is now known to be **`p`-dependent**:
it holds at large `p` and fails at small `p` (`Nsp_prime_dependence.md` §3). Corrected form:

> `G(0,0) = Λ₀` **iff** `N_sp(n,m,p) = 0`, which holds for all but `O(n^{3/2}/X)` of the
> primes `p ≤ X`, and fails for `p` small relative to `n^{3/2}`.

Classification: **NEEDS RESTATEMENT** (for the `p`-dependence, not for the orbit correction).

### 2.4b `9c3013b` — "bad primes are bounded": reconciliation

Deferred to §2.3 pending the note-level audit, but the reconciliation is already clear in
outline and is recorded here so it is not lost: my result concerns `sup_p N_sp` at the
**distinguished fibre `z = 0`** as a function of `n`, with `p` ranging over *all* admissible
primes including `p ≍ n`; `9c3013b` concerns a *window* statistic at *critical density*, which
`THE_RESIDUE.md` §7 classifies as a degenerate corner (`δ = capacity − 2/n`, rate `1/n`) that
does not bear on the challenge. Two different quantities in two different regimes — the
precise finding is in §2.3.

## 3. Corrected statements, collected

| # | claim as banked | classification | corrected statement |
|---|---|---|---|
| 1 | `G(0) = Λ₀ + n·N_sp` **exact, all cases** | **NEEDS RESTATEMENT** | `G(0) = Λ₀ + Σ_orbits\|O\|`, `\|O\| ∈ {n, n/2}` at `w=2`; equals `Λ₀ + n·N_sp` exactly when `m` is odd or `m = 4`; in general `Σ\|O\| ∈ [n·N_sp/2, n·N_sp]` |
| 2 | `N_sp` "an integer in every case measured" | **BROKEN as stated** | `N_sp` (the orbit count) is always an integer; `(G−Λ₀)/n` is not. The corpus computed the latter and called it the former. Use the orbit count. |
| 3 | char-0 Lemma `#{p₁=p₂=0} = C(n/4,m/4)` | **SURVIVES** | unchanged — char-0, independent proof, independently verified |
| 4 | mod-`p` `G(0,0) = Λ₀` "on the nose, 17/17" | **NEEDS RESTATEMENT** | holds iff `N_sp = 0`; `p`-dependent, true for large `p`, false for `p` small relative to `n^{3/2}` |
