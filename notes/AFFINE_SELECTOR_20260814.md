# THE AFFINE SELECTOR: bad slopes are secant slopes, and a localized pair's bad slopes are its coordinate ratios
**2026-08-14.** A new elementary mechanism, derived from nothing but [ABF26] Def 4.3 and the MDS
property. It gives a **complete, self-contained, EXACT determination of `ε_mca` for
`δ ≤ (1−ρ)/3`**:

> **`max_lines B = ⌊δn⌋ + 1`, so `ε_mca(δ) = (⌊δn⌋+1)/q` — exactly, not up to constants** —
> whenever `3⌊δn⌋ ≤ n−k`.

Upper bound and matching extremizer come from the same mechanism, with no Johnson bound, no list
decoding, no pigeonhole and no counting over flats. More importantly the argument **localizes the
entire obstruction to capacity into one inequality** (`3t ≤ n−k`, Theorem III); everything else in
the route is free. Verified in `experiments/affine_selector_20260814.py`,
`affine_extremal_20260814.py`, `affine_falsify_20260814.py`: an adversary seeded at the extremizer
reached exactly `t+1` at every `t` inside the hypothesis and **never exceeded it**. **The prize is
not proved, and the range reached is below what is already published.** HANDOFF untouched per
instruction.

---

## 0. Setup

`𝒞 = RS[𝔽,ℒ,k]`, `|ℒ| = n`, MDS (a nonzero codeword has at most `k−1` zeros). Fix `δ`, put
`t = ⌊δn⌋`. For the line `L = {f₁+γf₂}` let `Γ` be the set of MCA-bad slopes and `B = |Γ|`.
For `γ ∈ Γ` fix a witness: `T_γ` with `|T_γ| ≤ t`, `S_γ := T_γ^c`, and `c_γ ∈ 𝒞` with
`(f₁+γf₂)|_{S_γ} = c_γ|_{S_γ}`, such that **not both** `f₁,f₂ ∈ V_{T_γ}`.

Previous rounds studied the *flats* `V_T`. This one studies the partial map `γ ↦ c_γ`, which I
will call the **selector**.

## 1. Localization — the heart of the matter

Everything below rests on one observation, which is elementary and, I think, the real mechanism.

> **Theorem I (Localization).** Suppose `2t ≤ n−k` and suppose `f₁` and `f₂` are **both supported
> in a common set `T*` with `|T*| ≤ t`**. Then every bad slope has the form
> **`γ = −f₁(x)/f₂(x)` for some `x ∈ T*` with `f₂(x) ≠ 0`.** In particular `B ≤ |T*| ≤ t`.
>
> *Proof.* Let `γ` be bad with witness `T_γ`, `S_γ = T_γ^c`, `c_γ ∈ 𝒞`. The word `f₁+γf₂` is
> supported in `T*`, so `c_γ` vanishes on `S_γ \ T*`, a set of size `≥ (n−t) − t = n−2t ≥ k`. An
> MDS codeword with `≥ k` zeros is zero, so `c_γ = 0` and hence
>
>   **`f₁ + γ f₂ = 0` on `S_γ`.**   (∗)
>
> Next, `f₁ ∈ V_{T_γ} ⟺ f₁|_{S_γ} = 0`: `(⇐)` take the zero codeword; `(⇒)` a codeword equal to
> `f₁` on `S_γ` vanishes on `S_γ \ T*` (`≥ k` points) hence is zero. Same for `f₂`.
>
> If `f₂|_{S_γ} = 0` then by (∗) also `f₁|_{S_γ} = 0`, so **both** lie in `V_{T_γ}` — contradicting
> badness. So there is `x ∈ S_γ ∩ T*` with `f₂(x) ≠ 0`, and (∗) at `x` gives `γ = −f₁(x)/f₂(x)`.
> Distinct bad slopes need distinct `x`, since `x` determines the ratio. ∎

Read it slowly: for a localized pair the bad set is **not estimated, it is identified**. It is the
set of coordinatewise ratios `−f₁(x)/f₂(x)`, one candidate per coordinate of the support. No
averaging, no pigeonhole, no counting — an exact description of the object. This is the "exact
shape" the season has been asking for, in the regime where the shape is forced.

Stated for a general support (the proof above only used `|S_γ \ T*| ≥ k`, which holds whenever
`|T*| ≤ n−t−k`): **every bad slope is a coordinate ratio, so `B ≤ |T*|`.**

