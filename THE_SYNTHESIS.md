# THE SYNTHESIS

*One document for the whole campaign: the objects, the dictionary that reconciles three arcs of
vocabulary, the safety half assembled top-down from its generalized structural fact, the attack
half, and the exact residue. Written 2026-09-08 after NS1003 §69, by backtracking the git log
from HEAD across 4658 commits; brought forward to §70 the same day.*

*This is a **living** document and the working surface for closing the residue. It banks no new
mathematics: every claim below is transcribed from a banked section and carries its tag and its
citation. Conventions are `AGENTS.md`'s — `[P]` proved, `[T]` computed exactly (harness named),
`[M]` measured/sampled, `[C]` conjecture, `[D]` derived reading, `[X]` retracted; **a later
statement wins** when two conflict; nothing is deleted, retractions are written in place.*

> **The prize is not proved.** §8 states exactly what is missing, as a short list of propositions.

---

## Why this document exists

The campaign has reset its framing three times in nine days. Each reset renamed the objects,
and each left behind results that were **retired, not refuted** — nothing in them was shown
false, they simply stopped being cited. That is how the findings got lost, and it is why an
elegant, complete-*looking* safety argument feels like it should already exist: most of its
pieces do exist, in three different languages, and no document held them at once.

| arc | dates | framing | its live ledger |
|---|---|---|---|
| **S-series** | 08-30 → 09-01 | Crystalline / TIV at the ramified prime; `(MK)`, mass quantization, phase sets | `SAFETY_2ADIC.md`, `SAFETY_CHAIN.md`, `CRYSTALLINE.md` |
| **O lane (O001 → O026)** | 08-31 → 09-06 | *two* framings in one arc: the **Boolean chart** (sets, ANF, the up-set transform, the digit tower) and then twist / pencil / census / the layer theorem | `THE_BOOLEAN_CHART.md` (canonical), `PRIZE_GRAPH.md` |
| **NS1001 → NS1003** | 09-06 → 09-08 | block rigidity / butterfly / the spectral gap | `THE_COMPLETE_CHAIN.md` |

`PRIZE_GRAPH.md` already performed one such reconciliation (`76515a51`, S039) under
later-statement-wins. §1 below performs the second, across all three arcs.

