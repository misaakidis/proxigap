# Field-property desiderata for STARK base fields — a taxonomy grounded at source, related to the campaign

*2026-07-22, deployment-facing analyst. Tag: **ledger**. Companion to
`deployed_field_design_and_ledger.md` (the lever decomposition, phase tables, candidate
primes — this note is the systematic taxonomy behind it), `security_bits_ledger.md`,
`circle_domain_frobenius.md`, `condenser_lower_bound_verdict.md`, `stark_playbook.md`.
Sources read THIS session: ethSTARK (eprint 2021/582) read in full via pdftotext
[VERIFIED at source]; Binius additive-NTT / subspace-polynomial construction via the
binius.xyz blueprint and the secbit.io Binius notes [VERIFIED at source]; the Small-Field
Turn survey (eprint 2026/1371) and Circle STARKs (eprint 2024/278) via ePrint abstract +
search (PDFs are Cloudflare-blocked to curl/WebFetch — abstracts only, tagged
accordingly); Plonky3 Monty31 rationale via the Plonky3 small-fields writeup + my own
gcd computation [MEASURED]. STIR/WHIR PDFs not fetched — [RECALLED]. Corpus discipline:
22+ recorded corrections; every claim tagged; their claims vs my verification kept
distinct. No existing file modified; no commit.*

---

## 0. The one-paragraph thesis

A STARK base field is chosen against six pulling forces: **soundness** (how much of the
past-Johnson window is *proved* vs *conjectured*), **prover speed** (word size, reduction,
SIMD), **domain reach** (2-adicity / the smooth FFT domain), **hash arithmetic** (the
S-box permutation exponent), **extension availability** (challenge field for FRI/DEEP),
and **encoding hygiene**. The campaign's unique contribution sits on the first force: it
supplies a *proved* list-size bound (`Λ_max = Λ₀`) in a strip of the past-Johnson window,
on exactly the deployed multiplicative fields, replacing a refuted up-to-capacity
conjecture. The taxonomy below assigns each force to the field size it actually depends
on (the base-vs-extension lever of `deployed_field_design_and_ledger.md` §1), so a
designer can read off which knob moves which term.

---

## PART A — the taxonomy

### A.1 SECURITY / soundness

| property | definition | deployed fields | interaction with the campaign |
|---|---|---|---|
| **proved-past-Johnson coverage** | strip `γ ∈ (γ*, γ_J)`, `γ*=(1+log₂n)/(2log₂p)`, on which the norm-per-rung [THM] proves `Λ_max=Λ₀=O(1)` | Goldilocks: `(0.133,0.207)`@2^16 … `(0.195,0.207)`@2^24; 31-bit fields: **empty** (flat-k) | **THE campaign object.** Depends on **base p** and `n` only (a base-field list count; widening the challenge extension does nothing). Bigger base = wider proved strip. |
| **m-lens (low-weight coverage)** | `γ*(m)=(2+log₂min(m,n−m))/(2log₂p)` | even BabyBear covers `(0.065,0.207)` for min-weight ≤4 | Refines the above: the uncovered residue is a lens around `m=n/2` (the entropy core / BCH-floor wall). |
| **provably-broken floor** | `γ < max(γ_sat,γ_c)`, `γ_sat=H/log₂p` (binds iff `p<n²`), `γ_c=H/(2log₂n)` | 31-bit: saturation-limited (floor 0.032); Goldilocks: condensate-limited (0.021–0.025) | Correction 17. Smaller **base p** ⇒ larger provably-*false* region. Independent, published-refuted at the boundary (Crites–Stewart / KKH / Diamond–Gruen). |
| **reliance on refuted capacity conjectures** | whether the deployed soundness formula assumes list-decoding up to `δ=1−ρ` (capacity) vs Johnson `δ=1−√ρ` | **ethSTARK Conjecture 1 + its `ρ^t` soundness = capacity mode** [VERIFIED at source, §B.iv] | The campaign's `Λ_max=Λ₀` strip is the *proved* replacement for the conjectured part, but only on `(γ*,γ_J)` — it does **not** reach capacity (capacity is refuted). The honest gain is "fewer queries, still proved," not "capacity for free." |
| **union-bound / commit term** | `ε ≈ Λ_max·n/|𝔽_e|`, and the security cap `log₂|K|=e·log₂p` | ethSTARK: `λ ≤ log₂|K|`, `K=𝔽_{p^e}`, `e∈{2,3}` [VERIFIED at source] | Depends on the **extension `p^e`**, NOT the base. Lever: make the *extension* bigger (cheap). This is the other half of the base-vs-extension decomposition. |

