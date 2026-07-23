# RNS / CRT as the native arithmetic of the owned side-structure — four honest verdicts

*2026-07-23, Opus depth agent (RNS/CRT lane). Charge: assess the claim that Residue Number Systems /
Chinese Remaindering are the NATIVE arithmetic of two things the proof already contains, and decide
whether that yields anything NEW. Four items, honest verdict on each; ITEM 2 is a possible small
PROVED upgrade, ITEM 3 a literature-transfer verdict, ITEM 4 the C1-lever adjudication. New banked
experiment `experiments/rns_crt_competing_floor.py` (distinctive prefix; touches no SDP-3, f=2,
Angle-A, Layer-2, or middle_m_sweep files). Sources read this session: `FLAGSHIP_PROOF_LEDGER.md`
§1/§6, `audit_norm_per_rung_PROMOTED.md` §1, `general_crystal_theorems_G1-G4.md` G1(a–d),
`middle_m_mixed_radix_sweep.md` PART B, `natural_crystal_self_averaging_conjecture.md` §1.6,
`c1_next_moves_results.md` §1, `avg_over_p_gcd_attempt.md`; GRS/Boneh/GSS at source (URLs §ITEM 3).
No commit. Per `RESEARCH_METHODOLOGY.md` §5 (pun-guard), §7 (negative = neutral lemma).*

---

## VERDICTS (front-loaded)

- **ITEM 1 (framing) — CONFIRMED, not a pun, with two precise looseness flags.**
  (a) T1 norm-rigidity is literally a **valuation squeeze on one integer** `N = Res(Φ_n, f_D) ∈ ℤ`;
  the exceptional-prime signature `N = ±2^a·p²` is genuinely **RNS-sparse (`ω(N)=2`)**; Angle A's RHS
  `Σ_S ω(R(S))` is literally an **`ω`(prime-factor) = CRT-coordinate count** `[GROUNDED, exact]`.
  *Flag:* T1 is a **two-place** (∞ and 𝔭) height squeeze, **not** a full adelic product formula over
  all places — the "pinned by valuations at all places" phrasing is loose (the other primes give
  slack `v≥0`, not equalities). (b) The mixed-radix competing-ordering structure **is** the CRT
  decomposition `ℤ/n ≅ ∏ ℤ/q_i^{e_i}`, `μ_n ≅ ∏ μ_{q_i^{e_i}}`, with `n=2^k` the single-factor
  trivial case `[DERIV/GROUNDED on G1(b)]`. *Flag:* the first *competing* ordering appears at `r≥2`
  distinct primes (two prime-coset generators); the *exotic* (non-prime-coset) richness is the further
  `r≥3` Conway–Jones threshold — one identification, two thresholds; keep them distinct.

- **ITEM 2 (the prize) — PROVED as a [THM], but it is a CONSOLIDATION of G1, not a new mechanism, and
  it is SCOPE-FENCED entirely away from C1.** "n a prime power (`2^k`) ⟺ no nontrivial CRT competing
  ordering ⟺ syndrome-0 competing floor absent (single ordering, `O(1)` at constant gap); any `n` with
  ≥2 distinct prime factors has a `μ_q`-competing floor `≥ n/q = Θ(n)`" is a **theorem** (proof §ITEM
  2, self-contained window-invisibility argument + Lam–Leung `r≤2` collapse; checked
  `rns_crt_competing_floor.py`). **It upgrades the physical no-glass companion's CONDITIONING from
  MEASURED (`middle_m` PART B, `n≤128`) to PROVED-for-all-`n`. It does NOT touch the C1 gate** — it is
  a statement about the char-0, `z=0`, structured floor (the condensate stratum), never about C1's
  moving cluster `N̄ = max_{z≠0}` at fixed `2`-power `n`. Honest novelty: thin (the mechanism was
  already flagged as a theorem in the corpus, `middle_m` §0 / G1(c)); the increment is the clean
  all-`n` proof + the explicit CRT dichotomy + the "conditioning now proved" statement with its fence.

