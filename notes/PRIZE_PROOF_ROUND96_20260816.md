# THE PRIZE — ROUND 96: Dvornicich–Zannier read; the gap is structural, doubly forced by the prize's own hypotheses, and now quantified
**2026-08-16.** The user supplied the paper. It is the right reference and it does **not** apply —
for two independent reasons, both of which the prize's own statement forces. Reading the proof then
gives one proved corollary and an exact measure of how far we are from their rigidity.

> **THE THEOREM (Dvornicich–Zannier 2002, Arch. Math. 79:104–108).** Call
> `Σ_{i=0}^{k−1} a_i ζ_i ≡ 0 (mod ℓ)` (`a_i ∈ ℤ`, interpreted in the ring of algebraic integers)
> **normalized** if `ζ_0 = 1` and no proper subsum is `≡ 0 (mod ℓ)`. Then the least common order `Q`
> of the `ζ_i` is **squarefree** and
>
> > **`Σ_{p | Q} (p − 2) ≤ k − 2`.**
>
> **REASON 1 IT IS VACUOUS FOR US: `n` is a power of two.** `Q ∣ 2^a` and squarefree forces
> `Q ∈ {1,2}`, whence `Σ_{p|Q}(p−2) = 0` and the inequality reads `k ≥ 2`. **The Conway–Jones/DZ
> inequality carries no information for 2-power orders** — its strength is proportional to the
> *large* prime factors of the order, and the smooth domain has none.
>
> **REASON 2 IT DOES NOT APPLY AT ALL: our congruence is modulo a *split* prime.** DZ work modulo
> the rational prime `ℓ`, i.e. in `ℤ[ζ]/(ℓ) ≅ 𝔽_ℓ[X]/(Φ_Q(X))`, of dimension `φ(Q)`. We work
> modulo a degree-one prime `𝔭` above `p`, i.e. in `𝔽_p`, of dimension **1** — and
> `μ_n ⊆ 𝔽_p^×` **forces `n ∣ p−1`, i.e. total splitting.** Both of their tools die:
>
> | DZ tool | why it dies for split `p` |
> |---|---|
> | **Lemma 1** (mult-by-`ξ` has minimal polynomial `Φ_Q`, degree `φ(Q)`) | `Φ_n` splits into `φ(n)` linear factors mod `p`; the minimal polynomial has degree **1** and every dimension bound is trivial |
> | **the trace argument** (`Tr(ζ^m) = 0` unless `p ∣ m`) | `Tr(x) = x + σ(x) ∈ 𝔭` needs `σ(𝔭) = 𝔭`; for split `p` the Galois group **moves** `𝔭` |
>
> **THE DATA CONFIRMS IT IS NOT PEDANTRY.** At `(n,p) = (32, 41281)` there are **1,152** nonzero
> ternary relations mod `𝔭` — every one of which DZ forbids modulo the rational prime.
>
> **THE ONE COROLLARY WE DO GET (proved, and verified 0 / 1,232 across eight cells):**
>
> > **No nonzero ternary vector is Galois-stable.** `β_d ∈ pO` ⟺ `Σ d_i α^{ci} = 0` for **all**
> > `c ∈ (ℤ/n)^×`; DZ then forces `Q ∈ {1,2}`, i.e. antipodal pairs — unavailable among indices
> > `i < n/2`. Hence `d = 0`.
>
> **AND THE EXACT QUANTITATIVE GAP.** The band conditions `p_r(S) = λ_r`, `r = 1..q`, have odd part
> `Σ_i d_i α^{ri} = 0` for odd `r ≤ q` — and `σ_r(β) ≡ 0 (mod 𝔭)` ⟺ `β ≡ 0 (mod σ_r^{-1}𝔭)`. So
>
> > **width `q` places `β` in `⌈q/2⌉` of the `φ(n)` primes above `p`; DZ's rigidity begins only when
> > it lies in all `φ(n)`.** At the prize's `q = 1` rung: **1 prime out of 128.**

---

## 1. A mis-transfer I nearly made

DZ's squarefree proof takes the trace from `ℚ(ζ)` to `ℚ(ζ^p)` and divides by `p`, extracting a
proper subsum and contradicting normalization. Specialised to `Q = 2^a` that trace is
`Tr(ζ^m) = 2ζ^m` for `m` even, `0` for `m` odd — **which is exactly R80's E10/E11 parity split, and
R85's ternary reduction.** The programme independently rediscovered their main technical device.

So I tried to run it: `β = A(ζ²) + ζB(ζ²)` with `A,B` ternary of length `n/4`; `Tr(β) = 2A(ζ²)`;
if `Tr(𝔭) ⊆ 𝔭'` then `A` and then `B` are ternary relations one level down, and recursing to the
bottom forces `d = 0` — **a proof that `L_p` has no ternary vector at all.**

**It is false, and the measurements say so** (1,152 relations at `(32,41281)`). The error:
`Tr(x) = x + σ(x)` lies in `𝔭` only if `σ(𝔭) = 𝔭`. For `p` split, `σ` moves `𝔭`. Recorded because
the argument is seductive and its conclusion would have been spectacular.

