# Deuring–Heilbronn for our exceptional primes: the height-ceiling IS the repulsion, it is INTRA-config, and it reduces to Angle A — no cross-prime explicit-formula repulsion exists

*2026-07-23, deuring-heilbronn-repulsion agent. Charge: probe the SPARSE-EXCEPTIONAL-SET clause of C1
— the one part of C1's statement that is NOT the `max_ξ=full-EH` difficulty (`arithmetic_self_averaging_siblings.md`
§2.3), and thus the part most plausibly provable — via the classical Deuring–Heilbronn / Landau–Page
repulsion that handles the Siegel/exceptional range SEPARATELY in the BV/EH architecture. Honest
expectation: either an unconditional sparsity via a genuine repulsion, or a precise verdict that the
repulsion reduces to what we already own (the archimedean height ceiling / the annealed GUE level-
repulsion). Deuring–Heilbronn verified at source (Tao 254A Notes 7 Thm 9; arXiv:2410.06082; Linnik
1944). Every claim tagged per `RESEARCH_METHODOLOGY.md §3`; PUN-GUARD (§5) applied hard; negatives
banked as neutral structural lemmas (§7). Read-only wrt all owned files
(`arithmetic_self_averaging_siblings.md`, `archimedean_smart_sharpening.md`, `monodromy_layer2_*`,
`pte_bridge_and_pure_products.md`, `pte_discriminator_predictive_tests.md`, `geometry_of_c1_*`,
`griffiths_*`, `deep_hole_*`, `heights_incidence_*`); NEW files only: this note +
`experiments/repulsion_dh_probe.py` (+ `_out.txt`).*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature ·
`[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning · `[MEASURED]`
machine-checked numeric · `[OBSTRUCTION]` neutral structural lemma · `[PUN]` shared word not shared
mechanism · `[OPEN]`.

---

## 0. VERDICT — read first

> **FORK (b) primarily, with (c) for the GUE mechanism; NO (a).** The one candidate that could give an
> INTER-PRIME sparsity — an exceptional prime `p` forbidding a second exceptional prime `q` — IS a
> genuine repulsion, but it is **exactly the archimedean height ceiling**, it is **PER-CONFIG (intra-
> config)**, and summed over the `2^{Θ(n)}` configs it **reduces to Angle A's density-0 cap** — NOT a
> new set-level bound. The measured GUE level-repulsion is INTRA-PRIME/annealed (and is the wrong
> classical phenomenon — Montgomery pair-correlation, not Deuring–Heilbronn), a genuinely different
> object that does not touch inter-prime sparsity. **The true Deuring–Heilbronn analog — a single
> explicit-formula / trace-formula repulsion tying the Frobenius spectra of DIFFERENT primes `F_p`
> together — DOES NOT EXIST, because there is no explicit formula spanning different primes.** Classical
> Deuring–Heilbronn/Landau–Page sparsity is unconditional precisely because all Siegel zeros of moduli
> `q≤Q` live in ONE global object (the compositum / large sieve); our exceptional primes live in DISJOINT
> finite fields, tied only by the char-0 configuration integer `N` — whose "explicit formula" is the
> product formula = the height ceiling = per-config = Angle A. **The Siegel-analog is a ROLE-analogy
> (bad member handled separately), not a MECHANISM-analogy: our exceptional-set sparsity is a
> height/PTE phenomenon, not a repulsion.**
>
> **THE ONE GENUINELY USEFUL YIELD `[DERIV, banked]`.** The height-ceiling-as-repulsion is the precise,
> correct answer to the session's earlier "why can't two conflicting roots coexist below capacity?":
> two split primes `p≠q` each reaching the exceptional floor `⌈w/2⌉` on ONE config force
> `p^{⌈w/2⌉}q^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}`, so `pq ≤ (2k)^{n/(2w)}` — a single configuration cannot host
> two LARGE exceptional primes. **MEASURED and TIGHT** (`repulsion_dh_probe.py`): over 534 016 configs at
> `n=16` no config carries two split primes at `v≥2`; a 6000-config sample at `n=32` produced exactly
> ONE two-prime config — `|N| = 2·97²·673²` with `97·673 = 65281` sitting UNDER the ceiling — the
> repulsion caught in the act, and two large primes never co-occur. **This is per-config; the exceptional
> SET (few primes over ALL configs) is NOT bounded by it** — different configs host different exceptional
> primes (the sample reached a single prime up to 12641 > the family terminus 2657), the union being
> Angle A. And the exceptional primes show NO inter-prime SPACING repulsion (**MEASURED**: the family
> `{1217,1249,2113,2273,2657}`'s smallest gap is 32 = the minimum possible, i.e. CLUSTERED not repelled;
> 29% of random 5-subsets of primes `≡1 mod 32` are at least as clustered — the Landau–Page spacing
> repulsion is ABSENT).

| item | finding | tag |
|---|---|---|
| the analog dictionary (item 1) | exceptional prime ↔ near-Weil-bound Frobenius eigenvalue ↔ Siegel zero — a ROLE-analogy, confirmed; the mechanism differs | `[DERIV]` |
| INTRA-prime repulsion = GUE level-repulsion (item 2a) | annealed, intra-spectrum spacing; **NOT Deuring–Heilbronn** (it is Montgomery pair-correlation); blind to which primes are exceptional; = the retired syndrome-repulsion thread | `[GROUNDED + PUN-flagged]` |
| INTER-prime repulsion = the height ceiling (item 2b) | genuine per-config repulsion (two exceptionals on one config exceed capacity), TIGHT, but reduces to Angle A's density-0 cap over configs | `[DERIV + MEASURED]` |
| the three mechanisms (item 3) | (i) GUE = annealed-only; (ii) height ceiling = Angle A, owned; (iii) cross-prime explicit-formula repulsion = **does not exist** | `[DERIV + VERIFIED src]` |
| the fork (item 4) | **(b)+(c), no (a)** — the only cross-prime tie is the global integer → height ceiling → Angle A; GUE is intra/annealed | `[DERIV]` |
| the yield (item 5) | height-ceiling-as-repulsion `[DERIV]` answers the earlier question; distinct from the (harder) set-level sparsity | `[DERIV + MEASURED]` |

**Coordinator addenda (2026-07-23, folded in §9).** Three inputs from the Siegel-zero page, each
adjudicated: **(A) the compositum-POSITIVITY** (Landau's real engine — `ζ` of the biquadratic compositum
has non-negative ideal-counting coefficients, forbidding two near-1 zeros) IS the correct inter-modulus
mechanism, distinct from the height ceiling. But the classical MODULUS ↔ our TWIST `J` (not prime `p`),
so it maps to inter-TWIST at fixed `p`, where it is **exactly the Layer-2 / SDP-3 second-moment
positivity** (the `‖W_σ‖²≥0` norm-square, `monodromy_layer2 §8`) — owned, annealed, and STALLED at
`#sheaves≈conductor`; at the genuine inter-PRIME level the compositum does not typecheck (two field
characteristics have no common field/motive; the global `L(𝓖,s)=∏_p L_p` positivity constrains GLOBAL
Siegel zeros, not the LOCAL per-`p` sup-norms that "exceptional prime" means). So the positivity route =
Layer-2, NOT a new inter-prime repulsion. **(B) the Tatsuzawa–Weinberger EFFECTIVE regime**: our
exceptional set is the GOOD case (effective + explicit — the height ceiling gives `p ≤ (2k)^{n/(2w)}`
unconditionally, plus the measured classified finite family), NOT the ineffective classical Siegel case
— a real, favorable POSITIONING win, but the effective ceiling is exponential and the density is Angle
A's `2^n`, so it is effective-BOUNDED not effective-POLY-SPARSE; confirms fork (b) with a better name, no
new theorem. **(C) the "defect-grants-result" paradox**: primarily a PUN (three different "factor-of-2"s
— parity of `Ω(n)`, Johnson's `√`, the `p`-adic `⌈w/2⌉`); empirically exceptional primes are mild
defects with no decoding windfall; and Granville 2020 (verified) actually reads the Siegel zero as the
parity barrier ITSELF, not its solution. The honest non-pun kernels: positivity-grants-result = the SDP-3
route (owned); exceptionality-grants-DETECTABILITY = the monoprime discriminator / setup-inspection
protocol (owned) — a handle, not a factor-of-2 decoding improvement.

---

## 1. Deuring–Heilbronn at source (item: get it RIGHT) `[VERIFIED src]`

**(i) The exact repulsion statement, quantitative.** [Tao, 254A Notes 7, Thm 9; Linnik 1944; explicit
form Bordignon–Kadiri–et al. arXiv:2410.06082.] Let `q≥2` have an exceptional (Landau–Siegel) zero
`β₁ = 1 − ε/log q` of `L(s,χ₁)` (χ₁ real primitive mod `q`), `ε` small. Then EVERY other zero `σ+it`
of EVERY `L(s,χ)`, `χ mod q`, satisfies
```
      σ  ≤  1 − c · log(1/ε) / log( q(2+|t|) ).
```
The exceptional zero **enlarges the zero-free region by the factor `log(1/ε)`** — the closer `β₁` is to
`1` (smaller `ε`), the harder all other zeros are pushed away. (Explicit `c`: arXiv:2410.06082
Cor. 1.1 gives the region with `c₁=10,…` for `β₁ > 1 − 1/(10 log q)`.)

**(ii) It is UNCONDITIONAL** as an IMPLICATION: the repulsion is a proven theorem "IF a zero sits near 1,
THEN the others are repelled." (Only the HYPOTHESIS — that a Siegel zero exists — is conjectured false;
the repulsion machinery itself, and the sparsity it yields, are unconditional.) `[VERIFIED src]`

