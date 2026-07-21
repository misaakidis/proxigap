# The two 680 grand challenges, in information-theoretic terms

*2026-07-21. Restates the LIST and MCA challenges using the framework built today. The
translation is exact and it **explains the recorded one-way independence** (`objects.md`: "the
bridge relates them in ONE direction only, loosely") as a standard IT fact. Companion to
`INFORMATION_THEORY_LENS.md`, `LOSSLESS_CONDENSER_LENS.md`, `ENTROPY_EXPLAINED.md`.*

---

## 0. The two challenges as posed (680, Boneh lecture; `objects.md`)

- **LIST challenge** [WORD level]: `Λ_max(m) = max_z |Λ(𝒞, 1−m/n, z)| ≤ ε*·q`. A property of
  single words — the max fibre of the deterministic syndrome map `E_w`.
- **MCA challenge** [LINE level]: `ε_mca(𝒞, δ) ≤ ε*` (680 Def. 4.3). A property of *lines*
  `{f₁ + γ f₂}` — the fraction of challenges `γ` on which mutual correlated agreement fails.

They are **independent**; a list bound *feeds* an MCA bound (B1–B3), loosely, and not conversely.

## 1. The translation

| | LIST | MCA |
|---|---|---|
| level | word | line |
| the map | `E_w : M ↦ (p_1,…,p_w)` | `(f₁,f₂) ↦ f₁ + γ f₂` |
| **seed** | **none — deterministic** | **`γ`, one field element** |
| IT object | **lossless condenser** / near-optimal vertex expansion of the syndrome graph | **seeded extractor** |
| quantifier | **worst case** over syndromes `z` — no exceptional set permitted | **average** over seeds — an `ε*` fraction of bad `γ` is *allowed* |
| entropy form | `log₂Λ_max = log₂C(n,m) − H_∞` : worst-case **equivocation** must be `≤ log₂(ε*q)` | smooth-entropy statement: for all but `ε*` of seeds, folding certifies mutual proximity |
| failure mode | one bad syndrome ruins it | one bad seed is affordable |

> **LIST is a *seedless* (deterministic) condensing problem. MCA is a *seeded* extraction problem.**

That single distinction carries most of the content. Information theory knows these regimes are
very different: **seeded extractors exist for every source, whereas deterministic extraction
requires structural hypotheses on the source and is the hard regime.** Our LIST challenge is
squarely in the hard regime — which is *why* it, and not MCA, is where the campaign has spent its
effort and where every tool class has closed.

## 2. Why the bridge runs one way — the IT one-liner

A lossless condenser is an extractor **with zero error**: no exceptional seeds at all. So

```
    LIST bound   ⟹   MCA bound        (with loss)
    MCA bound   ⇏   LIST bound
```

which is exactly the recorded relation ("a list bound FEEDS an MCA bound … closing MCA neither
resolves nor refutes the list challenge"). In IT terms the converse fails because *statistical*
closeness to high min-entropy tolerates a small bad set, while *lossless* condensing does not —
and the corpus's own witness matches: near-code **generators** carry `N_t ≈ q` yet are
MCA-harmless (B2⁺/B10), i.e. a source can be fine on average while having bad seeds.

This also explains, without needing the protocol details, why MCA "can be attacked on a smaller
target": smoothing is permitted, so one may discard the `ε*` worst seeds — the standard move that
makes seeded extraction tractable, and the move LIST forbids.

## 3. What today's results say about each

**LIST.**
- `Λ_max = Λ₀ + gas`, with `Λ₀` the entropy invisible for a *proved* reason (core-invisibility:
  a full `μ_{d₀}`-coset has `p_j = 0` for all `j ≤ w`), costing exactly `B·H(μ)` bits, `B = 1/(2γ)`.
- The residue, in one question: **is core-invisibility the only blindness?**
- Equivalently (`LOSSLESS_CONDENSER_LENS.md`): *is the RS condenser lossless up to `poly`, rather
  than the `(1−α)`-lossy that GUV prove?* — a sharper form of a question open in that literature.
- Security reading: `log₂Λ_max` is subtracted bit-for-bit from soundness; the condensate charge
  `H(ρ+γ)/(2γ)` creates an interior optimum in query count (`FRI_TRANSFER.md` §5).
- Status: **open in `γ ∈ (1/log n, 1/8)`**, every tool class closed except the polynomial method,
  and GUV's method shown to need the PV relation we lack (`GUV_technique_dissected.md`).

**MCA.**
- The seeded side, where the corpus's B1–B10 ladder lives and where Lean has real coverage
  (`LineDecoding.lean`: `LineKernel → MCAErrorLE`, sharp constants).
- IT says this is the structurally easier regime, consistent with the corpus's own assessment
  that it admits a smaller target.
- Nothing today changes its status; today's work was entirely LIST-side.

## 4. One caveat on the budget

The challenge is posed as `Λ_max ≤ ε*·q`, a *specific* budget, not the working form `poly(n)` we
use throughout. At `q ≈ n²` and `ε*` a soundness target, `ε*q` is polynomially large, so the two
forms agree up to constants for our purposes — but any claim addressed to the prize as posed must
use `ε*·|𝔽|` and state which field (`objects.md`; Lemma 2.21 converts between `𝒞_𝔽` and
`𝒞_𝔹^{≡e}` forms). Recorded to prevent a units slip of the kind that has bitten this corpus
repeatedly today.

## 5. Net

- **LIST = seedless lossless condensing** (worst-case, no exceptional set) — the hard IT regime,
  and the campaign's target.
- **MCA = seeded extraction** (average over seed, `ε*` bad seeds allowed) — the tractable IT
  regime.
- **LIST ⟹ MCA, not conversely**, because lossless condensing is zero-error extraction — the
  recorded one-way bridge, explained in one line.
- The framework does not solve either. Its value here is that it puts the two challenges in a
  standard taxonomy where their relative difficulty and their independence are *expected* rather
  than empirical observations.
