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

---

## R3. Review of the §225 draft (erratum and attributions, first round of the gate)

*2026-09-20. Draft at `scratchpad/sec225.md`, sent before commit — the gate working as designed. Checked
hardest, per the orchestrator: item 10 (the census) against O026 §162, §164, §167; item 1 (Lane G's
degree count) against §206.3; item 3 (Lane A's `p_a ≤ 1`) against A7.2; item 9 (the one-line reflection).*

**1. `NOTE` — item 1 confirmed, independently.** With `ψ = A/B`, `Φ(x,y) := A(y)B(x) − A(x)B(y)` has
bidegree `≤ (m,m)` and vanishes on `y = x`, so `Φ = (y−x)Δ` with `\deg Δ ≤ (m−1,m−1)`, and
`Φ(x,ωx) = (ω−1)\,x\,Δ(x,ωx)` with `\deg_xΔ(x,ωx) ≤ 2m−2`. **§206.3 does write "`x·`(degree `≤ 2m−2`)"**
(note line 3508), so §222.1 did drop the factor and the attribution is exact. The "`2m−1` bites only at
`k = 1`" claim verifies: `p\,m(m−1) − (M−1)(2m−1)` at `p = 2k`, `m = M/k` is `2M/k − M − 1`, positive iff
`k = 1`. The Artin descent is hypothesis-preserving: `F ⊂ cμ_M ⟹ F^d ⊂ c^dμ_{M/d}`, so `\tilde M = M/d`,
`\tilde m = m/d`, **`\tilde k = k`**, `\tilde p = p`, terminating at `\tilde m = 1`; and `\mathrm{char}F ∤ M`
gives `\mathrm{char}F ∤ d`, which is what Artin needs. Separability from one `m`-point fibre: correct.

**2. `BLOCKING` — item 1, last clause.** *"The polygon is never used: R^{rel} needs only '`m` distinct
points inside one coset of `μ_M`', so **it applies to the virtual cliques of §219.1**."* §219.1's virtual
clique is `M` points of a fibre `f^{-1}(c)` of size `eM` — a **partial** fibre, not a full one, so the
count is not the one R^{rel} proves. Redone for partial fibres of size `s = M` with `\deg f = eM`:
`p·M(M−1) > (M−1)(2eM−2)` needs `p ≥ 2e` **distinct** virtual cliques — and for `e = 2` §219.2 proves the
flat point is *unique* (`p = 1`). Delete the clause, or restate it with the partial-fibre count and the
`p ≥ 2e` threshold, marked `[D]`.

**3. `FIX` — item 10: the structural reading is right, and the decisive evidence is missing.** I confirm
Lane A. The proof the draft should quote is **§167**, which gives the five-set pencil's own census in
closed form as `5\binom{124}{60}` (layer 2) `+ \binom{123}{59}` (layer 3) `+ 0` — **no layer-0 term at
all** — while §162(b) writes `\binom{128}{62}(1 + 5·0.0634 + 0.03)`, and `\binom{124}{60}/\binom{128}{62}
= 0.06337`, `\binom{123}{59}/\binom{128}{62} = 0.03066` **exactly**. So the leading `1` is demonstrably
not the five-set pencil's own capture: it is the free base layer, and §162(e)'s layer list ("base, one
certificate per layer-1 set, five per set at layer 2") charges it generally. §217's "the main term
`2.03\,C_1` is free for every line" is the same unit (`\binom{128}{63} = 2.032\,C_1`). The draft is
overriding a **bolded** corpus sentence — §164 says "layers `0, 1, 3` negligible (base needs
`e_1(S) ∈ μ_{256}`, impossible by the parity principle)" — so it must quote that sentence and say
precisely that it is about the `π`-pencil's own base-layer *capture*, not about the free rank-one family.

**4. `NOTE` — item 10, every figure checks.** `C_0/C_1 = n'/(k'+1) = 128/63 = 2.0317`; Lane A's row
`\binom{128}{63} + 5\binom{124}{61} + \binom{123}{60} = (2.032 + 0.645 + 0.063)C_1 = 2.740\,C_1`, i.e.
`1.3485\,C_0`; `1.953 × 2.0317 = 3.968 ≈ 3.97\,C_1`; `13.28/3.97 = 3.345 = 2^{1.742}` (**`3.35×`,
`1.74` bits**); `13.28 − 3.97 = 9.31\,C_1`. `C_0 = \binom{n'}{k'+1}` **is** the right unit for both, and
is applied to both. One caveat to state: Lane A *recomputed* the `π`-pencil's layer-2 ratio as `0.953`
where O026 §164's own bookkeeping gives `0.94` / `0.936` — a `2\%` gap; the draft prints `0.953` with no
mention of it.

**5. `FIX` — item 3's gloss.** A7.2's hypothesis is **depth `M' = 1`** (the theorem quantifies over
`M' < M'' ≤ M`, and `p_a` is `M'' = 2`), not "`e_1(T) ≠ 0`". `e_1 ≠ 0 ⟹` depth `1`, not conversely.
Write "primitive (depth `1`)". *The counterexample is real:* a depth-`2` base at `M = 4` is a union of
four antipodal pairs, `p_a = 4`, `‖e_1‖^2 = 8 − 2p_a = 0`, and `4R_2 + R_3 = 48 + 4E_2 + E_3 − 112` gives
nothing. Load-bearing, as the item says.

**6. `NOTE` — item 9 confirmed, and it is cleaner than the draft states.** `\bar e_j := e_j(T^{-1}) =
ε^{-1}e_{2M−j}` is a symmetric-function identity over any field, so `e_{2M−j} = ε\bar e_j`; flatness at
the index `M + (M−j)` gives `e_{2M−j} = κ\,e_{M−j}`; hence `e_{M−j} = (ε/κ)\bar e_j` and
`\bar e_{M−j} = ε^{-1}κ\,e_j`, whose product is `e_j\bar e_j` — **`ε` and `κ` both cancel identically**.
No modulus, no CM field, no place, no Kronecker. §224's entire `L^2` method section is decoration for
this line, which is what the item says. `⟨any⟩` is correct.

**7. `FIX` — item 9's inference, and a dropped hypothesis.** *"`⟨any⟩`, and therefore vacuous over
`𝔽_r`"* is a non sequitur: `⟨any⟩` does not imply vacuous. The right statement is that the identity is a
**formal consequence of flatness and the mirror, hence independent information nowhere**; what makes
§224.3–4 non-empty is the *counting* step (`A_j(0) ≥ \binom tj`, positivity of `A_j(n/2)`), which needs
characteristic `0`, and that is exactly what `𝔽_r` lacks. Also: R1's finding 5 — that §224.2's passage to
`A_j` counts needs **`n` a power of `2`** (`\{ζ^a\}_{a<n/2}` a `ℤ`-basis; NS1003 §32(a) states it, §224
drops it) — has disappeared from the draft. Restore it as its own `[X]` item; without it §49(d) is not
available either.

**8. `FIX` — item 7, "transfers to an `𝔽_r` base unconditionally".** Not unconditional: it needs
`\mathrm{char}\,F ∤ M`, the same hypothesis item 1 names, or `μ_M` is not `M` points. State it once,
globally, at the head of the section.

**9. `FIX` — item 11 needs the memory caveat.** `HANDOFF_20260920_LANES.md` §1: "everything in §211,
§213, §215 and Lane I's I6 is **quoted from memory, unverified**." Wei's `d_r = n−k+r` (an MDS
statement) and "Metzner–Kapturowski is vacuous by exactly two columns" inherit that; mark them `[D]`/
memory-quoted, not `[P]`.

**10. `FIX` — the parametric rule, first application.** Item 10's numbers are legitimate *as a report of
a banked computation*, but §225 is an erratum, not the instantiation section. Give the statement
symbolically — `\mathrm{census}(P) = C_0\big(1 + Σ_{j≥1}λ_j(P)\big)` with `C_0 = \binom{n'}{k'+1}`,
`C_0/C_1 = n'/(k'+1)`, budget `B` — and put `n' = 128`, `k' = 62`, `λ_2(π) = 0.953`,
`λ_2(\text{5-set}) = 0.317`, `λ_3 = 0.031`, `B = 6.54\,C_0` in one indented line marked *(instantiation:
prize parameters)*. The same for `μ_{256}`, `8193` and `\binom{128}{62}` where they appear in items 1–9.

**11. `FIX` — the lead paragraph undercounts.** "*three needed correction, two were already banked, one
whole constant was wrong*". There are **five** `[X]` corrections (items 2–6), plus the tags (7), the
attributions (9) and the census (10).

**12. `NOTE` — tag in place.** "Step B, not (Rank-core), is now the critical path" is a `[D]` judgement
sitting inside an `[X]` item; mark it `[D]` where it stands. Also: item 9's parenthetical "(`‖e_j‖^2 =
R_j − R'_j`, with `D_l, D'_l` the disjoint equal-sum and antipodal-sum pairs)" mis-states NS1003 §49(d)/
§32(a), whose `R_j, R'_j` range over **all** ordered pairs, not disjoint ones — the disjoint objects are
§224.4's own `E_k, R_k`. Fix the parenthetical.

### Verdict

`VERDICT: commit with the FIXes` — after finding 2 (the "applies to the virtual cliques of §219.1"
clause) is deleted or restated; that one is `BLOCKING`. Item 10's structural reading is **confirmed
independently** and its four derived figures all follow. **The prize is not proved.**

---

## R4. Review of the §226 draft (geometry lane: envelope criterion, twist dichotomy)

*2026-09-20. Draft at `scratchpad/sec226.md`, scout verdict already folded in. Checked against
`LANE_G_GEOMETRY.md` G2.1 (line 124), G15 (line 576) and the round-3 state block.*

**1. `NOTE` — item 1 verified.** Forcing gives `AU, BU ⊆ ⟨c_1⟩`, so `ν ↦ (α,β) ∈ F^2` is injective on
`U = μ_2(Λ_c)` and `\dim U ≤ 2`. This is G6.1's "`Σ_c/K_0 → F^2` is injective" transplanted; the
`⟨any⟩` tag and both fold/place lines are right. Nothing new, as the item says.

**2. `FIX` — item 2 is two statements of different status under one `[P]`, with no field tag.**
*"At `e_2 = 2` the criterion is vacuous for every subspace"* is `[P]` `⟨any⟩` and trivial. *"a Schubert
condition of expected codimension `(e_2−2)(m−j−1)`* is `[D]`. **The number is right**: for linear maps
`F^{\dimΛ_c} → F^{e_2}` the rank-`≤2` determinantal locus has codimension
`(e_2−2)(\dimΛ_c − 2) = (e_2−2)(m−j+1−2) = (e_2−2)(m−j−1)` ✓. **But "expected" is load-bearing**: the
twists are a *finite* set of `\binom{n_2}{2j}` split locators, not a generic family in the matrix space,
so no codimension statement transfers to them. Item 3's census is precisely the rigorous substitute —
say that in item 2, so the reader does not read the codimension as a count.

**3. `FIX` — item 2 needs `j ≤ m−1`.** At `j = m` the formula is negative and `\dimΛ_c = 1` makes the
criterion vacuous again. Write `(e_2−2)\max(m−j−1,\,0)` or restrict the range.

**4. `FIX` — item 3's threshold `e_2 ≤ 4j+3` is correct but unmotivated; supply the line.** If every
`3×3` minor vanishes *identically* as a form, then `\dimμ_2(W·F[Z^2]_{≤2(m−j)}) ≤ 2` for **every** `W`,
not only the split ones. Summing over a basis of `F[Z]_{≤2j}` (dimension `2j+1`): the subspaces span
`μ_2\big(F[Z]_{≤2j}·F[Z^2]_{≤2(m−j)}\big) = μ_2(F[Z]_{≤2m})`, which is the image of a hyperplane of
`K_2 = F[Z]_{≤2m+1}` and so has dimension `≥ e_2 − 1`. Hence `e_2 − 1 ≤ 2(2j+1) = 4j+2`, i.e.
**`e_2 ≤ 4j+3`** ∎. Otherwise some minor is a non-zero cubic and G2.1 applies. Two lines; without them
the threshold looks pulled from nowhere.

**5. `NOTE` — the census count verified.** G2.1 (`Q ≠ 0` of degree `D` on `F[Y]_{≤m}` contains at most
`\binom{n'}{m} − \binom{n'−D}{m}` split locators) at `D = 3`, `m → 2j`, `n' → n_2` gives exactly
`\binom{n_2}{2j} − \binom{n_2−3}{2j}` ✓. And `1 − \binom{n_2−3}{2j}/\binom{n_2}{2j} =
1 − ∏_{i<3}(1 − 2j/(n_2−i)) ≤ 6j/(n_2−2)`, so `O(j/n_2)` is a valid bound (not only an asymptotic).
G2.1's proof is characteristic-free — its own consequence note says so — so `⟨any⟩` holds for item 3.
"Forced `⟹` every `3×3` minor vanishes", so forced twists lie in the zero set of *any* one non-zero
minor: the direction of the inclusion is right.

**6. `BLOCKING` — item 3's conclusion, read against item 4.** *"So: the first global bound at cubic
order, and it reduces **(D′₂)** to the case of bounded envelope rank."* Items 1–3 bound `𝔉_j`, the
**forced-twist count**. Item 4 then states that Step B does not consume `𝔉_j` but the twisted census
`Θ_j`, and calls `𝔉_j` "simply the wrong bookkeeping". So item 3, as worded, advertises a reduction of
a quantity the same section declares not to be the one needed. **Restate:** *"reduces the forced-twist
count `𝔉_j` to the case of bounded envelope rank; the bridge from `𝔉_j` to the census `Θ_j` that Step B
consumes is (D′₂-dom′), which is `[C]`."* Without that, §226 reads as a reduction of Step B's input.

**7. `FIX` — item 4's retraction is honest but buried.** The reason items 1–3 survive ("`𝔉_j` is small
there") sits in a parenthesis after the retraction. Put it first and in its own sentence: *items 1–3 are
statements about `𝔉_j` and are unaffected, because the counterexample has `𝔉_j` small and `Θ_j` flat;
what fails is the identification of the two.* That is what the reader needs to see.

**8. `NOTE` — parametric rule respected.** No prize constant appears in a statement or proof of §226;
the header's claim holds. `n_2 = 2n'`, `M_2 = M/2` are declared in the setting line.

### Verdict

`VERDICT: commit with the FIXes` — finding 6 is the one that must change before commit; 2, 3, 4, 7 are
wording and a missing derivation. **The prize is not proved.**

---

## R5. Review of the §227 draft (arithmetic lane: the window gate over `𝔽_q`)

*2026-09-20. Draft at `scratchpad/sec227.md`. The lane's two self-demotions in item 1 are the right
instinct and are well sourced; the surviving items 2–3 do not yet stand up.*

**1. `BLOCKING` — item 3's instantiation contradicts item 2's statement.** Item 2's floor is
`q^{2/n'}`; at `n' = 64` that is `r^{2/64} = r^{1/32}`. The draft writes **`r^{1/64} = 15.80`**.
`\log_2 15.80 = 3.982`, so `15.80 = r^{1/32}` for `r ≈ 2^{127.4}` — the *value* is right for `2/n'` and
the *exponent as printed* is wrong (`r^{1/64} ≈ 3.97`). It is the only number a reader can check, and it
is the one carrying "the first case is closed".

**2. `BLOCKING` — "at `(M,e) = (4,2)` the mass is `wt ≤ 8`" is unjustified.** `t = \lvert T\rvert = eM
= 8`, so the claim asserts `w ≤ 1` — that `T` meets every coset at most once. §219.4(iv) lists the
surviving `(4,2)` profiles as `(3,1,1,1,1,1)`, `(2,2,2,1,1)`, `(2,2,1^4)`, `(2,1^6)`, `(1^8)`: `w = 3`
and `w = 2` occur. The arithmetic across the reach confirms the silent assumption — `(4,2) → 8`,
`(4,3) → 12`, `(8,2) → 16` are all exactly `eM`, i.e. `w = 1` throughout. Either `w` is not clique
concentration (then define it at first use), or the `(4,2)` closure needs a separate input (A7.2, the
spread inequality) to force `w = 1`, and that input must be stated. As written, **the first case is not
closed**.

**3. `BLOCKING` — the floor identity "at every level" rests on an unstated `h_a`.**
`2\lvert J_a\rvert/h_a = 2/n'` with `\lvert J_a\rvert = M/2^{a+1}` forces `h_a = n'M/2^{a+1} =
n'\lvert J_a\rvert`. If the tower's conductor halves with the period, `h_a = n'M/2^a`, the exponent is
`1/n'`, not `2/n'`, and every figure moves by a square. Write `h_a` explicitly in item 2; the whole
"governed by `n'` alone" reading depends on it.

**4. `BLOCKING` — "the mass is at most `wt` because the condition lives on the first record block — a
short sum" is a slogan, not a proof.** "Mass" is never defined, what it bounds is never said, and no
derivation is given, yet item 2 carries `[P]`. Supply the argument (what the short sum is, why its
number of terms is `≤ wt`, and how that yields the `𝔓`-adic norm bound against `q^{2\lvert
J\rvert/h}`), or downgrade item 2 to `[C]`. The orchestrator asked this question directly; the answer as
the draft stands is: slogan.

**5. `FIX` — item 3 carries no field tag, and "`n' = 64` at that level" is unreconciled.** With
`n = Mn'` and `M = 4`, `n' = 64` gives `n = 256`, not the prize conductor. Say at which conductor the
gate is being applied, and what licenses the descent to it — especially since the `[D]` paragraph's own
lesson is "aim at the lowest conductor", which makes the choice of conductor the load-bearing move.

**6. `NOTE` — item 1 checks.** `e(p) = \min\{e : 1 + 2^eℤ/n ⊆ ⟨p⟩\}`: at a completely split prime
`p ≡ 1 \bmod n`, `⟨p⟩ = \{1\}`, so `2^eℤ/n = 0` and `e(q) = m` ✓ — "no shell closes at all" is right.
The two demotions (NS1003 §65(c) through the fold, §48–§49 at the place) are the best-sourced part of
the draft, and the `[X]` is correctly placed on the lane's own proposal.

**7. `NOTE` — parametric discipline.** Both drafts keep the prize constants to marked instantiation
lines; §227's is item 3, which is where findings 1, 2 and 5 sit. No escaped constant found elsewhere.

### Verdict

`VERDICT: do not commit` — findings 1–4 are all inside the two `[P]` items. Item 1 (`[X]`, the two
demotions) is sound and could be committed on its own today. **The prize is not proved.**
