# Diamond–Gruen 2025/2010, read at source: corrections and a direct comparison to our ledger

*2026-07-21. Supersedes the abstract-only assessment in `diamond_gruen_2025_2010.md`. Read pp. 1–7
of `refs/2025-2010.pdf`. **Two of my abstract-only claims were wrong**, the separation from our
regime is far larger than I stated, and their §1.5 table is directly comparable to
`FRI_TRANSFER.md` §5 — with our bound turning out to be the binding one at large `q`.*

---

## 1. Correction 1 — the evaluation domain question is moot, and the reason matters

I flagged "whether their evaluation domains are smooth `μ_{2^v}` subgroups is unknown." Answered
at source (p. 1, verbatim):

> "Our result applies to **all Reed–Solomon codes, over all characteristics, and all domains**. In
> fact, we use **only** the property of Reed–Solomon codes whereby for each `n`, each prime power
> `q ≥ n`, and each message length `k`, an `[n,k,d]`-code `C ⊂ 𝔽_q^n` exists, and is **MDS**. Our
> result applies to all code families for which this property is true."

So it applies to smooth domains too — but **only via the MDS property**, which means it is
*structurally blind to the evaluation set*. That is exactly our **MacWilliams-blindness**
observation (`THE_ROOT.md` §4.1): a functional depending only on `(n,k,q)` cannot distinguish
evaluation sets. Their result therefore cannot say anything specific about `μ_{2^v}`, favourable
or otherwise — and correspondingly, no evaluation-set-specific result of ours is threatened.

## 2. Correction 2 — "our regime is the salvage" was only half right

Their amendment (§5, Conj. 5.1) insists on **both** relative rates *and* **relative shortfalls**
bounded below by positive constants. In their notation `η := (n−k−z)/n`; in ours
`γ = 1 − δ − ρ` with `δ = z/n`. These are **the same quantity**: `η = γ`.

Our open window is `γ ∈ (1/log n, 1/8)`. Therefore:

| part of our window | inside their Conj. 5.1? | by our monotonicity theorem |
|---|---|---|
| `γ` constant (e.g. `1/8`) | **yes** — `η` bounded below | the **easy** end |
| `γ ≍ 1/log n` | **no** — `η → 0` | the **hard** end |

> **Their amendment covers only the easy end of our window.** Since `Λ_max(m,w+1) ≤ Λ_max(m,w)`
> **[THM]**, proving (R) at small `γ` implies it at large `γ` — so the part they salvage is the
> part that follows for free from the part they exclude. **(R) is strictly stronger than their
> Conjecture 5.1.**

My earlier "(R) is the live form of the conjecture" is corrected to: **(R) is strictly stronger
than the salvaged conjecture, and the salvaged conjecture is its easy consequence.**

## 3. Correction 3 — the parameter separation is far larger than "rate → 0"

From p. 1: *"our techniques seem to work in general only when `k` and `h` grow like `o(√n)`"* —
so `ρ = k/n = o(n^{−1/2})` **and** `η = h/n = o(n^{−1/2})`.

| | Diamond–Gruen counterexample | our regime |
|---|---|---|
| rate `ρ` | `o(n^{−1/2})` | `1/2, 1/4, 1/8` — **constant** |
| shortfall `η = γ` | `o(n^{−1/2})` | `≥ 1/log n` |

Both parameters are separated by more than a polynomial factor. The counterexample is nowhere
near us on either axis.

*(Also worth noting, their Remark 2.4: the `(ρ·η)^{c₁}` denominator in BCIKS Conj. 8.4 was
"incapable of affecting the conjecture's truth value" — at `k=1, z=n−k−1` it contributes only
`n^{2c₁}`, absorbable into `c₂`. A clean observation about the conjecture's structure.)*

## 4. Their §1.5 table versus our ledger — and ours is binding at large `q`

Table 1 (queries for **100 bits**, `log₂ q = 128`) is directly comparable to
`FRI_TRANSFER.md` §5:

| `ρ` | Unique Dec. | **List Dec.** | **Random Words** (theirs) | **Capacity** | **ours (condensate tax)** |
|---|---|---|---|---|---|
| `1/2` | 240.94 | **200.00** | **102.80** | **100.00** | **126** |
| `1/4` | 147.48 | 100.00 | 50.98 | 50.00 | 62 |
| `1/8` | 120.47 | 66.67 | 33.89 | 33.33 | 41 |

**Two independent checks pass.** Their "List Decoding" column (200, 100, 66.67) matches our
Johnson figures exactly, and their "Capacity" column (100, 50, 33.33) matches our naive-capacity
figures exactly. Our accounting and theirs agree on the two endpoints.

**Between the endpoints, two different mechanisms:**

- **Theirs (ball coverage / "random words"):** you cannot approach capacity closer than
  `η ≈ log₂(e/ρ)·ρ / log₂(q)`. At `ρ=1/2, q=2^128` that is `η ≈ 0.0095`, giving `≥ 102.8` queries.
- **Ours (condensate list size):** the tax `H(ρ+γ)/(2γ)` bits produces an interior optimum at
  `γ ≈ 0.0385`, giving `126` queries.

> **The two are complementary, and ours binds at large `q`.** Their cutoff carries `log₂ q` in
> the denominator and therefore **vanishes as the field grows**; our condensate tax
> `H(ρ+γ)/(2γ)` depends only on `(ρ, γ)` — **no `q`, no `n`** — and does not vanish. At
> `q = 2^128, ρ = 1/2`, ours demands `γ ≈ 0.0385` against their `η ≈ 0.0095`: **4× further from
> capacity, and the gap widens with `q`.** `[DERIV — the two bound different soundness terms
> (gap error vs list size), so they should be combined, not compared as alternatives; but each is
> independently a lower bound on the required distance from capacity.]`

Their closing counsel — *"we counsel those who insist on using conjectures to stay above the
random words cutoff"* — is the same advice our §5 gives, with a different and, at deployed field
sizes, weaker cutoff.

## 5. Net, revised

- **Not a threat.** Separation from our regime is `o(n^{−1/2})` vs constant, on *both* `ρ` and `γ`.
- **Domain-blind by construction** (MDS-only), hence cannot bear on smooth-domain specifics — an
  instance of MacWilliams blindness, not a smooth-domain result.
- **(R) is strictly stronger than their salvaged Conjecture 5.1**, which by our monotonicity
  theorem is (R)'s easy consequence — corrected from my earlier "(R) is the live form".
- **Independent corroboration of our query accounting** at both endpoints (Johnson, capacity).
- **Our condensate bound is `q`-independent and binding over their random-words cutoff at
  deployed field sizes** — the first place our work gives a *stronger* practical constraint than
  an external result, rather than merely agreeing with one.

That last point is the only genuinely new deployable item to come out of this comparison, and it
should be treated as `[DERIV]` pending someone checking how the two soundness terms compose.
