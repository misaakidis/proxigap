# LANE R — REVIEWER. Adversarial review of every draft *before* it is committed

*Memory file of the reviewer lane. Read-and-search only; no experiments, no scripts beyond `grep`/`sed`;
writes only here; never `git add`, commit or push. Opened 2026-09-20.* **The prize is not proved.**

## R0. The gate, and what it checks

Every draft section reaches this lane before it is committed (scratch path + context from the
orchestrator); the lane returns a numbered list of findings and one verdict line.

**Finding classes.** `BLOCKING` — a real error or an overclaim; must be fixed before commit.
`FIX` — wording, a tag, a missing citation. `NOTE` — worth knowing.
**Verdict line.** `VERDICT: commit as is / commit with the FIXes / do not commit`.

**Checklist, in order.**
1. **Proofs.** Re-derive every `[P]` step. Degree counts; index shifts; mod-2 versus integer; char-2
   subtleties; *for all `σ`* versus *for one `σ`*; set versus multiset; ordered versus unordered pairs;
   whether a claimed equivalence is really both directions. Quote the exact sentence.
2. **Tags.** `[P] [T] [M] [C] [D] [X]` **and** a field tag `⟨any⟩ ⟨0⟩ ⟨r⟩` on every claim. A `⟨any⟩`
   that secretly uses complex conjugation, the unit circle, Galois, Lucas or Kronecker is the most
   common failure; a statement resting on the arc law or on an `L^2` energy is `⟨0⟩`.
3. **Attribution — the fold test, twice** (§222, §223): which object of `PRIZE_PROOF_O026_20260902.md` /
   `NS1001_20260906.md` / `NS1003_20260907.md` does the statement become (a) after the fold (row space,
   blocks, conductor `h`, records) and (b) at the archimedean place (NS1003 §32, §47, §48, §49: sine
   products, hump areas, `L^2` = Euclidean geometry, Galois averages)? **Presumption: every `[P]` in a
   draft is banked until the test has been run twice on it.** Use the scout's concordance
   (`LANE_S_SCOUT.md`) and report gaps in it.
4. **Parametric discipline.** Every statement in the symbols `(n, N, a, M, e, k, p, B)`. A prize
   constant (`2^{20}`, `8193`, `C(127,62)`, `13.28\,C_1`, `2.74\,C_1`, `𝔽_r`, `n' = 128`, `M = 8192`)
   inside a statement or a proof is a `FIX`; they belong in a final instantiation section only.
5. **Consistency** with the conventions: two periods `M_i = 2^{⌈\log_2a⌉}`, `M_h = M_i/2`; census unit
   `C_1 = C(127,62)`; budget `13.28\,C_1`; Step B lower bound `2.74\,C_1` (under audit); the three ranks
   `ρ_L, μ, k`; cores versus padding; `μ + k ≤ p`. Every answer says the prize is not proved; no note,
   figure or script contains a model identifier.

