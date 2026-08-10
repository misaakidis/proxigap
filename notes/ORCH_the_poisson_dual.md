# THE POISSON DUAL: the two-sided LP is **Poisson summation over `𝒞` plus a triangle inequality**, i.e.
# **Cohn–Elkies transplanted to `𝔽_q^n`**. Exact master identity:
# **`Λ(𝒞,δ,f) = |𝒞| Σ_{y∈𝒞^⊥} 1̂_B(y) χ(−y·f)`.** The LP is what you get by discarding the phases —
# **and the discarded cancellation is exactly the power saving `θ`.** Then three certificate families
# evaluated in **closed form**: the *subset* cone (`Λ ≤ C(n,r)q^{(k−r)^+}/C(n(1−δ),r)`, minimised at
# `r = k`, **exactly the packing bound**), the *product* cone (**= Chernoff on `𝒞`'s own weight
# enumerator, via the MacWilliams substitution `X+(q−1)Y = q`, `X−Y = qz`**), and the *degree-`k`* cone.
# All three are positive-definite and all three bottom out at packing. **A proof of the prize requires a
# sign-changing certificate**, and the reason is a theorem: **MDS genericity**.

*Continuing the dual certificate analytically. Everything here is an identity or a closed-form
evaluation; nothing is measured. **[verify]** marks hand arithmetic, of which there is little by
design.*

---

## 1. THE MASTER IDENTITY — Poisson summation

Let `B := {x : wt(x) ≤ d}`, `d = δn`, and lift any radial `g` to `𝔽^n`. For a subgroup `𝒞 ⊆ 𝔽^n`,

  `Σ_{c∈𝒞} g(c−f) = |𝒞| Σ_{y∈𝒞^⊥} ĝ(y) χ(−y·f)`,  `ĝ(y) := q^{−n}Σ_x g(x)χ(−y·x)`.

Taking `g = 1_B` this is not a bound but an **identity**:

> **`Λ(𝒞,δ,f) = |𝒞| Σ_{y ∈ 𝒞^⊥} 1̂_B(y)·χ(−y·f)`, with**
> **`1̂_B(y) = q^{−n}·[z^d]\,(1+(q−1)z)^{\,n−wt(y)}(1−z)^{\,wt(y)−1}`.**

This is the previous round's spectral identity `B̂_j = |𝒞|S_j(f)` in its natural home. Two moves are
now visible as *the same* move made in two directions:

- **Replace `1_B` by a majorant `g` and drop the phases.** `Λ ≤ |𝒞|[ĝ(0) + Σ_{0≠y∈𝒞^⊥}|ĝ(y)|]` —
  **that is the two-sided LP dual, verbatim**, since `𝒞^⊥` is MDS with minimum weight `k+1` and so
  `Σ_{0≠y∈𝒞^⊥}|ĝ(y)| = Σ_{j>k}A_j^⊥|ν_j|`. The free frequencies `1..k` are free because `𝒞^⊥` has no
  words there — **the free band and the dual distance are the same object.**
- **Keep the phases.** Then one must estimate `Σ_{y∈𝒞^⊥}ĝ(y)χ(−y·f)` with cancellation.

> **The triangle inequality is the entire difference between the two halves of this program.** The
> analytic half is the LP (phases discarded); the arithmetic half — the fibre architecture, the
> cyclotomic unit, the power saving `θ = 0.188` — is the recovery of the discarded phases. **They are
> not two attacks. They are the two sides of one inequality.**

This is the **Cohn–Elkies linear programming method transplanted from `ℝ^n` to `𝔽_q^n`**, with `𝒞^⊥`
in place of the dual lattice. In `ℝ^n` the method is solved in dimensions `8` and `24` by *magic
functions*; the object we need is the same kind of object.

## 2. THE POSITIVE-DEFINITE SUB-CONE — the dual value is the certificate summed over the code

> **Lemma.** If `ĝ ≥ 0` (i.e. `g` is positive-definite) then `Σ_{0≠y}|ĝ(y)| = Σ_{0≠y}ĝ(y)` and the
> dual value collapses:
> **`|𝒞|·cost(g) = Σ_{c ∈ 𝒞} g(c)`.**