**The base-vs-extension lever, restated as a rule** [VERIFIED at source + DERIV]: ethSTARK's
own security formula `λ ≥ min{ζ + R·s, log₂|K|} − 1` (Eq. 19) splits exactly along the
decomposition — `R·s` is the radius/query/list term (governed by base `p` and `n` through
`Λ_max` and the reachable `δ`), `log₂|K|` is the commit cap (governed by the extension
`p^e`). *Make the extension bigger* raises the `log₂|K|` cap; *make the base bigger* is the
only thing that moves `Λ_max` and the proved strip.

### A.2 SPEED on real hardware [VERIFIED at source: Plonky3 small-fields writeup; throughput their measurement]

| property | mechanism | fields | campaign relation |
|---|---|---|---|
| **word fit / SIMD** | 31-bit primes fit **two operands per 64-bit lane**; 32-bit widening-multiply exists in AVX2/AVX-512/NEON; a 31-bit (not 32-bit) prime avoids SIMD add overflow | BabyBear/KoalaBear/M31 31-bit; Goldilocks 64-bit | This is *why 31-bit fields won* and *why they prove nothing past Johnson* (`log₂p≈31` ⇒ `γ*>0.27>γ_J`). The campaign quantifies the price of the speed choice: 0 proved past-Johnson bits. |
| **reduction structure** | **Mersenne shift-add** (M31: `2^31≡1`), **Montgomery** (Monty31: BabyBear/KoalaBear), **Solinas** (Goldilocks `2^64−2^32+1`) | — | The campaign's `~2^128` candidate (`deployed_..._ledger.md` §3.3c) pays here: 2-word arithmetic, no 31-bit lane trick. Order-of-magnitude cost, below. |
| **measured throughput** (their AVX-2 numbers [VERIFIED at source]) | mul: **M31 2.0 ele/cyc** (13-cyc lat) vs **Monty31 1.71 ele/cyc** (21-cyc lat). Poseidon2 width-16: **M31 0.71µs, KoalaBear 0.78µs, BabyBear 1.0µs** | — | Anchors the honest cost axis: 64-bit ≈ 0.5–1× the 31-bit rate, 128-bit ≈ ¼×. My prior note's "~4× / ~16× slower" is order-of-magnitude consistent with these. |

### A.3 DOMAIN STRUCTURE

| property | definition | fields | campaign relation |
|---|---|---|---|
| **2-adicity `v₂(p−1)`** | max smooth multiplicative FFT domain `2^{v₂}` = max trace length | BabyBear **27**, KoalaBear **24**, Goldilocks **32**, M31 **1** [VERIFIED at source] | Must satisfy `v₂ ≥ log₂n`. BabyBear chose `2^27`, KoalaBear traded to `2^24` for the S-box (A.4). Enters `γ*` only through `n`; large `v₂` is necessary, not sufficient, for coverage. |
| **circle-group alternative** | `v₂=1` ⇒ no mult. 2-power subgroup; use `μ_{2^k} ⊂` circle `C: x²+y²=1`, `|C|=p+1` | M31 (Stwo/Starknet) | **The campaign has a SECURITY argument the design literature lacks** (`circle_domain_frobenius.md`): the circle's nontrivial Frobenius (order 2, = complex conjugation) is *inert* for rational `δ` — useful rank still 1. At matched `𝔽_p`-codimension the circle spends 2 conditions/frequency, second free over ℤ ⇒ **effective gap `γ/2`, condensate `Λ₀→Λ₀²`** (measured 100× at n=16). Circle is arithmetically **neutral on gas, worse on the condensate** — not better. |

### A.4 ARITHMETIC EXTRAS

