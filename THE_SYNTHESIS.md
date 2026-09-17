# THE SYNTHESIS

**One document for the whole campaign, written to be handed over.** The objects; the dictionary that
reconciles four arcs of vocabulary; the safety half and the attack half; every proved valuation law
in one place; the exact residue; and the do-not-repeat ledger.

> **The prize is not proved.** §9 states what is missing, as a list of standalone propositions.
> §11 says where to start.

**How to read this.** Conventions are `AGENTS.md`'s: `[P]` proved, `[T]` computed exactly (harness
named), `[M]` measured/sampled, `[C]` conjecture, `[D]` derived reading, `[X]` refuted, `[!]` a
hazard. Every claim here is transcribed from a banked section and carries its tag and citation; this
file banks no new mathematics.

**What this file deliberately omits.** The campaign has reset its framing four times in ten days, and
each reset left results *retired, not refuted*. The history of those resets, the retracted statements
themselves, and the audit trail that recovered them live in the round notes and in `STATE.md`, where
the repo convention (nothing deleted, retractions written in place, a later statement wins) applies.
**This file carries only what stands and what is forbidden.** A `[X]` below is therefore always a
*fence* — a route that is dead and must not be re-walked — never a record of an earlier draft.

---

## §0. The object, and the two halves

Fix `n = 2^m`, a field `𝔽 ⊇ μ_n`, the code `𝒞 = RS[𝔽, μ_n, k]`, rate `ρ = k/n`. For agreement level
`k + a`, let `T ⊆ μ_n` be the complement of the agreement set, `t := |T| = n − k − a`.

> **Record polynomial.** `E_T(X) := ∏_{s∈T}(1 + ζ^s X) = Σ_j e_j(T) X^j`.

A line `ℓ = c₁ + γc₂` is **pierced** by `T` when the top `a−1` rows of the syndrome window vanish;
the last row is the **certificate** `γ(T)`, an `𝔽`-linear form in the `e_j(T)`. Write
`Cert_a(ℓ) := {γ(T) : T pierces ℓ}`.

Everything is one map, the **syndrome hash** `H_a : {t-subsets of μ_n} → 𝔽^a`. `ε_mca` *is* its
collision advantage; **safety is structure resistance** (only the expected inputs collide with zero),
**attack is collision resistance on the structured family**.

**`(E0)` `[P]` (NS1001 §6).** `ε_mca(𝒞, 1 − ρ − a/n) = max_ℓ |Cert_a(ℓ)| / |𝔽|`. So the prize is one
functional, and `δ* = 1 − ρ − a*/n` where `a*` is the rung at which `max_ℓ |Cert_a(ℓ)|` crosses
`ε*|𝔽|`. **The prize is information-theoretic — a count, not a hardness** (§46(a)).

### The fold, the section, the depth

Write `n = 2h`. `T` is **fold-injective** (pair-free) when no two elements are antipodal (differ by
`h`). Canonically (§52(a)):

> `T_s = {v + h·s_v : v ∈ V}`, `V ⊂ [0,h)` the **fold**, `s ∈ {0,1}^V` the **section**.

Then `e_j(T_s) = Σ_{S⊂V, |S|=j} (−1)^{⟨s,1_S⟩} ζ^{ΣS} = Ŵ_j(s)` — the Walsh coefficient of the
layer-`j` wave on the cube `{0,1}^V`. So:

> **`(K1)` ⟺ every layer wave has full Walsh support.**

**Ternary normal form** `[P]` (§38(a)): fold-injective sets biject with `ε ∈ {0,±1}^h`; there are `3^h`.
**Depth** `:= ⌊v(e_j(T))/h⌋` at the ramified prime — how many 2-adic layers a record survives.
Normalisation throughout: `v(1−ζ) = 1`, `v(2) = h`, so one **layer** is `h`.

### The two halves and the answer point

> **`(K1)` — the `ℚ̄` keystone.** *Let `T ⊂ ℤ/2^m` be fold-injective. Then `e_j(T) ≠ 0` for every `j`.*
> Equivalently: among ordered pairs `(A,B)` of `j`-subsets of `T`, strictly more satisfy `ΣA = ΣB`
> than `ΣB − ΣA = 2^{m−1}`. Equivalently: **every DFT minor of `ℤ/2^m` with fold-injective rows and
> interval-with-one-gap columns is nonzero — Chebotarev's theorem moved to prime-power order.**

> **`(K2)` = `(C𝔭)` — the modular keystone.** *For the `h = n/2M` antipodal-pair representatives
> `y₁,…,y_h` of `μ_{n/M} ⊂ 𝔽_p`, the relation lattice `L = {v ∈ ℤ^h : Σ v_i y_i ≡ 0 mod p}` satisfies
> `#(L ∩ [−2,2]^h) ≤ ε^{−1}`.* At the prize: `h = 128`, `det L = p ≈ 2^{254.857}`, budget `2^{67}`,
> main term `5^{128}/p ≈ 2^{42.4}`.

> **THEOREM (conditional)** `[P]` *modulo* `(K1)`, `(K2)` (THE_COMPLETE_CHAIN §4). On a smooth domain,
> `δ*_𝒞 = 1 − ρ − a*/n`, `a* = 1 + max{2M = 2^{μ+1} : cen(n/2M, (n−k−2M)/M) > (n/M)·ε*|𝔽|}`,
> **two-sided**: the attack at every rung `< a*` is the two-term line `x^{k+M} + εx^{n−M}`
> (O026 §115(b)), and safety at every rung `≥ a*` follows from `(K1)`.

At `n = 2^{20}`, `ε* = 2^{−128}`, `|𝔽| = r_BLS12-381 ≈ 2^{254.857}` — **the named prime**:

| rate `ρ` | `1/2` | `1/4` | `1/8` | `1/16` |
|---|---|---|---|---|
| `a*` | `8193` | `8193` | `8193` | `4097` |
| **`δ*`** | **`0.4921865`** | **`0.7421865`** | **`0.8671865`** | **`0.9335928`** |
| Johnson `1−√ρ` | `0.2929` | `0.5000` | `0.6464` | `0.7500` |

Every `δ*` sits far above Johnson and within `a*/n ≈ 2^{−7}` of capacity `1 − ρ` — which answers
[ABF26] §1.3's headline question. **The attack half is unconditional over `ℚ̄`** and needs only `(K2)`
at the named prime; **the safety half needs `(K1)`.**

The `(S)`/`(C)` square the chain collapses to:

| | `(S)` which sets pierce | `(C)` how many distinct certificates |
|---|---|---|
| over `ℚ̄` | `(O2ℤ)`: defect count `[P]` §30; structural half open (§99 + `(TOE)`) | `[P]` — Lam–Leung, `3^{N/2}` (§31) |
| over `𝔽_p` | `(O2𝔭)`: the modular residue | `(C𝔭)` = `(K2)`: `#(L ∩ [−2,2]^{128}) ≤ 2^{67}` |

Attack `=` `(S)+(C)` for one explicit line (`(E1)`, closed form); safety `=` `(S)+(C)` for every line
(`(E3)`); `(E2)`/`(E4)` are the bottom row.

---

## §1. The dictionary — one fact, four arcs

*Each row is one mathematical fact under every name the campaign has given it. Where an arc has no
entry, the fact had no name there. **The NS form governs** where two conflict; the earlier form is not
thereby refuted and may carry content the later one dropped.*

| arc | dates | framing | live ledger |
|---|---|---|---|
| **ORCH / V2 / pre-S** | 07-18 → 08-28 | submask functionals, the valuation ladder, "pair-free", "the Keystone" | `notes/ORCH_*.md`, `notes/HANDOFF_ONE_VALUATION_20260828.md` |
| **S-series** | 08-30 → 09-01 | Crystalline / TIV at the ramified prime; `(MK)`, mass quantization, phase sets | `SAFETY.md`, `SAFETY_2ADIC.md`, `SAFETY_CHAIN.md`, `CRYSTALLINE.md` |
| **O lane (O001 → O026)** | 08-31 → 09-06 | the Boolean chart (ANF, the up-set transform, the digit tower), then twist / pencil / census / the layer theorem | `THE_BOOLEAN_CHART.md` (canonical), `PRIZE_GRAPH.md` |
| **NS1001 → NS1004** | 09-06 → 09-08 | block rigidity / butterfly / the spectral gap / the odd-prime face | `THE_COMPLETE_CHAIN.md` |

