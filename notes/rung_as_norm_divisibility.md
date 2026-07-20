# The rung as Iwasawa norm-divisibility: the ⅛-step, Sinnott rationality, and a μ-type conjecture (2026-07-21)

*Seventh projection. Inputs: `targetE_relative_norm_exact.md` (excess ⟺ `N(α)=α₀²−ηα₁²≡0`,
fold = exact relative norm `ℚ(ζ_s)/ℚ(ζ_{s/2})`, `N(α)=α·ᾱ`, `N≡0 ⟺ α≡0 or ᾱ≡0`, verified
`norm_fold.py`); `foldEC_dichotomy_census.md` (the refutation to absorb: the condensate branch is
generically EMPTY — antipodal only at Fermat `p=257`; per-rung `θ` is erratic/negative at fixed `p`,
smooth only prime-AVERAGED). Numerics: `experiments/norm_divisibility_bookkeeping.py`. κ=2 first.
Adversarial. Tags per discipline.*

Cyclotomic 2-tower `ℚ(ζ_2)⊂ℚ(ζ_4)⊂⋯⊂ℚ(ζ_{2^v})⊂⋯`; `μ_{2^v}=⟨ζ⟩`, `η=ζ²`, `𝔭|p` the prime.
Signed sum `α=Σ_{i}ζ^{a_i}−Σ_j ζ^{b_j}∈ℤ[ζ_{2^v}]`; conjugate `ᾱ` (`ζ↦−ζ`, i.e. `k↦k+2^{v-1}`);
relative norm `N=Norm_{ℚ(ζ_{2^v})/ℚ(ζ_{2^{v-1}})}(α)=α·ᾱ=α₀²−ηα₁² ∈ ℤ[ζ_{2^{v-1}}]`.

---

## 1. The exact norm-map divisibility bookkeeping (Job 1)

**Identity [THM, verified exactly].** Since `N(α)=α·ᾱ` and `𝔽_p` is a field,
`𝔭|N(α) ⟺ 𝔭|α or 𝔭|ᾱ`. Conjugation `α↦ᾱ` is an involution on signed tuples, so
`#{𝔭|α}=#{𝔭|ᾱ}=:E_v`. Hence, with `Cond_v := #{𝔭|α AND 𝔭|ᾱ}`,
> **`#{α : 𝔭 | N(α)} = 2·E_v − Cond_v`.**

Verified to the integer (`norm_divisibility_bookkeeping.py`, `κ=2,3`, four primes): e.g.
`p=97,v=4,κ=3`: `2·191680−51520 = 331840 = #{𝔭|N}` ✓. `Cond_v` = both components vanish
(`𝔭|α₀, 𝔭|α₁`) = the **antipodal condensate realized mod `𝔭`**.

**What descends, and what does NOT create accidents (correcting the census reading).** Because
`N(α)=α·ᾱ` *factors exactly*, the norm creates **no new divisibility at level `v−1`**: every
`𝔭|N(α)` is inherited from a level-`v` event (`𝔭|α` or `𝔭|ᾱ`). So the coordinator's phrase
"`𝔭|N(α)` with `𝔭∤α` creates a level-`(v−1)` accident absent at level `v`" is **imprecise**: such
an event is exactly `𝔭|ᾱ` — a level-`v` divisibility of the *conjugate* tuple, not a genuinely new
coarse accident. The correct statement:

> **Divisibility is inherited DOWN the norm tower (`𝔭|α ⟹ 𝔭|N(α) ⟹ ⋯ ⟹ 𝔭|Norm_{ℚ(ζ_{2^v})/ℚ}(α)∈ℤ`),
> and the *entry level* of a divisibility is the COARSEST (deepest-fold, low-bit) level where it is
> non-trivial — i.e. the base integer `Norm(α)`.** The census's "coarse-level concentration" is then
> rigorous: the excess is **`𝔭 | Norm(α)`-driven** (an integer-divisibility event at the base of the
> tower, propagated up), which is *per-prime erratic* (integer divisibility of a fixed `Norm(α)` by a
> varying `𝔭`) but *averaged-smooth* (divisor density `≈ ω(Norm(α))/𝔭`, a Chebotarev/divisor-count
> average). This is exactly what the census measured, now derived.

