# SCAN: p-dependent / exceptional-structure ledger, retrieved against the product-pin/spread chain

*Sonnet Scanner report. Retrieval only, as instructed — no interpretation of what this means for
`ORCH_the_product_pin.md` / `ORCH_the_spread_theorem.md` / `ORCH_the_ladder_is_the_tower.md` /
`ORCH_the_joints_close.md`; that adjudication belongs to the coordinator. Every quote below is
verbatim from the named file, with the provenance tag the file itself carries. Items I could not
locate are marked NOT FOUND rather than guessed, per standing rule.*

**Source-corpus note, stated plainly and not interpreted:** almost everything below lives in
`Proxigap/Domain/{ROUTES,PREDICTIONS,DEEP,GAPS}.md` and `Proxigap/Domain/NormBound.lean` — an
older, separate exploration track (dated 2026-07-28 through 2026-08-07) of the **same** prize
object (`RS[F, μ_n, k]`, confirmed in `Proxigap/Domain/HANDOFF.md` §1–2: "`[ABF26] = ePrint
2026/680`... Prize parameters: `ρ = 1/2`, `n = 2^20`, `|F| = 2^256`") using different vocabulary
("harith", "band", "fibre", "rowEnergy", "sporadic"). It is **not** the `notes/SPEC_the_code_crystal.md`
/ `notes/ORCH_*` track that produced today's product-pin/spread/ladder/joints results (those are all
dated 2026-08-10, today; the `Proxigap/Domain` files' newest mtime is 2026-08-07). I found no banner
in either track declaring the other superseded. The `mcp__proxigap-corpus__*` tools query a
**different, third** ledger (`corpus/ledger.json`, an "SA"/self-averaging track, `id` format like
`SA.RED.ORBIT`) that returned zero hits for any of these terms — it does not cover this material and
was not used further.

---

## Target 1 — Extremal / clean primes, the v₂(p−1) hypothesis, matched-γ sweep, near-flip counting

**Task #64 — clean-prime auditor.** `Proxigap/Domain/PREDICTIONS.md`:
> "C2. **Clean-prime audit table.** Specific deployed primes pass/fail the census properties as
> computed (Goldilocks 2^32·m, BabyBear, KoalaBear, M31, Falcon's 12289). Source: applications
> passes; banked task #64. Status: OPEN (auditor script pending)."
Status as stated: **OPEN**. A related, already-delivered item is separately banked in
`Proxigap/Domain/DEEP.md` (Tier 1, "the cybersecurity" section):
> "The clean-prime audit: which deployed fields clear the `|F| ≥ 2^128` MCA existence threshold
> (KoalaBear⁴ misses by 4.05, KoalaBear⁵ clears by 26.9) — a concrete field-selection safety check."
No "clean vs dirty" binary definition, and no "knife-edge prime threshold" or "p-threshold for
sporadics" phrase as a standalone defined term was found under those exact names; the closest banked
term is the **`v₂(p−1)`/`log₂p` forcing threshold** below.

**R77 (task #131) — the v₂(p−1) hypothesis.** Section header, `Proxigap/Domain/ROUTES.md:17721`:
> "## R77 (task #131) — attacking the threshold gap: the pre-registered `v₂(p−1)` hypothesis is
> **REFUTED** by its own discriminator (`corr = −0.09/+0.19` against `log p`'s `+0.75/+0.86`), and
> the gap is priced instead — **the measured forcing threshold is POLYNOMIAL in `n`
> (`p ≈ n²/3`, three cells, ±0.25 bits) while the provable one is EXPONENTIAL (`log₂p ∝ n`)**"

The pre-registration itself, `Proxigap/Domain/DEEP.md`:
> "## The threshold-gap attack: the v₂(p−1) hypothesis (2026-07-30, orchestrator pre-registration
> for R77) ... Pre-registered alternative: **the true threshold is governed by v₂(p−1) — the tower
> depth the prime hosts — not by log p.** Evidence shape: saturation ratio grows 97 → 193 → 12289 as
> v₂(p−1) goes 5 → 6 → 12. If true, the consequence is decisive: the prize prime has `v₂(p−1) ≥ 20`
> = MAXIMAL by its own admissibility (`p ≡ 1 mod 2^20`) — the prize sits in the deepest forcing class
> automatically..."

The result, `Proxigap/Domain/PREDICTIONS.md` ("Status appends (post-R77 — the threshold gap
attacked)"):
> "**The pre-registered `v₂(p−1)` hypothesis is REFUTED by its own discriminator.**
> `corr(sat, v₂(p−1)) = −0.0855 / +0.1886` against `corr(sat, log₂p) = +0.7517 / +0.7174`, and the
> magnitude effect **survives at fixed `v₂`** (`+0.8615` within the `v₂ = 4` class alone). Where a
> `v₂` signal is visible at all it runs **backwards**... **Consequence: the prize's admissibility
> (`v₂(p−1) ≥ 20`) does not hand it the bit**, and the wavelet-span mechanism hunt is not launched."
>
> "**THE GAP IS NOW A SCALING LAW**... At fixed `(q,t) = (3,4)`: measured threshold `p = 97, 257, 1409`
> at `n = 16, 32, 64`, fitting **`p ≈ n²/3`** (`log₂p = 2log₂n − 1.65`, ±0.25 bits); provable
> threshold `20, 40, 80` bits, i.e. **`log₂p ∝ n`**. **The truth is polynomial in `n` and every
> theorem we own is exponential in it**"
Provenance tag: **[MEAS]** throughout (correlation/scaling measurements). Status: **REFUTED**
(the hypothesis as pre-registered), superseded by the R79 reparametrization below.

**R79 (task #133) — matched-γ threshold sweep.** Section header, `ROUTES.md:18496`:
> "## R79 (task #133) — the matched-γ sweep: the LEVER SURVIVES, reattributed — the literal sweep is
> degenerate (collisions vanish at `q ≥ t`), but the reparametrization reveals the forcing threshold
> is controlled by **`1/γ = n/q`, not `n`** (matched-γ points agree to `0.2` bits across an
> `n`-doubling) and is **FLAT in occupancy `t`** (plateaus), so `log₂p_thr ≈ 3.16·log₂(1/γ)` is
> polynomial in `1/γ` while the provable bound is exponential in it, putting the prize **~232 bits
> inside the forced phase** — the R82 construction is **LICENSED** (2026-07-30)"

Full result, `PREDICTIONS.md`:
> "**R77's lever SURVIVES at prize-`γ`, reattributed from `n` to `1/γ = n/q` — and this gates the R82
> construction POSITIVE.**... the law is `log₂p_thr ≈ 3.16·log₂(1/γ)` (polynomial in `1/γ`) against a
> provable bound linear in `1/γ` in bits. Extrapolated to the prize's `1/γ = 256`:
> `log₂p_thr ≈ 24` vs the prize's `256` and the provable `5629` — **~232 bits inside the forced
> phase.**"
> "The residual gap, honestly... **Prediction: at `1/γ = 32, 64`... the law `log₂p_thr ≈
> 3.16·log₂(1/γ)` holds.** Status: **OPEN** — the next cheap extension..."
Provenance: **[MEAS]**. Status: **OPEN** (`2/2` matched pairs so far, per the same section).

**R84 (task #138) — near-flip counting theorem.** Section header, `ROUTES.md:18869`:
> "## R84 (task #138) — the near-flip counting theorem **[STUB, in progress]**: proving
> `#{near-flip band-killers} ≤ poly(n)·p^{−c}` — the crux is WHY the effective exponent collapses
> from the naive `q` to the measured `α ≈ 2` (2026-07-30)"

Target statement, `PREDICTIONS.md`:
> "The target for the whole bit, precisely posed. Prove `#{near-flip band-killers} ≤ poly(n)·p^{−c}`
> for some `c > 0`... Measured: the count decays as `poly(n)·p^{−α}` with `α ≈ 2`... Status:
> **OPEN** — this is the closest live route to the bit..."

Correction, `PREDICTIONS.md` ("Status appends (post-R84...)"):
> "**R82's `α ≈ 2` is REFUTED; the correct exponent is `α ≈ q`.** Clean audit: `α = 0.97, 1.75, 3.28,
> 3.02` at `q = 1..4`... **Prediction: `α(q)/q → 1` at every cell**. Status: **OPEN**, confirmed
> `q = 1..4`."
> "**R82's reduction is DEMOTED and its optimism WALKED BACK.**... the counting theorem needed is the
> SECOND moment (concentration), which is mode 12 — the program's central wall — not a fresh
> first-moment result."
> "...the honest status of the bit is: **still behind mode 12.**"
Provenance: **[MEAS]** (the exponent measurements), theorem itself **[OPEN, no proof]**. Status:
**OPEN**, with R82's specific exponent-2 claim **REFUTED** and corrected to `α≈q`.

---

## Target 2 — Coprime rows

**#69 / `rowEnergy_coprime` — machine-checked theorem.** `Proxigap/Domain/NormBound.lean:816-823`,
tag `[THM]` (Lean, compiled):
```lean
/-- **THE `2t` VALUE AT EVERY COPRIME ROW.**  `rowEnergy_one` generalized off the
diagonal — and no further, which is the point. -/
theorem rowEnergy_coprime {n r t : ℕ} (hn : 0 < n) (hcop : Nat.Coprime r n)
    {A B : Finset ℕ} (hA : A ⊆ range n) (hB : B ⊆ range n) (hdisj : Disjoint A B)
    (hcA : A.card = t) (hcB : B.card = t) :
    rowEnergy n r A B = 2 * (t : ℤ) := ...
```
Same file, expository comment directly above (line 749):
> "Every row `r` with `gcd(r,n) = 1` has *exactly* row 1's energy, because `i ↦ r·i mod n` is then a
> bijection of `range n`... **This buys zero bits.** Row 1 is itself a coprime row, so
> `rowEnergy_coprime` adds no information the row-1 estimate did not already have; it says the
> coprime rows are *all* as good as row 1, not that any of them is better."
Also `DEEP.md` (general-`r` bound, tag stated inline): "**[THEOREM for coprime rows; bound in
general]** `rowEnergy r = 2t` exactly for `gcd(r,n) = 1`, and the bound is `gcd(r,n)·2t` in general:
`m_r ∝ 2^{v₂(r)}`." And: "2048 of the 4096 band rows are ODD, hence `gcd(r,n) = 1`, hence
`rowEnergy = 2t` EXACTLY — `NormBound.rowEnergy_one` holds verbatim at all of them." Status:
**banked, THM (machine-checked)**, but explicitly priced at **zero bits of value** for closing the
prize gap.

**R36 (task #68) — the 2048 coprime rows re-basing question.** Section header, `ROUTES.md:7516`:
> "## R36 (task #68) — the dyadic-row requirement is REAL: `v₂` is a Galois invariant, and the
> re-basing was worth at most 6 bits against a 9.494-bit wall (2026-07-29)"

Verdict block (`ROUTES.md`, "R36.0 The verdict in four lines"):
> "(A) v₂(r) is a GALOIS INVARIANT ⟹ coprime rows CANNOT reach dyadic rows
> (B) rowEnergy depends on r ONLY via gcd(r,n) = 2^{v₂(r)} — the SAME orbit invariant ⟹ no
>     representative of an orbit is cheaper than any other; the 2048 coprime rows are all exactly
>     row 1, and no better
> (C) mode-12 arithmetic ⟹ the re-basing was worth ≤ 6.000 bits against a 9.494-bit wall at orbit 0
> (D) what IS free ⟹ hsize/hmult restrict from 4096 rows to 13"

Key theorem quoted inline (**[THM]**, "verified exhaustively at `n = 128`"):
> "**`[THM]` The Galois orbits of the nonzero row indices are EXACTLY the `v₂`-level sets.**... **The
> 2048 coprime rows all lie in orbit `0`.** No sequence of Galois twists reaches orbit `12` from
> them. **The re-basing is not hard; it is impossible.**"

Numeric table (**[EXACT]**, the mode-12 deficit by orbit), `ROUTES.md` R36.4:
```
orbit k | gcd(r,n) | # band rows | achievable @ worst t | deficit
0       | 1        | 2048        | 10.4943               | 9.4943
1       | 2        | 1024        | 10.9943               | 9.9943
...
12      | 4096     | 1           | 16.4943               | 15.4943
```
> "**THE ANSWER TO "does the exact `rowEnergy = 2t` buy real bits?" — NO, it buys ZERO.**... **And the
> re-basing could not have closed the gap even if (A) were false.** It would remove `6.000` bits of a
> `15.494`-bit gap and leave **`9.4943` bits standing**... **Failure mode 12, fourth instance: the
> question was worth at most 6 bits against a wall of 9.494.**"
Status: **CLOSED / banked negative** — re-basing proved impossible (A), and even hypothetically
worthless (B, C).

**#70/#71 — 13 dyadic rows audit.** `ROUTES.md:33358-33361` (later cross-reference):
> "THE 13 DYADIC ROWS ARE ONE MARKER PER ACCESSIBLE LAYER: `q = 4096 = 2^12`, the rows `r = 2^l` for
> `l = 0..12` number 13... so the banked `4096 → 13` reduction (**#70/#71**) says the stack is rigid
> iff its THIRTEEN LAYER MARKERS are."
The reduction's Lean name and content, `NormBound.lean` / `ROUTES.md`:
> "`dyadic_energy_audit_implies_orbit_rigid` ⟺ `max_{l ≤ 12} rowEnergy(f, 2^l) < 2.0000`"
Provenance: **[THM]** (the reduction 4096→13 rows is machine-checked); the audit itself (whether the
max is actually `<2`) is **OPEN** — "The audit is **finite but not currently dischargeable**: this is
the honest restatement of `hsize`, not a route around it."

---

## Target 3 — Sporadic fibres / sporadic sector

**O1 probe (fibre census, non-coset configurations).** `ROUTES.md:376` (R5 sequencing section):
> "**(O1)** non-coset PTE-4096 configurations in `μ_{2^20}` over a 256-bit field: disjoint `A, B`,
> `|A| = |B| ≥ 4097`, `p_r(A) = p_r(B)` for `r ≤ 4096`, `A` not a union of `μ_8192`-cosets. Char-0
> rigidity does NOT transfer (the norm argument needs `p > 2^{10485760}`, and an exotic mod-p triple
> exists at n = 88 in-repo). Cheapest decisive probe: exhaustive fibre census at `n = 32, q = 7,
> p = 97` (28M subsets, predicted max fibre 3...)."
Margin measurement, `ROUTES.md` R5 §C2, tag **[NUM]**:
> "the entire non-crystalline region below `t ≈ 119 066` is annealed-dead by 910 000+ bits — against
> the 184.5-bit structural deficit the *family* would need. O1's cheapest region is not merely
> unresolved, it is 5 000× further from feasibility than the target it would serve."
Status: **OPEN** ("R5 is resolved (no-go in class); its residue is the O1 probe"). I did **not**
find a literal "task #15" tag attached to this item, nor a distinct "sporadics-as-completion-rules
probe (#58)" — **NOT FOUND** under those exact tags anywhere in `notes/` or `Proxigap/Domain/`
(checked both directly and via whole-repo grep).

**R102 (task #165) — exact 2-type catalogue, now a THEOREM.** Section header, `ROUTES.md:23350`:
> "## R102 (task #165) — the exact 2-type catalogue is a **THEOREM**, not a measurement: at `D = 2`
> the full-wreath type count is **`≤ 2` for every `n = 2^v` and every valid `p`**, the **excluded
> third key is exactly R89's `σ`-anti-fixed sector** (`B = A + n/2`, `harith`'s extremal class,
> killed by the band's only row being **odd**), and `#161`'s "constant 2" is therefore a **CEILING
> PLUS SATURATION** — it drops to `1` and to `0` at `n = 8, 16` (2026-07-30)"

The theorem itself, **[THM]**:
> "**`[THM]` The catalogue is a theorem.** At `n = 2^v`, `q = 1` (so `D = 2`), `t = 2`, for **every**
> valid prime `p`: the full-wreath type count of syndrome-matching not-both-full-block pairs is
> **`≤ 2`**, and the only possible keys are `ALIGNED/ALIGNED` and `ALIGNED/STRADDLING`."
Precursor measurement it supersedes (**#137/#161**), `ROUTES.md`:
> "the `#137` sampled result is CONSTANT 2 on the matched cell... The exhaustive `#161` verification
> is still running; if it returns something other than a constant, the item is worth re-opening..."
Scope fence, explicitly stated to prevent misapplication (**[EXACT]**, `ROUTES.md` line ~26484):
> "TYPE CEILING ROW: WRONG, AND IT IS A SCOPE ERROR. R102's ceiling is `n = 2^v, q = 1` (hence
> `D = 2`), `t = 2`... **THE TYPE CEILING SAVES NOTHING AT THE PRIZE** and the row must read
> 'inapplicable at the prize instance'." (The prize is `q = 4096, t = 520192, D = 8192`.)

**#167 — q=2 third-type test.** `ROUTES.md` (R104 section, "Item 1d"), tag **[CONF]**:
> "`#167` CONFIRMS THE SAME DELICACY FROM THE OTHER SIDE, AND A PRE-REGISTERED TEST FIRED. R102's
> PREDICTIONS entry registered: 'at q ≥ 2 the sigma-exclusion weakens rather than disappears...a
> `q = 2` census should show a third type appearing.'... `#167` ran it: at `q = 2` the exclusion
> **BREAKS**, type counts **`4 / 331 / 155`** against `q = 1`'s exact `2`, with the `t = 2` design
> degenerate at `q = 2`. **THE TEST FIRED AS PREDICTED and R102's mechanism is confirmed.**"
Status: **CONFIRMED** (the prediction that R102's `≤2` ceiling is cell-specific, not general).

**R177 (odd sector at the prize) — mentioned by coordinator without an explicit task number.**
Section header, `ROUTES.md:38066`:
> "## R177 (what the odd sector hides at the prize) — the torsor naming banks, the multiplicative
> tomography returns SPREAD against a matched null, and the window-cut check answers EXACTLY THE
> CUT — maximally: **not one of 16,024 sporadic pairs vanishes on any odd row outside the window**,
> against a null in which ~7% do..."
Status at time of writing: measured, "not proved" (explicit in the entry). **Superseded/corrected**
by a later block — see Target 4 below (R184).

**#46 — the Frenkel(-line/knee) puzzle.** I could not locate a literal `## ... #46` registration
header; the item is referenced repeatedly as a resolved open question. Resolution, `ROUTES.md`
("R35.8 ADDENDUM C"), tag stated inline:
> "**The headline: the Frenkel-line location is R13's `A < 1`, exactly — and "`q = t−1`" is FALSIFIED
> by a cell already in the corpus.**"
And in the taxonomy table (`ROUTES.md` ~line 9111): "`KILLED` — Frenkel/A<1 as defect confinement (A
is an annealed count)." I did **not** find the coordinator's exact phrase "Frenkel-collapse puzzle";
the banked name is "the Frenkel line / Frenkel knee / Frenkel puzzle," and it is separately referenced
via task tag `#46` for a related "`q=t−1`" collision-counting sub-question (`ROUTES.md` line 29746):
> "Measured exactly — counting pairs of `t`-sets whose monic polynomials differ only in the constant
> term — the answer is clean and negative. At every cell and every large enough prime, **the
> surviving collisions are exactly the block pairs**... the stable count is exactly `C(n/t, 2)`."
Status: **KILLED / resolved-negative** (Frenkel-as-defect-confinement); the `q=t-1` sub-puzzle:
**resolved, no asymmetry found**.

**#58 — sporadics-as-completion-rules probe.** **NOT FOUND.** Searched `notes/` and
`Proxigap/Domain/*.md` for `#58`, "completion rule(s)", and "sporadics as completion" — no match.

---

## Target 4 — Unique-decoding conflict elements

**R142 — superposition round.** I could not find a literal "R142/#209" pairing or the phrase
"conflicts-as-superposition"; **#209 is NOT FOUND anywhere in the repository** (checked `notes/` and
`Proxigap/Domain/` directly, zero hits). The R142 section that topically matches ("conflicts" is not
in its own title), `ROUTES.md:33266`:
> "## R142 (superposition and layers, typed) — **the theorem candidate survives a serious challenge
> and comes out stronger.** No banked object is a non-diagonal observable on `ℋ`... so superposition
> **is gauge on the static base**. The one real threat — **the fold is base and moves configurations**
> — resolves... a many-to-one map has no unitary lift, and its Stinespring dilation **is the banked
> Landauer erasure**, so the fold is not a counterexample but **the model's own decoherence channel**.
> The layer reading is a **pure renaming** and banks (2026-08-03)"
Status: **banked** (as stated by the file, physics-layer content — flagged by the file itself
elsewhere as not load-bearing on `harith`/the prize).

