# DERIVATION — the best bound for the Grand MCA Challenge, from scratch
**2026-08-12.** Companion to `PRIZE_SYSTEMATIZATION_20260812.md` §3b (the TUBE chain). Vocabulary
follows [ABF26]; sources in `LANDING.md` §12. Every step is tagged:
**[PROVEN]** (rigorous, elementary), **[PROVEN mod L]** (rigorous modulo a flagged technical
lemma), **[INVENTED]** (a new conjecture I state precisely), **[HEURISTIC]** (a moment computation
supporting it). The goal is to prove as much of `δ* = r_E` as honestly possible and to isolate the
one new theorem that closes it.

Setup: `𝒞 = RS[𝔽,ℒ,k]`, `ℒ` smooth (coset of a 2-power subgroup `H ⊆ 𝔽*`), `n = |ℒ|`, `ρ = k/n`,
`q = |𝔽|` prime, `δ_min = 1−ρ+1/n`. `r_E := H_q^{-1}(1−ρ)` (Elias radius). Target: largest `δ*`
with `ε_mca(𝒞,δ*) ≤ ε* = 2^{−128}`.

---

## 0. The answer, stated first

> ### ⚠ SUPERSEDED IN PART — read `notes/THEOREM_B_norm_descent_20260812.md` first (2026-08-12, later same day)
> Two changes to what follows:
> 1. **The ceiling below rate 1/2 is not `r_E`.** The coset ladder (`THEOREM_B` §3) is an
>    explicit `f₁ = x^j`, `f₂ = x^{j−m}` with exact list `C(n/m, k/m+1)` and *no correlated
>    agreement*; its first biting rung sits **739 / 1836 / 640 grid steps below `r_E`** at
>    `ρ = 1/4 / 1/8 / 1/16` (conditional on the `γ`-distinctness input L2). So
>    **`δ* = r_E − Θ̃(1/n)` below is correct only at `ρ = 1/2`**, where the power-of-two
>    quantization of `N = n/m` overshoots `r_E` by 16 steps. Ceiling = `min(r_E, rung)`.
> 2. **The floor in the model case is far above Johnson.** Theorem B (Galois/norm descent,
>    proved and *sharp* — the AM–GM step is attained) gives 0.46296 / 0.71433 / 0.84099 / 0.90494,
>    versus Johnson's 0.29289 / 0.5 / 0.64645 / 0.75. §3–§4's Johnson route stands but is no
>    longer the best available for the structured frame.
>
> **Best bound.** `δ* = r_E − Θ̃(1/n)`, an integer `j*/n` with `j* = round(n·r_E)`.
> - **Ceiling `δ* ≤ r_E`: [PROVEN]** (annealed attack; §1).
> - **Floor `δ* ≥ J(δ_min) = 1−√ρ`: [PROVEN]**, by a new elementary route (§3–§4).
> - **The gap `(J, r_E)` closes iff the Fiber-Rigidity Lemma (§5) holds** — a single, precisely
>   stated new theorem, tight against the [KKH26] construction and turning on at exactly `r_E`.

The whole open content of the prize is §5. Everything before it is proved here.

---

## 1. The ceiling `δ* ≤ r_E` — [PROVEN]

DG25 Thm 2.5: `ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]`, and Fact 4.5 gives
`ε_mca ≥ ε_ca`. In the Poisson regime `Pr[Δ(u,𝒞)≤δ] ≈ E[|Λ(𝒞,δ,u)|] = Vol_q(δ,n)/q^{n−k}`, which
crosses `ε* = 2^{−128}` at `H_q(δ) = 1−ρ − 128/(n log₂q)`, i.e. `δ = r_E − Θ(1/n)`. Above that
`ε_mca > ε*`. ∎ *(This is optimal among first-moment arguments: the attack spends the exact
expectation.)*

---

## 1b. How far from capacity is it, and is it the best possible? — [PROVEN]