> **`[X]` "three arcs" — corrected 2026-09-08 (second pass).** The first draft of this document read
> the O lane through `PRIZE_GRAPH.md` alone and so saw only its *late* rounds. The lane's **canonical
> document is `THE_BOOLEAN_CHART.md`** (opened `821f5285`, 2026-09-01, O001: *"the safety record read
> as Boolean functions — sets, ANF, the up-set transform — with no ring theory, no Galois theory and
> no valuations named as such"*), and its §§1–8 are a **fourth framing**, not a rehearsal of the
> third. §1b is the missing column. The audit is §9's second recovery pass.

---

## §0. The object, and the two halves

Fix `n = 2^m`, a field `𝔽 ⊇ μ_n`, the code `𝒞 = RS[𝔽, μ_n, k]`, rate `ρ = k/n`. For an agreement
level `k + a`, let `T ⊆ μ_n` be the complement of the agreement set, `t := |T| = n − k − a`.

> **Record polynomial.** `E_T(X) := ∏_{s∈T}(1 + ζ^s X) = Σ_j e_j(T) X^j`.

A line `ℓ = c₁ + γc₂` is **pierced** by `T` when the top `a−1` rows of the syndrome window vanish;
the last row is the **certificate** `γ(T)`, an `𝔽`-linear form in the `e_j(T)`. Write
`Cert_a(ℓ) := {γ(T) : T pierces ℓ}`.

Everything is about one map, the **syndrome hash**
`H_a : {t-subsets of μ_n} → 𝔽^a`, `T ↦ (records of T in the window)`.
`ε_mca` *is* its collision advantage; **safety is structure resistance** (only the expected inputs
collide with zero) and **attack is collision resistance on the structured family**.

**`(E0)` `[P]` (NS1001 §6).** `ε_mca(𝒞, 1 − ρ − a/n) = max_ℓ |Cert_a(ℓ)| / |𝔽|`. So the prize is
one functional, and `δ* = 1 − ρ − a*/n` where `a*` is the rung at which `max_ℓ |Cert_a(ℓ)|`
crosses `ε*|𝔽|`. **The prize is information-theoretic — a count, not a hardness** (§46(a)).

### The fold, the section, the depth

Write `n = 2h`. A `T` is **fold-injective** (pair-free) when no two of its elements are antipodal
(differ by `h`). Canonically (§52(a)):

> `T_s = {v + h·s_v : v ∈ V}`, `V ⊂ [0,h)` the **fold**, `s ∈ {0,1}^V` the **section**.

Then `e_j(T_s) = Σ_{S⊂V, |S|=j} (−1)^{⟨s,1_S⟩} ζ^{ΣS} = Ŵ_j(s)` — the Walsh coefficient of the
layer-`j` wave on the cube `{0,1}^V`. So:

> **`(K1)` ⟺ every layer wave has full Walsh support.**

**Ternary normal form** `[P]` (§38(a)): fold-injective sets biject with `ε ∈ {0,±1}^{h}`; there
are `3^h` of them. **Depth** `:= ⌊v(e_j(T))/h⌋` at the ramified prime — how many 2-adic layers a
record survives.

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
[ABF26] §1.3's headline question. **The attack half is unconditional over `ℚ̄`** and needs only
`(K2)` at the named prime; **the safety half needs `(K1)`.**

The `(S)`/`(C)` square the whole chain collapses to:

| | `(S)` which sets pierce | `(C)` how many distinct certificates |
|---|---|---|
| over `ℚ̄` | `(O2ℤ)`: defect count `[P]` §30; structural half open (§99 + `(TOE)`) | `[P]` — Lam–Leung, `3^{N/2}` (§31) |
| over `𝔽_p` | `(O2𝔭)`: the modular residue | `(C𝔭)` = `(K2)`: `#(L ∩ [−2,2]^{128}) ≤ 2^{67}` |

Attack `=` `(S)+(C)` for one explicit line (`(E1)`, closed form); safety `=` `(S)+(C)` for every
line (`(E3)`); `(E2)`/`(E4)` are the bottom row.

---

## §1. The dictionary — one fact, three arcs

*The section this document exists for. Each row is one mathematical fact under every name the
campaign has given it. Where an arc has no entry, the fact had no name there.*

| the fact | S-series (Crystalline/TIV) | O026 (twist/pencil) | NS1001–1003 (current) | outside name |
|---|---|---|---|---|
| the non-vanishing keystone | "K1 Prouhet rigidity"; the exit theorem `O1` | §99 non-lacunarity | **`(K1)`**, reduced to `(K1′)` §37 | Chebotarev at prime-power order; Tao's additive uncertainty principle on the fold-injective locus |
| **TIV** — record-silence at the deployed prime (rung 3): is `e_j(T)` divisible by `p`? | "safety is TIV at the ramified prime" (S028) — one integer vector, `4∣·` vs `p∣·` | TIV / cleanness of `(p, ζ₂₅₆−g)`, `O3`; the `5/64` bound §100 | (no NS1003 name — **not re-derived**) | — |
| **`(C𝔭)`** — certificate-collision count at the attack's rung `8193` | — | the census residue | `(C𝔭)` = `(K2)` §59 | ideal-SVP / box count in `𝔭` |
| the prime ideal the named prime lives in | — | `𝔭 = (p, ζ−g)` in the power basis, `λ₁² ≥ p^{2/L}` (§104, and "R404's weight floor" before it) | the same ideal, energy floor `Σv_i² ≥ p^{2/h}` §59 | — |
| the **section** — a genuine false friend | a **full residue class** (e.g. "the evens"); the section-word lemma needs *completeness* to pin depth (S151) | — | an **arbitrary perturbing subset** `s ⊂ V` with `T_s = (V∖s)∪(s+h)`; §53's ladder, `L_V`, `(DR′)`, `(DR₂)` are all about *partial* sections | — |
| the pair-free condition | phase set / "no antipodal pair" | pair-freeness | **fold-injectivity** | half-system of `μ_n` (§48) |
| the record | the crystal's coefficient vector | locator coefficient `e_j` | `e_j(T)`, the record | elementary symmetric function of `ζ^s` |
| the fold-tower step | the octave / "one conductor down" | the fold `T ↦ 2T` | the **butterfly split** `E_T = E_S·E_U(ζ·)` §37 (parity, not squaring — the fold that inherits pair-freeness) | Cooley–Tukey radix-2 |
| layer 2 = layer 1 one conductor up | — | — | the **Frobenius tower** §54 | Coleman's norm operator at `p=2` (lit. review `1239913`) |
| the structure theorem | — | Theorem A (mechanism, characteristic-free) | **the spectral gap / shell closure theorem** §65 | Lam–Leung + the fold |
| the monovariant safety needs | mass quantization: mass ≡ 2 mod 4 (S142) | — | **`(KS)`** the keystone monovariant §42(g) | — |
| the count | census | census / `cen(h,s)` | `(C)`, `3^{N/2}` §31 | Lam–Leung, vanishing sums of roots of unity |
| the effectivity statement | — | the **layer theorem** §161 | (not re-derived in NS1003) | — |
| the deployed-scale rigidity | — | — | **block rigidity**, affine branch §24 (NS1002) | — |

**Reconciliation rule.** Where two arcs state the same fact, the NS1003 form governs (it is the
latest), but the earlier form is *not* thereby refuted, and may carry content the later form
dropped. The recovery pass (§9) is the audit of exactly that.

---

## §1b. The fourth column — the Boolean chart (O001–O026, `THE_BOOLEAN_CHART.md`)

*Added 2026-09-08 by the second recovery pass (§9). The O lane's early rounds state the same objects
with **no ring theory, no Galois theory and no valuations named as such** — sets, indicator vectors,
ANF, the Möbius/up-set transform. Three of its laws turn out to be laws the current arc is already
using under other names, one of them **unknowingly**.*

| the fact | Boolean-chart name | current-arc name | verdict |
|---|---|---|---|
| **the valuation algorithm** | **the escape-digit law** §16 (O026 §38) `[P]`: in `ℤ[x]/(x^h+1)`, `w = x−1`, `e₃(T) = Σ_k a_k w^k` has `v_π = min_k(k + h·v₂(a_k))` | the "π-basis valuation trick" of `ns1004a`–`ns1004g` — *the same formula*, stated for every `j` and generalized to `ℤ[x]/Φ_{p^m}` as `v = min_k(d·v_p(c_k) + k)`, `d = φ(p^m)` | **the same law.** NS1004 re-derived a corpus item already tagged `PROVED`/`LIVE` (`M.escape_digit_law`). What NS1004 adds is only the generalization in `j` and in `p` — worth keeping, but it is **not** a new tool. |
| **depth = the lowest surviving Möbius coefficient** | **the depth theorem** §2 `[T]`: in `𝔽₂[Z]/(Z^N)`, `[Z^j]f = Σ_i f_i binom(i,j) = ⊕_{i⊇j} f_i` (Lucas), so `v(f) = min{j : the up-set parity of j is odd}` | NS1003 §54's digit formula `d_m = #{S : |S| = j, m ⊆_bits ΣS} mod 2` and its shallow law `v(e_j(T)) = min{m < h : d_m = 1}` | **the same law**; §54 is its `e_j` instance. The Boolean form is the general one. |
| the leading digit is a **parity count** | the up-set parity *is* the ruler (§2) | NS1004 §4 `(P1)`: `v(x) = v₀ ⟺ #{minimal terms of (CE)} is odd` | **same principle, different expansion.** Both are "the residue field is `𝔽₂`, so every unit is `≡ 1` and the leading digit is a count mod 2". (P1) applies it to the complement expansion; the depth theorem applies it to the Möbius transform. Not one statement — do not cite either as proving the other. |
| the address ultrametric | §2 `[T]`: `1 + y^d = (1+y^{odd})^{2^{v₂(d)}}`, so `v(1+y^d) = 2^{v₂(d)}` (S111, one line) | the ingredient of `ns1004e`, `v(1−ζ^a) = 2^{v₂(a)}`, generalized there to `p^{v_p(a)}` at every prime | same |
| **why no mod-2 argument can decide the keystone** | §2 `[T]`: the Hadamard butterfly is `(1 1; 1 1) mod 2` — **rank 1, singular**; Maschke fails and the character basis collapses. Exactly one butterfly survives, the unitriangular `M = (1 0; 1 1)`: *ANF is the QFT of characteristic two* | §29(e)'s "no argument factoring through reduction mod 2 can prove §99" (4 counterexamples at `n = 16`, 564 at `n = 32`) | **the Boolean form is the reason, the NS form is the count.** §29(e) is a measured obstruction; §2 says *why* — there is no character theory left at `p = 2`, only a filtration. Cite §2 alongside §29(e). |
| the fold, Boolean form | §4 `[T]`: `e₃(X) = A(z²) + (1+z)B(z²)`, and the **level-below criterion** `phase at 2h ⟺ A ≡ B ≡ 0 mod w^{h/2}` — two record conditions one octave down | §37's butterfly split `E_T = E_S · E_U(ζ·)` | the same descent at `j = 3` in ANF coordinates; §37 is the general-`j` form |
| **pair-freeness at every depth** | §7 `[T, one line]`: a class mod `2^t` inside `ℤ/2h` holds `2^{κ+1−t}` points forming `2^{κ−t}` antipodal pairs, so pair-freeness **caps every depth-`t` class count at `2^{κ−t}`** | — (no current-arc name) | **a quantitative form of fold-injectivity the current arc does not use.** `t = κ` gives back "the shadow is a set"; every `t < κ` is extra. |
| the ultrametric energy | §3 `[T]`: `Δ(S) = Σ_{i<j} 2^{v₂(a_i−a_j)} = v(∏_{i<j}(y^{a_i}+y^{a_j}))`, closed form by class counts; a **complete invariant of the isometry orbit** (§13) | — | the 2-adic counterpart of the archimedean `‖D‖²` that S155 proved blind. Still **no proved relation to darkness** (§8's own fence). |
| the digit tower | §7 `[T]` (O002): `digit_i = #{triples with a+b+c ⊇ i bitwise} mod 2`, depending only on occupancy mod `2^{bitlen(i)}` — the **localization theorem**; generated by the record-vector fold on `(e₁,e₂,e₃)` | — | the digits climb the 2-adic tree, one level per bit of `i` |
| the even-split law | §6 `[M]`: `n₀ = |S ∩ evens|` and `n₁` are **both even** on every phase member. Exhaustive to `h = 16`; 1.4M targeted shadows at 32 and 880k at 64, zero hits | — | `[M]`, and it stays `[M]`: the route through L1 was **refuted** (O026 §18, excess 6 at conductor 32). §7's own table shows it is **not a bounded-depth statement**. |
| **the born bound** | §16 `[M]`: every **mixed-parity** (non-lift) member has escape depth `d* ≤ 5`, uniformly in the conductor — and *`safety(3) at every conductor ⟸ the born bound at every conductor`*. Proved on the **padding** edge (O026 §25) and the **cross-pair** edge (O026 §26); lifts double exactly `[P]` | `(Θ1)`/`(K1⁺⁺)` — bounded depth | **the strongest hit of this pass. See §9's second pass.** |
| the kernel / the deep branch | §16 (O026 §40–41): a lift is `T = T' ⊔ iT'`, phase ⟺ `p̄ ∈ K_n = ker(σ₃−3)`; `K_n` in closed generators, enumerated complete at `h = 64` (2 016) and `h = 128` (16 320, all `d* ≤ 5`). **`[!]` its size is in quarantine**: §40 gives `|K_n| = n³/16` for `ker(σ₃−3)` on the *units* of `R_n`, §§45–46 give `|K_N| = n·2^{2log₂n−1} = n³/2` for the *pure-fibre representative sets* — a factor of 8 apart, in the same arc, neither noting the other (`o026ah_pure_fibre_kernel.py` against `o026ap_kernel_structure.py` would settle it) | — | the deep branch is **polynomial**, not exponential — the one place a bounded-depth statement was actually *enumerated* rather than sampled |
| the cocycle ratio | §16 (O026 §39) `[P]`: `r(f) = c(f)/f = F(f)(1 + f^{σ₃−3})`, `c(f) = f³ + σ₃(f)`; universality lemma `r(f) ≡ x^{v/2}w^v mod w^{v+2}` at a unique minimal term | the monovariant `(KS)` asks for | **the closest thing the campaign has to `(KS)`, and it is `j = 3`-only** — the same verdict §9 already gave S142's mass quantization, reached independently. `[X]` **but see the fourth pass**: `ORCH_the_valuation_ladder.md`'s Theorem 41 *is* a `j`-indexed separation, for one shape. |
| the carry automaton | S087 `[D]`: the three-addend carry automaton, states `{0,1,2}`; a rise `0→1` needs `t ≥ 2`, an excursion `1→2` needs `t = 3`, and **`2` is unreachable from `0`** | NS1003 §55–56's carry law | the `j = 3` state machine behind the carry law |
| the conspiracy problem | S088 `[C, unverified]`: *no phase set has its 3-partition parity function spanned by its 2-partition point families* | — | safety(3) reframed in the extremal set theory of the strong antichain. A reframing, not a proof — and safety(3) is now closed outright by §39, so this is of interest only as a **template** for `j ≥ 4`. |

**What this column does *not* contain.** Every result above is at **`j = 3`**, and safety(3) is now
closed unconditionally (§39, O026 §79(c)). So the lane's *conclusions* are subsumed; what was worth
recovering is its **machinery and its vocabulary**, and — one item — a proved statement of exactly
the shape `(Θ1)` needs. Nothing here moves `δ*`.

---

## §2. The spine — the spectral gap theorem on a cyclic 2-group

**NS1003 §65** `[P]` `[T]` (`d0417d2`). *The generalized structural fact behind the
characteristic-zero safety half. Proved in five lines.*

> For `f : ℤ/2^m → ℚ`, `n = 2^m`, `f̂(i) = Σ_t f(t) ζ^{it}`:
>
> **(i) Shell closure.** `f̂(i) = 0 ⟹ f̂(bi) = 0` for every odd `b`. The zero set of `f̂` is a
> union of **2-adic shells** `{i : v₂(i) = s}`.
>
> **(ii) The gap theorem.** If `f̂` vanishes on `a` consecutive nonzero frequencies **anywhere**,
> then `f` is periodic with period `n/2^{⌊log₂a⌋}` — and with period `n/2^{⌊log₂a⌋+1}` when the
> window contains a multiple of `2^{⌊log₂a⌋}` of exact valuation, as the top window `[1,a]` does.

**Proof.** `f` is `ℚ`-valued, so for `b` odd, `σ_b(f̂(i)) = Σ_t f(t) σ_b(ζ)^{it} = f̂(bi)`: zeros are
Galois-conjugate to zeros at every odd multiple, which is (i). A window of `a` consecutive integers
contains two consecutive multiples of `2^s` whenever `2^{s+1} ≤ a`, one of them of exact valuation
`s`; by (i) every shell `s ≤ ⌊log₂a⌋ − 1` then vanishes, so `f̂` is supported on multiples of
`M' = 2^{⌊log₂a⌋}` (or `2M'`), i.e. `f(t) = f(t + n/M')`. ∎

**Scope.** Theorem A is the special case `f = 1_A` on the top window. The theorem holds **for every
rational weight and every window**, and it is *the whole characteristic-zero structure theorem of
the moment-map line at every rung and conductor*: pierced at `a` ⟹ cosets of `μ_{2^{⌊log₂a⌋+1}}`.
Equivalently, Lam–Leung plus the fold.

**Verification** `[T]`: all `65 536` 0/1 functions at `n = 16`, every window; ternary samples at 16
and 0/1 samples at 32. `experiments/ns1003ai_gap_theorem.py`.

### What the spine does not carry — stated exactly

1. **General lines need `(TOE)`.** For a general line the piercing condition is non-lacunarity of
   `E_S(X)H(X)`, not a spectral gap of an *indicator*, because the error **values** enter and are
   not Galois-invariant. The natural mechanism is the leading term of Toeplitz minors: at `n = 16`,
   over pair-free `S` with `|S| ≤ 6`, **no minor vanishes**, and the leading-term mechanism decides
   every one of the `62 704` unique-minimum cases — but is **silent on ties**, which are
   `5%`, `33%`, `56%` at minor sizes `2, 3, 4`. *The tie locus grows with the minor.* That is the
   keystone's difficulty in Toeplitz form.
2. **At the named prime the mechanism moves the zero.** Shell closure is Galois. Over `𝔽_p` there is
   no Galois over the prime field, and `f̂(i) ≡ 0 mod 𝔭` propagates only to
   `f̂(bi) ≡ 0 mod σ_b^{−1}𝔭` — **a different prime above `p`**. Propagation to the *same* prime
   would need `p ∣ N(f̂(i))`: the resultant wall. So the spine "supports safety completely over `ℚ̄`,
   at every rung and conductor, and supports it at the named prime only through the effective
   floors of §59 and the certificates of §62."

**This is the honest shape of the whole thing.** The elegant generalized structural fact is real
and it is a theorem. It covers characteristic zero. It does not cover general lines without
`(TOE)`, and it does not descend to the named prime at all.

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
| **safety(j) is finite** | `e_j(T) = 0 ⟹ |T| ≤ C_j ≈ binom(j,2)^{j/2}` — so safety(`j`) is a **finite verification for every fixed `j`**, non-vacuous at prize scale to `j ≤ 7` | `[P]` §39–40 |
| safety(4), reduced | `e₄(T) = 0 ⟹ |T| ≤ 57`; `binom(k,4)` even leaves **26 masses**; `(3,6)`/`(6,3)` killed by duality; `k = 9` killed by the parity of the Galois energy → **25 masses remain** | `[P]`+`[C]` §40, §41, §45, §47 |
| `(K1)` at small conductor | `(K1)` holds for **every conductor `n ≤ 32`**, from two section-free rungs | `[P]` §53 |

**Why it stops at `j = 3` in the literature, explained** `[P]` §39: the mass bound `C_j` is what
makes each fixed `j` finite, and it grows fast enough that `j = 3` is the last hand-checkable rung.

---

## §4. The descent to the fold

*The machinery that turns the spine into an induction. This is where the current arc's work sits.*

**§37 The butterfly split** `[P]`. `E_T(X) = E_S(X)·E_U(ζX)` with `S := T_e/2`,
`U := (T_o − 1)/2 ⊂ ℤ/(n/2)` — the **parity** split, not the squaring fold `T ↦ 2T`. Crucially,
**fold-injectivity is inherited exactly**. So `(K1)` finally has a stable induction, and reduces to
one convolution lemma `(K1′)`.

**§38 `(K1′)`** `[P]`. `e_j(T) = 0 ⟺ Φ_N ∣ F` and `Φ_N ∣ G` in the **domain** `ℤ[ξ]`, `F` with
`⌊j/2⌋+1` terms, `G` with `⌈j/2⌉`, each summand nonzero. `j ≤ 2` is free; `j = 3` is the first case
with two terms in both.

**§42 The double butterfly, and why one level can never suffice** `[P]`.
`E_T(X) = ∏_{c<D} E_{V_c}(ζ^c X)`, `D = 2^d`, mass conserved exactly, every part fold-injective.
The depth-`d` system is a `ξ^{−1}`-twisted **Hankel** system whose **symbol is the record itself**,
`S(ζ) = e₁(T)`, nonzero for fold-injective `T` at `n ≥ D²`. Hence `H` is **invertible** and
`x = −H^{−1}(R + Δe₀)`:

> **The vanishing is transported, never destroyed.** Safety cannot be proved by an inconsistency at
> one level. It needs a **descent with a monovariant** — that is `(KS)`.

**§53 The section ladder** `[P]` `[T]`. Exactly:
`e_j(T_s) = Σ_{R⊂s} (−2)^{|R|} ζ^{ΣR} e_{j−|R|}(V∖R)`. Rung `r` is a degree-`r` condition on `1_s`
over `𝔽₂`, and **rung 1 (mod 4) is `𝔽₂`-linear**. `(K1)` at `n ≤ 32` follows from two section-free
rungs. `[X]` The conjecture `(K1⁺)` (`4 ∤ e_j(T)`) that this suggested is **false** — see §57.

**§54 The Frobenius tower** `[P]`. `e_j^{(n)}(T) = e_j^{(2n)}(T̃)² + 2(−1)^j Σ_{i<j}(−1)^i e_i e_{2j−i}`
— **layer 2 at conductor `n` is layer 1 at `2n`** for the same integer set. Digit formula
`d_m = #{S : |S| = j, m ⊆_bits ΣS} mod 2`; **shallow law** `v(e_j(T)) = min{m < h : d_m = 1}`.
Identified in the literature review as literally **Coleman's norm operator at `p = 2`**.
`[X]` The "norm-coherent family" reading of it was withdrawn in §60(e) — the norm is in the
*evaluation* variable.

**§55–56 The carry law, the half-arc identity, the integer form** `[P]` `[T]`. In `𝔽₂[ℤ/h]`,
`4 ∣ e_j(T) ⟺` deep and `w ≡ u^{h/2}ρ`. Antipodally closed sets **satisfy** the half-arc identity;
fold-injective sets never do at `n ≤ 32` — **but one does at `n = 64`**. Integer form: `z^h ≡ 2(1+z^{h/2}) mod 4`;
`e_j(T) ≡ Σ_{m<h} C_m z^m mod 4`, `C_m = D_m + 2D_{h+m} + 2[m ≥ h/2]D_{m+h/2}`, `D_m = Σ_{|S|=j} binom(ΣS, m)`.
This is the most elementary form of `(K1)`.

**§57 The ground state, and a refutation** `[P]` `[X]`. By `q`-binomial + Kummer:
> **`v(e_l([0,h))) = h − 2^{v₂(l)}`, `0 < l < h`** — the ground-state law.

`E_H(X)E_H(−X) = 1 − X^n`, and every fold-injective `T` is `E_H·E_s(−X)/(E_W E_s)`.
`[X]` **`(K1⁺)` is false**: `T = [0,32)∖{0,16}` at `n = 64`, `j = 15`, has `e₁₅(T) ≠ 0` but every
coefficient `≡ 0 mod 4` (`v = 64 = 2h`).

**§58 The exact growth law** `[P]` `[M]` `[X]`. On the rigid family `T_h = [0,h)∖{0,h/2}`,
`j = h/2 − 1`. **`[X]` Corrected 2026-09-08:** the first draft of this entry transcribed only the
`min(…)` formula and dropped the two branches that give it meaning. `STATE.md`'s own §58 paragraph
carries them: split `e_j = P + ζQ` on even/odd coefficient indices, so `v(e_j) = min(v(P), v(ζQ))`,
with `v(ζQ_j) = h + 2^{v₂(j+1)+1} − 6 (+h/2` at the middle`)` — **the `Q`-law**, the remaining
symbolic step — and `v(P_mid)` the self-similar branch. See §9's third pass and NS1004 §11:
> **`M(h) = min(h/2 + 2M(h/2), 5h/2 − 6)`, `M(4) = 2`; `M = 2, 8, 24, 64, 154, 314, 634, 1274`
> at `h = 4..512`; `M(h) = 5h/2 − 6` for `h ≥ 64`.**

**The depth saturates at 2.** `[X]` §57's "unbounded" reading is retracted — it was an extrapolation
from five points contradicted by the sixth. *This is the fact that makes a ceiling argument possible
at all*: `5h/2 − 6 < 3h`.

**§63 The depth-2 sections are a linear subspace** `[P]` `[T]`. By §53 mod 4, once `4 ∣ e_j(V)`,
`4 ∣ e_j(T_s) ⟺ Σ_{v∈s} w̄_v = 0` in `𝔽₂[z]/(z^h)` — **`𝔽₂`-linear**, so the depth-2 sections are
`ker L_V`. For the rigid fold, `rank L_V = h/8 + 2` (`6, 10, 18` at `h = 32, 64, 128`).

**§64 The kernel laws are carried by the shallow term** `[P]` `[T]`. The section map splits exactly
into a **shallow** term `g_N(v)` (no ground-state records) and a **deep** term `D(v)` (which
vanishes on every even `v`). Proved: `4 ∣ v ⟹ g_N(v) = 0`; and for `v ≡ 2 mod 4`,
`g_N(v) = ∏_k(1 + u^{4·2^k}) = z^{h−4}`, so **`w̄_v = z^{h−4}(1+z²)`** exactly.

**§67 All four kernel laws are theorems** `[P]` `[T]`. From shift invariance of `H` and the
consecutive-layer identity `(1 + u^vX)E_{V∖v}(X) = E_H(X)/((1+X)(1+u^{h/2}X))`:
ground state `ē_l(H) ∈ z^{h−2^{v₂(l)}}A`; **reflection** `w̄_v + w̄_{−v} = 0` (because
`R_H = (h/4)z^{h−1} = 0`); **pairing** `w̄_a + w̄_{h/2−a} = z^{h−2}(1+z)` for odd `a`; and
`rank L_V ≤ h/8 + 2`. Plus, for **every** fold, the **full-section identity**:
> `ē_j(T) ≡ h_j(W) mod z^{h/2}`, `W` the fold's complement —
> **depth `≥ 1` depends on the fold alone**, not the section.

**§68 The two-point depth-1 law** `[P]` `[T]`. For `V = ℤ/h∖{a,b}`, with `e = v₂(a−b)`,
`b = v₂(j+1)`, `h ≥ 8`:
> **`2 ∣ e_j(T) ⟺ v₂(j+1) + v₂(a−b) ≥ log₂h + 1`**,
> with exact order of the shadow otherwise (`2^e(2^b−1)` if `e+b < log₂h`; `h − 2^e` if `e+b = log₂h`).

The antipodal coset is the **unique** pair with the lowest threshold — *the structural reason the
rigid family is the worst case.* Notably, **the ties that block the general Toeplitz argument are
here resolved**, by parity of their count among the odd indices.

**§69 The depth-2 locus, exactly — and a refutation** `[T]` `[X]`. Whether some section over `V`
reaches depth 2 on layer `j` is `τ_{V,j} := (e_j(V)/2) mod 2 ∈ im L_V` — one vector against one
subspace, decidable for every section at once. For two removed points at `h ≤ 128`: exactly the
middle layer, over exactly the folds with **`16 ∣ (a−b)`**. Three removed points: never, at `h ≤ 64`.

`[X]` **§63's `(DR′)` (antipodal cosets only) is false from `h = 64` on** — `{0,16}` carries
depth-2 sections at `h = 64` (`v = 138`) and `{0,16}`, `{0,32}` at `h = 128` (`v = 266, 282`), all
still `< 5h/2 − 6 < 3h`. Corrected:
> **`(DR₂)` `[C]`: `4 ∣ e_j(T)` ⟹ the fold misses exactly two points `a, b` with `16 ∣ (a−b)`, and
> `j = h/2 − 1`.**

**The route this opened** (§62): `(DR₂)` + §58's exact law `5h/2 − 6 < 3h` would give
**`(K1⁺⁺)`: `8 ∤ e_j(T)`**, hence `(K1)` at every conductor at once — a classification, not a
count. `[X]` **But `(DR₂)` is itself false** — see §70.

**§70 Divided differences, the Taylor form, and a second correction** `[P]` `[T]` `[X]`.
Partial fractions make **every record with `w` removed points a divided difference of unit
one-point records**: `e_j(T) = Σ_w c_w e_j(S∖γ_w)`, with `e_j(S∖γ) = p_j(γ)` a polynomial in the
removed root. For two points this gives a Taylor form with Hasse derivatives,
`e_j(T) = Σ_{k≥1} D^k q(α)(απ)^{k−1}` in `π = ζ^{−d} − 1`, whose terms are multiple-removal
records, and hence

> **`v(e_j(T)) = v(q(α) − q(β)) − 2^{v₂ d}`.**

`[X]` **§69's `(DR₂)` is false**: applying §69's exact test to *four*-point folds finds depth-2
sections over `{0, c, 2c, c + h/2}` on layer `h/2 − 2` (`v = 64` at `h = 32`; `128, 144, 136, 128`
at `h = 64`), verified by exact valuation. What survives, and is now the statement carrying the
route: **every depth-2 value ever seen lies in `[2h, 5h/2 − 6]`**, sectioned maxima at `h = 64`
being `144, 150 < 154`. So `(K1⁺⁺)` — **depth `≤ 2`** — stands, and the depth-2 locus is an
**exact finite test per conductor** rather than a classification.

---

## §5. The finite-field form, and why the prize's own field is the trivial case

**NS1003 §66** `[P]` `[T]`. Let `μ_n ⊂ 𝔽_{p^f}^×`, `f = ord_n(p)`, `f₀ : ℤ/n → 𝔽_p`.

> **(i) Frobenius closure.** `f̂₀(i) = 0 ⟹ f̂₀(pi) = 0`; the zero set is a union of `⟨p⟩`-orbits.
> **(ii) Shell theorem.** With `e(p) = min{e ≤ m : 1 + 2^eℤ/n ⊆ ⟨p⟩}` (`= v₂(p−1)` for `p ≡ 1 mod 4`,
> `= v₂(p+1)+1` for `p ≡ 3 mod 4`, capped at `m`), a gap of `a` frequencies closes every shell with
> **`2^{s+e(p)} ≤ a`** — and this is **sharp**. The field loses exactly `e(p) − 1` levels of the
> fold tower on a generic window, `e(p)` on the top window.
> **(iii) The classes that lose everything.** `e(p) = m ⟺ p ≡ 1, −1, n/2 − 1 (mod n)` — **the
> NTT-friendly and circle-friendly primes.**

At the prize's field `⟨p⟩ = 1`: *the mechanism is not weak, it is identically trivial.* A symmetry
proof of even one level at rung `2^{13}` would need the code in `𝔽_{p^{128}}`. **The smooth domain
in the prime field is the negation of the only symmetry a finite field has.**

This is the `T3` delineation of the flagship ledger made exact. It **proves nothing at `p`** — it
says where the symmetry half of safety exists, and that it does not exist at the prize's field.
Which is precisely why the named prime admits only the norm (ineffective at conductor `n`) or a
finite certificate.

---

## §6. The named prime

**§59 `(C𝔭)` is an ideal-lattice count** `[P]` `[T]`. `det L = p` forces the `y_i` to be a
half-system, so the monomials are the power basis up to signs and the box maps onto itself:
> **`L = 𝔭 = (p, ζ − g)`**, the prime ideal of `ℤ[ζ_{2h}]` in the power basis, `N(𝔭) = p`.

`2h ∣ p−1` ⟹ `p` splits completely, `Gal` is simply transitive on the `h` primes and preserves the
box, so **all `h` box-counts are equal**.

> **Energy floor** `[P]`: `p = N(𝔭) ∣ N(α) ≠ 0` and `|N(α)| ≤ ‖v‖₂^h` (resultant–Mahler + Landau)
> give **`Σ v_i² ≥ p^{2/h}`** — at the prize `≥ 16`, attained. **The first effective, unconditional
> statement at the named prime**; it certifies `2^{78.6}` box vectors as non-relations, more than the
> whole `2^{67}` budget.

Lying in `k` primes needs `p^{2k/h}`, so `k = 3` is impossible and `T = hA − B` exactly.

**Two whole classes of argument priced out, with exact deficits** `[P]`:
- **packing/Minkowski**: needs `λ₁ ≥ 103.5`, Minkowski gives `≤ 44.98` — fails by `2^{61.6}`,
  **for every prime of this size**;
- **absolute values**: `(𝔼|D|)^h = 1.6422^{128} = 2^{91.6}` against `2^{67}` — overshoot `2^{24.6}`.

> **`(C𝔭)` is a phase-cancellation statement, not a size statement.**

**`[X]` Priority correction (recovery pass, 2026-09-08).** §59 banks the energy floor as "the first
effective, unconditional statement at the named prime." It is not the first. **O026 §104**
(`e8c16857`, three days earlier) already identifies the kernel lattice as the prime ideal
`𝔭 = (p, ζ−g)` in the power basis and proves `λ₁(Λ)² ≥ p^{2/L}` by Minkowski/AM–GM, with
`p^{2/L} = 16` for every field at the arena `L = ½log₂p` — the same ideal, the same bound, the
same numeric value at the same rank; `THE_PROOF.md` credits it further back still, as "R404's
weight floor, derived in two lines." §59's genuine additions are the Galois-transitivity argument
(all `h` box-counts equal) and the two exactly priced-out routes. *This is the clearest single
instance of the loss this document exists to repair: a headline result rediscovered three days
later, in a different vocabulary, and banked as a first.*

**O026 §106 `[P as marked]`, unexploited.** The same arc proved, **for every deployed field**, that
the safety obligation at the unramified place is exactly *"no ternary vector in the prime ideal
`𝔭 = (p, ζ−g)`"*, and that Minkowski certifies it iff `p > L^{L/2}` — never at the answer rung
(`L = ½log₂p`) but at rank `64` for 256-bit fields, `16` for Goldilocks, `8` for BabyBear. Hence
**correlated agreement holds unconditionally one rank-bracket below `δ*`**, at
`δ' = 1 − ρ − a'/n` with `a' = 8193 / 32769 / 65537`, **beyond Johnson in every menu row**, leaving
the band `(δ', δ*)` — of width `a*/n ≈ 3.9 × 10⁻³` — conditional on per-prime dissociativity.
Two independent arcs thus landed on the same prime ideal at the same rung `a* = 8193` for
BLS12-381, which is real convergent evidence rather than a naming artifact. **Open and concrete:
whether §106's `L_cert(p)` bracket and §62's dimension-82 BKZ certificate certify the *same*
lattice at different rigor levels, or different lattices sharing `𝔭`, has never been checked.**

**§60–§61 The certificate, sharpened** `[P]` `[T]` `[X]`. The certificate coordinates are forced;
the only freedom is the subfamily on which injectivity is claimed, and injectivity mod `p` is
exactly `L_I ∩ [−2,2]^I = {0}`. `[X]` The sign condition costs a factor **2, not `2^8`** (it is a
condition on the coset set, not the ternary signature), superseding §60(b)'s `|I| = 86`:
> **the finite certificate is `λ₁(L_I) > 18.11` in dimension 82** (Gaussian `18.89`, ratio `1.043`),
> the admissible family having `2^{127.97} ≥ 2^{126.857}` members.

**§62 The first certified radii** `[T]` `[C]`. Exact unpruned enumeration on BKZ-40 bases
**certifies `λ₁(L_I) > 12`** at `p = r_BLS12-381` for `I = [0,82)` and two random 82-subsets,
reproducibly. Effective content: **no two admissible certificates differing in at most 36 of the 82
coordinates collide mod `p`** — 9× beyond the energy floor. Cost grows as `R^{22}`: radius 14 ≈ 1 h,
16 ≈ 1 d, the full `18.11` ≈ two weeks of one core (a BKZ-60+ basis cuts that by orders of
magnitude); expected to hold with probability ≈ `1 − 2^{−9}`.

**The `√p` coincidence** `[D]` §60: the budget is `p^{0.498}` and a `√p`-family has difference
radius equal to `λ₁^{GH}` to three decimals — **emptiness and counting cross over exactly at the
prize.** That is not an accident of the parameters; it is why the named prime is hard.

---

## §7. The attack half

**Unconditional over `ℚ̄`, closed form, all four rates, no enumeration anywhere** `[P]` `[T]` §31.

The certificate of the extremal line is a **subset sum of roots of unity**, so every census in the
campaign is a distinct-subset-sums count, which **Lam–Leung** evaluates in closed form: `3^{N/2}`,
and `cen(h,s) = Σ_{u≥d, u≡d (2)} binom(h,u) 2^{h−u}` under the rate's size constraint. Hence:

- `(E1)` needs no enumeration;
- the answer point is closed form at `ρ = 1/2, 1/4, 1/8, 1/16` (the table in §0);
- the attack at every rung `< a*` is the explicit two-term line `x^{k+M} + εx^{n−M}` (O026 §115(b));
- **the named prime enters the attack only through `(C𝔭)`.**

Supporting: the defect count `q + L ≤ M − 1` `[P]` §30, sharp; block rigidity's affine branch
**proved at the prize's own parameters** (`n = 2^{20}`, `M = 2^{13}`) with no fold tower, no 2-adic
input `[P]` NS1002 §24; and the master congruence / star identity, which **removed the
Poonen–Rubinstein citation** the earlier chain depended on `[P]` NS1002 §21.

---

## §8. The residue — exactly what is missing

*Each item is a standalone proposition. Nothing else is open.*

> **`(K1)`** — fold-injective `T ⊂ ℤ/2^m` ⟹ `e_j(T) ≠ 0` for every `j`.
> **Known:** `j ≤ 3` unconditionally; every `n ≤ 32`; `safety(j)` is a finite verification for each
> fixed `j`; `j = 4` down to 25 masses. **Open** in general.
> *Why it is exactly one bit short* (THE_COMPLETE_CHAIN §5): Prony/Vandermonde closes as soon as the
> window reaches `L ≥ k − 2g`; the mirror symmetry forces `L ≤ k − 2g − 1`. **Off by one, and the
> equality case is precisely the coset.** The subgroup families are the extremal configurations for
> spectral-sparsity uniqueness. Three faces (ramified, archimedean, Turán) fail at the *same* place:
> the middle coefficient `j ≈ k/2`, gap position `g ≈ √k`. The missing input is a **second-order
> Frenkel** — the next `𝔭`-adic layer when the parity count is even.

> **`(KS)` the keystone monovariant.** §42 proves the depth-`d` system invertible, so safety needs a
> descent with a monovariant, and mass is the only quantity the butterfly conserves exactly. Named
> "the single highest-leverage open statement in the campaign." **Open.**

> **`(CT)` the cross-term problem.** The `L²` recursion is Pascal-on-average
> (`mean_a‖e_r(V∪{a})‖² = ‖e_r(V)‖² + ‖e_{r−1}(V)‖²`), so everything turns on
> `⟨e_r(V), ξ^a e_{r−1}(V)⟩`. "The sharpest form of the core problem the campaign has." **Open.**

> **`(TOE)`.** For `E_S(X)H(X)`, `S` pair-free, `deg H = q < |S|`: the pierced record has a gap `≤ q`
> — no `(q+1)`-minor of the Toeplitz matrix of records vanishes. True where tested at `n = 16`;
> **the unrestricted form was refuted** (NS1002 §27(d)); the tie locus grows with the minor. **Open.**

> **`(K1⁺⁺)` — depth `≤ 2`.** `8 ∤ e_j(T)` for every fold-injective `T`. With §58's exact law
> `5h/2 − 6 < 3h` this gives `(K1)` at every conductor at once.
> **Known:** every depth-2 value ever computed lies in `[2h, 5h/2 − 6]`; no depth 3 at `h = 128`
> over two- or three-point defects; the depth-2 locus is an exact finite test per conductor (§69),
> and §70 gives the divided-difference/Taylor calculus for the records that enter it. **Open.**
> `[X]` The two attempts to replace this by a *classification* of the depth-2 locus both failed —
> §63's `(DR′)` (killed by §69) and §69's `(DR₂)` (killed by §70) — each by widening the family of
> folds tested. See §9.

> **`(K2)` = `(C𝔭)`.** `#(𝔭 ∩ [−2,2]^{128}) ≤ 2^{67}` at `r_BLS12-381`. Reduced to a finite
> certificate `λ₁(L_I) > 18.11` in dimension 82; **certified to radius 12**. A phase-cancellation
> statement; packing and absolute-value routes priced out exactly. **Open.**

> **`s' ≠ 1`** — the first branch of block rigidity (§33). Both branches are now the single
> statement `ord₀ ρ̃ ≠ 1`. **Open.**

> **`(E2)`, `(E4)`** — the `𝔽_p` row of the `(S)`/`(C)` square. **Open.**
> **O5** the menu (other `ρ` rows, intermediate rungs) — bookkeeping. **O6** list-side interleaving.
> **Propagation** (NS1001 §14(b),(e)) — **untouched.**

---

## §9. The do-not-repeat ledger

*Refuted routes and priced-out mechanisms. Read before proposing anything.*

**Retractions, later-statement-wins.** `[X]` §70 kills §69's `(DR₂)` (four-point folds
`{0,c,2c,c+h/2}` reach depth 2 on layer `h/2 − 2`). `[X]` §69 kills §63's `(DR′)` (its `n = 64`
test was one conductor too low). `[X]` §58 corrects §57's "unbounded depth" — depth saturates at 2. `[X]` §57
kills `(K1⁺)` (`T = [0,32)∖{0,16}`, `j = 15`, `n = 64`). `[X]` §43(e) kills §42(g)'s "the keystone
is a sparsity statement" — reach decays `100% → 96.8% → 54.8%` at `n = 16, 32, 64`. `[X]` §45 kills
§44(c)(ii)'s field descent: the hypothesis is constant modulus, which is *horizontal* in `c`, and
field descent needs a *vertical* statement. `[X]` §61 supersedes §60(b)'s `|I| = 86`. `[X]` §60(e)
withdraws the Coleman "norm-coherent family" reading. `[X]` §36 kills two mod-2 exceptional-set
conjectures (periodic; sumset) — and `N = 8` is a misleading horizon, at `N = 16` `400` of `452`
are aperiodic. `[X]` the constant-modulus form of unit collapse is false (`V = {0,1} ⊂ ℤ/4`).
`[X]` O026 §164 kills §163(b)'s Cauchy–Schwarz reduction; O026 §163 kills §146(a)'s harmlessness.

