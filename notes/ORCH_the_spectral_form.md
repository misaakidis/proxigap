# THE SPECTRAL FORM: the master conjecture, stated as a **two-sided moment problem** with no primes
# in it. Exact identity: **the coset's Krawtchouk transform IS the dual-shell character sum,
# `B̂_j = |C|·S_j(f)`, and it VANISHES on `1 ≤ j ≤ k`** — the annealed term is the `j = 0` mode and the
# entire deviation lives above the dual distance. Plus two analytic no-goes: the incidence-moment
# method has `r_max = 1/(1 − Δ/(ρ|ln ρ|)) → 1` near capacity, and the one-sided Delsarte LP is
# **vacuous** (it permits `Λ ≈ |C|/2`), so the MDS dual-weight constraints are not optional.

*Attacking the main term. The lower half is proved outright; the upper half **is** the prize, and what
this round does is put it in a form with no instantiation in it and eliminate two analytic routes.
**[verify]** marks hand arithmetic.*

---

## 1. The lower half, proved

> **Theorem.** `log₂ Λ_𝒞(δ) ≥ max( n[H(δ) − ΔQ] − o(n), (u/2)H(ρ) for the largest dyadic u ≤ 1/Δ, 0 )`.

Both parts are already established and neither is conditional: the first is `Λ = max_f ≥ E_f`, with
`E_f = C(n,δn)/q_F^{Δn}` computed exactly; the second is the coset family. **The master conjecture's
content is entirely the reverse inequality.**

## 2. THE SPECTRAL IDENTITY — exact, general, prime-free

Let `B_w := #{e ∈ f+𝒞 : wt(e) = w}` be the coset's weight distribution and `K_j` the `q_F`-ary
Krawtchouk polynomials. Then

  `Σ_w B_w K_j(w) = Σ_{e∈f+𝒞}K_j(wt(e)) = Σ_{wt(y)=j}χ(y·f)Σ_{c∈𝒞}χ(y·c)`,

and the inner sum is `|𝒞|` if `y ∈ 𝒞^⊥` and `0` otherwise. Hence

> **`B̂_j = |𝒞| · S_j(f)`, where `S_j(f) := Σ_{y ∈ 𝒞^⊥, wt(y)=j} χ(y·f)`.**
> **The coset's Krawtchouk transform is exactly the character sum over the dual code's weight-`j`
> shell.**

Two immediate consequences, both structural:

- **`B̂_j = 0` for `1 ≤ j ≤ k`**, because `𝒞^⊥` is MDS with minimum weight `k+1`, so those shells are
  empty. (Equivalently: `𝒞` is an orthogonal array of strength `k` — any `k` coordinates of the
  coset take every value exactly once.) **This is the corpus's `E_w = 0` condensate condition, in
  its scheme-theoretic form.**
- **`B̂_0 = |𝒞|`, and the `j = 0` mode alone reproduces the annealed distribution**
  `|𝒞|·C(n,w)(q_F−1)^w/q_F^n`.

> **So: the annealed term is the zero mode; the spectrum is empty on `[1,k]`; and every deviation
> from annealed is carried by frequencies `j > k`, above the dual distance.** The master conjecture
> is a **spectral gap ⟹ no concentration** statement — an uncertainty principle for the Hamming
> scheme.

## 3. THE MASTER CONJECTURE, FINAL ANALYTIC FORM

> Let `n, k, q_F` be given, `ρ = k/n`, `Q = log₂ q_F`, `Δ = 1−ρ−δ`. Let `B : {0,…,n} → ℝ_{≥0}` satisfy
>
> **(i)** `Σ_w B_w = q_F^{\,k}`;
> **(ii)** `Σ_w B_w K_j(w) = 0` for `1 ≤ j ≤ k`;
> **(iii)** `|Σ_w B_w K_j(w)| ≤ q_F^{\,k}·A_j^⊥` for `j > k`, with `A_j^⊥` the MDS `[n,n−k]` weight
> distribution `A_j^⊥ = C(n,j)(q_F−1)Σ_{i≤j−k−1}(−1)^iC(j−1,i)q_F^{\,j−k−1−i}`.
>
> **Then `Σ_{w ≤ δn} B_w ≤ 2^{\max( n[H(δ)−ΔQ],\ H(ρ)/(2Δ) ) + o(n)}`.**

**No field element, no prime, no evaluation domain — a linear-programming statement in four
parameters.** Every arithmetic object the program has studied (`X_p`, the cyclotomic unit, the power
saving) lives in whether a *particular* `f` can push `S_j(f)` toward its trivial maximum; the
conjecture above asks only whether the constraints permit it at all.

## 4. NO-GO 1: the incidence-moment method dies at capacity, for every rate

For `r` distinct codewords in the list, `|A(c_1)∩⋯∩A(c_r)| ≤ k−1`, while power-mean convexity on the
column counts `d_i` forces `Σ_i d_i^{(r)} ≥ n(Λγ)^{(r)}` with `γ = 1−δ = ρ+Δ`. A contradiction needs
`γ^r > ρ`, i.e. `r < ln ρ / ln(ρ+Δ)`. Expanding:

> **`r_max = 1/(1 − Δ/(ρ|ln ρ|)) → 1` as `Δ → 0`.**
> At the prize (`ρ=1/2, Δ=1/256`): `Δ/(ρ|lnρ|) = 0.011272`, so **`r_max = 1.0114`** — no admissible
> `r ≥ 2` exists. **[verify]**

