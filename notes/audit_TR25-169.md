# Audit: TR25-169 (ECCC) = ePrint 2025/2055 — Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, *On Proximity Gaps for Reed–Solomon Codes*

*2026-07-21. Priority audit requested after a mid-session flag. **The flag was a FALSE ALARM: this
document is already in the corpus, deep-read on 2026-07-20, under its ePrint number 2025/2055**
(`lit_2026_proximity_papers.md` table row + "Deep-read verdict" §). The ECCC report number
TR25-169 did not match the ePrint number, which is what triggered the alarm. Retracting the
"MAJOR FIND / single largest open risk" framing.
Read: abstract, ToC, §1.1, §1.3, §1.4 (all statements), §6 (full), §7.1. Not read: §§2–5, §8,
§7.2–7.3 bodies. Claims tagged; "paper claims" vs "I verified" distinguished throughout.*

---

## 0. LEAD: no red flag fired

| red flag | verdict |
|---|---|
| **proves something we list as OPEN** | **NO.** Nothing on `N_sp`, nothing on the residue, nothing on split-BCH ternary codeword counts. §7.3 is titled *"Limits on proximity gaps over prime fields in the `δ = Ω(1)` regime?"* — **with a question mark**; in our regime they have nothing unconditional. |
| **contradicts anything we banked as [THM]** | **NO.** Checked against `SESSION_CLOSURES.md` §1 items and against my own three results from today (monotonicity in `w`; `P_w` is `B_2[1]` for all odd `p`, `w ≥ 2`; `B_2[1]` non-propagation with matching bounds). The paper touches none of them — they are elementary facts about symmetric functions and pair sums, and nothing here bears on them. |
| **makes an excluded-tool-class work** | **NO.** Their positive results stop *at* Johnson (Thm 1.5 range is `γ ∈ (0, 1−√ρ)`); their negatives use either char-2 subspace polynomials (not our field, not our domain) or a **restricted-sumset conjecture they cannot prove** — and in the direction our corpus already identified as the wrong one. Their own §1.4.3: *"existing results fall far short of the conjecture."* |

**One genuine refinement of the corpus record, and one new cross-link — neither a threat:**
1. The corpus record says the negative is on *"random `𝔽₂`-linear subspaces, char 2 — NOT our
   deterministic 2-power multiplicative subgroup"*. That is correct of **Theorem 1.6**, but the
   corpus did not separately analyse **Theorem 7.1 / 1.13**, which *is* over prime fields on
   **multiplicative subgroup domains** and **can be instantiated with `D = μ_{2^v}` exactly** (§2.3).
   It lands at proximity loss `Θ(1/log n)` — the KKH strip — so it is compatible, but the corpus
   sentence as written is too strong and should be amended.
2. **Our (R3) target implies their Conjecture 1.12** (§3.1), by the elementary support-vs-max
   inequality. New, and it inverts the expected relationship.

---

## 1. Identification and coverage

**[VERIFIED]** ECCC Report No. 169 (2025), 7 November 2025. Authors: Eli Ben-Sasson, Dan Carmon,
Ulrich Haböck (StarkWare); Swastik Kopparty, Shubhangi Saraf (Toronto). The abstract matches
`lit_2026_proximity_papers.md` line 155 bullet-for-bullet (`O(1)` exceptions at unique decoding,
`O(n)` at Johnson down from `O(n²)`, `Ω(n^{1.99})` negative beyond Johnson, general `n^τ` tradeoff),
and Conjecture 1.12 is the object that note already cross-references at line 205. **Same paper.**

**Coverage verdict: COVERED.** `notes/lit_2026_proximity_papers.md` — table row for 2025/2055, plus
the "Deep-read verdict: 2026/861 and 2025/2055 (2026-07-20)" section. Genuine delta reported in §§2.3,
3.1, 4 below; everything else here is confirmation of an existing record.

---

## 2. Deliverable (1) — the theorem statements, with parameter ranges

### 2.1 Positive results (all: arbitrary evaluation domain `D ⊆ 𝔽_q`, any field)

- **Thm 1.3** (up to half the minimum distance). `C = RS[𝔽_q, D, k]`, `n = |D|`, `δ = 1 − k/n`,
  `γ ∈ [δ/3, δ/2 − 1/n]`. If `|{z : Δ(u_0+z·u_1, C) ≤ γ}| = a ≥ (δ/γ − 1)·1/(δ−2γ)` then
  `Δ([u_0,u_1], C²) ≤ (1 + 1/(a−1))·γ`. **Key point: for `ε*` and `δ/2 − γ` positive constants, `a`
  is a constant** — improving `BCI⁺20`'s `O(n)` by a factor `Θ(n)` in soundness error.
- **Cor 1.4** (lossless version): `δ ≥ (3−√2)/√n`, `γ ∈ [δ/3, δ/2 − 3/(8n)]`, `a > γn+1` ⟹
  `Δ([u_0,u_1],C²) ≤ γ`. Paper claims this is **optimal on its range** (matches AHIV17/RZ18).
- **Thm 1.5** (up to Johnson). `ρ = k/n = 1−δ`, `γ ∈ (0, 1−√ρ)`, `η = 1−√ρ−γ`,
  `m = max(⌈√ρ/(2η)⌉, 3)`. If `a > [2(m+½)⁵+3(m+½)γρ]/(3ρ^{3/2})·n + (m+½)/√ρ = O_ρ(n/η⁵)` then
  `Δ([u_0,u_1],C²) ≤ γ` with **zero proximity loss**. Improves `BCI⁺20` Thm 5.1 "by more than a
  factor `n`".

> **Range note, load-bearing:** Thm 1.5's hypothesis is `γ < 1 − √ρ`, i.e. **strictly inside
> Johnson**. Their positive machinery does **not** cross the Johnson radius. `[VERIFIED from the
> statement]` This is exactly the corpus's existing reading and it is why nothing here touches the
> interior band.

**Technique (§1.3.3).** Berlekamp–Welch and Guruswami–Sudan interpolation in the rational function
field `𝕂 = 𝔽_q(Z)`, with the improvement coming from making the interpolation linear system
**significantly under-determined** rather than barely so: an `n × (n+λn)` matrix of degree-1
polynomials in `Z` has a kernel vector of degree `O_λ(1)` rather than `O(n)`. The paper describes
this as *"a polynomial analogue of Siegel's Lemma from number theory, used in Diophantine
approximation and transcendence."*

### 2.2 Negative results — characteristic 2 (do NOT touch us)