**(iii) It enforces UNIQUENESS/SPARSITY of exceptional zeros.**
- **Landau–Page**: for a given modulus `q` there is at most one exceptional zero (one real `β₁` close to
  1), belonging to one real character. `[VERIFIED src]`
- **Landau's mutual repulsion of two Siegel zeros** (the inter-modulus version): if `χ₁ mod q₁`,
  `χ₂ mod q₂` are real primitive with real zeros `β₁,β₂`, then `min(β₁,β₂) ≤ 1 − c/log(q₁q₂)` — two
  Siegel zeros cannot BOTH be very close to 1. Consequence (**Landau–Page**): among all moduli `q≤Q`
  there is **at most one exceptional modulus** (up to its multiples) — exceptional moduli are SPARSE
  (`≤1` per dyadic range). This is the unconditional, EFFECTIVE sparsity of the exceptional set that BV
  absorbs on average (Siegel–Walfisz small-`q` range). `[VERIFIED src]`
- **Deuring–Heilbronn class-number consequence**: for `χ = ` Kronecker symbol of `ℚ(√−d)`, a zero near 1
  ↔ small `L(1,χ)` ↔ small class number `h(−d)` (class-number formula). Deuring (1933): if RH fails,
  `h(−d)→∞`; Heilbronn (1934): `h(−d)→∞` unconditionally — one field with anomalously small class number
  forces the others large. This IS the repulsion, read on class numbers. `[VERIFIED src]`

**(iv) CRUCIALLY — the repulsion is INTRA-modulus.** The mechanism operates among the L-functions
sharing the modulus `q` (or, for the two-zero version, the compositum `q₁q₂`): all their zeros enter
ONE explicit formula — equivalently, all are zeros of the single product `𝓛_q(s)=∏_{χ mod q}L(s,χ)`
(= `ζ_{ℚ(ζ_q)}(s)` up to Euler factors), or all appear together in the large sieve over `q≤Q`. A zero
near `1` in one factor repels the others because they all contribute to the SAME positive-definite
quantity (`ψ(x;q,a)`, or `−(𝓛_q'/𝓛_q)`). **The repulsion is a phenomenon of characters/zeros living in
one shared explicit formula.** This is the load-bearing fact for everything below. `[VERIFIED src]`