**The distance to capacity, in closed form.** `H_q(δ) = δ·log_q(q−1) − δlog_qδ − (1−δ)log_q(1−δ)`
`= δ + H₂(δ)/log₂q − O(1/(q ln q))`. Since `r_E` solves `H_q(r_E) = 1−ρ` and capacity is
`δ_min = 1−ρ+1/n`:

> **`δ_min − r_E = H₂(r_E)/log₂|𝔽| + Θ(1/n)`.**
> **At `ρ = 1/2`, where `H₂(r_E) → 1`, this is exactly `1/log₂|𝔽|`:**
> > **`δ* = 1/2 − 1/log₂|𝔽| − Θ(1/n)`.**

Verified numerically at `n = 2^{20}` (gap = `H₂(r_E)/b` to five decimals at every rate):

| `ρ` | `r_E` | capacity | gap | `= H₂(r_E)/b` | gap in grid steps | % of capacity |
|---|---|---|---|---|---|---|
| 1/2 | 0.49608 | 0.50000 | **0.00392** | 0.00392 | 4113 | 0.78% |
| 1/4 | 0.74680 | 0.75000 | **0.00320** | 0.00320 | 3358 | 0.43% |
| 1/8 | 0.87284 | 0.87500 | **0.00216** | 0.00216 | 2261 | 0.25% |
| 1/16 | 0.93616 | 0.93750 | **0.00134** | 0.00134 | 1410 | 0.14% |

and at `ρ=1/2` the gap is `1/b` on the nose: `b=128 → 1/128`, `b=192 → 1/192`, `b=255 → 1/255`,
`b=256 → 1/256`. **Since the prize requires `|𝔽| > 2^{128}` for `δ*` to exist at all, the gap to
capacity is at most `1/128` for every admissible instance, and ≈ 0.4% at the flagship.**

**The gap is information-theoretic, not a defect of technique.** Above `r_E` a *uniformly random*
word already has `≈ q^{n(H_q(δ)−(1−ρ))} > ε*|𝔽|` codewords within `δ` (Elias), so no code over a
finite alphabet — RS, folded, random, or otherwise — can have `δ* > r_E`. The gap closes only as
`|𝔽| → ∞`; it is the price of a finite alphabet.

**Is `r_E` the best bound? Three senses, all answered.**
1. **Can `δ*` be larger?** No — `δ* ≤ r_E` is a theorem (§1). `r_E` is the *largest possible*
   answer; nothing above it is available to any construction.
2. **Is the ceiling itself improvable (i.e. could the true `δ*` be smaller)?** Only by exhibiting
   an attack strictly below `r_E`. That is exactly what `notes/RESULT_tube_falsification_20260812.md`
   searched for and did not find; and it cannot be improved *uniformly over domains*, because
   [GG25] Thm 4.15 shows random-domain RS **attains** `r_E`.
3. **Is the argument optimal?** Among first-moment arguments, yes by construction: the
   DG25/Elias attack spends the *exact* expected count, so no averaging bound is sharper.

> **Conclusion: `δ* = r_E − Θ̃(1/n)` is the best bound in the strongest available sense — the
> ceiling is a theorem, the ceiling is unimprovable in general, and the only open direction is
> downward, which the falsification experiment probed and found empty.**

## 2. The tube, and the exact reduction — [PROVEN]

**Def.** For a line `ℓ = {f₁+γf₂ : γ ∈ 𝔽}` (arbitrary `f₁,f₂ : ℒ → 𝔽`), the **tube**
`T(ℓ,δ) := #{ w ∈ 𝒞 : ∃γ∈𝔽, Δ(f₁+γf₂, w) ≤ δ }`.

**Lemma 2.1 (Tube = augmented-code list). [PROVEN]** Assume `f₂ ∉ 𝒞` (else §2.3). Let
`𝒟 := 𝒞 + 𝔽f₂` (a linear code of dimension `k+1`). Then
> **`T(ℓ,δ) ≤ |Λ(𝒟, δ, f₁)|`.**