**R184 / "the walls" / "exactly-the-cut" — NOT tagged #258 anywhere found.** Searched the whole repo
for `#258`: **zero hits.** Section header, `ROUTES.md:38380` region:
> "## R184 (exactly-the-cut: the walls, the lever, equidistribution) — **the brief's central object
> dissolves under its own section 1**: the valuation identity is verified by exact integer
> arithmetic, and it shows `R159 ⟹ R177(c)` — the `0/16,024` is a **corollary**, not "char-0-strength
> rigidity with no visible mechanism", ... What survives is smaller and real: **the in-window odd
> row's vanishing is FIRST-ORDER**... Block pairs have `N_0 = 0` **exactly** (591/591)... (2026-08-04)"
Tag: **[EXACT][MEAS]** (verified by exact integer arithmetic per the item text). Also appended
directly onto R177 as a correction block (`ROUTES.md:38338`):
> "## R177 — CORRECTION BLOCK (appended by R184, 2026-08-04; the original entry stands unaltered) —
> the window-cut zero is **FORCED by R159's valuation**, so its mechanism is tighter than R177 stated
> and its status is a **corollary**, not an anomaly"
> "NET: THE MEASUREMENT IS UNCHANGED AND THE STATUS IS DEMOTED. R177(c) is a COROLLARY of R159 in a
> second coordinate system, not an independent zero and not an unexplained rigidity... ITS ~7% NULL
> COMPARISON IS VOID..."

