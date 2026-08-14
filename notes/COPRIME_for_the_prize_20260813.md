# COPRIME ORBIT AS A PROOF INGREDIENT
**2026-08-13.** Charge: leverage the coprime / odd / negacyclic factor `Φ_n = x^{n/2}+1`
for S-B″. Not Kyber. The same ring as Theorem B, now as an identity on the unpaired
cell of the elementary chain, then two theorems and an honest remainder.

The prize is **not proved**. One new emptiness (folded one-coset), one reduction
of mixed to a signing of an even-gap support, Theorem B unchanged on the strip.

---

## 0. The coprime object, in the chain’s language

For `n=2^b`, `gcd(k,n)=1` iff `k` is odd. Those characters are the embeddings of
the negacyclic ring `ℤ[x]/(x^{n/2}+1) = ℤ[ζ_n]` on the power basis of length
`n/2`. Theorem B already multiplies the odd primes `𝔭_{(i)}`, `i` odd `≤ h`,
and Parseval on primitive roots:

```text
    Σ_{u odd} |F(ζ^u)|²  =  (n/2) · ‖ε‖₂².
```

What follows does not improve that AM–GM. It uses that, on the **unpaired** cell
(`gcd(P,P(−x))=1`), `ε` is a signing of a set `T ⊂ μ_{n/2}` that itself carries
the even half of the gap (Proposition G). Even and odd stop being one mixed
norm and become two problems.

---

## 1. Proposition C — coprime split of an unpaired gap  **[ELEM]**

Let `A ⊂ μ_n`, `A ∩ (−A) = ∅`, `s = |A|`. Index `β = 0,…,n/2−1` and set

```text
    ε_β  =  1_A(ζ^β) − 1_A(ζ^{β+n/2})  ∈  {−1, 0, 1},
    σ_β  =  1_A(ζ^β) + 1_A(ζ^{β+n/2})  ∈  {0, 1}.
```

Unpaired ⇒ `σ_β ≠ 2`, and `σ_β = |ε_β|`. Weight `‖ε‖₀ = ‖ε‖₂² = s`. Write

```text
    E(X)  =  Σ_β ε_β X^β   ∈  ℤ[X],     deg E < n/2,     height 1,
    T     =  { ω^β : σ_β = 1 }  ⊂  μ_{n/2},     ω = ζ².
```

Squaring `A → T` is injective (Proposition G). Then, in any field containing `μ_n`,

```text
    p_k(A)  =  E(ζ^k)                 if k is odd,
    p_k(A)  =  p_{k/2}(T)             if k is even.
```

*Proof.* `(ζ^{β+n/2})^k = (−1)^k (ζ^β)^k`. Odd `k` picks out `ε`; even `k` picks
out `σ`, and `(ζ^β)^{2ℓ} = (ω^β)^ℓ`. □

Hence a gap `p_1=⋯=p_h=0` on unpaired `A` is exactly the pair

| half | equations | lives on |
|---|---|---|
| **even** | `p_1(T)=⋯=p_{⌊h/2⌋}(T)=0` | the **subgroup** `μ_{n/2}` (Proposition G) |
| **odd** | `E(ζ)=E(ζ³)=⋯=E(ζ^{2m−1})=0`, `m=⌈h/2⌉` | the **coprime coset** `ζ·μ_{n/2}` |

The even half is a group and folds. The odd half is not a group: it is evaluation
of a height-1 negacyclic polynomial on a geometric progression of length `m`
inside the Kyber / `Φ_n` orbit.

---

## 2. Geometric divisor  **[ELEM]**

`{ζ, ζ³, …, ζ^{2m−1}} = ζ · {1, ω, …, ω^{m−1}}`. So in `𝔽_p[x]`,

```text
    Π_{k=0}^{m−1} (x − ζ ω^k)    divides    E.
```

Equivalently `E(x) = ζ^m P_m(x/ζ) · Q(x)` with `P_m(Y) = Π_{k=0}^{m−1}(Y−ω^k)`
and `deg Q < n/2 − m`. The factor `P_m` is a truncated geometric polynomial, not
`Y^m−1` (that would need `m = n/2`, i.e. all odd modes, which is the freezing
theorem: then `Φ_n | E` and `deg E < deg Φ_n` ⇒ `E=0` ⇒ paired). On the strip
`m ≈ h/2 ≪ n/2`, this is a proper divisor of degree `m`.

Coefficients of `P_m` are Gaussian binomials in `ω`. In characteristic 0 a
height-1 multiple is rare; in `𝔽_p` they wrap. Lifting the divisibility to a
norm lower bound `p^m | N(E(ζ))` **is** Theorem B (the odd primes only). No new
range.

---

## 3. Theorem (one folded coset is D1-illegal)  **[ELEM]**

Suppose the even half `T` is a **single** Theorem-A coset in `μ_{n/2}`: a coset
of the subgroup of order

```text
    M  =  2^{⌈ log₂(⌊h/2⌋ + 1) ⌉}.
```

Unpaired squaring is bijective, so `s = |A| = |T| = M`. D1 requires `s ≥ h+1`.

> **Claim.** `M ≤ h` for every `h ≥ 1`. Hence `M < h+1`, contradiction. **No
> unpaired gap-`h` configuration has even half a single crystal coset.**

*Proof.* Let `x = ⌊h/2⌋+1`. Then `M = 2^{⌈log₂ x⌉}`. For integer `x ≥ 1`,
`2^{⌈log₂ x⌉} ≤ 2x−2` if `x ≥ 2`, with equality when `x = 2^k+1`. Thus
`M ≤ 2⌊h/2⌋ ≤ h`. (Checked: `max_h (M−(h+1)) = −1`, attained at `h=2^k`,
where `M=h`.) □

