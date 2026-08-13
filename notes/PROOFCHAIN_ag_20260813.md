# AN ALGEBRAIC-GEOMETRY PROOF CHAIN
**2026-08-13.** Derived, not surveyed. Each arrow is an implication. Status is on the arrow,
not on the poetry. The chain would resolve the Grand MCA Challenge in the sense of `LANDING.md`
§1.1 (two-sided `δ*` at `ε* = 2^{−128}`). It does not yet: one geometric bound is missing.
That bound is stated as a lemma about schemes, not as pigeonhole, Fourier, or entropy.

> **Review (same day).** Lemma K (`s_ℓ ≤ 3`) puts the difficulty in the wrong case. Small
> unpaired size is the *easy* case (GV / height). The strip is *large* unpaired size. The
> slice bound `n^{s−4/3}` does not sum to a prize bound over `s`. Corrected elementary
> chain: `notes/PROOFCHAIN_elementary_20260813.md` (factor `P = H(x^2) P_U`; open
> statement is lacunary cyclotomic divisors coprime to `P(−x)`). Steps 0–4 and
> Proposition U below survive.

Dictionary: `AG_MACHINERY` (objects), `IDENTITIES_not_pigeonhole` (Ξ, fold recurrence),
`CHAIN` (occupancy), `STEP_char0_rigidity` (Theorem A), `DELTA_SANDWICH` (T1 and the
staircase). This file is the implications that turn those objects into a prize proof.

---

## Goal

Let `𝒞 = RS[𝔽_p, μ_n, k]`, `n = 2^b`, `ρ = k/n ∈ {1/2,1/4,1/8,1/16}`, `p ≡ 1 (mod n)`,
`p < 2^{256}`, `n = 2^{20}` at the canonical instance. Write `ε(δ) := p · ε_mca(𝒞,δ)` and
`B := 2^{b−128}` (the budget in units of `ε·p`).

> **If the chain closes,** then
> ```text
>     ε(δ)  =  Θ̃( max( L(δ),  C(n, ⌈(1−δ)n⌉) / p^h ) )
> ```
> with `L(δ)` the crystal staircase (`DELTA_SANDWICH` §1, proven) and `h = (1−δ)n − k`,
> and therefore
> ```text
>     δ*_𝒞  =  min{ δ : max(L(δ), A(δ)) > B },
> ```
> two-sided, which is `min(r_E, δ_rung)` at the four rates. That is the prize.

The lower bound `ε ≥ L` is already a theorem. The chain below is the matching upper bound.

---

## Step 0 — MCA is a fibre count  **[PROVEN]**

A pair `(f₁, f₂)` and a scalar `γ` is MCA-bad at radius `δ` iff there is an agreement set
`A ⊂ μ_n`, `|A| ≥ (1−δ)n`, on which `f₁ + γ f₂` agrees with some codeword, but `(f₁, f₂)`
do not jointly agree with an interleaved codeword on that same `A`.

By the tube reduction (`DELTA_SANDWICH` step 1; `STEP_char0` §1): after translating the
line so that the model case is `f₁ = x^j`, `j = |A|`, the codeword condition is that the
vanishing polynomial `z_A` has a gap of length `h = j − k` in its coefficients (free
indices supplied by `f₂` only enlarge the fibre, and are Theorem A′). Hence

```text
    ε(δ)  ≤  max_j  N(p; n, j, h) · (poly n),
```

with `N(p; n, j, h) = #{ A ⊂ μ_n : |A| = j, e_1(A) = ⋯ = e_h(A) = 0 }`. (The poly is the
number of lines that can realise a given `A` as agreement set; it is absorbed in the
budget `τ_max ≈ 6`, `PRIZE_SYSTEMATIZATION` N4.)

*This is T1. The prize is a bound on `N`.*

---

## Step 1 — Vieta: the gap is a linear subspace  **[ID, derived]**

Let `𝔸^j` be the space of monic degree-`j` polynomials, coordinates the elementary
symmetric functions `(e_1, …, e_j)`. Let

```text
    L_h  :=  V(e_1, …, e_h)  ⊂  𝔸^j.
```

