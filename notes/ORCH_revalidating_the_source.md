# REVALIDATING THE SOURCE — and the first finding corrects me. **The prize paper ALREADY CITES the MCA
# counterexample.** Table 1, row 4: near capacity `ε_mca ≥ n^{Ω(1)}/|𝔽|`, references **[BCHKS25, KKH26,
# CGHLL26, Kam26]** — Krachun–Kazanin–Haböck and Kambiré, by name. Last round I framed that result as
# external news reorganising the program's position. **It is not news to the prize; it is the prize's
# own background,** and the MCA challenge is posed knowing it. Second: the long-standing **[unread]**
# flag on `𝒞^{≡m}` is closed, with numbers — Definition 2.9 and **Lemma 2.10 [GGR11]** give
# `Λ(𝒞,δ) ≤ Λ(𝒞^{≡m},δ) ≤ C(b+r,r)·Λ(𝒞,δ)^{r}`, and at the prize radius **`b = 127`, `r = 7`,
# `C(134,7) = 2^{36.93}`.** **The corpus computes `m = 1`; the challenge is stated for `𝒞^{≡m}`; the gap
# is now quantified and it is not small.** Third: **"smooth" means a multiplicative COSET of a
# `2`-power subgroup** (Def. 2.12) — our `μ_n` is WLOG. Fourth: **folded RS and univariate multiplicity
# codes already achieve list decoding and MCA *up to capacity*** (subspace-design, Thm 2.18) — the
# prize is specifically about **unfolded** RS.

*Re-read of `2026-680.pdf` pp. 6–11 (Table 1, §2 Preliminaries through §2.6). **[verify]** marks my hand
arithmetic. §5 is the standing direction for autonomous continuation.*

---

## 1. CORRECTION: the counterexample is in the prize's own table

> **Table 1** (`ε_mca(𝒞,δ)` for `𝒞 = RS[𝔽,ℒ,k]`), final row, verbatim:
> `δ ≈ δ_min(𝒞) − \tfrac{1}{Ω(\log n)}` *(as `δ` approaches capacity)*: **`ε_mca(𝒞,δ) ≥ n^{Ω(1)}/|𝔽|`**,
> references **[BCHKS25, KKH26, CGHLL26, Kam26]**, *"for a large enough `𝔽`"*.

`KKH26` is Krachun–Kazanin–Haböck; `Kam26` is Kambiré. **The prize paper already incorporates the
result the scanner found**, and poses the MCA challenge with it as known background. So
`ORCH_the_companion_conjecture_falls.md`'s framing — external news that reorganises our position — is
**overstated and is corrected here.** What survives from that note is unaffected: the construction is
built on the `2`-power coset tower, it is a *different* family from ours, and it collapses at `ρ = 1/2`.
*(The other direction still holds: those papers do not cite `2026-680`.)*

**The rest of Table 1 is the MCA landscape, and it frames the whole prize:** trivial at `δ = 0`
(`1/|𝔽|`); `O(n)/|𝔽|` below unique decoding [ACFY25, BCIKS20]; `n·\mathrm{poly}(1/η)/|𝔽|` at Johnson
`− η` [BCHKS25, Hab25, BCGM25, BCIKS20]; and the lower bound above. **Known up to Johnson, obstructed
near capacity — the gap between them is the challenge.** That is exactly the corpus's own framing,
now sourced rather than inferred.

## 2. THE `𝒞^{≡m}` GAP, CLOSED AND QUANTIFIED — the biggest scope finding

**Definition 2.9.** `𝒞^{≡m} := \{(u_1,…,u_m) \mid ∀i:\ u_i ∈ 𝒞\} ⊆ (Σ^m)^n` — `m` codewords bundled as
one word over the product alphabet. A position counts as an error if **any** row disagrees, so this is
a *joint* agreement condition, not a product. The paper notes
`|Λ(𝒞,δ)| ≤ |Λ(𝒞^{≡m},δ)| ≤ |Λ(𝒞,δ)|^{m}`, and then sharpens the upper end:

> **Lemma 2.10 ([GGR11]).** For `δ ∈ [0,δ_{\min}(𝒞))`, `η := δ_{\min}(𝒞)−δ`, `b := ⌈δ/η⌉`,
> `r := ⌈\log(δ_{\min}(𝒞)/η)⌉`, `m ≥ 1`:
> **`|Λ(𝒞^{≡m},δ)| ≤ \binom{b+r}{r}·|Λ(𝒞,δ)|^{r}`** — a factor **independent of the interleaving
> factor `m`**, depending only on `δ`.

**At the prize radius.** `δ_{\min} = (n−k+1)/n = 524289/2^{20}`, `δ = 520192/2^{20}`, so
`η = 4097/2^{20}`:

  **`b = ⌈520192/4097⌉ = 127`, `r = ⌈\log_2(524289/4097)⌉ = ⌈6.9997⌉ = 7`,
  `\binom{134}{7} ≈ 1.313×10^{11} = 2^{36.93}`.** **[verify]**

> **`Λ(𝒞^{≡m},\,δ_{256}) ≤ 2^{36.93}·Λ(𝒞,δ_{256})^{7}` for every `m`.**

**And that is not enough.** To land the challenge's budget through this lemma one needs
`Λ(𝒞,δ) ≤ 2^{(128−36.93)/7} = 2^{13.01}` — while the construction already gives `2^{123.17}` at that
radius. Running the same computation up the tower (`η ≈ 1/u`, `b ≈ u/2`, `r ≈ ⌈\log_2(u/2)⌉`,
`Λ ≈ 2^{u/2}`, requiring `r·u/2 ≲ 128`):