- **Thm 1.6.** `τ` a fixed positive integer, `λ_τ = 2^{−(τ+2)}`, `δ = 1−λ_τ`, `γ = 1−4λ_τ`. For all
  `𝔽_q` **of characteristic 2**, there are RS codes with `n = O(q^{(1+ε)/τ})` and `f,g` with
  `|{z : Δ(f+zg,C) ≤ γ}| ≥ (1−o(1))q ≥ n^{τ(1−ε)}`, yet `Δ([f,g],C²) ≥ 1−2λ_τ`.
  **Cor 1.7** is the `τ=2` case: `δ=15/16`, `γ=3/4`, `a ≥ n^{2(1−ε)}` — the `Ω(n^{1.99})` headline.
- **Domain:** *"The evaluation domain `D` is essentially a uniformly random `𝔽_2`-subspace of `𝔽_q`
  of size `≈ q^{(1+ε)/τ}`."* Technique: **subspace polynomials** + second moment method.
- **Authors' own scope caveat, quoted:** *"It seems plausible to us that analogues of this statement
  hold over any `𝔽_q` with constant characteristic, but we have not checked this."* And: *"the
  conjecture may hold, even with `τ = 1`, for fields of prime cardinality, or for well chosen
  evaluation domains `D` over fields of characteristic 2."*

> **Verdict: does not apply to us.** Prime field vs char 2; multiplicative subgroup vs additive
> `𝔽_2`-subspace; deterministic `μ_{2^v}` vs uniformly random subspace. Three independent
> mismatches. This confirms the corpus record exactly.

### 2.3 Negative results — prime fields (the part that needs care)

**Thm 1.9 (all RS codes, unconditional).** `γ = LDR_{𝔽_q,D,q}(δ) + 2/n` ⟹ ∃ `f,g` with
`|{z : Δ(f+zg,C) ≤ γ}| ≥ q/(2n)` but `Δ([f,g],C²) ≥ δ − 1/n`. (Def 1.8: `LDR_{𝔽_q,D,L}(δ)` = largest
`γ` such that every Hamming ball of radius `γ` contains `≤ L` codewords.) Proved in §6 — I read the
proof: Lemma 6.1 (Cauchy–Schwarz second moment: a set `L` of functions pairwise agreeing in `≤ A`
places has `E_α|L(α)| ≥ ½min(|L|, |S|/A)`), then `f = c(x)/(x−α)`, `g = −1/(x−α)`. **I verified the
Lemma 6.1 proof line by line; it is correct and elementary.**

**Thm 7.1 (the general prime-field construction) — this is the one to look at.** Let
`G ⊆ H ⊆ 𝔽_q^*` be multiplicative subgroups, `Φ : H → G`, `x ↦ x^c`, `c = |H|/|G|`. Given `E ⊆ G`
and `ℓ, a ≥ 1` with
```
        |E^{(+ℓ)}| = |{ e_1+…+e_ℓ : e_i ∈ E distinct }| ≥ a ,
```
let `C = RS[𝔽_q, D, n−(ℓ+2)c]` with `D = Φ^{-1}(E)`, `|D| = n`, `δ = (ℓ+2)c/n`. Then for
`γ = ℓc/n = (ℓ/(ℓ+2))·δ` there exist `f,g` with `|{z : Δ(f+zg,C) ≤ γ}| ≥ a` and
`Δ([f,g],C²) ≥ (ℓ+1)c/n = ((ℓ+1)/ℓ)·γ`. The witnesses are the **monomials** `f = x^{n−ℓc}`,
`g = x^{n−(ℓ+1)c}`, and the bad `z` are exactly `z = s − Σ_{i=1}^{ℓ} e_i` with `s = Σ_{α∈E} α`.

**Thm 1.13 / Conj 1.12** instantiate this: `(q,a,b)` *admissible* if some subgroup `G` of order `b`
has `|G^{(+⌊b/2⌋)}| ≥ a`; **Conjecture 1.12**: for infinitely many primes `q` there is `b ≤ 10 log q`
with `(q, q/10, b)` admissible. Consequence stated in the paper: *"for RS codes over prime fields,
for infinitely many `n`, when `γ = δ − Θ(1/log n)` and `a ≥ q/10 ≥ n/10`, we must have a proximity
loss of `Θ(1/log n)`."*

> **⚠ CORPUS AMENDMENT NEEDED. [DERIV, mine]** `lit_2026_proximity_papers.md` says the negative is
> *"NOT our deterministic 2-power multiplicative subgroup"*. True of Thm 1.6; **not true of
> Thm 7.1**. Take `H = μ_{2^v}`, `G ≤ H` of order `b = 2^j`, `E = G`; then `D = Φ^{-1}(G) = H = μ_{2^v}`
> — **our exact domain**. So Thm 7.1 *can* produce a bad proximity-gap instance on `μ_n`.
>
> **But it is not a threat, and here is the arithmetic. [DERIV]** With `E = G`, `b = 2^j`,
> `ℓ ≈ b/2`, `c = n/b`: `δ = (ℓ+2)c/n ≈ ½`, and the proximity loss relative to `γ` is
> `γ/ℓ ≈ 1/(2ℓ) ≈ 1/b`. Conjecture 1.12 needs `b ≲ 10 log q`, so the loss is `Θ(1/log n)` and the
> radius is `γ = δ − Θ(1/log n)`. **That is the KKH strip** — the region `THE_RESIDUE.md` §1 already
> records as FALSE, and which `lambda0_growth.md` independently reproduces from `Λ₀`. The
> construction cannot be pushed into the interior: making the loss `o(1/log n)` requires `b = ω(log q)`,
> and then Conjecture 1.12's hypothesis `|G^{(+ℓ)}| ≥ q/10` is not what is being conjectured.
>
> **Net: the corpus's conclusion is unchanged and correct; one sentence in it is overstated.**

**Thms 1.15 / 1.16 (§1.4.4, prime `q`, the `δ/3` and `δ/2` phase transitions).** Table 2 rows: `δ = c/n`
with `c = O(1)`, and `δ = n^ε/n` with `ε ∈ (0,1/4)`; domain `D = 𝔽_q`, `n = q`. **These are the
`δ = o(1)` regime — vanishing relative distance and the full field as domain.** Our object has
`δ = Ω(1)` and `D = μ_n ⊊ 𝔽_p^*`. Does not apply. `[VERIFIED from Table 2 and §1.4.4 heading]`

---

## 3. Deliverable (2) — the reduction, and its direction