| property | definition | fields | campaign relation |
|---|---|---|---|
| **S-box permutation exponent** | smallest `d≥3` with `x↦x^d` a bijection, i.e. `gcd(d,p−1)=1`; smaller `d` = cheaper hash + smaller trace | **BabyBear x⁷, KoalaBear x³, M31 x⁵, Goldilocks x⁷** [MEASURED: my gcd computation; VERIFIED at source for the KoalaBear rationale] | **This drove KoalaBear.** BabyBear's `p−1=15·2^27=3·5·2^27` has `3∣p−1` ⇒ `x³` not a permutation ⇒ forced to `x⁷`; KoalaBear's `p−1=127·2^24` has `3∤` ⇒ `x³` works, "roughly 50% smaller" hash traces [VERIFIED at source]. **The campaign's cost:** KoalaBear paid 3 bits of 2-adicity (27→24) for the S-box — orthogonal to `γ*` (both empty past-Johnson at 31 bits), so *no* proved-coverage penalty, pure hash win. |
| **extension for challenges** | irreducible tower `𝔽_{p^e}` for FRI/DEEP randomness | M31→QM31 (deg-4, `~2^124`); BabyBear/KoalaBear quartic/quintic; Goldilocks quadratic (`~2^128`); ethSTARK `𝔽_{p^2}`/`𝔽_{p^3}` [VERIFIED at source] | Governs the commit term / `log₂|K|` cap (A.1), **not** `Λ_max`. "Small base + big extension is a strictly good trade for the list object" (`anchored_ladder_field_design.md` §(i)) — this note pins *why*: the list lives on the base, the cap on the extension. |
| **encoding / rejection sampling** | canonical byte encoding, uniform field sampling from RO output | all; 31-bit trivial, Goldilocks needs care near `p` | Not a campaign object; noted for completeness. Grinding (`ζ` bits, ethSTARK `ζ=20`) is additive and orthogonal to the list-size question — it does not interact with `Λ_max`. |

### A.5 THE ADDITIVE ALTERNATIVE (Binius / binary towers) — and the campaign's sharpest transferable insight

**What it is** [VERIFIED at source: binius.xyz blueprint + secbit notes]. Binary tower
fields `𝔽_{2^{2^k}}` have **no multiplicative 2-power subgroup** (Lagrange: `|𝔽^×|=2^{2^k}−1`
is odd), so multiplicative FFT is impossible. Instead one uses the **additive NTT** over an
`𝔽_2`-linear **subspace** `V_k`, with the domain defined by **subspace vanishing
polynomials**:

> [VERIFIED at source] `s_k(X) = ∏_{θ∈V_k}(X−θ)`. Because `char=2` (Freshman's dream),
> `s_k` is **𝔽_2-linear**: `s_k(x+y)=s_k(x)+s_k(y)`, and it is sparse — only `X^{2^i}`
> monomials, `L(X)=Σ c_i X^{2^i}`. The recursion `V_k=V_{k−1}∪(β_{k−1}+V_{k−1})`,
> `s_k(X)=s_{k−1}(X)·s_{k−1}(X+β_{k−1})` gives the FFT-like halving.

**The campaign relation — stated precisely, without overclaiming.** The corpus's
`condenser_lower_bound_verdict.md` established [VERIFIED at source] that the **only** known
worst-case construction of a super-polynomial RS list at `ℓ=1` is **BKR (subspace
polynomials)**, and that it is **additive**: the bad word is the evaluation of a subspace
polynomial `P_L(X)=∏_{ℓ∈L}(X−ℓ)`, `L` an `𝔽_q`-linear subspace, on the *whole field*. The
Binius evaluation domain is defined by *exactly these objects* — `s_k` above **is** a BKR
subspace polynomial. So:

> **The asymmetry [DERIV, load-bearing].** Additive-domain proof systems evaluate over the
> `𝔽_2`-linear-subspace structure that *hosts the only known worst-case RS list-size
> blow-up machinery*; multiplicative smooth domains `μ_n` provably host only the **fully
> classified condensate** — the BKR mechanism transported to `μ_n` produces exactly the
> block-full binomials `X^{d₀}−c` = `Λ₀=O(1)`, not a super-polynomial list
> (`condenser_lower_bound_verdict.md` §2). On `μ_n` the additive rigidity BKR needs is
> *absent* (Frobenius trivial once `n∣p−1`).

**What this does and does NOT imply** (guard-railed):

- It does **NOT** say Binius/FRI-Binius is insecure. Their *codes and domains differ* from
  RS-on-`μ_n`: the subspace polynomial there is the *basis/domain* generator, used honestly
  by the prover, not an adversarial received word; and binary-field FRI has its own
  soundness analysis. The BKR bad word is a *list-decoding* lower bound for RS on a whole
  additive field at `ρ→0`, a different object from a deployed additive-NTT PCS at constant
  rate.
- It **DOES** record a real structural asymmetry worth flagging to designers: on the
  multiplicative side the campaign can *prove* (not conjecture) that the worst-case list is
  the classified condensate in a strip of the past-Johnson window; the analogous
  worst-case classification on additive-subspace domains is **not** available, and the one
  place the literature *does* exhibit a worst-case blow-up (BKR) lives on additive-subspace
  structure. A past-Johnson list bound on an additive-domain code cannot borrow the
  campaign's rigidity proof — it would need its own, and the known lower-bound construction
  is *native* to that geometry. **Net: the campaign's proved-list-size result is a
  multiplicative-domain phenomenon; do not assume it transfers to Binius-style additive
  domains.**

---

## PART B — per-paper source summaries

### B.i The Small-Field Turn survey — eprint 2026/1371 [VERIFIED at source: abstract + search; full PDF Cloudflare-blocked]

Systematization of finite-field choice in modern SNARKs/STARKs. Documents the migration
off 256-bit pairing scalar fields onto small fields: 64-bit Goldilocks, 31-bit BabyBear/
KoalaBear, M31, and binary towers (Binius). Organizes selection by **machine-word fit,
two-adicity, reduction cost, and S-box automorphism structure**, realized in Plonky2/3,
Stwo, Binius. Confirms verbatim: BabyBear `= 2^31−2^27+1 = 15·2^27+1`; KoalaBear
`= 2^31−2^24+1 = 127·2^24+1`, "at the cost of a slightly lower two-adicity of 24, allows a
smaller choice of `d` for arithmetic hash functions." **Campaign relation:** the survey's
four organizing axes are Part A's axes A.2–A.4; it does *not* carry a proved-past-Johnson
soundness axis — that is the campaign's addition (A.1). *Caveat: I read the abstract and
search extracts, not the full PDF; the four-axis framing and the two primes are the
verified content.*

### B.ii Circle STARKs — Haböck–Levit–Papini, eprint 2024/278 [VERIFIED at source: abstract only]

Abstract [VERIFIED at source]: a STARK over the Mersenne prime `p=2^31−1` (advertised in
eprint 2023/824), via "a simpler construction in the lines of ECFFT over the circle curve
`x²+y²=1`"; "when `p+1` is divisible by a large power of 2, this construction is as
efficient as traditional STARKs and ECFFT." **Mechanism [RECALLED, corpus + general
knowledge]:** M31 has `v₂(p−1)=1` so no multiplicative FFT domain; the FFT domain is a
`2^k`-subgroup of the order-`(p+1)` circle group, with a squaring/`π` projection giving the
halving map; challenges live in QM31 (degree-4, `~2^124`). **Campaign relation
[VERIFIED at source, own note]:** `circle_domain_frobenius.md` supplies the security verdict
the design literature omits — the circle's nontrivial Frobenius is inert for rational `δ`,
effective gap `γ/2`, condensate squared; circle is neutral-to-worse on list size, not
better. *Caveat: the circle-mechanism details are RECALLED; only the abstract was fetched.*

### B.iii Binius (2023/1784) and FRI-Binius (2024/504) [VERIFIED at source: binius.xyz blueprint + secbit notes; eprint abstracts only]

Binius: succinct arguments over towers of binary fields, operating directly on
`𝔽_2`/`𝔽_{2^{2^k}}`, with tower arithmetic, small-field polynomial commitments, and
HyperPlonk-style checks. FRI-Binius: a binary-field FRI folding using **flattened (LCH)
polynomials, subspace vanishing polynomials + additive NTT, algebraic basis packing, and
ring-switching sumcheck**; the headline claim is a `2^32`-coefficient opening at **3.5 MiB
vs 11.5 MiB** for the original PCS [VERIFIED at source: Irreducible post]. The
subspace-polynomial construction (`s_k(X)=∏_{θ∈V_k}(X−θ)`, `𝔽_2`-linear, sparse) is the
domain generator [VERIFIED at source: blueprint + secbit]. **Campaign relation:** see A.5
— these subspace polynomials are the BKR objects; the campaign's proved list classification
is multiplicative-domain-specific and does not transfer. *Caveat: the eprint PDFs were
Cloudflare-blocked; the construction is verified from the binius.xyz blueprint and secbit
notes, both faithful secondary renderings, plus the eprint abstracts.*