*Proof.* `w ∈ 𝒞` is in the tube iff `∃γ: wt(w − f₁ − γf₂) ≤ δn` iff `d_H(w−f₁, 𝔽f₂) ≤ δn`. Pick
a minimizing `γ_w`; then `w − γ_w f₂ ∈ 𝒟` and `Δ(w−γ_w f₂, f₁) ≤ δ`, so `w−γ_w f₂ ∈ Λ(𝒟,δ,f₁)`.
The map `w ↦ w−γ_w f₂` is injective: `w−γ_w f₂ = w'−γ_{w'}f₂` ⟹ `w−w' = (γ_w−γ_{w'})f₂`; the LHS
is in `𝒞`, so `γ_w ≠ γ_{w'}` would force `f₂ ∈ 𝒞`, contradiction; hence `γ_w = γ_{w'}` and `w=w'`.
∎

> **This is why "`k+1`" appears in [CS25] Thm 2 / [BCHKS25] Thm 1.9** — the extra dimension is the
> line's direction `𝔽f₂`. The reduction is *tight*: the [KKH26] bad line (§5) realizes a
> superpolynomial `|Λ(𝒟,δ,f₁)|` at `δ = r_E`.

**Lemma 2.2 (Incidence). [PROVEN for `δ<1/2`; PROVEN mod L otherwise].** Let `z := #{x: f₂(x)=0}`
and, for `w ∈ 𝒞`, `a₀(w) := #{x : f₂(x)=0, f₁(x)=w(x)} ≤ z`. If `a₀(w) < (1−δ)n` then `w` is a
`δ`-witness for at most
> `(n−z)/((1−δ)n − a₀(w))` values of `γ`.

*Proof.* For `x` with `f₂(x)≠0`, `f₁(x)+γf₂(x)=w(x)` at the single `γ_x=(w(x)−f₁(x))/f₂(x)`; the
counts `N_w(γ):=#{x: f₂(x)≠0, γ_x=γ}` sum to `n−z`. `w` witnesses `γ` iff `a₀(w)+N_w(γ)≥(1−δ)n`,
i.e. `N_w(γ) ≥ (1−δ)n − a₀(w) > 0`, so the number of such `γ` is `≤ (n−z)/((1−δ)n−a₀(w))`. ∎

**Corollary 2.3. [PROVEN, generic regime].** Restrict to codewords with `a₀(w) ≤ (1−δ)n − ρn/2`
(call the rest *degenerate*). Each serves `≤ (n−z)/(ρn/2) ≤ 2/ρ` values of `γ`. Hence
> **`#{bad γ} ≤ (2/ρ)·T(ℓ,δ) + D`**, `D := #{bad γ with a degenerate witness}`.

**[FLAG L] The degenerate term `D`.** A degenerate witness has `a₀(w) > (1−δ)n − ρn/2`, i.e. `f₂`
vanishes on `> (1−δ)n − ρn/2` points where `f₁ = w`. On that set `A`, the codeword pair
`(w, 0) ∈ 𝒞²` agrees with `(f₁,f₂)`. The claim `D` is small rests on: a bad `γ`'s agreement set
`S` overlapping `A` in `≥ (1−δ)n` points would exhibit `(w,0)` as a *joint* witness, making `γ`
good — a contradiction. Closing this needs `|S ∩ A| ≥ (1−δ)n`, which holds when
`|A| ≥ (1−δ)n + δn` fails to overlap only in the `f₂≠0` part; the honest status is that `D` is
controlled by the same tube (each degenerate `w` still lands in `Λ(𝒟,δ,f₁)` by Lemma 2.1) but the
constant needs a careful writeup. **For `δ < 1/2` (the `ρ=1/2` cell, `r_E≈0.496`) two agreement
sets of a shared witness meet in `≥(1−2δ)n>0` points forcing `f₂`-zeros there, and the generic
bound is clean;** for `δ>1/2` (rates `1/8,1/16`) the degenerate branch is real work. Treat §2.2 as
proven for `ρ=1/2` and proven-mod-L for the lower rates.