**The paper's claim (abstract):** *"for all Reed–Solomon codes, we show that improved proximity gaps
imply improved bounds for their list-decodability. This shows that improved bounds on the
list-decoding radius of Reed–Solomon codes is a prerequisite for any new proximity gaps results
beyond the Johnson radius."*

**Formally this is Thm 1.9 in contrapositive:** proximity gaps with `o(1)` loss and small `a` cannot
hold at any `γ` past `LDR_{𝔽_q,D,q}(δ)`. So:

```
        proximity gaps beyond Johnson   ⟹   list-decoding (Λ_max) bounds beyond Johnson.
```

**Answer to the coordinator's question: this is the SAME direction our campaign assumes, and it
upgrades our framing from a strategic choice to a theorem.** The corpus attacks `Λ_max` as primary
and treats gaps as downstream (`THE_RESIDUE.md` (R1), `map_680.md`). TR25-169 proves that ordering is
**forced**: there is no route to a beyond-Johnson gap result that bypasses the list quantity.
**Nothing in our framing is unnecessary or wrong; one part of it is now externally certified.**
`[THM, theirs; I verified the §6 proof]`

Dictionary, exact: Def 1.8's `LDR_{𝔽_q,D,L}(δ)` is our `Λ_max ≤ L` question with `D = μ_n`
(`Λ_max(m,w) ≤ L ⟺ γ ≤ LDR`). Note their `LDR_{𝔽_q,n,L}` takes a **min over domains `D`** — a
worst-case-over-`D` quantity — whereas ours fixes `D = μ_n`. Thm 1.9 is stated for fixed `D`, so it
applies to ours directly.

### 3.1 NEW: our target implies their Conjecture 1.12

**[THM, mine — elementary]** For any `E ⊆ 𝔽_q` and `ℓ`, since all `C(|E|,ℓ)` restricted `ℓ`-sums land
in `E^{(+ℓ)}`,
```
        |E^{(+ℓ)}|  ≥  C(|E|, ℓ) / max_z r_ℓ(z) ,
```
where `r_ℓ(z) = #{ℓ-subsets of E summing to z}`. (This is THM 2 of `sidon_Bm_propagation.md` §1.2.)

**Consequence.** `max_z r_ℓ` is exactly our `Λ_max` in the `w = 1` case for the set `E`. With
`E = G` of order `b` and `ℓ = ⌊b/2⌋`, `C(b, b/2) ≈ 2^b/√b`. So a `poly` bound on the representation
function gives `|G^{(+ℓ)}| ≥ 2^b/(√b · poly)`, which at `b ≈ 10 log₂ q` is `≈ q^{10}/poly`, capped at
`q` — **comfortably clearing Conjecture 1.12's `q/10` threshold.**

> **So: proving our residue (even only its `w = 1` shadow, for a suitable subgroup) would PROVE
> BCIKS Conjecture 1.12 and make their conditional prime-field negative unconditional.**

Three things follow, and they are worth banking:

- **The relationship is the reverse of what one might expect.** Our target is *stronger* than the
  field authority's open conjecture, not weaker. Their conjecture is a **support lower bound**; ours
  is a **max upper bound**; the latter implies the former and not conversely. This is precisely the
  direction mismatch `restricted_sumsets.md` §0 and `THE_RESIDUE.md` §5 recorded — now confirmed from
  the outside, by seeing the authority team need the easy direction and fail to get it.
- **It is not a contradiction.** Proving our residue would make their negative unconditional *in the
  KKH strip*, where we already assert the answer is bad. Our target is `Λ_max ≤ poly` in the
  **interior** (`γ_ours ≳ 1/log n`); their construction lives at `γ_ours ≍ 1/log n`. Consistent.
- **Calibration of difficulty.** *"Existing results fall far short of the conjecture. The strongest
  unconditional result in this direction, of Glibichuk and Konyagin [GK07], implies that the `ℓ`-wise
  sumset of `G` has size at least `|G|^{Ω(log ℓ)}`, which is far short of what the conjecture asks
  for."* Our residue implies something the literature cannot currently reach even in its weaker
  form. `[VERIFIED — quoted from §1.4.3]`

---

## 4. Deliverable (4) — relation to KKH

**Same author line, and KKH supersedes.** Haböck is a co-author of both TR25-169 (Nov 2025) and KKH
= ePrint 2026/782 Krachun–Kazanin–Haböck. The corpus already records this adjacency
(`lit_2026_proximity_papers.md` lines 167, 177). Precisely:

| | TR25-169 §7 (Nov 2025) | KKH 2026/782 |
|---|---|---|
| statement | prime-field proximity loss `Θ(1/log n)` at `γ = δ − Θ(1/log n)` | `2^{Ω(1/η)}` close codewords, `η = Θ(1/log n)` |
| domain | multiplicative subgroup `H ⊇ G`, `\|G\| = b ≲ 10 log q` | prime-field subgroups |
| status | **CONDITIONAL on Conjecture 1.12** | **unconditional** (corpus: "the authoritative disproof") |

**Verdict: KKH sharpens and unconditionalises what TR25-169 could only conjecture.** TR25-169 does
**not** supersede KKH, does not contradict it, and does not move the `1/log n` boundary. Both land at
the same scale, and our own `Λ₀ = 2^{(H(ρ)/2)/η}` derivation lands there too — **three independent
arrivals at `γ ≍ 1/log n`**, which is a genuine consistency check on our classification.
`[DERIV]`

---

## 5. Deliverable (3) — red flags, one by one

**(a) Proves something we list as OPEN?** **NO.**
- `N_sp ≤ poly(n)` uniformly in `m`: not mentioned; the paper has no `μ_n` sporadic-count content.
- The residue itself: **NO — the opposite.** Thm 1.9 makes our residue a *prerequisite* for their
  own field's next step. §7.3's heading carries a question mark: in the `δ = Ω(1)` prime-field
  regime they have nothing unconditional.
- Ternary near-minimum-weight split-BCH codeword counts: not mentioned. `lit_sweep28`'s
  `[NOT FOUND]` stands.
- *(Noted: the coordinator's message says `ε = poly(n)` has since been proved equivalent to the
  residue, so it is no longer a separate item. Nothing here bears on it either.)*

**(b) Contradicts anything banked as [THM]?** **NO.** Specifically checked:
- **Monotonicity `Λ_max(m,w+1) ≤ Λ_max(m,w)`** — a projection fact about elementary symmetric
  functions; the paper contains nothing about symmetric-function fibres. Untouched.