The three named walls, source note `notes/exactly_the_cut_walls_lever.md` §2 (this is the file R184
adjudicates, per its own header: `"For R184" is the spec`):
> "WALL 1 (R111, symmetry): no-surplus is evidence AGAINST any hidden extra invariance on the
> sporadic sector... The wall is corroborated, not weakened."
> "WALL 3 (R126, no-index): the vanishing locus is CONSTANT across all sporadics (= the window,
> exactly). A constant invariant discriminates nothing — consistent with no-index..."
> "WALL 2 (R124, second-moment) NON-CONFLATION, mandatory: exactly-the-cut is a LOCUS statement..., not
> a COUNT statement... It carries no concentration content and no FPRAS-inversion risk."
R184's own verdict on the three walls (`ROUTES.md`, R184 header line): "Wall 3's reading
**strengthens** (locus-constancy is now provable), Wall 1's **weakens** (not independent evidence),
Wall 2's non-conflation holds." Status: **R184 is the current, most-recent (2026-08-04) statement**;
it explicitly demotes R177's original framing but does not delete it ("append-only... R177's entry
and its measurement stand exactly as written").

**#137 / #161 — critical-pair / cluster-testing counts.** Already quoted under Target 3 (R102/#165):
`#137` = a sampled "wreath-conjugacy TYPE count" builder task returning constant 2 on a matched cell;
`#161` = the exhaustive verification of the same count. Both are **superseded** by R102/#165's
theorem, which shows the "constant 2" was a **cell-specific ceiling** (`n=2^v, q=1, t=2` only), not
general — confirmed broken at `q=2` by `#167`.

