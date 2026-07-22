# The information-theoretic lens for FRI and STARKs: what a proof system IS, and why IT delimits but cannot decide its soundness

*2026-07-22, deployment-facing analyst. Tag: **ledger**. A synthesis, for the FRI/STARK
audience, of the corpus's information-theory lens. Grounded in and extending (not
re-deriving): `INFORMATION_THEORY_LENS.md` (the min-entropy-chain-rule [THM]),
`THE_FORMULA.md` (the two-term formula and its field/domain attribution),
`LOSSLESS_CONDENSER_LENS.md` + `GUV_technique_dissected.md` (RS-as-condenser, Kahale),
`CHALLENGES_IN_IT_TERMS.md` (LIST=seedless condensing, MCA=seeded extraction),
`condenser_lower_bound_verdict.md` (the impossibility is UNPOSED; BKR is additive),
`ENTROPY_EXPLAINED.md`/`ENTROPY_ROUND2_CORRECTIONS.md`, and my own
`deployed_field_design_and_ledger.md` (the base-vs-extension lever; the ethSTARK λ split)
and `ca_transfer_covered_cells.md`. New content flagged: the deployment/converse framing
(§1,§4), the Kolmogorov reading (§3.3, checked absent from the corpus — [DERIV/lens]), the
crypto reading (§5). Corpus discipline: 22+ corrections; every claim tagged; repo-established
results distinguished from new synthesis; [VERIFIED at source] only for fetched papers. No
existing file modified; no commit.*

---

## 0. The one-sentence thesis

> **Information theory names every boundary of FRI's soundness problem and provably cannot
> name its interior** — so the security of deployed FRI past Johnson is an *arithmetic* fact
> about the domain `μ_n`, not an *information-theoretic* fact about code parameters, and every
> IT-only security argument (MDS/MacWilliams counting, entropy budgets) is provably blind to
> the thing that decides it.

Everything below is that sentence, unpacked for a proof-system designer.

---

## 1. What is FRI / a STARK, information-theoretically?

A cheating prover is an **adversarial source**. It commits to a word `f: μ_n → 𝔽` that is
*not* a low-degree codeword and tries to hide that fact. Its freedom — the entropy it is
trying to smuggle past the verifier — is the number of ways to place its agreement with the
code: `log₂ C(n,m) = nH(μ)` bits, where `m = (1−δ)n` is the agreement (`ENTROPY_EXPLAINED.md`).

The verifier's low-degree test is a **noisy channel of bounded capacity**. The syndrome
`E_w: M ↦ (p_1,…,p_w)` records `w = γn` power sums, each an element of `𝔽`, so its capacity to
*distinguish* configurations is `w·log₂p = γn·log₂p` bits. The worst-case list size is the
equivocation of this channel:

```
    log₂ Λ_max  ≈  max( nH(μ) − γn·log₂p ,  H(μ)/(2γ) )       [THE_FORMULA.md]
                =  max( source entropy − channel capacity ,  invisible entropy ).
```

**The two terms are the two ways a proof system leaks** — and they are exactly the corpus's
two boundaries:

- **Term 1, capacity failure (`γ_sat = H/log₂p`).** The source has more entropy than the
  channel can record; collisions are forced by pigeonhole. **Extensive in `n`**, and set by
  the **field** `p`. This is the *field-limited* regime — **31-bit fields (BabyBear/KoalaBear/
  M31) live here** (`p < n²` ⟹ `γ_sat` binds).
- **Term 2, blindness failure (`γ_c = H/(2γ)`, the KKH boundary).** The channel has ample
  capacity but is *structurally blind in identified directions* — a full `μ_{d₀}`-coset has
  `p_j = 0` for every `j ≤ w`, so the block-fill pattern is invisible at any `p`. **Intensive**
  (no `n`), set by the **domain** size. This is the *domain-limited* regime — **Goldilocks
  (64-bit, `p > n²`) lives here.**

> **The field-limited / domain-limited split of `deployed_field_design_and_ledger.md` is
> literally the two branches of the max.** Which branch binds is which leak dominates.