**Structural impossibilities — do not attempt.**

- **No argument factoring through reduction mod 2 can prove §99** (§29(e)): the mod-2 shadow
  `ℤ[ζ_n]/2 = 𝔽₂[ℤ/(n/2)]` is strictly weaker — 4 fold-injective counterexamples at `n = 16`, 564 at
  `n = 32`.
- **No inconsistency in the depth-`d` butterfly system** (§42(d),(e)): it is invertible for every
  fold-injective `T`.
- **No third Galois mechanism** (§46(b)): `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩`, so duality and Newton are all
  there is. Horizontal `= ⟨−1⟩`, vertical `= ⟨3⟩`.
- **No geometric/convexity/potential-theory proof of `(K1)`** (§51): it is **false for real weights**
  (`{0,2,5}`, `a = (1,1,√2)`), so `(K1)` is `ℚ`-linear in an essential way.
- **No hardness assumption can substitute for the count** (§46(a)): `(E0)` is information-theoretic,
  the SIS regime is inverted, and hardness of search never implies non-existence. SWIFFT is a hash
  on literally our ring but its safety theorem points the wrong way.
- **No purely digital `ε` bound exists**: `ℤ[ζ_n]` at the prime above 2 contains no `p`, so a digital
  argument concludes `ε ≤ 1` or `ε = 0`, and `ε = 0` is false.