This is a linear subspace, isomorphic to `𝔸^{j−h}`. Let `Z_n ⊂ 𝔸^j` be the closed
subscheme of squarefree monic degree-`j` divisors of `x^n − 1` (over `S = Spec ℤ[1/n]`:
finite étale of rank `C(n,j)`). Vieta `σ : C_{n,j} → 𝔸^j` identifies `C_{n,j}` with
`Z_n`, and

```text
    N(p; n, j, h)  =  # (L_h ∩ Z_n)(𝔽_p).
```

Two consequences, both identities:

1. **The gap equations have degree 1 in the ambient where the count lives.** The degree
   wall of `THINK_ag` / `AG_MACHINERY` Lemma D was about power sums on `𝔾_m^j`. After
   Vieta, that wall is gone. What remains hard is `Z_n`, not `L_h`.
2. **Newton on `L_h`:** `h e_h = (−1)^{h−1} p_h`, so `L_h = L_{h−1} ∩ V(e_h)` is a tower
   of hyperplane sections of `Z_n`. The count is nested:
   ```text
       L_h ∩ Z_n  =  (L_{h−1} ∩ Z_n) ∩ V(e_h).
   ```

Over `ℚ̄`, `Z_n` is `C(n,j)` Galois points (the `j`-subsets of `μ_n`). Over a split prime,
it is `C(n,j)` 𝔽_p-points. The scheme `𝒯_{n,j,h}` of `AG_MACHINERY` is `σ^{−1}(L_h)`.

---

## Step 2 — characteristic 0: the intersection is the crystal  **[PROVEN]**

> **Theorem A** (`STEP_char0`, one identity `∏_{z∈μ_M}(1−azt) = 1−a^M t^M`).
> `(L_h ∩ Z_n)(ℚ̄)` consists exactly of the polynomials `P(x) = Q(x^M)` with
> `M = 2^{⌈log₂(h+1)⌉}` and `Q` squarefree dividing `x^{n/M} − 1`, `deg Q = j/M`.
> Count: `C(n/M, j/M)`.

Geometrically: `L_h ∩ Z_n` over the generic point of `S` is the Kummer-pullback locus
`𝒯^{cryst}`. Residual points over `𝔽_p` are specialisations that do not lift to `ℚ̄`.
They are the reductions of Galois orbits of `Z_n` that missed `L_h` in characteristic 0
and landed on `L_h` at `p`. That is Identity 4 (the Norm): `p | 𝒩_k(A)` for `k ≤ h`.

*The upper bound is therefore `N = N_cryst + N_res`, with `N_cryst` closed form, and the
prize is `N_res ≤ n^{O(1)}` on the strip (or `≤ A(δ)` above `r_E`).*

---

## Step 3 — the Kummer correspondence on coefficient space  **[derived, ELEM]**

The map `[2] : X_n → X_{n/2}`, `x ↦ x^2`, induces a correspondence on `Z_n`. In
coefficients: for `P = z_A`,

```text
    P(x) P(−x)  =  (−1)^j  z_{A ∪ (−A)}(x) · (a square factor from A ∩ (−A)).
```

Write `A = U ⊔ P ⊔ (−P)` with `U = −U` empty, `U ∩ (−U) = ∅` (the unpaired set), and
`P` a choice of one from each antipodal pair in `A`. Then:

- `z_{P ∪ (−P)}(x) = Q(x^2)` for `Q = z_{P^2}` of degree `|P|`, hence lies in `L_m` for
  all odd `m`, and for even moments reduces to a point of `Z_{n/2}`.
- `z_U` carries every odd elementary symmetric function of `A` (Lemma N: odd power sums
  of `A` equal those of `U`).

So the intersection `L_h ∩ Z_n` *factors*, as a correspondence, through

```text
    (L_{h'} ∩ Z_{n/2})   ×   (odd-gap conditions on U ⊂ μ_n, U ∩ (−U) = ∅).
```

This is Identity 3, written on `Z_n` rather than in the group ring: a four-state occupancy
per fibre `{b, −b}` (empty / left / right / both), the “both” state recursing to
`Z_{n/2}`, the singleton states sourcing `U`.

---

## Step 4 — unpaired trichotomy  **[ELEM, proved here]**