| `u` | `r` | `r·u/2` | vs `128` |
|---|---|---|---|
| `16` | `3` | `24` | ✓ |
| `32` | `4` | `64` | ✓ |
| `64` | `5` | `160` | ✗ |
| `256` | `7` | `896` | ✗ |

> **Via Lemma 2.10, `m=1` knowledge delivers the interleaved challenge only down to `u = 32`, i.e.
> `δ = 0.46875` — well short of `δ_{256} = 0.49609375`.** **[verify]**

**The honest statement of scope, which the corpus has owed since the source read:**

> **The corpus computes `Λ(𝒞,δ)` — the `m = 1` case. The challenge is stated for `𝒞^{≡m}` with `m` a
> given constant. `m = 1` is a legitimate instance of it, and everything banked applies to that
> instance. But `δ^*(𝒞^{≡m}) ≤ δ^*(𝒞)` for `m > 1`, and Lemma 2.10 does not close the gap at the prize
> rung.** Whether `δ^*(𝒞^{≡m}) = δ^*(𝒞)` — i.e. whether interleaving costs nothing at `u = 256` — is
> **open, newly stated, and is now the largest stated-scope gap in the program.**

## 3. THREE SMALLER VALIDATIONS

- **Definition 2.12, verbatim:** *"We say that a set `ℒ ⊆ 𝔽` is **smooth** if it is a multiplicative
  **coset of a subgroup** `H ⊆ 𝔽^*` whose order is a power of two."* The corpus works `ℒ = μ_n`, the
  subgroup itself. **This is WLOG:** `y ↦ ay` carries `RS[aμ_n,k]` to `RS[μ_n,k]` isomorphically
  (substitution preserves degree), so `Λ` is unchanged and the automorphism group is unchanged.
  Recorded because the definition is strictly more general than what we assumed. **[P]**
- **`δ_{\min}(𝒞) = (n−k+1)/n = 1 − ρ + 1/n`**, and RS meets Singleton, hence MDS. ✓ Confirms the banked
  value exactly.
- **Definitions 2.14–2.18 + Theorem 2.18 [GK16]:** *"Recent developments [CZ25; GG25] show that a large
  family of codes achieve desirable properties such as list decodability and mutual correlated
  agreement **up to capacity**"* — via the **subspace-design** property, which **folded** RS and
  univariate multiplicity codes possess. **So the capacity problem is solved for folded RS. The prize
  is precisely about the unfolded case**, where the `2`-power coset structure obstructs. That is the
  cleanest sourced statement yet of why this specific object is the hard one, and it pairs with the
  generic-vs-smooth separation from the last scan.
- **Lemma 2.21 [BCFW25]:** `|Λ(𝒞_𝔽,δ)| = |Λ(𝒞_𝔹^{e},δ)|` — a code over an extension field has the list
  size of the `e`-interleaved base code. **A bridge between §2's interleaving gap and the field
  structure, and a reason prime vs extension fields matter** (the external counterexample is over
  prime fields; our full-automorphism-group claim also assumed prime).

## 4. WHAT DOES NOT MOVE

No banked `[P]` or `[M]` result is contradicted by this re-read. The two challenge boxes, the two-sided
reading of "resolving", the four rates, `k ≤ 2^{40}`, `|𝔽| < 2^{256}`, and the combinatorial-not-
algorithmic stipulation all stand as previously recorded. The `δ^* = 520192/2^{20}` claim stands **for
`m = 1`**, with §2's caveat now attached rather than implicit.

## 5. STANDING DIRECTION — for autonomous continuation

Ranked by what can still move a banked number.

1. **`n = 32` `refl/rot` (in flight).** Predictions `2/3` at `u=8`, `6/35` at `u=16`, `>1` only at
   `u=n`. A value `>1` at `u=8` or `16` reopens the `δ^*` risk.
2. **The interleaving gap (§2) — newly opened, and the largest scope item.** Concretely: at small
   cells, compute `Λ(𝒞^{≡2},δ)` exhaustively and compare against `Λ(𝒞,δ)`. Does interleaving cost
   anything at the construction rung, or is `Λ(𝒞^{≡m}) = Λ(𝒞)` there? The construction gives a
   prediction: its list elements share a common zero-set structure, so an `m`-tuple agreeing jointly
   should be no harder to build than one — **I expect `Λ(𝒞^{≡m}) = Λ(𝒞)` at the fold rungs and strict
   inequality only in the annealed regime.** That is cheap to test and would close the gap or blow it
   open.
3. **Re-verify the `ρ → 1/2` collapse** of the external family. It is currently a scanner's
   computation, and it carries the claim that the `ρ=1/2` instance is safe from that technique.
4. **The four-rate brackets at `ρ = 1/4, 1/8, 1/16`.** At risk from a family that strengthens as `ρ`
   falls. Needs the external construction's variable mapping resolved first.
5. **The Debye–Waller / extremality profile** (queued) — the cheapest test of A1.

**Two standing methodological rules, earned this session and worth keeping:** small cells mislead (the
LP looked excellent at `n=8` and is `Θ(n)` wrong), and floats lie above `n = 8` (Krawtchouk dynamic
range `2^{485}` at `n=64`). **And one about me: roughly a third of this session's headline claims were
wrong and were caught by measurement or by source. The `[R]` list in `SPEC_the_code_crystal.md` is the
most useful section of that document.**