**And it is attained, exactly.** Read forwards, Theorem I is a construction:

> **Theorem II (Sharpness).** Fix `T*` with `|T*| = m ≤ n−t−k` and distinct nonzero
> `{γ_x}_{x∈T*}`. Put `f₂ = 1_{T*}` and `f₁ = −Σ_x γ_x·1_x`. If `m ≤ t+1` the bad set is
> **exactly** `{γ_x}`, so `B = m`. Taking `m = t+1` gives `B = t+1`.
>
> *Proof.* `⊆` is Theorem I. For `⊇`: `f₁+γ_x f₂` vanishes off `T*\{x}`, a set of size
> `m−1 ≤ t`, so with `T := T*\{x}` we get `f₁+γ_x f₂ ∈ Coord_T ⊆ V_T`. But `f₁ ∉ V_T`: `S = T^c`
> contains `x`, and a codeword equal to `f₁` on `S` vanishes on `S \ T*` (`≥ k` points) hence is
> zero, while `f₁(x) = −γ_x ≠ 0`. So `γ_x` is bad. ∎

The `+1` is not slack: the witness for `γ_x` must erase only `T*\{x}`, so a support of size `t+1`
is exactly affordable, and a support of size `t+2` is not. **The upper bound and the construction
meet.**

Measured (`affine_extremal_20260814.py`, `q=97, n=32, k=2`): with `|T*| = t` the measured bad set
**equals** the ratio set with `B = t` for every `t ∈ {2,…,15}`; with `|T*| = t+1` it equals the
ratio set with `B = t+1` for every `t ∈ {2,…,10}`. The control — the same construction with ratios
drawn from a pool of 3, forcing collisions — gives `B = 3` at `t = 8` and `t = 10`, confirming that
what is counted is the **ratio set** and not the support. Independently
(`affine_falsify_20260814.py`) an adversarial hill-climb seeded at the extremizer reached exactly
`t+1` at `t = 4,6,8,10` and never exceeded it.

## 2. The secant identity — why pairs, and why the radius doubles

> **Lemma 3 (secant).** For `γ ≠ γ'` in `Γ` put `d_{γγ'} := (c_γ−c_{γ'})/(γ−γ') ∈ 𝒞` and
> `a_{γγ'} := c_γ − γ d_{γγ'} ∈ 𝒞`. Then on `S_γ ∩ S_{γ'}`, **`f₂ = d_{γγ'}` and `f₁ = a_{γγ'}`**.
>
> *Proof.* Subtract the two witness equations: `(γ−γ')f₂ = c_γ − c_{γ'}`; then
> `f₁ = c_γ − γf₂`. ∎

This is why the problem is about *pairs* of bad slopes. A single bad slope says something only
about `f₁+γf₂`; **two bad slopes say something about `f₁` and `f₂` separately**, on their overlap
— which has size `≥ n−2t`. That is the mutual structure, produced by subtraction and nothing else.
It also explains, structurally, a barrier the program had only observed: **the pair mechanism sees
radius `2δ`, not `δ`.** Any argument built on pairs of bad slopes is forced into a list question at
twice the radius. That is the list-containment barrier (Theorem A of `PRIZE_PROOF_MODULO_BC`),
now derived rather than encountered.

> **Lemma 4 (Newton / transitivity).** `(γ−γ')d_{γγ'} + (γ'−γ'')d_{γ'γ''} = (γ−γ'')d_{γγ''}` (both
> sides are `c_γ − c_{γ''}`). Hence `d_{γγ'} = d_{γ'γ''} ⟹ d_{γγ''}` is the same.

Colour each pair `{γ,γ'}` by `d_{γγ'}`. Lemma 4 says every colour class is a disjoint union of
cliques, so **the edges of the complete graph on `Γ` are partitioned into cliques** (an edge
partition, not a vertex partition). Inside a clique with colour `d` there is one `a ∈ 𝒞` with
`c_γ = a + γd`: **the selector is affine on each clique.**