Let `A ∈ (L_h ∩ Z_n)(𝔽_p)` with `h ≥ 1`, and let `s = |U(A)|` be the unpaired size.

> **Proposition U.**
> `s ≠ 1` and `s ≠ 2`. Hence either `s = 0` (`A` is `M = 2`-periodic, and by Theorem A
> either crystal or a pullback of a residual point of `L_{h'} ∩ Z_{n/2}`) or `s ≥ 3`.

*Proof.* `p_1(A) = p_1(U) = 0` since `h ≥ 1` and antipodal pairs cancel.

- If `s = 0`, we are done.
- If `s = 1`, `U = {u}`, then `p_1 = u ≠ 0` (`u ∈ μ_n ⊂ 𝔽_p^×`). Contradiction.
- If `s = 2`, `U = {u, v}`, then `u + v = 0`, so `v = −u`. Then `U` is an antipodal pair,
  contradicting unpaired. ∎

*Corollary.* Residual points of `L_h ∩ Z_n` (non-crystal) have `s ≥ 3` at every Kummer
level `ℓ` with `2^ℓ ≤ h`. (If `s = 0` at a level with `2^ℓ > h`, Theorem A says crystal.)

This is the geometric content of “crystal = zero occupancy entropy” (`CHAIN` Lemma Z),
as a 2-line argument, with no entropy.

---

## Step 5 — the residual scheme is a complete intersection on the unpaired torus  **[derived]**

Let `𝒰_{n,s} ⊂ 𝔾_m^s` be the open of distinct coordinates with no antipodal pair
(`x_i ≠ ± x_k` for `i ≠ k`, `x_i ≠ −x_i`). Let `W_{s,h} ⊂ 𝒰_{n,s}` be cut out by the
odd (and, with the paired contribution, even) gap equations pulled back from `L_h`.
By Proposition U, every residual 𝔽_p-point of `L_h ∩ Z_n` maps to a point of
`W_{s,h} ∩ μ_n^s` for some `s ≥ 3`.

The odd part of the gap, in isolation, is

```text
    p_1(U) = p_3(U) = ⋯ = p_{2⌊(h−1)/2⌋+1}(U)  =  0
```

— a complete intersection of type `(1, 3, 5, …)` on `𝒰_{n,s}`, defining degrees odd and
**independent of `n` and of `j`**. (Even equations mix in the paired data from Step 3;
after deleting a crystal pullback they are conditions of the same shape on a smaller
group.) This is the correct degree: not `j`, not `n`, but `O(h)`.

Write `N_res(n, j, h) ≤ Σ_{s≥3}  (1/s!) · #(W_{s,h} ∩ μ_n^s) · C(n/2, (j−s)/2)`,
the last factor choosing the paired block (empty if `j−s` odd). Finite sum, `s ≤ j`.

---

## Step 6 — reduction to a curve, at the cost of a slice  **[derived; bound not yet]**

Fix `s − 2` coordinates of `U` in `μ_n`. The remaining two, `(u, v)`, satisfy the odd-gap
equations with the frozen sum. For the first equation alone (`h ≥ 1`):

```text
    u + v  =  c,     c  =  −p_1(U_{\mathrm{frozen}}) ∈ 𝔽_p,     u^n = v^n = 1.
```

If `c ≠ 0` this is the translate `u + v = c` in `μ_n × μ_n`, a curve of bidegree `(n, n)`
in the closure in `ℙ^1 × ℙ^1` (because `u^n = 1` is degree `n`). If `c = 0` then
`v = −u`, forbidden on `𝒰`. So every residual slice with `p_1 = 0` is a **non-subtorus**
curve: it is not a translate of a subtorus of `𝔾_m^2` (those are `u^a v^b = λ`). This is
exactly the Corvaja–Zannier / Garcia–Voloch hypothesis.

> **Lemma (slice).**  **[literature, applies]**
> For `c ≠ 0` and `|μ_n| ≤ p^{3/4}`,
> ```text
>     #( {u + v = c} ∩ μ_n² )  ≪  n^{2/3}.
> ```
> Garcia–Voloch / Heath-Brown–Konyagin. Corvaja–Zannier gives the same shape with a
> degree factor; here the plane model has degree `n`, so CZ’s `D^{O(1)} n^{2/3}` is
> worse, and **GV/HBK is the bound to use on this slice**.