| the fact | ORCH / S-series | O lane | NS1001–1004 | outside name |
|---|---|---|---|---|
| the non-vanishing keystone | "K1 Prouhet rigidity"; the exit theorem `O1` | §99 non-lacunarity | **`(K1)`**, reduced to `(K1′)` §37 | Chebotarev at prime-power order; Matolcsi–Szűcs / Tao's uncertainty principle on the fold-injective locus |
| **the valuation of a record** | the **submask inversion theorem**: `v(σ₁) = min{m : N_m(S) = 1}`, `N_m := #{q ∈ S : m ⊆_bits q} mod 2` (ORCH) | the **escape-digit law** §16: `v_π = min_k(k + h·v₂(a_k))` | the π-basis rule, general `j` and general `p^m`: `v = min_k(d·v_p(c_k)+k)`, `d = φ(p^m)` | — |
| depth = lowest surviving Möbius coefficient | — | the **depth theorem** §2: `[Z^j]f = ⊕_{i⊇j} f_i` (Lucas), `v(f) = min{j : up-set parity odd}` | §54's digit formula `d_m = #{S : m ⊆_bits ΣS} mod 2`; shallow law `v = min{m : d_m = 1}` | — |
| the address ultrametric | S111 | §2: `1 + y^d = (1+y^{odd})^{2^{v₂d}}` ⟹ `v(1+y^d) = 2^{v₂(d)}` | the ingredient `v(1−ζ^a) = 2^{v₂(a)}`, generalized to `p^{v_p(a)}` | — |
| **why no mod-2 argument alone decides the keystone** | — | §2: the Hadamard butterfly is `(1 1; 1 1) mod 2` — **rank 1**; Maschke fails, the character basis collapses, only the unitriangular `M = (1 0; 1 1)` survives: *ANF is the QFT of characteristic two* | §29(e): 4 fold-injective counterexamples at `n = 16`, 564 at `n = 32` | — |
| **TIV** — record-silence at the deployed prime (rung 3) | "safety is TIV at the ramified prime" (S028) — one integer vector, `4∣·` vs `p∣·` | TIV / cleanness of `(p, ζ₂₅₆−g)`, `O3`; the `5/64` bound §100 | (no NS name — **not re-derived**) | — |
| **`(C𝔭)`** — certificate collisions at rung `8193` | — | the census residue | `(C𝔭)` = `(K2)` §59 | ideal-SVP / box count in `𝔭` |
| the prime ideal the named prime lives in | — | `𝔭 = (p, ζ−g)` in the power basis, `λ₁² ≥ p^{2/L}` (§104; "R404's weight floor" earlier still) | the same ideal, energy floor `Σv_i² ≥ p^{2/h}` §59 | — |
| the **section** — a genuine false friend | a **full residue class** ("the evens"); the section-word lemma needs *completeness* to pin depth (S151) | — | an **arbitrary perturbing subset** `s ⊂ V` with `T_s = (V∖s)∪(s+h)`; §53's ladder and `L_V` are about *partial* sections | — |
| the pair-free condition | phase set / "no antipodal pair" | pair-freeness | **fold-injectivity** | half-system of `μ_n` (§48) |
| the record | the crystal's coefficient vector | locator coefficient `e_j` | `e_j(T)` | elementary symmetric function of `ζ^s` |
| the fold-tower step | the octave / "one conductor down" | the fold `T ↦ 2T`; §4's Boolean fold identity + **level-below criterion** | the **butterfly split** `E_T = E_S·E_U(ζ·)` §37 (parity, not squaring — inherits pair-freeness) | Cooley–Tukey radix-2 |
| layer 2 = layer 1 one conductor up | — | — | the **Frobenius tower** §54, at every prime (NS1004 §8) | Coleman's norm operator at `p = 2` |
| the structure theorem | — | Theorem A (mechanism, characteristic-free) | **the spectral gap / shell closure theorem** §65 | Lam–Leung + the fold |
| **pair-freeness at every depth** | — | §7: a class mod `2^t` holds `2^{κ+1−t}` points in `2^{κ−t}` pairs, so every depth-`t` class count is `≤ 2^{κ−t}` | — (unused) | — |
| the ultrametric energy | S097's "2-adic clustering" | §3: `Δ(S) = Σ_{i<j}2^{v₂(a_i−a_j)} = v(∏(y^{a_i}+y^{a_j}))`, closed form; a complete invariant of the isometry orbit §13 | — | — |
| the monovariant safety needs | mass quantization: mass `≡ 2 mod 4` (S142); **ORCH Thm 41's mod-4 odd-index dichotomy** | the cocycle ratio §16 (O026 §39) | **`(KS)`** §42(g) | — |
| **bounded depth** | ORCH **Cor 35.1**: `v(σ₁) ≤ u/2 − 1` or `σ₁ = 0`; V2 **Thm V**: `v₂(d₁(A)) ≤ n/2 − 1` | the **born bound** §16: `d* ≤ 5` on every mixed member, uniformly in the conductor | `(Θ1)` / `(K1⁺⁺)`: depth `≤ 2`, values in `[2h, 5h/2−6]` | — |
| the count | census | census / `cen(h,s)` | `(C)`, `3^{N/2}` §31 | Lam–Leung, vanishing sums of roots of unity |
| the effectivity statement | — | the **layer theorem** §161 | (not re-derived) | — |
| the deployed-scale rigidity | — | — | **block rigidity**, affine branch §24 (NS1002) | — |

---

## §2. The spine — the spectral gap theorem on a cyclic 2-group

**NS1003 §65** `[P]` `[T]` (`d0417d2`). *The generalized structural fact behind the
characteristic-zero safety half. Proved in five lines.*

> For `f : ℤ/2^m → ℚ`, `n = 2^m`, `f̂(i) = Σ_t f(t) ζ^{it}`:
>
> **(i) Shell closure.** `f̂(i) = 0 ⟹ f̂(bi) = 0` for every odd `b`. The zero set of `f̂` is a union of
> **2-adic shells** `{i : v₂(i) = s}`.
>
> **(ii) The gap theorem.** If `f̂` vanishes on `a` consecutive nonzero frequencies **anywhere**, then
> `f` is periodic with period `n/2^{⌊log₂a⌋}` — and with period `n/2^{⌊log₂a⌋+1}` when the window
> contains a multiple of `2^{⌊log₂a⌋}` of exact valuation, as the top window `[1,a]` does.

**Proof.** `f` is `ℚ`-valued, so for `b` odd, `σ_b(f̂(i)) = Σ_t f(t)σ_b(ζ)^{it} = f̂(bi)`: zeros are
Galois-conjugate to zeros at every odd multiple, which is (i). A window of `a` consecutive integers
contains two consecutive multiples of `2^s` whenever `2^{s+1} ≤ a`, one of exact valuation `s`; by (i)
every shell `s ≤ ⌊log₂a⌋ − 1` vanishes, so `f̂` is supported on multiples of `M' = 2^{⌊log₂a⌋}` (or
`2M'`), i.e. `f(t) = f(t + n/M')`. ∎

**Scope.** Theorem A is the special case `f = 1_A` on the top window. The theorem holds **for every
rational weight and every window**, and it is *the whole characteristic-zero structure theorem of the
moment-map line at every rung and conductor*: pierced at `a` ⟹ cosets of `μ_{2^{⌊log₂a⌋+1}}`.
Equivalently, Lam–Leung plus the fold.

**Verification** `[T]`: all `65 536` 0/1 functions at `n = 16`, every window; ternary samples at 16 and
0/1 samples at 32. `experiments/ns1003ai_gap_theorem.py`.

### What the spine does not carry — stated exactly

1. **General lines need `(TOE)`.** For a general line the piercing condition is non-lacunarity of
   `E_S(X)H(X)`, not a spectral gap of an *indicator*, because the error **values** enter and are not
   Galois-invariant. The natural mechanism is the leading term of Toeplitz minors: at `n = 16`, over
   pair-free `S` with `|S| ≤ 6`, **no minor vanishes**, and the leading-term mechanism decides every
   one of the `62 704` unique-minimum cases — but is **silent on ties**, which are `5%`, `33%`, `56%`
   at minor sizes `2, 3, 4`. *The tie locus grows with the minor.* That is the keystone's difficulty
   in Toeplitz form.
2. **The tie wall, now seen three times.** Three exact identities in the corpus have the same failure
   mode: their minimal terms cancel in pairs, so the leading-term mechanism is silent exactly where it
   is needed — §74 (the Frobenius convolution: *"the second layer is cancellation, not a leading
   term"*), §77(g), and §80's decimation merge (which decides only `62.5 → 33.6%` of windows from
   `h = 8` to `128`, the undecided pairs being structural). The Toeplitz tie locus of item 1 is the same
   phenomenon in a fourth costume. **Any new exact identity should be tested for tie-cancellation
   before it is built on.**
3. **At the named prime the mechanism moves the zero.** Shell closure is Galois. Over `𝔽_p` there is no
   Galois over the prime field, and `f̂(i) ≡ 0 mod 𝔭` propagates only to `f̂(bi) ≡ 0 mod σ_b^{−1}𝔭` —
   **a different prime above `p`**. Propagation to the *same* prime would need `p ∣ N(f̂(i))`: the
   resultant wall. So the spine "supports safety completely over `ℚ̄`, at every rung and conductor, and
   supports it at the named prime only through the effective floors of §59 and the certificates of §62."

**This is the honest shape of the whole thing.** The elegant generalized structural fact is real and it
is a theorem. It covers characteristic zero. It does not cover general lines without `(TOE)`, and it
does not descend to the named prime at all.

---

## §3. What the spine yields at once

| consequence | statement | tag |
|---|---|---|
| Theorem A | `f = 1_A`, top window: piercing at `a` forces `A` to be a union of cosets of `μ_{2^{⌊log₂a⌋+1}}` | `[P]` §65 |
| **safety(1)** | `e₁(T) ≠ 0` for every fold-injective `T`, one line, uniform in `n` (span criterion on the extreme `±1` coefficients) | `[P]` §38 |
| **safety(2)** | `e₂(T) ≠ 0`, five lines, every conductor, from `Σ_u|σ_u(e_j)|² = (n/2)(R_j − R'_j)` — so **§99 ⟺ `R_j > R'_j`** | `[P]` §32 |
| **safety(3)** | `e₃(T) ≠ 0` for every `h = 2^m ≥ 4` and every pair-free `T`, unconditional | `[P]` O026 §79(c), transferred §39 |
| no short gap | pair-free `T`, `|T| ≥ 2`: **no gap of any length at index 1 or 2** | `[P]` §34 |
| gap localisation | Turán: `k ≲ g²`; at the prize a silent run cannot begin before index `544` nor end after `515 551`; window `544 ≤ g ≲ 718` | `[P]` §34 |
| gap ⟹ rigidity | once the gap and its mirror meet, `E_T = G + ωX^{k−g}G^*` and `T` is one full fibre of `ρ = X^{k−g}G^*/G` | `[P]` §35 |
| **safety(j) is finite** | `e_j(T) = 0 ⟹ |T| ≤ C_j ≈ binom(j,2)^{j/2}` — safety(`j`) is a **finite verification for every fixed `j`**, non-vacuous at prize scale to `j ≤ 7` | `[P]` §39–40 |
| safety(4), reduced | `e₄(T) = 0 ⟹ |T| ≤ 57`; `binom(k,4)` even leaves **26 masses**; `(3,6)`/`(6,3)` killed by duality; `k = 9` killed by the parity of the Galois energy → **25 masses remain** | `[P]`+`[C]` §40, §41, §45, §47 |
| `(K1)` at small conductor | `(K1)` holds for **every conductor `n ≤ 32`**, from two section-free rungs | `[P]` §53 |