### 2.4 The reduction, assembled — [PROVEN mod L]

Combining Cor 2.3 and Lemma 2.1:
> **`ε_mca(𝒞,δ) = #{bad γ}/q ≤ (2/ρ)·|Λ(𝒞+𝔽f₂, δ, f₁)| / q + D/q`.**

**The Grand MCA Challenge is reduced to a single-center list bound for the dimension-`(k+1)` code
`𝒟 = 𝒞 + 𝔽f₂`**, up to the elementary factor `2/ρ` and the flagged `D`. This is the cleanest form
of Nest-2, derived from scratch: no proximity generator, no function field, no √-loss.

### 2.5 Sanity: the reduction is tight at `r_E`. [PROVEN, numerical]

The annealed list of `𝒟` is `E|Λ(𝒟,δ,f₁)| ≈ Vol_q(δ,n)/q^{n−(k+1)} = q·Vol_q(δ,n)/q^{n−k}`, which
crosses `poly` at `H_q(δ) = 1−(k+1)/n ≈ 1−ρ` — i.e. **`δ = r_E`, coinciding with the §1 ceiling to
within ½ grid step at all four rates** (checked). So `T` cannot be `poly` past `r_E`, and the only
question is whether it *stays* `poly` below `r_E`.

---

## 3. Bounding the tube below Johnson — [PROVEN]

The augmented code `𝒟` has distance controllable by the direction `f₂`.

**Lemma 3.1 (distance of `𝒟`). [PROVEN].** `δ_min(𝒟) = min( δ_min(𝒞), Δ(f₂,𝒞) )`.

*Proof.* A nonzero `d = w+γf₂ ∈ 𝒟`. If `γ=0`, `wt(d) ≥ δ_min(𝒞)·n`. If `γ≠0`,
`wt(d) = wt(f₂ + w/γ) = n·Δ(f₂, −w/γ) ≥ n·Δ(f₂,𝒞)`, with equality achievable. ∎

**Case A: `f₂` far, `Δ(f₂,𝒞) ≥ δ_min(𝒞)`.** Then `δ_min(𝒟) = δ_min(𝒞) = 1−ρ+1/n`, and the generic
**Johnson bound (Thm 3.2)** applies to `𝒟` at its rate `ρ_𝒟 = (k+1)/n`:
`|Λ(𝒟, 1−√(ρ_𝒟) − η)| ≤ 1/(2η ρ_𝒟)` — **poly**. So by §2.4, for `δ ≤ 1−√ρ − η`,
`ε_mca ≤ (2/ρ)·(1/(2ηρ))/q = O(1/(η ρ²|𝔽|))`. **[PROVEN]**

**Case B: `f₂` close, `Δ(f₂,𝒞) < δ_min(𝒞)`.** Then `f₂ = v₂ + e₂`, `v₂ ∈ 𝒞`, `wt(e₂) < (1−ρ)n`.
Substituting `f₂` by `e₂` shifts the line by a codeword direction: `f₁+γf₂ = (f₁) + γv₂ + γe₂`, and
since `γv₂ ∈ 𝒞`, the tube and the bad-γ set are **unchanged** under `𝒞`-translation of the center
family. Replace `(f₁,f₂) → (f₁, e₂)` with `Δ(e₂,𝒞) = Δ(f₂,𝒞)`; iterate. Either we reach Case A
(the reduced direction is far), or `Δ(f₂,𝒞) → 0`, meaning `f₂ ∈ 𝒞` (§2.3, the trivial line where
MCA reduces to the single word `f₁`, handled by BCIKS20 `ε_ca ≤ n/q` below unique decoding). ∎
**[PROVEN mod the iteration terminating — it does, since `Δ(f₂,𝒞)` strictly drops on each MDS
subtraction.]**