- **`P_w` is `B_2[1]` for every odd `p`, `w ≥ 2`** — proved from `e_2 = (e_1²−p_2)/2`; untouched.
- **`B_2[1] ⇏ B_m[f(m)]`, truth `Θ(k^{m−2}/m!)`** — untouched. (Their Conj 1.12 uses the *support*
  functional, which my THM 2 relates to the max in the direction described in §3.1 — consistent, not
  contradictory.)
- **Johnson-region results** (`rem_extreme_value.md` §21, the Plotkin=Johnson identity): their
  Thm 1.5 is a proximity-gap statement *at* Johnson with improved exception count; it neither uses
  nor contradicts our list-size constant.
- `SESSION_CLOSURES.md` §1 items: the paper's content is disjoint from all of them.

**(c) Makes an excluded-tool-class work?** **NO.** Against `THE_RESIDUE.md` §5:
- *restricted sumsets* — they **use** it (Conj 1.12) and **cannot prove it**; and they need the
  support-from-below direction our corpus already identified as the wrong one for us. Excluded class
  confirmed, from the outside.
- *moment methods* — Lemma 6.1 is a second-moment/Cauchy–Schwarz argument, but it produces a **lower**
  bound on the number of attained values. Same direction mismatch; no upper bound on any
  representation function. Does not break our exclusion.
- *combinatorial / packing*, *exponential sums*, *geometry of numbers*, *difference-set/Galois*,
  *Chebotarev*, *averaging over `p`*, *spectrum-constrained LP* — not used.