Higher odd equations `p_3(U) = 0` etc. cut the slice further (0-dimensional on the curve,
or empty). They only help. The danger is the number of slices: there are `≤ n^{s−2}` of
them, so

```text
    #(W_{s,h} ∩ μ_n^s)  ≪  n^{s−2} · n^{2/3}  =  n^{s − 4/3}
```

from `p_1` alone. Compared with trivial `n^s`, this saves `n^{4/3}`; compared with
annealed `C(n,s)/p^{h_{\mathrm{odd}}}` it is useless unless **`s` is small**.

*This is the degree wall, correctly placed: not in the gap equations (linear after
Vieta), not in GV (which saves `n^{1/3}` per slice), but in the number of slices, i.e.
in `s`.*

---

## Step 7 — the missing lemma: Kummer descent of unpaired size  **[OPEN, geometric form]**

Identity 3 / Step 3 iterates. At fold depth `ℓ`, unpaired size `s_ℓ` lives in
`μ_{n/2^ℓ}`, and GV applies as long as `n/2^ℓ ≤ p^{3/4}` (true at the prize for all
`ℓ ≥ 0`). The slice bound becomes

```text
    #(W ∩ μ_{n/2^ℓ}^{s_ℓ})  ≪  (n/2^ℓ)^{s_ℓ − 4/3}.
```

This is `≤ n^{O(1)}` iff `s_ℓ = O(1)`, and `≤ poly(n)` at prize scale iff `s_ℓ ≤ 4`
or so (since `(2^{20})^{8/3} ≈ 2^{53}`, already past the budget `2^{127}` at `s_ℓ = 4`
without the `1/s!` and paired factors — the arithmetic is tight and wants `s_ℓ ≤ 3`).

> **Lemma K (Kummer descent of residual unpaired size).**  **[OPEN — the one lemma]**
> Every residual point of `(L_h ∩ Z_n)(𝔽_p)`, `h ≥ 1`, has unpaired size
> `s_ℓ ≤ 3` at some level `ℓ` with `2^ℓ ≤ h` and `n/2^ℓ ≤ p^{3/4}`.

Given Lemma K, Proposition U forces `s_ℓ = 3` at that level (not 1 or 2, not 0 which
would already be crystal or inductive). Step 6 with `s = 3` has **one slice class up to
`μ_n`-scaling**, and GV gives

```text
    #(W_{3,h} ∩ μ_{n/2^ℓ}^3)  ≪  (n/2^ℓ)^{2/3}.
```

At `ℓ` with `n/2^ℓ ∼ n/h ∼ 2^8` this is `≪ 2^{16/3} ≈ 40`. Multiplied by the paired
count `C(n/2^{ℓ+1}, ·)` which at residual (non-crystal) is absorbed into a lower
inductive `N_res(n/2, ·)` or is `O(1)` if the paired block is empty. Induction on
`n = 2^b` closes `N_res ≤ n^{O(1)}`.

*Lemma K is fold-balance, stated as a bound on a scheme-theoretic fibre of the Kummer
correspondence, not as an `L²` inequality on `ε`. It is the only open arrow.*

Why it should be true, geometrically: a residual point with `s_ℓ ≫ 3` at every level
is mixed on many fibres and clopen on none — a configuration of positive occupancy
entropy at every scale. Theorem A says no such point exists over `ℚ`. Over `𝔽_p` it
would be a positive-dimensional family of reductions, i.e. a subscheme of `W_{s,h}`
defined over `ℤ` with a nonempty special fibre and empty generic fibre. Finite
schemes over `S` cannot acquire points at `p` without `p` dividing a norm
(Identity 4). Lemma K is the claim that this norm’s vanishing forces the unpaired
support to drop to 3 before `p` is large enough to be a prize prime — or that
intermediate-`s` components have norms too large to vanish (height on the defect,
Theorem B′, Case Low of `CHAIN`).

The two cases of `CHAIN` §5 are this lemma split by `s_ℓ`: `s_ℓ ≤ 3` is High-and-small
(GV finishes); `s_ℓ` large but concentrated on few fibres is Low (height on the
defect). Lemma K says there is no third component of `W_{s,h}` with `s` large *and*
spread.

