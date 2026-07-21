# Diamond–Gruen (ePrint 2025/2010): the capacity conjecture is FALSE

> **⚠ SUPERSEDED by `diamond_gruen_verified.md` (read at source).** Two claims below are
> corrected there: (a) "evaluation domains unverified" — they are **all domains**, via the
> **MDS property only**, hence domain-blind (MacWilliams blindness); (b) "our regime is the
> salvage" — only half right: their Conj. 5.1 requires `η` bounded below too, and `η = γ`, so it
> covers only the **constant-`γ` (easy) end** of our window. **(R) is strictly stronger than
> their salvaged conjecture.** Also: their counterexample needs `k, h = o(√n)`, i.e. `ρ` and `γ`
> both `o(n^{−1/2})` — a far larger separation than "rate → 0".

*2026-07-21. Assessment of *On the Distribution of the Distances of Random Words*, Benjamin E.
Diamond & Angus Gruen (Zero Latency Labs), ePrint 2025/2010 (rev. 2026-02-13). **The BCIKS
capacity conjecture is disproved.** The counterexample families have `ρ → 0`, and the authors
explicitly propose restricting the conjecture to **rates bounded below by a positive constant** —
which is exactly our regime. Assessment based on the **abstract only**; the PDF returns 403 and
the parameter details are unverified.*

---

## 1. What is proved (abstract, verbatim)

> "For each positive integer `c*`, we construct an infinite sequence of Reed–Solomon codes
> `C ⊂ 𝔽_q^n`, together with ball radii `z`, for which the proportion of `𝔽_q^n` collectively
> covered by the radius-`z` Hamming balls decays asymptotically more slowly than `n^{c*}/q` does.
> … **Our result proves that the capacity conjecture of Ben-Sasson, Carmon, Ishai, Kopparty and
> Saraf (J. ACM '23) is false.** Our code families' relative rates converge to 0 and their
> relative radii converge to 1. We suggest avenues by the means of which the capacity conjecture
> might be resuscitated; roughly, **we suggest that that conjecture be restricted to the case of
> families whose relative rates are bounded from below by a positive constant.** Our work shows
> that many deployed SNARKs may be less secure than they were formerly—optimistically—assumed to
> be."

## 2. Does it touch us? No — and the authors say so themselves

**Three independent reasons.**

1. **Rate.** Their families have `ρ → 0`. Ours is **constant**: `ρ = 1/2, 1/4, 1/8` (the deployed
   blowups). Their counterexample lives in a regime we never occupy.
2. **The authors' own proposed restriction is our setting.** They suggest the conjecture be
   restricted to *"families whose relative rates are bounded from below by a positive constant."*
   That is precisely constant-rate, precisely where (R) lives. **Our question is the salvaged
   conjecture**, not the refuted one.
3. **Different quantity.** Their object is *ball coverage* — what proportion of `𝔽_q^n` is within
   radius `z` of the code — which is the **proximity-gap side**. (R) is the **list-size side**
   (how many codewords near one word). TR25-169 Thm 1.9 relates them in one direction only
   (*gaps beyond Johnson ⟹ list bounds beyond Johnson*), so a **gap failure does not imply a list
   failure**. The implication runs the wrong way to threaten us.

## 3. What it changes: the stakes, not the status

- **(R) is now the live form of the conjecture.** The unrestricted capacity conjecture is dead.
  The version the field will carry forward is the constant-rate one — and at constant rate, on
  smooth domains, the worst-case list size is exactly our open problem. Our regime went from "the
  interesting case" to "the only case left standing."
- **It corroborates the security-bits picture.** Their closing line — *"many deployed SNARKs may
  be less secure than they were formerly optimistically assumed to be"* — is the same message as
  `security_bits_ledger.md` and `FRI_TRANSFER.md` §5, arrived at independently: deployments that
  assumed up-to-capacity soundness were assuming something now known false in general and unproven
  in the deployed regime.
- **It does not move any banked result**, and it does not enter our open window.

## 4. The pattern across four disproofs — informative, and not alarming

Every disproof of an up-to-capacity claim so far lands at a **boundary**, never in the interior:

| result | where it fails | our window? |
|---|---|---|
| KKH | `γ = o(1/log n)` — near capacity, constant rate | **no** (below `γ_c`) |
| TR25-169 Thm 7.1 / Kambiré | `γ ≍ 1/log n`, unconditional via Linnik | **no** (the KKH strip) |
| rs-mca `RS_disproof_v3` | no-slack up-to-capacity form; floor vacuous for `γ > 0.0322` | **no** (disjoint, 6000× short) |
| **Diamond–Gruen** | `ρ → 0`, `δ → 1` | **no** (constant rate) |

Four failures, four boundaries, none inside `γ ∈ (1/log n, 1/8)` at constant `ρ`. This is
consistent with our own `Λ₀` analysis, which *predicts* where failure occurs
(`γ_c = H(μ)/(2 log₂ n)`, verified scale-free) and predicts the interior is clean. The
conjecture appears to be false exactly where our entropy accounting says the condensate
blows up, and open exactly where it says the condensate is `O(1)`.

## 5. Caveats — stated because we have not read the paper

- **Abstract only.** `eprint.iacr.org/2025/2010.pdf` returns **HTTP 403** to our fetcher. Field
  sizes, code lengths, evaluation domains (arbitrary? multiplicative subgroup? smooth 2-power?),
  and the exact conjecture statement being refuted are **unverified**.
- In particular, **whether their evaluation domains are smooth `μ_{2^v}` domains is unknown.** If
  they are arbitrary, the result is further from us still; if they are smooth, the rate separation
  remains the operative distinction.
- Recorded as `[RECALLED/ABSTRACT-ONLY]`. Given this session's record — thirteen corrections,
  most from claims made on summaries rather than sources — this note should be re-checked against
  the PDF before anything is built on it.

**Action:** worth obtaining the PDF. Two specific questions for whoever can: *(a) are the
evaluation domains smooth multiplicative subgroups?* and *(b) does the paper say anything about
the constant-rate case beyond proposing it as the restriction — any evidence for or against?*
