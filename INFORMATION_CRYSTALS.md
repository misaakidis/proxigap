# INFORMATION CRYSTALS
### The general object: definition, axioms, derived structure — and the predictions that make it testable
**2026-08-19, round 351.** Successor-in-generality to `THE_TORSION.md`, `THE_OBJECTS.md`,
`THE_UNIFICATION.md`. The campaign's object is `μ_{256}` with squaring, one prime, and a
Reed–Solomon band. This document asks what of that is *structure* and what is *instance*, defines
the general object, and states the predictions by which it can be wrong. Tags: **[cited]** to
campaign rounds; **[lit]** external, flagged; **[pred]** a prediction, tested in
`notes/PRIZE_PROOF_ROUND351_20260819.md`.

---

## 1. The definition

> ### An **information crystal** is a tuple `𝒳 = (G, Φ, ι, 𝔭, B)`:
>
> | datum | what it is | in the campaign's instance |
> |---|---|---|
> | `G` | a finite abelian group — the **domain** | `μ_{256} ≅ ℤ/256` |
> | `Φ ∈ \mathrm{End}(G)` | surjective, `\|\ker Φ\| = ℓ` a **prime** — the **fold** | `x \mapsto x^2`, `ℓ = 2` |
> | `ι : G \hookrightarrow R^×` | a **torsion embedding** into a commutative ring `R ⊇ ℤ[G]` | `μ_{256} ⊂ ℤ[ζ_{256}]^×` |
> | `𝔭 ⊂ R` | a prime with `ℓ \notin 𝔭` — the **parameter** ; `𝔽 := R/𝔭` | `𝔭 = (p, ζ-α)`, `𝔽 = 𝔽_p` |
> | `B ⊆ \hat G` | a **band** — the code is `𝒞_B = \{f : G → 𝔽 : \hat f \text{ supported in } B\}` | `B = \{0,\dots,127\}`, `𝒞_B = RS[𝔽_p, μ_{256}, 128]` |

**Derived, in order:**

- **the tower** `G ⊃ ΦG ⊃ Φ^2G ⊃ \cdots`, equivalently the flag
  `\ker Φ ⊂ \ker Φ^2 ⊂ \cdots`; its **cells** are the cosets of `\ker Φ^j` — a partition at each
  depth, hence a strong antichain with **zero residual kissing** [cited: R335-B];
- **the crystal** `𝒦(𝒳) := \{T ⊆ G : \sum_{t∈T} ι(t) = 0 \text{ in } R\}` — the *characteristic-zero*
  zero-sum configurations;
- **the accidents** `𝒜(𝒳) := \{T : \sum ι(t) ≡ 0 \bmod 𝔭\} \setminus 𝒦(𝒳)` — what the parameter adds
  [cited: 281-C is the statement that these are the only two sources];
- **the economy**: the *free* moves are `\mathrm{Aut}(G,Φ)` (turn and fold) together with the
  characters valued in `ι(G)`; everything else costs a full element of `𝔽` [cited: 278-C];
- **the ray**: the self-consistency scale `\log|𝔽| ≈ |G|` [cited: R347 §1(I)].

## 2. The four axioms — and what each one generates

| axiom | statement | generates |
|---|---|---|
| **(A1) self-similarity** | `\|\ker Φ\| = ℓ` is constant along the tower | **locality**: a regular `ℓ`-ary tree of cells; tensor factorization `ℂ[G] ≅ (ℂ^ℓ)^{⊗v}` |
| **(A2) exactness** | `ℓ` is invertible in `𝔽` (Maschke) | **scaling**: the fold is *lossless*, so RG recursions are exact rather than approximate [cited: R136/R139] |
| **(A3) band compatibility** | `B` is `Φ`-compatible (an interval, or a `Φ`-stable downset) | **measurability**: MDS-like rigidity; lists become a sharp counting problem |
| **(A4) criticality** | `\log\|𝔽\| ≈ \|G\|` (the ray) | **sharpness**: margins of order one loop rather than order an exponent |

> ### The claim of the theory, stated so it can be attacked: **(A1)–(A4) are the minimal data from
> which the formalisms of statistical mechanics, renormalization, and quantum information are
> *derivable rather than assumed*.** The campaign is the existence proof: we imposed none of them
> and obtained a transfer operator with a Perron–Frobenius boundary, Lee–Yang zeros at the
> positivity threshold, a frozen-REM phase diagram with exact edges, a spectral gap with
> symmetry-protected midgap states, block-spin recursions, and a Clifford group — from counting
> ternary vectors [cited: `THE_UNIFICATION.md` §6, with rounds].