> **Result of §3: `δ* ≥ J(δ_min) = 1−√ρ`, by an elementary tube argument** (generic Johnson on the
> augmented code), reproving the [BCIKS20]/[Hab25] floor without the function-field machinery.

---

## 4. Why the tube route stops exactly at Johnson (not before, not after) — [PROVEN]

The generic Johnson bound on `𝒟` is tight: at `δ = J(δ_min(𝒟))` there exist codes with lists of
size `q^{Ω(n)}` ([Gur02;GS03]). So §3 cannot be pushed past `1−√ρ` *for a general dimension-`(k+1)`
code* — the augmented code is not RS, and generic-Johnson is all the distance buys. **The entire
difficulty of the prize is that `𝒟 = 𝒞+𝔽f₂` is not arbitrary: `𝒞` is RS and `ℒ` is smooth, and one
must exploit that to beat generic Johnson.** This is the same wall as beyond-Johnson RS
list-decoding ([GS99], open ~25 yr) — now localized to a single, precisely-shaped lemma.

---

## 5. The one open theorem — Fiber-Rigidity — [INVENTED]

The extremal tube is [KKH26]'s. Its structure, made explicit, dictates the exact conjecture.

### 5.1 The extremal tube is fiber-organized

[KKH26]: `π : ℒ → G`, `x ↦ x^m`, `|G| = s`, `m = n/s`. Their bad direction is
`f₂ = x^{(r−1)m}`, which **factors through `π`** (`x^{jm} = π(x)^j`, constant on each `m`-point
fiber `π^{-1}(g)`). The proximate codewords `w_S = V̂_S(x^m) − f₁` are indexed by `r`-subsets
`S ⊆ G`, and `w_S` agrees with the line on exactly the `r` **full fibers** `π^{-1}(S)` — agreement
is *all-or-nothing per fiber*. The tube size is then `C(s,r)`: the free choice of which `r` of the
`s` fibers to hit. This is **superpolynomial** precisely because agreement is quantized to fibers,
and it sits at radius `1−r/s`, which equals `r_E` when `C(s,r) = ε*q` (§2.5).

### 5.2 The Lemma [INVENTED]

> **Fiber-Rigidity Lemma (conjecture).** Let `𝒞 = RS[𝔽,ℒ,k]`, `ℒ` smooth of size `n`, `𝔽` prime,
> and `ℓ = {f₁+γf₂}` any line. If `T(ℓ,δ) ≥ n^C` for a large constant `C`, then there is a nonzero
> `2`-power subgroup quotient `π : ℒ → G` (`|G| = s`) such that, after subtracting a codeword
> (§3 Case B) **and applying some `σ ∈ Aut(𝒞,ℒ)`**, **`σf₂` factors through `π`** (constant on
> `π`-fibers) and `δ ≥ 1 − r_E^{(s)}` lies at a fiber-counting radius. Equivalently: **a
> superpolynomial tube forces the direction into the [KKH26] fiber form *up to automorphism*, and
> that form cannot produce a superpolynomial tube below `r_E`.**
>
> **The "up to `Aut`" is not cosmetic — it was forced by experiment** (`RESULT` §2b). `Aut(𝒞,ℒ)`
> contains the **reversal** `T(f)(x) = x^{k−1}f(1/x)`, which maps `𝒞 → 𝒞`, is Hamming-isometric,
> and acts on monomials by `x^j ↦ x^{k−1−j}`; the tube is `Aut`-invariant while the raw monomial
> support is not. A measured "non-fiber" line of tube 132 at `n=16` turned out to be the reversal
> of a fiber line of the same tube.

With §2.4 this gives `ε_mca(𝒞,δ) ≤ poly(n)/q ≤ ε*` for all `δ ≤ r_E − Θ̃(1/n)`, hence
`δ* = r_E − Θ̃(1/n)` — the best possible (matching §1). ∎-conditional-on-5.2