- **ITEM 3 (sibling literature) — SAME WALL + partly DIFFERENT OBJECT; the transfer is NOMINAL.**
  `[VERIFIED at source]` CRT / RRNS list-decoding (Goldreich–Ron–Sudan 1999; Guruswami–Sahai–Sudan
  soft-decision 2000; Boneh 2002) reaches agreement `t ≳ √(kn · log p_n/log p_1)` — the
  **Guruswami–Sudan / Johnson-analog radius `√(kn)`** — and stops there, **exactly where RS stops**;
  Boneh's own words: *"the bounds we obtain are identical to the bounds obtained by Guruswami and Sudan
  for Reed–Solomon list decoding."* No past-Johnson worst-case result; the past-Johnson question is
  **equally open** for CRT codes. The `log p_n/log p_1` factor is a **weighted (non-uniform) metric**
  (weight `log p_i` per coordinate); "smooth"/balanced moduli only sends that factor `→1` (recovers the
  RS-exact bound) and **buys nothing past Johnson**. Same GS/Coppersmith lattice engine, integer image
  of the polynomial method, same barrier. Nothing to borrow.

- **ITEM 4 (the C1-lever verdict) — NATIVE LANGUAGE of the owned side-structure, NOT a new lever.**
  The per-prime worst-case does **not** CRT-combine across primes (different `p` = different codes over
  different fields `F_p`, not coordinates of one integer). The one **global object over the prime
  ensemble that DOES combine them is the resultant integer `N=Res(Φ_n,f_D)`** — and that is precisely
  **T1 ∪ Angle A** (already owned), whose exceptional-prime count is the `ω(N)` sieve, **capped at
  density-0 existence** (`c1_next_moves` §1) and provably **short of the missing `log n`**
  (`avg_over_p_gcd` is circular). At fixed `n=2^k` the CRT is trivial (single factor) → **zero leverage
  on the moving cluster `N̄`**. RNS/CRT names T1's product-formula, Angle A's `ω`-sieve, and G1's
  competing-orderings conditioning in one vocabulary — it is the native language, not a new gate.

---

## ITEM 1 — the two "native language" claims, checked at the mechanism

### 1(a) T1 norm-rigidity and Angle A ARE product-formula / RNS objects `[GROUNDED, exact; one flag]`

T1's engine (`audit_norm_per_rung_PROMOTED.md` §1, `FLAGSHIP` §1): the collision difference
`f_D = 𝟙_M − 𝟙_{M'}` gives one **integer**
`N = N_{ℚ(ζ_n)/ℚ}(f_D(ζ_n)) = Res(Φ_n, f_D) = ∏_{c odd} f_D(ζ^c) ∈ ℤ`.
Rigidity is a squeeze on `|N|` between **two valuations**:
- archimedean ceiling `|N|_∞ ≤ (2k)^{n/4}` (AM–GM over the `n/4` primitive factors);
- the split-prime floor `v_p(N) ≥ ⌈w/2⌉` (the odd window indices are distinct units at the one prime
  `𝔭 = (p, ζ−g)` that fixes `μ_n ↪ F_p`, each contributing `≥1`).

A nonzero integer cannot have `|N|_∞ < p^{⌈w/2⌉}`, so once `log₂p > (n/4⌈w/2⌉)(1+log₂k)` the only
escape is `N=0` (i.e. `Φ_n | f_D`, coset-constancy). **This is a height/product-formula argument in the
exact sense** "an integer pinned between its size and its `p`-divisibility." The exceptional primes are
integers whose factorization is **RNS-sparse**: `N = ±2^a·p²` (monoprime signature, `ω(N)=2`; measured
`2⁵·1249²`, `2¹³·1217²`, `2⁶·2113²`, `2⁵·2273²`, `c1_next_moves` §1). So "exceptional prime = an `N`
with very few CRT/RNS coordinates" is literally correct.

**Angle A** (`c1_next_moves` §1, `heights_incidence_angleA.py`): the sieve's right-hand side is
`Σ_S ω(R(S))`, the sum over configurations of the **number of distinct prime factors** `ω` of the
resultant integer `R(S)`. `ω(N)` is exactly the count of nonzero residue-coordinates in the
RNS/CRT picture of `N`. So **Angle A is literally an RNS-coordinate (ω) count.** Confirmed, not a pun.

**The one honest looseness flag.** T1 uses only **two places** (∞ and the single split `𝔭`); the
remaining primes contribute inequality slack `v≥0`, not equalities. Calling it "pinned by valuations
at all places / adelic" over-states it — it is the two-place special case of the product formula where
only ∞ and `𝔭` carry information. (The *full* adelic object, `∏_v |N|_v = 1`, is available but the
proof only ever loads two coordinates of it.) The RNS/adelic language is correct as *framing*; the
mechanism is a two-place squeeze.

### 1(b) The competing-ordering structure IS the CRT decomposition `[DERIV/GROUNDED on G1(b)]`

