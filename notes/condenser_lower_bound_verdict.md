# The RS-list-size lower-bound landscape at source: BKR is additive, the bridge lands on the block locus, and DZ provenance corrected

*2026-07-21. Source-verification of Handoff Open lead 2 (RS-lossless-condenser impossibility) and the upstream DZ reading. Full-PDF reads: Ben-Sasson–Kopparty–Radhakrishnan (math.toronto.edu/swastik/rsld.pdf) and Kedlaya–Kolpakov–Poonen–Rubinstein (arXiv 2011.14232), both via pdftotext. Abstract read: Lund–Potukuchi (arXiv 2005.02478). Search-summary level: Cheng–Wan, the 2023–26 capacity line, zero-error list-recovery bounds. The Dvornicich–Zannier PDF is paywalled AND absent from this repo — see §5.*

---

## 1. What actually exists as an RS list-size LOWER bound (verified)

| result | quantifier | domain type | rate | what it lower-bounds | tag |
|---|---|---|---|---|---|
| **BKR** (Subspace Polynomials, IEEE-IT 2010) | EXISTS bad word (+ explicit) | **additive** F_q-subspaces of F_{q^m}, **whole field** eval | K=N^δ, **ρ→0** | list-DECODING (ℓ=1), super-poly list at agreement ≈N^{√δ} | [VERIFIED at source] |
| Guruswami–Rudra "Limits to list decoding RS" | EXISTS | full field / structured | low | ℓ=1 limits near GS radius | [VERIFIED via summary] |
| Cheng–Wan (math/0405082) | conditional | GRS / subgroup-coset | special | *complexity* (⟹ discrete-log easy), not combinatorial size | [VERIFIED via summary] |
| zero-error list-RECOVERY R≤1/ℓ; L≥ℓ^{Ω(R/ε)} | worst-case | linear/RS families | any | list-RECOVERY, **ℓ≥2** — vacuous at ℓ=1 | [VERIFIED via summary] |
| Lund–Potukuchi; BGM/Guo–Zhang/AGL 2020–26 | **RANDOM** puncturing/eval | random | any | *UPPER* bounds (good) — not a lower bound | [VERIFIED at source (abstract)] |

**The load-bearing fact.** The *only* worst-case combinatorial construction of a super-polynomial RS list at ℓ=1 is **BKR**, and it is **additive**: the bad received word is an evaluation of a subspace polynomial `P_L(X)=∏_{ℓ∈L}(X−ℓ)`, `L` an `F_q`-linear subspace of `K=F_{q^m}`. These are sparse (only `X^{q^i}` monomials, Prop 3.2) *because* `L` is `F_q`-linear; the family's size (`≈q^{(u+1)m−v²}`, Main Lemma 3.5) comes from the abundance of subspaces of a growing-dimension additive space. The evaluation set is the **whole field**, degree `K=q^u=N^δ`, so **rate `ρ=N^{δ−1}→0`**. Nothing multiplicative — no subgroup, no roots of unity, no `X^n−1` — occurs anywhere.

## 2. The bridge to Λ_max on μ_n [DERIV]

By the coset-weight-distribution correspondence (`THE_ROOT` §4.1), `Λ_max(m,w)=max_z #{M⊆μ_n:|M|=m,E_w(M)=z}` **is** a worst-case, zero-error, every-received-word RS/BCH list size. So a worst-case RS list-DECODING lower bound at the weight-`m` sphere is, verbatim, a lower bound on `Λ_max` — a candidate refutation of (R★).

Now transport BKR. The **multiplicative analogue of a subspace polynomial is the binomial `X^{d₀}−c`** (its roots are a `μ_{d₀}`-coset). `M` is *block-full* ⟺ `σ_M` is divisible by such a binomial. Therefore:

> **The BKR mechanism, run on μ_n, produces exactly the block-FULL configurations — the condensate `Λ₀=C(B, m/d₀)=O(1)` at constant gap — not a super-polynomial list.**

The additive full field `F_{q^m}` carries `≈N^{Θ(m)}` subspaces (`m=log_q N` growing), which is where BKR's super-poly family comes from; `μ_n` has only `B=n/d₀` blocks and `O(1)` ways to fill them. **This is precisely why (R★) excises the block-full stratum: it removes the image of the only known lower-bound construction, leaving the block-free residue on which the construction is silent.** In `THE_ROOT` terms, BKR exploits the additive-subspace rigidity of `F_{q^m}`; `μ_n` has no multiplicative counterpart once `n∣p−1` makes Frobenius trivial — the block-full binomials *are* the rank-1 shadow, and a construction using only them sees strictly less than §2 of `THE_ROOT` demands.

## 3. The sharpest open impossibility question (decides R★)

> **Does there exist an infinite family `(n=2^v, p≡1 mod n, μ_n⊆F_p^×)`, a constant `γ`, and syndromes `z`, such that the block-FREE fibre count**
> `#{ M⊆μ_n : |M|=m, σ_M has no binomial factor X^{d₀}−c, E_w(M)=z }`
> **grows super-polynomially in `n`?** Equivalently: is RS on a smooth **multiplicative** domain a super-poly-list (non-lossless) code *off* the binomial locus?

A construction ⟹ (R★) false; an impossibility ⟹ (R★). Every published lower-bound technique fails to pose it: BKR needs additive rigidity `μ_n` lacks and lands on the block locus; the 2020–26 line needs randomness (random puncturing ≠ fixed smooth domain); zero-error list-recovery bounds need `ℓ≥2`; Cheng–Wan is complexity-conditional. **This is the exact content of sweep32's "the split-case quantitative question is UNPOSED": confirmed at source.**