---

## Step 8 — assembly  **[the prize, modulo Lemma K]**

Assume Lemma K. Then:

1. `N = N_cryst + N_res` (Step 2).
2. `N_cryst = C(n/M, j/M)` (Theorem A), which is `L(δ)` after maximising over rungs
   (`DELTA_SANDWICH`, pinned `r' = ρN+1`).
3. `N_res ≪ n^{C}` on the strip, by Step 7 + GV on `s = 3` + induction on `b`
   (Steps 4–6).
4. Above `r_E`, Identity 1’s trivial coefficient `C(n,j)/p^h` exceeds 1; the same
   descent bounds the residual characters enough to give `N ≤ N_cryst + O(C(n,j)/p^h)`
   (annealed), because the `s = 3` GV error is `o(C(n,j)/p^h)` once that main term
   exceeds 1. *(This last comparison is arithmetic, not geometry, and should be
   checked at the four rates; it is the only numerical obligation besides Lemma K.)*
5. Step 0: `ε(δ) ≤ poly(n) · N`. Budget `B = 2^{b−128}` absorbs `poly(n)` (N4).
6. Matching lower bound `ε ≥ L` already proved. Therefore
   ```text
       ε(δ)  =  Θ̃(max(L(δ), A(δ))),
       δ*_𝒞  =  min{δ : max(L, A) > B}  =  min(r_E, δ_rung)
   ```
   at the four rates, two-sided.

That is LANDING §1.1, for MCA. The list-decoding challenge is not this chain:
[BCHKS25] Thm 1.9 says a CA bound past Johnson *requires* a list bound, but the
chain bounds the *Boolean* kernel of `Φ_h`, which *is* the list of smooth-domain
agreement sets, hence *is* the list-size input of Thm 1.9 for this `ℒ`. Closing
Lemma K therefore supplies both grand challenges on smooth domains, up to the
known square-root loss of [GCXK25] Thm 5.1 if one routes MCA through lists rather
than through T1. T1 is the direct route; the list challenge is a corollary.

---

## What the arrows are

```text
ε_mca
  ──T1──►  N = #(L_h ∩ Z_n)(𝔽_p)                 [PROVEN]
  ──Vieta──►  L_h linear, Z_n cyclotomic 0-cycle  [ID]
  ──Thm A──►  N = C(n/M, j/M) + N_res             [PROVEN]
  ──Kummer──►  N_res lives on W_{s,h} ∩ μ_n^s, s≥3 [ELEM, Prop U]
  ──slice──►  each 2-plane meets μ_n² in ≪ n^{2/3} [GV/HBK]
  ──Lemma K──► s_ℓ = 3 at some fold depth          [OPEN]
  ──GV at s=3──► N_res ≤ n^{O(1)}                  [literature, given K]
  ──T1 + N4──► ε ≤ poly · max(L, A, 1)             [arithmetic]
  ──sandwich lower──► matching attack               [PROVEN]
  ──► δ* = min(r_E, δ_rung)                        [the prize]
```

Seven proven arrows, one open (Lemma K), one literature bound (GV/HBK, fetched:
Garcia–Voloch 1988 / Heath-Brown–Konyagin 2000, valid at `|H| = p^{0.078}`), one
arithmetic check (annealed vs `n^{2/3}` above `r_E`).

---

## What this chain is not

It is not a proof. Lemma K is not Theorem A (A is generic fibre; K is special fibre
of the Kummer correspondence). It is not Stepanov on `V^{gap} ⊂ 𝔾_m^j` (that pays
`j` variables; after Vieta and unpaired reduction one pays `s` variables, and K
makes `s = 3`). It is not Fourier or height; GV is the third mechanism, applied
to the one curve Proposition U isolates once K has dropped `s`.

The object to prove is: **a residual point of `L_h ∩ Z_n` cannot keep unpaired size
`≥ 4` down the entire Kummer tower.** That is a statement about a correspondence
on a 0-dimensional scheme over `Spec ℤ[1/n]`, and it is the whole remaining
algebraic geometry of the prize.