**Queries are channel uses.** Each FRI query is one more independent test; `t` queries give
soundness error `Λ_max·(1−δ)^t`, so **security bits `λ = t·log₂(1/(1−δ)) − log₂Λ_max`** is a
**hypothesis-testing converse**: the number of channel uses needed to reject the null
(prover is cheating) at confidence `2^{−λ}`, *minus* the adversary's residual entropy
`log₂Λ_max` (`FRI_TRANSFER.md` §1). This is why `Λ_max` is subtracted bit-for-bit — it is the
prior entropy the adversary retains before the channel even runs.

**The base-vs-extension lever, read as source-vs-channel.** The two field sizes in a deployed
STARK own the two IT objects (`deployed_field_design_and_ledger.md` §1; ethSTARK
`λ ≥ min{ζ+R·s, log₂|K|}` [VERIFIED at source, 2021/582]):

| deployed quantity | IT role | governed by |
|---|---|---|
| constraint capacity `w·log₂p`, `Λ_max`, the whole rigidity phase | the **source/condenser** problem (arithmetic) | **base `p`** |
| union-bound term `n/|𝔽_e|`, the `log₂|K|` cap | the **channel noise floor** (pure IT) | **extension `p^f`** |

So IT-wise: *the extension sets a channel noise floor you can lower for free (bigger `|𝔽_e|`);
the base sets the source-condensing problem, which is arithmetic and — §2 — IT cannot decide.*

---

## 2. THE FUNDAMENTAL POINT: information theory delimits but cannot decide

This is the corpus's deepest IT finding, and it is a **theorem**, not a slogan.

**The boundaries are IT statements.** Saturation `γ_sat`, condensate/KKH `γ_c`, and capacity
`1−ρ` are each *one term of the formula crossing threshold* (`THE_FORMULA.md` §3) — each a
computation, each provable. IT names all three cleanly.

**The interior is provably NOT an IT statement.** The general-purpose IT tool is the
min-entropy chain rule `H_∞(M|Z) ≥ H_∞(M) − log|supp Z| = log₂C(n,m) − w·log₂p`, which gives
exactly `Λ_max ≥ A` — the trivial saturation bound, and a **lower** bound
(`INFORMATION_THEORY_LENS.md` §2):

> **[THM, repo] No inequality in the information profile `(H(M), |supp Z|, H(Z))` gives an
> *upper* bound on `Λ_max`.** An upper bound requires excluding concentration, but the chain
> rule is *tight for concentrated maps* (a map sending everything to one syndrome satisfies it).
> So any upper bound must consume the **arithmetic** of `E_w`, not its information profile.

