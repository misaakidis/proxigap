# The resultant dual-count is the wrong direction; the fold/coding-theory angle, honestly

*2026-07-20. (1) Proceeding with the resultant/dual-count route (Kambiré + Idea 4) for the
`R_3` excess at fixed `p`, and (2) considering whether the solution comes from coding theory
or the fold. **Honest outcome: the resultant route is Kambiré's *bad-prime-counting*
direction (fix tuple, count primes) — for our *excess at fixed `p`* (fix prime, count
tuples) it is the dual, and reducing mod `𝔭` makes it circular, so it does NOT bound the
excess. I over-hoped last turn; correcting. On the fold/coding side: off-the-shelf coding
theory (GG25) solves the folded/subspace-design and random cases, but the plain `μ_s` is
provably in neither (Kambiré); and FRI's fold `x↦x²` has soundness *equal to* the plain-RS
proximity gap — so folding-as-operation does not escape the core. The one live strategic
option is a *protocol-level* re-analysis on a bundled folded code (sidestep, not solve).**

## 1. The resultant route: correct direction, and why it does not close the excess

**Setup (Idea 4 + Kambiré).** For distinct 3-subsets `A,B ⊆ μ_s`, put
`δ_1 = p_1(A)−p_1(B)`, `δ_2 = p_2(A)−p_2(B) ∈ ℤ[ζ_s]`. A mod-`p` collision (excess pair) is
`𝔭 | (δ_1, δ_2)` for the prime `𝔭 | p` fixed by `μ_s ↪ 𝔽_p^×`. Kambiré's identity:
`Norm_{ℚ(ζ_s)/ℚ}(δ_1) = ±Res(Φ_s, Q_1)`, `|Norm(δ_1)| ≤ 6^{φ(s)} = 6^{s/2}`, so a **fixed
tuple** collides (in `p_1`) at `≤ (s/2)log_2 6 / log_2 p` primes — `O(log s)` for the huge
primes `p∈[4^s,8^s]` Kambiré uses.

**Why it is the wrong direction for us.** That bound is *fix a tuple, count its collision
primes* — exactly what Kambiré needs to *construct* boundary counterexamples (few bad primes
⟹ a good prime exists). Our excess is the **dual**: *fix `p`, count colliding tuples*.

- **Reducing mod `𝔭` is circular.** `#{(A,B): 𝔭|δ_1, 𝔭|δ_2}` under `ℤ[ζ_s]↠𝔽_p` is
  *literally* `#{(A,B): p_1(A)≡p_1(B), p_2(A)≡p_2(B) mod p} = R_3`. The resultant reframes
  the mod-`p` count as an ideal-gcd `(δ_1,δ_2)` count — a true, classical restatement — but
  it does not *reduce* it; it is `R_3` again.
- **Double-counting is far too lossy at small `p`.** `Σ_p excess(p) = Σ_{tuples}
  #{collision primes}`, and at `p ~ s²` a norm `≤ 6^{s/2}` admits up to `~s/(3\log s)` prime
  factors of that size, giving `Σ_p excess ≲ s^6·s/\log s` — an average excess of `~s^5`,
  vacuous against the true `~s^3`. The per-tuple `O(log s)` bound only bites for
  *exponentially large* primes; our `p ≈ s²` is exactly where it is worthless.

**Honest verdict (correcting last turn).** The resultant is a genuine tool for the
**negative / construction** side (Kambiré) and for **counting bad primes in a range**, but
it is the dual of, and circular for, the **excess-at-fixed-`p`** bound the prize needs.
Idea 4's promise survives only as *direct char-`p` classification* (the `ζ`-collapse count),
which the resultant does not supply — and the density triangulation already showed the
excess pairs are *spread, not concentrated in O(1) families*, so a clean closed-form
classification is unlikely. **I withdraw "the resultant is the most promising new lead."**
What remains true: it makes the char-`p` object classical/elementary, and its `(δ_1,δ_2)=(1)`
generic baseline is the Lean-checked `E_ℂ = 15s³−45s²+40s`.