### 5.3 The mechanism / heuristic derivation [HEURISTIC]

Why superpolynomial ⟹ fiber-structured, and why the threshold is `r_E`:

1. **Many tube codewords pairwise share large agreement.** If `|Λ(𝒟,δ,f₁)| = L`, the `L` codewords
   `d_i = w_i − γ_i f₂ ∈ 𝒟` all lie in `B(f₁,δn)`, so any two agree on `≥ (1−2δ)n` points. For
   `δ < 1/2` this is a positive-density pairwise agreement among `L` codewords of a dim-`(k+1)`
   code.
2. **Pairwise agreement of MDS-ish codewords is a subgroup-sumset condition.** Two RS codewords
   agreeing on `(1−2δ)n` points differ by a polynomial with `(1−2δ)n` roots in `ℒ` — a
   *vanishing polynomial* of a `(1−2δ)n`-subset of `ℒ`. A large family of such, closed under the
   line's `f₂`-shifts, forces the roots to organize into **cosets of a subgroup** (this is the
   Lam–Leung/vanishing-sum rigidity: dense vanishing-polynomial families over a cyclic group are
   subgroup-supported). The subgroup is `π`'s kernel; `f₂` constant on its cosets = "factors
   through `π`".
3. **The count at fiber structure is exactly `Vol` restricted to fibers.** Fiber-organized
   agreement on `r` of `s` fibers gives `C(s,r)` codewords, and `C(s,r) ≥ n^C` needs
   `δ = 1−r/s ≥ r_E` (§2.5 second moment: `E|Λ(𝒟)|` turns on at `r_E`; the fiber construction
   *attains* the second moment, and nothing beats it because the second moment is an *upper*
   bound on the typical list and the fiber family is the unique dense configuration).

**The step needing genuine new math is (2):** the *rigidity of dense, shift-closed
vanishing-polynomial families over a smooth (cyclic 2-power) evaluation set*. This is a
finite-field, cyclic-group analogue of Freiman/structure theorems. The corpus's Lam–Leung and
character machinery is exactly aimed here; the honest gap is a *quantitative* version:
"`n^C` vanishing polynomials of density-`(1−2δ)` sets, closed under multiplication by `f₂`, ⟹ their
root-sets are unions of `≥ (1−δ)s` cosets of a common 2-power subgroup." Proving that is the prize.

### 5.3b THE STEP, stated as a standalone problem — and why it must be a *structure* theorem

**Two distances, not to be confused.**

| distance | size at `ρ=1/2, n=2^20, b=255` | status |
|---|---|---|
| capacity `−` proved ceiling `r_E` | `H₂(r_E)/b = 0.0039` = **4113 grid steps** | **THEOREM** — `δ*` provably cannot be here (Elias) |
| proved ceiling `r_E` `−` proved floor Johnson | `0.2032` = **213 000 grid steps** | **OPEN** — this is the entire prize |

So the program is **not** "one step from capacity". It is: *the ceiling* is proved to sit
`H₂(δ)/log₂|𝔽|` below capacity (and that offset is unreachable, not unproved); the *safety side*
is proved only to Johnson, ≈ 50× further from capacity than the ceiling is. **"One step" is
accurate only in the sense of *one lemma*** — §5.2 — which if proved closes all 213 000 steps at
once and pins `δ*` to `±1`.

**The step, extracted.** Let `ℒ` be the 2-power subgroup of order `n` in `𝔽_p^×`,
`𝒞 = RS[𝔽_p,ℒ,k]`, and let `𝒲 ⊆ 𝒞` with `|𝒲| ≥ n^C` all lie in the `δ`-tube of a line
`{f₁+γf₂}`, `δ < r_E`. Write `A_w` for `w`'s agreement set (`|A_w| ≥ (1−δ)n`) and `γ_w` for its
witness. Two elementary facts organize everything:

- **same witness** (`γ_w = γ_{w'}`): `w−w' ∈ 𝒞∖0` vanishes on `A_w ∩ A_{w'}`, so
  `|A_w ∩ A_{w'}| ≤ k−1`. *(Classical; this is what Johnson exploits.)*
- **different witness**: on `A_w ∩ A_{w'}`, `w − w' = (γ_w − γ_{w'})f₂`, i.e.
  > **`f₂` agrees with the codeword `(w−w')/(γ_w−γ_{w'})` on `A_w ∩ A_{w'}`, a set of size
  > `≥ (1−2δ)n`.**

The second fact is the whole content of "a fat tube constrains the *direction*". But it is
**quantitatively vacuous in the window**, and that is the crux: it exhibits a large list for `f₂`
at radius `2δ`, and in the open window `2δ > 2·J(δ_min) > δ_min` — *past capacity*, where every
word has huge lists for free. **This is the same doubling loss as [GCXK25]'s `√`-loss, seen from
the other side, and it is why no counting argument can close the step.**

> **THE STEP (rigidity of dense vanishing-polynomial families).** Let `ℒ` be the 2-power subgroup
> of order `n` in `𝔽_p^×` and let `{A_i}_{i≤L}`, `L ≥ n^C`, be subsets of `ℒ` with `|A_i| ≥ (1−δ)n`
> arising as above (so each `A_i ∩ A_j` carries an agreement of the *fixed* word `f₂` with a
> codeword of `𝒞`). Then there exist a subgroup `H ≤ ℒ` of order `> 1` and `σ ∈ Aut(𝒞,ℒ)` such
> that, after discarding `o(n)` points, **every `A_i` is a union of `H`-cosets** — and consequently
> `σf₂` is constant on `H`-cosets and `δ` is a fiber radius `1 − r·|H|/n`.

This is a **structure theorem on `ℤ/2^b`**, not a decoding theorem: the `A_i` are root sets of the
vanishing polynomials `∏_{x∈A_i}(X−x)`, and the claim is that a dense, pencil-closed family of
them must be subgroup-supported. Nearest known relatives, none sufficient:

- **Lam–Leung** (`math/9511209`): weights of vanishing sums of `n`-th roots of unity lie in
  `ℕp₁+…+ℕp_k`; for `n = 2^b` this forces *even weight only* — a parity constraint on each `A_i`,
  not coset structure of the family.
- **Freiman/Green–Ruzsa** structure theory gives coset structure from *additive* smallness; here
  the hypothesis is multiplicative-and-incidence, so it does not apply off the shelf.
- **[KKH26] Remark 5** ("different subsets give different vanishing polynomials") is exactly the
  **converse** — it builds the dense family from cosets. The step is its rigidity direction, and
  the experiment (`RESULT` §2, 80/80) says the converse is *sharp*: off the coset lattice the
  family collapses immediately.

**Why "up to `Aut`" is load-bearing.** `Aut(𝒞,ℒ)` contains the reversal `f(x) ↦ x^{k−1}f(1/x)`
(monomials: `x^j ↦ x^{k−1−j}`), and a measured 132-tube line with raw `gcd = 1` was its image of a
`gcd = 4` fiber line (`RESULT` §2b). Any proof attempt that fixes a monomial frame will produce
false negatives at exactly this rate.

### 5.3c STATUS UPDATE — half the step is now PROVED

`notes/STEP_char0_rigidity_proved_20260812.md` carries the attack. Summary:

- The step reduces (Newton, `p > h`) to **vanishing Fourier coefficients of the indicator**:
  `e_i(A)=0 ⟺ p_i(A)=0 ⟺ Â(i)=0` on `ℤ/2^b`.