The entropy method (Shearer/Han) fares no better: applied to the constant-weight-code form it
sees **only the distance property**, and distance-only bounds cap **exactly at Johnson** (the
repo's `GV = Johnson` identity) (`INFORMATION_THEORY_LENS.md` §3). Same shape as
MacWilliams-blindness: *a functional that cannot see the evaluation set cannot answer a
question whose answer depends on it.*

**Consequence for STARKs, stated plainly.**

> The soundness of deployed FRI **past Johnson** is an **arithmetic fact about `μ_n`**, not an
> information-theoretic fact about `(n, k, ρ, δ)`. Two codes with identical rate, length, and
> distance — one on a smooth `μ_n`, one on a random domain — have *different* list sizes past
> Johnson (random reaches capacity, smooth does not; `lines_above_johnson.md` App. B). No
> IT-only argument can distinguish them, because IT sees only the shared `(n,k,δ)` profile.

This is why **every IT-plausible security extrapolation failed.** The refuted up-to-capacity
conjectures (BCIKS 8.4, DEEP-FRI 2.3, WHIR 4.12; ethSTARK's `ρ^t` [VERIFIED at source]) were
exactly the *information-theoretic* guess — "there is enough channel capacity, so the list
must be small up to `1−ρ`." That guess is IT-plausible and **arithmetically false**
(Crites–Stewart / KKH / Diamond–Gruen). The conjecture-drift catalogue is a catalogue of *IT
intuition overruling arithmetic*. The lesson for designers: **do not price soundness from an
entropy budget; the budget is blind in the exact regime you are pricing.**

---

## 3. The compressor / condenser reading

### 3.1 RS is a condenser, and deployed soundness bets it is lossless [repo-established + VERIFIED at source]

`(R) ⟺ the RS syndrome map is a good lossless condenser ⟺ near-optimal vertex expansion of the
syndrome graph` (`LOSSLESS_CONDENSER_LENS.md`, exact correspondence). FRI's fold challenge `β`
is the condenser **seed** (`O(log n)` bits, mixes the visible/invisible sectors). GUV
[VERIFIED at source, TR06-134] prove RS gives a **lossy** condenser (retains `1−α` of
min-entropy); the **lossless** case has only been reached with Parvaresh–Vardy codes, via the
polynomial method (interpolation + root-finding). So:

> **Deploying FRI past Johnson = betting the RS condenser is lossless up to `poly` — a
> statement open in the pseudorandomness literature too, and (`condenser_lower_bound_verdict.md`)
> for which no impossibility has even been *posed* on smooth multiplicative domains.**

Kahale's `d/2` spectral barrier is the same wall as the repo's ℓ² exclusion: spectral methods
provably cannot certify lossless expansion. The bridge object is **zero-error list recovery** —
LIST = *seedless* lossless condensing (worst-case, no bad set), MCA = *seeded* extraction
(average, `ε*` bad seeds allowed); `LIST ⟹ MCA not conversely` because lossless condensing is
zero-error extraction (`CHALLENGES_IN_IT_TERMS.md`). My `ca_transfer_covered_cells.md` is
exactly this bridge run in a covered cell.

### 3.2 The additive-domain contrast [from my desiderata note + condenser verdict]

The **only** worst-case super-polynomial RS list construction (BKR subspace polynomials) is
**additive** — it lives on `𝔽_2`-linear subspaces (`condenser_lower_bound_verdict.md`
[VERIFIED at source]). Binius/FRI-Binius evaluate over *exactly* that structure (subspace
vanishing polynomials = the additive-NTT domain; `field_property_desiderata.md` A.5). So the
condenser question has opposite shape on the two domain families: **multiplicative `μ_n`
provably hosts only the classified condensate (BKR ⟶ block-full binomials = `Λ₀`), while
additive domains host the known bad-configuration machinery.** A designer reading soundness as
condensing should know the geometry that makes the FFT cheap (additive subspaces vs
multiplicative subgroups) is also the geometry that decides whether the known list-blowup
construction is native to your domain.

### 3.3 The Kolmogorov / incompressibility reading [DERIV / lens — NEW; checked absent from corpus]

*(grep of `notes/` for Kolmogorov/incompressible returns nothing load-bearing; added here
carefully, tagged as a lens, not a theorem.)*

The condensate is the **low-description-complexity** stratum of configuration space: a
`μ_{d₀}`-coset union is specified by *which of `B` blocks are full* — `O(B·log n) = O(log n/γ)`
bits, a **short program**. The block-free "gas" configurations are, by construction, the ones
with **no** such short description — the **incompressible** `m`-subsets. In this reading:

> **[DERIV/lens] `(R★) ⟺ "incompressible configurations do not collide beyond chance"** — an
> *incompressibility* statement. The condensate collisions are forced (short programs coincide
> for structural reasons); the open question is whether the *incompressible* configurations, which
> have no structural reason to coincide, collide only at the rate a random map would.

This is why the **counting-generic diagnosis keeps returning the random model** (`SESSION_
CLOSURES.md` §4, cited across the corpus): an incompressible object is, by the fundamental
theorem of Kolmogorov complexity, statistically indistinguishable from random with respect to
any *computable* test — and a syndrome collision test *is* computable. So "the gas matches its
random model to a percent" is the expected signature of an incompressibility statement, not a
coincidence. It also re-explains §2 sharply: an incompressibility statement is a property of
*individual* strings (the specific arithmetic of `μ_n`), which is precisely the kind of
statement a *distributional* tool (information theory, which sees only `H`) provably cannot
capture — Kolmogorov vs Shannon is the individual-vs-average distinction, and the residue lives
on the individual side. **Caveat (analogy discipline):** this is a *reading*, not a reduction —
`μ_n`-configurations are finite objects, so "incompressible" means "no `O(log n)`-bit description
in the coset language", a concrete finite statement, not literal Kolmogorov complexity. It
earns its place by *predicting* the counting-generic phenomenology, not by supplying a technique
(it inherits §2's barrier: incompressibility is not decidable by entropy).

---

## 4. What IT CAN prove for FRI/STARKs: the converse side (floor meets ceiling)

IT is powerless on the *upper* bound (§2) but sharp on the *converse* — the **floor** of proof
size / query count. These are the Shannon-style lower bounds, and they are genuinely IT-shaped:

| converse | statement | what it floors |
|---|---|---|
| **AGL23/BDG24 alphabet bound** | `O(1)` lists force field size `≥ 2^{Θ(1/γ)}` — `exp(1/γ)` is the *forced shape* | the minimum field to condense at gap `γ` (`audit_norm_per_rung_PROMOTED.md` §3, necessity direction) |
| **BCIKS/TR25-169 Thm 1.9** | proximity gaps stop at the list-decoding radius (gaps-beyond-Johnson ⟹ list-bounds-beyond-Johnson) | ties the two challenges; the *necessary* direction |
| **KKH26 / 680 Thm 4.17** [VERIFIED at source] | `ε_ca(C, 1−ρ−Θ(1/log n)) ≥ n^c/|𝔽|` on prime fields + smooth domains | the reserve: distance from capacity **must** be `Ω(1/log n)` |
| **680 Thm 4.9/4.19** [VERIFIED at source] | CA error `≥ Ω(n²/|𝔽|)` at Johnson; `≤ O(n/|𝔽|)` just below | the `n/|𝔽|` channel floor (my `ca_transfer_probe.py` measured exactly this) |

**Where floor and ceiling meet.** The AGL23 necessity forces `Ω(1/γ)` bits of field; the
campaign's norm-per-rung [THM] supplies `(1/(2γ))(1+log₂K)` bits of *sufficiency*
(`audit_norm_per_rung_PROMOTED.md`). **In the covered strip `(γ*, γ_J)` the Shannon floor and
the arithmetic ceiling meet up to constants** — the necessity says you need `exp(Θ(1/γ))` field,
the theorem says that much suffices, and there `Λ_max = Λ₀` is both the proved ceiling and (via
KKH's own construction realizing `Λ₀` from below, `audit …` §3) the matching floor. **This is
the campaign's clean IT contribution: it closes the floor-to-ceiling gap in a strip.**

**Where they do NOT meet.** In the entropy core of the m-lens (`γ` toward `1/log n`), the floor
(`Ω(1/γ)` bits) and the sufficiency (`(1/(2γ))(1+log₂n)` bits) differ by **exactly one factor
`log n`** (`gas_death_capacity_law.md`: the ratio `(1+log₂n)/(2H) ≈ 3` at measured scale). That
factor `log n` is the residue — the distance between what Shannon converses *force* and what the
arithmetic ceiling *proves*, and it is provably not closable by per-pair arguments
(`exponent_race.md`). **For a designer: the floor and ceiling coincide precisely in the strip my
ledger note exploits, and diverge by `log n` in the core — which is why the core stays
conjectural.**

---

## 5. The cryptographic reading

**Extraction/condensing *is* the crypto-pseudorandomness toolkit**, so the residue sits in a
crypto-native frame: `Λ_max` is the adversary's residual min-entropy, folding is a universal
hash, `β` is the seed, and "sound past Johnson" = "this deterministic condenser is lossless."
The **ROOT** (`THE_ROOT.md`: `n | p−1` ⟹ Frobenius trivial ⟹ the rank-`φ(n)` char-0 rigidity
collapses to rank-1 mod `p`) is, in crypto terms, the statement that **the structured seed/domain
that buys efficiency also destroys the generic extraction guarantee** — a random domain condenses
to capacity (extraction works generically), a smooth domain does not (the structure creates a
low-complexity bad set the extractor must dodge).

**Ring-LWE analogy — applied with the corpus's analogy discipline.** The parallel is genuine at
the level of the *design question*, not the mechanism:

> Ring-LWE trades unstructured LWE for **cyclotomic-ring structure** to get quasi-linear
> efficiency, and its central security question is whether that algebraic structure weakens the
> worst-case hardness. STARK-on-`μ_n` trades a random evaluation domain for **smooth-subgroup
> structure** to get the FFT/FRI butterfly, and its central security question (the prize) is
> whether that structure weakens the list bound.

The shared shape is real: *structure-for-efficiency, and the security cost of that structure is
the open problem.* But the mechanisms differ (Ring-LWE hardness routes through ideal lattices and
worst-case-to-average reductions; the STARK question is combinatorial list decoding), so per the
corpus's analogy discipline this is **vocabulary-and-question-level, not a technical
correspondence** — useful for framing to a crypto audience ("this is your structure-vs-hardness
trade, on the coding side"), not for transporting a theorem. Recorded at that strength and no
stronger. The one transportable moral: in *both* settings the community's instinct was that
structure is free, and in *both* the honest status is "open, and the naive up-to-capacity /
worst-case-equals-average extrapolation is exactly the thing that has to be proved, not assumed."

---

## 6. The three sharpest takeaways for FRI/STARK designers

1. **Do not price soundness from an entropy budget.** IT is provably blind in the exact regime
   (past Johnson) you are pricing — the min-entropy chain rule returns only the trivial
   saturation bound, tight for concentrated maps [THM]. The refuted capacity conjectures were
   IT-plausible extrapolations; the truth is arithmetic. Price from the proved list bound
   (`Λ_max=Λ₀` in the covered strip) or from Johnson, never from "there's enough field."

2. **Two field sizes own two IT objects — tune them separately.** The **extension** sets a
   channel noise floor `n/|𝔽_e|` you can lower for free; the **base** sets the source-condensing
   problem, which is arithmetic and undecidable by IT. "Make the extension bigger" and "make the
   base bigger" are not substitutes: only the base moves `Λ_max` and the proved-past-Johnson
   strip.

3. **The Shannon floor and the arithmetic ceiling meet only in a strip.** In the covered strip
   `(γ*, γ_J)` the necessity (`exp(1/γ)` field forced) and the campaign's sufficiency coincide —
   there soundness is *proved*, not conjectured (`ca_transfer_covered_cells.md` reduces the
   remaining protocol gap to one named lemma). In the entropy core they diverge by a factor
   `log n` — which is exactly the conjectural territory. Deploy in the strip where they meet.

## 7. Ledger

| claim | tag |
|---|---|
| STARK = adversarial source (nH(μ) bits) vs bounded channel (w·log₂p), queries = channel uses, λ = hypothesis-testing converse | [DERIV, synthesis of THE_FORMULA + FRI_TRANSFER] |
| field-limited/domain-limited = the two branches of the max; base/extension = source/channel | [DERIV, extends THE_FORMULA + my lever note] |
| min-entropy chain rule gives only trivial `Λ_max ≥ A`; no info-profile upper bound; tight for concentrated maps | [THM, repo INFORMATION_THEORY_LENS] |
| past-Johnson soundness is arithmetic, not IT; IT-only args provably blind; refuted conjectures were IT extrapolations | [DERIV from the THM + conjecture-drift catalogue] |
| RS = condenser; deployed soundness = betting it is lossless; GUV lossy/PV lossless; impossibility unposed | [repo + VERIFIED at source: TR06-134, condenser verdict] |
| additive (BKR/Binius) vs multiplicative (classified condensate) contrast | [VERIFIED at source (BKR additive) + DERIV] |
| Kolmogorov/incompressibility reading; predicts counting-generic; not a technique | [DERIV/lens — NEW, checked absent] |
| converse floors (AGL23, BCIKS 1.9, KKH/4.17, 4.9/4.19) are IT-shaped; floor meets ceiling in the covered strip, diverges by log n in the core | [VERIFIED at source (680 thms) + DERIV] |
| crypto reading: ROOT = structure-breaks-extraction; Ring-LWE analogy at question-level only | [DERIV + analogy discipline] |

## 8. Caveats and followups

- **The Kolmogorov reading is a lens, not a theorem** (§3.3): it inherits the §2 barrier and
  supplies no technique; its value is predicting the counting-generic phenomenology. Flagged
  as [DERIV/lens] per corpus discipline; do not cite it as a result.
- **The Ring-LWE analogy is question-level only** (§5) — vocabulary and design-question parallel,
  not a technical reduction; do not transport hardness results across it.
- **The converse "floor meets ceiling in the strip" is up to constants** — the AGL23 necessity's
  `α`-dependence is untracked (`audit_norm_per_rung_PROMOTED.md` §6), so "meet" is order-of-shape,
  not a matched constant.
- **Not touched (other agents):** SOS/SDP, PTE height bounds, gcd/subspace triage.