## 2. Can the solution come from coding theory?

The four 2026 papers (`lit_2026_proximity_papers.md`) answer this fairly sharply:

- **`δ→1−R` is proved for subspace-design codes (folded RS, multiplicity) and random RS/LDPC**
  (GG25, Yuan–Zhu, GGSW) — but each wins by a hypothesis the plain deterministic `μ_s`
  **lacks**: the `𝔽^s`-alphabet subspace-design property, or randomness.
- **Plain `μ_s` provably FAILS near capacity** (Kambiré). So the plain-subgroup code is in
  neither winning class, and **off-the-shelf coding theory does not solve the pure prize** —
  it *brackets* it (Johnson below, Kambiré above) and confirms the list-track core is the
  irreducible object.

So coding theory as-is does not close it; it certifies *why* the core is hard (the plain
subgroup has neither generic-position hypothesis).

## 3. Can the solution come from the fold?

Three distinct "folds," and the honest relationship:

1. **FRI's protocol fold `x↦x²`.** Per round, soundness = a proximity gap for the *line*
   `{f_even + β f_odd}` on `μ_{s/2}` — i.e. **the plain-RS smooth-domain proximity gap, our
   open core**. Folding-as-operation does **not** escape the core; it *is* the core, per
   round. (This is why the prize matters for deployed FRI.)
2. **GG25's folded RS (`b`-bundled alphabet `𝔽^b`).** A *code change* — bundle `b` domain
   points into one symbol — which *creates* the subspace-design property, giving `δ→1−R`.
   This is a different object from the plain code; bundling changes the alphabet, it does not
   prove a gap for the plain single-symbol code.
3. **Our Vinogradov fold (2-adic descent `a↦a²`).** The moment-side reflection: reduces
   `w=Θ(n)` to the `w=2` base — but the base is the open core (`targetE_w2_to_wn_transfer`),
   not escaped.

**The one live strategic option.** The gap between (1) and (2) is bundling. A **protocol-level
re-analysis** that views the first `log b` FRI rounds as operating on a `b`-bundled folded
code could inherit GG25's `δ→1−R` for the deployed soundness — **sidestepping the pure prize
in deployment even if it stays open as pure mathematics.** This is a genuine, honest route to
*practical* security (and matches how STIR/WHIR already restructure FRI), distinct from
proving the plain-subgroup gap. It does not resolve the prize; it may make the prize
*non-binding for deployment*.

**A speculative bridge (flagged, not claimed).** GG25's subspace-design property — average
`dim(A∩C_i) ≈ R·dim(A)` over cosets `i` — is a generic-position/equidistribution condition.
Our Layer 2 (subgroup exponential-sum genericity) is the same *shape*. If Layer 2 `⟹` `μ_s`
is *approximately* subspace-design, that would bridge our core to GG25 — but it is the same
open Layer 2, reframed, not a shortcut.

## Status

| item | status |
|---|---|
| resultant reframes excess as ideal-gcd `(δ_1,δ_2)` count in `ℤ[ζ_s]` | **[DERIV]** — classical, but `=R_3` (circular for fixed `p`) |
| resultant/dual-count bounds excess at fixed `p` | **[NO]** — wrong direction; double-count lossy at `p~s²` |
| "resultant = most promising lead" (last turn) | **[WITHDRAWN]** — it is Kambiré's construction direction |
| coding theory (GG25) solves plain `μ_s` | **[NO]** — plain subgroup lacks subspace-design & randomness; Kambiré fails near capacity |
| FRI fold `x↦x²` soundness = plain-RS proximity gap | **[DERIV]** — folding-as-operation does not escape the core |
| protocol re-analysis on a `b`-bundled folded code `⟹` deployed `δ→1−R` | **[OPEN, live]** — sidesteps the pure prize in deployment |
| Layer 2 `⟺` `μ_s` approximately subspace-design | **[SPECULATIVE]** — same open, reframed |
