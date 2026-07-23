# Partial C1 past the edge: the BFI dispersion route, its admissibility crux, and the exact missing lemma

*2026-07-23, partial-c1-dispersion-route agent. Charge (culmination probe): pursue the SCOPED
partial-C1 target named by `arithmetic_self_averaging_siblings.md` §2.5 — self-averaging PAST the
large-sieve edge (`d>√p`) for a RESTRICTED class of twists (well-factorable / fixed-syndrome), the
analog of BFI/Zhang getting past `x^{1/2}` for well-factorable moduli. Honest expectation set by the
coordinator: the realistic outcome is a PRECISE SCOPING (the exact dispersion setup + where the
Deligne/spectral input is needed + whether a non-trivial well-factorable structure even EXISTS), NOT a
proof. A clean scoping with the exact missing lemma is the success criterion; a proof would be
extraordinary and is judged adversarially. Every claim tagged per `RESEARCH_METHODOLOGY.md §3`;
PUN-GUARD (§5) applied hard; negatives banked as neutral structural lemmas (§7). Read-only wrt ALL
owned files (`monodromy_layer2_attack.md` incl §8, `arithmetic_self_averaging_siblings.md`,
`archimedean_smart_*`, SDP-3, `f2_*`, `heights_incidence_*`, `middle_m`, `rns_crt`, `griffiths_*`);
NEW files only — this note + `experiments/dispersion_reopened_room.py`. Grounded in and consistent with
`arithmetic_self_averaging_siblings.md §2`, `monodromy_layer2_attack.md §3/§8`, `layer2_what_we_know.md`,
`a0_monodromy_family.md`, `FLAGSHIP_PROOF_LEDGER.md §6`, `geometry_of_c1_and_physics_verdict.md §2`.*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature ·
`[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning · `[MEASURED]`
machine-checked numeric · `[OBSTRUCTION]` neutral structural lemma · `[PUN]` shared word not shared
mechanism · `[SPECULATIVE]` · `[NOT FOUND]` · `[OPEN]`.

---

## 0. VERDICT — read first

> **HYBRID (c)+(b), no proof — the expected clean scoping, sharpened by a decisive measurement.**
>
> **(c) The WELL-FACTORABLE mechanism is INADMISSIBLE for our torus.** BFI beats `x^{1/2}` by writing
> the modulus `q=q₁q₂` with `q₁,q₂` in independent ranges, because CRT then factors the *Kloosterman
> sum* `Kl(·;q)=Kl(·;q₁)·Kl(·;q₂)` (twisted multiplicativity of the *modulus of the exponential sum*).
> Our analog fails for **two independent, verified reasons**: **(F1)** the twist/sector torus is a
> cyclic *prime-power* group `ℤ/2^k` (additively) and the twist family is *powers of a single character*
> `ρ` (cyclic `ℤ/d`) — **directly indecomposable, no non-trivial coprime/CRT factorization exists**;
> **(F2, the deeper one)** even granting a coprime factor of `d`, the object being factored is the
> **family index**, *not* the modulus of the Deligne/Gauss sum, which is the **fixed prime `p`** — so
> factoring `d` induces **no factorization of `F_κ(J;J')`** (no twisted-multiplicativity in `d`; the
> sum is a mixed additive-multiplicative Gauss/Kloosterman sum mod `p` for *every* `J`). The
> coordinator's **ADDITIVE escape** (the Hurwitz distribution relation `Σ_{j}ζ(s,(a+j)/k)=k^sζ(s,a)`)
> is a *real* additive factorization the multiplicative CRT does not give — **but it is the FOLD**: a
> filtration `ℤ/2^k↠ℤ/2^{k-1}` (carry-coupled, not a product), and **MEASURED here to factor the WRONG
> index** — it thins the *outer* sector torus (which already self-averages, `R_inc=O(1)`,
> restriction-invariant, §4) and leaves the *inner* per-sector conductor (the wall) untouched. So the
> restriction **does NOT reopen large-sieve room** (Item 3, measured).
>
> **(b) The FIXED-SYNDROME mechanism sets up cleanly but is GATED on one named [NOT FOUND] lemma.**
> Fixing the syndrome `z` needs no factorization (BFI's fixed-`a` theorem needs no well-factorability),
> the object IS dispersion-native (the `{𝓖_J}` literally *are* the Gauss-pairs; §8's `AGG=Σ‖W_σ‖²` is
> the dispersion square), and Type I = the low-degree sector = **T4, owned unconditional**. Type II =
> the high-degree per-sector Weil-error cancellation = **the C1 residual**, whose saving requires
> **MISSING LEMMA X**: a *κ-uniform (≡ d-uniform at `d≈√p`) large-sieve / spectral-averaging inequality
> for the Gauss-pair convolution family `{𝓖_J}` with USp/Class-C monodromy* — the sheaf-theoretic
> (Katz/FKM) analog of Deshouillers–Iwaniec's Kuznetsov averaging of Kloosterman sums. **This is the
> same wall as `monodromy_layer2 §3.4`/§8, now located precisely inside the dispersion.** A `GSp(4)`
> Kuznetsov + large sieve now EXISTS (Lesesvre et al. 2025) — but it is for *automorphic forms on
> `GSp(4)/ℚ`*, **not** our Frobenius-trace sheaf family over `𝔽_p` (a PUN-GUARD boundary, §5). Status:
> **[NOT FOUND / OPEN]**.
>
> **Net.** One of the two BFI past-the-edge mechanisms (well-factorable) is **killed** with a sharpened
> wall; the other (fixed-syndrome) is **set up** and reduced to a single, precisely-stated, literature-
> located open lemma. No partial-C1 is proved; **C1 status UNCHANGED [OPEN]**. This is the expected
> success: the dispersion is scoped, the missing lemma is named, and the "finer torus-factorization"
> lead flagged UNTRIED by the siblings note is now **tried and closed** (measured).

| item | outcome |
|---|---|
| 1. factorization structure (admissibility) | **(c) INADMISSIBLE** — `ℤ/2^k` indecomposable (F1) + index≠modulus (F2); additive Hurwitz relation = the foreclosed fold, factors the wrong index `[DERIV+MEASURED]` |
| 2. dispersion setup | **dispersion-native**; Type I = T4 (owned), Type II bilinear form written explicit `[GROUNDED]` |
| 3. reopened Deligne-room | **NO** — restriction proportional-thins the already-cancelling outer torus; per-sector conductor (wall) invariant `[MEASURED, this session]` |
| 4. symplectic spectral lever | `GSp(4)` Kuznetsov EXISTS (2025) but wrong object (automorphic/ℚ vs sheaf/`𝔽_p`); the sheaf-side large sieve is `[NOT FOUND]` `[VERIFIED src + PUN-GUARD]` |
| 5. verdict + exact missing lemma | **MISSING LEMMA X** = κ/d-uniform FKM large sieve for `{𝓖_J}` `[OPEN]` |

---

## 1. The BFI machinery, at source (what "well-factorable" is and where each tool enters)

`[VERIFIED src: BFI, "Primes in AP to large moduli" I/II/III, Acta Math. 156 (1986) + Math. Ann.
(1987)/(1989); Iwaniec, "A new form of the error term in the linear sieve" (1980); Deshouillers–
Iwaniec, Invent. Math. 70 (1982); Zhang (2014) / Polymath8; well-factorable def confirmed via
msp.org ANT 19-1 (2025) and arXiv:2006.07088, BFI-II well-factorable estimates; complementing the
at-source read already banked in `arithmetic_self_averaging_siblings.md §2.4/§8`.]*

**Well-factorable (Iwaniec).** A sequence `λ(q)` is *well-factorable of level `Q`* if for **every**
factorization `Q=Q₁Q₂` with `Q₁,Q₂≥1` there exist sequences `γ₁,γ₂` with `γ_i` supported on `[1,Q_i]`,
`|γ_i|≤1`, and `λ=γ₁*γ₂` (Dirichlet convolution). Iwaniec's theorem: the Rosser–Iwaniec **linear-sieve
weights `λ±` are well-factorable** of level `D`. BFI: a well-factorable `λ` of level `Q≤x^{4/7−ε}`
satisfies a Bombieri–Vinogradov-type bound — i.e. **level of distribution `4/7>1/2`, past the edge**.

**Why well-factorability beats `x^{1/2}` `[VERIFIED src + DERIV]`.** The modulus `q=q₁q₂` is split with
`q₁,q₂` ranging in *independent* intervals whose product exceeds `x^{1/2}`. The win rides on **two**
facts: (i) **CRT/coprimality** — `q=q₁q₂` with `(q₁,q₂)=1` gives `ℤ/q≅ℤ/q₁×ℤ/q₂`, so the additive
character and hence the **Kloosterman sum factors**, `Kl(a;q)=Kl(aq̄₂;q₁)Kl(aq̄₁;q₂)` (twisted
multiplicativity); (ii) **asymmetry** — one factor is Poisson-**completed** (its modulus made small
enough for Weil), the other is **dispersion-averaged**. The effective error is governed by `√q₁`, not
`√q`, which is what pushes the level past `1/2`.

**Where Deligne/Weil enters vs where the spectral averaging enters `[VERIFIED src]`.** The dispersion
method (Linnik) bounds `Σ_q|Δ(q,a)|` by **opening the square**; the off-diagonal becomes incomplete
**Kloosterman sums** (and, in the Type III case, more general complete sums estimated by
Weil/Deligne, Birch–Bombieri, Friedlander–Iwaniec). **Pointwise Weil `|Kl|≤2√q` alone gives only the
edge.** The gain past `x^{1/2}` comes from **AVERAGING** the Kloosterman sums over the moduli via the
**GL(2) Kuznetsov formula** (Deshouillers–Iwaniec spectral large sieve): the spectral side beats the
pointwise Weil bound by exhibiting extra cancellation in the *sum* of `Kl`'s. **Type I** (one variable
smooth/long) is handled by completion+Weil; **Type II** (genuinely bilinear) is the hard sum that
*requires* the spectral averaging. This Type-I/Type-II split is the exact template for §2–§4 below.

---

## 2. The dispersion setup for a restricted `N̄` (Item 2) — the object is dispersion-native

### 2.1 The object and its dispersion square `[GROUNDED: FLAGSHIP §6, monodromy_layer2 §1/§8]`

`C1`'s object is `N̄=max_{z≠0}G(z)=max_ξ|P(ξ)|`, the sup-norm of the Frobenius trace function
`P(ξ)=tr(Frob_ξ)` on the symplectic-monodromy (Class-C) sheaf over `μ_n⊂S¹`. The AG surrogate for the
worst-case (the Layer-2 statement) is the **summed cancellation** over the non-paired twist coset:
```
   S_NP := Σ_{(J;J') non-paired,  Σj≡Σj' (mod d)}  F_κ(J;J'),
   F_κ(J;J') = ((p−1)/p²) Σ_{t≠0} ∏_{i≤κ} T_{j_i}(t) \overline{T_{j'_i}(t)},
   T_j(t) = Σ_{a∈𝔽_p^×} ρ^j(a) ψ(a+ta²).
```
Triangle (Layer 1, `[THM-mod-two-closures]`, `a0_monodromy_family.md`): `|S_NP| ≤ d^5 p^{7/2}`. Layer-2
target: `|S_NP| ≤ d^{4} p^{7/2}` (one factor `d` of cancellation). **This is exactly a dispersion
off-diagonal**: `monodromy_layer2 §8` shows the CLM stripe-regrouping IS the dispersion square,
```
   AGG := Σ_σ ‖W_σ‖²  =  Σ_{(J,J'): Σj=Σj'} ⟨G_J,G_{J'}⟩  =  PAIRED + S_NP,
   W_σ(t) = Σ_{J: Σj≡σ} G_J(t),   G_J(t)=∏_i T_{j_i}(t),
```
sign/phase-preserving, no `|·|`. **The `{𝓖_J}` literally ARE the Gauss-pairs of the dispersion** — the
object is dispersion-native, no analogy stretch.

### 2.2 Type I vs Type II — the split that maps onto our owned/open boundary `[DERIV, GROUNDED]`

| BFI dispersion | our family |
|---|---|
| main / diagonal (annealed) | `PAIRED` = `AGG_main`; cancels FREE via Layer-1 non-isomorphism (`§8.3`) `[THM-mod-closures]` |
| **Type I** (smooth variable long; completion+Weil) | **low-degree sector** = coset-dictionary lands in the augmented RS list = **T4 `[THM]`, owned unconditional** |
| **Type II** (bilinear, both rough; needs spectral averaging) | **high-degree sector** = the residual Weil error of the rank-`d²` aggregate `𝓗_σ` = **the C1 residual** |

**The explicit Type-II bilinear form.** With the Fourier-dual coset vector
`W_m(t)=Σ_{a:ρ(a)=e(−m/d)}ψ(a+ta²)` (`layer2_what_we_know §2(b)`, `Σ_j e(mj/d)T_j = d·W_m` exact), the
Type-II sum is the Hermitian bilinear form on twist-amplitudes `α,β` supported off the paired diagonal,
```
   B(α,β) = Σ_{J,J' non-paired} α_J \overline{β_{J'}} ⟨G_J,G_{J'}⟩,
            ⟨G_J,G_{J'}⟩ = Σ_{t≠0} ∏_i T_{j_i}(t)\overline{T_{j'_i}(t)},
```
equivalently (FKM sums-of-products face, `layer2 §2(d)`) `Σ_ξ ∏_i W(η,j_iξ)` at *correlated*
frequencies `j_iξ`, `W(η,ν)=Σ_{r∈μ_s}e_p(ηr²+νr)`. **Type II asks for `√`-cancellation of `B` uniform
in `d` at `d≈√p` — precisely the object the missing lemma (§5) must control.** The fixed-syndrome
restriction is `B` restricted to twist-amplitudes dual to a *single* `z` (BFI's fixed-`a`): admissible
to write down with **no factorization of `d`**, which is why (b) survives where (c) dies.

---

## 3. Item 1 — the factorization structure (the admissibility crux), with the Hurwitz fork

This is the make-or-break, and it is where the coordinator's Hurwitz-zeta input sharpens the analysis
into a clean fork. `[DERIV; the group theory verified elementary; the measurement in §4]`

### 3.1 What BFI needs, stated as a requirement on the index group

Well-factorability needs a **coprime product factorization with independent ranges** of the object that
is *the modulus of the exponential sum*. Two requirements: **(R1)** the index group factors `G≅G₁×G₂`
non-trivially (CRT), and **(R2)** that factorization factors the *sum* (twisted multiplicativity),
because the modulus being factored **is** the sum's modulus.

### 3.2 The multiplicative side (coordinator 2a) — toward INADMISSIBLE `[DERIV]`

The Hurwitz decomposition `L(s,χ)=k^{−s}Σ_{r=1}^k χ(r)ζ(s,r/k)` is a finite DFT: the multiplicative
`L` (indexed by `χ`) = DFT over the character group of the additive Hurwitz components (indexed by
`r mod k`). This is the archimedean form of our syndrome(`z`, additive) ↔ twist/Frobenius(`ξ`,
multiplicative) transform (G1). On the **character side**, `k=2^m` gives `(ℤ/2^m)^×≅ℤ/2×ℤ/2^{m-2}` —
a *limited* split (only 2-torsion peels off). **For us it is even more rigid:** our twist family is the
**powers of a single character** `ρ` of order `d`, i.e. the index group is the **cyclic** `ℤ/d`, not a
unit group. If `d=2^k` this is `ℤ/2^k`, **directly indecomposable — (R1) fails outright** (no
non-trivial coprime factorization at all). This is the concrete form of the siblings note's "torus is
prime-like." **(F1).**

### 3.3 The additive escape (coordinator 2b) — real, but it is the FOLD `[DERIV]`

The genuinely new observation: the Hurwitz components live over **additive residues `r mod 2^m`**, and
additive residues satisfy the **distribution / multiplication relation**
`Σ_{j=0}^{k-1} ζ(s,(a+j)/k)=k^s ζ(s,a)` — a factorization the multiplicative CRT does *not* give, and
(correctly) the BFI Type-II sums are **additive** (Kloosterman), so an additive factorization is the
*right kind*. **I reassessed the σ-torus under this additive relation, and it resolves cleanly:**

- The distribution relation at `k=2`, `ζ(s,a/2)+ζ(s,(a+1)/2)=2^sζ(s,a)`, relates residues **mod `2^m`
  to residues mod `2^{m-1}`** by summing the 2-element fibre of the quotient `ℤ/2^m ↠ ℤ/2^{m-1}`.
  **This is exactly the FOLD** (`μ_n→μ_{n/2}`, the norm/`[2]` map) in its analytic (Hurwitz) form.
- The proposed split "`σ=σ′+j·2^{m-1}`" is a **set-section with carries**, not a group product:
  `(σ′₁+j₁2^{m-1})+(σ′₂+j₂2^{m-1})` carries into the top bit whenever `σ′₁+σ′₂≥2^{m-1}`. The **additive
  group `ℤ/2^m` is also directly indecomposable** (`ℤ/2^m≇ℤ/2^a×ℤ/2^b`, `a,b≥1`) — the carry IS the
  obstruction to a product. So the additive relation gives a **FILTRATION (tower of quotients), not a
  product with independent ranges** — DESCENT, not dispersion-splitting.
- **The fold is foreclosed as a reduction** (`fold_as_shortening.md`, FLAGSHIP §9: `2δ_J−δ_J²=1−ρ`
  overshoots a Johnson parent to capacity in one step). And as a dispersion handle it factors the
  **WRONG index** — see §4: it thins the *outer* sector torus, which already self-averages, and never
  touches the *inner* per-sector conductor where the wall lives. **(measured NO in §4).**

### 3.4 The deeper, mechanism-level reason — index ≠ modulus `[DERIV, OBSTRUCTION]`

Even if one *had* a coprime factor of `d` (e.g. taking `μ_s` to carry the odd part of `p−1` so
`d=d_{odd}·d_2` splits), **(R2) still fails**: the object being factored is the **family/subgroup
index `d`**, whereas the Deligne/Gauss sum `F_κ(J;J')` has modulus the **fixed prime `p`**. Factoring
`d` induces **no** factorization of `F_κ` — the sum is a **mixed additive-multiplicative** (Gauss/
Kloosterman) sum mod `p` for *every* `J`, with **no twisted-multiplicativity in `d`** to exploit. In
BFI the win exists *because* the factored `q` IS the Kloosterman modulus (CRT factors `Kl`); here the
analog of that mechanism is simply **absent**. This subsumes F1 and is robust to whether `d` is a pure
2-power: **the twist/subgroup index is a family label, not a sum modulus.** `[OBSTRUCTION — the
sharpened wall]`

> **Neutral structural lemma (Item 1).** For the Gauss-pair convolution family the BFI *well-factorable*
> mechanism is inadmissible, on two independent grounds: **(F1)** the twist index group is cyclic of
> prime-power order (`ℤ/2^k`, or `ℤ/d` = powers of one `ρ`), directly indecomposable, so no non-trivial
> coprime factorization exists; **(F2)** the factored object is the family index, not the modulus of the
> Deligne sum (which is the fixed `p`), so no factorization of `F_κ` is induced (no twisted-
> multiplicativity in `d`). The additive Hurwitz distribution-relation factorization is real but is the
> (foreclosed) FOLD — a filtration factoring the outer sector torus, not a product reopening room.

---

## 4. Item 3 — does restricting the twists REOPEN the large-sieve room? MEASURED: NO

`[MEASURED, this session — experiments/dispersion_reopened_room.py; exact complex arithmetic, no
sampling]`. The literal Item-3 test: is `#{restricted sheaves} ≪ conductor` even though
`#{all sheaves}≈conductor` (saturated)? Setup: exact `T_j(t)`, `G_J`, sector aggregates `W_σ`, over
`p∈{97,193,257}`, `d∈{8,16,32}` (including `p=257=2^8+1`, where `μ_s` is a *pure 2-power* subgroup so
`d=2^k` cleanly and `d≈√p` sits at criticality). Three diagnostics:

**(A) Within-sector incoherence `R_inc=AGG/strict` is `O(1)` and `d`-INVARIANT.**
Measured `R_inc = AGG/(Σ_J‖G_J‖²)`: `3.86 (d=8), 4.56/4.51 (d=16), 4.50 (d=32)` — flat, and **nowhere
near the coherent value `d²`** (`64,256,1024`). Confirms `monodromy_layer2 §8.2`: the `~d²` vectors
`{G_J:Σj=σ}` sum **incoherently**; the *outer* sector torus already self-averages. The main-term
(paired) cancellation is free (Layer-1 non-iso).

**(B) Sub-progression restriction is PROPORTIONAL — it reopens no room.** Restricting `σ` to an
additive sub-progression `S={σ≡s₀ (mod d/2)}` (the coordinator's "`σ=σ′+j·2^{m-1}`" split, `|S|=2` of
`d`):
- `AGG_S/AGG ≈ |S|/d` to 3 digits in **every** cell (e.g. `p=257,d=32`: `0.0623–0.0629` vs
  `|S|/d=0.0625`). The sectors are **equivalent**; restriction is a pure proportional thinning.
- `R_inc(S) ≈ R_inc(full)` in every cell (`p=257,d=32`: `4.48–4.52` vs full `4.50`). **The within-class
  incoherence is restriction-INVARIANT** — restriction does **not** improve the cancellation.

**(C) The conductor per class is restriction-independent.** `rank(𝓗_σ)=8·#{triples in σ}` is uniform
across sectors and **independent of which sectors are kept**; restriction reduces the *sector count*
(the outer factor), never the *per-sector conductor* (`d²`-dim aggregate → `d^4` End-Betti = the wall,
`§8.3`).

> **Neutral structural lemma (Item 3).** The additive sub-progression restriction acts on the WRONG
> factor of `d^5 = d(\text{sectors})×d^4(\text{per-sector End-Betti})`. It thins the outer `d` — which
> §8.2 + this measurement show *already* cancels (`R_inc=O(1)`) — and leaves the inner `d^4` per-sector
> Weil error (the actual Layer-2/dispersion Type-II wall) exactly invariant. **Restriction reduces the
> sum proportionally but does not reopen large-sieve room.** The reopened-room hypothesis is measured
> FALSE; the "finer torus-factorization UNTRIED" lead (siblings §2.5) is now tried and closed.

*(Caveat: `p≤257`, `d≤32` license nothing asymptotic; but the diagnostic is a RATIO invariance, not an
exponent extrapolation, and it is exact and stable across three `p`, four `d`, every `s₀`. The
structural derivation §3 is what it corroborates.)*

---

## 5. Item 4 — the symplectic spectral-averaging lever (the Deshouillers–Iwaniec analog)

BFI beat pointwise Weil by AVERAGING Kloosterman sums via the **GL(2) Kuznetsov** formula. Our family
is **Class C (symplectic)**, so the relevant automorphic spectrum is **`Sp`/`GSp`**, *not* GL(2). I
searched the literature for a usable symplectic Kuznetsov / large sieve. `[VERIFIED src]`:

- **A `GSp(4)` Kuznetsov trace formula with large sieve now EXISTS** — Lesesvre–Comtat–[et al.],
  *An effective version of the Kuznetsov trace formula for `GSp(4)`* (arXiv:2502.17234, 2025): an
  explicit formula relating **sums of Fourier coefficients to Kloosterman sums**, delivering **large
  sieve inequalities**, second-moment bounds on spinor/standard `L`-functions, and low-lying-zero
  symmetry-type results for the family of Maaß forms on `GSp(4)`. The `Sp(4)`/relative-trace-formula
  program (Iwaniec–Luo–Sarnak symmetry types; Kowalski–Michel families) is the surrounding context.

- **PUN-GUARD — this is the WRONG object `[PUN blocked]`.** "Symplectic Kuznetsov exists" (automorphic
  forms on `GSp(4)/ℚ`, `L`-functions of the Siegel family) is **not** "the large sieve for our Gauss-
  pair convolution sheaves `{𝓖_J}` over `𝔽_p` with `USp` *geometric monodromy*." Shared word
  "symplectic," different mathematical objects: the `GSp(4)` result averages Hecke eigenvalues of a
  *fixed* automorphic family over the rationals; we need `√`-cancellation of `Σ_{coset}F_κ(J;J')`
  uniform in the twist density `d` at critical `d≈√p`, a statement about **Frobenius trace functions of
  a `p`-adic sheaf family**. Katz–Sarnak give the shared `USp` *bulk law* (`geometry_of_c1 §4`,
  `[GROUNDED]`), but bulk universality ≠ the tail/large-sieve uniformity. The `GSp(4)` machine is a
  genuine adjacent development worth watching, not a transfer.

- **The correct object is a SHEAF-THEORETIC large sieve** — Katz's *Convolution and Equidistribution*
  is the nearest framework but is a **fixed-object** equidistribution theory, "not packaged for `C3_J`"
  (`monodromy_layer2 §5`); Quantitative Sheaf Theory (Sawin–Forey–Fresán–Kowalski, JAMS 2023) gives
  Betti bounds polynomial-in-complexity but **exponential-in-`κ`** (`C^κ`), catastrophic at
  `#sheaves≈conductor`. Fouvry–Kowalski–Michel *joint*-independence (the family, not a single Larsen
  sheaf) is the right *shape* but no uniform-in-`d` large sieve is proved. **Status for our object:
  `[NOT FOUND]`.**

> **Assessment (Item 4).** A symplectic Kuznetsov/large sieve exists on the *automorphic* side (2025)
> but is a PUN-distance from what we need; the *sheaf-theoretic* symplectic large sieve — the actual
> missing lever — is `[NOT FOUND]`, and its absence is the same exponential-in-`κ` Deligne-discrepancy
> wall (`monodromy_layer2 §3`) seen from the spectral side. `[VERIFIED src + PUN-GUARD + OBSTRUCTION]`

---

## 6. Item 5 — the verdict and the EXACT missing lemma

**No partial-C1 is proved.** The two BFI past-the-edge mechanisms resolve as:

- **Well-factorable / factorization → (c) INADMISSIBLE** (§3): the torus does not factor the sum (F1
  indecomposable + F2 index≠modulus); the additive escape is the foreclosed fold; restriction reopens
  no room (§4, measured). The factorization mechanism is **killed**, wall sharpened.
- **Fixed-syndrome → (b) SCOPED** (§2): dispersion-native, Type I owned (T4), Type II reduced to one
  lemma.

> ### MISSING LEMMA X — the exact open problem
> *A `κ`-uniform (equivalently `d`-uniform at critical density `d≈√p`) large-sieve / spectral-averaging
> inequality for the Gauss-pair convolution family `{𝓖_J=𝓕_{j₁}⊗𝓕_{j₂}⊗𝓕_{j₃}}` on `𝔾_m/𝔽_p` with
> USp/Class-C geometric monodromy:*
> ```
>   | Σ_{(J;J') non-paired, Σj≡Σj' (mod d)} F_κ(J;J') |  ≤  C^κ · poly(s) · d^{2κ−3/2} · p^{κ−1/2},
> ```
> *i.e. square-root cancellation in the coset size, uniform in `κ≤O(s)` — equivalently: the residual
> Weil error of the rank-`d²` sector aggregate `𝓗_σ=⊕_{Σj≡σ}𝓖_J` exhibits `√`-cancellation across its
> `d²` constituents (the one factor `d`, `d^5→d^4`).*

**Where it sits in the literature `[VERIFIED src]`.** This is the **sheaf-theoretic (Katz/FKM) analog
of Deshouillers–Iwaniec spectral averaging of Kloosterman sums**. It is:
- **not** in Deligne/Weil II (pointwise, gives the `d^5` triangle only);
- **not** in Katz, *Convolution and Equidistribution* (fixed-object, not packaged for the tensor family
  `C3_J`);
- **not** delivered by Quantitative Sheaf Theory (Betti bounds exponential-in-`κ`);
- **adjacent to but not** the 2025 `GSp(4)` Kuznetsov/large-sieve (automorphic/`ℚ`, wrong object — §5);
- identical to the corpus's standing open core: the `d`-uniform coset mixing of `monodromy_layer2
  §3.4`/§8 and `layer2_what_we_know §3` ("Open: uniformity in `d` at `d≈√p`"). **One problem, not a new
  one** — the dispersion route re-derives, from BFI, *exactly* the lemma the monodromy route already
  isolated, and confirms its price (full-EH-with-max, `arithmetic_self_averaging_siblings §2.4`).

The fixed-syndrome specialization (BFI fixed-`a`) needs the same Lemma X restricted to amplitudes dual
to one `z`; it does not lower the difficulty, because the saving still lives in the per-sector Weil-
error cancellation that Lemma X is about.

---

## 7. The p-adic exceptional-set flag (coordinator item 3) — a SPECULATIVE lead, not banked

`[SPECULATIVE, PLAUSIBLE-NOVEL — flagged for a dedicated probe, does NOT affect the §0 verdict]`. The
archimedean probe found our exceptional set is purely **`p`-adic** (exceptionality `=` `p²`-divisibility
of a resultant/Parseval quantity). Kubota–Leopoldt `p`-adic `L`-functions interpolate `ζ(1−n,r/k)=
−B_{n,χ}/n` (generalized Bernoulli numbers) via the **same** Hurwitz distribution relations of §3.3.
The plausible bridge: **the exceptional primes `{1217,1249,2113,2273,2657}` are an "irregular-prime"-
type locus for the family's `p`-adic `L`-function** — where a `p`-adic valuation of a generalized-
Bernoulli / Iwasawa invariant jumps (the Siegel-zero analog, which siblings §2.3 already identifies as
the *tractable* half of C1). This is genuinely suggestive because (i) both are `p²`-divisibility
conditions on Bernoulli-like data, and (ii) the distribution relation is the exact shared mechanism.
**But I did not verify a mechanism** — irregular primes govern `p | B_n`, ours is a `p²` condition on a
*different* (resultant/PTE) quantity, and the identification could be a `[PUN]` on "`p`-adic + Bernoulli
+ distribution relation." **Honest status: a real lead for the EXCEPTIONAL-SET handling (not the past-
the-edge max), worth a separate note (`p_adic_exceptional_bridge.md`), NOT a result and NOT load-
bearing here.** It touches object-(a) (exceptional-member-on-average, the Siegel side), not object-(b)
(`max_z` past the edge, the hard side) — so even if real it does not move Lemma X.

---

## 8. Ledger

| # | claim | tag |
|---|---|---|
| 1 | well-factorable def (`Q=Q₁Q₂` ∀, `λ=γ₁*γ₂`, `γ_i` on `[1,Q_i]`); level `4/7>1/2`; linear-sieve weights are well-factorable (Iwaniec) | `[VERIFIED src]` |
| 2 | BFI beats `x^{1/2}` via CRT-factoring the Kloosterman modulus (twisted mult.) + asymmetric completion/dispersion; Weil=pointwise=edge, Kuznetsov(D–I)=averaging=past-edge; Type I completion vs Type II spectral | `[VERIFIED src]` |
| 3 | our object is dispersion-native: `AGG=Σ‖W_σ‖²=PAIRED+S_NP` is the phase-preserving dispersion square (§8); `{𝓖_J}` ARE the Gauss-pairs | `[GROUNDED]` |
| 4 | Type I = low-degree = T4 (owned `[THM]`); Type II = high-degree per-sector Weil error = C1 residual; explicit bilinear form `B(α,β)` written | `[DERIV+GROUNDED]` |
| 5 | (F1) twist index group cyclic prime-power (`ℤ/2^k`, `ℤ/d`) → directly indecomposable, no coprime factorization | `[DERIV]` |
| 6 | (F2) index ≠ modulus: factoring `d` does not factor `F_κ` (sum mod fixed `p`, no twisted-mult. in `d`) — the deeper wall | `[DERIV, OBSTRUCTION]` |
| 7 | additive Hurwitz distribution relation `Σ_jζ(s,(a+j)/k)=k^sζ(s,a)` = the FOLD (filtration `ℤ/2^m↠ℤ/2^{m-1}`, carry-coupled, not a product); foreclosed + wrong index | `[DERIV]` |
| 8 | reopened-room MEASURED NO: `R_inc=AGG/strict=O(1)` `d`-invariant (`3.9–4.6` vs `d²`); restriction proportional (`AGG_S/AGG≈|S|/d`), `R_inc` restriction-invariant; per-sector conductor invariant | `[MEASURED, this session]` |
| 9 | `GSp(4)` Kuznetsov+large sieve EXISTS (2025) but PUN-distance: automorphic/`ℚ` vs sheaf/`𝔽_p`; Katz–Sarnak gives bulk `USp` not tail uniformity | `[VERIFIED src + PUN]` |
| 10 | MISSING LEMMA X = `κ/d`-uniform FKM large sieve for `{𝓖_J}` = the sheaf-side Deshouillers–Iwaniec; `[NOT FOUND]`; identical to `monodromy_layer2 §3.4`/§8 open core (one problem) | `[NOT FOUND / OPEN]` |
| 11 | `p`-adic exceptional-set ↔ Kubota–Leopoldt/irregular-prime bridge: suggestive, touches Siegel/object-(a) only, unverified | `[SPECULATIVE]` |
| 12 | net: (c) well-factorable inadmissible + (b) fixed-syndrome scoped-to-Lemma-X; no partial-C1 proved; **C1 `[OPEN]` unchanged** | `[VERDICT]` |

---

## 9. Reconciliation with the corpus (no contradiction; three sharpenings)

Consistent with and sharpening: **`arithmetic_self_averaging_siblings.md §2.5`** — the "well-factorable
restricted twists past the edge (finer torus-factorization UNTRIED)" lead is now **tried and closed**:
the finer factorization does not exist in the needed (product/twisted-multiplicative) sense, and the
one additive factorization that does exist (the fold) reopens no room (measured). **`monodromy_layer2
§3.4`/§8** — this note re-derives the SAME wall (the `d`-uniform large sieve) from the BFI dispersion
side and locates it precisely as the Type-II sum, confirming §8's "main term free, error is the wall,"
now with the extra fact that *restricting the twists cannot help* because it hits the already-cancelling
outer factor. **`FLAGSHIP_PROOF_LEDGER.md §6/§9`** — the fold-as-reduction foreclosure extends to
fold-as-dispersion-factorization (a second foreclosure of the same handle, different use);
the direct attacks (SDP-3, monodromy Layer-2) remain the standing live leads, and Lemma X is the
Layer-2 core stated in dispersion language. No owned file modified; no commit; **C1 `[OPEN]`
unchanged**; nothing banked as proved. A proof of Lemma X would be an Elliott–Halberstam-strength
theorem past the large-sieve barrier retaining the max — extraordinary, and correctly priced.