- Their positive technique (Siegel's-lemma-style under-determined interpolation) is a **Johnson-capped**
  method by their own Thm 1.5 range, consistent with our record that Guruswami–Sudan caps at `1−√ρ`.

---

## 6. Techniques we lack

1. **The polynomial Siegel's lemma / under-determined interpolation trick** (§1.3.3): an
   `n × (n+λn)` matrix of degree-1 polynomials in `Z` has a kernel vector of degree `O_λ(1)`, versus
   `O(n)` from Cramer. **[GAP — genuinely absent from the corpus.]** `grep -i siegel notes/` returns
   only unrelated hits (Siegel transforms in `lit_verify_A536_deep_research.md`, Siegel zeros in
   `submission_stark_prime_admissibility.md`). *Honest assessment of value: it improves the exception
   count `a` inside Johnson; it does not move the radius, so it does not bear on the residue. Low
   priority, but worth recording as a real technique gap.*
2. **Subspace polynomials + second moment for constructing bad domains** (§5, char 2). Not applicable
   (additive structure), but it is the only known machine for *manufacturing* proximity-gap
   counterexamples, and we have no analogue on the multiplicative side. **[GAP, not actionable.]**
3. **Lemma 6.1** ("many values at a random point"). Elementary and now understood; not new leverage
   (wrong direction), but a clean tool to have named.

---

## 7. Ledger

| item | tag |
|---|---|
| TR25-169 = ePrint 2025/2055; already deep-read 2026-07-20 | **[VERIFIED]** — false alarm retracted |
| Positive results stop at Johnson (`γ < 1−√ρ` in Thm 1.5) | **[VERIFIED from statement]** |
| Thm 1.6 negative is char 2, random `𝔽_2`-subspace domain | **[VERIFIED]** — confirms corpus |
| **Thm 7.1 CAN be instantiated on `D = μ_{2^v}`** | **[DERIV, mine]** — corpus sentence overstated |
| …but it lands at loss `Θ(1/log n)` = the KKH strip ⟹ compatible | **[DERIV, mine]** |
| Thms 1.15/1.16 prime-field negatives are `δ = o(1)`, `D = 𝔽_q` | **[VERIFIED from Table 2]** |
| Thm 1.9: gaps beyond Johnson ⟹ list-decoding bounds | **[THM, theirs; §6 proof verified by me]** |
| ⟹ our `Λ_max`-first framing is **forced**, not merely chosen | **[DERIV]** |
| **Our residue implies their Conjecture 1.12** | **[THM, mine]** (§3.1) |
| Glibichuk–Konyagin `\|G\|^{Ω(log ℓ)}` is far short of Conj 1.12 | **[VERIFIED — quoted]** |
| KKH unconditionalises TR25-169 §7; same author line (Haböck) | **[DERIV]** |
| no red flag of any of the three kinds | **[VERIFIED]** |

**Honest scope.** I read §1 in full, §6 in full, §7.1, and Table 2; I did **not** read §§2–5 (proofs
of the positive results and of Thm 1.6), §7.2–7.3 bodies, or §8 (STARK attacks). So my "no red flag"
verdict rests on the *statements* of every theorem plus the proofs of Thm 1.9/Lemma 6.1 and the
construction in Thm 7.1. If a red flag were hiding, the likeliest place is §8 (attacks on STARKs near
the list-decoding radius, incl. the "Ethstark toy problem"), which is application-facing and which I
did not open — **flagged as the one unaudited section with any plausible bearing.**

**Recommended corpus edits:**
1. `lit_2026_proximity_papers.md`, "Deep-read verdict" §: amend *"NOT our deterministic 2-power
   multiplicative subgroup"* to scope it to Thm 1.6, and add Thm 7.1's `μ_{2^v}`-instantiability with
   the `Θ(1/log n)` containment argument.
2. Add the TR25-169 ↔ 2025/2055 identity to the table so the ECCC number does not trigger this alarm
   again.
3. Bank Thm 1.9 in `THE_RESIDUE.md` as external certification that (R1) is the forced primary object.

---

# APPENDIX A (2026-07-21, later same day) — ⚠ RETRACTION of the §3.1 cross-link, and §8

## A.0 ⚠⚠ RETRACTION: "(R) implies BCIKS Conjecture 1.12" is FALSE. Do not lean on it.

**I was asked to make §3.1 solid before the corpus leans on it. It does not survive the check.
It has been banked in `THE_RESIDUE.md` §0 and must be removed.**

The inequality itself is fine. The error is in **which `Λ_max` it involves**.

**[THM, correct]** For `E ⊆ 𝔽_q`, `|E^{(+ℓ)}| ≥ C(|E|,ℓ) / max_z r_ℓ(z)`, where `r_ℓ(z)` counts
`ℓ`-subsets of `E` summing to `z`. `r_ℓ` prescribes **only the sum** — it is `Λ_max(ℓ, w=1)`.

**[THM, fatal]** By the monotonicity theorem I proved earlier today
(`sidon_Bm_propagation.md` §2), `Λ_max(m,w)` is **non-increasing in `w`**, so
```
        Λ_max(m, 1)  ≥  Λ_max(m, γn) .
```
**The monotonicity runs the wrong way for this cross-link.** (R) is a statement at `w = γn`; the
cross-link needs one at `w = 1`. A bound at `w = γn` gives **no information** at `w = 1`. My §3.1
silently identified the two.

**And the `w = 1` quantity is not small.** `Λ_max(m,1) ≈ C(n,m)/p`, which at `m = n/2` is
`≈ 2^n/(p√n)` — exponentially large for any `p` polynomial in `n`. So the needed hypothesis is not
merely unproved by (R); **it is false in the form (R) is stated.**

**Two further independent mismatches, each alone sufficient:**

| | our (R) | Conjecture 1.12 |
|---|---|---|
| redundancy | `w = γn`, `γ` constant | `w = 1` (sum only) |
| subgroup | `μ_{2^v}`, `n ≈ √p` or `n = 2^{20}` | `G` of order `b ≤ 10 log q` — **logarithmic** |
| family | `n` a power of 2, `n \| p−1` | any `b`; no 2-power condition |
| quantifier | `∀` primes/`n`/`m` in range | `∃` infinitely many `q`, `∃ b`, `∃ G` |

The subgroup-size mismatch is on its own decisive: with `n ≈ √p` and `b ≤ 10 log q`, the two
parameter ranges are **disjoint**, and "poly(n)" at `n = b ≤ 10 log q` is not even the right
target shape (Conj 1.12 needs support `≥ q/10 ≈ 2^{b/10}/10`, i.e. *exponential* in `b`).

**Corrected statement of what is true.** `[THM]`
> An anti-concentration bound for **subset sums** (`w = 1`) of a multiplicative subgroup `G ≤ 𝔽_q^*`
> of order `b`, at `ℓ = ⌊b/2⌋`, of the form `max_z r_ℓ(z) ≤ C(b,ℓ)·10/q`, implies `(q,q/10,b)` is
> admissible. Conjecture 1.12 asks for such a `b ≤ 10 log q` for infinitely many `q`.

That is a `w = 1` statement about logarithmically-small subgroups. It is a **cousin** of our object —
which is exactly, and only, what `lit_2026_proximity_papers.md` already said ("our object's cousin").
**The corpus's original characterisation was right and my "strictly stronger" upgrade was wrong.**

**Required corpus edits:** revert the second banked item in `THE_RESIDUE.md` §0 (commit 3545962), and
restore the "cousin" language. The Thm 1.9 item banked alongside it is **unaffected and stands** —
that one I verified from the paper's own §6 proof, not by an inference of mine.

**Lesson for the ledger.** The failure mode was exactly the one the coordinator anticipated: a
one-line inequality, correct in itself, applied across a quantifier/parameter boundary without
checking that the two `Λ_max`'s were the same object. My own monotonicity theorem was the refutation
and I had proved it four hours earlier. Flagging this as a self-caught error of the same species as
the `C = 3` and `G(0) = Λ₀ + n·N_sp` retractions already in `rem_extreme_value.md`.

## A.1 §8 — attacks on STARKs near the list-decoding radius

Read §8.3 (the Ethstark toy problem) in full; §§8.1–8.2 skimmed via §8.3's use of them.

**The protocol (Sta23 toy problem).** `C = RS[𝔽_q,D,k]`, `δ = 1−k/n`. Prover sends `f : D → 𝔽_q`;
verifier picks `α,β` uniformly; prover must convince that `f ∈ C` with underlying `F(α) = β`, via
FRI with repetition parameter `t` on `h^{f,α,β}(x) = (f(x)−β)/(x−α) ∈ C' = RS[𝔽_q,D,k−1]`.

**Believed-best prover success (Sta23):** `1/q + (1−δ)^t`.

**[THM, theirs — Lemma 8.4]** Let `γ_q = LDR_{𝔽_q,D,q}(δ) + 1/n`. Then there is `f` with
`Pr_{α,β}[Δ(h^{f,α,β}, C') ≤ γ_q] ≥ 1/(2n)`, giving prover success
```
        1/(2n)  +  (1 − γ_q)^t .
```
*Proof (I read it):* take `f` with `|{P ∈ C : Δ(f,P) ≤ γ_q}| ≥ q` (exists by definition of `γ_q`),
apply Lemma 6.1 with `S = 𝔽_q` to get `E_α|L(α)| ≥ ½min(q, q/k) ≥ q/(2n)`, then quotient. Correct.

**Two separate degradations versus the believed bound:**
1. **Additive term `1/q → 1/(2n)`.** Since `n ≪ q`, this is a large worsening and is
   **unconditional — it does not depend on `LDR` at all.**
2. **Base `(1−δ) → (1−γ_q)`.** This bites **iff `γ_q < δ`**, i.e. iff the code's list-decoding radius
   at list size `q` is strictly below the distance. The paper: *"If the Reed–Solomon code `C` has a
   small list decoding radius for list size `q`, then this is potentially a much larger success
   probability. Examples of (infinite families of) Reed–Solomon codes with `γ_q < δ − Ω(1)` are
   known, for example in [BSKR06]."*

> **Bearing on us: the attack's strength is governed EXACTLY by `LDR` = our `Λ_max` question.** This
> is a second, independent appearance of the same reduction as Thm 1.9, now on the *concrete attack*
> side rather than the abstract-gap side. It reinforces (does not threaten) our framing.
>
> **The `γ_q < δ − Ω(1)` examples are [BSKR06]** = Ben-Sasson–Kopparty–Radhakrishnan, *subspace
> polynomials and list decoding of RS codes* — **characteristic 2, subspace-polynomial domains**,
> the same char-2 machinery as their Thm 1.6. **No prime-field / `μ_n` instance is exhibited.**
> `[VERIFIED]`

### A.1.1 Consistency with our security-bits ledger — CONFIRMED, and I can now derive the factor 2

Our ledger records the proved-vs-conjectured gap as **exactly a factor 2 in queries at every rate and
field**. §8.3 lets me derive that rather than assert it. `[DERIV, mine]`

For target security `2^{−λ}`, the query count from a soundness base `(1−γ)^t` is
`t = λ/log₂(1/(1−γ))`. Proved radius is Johnson `γ_J = 1−√ρ`; conjectured radius is capacity
`γ_c = 1−ρ` (`ρ` = rate). Then
```
        t_J / t_c  =  log₂(1/(1−γ_c)) / log₂(1/(1−γ_J))
                   =  log₂(1/ρ) / log₂(1/√ρ)
                   =  log₂(1/ρ) / (½ log₂(1/ρ))  =  2      exactly, for every ρ ∈ (0,1).
```
**The factor 2 is precisely the square root in the Johnson radius**, and it is rate-independent and
field-independent as the ledger states. `[THM, elementary]` This is a clean independent confirmation
of a banked ledger entry, and it now has a one-line reason rather than a table of instances.

**What §8 adds that the ledger does not have:** the **additive** `1/(2n)` term of Lemma 8.4 is
unconditional and independent of the list-decoding question. Our ledger's factor-2 accounting is
about the *exponential* term only. `[GAP — small, but real: the additive floor is not in our
security-bits picture.]` For deployed parameters (`n = 2^{20}`, `λ = 100`) a `1/(2n) ≈ 2^{−21}`
floor is far above `2^{−100}` and would dominate unless the protocol composition removes it — I have
**not** checked whether the deployed STARK constructions are subject to this floor, and it is
outside my competence in this session to say. **Recommend routing this one item to whoever owns the
security-bits ledger.**

**Red-flag verdict on §8: none fired.** No proof of anything on our open list; no contradiction of
any `[THM]`; no excluded-tool-class made to work. The section is an application of Lemma 6.1, already
audited.

---

# APPENDIX B — Kambiré `2604.09724` vs Thm 7.1: the three questions

*Read: title/abstract, §1, Theorem 1 + "Setting parameters", §2 construction and the counting setup
(pp. 1–3). Not read: the Linnik computation in full, or the closing sections.*

## B.0 ⚠ POINT (3) FIRST — the chain does not exist, because I retracted its first link

**The coordinator's point (3) is built on my §3.1 cross-link, which I retracted earlier this same
turn in Appendix A.0 (before this message arrived).** So, explicitly:

```
   (R)  ⟹  BCIKS Conj 1.12   —  FALSE, retracted (A.0): monotonicity in w runs the wrong way,
                                 and the subgroup-size ranges are disjoint.
   Conj 1.12  ⟹  Kambiré unconditional  —  MOOT, and doubly so: Kambiré does not use Conj 1.12
                                            at all (B.2).
```

**So the feared position — "we are trying to prove something that implies a counterexample to
something we also want to be true" — does not arise.** But the worry is a good one and deserves an
answer that does not depend on my retraction. Here it is, in three layers:

**Layer 1 — different quantities.** (R) bounds `Λ_max`, the **list size** at a single word.
Kambiré Thm 1 bounds `|{z ∈ 𝔽_p : Δ(f+zg, C) ≤ δ}|`, the **number of bad scalars** on one line.
These are different functionals. Thm 1.9 runs *gaps ⟹ list-decoding*, so a **gaps failure is the
conclusion of that implication, not its hypothesis** — it does not hand back a list-size lower bound.
`[DERIV]` **⚠ Flagging for the corpus:** `lit_2026_proximity_papers.md` glosses KKH as
"`2^{Ω(1/η)}` **close points**", and `lambda0_growth.md` matches that against `Λ₀`, a **list**
count. If "close points" there means bad scalars, that identification needs re-checking. **I have not
verified it either way and it should not be assumed.**

**Layer 2 — even read as list sizes, the numbers are compatible.** Kambiré produces `n^C` — a
**polynomial** count. (R) asserts `Λ_max ≤ poly(n)`. **A polynomial lower bound does not contradict a
polynomial upper bound.** What Kambiré refutes is the `n^τ`-*bounded* proximity gaps conjecture (for
every `τ`), which is a much stronger requirement than ours. `[DERIV]`

**Layer 3 — why both are true at once, structurally.** Both the counterexamples and our target are
the *same* pseudorandomness statement, read at different redundancies `w`. Recall
`A = C(n,m)/p^w` and my monotonicity theorem `Λ_max(m,1) ≥ Λ_max(m,w)`:
- at `w = 1` with a small field, `A ≫ 1`, fibres are huge, and "sums spread out" is exactly what
  *builds* the counterexample (it supplies many distinct bad `z`);
- at `w = γn`, `A ≪ 1`, and the same pseudorandomness makes fibres `O(1)` — our target.

The crossover `A = 1` is at `γ ≍ 1/log p`. **That is why all three derivations — KKH, Kambiré's
`η = 2/(K log₂ n)`, and our own `Λ₀ = 2^{(H(ρ)/2)/η}` — land on `1/log n`: it is the same threshold.**
No contradiction; one phenomenon, two sides. `[DERIV]`

## B.1 POINT (1) — does Kambiré reach the interior? **NO, and it moves the wrong way.**

**Theorem 1 (Kambiré), as stated.** For every constant `C > 0` and rate `ρ ∈ (0, ½)`, there are
infinitely many `(n,k)` with `δ = (1 − k/n) − Ω(1/log n)` such that: there is a prime `p < n^A`,
`p ≡ 1 (mod n)`; with `ω` a primitive `n`-th root in `𝔽_p^×`, **`D = ⟨ω⟩`** and `C = RS[𝔽_p, D, k]`,
there exist `f,g` with `|{z : Δ(f+zg, C) ≤ δ}| ≥ n^C` and `Δ([f,g], C²) > δ`.

**Our domain, confirmed.** `n := sm` with `s = 2^α` and `m = 2^{2^α/K − α}`, so
`n = 2^{2^α/K}` — **a power of two**, and `D = ⟨ω⟩ = μ_{2^v}` exactly. `[VERIFIED from the parameter
setting]` So this *is* the `μ_{2^v}` instantiation of Thm 7.1 that I flagged as possible in §2.3;
`H = ⟨ξ⟩` of order `s`, `H^{(+r)}` the restricted `r`-fold sumset, `f = X^{rm}`, `g = X^{(r−1)m}` —
the same template.

**The capacity gap, computed exactly.** He sets `η := (1−ρ) − δ = 2/s`, and identity (2) of the
parameter setting gives `K log₂ n = s`. Hence
```
        η  =  2 / (K log₂ n) ,        K ≈ max{ C/(ρ log(1/(2ρ))) , 9/(2 log 8) } .
```
**[DERIV, mine, from his identities]** Two consequences:

1. `η = Θ(1/log n)` — **squarely the KKH strip**, exactly as my §2.3 estimate predicted. My earlier
   conclusion **stands, now against the explicit construction rather than a generic estimate.**
2. **The trade-off runs against the interior.** `K` grows linearly in `C`, so demanding more bad
   scalars (`n^C`) forces `η` *smaller* — i.e. **closer to capacity, further from our window.** The
   construction cannot be pushed up into `γ ≳ 1/8`; pushing it at all pushes it the wrong way.

**Note the coordinate identity:** his `η = (1−ρ) − δ` and our `γ = (1−δ) − ρ` are the *same
quantity*. So Kambiré sits at `γ = 2/(K log₂ n)` — the **lower edge** of our open window, with a
constant that shrinks as `C` grows.

**A genuine consistency check, and a pleasing one.** `lambda0_growth.md` predicts that at
`γ = c/log₂ n` the char-0 count is polynomial of degree `H(ρ)/(2c)`. With `c = 2/K` that degree is
`H(ρ)K/4 ∝ C`. Kambiré independently constructs `n^C`. **His construction's polynomial degree and our
`Λ₀` classification's predicted degree are proportional, with the same parameter.** Two independent
derivations agreeing on the exponent is a real check on our char-0 classification. `[DERIV]`

## B.2 POINT (2) — **UNCONDITIONAL.** And the mechanism matters.

Kambiré does **not** assume Conjecture 1.12. Where Thm 7.1 requires `|E^{(+ℓ)}| ≥ a` as a hypothesis
about a *given* `𝔽_q`, Kambiré **chooses the prime last**: he fixes the combinatorial data
(`s, r, m, H`), notes the subset sums `Σ_{i} ξ_i` are distinct in characteristic zero, and then uses
a **quantitative Linnik theorem** to produce `p ≡ 1 (mod n)` with `p < n^A` at which the relevant
subset-sum values remain distinct in `𝔽_p`. `[VERIFIED — this is his stated two-part structure]`

> **This is the whole trick, and it is worth banking as a technique:** the conjectural hypothesis
> (large restricted sumset over a *fixed* field) is replaced by a *characteristic-zero distinctness
> fact plus prime avoidance*. Quantifier order does the work — `∃p` after `∃` combinatorics, rather
> than `∀p`.

**Consequences for our external picture:**
- TR25-169 §7's prime-field negative is **no longer conditional** in the `μ_{2^v}` case; Kambiré
  supplies it outright. Our §4 ledger row ("TR25-169 conditional; KKH unconditional") should be
  amended to include Kambiré as the explicit, constructive route.
- It **corroborates**, by construction, the corpus's own measurement that the bad primes are the
  *small* ones (`p < n^A`), which the coordinator has recorded in `PROGRAM_sidon_primes.md`.
- **[GAP — technique]** "Characteristic-zero distinctness + quantitative Linnik to select a good
  prime" is not in our toolkit. Note it is used here to *build a counterexample*; whether it can be
  inverted to *exclude* bad primes (which is what we would want) is not obvious and I make no claim.

## B.3 Red-flag verdict on Kambiré

**None fires, but one item needs the corpus's attention.**
- Proves nothing on our open list; `n^C` is polynomial and compatible with (R).
- Contradicts no `[THM]`. My monotonicity result is what *explains* the compatibility (B.0 Layer 3).
- Excluded-tool-classes: he uses restricted sumsets, but for a **support lower bound** — the
  direction our corpus already excludes for our purposes. Not a working instance of a barred method.
- **⚠ Action item:** the "close points" ↔ "list size" identification flagged in B.0 Layer 1 should be
  checked by whoever owns `lambda0_growth.md`. If KKH's `2^{Ω(1/η)}` counts bad *scalars* rather than
  *codewords*, then the claim that `Λ₀` "reproduces the KKH lower bound" is comparing two different
  functionals, and the `[EXACT]` tag on `log₂Λ₀·η = 0.5000` would need re-reading. **I have not
  resolved this and it is the one thing in this audit I would not leave alone.**

---

# APPENDIX C (2026-07-21) — adjudicating the rs-mca claim about Theorem 4.6

*Requested: adjudicate the third-party `rs-mca` campaign's claim that "BCHKS25 Theorem 4.6 is not
actually proved in the paper / its printed linear-in-`n` constant is unproved", plus a reported "32×
undershoot in the ABF survey's rendering." rs-mca is unrefereed, LLM-driven, and has already
retracted one of its own theorems — treated here as a lead to check, not a finding.
I read §§3–4 in full for this (pp. 21–29).*

## C.0 First: do we lean on Thm 4.6 anywhere? **NO.**

`grep -rn "4\.6" notes/` in the BCIKS / 2025-2055 / TR25-169 context returns **nothing** — only
`proximity-visual.html` CSS (`4.6rem`) and a `§14.6` section number in the session archive, both
irrelevant. **No corpus note cites BCIKS/TR25-169 Theorem 4.6.** So even if the claim were fully
correct, we inherit no gap. This is the operative answer for us. `[VERIFIED by grep]`

## C.1 What Theorem 4.6 says, and how it is proved

**[THM 4.6, as stated]** `C = RS_k[𝔽_q, D, k]`, `|D| = n`, dimension `k+1`, `ρ = k/n`. For any
`u_0,…,u_M : D → 𝔽_q` and `γ ∈ (0, 1−√ρ)`, the **list-correlated-agreement exceptional set** `E`
(scalars `z` where some line point is `γ`-close but `[u_0,…,u_M] ∉ C^{M+1}` on that agreement set)
satisfies
```
        |E|  ≤  M · ( [2(m+½)⁵ + 3(m+½)γρ]/(3ρ^{3/2}) · n  +  (m+½)/√ρ ) ,   m = max(⌈√ρ/(1−√ρ−γ)⌉, 3).
```

**Its proof (p. 29, top) is a one-paragraph sketch** that "generalizes Section 3.2 as follows":
look at *all* useful factors `R_i` of `Q(X,Y,Z) = C(X,Z)·∏_i R_i(X,Y,Z)` (useful = `R_i(X,p_z(X),Z)=0`
for many claimed proximates `p_z`), decompose each into irreducible/separable components, argue each
good factor causes few error-correcting proximates (most are co-curvilinear), and the non-useful
factors cover few proximates by definition. **This is a proof sketch, not a written-out proof.**

## C.2 Verdict: rs-mca is HALF-RIGHT — a fair "compressed proof" observation, OVERSTATED as a gap

**The kernel of truth.** Thm 4.6's proof genuinely *is* a paragraph-level sketch that defers to
§3.2. The specific step it compresses — passing from "a single useful factor" (which is all §3.2
proves, for Thm 1.5) to "all useful factors" (the list/MCA version) — is a real generalization, and
its details are not on the page. A referee could fairly ask for them. So "not fully written out in
the paper" is **defensible**. `[VERIFIED — I read the proof paragraph]`

**Why "the constant is unproved" is an OVERSTATEMENT.** The printed constant is **not conjured** — it
is *inherited by an explicitly-stated `M`-scaling from a base case that IS fully proved*:

- The identical functional form `[2(m+½)⁵ + 3(m+½)γρ]/(3ρ^{3/2})·n + (m+½)/√ρ` is **Theorem 1.5's
  constant** (and Thm 4.2's, its `M`-fold correlated-agreement sibling, which prints it as
  `M·(same)`).
- **Theorem 1.5's constant IS derived in full in §3**, and I verified the derivation chain:
  - **Lemma 3.1 (§3.1) — fully proved.** A variable-vs-equation count (`n_vars > n_eqs`, eqs 11–12,
    with the closed-form binomial sums in the footnotes) shows the interpolation system has a
    nonzero solution with degrees `D_X = (m+½)√(nk)`, `D_Y = (m+½)√(n/k)`, `D_Z = ⅓(m+½)²n/k`.
    I checked the `n_vars > n_eqs` inequality reduction on p. 24; it is complete and correct.
  - **§3.2 — the sufficient bound.** Establishes `a > 2D_X D_Y² D_Z + (γn+1)D_Y` (eq 13), and
    `m ≥ √ρ/(2η)`; plugging Lemma 3.1's degrees into (13) yields Thm 1.5's constant **exactly**.
- **The `M`-scaling is explicitly argued**, not assumed: §4.1 says the proof of Thm 4.1 "adapts the
  interpolant Lemma 2.1 to the `M` times higher `Z`-degree … the final bound for `a` again scales by
  the same factor," and §4.2 (Thm 4.2) prints `M·(Thm 1.5 constant)` on that basis. Thm 4.6 is the
  list/MCA analogue of Thm 4.2 and carries the same `M·(…)`.

> **So the linear-in-`n` constant is a proof-by-reduction with a stated scaling factor, resting on a
> fully-derived base case — not an unjustified number.** What is genuinely only *sketched* is that
> the "single-factor → all-useful-factors" step of the list version preserves that constant without
> an additional blow-up. That is a legitimate but *narrow* concern, and it is a "please write out the
> generalization" concern, not a "the constant is wrong / the theorem is unproved" one. rs-mca
> conflates "compressed" with "unproved". `[DERIV]`

**One honest caveat that cuts rs-mca's way.** Even Thm 1.5's proof delegates its hardest component —
the Hensel-lift / smooth-solution step (p. 25, step 4, called "the major part of the proof") — to
"sections 5.2.5–5.2.7 and Appendix A of [BCI⁺20]", i.e. to the *2020 J.ACM paper*, with a tweak.
So the full chain for Thm 4.6's constant is: [4.6 sketch] → [§3.2, written] → [Lemma 3.1, written]
→ [BCI⁺20 Hensel lift, external but refereed]. The paper is **not** self-contained down to first
principles for this constant — but its foundation is a peer-reviewed prior publication, which is
ordinary mathematical practice and **not** what rs-mca is alleging. `[VERIFIED — the delegation is
stated explicitly on p. 24–25]`

## C.3 The "32× undershoot in the ABF survey" — a claim about a THIRD document I cannot verify here

"ABF survey" = Arnon–Boneh–Fenzi, *Open Problems in List Decoding and Correlated Agreement*
(ePrint 2026/680) — **the prize companion paper itself**, not TR25-169. I do not have its rendering
of this constant in front of me, so I **cannot confirm or refute the 32× figure**, and I decline to.
Two things I *can* say:

1. **It is a survey-vs-source discrepancy, not a defect in TR25-169.** Whatever the ABF survey prints,
   TR25-169's own constant is internally consistent (Thm 4.6 = `M ×` Thm 4.2 = `M ×` Thm 1.5, all the
   same expression). A mismatch in a survey's transcription is the survey's issue and is only *ours*
   if we cite the survey's number — and the prize paper 2026/680 is exactly a document we do cite.