> **Lemma 5 (a clique localizes the pair).** For a clique `K` of size `m ≥ 2` with data `(a,d)`,
> set `u = f₁−a`, `v = f₂−d`. Then `u,v` vanish on `W_K := ⋃_{γ≠γ'∈K}(S_γ∩S_{γ'})` and
> `|W_K^c| ≤ (Σ_{γ∈K}|T_γ|)/(m−1) ≤ mt/(m−1)`; so `m ≥ t+2 ⟹ |W_K^c| ≤ t`.
>
> *Proof.* Affineness gives `u+γv = 0` on `S_γ`; subtracting across `γ≠γ'` on the overlap gives
> `(γ−γ')v = 0`, so `v = 0` and then `u = 0` there. A point outside `W_K` lies in `T_γ` for all but
> at most one `γ ∈ K`, so it is charged `≥ m−1` times. Finally `mt/(m−1) = t + t/(m−1) < t+1` when
> `m−1 > t`, and the cardinality is an integer. ∎

Badness is invariant under `(f₁,f₂) ↦ (f₁−a, f₂−d)` for `a,d ∈ 𝒞`, since every `V_T` is a subspace
containing `𝒞`. So Lemma 5 says: **a long affine piece of the selector forces the pair, after a
codeword gauge shift, onto a support of size `≤ t`** — precisely Theorem I's hypothesis.

> **Corollary (clique bound).** If `2t ≤ n−k` then every clique has size `≤ t+1`.
>
> *Proof.* A clique of size `≥ t+2` localizes the pair (Lemma 5 + gauge), and then Theorem I gives
> `B ≤ t`, contradicting `B ≥ m ≥ t+2`. ∎

> **STRENGTHENED (same day, `CLIQUE_UNCONDITIONAL_20260814.md`, Theorem VII): the hypothesis
> `2t ≤ n−k` comes off entirely — `M ≤ t+1` for all `t ≤ n−k`, i.e. up to capacity.** The slices
> `T*_γ := S_γ ∩ T*` are pairwise disjoint (a point of `T*` misses at most one `T_γ`), so the MDS
> step needs only the surplus `n−k−t ≥ 0` rather than `2t ≤ n−k`, and disjointness then supplies
> the count directly: `m ≤ |T*| ≤ mt/(m−1)`.

## 3. The collapse, and the one inequality where capacity is lost

> **Theorem III (collapse).** If `3t ≤ n−k` then all divided differences coincide, so `Γ` is a
> single clique.
>
> *Proof.* For any three bad slopes, `d_{γγ'} − d_{γ'γ''}` is a codeword vanishing (Lemma 3) on
> `S_γ ∩ S_{γ'} ∩ S_{γ''}`, of size `≥ n−3t ≥ k`. MDS ⟹ it is zero; Lemma 4 propagates. ∎

> **Theorem IV (exact determination).** If `3⌊δn⌋ ≤ n−k` then `B ≤ ⌊δn⌋+1` for every line, and
> Theorem II's construction attains it. Hence
>
> > **`max_lines B = ⌊δn⌋+1` and `ε_mca(δ) = (⌊δn⌋+1)/q`, exactly.**
>
> *Proof of the upper bound.* Theorem III makes `Γ` a single clique of size `B`. If `B ≥ t+2`,
> Lemma 5 plus the gauge puts both words on a support of size `≤ t`, and Theorem I then gives
> `B ≤ t` — contradiction. ∎

**This is the only place capacity is lost.** Lemmas 3–5, Theorem I and the clique bound all cost
at most `2t ≤ n−k`; the *triple* intersection in Theorem III is what costs the third. Buying the
collapse with pairs instead is strictly worse: two size-2 cliques merge only when `4t ≤ n−k`.

> **SUPERSEDED IN RANGE (same day).** `AFFINE_COLLAPSE_20260814.md` shows `3t ≤ n−k` is only the
> *worst case* of Theorem III: the real statement is a covering dichotomy (a non-collapsing triple
> must have `|T∪T∪T| ≥ n−k+1`), and `B` witness sets of size `t` in `[n]` cannot avoid each other,
> so typical unions are `≈ n(1−(1−δ)³)` rather than `3δn`. That moves the range to
> `δ < min(1−ρ^{1/3}, (1−ρ)/2)`. Theorem IV's **exact** constant `⌊δn⌋+1` still holds only in the
> range below, where the collapse is unconditional; past it the bound is `O(δn)`.