`μ_n` as an abelian group factors by CRT: `ℤ/n ≅ ∏_i ℤ/q_i^{e_i}` and correspondingly
`μ_n ≅ ∏_i μ_{q_i^{e_i}}` (`n = ∏ q_i^{e_i}`). The char-0 collision lattice `R_n` is generated (RdBS,
G1(a)) by the **rotated prime-coset sums** `{ζ^a·σ(μ_q) : q | n prime}`; the Lam–Leung cone of
non-negative vanishing sums is monoid-generated by these prime cosets **iff `r ≤ 2`** distinct primes
(G1(b), Lam–Leung Rem 5.3), with the `r≥3` Conway–Jones excess above. Thus the "orderings" are indexed
by the **distinct CRT prime factors of `n`**:

- `n = 2^k` (`r=1`, single CRT factor): one generator `σ(μ_2)` — the antipodal relation — one ordering,
  no competitor. The trivial CRT.
- `n` with `r≥2`: `≥2` incompatible prime-coset generators (`σ(μ_2), σ(μ_q)`), the first *competing*
  ordering; at `r≥3`, additionally the exotic Conway–Jones forms (a *further*, distinct richness).

So the identification "competing orderings ↔ nontrivial CRT factors" is exact at the level of
prime-coset generators; keep the two thresholds distinct (`r≥2` = first competitor; `r≥3` = exotic
forms). Confirmed, not a pun.

---

## ITEM 2 — the no-glass CONDITIONING as a theorem (proved), fenced from C1

### The countable object (from the corpus, not invented)

The corpus object is the **syndrome-`0` char-0 fibre** at level `(m,w)`:
`Φ_0(n; m,w) = { M ⊆ μ_n : |M|=m, S_j(M)=0 for j=1..w }`, `S_j(M) = Σ_{x∈M} x^j`
(G1(c), `middle_m` PART B, `g1_mixed_radix_richer_forms.py`). The "competing-ordering floor" is its
size at the matched near-capacity corner `(m,w) = (q, q−1)` for a prime `q | n`:
`Λ₀^{comp}(n; q) := #{ full μ_q-coset exchanges in Φ_0(n; q, q−1) }`. (This is exactly the object
`middle_m` PART B and G1(c) measure as `Λ(z=0) ≥ n/q`; I use it verbatim, not a new definition.)

### [THM] (CRT competing-ordering dichotomy)

> Let `μ_n ⊆ F_p^×`, `n | p−1`. For a prime `q | n` consider the corner `(m,w) = (q, q−1)`.
>
> **(A) Competing floor, `q | n` odd.** Every one of the `n/q` cosets of the order-`q` subgroup
> `μ_q ⊆ μ_n` lies in `Φ_0(n; q, q−1)`. Hence `Λ₀^{comp}(n; q) ≥ n/q = Θ(n)`, and these are `n/q`
> *distinct* `q`-subsets — genuine competing orderings, none a `μ_{d₀}`-coset (`2`-power) exchange.
>
> **(B) Prime power `n = 2^k`.** `n` has no odd prime factor, so no odd corner `(q,q−1)` exists. The
> sole prime-coset generator is the antipodal `σ(μ_2)`; by Lam–Leung `W(2^k)=2ℕ` (`r=1` cone collapse,
> Cor 5.6) with the windowed classification (`Proxigap/CharZeroGeneral.lean`), every char-0 form on
> `μ_{2^k}` is a `μ_{d₀}`-coset exchange from that **single** relation — one dominant ordering — with
> structured count `Λ₀ = C(B, m/d₀) ≤ 2^{1/γ} = O(1)` at constant gap `γ`. No incompatible competitor.
>
> **Corollary (CRT reading).** Via `μ_n ≅ ∏ μ_{q_i^{e_i}}`, the prime-coset generators are indexed by
> the distinct prime factors of `n`. **`n` a prime power (here `2^k`) ⟺ a single CRT factor ⟺ no
> nontrivial CRT competing ordering ⟺ the `Θ(n)` competing floor is absent.** Any `n` with `≥2`
> distinct primes has it (smallest odd `q`: floor `≥ n/q = Θ(n)`).

