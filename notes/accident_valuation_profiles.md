# Accident valuation profiles down the ℤ₂ tower — hypothesis REFUTED, but a sharper structure found

*2026-07-21, seventh projection (empirical). Exact `ℤ[ζ_n]` valuation arithmetic (Hensel lift of the
embedding to `ℤ_p`, per-conjugate `p`-adic valuations, partial-norm profiles). Script:
`experiments/accident_valuations.py`. Companion: `foldEC_dichotomy_census.md` (the coset-concentration
census), `avg_over_p_gcd_attempt.md` (the two-form norm picture). Tags per discipline.*

Setup: an accident = a non-diagonal, non-char-0 excess solution `(a,b)∈μ_n^6` of the `R_3` system
(`Σa=Σb, Σa²=Σb² mod p`). Lift to `ζ∈μ_n^6⊂ℤ[ζ_n]`; forms `F₁=Σζ^{a_i}−Σζ^{b_i}` (linear),
`F₂=Σζ^{2a_i}−Σζ^{2b_i}` (quadratic). Fixed embedding `𝔭` from `μ_n⊂𝔽_p` (`ζ_n↦g`, Hensel-lifted to
`ĝ∈ℤ_p`, `ĝⁿ=1`). Galois `σ_t: ζ_n↦ζ_n^t` (`t∈(ℤ/n)^×`). Valuation profile
`V_j = Σ_{t≡1 mod 2^{v−j}} v_p(F(ĝ^t))` (partial norm to `ℚ(ζ_{2^{v−j}})`); `V_0=v_𝔭(F)`, `V_v=v_p(N F)`.

---

## 0. Verdict

- **The hypothesis "coset-concentration depth = divisibility entry level" is REFUTED** (`0/1046`
  accidents across 7 `(n,p)`). The linear form `F₁` has **entry level uniformly `0`**, while the
  census concentration depth ranges `1–4`. They are **decoupled**.

- **Why: `F₁` is ALWAYS a simple, Galois-ISOLATED mod-`p` zero.** For **every** accident at every
  `(n,p)`: `v_𝔭(F₁)=1`, `v_p(N F₁)=1`, and **exactly one** conjugate vanishes (`#vanish=1`). The
  valuation profile is **flat `[1,1,…,1]`** down the whole tower. Only the chosen embedding `𝔭`
  divides `F₁`; no Galois conjugate does. The divisibility is a **simple isolated zero at level 0**,
  carrying no tower grading — so there is nothing for the concentration depth to equal.

- **A sharper structure emerges from `F₂`.** The quadratic form splits the excess into two types:
  - **Type A** (`v_𝔭(F₂)` saturated `=K`, all `φ(n)` conjugates vanish, `v_p(N F₂)=φ(n)K`):
    **`F₂=0 in char 0`** — the quadratic condition is a **char-0 identity**. Verified independently
    (`|F₂|_ℂ<10⁻⁹`).
  - **Type B** (`v_𝔭(F₂)=1`, `v_p(N F₂)=2`): `F₂` a genuine mod-`p` zero.
  **Type A = char-0 even layer (`Σc=Σc'` in `ℤ[ζ_{n/2}]`, `c=a²`) × mod-`p` sign completion** — i.e.
  the fold's `Sol` solved in char 0, with only the *sign layer* (`F₁`) a mod-`p` accident. `F₁≠0`
  in char 0 always (consistent with Theorem L: no full char-0 excess). Proportions vary by `(n,p)`:
  `n=16` all Type A; `n=64` all Type B; `n=32,128` mixed.

- **So the accident is NOT a generic two-form mod-`p` coincidence.** It is (very often) a **char-0
  quadratic identity crossed with a single simple mod-`p` linear accident** — the linear accident
  being norm-rigid (one prime, valuation one). This refines `avg_over_p_gcd`'s "two independent
  divisibilities": the quadratic side is frequently not a divisibility at all but an identity, and
  the linear side is a rigid simple zero.

---

## 1. The profile table (exact, all accidents)

| `n` | `p` | `v₂(p−1)` | #acc | `v_𝔭(F₁)` | `v_p(N F₁)` | #vanish | `v_𝔭(F₂)` | `v_p(N F₂)` | Type A | Type B | conc.depth | entry(F₁) | match |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 257 | 8 | 16 | 1 | 1 | 1 | **25(=K)** | 200 | 16 | 0 | {3} | {0} | 0/16 |
| 16 | 337 | 4 | 32 | 1 | 1 | 1 | **25** | 200 | 32 | 0 | {3} | {0} | 0/32 |
| 32 | 1217 | 6 | 128 | 1 | 1 | 1 | {1,25} | {2,400} | 64 | 64 | {1,2} | {0} | 0/128 |
| 32 | 1249 | 5 | 64 | 1 | 1 | 1 | **25** | 400 | 64 | 0 | {1} | {0} | 0/64 |
| 64 | 4481 | 7 | 128 | 1 | 1 | 1 | 1 | 2 | 0 | 128 | {1} | {0} | 0/128 |
| 64 | 4673 | 6 | 128 | 1 | 1 | 1 | 1 | 2 | 0 | 128 | {4} | {0} | 0/128 |
| 128 | 16001 | 7 | 640 | 1 | 1 | 1 | {1,25} | {2,1600} | 128 | 512 | {1,2} | {0} | 0/640 |