---

## 2. Item 1 — the analog setup (the dictionary) `[DERIV]`

**"An L-function with a zero near `s=1`" for our object.** Our object is the sheaf `𝓖_J` on the
cyclotomic base `μ_n⊂S¹`, whose Frobenius trace function `P(ξ)=tr(Frob_ξ)` has sup-norm
`N̄ = max_ξ|P(ξ)| = max_{z≠0}G(z)` (`geometry_of_c1 §2`, `monodromy_layer2 §1`). The sheaf L-function's
Frobenius eigenvalues `{α_i(ξ)}` obey the Weil bound `|α_i|≤√p` (weight-1 normalization). The bulk is
`USp`/GUE-equidistributed (`[THM]` big monodromy; measured kurtosis 0). The dictionary:

| classical | our object |
|---|---|
| `L(s,χ)` | sheaf L-function of `𝓖_J` / the trace function `P` |
| a zero `ρ=β+iγ` in the critical strip | a Frobenius eigenvalue `α_i(ξ)` on the arc `|α|≤√p` |
| the GENERIC/bulk zeros (RH line, GUE spacing) | GENERIC Frobenius classes (`USp` Sato–Tate, GUE) |
| **an exceptional (Siegel) zero `β₁` near `s=1`** | **a NON-GENERIC Frobenius class near the Weil bound** — `α_i(ξ)` piled at `√p`, a near-extremal `\|P(ξ)\|` = a large `N̄` |
| the exceptional MODULUS `q` | the exceptional PRIME `p` (a field `F_p` with anomalous `N̄`) |

**Confirmation, with the honest qualifier.** The role is right: a Siegel zero is the ONE eigenvalue
anomalously near the edge, handled separately from the equidistributed bulk; a near-Weil-bound Frobenius
class is exactly the anomalous sup-norm spike (`z=0`, Chebotarev `N_sp`, `rem_extreme_value`) that
`N̄` measures, handled separately from the `USp` bulk. **But note a level-shift the dictionary must not
blur (PUN-GUARD):** "zero near `s=1`" is a per-`ξ`, per-`p` statement (one class at one prime);
"exceptional PRIME" is an over-the-ensemble statement (which `p` has an anomalous max). Classical
Deuring–Heilbronn repels *zeros at one modulus*; C1's exceptional-set sparsity is about *which primes*.
The dictionary matches the two "exceptional" ROLES; whether the MECHANISM transfers is §3–§4.

---

## 3. Item 2 — INTRA vs INTER (the crux) `[DERIV + MEASURED]`

Classical Deuring–Heilbronn is INTRA-modulus (§1.iv). C1's exceptional-set sparsity is INTER-PRIME
(few `p`, across DIFFERENT fields `F_p`). The two candidate transfers:

### 3a. INTRA-PRIME repulsion = the GUE level-repulsion — annealed, and the WRONG classical phenomenon

At a fixed prime `p`, the Frobenius eigenvalues across the `ξ`'s repel like GUE (measured level-
repulsion, kurtosis 0 = the annealed `USp`/GUE law; `geometry_of_c1 §3`, `monodromy_layer2 §2`). This is
a genuine intra-spectrum repulsion — but it does NOT give the exceptional-set sparsity, for two reasons:

1. **It is the wrong classical phenomenon.** `[PUN flagged]` GUE level-repulsion is the repulsion of
   eigenvalues WITHIN one spectrum against each other — the **Montgomery pair-correlation** of one
   L-function's own zeros. **Deuring–Heilbronn is a different phenomenon**: a Siegel zero of ONE
   L-function repelling the zeros of OTHER L-functions in a family. Same word "repulsion", two mechanisms
   (intra-spectrum spacing vs a bad member pushing a family's zeros). Transferring GUE spacing to the
   exceptional-set question rides the shared word. `[PUN-GUARD]`
2. **It is annealed and blind to which primes are exceptional.** Level-repulsion controls the SPACING of
   the `ξ`-spectrum at each `p` (the bulk/typical distribution); it is exactly the object the corpus
   MEASURED and RETIRED as the "block-free syndrome repulsion" (`sieber_richter §8`: a units artifact +
   mild real residue; `collar_bound §1`; retired as a lead in `SESSION_2026-07-21_directions §X5`). It
   says nothing about the SIZE of `max_ξ|P(ξ)|` at one prime relative to another — the inter-prime,
   tail object C1 needs. `[GROUNDED]`

**Verdict (2a): intra-prime GUE repulsion is annealed-only and does not lift to inter-prime sparsity.**
It is fork (c): a genuinely different object. `[GROUNDED + DERIV]`

### 3b. INTER-PRIME repulsion = the height ceiling — real, per-config, reduces to Angle A

Does an exceptional prime `p` forbid a second exceptional prime `q`? The candidate mechanism is the
GLOBAL configuration integer. For a fixed block-free config `f_D` on `μ_n`, `N=Res(Φ_n,f_D)∈ℤ`, and a
split prime `p` (with `n|p−1`) is exceptional-on-`f_D` iff `v_p(N)≥⌈w/2⌉` (`pte_bridge §1–3`). Two split
primes `p≠q` both exceptional on the SAME config force
```
      p^{⌈w/2⌉} · q^{⌈w/2⌉}  ≤  |N|  ≤  (2k)^{n/4}      ⟹      p·q  ≤  (2k)^{n/(2w)}.
```
So a single configuration **cannot host two LARGE exceptional primes** — a genuine repulsion, carried by
the archimedean height ceiling. **This IS the structural analog of Landau's mutual repulsion of two
Siegel zeros** (§1.iii): two "bad members" cannot coexist because their combined depth would violate a
single global constraint. `[DERIV]`

**But it is PER-CONFIG, and over configs it reduces to Angle A.** The disanalogy with Landau–Page is
decisive:

| | classical Landau–Page | our height-ceiling repulsion |
|---|---|---|
| the single global constraint | ONE explicit formula / large sieve over ALL moduli `q≤Q` (the compositum, `ζ_{ℚ(ζ_{Q!})}`) | ONE resultant integer `N` — but only for ONE config `f_D` |
| what the repulsion forbids | two exceptional MODULI in the whole range `q≤Q` | two exceptional primes on the SAME config |
| what it bounds | the exceptional SET globally (`≤1` per range) — **true sparsity** | one config's prime-content — **per-config only** |
| the residue | none — sparsity is complete | `2^{Θ(n)}` OTHER configs, each free to host its own exceptional prime |

Classical Siegel zeros ALL enter one global explicit formula, so ONE repulsion bounds the ENTIRE
exceptional set. Our integer `N` ties two primes together only when they sit on the SAME config; there is
NO single object tying ALL primes' exceptionalities. Hence the set-level count is the UNION over configs,
```
   #{exceptional primes}  ≤  Σ_{configs} #{split primes at floor on f_D}  ≤  Σ_S ω(R(S))  ≤  T ~ 2^n,
```
which is **exactly Angle A's density-0 cap** (`archimedean_smart_sharpening §6`,
`c1_next_moves_results §1`), NOT a new bound. The repulsion does not reduce the NUMBER of configs, so it
does not improve Angle A. `[DERIV]`