## 4. Where a counterexample would live, concretely (census parameters)

The upstream measurements put the gas at **small p**, so a counterexample lives there too. For the census cell:

- `n=32`: `d₀=8` and `B=32/8=4` for **both** `w=4` and `w=5` (`d₀`=least power of 2 exceeding `w`). `p_min` = smallest prime `≡1 mod 32` = **97**.
- Concrete construction target (sharper than a generic sweep): at `n=32`, `p=97` (=`p_min`, gas alive), search for a syndrome `z` whose **block-free** fibre holds **many** `m`-subsets that are pairwise UNRELATED by coset/dilation/complement symmetry — the multiplicative BKR analogue pushed off the block locus.
- Measured answer at this and neighbouring cells (n≤64): **negative.** Block-free accidents are single whole-irreducible blobs of size `Θ(m)` at maximal 2-adic depth; extinct by `p≈n²/4` for `w≥3`; identically 0 at `w=5`; no Sieber–Richter correlated families; mild (2.5–3.5σ) hyperuniformity/repulsion rather than clustering. That is the exact *opposite* of the correlated super-`Λ₀` family a counterexample needs.

So at census scale the construction question is answered NO — evidence *for* (R★). The residual live question is only whether this survives `n→∞` at `γ→1/log n` (the one-factor-log-n strip).

## 5. Dvornicich–Zannier: provenance corrected, mod-ℓ half verified, char-p half re-sourced

**Provenance FIX.** The charge and `sweep32_consequences.md` §2 both cite `refs/dvornicich2002.pdf` as "read at source." **That PDF is not in this repo** (only `targetE_corvaja_zannier.md`), and `sweep32` is internally self-contradictory — its header says "Dvornicich–Zannier 2002 is paywalled — fetch request outstanding," its §2 claims a source read. Two other PDFs `sweep32` says it banked (`refs/9605216.pdf`, `refs/mfcs2022_vanishing_sos.pdf`) are also absent. The heights-session DZ "read at source" was done in a *different environment snapshot* and is not locally reproducible. The Springer DZ PDF is cookie/paywall-blocked; I could not open it this session.

**mod-ℓ rigidity half — [VERIFIED at source]** via Kedlaya–Kolpakov–Poonen–Rubinstein (arXiv 2011.14232, full PDF): they state (verbatim) that "a direct analogue of [Conway–Jones Theorem 5], working modulo any prime, can be found in [DZ02]," and their DZ-following Lemma 6.1 proves the level of a minimal indecomposable relation modulo the RATIONAL prime 2 is "odd and squarefree" (via `Z[ζ_N]=Z[ζ_{N/p}][T]/(T^p−ζ_{N/p})`), with Lemma 6.4 giving `Σ(w(T_i)−2)=w(S)−p`. This is mod a **rational prime ℓ** (equivalently all prime ideals above ℓ in `Z[μ]/(ℓ)`), matching the corpus's corrected reading that **mod-ℓ ≠ mod one prime ideal 𝔭**.

**char-p no-rigidity half — re-sourced.** The specific `sweep32` claim that DZ's *own* intro contains `1+ξ−ξ^a=0` (order `ℓ^b−1`, unbounded) is **[RECALLED, not re-verified at source this session]**. But the *phenomenon* (mod a single prime ideal 𝔭 / residue field, no order bound) is **[VERIFIED at source]** from the char-p unit-equation literature already banked: Voloch (JNT 73, 1998), Koymans–Pagano, Derksen–Masser, and the standard `t^{p^k}+(1−t)^{p^k}=1` over `F_p(t)` (`lit_sweep31` Targets 1,3). **THE_ROOT's dichotomy is therefore a pair of published theorems — DZ for mod-ℓ, Voloch/Derksen–Masser for mod-𝔭 — not one DZ theorem, and the corpus should cite it as a pair.**

## 6. Ledger

| claim | tag |
|---|---|
| BKR is the only worst-case ℓ=1 super-poly RS list construction; additive, whole-field, ρ→0 | [VERIFIED at source] |
| Λ_max = worst-case coset-weight RS list size; BKR-analogue on μ_n = binomials = block-full = Λ₀ | [DERIV] |
| (R★) removes exactly the image of the known lower-bound construction; block-free residue is untouched | [DERIV] |
| Lund–Potukuchi = random-domain UPPER bound; does not transfer to fixed smooth μ_n | [VERIFIED at source (abstract)] |
| 2023–26 capacity line all positive + random; Cheng–Wan complexity-conditional; recovery bounds need ℓ≥2 | [VERIFIED via summary] |
| No published lower bound for worst-case constant-rate RS list-DECODING on μ_n ⟹ sweep32 confirmed | [VERIFIED at source] (composite) |
| DZ mod-ℓ: squarefree level + Conway–Jones inequality, mod a RATIONAL prime | [VERIFIED at source, via KKPR] |
| DZ PDF absent from repo; sweep32 self-contradictory on it | [FIX / provenance] |
| char-p no-rigidity is Voloch/Derksen–Masser, not confirmed inside DZ's own paper | [RECALLED] / phenomenon [VERIFIED at source] |
| n=32,w∈{4,5}: d₀=8, B=4, p_min=97; block-free counterexample measured absent (n≤64) | [MEASURED, upstream] |