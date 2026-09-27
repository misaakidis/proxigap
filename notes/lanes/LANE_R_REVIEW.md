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

---

## R13. Lane A's A25 — the shifted window (chart lemma, `T = U ⊎ D`, the gap law with a filter, (SST), (PA1))

*Round 14. **Opened myself:** `HANDOFF_20260920_DECONV.md`; `lanes/README.md` (roster, gate, round log); A25 whole; the note
§247 items 1–13, §249 whole; NS1002 §27–§28; NS1003 §29, §65, §54's header paragraph only; `experiments/ns1010_deconv_law.py`
whole. **Not opened (unverified):** NS1003 §120, note §47, §240 beyond item 2's first paragraph, A14, A22–A24, A25's own
private toy (not in the repo). **Private exact toys of mine** (scratchpad `r13/`: `pa1.c`, `exact.py`, `law.py`, `vac.py`; not
banked, no proof step): an exhaustive `q = 0` gap search over **every** subset of `μ_n` containing `1`, `n = 8, 16, 32`, at two
primes, with one instance per `(k,e)` class re-verified in exact arithmetic in `ℤ[ζ_{32}] = ℤ[x]/(x^{16}+1)`; and A25.3's
formula run against the banked harness at `n = 8`. **The prize is not proved.***

### The three findings that matter

**1. `BLOCKING` `[T]`-exact `⟨0⟩` — (PA1) and (SST) are refuted at `n = 32`, the size A25 itself named.** Operational reading,
generous to A25: a `q = 0` set with maximal interior gap `e` (`1 ≤ j ≤ k−1`) is *structured* iff for some `M = 2^s ≥ 2` it has
`c_M ≥ 1` full `μ_M`-cosets and `k − Mc_M < M` — this is simultaneously (N) (when `M ≥ e+1`) and "lift `⊎` fewer than `M`
points" (any `M`); (A) at `M = 1` additionally demands a *single* vanishing record. Result at `n = 32`, all `2^{31}` sets:
> **`34\,042` unstructured sets with `e ≥ 2`** — `24\,898` with `e = 2`, **`9\,144` with `e = 3`**; none with `e ≥ 4`. By size:
> `k = 21` (`21\,336`), `20` (`8\,960`), `19` (`2\,280`), `11` (`968`), `13` (`208`), `18` (`180`), `10` (`40`), `9` (`36`), `17` (`34`).
Smallest witnesses, exact in `ℤ[ζ_{32}]` (exponents mod `32`): **`T = \{0,5,7,8,14,20,21,23,28\}`, `k = 9`, `e_4 = e_5 = 0`**;
**`T = \{0,6,7,8,14,20,22,23,24,26\}`, `k = 10`, `e_4 = e_5 = e_6 = 0`** (excess `3`); `T = \{0,2,4,5,6,7,8,10,16,21,26\}`, `k = 11`,
`e_5 = e_6 = 0`, **no mirror symmetry** and only three antipodal pairs. So "primitive accidents have excess exactly `1`" fails
with excess `2` *and* `3`, and (SST)'s dichotomy fails. *Mechanism, partly:* the `k = 9, 10, 17, 18` classes are mirror-symmetric
(`T = cT^{-1}`), and the mirror law `e_{k−j} = e_k\bar e_j` doubles a middle zero — a symmetry of the points that is **not** a
rotation, which A25.3's definition of "accident" ("not induced by a symmetry of the points") did not anticipate. **But `33\,272`
of the `34\,042` (all of `k = 11, 13, 19, 21` and `8\,480` of the `8\,960` at `k = 20`; only `770` sets have a mirror) have no
mirror at all** — mechanism unknown to me; I did
not look for it. *Calibration, so this is not over-read:* **none of the `34\,042` violates the banked (Deconv″)** — `692` satisfy
it only with `U = ∅`, the rest only at `M ∈ \{16, 32\}` where the slack `M−1−e` is `13`–`29` points. The refutation hits A25's
*strengthening*, not §247's law; it also shows how little §247's law says at small `e` (finding 9).
*Validation of my harness:* at `n = 16` it returns exactly A25.4's `40` deletion-form exceptions with `e ≥ 2` (`36` at `e = 2`,
`k = 9`; `4` at `e = 3`, `k = 8`), **all** structured at `M = 2`, none unstructured — so A25.4's "all `40` are lifts or lifts
plus one point" is **confirmed exhaustively**, whatever fraction A traced by hand.

**2. `BLOCKING` (small) — (A)'s bound `e ≤ M−1` contradicts A25.4's own data.** A lift `T = π_M^{-1}(T_0) ⊎ D`, `d = \lvert D\rvert < M`,
has `E_T = G(z^M)E_D` with `G = E_{T_0}`; one vanishing `g_{c}` kills block `c` entirely **and** joins the tails of the blocks on
either side: the gap is `(cM − M + d,\ cM + M)`, length **`2M − 1 − d`**, not `≤ M−1`. A25.4 reports exactly that: lifts of
`\{u,−u,x,y\}` at `n = 16` are `M = 2` lifts with `e = 3 = 2M−1`, and "plus one point" gives `e = 2 = 2M−1−1`; my `n = 32` run has
the `M = 4` lifts at `e = 7, 6, 5, 4` (`4, 68, 540, 2660` sets). *Fix:* for a run of `e_0` vanishing `g`'s the lifted gap is
**`(e_0+1)M − 1 − d`**; (A) should read `e ≤ 2M−1−d` under `e_0 = 1`. (The `M` of (A) is the lift scale, the `M` of (N) is
`≥ e+1`; the draft uses one letter for both and the bound was written for the wrong one.)

**3. `BLOCKING` — the law that was tested is not the law that is printed, and the printed one disagrees with §247 item 6′, not
only with 6″.** (a) Against the banked harness at `n = 8` (`635` pairs): the printed `\max_{M,C}[M−1−d−(q−h)]` equals `L(T,q)`
on **`420/635`**. A25.4's **`600/635` is reproduced exactly** only by `L = \max\big(q,\ \max_{M,C}[\cdots]\big)` — the free gap of
the minimal-filter lemma (§246.2a) is a branch of the law and is missing from the display (the printed right side *decreases*
in `q` while `L(T,q) ≥ q` for every set; e.g. `T = \{1\}`, `q = 4`: `L = 4`, printed value `≤ 0`). With the `z^M`-level filter
added as a third branch: `601/635`. **The `[P]` lower bound has `0` violations in `635`** ✓. (b) A25's `e = M−1−d+h−2q` is
`e + (d+h) + 2(q−h) = M−1`. §247 item 6′ asserts *"§27(c) holds verbatim under `L ↦ e`: `e + \mathrm{def}_M + q_{\rm int} = M−1`"*
with `q_{\rm int} = \deg H`. In A25's construction §27(c)'s `H` **is** `A'`, `\deg H = q−h`, and §27(c) verbatim is
`L + d + \deg H = M−1` ✓ (A25 at `h = 0`). Under `L ↦ e = L − q_{\rm ext}` that becomes `e + d + \deg H = M−1−q_{\rm ext}`. **So
"verbatim under `L ↦ e`" is false whenever `\deg H > 0`; the true identity on stratum (N) is `e + \mathrm{def}_M + 2(q_{\rm ext}−h) = M−1`,
i.e. `q_{\rm int} = 2\deg H`.** A25's "every unit of filter beyond the holes costs two" is this correction, and it is a
correction to **committed §247 item 6′**, not merely to 6″'s *suggested* split. Say so, and mark 6′.

### The five attacks, item by item