**What is *instance* and not structure.** (A3) and (A4) are Reed–Solomon and the design ray. Drop
them and the crystal, the tower, the economy, the accidents and the physics dictionary all survive
— you simply lose the sharp number. **RS is the instrument that made the structure measurable,
not the source of the structure.**

## 3. The classification theorem (the general form of 281-A)

For `G = μ_n` the crystal is not a mystery — it is known, and the campaign's 281-A is its
two-power case:

> **Theorem [lit: Lam–Leung, *On vanishing sums of roots of unity*, J. Algebra 2000; minimal
> configurations: Conway–Jones 1976 — flagged, from memory].** If `n = p_1^{a_1}\cdots p_k^{a_k}`,
> the lengths of vanishing sums of `n`-th roots of unity with non-negative coefficients are exactly
> `ℕp_1 + \cdots + ℕp_k`. The minimal vanishing configurations are the rotated subgroups `γ·μ_{p_i}`.
>
> ### **The crystal's species are the prime divisors of `\|G\|`, and its rigidity is governed by
> the factorization.** `n = 2^v` is the **maximally rigid** case — one species, pairs only — which
> is exactly why the campaign's classification is two lines and why its census is finite and
> small. INSIGHTS #4 saw the same boundary from the other side: cyclotomic sparsity fails first at
> `Φ_3`.

## 4. The instance table

| instance | `G` | `Φ` | `B` | status |
|---|---|---|---|---|
| **the prize** | `μ_{2^v}` | squaring | interval (RS) | the campaign; maximally rigid crystal, one species |
| **mixed-order** | `μ_{2^a3^b}` | squaring / cubing | interval | **two species predicted** — §5 P2/P3 |
| **Reed–Muller / polar** | `(ℤ/2)^v` | the `(u\|u+v)` kernel | Boolean downset | the **computational** cousin: polarization *is* the fold, and it achieves capacity **[lit, flagged]** |
| **elliptic / AG** | `E[N]` | multiplication by 2 | Riemann–Roch space | tests whether `𝔾_m` is special — the **Lattès gap** noted in R348 |

## 5. Predictions — the falsifiers

- **P1 (species = prime divisors).** `𝒦(μ_n)` is generated by the rotated `μ_ℓ`, `ℓ \mid n`. In
  particular `n` with a single odd prime factor has a crystal (a `μ_ℓ`-crystal), **which refines
  the campaign's own reading**: R117's "odd `n` ⟹ no crystal" is a statement about the *antipodal*
  species and the rate-`1/2` window, not about `𝒦`.
- **P2 (two species at mixed order).** For `n = 2^a3^b`, `𝒦` strictly exceeds the union of
  pair-generated and triple-generated families, and its census by size shows both.