**Proof of (A) (self-contained).** `μ_q = {u∈μ_n : u^q=1}` is the unique order-`q` subgroup (`q|n`).
For `x∈μ_n`, `S_j(xμ_q) = Σ_{u∈μ_q}(xu)^j = x^j Σ_{u∈μ_q}u^j`. Over the cyclic group `μ_q` of order
`q`, `Σ_{u∈μ_q}u^j = q` if `q|j` and `0` otherwise. For `1 ≤ j ≤ w = q−1 < q`, `q∤j`, so
`S_j(xμ_q)=0` for the whole window `⇒ xμ_q ∈ Φ_0`. There are `[μ_n:μ_q] = n/q` distinct (disjoint,
hence distinct as sets) cosets. ∎  **Proof of (B)** is the cited Lam–Leung collapse + Lean
classification (both `[THM]` in corpus). **Numeric check** (`experiments/rns_crt_competing_floor.py`,
exact): all `n/q` cosets have window-syndrome `0` for `n∈{12,24,48,96}` (`q=3`), squarefree
`n∈{15,45}` (`q=3,5`), and three-prime `n∈{30,105}` (`q=3,5,7`) — every cell `True`; pure `2`-power
`n∈{16..256}` has no odd prime factor. (The `q=2` corner `(2,1)` gives `n/2` on any `2^k` — but that is
the **one** condensate ordering, not a competitor: it is the single generator of (B), not a second.)

### CRUCIAL HONESTY — this does NOT touch the C1 gate (scope fence, mandatory)

The theorem lives entirely on the **side condition**, three ways:
1. **`z=0`, not `max_{z≠0}`.** It counts the syndrome-`0` fibre. C1's residual is the moving cluster
   `N̄ = max_{z≠0} G(z)` past Johnson — the `max_z` step is exactly where C1 resists (`FLAGSHIP` §6,
   `self_averaging_gate_after_two_tracks`: `Λ_max=max_z` is an extremal/order-parameter functional).
2. **Char-0, not mod-`p` accident.** It is a statement in `ℤ[ζ_n]`; it never sees the prime disorder
   `p` that C1 is about. The condensate floor is `p`-independent (`Λ₀` is `[THM]` `p`-independent).
3. **CRT is trivial at fixed `n=2^k`.** C1 is a statement at fixed `2`-power `n` over the prime
   ensemble; there the CRT decomposition has one factor and contributes nothing to `N̄`.

Therefore a full proof here upgrades **only** the *conditioning* of the physical no-glass companion
(`natural_crystal_self_averaging_conjecture.md` §1.6, the GFA competing-orderings clause) from
`[MEASURED]` (`middle_m` PART B, `n≤128`) to a `[THM]` resting on Lam–Leung crystallographic
restriction — the conditional "no glass **conditional on `n=2^k`**" is now shown *meaningful AND
provable* (the GFA descriptor fires exactly on the CRT factor, and provably so, for all `n`). **It is
not progress on C1, and must never be quoted as such.** `Θ(n)` is polynomial and C1-consistent on both
sides; this is a fence sharpening, not a glass signature.

**Honest novelty.** Assembled from G1(b) (Lam–Leung `r≤2` collapse), G1(c) (mixed-radix richness / the
`n/q` count), G1(d) (`O(1)` count). The mechanism was **already** flagged as a theorem
(`middle_m` §0: "the mechanism is a theorem (G1(c)), so the fire is structural"). New increments,
modest: (i) the clean all-`n` window-invisibility proof of (A) (measured only to `n≤48/128` before);
(ii) the explicit CRT dichotomy "prime power ⟺ no competing ordering"; (iii) the "conditioning now
proved, C1 untouched" statement with the fence. **Not a new lever; a proved side-condition.**

---

## ITEM 3 — CRT / RRNS list-decoding literature, verified at source

CRT codes (RRNS) are the **integer** analogue of RS (integer CRT `x ↦ (x mod p_i)` vs polynomial CRT
`f ↦ (f mod (X−a_i))`). Question: do their list-decoding results reach **past** the Johnson analog, or
hit the same wall / a different object? At source:

| result | radius reached (agreement `t`) | past Johnson? | metric / moduli |
|---|---|---|---|
| **Goldreich–Ron–Sudan 1999** ("Chinese Remaindering with Errors", ePrint 1999/002) | `t ≥ √(2kn·log p_n/log p_1)` | **no** — a `√(kn)`-type (Johnson/GS-analog) radius | **weighted** distance, weight `log p_i`; recovers `< ½` weighted min-distance |
| **Guruswami–Sahai–Sudan 2000** (soft-decision) | `t ≥ √(k(n+ε))` (clever weights) | **no** — the GS radius | soft-decision reweighting |
| **Boneh 2002** ("Finding smooth integers…", J.Comput.Syst.Sci.) | `t ≥ √(kn·log p_n/log p_1)` (drops the `√2`; bites for `k>n/3`) | **no** | *"identical to the bounds obtained by Guruswami and Sudan for Reed–Solomon list decoding"* (verified at source, `crypto.stanford.edu/~dabo/abstracts/CRTdecode.html`) |

