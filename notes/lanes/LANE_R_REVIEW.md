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

---

## R6. Review of the §228 and §229 drafts (Lane A: Step B parametrically; hubs, direction, layer-2 safety)

*2026-09-20. Read together, as asked, because §229.3 retracts a figure §228 carries in two places.
Verified against O026 §162(b)(d), §164, §165, §167, §169–§170 and Lane A's A11/A13 rows.*

### §229

**1. `NOTE` — item 1(a) is a proof, with three wording repairs.** `B_{c⊔\{x\}} = A_c − xB_c` is O026
§162(b) verbatim ("any field, no polygon needed") ✓. Degrees: for `\lvert F\rvert = 2j+1` the deleted set
`c` has `2j` points, `C_c` is monic of degree `2j`, so `A_c` is **monic of degree `j`** and
`\deg B_c ≤ j−1`; hence `B_F = A_c − xB_c` is monic of degree `j` ✓ and `q \mid B_F` forces
`j ≥ \deg q` ✓, i.e. `\lvert F\rvert ≥ 2\,\mathrm{codim}K + 1` ✓. *(i)* The draft never says
`\lvert F\rvert = 2j+1`, so "monic of degree `j`" arrives unexplained. *(ii)* `j` collides with §228's
layer index — they do coincide for a hub, but say so. *(iii)* The count needs `B_F ≢ 0`; `B_F ≡ 0` iff
`C_F` is even, i.e. `F = −F`, in which case `q \mid B_F` holds vacuously. Exclude it (O026 §162(b)'s
closing clause is the same phenomenon).

**2. `FIX` — item 1(b)'s identity is right; the parity is not addressed.** From
`C_{F⊔F'} = C_FC_{F'}` and `C = A(X^2) + XB(X^2)`: even part `A_{F⊔F'} = A_FA_{F'} + YB_FB_{F'}`, odd
part **`B_{F⊔F'} = A_FB_{F'} + B_FA_{F'}`** ✓ — exactly as claimed, and the divisibility closure
follows ✓. But two *odd* hubs union to an **even** set, where `B` is no longer monic (`\deg ≤ h−1` for
`\lvert F\rvert = 2h`) and can vanish. So (b) is closure of the *condition* `q \mid B_\bullet`, not
closure of the class of odd hubs that (a) measures. One sentence fixes it; as it stands (a) and (b) are
about different parities and the reader will not notice. *(For even `\lvert F\rvert`, the same count
gives `\lvert F\rvert ≥ 2\deg q + 2`, so minimality is still attained at odd — worth stating.)*

**3. `FIX` — item 1(c) is a proof, with an instantiation inside it.** `q \mid (Y+τ)\tilde W_S` and
`Y+τ` has one root, so at least `\deg q − 1 ≥ 1` roots of `q` are roots of `\tilde W_S`, i.e. labels of
`S` ✓ (true for repeated roots too). The collapse "a root of `q` in `S` ⟹ rank one, one certificate" is
**banked — O026 §162(d)**, "`\mathrm{ev}_{y'}` with `y' ∈ S` makes the rows proportional; §146(a)'s
mechanism, one certificate" — cite it. But "**since `\deg q = 2 > 1`**" is the instantiation
(`\mathrm{codim}K = 2`) written inside a statement the header calls parametric: write `\deg q ≥ 2`.
With these three repairs (a)(b)(c) do carry the `Θ(1)` classification and the Tier 1 flag is answered.