- **P3 (the ladder is the divisor set).** The free-structure ladder has a rung for each `d \mid n`
  (family `\binom{n/d}{m/d}`), so a smooth `n` has a **denser** ladder than a two-power `n`
  [cited: THE_REDUCTION §2's ladder, generalized].
- **P4 (exotics need three primes).** No `T ∈ 𝒦` fails to decompose into disjoint rotated
  `μ_ℓ`'s when `n` has at most **two** prime divisors; the first non-decomposable ("exotic")
  crystals appear at `n` with **three** (`n = 30` is the classical first case) **[lit, flagged]**.
- **P5 (the dictionary is group-borne, not code-borne).** Deleting `B` entirely leaves the
  physics dictionary intact. *Not tested here; stated for the record.*

**How to falsify the theory.** P2 or P4 failing would show the crystal is not governed by the
factorization, i.e. that our classification was an accident of `2^v` rather than an instance of a
law. P3 failing would show the ladder is RS-specific. P5 failing would show the dictionary needs
the code, in which case "information crystal" is the wrong abstraction and the object is
irreducibly a *coding* object.

## 6. Verdict of the first test [round 351, computed exactly]

`notes/PRIZE_PROOF_ROUND351_20260819.md` ran an exhaustive integer-exact census of `𝒦(μ_n)` at
ten orders. **P1, P2, P3, P4 all confirmed**; P5 untested.

| prediction | outcome |
|---|---|
| **P1** species = prime divisors | **confirmed 10/10** — and it *refines* R117: `μ_9`, `μ_{27}` carry `μ_3`-crystals (`8`, `512`), so "odd ⟹ no crystal" was a statement about the antipodal species only |
| **P2** two species at mixed order | **confirmed** — `n=12`: `\|𝒦\| = 100` against `76` by inclusion–exclusion; **24 genuine mixtures**, all odd-size, one pair + one triple each. New criterion: species mix only when their blocks *can* be disjoint (never at `n=15`, half the time at `n=12`) |
| **P3** ladder = divisor set | **confirmed** — `n = 24, 36` carry a `d = 3` rung; two-power `n` cannot |
| **P4** exotics need three primes | **confirmed decisively** — `0` exotics in all eight instances with `≤2` primes (including a million-member census at `n = 36`); **`26,640` of `146,854` at `n = 30`**, smallest of size `6`: a punctured `μ_5`-coset plus a punctured `μ_3`-coset whose punctures are an antipodal pair |

> ### And one law not predicted: `\;\|𝒦(μ_n)\| = \|𝒦(μ_{\mathrm{rad}\,n})\|^{\,n/\mathrm{rad}\,n}\;` —
> exact on all ten orders (`2^{n/2}`, `2^{n/3}`, and **`10^{n/6}`** at `n = 2^a3^b`). The crystal
> count is **multiplicative over the radical tower**. This is the general form of the campaign's
> availability law and the first quantitative result the generalization produced that the
> Reed–Solomon instance could not have suggested. **PROVED in round 352** (Theorem 352-A, three
> lines of Galois theory: the cosets of the radical subgroup are the `ℚ(ζ_r)`-basis directions of
> `ℚ(ζ_n)`, so a vanishing sum cannot borrow across them), in the stronger size-enumerator form
> `𝒦_n(x) = 𝒦_{rad}(x)^{n/rad}`. The campaign's own crystal count, Sperner layer, Pascal triangle
> and the loop are its `r = 2` corollary.

**Consequence for the theory.** The crystal is a function of `(G, Φ)` alone; A3 (the band) and A4
(the ray) are instance data, as the definition claims. And the prize's `n = 2^v` is the
**maximally rigid** factorization type — one species, no mixtures, no exotics — which is *why*
281-A is two lines.

## Fences

The definition is this round's; nothing in the campaign's results depends on it. §2's axioms are a
*proposal* — the claim that they are minimal is not proved, and "derivable rather than assumed" is
an existence claim backed by one worked instance. §3's Lam–Leung and Conway–Jones attributions are
**flagged** (from memory, not re-verified against the sources); the campaign's own 281-A is proved
and is the `n = 2^v` case. §4's polar-coding and AG rows are **flagged** literature readings, not
campaign results. §5's predictions are stated before testing; P1–P4 were tested in `notes/PRIZE_PROOF_ROUND351_20260819.md` and all four held (§6); P5 is not tested. §6's radical law is **proved** in `notes/PRIZE_PROOF_ROUND352_20260819.md` (Theorem 352-A) and verified exactly on thirteen orders; the squarefree base case is **proved** in `notes/PRIZE_PROOF_ROUND353_20260819.md` (353-A/B/C) and the `k ≥ 3` case is solved structurally and algorithmically in `…ROUND354…` (354-A slice reduction for every `k`; 354-C's formula, verified three ways at `r = 30` and computing new exact values at `r = 42,66,70,78,105,110`; no closed form exists, the residue being a rectangle-pair count). R355 settles the odd three-prime case: **exotics exist at `r = 105`** (explicit minimal size-14 certificate), by the general mechanism *puncture `p_k` lines whose punctures form a line of direction `k`* — so the exotic stratum is a three-prime phenomenon, not a two-adic accident. **R356 completes the dichotomy: `𝒦(μ_n)` contains exotics iff `n` has at least three distinct prime divisors** (356-A explicit construction for every squarefree `r`, `k ≥ 3`, size `(s-1)+(p-1)(q-1)`, reproducing the known minima `6` at `30` and `14` at `105`; 356-B the lift off squarefree; the converse is 352-A + 353-B), which also discharges the Lam–Leung flag: for every `n` with at most two prime divisors the crystal now has a proved closed form, and the three-prime exotic threshold is explained (signed line combinations). Nothing here bears on the prize's open items.

**The prize is not proved.**