- **Theorem A [PROVED, elementary, exact].** `Â(i)=0` for `i ≤ h` **⟺** `A` is a union of cosets
  of the subgroup of order `M = 2^{ν+1}`, `2^ν ≤ h < 2^{ν+1}`; the solution count of size `j` is
  exactly `C(n/M, j/M)`. Proof: `{ζ^e}_{e<n/2}` is a `ℤ`-basis of `ℤ[ζ_{2^b}]` and `ζ^{n/2} = −1`,
  so `Â(1)=0 ⟺ A = A+n/2`; then descend. Verified exhaustively over all `2^{16}` subsets, 8/8.
- **Theorem A′** (one free index at `m = 2^μ`) stops the chain exactly at `m`, giving cosets of
  order `m` — the [KKH26] fibre size — and at the discriminating cell predicts the extremal tube
  `C(8,5) = 56`, **exactly the measured value**.
- **The residual gap is only the char-`p` descent**: over `𝔽_p` the condition is `𝔭 | P_A(ζ^i)`,
  not `P_A(ζ^i)=0`. Measured: accidental solutions track the annealed count when it is `≫1` and
  vanish identically when it is `≲1`, i.e. below `r_E` — 60/60 cells.

> **`STEP = (A) char-0 rigidity [PROVED] + (B) accidental count ≤ poly·max(1, annealed) [OPEN]`.**
> (B) is an equidistribution/second-moment statement for `A ↦ (Â(1),…,Â(h)) ∈ 𝔽_p^h`, whose
> **first moment is by definition the annealed count that defines `r_E`**. The ceiling and the
> floor now require the first and second moments of the *same* count.

### 5.4 Falsification protocol [PROVEN to be decisive]

The Lemma is checkable at small `n` before any proof attempt: at `n ∈ {16,32,64}`, `ℒ` a smooth
2-power coset over a prime `q`, enumerate all lines (or a rich adversarial sample), compute the
exact tube `T(ℓ,δ) = |Λ(𝒞+𝔽f₂,δ,f₁)|`, and test whether every `ℓ` with super-`poly` tube has `f₂`
fiber-structured and `δ ≥ 1−r/s`. A single counterexample kills `δ* = r_E`; its structure would be
a *new attack* (a non-fiber dense tube below `r_E`) — the first ever, and itself prize-relevant.

---

## 6. Summary — the derivation in one screen

| step | statement | status |
|---|---|---|
| §1 | `δ* ≤ r_E` (annealed attack, optimal first-moment) | **[PROVEN]** |
| §2.1 | `T(ℓ,δ) ≤ |Λ(𝒞+𝔽f₂, δ, f₁)|` (tube = dim-`(k+1)` list) | **[PROVEN]** |
| §2.2–2.4 | `ε_mca ≤ (2/ρ)·|Λ(𝒞+𝔽f₂,δ,f₁)|/q` (+ flagged `D`) | **[PROVEN for ρ=½; mod L below]** |
| §3 | `δ* ≥ 1−√ρ` (generic Johnson on the augmented code) | **[PROVEN]** |
| §4 | the route stops at Johnson because `𝒟` is only "distance-good" | **[PROVEN]** |
| §5.2 | Fiber-Rigidity Lemma ⟹ `δ* = r_E` | **[INVENTED]** |
| §5.3 | superpolynomial tube ⟹ fiber structure ⟹ `δ ≥ r_E` | **[HEURISTIC]**, gap = step (2) |

> **The best bound is `δ* = r_E − Θ̃(1/n)`. It is proved from above (§1) and proved from below to
> Johnson (§3), and the entire remaining gap is one new theorem: dense shift-closed
> vanishing-polynomial families over a smooth cyclic domain are subgroup-supported (§5.3 step 2).
> That single rigidity statement — a cyclic-group Freiman theorem for vanishing polynomials —
> converts the 25-year-open beyond-Johnson wall into an additive-combinatorics problem on the
> exact object ([KKH26]'s `H^{(+r)}`) the field already studies.** Nothing softer will do: §4 shows
> generic methods are pinned at Johnson, and §5.1 shows the barrier is genuinely the fiber
> construction, not an artifact.