Beyond the collapse the structure survives in weakened form: distinct cliques of size `≥ 2` carry
distinct pairs `(a,d)` (if two shared one, Lemma 3's formula would merge them), each explaining
`f₁` and `f₂` *simultaneously* on `≥ n−2t` coordinates. Writing `L₂` for the number of such
mutually-explaining pairs, the edge partition gives `C(B,2) = Σ_K C(m_K,2) ≤ L₂·C(t+1,2)`, so

> **`B ≤ ½ + √(¼ + L₂·t(t+1))`, i.e. `B ≲ (δn)·√L₂`** — bad slopes grow only like the **square
> root** of the list size, because the information a bad slope carries lives on pairs.

At prize parameters this is vacuous (`2δ ≈ 0.99 > 1−ρ`), which is the honest content of the
barrier: the pair mechanism's radius doubling is fatal exactly where the prize lives.

## 4. What was measured

`affine_selector_20260814.py` at `q=97, n=32, k=2` (so `n−k = 30`):

- The secant identity, the clique structure of each colour class, the locality bound of Lemma 5,
  and the injectivity of `clique ↦ (a,d)` **hold on every line tested**, inside and outside every
  hypothesis. Lemma 5's counting bound is **exactly saturated** (ratio 1.00) at `a = 8` — tight,
  never violated.
- In the far regime (`a=8`, `t=24`, outside every hypothesis) a monomial line has `B = 33` split
  into 404 cliques with maximum clique 9. The season's adversarial census witness with `B = 58`
  decomposes into **1084 cliques with maximum clique exactly 25 = t+1** — the clique ceiling
  attained on the nose, at a radius where the proved hypothesis `2t ≤ n−k` fails by a factor 1.6.
  So beyond the collapse the bad set is genuinely multi-clique, as the theory says, and the clique
  bound appears to survive well outside the range where it is proved.

  > **RESOLVED — now Theorem VII of `CLIQUE_UNCONDITIONAL_20260814.md`, proved for all `t ≤ n−k`.
  > The measured `25 = t+1` below is the theorem attained, not a coincidence.** Original text:
  >
  > **Registered conjecture (CLIQUE).** Every clique has size `≤ ⌊δn⌋+1` unconditionally, i.e.
  > without `2t ≤ n−k`. Evidence: attained exactly (25 at `t=24`) and never exceeded in any line
  > measured. This would not by itself give BC — the *number* of cliques is unbounded (1084 here)
  > — but it is the natural strengthening and it is cheap to attack further.
- Inside the hypothesis, random and monomial lines have `B = 0`, and a hill-climb from monomial
  starts found nothing — the survey climb tested nothing, because the extremizers are not there.
  The extremizers are the **localized** pairs of Theorem II, and an adversary seeded at them is
  the only sharp test; that run is `affine_falsify_20260814.py`.

## 5. What this does and does not do for the prize

**Does.** It supplies the program's first complete, self-contained, *exact* determination of
`ε_mca` in a nontrivial range — `ε_mca = (⌊δn⌋+1)/q` for `δ ≤ (1−ρ)/3`, upper bound and matching
extremizer from one mechanism, with the constant pinned rather than estimated — plus an exact
normal form (localized pair ⟹ bad slopes are the coordinate ratios) and the square-root law.

**Does not.** `(1−ρ)/3` is **weaker than the published state of the art**: correlated agreement is
known up to the unique-decoding radius `(1−ρ)/2` and to the Johnson bound, and [ABF26] give the
mutual version. So Theorem IV is not a new record; its value is that it is elementary and isolates
the obstruction. Nothing here proves WEAK-BC or the prize.

**The honest localization.** In this route the entire distance from `(1−ρ)/3` to `1−ρ` is the
failure of the triple intersection in Theorem III to reach `k` coordinates. Any improvement must
either (i) obtain the collapse from fewer than three witnesses, or (ii) bound the number of
cliques without a list bound at radius `2δ`. Both are concrete; neither is resolved here.

## 6. Fences

Theorems I–IV and Lemmas 3–5 are complete proofs from [ABF26] Def 4.3 as transcribed in
`LANDING.md` plus MDS-ness. They are stated for a fixed choice of witness per bad slope; the
clique structure depends on that choice, and the experiment fixes a canonical one (largest
agreement, then least codeword index), so the measured structure is well defined. `L₂` is a count,
not a bound — the square-root display is conditional on whatever list bound one supplies.
Measurements are at one small instance (`q=97, n=32, k=2`); they test the identities, not the
asymptotics. HANDOFF untouched per instruction.