`r = 2` becomes admissible exactly at `γ² = ρ`, i.e. `δ = 1−√ρ` — **the Johnson radius, recovered as
the point where the method acquires its first usable moment.** The method's death near capacity is
therefore not a failure of effort but the `Δ → 0` limit of a formula, and it holds for **every rate**.

## 5. NO-GO 2: the one-sided Delsarte LP is vacuous — (iii) is not optional

> **REFUTED, in both directions, by exact measurement (`EXPT_the_two_sided_lp_collapses.md` §2, §4).**
> **(a) The one-sided LP is NOT vacuous.** Measured exactly: `LP₁(8,4,9,d=0) = 1` (against `N/2`, a
> factor `2^{−11.68}`), `LP₁(16,8,17,d=7) = 1430` (`2^{−21.22}`). The `Mδ_0` argument below fails
> because (ii) is `k` **simultaneous** equalities, not one — a single ratio `K_j(w_0)/K_j(0)` cannot
> satisfy all `j ≤ k`, and `|K_j(w)| ≤ K_j(0)` is far too lossy to yield `M ≤ N/2`.
> **(b) Constraint (iii) is INERT, so the conclusion "any proof must use the two-sided LP" is also
> wrong** — it should read *no LP of this form works at all*. In `208` exactly-solved `ρ=1/2` cells
> the optimal dual has `ν_j = 0` for every `j > k`, so `LP₂ = LP₁ = C(n,k)/C(n−d,k)` and **the LP
> value does not depend on `q`.** What survives, and is now known to be the exact optimum rather than
> an upper estimate, is the degree-`k` test polynomial and its packing value. See
> `ORCH_the_LP_is_dead.md`.

Drop constraint (iii) and keep only the classical Delsarte data (`B ≥ 0`, vanishing transform on
`[1,k]`). Put mass `M` at `w = 0` and the remainder anywhere above `δn`. Since `max_w|K_j(w)| =
K_j(0)`, constraint (ii) only forces `M·K_j(0) ≤ (|𝒞|−M)K_j(0)`, i.e.

> **`M ≤ |𝒞|/2`** — the one-sided LP permits `log₂Λ ≤ Qk − 1 = 134{,}217{,}727`. **Vacuous.**

And the natural dual test function confirms the diagnosis exactly. Take
`F(Z) = C(Z,k)/C((1−δ)n, k)` in the "agreement count" variable `Z = n−w`: it is nonnegative on all
integers, zero below `k`, and `≥ 1` for `Z ≥ (1−δ)n`. Its expectation under the uniform word
(`Z ∼ Bin(n, 1/q_F)`) is `E[C(Z,k)] = C(n,k)q_F^{−k}`, giving

  `Λ ≤ |𝒞|·E[F] = C(n,k)/C((1−δ)n, k)` — **exactly the combinatorial packing bound**, `2^{1013970}`
  at the prize. **[verify]**

> **The degree-`k` polynomial method reproduces packing and nothing more.** Constraint (iii) — the
> MDS dual weight distribution — is where `q_F` enters at all, and it is what kills the `Mδ_0`
> configuration: that configuration's `j>k` transform is `M·C(n,j)(q_F−1)^j` against a permitted
> `|𝒞|A_j^⊥ ≈ C(n,j)q_F^{\,j}`, forcing `M = O(1)` before cancellation is even considered.
> **Any proof must use the two-sided LP.**

## 6. What remains, stated as one problem

Everything above reduces the main term to a single analytic question, which I state as the round's
deliverable rather than dress as progress:

> **How much does restricting the dual certificate to degree `k` inflate the LP value above the
> annealed value — and does the two-sided constraint (iii) recover the loss?** At the prize point the
> permitted inflation is `2^{184.5}` (annealed `2^{−56.5}` to budget `2^{128}`), the one-sided method
> loses `2^{10^6}`, and the construction says at least `2^{179.7}` of the inflation is real.
> **The conjecture is that (iii) caps the inflation at exactly the construction's `2^{179.7}`.**

## 7. Standing

**BIT-GAIN 0.0000.** The lower half is a theorem; the upper half is restated without instantiation
and two routes to it are closed analytically.

Owned this round: the **lower-half theorem**; the **spectral identity `B̂_j = |𝒞|S_j(f)`** with the
vanishing on `[1,k]` from MDS duality, identifying the annealed term as the zero mode and the entire
deviation as high-frequency — the corpus's condensate condition in scheme-theoretic form; the
**final analytic statement of the master conjecture** as a two-sided moment problem in `(n,k,q_F,δ)`
with no prime in it; **no-go 1**, `r_max = 1/(1−Δ/(ρ|lnρ|)) → 1`, killing the incidence-moment method
at every rate and recovering Johnson as the point where `r=2` becomes admissible; and **no-go 2**,
the one-sided Delsarte LP being vacuous (`Λ ≤ |𝒞|/2`) with the natural test polynomial reproducing
the packing bound exactly, proving constraint (iii) essential.

**Not claimed:** the upper half (it is the prize); that the two-sided LP is *sufficient* — only that
it is *necessary*, and that the one-sided one is not; the `[verify]` arithmetic.

**Delegated (opus, per standing rule — sonnet scans, opus reasons, never Fable):** solve the two-sided
LP numerically at small matched parameters on the phase boundary `ε* = |𝔽|^{−1/2}` — e.g.
`n = 16, 32, 64` with `ρ = 1/2` and `q_F` chosen so `2β = Q` — and compare its value against
`max(annealed, construction)`. **If the LP value tracks the max, the conjecture has a proof strategy
and the remaining work is asymptotic analysis of a known program; if the LP value overshoots, the LP
is insufficient and we learn that before investing in it.** That is a decisive, cheap, and entirely
instantiation-free experiment.