---

## Target 5 — Information-theoretic bound up to the last rung

**R14/#47 — the 179.7-bit concentration/margin statement.** Section header, `ROUTES.md:3849`:
> "## R14 — the concentration statement: all four angles priced, and locality is degenerate"
Numbers (**[EXACT]** for the block term, **[MEAS]** for the sporadic mean), `ROUTES.md` R13.5/R12.6:
```text
        block (exact, R12.2)      C(127,63) = 2^123.171
        sporadic, anchored, mean            = 2^−56.492
        MEAN-LEVEL MARGIN                   = 179.66 bits
```
> "So the 4.83-bit total budget of R12.0 is *entirely* consumed by the block term, which is exact and
> not an estimate; the **sporadic** term has 179.7 bits of headroom at the mean... **show that no
> single `m̄`-set anchors more than `2^{179.7}` times the mean sporadic count.**"
This figure is cross-referenced elsewhere with the exact tag the coordinator used, `ROUTES.md`
line 53141 ("R283" section): "the shape R14/**#47**'s 179.7-bit statement already banks." Status:
this is a **mean-level (not worst-case) margin** — explicitly the open target, not a closed bound:
R14.2 shows the natural concentration inequalities (McDiarmid, self-bounding/Talagrand) **fail** to
convert it to a worst-case bound:
> "**The concentration step is pure loss.**... McDiarmid contributes nothing and costs 17.7 [bits]."
The section's own verdict line: "**Verdict: all four angles fail**, three of them for one reason —
`Λ_sp` is a sum of indicators of support `2t* ≈ n/2`, so local and global control are the SAME
quantity up to a factor of 2." Status: **OPEN / not a closed information-theoretic bound**; it is a
priced target with the concentration-inequality approaches to it explicitly refuted.