`[VERIFIED at source]` — three findings, adjudicated against the pun-guard:

1. **Same wall.** Every CRT-code result tops out at the **Guruswami–Sudan / Johnson-analog radius
   `√(kn)`**, the *identical* barrier RS list-decoding stops at. There is **no** worst-case
   past-Johnson CRT result; a 2023–2024 sweep found none (the recent proximity-gap literature is all
   RS/linear-code, not CRT). The past-Johnson question is **equally open** for the integer sibling.
2. **Different object (metric).** CRT-code distance is **weighted** by `log p_i` — a non-uniform metric.
   Our `μ_n` problem is **uniform Hamming** on a single field. They coincide only when the `p_i` are
   balanced (`log p_n/log p_1 → 1`).
3. **"Smooth" is a false cognate here.** Boneh's "smooth" = **smooth integers** (the decoded *message*),
   an application (factoring); GRS "smooth moduli" would mean **balanced** `p_i`, which merely removes
   the `log p_n/log p_1` weighting penalty and **recovers the RS-exact bound — it buys nothing past
   Johnson**. Neither "smooth" is our smooth *evaluation domain* `μ_n` (a `2`-power subgroup).

**Transfer verdict: NOMINAL.** RS and CRT codes share the word "CRT" and the *same GS/Coppersmith
lattice engine*; the CRT results are the **integer image of the very polynomial method that stalls at
Johnson**. They hit the same wall, in a different (weighted, non-uniform-modulus) metric, with a
different "smooth." Nothing in the CRT literature reaches past Johnson or exploits domain-smoothness in
a way that would transfer. (Consistent with the corpus's own `boneh_transcript.md` being the *prize
talk*, not the CRT-decoding paper — the two "Boneh"s are unrelated objects.)

---

## ITEM 4 — the C1-lever verdict: native language, not a new gate

**Does the per-prime worst-case CRT-combine across primes?** No. For each in-phase prime `p` (with
`n | p−1`) we have a *separate* code `RS[F_p, μ_n, k]` over a *different field* `F_p`. These are not
residue-coordinates of one integer/object; there is no ring `∏_p F_p` in which the worst-case list
`Λ_max(p)` is a CRT-coordinate of a global list. C1 is precisely the claim that these unrelated
per-field worst cases nonetheless *agree* (quenched = annealed) — an equidistribution statement, not a
CRT-reconstruction one.

**Is there a global object over the prime ensemble that DOES combine them?** Yes, and it is already
owned — and it is not new. The single object that lives over *all* primes at once is the **resultant
integer `N = Res(Φ_n, f_D) ∈ ℤ`**: its valuations `{v_p(N)}` across `p` encode which primes are
exceptional for the fixed configuration `f_D`. This is genuinely a global/adelic object over the prime
ensemble. But:
- as an **upper-bound** engine it is **T1** (the two-place squeeze, ITEM 1a) — owned, and it bounds only
  the fixed-word slice `Λ₀`, provably *not* the moving cluster `N̄` (`FLAGSHIP` §9:
  `Λ₀ ≤ 6` is a negligible `O(1)` slice of `|Γ|~2.7·10⁴`);
- as an **exceptional-prime count** it is **Angle A** (the `ω(N)` sieve, ITEM 1a) — owned, and *capped*
  at density-`0` existence (`c1_next_moves` §1: config space `~2^46`, `T~2^50 ≫ 2^n`, so `exp(n)`
  exceptional primes are permitted; silent at the deployed `~2^200` prime);
- the **average-over-`p`** reading of it is **circular** (`avg_over_p_gcd`: the norm relaxation loses a
  factor `φ(n)`, RHS `= φ(n)·Σ_p excess`, buys nothing).

So the one global object that combines the primes is exactly **T1 ∪ Angle A ∪ the average-over-`p`
route** — all three owned, all three provably short of the missing `log n`. There is **no new adelic
object** hiding here; checking carefully, the "global over the ensemble" candidate collapses onto
Angle A / the resultant, precisely as the charge warned.