### B.iv ethSTARK Documentation v1.2 — eprint 2021/582 [VERIFIED at source: full pdftotext read]

The exact conjecture deployed systems inherited. **Base field `p = 2^61 + 20·2^32 + 1`**
(`log₂p ≥ 61`, *not* Goldilocks — the older StarkWare 62-bit field); extension `𝔽_{p^2}`
or `𝔽_{p^3}`. §5.9 defines the **IOP toy problem**: prover commits `f:D→𝔽`, verifier
samples `α`, sets `g(x)=(f(x)−α)/x`, runs FRI on `g` vs `RS[𝔽,D,ρ]`. **Conjecture 1**
(verbatim gist): attacks on the toy problem line up with attacks on real IOP instances.
**State-of-the-art attack (verbatim):** commit `f≡1`; with prob `1/|𝔽|` hit `α=f(0)`;
else interpolate on a `ρ`-fraction subset `S⊆D` and run the honest FRI prover on `P_S` —
"the resulting acceptance probability … is `ρ^t`: the probability that all queries fall in
`S`. … the attack succeeds with probability `1/|𝔽| + ρ^t` and **this is our conjectured
security level.**" Parameter formula (Eq. 19): `λ ≥ min{ζ + R·s, log₂|K|} − 1`,
`R=log₂(1/ρ)`, `s` = FRI queries, `ζ` = grinding.

> **The inherited assumption, pinned [VERIFIED at source].** `ρ^t` per-`t`-query acceptance
> ⟺ **per-query error `ρ` ⟺ soundness at the list-decoding CAPACITY radius `δ=1−ρ`** (not
> Johnson, which gives `√ρ` per query, `ρ^{t/2}`). So ethSTARK's *conjectured* mode assumes
> the list stays trivial **up to capacity** — precisely the regime **refuted 2025–26**
> (Crites–Stewart 2025/2046, KKH 2026/782, Diamond–Gruen 2025/2010). ethSTARK does carry a
> separate *provable* formula (Eq. 20, with a `ρ^{3/2}`-type `ε_FRI`) — the Johnson-side
> fallback. **Campaign relation:** this is the corpus's conjecture-drift catalogue in its
> original source — the `ρ^t` line is the ancestor of BCIKS Thm 8.4 / DEEP-FRI 2.3 / WHIR
> 4.12 that systems cited while the up-to-capacity conjecture was being refuted. The
> campaign's `Λ_max=Λ₀` strip is the *proved* content that legitimately survives, but only
> on `(γ*,γ_J)` below capacity — it converts part of the conjectured `ρ^t` mode into a
> proved past-Johnson mode, at the cost of not reaching capacity.

### B.v Plonky3 field implementations (Monty31 / BabyBear / KoalaBear) [VERIFIED at source: Plonky3 small-fields writeup; S-box gcd MEASURED by me]

31-bit primes chosen for 32-bit SIMD widening-multiply support and to **avoid SIMD-add
overflow** (why 31-bit, not 32-bit). **Monty31**: Montgomery form for BabyBear/KoalaBear;
**Mersenne shift-add** for M31 (`2^31≡1` ⇒ lower latency, higher throughput). Their AVX-2
throughput [VERIFIED at source]: mul M31 2.0 ele/cyc vs Monty31 1.71; Poseidon2 width-16
M31 0.71µs / KoalaBear 0.78µs / BabyBear 1.0µs. **S-box:** KoalaBear introduced because
`x³` is a permutation there (`gcd(3,p−1)=1`) but not for BabyBear (`3∣p−1`, forced to
`x⁷`), "roughly 50% smaller" arithmetic-hash traces. **Campaign relation:** confirms A.2/
A.4; the KoalaBear 2-adicity sacrifice (27→24) is orthogonal to `γ*` (both empty
past-Johnson at 31 bits) — a pure hash win with no proved-coverage cost. My independent
gcd computation [MEASURED]: BabyBear x⁷, KoalaBear x³, M31 x⁵, Goldilocks x⁷.