**Why it stops at `j = 3` in the literature, explained** `[P]` §39: the mass bound `C_j` is what makes
each fixed `j` finite, and it grows fast enough that `j = 3` is the last hand-checkable rung.

---

## §4. The descent to the fold

*The machinery that turns the spine into an induction.*

**§37 The butterfly split** `[P]`. `E_T(X) = E_S(X)·E_U(ζX)` with `S := T_e/2`,
`U := (T_o − 1)/2 ⊂ ℤ/(n/2)` — the **parity** split, not the squaring fold `T ↦ 2T`. **Fold-injectivity
is inherited exactly.** So `(K1)` has a stable induction, and reduces to one convolution lemma `(K1′)`.

**§38 `(K1′)`** `[P]`. `e_j(T) = 0 ⟺ Φ_N ∣ F` and `Φ_N ∣ G` in the **domain** `ℤ[ξ]`, `F` with
`⌊j/2⌋+1` terms, `G` with `⌈j/2⌉`, each summand nonzero. `j ≤ 2` is free; `j = 3` is the first case
with two terms in both.

**§42 The double butterfly, and why one level can never suffice** `[P]`.
`E_T(X) = ∏_{c<D} E_{V_c}(ζ^c X)`, `D = 2^d`, mass conserved exactly, every part fold-injective. The
depth-`d` system is a `ξ^{−1}`-twisted **Hankel** system whose **symbol is the record itself**,
`S(ζ) = e₁(T)`, nonzero for fold-injective `T` at `n ≥ D²`. Hence `H` is **invertible** and
`x = −H^{−1}(R + Δe₀)`:

> **The vanishing is transported, never destroyed.** Safety cannot be proved by an inconsistency at one
> level. It needs a **descent with a monovariant** — that is `(KS)`.

**§53 The section ladder** `[P]` `[T]`. `e_j(T_s) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R)`. Rung `r` is
a degree-`r` condition on `1_s` over `𝔽₂`, and **rung 1 (mod 4) is `𝔽₂`-linear**. `(K1)` at `n ≤ 32`
follows from two section-free rungs.

**§54 The Frobenius tower** `[P]`. `e_j^{(n)}(T) = e_j^{(2n)}(T̃)² + 2(−1)^j Σ_{i<j}(−1)^i e_i e_{2j−i}`
— **layer 2 at conductor `n` is layer 1 at `2n`** for the same integer set. Literally **Coleman's norm
operator at `p = 2`**, confirmed letter-for-letter against Coates–Sujatha Def. 2.2.1 / Prop. 2.2.3.

**§55–56 The carry law, the half-arc identity, the integer form** `[P]` `[T]`. In `𝔽₂[ℤ/h]`,
`4 ∣ e_j(T) ⟺` deep and `w ≡ u^{h/2}ρ`. Antipodally closed sets **satisfy** the half-arc identity;
fold-injective sets never do at `n ≤ 32` — **but one does at `n = 64`**. Integer form:
`z^h ≡ 2(1+z^{h/2}) mod 4`; `e_j(T) ≡ Σ_{m<h}C_m z^m mod 4`,
`C_m = D_m + 2D_{h+m} + 2[m ≥ h/2]D_{m+h/2}`, `D_m = Σ_{|S|=j}binom(ΣS,m)`. **The most elementary form
of `(K1)`.** (The `D_m` are Hasse derivatives at 1; the Hasse–Schmidt Leibniz rule applies at every
prime and is the tool for systematising these expansions.)

**§63–§64 The depth-2 sections are a linear subspace** `[P]` `[T]`. By §53 mod 4, once `4 ∣ e_j(V)`,
`4 ∣ e_j(T_s) ⟺ Σ_{v∈s}w̄_v = 0` in `𝔽₂[z]/(z^h)` — **`𝔽₂`-linear**, so the depth-2 sections are
`ker L_V`; for the rigid fold `rank L_V = h/8 + 2` (`6, 10, 18` at `h = 32, 64, 128`). The section map
splits exactly into a **shallow** term `g_N(v)` and a **deep** term `D(v)` vanishing on every even `v`;
`4 ∣ v ⟹ g_N(v) = 0`, and for `v ≡ 2 mod 4`, `g_N(v) = ∏_k(1+u^{4·2^k}) = z^{h−4}`, so
**`w̄_v = z^{h−4}(1+z²)`** exactly.

**§67 All four kernel laws are theorems** `[P]` `[T]`. From shift invariance of `H` and the
consecutive-layer identity `(1 + u^vX)E_{V∖v}(X) = E_H(X)/((1+X)(1+u^{h/2}X))`: ground state
`ē_l(H) ∈ z^{h−2^{v₂(l)}}A`; **reflection** `w̄_v + w̄_{−v} = 0`; **pairing**
`w̄_a + w̄_{h/2−a} = z^{h−2}(1+z)` for odd `a`; `rank L_V ≤ h/8 + 2`. Plus, for **every** fold, the
**full-section identity**:

> `ē_j(T) ≡ h_j(W) mod z^{h/2}`, `W` the fold's complement — **depth `≥ 1` depends on the fold alone**,
> not the section.

**§68 The two-point depth-1 law** `[P]` `[T]`. For `V = ℤ/h∖{a,b}`, `e = v₂(a−b)`, `b = v₂(j+1)`, `h ≥ 8`:

> **`2 ∣ e_j(T) ⟺ v₂(j+1) + v₂(a−b) ≥ log₂h + 1`**, with exact shadow order otherwise
> (`2^e(2^b−1)` if `e+b < log₂h`; `h − 2^e` if `e+b = log₂h`).

The antipodal coset is the **unique** pair with the lowest threshold — *the structural reason the rigid
family is the worst case.* **The ties that block the general Toeplitz argument are here resolved**, by
parity of their count among the odd indices.

**§69 The depth-2 locus is an exact finite test** `[T]`. Whether some section over `V` reaches depth 2
on layer `j` is `τ_{V,j} := (e_j(V)/2) mod 2 ∈ im L_V` — one vector against one subspace, decidable for
every section at once.

**§70 Divided differences and the Taylor form** `[P]` `[T]`. Partial fractions make **every record with
`w` removed points a divided difference of unit one-point records**: `e_j(T) = Σ_w c_w e_j(S∖γ_w)`, with
`e_j(S∖γ) = p_j(γ)` a polynomial in the removed root. For two points this gives a Taylor form with
Hasse derivatives, `e_j(T) = Σ_{k≥1}D^k q(α)(απ)^{k−1}` in `π = ζ^{−d} − 1`, hence

> **`v(e_j(T)) = v(q(α) − q(β)) − 2^{v₂ d}`.**