2. **`32 = 2⁵` is suggestive of a specific normalization slip, not a factor-of-two soundness error.**
   The constant's leading term is `2(m+½)⁵/(3ρ^{3/2})` with `m ≥ 3` forced, so `(m+½)⁵ ≥ 3.5⁵ ≈ 525`.
   A clean `2⁵` gap is the fingerprint of a rendering that dropped the `(m+½)⁵`→ used `m⁵`, or
   mishandled the `m+½` offset, or a power-of-two in the `D_X D_Y² D_Z` product. **This is a
   plausible transcription artefact and I flag it as "check the 2026/680 rendering against
   TR25-169 Thm 4.6 directly" — but it is outside what I can adjudicate without the survey text, and
   it does not touch TR25-169's correctness.** `[flagged, not resolved]`

## C.4 Calibration on rs-mca (as the coordinator requested)

On this specific item rs-mca is **directionally right but overstated**: they correctly noticed the
4.6 proof is a sketch, then inflated "compressed / delegates to §3.2 and BCI⁺20" into "not actually
proved / constant unproved." That is the error profile of a careful-but-uncharitable reader, not a
fabrication. Combined with the sibling audit's finding that rs-mca's own `RS_disproof_v3` is sound
but disjoint from our window, I would weight rs-mca's *observations* as worth checking and its
*verdicts* as needing independent confirmation before we act — which is how the coordinator has been
treating them.

## C.5 Ledger for Appendix C

| item | tag |
|---|---|
| No corpus note leans on TR25-169 Thm 4.6 | **[VERIFIED by grep]** |
| Thm 4.6's proof is a one-paragraph sketch deferring to §3.2 | **[VERIFIED from p. 29]** |
| Its constant = `M ×` Thm 1.5's constant; Thm 1.5 fully derived in §3 (Lemma 3.1 + §3.2) | **[VERIFIED]** |
| `M`-scaling explicitly argued (§4.1) — not assumed | **[VERIFIED from p. 26]** |
| Thm 1.5 itself delegates the Hensel-lift core to refereed BCI⁺20 | **[VERIFIED from p. 24–25]** |
| rs-mca "not proved / constant unproved" = **half-right, overstated** | **[DERIV]** |
| "32× ABF-survey undershoot" — survey-vs-source, not a TR25-169 defect | **[flagged, unresolved]** — need 2026/680 text |
| red flag from any of the above | **NONE** |
