# THE PRIZE — ROUND 175: provenance check on R172/R174 — the fold-pullback family is the corpus's **condensate** (rediscovered, credit due); the **inversion families are new**; and `why_powers_of_two.md` §1 contains an inference that is false

**2026-08-17.** Prompted by "the repo already has info on a coprime and cocrystal (which might be
outdated and wrong)". Checked. Three findings.

## 1. What the corpus already had — and R172/R174 §1 rediscovered

**`notes/converse_condensate_2power.md` defines the condensate as `{f : f(X) = h(X^d)}`** and
states, verbatim: *"`f(X) = h(X^d)` says the locator is a **pullback along the `t`-fold FRI fold**
`x ↦ x^{2^t}`, whose fibers are exactly the `μ_d`-cosets. The condensate is the family of cheating
configurations that are constant on fold fibers — the ones folding cannot resolve."*

> **That is exactly R172's "the crystal is the set of divisors pulled back along the fold" and
> R174 §1. Those are a rediscovery, and the credit belongs to the condensate work** (which also
> has a converse theorem — `E_w = 0 ⟹ μ_d`-invariance on 2-power domains, via the single-prime
> case of Lam–Leung — and Lean files `Proxigap/Condensate.lean`, `CondensateCount.lean`).

The corpus also already generalised along the **rotational** ladder:
`rs-list-decoding-smooth-domains-notes.md` — *"the invariant is the divisor lattice of `s`;
antipodality was the special case `t = 2`."*

What R172 does add over the condensate: the condensate is the `e₁ = … = e_w = 0` stratum
(all sub-leading coefficients vanish), whereas the rung-1 criterion is a *single* linear condition
`Σ_j c_j W_{j+1} = 0` tuned to `w`, and `|T| = n−k−1` is **odd** so the family needs a marked
point `y₀`. Different strata; the pullback picture is shared and was theirs first.

## 2. The two terms the question named — both unrelated

- **"Cocrystal"** appears only in R38, as a *materials-science metaphor* from a fetched Wikipedia
  article ("a crystalline single-phase material composed of two or more different molecular
  components"), used to frame a screening analogy. R39 §5 already records that R38 *"drew it from
  cocrystal practice and got it backwards."* So: **outdated and wrong, as suspected — and it is
  not a mathematical object.** It has no bearing on R174.
- **"Coprime"** appears in R4 as *coprime Prony realisations* (`P₁/Λ₁ ≡ P₂/Λ₂`, degree-sum `< L`
  ⟹ equal) — the standard rational-function uniqueness. Unrelated.
- **"Self-inversive"** (R48, `route1a_char0_theorem.md`, `SelfInversive.lean`) is the *automatic*
  property of a polynomial with all roots on `|z| = 1`. That is **not** the same as "the root set
  is invariant under `z ↦ c/z`", which is a genuine restriction. Also unrelated.

## 3. The inversion families are new — and one corpus claim is a false inference

`why_powers_of_two.md` §1 asserts:

> *"`μ_{2^v}` has no subgroup of odd prime order. Its only subgroups are the `μ_{2^j}`, and **the
> only nontrivial 'internal symmetry' it carries is the involution `x ↦ −x`** — which *is* the FRI
> fold kernel."*

**The group-theoretic half is correct. The inference drawn from it is not.** The extremal-family
question lives in `PGL₂` acting on the *set* `μ_n ⊂ ℙ¹`, whose stabiliser is **dihedral of order
`2n`**: `n` rotations `x ↦ ζx` *and* `n` inversions `x ↦ c/x`. R174 shows every inversion supplies
its own crystal, and they are **not** conjugate to the antipodal one by anything preserving `μ_n`:

| involution | fixed points | position rel. `μ_n` | rung-1 T-count at `n=16` |
|---|---|---|---|
| `x ↦ −x` | `{0, ∞}` | outside, rational | 35 |
| `x ↦ c/x`, `c` a **square** | `±√c ∈ μ_n` | **inside** | 35 (with `y₀` at a fixed point); 24 otherwise |
| `x ↦ c/x`, `c` a **non-square** | `±√c ∉ ℙ¹(𝔽_p)` | **non-split** | 35 |

Three distinct `PGL₂(𝔽_p)`-behaviours, all achieving the same maximum. And the corpus's own
char-0 result is untouched: Lam–Leung governs *vanishing sums* of roots of unity, while these
families are linear conditions mod `p` — no contradiction, but the narrative that *"the `±1`
involution is doing all the work"* (recorded there as its "thirteenth recurrence") is too narrow.

**Purity re-verified this round** (the check R174 owed): for the antipodal crystal *and* for
`c = α^1, α^3, α^5, α^7`, the rung-2 T-count is **0**, so each family's 35 sets `T` give **35
distinct codewords**. The inversion crystals are genuine, not `T`-count artefacts.

## 4. Net

- R172/R174 §1 ≡ the **condensate**; credit reassigned, no new claim.
- "Cocrystal" and "coprime" are unrelated; "cocrystal" is indeed stale (R39 already flagged it).
- **New and verified:** crystals indexed by the *inversions* as well as the rotations — the
  reflection half of the dihedral stabiliser, which the corpus's divisor-lattice ladder does not
  reach — and a corpus inference ("only `x ↦ −x`") corrected.

## Fences

§1's attribution is from reading the notes directly (quoted). §3's table is exhaustive over all
`C(16,7)` sets `T` at `n=16, p=100049`, one `y₀`, one random `W` per family; purity is the
exhaustive rung-2 count. The conjugacy classification is by fixed-point type over `𝔽_p` and is a
proof sketch, not a full `PGL₂` orbit computation. Whether inversion crystals exist at the prize's
`n=256` is *predicted* (the span argument is `n`-independent) and forward-checked at `n=32, 64`,
not exhaustively verified. **No bound moved. The prize is not proved.**