> **Both DZ tools fail for the same reason — the Galois group moves `𝔭` — and total splitting is
> not an accident of our setting: `μ_n ⊆ 𝔽_p^×` requires `n ∣ p−1`.** The literature gap is
> structural, and the prize's own domain hypothesis creates it.

## 2. The corollary, proved and verified

`β_d ∈ pO` ⟺ `β_d ∈ σ(𝔭)` for every `σ`, ⟺ `Σ_i d_i α^{ci} = 0` in `𝔽_p` for every
`c ∈ (ℤ/n)^×`. If so, `β_d ≡ 0 (mod ℓ)` for `ℓ = p`, and DZ applies: `Q` squarefree, `Q ∣ 2^a`, so
`Q ∈ {1,2}` and each indecomposable subsum is either `p·1 ≡ 0` (impossible, `k ≤ n/2 < p`) or an
antipodal pair `ζ + (−ζ)`. Antipodal pairs require exponents differing by `n/2`, which distinct
indices `i,j < n/2` cannot supply. Hence `d = 0`. ∎

| `(n,p)` | ternary `d` with `Σd_iα^i = 0` | **…at all `φ(n)` conjugates** |
|---|---|---|
| (16, 193) | 32 | **0** |
| (16, 353) | 32 | **0** |
| (16, 577) | 16 | **0** |
| (32, 41281) | **1,152** | **0** |
| (16, 257), (16, 65537), (8, 17), (8, 41) | 0 | 0 |

> **This is the arithmetic explanation of a measurement the programme already had.** R81/R84 found
> every solution with **trivial point group** and `τ = 0`. A nontrivial point group is exactly a
> symmetry of the configuration, and the Galois-stability statement is its arithmetic shadow:
> **bad ternary vectors cannot be symmetric.**

## 3. What their technique says to do

Their rigidity lives in the **dimension** of the working ring — `φ(Q)` for `𝔽_ℓ[X]/(Φ_Q)`, and they
even *enlarge* it to `𝔽_ℓ(t)` (their relation type (7)) to keep dimensions available for the
induction. Ours is `𝔽_p`, dimension 1. **To import anything, dimension must be restored**, and there
is exactly one natural way: **use more conjugates.**

That is not a metaphor — it is the band width. The odd band conditions *are* Galois conjugates:

> `p_r(S) = 0` for odd `r` ⟺ `σ_r(β_d) ≡ 0 (mod 𝔭)` ⟺ `β_d ∈ σ_r^{-1}(𝔭)`.

So a width-`q` band problem places `β_d` in `⌈q/2⌉` of the `φ(n)` primes above `p`, and DZ's
theorem bites only at `⌈q/2⌉ = φ(n)`, i.e. **`q ≥ n−1`.**

**And that is exactly R87's trade-off, seen arithmetically:**

| `q` | conjugates of the `φ(n)` | crystal `C(n/d₀, s/d₀)` |
|---|---|---|
| 1 | 1 | `C(n/2, s/2)` — **the largest family** |
| 3 | 2 | `C(n/4, s/4)` |
| `n−1` | **all `φ(n)` — DZ applies, `d = 0` forced** | one coset — **the family is trivial** |

> **Galois rigidity and family size are in exact opposition, and R87's ladder is the trade curve.**
> The attack lives at `q = 0,1` because that is where the family is large; the literature's rigidity
> lives at `q ≥ n−1` because that is where all conjugates are present. **The prize sits at the far
> end of the ladder from every rigidity theorem that exists.**

## 4. Verdict on the literature gap

It is real, it is structural, and it is created by two hypotheses the prize states itself:

1. **the domain is smooth** — `n = 2^a`, so Conway–Jones/DZ's inequality `Σ_{p|Q}(p−2) ≤ k−2` has
   left-hand side `0` and says nothing;
2. **the domain sits in `𝔽_p^×`** — so `n ∣ p−1`, `p` splits completely, and the Galois-theoretic
   machinery of the whole "vanishing sums of roots of unity" literature has no traction.

**Nobody has studied our question because in every classical setting the object does not exist.**

## 5. Fences

The theorem in the banner is quoted from the paper. §1's mis-transfer is recorded as an error I
made and caught, and its refutation is the measurement, not a proof that no trace-type argument
works — a cleverer Galois average (over the decomposition group, or a norm rather than a trace) is
not excluded and I have not tried one. §2's corollary is proved and verified on eight cells with
`n ≤ 32`; the verification is exhaustive over `{−1,0,1}^{n/2}`, so it is a genuine check, but `n ≤ 32`
is small. §3's identification of odd band conditions with Galois conjugates is exact; the
"trade curve" reading of R87's ladder is an interpretation, and the `q ≥ n−1` endpoint is where
DZ *starts* to apply, not a claim that nothing weaker suffices. **No bound proved. The prize is not
proved.**
