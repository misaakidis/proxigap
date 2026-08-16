# THE PRIZE — ROUND 107: the band is "low-degree Boolean", and why exact computation reaches the attack side but not the safety side
**2026-08-16.** Turning the session's working method — exact enumeration at small `n`, extract the
identity, verify, extrapolate — onto the **safety** side, which is where the prize actually is. The
computation delivers two exact facts and one methodological verdict I did not expect. And the hint
*"sums of polynomials are polynomials of degree +1"* cashes out into a clean reformulation, verified.

> **A. THE HINT, CASHED OUT (verified exactly).** `p_r(S) = 0` for `r = 1..w` says `1_S ⊥ {x^r}_{r≤w}`,
> and R89 fixed the dual of `RS[μ_n,k]` as **degrees `1..n−k`**. Therefore
>
> > **`S` is band-vanishing of width `w` ⟺ `1_S ∈ RS[μ_n, n−w]` ⟺ `1_S` is a `{0,1}`-valued
> > polynomial of degree `< n−w` on `μ_n`.**
>
> **Verified at `(p,n) = (17,16), (97,16), (41,8)` for `w = 1,2,3`: every band-vanishing `S` has
> `deg(1_S) < n−w`, with the maximum attained at exactly `n−w−1`.**
>
> **So the band problem *is* the study of low-degree Boolean functions on `μ_n`** — and the crystal
> is the case `1_S = P(x^{d₀})`, i.e. Fourier support confined to multiples of `d₀`.
>
> **B. THE PENCIL BOUND IS EXACTLY TIGHT INSIDE UNIQUE DECODING.** Exhaustive over **all** lines in
> syndrome space (the configuration space, R86 §5): at `(p,n,k,t) = (13,6,3,1)`, inside unique
> decoding (`2t+1 = 3 ≤ m = 3`), **`max #bad γ = 2 = t+1` exactly.** R95's pencil bound is attained,
> confirming [BCIKS20] Remark 1.1's sharpness from the configuration side.
>
> **C. AND IT SATURATES IMMEDIATELY OUTSIDE — independently of `p`.** At `(13,4,2,1)` and
> `(17,4,2,1)`, both just outside (`2t+1 = 3 > m = 2`): **`max #bad γ = 4` in both**, which is
> `C(4,1)` — *every* nonempty support contributes its own bad `γ`. **Same value at two different
> primes.**
>
> **D. THE METHODOLOGICAL VERDICT.** At parameters small enough to enumerate, the safety side
> **saturates one step past unique decoding**. So the method that produced R81–R106 — exact
> computation at small `n`, then a verified extrapolation — **cannot reach the safety side's
> regime.** The attack side's objects (crystals, ternary vectors, norms, Gauss periods) are
> combinatorial and scale-free; the safety side's are not.

---

## 1. The reformulation, and why "degree +1" is the right instinct

Orthogonality to `{x^r}_{r=1..w}` is orthogonality to a *degree window*, and R89's dual computation
(`𝒞^⊥ =` degrees `1..n−k`, **not** `RS[μ_n,n−k]`) makes the translation exact rather than
off-by-one. The result:

| object | statement |
|---|---|
| band-vanishing, width `w` | `deg(1_S) < n − w` |
| crystal (`μ_d`-coset union) | `1_S = P(x^d)` — Fourier support in `d·ℤ` |
| the rounding gap (`d₀ ∤ s`) | no low-degree Boolean function of that weight is `d₀`-periodic |

**Measured degrees** (max over all band-vanishing `S`): `n−w−1` in every cell — the bound is
attained, so the characterisation is tight, not merely necessary.

> **This makes R99's proof-complexity thread literal.** Bonacina–Galesi–Lauria pass through
> `bool-SRU` — a *Boolean encoding* of a roots-of-unity constraint — and note that *"picking the
> right encoding is essential"*. Our band condition **is** such an encoding: a Boolean function on
> `μ_n` with a degree bound. That is the same object, and it is why their hardness results are the
> right neighbourhood to be looking in.

## 2. The exact safety-side numbers

Configurations reduce to a **line in syndrome space** (`f_i` matter only mod `𝒞`), and
`γ` is bad via support `E` iff `σ₁+γσ₂ ∈ W_E` and **not** both `σ_i ∈ W_E` — R83's Lemma 83.1 in
syndrome coordinates. Exhaustive over all lines:

| `p` | `n` | `k` | `t` | `m` | `#supports` | unique decoding? | **max `#bad γ`** | pencil `t+1` | trivial |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 6 | 3 | 1 | 3 | 7 | **yes** | **2** | **2** ✓ | 7 |
| 13 | 4 | 2 | 1 | 2 | 5 | no | **4** | — | 4 |
| 17 | 4 | 2 | 1 | 2 | 5 | no | **4** | — | 4 |

**A first-pass error, recorded**: I initially computed `#close γ` and got `p` every time — because
the line through a weight-1 syndrome direction lies *entirely* in the shallow set. But there
`(f₁,f₂)` is **jointly** agreed, so **no** `γ` is bad. The MCA joint-exclusion is not a technicality;
it is the whole difference between `p` and the numbers above.

## 3. Why the method stops here

The prize's regime has `n = 2^{20}` and a trivial support count of `2^{H₂(δ)n} ≈ 2^{10^6}`, while
the truth is `≥ 2^{235}` — the answer sits `10^6` bits *below* trivial. At `n = 4, 6` the truth sits
*at* trivial. **There is no window at enumerable `n` in which the safety side is non-saturated**,
so no law can be read off and extrapolated.

> **That is the structural reason this session's method produced five theorems on the attack side
> and none on the safety side** — and it is a sharper answer than the "patterns" note gave. The
> attack side is a question about *configurations that exist* (crystals, ternary vectors), which are
> scale-free and enumerable in miniature. The safety side is a question about *configurations that
> do not exist*, and non-existence has no small-`n` shadow when small `n` saturates.

**What would break the impasse** is a parameter family where the safety side is non-saturated and
enumerable — i.e. `t` beyond unique decoding with `Syn_t` still a proper subset, which needs
`Σ_{w≤t}C(n,w)(p−1)^w ≪ p^{n−k}` with `2t+1 > n−k`. Those two pull in opposite directions; whether
any enumerable cell satisfies both is a finite question I have **not** settled, and it is the one
concrete way to continue this line.

## 4. Fences

§A is proved (orthogonality plus R89's dual) and verified exhaustively at three cells for
`w ≤ 3`; the degree bound is attained, so the characterisation is exact. §B's tightness is at **one**
cell inside unique decoding — it confirms a known sharpness rather than establishing a new one. §C's
`p`-independence is two primes at one shape, not a theorem. §D is a **judgement about method**,
supported by the saturation observed at `n = 4, 6` and the `10^6`-bit gap at prize scale, not a proof
that no small-`n` computation can help — §3's last paragraph names the finite question that would
decide it. **No bound on `ε_mca` past Johnson is established here, and the prize is not proved.**