- **No prime-counting/Markov density argument** is admissible: the prize names a *given* field; a
  density result says nothing about a named prime.
- **The parity lever is exhausted** (§47): the parity/unit engine rediscovers every hand kill and
  yields exactly `k = 9` and nothing more; the two faces meet precisely in the mod-2 shadow that
  §29(e) proved too weak.
- **Sparsity does not close safety(`j`)** (§43(e)); the fibre-size multiset is an exact affine
  invariant, so **do not search the dilation orbit** for a sparser presentation (§43(d)).
- **Do not extrapolate growth laws from fewer than seven points** — §57's error, caught by §58.
- **Do not classify the depth-2 locus from a truncated family.** It has now been mis-classified
  twice, each time by testing too narrow a family and each time refuted within a day: §63's
  `(DR′)` (antipodal cosets only) died at `h = 64` on two-point folds with `16 ∣ d`; §69's
  `(DR₂)` (two removed points) died on four-point folds `{0,c,2c,c+h/2}`. The pattern is the same
  as §57→§58's growth-law error. **Widen the family and the conductor before conjecturing a
  classification** — and prefer the *inequality* `(K1⁺⁺)` (depth `≤ 2`, values in `[2h, 5h/2−6]`),
  which has survived both refutations, over any statement naming which folds are extremal.