At `r_E`: `h=4112`, `⌊h/2⌋=2056`, `M=4096 < 4113`. Short by 17, not by a log.

This does **not** kill `r ≥ 2` folded cosets (`s = rM ≥ 2M ≥ h+2`, D1 survives;
excess `2M−h` is `Θ(h)`, D3 does not).

---

## 4. Signings of a *fixed* even-gap support

Once `T` is given, the odd half is a map

```text
    {±1}^T  →  𝔽_p^m,     v  ↦  ( Σ_{t∈T} v_t √t_prin^{2k+1} )_{k=0}^{m−1}.
```

`2^{|T|}` inputs, `p^m` outputs, `m=⌈h/2⌉`. This is not a proof that `0` is missed;
it is the right count for a random-map heuristic.

**Prize scaling.** The chain’s line `n/h < 256` at `p<2^{256}`, `δ≈1/2`, is
`n ≈ h log₂ p` (since `H₂(1/2)=1`). Then

```text
    log₂ ( p^{⌈h/2⌉} )  ≈  (n/2),     log₂ ( 2^{n/2} )  =  n/2.
```

Knife edge: signings of a **full** support `|T|=n/2` are expected `Θ(1)`, not
empty. For a proper residual

```text
    2^{|T|} / p^{⌈h/2⌉}  ≈  2^{|T| − n/2},
```

which is `2^{-Θ(n)}` as soon as `|T| ≤ n/2 − ω(1)`. Census at `n=16` had median
`s/n ≈ 1/4`; that regime is empty *per support*. The cost is then the number of
even-gap supports `T`.

**Folded crystals, `r ≥ 2`.** `|T|=rM`, `M≈h`, `r ≤ n/(2M) = 128` at `r_E`.
Already `r=2` gives `2^{8192} / 2^{Θ(n/2)}` empty by `~2^{500000}` at the
`p=2^{256}` corner. Every folded-crystal signing except the full torus is
heuristic-empty. The full torus is not a gap-`⌊h/2⌋` crystal on the strip
(`h'>0`). Combined with §3: **if the even half is crystal, the unpaired cell
is empty at prize scale, one-coset by D1 and `r≥2` by the signing count.**

That last sentence is **not a theorem** for `r≥2` (the map is not a random
function; crystal columns make Gauss-sum spikes). It *is* the correct
heuristic, and the spikes are the Theorem A configurations, which are even,
not unpaired.

---

## 5. What this does to the last line

The unpaired cell was one polynomial `P`. It is now a pair `(T,ε)`:

```text
    T | y^{n/2}−1,   gap ⌊h/2⌋,          [even, group, Prop G]
    ε ∈ {±1}^T,      E(ζ^{odd ≤ h})=0,   [odd, coprime, Φ_n]
    gcd(P,P(−x))=1.
```

U′ on `T`:

| even branch of `T` | odd half | status |
|---|---|---|
| (U) unpaired down the tower | — | already empty on the strip (`PROOFCHAIN` §7) |
| (E) crystal, `r=1` coset | any signing | **empty, Theorem §3** |
| (E) crystal, `r≥2` | ±1 kernel of odd Vandermonde | GH-empty at prize; not proved (Gauss spikes) |
| (M) mixed `T` | signing of a mixed leftover | **the last line, now on `Φ_n`** |

Theorem B is the odd half without using that `T` has an even gap: AM–GM over
all `n/2` embeddings, range `h log₂ p > (n/2) log₂ s`, which at `s=Θ(n)` is
the same missed strip as before. The split *saves* the binomial `C(n/2,s)`
only when `T` is already known (crystal). Mixed `T` still pays for choosing
the leftover.

Stepanov on `E = P_m Q` with `height(E)=1` is the attempt on that last row:
one variable, divisor degree `m=⌈h/2⌉`, quotient degree `< n/2−m`, coefficients
of `E` in `{−1,0,1}`. That is the same Stepanov already named for `P_C = Q_d+f`,
now on the coprime ring rather than on a one-chord Padé. It does not become
easier by changing rings; the degree of `Q` is still `Θ(n)`.

---

## 6. What not to claim

- That the Kyber lattice proves emptiness. Same ring, different lattice
  (`KYBER_lattice_vs_ours`).
- That odd-only BCH (`wt(ε) ≥ m+1 ≈ h/2`) beats D1 (`s ≥ h+1`). It is weaker;
  we threw away the even syndromes.
- That `2^{n/2} < p^{h/2}` is a proof. It is a knife-edge at the prize scaling
  `n = h log₂ p`, and it is a heuristic on a structured Vandermonde.
- That Theorem B’s range moved. It did not.

---

## 7. The chain, with the coprime split inserted

```text
unpaired P
  ──C──►   (T, ε) on μ_{n/2} × {±1}^T
  ──G──►   T has gap ⌊h/2⌋
  ──U′(T)──► (U) empty on strip
             (E) r=1 coset: empty by D1 + M≤h          [NEW]
             (E) r≥2: signing of a folded crystal         [GH-empty, OPEN]
             (M) mixed T + signing on Φ_n                 [OPEN = last line]
  ──odd──►  P_m | E in 𝔽_p[x], height(E)=1               [ELEM, = Thm B if lifted]
```

The new theorem is the `r=1` line. The new organisation is that mixed is a
signing problem on the coprime orbit over an even-gap support, not a convolution
fog. The prize remains the mixed row.