**Standing caution (from the scout's coverage warning).** `proxigap-corpus` coverage in the buckets
where §205–§224 sit is `1`–`12\%`, several marked `sampled_not_swept`. A "not found" is weak evidence;
"banked" is strong evidence. Treat novelty claims accordingly.

---

## R1. Review of §221 (the depth law) and §224 (the `L^2` toolkit on flatness)

*2026-09-20. Reviewed after commit, at the orchestrator's request, as if drafts. Read: orthocentre note
§219–§224; `HANDOFF_20260920_LANES.md`; `lanes/README.md`; `LANE_A_ALGEBRA.md` A7.2;
`PRIZE_PROOF_NS1003_20260907.md` §31, §32, §45, §47, §48, §49. All twelve findings accepted by the
orchestrator; the three `BLOCKING` items and the tag/char-2 `FIX`es go into the erratum §225.*

### Findings

**1. `BLOCKING` — §224.4, ordered versus unordered.** *"In exponents `b_x ∈ ℤ/n`: at least five
unordered relations"* (and the section title, *"it needs twenty subset-sum coincidences"*).
`R_2, R_3` count **ordered** pairs and are even, because `a ≡ n/2 ⟺ −a ≡ n/2`. From `4R_2 + R_3 ≥ 20`
the maximum weight is `4`, so `R_2 + R_3 ≥ 5` **ordered**, i.e. `r_2 + r_3 ≥ 3` unordered (the minimum
is `r_2 = 3`, `r_3 = 0`; `r_2 = r_3 = 2` also meets it). `20` is a *weighted* count, not a count of
coincidences. **Correction: "at least three unordered relations"**, and a title that does not say twenty.
*(The rest of item 4 re-derives exactly: `A_3(0) = 56 + 4E_2 + E_3` — the `4 = 8 − 4` is the free common
element, the `|S∩S'| = 2` class contributes `0`; `A_3(n/2) = 30p_a + 4R_2 + R_3` — the `30 = 2\binom 62`;
hence `4R_2 + R_3 = 48 + 4E_2 + E_3 − 28p_a`, and `≥ 20` from `p_a ≤ 1` (Lane A, A7.2), `≥ 48` pair-free.)*

**2. `BLOCKING` — §224.3, the regime.** *"A flat set must have at least that many additive coincidences
— for `j = 1` it is `\binom{2M}{M−1} − 2M`, astronomically many, so the `(M−1)`-subset sums must be
balanced between 'equal' and 'antipodal' to within `2M`: an extremely delicate cancellation."* The bound
is `A_{M−j}(n/2) ≳ \binom{t}{M−j}`; the generic value of `A_{M−j}(n/2)` is `\binom{t}{M−j}^2/n`. The
inequality therefore bites only in the regime `\binom{t}{M−j} ≲ n`. That regime holds at `M = 4` (the
case item 4 uses) and fails by very many orders at the prize instantiation. **Correction:** state the
regime; do not call the constraint delicate outside it, and weaken the `[D]` paragraph's "first
quantitative handle" accordingly.

**3. `BLOCKING` — §221.4, contradicts §220.5.** *"every single conjugate is vacuous; only a `p`-fold
combination (the minor) has content."* In §220.5 `Y_g` is **not** free: it is one of the `p+1` suffix
sums of the walk, and the law there is exactly the non-vacuous statement that the walk hits
`\{G_0, G_0 + u^{M−1}\}` — *"for `C ≠ 0` it hits it strictly inside — `V` lies strictly between two
occupied labels."* **Correction:** weaken to *the valuation inequality alone is vacuous*; the relation
`X_g = u\,Y_g` with `Y_g` constrained to be an arc sum is not.

**4. `FIX` — §224.1, "for one `σ`" versus "for all `σ`".** *"with `|σ(κ)| = 1` for **every** `σ`
(§219.2: `κ ∈ ℚ(ζ_n)`, `|κ| = 1`, and a CM field's conjugation is central)."* §219.2 proves `|V| = 1`
at the identity embedding only (by the mirror). The "for every `σ`" is **§219.4(iii)** — each conjugate
`T^g` is again a rank-two flat base with flat point `σ_g(V)`. Recite. *The deduction itself is correct:*
`ℚ(ζ_n)` is CM and conjugation is central, so `σ(e_j\bar e_j) = |σ(e_j)|^2`, and equality of all
conjugates gives the exact identity `e_j\bar e_j = e_{M−j}\bar e_{M−j}` in `ℤ[ζ_n]`. *(`κ = (−1)^{M+1}V`
checks out from `f − c = (w^M − V)h`: comparing `w^{M−j}` gives `e_{M+j} = (−1)^{M+1}V e_j`, `j`-free.)*

**5. `FIX` — §224.2, a dropped hypothesis, and an attribution.** *"so item 1 reads `A_j(a) − A_j(a+n/2)
= A_{M−j}(a) − A_{M−j}(a+n/2)` for every `a`"*, and `‖e_j‖^2 = A_j(0) − A_j(n/2)`. Both need **`n` a
power of `2`**: only then is `\{ζ^a\}_{a<n/2}` a `ℤ`-basis, and only then is
`\mathrm{mean}_σσ(ζ^a) = [a ≡ 0] − [a ≡ n/2]` (the `2`-power Ramanujan sum). NS1003 §32(a) carries the
hypothesis explicitly (`n = 2^m`); §224 drops it. **Attribution:** `‖e_j‖^2 = A_j(0) − A_j(n/2)` is
NS1003 **§49(d)** verbatim (`‖e_j‖^2 = R_j − R'_j = \tfrac12Σ_v(N_j(v) − N_j(v+h))^2`) and **§32(a)**;
the diagonal bound `R_j ≥ \binom kj` used in item 3 is §32(a)'s too. Credit at the display, not only in
the preamble.

**6. `FIX` — tags.** §221.1 carries `⟨2⟩`, which is not one of the licensed field tags
`⟨any⟩ ⟨0⟩ ⟨r⟩` and is the only such occurrence in the note. §221.2, §221.3, §221.4 and §224.2, §224.3,
§224.4 carry `[P]` with **no field tag at all**. §221.3–4 rest on the arc law (§220.1, `⟨0⟩`,
archimedean) and §224 on complex absolute values, CM conjugation and Galois averages: all `⟨0⟩`, not
field-free.

**7. `FIX` — §221.4, two char-2 slips.** *(a)* *"with values in the cyclic group
`⟨z^{m_0}⟩ ≅ μ_{n'} ⊂ R^×`"* — in characteristic `2` there is no primitive `n'`-th root of unity for
`n'` a power of `2`; `z^{m_0} = (1+u)^{m_0}` is **unipotent**. The group is cyclic of order `n'`; it is
not `μ_{n'}`. *(b)* *"inversion would force `Ψ ≡ 0`"* — there is no Fourier inversion over `ℤ/n'` in
characteristic `2` (`n'` a `2`-power); the transform matrix `[z^{m_0ts}]` is singular over `R`, its
Vandermonde determinant being a product of factors `1 + z^{m_0d} = u^{2^{v_2(m_0d)}}(\text{unit})`.
Delete or replace the counterfactual.

**8. `FIX` — §221.3, a hidden quantifier.** *"(Rank₂) `⟸` some `p×p` minor has `v_u ≤ 2`."* The entries
`c_g(s) = g'(κ_g(s) + δ_g(gs))` contain the **unknown** bits `δ_g`, as item 3 itself says ("an explicit
carry plus one unknown bit per clique"). As a statement about the true `T` it is fine; as a route it
needs *for **every** admissible assignment of the `δ_g`*. The `[D]` status paragraph says so; the bold
line must.

**9. `NOTE` — §221.1 and the Smith/Fitting step check out.** Verified: `R = 𝔽_2[ℤ/M] = 𝔽_2[u]/(u^M)`
local uniserial; `\mathrm{ann}(u^j) = (u^{M−j})`; `1 + z^d = u^{2^{v_2(d)}}(\text{unit})` (from
`1 + w^m = (1+w)Σ_{i<m}w^i` with `m` odd, the cofactor a unit because it is `1` at `z = 1`) — *add the
edge case `v_2(d) ≥ \log_2M`, where both sides are `0`*; the chain `v_u(1_A) ≥ M − 2^t ⟺ u^{2^t}1_A = 0
⟺ 1_A = z^{2^t}1_A ⟺ A` a union of `⟨2^t⟩`-cosets, both directions; the layers `M−1` (`u^{M−1}` is
all-ones by Lucas, so `A ∈ \{∅, ℤ/M\}`) and `M−2` (`A ∈ \{∅, E, O, ℤ/M\}`); `[u^i]Σz^{q_x} = \#\{x :
\mathrm{bits}(i) ⊆ \mathrm{bits}(q_x)\}` by Lucas; `v_u ≥ 1` from `p!` even; Fitting ("`d_1+⋯+d_j` is the
least valuation of a `j×j` minor"). **And the implication the orchestrator doubted is valid over the
chain ring:** the solution module is `W^{-1}\big(⊕_i\mathrm{ann}(u^{d_i})\big)` rather than
`⊕_i(u^{M−d_i})` on the nose, but `W^{-1}` is over `R` and `v_u(rY) ≥ v_u(Y)` for every `r ∈ R`, so a
base change cannot lower a valuation: *all elementary divisors `≤ 2^t` really does force every
coordinate to depth `≥ M − 2^t`.* **§221.3 stands.** Pedantry: "every element is `u^j·(\text{unit})`"
excludes `0`.

**10. `FIX` — §221.2, the cocycle's action.** The relation derived is `κ_{gh} = κ_g∘h + g·κ_h`, which is
a `1`-cocycle for the **right** action of `(ℤ/n)^×` on `\mathrm{Maps}(ℤ/n', ℤ/M)`; with the naive action
`(g·φ)(s) = gφ(s)` it is *not* the cocycle identity. Name the action. *(Correct as stated: `κ_g` depends
only on `g \bmod n`; `ψ_g(u) = u·(\text{unit})` so `ψ_g` preserves the valuation; the conjugation formula
`Ψ^{(g)}_{gs} = z^{κ_g(s)}ψ_g(Ψ_s)`; and the `g ≡ 1 \bmod M` subfamily with `κ_g(s) = m_0ts`, which uses
`n' ∣ M` — a parametric hypothesis, stated, but see checklist item 4 about the instantiation.)*
**Attribution (orchestrator, from the scout): the carry cocycle is already Lane G's G8** ("holonomy `=`
carry cocycle", `LANE_G_GEOMETRY.md` G8, round-1 log). §222.6(iv) and §223's table both list it as
standing; both are wrong. This is the fourth re-derivation the fold test has caught.

**11. `NOTE` — §224.4, the machinery is misapplied.** *"relations of length `≤ 6` among `2`-power roots
of unity, where Mann / Conway–Jones / Lam–Leung and the corpus's own machinery (O026 §139, §149;
NS1003 §55) apply."* Each relation is `ζ^A + ζ^B = 0`, a vanishing sum of length **2**; at a `2`-power
conductor those theorems say only that a vanishing sum is a union of antipodal pairs, which *is* the
relation. The content is additive in `ℤ/n` (`b_i + b_j − b_k − b_l ≡ n/2`), not a vanishing-sums
problem the corpus has closed before. Rewrite the "next step" so it is not advertised as one.

**12. `NOTE` — the fold test on §224, three results.** *(a)* `κ\barκ = 1`, so NS1003 §45's
Schmidt/Turyn field descent is **vacuous** here (the self-conjugate parameter is `1`), and §45 is itself
`[X]` on that route — drop *"§45's field descent, whose hypothesis is precisely a constant modulus datum
— which item 1 now supplies"*, or say that the datum is trivial. *(b)* "a flat set is far from Sidon":
distinct subset sums is NS1003 §31's census object; run the test before calling the corollary new.
*(c)* The one thing I could **not** find banked is the *reflection* `‖e_j‖^2 = ‖e_{M−j}‖^2`, i.e.
`e_j\bar e_j = e_{M−j}\bar e_{M−j}`: §32(a)/§49(d) supply the energy and §48 the sine product, but not
the symmetry `j ↔ M−j`. That is the survivor of §224; everything else in it is the banked toolkit.

### Verdict

`VERDICT: do not commit` — both sections were already committed, so findings 1–3 need the amending
erratum (§225, being written by the orchestrator) rather than an in-place rewrite; 4–12 are `FIX`es that
ride with it. **The prize is not proved.**

---

## R2. Standing gaps for the scout (`LANE_S_SCOUT.md`)

1. **The `j ↔ M−j` reflection of record energies** (R1.12(c)) — not found by this lane in NS1003
   §31/§32/§47/§48/§49 or O026 §137/§138/§144. Confirm or bank it; it is the only survivor of §224.
2. **The Galois-position carry `κ_g(s) = ⌊gs/n'⌋`** — §223's table recorded "not found", the
   orchestrator now reports it as Lane G's G8. The concordance should carry the *lane* files, not only
   O026/NS1001/NS1003: three of the four re-derivations so far were banked one lane over, not one note
   over.
3. **Coverage.** The buckets holding §205–§224 are the thinnest (`1`–`12\%`, several
   `sampled_not_swept`). Until they are swept, "not found" is weak evidence and every `[P]` stays
   presumed banked.

**The prize is not proved.**