- **`[!]` "K1" names three different open statements in this repo.** NS1003's `(K1)` is fold-injective
  non-vanishing of `e_j(T)`. `CHAIN.md`/`FRONTIER.md`'s **`Q.K1_kernel_law`** is *"is every kernel vector
  a symmetry — rank `= 2t − 1 − #(independent local symmetries)"*, classically **Prouhet rigidity on
  2-power domains**, and it comes with its own warning that *"the budget CANNOT close on K1 alone"*
  (its partner is `Q.K6_fibre_law`, per-stratum image bounds). `FRONTIER.md`'s **`Q.keystone`** splits
  `|F_j|` for odd `j` into a third pair also called `K1`/`K2`. **Never cite "K1" bare.**
- **A margin of `x` bits is a distance in `n` to a cliff**, so *any argument that proves safety
  robustly in `n` is wrong.* A free correctness test for every candidate proof.

### The recovery pass over the retired arcs (2026-09-08)

*Eight retired-but-not-refuted bricks, each read in its own note and asked one question: does it
close, shorten, or bear on a currently-open link? Six are independent, and the reasons are worth
more than the hits.*

> **The standing objection, stated once so it is not re-litigated per brick.** Four of the eight
> (S142, S138, S151, and S028's positive face) live **entirely inside the ramified place** — the
> shadow ring `ℤ[ζ]/(2) = 𝔽₂[z]/(z^h)`, or a divisibility test in `𝔭` — with **no archimedean
> ingredient at all**. NS1003 has since shown twice (§29(e), §47(f)) that the ramified place alone
> is provably insufficient to decide the keystone: the archimedean face is not an optional
> strengthening but a necessary second input. **That single fact is why none of the four closes or
> shortens anything, and it is the standing objection to any future retired-brick recovery.**

| brick | target link | verdict | reason |
|---|---|---|---|
| S142 mass quantization | `(KS)` | **independent** | a genuine monovariant, but a *conductor* induction for `j = 3` alone (the cube cocycle `c(f) = f³+σ₃(f)`), inside the mod-2 shadow, never generalized past `j = 3` even within its own arc — S151 leaves `j ≥ 2` queued. `(KS)` needs a monovariant for the *depth-`d` butterfly*, indexed by `j`. |
| S138 minimal-mass safety | safety(4)'s 25 masses | **independent** | wrong `j` (it is safety(3), now closed outright by §39) *and* wrong mass — 6 is not among the 25 open `j = 4` masses. **Do not port mass results across `j`.** |
| S151 `(MK)` + section-word lemma | §53's section ladder | **independent — a false friend** | "section" means a *full residue class* there (completeness is what pins the depth) and an *arbitrary perturbing subset* in §53. The hypothesis does not transfer. |
| S028 TIV bridge | `(C𝔭)` | **bears on — but a different object** | see below |
| O026 §161 layer theorem | `(K2)` | **bears on structurally; shortens nothing** | reaches the same *shape* — a char-0 count forces safety for all large smooth primes, leaving an effectivity gap — by Schubert calculus on Plücker coordinates, in a vocabulary none of whose numbers translate into `𝔭`, dimension 82, radius 18.11 without full re-derivation. A real convergence, not a transfer. |
| O026 §106 Minkowski bracket | `(K2)` | **bears on — the strongest hit** | see §6 |
| O026 §147 locator-spanning | `(TOE)` | **independent** | it rules out a form vanishing *identically across a family*; `(TOE)` needs the value of a manifestly-nonzero form at *one specific point*. Different logical type — **do not attempt `(TOE)`'s tie locus by a spanning/Nullstellensatz argument.** |
| O026 §154 energy bound | `(CT)` | **independent (family resemblance only)** | same mechanism class as §40 — an archimedean 4th-moment/power-mean bound — but it bounds the *coefficient weight of a ternary element* for attack-census bookkeeping, not `|T|` from `e_j(T) = 0`. No transferable formula. |

> **The dictionary error this pass caught.** `(C𝔭)` and **TIV** were being treated as one row. They
> are two different named-prime objects: TIV is *record-silence at rung 3* — is `e_j(T)` divisible
> by `p` — while `(C𝔭)` is the *certificate-collision census at rung 8193*, about `e₁` of a coset
> set. S028's bridge is about TIV, not `(C𝔭)`. §1 is corrected.
>
> **And the live, already-proved result that correction exposes:** **O026 §100** (`bed97241`) proves
> — unconditionally, by a Galois transfer identity plus the product formula — that the fraction of
> `𝔭`-silent pair-free configurations is `≤ (5/2)log_p n`, i.e. **at most `5/64` in the prize
> regime, for every deployed prime**. Its hypothesis was ℤ-safety(3), which NS1003 §39 has since
> made unconditional for every `h`. So the chain **S028 → O026 §100 → NS1003 §39 closes**, and its
> conclusion — the first proved quantitative statement on the modular half — **has never been
> restated in NS1003 vocabulary.** Far from the `≈ 1/p` budget, but proved.

### The second recovery pass — the Boolean / digit lane (2026-09-08)

*The first pass audited eight retired **results**. It did not audit a retired **language**. The O
lane's canonical document `THE_BOOLEAN_CHART.md` (O001, 2026-09-01) was cited in this file's source
list at §16 only — its §§1–8, the chart itself, were absent from the dictionary. §1b is the
correction. Four findings, one of them a correction to this document's own recent work.*

**1. `[X]` NS1004 re-derived a proved corpus law without knowing it.** The valuation algorithm used
throughout `ns1004a`–`ns1004g` — *"in the π-basis the values `d·v_p(c_k) + k` are pairwise distinct
mod `d`, so there are no ties and `v = min_k(d·v_p(c_k)+k)`"* — **is** `M.escape_digit_law`
(O026 §38, `THE_BOOLEAN_CHART.md` §16), tagged `PROVED`/`LIVE` in `corpus/views/ATLAS.md`, stated
there as `v_π = min_k(k + h·v₂(a_k))`. It was presented in the NS1004 harness headers as a trick of
that lane's own. **It is not new.** What survives as NS1004's own is only the *generalization*: the
same law for every `j` (not just `j = 3`) and at every prime power (`d = φ(p^m)` in place of `h`).
The harness docstrings are corrected in place. *This is the third time in the campaign that a lane
re-derived another lane's banked law; the standing lesson — read `THE_BOOLEAN_CHART.md` and
`corpus/views/ATLAS.md` before naming a tool — is now written in §9 rather than learned again.*

**2. The one hit: the born bound is `(Θ1)` at `j = 3`, and three of its four edges are proved.**
`(Θ1)`/`(K1⁺⁺)` asks for **bounded depth, uniformly in the conductor**. `THE_BOOLEAN_CHART.md` §16
states exactly that shape at `j = 3` — *every mixed-parity member has escape depth `d* ≤ 5`, at
every conductor* — and unlike every other bounded-depth claim in this campaign it is **not** a
sampled classification: the lift edge doubles exactly `[P]`, the **padding** edge is proved
(O026 §25), the **cross-pair** edge is proved (O026 §26), and the deep branch is *enumerated
complete* at `h = 64` and `h = 128` because `K_n = ker(σ₃−3)` is polynomial (`|K_n| = n³/16`). Only
case (i) and the even-split law remain. **This is the template `(Θ1)` has been missing** — and it is
a template, not a transfer: it is `j = 3`-only, and §9's standing objection applies (it lives
entirely in the ramified place, with no archimedean ingredient, which §29(e)/§47(f) show is
necessary). *Read it for its shape — edge-by-edge, with the deep branch made finite by a kernel —
not for its numbers.*

**3. `[D]` The two lanes together make the open problem's shape quantitative.** Put §16's bound and
§58's growth law in the same normalization (layer `= h`, conductor `2h`):

| `j` | the cap | depth | **excess above the last full layer** |
|---|---|---|---|
| `3` | `v(ē₃(T)) ≤ h + 5` (born bound `[M]`, three edges `[P]`) | 1 | **`5` — an absolute constant** |
| `h/2 − 1` | `M(h) = 5h/2 − 6` (§58 `[M]`) | 2 | **`h/2 − 6` — `Θ(h)`** |

So a cap exists at **both** ends of the `j` range, and what degrades with `j` is not its existence
but its excess term: `O(1)` at the bottom rung, `Θ(h)` at the middle layer. `(Θ1)` asserts the
*depth* stays `≤ 2` throughout — i.e. that the excess never reaches a third layer. **The open
problem "why does the cancellation cap at `4h − 12`" is the middle-layer instance of a phenomenon
whose bottom-rung instance is largely proved.** `[D]` — a reading across two lanes' normalizations,
not a theorem, and the two `j`'s are not connected by any argument yet. It is the first statement
this campaign has that makes the cap look like one law rather than two coincidences.

### The fourth recovery pass — the August corpus (2026-09-08)

*`notes/` swept end to end, 2385 files, dated against `git log --diff-filter=A`. "Fold-injective" is
coined only from 2026-09-02, so it returns no earlier hits by construction; the **object** has a dense
August history under "pair-free", "the Keystone", "safety". None of it is cited by NS1003, NS1004,
O026 or this document. Detail and quotes: NS1004 §12.*

> **`(T4)` is proved at `j = 1`, and has been since 2026-08-11.** `ORCH_the_submask_inversion.md`
> (their `u = n = 2h`, `λ = 1−ζ`, `v(2) = h` — our normalization). With `N_m(S) := #{q ∈ S : m ⊆_bits q} mod 2`:
> **Thm 34** `N_m(S) = 0` for all `m < u/2` ⟺ `S` antipodally closed; **Thm 35** `v_λ(σ₁(S)) = min{m : N_m(S) = 1}`;
> **Cor 35.1** *"`v_λ(σ₁(S)) ≤ u/2 − 1` or `σ₁(S) = 0`."* Exact at `u = 8, 16, 32`.
> So for fold-injective `T`: `e₁(T) ≠ 0` **and `v(e₁(T)) ≤ h − 1`** — `(T4)` at `j = 1`, with a ceiling
> that §38's safety(1) does not give. The number `h − 1` is also the maximum of §57's ground-state law
> and of NS1004 §7's `q − p^{v_p(l)}`: three routes, same ceiling.