**4. `BLOCKING` — item 4's provenance claim is false.** *"the non-polygon `τ`-fibre ('`≤40/≤20`') and
the `I`-fibre ('exactly `4`'), both measured at `n' ≤ 32`."* **O026 §165 computes both exhaustively at
conductor `256`** — "exact fibres at conductor 256 (all `170{,}688{,}000` pair-free `4`-twists): the
record-ratio invariant `τ = e_3/e_1` has fibres `8064` exactly at the `256` polygon points and at most
`40` sets (`20` classes) elsewhere, and the `β = 0` invariant `I` has every fibre of size `4`". That is
the prize conductor, not `n' ≤ 32`. The item's point (they are `n'^0` *by assumption*, i.e. not
re-derived parametrically) survives and is worth making — but not with a false measurement record, and
especially not in the same draft as §228.3's lecture about constants measured at small conductors.

**5. `BLOCKING` — "`2.98 = 2/(ρσ)`" does not compute.** At the prize, `ρσ = (65·63)/128^2 =
4095/16384 = 0.249939`, so `2/(ρσ) = 8.0020` and `\log_2\!\big(2/(ρσ)\big) = 3.0004`. Neither is `2.98`.
The nearest candidate I can construct is the distance from the proved multiplier to the true fibre,
`\log_2(f_π^{-1}) − \log_2\big((2/(n'−m+1))^{-1}\big) = 8.023 − 5.087 = 2.94`. Say which quantity `2.98`
is and recompute it.

**6. `BLOCKING` — two of the four figures are undischarged.** `2/(n'−m+1) = 2/68 = 2^{-5.0875}` ✓
verified exactly (`m = 61`). `0.45 = 5.54 − 5.09` ✓ and `7.40 − 5.087 = 2.313` (the draft prints
`2.32`). **But `2^{-5.54}` (mean) and `2^{-7.40}` (maximum) are nowhere derived** — not in the draft, not
by a citation. They are the load-bearing inputs: "`0.45` bits to closing layer-2 safety", the headline of
the section, is *entirely* a statement about `2^{-5.54}`. Show the derivation or the anchor.

**7. `BLOCKING` — the conditional's quantifier.** The arithmetic is right: one root instead of two gives
`1/(n'−m+1) = 2^{-6.087}`, and `6.087 − 5.54 = 0.547 ≈ 0.55` bits of slack ✓. "Average" is the correct
quantifier **if and only if** the safety requirement is the one on the *mean* multiplier, because only a
sum over `S''` tolerates an average hypothesis. As written — *"needs `2^{-5.54}` on the mean multiplier
(`2^{-7.40}` at the maximum)"* — the parenthetical reads as a **second necessary condition**, and against
that an average hypothesis closes nothing (the maximum gap stays `2.31 − 1 = 1.31` bits). Say explicitly
whether `2^{-7.40}` is an alternative *sufficient* route or a second requirement. Until then "layer-2
safety closes" is an overclaim.

**8. `NOTE` — item 5 is confirmed, and its better half is exact.** The captured-fraction factor is
exactly `\frac{68}{60}·\frac{63}{66} = 1.081818` — `\binom{127}{60}/\binom{127}{59} = 68/60` for
`\lvert S\rvert = 61` against `60`, and `\binom{128}{62}/\binom{128}{63} = 63/66` for the unit change —
i.e. **`+8.18\%`** ✓, and `1.081818 × 0.94120 = 1.01820 = 0.9527/0.93571` ✓. The `−5.88\%` half is a
*measured* ratio (`289.7/307.8`), not derived, though it is consistent with one more label to avoid
(`18·17 = 306` against `17.5·16.5 = 289`). **Print `(68/60)(63/66)`** rather than the two percentages;
that half can then be `[P]`, and §225.10's caveat gets an in-place marker rather than a standing doubt.

**9. `FIX` — item 3's instantiation is asserted, not shown.** *"(instantiation: reproduces the layer
ratio `0.9527` exactly)"* is the **only** evidence that `f_π = (r−2)/n'^2` is right rather than §228's
`1/n'`, and it retracts a number that is already committed. Show the arithmetic.

### §228

**10. `NOTE` — item 1 verified exactly.** `w_j = \binom{n'−2j}{r−j}/\binom{n'}{r} =
(r)_j(n'−r)_j/(n')_{2j}` ✓ (falling factorials, one line). At the prize (`n' = 128`, `k' = 62`,
`r = 65`, `C_0 = \binom{128}{65} = \binom{128}{63}` ✓): `w_2 = (65·64·63·62)/(128·127·126·125) =
0.063465`, which **reproduces O026 §162(b)'s `0.0634`** and Lane A's `5w_2 = 0.3173`, `w_3 = 0.0310` ✓.
`ρσ = 0.24994 ≈ ¼` ✓. *Query:* why is item 1 tagged `⟨0⟩`? The identity is a binomial count and
Theorem E's equality case is `⟨any⟩` (§206.3). Justify or re-tag.

**11. `BLOCKING` — item 6's `m` is undefined and collides.** `w(p,e) = \binom{n'−p}{m−e}/\binom{n'}{m}
≈ ρ^eσ^{p−e}` requires `ρ = m/n'`; §228.1 sets `ρ = r/n'`; and §229 uses `m` for the **pair-part size**
(`m = 61`, against `r = 65`). `m` is never defined in §228. Either `m = r` — in which case say so, and
§229's `m` needs a different letter — or item 6 is not "the case `p = 2e`" of item 1 and the claim "the
two gradings are one" does not follow. *(The grading itself is fine: `j_I = p−e−1 = 2j−j−1 = j_A − 1` ✓,
and `j_A = 0 ↦ j_I = −1` ✓.)*

**12. `BLOCKING` — item 5's equality clause is killed by §229.3, and the drafts contradict.**
§229's correction is arithmetically right: the mechanism needs the product condition **and** `y_3 ∈ S`,
so `f_π = \frac1{n'}·\frac{r−2}{n'} = \frac{r−2}{n'^2}` ✓ (`\Pr[y_3 ∈ S] = (r−2)/n'` for a random
`(r−2)`-subset). Consequences for §228: item 2's fibre `1/n'` is wrong, and item 5's *"with equality for
the `π`-pencil" is **false*** — the `π`-pencil sits a factor `(r−2)/n'` below the bound. **I7.2 itself
survives and is correct**: with `\gcd(s,N) = 1` the translation `S ↦ S+t` shifts `ΣS` by `st`, every
orbit is free (`st = 0 ⟹ t = 0`), so the fibres are exactly `\binom Ns/N` ✓; and at rate `½` on a
`2`-power polygon `r` is odd, so `\gcd(r−2,n') = 1` ✓ (`63` against `128`).

**13. `NOTE` — items 3 and 5's other figures verified.** Crossover: hub `≈ (2h+\tfrac32)4^{-h}` peaks at
`h = 2` with `0.34375`, `π ≈ n'/128` at rate `½`, so `n'_× ≈ 44` ✓. Catastrophe: `w_2·n'(n'−2)/2 =
0.063465 × 8064 = 511.8 ≈ 512\,C_0` ✓ and `512/6.54 = 78.3 ≈ 78×` ✓. *Caveat on item 3's lecture:* O026
§165's fibres are at conductor `256`, so "verifications were run at `n' = 16, 32, 64`" is too broad —
it is the **extremality** claim that was checked at `32`. Narrow it (and see finding 4).

### Ordering, and verdicts

**Ordering.** Neither draft is committed, so there is no reason to commit a number the next section
retracts. **Fold §229.3's `f_π = (r−2)/n'^2` into §228.2 and §228.5 now**, drop item 5's equality clause
(keeping I7.2, which is untouched), and let §229.3 record the correction as history rather than as a live
`[X]` against a section committed minutes earlier. If the orchestrator prefers the chronological record,
the alternative is an inline forward `[X]` in §228.2 *and* §228.5 — but not the current state, where
§228.5 asserts a proved equality that §229 disproves.

`VERDICT (§228): do not commit` as is — finding 12 (the equality clause) and finding 11 (`m`) are both
inside `[P]` items. With §229.3 folded in and `m` fixed, items 1, 3, 4, 6 are sound and well checked.

`VERDICT (§229): do not commit` — findings 4, 5, 6, 7 are inside `[P]`/`[D]` items, and 6 is the
section's headline. Item 1 (the hub classification) is a genuine theorem and, with the three wording
repairs of findings 1–3, could be committed on its own today; item 5 is confirmed.

**The prize is not proved.**

---

## R7. §227 second pass, the scout's corrections adjudicated, and a reviewer error conceded

**0. `[X]` My own B1 was wrong — conceded, with the cause.** The prize field is **`r ≈ 2^{255}`**
(O026's own text; and `ε^*\lvert𝔽\rvert = 2^{126.857}` with `ε^* = 2^{-128}` gives `\log_2 r = 254.86`).
So `\log_2 r/64 = 3.982` and `r^{1/64} = 15.80` ✓, while `r^{1/32} = 249.7` — the next gate up, as the
lane says. **My error:** I back-solved `r` from the claim under review (assuming `15.80 = r^{1/32}`)
instead of anchoring it in the corpus, and I took `n' = 64` from the first draft's own prose. That is
exactly the failure mode this lane exists to catch. *Rule added to R0: anchor every constant in the
corpus before using it to check a draft; never infer it from the draft.* **A contributing cause worth
fixing in the note:** `r` is the *field size* in §227 and `n'−k'−1 = 65` in §228/§229; `q` is the field
size in §227 and the *ideal generator* in §229.1. Two collisions in three consecutive sections.

**1. `NOTE` — B2 verified, with one elided step.** `t = 8` and `p_a = 4` force `T = −T` ✓; `S^2` is
`4` distinct points (`S` pair-free) ✓; `α_1 = 2e_1(S^2)`. **The elided step:** `2` is a **unit at `𝔓`**
(`r` odd), so it divides out and `μ ≤ 4`. Without it `‖c‖_2^2 = 4·2^2 = 16 > 15.80` and the case fails.
Add the clause.

**2. `FIX` — item 3 does not use item 2's bound.** At `a = 1` it uses the **exact** `‖c‖_2^2 =
p_a·4 + (t−2p_a) = t + 2p_a` (`14` at `p_a = 3`, `16` at `4`), not `w_at = 2t = 16`, which would fail at
`p_a = 3` too. State the gate as `μ(α_a) < q^{2/n'}` with `μ ≤ w_at` as a corollary; otherwise item 3
does not follow from item 2 as written.

**3. `BLOCKING` — the `⟨0⟩` tag contradicts item 3.** Item 2 is tagged `⟨0⟩`; item 3 says `(4,2)` closes
"**with no `⟨0⟩` input at all**" while resting entirely on item 2. One must give. My reading: a field tag
records *where the statement holds*, not which tools the proof uses. The conclusion is about a base over
`𝔽_q` (the lift being licensed by `D(𝔓) = 1`), so item 2 is **`⟨r⟩`, proved by an archimedean estimate
on the lift** — otherwise every lift-and-estimate theorem in the programme becomes `⟨0⟩` and the tag
stops meaning anything. Revert to `⟨r⟩` with the proof route named.

**4. `FIX` — the `63×` is not checkable.** Name the two quantities compared. It decides where the `⟨r⟩`
side can help, so it cannot be a bare figure.

**5. Tension 1, adjudicated — (b) must be narrowed, *and* Lane A does have completeness, from
elsewhere.** O026 §167's Fence is explicit: "the completeness of hubs as the structural solutions is the
(α)/`ℂ`-classification". **Closure under `⊔` is not exhaustion**, so item 1(b)'s "Completeness is
proved" is not supported by the identity it cites. **But the draft proves completeness in its own
preamble:** the criterion `∃x ∈ ℙ^1 : q \mid (A_c − xB_c)` together with (a)'s identity says every forced
twist `c` extends to `F = c ⊔ \{x\}` with `q \mid B_F` — an odd hub. So: narrow (b) to *"closure under
disjoint union is the identity `B_{F⊔F'} = A_FB_{F'} + B_FA_{F'}`"*, and move the completeness claim up
to the criterion, where it *is* proved, noting the one exception `x = ∞` (`q \mid B_c` itself, `F = c`
even). Then item 1's headline survives, sourced correctly.

**6. Tension 2, confirmed — the caveat must be attached.** O026 §170's own text: "over `ℂ` this forces
the dihedral form by the parity principle on the cross-ratio identity — **stated, not proved here**; over
`𝔽_r` maps with `≥ 4` incidences outside the dihedral group are the accidents", and its Fence: "(a), (b)
proved **except the `ℂ`-rigidity of four polygon incidences, which is stated as a lemma to prove**". So
(Step B-2) inherits a `[C]` step **and** an accident term, and §229.3's "`0.45` bits to closing layer-2
safety" must read *conditional on §170's `ℂ`-rigidity lemma and modulo the `≥ 4`-incidence accidents*.
§229.4 already carries the accident term — and its `8n'^6 = 2^{45}` matches §170's `2^{45}` exactly ✓ —
but not the `ℂ` gap.

**7. Scout's three corrections to §228: accept all.** (i) demotes item 1's headline — it is A5.1 divided
by `C_0`, with `5\binom{124}{60}` and `7\binom{122}{59}+\binom{121}{58}` as the `h = 2,3` instances of
the draft's own formula; new is only the grading by `j` and the `(ρσ)^j` asymptotic. Say that, and keep
the §145(b) warning. (ii) "A5.1, restated in I7.1" ✓; `j_I = j_A − 1` stands (I verified it). (iii) I7.2
is banked at prime modulus (NS1003 §51(f)); the `\gcd(s,N) = 1` composite form is new — and my check of
its proof stands (all translation orbits are free because `s` is invertible).

**8. §225.10, proposed in-place marker.** The scope error is **§164's**, not §167's:
> *"Marker (from §229/§230): O026 §167(b) is scoped — 'So **among ideal pencils** the five-set pencil is
> extremal' — and is correct as written. The unscoped comparison is O026 §164's summary line, which sets
> the five-set pencil's **full census** against the `π`-pencil's **layer-2 alone**. The correction above
> stands; the corpus statement it appears to contradict does not. The `2\%` gap recorded here is
> reconciled in §229.5: `(68/60)(63/66) = 1.0818` (bookkeeping `\lvert S\rvert = 61` against `60`, unit
> `\binom{n'}{k'+1}` against `\binom{n'}{k'}`) against the multiplier ratio `289.7/307.8 = 0.9412`.
> Quote `0.953`."*

### Verdicts

`VERDICT (§227 v2): commit with the FIXes` — findings 1–4 (the unit-at-`𝔓` clause, the `μ` vs `w_at`
statement, the `⟨r⟩` tag, the `63×`). Finding 3 is the one that must change: as it stands items 2 and 3
contradict each other on the tag.

`VERDICT (§228): do not commit` — R6 findings 11 and 12 stand, plus the scout's A5.1 attribution, which
demotes item 1's novelty claim.

`VERDICT (§229): do not commit` — R6 findings 4, 5, 6, 7 stand; item 1(b) must be narrowed and the
completeness claim re-sourced to the criterion (finding 5 above); §229.3 must carry §170's `ℂ` caveat
(finding 6). Item 1 with those repairs, and item 5, are sound.

**The prize is not proved.**

---

## R8. Review of the §246 draft (deconvolution adjudicated; retracts §245.4, committed `5375f68a`)

*Checked against §245.4 as committed, O026 §137(c)/§138(c), Lemma G2.2 (`LANE_G_GEOMETRY.md` line 194)
and §241. The retraction's **conclusion** is right; one of its two legs is not, and the headline is.*

**1. `NOTE` — 2(a) is a legitimate refutation of the quantifier as written, and the "strawman" worry is
unfounded.** §245.4 reads *"Let `A` be fixed with `A(0) ≠ 0` and let `B = Λ_T` be split …"* — both are
universally quantified, so a single pair `(A,Λ_T)` refutes it and the order is immaterial. "Fixed" does
no logical work; it would only matter if `A` had to be uniform in `B`.

**2. `BLOCKING` (strengthen) — but 2(a)'s *argument* is the weak one and is answerable; the sharp one is
available and closes the escape the orchestrator asked about.** As written, 2(a) says the clause is
vacuous because `A = ΩΛ^{-1} \bmod z^N` has degree `< N` and up to `N−1` nulls. That only kills *that*
`A`; a referee replies "then bound `\deg A`". The sharp version, which I verified:
 *(i)* **`\deg A ≥ a` is forced.** `\deg(AΛ) = t + \deg A` with leading coefficient `A_{\deg A}·1 ≠ 0`
 (`Λ` monic), and that degree lies inside the gap `[t, N) = [t, t+a)` whenever `\deg A < a`. So for
 `\deg A < a` the hypothesis is **unsatisfiable** and §245.4 is vacuously true — the only reading under
 which it survives, and it survives empty.
 *(ii)* **`\deg A = a` is achievable for every split `Λ`.** The gap conditions are `a` equations
 `Σ_iA_iΛ_{j−i} = 0`, `t ≤ j < t+a`, in the `a+1` coefficients of `A`; the `a×(a+1)` matrix has
 `Λ_{j−i} = 0` for `i < j−t` and `Λ_t = 1` on `i = j−t`, so it is triangular of full rank `a` and the
 solution space is a line. *(Solve downward from `j = t+a−1`; `A(0) ≠ 0` generically.)*
 *(iii)* Hence **every** `T`, periodic or not, admits a filter of the **minimum possible** degree `a`,
 and the clause then removes only `a` points from a set of size `t`. A generic non-periodic `T` with
 `t ≫ a` is not within `a + O(1)` of any `μ_M`-coset union. ∎
**The retraction is therefore total, not scoped — but for this reason, not the one given.** Print (i)–(iii)
in place of the "up to `N−1` nulls" sentence; it is the difference between a refutation and an assertion.

**3. `BLOCKING` — 2(b) does not refute §245.4's conclusion; it refutes Claim A, which is a different
statement, and the level is off by exactly one.** The sentence
> *"So even with the filter restricted — there, to the cofactor of degree `< qM` — the conclusion "`T` is
> a union of `μ_M`-cosets" is **false**"*

quotes §245.4's conclusion **with the exponent dropped**. §245.4 concludes *"a union of cosets of `μ_M`
… **with `M = 2^{⌈\log_2a⌉−1}`**"* — the `−1` is one half-coset level of slack, the same loss NS1003
§65's gap theorem carries. §138(c)'s counterexamples are `U = ⊔_{i≤k}x_iμ_{M'}`, `M' = M/2`: **unions of
half-cosets, i.e. sets that are periodic exactly one level down** — which is what §245.4's conclusion
already permits. Unless the draft computes the `a` belonging to §138(c)'s construction and shows
`2^{⌈\log_2a⌉−1} > M'`, item 2(b) establishes nothing about §245.4. What §138(c) *does* refute is
O026 §137(c)'s **Claim A** — *"for every coset-free `U` … **no** nonzero polynomial of the shape …"* — a
roles-reversed non-existence statement, not a periodicity conclusion. So the orchestrator's "both ends"
framing is wrong, and with it the **title**: "refuted at both ends" must go.

**4. `BLOCKING` — item 3's codimension inequality runs the wrong way.** *"`𝒦_γ` has codimension `≤ a` in
`F[z]_{≤t}`, so G2.2 gives … `≤ \binom{n−a}{t−a}`."* G2.2's bound **decreases** in the codimension
(`\binom{n−c−1}{t−c−1}/\binom{n−c}{t−c} = (t−c)/(n−c) < 1`), so codimension `≤ a` yields only
`\binom{n−c}{t−c}` at the *true* `c`, which is **larger**. The display needs codimension **exactly** `a`,
i.e. the `a` gap conditions independent — a rank condition on `M_u + γM_w`, and rank drops are precisely
the locus item 1 is about ("the scroll is linear iff the pencil has rank one"). At `S_γ ≡ 0` the bound
fails outright (`𝒦_γ` is everything, `\binom nt` certificates). Restate as: *`≤ \binom{n−c}{t−c}` with
`c = \mathrm{rank}(M_u+γM_w) ≤ a`, hence `≤ \binom{n−a}{t−a}` when the pencil has full rank `a`.*

**5. `NOTE` — the conventions in item 3 are right.** G2.2 is *"a subspace `Σ ⊂ K = F[Y]_{≤m}` of
codimension `c` contains at most `\binom{n'−c}{m−c}` split locators; equality for `Σ = H_{Y_0}`,
`\lvert Y_0\rvert = c`"*. Here `m = t`, `n' = n` (labels `μ_n`), `c = a`: **`\binom{n−a}{t−a}`** ✓ — the
draft's parametric form is the correct one in this note's conventions. Lane G's `a' := N−t` equals this
note's `a` because `t = N−a`, so the two reports agree and no translation is needed. The equality case
(`𝒦_γ = H_{X_0}` ⟺ Hankel rank `a` with Vandermonde factorisation ⟺ `f_γ` within distance `a` of the
code) is Kronecker's theorem and is correctly attributed.

**6. `BLOCKING` — item 4's Padé uniqueness is stated with a hypothesis that does not support its proof.**
*"If `SΛ_i ≡ Ω_i \pmod{z^N}` for `i = 1,2` with `\deg Λ_i + \deg Ω_i < N`, then `Λ_1Ω_2 = Λ_2Ω_1`."*
The proof needs `\deg(Λ_1Ω_2 − Λ_2Ω_1) < N`, i.e. the **cross** bounds `\deg Λ_1 + \deg Ω_2 < N` **and**
`\deg Λ_2 + \deg Ω_1 < N`, which the stated hypothesis does not give (`\deg Λ_1 = N−1, \deg Ω_1 = 0`
against `\deg Λ_2 = 0, \deg Ω_2 = N−1` satisfies it and breaks the conclusion). State the cross bounds.
**And then item 4 collides with item 1′:** in this note's budget (`\deg Λ ≤ t`, `\deg Ω < t`) the cross
bounds require `2t ≤ N = t+a`, i.e. `t ≤ a` — the unique-decoding regime, which item 1′ says is
*precisely not* where the census lives ("past it the module has genuine rank `2` and the ambiguity **is**
the scroll"). So "**§206.5's cores-and-padding dichotomy *is* Padé uniqueness**" cannot be asserted in
the regime the programme cares about without a separate argument. Either narrow item 4 to the
unique-decoding regime, or supply the extension.

**7. `BLOCKING` — item 7 is inconsistent with itself, in both directions.** *"Positive dimension `⟹`
deconvolution fails, but not conversely"* contraposes to **deconvolution `⟹` (GR_r)**, i.e. deconvolution
is the *stronger* statement. The next paragraph concludes **"(GR_r) implies the deconvolution bound over
`𝔽_r`"** — the opposite direction — and its own reasoning concedes the first: *"a pointwise extra
certificate must be paid for by a collision elsewhere"* says finite flatness permits pointwise
deconvolution failures and controls only the **aggregate**. Distinguish the two objects: *pointwise
deconvolution* (one `(line, Λ)`) and the *aggregate census bound*. (GR_r) gives the aggregate bound;
it does **not** give the pointwise one. Then "**Deconvolution … removes one obligation**" holds only for
the aggregate reading and must say so.

**8. `FIX` — field tags.** Items **1′, 2(b), 2(c), 7, 8** carry `[D]`/`[X]`/`[P]`/`[S]` with **no field
tag**. 2(a) is correctly `⟨any⟩` (a unit of `F[[z]]`, any field); 2(b) inherits §138(c)'s tag; item 4 is
`⟨any⟩` ✓ and says so; item 7 is `⟨r⟩`.

**9. `NOTE` — attribution.** Fitzpatrick 1995 and the blind-deconvolution citations are `[S]`
(memory-quoted) and **are not load-bearing**: item 1's three-names claim and item 8(ii)'s remark are
commentary; nothing downstream rests on them. Item 8(ii)'s observation that self-inversiveness (§219.2)
makes the classical spectral-factorisation ambiguity a **symmetry** is the one substantive remark there,
and it is the programme's own. Item 8(i)'s NS1002 §27 lead is new to the scout's index — flag it to S.

### Verdict

`VERDICT: block.` The single sentence that must change is 2(b)'s

> *"So even with the filter restricted — there, to the cofactor of degree `< qM` — the conclusion "`T` is
> a union of `μ_M`-cosets" is **false**"*

— it drops `M = 2^{⌈\log_2a⌉−1}`, and that dropped exponent is exactly the half-coset level §138(c)
inhabits. With it the "both ends" framing and the title fail. **The retraction of §245.4 itself is
correct and total**, on the strength of 2(a) alone once findings 2(i)–(iii) are printed. **The prize is
not proved.**

**Addendum to R8 (draft revised on disk: new item 0, `N → n−N` in items 1, 1′, 2(a)).**
*Item 0 verified and it is right.* `t = N−a` and `t = n−N−a` agree iff `n = 2N` ✓, and the instantiation
checks exactly: `n = 2^{20}`, `N = 2^{19} = 524288`, `a = 8193` give `N−a = n−N−a = 516095` ✓ both ways.
Item 0 also makes finding 4/5 of R8 convention-robust: in G2.2 the reading is `m = t` (locator degree),
`n' = n` (labels `μ_n`), `c = a` (gap conditions), so **`\binom{n−a}{t−a}` is correct under *either*
convention** — only the numerical value of `t` moves. The orchestrator's point 3 is answered: the
parametric statement is right, and Lane G's `a' := N−t` is this note's `a`. *Two malformed
cross-references in item 0 — "§1337's quadrature reading, §2335" — must be repaired.*
Findings 2, 3, 4, 6, 7 of R8 are unaffected by the revision and stand. Finding 6 sharpens: with
`\deg Λ_i ≤ t`, `\deg Ω_i < t` the cross-degree bounds need `2t ≤ n−N`, i.e. `1032190 ≤ 524288` at the
prize — **false**, and false precisely in the regime item 1′ identifies as where the census lives.

---

## R9. §246 revised — the (Minimal filter) completion, item 4's three lanes, the ns1010 harness, and the scoping question

**1. `BLOCKING` (small fix, supplied) — (iii) is not proved: the descent moves the window.** *"if the
kernel vector has `A_0 = 0` then `A/z` is a filter of degree `a−1` for the window one step lower, and the
descent ends either at a filter with non-zero constant term or at a constant."* The descent is internally
correct — `A = zA'` gives `[z^j](AΛ) = [z^{j−1}](A'Λ)`, so `A'` kills `[t−1, t+a−1)` — and it does
terminate (a non-zero constant would need `Λ_j = 0` on a length-`a` window of `Λ` itself, and `Λ_t ≠ 0`
keeps that from happening until `k = a`). **But the output is a filter for the window `[t−k, t−k+a)`, not
for `[t, t+a)`**, and §245.4 pins the window ("`a` consecutive zero coefficients **above degree `t`**").
So (iii) does not deliver an admissible filter for the stated hypothesis.
*Repair, and it is cleaner — replace (iii) by:* **take `\deg A ≤ a+1`.** The solution space
`V_{a+1} = \{A : \deg A ≤ a+1,\ [z^j](AΛ) = 0 \text{ on } [t,t+a)\}` has dimension `(a+2) − a = 2` (the
staircase gives rank `a` exactly). Its subspace with `A_0 = 0` is `z·W`, where
`W = \{A' : \deg A' ≤ a,\ [z^j](A'Λ) = 0 \text{ on } [t−1,t+a−1)\}` has dimension `(a+1) − a = 1`.
Since `2 > 1`, **some `A ∈ V_{a+1}` has `A(0) ≠ 0`, for the *same* window**. ∎ The cost is one degree, and
(iii)'s use is unaffected: the escape clause then removes `a+1` points from a set of size `t ≫ a`.

**2. `FIX` — item 4's headline overclaims, and contradicts its own first bullet.** "The half-coset family
is the *equality case* of **every** correct form" is not what the three lanes show:
 - **G24** shows the twist flat is a factor `≤ (2/3)^{m−j}` **below** a coordinate flat — *exponentially
   sub-extremal for incidence count*, which the bullet itself says ("extremal for **rank**, never for
   **incidence count**"). That is the opposite of an equality case.
 - **C19** shows it is the **sharp** case of Theorem `E_k` at `k = 2` — a genuine equality case.
 - **A22** shows it is a **fixed point** of the descent — neither extremal nor sharp, but self-similar.
What the three do agree on is the weaker, correct statement: **the half-coset family is not a
counterexample to any of the three — sub-extremal for (Loc), sharp for Theorem `E`, fixed by the
descent.** Retitle item 4 accordingly; the present headline is the kind of claim the fold test exists to
catch.

**3. `FIX` — the two bullets are about the same configuration but share no notation.** *(The
orchestrator's direct question.)* Yes, both are `⊔_{i≤p}x_iμ_{M/2}` with `p ≥ 4`. But: §138(c)'s `k ≥ 4`
is the **number** of half-cosets, while C19's `k = 2` is Theorem `E_k`'s **rank** — the same letter, two
meanings, three lines apart; and **G24's `m` (pair-part size) and C19's `m = M/2` (fibre size) are
unrelated**. As printed a reader cannot see that the three bullets describe one object. Fix the letters
(`p` for the count, `k` for the rank) before this is committed. Also state G24's standing hypothesis:
`\binom{n'−2j}{m−j}/\binom{2n'−m−j}{m−j} ≤ (2/3)^{m−j}` needs `(n'−2j)/(2n'−m−j) ≤ 2/3`, i.e.
**`n' ≥ 2m − 4j`** — true at rate `½` (`m ≈ n'/2`) with room, but it is a hypothesis.

**4. `BLOCKING` on the harness as `[T]` evidence — `max_gap` counts *trailing* zeros as a gap, and that
is what produces the A22 violations.** The window loop is
`for s in range(0, deg+1)` with `while s + L <= deg + 1`, `deg = t + q`, so windows are allowed to run
**past the actual degree of `A·Λ`**. Take `A = 1` (admissible: `A(0) = 1`, `\deg A ≤ q`): `A·Λ = Λ` has
degree `t`, so degrees `t+1,…,t+q` vanish and `max_gap` reports `L = q` at `s = t+1` — for **every** `T`,
with no filtering happening at all. Worked through the A22 branch at `n = 16`, `t = 8`, `q = 4`: `e = L =
4`, `add = 4`, the loop starts at `M = 8` (`4+\mathrm{def}_8+4 ≤ 7` is impossible), then `M = 16` needs
`\mathrm{def}_{16}(T) ≤ 7` while `\mathrm{def}_{16}(T) = \min(8, 8) = 8`, and `M = 32 > n` ends the loop
— **violation, for all `\binom{15}{7} = 6435` such `T`**, from nothing but "the polynomial ended".
That is a large share of the reported `9580/81920`. **The harness therefore does not refute A22(d).**
And it explains the asymmetry the orchestrator read as a discovery: the excess form sets `e = L − q = 0`
on exactly this artifact, so it is *insensitive to the bug that drives the other form's failures*. The
two forms are not being compared on the same data.
*Fix:* require the gap to be genuinely interior — `s ≥ 1`, `s + L ≤ \deg(A·Λ)` computed from the
**actual** solution (equivalently, impose `A_q ≠ 0` and `s+L−1 < t+q`), so that the window is flanked by
non-zero coefficients. Then re-run both forms. *Only then* is the excess form's zero-violation record
meaningful — and it would be, because with `A_0 = 1` fixed there are `q` free coefficients against `L`
interior conditions, so `e = L − q > 0` is exactly the non-generic excess.

**5. `NOTE` — the rest of the harness audits clean.** `a_0 = 1` is imposed correctly (columns
`i = 1..q`, rhs `−λ_j`) ✓. The two-prime control is present and both primes are run to completion ✓, so a
rank drop peculiar to one prime cannot masquerade as a gap — that check is sound. The rotation gauge
(`0 ∈ idx`) is legitimate: `T ↦ wT` sends `λ_i ↦ w^iλ_i` and `A(z) ↦ A(wz)`, preserving `L`, `q`,
`A(0) ≠ 0` and `\mathrm{def}_M` ✓. `defect` is right (cosets of `μ_M` ↔ `k \bmod n/M`; `\min(s, M−s)` per
coset) ✓. `law_holds`'s `M`-loops match the two stated forms ✓. Counts reconcile exactly:
`Σ_{j≤6}\binom7j × 5 = 127 × 5 = 635` at `n = 8` ✓. Coverage is partial (`t ≤ 8` at `n = 16`) and should
be stated. Tag it `[T]` only after the interior fix, and name the harness and both primes in the section.

**6. The scoping question (B) — the division of labour is *not* sound as stated.** The hypothesis being
smuggled is "comb lines have small `q`". The only handle on `q` is the **linear complexity** of `S_γ`,
and item 3 of this very section pins what that means: `c(γ) = \mathrm{rank}(M_u+γM_w)`, and `c(γ) < a`
**iff `f_γ` lies within distance `c(γ)` of the code** — the near-codeword regime item 3 explicitly puts
at a different rung from (Q). So a *genuinely* small `q` would place the parameter outside the census
altogether. And the natural estimate does not help: a period-`P` series has complexity `≤ P`, so on a
comb line `q ≲ P = M`; at the prize `M = 8192` against `a = 8193`, giving **excess `e = L − q ≤ 1`** —
the law says nothing there either. **Verdict: the bounded-`q` law is near-vacuous on comb lines too, for
a reason item 3 already supplies**, and the division of labour cannot be asserted. If it is to be
rescued, the obligation is explicit and should be named:
> **(Comb-q) `[C]`.** *For a comb line of period `P`, the certificate-window conditions factor through
> `F[z]/(1−z^P)` with only `O(1)` residual degrees of freedom — so the effective filter degree is
> `≪ a` — and this does not force `c(γ) ≪ a` in the sense of item 3.*

Until (Comb-q) is proved, §247 must present the excess law as a **toy-size observation about
bounded-degree filters**, with no claimed bearing on certificates, and the pointwise/counting split must
rest on the minimal-filter lemma alone (which is enough: it says the pointwise question is dead for
*every* line, structured or not).

### Verdict

`VERDICT: commit with the fixes` — verbatim:
1. Replace (Minimal filter)(iii) with the `\deg A ≤ a+1` dimension count (finding 1); the descent as
   written proves a statement about a different window.
2. Retitle item 4: *"the half-coset family is not a counterexample to any correct form — sub-extremal
   for incidence, sharp for the fibre theorem, fixed by the descent"*, and drop "equality case of every
   correct form".
3. Repair the letters in item 4 (`p` for the number of half-cosets, `k` for the rank; G24's `m` and
   C19's `m` distinguished), and state G24's hypothesis `n' ≥ 2m − 4j`.
4. Do **not** cite `ns1010` in §246 or §247 as `[T]` until the interior-window fix is made and both forms
   re-run; the present A22 violations are trailing-zero artifacts.
5. Scope (B) as finding 6, with **(Comb-q)** named `[C]`.

**The prize is not proved.**

---

## R10. §247 and §248, and the re-audit of `ns1010`

**1. `[T]` is now earned for the harness — the fix is correct.** `max_gap` runs `s` from `1` and
`while s + L <= deg` with `deg = t+q`, so both the constant term (`A_0λ_0 = 1`) and the top
(`A_qλ_t ≠ 0`) are outside every window: **genuinely interior**. The `\deg A = q` test is right: with
columns `i = 1..q` the coefficient `A_q` is index `q−1`, and `part[q−1] != 0 or any(b[q−1] …)` asks
exactly whether the linear functional `A ↦ A_q` is not identically zero on the affine solution space —
which is the correct condition for *some* solution to have `A_q ≠ 0`. `solve_affine` is a sound RREF
null-space computation (the early `break` at `r == len(m)` is safe: every row then has a pivot, the
reduction is complete on the pivot columns, and the free-column formula uses only those rows). The
growth loop starting at `L = best+1` is valid because solvability is downward-closed in `L`.
The headline instance verifies by hand: `Λ = 1−z`, `A = 1+z+z²+z³+z⁴`, `AΛ = 1−z^5`, window `[1,5)` with
`s+L = 5 = t+q` ✓, `L = 4`, `\mathrm{def}_8(\{1\}) = \min(1,7) = 1`, `4+1+4 = 9 > 7`, and `M = 16 > n`
ends the loop ✓ — a real violation of (Deconv′), not an artefact.
`FIX` — **state the asymmetry of the two results.** The `315`/`6302` figures are a **falsification** and
need only one clean instance, which they have; the excess form's `0` violations are a
**non-falsification** at `n ≤ 16`, `t ≤ 8`, `q ≤ 4`, under the rotation gauge — much weaker evidence, and
weaker still because (see 3 below) the equality cases are dominated by periodic sets, where the law holds
by construction. Tag the first `[T]` and the second `[T]`-as-negative-search, not as support.

**2. `NOTE` — §247 item 4's `H²` claim is correct on all three counts.** `H^2(ℤ/2^{m−1}; ℤ/2)` with
trivial action is `A/kA = ℤ/2` ✓; the class is non-zero exactly because `μ_n` is cyclic rather than
`μ_2 × μ_{n/2}` ✓; and the cocycle is right — with the section `s(b) = b` on `\{0,…,2^{m−1}−1\}`,
`c(b,b') = s(b)+s(b')−s(b+b')` is `0` or `2^{m−1}`, and `2^{m−1}` is the generator of `μ_2 ⊂ μ_n`, so
`c(b,b') = 2^{m−1}[b+b' ≥ 2^{m−1}]` ✓. The degree/group correction is right too: `κ_g` is a `1`-cocycle
of `(ℤ/n)^×` valued in `\mathrm{Maps}(ℤ/n',ℤ/M)`, a different degree **and** a different group, so the
three carries are genuinely distinct.
`FIX` — **"coherent" is a definition and must be flagged as one.** *"A coherent global sheet is a
splitting of `1 → μ_2 → μ_n → μ_{n/2} → 1`"* makes coherence **multiplicative**. The descent needs square
roots only for the `\lvert T²\rvert` elements of a *set*, and a set-level section always exists — the
`H²` class obstructs nothing there. So the class explains why there is **no canonical or multiplicative**
choice, not why the descent costs anything. Say "coherent `:=` multiplicative", or the reader will take
an unobstructed choice for an obstruction.

**3. `NOTE` — §247 item 6″'s quantifier catch is correct, and I verified both halves.** A `μ_{2M}`-
periodic `T` has `Λ_T ∈ F[z^{2M}]`, so `q = 0`, the interior gap is `L = 2M−1`, `e = 2M−1`, and
`\mathrm{def}_M(T) = 0` (it is `μ_M`-periodic a fortiori): `e + \mathrm{def}_M = 2M−1 > M−1` ✓ **false at
that `M`**. And `law_holds` does test the existential form — `while M < e+1: M *= 2` then
`while M <= n:` returning on the first success — so it starts at `M' = 2M` and finds
`2M−1 + 0 = 2M−1 = M'−1` ✓ **equality**. The section states this. *But that is also a caveat on the
equality counts:* every `μ_{2M}`-periodic set is an equality case by construction, so the `175`/`8832`
"equality cases" are evidence of the law's *shape* only to the extent that non-periodic ones occur —
report the split.
`NOTE` — item 6″'s two worked cases check exactly: full coset `Λ = 1−x^Mz^M`, `q=0`, `L = M−1`,
`\mathrm{def} = 0`; coset-minus-a-hole `Λ_j = x_0^j`, `A = 1−x_0z`, `AΛ = 1−x_0^Mz^M`, `q=1`, `L = M−1`,
`e = M−2`, `\mathrm{def} = \min(M−1,1) = 1` — both at equality ✓.

**4. `FIX` — §247 item 5's conserved quantity needs naming.** *"the same `t+1` coefficients repackaged"*
is true for the pair `(Λ_0, Λ_1)`, but `\lvert T²\rvert < t` whenever `T` has antipodal pairs, so the
conserved object is the **McMillan degree of the pair**, not `\lvert T²\rvert`. The title already says
"the conserved McMillan degree"; item 5 must say which quantity `t` denotes downstairs, or the invariance
claim `t/(n−N)` reads as false on any set with a pair.

**5. `BLOCKING` — §248 item 2's "free theorem" is proved at `c = 2` only, and is claimed for all
`c ≥ 2`.** The cited in-house result is `halasz_w2_proof.md`: its object is the moment curve
`v_a = (a, a²)` in `𝔽_p^2`, its bound is `ρ_± ≤ S/p^2 ≤ 32/s^2 + e^{−s/8}`, and its stated arithmetic
input is the **fourth-order** energy `R_2 = 2s^2 − s`. Every one of those is `w = 2`. The draft then
concludes *"the moment flat lies a factor `(ν/2)^{c−1}` below, **for every `c ≥ 2`, unconditionally**"* —
which the cited proof does not give for `c ≥ 3`. Either restrict the free theorem to `c = 2`, or cite the
general-`w` statement and its proof. As it stands the section takes an unconditional theorem out of a
`w = 2` file, which is precisely the failure mode the orchestrator asked me to test for.
`FIX` (arithmetic, same item): the ratio is `\big[\binom νm ν^{-(c−1)}\big]/\big[(m/ν)^c\binom νm\big] =
ν/m^c`, which is `(ν/2)^{c−1}/2` at `m = ν/2` — so *"a factor `(ν/2)^{c−1}` below"* holds **at rate `½`
and up to a factor `2`**. State the hypothesis `m ≈ ν/2`, as G24's ratio bound now does.
`FIX`: *"`w` homogeneous linear conditions on the locator's coefficient vector"* is homogeneous only
**relative to the leading coefficient** (`[Y^{m−j}]Λ = (−1)^jc_j[Y^m]Λ`); say so, since G2.2 is a
statement about linear subspaces.

**6. `NOTE` — §248 item 2's `d ≠ c` adjudication is right.** `c` is the number of conditions cutting the
flat; `d` is the apolar/Prony rank of **one** functional. They are independent: a codimension-`c` flat is
cut by `c` functionals with ranks `d_1,…,d_c`, and the earlier `w = c = d−1` reading collapsed a
rectangle to a line. The `[X]` on S14 is correctly placed, and flagging the `w`-name collision with
`halasz_w2_proof.md` §6.3 is right. *`FIX`:* "(Loc) needs the rectangle, not a line" is a structural
reading — mark it `[D]`, not `[P]`.

### Verdicts

`VERDICT (§247): commit with the fixes` — (i) mark "coherent `:=` multiplicative" in item 4 and say the
`H²` class obstructs a *homomorphic* section, not the set-level choice the descent makes; (ii) name the
conserved quantity in item 5 (McMillan degree, not `\lvert T²\rvert`); (iii) in item 6, distinguish the
falsification (`[T]`, strong, one hand-checkable instance) from the non-falsification (weak, bounded
search), and report how many equality cases are non-periodic. The `H²` computation, the quantifier catch,
both worked equality cases and the harness itself are correct.

`VERDICT (§248): block` — the sentence that must change is

> *"the moment flat lies a factor `(ν/2)^{c−1}` below, for every `c ≥ 2`, unconditionally"*

which is drawn from a `w = 2` proof (`v_a = (a,a²)`, `𝔽_p^2`, `R_2 = 2s^2−s`). Restrict it to `c = 2` or
supply the general-`w` source; add the `m ≈ ν/2` hypothesis and the factor `2`; and retag the rectangle
reading `[D]`. `w = c` and `d ≠ c` are both sound.

**The prize is not proved.**

---

## R11. §248 re-submitted — the four fixes, and the scout's three additions checked

*Deltas 1–4 are R10's own fixes and are correctly applied: the free theorem is now `c = w = 2` with its
provenance spelled out and an `[X]` forbidding `c ≥ 3`; the ratio is `ν/m^c = (ν/2)^{c−1}/2` at
`m ≈ ν/2` with the rate hypothesis stated; "homogeneous relative to the leading coefficient" carries the
identity; the rectangle reading is `[D]`. The blocking sentence is gone.*

**1. `BLOCKING` — addition 5 (NS1003 §40(a)) is correctly quoted but the narrowing it licenses is not
the one claimed.** The identity is there verbatim and is `[P]`, harness-checked
(`ns1003j_j4_mass_bound.py`): *"**(a) The fourth moment is the additive energy `[P]`.**
`Σ_{c\ odd}F(c)^4 = H(E − E')`, `E = \#\{t_1+t_2 = t_3+t_4\}`, `E' = \#\{t_1+t_2−t_3−t_4 = n/2\}`"*, and
it is indeed one section from §32(a) — §40(a) even says so ("the exact `j = 2` analogue of §32(a)").
**But look at what §40(a) supplies and what Halász's step 3 consumes.** §40(a) gives (i) the
moment `↔` energy **dictionary** and (ii) the *lower* bound `E − E' ≥ k^2` by Cauchy–Schwarz — and §40(a)
says explicitly that the lower bound "is all the argument needs" **there**. Halász's step 3 needs the
opposite: **diagonal-exactness**, an exact or *upper* evaluation of the top energy matching the diagonal,
which is what `R_2 = 2s^2 − s` is and what "`w` power sums determine `w` points" delivers. §40(a) does
not supply that, and for the **plain** multiplicative step it is **false**: the multiplicative energy of
`T ⊂ μ_ν` is diagonal-exact only for generic `T` and is maximal on subgroups — i.e. it fails on exactly
the coset-like sets (Loc) has to exempt. So the sentence
> *"For the **plain** multiplicative step the identity exists — NS1003 §40(a), item 3 — so the break is
> not 'no multiplicative step 3' but specifically the **Möbius** one."*

must be replaced by something like: *"NS1003 §40(a) supplies the multiplicative moment `↔` energy
identity; what step 3 consumes is diagonal-exactness of that energy, which §40(a) does not give and which
fails at the plain step on subgroup-like `T`. The Möbius step (§171's `R_k^±`, `[M]`) is the harder
instance of the same missing input, not a different one."* As written the item narrows the bottleneck on
the strength of a dictionary, and the narrowing is the materially different claim.

**2. `FIX` — addition 6 (NS1002 §28(a)): `[P]` and unconditional in one sense, but "no conductor" is
wrong.** The statement is there and is `[P]`: *"`e_j(T) = 0 ⟺ N_j(v) = N_j(v + n/2)` for every `v`"*,
with `e_j ≠ 0` whenever `\binom{\lvert T\rvert}{j}` is odd (§28(b), `d = 1`) ✓, for a **multiset**, with
**no fold-injectivity hypothesis** ✓ — which is what §28's headline actually claims, and it is genuinely
stronger than O026 §99 (`[C]`) on `2^{s(k)}` values of `j` ✓. **But its hypothesis is `n = 2^m ≥ 4`**:
the proof is *"since `\{ζ^v\}_{v<n/2}` is a `ℤ`-basis of `ℤ[ζ_n]` with `ζ^{n/2} = −1`"*, which holds only
at a `2`-power conductor. So "**unconditionally and with no conductor**" is wrong; write "at every
`2`-power conductor, with no fold-injectivity hypothesis". *Standing note: this is the third time the
`n = 2^m` hypothesis has been dropped in transit (R1 finding 5 on §224.2, R8 finding 7, here). It should
go on the R0 checklist as a named recurring slip.*
`FIX` (wording) — **"fifth verified family for (Loc)" overstates the connection.** §28 gives, for those
`j`, codimension-`1` flats `\{Λ : [Y^{m−j}]Λ = 0\}` containing **no split locator at all**. That is
consistent with (Loc) at the *far* end; the half-cosets (§246 item 4) and the moment flat (§248 item 2)
are families tested *against the threshold*. Calling all three "verified families" implies a common role
they do not have. Say instead: *"a family of codimension-`1` flats on which the (Loc) count is zero —
the far end of the same statement"*, and keep the `[C]` target ("strengthen §28(a) from a parity
consequence into a structure theorem"), which is well posed and is the right target.

**3. `NOTE` — addition 7 (O026 §165) is a fair reading, not an under-credit; but §163 is now
under-credited.** §165 does name it, in those words: *"…which the polynomial method cannot give
(§161(f)) and which is **the inverse-Littlewood–Offord statement in this setting**"* — a statement
identified as needed, not supplied ✓. Its `±\sqrt{τ}` is there too (*"the fixed points `±\sqrt{τ}` are
excluded and the antipodal couples are again 64"*) ✓, and it is a conductor-`256` computation ✓. So the
draft's crediting is accurate. **What is missing is the forward framing:** O026 **§163** is titled
*"THE LAYER-1 CENSUS IS THE CRUX AT LAYER 2, AND IT IS A LITTLEWOOD–OFFORD PROBLEM"* and speaks of
*"Littlewood–Offord concentration in the cyclic group `𝔽_r^× ≅ ℤ/(r−1)`"*, and **§162(d)** already calls
it *"the Littlewood–Offord regime"*. Crediting only §165 reads as though Littlewood–Offord entered the
corpus with the inverse statement. Credit §162(d)/§163 for the forward problem and §165 for the inverse
one; that is also the cleaner story, since §248's own thesis is that the two directions are different
statements (item 5's `[X]`).

**4. `NOTE` — item 5's two mismatches are sound and are the best thing in the section.** The GAP
observation checks: a proper symmetric GAP has `\lvert P\rvert = ∏(2N_i+1)`, **odd**, while every
subgroup of a `2`-group has `2`-power order, so no proper symmetric GAP in `ℤ/2^m` is a subgroup ✓; and
the repair ("`⟨\mathrm{GAP}⟩` is a subgroup and the GAP determines it") is the right one. The
Fourier-duality mismatch — inverse Littlewood–Offord concludes *the coordinates lie in a structured set*,
(Deconv″) concludes *the set has a translation symmetry* — is correctly flagged as needing a
dualisation, and "we need vanishing, not concentration" (`e_j = 0` is `\hat N_j`, not `\max_vN_j`) is
exactly right and is why §28(a) is the right base case. No finding.

### Verdict

`VERDICT (§248): commit with the fixes.` The sentence that must change is

> *"For the **plain** multiplicative step the identity exists — NS1003 §40(a), item 3 — so the break is
> not 'no multiplicative step 3' but specifically the **Möbius** one."*

(finding 1: §40(a) is the dictionary plus a *lower* bound; step 3 consumes *diagonal-exactness*, which
§40(a) does not give and which fails at the plain step on subgroup-like `T`). Then: replace "with no
conductor" by "at every `2`-power conductor" in item 5 (finding 2), soften "fifth verified family",
and add the §162(d)/§163 forward-framing credit (finding 3). R10's four deltas are correctly applied and
item 5's two mismatches are sound.

**The prize is not proved.**

---

## R12. §249, §250, §251 — one round, read together

### §249

**1. `NOTE` — the transport lemma is correct, and the direction is the field-free one.** Newton in the
form `p_k = Σ_{i=1}^{k−1}(−1)^{i−1}e_ip_{k−i} + (−1)^{k−1}k\,e_k` is the standard identity ✓. Induction
on `k ≤ e`: every `p_{k−i}` has `1 ≤ k−i ≤ k−1` and vanishes by hypothesis, every `e_i` has `i ≤ k ≤ e`
and vanishes, and the last term carries `e_k = 0` ✓. `p_1 = e_1 = 0` starts it ✓. **`p_k` is expressed,
never solved for — no division, `⟨any⟩` is right.** *`FIX`:* say in the lemma that the **converse**
(`p_1 = ⋯ = p_e = 0 ⟹ e_1 = ⋯ = e_e = 0`) needs `\mathrm{char} ∤ k!` because it divides by `k`, and that
nothing downstream uses it — item 6 runs forward only (`p_j = 0` ⟹ §65's shell closure ⟹ period).
Without that sentence a reader will take the equivalence and carry `⟨any⟩` into a place it does not go.

**2. `BLOCKING` (small) — item 3's `M_k` is used and never defined; the bound needs a range.** From the
two instances I can reconstruct it: `T = μ_M` has `k = M`, `e = M−1`, so `M_k − k − 1 = M−1` forces
`M_k = 2M`; and `T = μ_M∖\{x\}` has `k = 2^a−1` and `M_k − k − 1 = 0` forces `M_k = 2^a`. **So
`M_k = 2^{⌈\log_2(k+1)⌉}`, the least power of two exceeding `k`** — write it. And the bound is false
without a range: `e_j(T) = 0` holds trivially for every `j > k`, so a "run of consecutive `j` with
`e_j = 0`" is unbounded above `k`. **State the run as `1 ≤ j ≤ k`** (which is where §249's anchored
windows live anyway). With that restriction A4.3 reads correctly: the submasks of `k = 2^a` inside
`[0, 2^a]` are `\{0, 2^a\}`, so the longest run is `2^a−1 = M_k−k−1` ✓ sharp, and for `k = 2^a−1` every
`j ∈ [0,k]` is a submask so the longest run is `0` ✓.

**3. `NOTE` — the `μ_M∖\{x\}` consequence is right and is even cheaper than advertised.** `k = 2^a−1`
has all bits set, so `\binom kj` is odd for **every** `j ≤ k` by Lucas, and §28(b) gives `e_j ≠ 0` for
every `j`: **no vanishing record at all**, hence no gap at `q_{\rm ext} = 0` ✓. That needs Lucas and
§28(b) only — the run bound is not required for it. Say so; it makes the point that §247's second
equality case is a statement about the *filter* land without leaning on the undefined `M_k`.
*(And §28(b) carries `n = 2^m`, per R11 finding 2 — item 3 is `⟨0⟩`, so the tag is right, but the
conductor hypothesis should ride with the citation.)*

### §250

**4. `NOTE` — `w` is **not** a third meaning; the preamble pins it.** *"Parametric: rung `a`, moment
order `w = a` (`= c`, §248 item 2)"* ✓ — the orchestrator's worry is answered in the draft itself.
*`FIX`, still:* the equality with §248's `c` is **numerical, not conceptual**. §248's `c` is the
codimension of a flat in `F[Y]_{≤m}` cut by conditions on the **locator's coefficients** (`e_1,…,e_c`);
§250's `a` is the number of certificate conditions on the **weights** (`Σ_xc_xx^j = 0`). Same count,
dual objects. One clause ("numerically equal; the objects are dual") prevents the next section from
transporting a theorem across the identification.

**5. `NOTE` — the absorption half is correct.** Grouping by distinct nodes gives
`Σ_jλ_jy_j^t = 0` for `t` in a range of length `w`, with `λ_j = c_{y_j}(m^+_j − m^-_j)`; the `w×k`
matrix `[y_j^t]` is `\mathrm{diag}(y_j)^{t_0}` times a Vandermonde, and the `y_j` are distinct non-zero
elements of `μ_ν`, so it has full column rank for `k ≤ w` ✓, hence `λ ≡ 0` ✓. *`FIX`:* the last step
("the tuple is diagonal") needs `c_{y_j} ≠ 0` — state it, since that is exactly the hypothesis "the
weights never enter" is trading on.

**6. `BLOCKING` (small) — the `k = w+1` construction as written cannot be built.** *"a line with
`c_{y_j} := λ_j` manufactures the relation by design."* An energy relation has `w` atoms on each side, so
the multiplicity differences satisfy **`Σ_jε_j = 0`** with `ε_j = m^+_j − m^-_j`; `c_{y_j} := λ_j` is the
case `ε ≡ 1`, which violates it. The correct construction is `c_{y_j} := λ_j/ε_j` for **any** admissible
`ε` with all `ε_j ≠ 0` and `Σ_jε_j = 0` — e.g. `ε = (1,…,1,−w)` with `m^+ = (1,…,1,0)`,
`m^- = (0,…,0,w)`, totals `w` and `w` ✓ — which works because the Vandermonde kernel vector has **all
coordinates non-zero**. Say that last fact too; it is what makes the division legitimate. The claim
survives intact, but the one-line construction is the load-bearing half of the `[X]`.

### §251

**7. `NOTE` — item 1's identification is correct, and it is the best step of the round.**
`Σ_AN(A) = ν²` ✓ (every ordered pair lands in exactly one `A`); `R_2 = Σ_AN(A)²` ✓ (group the quadruples
by the common product); the diagonal count is `2(ν²−ν) + ν = 2ν²−ν` ✓. The equivalence holds:
`Σ_AN² = 2ν² − \#\{A : N(A)=1\} + Σ_{N≥3}N(N−2)`, and `\#\{A : N=1\} ≤ ν` always (such an `A` has only
`(y,y)`), so `R_2 ≥ 2ν²−ν` with equality iff `N(A) ≤ 2` for all `A` ✓. And `σ_A = λ^{-1}∘(A/·)∘λ` **is**
an involution — `σ_A(σ_A(y)) = λ^{-1}(A/(A/λ(y))) = y` ✓ — and is Möbius as a composite of three Möbius
maps ✓, with `N(A) = \#\{y ∈ Ω : σ_A(y) ∈ Ω\}` ✓. *So the load-bearing step of §251 holds.*
`FIX` — **the exemption identity is wrong for even `N ≥ 4`.** *"`R_2 = 2ν²−ν +
Σ_{N(A)≥3}(N(A)²−2N(A)+1)`"*: at `N = 4` the true excess is `N²−2N = 8`, not `9`. The exact form is
`R_2 = 2ν²−ν + Σ_{N≥3}N(N−2) + \big(ν − \#\{A : N(A)=1\}\big)`; the printed one coincides with it only
when every `A` with `N ≥ 3` is a square value with a single square root. Print the exact identity or
state the genericity hypothesis.

**8. `BLOCKING` — item 6 states an unconditional closure in its title and its display.** The tag
*"`[P]` (given item 5) `⟨r⟩`"* is right, item 5 says *"Over `𝔽_r` this is settled … Over `ℚ` it is
**reduced**, not proved"* ✓, and item 8's "Scope, honestly" lists item 5 as conditional in
characteristic `0` ✓. **But the item's title — "The consequence: (Loc-1 sharp) closes at `d = 2`" — and
its bolded conclusion — "(Loc-1 sharp) `=` G10.3 closes at `d = 2`" — carry neither the field nor the
conditional.** Those two strings are what a reader of the section list and the handoff will quote. Write
*"(Loc-1 sharp) `=` G10.3 closes at `d = 2` **over `𝔽_r`, given item 5**"* in both places. This is the
one place in the round where a result reads stronger than it is.
`FIX` — item 6's chain loses a factor and gains a hypothesis, both unstated: `ρ_{\rm tilt} = O(1/ν²)`
would give `Z = O(\binom νm/ν²)`, and the draft concludes `O(\binom νm/ν)` — say where the factor `ν`
goes (the constant-weight decoupling). And "a factor `Θ(ν)` below `\binom{ν−1}{m−1}`" is the ratio
`ν/m`, which is `Θ(ν)` only at `m ≈ ν/2` — the same rate hypothesis R10 made §248 state. *(It does
reconcile with R10's general formula `ν/m^c` at `c = 1` ✓.)*

**9. `NOTE` — items 7 (both sections) do not overstate.** §250 item 7 retracts the orchestrator's own
sentence and says so; §251 item 7 explicitly denies that the bottleneck got easier; §251 item 8 is a
clean scope paragraph naming `k ≥ 3` and `d ≥ 3` as untouched. *`FIX` (one clause):* neither says that
**`a^*` has not moved** and neither claims it has — but the handoff will be read against the census, so
add "nothing in this round changes the census, the budget or `a^*`" to §251 item 8.

### The cross-cutting question: is the "exact identities" pattern fair?

**Half fair, and the half that is fair is the half worth steering by.**
*Fair:* the mass gate and the Halász sum have not closed anything by themselves, and there are now two
independent diagnoses of why — C12's *"the wall is degree, not size"* and §250 item 6's *"the missing
input is a node count"*. That is a real, twice-confirmed pattern about **those two tools**, and it does
steer: prefer hypotheses that count nodes or bound degrees.
*Not fair, as stated:* "the programme advances on exact identities" survives only by not counting the
bounds that have carried the geometry lane. **G2.1 and G2.2 are inequalities**, and §246 item 3, §226
item 3 and §251 item 6 all run on G2.2; O026 §169's `2/(n'−m+1)` is a bound and is the entire proved part
of §229.3's `0.45` bits; §214's Hölder cut is a bound and is what made (★′) computable. And the list is
selected after the fact: the identities that led nowhere are missing from it — §220's arc law (which
§220.3 itself says "cannot decide (Rank₂)") and §224's reflection (which R8 showed is a formal
consequence of flatness and the mirror, carrying no information anywhere). That is survivorship.
**Recommendation:** keep the narrow claim — *the gate and Halász have not closed anything by themselves,
and we now know why in both cases* — and delete the general one. The general one would steer the next
round away from G2.2, which is the programme's most productive tool.

### Verdicts

`VERDICT (§249): commit with the fixes` — define `M_k = 2^{⌈\log_2(k+1)⌉}` and restrict the run to
`1 ≤ j ≤ k` (finding 2); add the converse clause to the transport lemma (finding 1); optionally note
that the `μ_M∖\{x\}` case needs only Lucas `+` §28(b) (finding 3). The transport lemma itself is correct
and field-free.

`VERDICT (§250): commit with the fixes` — repair the `k = w+1` construction to `c_{y_j} := λ_j/ε_j` with
`Σε_j = 0` and note that the kernel vector has no zero coordinate (finding 6); add `c_{y_j} ≠ 0` to the
absorption half (finding 5); add the clause distinguishing `w = a` from §248's `c` as objects (finding
4). The absorption theorem and the retraction of §248 item 7 both stand.

`VERDICT (§251): commit with the fixes` — put "over `𝔽_r`, given item 5" in item 6's **title and bolded
conclusion** (finding 8, the one that must change); print the exact exemption identity or its hypothesis
(finding 7); name the lost factor `ν` and the `m ≈ ν/2` hypothesis. Item 1 — `Σ_AN = ν²`,
`R_2 = ΣN²`, the involution, and the equivalence with (Inv) — is correct as claimed.

**The prize is not proved.**

**Addendum to R12 (S16 landed; all three drafts edited in place — five changes).**

**A. `NOTE` — change 1 is correct, and I verified it independently.** NS1003 §65(ii) carries the clause
verbatim: *"…then `f` is periodic with period `n/2^{⌊\log_2a⌋}`, and with period `n/2^{⌊\log_2a⌋+1}`
**when the window contains a multiple of `2^{⌊\log_2a⌋}` of exact valuation (as the top window `[1,a]`
does)**"* — and §65's Fence says "(i), (ii) are proved (five lines; the harness is validation)", with
`ns1003ai_gap_theorem.py` checking **both clauses** exhaustively at `n = 16`. The mathematics checks: for
`[1,e]` with `s_0 = ⌊\log_2e⌋`, the multiples of `2^{s_0}` in the window are `2^{s_0}` alone (`2^{s_0+1}
> e`), of exact valuation `s_0` ✓, so the sharp clause applies and gives `μ_M`-invariance with
`M = 2^{⌊\log_2e⌋+1} > e`, i.e. `M ≥ e+1` ✓. **Sharp on the extremal example:** `T = μ_M` has
`e = M−1 = 2^a−1`, `⌊\log_2(M−1)⌋ = a−1`, so the theorem returns `2^a = M` **exactly**, where the lossy
clause returns `M/2`. The `[X]` on "the factor 2 is §65's own floor" is correctly placed.

**B. `BLOCKING` (small) — change 2 is half wrong, and it is change 1 that makes it so.** The new sentence
says *the anchor is needed by Newton transport, not by §65 — §65 accepts a gap anywhere*. The first half
is right (§65(ii) says "anywhere", and the transport lemma is triangular from the bottom). **But the
*sharp* clause is not position-free, and item 6 now depends on it.** Take the window
`[2^{s_0}+1,\ 2^{s_0}+e]`: its only multiple of `2^{s_0}` is `2^{s_0+1}`, whose valuation is `s_0+1`, not
`s_0` — so that window gets the lossy conclusion `M = 2^{s_0}` and misses the target by half.
**So the anchor is needed twice over**: by Newton transport for the `e \to p` step, and by §65(ii)'s
sharp clause for the factor of two. Rewrite as: *"the anchor is needed twice — by Newton transport, and
again by §65(ii)'s exact-valuation clause; §65's basic conclusion, and only that, is position-free."*
That is a stronger statement than the one the draft now makes, and it is the true one.

**C. `FIX` — change 3's independence claim needs its input named.** ORTH §168 does carry
"**Corollary (the ruler) `[P]`**" ✓. But the statement visible there is about **records** in *"a window
of `a−1` records just below `M`"* — neither anchored at `1` nor, on its face, about power sums, whereas
the draft describes the second route as needing *"only the dyadic power sums `p_1, p_2, p_4, …`, all
inside `[1,e]`"*. Those are different objects, and item 5's entire point is that converting between them
is where the anchor is spent. So: if §168's corollary takes **records**, it is not independent of the
transport lemma in the way claimed; if it takes **power sums**, it sits downstream of transport and is
not "more elementary". Name the input and the window position, and show it reaches the same
`M = 2^{⌊\log_2e⌋+1}`; until then "two independent routes" is not established.

**D. `NOTE` — change 4 is the right correction and it raises the stakes on R12 finding 8.** Downgrading
§251 item 4 to *"predicts (E1) and (E2), accounts for (E3), `k = 2` column only"* removes the
overstatement R12 finding 9 was watching for ✓, and admitting that (E3) measures `7.875` against a
predicted `3/2` is the honest reading. **But it thins the section's empirical support**, which makes
R12's finding 8 more urgent, not less: with the measured column no longer "predicted entry by entry",
the `⟨r⟩`-only conditional is the *only* thing keeping item 6's claim inside its scope. The title and the
bolded conclusion must carry "over `𝔽_r`, given item 5".

**E. `NOTE` — change 5 confirmed, with one precision.** `audit_refs_listdecoding.md` §1.3 is titled
*"Consistency with MacWilliams-blindness — CHECKED, and they are NOT in tension"*, and the term is used
as established at `:15`, `:54`, `:70` and `:195` ✓ — so "an existing verdict whose derivation was
missing" is the right reframing. *Precision:* `:98` reads *"Genuine delta: only §1.3 — the explicit
consistency check against MacWilliams-blindness, which I did not find recorded anywhere"* — what is
recorded as unfound is **the consistency check**, not the notion. Do not cite `:98` as evidence that
MacWilliams-blindness itself was undocumented.

**All three R12 verdicts stand**, with §249's now carrying finding B as well. **The prize is not proved.**