`v_𝔭(F₂)=25=K` ⟺ `F₂=0` char-0 (Type A); `v_p(N F₂)=φ(n)·K` (`8·25=200`, `16·25=400`,
`64·25=1600`). `F₁` is invariant: `[1]` everywhere.

## 2. Sub-questions

**(1) Split/inert boundary (Proth `p=c·2^k+1`).** `p=337`: `p−1=2⁴·21`, so `v₂(p−1)=4=v` and
`μ_{16}` is the **top of the 2-tower** — `p` is **inert** (`f=2`) in `ℚ(ζ_{32})/ℚ(ζ_{16})`. The
accidents there have `v_𝔭(F₁)=1` (**odd**): since `F₁∈ℚ(ζ_{16})`, `N_{ℚ(ζ_{32})/ℚ(ζ_{16})}(F₁)=F₁²`
(even up-tower), so the **odd valuation certifies the accident is genuinely at level `n`, not a norm
descended from the inert extension above**. Contrast `p=257` (`2⁸`): `μ_{256}⊂𝔽_{257}` splits far
above `n=16`. **Verdict:** the inert boundary imposes no visible norm-rigidity beyond the universal
`v_𝔭(F₁)=1`; the accident structure is boundary-independent.

**(2) `h⁺=1` / cyclotomic units.** The `F₂`-char-0 finding **reframes** this: a Type-A accident is
`{(c,c') : Σc=Σc' in ℤ[ζ_{n/2}]}` (a char-0 relation among the squares — the ConverseBase/antipodal
locus on `μ_{n/2}`, `h⁺=1`-enumerable) **times** a mod-`p` sign completion (the `F₁` accident). So the
accident count is **not** a clean cyclotomic-unit index; it factors as
`#(char-0 even-layer relations) × #(mod-p sign completions)`, and the second factor is exactly the
open `δ_N` sign-count — **not** predicted by a unit-index formula. (The char-0 even-layer factor *is*
unit-index-governed, `h⁺=1`; the residual is the mod-`p` sign layer.) **No closed unit formula for the
full accident count.**

**(3) Averaged-vs-fixed / Iwasawa jump statistics.** `v_𝔭(F₁)` is **constant `=1` down the entire
tower** — **zero jumps**, so the Iwasawa-style invariants of the `F₁`-valuation are trivial
(`μ=λ=0`): the linear accident does not "grow" `p`-adically along the `ℤ₂`-tower. `F₂` is **bimodal**
(`∞`/char-0 vs `1`/mod-`p`), never intermediate — no gradual jumps either. **The `(n,p)`-variation of
the excess lives entirely in the COUNT of accidents (#acc: 16→640) and the Type-A/B split, NOT in any
valuation depth.** So "individual jumps, controlled average" is degenerate here: individual valuations
are pinned (`1` for `F₁`; `1` or `∞` for `F₂`), and only their multiplicity varies with `p`.

## 3. Consequences

- **The hypothesis's mechanism does not exist.** Concentration depth (a coset/fold property of the
  *even layer's squares*) and `F₁`-divisibility (a *sign-layer* mod-`p` simple zero) are structurally
  independent: the former reflects the char-0 even layer (Type A) or its mod-`p` analogue (Type B),
  the latter is always a rigid isolated zero. There is no tower-graded divisibility to align.

- **The real object is decoupled two-layer.** `R_3` excess = (even layer: char-0 identity **or**
  mod-`p`) ⊗ (sign layer: simple mod-`p` `F₁` accident). This is precisely the fold split
  `R_3=Σ_{Sol}S` seen `p`-adically: `Sol` = even layer (Type A ⟹ char-0), `S` = sign layer (the `F₁`
  accidents). The valuation profile confirms the fold decomposition **at the level of individual
  accidents**, and shows the arithmetic hardness sits entirely in the **sign layer count**, not in any
  valuation/tower grading — consistent with `δ_N` being the sole residual (`foldEC_dichotomy_census.md`).

- **Norm-rigidity of `F₁`** (`v_p(N F₁)=1`, one prime) sharpens `avg_over_p_gcd`: for the linear form,
  each accident's norm is divisible by `p` **exactly once** and by no conjugate prime — the `φ(n)`
  factor there is the Galois ORBIT of `ζ` (distinct points), not multiple primes per point.

## 4. Ledger

| item | tag |
|---|---|
| `v_𝔭(F₁)=1`, `v_p(N F₁)=1`, `#vanish=1` for **all** accidents | **[MEASURED, exact]** — `F₁` simple Galois-isolated zero |
| entry(F₁) `≡0` `≠` concentration depth `1–4` | **[REFUTED]** — hypothesis fails `0/1046` |
| `F₂`-char-0 type split (Type A = char-0 even layer × mod-`p` sign) | **[MEASURED + char-0 verified]** |
| `F₁` valuation flat down tower (Iwasawa-trivial, no jumps) | **[MEASURED]** |
| inert boundary (`p=337`): `v_𝔭(F₁)=1` odd, level-`n` genuine, not a norm from above | **[DERIV + MEASURED]** |
| accident count = (char-0 even layer, `h⁺=1`) × (mod-`p` sign count `δ_N`), no unit formula | **[DERIV]** |