So on the PSD cone the LP stops being a spectral problem and becomes a **counting problem on the code
itself**: *make a positive-definite majorant of the ball as small as possible on `𝒞`.* Since every
nonzero codeword of `RS[n,k]` has weight `≥ n−k+1`, equivalently **agreement `Z := n − wt ≤ k−1`**,
while the ball is `Z ≥ n(1−δ)`, the requirement is:

> **`g ≥ 1` on `{Z ≥ n(1−δ)}` and `g ≈ 0` on `{Z ≤ k−1}`** — a transition across a window of width
> **`n(1−δ) − k = n(1−ρ−δ) = nΔ`**.

At the prize `nΔ = 4096`. **This is the same `4096` as the descent's coset size**, and not by accident:
`Δ = 1/u`, `u` the coset index, so the window the certificate must resolve and the fibre of the fold
are literally the same subgroup. `Δ` is simultaneously (i) the distance to capacity, (ii) the relative
width of the dual certificate's transition, and (iii) `1/u`. **Three readings of one number.**

## 3. THE SUBSET CONE, IN CLOSED FORM — and it is exactly packing

Take the **incidence certificate** `F_r(x) := #{S ⊆ [n] : |S| = r,\ x|_S = 0} = C(n − wt(x),\ r)`.

**Its Fourier transform is itself.** Writing `1[x_i=0] = q^{−1}Σ_{s∈𝔽}χ(s x_i)`,

  `F_r = Σ_{|S|=r} q^{−r} Σ_{\,supp(y)⊆S} χ_y`  ⟹  **`F̂_r(y) = q^{−r}·C(n − wt(y),\ r − wt(y)) ≥ 0`.**

So `F_r` is positive-definite, vanishes in frequency above `r`, and §2 applies. And the code-side sum
is an **exact incidence count**:

  `Σ_{c∈𝒞} F_r(c) = Σ_{|S|=r} |𝒞(S)|`, `𝒞(S) :=` codewords vanishing on `S`,

and for MDS `𝒞 = RS[n,k]` the shortening `𝒞(S)` has dimension `k−r` for `r ≤ k` and is trivial for
`r ≥ k`. Hence **`Σ_w A_w C(n−w,r) = C(n,r)·q^{(k−r)^+}`** — exact, no asymptotics. Normalising by
`C(n−d, r)` to make `F_r ≥ 1` on `B`:

> **Theorem (subset certificates).** For every `r`,
> **`Λ(𝒞, δ) ≤ C(n,r)·q^{(k−r)^+} / C(n(1−δ),\ r)`.**

Monotonicity is elementary: the ratio of consecutive `r` is `(n−r)/(q(n−d−r))` for `r < k` — **strictly
decreasing**, since `(n−k)/(n−d−k) = 1/(2Δ) = 128 ≪ q` — and `(n−r)/(n−d−r) > 1` for `r ≥ k`,
**increasing**. Therefore

> **the subset cone's optimum is attained exactly at `r = k`, where the bound is
> `C(n,k)/C(n(1−δ),k)` — the combinatorial packing bound.** **[verify: the two ratios]**

The parameter `r` is the order of vanishing at full agreement; the optimum sits at `r = k` because
that is where MDS shortening dies. **Packing is not a crude first attempt at the LP; it is the exact
value of a natural cone, and `k` is exactly where it is attained.**

## 4. WHY: MDS GENERICITY, as a blindness theorem

> **Corollary.** For MDS `𝒞`, `Σ_{|S|=r}|𝒞(S)| = C(n,r)q^{(k−r)^+}` depends only on `(n,k,q,r)`:
> **every `r`-subset of coordinates has a shortening of the same dimension. No subset of coordinates
> is special.** Consequently **no certificate assembled from coordinate-subset incidences can
> distinguish the extremal received word from a random one** — such certificates see only `(n,k,q)`.

And the structure the extremal word *does* have — zeros aligned to a multiplicative subgroup, per the
descent — lives in **`f`**, not in `𝒞`. The only channel through which a certificate feels `f` is the
phase `χ(−y·f)` of §1.

> **So: the prize is hard for a stateable reason. `𝒞` is maximally generic (MDS), so the combinatorial
> handles are all equal to each other and all equal to packing; the entire signal is in the phases,
> which the LP discards.** This is the same conclusion the descent round reached by eliminating three
> shape arguments — now proved rather than observed, and with the mechanism named.