**4. Attack (1), the exact lift — `stands-with-fix`.** `E_T = G(z^M)E_D`, `e_{cM+j'}(T) = g_ce_{j'}(D)` for `0 ≤ j' < M` is
**`⟨any⟩` and trivial** (`E_U = ∏_c(1−x_c^Mz^M) ∈ F[z^M]`, `\deg E_D < M`, blocks do not overlap). A25.2 presents it as the
limit of the chart lemma ("the borrow terms are `≡ 0`, and the lift is in fact exact") — a non sequitur: a congruence mod
`π^M` does not yield an identity, and none is needed. **A25.6's fence tags all of A25.2 `⟨0⟩`, which under-tags the one statement
the `⟨any⟩` lower bound of A25.3 rests on.** *Fix:* split A25.2 into (α) the chart lemma and invisibility lemma, `⟨0⟩`; (β) the
factorisation, `⟨any⟩`, one line. Endpoints: the window `(d, M) + cM = \{cM+d+1, …, cM+M−1\}` ✓, length `M−1−d` ✓; **the zeros
hold for every `c` whatever `g_c` is**; what `g_c ≠ 0` buys is that the left neighbour `g_ce_d(D)` is non-zero, and
**maximality needs `g_{c+1} ≠ 0` as well** (right neighbour `g_{c+1}e_0(D)`), which A25.2/(E1) omit — inside (SST)(N) it is
implied by `M ≥ e+1`, elsewhere it is not. **And `c ≤ c_U − 1`:** at `c = c_U` the window lies past `\deg E_T` — the "polynomial
ended" artefact of R9. "The generic kind" is unquantified: at `n = 32`, `q = 0`, stratum (N) is `77\%` of the `e ∈ \{2,3\}`
sets and `100\%` from `e = 8` up — `[T]`, not a theorem. *Smaller, same item:* the Lucas step re-derives ✓ (the terms
`j' < i ≤ k'` vanish mod `2` on both sides ✓); `β_s = k_s` needs `j < 2^{s+1}`, which A25's own `j = 2^s + j'` already forces —
write `j = c2^s + j'`; the precision is `π^{\min(n/2,\,W_{k'+1})}`, not `π^{W_{k'+1}}` (the binomial congruence is mod `2`);
"the bracket is the record of a `k'`-point configuration" is an analogy — no such configuration exists unless `T = U ⊎ D`;
`g_c ≡ \binom{c_U}{c}` is mod `π`, write the modulus. The invisibility lemma is correct ✓ (needs `M ≤ n/2`).

**5. Attack (2), the gap law — `stands-with-fix` for the `≥`; the equality is `[C]` and as printed false.** `A = Λ_HA'`,
`AΛ_T = G(z^M)(A'Λ_D)`, `\deg(A'Λ_D) = d+q−h`, block gap `(d+q−h, M)` ✓ — hypotheses to state: `C ≠ ∅`; `d+q−h ≤ M−2`;
`A'(0) = 1`, `\deg A' = q−h` exactly; `c < \lvert C\rvert`. `⟨any⟩` ✓. **On "corrects 6″":** it is a genuine correction, of a
*suggestion* — `T = μ_M ⊎ \{y\}`, `q = 0`, has gap `M−2` with `\mathrm{def}_M = 1 > q`, so "`q ≥ \mathrm{def}_M`" is false; but
see finding 3(b) for the committed sentence it should be aimed at. **Two conventions are being equated silently:** the
harness's `\mathrm{def}_M = Σ\min(s, M−s)` (symmetric difference, `U = ∅` allowed) and §27(c)'s `\lvert S\rvert − Mc_M(S)`
(deletions only). `h + d = \mathrm{def}_M` **only** when `C` is the majority family; so A25.4's *"equality iff `q = h`"* needs
"and `C` is the majority family" (for other `C`, `q = h` gives strict inequality) — and its `⟹` half is arithmetic inside the
`[C]` formula, not a fact about `L(T,q)`. The two `q`'s: A25 is `q_{\rm ext}` throughout ✓ consistently.

**6. Attack (3) — `fails`.** Finding 1. Well-posedness, separately: "primitive accident" is not circular but is **degenerate**:
every `T` is a lift of itself at `M = 1`, so (A) says only "not-(N) sets are lifts of not-(N) sets", and the entire content
of (SST) is (PA1) plus closure of the class under lifting — state it that way. The class is not closed: `T = π_M^{-1}(T_0) ⊎ D`
with `\lvert D\rvert ≥ M` and gapped `E_D`, and the `34\,042`, are outside it.

**7. Attack (4), evidence hygiene — `stands-with-fix`.** **None of the caveats the lane gave verbally is in the file**
(`grep`: "read off", "not traced", "looked at", `8632` — zero hits in `LANE_A_ALGEBRA.md`). A25.4 reads as a complete `[T]`.
*What I can certify:* the `40` at `n = 16` ✓ exhaustive (finding 1); `600/635` ✓ but for a different formula (finding 3a).
*Unverified by me:* `124 + 30` at `n = 8`; `24353/24720`. *Required in the file:* which of the `154` were traced; that the
`8632` aperiodic equality cases at `n = 16` are unclassified; "every excess is exactly `1`" holds at `n = 8` in my run ✓ but
is `[T]` at `n ≤ 16`, and (PA1)'s fate says what that is worth. **No `[P]` rests on the untraced part** — the `[P]` content
is the `≥` (re-derived ✓) and the `4`-set lemma (re-derived ✓: six `2`-power roots summing to zero cancel in antipodal pairs;
`ab = −cd ⟹ (a+b)(c+d) = 0`; `ab = −ac ⟹ b = −c`; then `e_2 = xy − u^2`; `⟨0⟩`, Lam–Leung, `n = 2^m` rides with it).

**8. Attack (5), the disagreement with §249 item 7 — `stands-with-fix`, as a `[D]`.** No `⟨any⟩` reach is lost **relative to
§249.7**, because that route was never `⟨any⟩`: it feeds §65, which is Galois and `⟨0⟩` (§249.8 says so). Both routes die at
a split prime; the `⟨any⟩` assets (the factorisation, the `≥`, A25.1's identity) survive either way, and A25.6 fences them
correctly apart from finding 4. **But the sentence carrying the disagreement is false:** *"the shifted information is not in
the power sums at all"*. For `T = U ⊎ D`, `p_j(T) = p_j(U) + p_j(D)` and `p_j(U) = 0` unless `M ∣ j`, so **`p_j(T) = p_j(D)`
off the multiples of `M`** — the factorisation is *additive* in the power sums, `⟨any⟩`, and is the cleanest statement of
"periodic up to `d` points" there is. What fails off the anchor is the transport of a *window*, which §249.5 already says.
And the route's target is refuted (finding 1): (SST) must be restated before "§29(c) `+` induction on `s`" has an endpoint.
A25.1 itself: the identity ✓ `⟨any⟩` (re-derived with signs); (i) ✓, with "transports no exact zero at all" to be read as
"this identity forces none"; (ii) ✓, and the iterate is just Frobenius `e_j(T^2) ≡ e_j(T)^2 \pmod 2`.

**9. `NOTE`, for the orchestrator, not for Lane A — the banked (Deconv″) record is thinner than §247 item 6 says.** The
harness takes `M` up to `n` and `\mathrm{def}_M` with `U = ∅` allowed, so the law holds **vacuously whenever `e + \min(k, n−k) ≤ n−1`**
(witness `M = n`) or `e + k ≤ M−1`. At `n = 16` that is every case with `e ≤ 7`. "Zero violations" is therefore a test of
`e ≥ n/2` only. Requiring `U ≠ ∅` and `M < n` is the honest form, and it is that form which (SST)(N) states and which the
`n = 32` sets now probe.

`VERDICT (A25): do not commit as is.` Bank: A25.1; A25.2 split per finding 4; the `≥` of A25.3 with its hypotheses and the
`\max(q,\cdot)` branch; the `4`-set lemma; the correction to §247 6′/6″ (finding 3b). Mark `[X]`: (PA1), (SST), (A)'s bound,
"not in the power sums at all". Record the `n = 32` census as the new datum. **(Loc), (Deconv″), (Comb-q), the shifted window,
(Rank-core), (K), (★′) are open; the prize is not proved.**

---

## R14. Lane G's G27 — (Inv) is Theorem O; the retraction of §241.1, §251 items 1/3/5, G18.5–7, G26

*Round 14, reviewed **before** R13 was finished, on the coordinator's priority change. **Opened myself:** G27 whole; the note
§0–§3 (Theorem O, the six-sine lemma, both proofs, the census), §241 whole, §251 whole, §236 steps 4–7; G18 whole; G26 by
its item headers and boxed claims; O026 §170 (header, (b), (c)) and §171 whole. **Not opened (unverified):** G19, G22.4
(the sheet-parity descent and (C-res)), §232 and its harness, G27 item 5's orbit table, Lane C's verification.
**§228–§230 cannot be opened: they do not exist** (finding 3). **Private exact toys** (scratchpad `r14/`: `g27.py`, `e3.py`;
not banked): the determinant in exact `ℤ[ζ_{16}]`; the full chord-and-tangent arrangement of `μ_N` in **all of `ℙ^2(𝔽_p)`**,
`N = 8, 16, 32`, `p = 65537` and `1179649`; the signed relation counts at `ν = 32, 128`. **The prize is not proved.***

### The three findings that matter

**1. G27's central retraction `stands`, and it is worse for §241 than G27 says: "(Inv) holds over `𝔽_r`" is false as stated,
not in need of restating.** `[T]`-exact: altitude `(0,12),(1,10),(3,6)` and mirror `(0,8),(1,4),(15,12)` in `μ_{16}` (exponents)
both give `\det = 0` **exactly** in `ℤ[ζ_{16}]`; products `x_iy_i` are `(12,11,9)` and `(8,5,11)` — not constant, so not
(E2)-type; not all diameters, so not (E3)-type; the altitude one is **pair-free** with an **`Ω`-endpoint on every chord**.
The relations are monomial (`x_i' = −x_jx_l/x_i`), `−1 ∈ μ_{n_2}`, and reduction is injective on `μ_{n_2}`, so **the same
configurations are non-dihedral three-incidence involutions over `𝔽_r`**: in `ℙ^2(𝔽_p)` at both toy primes the non-centre,
non-vertex, finite points with `≥ 3` chords number **`16, 544, 6720`** at `N = 8, 16, 32` — Theorem O's census exactly
(`288 + 256`, `3136 + 3584`), and the pair-free two-polygon altitude points number **`64` and `1408`** ✓ G27's figures
(`16128` at `N = 64` not run by me). G18.5's (Inv) is false in `⟨0⟩` and in `⟨r⟩`; `K_{\rm inv} = Θ(n'^3)`.

**2. (Inv′) over `𝔽_r` is not "for Lane C" — it follows in three lines from the transfer, so G27.3's `[C]` `⟨r⟩` can be
`[P]` *given the gate*.** Let four **chords** of `𝒜` pass through one point of `ℙ^2(𝔽_r)` that is not a vertex point
`(1:x:x^2)` (there the involution is degenerate — the shared-endpoint case, excluded throughout). *(Tangents are not covered:
with them the bound is `2·3+2`, and `≤ 6` stays G27's `[C]`.)* Each triple's
determinant vanishes mod `𝔓`, hence in `ℤ[ζ]` (the transfer). Take lines `1, 2`, distinct. In characteristic `0` either
(a) they meet at one finite point `P` — then lines `3` and `4`, each concurrent with `1, 2`, pass through `P`: four chords
through `P`, so `P` is the centre by Theorem O and all four are diameters; or (b) they are parallel, `x_1y_1 = x_2y_2 = c` —
then the determinant of `(1,2,i)` is `±(s_1−s_2)(c − x_iy_i)`, so lines `3, 4` are parallel too: (E2)-type. Either way
dihedral. ∎ *No re-reading of §2's `ρ^3 = 1` step over `𝔽_r` is needed.* **Conditional on exactly one thing I did not
verify:** that the gate covers every twelve-term determinant at the conductor where it is applied — §241.1 needs G19's
sheet-parity descent for that (at the upper conductor the floor is `15.80` against a possible mass `144`), and **this lane
never gated §230–§245** (my entries jump from §229 to §246). Toy support: max chord multiplicity `3` and
`2·\text{chords} + \text{tangents} ≤ 6` at every non-dihedral point of `ℙ^2(𝔽_p)`, `N ≤ 32`, both primes — including
exterior and "non-real" points, which is what (Inv′) needs and what Poonen–Rubinstein `[S]` (interior points only, quoted
from memory by the note itself) does not give.

**3. §251 item 1's equivalence is wrong twice, I passed it in R12, and the safety-side consequence needs *less* than G27.4
uses.** `[X]` **on R12 finding 7**: I checked `Σ_AN(A) = ν^2`, `R_2 = Σ N^2`, the involution, and wrote "the load-bearing
step holds". It does not. *(i) G27.4(i) is right:* `N(A)` counts **ordered** incidences, `L_{x,y} = L_{y,x}`, so
`N(A) = 2k_A + t_A` and `N(A) ≥ 3` needs **two** chords — a double point of `𝒜`, `Θ(ν^4)` of them — whereas G18's (Inv)
counts chords. *(ii) a second hole, not in G27's list:* even "`R_2 = 2ν^2−ν ⟺ N(A) ≤ 2` for all `A`" is false. Exactly,
`R_2 = 2ν^2 − a_1 + Σ_{m≥3}m(m−2)a_m` with `a_m = \#\{A : N(A) = m\}`, and an `A` with **two fixed points** (`λ(y) = −λ(y')`)
has `N = 2`, lowers `a_1` by `2` and contributes the off-diagonal solution `(y,y;y',y')`. G26.1's gloss *"an `A` with `N(A) = 2`
is an unordered pair"* is the slip. Such pairs are the incidences of **one further involution `τ`, the one *fixing* `u_1, u_2`**,
record point `(2 : s : 2c)`, which is **not on the pencil**; `τ` is real iff (E4), so off (E4) it costs `≤ 2`. **Correct
statement:** `R_2 = D_2 ⟺ k_A + t_A ≤ 1` for every `A` — G27.4(i)'s "no multiple point of `𝒜`, tangents counted as lines".
*(iii) what Halász needs:* `R_2 = Σ N^2 ≤ (\max N)·ΣN`, the non-dihedral `A` have `N ≤ 8` by multiplicity `≤ 3`, and the
pencil meets the line at infinity once and the centre at most once, so **`R_2 ≤ 8ν^2 + 2ν^2` off (E1), in `⟨0⟩` by Theorem O
and in `⟨r⟩` by finding 2 — with no real structure at all.** G27.4(a)'s sharper `2ν^2−ν+O(1)` off (E4) is correct
(re-derived: `P + c\bar P = s` and its conjugate give `P^* = (s−c\bar s)/(1−\lvert c\rvert^2)`; the pencil is real iff
`\{u_1,u_2\}` is stable under `u ↦ 1/\bar u`, i.e. both on `S^1` or mutually inverse ✓) but is `⟨0⟩`-only and is not what
§251.6 uses. So §251.6 survives, in both fields, with Markov constant `10ν^2`.

### Item by item

**(1) `stands`.** Chord `\{P : P + xy\bar P = x+y\}` ✓ (both endpoints satisfy it, it is a real line); `α = (\bar P:1:P)` ✓;
circle lemma ✓ — three distinct `y ∈ S^1` with `σ(y) ∈ S^1` force `σ(S^1) = S^1`, a Möbius map agreeing with its conjugate
on three points is real, and a real involution of a conic is Frégier at a real `P ∉ S^1`; `P = 0 ↔ y ↦ −y`, `a_1 = 0 ↔ y ↦ c/y` ✓.
*"Never linked":* confirmed by `grep` — past §4 of the note, "Theorem O / orthocentre / altitude" never occurs near "(Inv)";
§236, §241, §251, G18, G26 do not cite §0–§3. **Worse than a missed link:** the note's own hyperbolic paragraph (`:872`) already
states *"a hyperbolic half-turn or reflection maps at most six of its ideal vertices to ideal vertices, unless it is one of the
polygon's own symmetries"* — that **is** (Inv′), in the committed text, under the same title. G27.2 ✓ (`\bar D = −D/Π`: the
mirror swaps columns `1, 3` and scales row `i` by `(x_iy_i)^{-1}`; `D/\sqrtΠ` imaginary ✓).
**(2) `stands`.** Finding 1. *Precision for the coordinator's summary:* "generically pair-free" is true of the **altitude**
family only (`128` of `256` at `N = 16`, `2816` of `3584` at `N = 32`); the **mirror** family contains a diameter by definition
and is never pair-free — G27.5 says this, G27.3's boxed `[X]` should. The incentre form `x_i = a_i^2`, `y_i = −a_ja_l` ✓
(re-derived: `−e_3^2V + e_3^2V = 0`) — and it lands in the two-polygon setting *automatically*, `x_i` a square.
**(3) `stands-with-fix`.** Finding 2. *Survives in §241.1:* the floor chain to `μ(α) ≥ q^{2\lvert J\rvert/φ(N)}`; "one conductor
down the floor is squared"; the transfer itself (masses against the floor). *Dies:* every sentence saying (Inv) **holds** or
**closes**. *"First proved instance of (K)"* survives **only** restated as "the three-incidence locus set over `𝔽_r` is the
reduction of the characteristic-`0` one — reduction adds no loci"; that is a good-reduction statement and is what the gate proves.
**(4) `stands-with-fix`.** Finding 3. Add `τ` to the theorem's excess (`< 64` still ✓: `8·6 + 4`). `N ≤ 6` `[C]`: supported,
`2k+t ≤ 6` at every point in my runs; `(2,1)` points exist (`16, 96, 448`), `(3,1)` none.
**(5) `stands-with-fix`.** `λ(−y) = 1/λ(y)` at `u_2 = −u_1` ✓ by direct computation — **O026 §171's "`−1/λ`" is a slip**, in
its header and its closing paragraph. `N_{22} = 6ν^2 − 12ν` ✓ exact at `ν = 32` (`5760`, both primes) and at `ν = 128`,
`p = 1179649` (**`96768`, §171's entry**); `8 − 16/ν = 7.875` ✓. (E3) alone `4 − 4/ν` ✓ exact at `ν = 32`. **Fix:** "(E2) alone
`3/2 − 3/(2ν)`" is **not** exact — at `(g, g^3)`, `ν = 32`, `N_{22} = 2978 = 3ν^2−3ν+2` at both primes, a characteristic-`0`
double point on a real pencil (this point is (E4)); invisible at three decimals. Tag the column "up to `O(ν^{-2})`". *(At
`ν = 128`, `p = 65537` every row is inflated — `ν^4/p ≈ 4·10^3` birthday collisions — a reminder that the `⟨r⟩` statement
is about one large prime.)*
**(6) `stands`, and the damage is differently shaped from G's guess.** **§228, §229, §230 are not in the committed note** — no
such headings in `notes/`, none in `git log -S`; this lane's verdicts on the §228/§229 drafts were "do not commit" (R6, R7).
Yet §227 cites §229.4, §236 cites §228.5, §229.1–3, §230.1, §230.3, and §241.1 cites "the sheet-parity split of §230".
**Dangling references in committed text, one of them carrying §241.1's conductor descent.** What breaks, read from what does
exist: §236 step 7's *"Discharging it gives `\#\mathrm{Bad} ≤ K_LC_1 + E_F ≤ B`"* — the residue **is** discharged, by Theorem O,
and the answer is a `Θ(n'^3)` locus set, so the inference fails as written. G18.6's union bound becomes
`Θ(n'^3)\binom{n'−2}{s−2} ≈ Θ(n's^2)\binom{n'}{s}`, **above the trivial count `\binom{n'}{s}`** — vacuous, not merely too weak.
*But O026 §170(c)'s own accounting gives a rich non-dihedral `S''` the same coefficient `2/69` as a non-rich one* (the cap is
`Q_{S''}`'s two polygon roots, not the incidence count), so **multiplicity `3` does not enter term (C) at all; the open
quantity is purely `\#\{S'' : α(S'') ∈ 𝓜_3\}` with `\lvert𝓜_3\rvert = Θ(n'^3)`** instead of `2^{45}` candidates — a large
improvement on §170's own count, and still unbounded. G27.6(i) is right that it is open.

### The `[X]` markers the committed text needs, sentence by sentence

- **§241** title *"(Inv) closes over `𝔽_r` — the first proved instance of (K)"*; item 1 heading *"and (Inv) closes"*; the boxed
  *"(Inv) … holds over `𝔽_r` as over `ℚ`: the first proved instance of (K)"*; *"what closes is (Inv), **not (K)**"*; net
  movement *"gained its first closed instance"*. → *(Transfer)* as in (3) above; (Inv′) `[P]` `⟨0⟩`, `[P]`-given-the-gate `⟨r⟩`.
- **§251** title (*"**is (Inv)**"*, *"already closed at one prime"*, *"exemption set is computed exactly"*); item 1 **both** `⟺`
  (→ `k_A + t_A ≤ 1`; → "double point of `𝒜` on the pencil"); item 3 *"leaves exactly three cases"* (they are the cases with
  `N(A) = ν`, not the failure locus of exactness); item 4 *"the sign in `λ(−y) = −1/λ(y)`"* and *"an account, not a
  prediction"* (→ derived, `8 − 16/ν`); item 5 *"**Over `𝔽_r` this is settled**"* and *"Over `ℚ` it is reduced"* (→ decided:
  Theorem O); item 6 *"`2ν^2`"* (→ `10ν^2`) and *"given item 5"* (→ "given (Inv′)", which in `⟨0⟩` is unconditional); item 7
  *"closed over `𝔽_r`, and reduced over `ℚ` to a twelve-term matching whose residue is the 165 pairings"*; item 8 *"Proved:
  the identification (item 1) … the exemption computation"* and *"(Inv) over `ℚ`"* in the open list.
- **§236 step 7**: *"which is (Inv) (§230.3, Lane A)"* (it is G18, Lane G, and false); *"Discharging it gives …"*; *"one is a
  finite computation with `165` cases left"*. **§227, §236, §241**: every citation of §228–§230.
- **`HANDOFF_20260920_DECONV.md`**: §2's first bullet (*"closed over `𝔽_r` (§241) … closes at `d = 2` over `𝔽_r`"*), §5 item 1
  (*"(Inv) over `ℚ` … single highest-value open item"*), §5 item 5 (*"(E3)'s constant computed from the sign"* — done; no sign).
- **O026 §171**: *"`λ(−s) = −1/λ(s)`"*, twice. **G18.5** (Inv); **G18.6** `K_{\rm inv} = O(1)`; **G18.7** *"instance not found"*;
  **G26.1** the `⟺` and the `N = 2` gloss, **G26.3–5**. **This file, R12 finding 7** — marked above.

`VERDICT (G27): commit with the fixes` — add `τ` and the exact `R_2 = 2ν^2 − a_1 + Σm(m−2)a_m` (finding 3); replace "for
Lane C" by the three-line argument, conditional on the gate's coverage (finding 2); say "altitude family" where "generically
pair-free" is claimed; tag the (E2) column approximate; cite the note's `:872`. **Then the `[X]` list above, in the same
commit** — a retraction that lands in the lane file and not in §241/§251 leaves the handoff asserting a false theorem.
**Open after this round: term (C) with a `Θ(n'^3)` locus set; G19's descent, ungated; (Loc), (Deconv″), (Comb-q), the shifted
window, (Rank-core), (D′₂-dom′), (K), (★′). The prize is not proved.**

---

## R15. Gate on the §252 draft (from G27 + addendum, R14, I19, C22 addendum)

*Round 14b. **Opened myself:** the draft whole (`scratchpad/sec252_draft.md`); the G27 addendum items 0, (a), (1), (b); the
C22 addendum's two transfer lines; the note's lines 1934 and 2577; `grep` counts for §228/§229/§230/§232. **Not opened
(unverified):** I19 (so Poonen–Rubinstein's `a_3(n)` formula and the "maximum `3` for `6 ∤ n`" are `[S]` on Lane I's word;
I checked only the algebra), NS1001 §20(e), the rest of the two addenda, G19–G22. **The prize is not proved.***

**1. `BLOCKING` (small) — (Inv′) and (Mult-2) omit the vertex exclusion.** As printed, *"through a point of the plane that
is neither the centre nor a dihedral point at infinity pass at most three chords"* is false at a vertex point `(1:x:x^2)`,
through which `ν−1` chords pass. Theorem O excludes vertices; R14 finding 2's `⟨r⟩` argument is for a **non-vertex** point
(the draft's proof says so; its statement does not). Add *"nor a vertex"* to both displays. Item 5 is unaffected: off (E1)
every `σ_A` is a genuine involution and its record point is never a vertex point. *Also in item 3:* `⟨0⟩` is "Theorem O, §0,
proof §2", not "§3"; and Theorem O is about **real** `P` — add the one line that a non-real point of `ℙ^2(ℂ)` lies on at most
one real line, hence on at most one chord, so (Inv′) `⟨0⟩` holds at every point of the record plane.

**2. `BLOCKING` (small) — item 4 is tagged `[P]` `⟨r⟩` with no conditional, and it is the source of item 3's.** *"One
conductor down"* **is** the ungated sheet-parity descent. Item 3 carries the condition; item 4, which item 3 cites for the
transfer, does not; nor does the boxed (Transfer). Tag item 4 `[P]`-given-the-descent, and say in the box *"given G19's
descent (ungated)"*. With that, check (5) passes everywhere else: item 3 ✓, item 5 ✓ (*"conditional in `⟨r⟩` on the ungated
descent"*), item 9 ✓, closing line ✓. *`FIX`, parametric discipline:* `72`, `15.80`, `144`, `2^{45}` are instantiation
numbers inside statements — mark them *(instantiation)* as §241.1 does.

**3. `FIX` — item 9's constant is wrong.** (Mult-2) gives `N(A) ≤ 6`, so `R_2 ≤ 6ν^2 + 2ν^2 = 8ν^2 = 4D_2(1+o(1))` off (E1);
`3D_2` holds only off (E1), (E2) **and** (E3). (G27's own title says `8ν^2`.)

**4. `FIX` — item 1's box contradicts item 5(i).** *"three incidences `=` three chords concurrent at `P`"* is exactly the
identification item 5(i) retracts: incidences are ordered, and whenever `x, y` both lie in `Ω` the pairs `(x,y)`, `(y,x)` are
two incidences on one line — in G18's two-polygon setting too. Write *"three incidences **on three distinct lines**"*. The
circle lemma's hypothesis (check 3): **sufficient, and redundant** — `σ` is a function, so three incidences always have
three distinct sources; "three incidences" alone gives three points of `S^1` mapped into `S^1`. Keep it or drop it.

**5. Check (1) — yes, that is my argument, and "two dihedral values" is right.** `N(A) = 2k_A + t_A`, `t_A ≤ 2` because an
involution has two fixed points, `k_A ≤ 3` by (Inv′): `[P]`, no tangent bound used ✓. A non-real `σ_A` has `N ≤ 2` by the
circle lemma in `⟨0⟩`; in `⟨r⟩` finding 2 covers every non-vertex point. The pencil is the line `(c, −s, 1)`; it is never
the line at infinity `(0,1,0)`, so it meets it once, at `(1:0:−c)`, which is `y ↦ c/y`, dihedral iff `c ∈ Ω` (E2); and it
contains the centre `(0:1:0)` iff `s = 0` (E3). **At most two dihedral `A`, exactly as written** ✓.

**6. Check (2) — not strengthened** ✓, given finding 1's vertex clause. The tangent sentence and the parenthesis on `N ≤ 8`
are accurate. *One addition the G27 addendum supplies and the draft should carry:* the **tangent stratum is non-empty** —
the dihedral pencil `y ↦ c/y` with fixed points `±u` on the polygon (`xy = u^2`, which is Lane A's `4`-set `\{u,−u,x,y\}`) —
so "tangents" in (Mult-2) is not a formality.

**7. Check (4) — §232 is absent too** (`grep '^## 232'`: `0`; the note runs §231, §233), and its citations are equally
dangling. Token counts: §228 `3`, §229 `9`, §230 `10`, §232 `9` — `31`, "some thirty" ✓. **Two fixes.** (a) The citing
sections are **not only** §227, §236, §241, §251: the `20` citing lines also fall in §225, §231, §233, §234, §238, §242, §246
and §250 (line-to-section map checked) — write "a dozen sections from §225 to §251". (b) *"Their drafts received 'do not commit' (R6, R7)"* is true of
**§228 and §229 only**; this lane never saw a draft of §230 or §232. Say so — it is attribution to me that I did not make.
*"Their content lives only in lane entries (G19–G22) and scratch drafts"*: unverified by me; tag it.

**8. Check (6), attribution — three points.** (i) the `14` orbits / order `96` is G27.5's, correctly marked unreviewed ✓;
(ii) *"(C-res) is a merge-count condition … nothing more"* is the C22 addendum's sentence ✓, and *"the cap `3` is not needed
by the transfer"* is R14's observation, not Lane C's — attribute or leave unattributed; (iii) line 2577 is tagged **`[M]`**
in the note (measured, `n ≤ 32`) — the draft quotes it next to `[P]` text without the tag; add it. *"Frégier had zero
occurrences"*: true of the note; write "before this round". Item 2's conventions are mixed: the census `16, 544, 6720` and
"`128` of `256`" are for chords of **one** polygon `μ_N`, while "pair-free with an `Ω`-endpoint on every chord" is the
two-polygon reading with `n_2 = 16`, `Ω = μ_8`; the draft labels all of it `n'`. One clause fixes it.

**9. `NOTE` — verified as transcribed:** item 2's witnesses, determinants, products and counts ✓ (mine); the identity
`a_3 = \tfrac14\mathrm{Alt} + \tfrac12\mathrm{Mir}` ✓ algebraically (`n(n−4)[(n−8)/24 + (n−4)/16] = n(n−4)(5n−28)/48`;
`8, 208, 2464` ✓); item 5(ii)–(iii) and `τ` ✓; item 6 ✓ including the `+2`; item 7 ✓. Item 9's rigidity/multiplicity
paragraph overstates nothing.

**10. The pointer question.** *G18 / G26:* **not required** — they are lane-owned files, G27 in the same file already carries
the `[X]`, and the orchestrator does not write there; ask Lane G to add one line under each heading next round. *O026 §171:*
**not required for this commit**, since the slip changes no number and the section is `[D]` data; **recommended**, because
O026 is a separate committed note with no path to §252 — one line under the heading, same form as (a). (a), (b), (c) as
proposed are right and sufficient.

`VERDICT (§252): commit with the fixes` — the vertex clause in (Inv′) and (Mult-2) (finding 1); the conditional on item 4
and its box (finding 2); `4D_2` (finding 3); "three distinct lines" (finding 4); the two corrections to item 8 (finding 7);
the `[M]` tag, the convention clause and the tangent stratum (findings 6, 8). None needs a second pass. **Open: (Mult-2)'s
tangent case, G19's descent (ungated), term (C) with a `Θ(n'^3)` locus set, the re-gating of §228–§230 and §232, (Loc) at
`d ≥ 3`, (Deconv″), (Comb-q), the shifted window, (Rank-core), (D′₂-dom′), (K), (★′). The prize is not proved.**

---

## R16. What §252 left conditional: the descent behind (Transfer), the 31 dangling citations, and a triage of §231–§245

*Round 15. **Opened myself:** G19 whole, G22 whole, §241.1, §240 whole, §234 whole; every one of the 31 citing sentences;
the four surviving drafts `sec228.md`, `sec229.md`, `sec230.md`, `sec232.md` — which exist **only in the session scratchpad**
(`/tmp/…/scratchpad/`, outside the repository, volatile); my own R6/R7; headers and boxed statements of §231–§245 (items
read in full only where stated). **Not opened (unverified):** A12, A13, A14, G16, G17, I7 as lane entries (I read the
section drafts built from them), `ns1007_match_inv.py`, NS1003 §47. **Private exact toys** (scratchpad `r16/`:
`transfer.py`, `parity.py`, `mass.py`; not banked, no proof step). **The prize is not proved.***

### Part 1 — G19's sheet-parity descent. Verdict: **gap** in the two-polygon setting; **`[P]`, and no descent needed,** in §251/§252's setting

**1. `NOTE` — the floor chain is `[P]` `⟨r⟩`, re-derived.** `N = 2^k`, `h = φ(N) = N/2`, `α = Σ_{i<h}c_iζ^i`, `μ(α) = Σc_i^2`.
`Σ_σ\lvertσα\rvert^2 = Σ_{i,j}c_ic_j\mathrm{Tr}(ζ^{i−j})` and `\mathrm{Tr}(ζ^d) = 0` unless `ζ^d = ±1`, i.e. `d = 0` in the range
`\lvert d\rvert < h` ✓ `= hμ(α)`. AM–GM: `\lvert N(α)\rvert^2 = ∏\lvertσα\rvert^2 ≤ μ^h` ✓. `α ≠ 0` in `⋂_{j∈J}𝔓_j`, distinct
degree-one primes (`r ≡ 1 \bmod N`): `r^{\lvert J\rvert} ∣ N(α) ≠ 0` ✓. **`μ(α) ≥ r^{2\lvert J\rvert/φ(N)}`** ✓; at `N = n_2 = 2n'`
the floor is `r^{2/n'}`, at `N = n'` it is `r^{4/n'}`, the square ✓. §240.3 states the same criterion correctly and draws the
right conclusion from it: *a twelve-term relation at the upper conductor transfers, a twenty-term one does not.*

**2. `BLOCKING` — G22.4(b) gates each parity part separately at the lower conductor. That step is invalid.** G19.2's split
`ℤ[ζ_{n_2}] = ℤ[ζ_{n'}] ⊕ ζℤ[ζ_{n'}]` makes `D = D_0 + ζD_1 = 0` **two** equations *in characteristic `0`* (G19.2 tags it
`⟨0⟩`, correctly). **Modulo `𝔓` the direct sum collapses** — `ℤ[ζ_{n_2}]/𝔓 = 𝔽_r = ℤ[ζ_{n'}]/𝔭` — so `D ≡ 0` is **one**
equation `d_0 + z d_1 = 0`, and neither part need vanish. G22.4(b)'s *"factoring out one unit leaves an element of
`ℤ[ζ_{n'}]`; the gate therefore applies at conductor `n'`"* is true of `D_0` and of `D_1`, which are not known to lie in
`𝔓`, and false of `D`, which is. *Clean counterexample to the principle:* `1 + 2ζ_{16} ∈ 𝔓` for `𝔓 ∣ 257 = 1^8 + 2^8`, with part
masses `1` and `4`, both far below `257^{1/2} = 16`; the true gate is not violated (`μ = 5 > 257^{1/4} = 4.0`).
The Galois conjugate does not help (`τD ∈ τ𝔓 ≠ 𝔓`), and the relative norm `D_0^2 − ζ^2D_1^2 ∈ 𝔭` gains nothing (floor and
mass both square). **The same slip is in committed text:** G19.2's *"the mass to gate is at most `8`"*, §234.3's *"Lane G's
splitting brought it to eight"*, §241.1's *"puts (Inv)'s twelve terms one conductor down, where every merge pattern
clears — masses `20, 18, 72`"*, and §252 item 4's *"one conductor down, has mass `≤ 72`"*.

**3. The exact hypothesis under which (Transfer) holds.** Let `N_D` be the least conductor with `D ∈ (\text{unit})·ℤ[ζ_{N_D}]`
— i.e. **all twelve monomials in one coset of `μ_{N_D}`**, not each part separately. Then
> **(Transfer) holds for `D` whenever `μ(D) < r^{2/φ(N_D)}`.**
 (a) **Same-parity determinants** (all `y_i ∈ Ω`; in particular **the whole single-polygon setting of §251/§252**, where
 `Ω_2 = Ω = μ_ν` and the conductor simply *is* `ν`): `N_D ≤ n'`, floor `r^{4/n'}`. For six distinct points `μ(D) ≤ 72`,
 `[P]`: each group `P_i·\{x_j, y_j, x_k, y_k\}` contributes at most `2` to any folded coefficient, so `\lvert c_a\rvert ≤ 6`
 and `μ ≤ 6·12`. With tangents `μ ≤ 144` trivially (`[T]`: observed maxima `46` without tangents, `72` with, `N ≤ 32`,
 stable from `N = 16`). **So (Transfer) and (Inv′)`⟨r⟩` hold for every determinant, tangents included, under the single
 numeric hypothesis `r^{4/ν} > 144`** *(instantiation: `249.74`)* **— no descent, no (C-res), no multiplicity cap.** §252
 items 3 and 5 may **drop "conditional on the ungated descent"** for the Halász consequence and replace it by that inequality.
 (b) **Mixed-parity determinants** (some `y_i ∈ μ_{n_2}∖μ_{n'}` — the generic case of O026 §170's term (C)): `N_D = n_2`,
 floor `r^{2/n'}` *(instantiation `15.80`)*, and `μ(D) = μ(D_0) + μ(D_1)`. **Proved:** `μ(D) ≤ 15`, i.e. no same-sign merge
 (`12`) or exactly one (`14`) — this is §240.3's "transfers with `≈ 25` bits to spare". **Not proved:** mixed parity with two
 or more same-sign merges, or a triple (`μ ≥ 16`). These exist (`[T]`, `n_2 = 16`: mixed-parity non-vanishing `D` occur at
 every even mass from `16` to `46`; a merge pattern at `N` persists at `2N` under `b ↦ 2b`, so they persist at the prize
 conductor). Each same-sign merge is one exact monomial relation on the six points, so the uncovered set is a union of
 codimension-`≥ 2` monomial families.
> **(C-res′) `[C]` `⟨r⟩`** — *no mixed-parity twelve-term determinant with `μ(D) ≥ r^{2/n'}` is a non-zero element of `𝔓`.*
 G22.4's boxed *"(C-res) is negative: no merge pattern defeats the gate"* is `[X]`; (C-res′) is what is open.

**4. Can (Inv′)`⟨r⟩` be rescued for the uncovered determinants?** Not by the toy route: `[T]` the transfer **genuinely fails
below the floor** — at `N = 16`, `384` accidental concurrences at `p = 97` and `32` at `p = 193`, none at the six larger primes tested
(`4129, 65537, 114689, 1179649, 26873921, 26874017` — `[X]` R17: I first wrote "none from `p = 4129` up", which the run does not show; only `p > 72^4` is covered by the gate) —
so toy primes say nothing about `r`, and **my R14 census at `p = 65537` was degenerate evidence** (`2` has order `32` modulo
a Fermat prime, so twelve-term sums of `32`-nd roots are small integers); the `p = 1179649` run stands as `[T]`.
`[T]` also: at `n_2 = 16`, every `p < 20000`, **no** mixed-parity accident has both part masses below `p^{1/2}` — G22.4(b)'s
*conclusion* is unrefuted at toy size although its argument is invalid. Heuristically the uncovered set is `O(n'^4)`
configurations against `r`; that is not a proof. **What actually consumes the uncovered case:** only term (C) over `𝔽_r`
(`\lvert𝓜_3\rvert = Θ(n'^3)` needs "reduction adds no loci" in the two-polygon setting) — which is open regardless. **Nothing
on the Halász side consumes it.**

**5. `FIX` — G22.4(a)'s "maximum mass `= 20`" and §241.1's "true mass `≤ 36` with the cap `3`" are not what the masses are.**
`[T]` six distinct points give every even mass up to `46`. The figures `20, 18, 72` should not be quoted anywhere.

### Part 2 — the dangling citations

**Where the content lives.** §228 `←` A12 (+ I7.1, I7.2); §229 `←` A13; §230 `←` G17–G18; §232 `←` A14. Drafts survive only in
the volatile scratchpad. **Gate status:** §228, §229 drafts — *do not commit* (R6, R7), with a positive finding on specific
items; **the scratch drafts are the pre-fix versions** (`sec229.md` still prints `2.98 = 2/(ρσ)`, `sec228.md` still prints
the equality clause R6 finding 12 killed). §230, §232 and the lane entries A12, A14, G17 — **never gated**; G18 gated only
by R14 (G18.5–7 `[X]`). Classes: **(a)** repointable to gated content; **(b)** ungated `→ [C]`; **(c)** refuted `→ [X]`.

| # | line, in § | cites | what the sentence needs | lives in | class |
|---|---|---|---|---|---|
| 1–2 | 3939, §225 | §229/§230 | provenance of the marker "§167(b) is scoped" | `LANE_S_SCOUT.md:453`; R7 (`:576`) | **(a)** → scout + R7 |
| 3 | 3939, §225 | §229.5 | the `2\%` reconciliation `(68/60)(63/66) = 1.0818` | R6 finding 8 (verified exactly) | **(a)** → R6.8 |
| 4–6 | 3971, §227 | §229.1, §228–§229 | a notation warning (`q`, `r` collisions) | — | **(a)** delete-in-place by pointer; carries no mathematics |
| 7 | 3987, §227 | §229.4 | "the incidence half is sent to the geometry of `ℙ^2`" | A13 / `sec229.md` item 4 | **(c)**: §229.4's `8n'^6` "accident count on explicit points, not a structural statement" is superseded by G18.3 (`O(n'^4)`) and refuted in kind by §252.2 (`Θ(n'^3)`, structural) |
| 8–9 | 3993, §231 | §228–§230 | numbering note "held in the gate" | — | **(a)**; replace by "never committed; see §252.8" |
| 10 | 4018, §233 | §232-round | attribution Rédei–de Bruijn–Schoenberg | `LANE_I_CODING.md:528`; `audit_refs_listdecoding.md` | **(a)** → I-lane (`[S]`, from memory there) |
| 11 | 4024, §233 | §232 | (Match) as a statement | A14; trivial — re-derived below | **(a)** → finding 6 of this entry |
| 12 | 4026, §233 | §232 | rhetorical | — | **(a)** |
| 13 | 4034, §233 | §232.4 | deficiency `−5` for (Rank₂-flat) | A14 / `sec232.md` item 4 | **(b)**; low risk (three relations have rank `≤ 3`; `N = 8`) |
| 14 | 4038, §233 | §230.1 | "gluing is dead" `[X]` | G17.1 | **(b)** |
| 15–16 | 4057, §234 | §230–§232 | "twelve is under the cut, and the splitting brought it to eight" | G19.2 | **(c)** — Part 1 finding 2 |
| 17 | 4104, §236 st. 5 | §232 | (Match) measures the shortfall `−5` | A14 | **(b)**, low risk — **load-bearing** |
| 18 | 4106, §236 st. 6 | §229.2 | the direction lemma | A13; hub half follows from `B_{c⊔\{x\}} = A_c − xB_c`, which R6 finding 1 verified | **(a)** hub half → R6.1; **(b)** reflection half (`g = Y+τ_S`), never checked |
| 19 | 4106, §236 st. 6 | §230.1 | `e^* ≥ 4` closes with the entropy-free constant | G18.1 `←` G16.4, G17 | **(b)** — **load-bearing** |
| 20 | 4106, §236 st. 6 | §229.1 | the hub count "**now a theorem**" | A13; R6 findings 1–3, R7: *sound with three wording repairs and 1(b) narrowed* | **(a)** → R6.1–3 + R7, **with the repairs** — **load-bearing** |
| 21–22 | 4110, §236 st. 7 | §228.5, §229.3 | (Step B-2), and the `0.45` bits | A12, A13 | **(c)** for §228.5 as printed (equality clause, R6.12; fibre `1/n'` → `(r−2)/n'^2`); **(b)** for §229.3 (R6 findings 5–7 blocking, unfixed) — **load-bearing** |
| 23 | 4110, §236 st. 7 | §230.3 | (Inv) | G18.5 | **(c)** — §252.2; and the attribution "Lane A" is wrong |
| 24 | 4110, §236 st. 7 | §232 harness | "the residue is exactly `165`" | `experiments/ns1007_match_inv.py` | **(c)** as a *residue*; the count is `[T]`, unreviewed |
| 25 | 4155, §238 | §232 | "same species as the (Inv) residue" | — | **(c)**, rhetorical |
| 26 | 4206, §241 | §230 | the sheet-parity descent | G19.2, G22.4(b) | **(c)** — Part 1 finding 2 |
| 27–28 | 4229–30, §242 | §230.2 | §170(C) `=` the secant census at `m = 2` | G18.2–4, `⟨any⟩`; R14 read G18 whole and used G18.3; R15 checked its identification with chords | **(a)** → G18.2–4 |
| 29 | 4307, §246 | §230 | "`t = N−a` (… §230's rotation)" | not in `sec230.md` (no "rotation" there) | **(a)**, but the pointer is wrong at source — drop it |
| 30 | 4529, §250 | §229.3 | "O026 §169's `2/(n'−m+1)` is the entire proved part" | O026 §169 itself; R6 finding 6 ✓ | **(a)** → O026 §169 |
| 31 | 4566, §251 | §232 | "residue is the 165 pairings" | — | **(c)** — already `[X]` by §252 |

**Totals (recounted row by row):** **(a)** `16`, **(b)** `6` (counting the split row 18 as (b)), **(c)** `9` — `31`.

**6. `NOTE` — (Match) itself is `[P]` `⟨0⟩` and can be banked in one line; its table cannot.** In the basis `\{ζ^a\}_{a<n/2}`
the coefficient of `ζ^a` is (terms at `a` with sign `+`, or at `a+n/2` with sign `−`) minus (the reverse); it vanishes iff
the two groups have equal size, i.e. iff the terms pair off with *equal exponent and opposite sign* or *antipodal exponent
and equal sign* ✓ — a fixed-point-free involution `π` with `⟨A_k − A_{π(k)}, b⟩ ≡ \tfrac n2[ε_k = ε_{π(k)}]`. **But §232.3's
table is `[X]` in its first row and `[C]` in the next two:** "(Inv): `ρ = 6`, `ρ−N = 0`, a bounded conductor-free list" is
the rigidity slip of §252.9 — the altitude pairing has rank `3` (G27.5) and carries a `Θ(n'^3)` family — and §232's own
fence says the ranks were *"not done"*. **"Two hubs: `ρ = 10`, sporadic — which makes §229.1(c)'s `Θ(1)` unconditional" is
the same inference from the same unverified column.** That sentence is the one to worry about: it is what §236 step 6's
"now a theorem" silently leans on for hub *multiplicity* (R6 accepted the classification, not the multiplicity — A13 itself
lists it as "the one structural unknown left").

**7. The citations that are load-bearing for §236's contradiction argument.** *(i)* **Step 6, §230.1** (#19): the `e^* ≥ 4`
half of the twisted-layer bound — ungated (G16.4, G17, G18.1); without it step 6 is `[C]` throughout, not `[P]`/`[C]`.
*(ii)* **Step 6, §229.1** (#20): the hub count — repointable to gated content, **but only the classification**; hub
multiplicity rests on §232.3's second row. *(iii)* **Step 7, §228.5/§229.3/§230.3** (#21–23): (Step B-2) and (Inv) — refuted
as printed; §252.7 already says step 7 no longer closes. Step 5's §232 (#17) is load-bearing in name only: (Rank-core) is
`[C]` either way, and `−5` is arithmetic. **Net: §236 is "seven steps, four proved", with step 6 `[C]` and step 7 `[X]`**, and
its closing paragraph ("five of the seven steps are proved"; "one is a finite computation with `165` cases left") is `[X]`.

### Part 3 — triage of §231–§245 (headers and boxed statements read; items in full only where marked †)

| § | what it claims at `[P]` | rests on | used later by | risk |
|---|---|---|---|---|
| 231 | the three-part template (`[P]` "on our side") | §216–§226; literature from memory | nothing | **low** — `[D]`; fix the numbering note |
| 233† | rigidity `=` the diameter; shortening `↔` puncturing, `μ+k ≤ p`; the index `ρ_π − N` | the four-line proof (sound); §212.4; **§232's table** | §234, §236, §238, §240.1 | **needs gate** — item 3's "`≥ 0` means sporadic" is the §252.9 slip stated as a principle; `[X]` on the (Inv) instance |
| 234† | `δ^* ≤ (1−ρ) − 3/n` "for every rate and every budget" | the staircase `[C]`, §216 | nothing in §246–§252 | **needs gate** — a bound on the prize quantity; the title drops "given the staircase" and the side condition "the `n/2`-gon's quotient hides more than `B`"; item 3 carries Part 1's slip → **`[X]`** on "brought it to eight" |
| 235 | binary exponents; a clique is a tower of diameters; agreement in orbit quanta; `a^* = \lvert H^*\rvert+1` `[P]`/`[C]` | §198, §233.1 | §234 | **low**, expository; "nothing else cancels" is `⟨0⟩` and untagged |
| 236† | the seven-step contradiction | everything | handoff (RANKCORE), §238 | **suspect** — Part 2 finding 7 |
| 237 | cliques `=` ultrametric balls; every ball sums to zero | §235.2 | nothing | **low**; field tags missing |
| 238† | `v_u(\det) ≥ j−1` for every minor (`[X]` on §221.3); Fitting gap; `[T]` "the smallest number that kills the family is `4`" | row reduction mod `u` (looks sound, one line); an unnamed harness | §241.3, §243 | **needs gate** — item 1 probably fine; item 3's harness is not named in the text |
| 239 | "the division is always by `2`" | §237 | nothing | **low**, `[D]` in substance |
| 240† | the factorisation (Rank-core)`_r ⟺` (Rank-core)`_0 +` no alias cores; "no residual rigidity over `𝔽_r`"; **the gate, adjudicated** | lifting lemma (C-lane); NS1003 §47 | §249.8, A25.6, §252, R14–R16 | **needs gate, first in the queue** — item 3 is correct (re-derived above) and is what Part 1 runs on; item 2's "(Match) has no content over `𝔽_r` at all" and "alias space has dimension `n/2−1`" are strong `[P]` claims I did not check; item 4's "out of reach permanently" is a `[D]` wearing `[P]` |
| 241† | (Inv) closes over `𝔽_r`; (GR_r) finite flat; the `55`-class hyperplane | G19/G22, C-lane; two harnesses | §251, handoff | **suspect** — item 1: §252 + Part 1 above; item 2(b) "`\#\mathrm{Bad}(𝔽_r) ≤ \deg = \#\mathrm{Bad}(ℂ)`" is conditional on a flatness nobody has, yet reads as a gain; item 3 `[T]` ungated |
| 242 | the osculating flag `=` the Wronskian filtration | §211.3, G18.2–4 | nothing | **low** |
| 243 | pair rotation: a relation survives `⟺ v_i + v_j = 0` | one line, checks ✓ | nothing in §246–§252 | **low**; item 4 is `[C]` |
| 244 | fold `=` decimation; "spectral gap forces periodicity" | NS1003 §65 (`⟨0⟩`) | §245, §246, handoff | **low** — dictionary; the needed statement is correctly marked as needed, not proved |
| 245 | priority `[X]`; literature negative `[S]`; the native statement `[C]` | §109, §137; literature | §246 (retracts §245.4 — gated in R8/R9) | **low** — already handled |

**Queue, in order:** §240 items 1–2 (everything `⟨r⟩` in §246–§252 cites §240.2); then §236 rewritten against Part 2;
then §233.3 with §232's table; then §234; then §238.3's harness; §241.2(b).

`VERDICT (descent): gap` — (Transfer) and (Inv′)`⟨r⟩` are **`[P]` under `r^{4/ν} > 144` in the single-polygon setting, which is
all that §252 item 5 and §251 item 6 consume, and the "ungated descent" conditional can be removed there**; in the
two-polygon setting they are `[P]` for `μ(D) < r^{2/n'}` and **`[C]` — (C-res′) — beyond**. `[X]` needed on G19.2's "at most
`8`", G22.4(b) and its box, §234.3's last sentence, §241.1's descent sentence, §252 item 4's "one conductor down, has mass
`≤ 72`", and on my own R14 finding 2's phrase "possible mass `144` … G19's descent" (the descent was not merely ungated; it
is wrong, and for the consumer that matters it was never needed).
**Open: (C-res′); term (C) with a `Θ(n'^3)` locus set; hub multiplicity (§232.3 row 2); §236 steps 5–7; the gating of §240;
(Mult-2)'s tangent case; (Loc) at `d ≥ 3`, (Deconv″), (Comb-q), the shifted window, (Rank-core), (D′₂-dom′), (K), (★′).
The prize is not proved.**

---

## R17. Gate on the §253 draft (R16 turned into a section)

*Round 15b, one pass. **Opened:** the draft whole; the banner of `notes/lanes/drafts/DRAFT_sec229.md`; my R16 and its toy
outputs. One new private check: `2` has order `294912` modulo `1179649` and the least residues of `μ_{32}` there are
`1, 24372, 154032, …` — that prime is **not** degenerate. **The prize is not proved.***

**1. `FIX` — check (1): the wording over-claims by one clause; and the honest version is a small gain.** *"(Transfer) and
(Inv′)`⟨r⟩` are `[P]` for every determinant, tangents included"* runs two statements together: (Transfer) is a statement
per determinant, (Inv′) is not, and (Inv′) is about **chords**. Write: *"**(Transfer) is `[P]` for every determinant, tangent
lines included; hence (Inv′)`⟨r⟩` is `[P]`**"* — and add what the tangent coverage actually buys: **(Mult-2)`⟨r⟩ ⟸`
(Mult-2)`⟨0⟩`** (any four lines of `𝒜` through a non-dihedral, non-vertex point of `ℙ^2(𝔽_r)` are four such lines in
characteristic `0`, by the same three-line argument), so **(Mult-2) is now a single characteristic-`0` statement, `[C]` only
through its tangent case.** The `72` bound is safe where it is used: chords through a common non-vertex point share no
endpoint, so the six points are distinct ✓. *Title:* "`[P]` outright" → "`[P]` under one inequality".

**2. `FIX` — check (2): right consequence, and one sentence of item 4 is my error, inherited.** "§252 item 2's `[T]` rests on
that prime alone" ✓ — and that prime is sound (above). **But *"none from `p = 4129` upward"* is not what the run shows**: it
tested six primes (`4129, 65537, 114689, 1179649, 26873921, 26874017`), not a range; only `p > 72^4` is covered by the gate.
Write *"none at the six larger primes tested"*. Corrected in R16 in place, marked `[X]`.

**3. Check (3) ✓, with two marks.** The (Inv) row is verbatim ✓. The two-hub row is a **paraphrase** inside quotation marks —
`sec232.md` reads *"sporadic, not a family — which makes §229.1(c)'s `Θ(1)` unconditional"*; quote it or drop the marks.
*"the altitude pairing has rank `3`"* is G27.5's orbit table, **`[T]`, unreviewed** — attribute and tag it. (The refutation
does not depend on it: a `Θ(n'^3)` family of non-degenerate solutions cannot come from a pairing of rank `N`, whatever the
rank is.)

**4. Check (4) ✓.** `∏_{k\,\mathrm{odd}}(a + ζ_{16}^k) = a^8 + 1`, so `N(1+2ζ_{16}) = 2^8(2^{-8}+1) = 257`, prime, `≡ 1 \pmod{16}` ✓;
parts `D_0 = 1`, `D_1 = 2`, masses `1`, `4` ✓; `257^{1/4} = 4.0039 < 5` ✓.

**5. `FIX` — check (5): one of the nine is mis-stated.** *"§238's and §241's uses of the descent"*: **§238 does not use the
descent.** Its citation (R16 row 25) is *"the same species as the (Inv) residue of §232"* — `[X]` because the residue is
retired. Only §241's is the descent. The other eight are right. *Also:* "16 repointable to **gated lane entries**" — several
repoint to O026 §169, the scout's file, this file, or are notes with no mathematics; write "repointable to existing content".

**6. Check (6) ✓ — item 7 contains no verdict I did not give.** Grades, order and reasons match R16's table; "§242–§245" is
the right compression; A25.6 may be added to §240.2's citers.

**7. `NOTE`.** Items 1, 2, 3(b), 6 transcribe R16 correctly. The pointer plan (§234, §236, §240 queue note, second pointer
under §241 and §252) is right and sufficient; §238 needs none. The banner is accurate. Item 3's "and nothing else" is
correct for `R_2 ≤ 10ν^2` (it uses (Inv′), `t_A ≤ 2`, and two dihedral `A`).

`VERDICT (§253): commit with the fixes` — four one-clause edits: split the (Transfer)/(Inv′) sentence and add
(Mult-2)`⟨r⟩ ⟸` (Mult-2)`⟨0⟩` (finding 1); "the six larger primes tested" (finding 2); mark the paraphrase and tag the rank
`[T]` G27.5 (finding 3); §238's citation is the residue, not the descent, and "existing content" (finding 5). No second pass.
**Open: (C-res′); the gating of §240, §233.3, §234, §238.3, §241.2(b) and the four drafts; term (C); (Mult-2)'s tangent case
in `⟨0⟩`; (Loc) at `d ≥ 3`, (Deconv″), (Comb-q), the shifted window, (Rank-core), (D′₂-dom′), (K), (★′). The prize is not
proved.**

---

## R18. Round 5 (2026-09-27) — image note §79–§87, reviewed after commit (they did not pass the gate)

*Read: the round-5 brief; `lanes/README.md`; R0–R2; image note §79–§87 whole, and of the earlier sections §54, §58.1–58.4,
§64.1, §69.4–69.5, §75, §78; core note §15–§16; O026 §124, §147; `LANE_G_GEOMETRY.md` G2, G3–G5, G9; orthocentre note
§179.3, §183.6, §205–§206 (headers and the real form); `LANE_C_ARITHMETIC.md` C-table (:1240); `LANE_S_SCOUT.md` S5; the
docstrings of `o026em` and `o026fa`. Nothing was run. Every re-derivation below is this lane's, by hand, **ungated**.
Convention used throughout (it is the one that makes §84.2 true): `|S| = M(m'+2) − a − 1` at rung `a`, `m' = n/(2M) − 1`,
`S` a **multiset** when a hole lies in `T` (core note :23). **The prize is not proved.***

*`[X]` marks added by R19 (reasons in R19, finding 12): finding 1(b)'s "The residue is G5's 'Not reached' line"; finding 6's
last clause "so the divisibility does not imply the extra row there"; finding 7's "I did not find" (Lane G's G28 item 4 has
the mirror-invariant case); finding 16's check of §86.4, which missed the hypothesis `M² \mid 4n`.*

### Findings

**1. `BLOCKING` — §85.1 is banked three times, and §85.3(i) misstates what remains of step 0.** *"**85.1 The theorem** `[P]`
… If for every `m'`-subset `B ⊆ Ω` the `M × 2` matrix … has rank `≤ 1` … then the line is a carrier line at level `M`, or
`σ^u ∥ σ^w`."* This is **O026 §147(b)** (*"A twist forced on the pair parts of any `(m+2)`-label sub-polygon is forced
everywhere"*; the vanishing is §147(a), which the proof cites) followed by **O026 §124(a)** (the rank-one lemma, which the
proof re-derives without citing: *"take `λ_r ≠ 0`; if `μ_r = ρλ_r` …"*), and it is **Lane G's G3 with the label set `Ω` of size
`n' = m'+2`**: G2 is stated for *"any set of `n'` labels (no group structure is used)"*, and at `n' = m+2` G3's threshold
`\binom{n'}{m} − \binom{n'−2}{m} = \binom{m+2}{2} − 1` reads "all of them". So §85.1 is not a weak form of G3 in the sense
of a weaker hypothesis; it is G3's boundary case, and G3's own corpus line already says so (*"Those are 'all certificates
of a class present `⟹` rank one'. What is new is the count"*). Two consequences. (a) *"Let `\mathrm{char}\,F > 2`"* is
superfluous: G2.1 proves the vanishing in every characteristic (the *basis* statement of §85.2 needs `2` invertible, the
theorem does not). (b) *"(i) Lines with many certificates and no complete `(m'+2, m')` sub-family — the round note's (IB′)"*
is too large a residue: G3 closes every line with more than `\binom{n'}{m'} − \binom{n'−2}{m'}` rank-one sets whether or not
a complete sub-family exists (G3's extremal quadric `\mathrm{ev}_{y_1}\mathrm{ev}_{y_2}` contains none), G4 does it at one
hole, G5 at two. The residue is G5's *"Not reached"* line, not (IB′) at large. The proof itself is correct (both cases of the
minor argument checked; `λ ≡ 0` is the case `σ^u = 0`). **Tag: `[P]` `⟨any⟩`, attribution O026 §147(b) + §124(a) `=` G3 at
`n' = m'+2`.**

**2. `BLOCKING` — §86, (H): the title states the conjecture as a fact, and the `[T]` evidence could not have failed.**
Title: *"on twist-stable lines at `M ≥ 4` every bad `γ` lies in the horizon field, so the certificate splits into `M/2`
graded certificates"*; text: *"E4 implies (H) for the strata of period `M`; the sub-period certificates of the `j = 6` line
are among those tested, and beyond that nothing is claimed for sub-periods."* Three points.
(a) **On every stratum of core §15 E4 that occurs at `M = 4`, (H) is `[P]`.** Reviewer's lemma `⟨0⟩`: *if the phase span
`V_S` of a certificate is spanned by polynomials with coefficients in `F_h` and `V_S ⊄ W'`, then `γ ∈ F_h`* — take
`Q ∈ V_S ∩ F_h[y]`, `Q ∉ W'`; `Q ∈ H'_γ` gives `γ = −Q(x)/(Q_0 + ζ^jQ_{m'})` with `x, ζ^j ∈ F_h`. Free: `V_S = ⟨G⟩`. Pinned:
`V_S = ⟨G, yG⟩`. Sub-period `P = G(z^{M/2})K`, `\deg K < M/2`: the phases are `K_rG^e`, `K_rG^o` and `K` is monic, so
`G^e, G^o ∈ V_S`; `G` has roots in `μ_{2n/M} ⊂ F_h`. Sub-period with `M/2 ≤ \deg K < M`: `V_S = ⟨G^e, G^o, yG^o⟩` by the
rank `3` that E4 reports `[T]`. So *"for the sub-period strata the closed form is not written"* is one line away from a
proof, and the closed form is `γ = −G^e(x)/ℓ'(G^e)`.
(b) **`M = 8` at `n = 32` is the singularity `m' = 1`** (core §15, *the remark*): all `79` certificates are free-stratum
(§80.2), so the `53` tested there are `[P]` by §86.5's own first sentence. The only conductor with content is `(n, M) =
(32, 4)`, where the classification is `[T]` (E4: *"ranks measured: free `1`, pinned `2`, sub-period `2` or `3`, nothing
else"*, quoted for `j = 3, 6`; for `j = 2, 4` I did not find it and did not re-check). **Given that classification, (a)
proves every one of the tested equalities.** (H) has no evidence independent of E4, and the brief's "(H), weaker than E4"
is not established in either direction beyond this: E4 + (a) `⟹` (H) at period `M` and `M/2`.
(c) The harness tests *"the same gamma modulo q"* (`o026fa` docstring): a congruence at one prime, while (H) is a statement
in `ℤ[ζ]`. On the strata of (a) this is harmless; as evidence for anything outside them it would need a second prime or a
size bound.
**First test that is not implied:** a stratum of period `M' < M/2`, where the base has coefficients in `ℚ(ζ_{n/M'})
⊋ F_h` — first at `(n, M) = (64, 8)`, `M' = 2`. **Correction:** title to "(H) `[C]`"; §86.5 to state (a) as `[P]`, to say
that the `[T]` is implied, and to name the first non-implied test. Field tag of (H): `⟨0⟩` only — the brief's second
finding (twist images of the small-field extras are certificates on `22` of `322`, …, `0` of `11`) is the `⟨r⟩` failure.

**3. `BLOCKING` — §83.4, "accidents stop" is not what the table shows.** *"The count falls roughly like `1/r` (the product
drifts from `3.95` to `2.10`, not constant), and the norms are bounded, so accidents stop: at `268435649` the census is
already the characteristic-zero one"*. (a) With `r ×` accidents `≈ 2.1·10^8`, the expected number at `r = 268435649` is
`≈ 0.8`: observing `0` has probability `≈ e^{−0.8} ≈ 0.45` under the very law the sentence states. The zero is not
evidence of a stop. (b) "The norms are bounded" gives a threshold nowhere near `2^{28}`: from `|A(x)|, |B(x)| ≤ 2^{15}`,
`|L_0|, |L_1| ≤ 16` one gets `|σα| ≤ 2^{20}` in each of the `16` pictures, `|N(α)| ≤ 2^{320}`, and the accidents found have
`N(α) ≥ q^2·2^{12}`. The juxtaposition reads as if the bound explained the zero; it does not. (c) *"'Structural' means a
certificate at both `q` and `q''`"* and *"`300` sampled ones are exactly zero in `ℤ[ζ_{32}]`"*: "structural `=` identity in
`ℤ[ζ]`" is `[M]` on `300` of `543321`, so "the characteristic-zero census" is `[M]`, not `[T]`. **Correction:** tag the
stop `[D]`, the identification `[M]`, and see finding 17 for a way to make it `[P]`. This bears on (O3) and should not be
quoted as a census fact.