**MEASURED (`experiments/repulsion_dh_probe.py`, Part A).**
- **`n=16`, FULL enumeration (534 016 disjoint block-free pairs), floor `v≥2`:** `0` configs carry two
  split primes at `v≥2`; largest single exceptional split prime `= 113`. No two-prime config exists at
  this scale. `[MEASURED, exact]`
- **`n=32`, 6000-config sample, floor `v≥2`:** exactly ONE two-prime config —
  `|N| = 2·97²·673²`, split primes `97, 673` (both `≡1 mod 32`), product `97·673 = 65281`, sitting UNDER
  the ceiling `(2k)^{n/8}=28^4=614 656` (`k=14`). The repulsion caught in the act: the ONE co-occurrence
  is a BI-PRIME saturation `2^a·p²·q²` (the two-prime analog of the family's monoprime `2^a·p²`), and the
  two primes are both SMALL. Meanwhile the largest single exceptional prime in the sample reached
  `12641 > 2657` (the family terminus) — a different config, a different prime. **Two large exceptionals
  never co-occur (ceiling); the exceptional SET is not bounded per-config.** `[MEASURED]`

**Verdict (3b): the inter-prime repulsion is the height ceiling — real and tight per-config, but it is
Angle A over the config ensemble, not a set-level sparsity.** Fork (b). `[DERIV + MEASURED]`

---

## 4. Item 3 — the three candidate mechanisms, adjudicated `[DERIV + VERIFIED src]`

**(i) The annealed GUE level-repulsion (measured, intra-prime).** Annealed-only; the wrong classical
phenomenon (pair-correlation, not Deuring–Heilbronn); intra-spectrum; blind to which primes are
exceptional; = the retired syndrome-repulsion thread. **Does NOT lift to inter-prime sparsity.** (§3a.)

**(ii) The archimedean height ceiling (config-level repulsion).** = the optimal-fluctuation cutoff
(`griffiths §4`) = the answer to "no two conflicting roots below capacity" (§3b, §5). Genuine per-config
repulsion; but over configs = Angle A, density-0, **already owned**. No new bound.

**(iii) A genuine EXPLICIT-FORMULA / trace-formula repulsion across the prime ensemble (the true
Deuring–Heilbronn analog) — DOES IT EXIST?** This is the new question. **Answer: NO.** Two independent
reasons, each fatal:

- **There is no explicit formula spanning different primes.** Classical Deuring–Heilbronn is intra-ONE-
  explicit-formula (§1.iv): the repelling zeros must live in one shared object (a compositum, a single
  large sieve). Our different primes `p` are DISJOINT finite fields `F_p`; there is no product `∏_p L_p`
  or single trace formula whose zeros are the Frobenius spectra at different `p` and would repel each
  other. The ONLY object tying two primes together is the char-0 configuration integer `N` (per config),
  and its "explicit formula" is the product formula `∏_v|N|_v=1` — whose content is EXACTLY the height
  ceiling (mechanism ii), per-config, → Angle A. A cross-prime, config-INDEPENDENT repulsion would need a
  cross-prime explicit formula, which does not exist. `[DERIV]`
- **The family/low-lying-zero literature is INTRA-conductor = the owned annealed wall.** The genuine
  "repulsion in families" results — Iwaniec–Luo–Sarnak one-level density, Kowalski–Michel zero-repulsion
  in families, Katz–Sarnak vertical/horizontal Sato–Tate — control the low-lying zeros of a family of
  L-functions **at a FIXED conductor / fixed base**, via a common large sieve / mollified moment
  (`[VERIFIED src]`). For us that "family at fixed base" is precisely `{𝓖_J}` at a FIXED prime `p`, and
  the common large sieve is the Tannakian/FKM large sieve at `#sheaves≈conductor` (`d≈√p`) — the SAME
  wall as C1's `max` (`monodromy_layer2 §3`, `arithmetic_self_averaging_siblings §2.2`). It is INTRA-
  prime and delivers the annealed/typical, not inter-prime sparsity. `[GROUNDED + VERIFIED src]`

**(iii′) The POSITIVITY form of the cross-prime repulsion (the coordinator's candidate).** Landau's
inter-modulus repulsion is not a size bound but a POSITIVITY argument (§9A). Adjudicated in full in §9A:
it is the correct classical engine, but it maps to inter-TWIST (= Layer-2 / SDP-3, owned, annealed,
stalled), and has no inter-PRIME realization (two characteristics have no compositum; the global-`L`
positivity is blind to local sup-norms). It does not change this verdict. `[DERIV — see §9A]`

**Verdict (item 3): only (ii) engages the inter-prime question, and it is Angle A; (i) and (iii/iii′) do
not deliver the quenched inter-prime sparsity unconditionally.** The true Deuring–Heilbronn analog is
absent for a precise structural reason: no explicit formula (and no positivity) spans distinct primes.
`[DERIV]`

---

## 5. Item 4 — the decisive fork `[DERIV]`

- **(a) a genuine UNCONDITIONAL inter-prime sparsity via a repulsion giving MORE than the height
  ceiling — NO.** The only object tying distinct primes is the per-config integer `N`; its repulsion is
  the height ceiling, per-config, = Angle A. No mechanism reaches a config-independent inter-prime bound.
  A cross-prime Deuring–Heilbronn would require a cross-prime explicit formula, which does not exist
  (§4.iii). Correctly priced as impossible-by-the-current-architecture, not merely open.
- **(b) the repulsion reduces to the archimedean height ceiling (= Angle A, config-level "no two
  conflicting exceptionals below capacity", density-0 capped, NOT a new inter-prime bound) — YES, this is
  the honest outcome for the inter-prime candidate.** (§3b, §4.ii.)
- **(c) the GUE level-repulsion is intra-prime/annealed only, a genuinely different object it doesn't
  touch — YES for that mechanism.** (§3a, §4.i.)

**Composite: (b) for the inter-prime candidate (height ceiling → Angle A) + (c) for the GUE mechanism;
no (a).** The exact reason, one line: *classical exceptional-set sparsity is unconditional because all
Siegel zeros share ONE global explicit formula, whereas our exceptional primes share NO explicit formula
across fields — they are tied only by the per-config height, whose repulsion is per-config = Angle A;
and the intra-prime GUE repulsion is a different (annealed, pair-correlation) object.* `[DERIV]`

**Relationship to `arithmetic_self_averaging_siblings.md` §2.3 (a sharpening, no contradiction).** The
siblings note calls `{1217,…}` "a genuine Siegel-zero analog" and the exceptional-member-on-average "the
shape that IS classically provable." This note sharpens that: the **ROLE**-analogy holds (bad member
handled separately, à la Siegel–Walfisz), but the **MECHANISM** that makes classical Siegel moduli sparse
(Landau–Page repulsion via a shared explicit formula) does NOT transfer. Our exceptional-set sparsity is
a **height/PTE phenomenon** (Angle A density-0 + measured monoprime-saturation bounded-`p`,
`pte_discriminator_predictive_tests`), provable — but for a DIFFERENT reason than the classical one, and
only at the density-0/Angle-A level, not to an effective set-level bound. The "classically provable half"
is provable, but not by the classical repulsion. `[DERIV — reconciliation]`

---

## 6. Item 5 — the one genuinely useful yield: the height-ceiling-as-repulsion `[DERIV, banked]`

Regardless of the reduction, this is the precise, correct answer to the session's earlier question
("why can't two conflicting roots coexist below capacity?"), and it is worth banking cleanly:

> **[DERIV] Height-ceiling repulsion (per-config no-two-exceptionals).** Let `f_D` be a genuine block-free
> config on `μ_n` (`Φ_n∤f_D`), `N=Res(Φ_n,f_D)≠0`, `k=|supp f_D|`. If `p≠q` are distinct split primes
> (`n|p−1`, `n|q−1`) each achieving the exceptional monoprime floor `v_p(N),v_q(N)≥⌈w/2⌉`, then
> `p^{⌈w/2⌉}q^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}`, hence `p·q ≤ (2k)^{n/(2w)}`. **A single configuration cannot
> host two LARGE exceptional primes: two conflicting roots cannot coexist below capacity because their
> combined `p`-adic depth would exceed the archimedean height ceiling.** This is the exact, per-config,
> optimal-fluctuation form of the mutual-repulsion of Landau's two Siegel zeros — carried by the height
> ceiling, not by an explicit formula.

**Distinguish sharply from the exceptional-SET sparsity.** The set-level statement ("few primes are
exceptional over ALL configs") is NOT implied: different configs host different exceptional primes, and
the union is Angle A's density-0 cap `Σ_S ω(R(S)) ≤ T~2^n` (`archimedean_smart_sharpening §6`), not a
poly bound. The per-config repulsion is a clean `[DERIV]`; the set-level sparsity is the harder object
(and is what C1 quotes) — they are different, and only the first is answered here.

**Measurements banked (`experiments/repulsion_dh_probe.py` + `_out.txt`).**
- **Per-config two-prime test** (Part A). `n=16` FULL (534 016 configs): 0 two-prime configs, max single
  prime 113. `n=32` sample (6000 configs): exactly 1 two-prime config `2·97²·673²`, `97·673=65281 <
  614 656` (ceiling), a BI-PRIME saturation; two large primes never co-occur; single primes reach 12641.
  The repulsion is REAL, TIGHT, and PER-CONFIG. `[MEASURED, exact/sample]`
- **Exceptional-prime spacing test** (Part B). The family `{1217,1249,2113,2273,2657}` (all `≡1 mod 32`)
  has consecutive gaps `[32,160,384,864]` — smallest gap 32 = the MINIMUM possible for primes `≡1 mod 32`
  (`1249=1217+32`). Against 200 000 random 5-subsets of the 12 primes `≡1 mod 32` in `[1217,2657]`:
  `P(random min-gap ≤ 32) = 0.292`. **The family is CLUSTERED, not repelled — 29% of random subsets are
  at least as tight.** NO inter-prime spacing repulsion; consistent with the capacity law's Poisson
  reading (`HANDOFF §2`, quenched=annealed death). This is the empirical face of "there is no Landau–Page
  spacing repulsion for our primes." `[MEASURED]`

---

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Deuring–Heilbronn: exceptional `β₁=1−ε/log q` ⟹ all other zeros `σ ≤ 1 − c·log(1/ε)/log(q(2+\|t\|))`; enlarges zero-free region by `log(1/ε)` | `[VERIFIED src]` |
| 2 | UNCONDITIONAL as an implication; Landau–Page: ≤1 exceptional modulus per range (mutual repulsion of two Siegel zeros); Deuring–Heilbronn class-number consequence | `[VERIFIED src]` |
| 3 | the repulsion is INTRA-modulus — characters/zeros sharing `q` (or compositum `q₁q₂`) in ONE explicit formula / large sieve | `[VERIFIED src]` |
| 4 | dictionary: exceptional prime ↔ near-Weil-bound Frobenius eigenvalue ↔ Siegel zero — a ROLE-analogy; per-`ξ`/`p` "zero near 1" ≠ over-ensemble "exceptional prime" | `[DERIV]` |
| 5 | intra-prime GUE level-repulsion = annealed, = Montgomery pair-correlation NOT Deuring–Heilbronn (PUN), = retired syndrome-repulsion; does not give inter-prime sparsity | `[GROUNDED + PUN]` |
| 6 | inter-prime repulsion = height ceiling: two exceptionals on one config ⟹ `pq≤(2k)^{n/(2w)}`; genuine per-config repulsion = Landau-two-Siegel analog | `[DERIV]` |
| 7 | but per-config; over `2^{Θ(n)}` configs = union = Angle A density-0 cap `Σ_S ω(R(S))≤T~2^n`; no improvement | `[DERIV]` |
| 8 | true cross-prime explicit-formula repulsion DOES NOT EXIST: no explicit formula spans distinct primes; only tie is per-config integer `N` → height ceiling; family/low-lying-zero results are intra-conductor = owned annealed wall | `[DERIV + VERIFIED src]` |
| 9 | FORK: (b) inter-prime candidate → height ceiling → Angle A; (c) GUE intra/annealed; NO (a) | `[DERIV — VERDICT]` |
| 10 | MEASURED per-config: `n=16` FULL 0/534016 two-prime; `n=32` one bi-prime `2·97²·673²`, `97·673=65281<614656`; two large primes never co-occur | `[MEASURED]` |
| 11 | MEASURED spacing: family min-gap 32 = minimum possible; `P(random ≤32)=0.292`; CLUSTERED not repelled; NO Landau–Page spacing repulsion | `[MEASURED]` |
| 12 | height-ceiling-as-repulsion `[DERIV]` = answer to "no two conflicting roots below capacity"; distinct from (harder) exceptional-SET sparsity | `[DERIV, banked]` |
| 13 | C1 status UNCHANGED `[OPEN]`; no unconditional sparsity banked; the exceptional-set sparsity is a height/PTE (Angle A) phenomenon, not a repulsion | `[OPEN]` |
| 14 | Landau inter-modulus repulsion = POSITIVITY of `ζ_{ℚ(√D,√D')}=ζ·L_D·L_{D'}·L_{DD'}` (non-neg ideal coefficients), forbids two near-1 zeros; distinct from a size bound | `[VERIFIED src]` |
| 15 | our compositum-positivity: MODULUS↔TWIST so it maps to inter-TWIST = `𝓖_J⊗𝓖_{J'}^∨` Rankin–Selberg = `‖W_σ‖²≥0` = Layer-2/SDP-3 (owned, annealed, STALLED §8.3); NO inter-prime realization (characteristics don't compose; global-`L` positivity blind to local sup-norms) | `[DERIV + GROUNDED]` |
| 16 | Tatsuzawa (≤1 exceptional discriminant, effective otherwise) + Weinberger (idoneal numbers): our exceptional set is the EFFECTIVE+explicit GOOD case (height ceiling `p≤(2k)^{n/(2w)}` unconditional), but effective-BOUNDED (exp ceiling, Angle-A `2^n` density) ≠ effective-POLY-SPARSE; favorable framing, no new theorem | `[VERIFIED src + DERIV]` |
| 17 | defect-grants-result: primarily a PUN (3 distinct factor-of-2s); Granville 2020 reads Siegel zero AS the parity barrier not its solution; non-pun kernels = SDP-3 positivity + exceptionality-grants-DETECTABILITY (discriminator), not a decoding windfall | `[VERIFIED src + PUN + DERIV]` |

---

## 8. Coverage, caveats, reconciliation

- **Sources verified this session.** Deuring–Heilbronn / Linnik repulsion: Tao 254A Notes 7 Thm 9;
  explicit form Bordignon–Kadiri et al. arXiv:2410.06082 (Cor. 1.1); Iwaniec–Kowalski *Analytic Number
  Theory* ch. on zero-free regions (standard). Landau–Page (≤1 exceptional modulus), Landau two-zero
  repulsion, Deuring 1933 / Heilbronn 1934 class-number: cited in standard form `[VERIFIED src]`. The
  family/low-lying-zero results (ILS one-level density, Kowalski–Michel, Katz–Sarnak) cited in standard
  form; the sheaf-side `#sheaves≈conductor` wall is taken from `monodromy_layer2_attack.md` (owned,
  read-only) as GROUNDED.
- **Numerics** at `n=16` (full, exact) and `n=32` (6000-config sample); `res_exact` validated vs
  `sympy.resultant` (reused from `archimedean_smart_probe.py`, 80-config check). Small `n` and a finite
  sample license nothing asymptotic — they corroborate the derivational verdict (the height-ceiling
  repulsion is real and tight; no spacing repulsion), they do not prove it. The `n=32` two-prime hit is a
  single event; its message is qualitative (co-occurrence only for small primes, product under the
  ceiling).
- **Reconciliation (no contradiction; one sharpening).** Consistent with and sharpening:
  `arithmetic_self_averaging_siblings §2.3` (the Siegel analog — here made a ROLE-analogy whose MECHANISM
  does not transfer); `archimedean_smart_sharpening §6` (Angle A density-0 cap — here identified as the
  fate of the inter-prime repulsion); `griffiths §4` (height ceiling = optimal-fluctuation cutoff — here
  read as the per-config repulsion); `geometry_of_c1 §3` + `monodromy_layer2 §2` (GUE bulk — here the
  intra-prime level-repulsion, pair-correlation not DH); `sieber_richter §8` / `SESSION_2026-07-21 §X5`
  (the retired syndrome-repulsion — here located as mechanism (i)); `pte_discriminator_predictive_tests`
  (bounded-`p` family — the height/PTE sparsity that stands in for the absent repulsion). No owned file
  modified; no commit; C1 `[OPEN]` unchanged.
- **An unconditional inter-prime sparsity would be extraordinary** and its exact conditional is now
  stated: a cross-prime explicit/trace formula tying the Frobenius spectra of distinct fields `F_p` into
  one repelling object. None exists; the only cross-prime object is the char-0 height, whose repulsion is
  per-config = Angle A. The honest outcome is FORK (b)+(c), with the clean height-ceiling-as-repulsion
  `[DERIV]` (item 5) banked as the correct answer to the earlier question.

---

## 9. Coordinator addenda (2026-07-23) — three inputs from the Siegel-zero page

### 9A. The compositum-POSITIVITY mechanism — the genuine inter-prime candidate, adjudicated `[DERIV + GROUNDED]`

**The mechanism, at source `[VERIFIED src]`.** Landau's inter-modulus repulsion (§1.iii) is not a size
bound but a **positivity** argument. For real primitive `χ_D, χ_{D'}` (distinct discriminants `D,D'`),
the Dedekind zeta of the biquadratic compositum factors as
```
      ζ_{ℚ(√D,√D')}(s)  =  ζ(s) · L(s,χ_D) · L(s,χ_{D'}) · L(s,χ_{DD'}),
```
and it has **NON-NEGATIVE Dirichlet coefficients** (it counts ideals: `a_n = #{ideals of norm n} ≥ 0`).
Positivity + the simple pole at `s=1` forbid too many zeros near `s=1`: from `−ζ_K'/ζ_K(σ)=Σ Λ_K(n)n^{−σ}
≥ 0` one gets `Σ_ρ 1/(σ−β_ρ) ≤ 1/(σ−1)+O(log)`, so two zeros `β,β'` both very close to 1 have two large
terms exceeding the single pole — contradiction. **So the inter-modulus repulsion = positivity of a
compositum object, genuinely DISTINCT from the height ceiling (a size bound).** This is the coordinator's
candidate for the inter-prime mechanism, and it is the right classical engine to test.

**Adjudication — it maps to inter-TWIST, and there it is Layer-2 / SDP-3 (owned, stalled).** The
dictionary decides it. In the disorder framing, the classical **modulus `q` (discriminant `D`) ↔ our
twist `J`** (`arithmetic_self_averaging_siblings §2.3`: "modulus `q` ↔ twist class `J`"), and the
Euler-product length `↔ p`. So Landau's repulsion among two moduli maps to a repulsion among two **twists**
`J, J'` at a fixed `p`. The "compositum" is the tensor `𝓖_J ⊗ 𝓖_{J'}^∨` (`End 𝓖_J` for `J=J'`), and the
positivity is the **Rankin–Selberg / trivial-representation** structure: the multiplicity of `𝟙` in
`𝓖_J ⊗ 𝓖_{J'}^∨` (the pole of `L(𝓖_J⊗𝓖_{J'}^∨,T)`), equivalently the **norm-square positivity
`‖W_σ‖² ≥ 0`** of the aggregate sheaf (`monodromy_layer2 §8.1–8.3`). This positivity IS present, and it
DOES the classical job for the MAIN term: `AGG_main = PAIRED` (the trivial-rep multiplicity cancels the
main term phase-preservingly via Layer-1 non-isomorphism, `§8.3`). **But it stalls exactly where C1
stalls:** `‖W_σ‖² ≥ 0` is one-sided, giving no handle on the residual Weil error of the rank-`d²`
aggregate, which reproduces `d⁵` = `#sheaves≈conductor` (`§8.3`). So the compositum-positivity is the
**Layer-2 / SDP-3 second-moment positivity** — intra-prime, annealed, and stalled at the same wall.
(This is why it "connects to SDP-3", as the coordinator noted: SDP-3 is the level-3 character positivity/
SOS certificate — a bounded-order `k=3` positivity = annealed, capped at the measured freezing transition
`k*≈12`, `geometry_of_c1 §3b`; positivity to `k~log N` is the open object.) `[GROUNDED]`

**At the genuine inter-PRIME level the compositum does not typecheck.** Two exceptional PRIMES `p, q` are
two field characteristics; there is no number field / motive containing both `F_p` and `F_q` with a
Frobenius structure whose zeta is a positive product of their local data — "`ℚ(√p,√q)`" is not that
object (its primes are the rational primes, not the characteristics `p,q`). The ONLY global object over
all primes is the global `L`-function of the char-0 sheaf/motive `L(𝓖,s)=∏_p L_p(𝓖,p^{−s})`, whose
Rankin–Selberg `L(End 𝓖,s)` has the positivity — but that positivity constrains the **GLOBAL Siegel
zeros of `L(𝓖,s)`**, a global-analytic object, whereas "exceptional prime `p`" means an anomalous **LOCAL
sup-norm** `max_ξ|P(ξ)|` at `p` = a property of ONE Euler factor. A single anomalous local factor
(a large-but-Weil-bounded `a_p`) produces **no** global Siegel zero; global positivity is blind to
individual local sup-norms. So there is **no inter-prime positivity repulsion.** `[DERIV]`

**Verdict (9A).** The compositum-positivity is the correct Landau analog and a genuinely different
mechanism from the height ceiling — but it lands on **inter-twist = Layer-2 / SDP-3** (owned, annealed,
stalled at `#sheaves≈conductor`), and has **no inter-prime realization** (characteristics do not compose;
the global-`L` positivity does not see local sup-norms). It does not supply the inter-prime sparsity.
This also **resolves the latent tension in the siblings-note dictionary** ("modulus ↔ twist" vs "Siegel
modulus ↔ exceptional prime"): the POSITIVITY repulsion acts on the modulus=twist role (Layer-2), and the
prime role is tied only by the char-0 height (Angle A) — two different objects, neither an inter-prime
repulsion. `[DERIV — the sharpest structural point of the addenda]`

### 9B. The Tatsuzawa–Weinberger EFFECTIVE regime — a favorable framing, not a new theorem `[VERIFIED src + DERIV]`

**At source `[VERIFIED src]`.** Classical Siegel (`L(1,χ_D) ≫_ε |D|^{−ε}`) is INEFFECTIVE (`c(ε)`
non-computable). **Tatsuzawa (1951)**: for `0<ε<1/11.2`, if `|D|>e^{1/ε}` then `L(1,χ_D)>0.655|D|^{−ε}`
with **at most ONE** exceptional fundamental discriminant — "almost effective." **Weinberger (1973)** used
it to show Euler's 65 idoneal numbers are complete except for at most one. "Bounded, explicit failure
beats unbounded ineffective uncertainty."

**Where we sit.** Our exceptional set is in — and STRONGER than — the Tatsuzawa–Weinberger GOOD case:
- The **height ceiling gives an EFFECTIVE, UNCONDITIONAL bound**: every exceptional split prime satisfies
  `p ≤ (2k)^{n/(2w)}` (`audit_norm_per_rung`, `pte_bridge §3`). Not "at most one ineffective exception" —
  an explicit ceiling ALL exceptional primes obey.
- The family is **explicitly CLASSIFIED and finite** at the tested scale: `{1217,1249,2113,2273,2657}`,
  monoprime resultant discriminator predictive 5/5, bounded-`p` (dies at 2273 for `m=8`, 2657 for `m=10`)
  (`pte_discriminator_predictive_tests`). This is a Weinberger-style explicit finite exceptional set.

So we are decisively in the **effective + explicit** regime, NOT the ineffective classical Siegel one — a
real and citable POSITIONING win (the paper can state: "our exceptional set is effective and explicitly
classified, not an ineffective Siegel-type set").

**The honest limit (why it is not Item 4(a)).** The effective ceiling `(2k)^{n/(2w)}` is **exponential in
`n`** (at `k~n`), and the density of exceptional primes UNDER it is Angle A's `~2^n` cap. C1's clause needs
a **poly(n)-bounded effect / poly-sparse** exceptional set. So we have **effective-BOUNDED** (owned,
unconditional) but not **effective-POLY-SPARSE** (C1). The Tatsuzawa–Weinberger reframe is the correct,
favorable NAME for what we own (the effective height ceiling + explicit classification); it is not a new
unconditional theorem and does not reach the extraordinary Item 4(a). It **confirms fork (b) with a better
name.** `[DERIV]`

### 9C. The "defect-grants-result" paradox — primarily a PUN, with two owned kernels `[VERIFIED src + PUN + DERIV]`

**At source `[VERIFIED src]`.** **Heath-Brown**: a Siegel zero ⟹ infinitely many twin primes (the defect
grants a windfall). **Granville (2020, arXiv:2010.01211, "Sieving intervals and Siegel zeros")**: assuming
Siegel zeros, the Jurkat–Richert linear-sieve bounds cannot be improved — and Granville reads the Siegel
zero as **a manifestation of the parity barrier itself, NOT a means to overcome it.** So the two results
point OPPOSITE ways: Heath-Brown = defect-grants-result; Granville = defect-IS-the-barrier.

**Our "factor of 2": three of them, and they are different mechanisms `[PUN-GUARD]`.** The candidate
transfer — "an exceptional prime, via repulsion, GRANTS a past-Johnson / factor-of-2 improvement" — rides
a shared phrase. Our "factor-of-2"s are: (i) the **Johnson `√`** (radius `1−√ρ`, a Hamming-ball geometry
fact); (ii) the **`p`-adic `⌈w/2⌉`** floor (conjugate-pair valuation of the resultant); (iii) the
**covered-strip `γ*`** (an `L²→L^∞` mean→max gap, `geometry_of_c1 §2`). The classical parity factor-of-2
is the invisibility of `λ(n)=(−1)^{Ω(n)}` (a MULTIPLICATIVE-SIGN fact). These four "2"s share only the
numeral; transferring "Siegel breaks parity" to "exceptional breaks Johnson" is a **pun**. `[PUN flagged]`

**Empirically, defect-does-NOT-grant-result for us.** (a) The classical windfall is CONDITIONAL on a
believed-ABSENT defect; our exceptional primes EXIST (measured), so any unconditional windfall would be
visible — and there is **no measured decoding improvement** near exceptional primes (they are mild,
bounded defects, `pte_discriminator`, `deep_hole_*`). (b) The "repulsion improves the bulk" is already
SATURATED: the bulk Frobenius spectrum is MEASURED GUE-generic (kurtosis 0, `geometry_of_c1 §3`) — already
optimally repelled — and the exceptional spike sits ON TOP as a strictly LARGER `N̄`, a defect, not a
lever. Granville's reading (Siegel-zero = the barrier) is the apt one here. `[GROUNDED + DERIV]`

**The two honest non-pun kernels (both already owned).**
- **Positivity-grants-result** IS real — but it is the **SDP-3 route** (if a level-`k` positivity/SOS
  certificate closes, it grants the moment bound), a positivity-implies-bound structure, NOT
  "an-exceptional-prime-grants." Owned as a route (parked, `HANDOFF §8`).
- **Exceptionality-grants-DETECTABILITY** — the genuine "extra structure comes with the defect": an
  exceptional prime's resultant is monoprime-saturated `2^a·p^{⌈w/2⌉}`, a RIGID signature that makes it
  MORE structured, hence classifiable and predictable (discriminator 5/5) — the basis of the deployable
  **setup-inspection protocol** (`HANDOFF §7.3`). Exceptionality grants a HANDLE (detection), not a
  factor-of-2 decoding improvement.

**Verdict (9C).** Primarily a PUN (four distinct "factor-of-2"s; and the more recent Granville reading
makes the Siegel zero the barrier, not the lever). The real "grants" structures are positivity→SDP-3 and
exceptionality→detectability — both owned, neither a decoding windfall. `[PUN + DERIV]`