**One-condition vs two-condition (honest scope).** The verified `E_v=#{𝔭|α}` is the *single* linear
condition `Σa=Σb`. The *excess* (a non-diagonal `R_3` solution) needs BOTH `Σa=Σb` and `Σa²=Σb²` —
i.e. `𝔭|α(ζ)` AND `𝔭|α(η)` (the once-folded sum). In the tower this is `𝔭` dividing α at level `v`
AND its fold one level down: **the two power-sum constraints are two consecutive rungs of the norm
tower.** The bookkeeping identity holds rung-by-rung; the excess is the intersection across two rungs,
and `Cond_v` (the antipodal overlap) is exactly the char-0 baseline `E_ℂ` realized mod `𝔭`. The
census refutation — condensate generically empty — is visible here as **`Cond_v/E_v` being a
prime-dependent fraction** (measured `0.64, 0.84, 1.00` at `p=17,41,73`), NOT a fixed structural
family: the condensate is the *diagonal overlap term*, `p`-variable, not a bankable-per-prime branch.

---

## 2. The Sinnott template: is the rung measure rational? (Job 2)

**Sinnott's `μ=0`** (Γ-transform of a rational function, Invent. 1984): the Kubota–Leopoldt
`p`-adic `L`-function has `μ=0` because its associated measure on `ℤ_p` is the Γ-transform of a
measure whose Iwasawa power series is a **rational function** in `Λ=ℤ_p[[T]]`; rationality ⟹ bounded
`p`-content of the Mahler/Fourier coefficients ⟹ `μ=0`. The engine: **rationality of the generating
function forces bounded `p`-divisibility along the tower.**

**Our analogue.** Treat the excess along the 2-tower as a "rung measure": the sequence
`{E_v}_v` (or `{excess_v}_v`), packaged as the generating function `𝔈(T)=Σ_v excess_v T^v`.
> **"The rung measure is rational"** would mean `𝔈(T)∈ℚ(T)` — equivalently `excess_v` satisfies a
> **linear recurrence with constant coefficients** — and, with dominant pole at `T=1/8`,
> `excess_v = c·8^v(1+O(λ^v))`, `λ<8`.

**What our exact identities supply — and where they stop.**
- **Diagonal is rational (banked).** `D_3(2^v)=6·8^v−9·4^v+4·2^v` ⟹
  `Σ D_3(2^v)T^v = 6/(1−8T)−9/(1−4T)+4/(1−2T) ∈ ℚ(T)`. Rational, `μ=0`, dominant pole `1/8`. ✓
- **Condensate is rational (banked).** `E_ℂ=15·8^v−45·4^v+40·2^v` ⟹ rational, same pole structure. ✓
- **Excess (gas) rationality — NOT supplied.** The fold identity `R_3(μ_m)=Σ_{c,c':Σc=Σc'}⟨M,M⟩`
  and the rung identity `64·excess(n/2)−excess(n)=res` relate consecutive levels, but with the
  connected residual `res=κ₆` (`connected_lag_parseval.md`) and the fold's **term-growth `6→18` per
  level** — a *non-linear* recurrence. So the exact identities give rationality for `D_3+E_ℂ` (the
  banked fluids) but **leave the excess/gas generating function's rationality OPEN**. The term-growth
  is precisely the obstruction to a constant-coefficient linear recurrence (= to rationality).

> **Reading.** Sinnott's route reduces `μ=0` to *rationality of one measure*. We have rationality for
> the diagonal and condensate for free; the whole content is the **rationality (or `μ=0`) of the
> excess measure**, which the exact per-tuple norm identity does *not* deliver (its base is the
> Kambiré resultant / integer norm, the circular direction). The Iwasawa framing thus reproduces the
> known wall — but reframes it as a *single rationality/μ-vanishing statement about the excess
> measure*, a standard-shaped Iwasawa question rather than a bespoke exponential-sum bound.

---

## 3. The minimal Iwasawa-shaped conjecture (Job 3)

The census (`foldEC_dichotomy_census §2,3`) is decisive: `excess(2s)/excess(s)<8` and *decreasing*
(measured `θ=3−log₂(ratio)≈0.65↗1.62`), so the ⅛-rung **holds in truth**, BUT `θ` is **erratic and
frequently negative at fixed `p`** — it is smooth only after prime-averaging (`excess ~ s^{2.2}`
mean). This is *exactly* an Iwasawa `μ`-invariant signature: `p`-adic valuations fluctuate
per-object, and `μ` controls only the *averaged growth of `p`-divisibility*. So the conjecture must
be **averaged**, which the Sinnott/μ framing makes natural.

> **Conjecture (μ_excess = 0 — averaged divisibility non-accumulation).** Let
> `Ē_v := 𝔼_𝔭[ excess(μ_{2^v}; 𝔭) ]` be the excess averaged over primes `𝔭≡1 (mod 2^v)` in the
> natural range (`𝔭 ≍ 2^{2v}`). Then the averaged rung measure `𝔈̄(T)=Σ_v Ē_v T^v` is **rational
> with dominant pole `T=1/8`** — equivalently the mod-`p` divisibility of the excess does **not
> accumulate** along the tower (`μ`-invariant `= 0`): the normalized excess `Ē_v/8^v` converges,
> with geometric corrections.