**`[X]` And why it stops — the obstruction has a name.** That note's own §0(b): *"**Only `j = 1` is
wraparound-free**, because `q < u` for every `q ∈ S`."* At `j ≥ 2` the subset sums exceed `u`, `ζ^{ΣS'}`
wraps, the finite `λ`-expansion is no longer exact, and the general-`j` formula is **false**. Any
general-`j` `(T4)` must handle wraparound past the horizon; §§1–9 of NS1004 never knew this had a name.

**A second proved law, reused in the S-series and never connected here** `[P]`.
`ORCH_the_valuation_ladder.md` **Theorem 41**: for non-lift `A` at shape `a = u/2−2`, `s := v_λ(σ₁(A))`,
`v_λ(σ_j) = s` for `j ≡ 1 (mod 4)` and `> s` for `j ≡ 3 (mod 4)` — strong induction on odd `j`, Newton
split by the parity of `m`, the Galois handle `p_m = τ_m(σ₁)`, and the fact that even power sums live in
`ℤ[ζ_{u/2}]` where valuations are even. Verified `u = 16, 32, 64`; imported by S044. Hence
`v_λ(σ_j) ≠ v_λ(σ_{j+2})` always. **This is the closest thing to `(KS)` outside the `j = 3` cocycle** —
a parity class of `j` forcing strict separation — and §9's "no `j`-indexed monovariant anywhere in the
corpus" is corrected: there is one, at odd `j`, for one shape.