### B.vi STIR (2024/390) and WHIR (2024/1586) [RECALLED — PDFs not fetched this session]

[RECALLED, general knowledge + `ethereum_fri_pcs.md` scope] STIR (Arnon–Chiesa–Fenzi–Yogev)
lowers FRI query complexity by iteratively *reducing the rate* between rounds, so a fixed
security level needs fewer queries; WHIR is a super-fast IOPP for constrained/multilinear
RS. **Both are parameterized by the list-size / proximity-gap assumption at the chosen
radius** — dialing the radius toward capacity trades query count for a stronger (and, past
Johnson, conjectural) list-size assumption. **Campaign relation:** these are exactly the
protocols where a *proved* past-Johnson `Λ_max=Λ₀` (the covered Goldilocks strip) would let
the radius move without invoking a refuted-family conjecture — the same 26-query /
15.5-bit-at-n=2^20 gain of `deployed_field_design_and_ledger.md` §4.1, conditional on the
list→proximity-gap transfer. *I could not fetch the STIR/WHIR PDFs (Cloudflare); the exact
radius/list-consumption clauses are RECALLED, not verified this session.*

---

## Ledger of claims

| claim | tag |
|---|---|
| six desiderata axes; each assigned to base vs extension per the lever decomposition | [DERIV] |
| ethSTARK Conjecture 1 + `ρ^t` = capacity-mode soundness; base `p=2^61+20·2^32+1`, ext `𝔽_{p^2}/𝔽_{p^3}`; `λ≥min{ζ+Rs, log₂\|K\|}−1` | [VERIFIED at source: 2021/582 full read] |
| Binius subspace polynomial `s_k=∏(X−θ)` is `𝔽_2`-linear, sparse, = BKR domain generator | [VERIFIED at source: binius.xyz + secbit] |
| additive domains host the known worst-case (BKR) list-blowup; `μ_n` provably hosts only the condensate | [VERIFIED at source (BKR additive) + DERIV (asymmetry)] |
| S-box exponents BabyBear x⁷ / KoalaBear x³ / M31 x⁵ / Goldilocks x⁷; KoalaBear driven by x³ | [MEASURED (gcd) + VERIFIED at source (rationale)] |
| AVX-2 throughput mul M31 2.0 / Monty31 1.71 ele/cyc; Poseidon2 0.71/0.78/1.0 µs | [VERIFIED at source: Plonky3 writeup, their measurement] |
| circle: Frobenius inert, effective gap γ/2, condensate squared | [VERIFIED at source: own note circle_domain_frobenius.md] |
| Circle STARK / Small-Field Turn mechanism details beyond abstract | [RECALLED / abstract-only, flagged] |
| STIR/WHIR radius↔list-assumption consumption | [RECALLED — not fetched] |

## Corrections this session's sources force on the prior field-design note

`deployed_field_design_and_ledger.md` stands; three **refinements**, no reversals:

1. **ethSTARK's base field is the 61-bit `2^61+20·2^32+1`, not Goldilocks** [VERIFIED at
   source]. The prior note's deployed-field table (Goldilocks for Miden/Plonky2) is correct
   for those systems, but ethSTARK/StarkWare's documented field is a *distinct* 61-bit
   prime — worth recording so "deployed 64-bit = Goldilocks" is not over-read.
2. **The prior note's "deployed systems assume up-to-capacity" is now pinned to the exact
   conjecture** (ethSTARK `ρ^t`, §B.iv) rather than asserted — strengthens, does not change,
   the Q1/Q2 framing.
3. **Prover-cost multipliers (~4×/~16×) now have anchoring measurements** (Monty31 1.71 vs
   M31 2.0 ele/cyc; Poseidon2 0.71→1.0 µs across 31-bit fields) — the 64→128-bit
   extrapolation remains an order-of-magnitude [DERIV], but the 31-bit baseline is now
   [VERIFIED at source]. A real 128-bit Plonky3 benchmark is still the followup to sharpen
   candidate (c′).