**This implies `Σ_r ε_r = O(1)`.** Writing `Ē_v = c·8^v·∏_{r≤v}(1+ε_r)`, rationality with dominant
pole `1/8` and subdominant poles `1/λ` (`λ<8`) gives `Ē_v/8^v = c·(1+O((λ/8)^v))`, so
`1+ε_r = (Ē_r/8^r)/(Ē_{r-1}/8^{r-1}) = 1+O((λ/8)^r)`, whence `ε_r = O((λ/8)^r)` and
`Σ_r ε_r = O(1)` — the summable efficiency the anchored ladder needs, hence `R_3 ≤ Cs³` with
`C = 8c/(8−…) ≈ 6` (the measured Gaussian constant). The averaging **absorbs the census
refutation**: per-prime `θ<0` excursions are the `μ`-invariant's local fluctuations; `μ=0` is the
statement that they do not sum to linear growth in `v`.

**Why this is the right shape.** (i) It is a statement about a *measure along the cyclotomic
2-tower* — Iwasawa's native object. (ii) `μ=0`-type results are proved by *rationality* (Sinnott),
and we already own rationality for the diagonal+condensate; the residual is one rationality
statement. (iii) It is *averaged*, matching the only regime where the data is smooth. (iv) It does
NOT require the (false) per-prime uniform-`θ` inequality that `foldEC_dichotomy_census §3` refuted.

---

## 4. κ=2 exact check (the mandatory base)

At `κ=2`: `excess_v ≡ 0` for all `v` (`R_2=D_2=2s²−s`, banked/Lean). So:
- The excess measure `𝔈(T)=0` — **trivially rational, `μ=0`, `Σε_r=0`.** ✓
- The norm bookkeeping still holds for the one-condition object (`#{𝔭|N}=2E−Cond`, verified `κ=2`
  rows), but the *two-condition* intersection (the excess) is empty: the two consecutive rungs never
  co-vanish beyond the diagonal, because `Σa=Σb, Σa²=Σb²` pin the pair over `𝔽_p` (algebraic
  identity). So the Iwasawa module is **trivial at `w=2`** — the `μ=0` conjecture is content-free at
  the base degree, exactly as required.
- `D_2(2^v)=2·4^v−2^v` is rational (poles `1/4,1/2`); the excess adds nothing. ✓

---

## 5. Net

- **Job 1.** The rung is exactly `#{𝔭|N(α)} = 2·E_v − Cond_v` (verified): the relative norm
  `N=α·ᾱ` inherits divisibility down the tower with **no new accidents**; the excess is
  `𝔭|Norm(α)`-driven at the base (Kambiré resultant), making the census's coarse-level concentration,
  per-prime erraticness, and averaged smoothness all rigorous. The two power-sum constraints are two
  consecutive rungs; `Cond_v` is the `p`-variable antipodal overlap (not a bankable per-prime branch —
  absorbing the dichotomy-census refutation).
- **Job 2.** "Rung measure rational" = `Σ excess_v T^v ∈ ℚ(T)`. Our exact identities supply
  rationality for the **diagonal (`D_3`) and condensate (`E_ℂ`)** — both closed-form, poles at
  `1/8,1/4,1/2` — but NOT for the excess/gas (term-growth `6→18` = non-linear recurrence). The Iwasawa
  reframing reduces the wall to *one rationality/μ-vanishing statement about the excess measure*.
- **Job 3.** Minimal conjecture: **`μ_excess=0`** (the prime-*averaged* excess measure is rational with
  dominant pole `1/8`, i.e. mod-`p` divisibility does not accumulate up the 2-tower) ⟹ `Σ_r ε_r=O(1)`
  ⟹ `R_3≤Cs³`. Averaging is essential and natural — it is exactly what Iwasawa `μ` controls and what
  the census shows is the only smooth regime.
- **κ=2** trivially satisfies everything (excess `≡0`, module trivial).

### External statement worth a targeted check
A **Sinnott-style `μ=0` / rationality theorem for the excess (gas) measure** along the cyclotomic
2-tower — i.e. that the prime-averaged non-diagonal solution count `Ē_v` has a rational generating
function with dominant pole `1/8`. Adjacent: Sinnott (*On the μ-invariant of the Γ-transform of a
rational function*, Invent. Math. 75 (1984)); Ferrero–Washington `μ=0`; Iwasawa-theoretic
divisor-density along `ℤ_p`-towers. Contacts: Sinnott lineage / Iwasawa-theory (Washington,
Sharifi, Pollack). Distinct from the analytic (Wooley/OSV) and monodromy (Katz) toolkits — the
excess is here an Iwasawa module, and `μ=0` is its natural finiteness.