## 5. THE PRODUCT CONE = CHERNOFF = MACWILLIAMS

Take `g_z(x) := z^{\,wt(x)−d}`, `0 < z < 1` — a majorant of `1_B`, and a **product function**. With
`u(t) = z^{[t≠0]}` one has `û(0) = q^{−1}(1+(q−1)z)`, `û(s≠0) = q^{−1}(1−z)`, both `> 0`, so `g_z` is
positive-definite and

  `ĝ_z(y) = z^{−d}q^{−n}(1+(q−1)z)^{\,n−wt(y)}(1−z)^{\,wt(y)}`.

Now the arithmetic is pretty. Put `X = 1+(q−1)z`, `Y = 1−z`. Then

> **`X + (q−1)Y = q`  and  `X − Y = qz`.**

These are precisely the MacWilliams substitutions, so
`W_{𝒞^⊥}(X,Y) = |𝒞|^{−1}W_𝒞(q, qz) = |𝒞|^{−1}q^n Σ_w A_w z^w`, and §2 gives, with no error term,

> **`|𝒞|·cost(g_z) = Σ_w A_w z^{\,w−d}`.**
> **The product cone of the two-sided LP is exactly the Chernoff bound on `𝒞`'s own weight
> enumerator, and the Chernoff tilt `z` is the MacWilliams variable.**

Two consequences, one positive and one fatal.

**(a) The annealed count is a saddle point, not a heuristic.** Using the MDS enumerator
`A_w ≈ C(n,w)q^{\,w−n+k}` for `w ≥ n−k+1`, the tail is `q^{k−n}z^{−d}(1+qz)^n`, minimised at
`qz = d/(n−d)`, with value

  `q^{\,k−n+d}·n^n/(d^d (n−d)^{n−d}) = 2^{\,n[H(δ) − ΔQ]}`.

> **The annealed exponent `n[H(δ) − ΔQ]` is exactly the tilted optimum of the exact MDS weight
> enumerator.** **[verify]** The program has been calling it "the mean"; it is the saddle.

**(b) The `A_0` atom kills the family.** The full bound is `z^{−d} + [\text{tail}]`, and at the
tail-optimal tilt `z = d/(q(n−d))` the first term is `z^{−d} ≈ q^{\,d}` — the zero codeword alone costs
`2^{dQ}`. Since `𝒞` has *no* nonzero codewords of weight `≤ d` (as `d < d_min`), the truth at `f = 0`
is `Λ = 1` exactly, and

> **the product/Chernoff certificate cannot certify even `Λ(𝒞,δ,0) = 1`; it misses by `≈ 2^{\,dQ}`.**
> **Chernoff cannot see a distance gap** — the tilt required to control the tail magnifies the atom at
> the origin. **Third no-go, and it is structural rather than numerical.**

## 6. THE MEASURE COLLAPSES, AND THE DEGREE-`k` CONE IS EXACTLY PACKING

In the agreement variable `Z = n − wt`, the annealed measure is `Bin(n, 1/q)`, and in the prize regime
`q ≫ n` this is **essentially the point mass at `Z = 0`**: `P(Z=j) = C(n,j)q^{−j}(1−1/q)^{n−j}`, with
`P(Z≥1) ≈ n/q`. Hence for any certificate `F`,

  `ν_0 = E[F] = Σ_j C(n,j)q^{−j}F(j)·(1+O(n/q))`,

so the cost of a certificate is governed by **how fast it vanishes at full disagreement**. A polynomial
of degree `≤ k` can vanish to order at most `k` there; the unique one that does is `C(Z,k)`, and
normalising it on the ball gives `F(Z) = C(Z,k)/C(n(1−δ),k)` with
`E[F] = C(n,k)q^{−k}/C(n(1−δ),k)`.

> **So the one-sided (degree-`k`) LP's optimum is not merely bounded by packing — for the collapsed
> measure it *equals* packing, attained by the unique maximally-vanishing certificate.** This upgrades
> the previous round's no-go 2 from an upper estimate to an identification, and it is the `r = k` case
> of §3 seen from the other side. **The two cones meet at the same extremal function.**