**R111 (task #173) — compression-budget round.** Section header, `ROUTES.md:26443`:
> "## R111 (task #173) — the compression-budget frame **dies at tests 3 and 4**, and test 4 is
> refuted **by the banked claim the frame cites**: R98 sourced that the literature never performs the
> split **even where it is fully effective**, so our `f(n)=1` position buys effectivity **of the
> product**, not decomposition of it. What survives is a **corrected compressor ledger** with two
> rows wrong (2026-07-30)"
Status: **the frame is REFUTED**; what survives (test 1 restatement, test 2's corrected ledger) is
explicitly **not banked** as a new information-theoretic result: "The closing claim is therefore
**not banked**; the corrected ledger is."

**#155 — MILE.GAS.INDEX.** Section header, `ROUTES.md:22225`:
> "## §155 (provenance mini-round, curator sweep 2) — the knife-edge attribution resolves into **two
> different objects**, `MILE.GAS.INDEX` **is** the annealed count, the `ε_mca` triple is internally
> consistent, and one banked figure **fails to reproduce** (2026-07-30)"
Identity, tag **[EXACT]**:
> "**`[EXACT]` `MILE.GAS.INDEX` states verbatim `G = C(n,a)C(n−a,a)/(2·p^w)`.** That is R13's annealed
> first moment `E[N] = C(n,t)C(n−t,t)p^{−q}` with `(a,w) ↦ (t,q)`, and **the only difference is the
> `1/2`**... They are the same object..."
Also flagged: "Note `MILE.GAS.INDEX` already carries its own correction (the uniform-syndrome null it
rests on is refuted by `NEG.PTE.UNIFORM.NULL`)". Status: **identified as a duplicate name for the
already-banked annealed first moment**, itself resting on a **refuted** null model.

**No banked statement titled "information-theoretic ceiling at rung u" or valid up to the top rung**
was found beyond the above three (R14/#47, R111/#173, #155/MILE.GAS.INDEX) and the annealed/Elias
first-moment formula `E[N] = C(n,t)C(n−t,t)p^{−q}` (R13, quoted above and in Target 6) which is the
per-cell annealed value the other three all reduce to or price against.

---

## Target 6 — Field-constraint ledger

**Admissibility `p ≡ 1 mod n`, `v₂(p−1) ≥ 20`.** Already quoted in Target 1 (R77 pre-registration,
`DEEP.md`): "the prize prime has `v₂(p−1) ≥ 20` = MAXIMAL by its own admissibility (`p ≡ 1 mod
2^20`)" — and R77's own measurement (Target 1) found this **does not by itself hand the prize a bit**
(the `v₂` correlation with the forcing threshold is negative/backwards, `log₂p` dominates).

**Crossover `q ≈ 2^{u/2+1}`.** Found in the *current* (2026-08-10) authoritative spec,
`notes/SPEC_the_code_crystal.md` §9, tagged **`[R]` — RETRACTED**:
> "**[R]** The char-`0` staircase count as a benchmark below `q ≈ 2^{u/2+1}` (the pigeonhole term
> `C(u,ρu+1)/q` dominates there). Correct at the prize; wrong at every computationally reachable
> scale."
This is listed explicitly so it is **not re-derived**. I found no other occurrence of this exact
formula in `Proxigap/Domain/`.

**Adversarial primes / mod-p Lam–Leung accidents.** `notes/SCAN_per_prime_multiplier.md` (a prior
scanner-authored, read-only, uncommitted-at-time-of-writing note — flagged by its own text as at risk
of being lost, see its §0) is the fullest banked treatment found:
> "the mod-p Lam-Leung is NOT a coinage but **arXiv:math/9605216 BY LAM AND LEUNG THEMSELVES**...
> whose **Theorem 1.1** gives the char-0 weight set as `N p_1 + ... + N p_r`, whose **Theorem 1.3**
> says `W_p(m)` contains all integers `≥ d+1` for `d = (p^k−1)/m`, and whose **Theorem 2.6** is the
> one clean case (`m = l^a` with `Φ_m` IRREDUCIBLE mod p gives `W_p(m) = N p + N l`)"
> (attributed to ledger row `THE.MARKER.ROW.COORDINATE.IS.INFORMATION.NEUTRAL...`, tag **MEASURED**)

Worked example at `n=64` (the scanner's own exact computation, cross-checked against a banked ledger
row, tags **[MEAS]/[EXACT]**):
> "**Lam–Leung tells us these relations cannot exist in char 0 and does not tell us which primes admit
> them mod p.** That last question is answered by the norm ledger... `α ≠ 0` in `Z[ζ_64]`, so the
> relation holds mod p **iff the prime above p divides α**, i.e. `p | N(α)`... distinct `|Norm|`
> values over the weight-3 family: 24... primes ≡ 1 mod 64 dividing some weight-3 norm, ≤ 16384:
> `[193, 257, 449, 641, 7937, 14657, 15809]` — identical to the direct mod-p search."
> "So the multiplier primes are **not a density-zero mystery — they are the prime factors of a fixed
> finite list of 24 integers, computable in advance, independent of p.**"
Cross-referenced banked ledger row it matches, quoted inline (tag **MEASURED**):
> "`THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS.LEDGER.EXHAUSTION.BUT.THE.CUTOFF.
> IS.VACUOUS.AT.THE.PRIZE`: 'the sporadic norms are a FIXED FINITE list of NONZERO integers;
> therefore for admissible p above every prime factor of that list, `N(p) = 0` NECESSARILY, for every
> p, tested or not.'"
And the banked identification of the exceptional-prime set itself (ledger rows quoted in the same
scanner note, tag **MEASURED**):
> "`N8.P7937`: 'p=7937 leads N_8(0) by 4.7x over the runner-up... **The exceptionality survives
> changing m from 3 to 8**'"
> "`THE.EXCEPTIONAL.SET.DENSIFIES.WITH.N.NOT.THINS.AND.THE.MINIMAL.VECTOR.STOPS.GENERATING.THE.
> IDEAL.AT.N64`: 'at n = 64 the squared minimum takes THREE values, 3, 4 and 5, and **lambda^2 = 3
> HOLDS EXACTLY AT THE THREE PRIMES WHERE THE MINIMAL VECTOR GENERATES Λ_1** (7937, 14657, 15809),
> 3/3 and 46/46 the other way'"
Status: **banked, MEASURED**, both the Lam–Leung sourcing and the finite-norm-ledger mechanism; the
note's own §0 flags that its two predecessor scan files were **never committed and are lost**, and
recommends committing promptly (unclear from the current repo state whether this note itself was ever
committed under this exact path — it exists in the working tree now).

---

## What I could NOT find (stated plainly, not guessed)

- Task numbers **#15**, **#58**, **#209**, **#258** — zero hits anywhere in `notes/` or
  `Proxigap/Domain/`, checked directly by literal string search.
- A standalone definition of "clean prime" vs "dirty prime" as a named binary classification —
  not found; the closest banked concept is the `v₂(p−1)`/`log₂p` forcing-threshold scaling law (R77,
  R79) and the "clean-prime audit table" (task #64, OPEN, script pending).
- The coordinator's exact phrase "Frenkel-collapse puzzle" — not found verbatim; banked name is
  "Frenkel line / Frenkel knee / Frenkel puzzle" (`FRENKEL.KNEE.JOIN.NOT.RATIO`), status KILLED as a
  defect-confinement candidate, resolved (no `t`-asymmetry) as a `q=t−1` collision count.
- The coordinator's exact phrase "conflicts-as-superposition" — not found verbatim; the topically
  closest item is R142 ("superposition and layers, typed"), quoted above under Target 4.
- A statement anywhere titled "information-theoretic ceiling at rung u" valid up to the top/last
  rung, beyond the three items retrieved under Target 5 (R14/#47's 179.7-bit *mean-level* margin —
  explicitly not a worst-case bound; R111/#173, refuted as a frame; #155/MILE.GAS.INDEX, a duplicate
  name for the already-banked annealed first moment).

## Banner-retraction check (as requested)

No top-of-file retraction banner was found in `Proxigap/Domain/README.md`, `HANDOFF.md`, `PREDICTIONS.md`,
`DEEP.md`, or `ROUTES.md` declaring this whole track superseded by the `notes/ORCH_the_product_pin.md`
chain. The one explicit, dated, in-place retraction/status-demotion I found affecting an item close to
this ledger's scope is `PREDICTIONS.md`'s own top entry:
> "A1. **Anchored classification exactness.** `Λ_max = C(B−1, ⌊t/D⌋) + 1`... STATUS UPDATE
> (2026-08-04, R187 appendix): **REFUTED, AND THE ROW WAS STALE FOR THE WHOLE INTERVAL.**"
— an earlier closed-form `Λ_max` formula on this same object, refuted and repaired to `C(B,⌊t/D⌋)`
(then itself later measured 7/10 exact, 3/10 above prediction, per the same entry). I did not check
this formula's relationship to the new product-pin/spread chain — flagged here only because it is a
formula-refutation of the same general shape (a closed-form `Λ` count later found wrong), on the
coordinator's instruction to flag anything that looks already-contradicted-but-not-yet-patched. No
adjudication is offered.