**Verdict.** RNS/CRT is the **native arithmetic language** of three already-owned pieces — T1's
product-formula valuation squeeze, Angle A's `ω`-coordinate sieve, and G1's competing-orderings
conditioning (now proved, ITEM 2) — unifying their vocabulary. It is **not a new lever on C1's core
gate**: at fixed `n=2^k` the CRT is trivial, and the only cross-prime global object is the resultant,
which is T1/Angle-A, capped. The honest outcome the charge anticipated stands: *native language of
existing structure, not a new lever.* This is a neutral structural lemma
(`RESEARCH_METHODOLOGY.md` §7), not a dead end and not an advance.

---

## Ledger

| # | claim | tag |
|---|---|---|
| 1a | T1 = valuation squeeze on `N=Res(Φ_n,f_D)`; exceptional `N=±2^a·p²` is RNS-sparse `ω=2`; Angle A RHS `Σω(R(S))` = CRT-coordinate count | [GROUNDED, exact] |
| 1a | *flag:* T1 loads only **two** places (∞, 𝔭) — a two-place height squeeze, not full-adelic | [DERIV, correction to framing] |
| 1b | competing orderings ↔ distinct CRT factors of `n`; `μ_n≅∏μ_{q_i^{e_i}}`; `2^k` = single factor | [DERIV/GROUNDED on G1(a,b)] |
| 1b | *flag:* first competitor at `r≥2`; exotic Conway–Jones forms at `r≥3` — two distinct thresholds | [DERIV] |
| 2A | every `μ_q`-coset (`q|n` odd) is in `Φ_0(q,q−1)` ⇒ competing floor `≥ n/q = Θ(n)` | **[THM]** (proof §ITEM 2; `rns_crt_competing_floor.py` exact, 13 cells) |
| 2B | `n=2^k`: single generator `σ(μ_2)`, `Λ₀=C(B,m/d₀)=O(1)` at constant gap, no competitor | [THM: Lam–Leung Cor 5.6 + `CharZeroGeneral.lean`] |
| 2 | dichotomy upgrades the no-glass **conditioning** from [MEASURED,`n≤128`] to [THM] for all `n` | [THM, side condition] |
| 2 | **fence:** `z=0`/char-0/trivial-CRT-at-`2^k` ⇒ does NOT touch C1's `N̄`/`max_z`/missing-`log n` | [scope fence, mandatory] |
| 3 | GRS/GSS/Boneh CRT list-decoding reach GS/Johnson-analog `√(kn)`, **not past**; Boneh = "identical to GS-RS" | [VERIFIED at source] |
| 3 | CRT metric weighted by `log p_i`; "smooth" = smooth *message* / balanced *moduli*, not smooth *domain*; balanced only cancels the weighting | [VERIFIED at source] |
| 3 | transfer = **NOMINAL**: same GS/Coppersmith engine, integer image, same wall, different object | [assessment] |
| 4 | per-prime worst-case does not CRT-combine (different fields `F_p`); the one global object = resultant `N` = T1 ∪ Angle A, capped | [DERIV/GROUNDED] |
| 4 | **verdict:** RNS/CRT = native language of owned side-structure, NOT a new lever on C1 | [assessment; honest-neutral] |

## Reproduce
`python3 experiments/rns_crt_competing_floor.py` — exact char-0 check of Claim A (`n/q` competing
floor) across `2^a·3`, squarefree `3·5`/`3²·5`, three-prime `2·3·5`/`3·5·7`; Claim B (no odd factor at
`2^k`); and the `q=2` condensate sanity. ~1s, no external deps, no other experiment file touched.

## Sources (verified at source this session)
- Goldreich, Ron, Sudan, "Chinese Remaindering with Errors", ePrint 1999/002 / IEEE-IT 2000
  (`wisdom.weizmann.ac.il/~oded/PSX/crt.pdf`).
- Guruswami, Sahai, Sudan, "'Soft-decision' Decoding of Chinese Remainder Codes", FOCS 2000.
- Boneh, "Finding Smooth Integers in Short Intervals Using CRT Decoding", STOC 2000 / JCSS 2002
  (`crypto.stanford.edu/~dabo/abstracts/CRTdecode.html`): bound "identical to Guruswami–Sudan for RS".
- Corpus: `FLAGSHIP_PROOF_LEDGER.md`, `audit_norm_per_rung_PROMOTED.md`,
  `general_crystal_theorems_G1-G4.md`, `middle_m_mixed_radix_sweep.md`,
  `natural_crystal_self_averaging_conjecture.md`, `c1_next_moves_results.md`, `avg_over_p_gcd_attempt.md`.