**`[X]` The Iwasawa lane is closed three times, independently.** `rung_as_norm_divisibility.md`
(2026-07-21) engages Sinnott / Ferrero–Washington `μ = 0` and diagnoses the failure — *"the fold's
term-growth `6→18` per level — a non-linear recurrence … precisely the obstruction to a
constant-coefficient linear recurrence (= to rationality)"*; `lambda_module_stability.md` (2026-08-04)
measures a level-graded 2-power tower with the same `Λ = ℤ₂[[T]]` machinery and returns a **"SHARP
NULL"**; the 2026-09-08 review adds *"§58's `5h/2 − 6` is not an Iwasawa `μp^a + λa + ν`"*. **Do not reopen.**

**`[!]` An open three-point fit that is `M(h)`'s twin.** The August cluster conjectures
`D(u) = (κ−1)(κ−2)` for measured `σ₁`-depths `D = 2, 6, 12` at `u = 8, 16, 32`, against Cor 35.1's proved
ceiling `u/2 − 1 = 3, 7, 15`, warning in every file that it is *"a fit to three points, nothing more."*
Unresolved through 2026-08-28, and never connected to `M(h)` despite the identical shape.

**`[!]` The systemic finding.** `HANDOFF_ONE_VALUATION_20260828.md` — an active multi-week campaign on
this exact object, with its own self-refutation at R638 (*"the parity dichotomy REFUTED by the complete
`h = 32` census — 384 of 656 collisions have both parity classes proper"*) — the `ROUND602`–`ROUND638`
cluster, `ORCH_the_submask_inversion.md`, `ORCH_the_valuation_ladder.md` and
`V2_iterated_fold_law_20260813.md` (Theorem V, a **third** independent proof of the digit/Lucas
valuation rule, with `v₂(d₁(A)) ≤ n/2 − 1`) are cited by **none** of NS1003, NS1004, O026 or this file.
**NS1003 §30 re-derives Lucas/Kummer submask machinery built, tested and partly falsified a month
earlier.** With §9's escape-digit law and the `P/Q` split already in `STATE.md`, that is three
rediscoveries in three days — not three accidents.

### The third recovery pass — the literature brief nobody in this arc cited (2026-09-08)

*The scan that answered "is there more relevant previous work" turned up the largest single miss:
`notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`, `notes/LITREVIEW_20260908_smooth_domain.md`
and the six scanner files in `notes/litreview_20260908/` — written for **exactly** the open problem
this document ends on, and cited by **neither** this file nor NS1004 §§1–10 (zero occurrences).*

**The four targets, as the brief already names them:**

| | statement |
|---|---|
| `(T1)` | `(K1)` for all `m` (proved `m ≤ 5`) |
| `(T2)` | **the `Q`-law as a theorem — which makes `M(h) = 5h/2 − 6` a theorem** |
| `(T3)` | is there any fold-injective `T` with `8 ∣ e_j(T)` (depth 3)? None known |
| `(T4)` | *"a uniform upper bound `v₂(e_j(T)) ≤ C` for fold-injective `T` and `0 < j < |T|` **proves `(K1)` outright**"* — the opposite direction from every divisibility theorem |

**The `Q`-law, verified here** `[T]` (NS1004 §11, `ns1004h_q_law.py`). Split `e_j = P + ζQ` along
`ℤ[ζ] = ℤ[ξ] ⊕ ζℤ[ξ]`, `ξ = ζ²`. For every odd `j`, `b = v₂(j+1)`:
`v(ζQ_j) = h + 2^{b+1} − 6 + (h/2)[j = h/2−1]` — 56 instances, and at the middle layer at **seven**
conductors `h = 8…512`, where it reads exactly `5h/2 − 6`. **§58's law is `min(v(P), v(ζQ))`**, with
the crossover at `h = 64`.

> **This reframes §10's open problem.** *"Why does the cancellation cap at `4h − 12`"* presupposes a
> cap on cancellation, and there is none: `v(ζQ_mid) = 5h/2 − 6` **exactly** at all seven conductors,
> while `v(P)` grows superlinearly (`v(P)/h` = `1, 1.5, 2, 2.5, 3, 3.41, 3.45`). The depth saturates
> at 2 because the `Q` branch is an exact closed form and the `P` branch overtakes it. The open
> statement is `(T2)`: **why `5h/2 − 6`** — one finite-difference / Mahler-type identity among
> Gaussian binomials at a root of unity.

**`[X]` Two laws refuted in passing.** The brief's own `v(P_mid) = h/2 + 2M(h/2)` is false at
`h = 128, 256, 512` (it holds only while `P` is the minimum; §58's *value* law is unaffected). And a
conjecture made here, `v(P) = h(log₂h−1)/2`, fitted five points and died on the seventh — the
campaign's standing error, caught before banking rather than after.

**The tools the review ranks, none of them used by this arc:**

1. **Kliuchnikov–Maslov–Mosca 2013, Lemma 5** — a two-sided floor-function bound on the valuation of a
   *sum*, in `ℤ[ζ₈][1/√2]`; *"the only upper-bound-shaped valuation technique found anywhere in the
   review."* **Attach to `(T4)`.** (Its denominator exponent is measured against `√2`, not `(1−ζ₈)` —
   a factor of 2 in the normalization.) Companion: Forest–Gosset–Kliuchnikov–McKinnon 2015 Thm 4.1.
2. **Massey–Costello–Justesen 1973** + Lucas — exact minimum weight for the radical power
   `(z^i) ⊂ 𝔽₂[z]/(z^{2^a})`: `min_{i≤j<2^a} 2^{popcount(j)}`. The ready-made tool for §55–56's
   half-arc identity, which asks whether a word lies in a radical power.
3. **Wagon–Wilf 1994**, *When are subset sums equidistributed modulo `m`?* — an **iff** criterion via
   Gaussian-binomial/cyclotomic divisibility; *"the best match for the counting form of `(K1)` found
   anywhere."*
4. **Hasse–Schmidt generalized Leibniz rule** — §56's `D_m` are literally Hasse derivatives at 1.

**The one ceiling-shaped rung the campaign already owns, and never cites** `[P]` `[T]`. From the
review's broad sweep: our vanishing condition **is** cyclotomic divisibility of a subset-sum mask —
the object of the **integer-tiling** literature. With `A_j(x) = Σ_{|S|=j}x^{ΣS}` (`A_j(1) = binom(|T|,j)`),
`e_j(T mod 2^a) = 0 ⟺ Φ_{2^a} ∣ A_j`, and Coven–Meyerowitz Lemma 1.1(4) gives `Φ_{2^a}(1) = 2`. Hence

> **`e_j(T mod 2^a) = 0` at `r` distinct levels `a` ⟹ `2^r ∣ binom(|T|,j)`.**

Two lines from unique factorisation in `ℤ[x]`; §28(b) is `r = 1`. `experiments/ns1003aa_tiling_corollary.py`,
re-run: PASS, `{r=1: 6573, r=2: 1976, r=3: 408, r=4: 12}`, zero violations. It bounds vanishing **across
the fold tower**, not `v(e_j)` at one conductor, so it is not `(T4)` — but it is the only statement in
the corpus that bounds a *number of vanishing levels* by an independently computable arithmetic
quantity, and it is unreferenced everywhere else in this document.

**Documented dead ends — do not re-walk.** Stickelberger, Ax–Katz, McEliece, Moreno–Moreno,
Adolphson–Sperber are **lower** bounds on valuations, i.e. obstructions.
`[X]` **§58's `5h/2 − 6` is not an Iwasawa `μp^a + λa + ν`** — Weierstrass preparation over `Λ = ℤ₂[[T]]`
was transcribed from two primaries and does not give the shape needed; that closes the Λ-algebra lane.
`[X]` **`q`-Lucas is vacuous on `binom(h,l)_ζ`** — which kills the first tool anyone would reach for at
`(T2)`, since `(T2)` *is* an identity among Gaussian binomials at a root of unity. `(T4)` needs a ceiling, so
that entire family provably cannot supply it. (Aubry–Langevin 2006 is the closest published relative
of §54's digit formula and is still the wrong direction.)

**And one upgrade available now.** Delvaux–Van Barel was **obtained in full** (KU Leuven TW470, 2006),
so §51's `[S]` citation can be replaced: their Thm 5 is Chebotarev at full strength (*every* square
submatrix of `F_p`, not only the principal ones — stronger than this document assumed), and their
Lemma 8 + Thm 10 prove the "unless = cosets" shape `(K1_p)` conjectures, **for the neighbouring
object**. The benchmark any statement of `(K1)` must say what it adds to is **Meshulam 2003/2006**.

**4. Everything else in the lane is `j = 3` and is subsumed.** Safety(3) is closed unconditionally
(§39). The cocycle ratio (O026 §39) is a genuine monovariant for `j = 3` and no more — **the same
verdict §9 gave S142's mass quantization, reached independently by a second route**, which is
itself evidence the verdict is right. The even-split law is `[M]` and its proof route was refuted
(O026 §18). The conspiracy problem (S088) is a reframing of a now-closed statement. Δ, the digit
tower and the depth-`t` class-count cap are **live vocabulary with no current consumer** — §1b
records them so the next lane does not re-derive them a fourth time.

---

## §10. Status, and the loose threads

**The prize is not proved.**

| link | status |
|---|---|
| `(E0)` exact rung | **proved** — NS1001 §6 |
| `(C)` over `ℚ̄`; attack, closed form, all four rates | **proved** — NS1003 §31 |
| defect count of `(S1-rec)` | **proved** — NS1003 §30 |
| block rigidity, affine branch, at the prize | **proved** — NS1002 §24 |
| safety(1), (2), (3) | **proved** — §38, §32, O026 §79(c) |
| safety(`j`) for fixed `j` is a finite verification | **proved** — §39 |
| `(K1)` at every conductor `n ≤ 32` | **proved** — §53 |
| the spectral gap / shell closure theorem | **proved** — §65 |
| the finite-field form, sharp | **proved** — §66 |
| the kernel laws; the two-point depth-1 law | **proved** — §67, §68 |
| exact growth law; depth saturates at 2 | **proved** — §58 |
| energy floor at the named prime; `λ₁ > 12` certified in dim 82 | **proved / certified** — §59, §62 |
| **`(K1)` in general**, `(KS)`, `(CT)`, `(TOE)`, `(K1⁺⁺)` | **open** |
| **`(K2)`/`(C𝔭)`** at the named prime | **open**, certified to radius 12 of 18.11 |
| `s' ≠ 1`; `(E2)`, `(E4)`; O5, O6; propagation | **open** / untouched |

### Loose threads — the nearest things to a new result

1. **Prove the depth ceiling as an inequality, not a classification.** `(K1⁺⁺)` — depth `≤ 2`, with
   every value in `[2h, 5h/2 − 6]` — has survived both refutations that killed the classification
   attempts (§63's `(DR′)`, §69's `(DR₂)`), and with §58's `5h/2 − 6 < 3h` it alone gives `(K1)` at
   every conductor at once. **This is the shortest visible path to the safety half, and the form to
   attack it in is the bound, not the extremal family.** The tools are now in place: §70's
   divided-difference calculus writes any `w`-point record as a divided difference of unit one-point
   records, and its two-point Taylor form gives the valuation outright as
   `v(e_j(T)) = v(q(α) − q(β)) − 2^{v₂ d}`. Generalizing that valuation formula from two removed
   points to `w` — i.e. bounding the divided difference's valuation — is the concrete next step, and
   it is uniform in the family in exactly the way the classification route was not.
2. **§64's reflection and pairing on odd `v` were verified to `h = 512`, not derived** — and §67 then
   proved exactly those two laws for the rigid fold. Audit whether §67 fully discharges §64's pending
   half or whether a gap survives between them.
3. **`(TOE)`'s ties.** The tie locus grows with the minor (`5/33/56%` at sizes 2, 3, 4) and is what
   makes the general Toeplitz argument silent — but §68 *resolves* the ties in the two-point case,
   by parity of their count among the odd indices. Whether that parity mechanism generalizes is a
   precise, answerable question.
4. **Reconcile O026 §106's bracket against NS1003 §62's certificate.** Both certify a statement about
   ternary vectors in the *same* prime ideal `𝔭 = (p, ζ−g)` at the *same* rung for BLS12-381, from
   two arcs that never cited each other. Whether they are the same lattice at two rigor levels, or
   two lattices sharing `𝔭`, is concrete and answerable — and §106 additionally carries a table
   across **every** deployed field, which the NS1003 treatment does not. **Do this before writing
   any further named-prime section.**
5. **Restate O026 §100's `5/64` TIV bound in NS1003 vocabulary.** Its hypothesis is now
   unconditional (§39). It is the first proved quantitative statement on the modular half and it is
   currently invisible to the live chain.
6. `[X]` **A monovariant for `(KS)` from S142 — closed, negative.** The audit's verdict: S142's
   mass quantization *is* a genuine monovariant, but it is a conductor induction for `j = 3` alone
   inside the mod-2 shadow, and `(KS)` needs one for the depth-`d` butterfly indexed by `j`. It also
   uses no archimedean ingredient, which §29(e)/§47(f) show is necessary. **Do not re-attempt.**

---

*Sources: `notes/PRIZE_PROOF_NS1003_20260907.md` (§§29–69), `notes/HANDOFF_NS1003_20260907.md`,
`THE_COMPLETE_CHAIN.md`, `THE_GENERAL_CHAIN.md`, `PRIZE_GRAPH.md`, `STATE.md`,
`THE_BOOLEAN_CHART.md` (**all of it** — §§1–8 the chart, §§9–15 the certificate, §16 the radial
law), `corpus/views/ATLAS.md`, `notes/PRIZE_PROOF_S086`–`S088`, and the round notes of NS1001, NS1002,
NS1004 and O026. Harnesses:
`experiments/ns1003*.py`, `experiments/o026*.py`.*