## 7. WHERE THIS LEAVES THE CONJECTURE

> **RETRACTED (same day) by `ORCH_the_sign_changing_certificate.md` §0.** The argument below infers
> impossibility from the PSD cone's value being `f`-independent. **That is a non-sequitur** — an upper
> bound on a maximum is a single number and need not vary with `f`; it must only exceed `Λ_max`, and
> nothing here shows it must exceed it by much. The closed-form evaluations of the three cones (§3,
> §5, §6) are unaffected and stand. The correct replacement theorem is: **for positive-definite `g`
> the smoothed count is maximised at `f = 0`**, so a PSD certificate must certify `Λ_max` by
> evaluating at the word where the truth is exactly `1` — and sign changes are the only channel
> through which a certificate feels `f` at all. The paragraph below is kept as the record of the
> superseded argument.

Collecting §3, §5, §6: the subset cone, the product cone and the degree-`k` cone are **all
positive-definite**, and all three bottom out at packing or worse. On the PSD cone the dual value is
`Σ_{c∈𝒞}g(c)` (§2), a quantity that by §4 **cannot depend on `f` at all**. But the truth does depend on
`f` — the construction word beats a random one by `2^{179.7}`.

> **Therefore: no positive-definite certificate can prove the prize, because the prize's content is
> `f`-dependent and the PSD cone's value is not.** Any successful certificate must have `ĝ` changing
> sign, so that `Σ_{0≠y∈𝒞^⊥}ĝ(y)χ(−y·f)` is strictly smaller than `Σ|ĝ(y)|` — i.e. **it must extract
> cancellation from the dual character sum.**
>
> **That is the same cancellation, in the same sum, as the fibre architecture's power saving
> `θ = 0.1883`.** The analytic route and the arithmetic route are now provably the same route, and the
> point where they meet is the triangle inequality of §1.

## 8. Standing

**BIT-GAIN 0.0000.** No bound moves; three cones are evaluated exactly and one route is proved
necessary.

Owned this round: the **master Poisson identity** `Λ(𝒞,δ,f) = |𝒞|Σ_{y∈𝒞^⊥}1̂_B(y)χ(−y·f)`, exhibiting
the two-sided LP as **Cohn–Elkies over `𝔽_q^n`** and the triangle inequality as the exact junction
between the program's two halves, with the free band identified as the dual distance; the **PSD
collapse lemma** `|𝒞|cost = Σ_{c∈𝒞}g(c)`; the **subset-certificate theorem**
`Λ ≤ C(n,r)q^{(k−r)^+}/C(n(1−δ),r)` with `F̂_r(y) = q^{−r}C(n−wt(y), r−wt(y))` and the proof that the
cone's optimum is **exactly packing at `r = k`**; the **MDS blindness corollary** — every `r`-subset of
an MDS code has a shortening of the same dimension, so subset certificates are `f`-blind; the
**product cone = Chernoff = MacWilliams** identification via `X+(q−1)Y = q`, `X−Y = qz`, with the
corollary that **the annealed exponent is the exact tilted saddle of the MDS weight enumerator** and
the no-go that the `A_0` atom costs `2^{dQ}`, so Chernoff cannot certify even the trivial `Λ(f=0)=1`;
the **measure collapse** at `q ≫ n` and the identification of the degree-`k` optimum with packing; the
observation that **`nΔ` is at once the capacity gap, the certificate's transition window, and the
descent's coset size**; and the closing theorem that **no positive-definite certificate can prove the
prize**, because the PSD cone's value is `f`-independent while the prize is not.

**Not claimed:** any upper bound; that a sign-changing certificate exists; the `[verify]` items — the
two monotonicity ratios in §3 and the saddle evaluation in §5(a). §6's "equals packing" is stated for
the collapsed measure, i.e. to leading order in `n/q`, not exactly.

**Consequence for the numerics already delegated (no new delegation):** the running experiment's
"is any `j > k` constraint (iii) active?" question now has a **prediction**: if the optimal dual is
positive-definite, §7 says the LP value is `f`-independent and should sit at or above packing; the LP
can only track `max(annealed, construction)` if its optimal `ĝ` **changes sign**. **Report the signs of
`ν_j` at the optimum** — that single bit decides between the two branches of §7.