**§78 The row rung** `[P]` `[T]`. The DFT-minor form is row/column symmetric, and the row side is
Chebotarev's own mechanism: `det F_n[S,M] = a_δ(ζ^M)·s_{λ_S}(ζ^M)` with
`s_{λ_S}(ζ^M) ≡ ∏_{s<s'}(s'−s)/∏_{k<k'}(k'−k) mod 𝔭`. A set whose **2-adic difference profile equals an
interval's** is **full-spark in `𝔽_{2^k}`**, with `v(det F_n[S,M]) = Σ_{μ<μ'}2^{v₂(μ'−μ)}` **exactly**
(87 648 minors by Bareiss over `ℤ[ζ]`, 17 596 Toeplitz windows). Every full section and every
odd-step-AP fold has the profile, so:

> **`(K1)` and `(TOE)` close at `|U| = 128` at conductor `256`** — where §77's column rung was empty —
> **and on the AP-fold family at every size**, with closed-form valuations (`v(e_j) = h − 2^{v₂j}` on
> full sections).

**§79 The row rung in occupancy form — a proved ceiling on a family** `[P]` `[T]`.
`pr(X) = Σ_tΣ_c binom(n_c^{(t)},2)`, so §78's interval-profile condition is exactly *"the fold is
**2-adically balanced** at every level"*; `v₂(dim λ_S)` is the total imbalance; and a fold is balanced
iff its complement in `ℤ/h` is (so `|U| ≥ h−1` is always closed, `|U| = h−2` iff the missing pair has
odd difference). Every record of a balanced fold has the carry valuation
`v_𝔭([m choose t]_ζ) = Σ_{carries}2^{a−1} ≤ h − 1`, hence

> **balanced folds have depth `0` on every record — all depth-`≥1` phenomena live on unbalanced folds.**

The one-move recursion `e_t(S) = e_t(S') − (ζ^{s''}−ζ^s)e_{t−1}(S∖s)` decides every window of a set one
move from balanced when two balanced completions sit at distinct 2-adic distances (640 of the 2 640
unbalanced pair-free sets at `n = 16`). The remaining difficulty is the `2^m` sign vectors of an
unbalanced fold.

**§80 The decimation merge** `[P]` `[T]` `[M]`. `E_S(X) = E_{S_0'}(X)E_{S_1'}(ζ_nX)` with both sub-folds
pair-free at conductor `h`, so `e_t(S) = Ev + ζ_n Od` vanishes iff both convolution parts do. With
balanced sub-folds every term has a carry valuation and an **odd number of minimal terms decides
`v(e_t(S))` exactly** (1 358 windows, no mismatch) — but the criterion decides only `62.5 → 33.6%` of
windows from `h = 8` to `128`, and the undecided pairs are structural (`(1,1)`, `(1,2^a−1)`, `(2,2)`, …).

**§81 The digits of every DFT minor** `[P]` `[T]` `[M]`. Lascoux on the row side plus Lucas: for every
`r ≤ h`, every `S` and every column set `M`,

> **`s_{λ_S}(ζ^M) ≡ Σ_{|μ|<r} Z_μ(S)·s_μ(c_M) (mod 𝔭^r)`**, `Z_μ(S) = det_{𝔽₂}([e ⊆ s])_{s∈S, e∈μ+δ}`,
> `c_μ = ζ^μ − 1`.

`Z_μ(S)` are the submask-matrix minors — the **Plücker coordinates of the down-set span of `S`** — and
`s_μ(c_M)` the displaced Schur functions of the window. Mod 2, the depth-1 structure of every minor is
**`𝔽₂`-linear in `Z(S)` with window-only coefficients**; balanced folds' unit digit strings are explicit
(first digit `Z_{(1)}(S)(Σ_M μ mod 2)(ζ−1)`). 3 974 congruences by exact Bareiss.

> **The keystone `(TOE⁺⁺)` is now a bounded-depth statement on explicit digit strings.** That is the
> object to prove on.

**NS1004 §1 The complement expansion (CE)** `[P]` `[T]`. `e_j(S∖{γ₁…γ_w}) = Σ_{i≤j}(−1)^{j−i}e_i(S)h_{j−i}(γ)`.
Reproduces §57 at `w = 0` and §68 at `w = 2` (129 024 records at `h = 64`, zero mismatches).

**NS1004 §2 The period law (PL)** `[P]` `[T]`. `h_{m+P} = λ·h_m` with `P = n/2^e`, `e = min_{i<k}v₂(s_i−s_k)`
— two lines (all `s_i` congruent mod `2^e`, so `γ_i^P = λ` for every `i`); 182 944 instances.

---

## §5. The finite-field form, and why the prize's own field is the trivial case

**NS1003 §66** `[P]` `[T]`. Let `μ_n ⊂ 𝔽_{p^f}^×`, `f = ord_n(p)`, `f₀ : ℤ/n → 𝔽_p`.

> **(i) Frobenius closure.** `f̂₀(i) = 0 ⟹ f̂₀(pi) = 0`; the zero set is a union of `⟨p⟩`-orbits.
> **(ii) Shell theorem.** With `e(p) = min{e ≤ m : 1 + 2^eℤ/n ⊆ ⟨p⟩}` (`= v₂(p−1)` for `p ≡ 1 mod 4`,
> `= v₂(p+1)+1` for `p ≡ 3 mod 4`, capped at `m`), a gap of `a` frequencies closes every shell with
> **`2^{s+e(p)} ≤ a`** — and this is **sharp**. The field loses exactly `e(p) − 1` levels of the fold
> tower on a generic window, `e(p)` on the top window.
> **(iii) The classes that lose everything.** `e(p) = m ⟺ p ≡ 1, −1, n/2 − 1 (mod n)` — **the
> NTT-friendly and circle-friendly primes.**

At the prize's field `⟨p⟩ = 1`: *the mechanism is not weak, it is identically trivial.* A symmetry proof
of even one level at rung `2^{13}` would need the code in `𝔽_{p^{128}}`. **The smooth domain in the
prime field is the negation of the only symmetry a finite field has** — which is precisely why the
named prime admits only the norm (ineffective at conductor `n`) or a finite certificate.

---

## §6. The named prime

**§59 `(C𝔭)` is an ideal-lattice count** `[P]` `[T]`. `det L = p` forces the `y_i` to be a half-system,
so the monomials are the power basis up to signs and the box maps onto itself:

> **`L = 𝔭 = (p, ζ − g)`**, the prime ideal of `ℤ[ζ_{2h}]` in the power basis, `N(𝔭) = p`.

`2h ∣ p−1` ⟹ `p` splits completely, `Gal` is simply transitive on the `h` primes and preserves the box,
so **all `h` box-counts are equal**.

> **Energy floor** `[P]`: `p = N(𝔭) ∣ N(α) ≠ 0` and `|N(α)| ≤ ‖v‖₂^h` (resultant–Mahler + Landau) give
> **`Σ v_i² ≥ p^{2/h}`** — at the prize `≥ 16`, attained. It certifies `2^{78.6}` box vectors as
> non-relations, more than the whole `2^{67}` budget.

*Priority:* this bound is **O026 §104**'s (`e8c16857`), which identifies the same ideal in the power
basis and proves `λ₁(Λ)² ≥ p^{2/L}` by Minkowski/AM–GM, `p^{2/L} = 16` for every field at the arena
`L = ½log₂p`; `THE_PROOF.md` credits it further back as "R404's weight floor". §59's own additions are
the Galois-transitivity argument and the two exactly priced-out routes below.

Lying in `k` primes needs `p^{2k/h}`, so `k = 3` is impossible and `T = hA − B` exactly.

**Two whole classes of argument priced out, with exact deficits** `[P]`:
- **packing/Minkowski**: needs `λ₁ ≥ 103.5`, Minkowski gives `≤ 44.98` — fails by `2^{61.6}`, **for
  every prime of this size**;
- **absolute values**: `(𝔼|D|)^h = 1.6422^{128} = 2^{91.6}` against `2^{67}` — overshoot `2^{24.6}`.

> **`(C𝔭)` is a phase-cancellation statement, not a size statement.**

**O026 §106, unexploited** `[P as marked]`. For **every deployed field**, the safety obligation at the
unramified place is exactly *"no ternary vector in `𝔭 = (p, ζ−g)`"*, and Minkowski certifies it iff
`p > L^{L/2}` — never at the answer rung (`L = ½log₂p`) but at rank `64` for 256-bit fields, `16` for
Goldilocks, `8` for BabyBear. Hence **correlated agreement holds unconditionally one rank-bracket below
`δ*`**, at `δ' = 1 − ρ − a'/n` with `a' = 8193 / 32769 / 65537`, **beyond Johnson in every menu row**,
leaving the band `(δ', δ*)` — width `a*/n ≈ 3.9 × 10⁻³` — conditional on per-prime dissociativity.

**§60–§61 The certificate** `[P]` `[T]`. The certificate coordinates are forced; the only freedom is the
subfamily on which injectivity is claimed, and injectivity mod `p` is exactly `L_I ∩ [−2,2]^I = {0}`.
The sign condition costs a factor **2**:

> **the finite certificate is `λ₁(L_I) > 18.11` in dimension 82** (Gaussian `18.89`, ratio `1.043`),
> the admissible family having `2^{127.97} ≥ 2^{126.857}` members.

**§62 The certified radii** `[T]` `[C]`. Exact unpruned enumeration on BKZ-40 bases **certifies
`λ₁(L_I) > 12`** at `p = r_BLS12-381` for `I = [0,82)` and two random 82-subsets, reproducibly. Effective
content: **no two admissible certificates differing in at most 36 of the 82 coordinates collide mod `p`**
— 9× beyond the energy floor. Cost grows as `R^{22}`: radius 14 ≈ 1 h, 16 ≈ 1 d, the full `18.11` ≈ two
weeks of one core (a BKZ-60+ basis cuts that by orders of magnitude); expected to hold with probability
≈ `1 − 2^{−9}`.

**The `√p` coincidence** `[D]` §60: the budget is `p^{0.498}` and a `√p`-family has difference radius
equal to `λ₁^{GH}` to three decimals — **emptiness and counting cross over exactly at the prize.** That
is why the named prime is hard.

---

## §7. The attack half

**Unconditional over `ℚ̄`, closed form, all four rates, no enumeration anywhere** `[P]` `[T]` §31.

The certificate of the extremal line is a **subset sum of roots of unity**, so every census is a
distinct-subset-sums count, which **Lam–Leung** evaluates in closed form: `3^{N/2}`, and
`cen(h,s) = Σ_{u≥d, u≡d (2)}binom(h,u)2^{h−u}` under the rate's size constraint. Hence `(E1)` needs no
enumeration; the answer point is closed form at `ρ = 1/2, 1/4, 1/8, 1/16`; the attack at every rung
`< a*` is the explicit two-term line `x^{k+M} + εx^{n−M}` (O026 §115(b)); and **the named prime enters
the attack only through `(C𝔭)`.**

Supporting: the defect count `q + L ≤ M − 1` `[P]` §30, sharp; block rigidity's affine branch **proved
at the prize's own parameters** (`n = 2^{20}`, `M = 2^{13}`) with no fold tower and no 2-adic input
`[P]` NS1002 §24; and the master congruence / star identity, which **removed the Poonen–Rubinstein
citation** the earlier chain depended on `[P]` NS1002 §21.

---

## §8. The valuation toolkit

*Every proved law about `v(e_j(T))` in the corpus, in one place. This is what a new attempt on the
safety half has to work with. Several of these were derived independently in two or three arcs; the
citations below are to the earliest banked form.*

### 8.1 How to compute a valuation

> **The escape-digit law** `[P]` (O026 §38 / `THE_BOOLEAN_CHART.md` §16; corpus `M.escape_digit_law`).
> In `ℤ[x]/(x^h+1)` with `w = x−1`, `e₃(T) = Σ_k a_k w^k` has `v_π = min_k(k + h·v₂(a_k))`; and
> `w^h ≡ 2(1+w^{h/2}) mod 4`, `a_k ≡ m_k + 2m_{k+h}`.
>
> **General form** (NS1004 §§1, 7): in `ℤ[x]/Φ_{p^m}`, write `α` in the π-basis, `π = 1−ζ`. The values
> `d·v_p(c_k) + k`, `d = φ(p^m)`, are pairwise distinct mod `d`, so there are **no ties** and
> `v(α) = min_k(d·v_p(c_k) + k)` **exactly** — every `j`, every prime power.

> **The depth theorem** `[T]` (`THE_BOOLEAN_CHART.md` §2). In `𝔽₂[Z]/(Z^N)`, `[Z^j]f = Σ_i f_i binom(i,j) = ⊕_{i⊇j}f_i`
> by Lucas, so `v(f) = min{j : the up-set parity of j is odd}`. **Depth is the index of the lowest
> surviving Möbius coefficient.** NS1003 §54's digit formula `d_m = #{S : |S| = j, m ⊆_bits ΣS} mod 2`
> with `v(e_j(T)) = min{m < h : d_m = 1}` is its `e_j` instance.

> **The parity criterion `(P1)`** `[P]` `[T]` (NS1004 §4). `v(x) = v₀` ⟺ the number of **minimal terms**
> of the (CE) expansion is **odd** — because the residue field is `𝔽₂`, so every unit is `≡ 1` and the
> leading digit is a count mod 2. 163 140 ground-state + 8 300 sectioned records, both directions, zero
> violations. Same principle as the depth theorem, different expansion; neither derives the other.
> **`(P1)` does not iterate**: the second order mixes a level-1 term with a level-`h` term (because
> `v(2) = h`), so beyond the first digit the sum has carries.

> **The address ultrametric** `[P]`: `v(1 − ζ^a) = 2^{v₂(a)}`, generalized to `p^{v_p(a)}` at every prime
> (NS1004 §7).

### 8.2 Exact values

> **The ground-state law, every prime** `[P]` `[T]` (NS1003 §57 at `p = 2`; NS1004 §7 in general).
> For `H = [0,q)`, `q = p^{m−1}`, `0 < l < q`: **`v(e_l(H)) = q − p^{v_p(l)}`**, by the `q`-binomial
> theorem plus `v(1−ζ^a) = p^{v_p(a)}`. Verified at 11 conductors over `p = 2,3,5,7,11,13`; at `p = 2`
> this is `h − 2^{v₂(l)}`. `[M]` it holds for **every full section**, not just `H` — strictly stronger
> than §67's `v(e_i(S)) ≥ h/2`.

> **The telescoping identity, every prime** `[P]` (NS1004 §7). With `ω = ζ^q` of order `p`,
> `∏_{i<p}E_S(ω^iX) = 1 − (−1)^{p^m}X^{p^m}` for every full section `S`. At `p = 2` this is
> `E_S(X)E_S(−X) = 1 − X^n`.

> **The Frobenius tower, every prime** `[P]` `[T]` (NS1004 §8). `e_k(T)^p ≡ (−1)^k h_k(W^p) (mod p)`,
> `W^p = {γ^p : γ ∈ W}` — by shift-invariance of the index tuple under the cyclic action. It **iterates**
> (`h_k(V)^p ≡ ±h_k(V^p)`), so every level reduces to the next one down, to conductor `p`. Exact
> recursion: `v(e_k(T)) = v'(h_k(W^p))` whenever `v'(h_k(W^p)) < d/p` (1752 records, zero mismatches).

> **The `Q`-law** `[T]` (`STATE.md` §58; verified NS1004 §11). Split `e_j = P + ζQ` along
> `ℤ[ζ] = ℤ[ξ] ⊕ ζℤ[ξ]`, `ξ = ζ²`. For every odd `j`, with `b = v₂(j+1)`:
> **`v(ζQ_j) = h + 2^{b+1} − 6 + (h/2)·[j = h/2−1]`** — 56 instances over every odd `j` at `h ≤ 64`,
> and at the middle layer at seven conductors `h = 8…512`, where it reads exactly `5h/2 − 6`. The
> `(j+1)/2` odd-`l` terms each have valuation `h − 2`, and the sum is **deeper than its terms by exactly
> `2^{b+1} − 4` digits**.

> **The growth law** `[P]` `[M]` (NS1003 §58). On the rigid family `T_h = [0,h)∖{0,h/2}` at `j = h/2 − 1`,
> using the self-similarity `T_h = 2T_{h/2} ⊔ (2[0,h/2)+1)`:
> **`M(h) = min(h/2 + 2M(h/2), 5h/2 − 6)`, `M(4) = 2`; `M = 2, 8, 24, 64, 154, 314, 634, 1274` at
> `h = 4…512`; `M(h) = 5h/2 − 6` for `h ≥ 64`. The depth saturates at 2.** Structurally this is
> `M(h) = min(v(P), v(ζQ))` with the crossover at `h = 64`:
>
> | `h` | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
> |---|---|---|---|---|---|---|---|
> | `M(h)` | 8 | 24 | 64 | **154** | **314** | **634** | **1274** |
> | `v(P)` | 8 | 24 | 64 | 160 | 384 | 872 | 1768 |
> | `v(ζQ) = 5h/2−6` | 14 | 34 | 74 | **154** | **314** | **634** | **1274** |
>
> **The `Q` branch is an exact closed form; the `P` branch grows superlinearly and is overtaken.** So
> depth saturates *because one branch is exact*, not because cancellation runs out. `5h/2 − 6 < 3h` is
> what makes a ceiling argument possible at all.

> **The extremal family, explained** `[P]` (NS1004 §9). For `W = {0, h/2}` the squares are
> `W² = {1, −1}`, so `h_k(W²) = [k even]` — zero at **every odd `k`**, and the middle layer `k = h/2−1`
> is always odd. The `h`-term vanishes identically there, `e_k(T)² = −2Z`, and `v(e_k) = (h+v(Z))/2`,
> giving `8, 24, 64, 154 = 5h/2 − 6`. **The antipodal coset is extremal because `−1` has order 2.** At
> odd `p` the removed pair's ratio has order `p^r` and the `h`-term dies only on a `1/p^r` fraction of
> layers — the same `p = 2` accident that §57's law and the Frobenius tower each produce independently.

### 8.3 Ceilings — the only upper bounds in the corpus

> **`(T4)` at `j = 1`, proved** `[P]` `[M]` (`notes/ORCH_the_submask_inversion.md`, 2026-08-11; their
> `u = n = 2h`, `λ = 1−ζ`, `v(2) = h` — our normalisation). With `N_m(S) := #{q ∈ S : m ⊆_bits q} mod 2`:
> **Thm 34** `N_m(S) = 0` for every `m < u/2` ⟺ `S` is **antipodally closed**; **Thm 35**
> `v_λ(σ₁(S)) = min{m : N_m(S) = 1}`; **Cor 35.1** *"`v_λ(σ₁(S)) ≤ u/2 − 1` or `σ₁(S) = 0`."*
> Exact at `u = 8` (219 subsets), `16` (6 885), `32` (41 449).
> Read here: a fold-injective `T` is not antipodally closed, so `e₁(T) ≠ 0` **and `v(e₁(T)) ≤ h − 1`** —
> non-vanishing **with a ceiling**, which §38's safety(1) does not give. `h − 1` is also the maximum of
> the ground-state law and of `q − p^{v_p(l)}`: three routes, one number.

> **`[X]` And why it stops at `j ≥ 2`** — the same note's §0(b): ***"Only `j = 1` is wraparound-free,
> because `q < u` for every `q ∈ S`."*** At `j ≥ 2` subset sums exceed `u`, `ζ^{ΣS'}` wraps, the finite
> `λ`-expansion is no longer exact, and the general-`j` valuation formula is **false**. **Any general-`j`
> ceiling must handle wraparound past the horizon.**

> **The odd-index dichotomy** `[P]` (`notes/ORCH_the_valuation_ladder.md` Thm 41; imported by S044). For
> a non-lift `A` at shape `a = u/2 − 2`, with `s := v_λ(σ₁(A))`:
> **`v_λ(σ_j) = s` if `j ≡ 1 (mod 4)`, `> s` if `j ≡ 3 (mod 4)`.** Strong induction on odd `j`: split
> Newton's `j·σ_j = Σ(−1)^{m−1}p_mσ_{j−m}` by the parity of `m`; the odd-`m` part is `((j+1)/2)λ^s mod λ^{s+1}`
> via the Galois handle `p_m = τ_m(σ₁)`; the even-`m` part is deeper because even power sums live in
> `ℤ[ζ_{u/2}]`, whose elements have **even** `λ`-valuation. Verified `u = 16, 32, 64`. Consequence:
> `v_λ(σ_j) ≠ v_λ(σ_{j+2})` always. **This is a `j`-indexed separation — the closest thing to `(KS)`
> outside the `j = 3` cocycle.**

> **The tiling rung** `[P]` `[T]` (`experiments/ns1003aa_tiling_corollary.py`). The vanishing condition
> **is** cyclotomic divisibility of a subset-sum mask — the object of the integer-tiling literature.
> With `A_j(x) = Σ_{|S|=j}x^{ΣS}` (`A_j(1) = binom(|T|,j)`), `e_j(T mod 2^a) = 0 ⟺ Φ_{2^a} ∣ A_j`, and
> Coven–Meyerowitz Lemma 1.1(4) gives `Φ_{2^a}(1) = 2`. Hence
> **`e_j(T mod 2^a) = 0` at `r` distinct levels `a` ⟹ `2^r ∣ binom(|T|,j)`** — two lines from unique
> factorisation in `ℤ[x]`; §28(b) is `r = 1`. PASS, `{r=1: 6573, r=2: 1976, r=3: 408, r=4: 12}`, zero
> violations. **The only statement in the corpus bounding a number of vanishing levels by an
> independently computable quantity.**

> **Balanced folds have depth 0** `[P]` `[T]` (NS1003 §79). A fold is **2-adically balanced** when its
> occupancy profile `pr(X) = Σ_tΣ_c binom(n_c^{(t)},2)` matches an interval's — equivalently `v₂(dim λ_S) = 0`
> — and then every record has carry valuation `Σ_{carries}2^{a−1} ≤ h − 1`, i.e. **depth 0 on every
> record**. Balanced is closed under complementation in `ℤ/h`. **All depth-`≥1` phenomena live on
> unbalanced folds** — which localises `(Θ1)` to a strictly smaller family than "all fold-injective `T`".
> With §78 this closes `(K1)` and `(TOE)` outright at `|U| = 128`, conductor `256`, and on every
> odd-step-AP fold at every size.

> **The born bound** `[M]`, three of four edges `[P]` (`THE_BOOLEAN_CHART.md` §16). Every
> **mixed-parity** (non-lift) member has escape depth `d* ≤ 5`, **uniformly in the conductor**, and
> *safety(3) at every conductor ⟸ the born bound at every conductor*. Lifts double exactly `[P]`
> (`d*(2S) = d*(2S+1) = 2d*(S)`); the **padding** edge is proved (O026 §25); the **cross-pair** edge is
> proved (O026 §26); the deep branch is *enumerated complete* at `h = 64` (2 016) and `h = 128` (16 320,
> all `d* ≤ 5`) because `K_n = ker(σ₃−3)` is polynomial. Only case (i) and the even-split law remain.
> **This is `(Θ1)` at `j = 3`, and it is the template the general statement is missing** — edge by edge,
> with the deep branch made finite by a kernel. `[!]` `|K_n|` is in quarantine: `n³/16` (O026 §40, units
> of `R_n`) against `n³/2` (§§45–46, pure-fibre representative sets), a factor of 8, neither noting the
> other.

> **`[D]` The two ends of the `j` range.** In a common normalisation (layer `= h`): at `j = 3` the cap is
> `h + 5`, depth 1, excess `5` — an absolute constant; at `j = h/2 − 1` it is `5h/2 − 6`, depth 2, excess
> `h/2 − 6` — `Θ(h)`. A cap exists at **both** ends and what grows with `j` is its excess term. No
> argument yet connects the two `j`'s; recorded because it is the first indication the two caps are one
> law rather than two coincidences.

### 8.4 The `p = 2` accident, three independent times

`p = 2` is the only prime with `φ(p^m) = p^{m−1}` — the only one where **the ramification degree equals
the fold size**. Consequences, each reached by a different route (NS1004 §§7–9):

- **Ground state.** `min_{0<l<q}v(e_l(S)) = d/p` and `max = q − 1`. At `p = 2` the maximum sits `d − 1`,
  **one unit** below a layer; at odd `p` it is `≈ d/(p−1)`, a whole factor short. Depth needs one unit
  of cancellation at `p = 2` and a factor `p−1` at odd `p`.
- **Frobenius tower.** Depth `≥ 1` requires `v(Z) ≥ (p−1)d` — one layer at `p = 2`, a factor `(p−1)` more
  at odd `p`. An independent derivation of the same obstruction.
- **The extremal family.** `−1` has order 2, so `W² = {1,−1}` annihilates the `h`-term on **half** of all
  layers; at odd `p` only a `1/p^r` fraction.

`[M]` Depth `≥ 1` is observed at `p = 2` and at no odd prime tested (`p = 3, m = 3, 4`; `p = 5, m = 2`),
with max `v = 0.56 d`. **`(K1)` at odd prime powers is not the hard case.**

---

## §9. The residue — exactly what is missing

*Each item is a standalone proposition. Nothing else is open.*

### The four targets, as the campaign's own literature brief states them

| | statement |
|---|---|
| **`(T1)`** | `(K1)` for all `m` (proved `m ≤ 5`) |
| **`(T2)`** | **the `Q`-law as a theorem — which makes `M(h) = 5h/2 − 6` a theorem.** One finite-difference / Mahler-type identity among Gaussian binomials at a root of unity |
| **`(T3)`** | is there any fold-injective `T`, `0 < j < |T|`, with `8 ∣ e_j(T)` (depth 3)? None known; the worst known is `v₂ = 5/2 − 6/h` |
| **`(T4)`** | **a uniform upper bound `v₂(e_j(T)) ≤ C` proves `(K1)` outright** (`e_j = 0` has `v = ∞`). The *opposite* direction from every divisibility theorem. Proved at `j = 1` (§8.3); blocked at `j ≥ 2` by wraparound |

### The named open statements

> **`(K1)`** — fold-injective `T ⊂ ℤ/2^m` ⟹ `e_j(T) ≠ 0` for every `j`.
> **Known:** `j ≤ 3` unconditionally; every `n ≤ 32`; safety(`j`) is a finite verification for each
> fixed `j`; `j = 4` down to 25 masses; `[M]` no depth `≥ 1` at any odd prime power. **Open** in general.
> *Why it is exactly one bit short* (THE_COMPLETE_CHAIN §5): Prony/Vandermonde closes as soon as the
> window reaches `L ≥ k − 2g`; the mirror symmetry forces `L ≤ k − 2g − 1`. **Off by one, and the
> equality case is precisely the coset.** Three faces (ramified, archimedean, Turán) fail at the *same*
> place: the middle coefficient `j ≈ k/2`, gap position `g ≈ √k`. The missing input is a **second-order
> Frenkel** — the next `𝔭`-adic layer when the parity count is even.

> **`(K1⁺⁺)` / `(Θ1)` — depth `≤ 2`.** `8 ∤ e_j(T)` for every fold-injective `T`. With `5h/2 − 6 < 3h`
> this gives `(K1)` at every conductor at once. **Known:** every depth-2 value ever computed lies in
> `[2h, 5h/2 − 6]`; no depth 3 at `h = 128` over two- or three-point defects; the depth-2 locus is an
> exact finite test per conductor (§69), with §70's divided-difference calculus for the records entering
> it; the `j = 3` instance (the born bound) has three of four edges proved. **Open.**

> `[X]` **REFUTED 2026-09-17.** `8 ∤ e_j(T)` is **false** for fold-injective `T`: at `h = 128` the
> antipodal wall fold's section named at `PRIZE_PROOF_NS1003_20260907.md:2576` §106(d) has
> `e_{63}(T) ≠ 0` and `v = 3h` **exactly**, so `8 \mid e_{63}(T)`. Verified two independent ways in
> `notes/DEPTH2_IS_FALSE_20260917.md` (harness `experiments/ns1003ft_depth2.py`). `(K1)` itself is
> **untouched** — the record is nonzero. The `5h/2 − 6` ceiling form was already refuted (ledger #10);
> the divisibility form dies now.


> **`(KS)` the keystone monovariant.** §42 proves the depth-`d` system invertible, so safety needs a
> descent with a monovariant, and mass is the only quantity the butterfly conserves exactly. **Open.**
> Nearest existing objects: ORCH Thm 41 (a `j`-indexed separation, one shape); the `j = 3` cocycle ratio
> `r(f) = c(f)/f = F(f)(1 + f^{σ₃−3})` with its universality lemma; S142's mass quantization.

> **`(CT)` the cross-term problem.** The `L²` recursion is Pascal-on-average
> (`mean_a‖e_r(V∪{a})‖² = ‖e_r(V)‖² + ‖e_{r−1}(V)‖²`), so everything turns on
> `⟨e_r(V), ξ^a e_{r−1}(V)⟩`. "The sharpest form of the core problem the campaign has." **Open.**

> **`(TOE)` / `(TOE⁺⁺)`.** For `E_S(X)H(X)`, `S` pair-free, `deg H = q < |S|`: the pierced record has a
> gap `≤ q` — no `(q+1)`-minor of the Toeplitz matrix of records vanishes. **Known:** closed at
> `|U| = 128`, conductor 256, and on every odd-step-AP fold, by §78's row rung; and §81 recasts it as
> **`(TOE⁺⁺)`, a bounded-depth statement on explicit digit strings** `Σ_{|μ|<r}Z_μ(S)s_μ(c_M)`, whose
> depth-1 layer is `𝔽₂`-linear in the Plücker vector `Z(S)`. The unrestricted form was refuted (NS1002
> §27(d)). **Open**, and the residue is the **doubly-even pairs** where both Lascoux ladders tie —
> 22% of windows at `n = 16`, 38% at 32; measured `Δ` up to 22, with no law in `(a,t)` alone.

> **`(K2)` = `(C𝔭)`.** `#(𝔭 ∩ [−2,2]^{128}) ≤ 2^{67}` at `r_BLS12-381`. Reduced to a finite certificate
> `λ₁(L_I) > 18.11` in dimension 82; **certified to radius 12**. A phase-cancellation statement; packing
> and absolute-value routes priced out exactly. **Open.**

> **`s' ≠ 1`** — the first branch of block rigidity (§33). Both branches are now the single statement
> `ord₀ ρ̃ ≠ 1`. **Open.**

> **`(E2)`, `(E4)`** — the `𝔽_p` row of the `(S)`/`(C)` square. **Open.**
> **O5** the menu (other `ρ` rows, intermediate rungs) — bookkeeping. **O6** list-side interleaving.
> **Propagation** (NS1001 §14(b),(e)) — **untouched.**

### Status

**The prize is not proved.**

| link | status |
|---|---|
| `(E0)` exact rung | **proved** — NS1001 §6 |
| `(C)` over `ℚ̄`; attack, closed form, all four rates | **proved** — §31 |
| defect count of `(S1-rec)` | **proved** — §30 |
| block rigidity, affine branch, at the prize | **proved** — NS1002 §24 |
| safety(1), (2), (3) | **proved** — §38, §32, O026 §79(c) |
| safety(`j`) for fixed `j` is a finite verification | **proved** — §39 |
| `(K1)` at every conductor `n ≤ 32` | **proved** — §53 |
| the spectral gap / shell closure theorem | **proved** — §65 |
| the finite-field form, sharp | **proved** — §66 |
| the kernel laws; the two-point depth-1 law | **proved** — §67, §68 |
| ground state, telescoping, Frobenius tower — **at every prime** | **proved** — NS1004 §§7–8 |
| exact growth law; depth saturates at 2 | **proved / measured** — §58 |
| `v(e₁) ≤ h − 1` (`(T4)` at `j = 1`) | **proved** — ORCH Cor 35.1 |
| the tiling rung `2^r ∣ binom(|T|,j)` | **proved** — `ns1003aa` |
| the row rung; `(K1)`+`(TOE)` at `|U| = 128`, conductor 256, and on AP folds | **proved** — §78 |
| balanced folds have depth 0 on every record | **proved** — §79 |
| the `𝔭`-adic digit expansion of every DFT minor (Lascoux + Lucas) | **proved** — §81 |
| energy floor at the named prime; `λ₁ > 12` certified in dim 82 | **proved / certified** — §59, §62 |
| **`(K1)` in general**, `(K1⁺⁺)`/`(Θ1)`, `(KS)`, `(CT)`, `(TOE)`, `(T2)`, `(T3)`, `(T4)` for `j ≥ 2` | **open** |
| **`(K2)`/`(C𝔭)`** at the named prime | **open**, certified to radius 12 of 18.11 |
| `s' ≠ 1`; `(E2)`, `(E4)`; O5, O6; propagation | **open** / untouched |

---

## §10. The do-not-repeat ledger

*Read before proposing anything. Every entry is a route that is dead, with the reason.*

### Structural impossibilities

- **No argument factoring through reduction mod 2 can prove `(K1)`** (§29(e)): the mod-2 shadow
  `ℤ[ζ_n]/2 = 𝔽₂[ℤ/(n/2)]` is strictly weaker — 4 fold-injective counterexamples at `n = 16`, 564 at
  `n = 32`. The Boolean chart §2 says *why*: at `p = 2` the Hadamard butterfly has rank 1, Maschke
  fails, and there is no character theory left — only a filtration.
- **No inconsistency in the depth-`d` butterfly system** (§42(d),(e)): it is invertible for every
  fold-injective `T`. Safety needs a monovariant, not a contradiction.
- **No third Galois mechanism** (§46(b)): `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩`, so duality and Newton are all there
  is. Horizontal `= ⟨−1⟩`, vertical `= ⟨3⟩`.
- **No geometric/convexity/potential-theory proof of `(K1)`** (§51): it is **false for real weights**
  (`{0,2,5}`, `a = (1,1,√2)`), so `(K1)` is `ℚ`-linear in an essential way.
- **No hardness assumption can substitute for the count** (§46(a)): `(E0)` is information-theoretic, the
  SIS regime is inverted, and hardness of search never implies non-existence. SWIFFT is a hash on
  literally our ring but its safety theorem points the wrong way.
- **No purely digital `ε` bound exists**: `ℤ[ζ_n]` at the prime above 2 contains no `p`, so a digital
  argument concludes `ε ≤ 1` or `ε = 0`, and `ε = 0` is false.
- **No prime-counting/Markov density argument** is admissible: the prize names a *given* field.
- **The parity lever is exhausted** (§47): the parity/unit engine rediscovers every hand kill and yields
  exactly `k = 9` and nothing more.
- **Sparsity does not close safety(`j`)** (§43(e)); the fibre-size multiset is an exact affine invariant,
  so **do not search the dilation orbit** for a sparser presentation (§43(d)).
- **The ramified place alone cannot decide the keystone** (§29(e), §47(f)). The archimedean face is a
  necessary second input, not an optional strengthening. **This is the standing objection to any
  recovery of a retired brick that lives entirely in the shadow ring or in a divisibility test in `𝔭`.**

### Closed lanes on the valuation ceiling

- **`[X]` Divisibility theorems point the wrong way.** Stickelberger, Ax–Katz, McEliece, Moreno–Moreno,
  Adolphson–Sperber (sharpness: Zhu 2014) are all **lower** bounds on valuations — floors, i.e.
  obstructions. `(T4)` needs a ceiling; the whole family provably cannot supply one. Aubry–Langevin 2006
  is the closest published relative of §54's digit formula and is still the wrong direction.
- **`[X]` The Iwasawa / `Λ = ℤ₂[[T]]` lane is closed three times independently.**
  `notes/rung_as_norm_divisibility.md` (07-21) engages Sinnott / Ferrero–Washington `μ = 0` and diagnoses
  the failure itself — *"the fold's term-growth `6→18` per level — a non-linear recurrence … precisely
  the obstruction to a constant-coefficient linear recurrence (= to rationality)"*;
  `notes/lambda_module_stability.md` (08-04) measures a level-graded 2-power tower with the same
  machinery and returns a **"SHARP NULL"**; the 09-08 review adds that **§58's `5h/2 − 6` is not an
  Iwasawa `μp^a + λa + ν`**. Weierstrass preparation over `Λ` was transcribed from two primaries and does
  not give the shape needed.
- **`[X]` `q`-Lucas is vacuous on `binom(h,l)_ζ`** — which kills the first tool anyone reaches for at
  `(T2)`, since `(T2)` *is* an identity among Gaussian binomials at a root of unity.
- **`[X]` `(P1)` does not iterate** (NS1004 §5): the second order mixes a level-1 term with a level-`h`
  term because `v(2) = h`, so there is no clean second parity criterion.
- **`[X]` The `v₂(N)` bound is true and useless** (NS1004 §5): `v(x) ≤ v₀ + h·v₂(N)` holds in every case
  measured, is loose by `3–6×`, and would cap the depth at `v₂(N)` rather than at 2.
- **`[X]` `v(e₃) ≤ v(e₁) + v(e₂)` is false** (corpus `M.valuation_descent_invariant`).
- **`[X]` `(K1⁺)` (`4 ∤ e_j(T)`) is false**: `T = [0,32)∖{0,16}` at `n = 64`, `j = 15`, has `e₁₅ ≠ 0` but
  every coefficient `≡ 0 mod 4` (`v = 64 = 2h`).
- **`[X]` `L1` (`m ≤ min(v(e₂A), v(e₂B)) + 2`) is false for `t ≥ 4`** (O026 §18, excess 6 at conductor 32),
  so the even-split law's proof route is gone and the law is `[M]`.
- **The conductor-256 terminal of THE_PROOF's descent is finite only in name**: the fold-injective sets
  there are the ternary vectors of `{0,±1}^{128}`, `3^{128} = 2^{203}`.

### Method fences

- **Do not extrapolate a growth law from fewer than seven points.** This has now cost the campaign three
  laws: §57's "unbounded depth" (five points, killed by the sixth); `D(u) = (κ−1)(κ−2)` (a three-point
  fit, still open, see below); and `v(P) = h(log₂h−1)/2` (five points, killed by the seventh).
- **Do not classify the depth-2 locus from a truncated family.** It has been mis-classified twice, each
  time by testing too narrow a family and each time refuted within a day: `(DR′)` (antipodal cosets only)
  died at `h = 64` on two-point folds with `16 ∣ d`; `(DR₂)` (two removed points) died on four-point
  folds `{0,c,2c,c+h/2}`. **Widen the family and the conductor before conjecturing a classification** —
  and prefer the *inequality* `(K1⁺⁺)` (depth `≤ 2`, values in `[2h, 5h/2−6]`), which has survived both
  refutations, over any statement naming which folds are extremal.
- **`[!]` "K1" names three different open statements in this repo.** NS1003's `(K1)` is fold-injective
  non-vanishing of `e_j(T)`. `CHAIN.md`/`FRONTIER.md`'s **`Q.K1_kernel_law`** is *"is every kernel vector
  a symmetry — rank `= 2t − 1 − #(independent local symmetries)"*, classically **Prouhet rigidity on
  2-power domains**, and carries its own warning that *"the budget CANNOT close on K1 alone"* (partner:
  `Q.K6_fibre_law`, per-stratum image bounds). `FRONTIER.md`'s **`Q.keystone`** splits `|F_j|` for odd `j`
  into a third pair also called `K1`/`K2`. **Never cite "K1" bare.**
- **`[!]` Read `corpus/views/ATLAS.md` and `THE_BOOLEAN_CHART.md` before naming a tool as your lane's
  own.** Three laws have been re-derived across lanes: the escape-digit law (banked `PROVED` in the O
  lane, restated as new in NS1004), the digit/Lucas valuation rule (proved independently three times —
  ORCH Thm 35, V2 Thm V, `THE_BOOLEAN_CHART` §2), and the `P/Q` split (in `STATE.md`, re-derived in
  NS1004). NS1003 §30 re-derives submask machinery built, tested and partly falsified a month earlier.
- **`[!]` Test any new exact identity for tie-cancellation before building on it.** Four now share the
  failure mode — §74's Frobenius convolution, §77(g), §80's decimation merge, and the Toeplitz tie
  locus — where the minimal terms cancel in pairs and the leading-term mechanism goes silent exactly
  where it is needed.
- **A margin of `x` bits is a distance in `n` to a cliff**, so *any argument that proves safety robustly
  in `n` is wrong.* A free correctness test for every candidate proof.
- **Do not port mass results across `j`** (S138: safety(3)'s mass 6 is not among the 25 open `j = 4`
  masses).
- **Do not attempt `(TOE)`'s tie locus by a spanning/Nullstellensatz argument** (O026 §147 rules out a
  form vanishing *identically across a family*; `(TOE)` needs the value of a manifestly-nonzero form at
  *one specific point* — a different logical type).
- **`[X]` `(KS)` from S142's mass quantization — closed, negative.** It is a genuine monovariant, but a
  *conductor* induction for `j = 3` alone (the cube cocycle `c(f) = f³+σ₃(f)`), inside the mod-2 shadow,
  with no archimedean ingredient. The O lane's cocycle ratio reaches the same verdict independently.

---

## §11. Where to start

*Ranked. Each is concrete and answerable.*

0. **`(TOE⁺⁺)` on the digit strings, and the unbalanced folds.** The two newest results move the
   frontier: §79 proves **balanced folds have depth 0 on every record**, so `(Θ1)` only ever needed the
   **unbalanced** folds; and §81 turns the keystone into a bounded-depth statement on explicit digit
   strings `s_{λ_S}(ζ^M) ≡ Σ_{|μ|<r}Z_μ(S)s_μ(c_M) mod 𝔭^r`, whose depth-1 layer is `𝔽₂`-linear in the
   Plücker vector `Z(S)` with window-only coefficients. **The named next step is the second `𝔭`-adic
   digit of balanced folds — a finite Lascoux computation, not another decomposition** — and the
   residue is the doubly-even pairs where both Lascoux ladders tie. Start here.
1. **`(T2)` — prove the `Q`-law.** `v(ζQ_{h/2−1}) = 5h/2 − 6` is exact at seven conductors and is the
   single symbolic step that makes §58 a theorem. It is one finite-difference / Mahler-type identity
   among Gaussian binomials at a root of unity, with the cancellation known in closed form
   (`2^{b+1} − 4` digits among `(j+1)/2` terms of valuation `h − 2`). **Note `q`-Lucas is vacuous here
   (§10) — the identity has to come from somewhere else.**
2. **`(T4)` at `j ≥ 2` — the wraparound problem.** The ceiling is proved at `j = 1` (`v(e₁) ≤ h − 1`,
   ORCH Cor 35.1) and the obstruction to extending it is named: only `j = 1` is wraparound-free. **A
   plausible connection nobody has tested: the `Q`-law's `2^{b+1} − 4` digit cancellation is
   bookkeeping for exactly the wraparound past the horizon that blocks Cor 35.1 at `j ≥ 2`. If they are
   the same statement, (1) and (2) are one problem.**
3. **Prove the depth ceiling as an inequality, not a classification.** `(K1⁺⁺)` has survived both
   refutations that killed the classification attempts, and with `5h/2 − 6 < 3h` it alone gives `(K1)`
   at every conductor at once. **This is the shortest visible path to the safety half.** The tools are
   in place: §70 writes any `w`-point record as a divided difference of unit one-point records, and its
   two-point Taylor form gives `v(e_j(T)) = v(q(α) − q(β)) − 2^{v₂ d}` outright. Generalizing that from
   two removed points to `w` — bounding the divided difference's valuation — is the concrete next step,
   and it is uniform in the family in exactly the way the classification route was not.
4. **Import the one upper-bound-shaped external tool.** **Kliuchnikov–Maslov–Mosca 2013, Lemma 5** — a
   two-sided floor-function bound on the valuation of a *sum* in terms of its summands' valuations plus
   an explicit cross-term correction, in `ℤ[ζ₈][1/√2]`; *"the only upper-bound-shaped valuation technique
   found anywhere in the review."* Its denominator exponent is measured against `√2`, not `(1−ζ₈)` — a
   factor of 2 in the normalisation. Companion: Forest–Gosset–Kliuchnikov–McKinnon 2015, Thm 4.1, an
   exact `𝔭`-adic denominator-exponent pattern in `ℤ[ζ_{2n}]`.
5. **`(T3)` — does depth 3 exist?** None known; nothing rules it out. A negative answer at one more
   conductor would sharpen `(K1⁺⁺)`; a positive one would refute it outright and is therefore the
   cheapest possible falsification of the whole route.
6. **Close the born bound's remaining two edges.** It is `(Θ1)` at `j = 3` with lifts, padding and
   cross-pair proved; only case (i) and the even-split law remain. Read it for its *shape* — edge by
   edge, with the deep branch made finite by a kernel — as the template `(Θ1)` is missing. Resolve
   `|K_n|` (`n³/16` vs `n³/2`) first: `o026ah_pure_fibre_kernel.py` against `o026ap_kernel_structure.py`.
7. **The other `(K1)`-shaped counting tool nobody has used.** **Wagon–Wilf 1994**, *When are subset sums
   equidistributed modulo `m`?* (Electron. J. Combin. 1 #R3) — an **iff** criterion via
   Gaussian-binomial/cyclotomic divisibility, of which antipodal balance is the `d = 2` case;
   *"the best match for the counting form of `(K1)` found anywhere."* And **Massey–Costello–Justesen
   1973** + Lucas gives the exact minimum weight of the radical power `(z^i) ⊂ 𝔽₂[z]/(z^{2^a})`,
   `min_{i≤j<2^a}2^{popcount(j)}` — the ready-made tool for §55–56's half-arc identity, which asks
   exactly whether a word lies in a radical power.
8. **`D(u) = (κ−1)(κ−2)` — `M(h)`'s open twin.** The August cluster measured `σ₁`-depths `D = 2, 6, 12`
   at `u = 8, 16, 32` against Cor 35.1's proved ceiling `u/2 − 1 = 3, 7, 15`, warning in every file that
   it is *"a fit to three points, nothing more."* Unresolved, and never connected to `M(h)` despite the
   identical shape (a measured depth, a proved ceiling well above it, a closed form fitted to too few
   points). **Seven points would settle it.**
9. **Reconcile O026 §106's bracket against §62's certificate.** Both certify a statement about ternary
   vectors in the *same* prime ideal `𝔭 = (p, ζ−g)` at the *same* rung for BLS12-381, from two arcs that
   never cited each other. §106 additionally carries a table across **every** deployed field, which the
   NS1003 treatment does not. **Do this before writing any further named-prime section.**
10. **Restate O026 §100's `5/64` TIV bound in NS1003 vocabulary.** Its hypothesis is now unconditional
    (§39). It is the first proved quantitative statement on the modular half and is currently invisible
    to the live chain.
11. **`(TOE)`'s ties.** The tie locus grows with the minor (`5/33/56%` at sizes 2, 3, 4) and is what makes
    the general Toeplitz argument silent — but §68 *resolves* the ties in the two-point case, by parity of
    their count among the odd indices. Whether that parity mechanism generalizes is precise and answerable.

---

## Index of sources

**Normative and ledger.** `AGENTS.md` (conventions) · `STATE.md` (the live ledger, and the only place
carrying §58's `P/Q` branches) · `SAFETY.md` (S-series normative) · `THE_BOOLEAN_CHART.md` (O lane
canonical: §§1–8 the chart, §§9–15 the certificate, §16 the radial law) · `THE_COMPLETE_CHAIN.md`,
`THE_GENERAL_CHAIN.md`, `PRIZE_GRAPH.md`, `CHAIN.md`.

**Corpus index — query this before starting.** `corpus/views/ATLAS.md` (every banked item with status),
`FRONTIER.md` (what is open), `NEGATIVE.md` (refuted), `QUARANTINE.md` (unadjudicated),
`LITERATURE.md`/`DOSSIERS.md` (the literature ledger), `MATH.md`, `DOMAINS.md`. MCP tools:
`mcp__proxigap-corpus__ask` is the entry point.

**Round notes.** `notes/PRIZE_PROOF_NS1003_20260907.md` (§§29–69) · `notes/PRIZE_PROOF_NS1004_20260908.md`
(§§1–12) · `notes/HANDOFF_NS1003_20260907.md` · `notes/PRIZE_PROOF_O026_20260902.md` ·
`notes/PRIZE_PROOF_S086`–`S088` · NS1001, NS1002.

**The August corpus** (proved, and uncited by the September arcs): `notes/ORCH_the_submask_inversion.md`
(Thms 34–35, Cor 35.1, and the wraparound obstruction) · `notes/ORCH_the_valuation_ladder.md` (Thm 41) ·
`notes/ORCH_the_newton_polygon.md` · `notes/V2_iterated_fold_law_20260813.md` (Thm V) ·
`notes/HANDOFF_ONE_VALUATION_20260828.md` and the `PRIZE_PROOF_ROUND602`–`ROUND638` cluster ·
`notes/STATUS_WHAT_REMAINS_20260820.md`.

**Literature.** `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md` (the brief; `(T1)`–`(T4)` are
stated there) · `notes/LITREVIEW_20260908_smooth_domain.md` and `..._broad.md` (the answer) ·
`notes/litreview_20260908/` (six scanner files) · `refs/lit/` (Delvaux–Van Barel obtained in full as
KU Leuven TW470: their Thm 5 is Chebotarev at full strength — *every* square submatrix of `F_p`, not
only the principal ones; their Lemma 8 + Thm 10 give the exact extremal coset-built configuration).
**The benchmark any statement of `(K1)` must say what it adds to is Meshulam 2003/2006.**

**Harnesses.** `ns1003at_balance.py` (§79), `ns1003au_decimation.py` (§80), `ns1003av_digits.py` (§81),
`ns1003as_row_rung.py` (§78), `ns1003aa_tiling_corollary.py`, `ns1004h_q_law.py`;
`experiments/ns1003*.py`, `experiments/ns1004*.py`, `experiments/o026*.py`,
`experiments/o001_boolean_chart.py`, `experiments/o002_digit_tower.py`.