**4. `FIX` — §86.3, a `[P]` sentence that is true only with the conjugate parameters.** *"at `M = 4`, `S` is a certificate
iff `S` and `τS` both satisfy the half-fibre condition at `y_0 = u_0²`"*. With `σ = σ_{1+n/2}`, `σ(y_0) = −y_0`, the
condition at `−y_0` for `(S, γ, ζ^j)` is `σ` of the condition at `y_0` for `(τS, σγ, σζ^j)` (`τ² = 1`, `σ² = 1` on `K_0`).
So: *`S` is a certificate for `(γ, ζ^j)` iff `S` satisfies the half-fibre condition with `(γ, ζ^j)` and `τS` with `(σγ,
σζ^j)`.* Read literally (same `γ`, same `ζ^j`) the sentence is false on a line that is not twist-stable and is (H) on one
that is. The general identity two lines above it is correct (checked: `σ_kP_S = P_{τ_kS}`, `σ_kx = x`, `σ_kL_S^{(j)} =
L_{τ_kS}^{(kj)}`).

**5. `FIX` — §82.2, §82.3 (and §82.1, §79.5): a sign that depends on the parity of `|S|`.** *"**`∏_tP_S(u_t) = ∏_{s∈S}(x −
s^M)`**"*. `∏_t(u_t − s) = (−1)^M(s^M − x) = s^M − x`, so `∏_tP_S(u_t) = ∏_s(s^M − x) = (−1)^{|S|}∏_s(x − s^M)`. The
displayed form holds for `|S|` even, i.e. at odd rungs (`|S| ≡ a + 1 \bmod 2`); every census quoted is rung `M+1`, so
nothing computed is wrong, but §84.3 applies §82.3 *"at every rung"* and §83 works at `|S| = 15`. Likewise *"it is
self-inversive, `P_k = ω\overline{P_{|S|−k}}`"* (§82.1, §79.5) is `P_k = (−1)^{|S|}ω\,\overline{P_{|S|−k}}`; §84 has it
right (`c = (−1)^{|S|}ω`). In §82.3 *"the resultant never zero"* is `[T]`, and `ℓ` (leading coefficient of `L_S`) collides
with §80.3's `ℓ` (signed length of `p_1`). The modulus form `|L_0² − xL_1²| = \big||L_0|² − |L_1|²\big|` needs `xL_1²/L_0²`
real and positive, i.e. `λ` real: it holds **on a certificate** (it uses the extra row), not for every set; say so.

**6. `FIX` — §80.1 and §84.3: an equivalence checked in one direction, and a count proved below rung `M` but used above it.**
*"The certificate at level `M` is one divisibility, `(z^M − x) \mid P_S(z) + γ\,L_S(z)`"* — the harness checks certificate
`⟹` divisibility; the divisibility is `M` rows, the certificate at rung `M+1` is `M+1`. And *"**rung `a` is `a − 1` real
equations** (… two at rung `3`, §80.3)"* rests on §84.2, which is stated *"At rung `a ≤ M`"*. Both are repaired by one
lemma, which I could prove and which §78.1 records only as an observation (*"the extra row is implied at `M = 4` on that
sample"*):
> **(Mirror closure at rung `M+1`)** `[P]` `⟨0⟩`, reviewer's, ungated. *`|S| = M(m'+1) − 2`. For `q ≤ M−2`:
> `R_{M−2−q} = c\,x^{m'}\overline{R_q}`, `L_{M−2−q} = c\,ζ^j\overline{L_q}`. For the top phase: `R_{M−1} =
> c\,x^{m'−1}\overline{R_{M−1}}`, and the extra row `(R^{ex}, L^{ex}) = (xR_{M−1},\ ζ^jP_{M−1+M(m'−1)})` is the mirror of the
> top row, `R^{ex} = c\,x^{m'}\overline{R_{M−1}}`, `L^{ex} = c\,ζ^j\overline{L_{M−1}}`. Hence: if the `M` phase rows hold
> and `L_q ≠ 0` for some `q ≤ M−2`, the phase law holds and the extra row follows from the top row.*
*Proof.* Index `k = q + Mi ↦ |S| − k = (M−2−q) + M(m'−i)` for `q ≤ M−2`, and `(M−1) + Mi ↦ (M−1) + M(m'−1−i)`; then
`P_k = c\overline{P_{|S|−k}}` and `\bar x = x^{−1}`. A pair of rows `(q, M−2−q)` — or the self-paired row when `M = 2` —
gives `\overline{L_q}(γζ^j − \barγx^{m'}) = 0`. ∎ This is §75.1–§75.2's bookkeeping (*"the anti-diagonal `q ↦ M−2−q` on
`q ≤ M−2` …, and the top row goes to itself"*, *"The top row of `σS` is the extra row of `S`"*) with complex conjugation in
place of the reflection lift. **Exception to write down:** the hidden stratum `L_q = R_q = 0` for all `q ≤ M−2` (at `M = 2`
the dihedral one, `ω = −ζ^j`), where the extra row is an independent condition. **Field:** the converse direction is `⟨0⟩`
only; over `F_q` row `q` and row `M−2−q` are unrelated, so the divisibility does not imply the extra row there.

**7. `FIX` — §84.2–§84.3, attribution.** The two displays *"`R_{q'} = c\,x^{m'}\,\overline{R_q}`, `L_{q'} =
c\,ζ^j\,\overline{L_q}`"* re-derive exactly (at `a ≤ M`, with `|S| = M(m'+2) − a − 1`, `i ↦ m' − i`). Banked ingredients,
none cited: self-inversiveness is NS1003 §30(d), §35(c), §53 (scout S5) and orthocentre §219.2; the index permutation and
**the factor `x^{m'}/ζ^j`** are image note §75.1–§75.2 (*"the slope multiplied by `x^{m'}/ζ^j`"*); *"real when `ζ^j =
x^{m'}`"* is §60's twist condition; *"both responses lie in real forms"* is orthocentre §205.4 / §206.2 (*"The real form in
every rank `[P]` `⟨0⟩`"*) specialised to a carrier line. **The phase law itself, `γ/\barγ = x^{m'}ζ^{−j}` for every
certificate including the dense stratum, I did not find** (swept: core note, image note §1–§78, the six lane files, for
"real form", "`γ` real", "`\arg γ`"; §58.1 has moduli only). It is the survivor of §84. Hypothesis to add: some read
`L_q ≠ 0`. Tag `⟨0⟩`.

**8. `FIX` — §87: the three parities are two, and the "open" class is explained on sets.** *"**`T > 1` does not occur with
`N_−` even**, not explained"* and the title's *"three parities"*. The hole `0` lies in `S` and is counted in neither `N_+`
nor `N_−`, so **`N_+ + N_− = |S| − 1 = 13` whenever `S` is a set: `N_+` and `N_−` have opposite parity.** Then `N_−` even
`⟹ N_+` odd `⟹ T < 0 < 1`. The sign law on sets reads `\operatorname{sign}γ = −\operatorname{sign}\cos(Δ/2)` for `N_−`
even and `−\operatorname{sign}(T−1)\operatorname{sign}\cos(Δ/2)`, `T > 0`, for `N_−` odd. What is left unexplained is only
the multiset certificates (hole inside `T`, index `0` double, `N_+ + N_− = 12`; `55310 − 50687 = 4623` of them if §54.1's
count is of the same census), on which `T > 0` and `T > 1` is not excluded by parity — there the double factor
`\tan²(ψ/2)` is small. **Set versus multiset is not mentioned anywhere in §79–§87.** Second, the displays are stated at
one line: for `D` even the general form is `γ = −2^{D−2}e^{i(Dψ − θ_j)/2}\,(i^{D}ΠS + ΠC)/\cos(Δ/2)`, which is the displayed
one because `D ≡ 2 \bmod 4` and `ζ^j = u^D = x^{m'}` on this line; state both hypotheses (parametric discipline). The derivation
itself checks: `P(u) = −EΠS`, `P(−u) = EΠC`, both forms of `γ`, and their equality `⟺ λ = (1−T)/(1+T)`.

**9. `FIX` — §86.2, a parametric claim resting on one conductor.** *"**the lines with structure beyond the free stratum
are the twist-stable ones.**"* §69.4's rules are modulo `M` (`j ≡ 0`, `j ≡ M/2`) and their union is `j ≡ 0 \bmod M/2`, so
the residues match; but "structure beyond the free stratum" includes sub-period strata of period `M' < M/2`, whose own
selection rules are modulo `M'` and need not lie in `j ≡ 0 \bmod M/2`. The sentence is `[T]` at `(32, 4)` and empty at
`(32, 8)`. Tag it `[T]` with the conductor, or restrict it to periods `M` and `M/2`.

**10. `FIX` — §86, attribution (the brief's question on Galois twists).** Not found as a whole; banked in pieces:
(i) image note **§54.1, §54.3** (*"Galois stabilisers: on six-pair sets only `s ↦ 17s`"*; *"`s ↦ s^g` moves the evaluation
point, so it is a symmetry of the family of lines, not of one line"*) — §86.1 refines this: `g ∈ G_M` does **not** move the
evaluation point, and §54.3 should be pointed at it; (ii) **§64.1** (*"the Galois map `1 + n/2` adds `π` to the odd vertices
only"*) is the twist `τ` at `M = 4`; (iii) orthocentre **§183.6** (*"the half-turn `ς_{1+2^{j−1}}` — the Galois element of the
fold"*), **§179.3** (*"Every odd twist"*), §196 (`ς_3` between lines); (iv) **Lane G, G9** (*"its root set in `C_y` is stable
under `\mathrm{Gal}(ℚ(μ_n)/K') = \{g ≡ 1 \bmod n'\}`"*, with `γ ∈ K'`) and orthocentre §203.2 — the same subgroup one
octave over (`n/M` against `2n/M`; G19: *"Conductor `= 2n'`, never `n`"*), and the same conclusion as §86.5's
"Consequence"; (v) **Lane C** (:1246, *"the Galois twist … over `𝔽_r`: no: `D(𝔓) = 1`"*; *"the fold survives and the twist
does not"*) is the field tag of §86.2 and the brief's second finding in advance; (vi) the deck half is core §15 E3
(cited). I found no banked statement under the words "odd Galois twists" other than §179.3. **New in §86:** the
identification `G_M = \mathrm{Gal}(K/F_h) =` deck group on the deep-hole fibre, the grading of §86.4, and (H).

**11. `FIX` — §86.6, tags and one attribution.** *"the norm of `∏_tL_S(u_t)` is a power of `2` on every sampled certificate
of a rotation stratum … so **`γ` is a `\{2\}`-unit there**"*: sampled is `[M]`, and the statement is `[P]` — on the free
stratum `γ = −G(x)/(G_0 + ζ^jG_{m'})` is a chord product over a sum of two `2`-power roots of unity, which is `0` or an
associate of a power of `π`; pinned likewise. That is core §15 **E6** (*"(chord product) `×` (root of unity `−` root of
unity)"*) and §58.1. *"The norm of `∏_tP_S(u_t)` is `2^{|S|M/2}`"* is the norm from `ℚ(ζ_n)`; from `K = ℚ(ζ_{2n})` it is
`2^{|S|M}`. Name the field. The first display (`u − s = u(1 − ζ_{2n}^{2a−d})`, `2a − d` odd, an associate of `π`;
`π^{|S|}/γ = −(\text{unit})^{−1}L_S(u)` integral) checks.

**12. `FIX` — §86.5 "Consequence" and §86.1: what the grading adds.** *"`M/2` times as many equations, each a vanishing
sum in one graded piece"*. For the **minors** (`γ` eliminated) the splitting by grade needs no (H): every minor is a
signed sum of roots of unity, the grading is a direct sum, and an element vanishes iff each graded piece does — a
**coarsening of 281-A**, which splits all the way down to diameters and which §69.5 already applies (*"each minor
vanishes iff its signed multiset of products cancels diameter by diameter"*). What (H) would add is the splitting of the
**linear rows** `R_q + γL_q = 0`, with coefficients in `F_h` rather than in `\{±1\}`; say which. In §86.1, *"the fibre sums
(the generators of all relations among `2`-power roots of unity)"* is true of the `μ_2`-fibre sums only: `s + (−s) = 0`
is not an integer combination of `μ_4`-coset sums.

**13. `FIX` — §79.1 and §81.3 cannot be reconciled from the text.** *"ends word `= c̃(y)\,(1 + ζ^jχ(y)\,y^M)`"* has, read
literally, support `[0, M) ∪ [n/2+M, n/2+2M)`; §81.3 says *"supported exactly on the blocks `[n/2, n/2 + M)` and `[n − M,
n)`"*. They agree only with the two definitions that are in the `o026em` docstring and not in the note: the word is the
generating function `Σ_ls_ly^{−l}` of the syndromes, and `c̃(y) = Σ_{t<M}c_{M−1−t}y^{−t}`. Copy them in. `x^{D'} = ζ^{n/4}`
is the case `d ≡ 1 \bmod 4`; parametrically `x^{m'+1} = ζ^{dn/4}`. The check is *"exact mod q"*: a `⟨r⟩` check of an
`⟨any⟩` identity.

**14. `FIX` — tags, field tags, parametric discipline (the sections carry no field tag).**

| § | statement | tag | field |
|---|---|---|---|
| 79.1, 79.2, 79.6 | the two words; mirror/half-turn pair; `c(−s)`, `c(x/s)`, `c(−x/s)` | `[P]`+`[T]` | `⟨any⟩`, `\mathrm{char} ∤ n` |
| 79.3 | `c` commutes with `a`; polygon on the imaginary circle; `λ` real | `[P]` | `⟨0⟩` |
| 79.3, 79.4 | `∏c(s) = c(z_0)`; `z_0 = ∞ ⟺ p_1 = 0`; `z_0 = 0 ⟺ ω = −ζ^j` | `[P]` | `⟨any⟩` (formal conjugation) |
| 80.1 | `L_S` in moments; certificate `⟹` divisibility | `[P]` | `⟨any⟩`; converse `⟨0⟩` (finding 6) |
| 80.2, 80.4 | periodic sets; `e_S(z)e_S(−z) = e_{S²}(−z²)` | `[P]` | `⟨any⟩` |
| 80.3, 82.1 (trig.), 82.3 (modulus), 82.4, 87 | angles, signs, lengths | `[P]`+`[T]` | `⟨0⟩` |
| 81.1–81.4 | bands, `χC`, dual `= yC`, total wave | `[P]` | `⟨any⟩`; "Hermitian complement" `⟨0⟩` |
| 81.5 | the two gaps; the `46` | `[T]` | `⟨r⟩` at `q` |
| 82.2, 82.3 (formula), 82.5 | Cotes; `γ^M`; Prony | `[P]` | `⟨any⟩` |
| 83.1, 83.2 | the two points on the circle; `|α|` as a chord | `[P]` | `⟨0⟩`; "accident" is `⟨r⟩` |
| 83.3, 83.4 | the censuses | `[T]`, parts `[M]`/`[D]` (finding 3) | `⟨r⟩`, seven primes |
| 84.1 | the filter, the pure tone | `[P]` | `⟨any⟩` (§72.1 read backwards, cited) |
| 84.2, 84.3 | mirror; phase law | `[P]` | `⟨0⟩` |
| 85.1 | finding 1 | `[P]` | `⟨any⟩` |
| 86.1, 86.3, 86.4, 86.6 | group, conjugate equations, grading, `π`-adic | `[P]` | `⟨0⟩` |
| 86.2 | deck / twist | `[P]` | deck `⟨any⟩`; twist `⟨0⟩`, reduces to `⟨r⟩` on structural certificates only |
| 86.5 | (H) | `[C]` | `⟨0⟩` |

`[P]` with no proof in the text: §79.1, §81.4 (both are identities of §66/§67.1; say so or write the two lines).
Instance numbers inside statements (`32` points, `q − 1 = 9·2^{17}`, `D = 14`, the `19` points) belong in the `[T]` lines.
§80.4's norm identity is NS1003 **§120**, core §16 (Clifford paragraph), image note §59 — uncited. §82.5 is the key
equation of orthocentre §246 / I14.

**15. `FIX` — §83.3: a `[P]` fact listed as a census property.** *"On all `191`: … **`α = ζ^e\barα`**"*. By the mirror at
`a = M = 2` (`R_1 = c\,x^{m'}\overline{R_0}`, `L_1 = c\,ζ^j\overline{L_0}`): **`α = −c²x^{m'}ζ^j\,\barα` for every set `S`**,
certificate or not. Hence `α ∈ 𝔓 ⟹ α ∈ \bar𝔓` and `q² \mid N(α)` is `[P]`; only *"exactly two of the sixteen primes"* and
`q² ∥ N(α)` are `[T]`. §84.3 says this in its last sentence; §83.3 should carry the tag.

**16. `NOTE` — what re-derived without change.** §79.3 (`c∘a = a∘c`; `∏c = P(u)/P(−u) = −T`; `c(z_0) = (λ−1)/(λ+1)`);
§79.6; §80.1 (`L_S` from `L_q = P_q + ζ^jP_{q+Mm'}`, both blocks); §80.2 (`|K| = M−2` is forced at rung `M+1`); §80.3 (i)
from the extra row `xP_1 = ζ^jP_{2m'−1}`, (ii) from the two forms of `γ`; §81.2 (dual `= [1, n/2]`); §82.3 (`∏_tL_S(u_t) =
ℓ^M∏_i(z_i^M − x)`); §82.4 (the three-way equivalence; `|λ| ≠ 1` on every certificate because `T ∉ \{0, ∞\}`); §83.1–83.2;
§84.1; §86.1 (`G_M` cyclic needs `2n/M ≥ 4`, true since `m' ≥ 1`; the two actions; order `M/2` on the polygon); §86.4
(`X^{M/2} − ζ^{M/2}` irreducible over `F_h`; `σ_k` acts on grade `r` by `ω^{2ir}`); §87.1–87.4. Two wordings: §79.3's
*"quarter-turn"* is exact for `c_1(w) = (w−1)/(w+1)` in the coordinate `w = z/u` (`c_1² = −1/w`); `c` itself is `c_1` after
the rotation `z ↦ z/u` and has order `4` only for special `u`. §79.4's pole `z_0 = 0` holds `6520` dihedral **and `1461`
pinned** sets (§78.2), so "dihedral" in the title is short by those.

**17. `NOTE` — a cheap `[P]` for "structural `=` identity in `ℤ[ζ]`" (finding 3).** By finding 15 each prime `r` at which
`T` is a certificate contributes `r²` to `N(α)`. The seven primes give `∏r² ≈ 2^{280}`. The crude bound is `2^{320}`; the
trace form gives `|N(α)| ≤ (Σc_i²)^{8} ≤ (\text{mass})^{16}`, which is below `2^{280}` as soon as the coefficient mass is
below `2^{17.5}` (§83.3 reports median `9500`). So for every set of the common `543321` whose `α` has mass `< 2^{17.5}`,
"certificate at all seven primes" **proves** `α = 0`. The masses are exact integers the harness already computes on the
accidents; computing them on the structural set would turn `[M]` into `[P]`+`[T]`. Not run by this lane.

**18. `NOTE` — §84 and §86 are one statement.** Complex conjugation is `σ_{−1}`, and §84.2 is the transport of §86.2 at
`k = −1` (`\mathrm{Cert}(x, j) → \mathrm{Cert}(\bar x, −j)`, `S ↦ S^{−1}`, `γ ↦ \barγ`) followed by the reversal
`P_{S^{−1}}(z) = \bar c\,z^{|S|}P_S(1/z)`, which holds **for every set**. The twist has no such identity: `P_{τS}` is related
to `P_S` only when `S` has a periodic part. That asymmetry is why the phase law is a theorem and (H) a conjecture.

**19. `NOTE` — process.** Nine sections were committed without the scout's verdict or a header contract; three findings
above are attributions one lane or one section over (G3, §75, G9), the pattern R2 item 2 records. The `[T]` numbers were
not re-run here (lane rule); findings 3, 8, 13 are readings of the text against the docstrings.

### Verdicts (the sections are committed; "erratum" means an amending section, nothing deleted)

`VERDICT (§79): commit with the FIXes` (13, 14, 16) — a chart, no new statement.
`VERDICT (§80): commit with the FIXes` (6, 14).
`VERDICT (§81): commit with the FIXes` (13, 14).
`VERDICT (§82): commit with the FIXes` (5, 14).
`VERDICT (§83): do not commit` — erratum for finding 3; FIX 15.
`VERDICT (§84): commit with the FIXes` (6, 7) — the phase law stands and is the one new `[P]` of the day.
`VERDICT (§85): do not commit` — erratum for finding 1 (attribution, characteristic, residue).
`VERDICT (§86): do not commit` — erratum for finding 2; FIXes 4, 9, 10, 11, 12.
`VERDICT (§87): commit with the FIXes` (8).

### The brief's three questions

**Q1 (attribution).** §85.1 `→` O026 §147(b) + §124(a) `=` G3 at `n' = m'+2`. §84.2 `→` image §75.1–75.2, orthocentre
§205.4/§206.2, NS1003 §30(d)/§35(c)/§53; the phase law §84.3 not found. §86.1–86.2 `→` image §54.1/§54.3/§64.1,
orthocentre §179.3/§183.6/§196, G9, Lane C :1246, core E3; §86.6 (units) `→` core E6, §58.1. §80.4 `→` NS1003 §120. §82.5
`→` orthocentre §246. §79, §81, §87: charts of §78, §67, §58.3, no banked twin found and no new theorem. Brief finding 1
(the barrier) `→` Lane C's standing claim that (Rank₂) has no characteristic-free proof, now `[T]` for E4. Brief finding 2
`→` Lane C :1246 and core E3 (deck `⟨any⟩`).

**Q2, Q3** are answered inside the next item.

### What the review suggests

*An opinion, from the re-derivations; every step tagged; nothing here is gated.*

**The one mechanism.** *Transport of the remainder form by the symmetries of the polygon that fix the line.* The
certificate is one equation `E(S; x, ζ^j, γ)` over `ℤ[ζ_{2n}]`; the group acting is the holomorph of the polygon (rotations,
the reflection, `s ↦ s^k`). Its three line-fixing pieces are the day's three theorems: the deck group (`⟨any⟩`, E3), the
mirror `σ_{−1}∘`reversal (`⟨0⟩`, the phase law; it halves the real equations), the twist `G_M` (`⟨0⟩`, (H)). The barrier
says the proof of E4 must use a `⟨0⟩` input; of the three, only the mirror and the twist are `⟨0⟩`, and only the mirror
is proved.

**Load-bearing:** §80.1 with finding 6 (certificate `⟺` divisibility), §82.2–82.3 (Cotes, `γ^M`), §84.2–84.3 (mirror,
phase law), §86.2 and §86.4 (transport, grading), §86.6 (`v_π P_S(u) = |S|` exactly), §83.2 with finding 15 (accident
`⟺ 𝔓\bar𝔓 \mid α`). **Decoration:** §79, §81 except 81.4, §82.4–82.5, §85.4, §87; §85.1 is G3.

**Weakest link.** E4, and under it the evidence base: the only conductor with content is `(n, M) = (32, 4)`, `m' = 3`;
`(32, 8)` is the singularity. Every `[T]` of the chain E4–E7 and of (H) is one conductor. Second: step 0 over `𝔽_r`,
where the attacker's line has no lift and neither `⟨0⟩` symmetry acts.

**A chain (R-chain), five steps.**
- **S1** `[P]` `⟨any⟩` — a complete `(m'+2, m')` family, or more than `\binom{n'}{m'} − \binom{n'−2}{m'}` rank-one sets,
  forces a carrier line (O026 §147, G3–G5). *Proved.* Its residue (few certificates per hole) is *missing*.
- **S2** `[P]` `⟨any⟩` / `⟨0⟩` — on a carrier line the rung-`(M+1)` certificate is the divisibility `(z^M − x) \mid P_S +
  γL_S`, the extra row being the mirror of the top row. *Proved here, ungated.*
- **S3** `[P]` `⟨0⟩` — phase law: `γ = ρ\,e^{iφ}`, `e^{2iφ} = x^{m'}ζ^{−j}`, `ρ` real; the rows are **real-linear** in the
  locator with one real unknown. *Proved.*
- **S4** `[C]` `⟨0⟩` — **(H) in real form, twist-stable lines only:** `γ ∈ F_h`, i.e. `ρ` lies in the real subfield of
  `ℚ(ζ_{4n/M})`. Then each row splits by grade into `F_h`-linear rows, and the unknown lives in a field of degree
  `≤ 2n/M` instead of `n/2`. *Conjectured;* `[P]` on the strata of finding 2(a). On the other lines I have no
  statement to offer: the twist moves `ζ^j` and compares two lines.
- **S5** *missing* `⟨0⟩` — E4 for graded real rows: a polygon set whose graded rows are `F_h^+`-proportional has a
  periodic part. This is where 281-A has to act, on a linear row with coefficients in `𝒪_{F_h}` instead of `\{±1\}`.
- then core E5–E7, and (O3) as a separate `⟨r⟩` statement (finding 17 is its toy form).

**Q2 — the first lemma I would prove.** *(H-fold)* `[C]` `⟨0⟩`, parametric in `(n, M, M', m', j)`: *for a certificate
`S = π_{M'}^{−1}(B) ⊔ K` on a twist-stable line at level `M`, `γ ∈ F_h(ζ_{n/M'})`, and `γ ∈ F_h` iff the base `B` satisfies
(H) at level `M/M'` on the folded line.* I believe it because finding 2(a) is its case `M' ∈ \{M, M/2\}` and the argument
uses only that the phase span is generated by the periodic part (core §15, *E4, general form*). It would make (H) an
induction along the fold with a proved base, which is what E4 lacks. **Refuted by** one period-`2` certificate at
`(64, 8)` on a line with `j ≡ 0 \bmod 4` whose `γ ∉ ℚ(ζ_{16})`.

**Q3 — needs.** From the orchestrator: the strata classification at `(32, 4)`, `j = 2, 4`, quoted with its harness; one
census at `(64, 8)` or `(64, 4)`, the first conductor that can refute E4 or (H); the coefficient masses of finding 17.
From Lane A: whether (Match) A14 acts on rows with coefficients in `𝒪_{F_h}` (S5). From Lane C: the `⟨r⟩` statement that
S1's residue reduces to. From Lane G: confirmation that G3 is meant for an arbitrary label set (finding 1).

**The prize is not proved.**

---

## R19. Gate on the draft of image note §88 (erratum to §79–§87) and §89 (the barrier, the twist test); Lane A's A30.1

*2026-09-27, one pass, the draft sent whole (`notes/lanes/drafts/DRAFT_sec88_89.md`). Read besides: `LANE_G_GEOMETRY.md` G28
items 2–4 and 9, G34–G35 (Lane G reported after the draft was written); `LANE_A_ALGEBRA.md` A28 (table), A29, A30, A31;
`LANE_C_ARITHMETIC.md` C25.3, C26.2; the docstrings and the assertion lines of `o026fe` and `o026fc`; the head of
`DISCUSSION_ROUND6_20260927.md`. Nothing was run. One web search for the text of Washington's Chapter 8 returned no text.
**The prize is not proved.***

### Findings on the draft

**1. `BLOCKING` — §88.7 contradicts §87.5's table, and the `16` are most likely a rounding artefact.** *"`T > 1` with `N_−`
even occurs on `16` of them (`o026fe` (e)); §87.5's table concerned the generic class only."* (a) `T > 1` forces the generic
class: on the free stratum `T = −1` and on the pole stratum `ω = −ζ^j` `T = 1` (§80.3). (b) §87.5's table is over **all**
`42324 = 55310 − 5005 − 7981` generic certificates, sets and multisets together (`o026fc` builds `S = sorted(T) + [0]` for
every `T` and asserts the six classes, line 59); its class (`N_−` even, `T > 1`) is empty. So `16` generic multisets with
`T > 1`, `N_−` even cannot exist if `o026fc` is right. (c) `o026fe` (e) tests `math.prod(tan) > 1` on a float, with no
tolerance and **without excluding the pole stratum, where `T = 1` exactly**; a multiset there with `N_−` even has `T = 1`
and the product lands above `1` by rounding about half the time. **Correction:** rerun (e) on the generic class only (or
with `T > 1 + 10^{−9}`). If the count is `0`, as `o026fc` asserts: `[X]` on "not explained" applies to the `50687` sets
only (the parity argument), and *"`T > 1` does not occur with `N_−` even"* **stays `[T]` and unexplained on the generic
multisets** — parity does not exclude it there and size does not either (twelve points near `−u` give a tangent product
above `10^{7}` against `\tan²(ψ/2) ≈ 2.4·10^{−3}`). The reconciling sentence must go in either case. Also §87.2's half-angle
form is Lane G's G28 item 4 (*"the same formula with 'sine of the sum' replaced by 'sum of the sines'"*) and §58.1; add it.

**2. `BLOCKING` — §89.1, the boxed statement names the wrong field.** *"No argument valid over every field containing
`μ_{2n}` … proves E4."* `97 − 1 = 2^5·3`: `𝔽_{97} ⊇ μ_{32} = μ_n` and **`𝔽_{97} ⊉ μ_{64} = μ_{2n}`**; the same at `353`
(`352 = 2^5·11`); `193, 257, 449, 577` do contain `μ_{64}`. The set with no antipodal pair is quoted at `r = 97`. Three
repairs, any one suffices: write `μ_n` (the line needs only `x, ζ^j ∈ μ_n`; the deep holes are not used by the census);
or pass to `𝔽_{97^2} ⊇ μ_{64}`, over which the same `T` and the same `γ ∈ 𝔽_{97}` are a certificate (agreement with a
codeword is preserved by extension of scalars) — `[P]`, one line; or exhibit an extra with no periodic part at one of
the four primes with `μ_{64}`. As written the box is not supported by its example. The first sentence *"E4 is false over
`𝔽_{97}`"* stands.

**3. `BLOCKING` — §89.4 and the title: the two halves do not make E4.** *"E4 in two halves"*; *"if `S` and `τS ≠ S` are
both certificates with the same `γ`, then `S` has a periodic part. Evidence: no counterexample among the `1208` extras"*.
(a) **A third case is missing.** A certificate with `τS = S` is covered by neither half, and these are not only the
periodic sets: at `M = 4` every set whose odd-indexed points come in antipodal pairs is twist-fixed, in particular
every `S ⊂ μ_{n/2}` (all indices even). For such `S` on a twist-stable line everything lies in `F_h`, (H) is automatic
and the second half is empty, while E4 (the *shape* `G(z^{M/2})K`, `\deg K < M`) is a full statement. (b) **"Has a
periodic part" is two different things**: containing one coset (true of any set with one antipodal pair) and having
the shape of core §15 E4. The half must be stated with the shape. (c) **The evidence is vacuous**: by §89.3's own
sentence *"No extra has a twist image that is a different set and a certificate with the same `γ`"* the premise never
occurs among the extras, so they cannot contain a counterexample. The only instances of the premise are the
certificates of the census at `q_0`, where the conclusion is the classification `[T]`. **Correction:** three cases
(twist-moved, twist-fixed, and the arithmetic statement (H)); the conclusion stated as a shape; the evidence sentence
replaced by "the premise does not occur among the `1208` extras"; the title's "E4 as an arithmetic half and a
field-free half" weakened accordingly. Orchestrator's amendment (a) in the discussion file (the twist acts on the
minors without (H)) is correct and should replace the first half's role here: (H) is needed for the census, not for
the structure of `S`.

**4. `FIX` — §88.1, superseded in two clauses by Lane G's G35.** *"it is **Lane G's G3 with the label set of size `n' =
m'+2`**"* and *"**the residue is G5's 'not reached' line, not (IB′) at large.**"* G35.1–G35.3: §85.1 is the member
`|Ω| = m+2` of **G3_Ω**, *"not implied by G3 as stated … implied by G3's proof verbatim"*, and as a statement equals O026
§147(a) + §124(a). G35.5: the sub-threshold clique layer is *"open but not needed for the budget, by G1.2"*; the residue
of step 0 is **(0-i)** (non-clique bad parameters of a line that is not rank one on any coordinate flat) and **(0-ii)**
(a general carrier line with an arbitrary horizon pencil). The second clause came from R18.1(b) and is this lane's error.
G35.4 belongs in the erratum as well: every rank-one lemma concludes a general carrier line, never the chain's lines.

**5. `FIX` — §88.2, first bullet: `[P]` on less than it says.** *"This covers the free, pinned and period-`M/2` strata."*
The lemma is conditional on `V_S` being spanned over `F_h`. Free and pinned: `[P]`. Period `M/2`: `[P]` when some `q < M/2`
has `K_q ≠ 0 = K_{q+M/2}` (A29.3(i); in particular `\deg K < M/2`, and at `M = 4` also `\deg K = 2` with no antipodal
pair in `K`); otherwise `[P]` **given the rank `3` that E4 reports `[T]`**, and without it the algebra allows
`γ ∈ F_h(ζ^{M/4})` (A29.3(ii)). Lane A derived the same independently and more sharply; credit A29.3 beside R18.2(a).

**6. `FIX` — §88.2, second bullet against §89.1 (cross-section).** *"Lane R did not find their classification;
**undecided here.**"* §89.1 says *"Every certificate at `q_0` has `\mathrm{defect}_4 ≤ 7` or `\mathrm{defect}_2 ≤ 3`"* and
`o026fe` asserts it for `(j, a) = (3,5), (6,5), (4,5), (6,4)`. That **is** the shape classification at `j = 4`, rung `5`:
by finding 5 the (H) equalities there are implied except on sets with `\mathrm{defect}_2 = 3`, where the rank is needed.
Undecided remains `j = 2` only. Say so, or add `j = 2` to the harness.

**7. `FIX` — §88.2, fourth bullet (`M² \mid 4n`): correct, and it has two consequences the draft does not draw.** Checked:
`σ_k(ζ^rf) = ω^{2ir}ζ^rf` and `ω^{2ir} ∈ F_h` for all `i, r` iff `μ_{M/2} ⊂ μ_{2n/M}` iff `M² \mid 4n`. When it fails `σ_k`
**permutes** the summands (`r ↦ rk \bmod M/2`). So (i) §86.5's "Consequence" (*"`M/2` times as many equations"*) and
A29.4's second line hold under `M² \mid 4n`; in general the splitting is by orbits of grades; (ii) §88.9 must carry the
hypothesis on §86.4. R18.16 verified §86.4 without it: this lane's error, Lane C's catch.

**8. `FIX` — §88.3.** State what is now established: the census at `268435649` has `543321` certificates and the set
`\{α = 0\}` has `543321`, so **"the census at `268435649` is the characteristic-zero census" is `[T]`**; what is `[D]` is
the absence of accidents at larger primes (the law predicts `≈ 0.8·(268435649/r)` per prime). `q² \mid N(α)` uses
`𝔓 ≠ \bar𝔓`, true because `q` splits completely; one clause.

**9. `FIX` — §88.5, last sentence but one.** *"Over `𝔽_q` rows `q` and `M−2−q` are unrelated and the divisibility does
not imply the extra row."* Taken from R18.6 and too strong: no set over `𝔽_q` satisfying the `M` rows and failing the
extra row was exhibited, and §78.1 saw the implication hold on its sample modulo `q`. Write *"the proof does not
transfer; whether the implication holds over `𝔽_q` is not decided"*. The extras of §89.1 at rung `4` are the place to
test it. The statement of the closure and its `fold:`/`place:` line are right.

**10. `FIX` — §88.6, the sentence I was asked to check.** *"**Lane G's G28 item 4** states that all bad `γ` of a
mirror-invariant pencil are real up to one phase, from the closed forms of the two explicit families, which are the
whole census on the measured lines. **§84.3 proves the phase law for every certificate, without the classification**;
that is what is new."* Adjudication: **right in substance, short in two places.** (a) G28.4 gives a *reason* besides
the closed forms — *"the pencil is defined over the real form of the mirror"* — which is the mechanism of §84.2; it
gives no proof for a certificate outside the two families, and G28.3's "whole" is `[T]` at `n' = 8, 16`. So "from the
closed forms" should read "from the closed forms, with the mechanism named". (b) What is new in §84.3 is more than the
draft claims: every certificate without the classification, **every twist `j`** (G28 treats the pencil with
`ζ^j = x^{m'}`, where the phase is trivial; the factor `x^{m'}ζ^{−j}` for a pencil that is *not* mirror-invariant is
not in G28), and every level `M` and rung. Lane A's attribution is correct for the mirror-invariant case and R18.7's
"not found" is wrong: the line was in my own search output and I did not open it.

**11. `FIX` — §89.1, §89.3, §89.5: three sentences.** (a) *"the characteristic-zero census is the census at
`q_0 = 1179649`"*: at level `4` this identification is `[T]` by agreement at two primes (core §15 E6), not exact; exact
arithmetic was done at rung `2` of the level-`2` line only. Say so; the barrier does not depend on it. (b) *"a union of
antipodal pairs plus at most one point, a set the twist does not move"*: `τ` moves every odd index to its antipode, so
with `\mathrm{defect}_2 = 1` (rung `4`, `|S| = 15`) the set is fixed only if the single point has **even index**. The
harness asserts `\mathrm{defect}_2 ≤ 1` on the passing extras (line 65), not `τS = S`. Either assert it or state the
parity. (c) C25.3, A29.6 are quoted in §89.3 with `[P]` and are ungated; §89.5's warning should stand in §89.3 too, and
*"Lane G: not yet reported"* is out of date (G34–G39).

**12. `NOTE` — reviewer errors conceded, marked `[X]` at the head of R18.** R18.1(b) (finding 4), R18.6's last clause
(finding 9), R18.7's "not found" (finding 10), R18.16 on §86.4 (finding 7). R18.17 is superseded by the exact
computation, which is the better result. R18.8 stands on sets and was incomplete on multisets (finding 1).

**13. `NOTE` — what the twist test measured, read with C26.2.** The `37` passing extras have `\mathrm{defect}_2 ≤ 1`:
they are sets **of sub-period shape**, i.e. accidents of the *base* one level down (C26.2: such a set is a certificate
over any field iff its base is). They do not contradict E4's shape statement over `𝔽_r`; the barrier is carried by the
other `1171`. On these lines and primes: an extra is twist-closed only if it has the shape. The converse (every
shaped extra passes) is not stated in the draft and would complete the sentence.

**14. `NOTE` — re-derived without change.** §88.4; the mirror closure of §88.5; §88.3's `α = −c²x^{m'}ζ^j\barα`; §88.8
(`x^{m'+1} = ζ^{en/4}`); §89.3's twist-stability (`17j ≡ j \bmod 32` iff `j` even); §89.5's line on A29.2 (checked:
`σγ/γ` real of norm `1`; `\lvertγ\rvert² ∈ F_h ⟺ σγ = ±γ ⟺ \mathrm{Res} ∈ F_h`; the sign is the character of `ζ^{M/4}`, `M ≥ 4`).

### A30.1 (Lemma U) and what rests on it

**15. `NOTE` — the citation, in the form A uses.** Not re-read: there is no copy in `refs/lit` (only the Bass–Ennola
entry, which points to "Washington, Ch. 8"), and the search returned no text. From memory, to be confirmed against the
book by whoever has it: **Lemma 8.1** — *for `p` a prime and `n ≥ 1`, the cyclotomic units of `ℚ(ζ_{p^n})^+` are generated
by `−1` and `ξ_a = ζ^{(1−a)/2}(1 − ζ^a)/(1 − ζ)`, `1 < a < p^n/2`, `(a,p) = 1`*; **Theorem 8.2** — *they have finite index
in the full units of `ℚ(ζ_{p^n})^+`, and the index is `h^+`*. I recall no exclusion of `p = 2`, where `(1−a)/2` is an
integer. **The form matches A30.1 exactly:** conductor `p^n = 2n`, generators `ξ_k`, `1 < k < n` odd, `n/2 − 1` of them,
equal to the unit rank `φ(2n)/2 − 1`; a subgroup of finite index and rank `r` generated by `r` elements and `−1` has
them independent modulo `±1`. **Independent of the book** `[S]`: the regulator of the `ξ_a` is
`±∏_{χ \text{ even}, χ ≠ 1}\tfrac12Σ_{a \bmod 2n}χ(a)\log\lvert1 − ϑ^a\rvert`; for `χ` of conductor `f \mid 2n` the inner sum
equals `Σ_{b \bmod f}χ(b)\log\lvert1 − ζ_f^b\rvert` by the distribution relation — at a prime-power conductor every lift of a
unit is a unit, so no Euler factor `1 − χ(p)` appears, and this is where prime power is used — and that is a non-zero
multiple of `L(1, \barχ) ≠ 0`. Nothing in it distinguishes `p = 2`. **Verdict: A30.1 stands as `[P]` given `[S]`.**

**16. `NOTE` — the proof of Lemma U, of Lemma M, checked.** U: `\lvertξ_k\rvert = χ_k/χ_1`; squaring; `χ_1² = (1−ϑ)(1−ϑ^{−1})`
has norm `2`, so `Σw = 0`; then independence. ✓. M: `\lvert u_t − ζ^a\rvert = χ_{2a−d−2δt}`, `g_t(±k) = f(a_0+δt) + f(d−a_0+δt)`;
the transform `(ω^{kt} − 1)\big[\hat f(k) − ζ^{−kd}ω^{−kt}\hat f(−k)\big] = 0`; the three cases (`t = 1, 2` need `M ≥ 4`); the
half-fibre variant (the two base holes differ by `ω^{2k} = −1` on `k ≡ M/4 \bmod M/2`). ✓. **Scope to write into A30:**
both are statements about absolute values in **one** complex embedding and about signed multisets with integer
weights; Lemma M's hypothesis is equality of `M` real numbers, which a certificate does not give — it gives
`\lvert P_S(u_t)\rvert = \lvertγ\rvert\lvert L_S(u_t)\rvert`, which is why (Ends) is needed. A30.4 says this; the draft's one-line pointer in
§89.5 (*"the modulus of the locator is constant on each half of the deep-hole fibre iff the set is `μ_{M/2}`-periodic"*)
is accurate.

### Verdicts

`VERDICT (§88): do not commit as is` — finding 1 needs one harness line and one sentence; then `commit with the FIXes`
(4–10). No second pass if (e), rerun on the generic class, returns `0` or the draft reports what it returns.
`VERDICT (§89): do not commit as is` — findings 2 and 3 are edits of statements, not of data; then `commit with the
FIXes` (11). I would like to see the rewritten §89.4 once.
`A30.1:` stands, `[P]` given `[S]`; the citation's `p = 2` case is from memory and matches in form.

**Open: step 0 in the form (0-i), (0-ii) of G35.5; E4 (shape statement) at every level with `m' ≥ 2`, including on
twist-fixed sets; (H); the sub-period collision lemma; (O3). The prize is not proved.**

---

## R20. Second pass on §88–§89; gate on the draft of §90 (the error side, the holomorph); referee of round 6

*2026-09-27. Drafts `DRAFT_sec88_89.md` (revised) and `DRAFT_sec90.md`, each read whole;
`DISCUSSION_ROUND6_20260927.md` §1–§5; `LANE_A_ALGEBRA.md` A1, A8, A9.1; `LANE_C_ARITHMETIC.md` C26.2; orthocentre note
§203.1–§203.2 and the lines on the affine group (:102, :2309). Nothing was run; the harnesses' `[T]` are taken as
reported. Derivations marked "reviewer's" are ungated. **The prize is not proved.***

### A. §88–§89, second pass

**1. All eleven findings of R19 are met.** Checked one by one: 88.1 (G3_Ω, (0-i)/(0-ii), G35.4); 88.2 (A29.3(i), `j = 4`
decided, `M² \mid 4n` with the orbit reading); 88.3; 88.5; 88.6; 88.7 (the class is empty on sets and multisets, `[T]`,
unexplained on the generic multisets — the right statement); 89.1 (the set at `r = 193` has no antipodal pair: I
checked the fifteen indices by hand, and `193 − 1 = 2^6·3`); 89.3 (for a set of pairs plus one odd point `τS = −S`, a
deck rotation — this resolves R19.11(b)); 89.4 (three cases; "these three do not make E4").

**2. `FIX` — two small ones.** (a) The header line of the draft says `~7 min`, §89 says `~10 min`. (b) 88.2, first
bullet: *"Lane C's C31.1 claims (H) on the whole sub-period shape unconditionally; ungated."* I checked C26.2, on which
it rests: `𝐦_S = C_K𝐦_B^♭` with `C_K` the `M × 3` matrix of rows `(a_q, 0, b_q)`, `(b_q, a_q, 0)`; `C_K` is injective
unless `b = c\,a` (then `K` contains a coset of `μ_{M/2}`) — and `a = 0` is impossible because `P_K(0) ≠ 0`, a case the
proof does not name. So `\mathrm{rank}\,𝐦_S = \mathrm{rank}\,𝐦_B^♭`, the three base vectors are collinear on every
certificate of the shape, and `γ ∈ F_h`. **C26.2 stands `[P]` `⟨any⟩` at rung `M`; the bullet may read "`[P]` on the whole
period-`M/2` shape (C26.2, C31.1; checked R20)"**, and "the rank `3` that E4 reports `[T]`" becomes a consequence.

**3. `NOTE`.** 89.4's second case cites §90.2; commit §89 with §90 or not before it.

`VERDICT (§88): commit with the FIXes` (2). `VERDICT (§89): commit with the FIXes` (2a, 3). No further pass.

### B. §90

**4. `BLOCKING` — 90.4 and the title: (Core) is stated and tested on set certificates only, and is called E4.** *"on
every certificate at `n = 32` that support is a union of cosets of `μ_{M/2}`"* (title); *"This is E4 of core §15 on the
error side … it is not a new conjecture"*; *"`[T]` on every certificate that is a set"*. The table has `43969` sets of
`82871` certificates at (`M = 4`, `j = 6`, rung `5`), `58` of `79` at `M = 8`, `50687` of `55310` at `M = 2`. The others
have a hole inside `T`. For them 90.1's equivalence fails: `r_γP_S = c'P_{\mathrm{supp}S}` with `\deg c' ≤ N − M + 1`, and
either `c'(h) = 0` (the hole is a silent point and `\mathrm{supp}\,S` is a set certificate one rung up) or `c'(h) ≠ 0`
and the certificate is one of the word `(z − h)π^*ρ_γ`, which is **not fibre-constant**, against a code of one more
dimension. These are Lane A's **hole-blind certificates** (A1, last paragraph; A8.3: *"show they are padded or absent"*).
They are not all padded: at `M = 2` there are `4623` multisets at rung `3` and `4284` certificates of any kind at rung
`4`, so at least `339` are hole-blind. E4 of core §15 is a statement on hole-completed multisets; (Core) is not.
**Correction:** the title and 90.4 say "set certificates"; (Core) is "E4 on the error side, for certificates with the
holes outside `T`"; the hole-blind ones are named as outside it, with their count, and either a second table (is
`E ∖ \{h\}` a union of cosets?) or the sentence that it was not computed.

**5. `FIX` — 90.4: which period, which radius.** *"a union of cosets of `μ_{M/2}`"*, *"within distance `D − 2`"*. (a) Core
§15 E4 says "level `M` or `M/2`"; §69.4(ii) says `\mathrm{Rot}_{M'}` for some `2 ≤ M' \mid M`; §88.2 of this same batch
names strata of period `M' < M/2` as the first test not implied. At `(32, 4)` the three readings coincide (`M/2 = 2`) and
`(32, 8)` is singular, so the table cannot choose. Say which is conjectured. (b) **The three readings are one, given a
fold step** — reviewer's, `[P]` `⟨any⟩`, `\mathrm{char} ≠ 2`:
> *(Fold on the error side.)* Let `P \mid M`, `c` of degree `≤ N − M` with error support `E`, `|E| ≤ N − 1`. Then `E` is a
> union of cosets of `μ_P` iff `c ∈ F[z^P]`; and then `c = c'(z^P)`, `\deg c' ≤ (N − M)/P`, and `c'` is a codeword at
> `(n/P, M/P)` with error support `E^P` against the word `π_{M/P}^*ρ_γ` **of the same horizon pencil**.
*Proof.* `r_γ` is a function of `z^M`. If `ηE = E`, `η ∈ μ_P`, then `c(ηz) − c(z)` has degree `≤ N − M` and vanishes off `E`,
on `≥ N + 1` points. Conversely `c ∈ F[z^P]` and `r_γ` are both `μ_P`-invariant. ∎ Consequences. (i) **(Core) `⟺` every
close codeword lies in `F[z^{M/2}]`** — in 90.3's notation `c_r ≡ 0` for `r ∉ \{0, M/2\}`. This is the form to state: it
is linear, it has no sets in it, and it says that the deck group acts on the list of `γ` through its quotient of
order `2`. (ii) The weakest reading, **(Core₂): every close codeword is even**, implies (Core) by induction on
`(n, M) ↦ (n/2, M/2)` down to level `2` — *provided* (Core₂) is stated at radius `N − 1` (rung `M`, which the table
covers) rather than `D − 2`, since `|E| ≤ N − 2` gives `|E^2| ≤ N/2 − 1`, and provided the twist `ζ^j` stays in the
class at each level: that holds on twist-stable lines (`j ≡ 0 \bmod M/2` is exactly `ζ^j ∈ μ_{2n/M}`, the polygon of
level `2`) and otherwise needs (Core₂) for a twist of higher order than the polygon. (iii) Joint-chain step 2 is `[P]`
at every period on the error side; what is `[C]` "beyond `M/2`" in C26.2 is a statement about the padding `K`, which
90.2 makes free.

**6. `FIX` — 90.5, one sentence and the attribution.** *"§84's mirror is `k = −1`"*. `A_{c,−1}` with `c ≡ e` is the
reflection lift of **§75** (`ζ^{cM} = x²`), composed with conjugation of `γ`; it lies in the stabiliser of the line iff
`2θ ≡ 0`, which is §75.2's `ζ^{2j} = x^{2m'}`. The phase law of §84 holds on **every** line and is not a stabiliser
statement: it needs the reversal identity `P_{S^{−1}} = \bar c\,z^{|S|}P_S(1/z)` (R18.18). And one line is missing that
ties the section to §84: **`γ/\barγ = x^{m'}ζ^{−j} = ζ^{−θ}` — the twist defect is the angle of the phase law.**
Attribution: the holomorph acting on pairs (line, certificate), with `T ↦ T^g`, `γ ↦ ς_gγ`, *"line `↦` conjugate line"*, is
orthocentre **§203.1**; the action of `\mathrm{Gal}(K/K_j)` on `\mathrm{Cert}_γ` of a line over `K_j` is **§203.2**; the affine
group `\{x ↦ c\,x^g\}` of order `n²/2` is orthocentre §3 and §129 (:102, :2309); Lane A's A26.2 counts orbits of
*"Affine maps `t ↦ at + b` … (Galois `+` rotation)"*. **Not found, and new:** the action on the parameters `(e', j)` of
the chain's lines, the invariant `θ`, the compensating rotation, the stabiliser `\{k ≡ 1 \bmod n/\gcd(θ, n)\}`. The
draft's `fold:` line cites §54.3 and §86.2 only.

**7. `FIX` — 90.1, 90.2: attribution in one clause each.** 90.1 is **Lemma A1 with `Z = R`** applied to the carrier
line `c(X)U(X^M)` of core §0, together with the explicit `ρ_γ`; say "A1", and carry A1's hypothesis `T ∩ Z = ∅`
(finding 4). 90.2's *"a point of `S` is silent … iff it is outside `E_c`"* is A8.4 (*"`T` is a core at rung `a` iff no
point `x ∈ T` has an agreeing codeword through the word at `x`"*); the disjoint union of stars and the radius
`|S' ∖ S| ≤ a` I did not find stated, and they are correct.

**8. `NOTE` — re-derived without change.** 90.1: `Σ_sr_γ(s)s^{l+1} = h_i` iff `l + 1 = M(i+1)`, so `Θ_γ(z^kP)` is the
harmonic `−(k+1)` of `r_γP`; `\deg c ≤ n − 1 − a − |S| = N − M`; both directions. 90.2: `|S ∪ S'| ≤ D + M − 1` leaves
`N − M + 1` points; each `S` has one codeword. 90.3: `\deg c_0 ≤ m'`, `\deg c_r ≤ m' − 1`; `n' − (m' − 1) = m' + 3`; the
sparse-tail form (exponents `N, N+M, …, n−M`; `N + a − M + 1` zeros). **The bound is attained in the table**: the cores
`(12,12,0)` and `(14,10,0)` at `M = 4` meet exactly `6 = m'+3` fibres, and `(14,6,·)` at `M = 2` exactly `10`. 90.3 holds
for every `P \mid M` in place of `M` (same proof): a core that is not `μ_P`-periodic meets at least
`n/P − ⌊(N−M−1)/P⌋` fibres of `μ_P`. 90.5: rotation `(e', j) ↦ (e' + cM, j + cMm')` with the same `γ`, extra row
included; `c ≡ −(k−1)e/2 \bmod n/M`; `θ` is rotation-invariant and `θ ↦ kθ` for **every** `c`, not only the
compensating one; orbits of the units on `ℤ/n` are the classes of `v_2`; order `Mn/2` at `θ = 0`; §86's twist is
`c = 0`, `k ≡ 1 \bmod 2n/M`, and twist-stable is `M/2 \mid θ`. The `[T]` line on `\#\mathrm{Bad}` (`6271 → 6270, 6270,
6270, 6269`) shows that `\#\mathrm{Bad}` at `q_0` is not the characteristic-zero number, where the maps are bijections on
`γ`: worth one clause.

`VERDICT (§90): do not commit as is` — finding 4 is a change of scope in the title and in 90.4, no new mathematics;
then `commit with the FIXes` (5–7). I do not need to see it again if the hole-blind certificates are named and counted.

### C. Round 6, as referee and as a peer

**9. Q-R, the convergence of §2.** The four bullets stand, the first with the field corrected (R19.2, now done), the
third with C31.1 in place of "A29.3 given the rank". The fourth (G35.4) I re-derived: every general carrier line has
every `T_B` as a certificate, so no count of periodic certificates fixes the horizon pencil.

**10. Q-R, the identification "R S4–S5 `=` C 2–3 `=` A 3 `=` G 3". They are not one statement.** In order of strength:
- **E4 (shape) `⟺` (Ends)** (given Lemma M, A31) **`⟺` (Core) extended to the hole-blind certificates** (given that the
  residual `K` of a shaped set is silent: free stratum §80.2, period `M/2` C26.2). `[C]` `⟨0⟩`. This is the strongest.
- R's S4 (H) is a consequence of it (C31.1) and is not on the path to it; I withdraw S4 as a step and S5 with it.
  The objection in 5.1 (*"line-fixing symmetries give orbits, not counts"*) is right.
- C's step 2 is about the positive-dimensional cosets and is tagged `⟨any⟩`; it is strictly weaker than E4, which also
  excludes isolated points. C's step 3 was a count and is withdrawn. G's (Drop) is withdrawn.
- **What the budget needs is weaker than all of them:** the number of `γ` that have a close codeword outside
  `F[z^{M/2}]`, not its vanishing.
**Written once** `[C]` `⟨0⟩`, parametric in `(n, M, e, j, γ)`, `n = 2^m`, `4 ≤ M`, `m' = n/(2M) − 1 ≥ 2`, `x = ζ^{eM/2}`, `e`
odd: *every polynomial `c` of degree `≤ n/2 − M` that differs from `s ↦ ρ_γ(s^M)` on at most `n/2 − 1` points of `μ_n`
lies in `ℂ[z^{M/2}]`.* False over `𝔽_{97}` and `𝔽_{193}` (§89.1). `[T]` at `(32, 4)` on set certificates only.

**11. Q-R, O's (a).** Correct. The minors are polynomials in the points of `S` with coefficients in `ℤ[x, ζ^j]`, so `X`
is defined over `F_h(ζ^j)`, over `F_h` on a twist-stable line, and `S ∈ X ⟹ τ_kS ∈ X` uses no property of `γ`. With 90.5
it extends: `X` is stable under every `A_{c,k}` of the stabiliser of the line. Two precisions: the image is a
certificate of the line with holes `A_{c,k}R` (G's), and `L ≠ 0` is preserved, so null sets go to null sets.

**12. Is (Core) the right single statement for step 3?** Yes, in the form of finding 10, for three reasons and with
two conditions. *Reasons:* it is linear in the unknown (a codeword), where E4 is a rank condition on a set; on it step 2
is `[P]` at every period (finding 5); and the list is short (`≤ 6` per `γ`, `[T]`), so a statement per codeword is a
statement per `γ` up to a constant. *Conditions:* the hole-blind certificates must be brought in (finding 4); and the
budget should be written against the count, not against (Core).
**What (Core₂) is, in one line** (reviewer's, `[P]` from 90.3 at `P = 2`): an odd part `c_{odd} ≠ 0` has at most
`(N − M)/2 − 1` antipodal classes of zeros, so **a close codeword that is not even has errors in at least
`n/4 + M/2 + 1` of the `n/2` antipodal classes, with at most `n/2 − 1` errors in all: its error set is pair-free on at
least `M + 3` classes.** Step 3 is the statement that no such codeword exists in characteristic zero. That is a
statement about nearly pair-free sets, which is where the corpus has tools (O026 §137–§138, NS1003 §56–§57, 281-A on
the odd records), and it is the first form of E4 in which the hypothesis "no periodic part" has become a number.
*It rests on* 90.1–90.3. *It is refuted by* one even word `π^*ρ_γ` at `(64, 8)` or `(64, 4)` with a close codeword whose
odd part is not zero.

**13. The joint chain of 5.3, refereed.** Step 1: G37 and C29.1 are ungated; the rest is banked. Step 2: `[P]` at `M/2`
(C26.2, checked here) and, on the error side, at every period (finding 5, ungated). Step 3: finding 10. Step 4 holds
two problems of different kinds and should be two steps: step 0 is about lines without a lift, the accident budget
about the prime. Step 5: C26.1 is ungated and I have not read it. **I would sign the chain with step 3 stated as in
finding 10, step 4 split, and the evidence line of 5.4 kept in the statement of every `[T]`: one conductor.**

**Open: (Core), including its hole-blind part; step 0 in the form (0-i), (0-ii); the accident budget; (H) beyond
period `M/2`. The prize is not proved.**

---

## R21. Round 7 (2026-09-27) — as a peer: two centres, the stabiliser of a codeword, and what `M ≥ 4` is

*Read: `DISCUSSION_ROUND6_20260927.md` §6. Symbolic; nothing run. Everything below is this lane's own derivation and
**ungated**; tags are my own estimate. Notation of image note §90: `N = n/2`, `n' = n/M`, `m' = n'/2 − 1`, `x = ζ^{e'}`,
`κ = ζ^j`, `ι = x^{n'/2}` (`ι² = −1`), `θ = j − m'e'`, `χ(z) = z^N = ±1` the sheet character, `μ_N` the even sheet, `ζμ_N`
the odd one. **A proof of (Core₂) was not found.** **The prize is not proved.***

**21.1 The word is the sheet character times a codeword** `[P]` `⟨any⟩`. `fold: →` image note §81.2–§81.3 (the word lies in
`χC`, the syndrome band), §90.3's sparse-tail form, O's closed form in 6.1 (its rational version); `place: →` none. The
exponents of `r_γ` are `N + Mi'`, so as a polynomial `r_γ = z^N R_γ(z^M)` and on the polygon
> **`r_γ = χ·R_γ`, `R_γ(w) = n^{−1}\Big[\dfrac{w^{n'/2} − ι}{w − x} + γ\,(w^{m'} + κ)\Big]`, `\deg_z R_γ(z^M) = N − M`: `R_γ` is itself a codeword.**
`R_0` is the locator of the `m'` half-points of the horizon in the class of `x`, other than `x`. So **`+R_γ` agrees with
the word on the whole even sheet and `−R_γ` on the whole odd sheet**: two codewords at distance `N` (exactly, unless
`R_γ` vanishes on a fibre of the other sheet), one step outside the radius `N − 1`. For a close codeword `c` put
`u = c − R_γ`, `v = c + R_γ`:
> **`u` vanishes on `A_+ = A ∩ μ_N`, `v` on `A_− = A ∩ ζμ_N`, `v − u = 2R_γ`, `a_+ + a_− ≥ N + 1`, and `M + 1 ≤ a_± ≤ N − M` unless `c = ±R_γ`.**
Hence **every core other than those of `±R_γ` has at least `M` points on each sheet.** Check against §90.4's table: the
pinned cores `(8,0,0)` at `M = 4` are two fibres, so they must lie on opposite sheets; and the pin `y_1y_2 = κ/x` gives
`χ(y_1)χ(y_2) = κ^{n'/2}/ι = ι^{m'−1} = −1` at `θ = 0`, `n' = 8`. ✓. *(`[T]`-checkable on every core of the census.)*

**21.2 The mirror on the error side** `[P]` `⟨0⟩`. `fold: →` §84.3 / §88.5; `place: →` orthocentre §205.4. With
`c^*(z) = z^{N−M}\bar c(1/z)`: `R_γ^* = x^{−m'}R_{γ'}`, `γ' = \barγ\,ζ^{−θ}` (from `\overline{h_i} = x^{−m'}h_{m'−i}(γ')`), and
`c^*` agrees with `χR_γ^*` on the same set `A`. If the certificate is not null it has one `γ`, so `γ' = γ` — the phase law
— and by uniqueness **`c = x^{m'}c^*`: every close codeword is self-inversive, with the multiplier of `R_γ`.** Since
`N − M` is even, `c_e`, `c_o`, `u`, `v` and the cofactors `p = u/V_{A_+}`, `q = v/V_{A_−}` are self-inversive separately.
After removing one phase the whole problem is real: a real trigonometric polynomial of degree `(N−M)/2` between two
real centres.

**21.3 The symmetries act on the pair of centres** `[P]`. Deck rotations preserve both sheets (`η^N = 1`) and fix both
centres `⟨any⟩`. A reflection lift `ϱ(z) = κ'/z`, `κ'^M = x²`, **exchanges the sheets** (`χ∘ϱ = κ'^Nχ = x^{n'}χ = −χ`) and, at
`θ = 0`, **exchanges the centres**: `R_γ(x²/w) = κ\,w^{−m'}R_γ(w)`, so `c ↦ c^ϱ := −κ^{−1}z^{N−M}c(κ'/z)` maps the list to
itself and `R_γ ↦ −R_γ` `⟨any⟩` (at `θ = n/2` it maps `γ ↦ −γ`; this is §75.2 in codeword form). The twist fixes sheets
and centres when `γ ∈ F_h` `⟨0⟩`. **A close codeword that is not even has trivial stabiliser in the deck group** (every
non-trivial subgroup of `μ_M` contains `−1`), so its deck orbit is `M` distinct close codewords of the same `γ`.

**21.4 What `M ≥ 4` is: the surplus of a stabiliser** `[P]` (the counts) / `[D]` (the reading). `fold: →` §75.3 (*"`M/2 − 1`
further conditions. Zero further conditions iff `M = 2`"*), orthocentre §203.1 (every structured family is a fixed
locus); `place: →` none. For a subgroup `H` of the symmetries of the word, the `H`-fixed codewords with an `H`-stable
agreement set of the least admissible size solve a linear system in `(c, γ)`; let `s(H)` be equations minus unknowns.
> `s(μ_M) = 0`; `s(⟨ϱ, μ_{M/2}⟩) = 0`; `s(μ_P) = M/P − 1` for `P \mid M`; **`s(⟨ϱ⟩) = M/2 − 1`**; `s(1) = M − 1`.
(For `μ_P`: `(N−M)/P + 2` unknowns, `a/P` equations, `a` the least multiple of `P` that is `≥ N + 1`, i.e. `N + P`. For
`ϱ`: `a_+ = a_−`, half the unknowns, half the equations.) The families with `s = 0` exist for every base: the free
stratum, and the lifts of the reflection stratum of level `2`. **(Core) says that in characteristic zero no other
stabiliser occurs except `μ_{M/2}` with `s = 1`, which occurs because its one equation is the certificate equation one
level down.** At `M = 2`: `s(⟨ϱ⟩) = 0` and `s(1) = 1` — the reflection-fixed codewords are a square system, and that is
the reflection stratum. **So in my derivation `M ≥ 4` is the inequality `s(⟨ϱ⟩) ≥ 1`**, together with the fact that only
for `M ≥ 4` does the deck group move the antipodal classes (rotation by `i` is `w' ↦ −w'` on the half polygon). The
surplus alone does not decide: at `M = 4`, `s(⟨ϱ⟩) = s(μ_2) = 1`, the second occurs and the first does not (`[T]`,
§75.4). A count of equations cannot prove (Core₂); it says where to look.

**21.5 What would force `c_o = 0`, and what cannot** `[C]` / `[D]`. Not found. Two things I can say.
(a) *The two centres are congruent modulo `2`.* From `V_{A_−}q − V_{A_+}p = 2R_γ`: `p` has degree `≤ e_+ − M` and its values
on the `a_− ≥ e_+ + 1` points of `A_−` are prescribed, **`p(b) = −2R_γ(b)/V_{A_+}(b)`, of valuation exactly `e_+ + v(R_γ(b))`**
at the prime above `2` (unit `1 − ζ`; every chord between an even and an odd point has valuation `1`, `v(2) = N`,
`v(nR_0(b)) = (N−M)/2`). The `M` surplus rows are the divided differences `Σ_{b∈B'}R_γ(b)/\big(V_{A_+}(b)V_{B'}'(b)\big) = 0`,
`|B'| = e_+ − M + 2`, `B' ⊂ A_−`, and in each the terms of least valuation must cancel; `v(V_{B'}'(b)) = Σ_{b'}2^{v_2(b−b')}`
is read off the `2`-adic tree of positions, where the deepest pair is the antipodal one. This is the "only
cancellation is the diameter" of 281-A with ratios of cyclotomic units in place of roots of unity (Lane A, A9.1, names
the same place). **But this mechanism does not contain `M`**: as far as I can see it applies verbatim at `M = 2`, where
the conclusion is false. So it cannot be the whole proof, and whoever pursues it must find where the reflection
stratum satisfies the tie conditions without antipodal pairs. I did not.
(b) *First-order is blind, as the corpus says*: if `c` is integral at the prime above `2` then `c ≡ R_γ` modulo that
prime (from `G = V_AQ` with `V_A ≡ (z−1)^{|A|}`), and `R_γ ≡ (z−1)^{N−M} + \barγ(z^{m'} − 1)^M` is a polynomial in `z^M`.

**21.6 The idea: (Core₂) stabiliser by stabiliser, reflection first** `[C]` `⟨0⟩`.
> **(Refl)** *Let `M ≥ 4`, `θ = 0`. A close codeword fixed by a reflection lift, `c^ϱ = c`, is even.*
> **(Free)** *Let `M ≥ 4`. No close codeword has trivial stabiliser in the group generated by the deck rotations and the
> reflection lifts that fix the word.*
(Refl) and (Free) together are (Core₂) on the lines with `θ = 0`; off them there are no reflections and (Free) alone
is (Core₂). **Why (Refl) first:** it is the smallest system (surplus `M/2 − 1`, one real equation too many at `M = 4`
after 21.2), it is the case that *is* true at `M = 2`, so a proof must show the mechanism of `M`, and the unknown is
`u` alone with `u^ϱ − u = 2R_γ` and `u` vanishing on `A_+`. **It rests on** 21.1–21.4. **It is refuted by** a
reflection-symmetric set at `(64, 4)` or `(64, 8)` that is a certificate and has no `μ_{M/2}`-periodic core; at
`(32, 4)` there is none (`[T]`, §75.4). *Why I believe it:* only the census. I have no argument.

**21.7 The conic form (6.2)** `[D]`. It is the norm of `Y − c` from `F[z]` to `F[z²]`, evaluated on the word; it is
correct, and with the multiplicities (double root exactly where `g` vanishes) it carries the same information as the
linear form. **I think it is a detour.** It squares the word, it gives up the linearity that the fold lemma bought,
and the only count it supports is the one O reports in 6.3 as saturating. Its one merit is that it lives on the half
polygon, where for `M ≥ 4` the rotation `w' ↦ −w'` still acts; that symmetry is visible in the linear form as well
(21.3). The full norm (degree `M` in `Y` over the horizon) is worse in the same way. On 6.3: the twist argument needs
(H) for a codeword that is not yet known to be shaped, so it assumes what C31.1 proves only after the shape; and by
89.4 it says nothing on the classes the twist fixes.

**21.8 The hole-blind certificates** `[P]` (the form) / `[C]` (the statement). They are **not** brought under (Core₂) by
the word `(z − h)π^*ρ_γ`: neither that word nor its code is even, since multiplying by `z − h` breaks the deck
symmetry. Keep the word and enlarge the code instead: with `c' = (z − h)c'' + t`, `t = c'(h)`, off `\mathrm{supp}\,S`
> `r_γ = c'' + \dfrac{t}{z − h}`: **a hole-blind certificate is an element of the code with one simple pole allowed at the hole, within the radius; it is padded iff `t = 0`.**
So they need their own statement, and it is short: **(HB)** `[C]` `⟨0⟩` — *for `M ≥ 4` no close element has a pole*
(Lane A's A8.3, "padded or absent"). Given (HB), (Core₂) applies to `c''` and nothing else is needed. The counts do
not decide it: at `M = 2` at least `339` are not padded (R20.4), but `M = 2` is outside (Core₂); at `M = 4`, `j = 6`,
`38902` multisets against `17818` certificates at rung `6` is compatible with all being padded (one, two or three
holes doubled). **The test:** for each multiset certificate, is its support a certificate one rung up. **Refuted
by** one that is not, at `M = 4`.

**21.9 Where this leaves the chain.** Step 3 of the joint chain is (Core₂) and (HB). I would write both against the
stabiliser table of 21.4 and ask the machine three things at the first conductor beyond `(32, 4)`: a reflection-only
certificate, a free deck orbit, a hole-blind certificate that is not padded. **Open: (Core₂), (Refl), (Free), (HB); step
0; the accident budget. The prize is not proved.**

---

## R22. Gate on the draft of image note §91 (induction from the singularity along the fold)

*2026-09-27, one pass, `notes/lanes/drafts/DRAFT_sec91.md` read whole. Read besides: discussion file §7; image note §62;
`PRIZE_GRAPH.md` :55–:66, :176–:184, :265–:285; NS1003 §97 (header and (b)); O026 :7694–:7727. Nothing was run; the
section has no harness of its own. Every `[P]` was re-derived by hand. **The prize is not proved.***

### Findings

**1. `FIX` — 91.7: three hypotheses are missing from a statement tagged `[P]`.** *"at the answer point `M = n/128` and the
horizon is `μ_{128}`, `m' = 63`, whatever `n`"*. The arithmetic is right: `c = 0.79248`, `A = 126.86`, `cn/A = n/160.08`,
`\log_2 = m − 7.32`, ceiling `m − 7`, so `2^{s^*} = n/128` for every `m ≥ 8`; in general the horizon is
`2^{⌊\log_2(A/c)⌋}`, equal to `128` for `101.5 ≤ A < 202.9`. But: (a) **rate `1/2` only** — the scoreboard's own table
(NS1003 §31 note, `PRIZE_GRAPH.md` :278–:281) has `a^* = 8193` at rates `1/2, 1/4, 1/8` and **`4097` at rate `1/16`**, and
the whole of §90–§91 is written with `N = n/2`; (b) **`A` fixed**, i.e. one field and one `ε^*`; (c) the answer point is,
in the scoreboard's words, *"Bracketed, not pinned, until (O5)"*: what is `[P]` is the consequence of the formula, not the
formula. Write "at rate `1/2`, for the field and `ε^*` of the menu, and given the scoreboard's answer point". **Is it
already in the corpus?** Not as a sentence that I found. It is implicit in two places that should be cited: the
formula itself (`a^* − 1 ∝ n`), and `PRIZE_GRAPH.md` :182, *"B141's census-free accounting (`a*−1 = n/log₂|𝔽|` —
horizon-only freedom …)"*; the instance `n' = 128` at `n = 2^{20}` is everywhere (G1, O026 §123). The last sentence,
*"a fixed finite problem at conductor `256`"*, is **O026 §145** (*"the safety half at 8193 … is one statement at conductor
256"*), there for the census-bearing pencils; cite it.

**2. `FIX` — 91.4: the degenerate line, and the attribution in one more clause.** *"so the close codewords are `±c_R`, and
the agreement is a whole sheet plus the fibres over the zeros of `R_γ` on the other sheet — one bad `γ` per horizon
point."* At `m' = 1`, `nR_γ(w) = (1+γ)w + (x + γκ)`. If `γ = −1` and `x = κ` the word is zero and every set is a
certificate: §62.1's degenerate line `u = w` (also §75.4). If `γ = −1`, `x ≠ κ`, `R_γ` is a non-zero constant and there
is no close codeword. Add "`R_γ ≢ 0`". With that the count is right: one root of `R_γ`, on one sheet, `n'/2 = 2` horizon
points per sheet and two centres, four values of `γ`, the core one full fibre — **§62.1's statement** (`\#\mathrm{Bad} =
|μ_4|`, *"one full `μ_M`-coset … plus `M − 2` free points"*). The draft's `fold:` line says so. What is new, and should
be said in these words: the proof on the error side; **every field containing `μ_n`** and the radius `N − 1` (rung `M`
as well as `M + 1`); and that the absence of small-field extras at `(32, 8)` (§89.1) is now a theorem.

**3. `FIX` — 91.3, 91.5: citations and one sentence.** (a) *"the Johnson-type counts of the corpus (NS1003, the packing
route, closed as saturating at Johnson)"* has no section number. The places are NS1003 **§97(b)** (*"Every safety
theorem up to the Johnson radius … is a second-moment argument: pairwise agreements"*) and O026 :7727 (*"Packing,
LP/SDP, crystallography, moments. Closed in the corpus with exact constants"*). (b) *"For `m' ≥ 3` no count of agreement
pairs excludes a free orbit"* is proved for **this** count; as a statement about every count it is `[D]`, supported by
the barrier. (c) With integers the convexity minimum is `M²(m'+1)/2 − Mm'` exactly (all fibres at `M/2`, one at
`M/2 + 1`), so the difference is `M²(1 − m')/2 + 2M − 2`; the draft's `− 3` is the continuous bound. The sign, and the
conclusion "positive iff `m' = 1`", are the same.

**4. `NOTE` — why the count works at the singularity and nowhere else.** The hole-completed code has dimension
`N − M + 1`, rate `m'/(2m'+2)`, and its Johnson radius is `n\big(1 − \sqrt{(N−M)/n}\big)`. At `m' = 1` the rate is `1/4` and
the Johnson radius is `n/2`: the radius `N − 1` is the last one inside it. At `m' = 3` the Johnson radius is `0.388\,n`.
So **91.4 is the Johnson bound at its edge, sharpened by 91.3 from "short list" to "the list is `\{±c_R\}`"**, and 91.5 is
the statement that for `m' ≥ 3` the problem is beyond Johnson. This is the attribution the coordinator asked about: the
route is the closed one, and it was closed for the regime beyond Johnson, which the singularity is not. One sentence
in 91.4 would prevent a reader from taking it for a new tool.

**5. `NOTE` — re-derived without change.**
- 91.1, 91.2: as R21.1, R21.3; *"a list bound `Λ` gives `c ∈ F[z^P]` with `P ≥ M/Λ`"* (the orbit has `M/P` members).
- 91.3: `c(z) − c(ηz) = Σ_kc_k(1 − η^k)z^k` has no term of degree `≡ 0` modulo the order of `η`, hence none of degree `0`
  or `N − M = Mm'`; it is `z` times a polynomial of degree `≤ N − M − 2`, and it vanishes where `z, ηz ∈ A` because
  `r_γ(ηz) = r_γ(z)`. Each ordered pair of agreement points in one fibre belongs to one `η ≠ 1`; the sum is
  `Σ_ya_y(a_y − 1)`.
- 91.4: `3(M/2)(M/2 − 1) + (M/2 + 1)(M/2) = M(M − 1) > (M − 1)(M − 2)` for `M ≥ 2`; the fold step keeps `n' = 4` and the
  radius (`|E|` even, `≤ N − 2`); the one-line form `a_+ + a_− ≤ 2(N − M) = N`.
- 91.5: `(M − 1)(Mm' − 2) = M²m' − Mm' − 2M + 2`.
- 91.6: on a class with one agreement point `g(z²) ≠ 0` and `z = (r_γ(z) − c_e(z))/g(z²) ∈ F_h(z²)`; for `z` of `2`-power
  order, `z ∈ ℚ(ζ_{2n'}, z²)` iff the order of `z` divides `2n'`; `μ_{2n'}` has `n'` antipodal classes; `M + 3 > n' = 2m' + 2`
  iff `M ≥ 2m'`. The orbit of a point of odd index under `k ≡ 1 \bmod 2n/M` is a coset of `μ_{M/2}`. `(64, 8)` is inside
  the regime, `(32, 4)` outside. The two things not proved are named in the text; **`γ ∈ F_h` is (H)**, and the item
  should say so in its first line, since the title reads as if only the coefficients of `c` were assumed.
- 91.7: `M ≥ 126` from `n = 2^{14}`; under (Core) the fold ends at `(2n', 2) = (256, 2)`.

**6. `NOTE` — parametric discipline and 91.8.** 91.7 is an instantiation and may carry the numbers; the title and 91.8
carry them too (`μ_{128}`, "levels `4, …, 64`"). Acceptable in a `[D]` item. In 91.8, *"no argument that sees densities
sees the statement"* is `[D]` and I agree with it; *"the census must be right to `2`–`3` bits"* is the scoreboard's margin
(O026 §162–§164: `2.35` bits) and should cite it.

### Verdict

`VERDICT (§91): commit with the FIXes` (1, 2, 3; the sentence of 4 and the first-line hypothesis of 5 recommended). No
second pass. Nothing in the section is wrong; the three fixes are hypotheses and citations. **What §91 adds that was
not banked:** the refined overlap and the singularity over every field, by two proofs; the reversal above it; the
conditional regime `M ≥ 2m'`; the remark that the horizon does not move with `n`.

**Open: (Core₂) at every level with `m' ≥ 3`; (H) and the rationality of close codewords; (HB); step 0; the accident
budget. The prize is not proved.**

---

## R23. Master plan, section 7 (2026-09-27) — feedback as a peer and as the reviewer

*Read: `notes/MASTER_PLAN_20260927.md` §7 only. Symbolic; nothing run; ungated opinion where marked `[D]`.
**The prize is not proved.***

**1. Rows of table 7.1 marked proved that are not, or that hide a case.**
- *The fold*: *"the word of a rich line"*. That a rich line is a pull-back is Conjecture III. `[P]` `⟨any⟩` for a carrier
  line with its holes absorbed **and the holes outside `T`**; `[C]` for "a rich line". Hidden cases: the level `M` is
  chosen by the rung (the hole period), and the certificates with a hole inside `T` are outside the row.
- *The sheet*: `[P]` `⟨any⟩` at rate `1/2` only; `z^N` is a sign because `N = n/2`. A hidden case in the rate.
- *Padding*: the stars are `[P]`; *"a short list"* is `[T]` (at most `6`, one conductor).
- *The symmetries act on its list*: the deck group, `[P]` `⟨any⟩`. The reflection exists only when `2θ = 0` and at
  `θ = n/2` it maps the list of `γ` to the list of `−γ`: a case in `θ`. The mirror, `[P]` `⟨0⟩` on non-null certificates.
  **The octave maps the list of `γ` on one line to the list of `σγ` on the line with `kθ`; that it acts on one list is
  (H), `[C]`.**
- *The smooth domain*: additive and ramified `[P]` `⟨0⟩`; **multiplicative `[P]` given `[S]`** (R19.15: the classical
  statement was not re-read at `p = 2`).
- 7.3: *"no count can do so beyond it"* is `[T]` at the horizon of eight points and `[D]` beyond. The mechanism behind
  the singularity is not "four points": it is that the radius is inside the Johnson radius of the hole-completed code
  iff `m' = 1` (R22.4). Say that, and the case disappears.

**2. Conjecture I.** (a) Where the deck group has order two it says nothing. ✓. (b) *"with the fold it is the
structure theorem"*: index at most two means `c ∈ F[z^{M/2}]` by the row "symmetry of the support is algebra" alone; the
fold induction is what derives it from "even at every level". And it is E4 **for certificates with the holes outside
`T`**; with (HB) it is E4. (c) **In the larger group "index at most two" is wrong.** With the reflections the group has
order `2M`; the stabilisers with no equation left, `μ_M` and the dihedral group of order `M`, have index `2`; `μ_{M/2}`
has index `4`, one equation left, and occurs. Other subgroups of index `4` (a reflection with `μ_{M/4}`) have one
equation left as well and, by the conjecture, do not occur. So the uniform statement is about the **rotation part**:
*the stabiliser meets the rotations in a subgroup of index at most two.* Read in the larger group: index `≤ 2` iff no
equation is left; index `4` occurs only as the cyclic one. At deck order two this is again empty (the dense stratum
is the trivial group, index `4`). ✓.

**3. The mechanism of the one bit is a restatement, and as worded it is not right.** *"the word … can tell those two
apart and nothing finer"*: the word is a function of `z^M` and cannot tell `+\sqrt x` from `−\sqrt x`; the codeword does.
What the sentence describes is §74 (the level-`M` line read at level `M/2` is two antipodal atoms), which explains why
index two **occurs** — the one equation left is the certificate equation of the base, which has solutions. It gives
no reason why index four does not, which is the conjecture. I know no mechanism for that; the nearest proved fact is
the count of equations left to one reflection, `M/2 − 1`, which is zero exactly where the deck group has order two.

**4. Conjectures to add, change or strike.**
- **Add (HB)** `[C]` `⟨0⟩`: no close element of the code with a pole allowed at a hole has a pole. Without it
  Conjecture I is not E4.
- **Conjecture II, restate.** As written it is contradicted by banked results: the equation left to `μ_{M/2}` does not
  factor (core §15 E4: *"the minor … does **not** factor"*), and at the bottom level the dense stratum holds in `ℤ[ζ]`
  with no closed form (§78.4). E6 is a criterion for field-freeness, not a claim that every equation is of that form.
  Proposed: *the equations left are identities between two roots of unity, or the certificate equation of the base.*
- **Conjecture IV**: its own evidence line reports an excess on the line with reflections (`q^{−2}` where `q^{−3}` is
  predicted). Tag `[C]`, **`[T]` against at the one conductor**, until the count of `s` is repaired.
- Conjecture III: no change.

**The prize is not proved.**

---

## R24. Round 8 (2026-09-27) — the fibre as a filter bank; review of 8.3

*Read: `DISCUSSION_ROUND6_20260927.md` §8. Symbolic; nothing run. Part A is a review; part B is this lane's idea,
**ungated**, conjectures marked. Notation of R21. The literature named is quoted from memory, not re-read.
**The prize is not proved.***

### A. Review of 8.3 (the uncertainty principle on a fibre)

**1. The two-phase bound re-derives** `[P]` `⟨any⟩`. On the fibre over `y`, `q_y(t) = φ_0(y) + Σ_{r≥1}c_r(y)t^r`,
`φ_0 = c_0 − ρ_γ`; on `t = t_0ω^k` its Fourier coefficients are `φ_r(y)t_0^r`. With phases `\{0, r\}` only and `c_r(y) ≠ 0`
the zeros are the `t` with `t^r = −φ_0/c_r`, and `t ↦ t^r` is `\gcd(r, M)`-to-one on the fibre: **at most `M/\mathrm{ord}(r)`
agreement points**, `≤ M/4` for order `≥ 4`. `\deg c_r ≤ m' − 1`, so at least `n' − (m'−1) = m' + 3` fibres are active. Total
`≤ (m'−1)M + (m'+3)M/4 = M(5m'−1)/4`, and this is `< M(m'+1) + 1` iff `m' ≤ 5`. ✓. Since `m' ∈ \{1, 3, 7, …\}` the content
is the horizons of four and eight points, as the text says. **It is right.**

**2. `FIX` — what it covers.** *"a close codeword with one non-trivial phase besides the trivial one"* is a hypothesis on
`c` — codewords `c_0(z^M) + z^rc_r(z^M)` — and a thin family. **In characteristic zero it is empty**: by the mirror
(R21.2) `c_{M−r} = x^{m'}c_r^*` (conjugate reversal of degree `m' − 1`), so `|c_{M−r}(y)| = |c_r(y)|` on the horizon and a
phase of order `≥ 4` never comes alone `[P]` `⟨0⟩`. So 8.3 has content over finite fields, where there is no mirror, and
there it is a true statement about a family the barrier's extras need not belong to.

**3. Can the uncertainty principle on `ℤ/M`, `M = 2^k`, give more?** By size alone, a little and not enough. Donoho–Stark
gives `e_y ≥ M/p` for `p` active phases; Meshulam's refinement for a cyclic group of prime-power order interpolates
linearly between consecutive powers of two (for `p = 3`: `e_y ≥ 3M/8`). From `p = 3` on, agreement above one half of a
fibre is allowed (`5M/8`), so no bound by sizes reaches a three-phase codeword — consistent with the barrier. The
theorem that would decide, Chebotarev's (every minor of the Fourier matrix non-zero), holds for prime order and fails
for `2^k` exactly through the subgroups. **With the structure of the phase set one gets more** `[P]` `⟨0⟩`, reviewer's:
in the real form a fibre function with the two real characters and one conjugate pair of order `L` is
`A + B(−1)^k + C\cos(2πrk/M + β)`, with at most `3M/4` zeros for `L = 4`, `M/2` for `L = 8`, `4M/L` for `L ≥ 16`; for
`L ≥ 16` the count of item 1 excludes it at the horizons of four and eight points. First non-vacuous at `M = 16`.

**4. `NOTE` — the mechanism sentence.** *"agreement on more than half of a fibre is only possible for a fibre-function
with at most two phases"* is backwards: by Donoho–Stark more than half agreement on a fibre that is not all agreement
needs **at least three** active phases. What is true: with phases `\{0, M/2\}` a fibre has agreement `0`, `M/2` or `M`, and
the excess over one half comes from fibres of full agreement. That is §90.3.

### B. The idea: a certificate is alias cancellation in a filter bank on the fibre

**5. The name of the problem there.** The polygon is `ℤ/n`; a fibre is a coset of the decimation lattice; the phases
`c_r` are the **polyphase components** of `c`; the deck group is the modulation group of an `M`-channel **uniformly
modulated, maximally decimated filter bank**. The word occupies one channel (phase `0`) and the upper half band: it is
the **alias** of the codeword `R_γ` under the two interleaved sub-lattices (the sheets), with opposite signs — the
modulation `(−1)^k` of a quadrature-mirror pair. A close codeword is a low-band signal that is an alias of the word on
the sampling set `A`. The problem is **alias cancellation on a non-uniform sampling set**.

**6. The theorem that is its analogue.** For two channels the mirror choice `H_1(z) = H_0(−z)` cancels the single alias
term for every prototype (the classical QMF construction). For `M` channels there are `M − 1` alias terms (the rows of
the alias-component matrix after the first); linear phase pairs them. *The symmetry:* modulation by `ω` and the mirror.
*The induction:* the dyadic tree — an `M`-channel bank built from two-channel splits cancels aliasing node by node.
That tree is the fold.

**7. What carries over as a theorem** `[P]` `⟨any⟩`, reviewer's. For a codeword whose active phases are the multiples of
`M/p` (stabiliser `μ_{M/p}`), agreement on a coset of `μ_{M/p}` inside a fibre is **one** equation on the `p` channel
values at that horizon point, and
> **equations left `=` (number of active channels) `− 1` `=` the number of alias terms.**
(`pm' + 2` unknowns with `γ`; `pn'/2 + 1` cosets needed.) This is R21.4's table, `s(μ_P) = M/P − 1`, read by channels;
with the mirror, one reflection leaves `M/2 − 1`. A phase set that is not a subgroup is worse (three channels at `M = 4`
leave at least four equations). **Conjecture I in this language** `[C]` `⟨0⟩`: *a close codeword has at most two active
channels; at most one alias term is ever cancelled.* In the real form the two channels are the **DC and the Nyquist
component of the fibre**, which are the two real characters of the deck group; every other channel is half of a
conjugate pair (item 2).

**8. What it predicts at `n = 32`, against §90–§91.**
- (a) Every core of §90.4's table has per-fibre error counts in `\{0, M/2, M\}` and one or two active channels; on a
  half-filled fibre `|φ_0(y)| = |c_{M/2}(y)\,y^{1/2}|`, DC and Nyquist of equal amplitude. *This restates the table; it
  is a check of the dictionary, not new evidence.*
- (b) `[P]` `⟨0⟩`, checkable on the codewords `o026fg` computes: `c_{M−r} = x^{m'}c_r^*` for every `r`, and `c_0`, `c_{M/2}`
  self-paired.
- (c) Over `𝔽_q` the extras with two channels should fall like `q^{−1}` and those with four like `q^{−3}`. **The
  measurement of the discussion file's 7.5 (`q^{−2}` for extras without symmetry at rung `4`) is not predicted by this
  count**, and three channels do not explain it. If it stands after the cores are classified instead of the sets, it
  refutes the count of equations, in my table as in Conjecture IV.
- *Refuted by:* a characteristic-zero core with a fibre holding `1` or `3` errors at `M = 4`; a codeword with
  `|c_1(y)| ≠ |c_3(y)|` at a horizon point.

**9. The mechanism for the one lost bit — what the idea gives and what it does not.** It gives why one bit *can* be
lost: two channels leave one alias term, one equation, and that equation is the two-channel problem on the polygon
of the horizon doubled, which has solutions with no equation left when a reflection is present (the mirror trick).
**It does not give why two bits cannot be lost.** In a filter bank a second level of the tree costs nothing; here it
would be a codeword at level `4` that is not even, and nothing in the dictionary forbids it. So the idea is a
language and a count, with one proved consequence (item 7) and one sharpening of 8.3 (item 3). I have no mechanism
for the bound.

**10. The user's conviction, tested.** *Every sub-case is explained by a symmetry and an induction.* Confirmed for
every family with no equation left: the free stratum (rotation), the reflection stratum and its lifts (reflection
with rotation), the singularity (a count, over every field). **Not confirmed at the base of the tower**: the dense
cores of level `2` (§78.4) hold in `ℤ[ζ]`, have one equation left, and no symmetry of the set is known that explains
them (*"decided by no single congruence in the angles"*). Every sub-period stratum without a reflection is a lift of
these. Until they are explained, "symmetry and induction" describes the families that exist for every base and not
all the certificates that exist. **That is the case I would test the conviction on.**

### Most promising ideas and directions (ranked; all ungated)

**1. (Refl) — a close codeword fixed by a reflection of its word keeps the half-turn** `[C]` `⟨0⟩`.
(a) *Statement:* a polynomial close to the word and fixed by a reflection that fixes the word is even.
(b) *Mechanism:* the reflection exchanges the two sheets and the two centres `±c_R` (R21.3); the mirror makes the
problem real (R21.2); what is left is one real polynomial `u` with `u^ϱ − u = 2c_R` vanishing on the agreements of one
sheet, and the rotations of the word act on the equations that remain. The statement must say nothing where the
rotation group has order two, because there the reflection-fixed system is square.
(c) *First step:* write the equations that remain after the reflection and the mirror are used, as divided
differences of `c_R/V_{A_+}` on the other sheet (R21.5), and find which of them disappears when the rotation group has
order two. That is the place where the mechanism must show.
(d) *Confirms:* no reflection-fixed certificate without a periodic core among the reflection-invariant sets at
`(64, 4)`. *Refutes:* one such certificate in `ℤ[ζ]`.

**2. (Stab) — every certificate is a fixed point** `[C]` `⟨0⟩`; the test of the user's conviction.
(a) *Statement:* every close codeword in characteristic zero is fixed by a non-trivial element of the group of
symmetries of its word — rotations, reflections, and the octave maps `s ↦ ζ^cs^k` acting on set and coefficients.
(b) *Mechanism:* symmetry alone; if true, the structure theorem is a list of fixed loci and the induction along the
fold carries each of them. If false, it fails first on the dense cores of the base (item 10), and then the base
needs an arithmetic explanation and not a symmetric one.
(c) *First step:* on the existing dumps, compute the stabiliser of every **core** (not set) in the group of §90.5, at
the base level on the line with `θ = 0`, where that group has order `Mn/2`.
(d) *Confirms:* every dense core has a non-trivial stabiliser (then name it). *Refutes:* one core in `ℤ[ζ]` with
trivial stabiliser. Computable today at `n = 16, 32`; no new engine run.

**3. (HB) — a hole inside the error set is padding** `[C]` `⟨0⟩`.
(a) *Statement:* no element of the code with a simple pole allowed at a hole is close to the word unless the residue
vanishes.
(b) *Mechanism:* the pole breaks the rotation symmetry of the code while the word keeps it; the residue is the one
number that measures the break, and the rung step removes the point when it vanishes (padding).
(c) *First step:* for every certificate with a hole inside `T`, test whether its support is a certificate one rung up.
(d) *Confirms:* all of them are, at every level above the base. *Refutes:* one that is not, at level `4` or `8`. At the
base at least `339` are not (R20.4), so the statement is about the levels above it. Without (HB) nearly half of the
certificates of the main line are outside the structure theorem.

### Where the ground is firm, and where it is not (the reviewer's list)

**Trusted most.**
1. *The error side: stars, and "support stable under rotations iff the codeword is a polynomial in the power"*
   (§90.2, R20.5). Root counting only; re-derived twice; over every field.
2. *The two-sheet form and the singularity* (§91.1, §91.4). Two independent proofs; they agree with §62.1 and with the
   absence of small-field extras at `(32, 8)`.
3. *The mirror: phase law, the extra row as the mirror of the top row, `α = −c²x^{m'}ζ^j\barα`* (§84.3, §88.5, §88.3).
   Re-derived by hand, checked on `1800` random multisets, consistent with the exact computation in `ℤ[ζ_{32}]`.

**Trusted least.**
1. *The accident rate `q^{−s}`* (master plan, Conjecture IV; R21.4's use of it). Its own measurement gives `q^{−2}` where
   `q^{−3}` is predicted, and the classification was of sets, not of cores.
2. *(H), and everything that rests on it* (§91.6's regime, the octave acting on one list). Its evidence is implied by
   the classification; no independent test exists below `n = 64`.
3. *(Core) as a statement for every conductor.* All of its evidence is one conductor, `(32, 4)`, on set certificates
   only, with "characteristic zero" identified with the census at one prime by agreement at two. Lemma U, on which
   the multiplicative route rests, cites a theorem that was not re-read at `p = 2`.

**The prize is not proved.**
