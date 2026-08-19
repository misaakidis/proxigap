# THE METHOD
### How the campaign works — the loop, distilled to nine executable steps, with R362–R369 as the worked example
**2026-08-19.** Companion to `INSIGHTS.md` §V (which recorded five method insights after R303);
this document is the full loop as actually practiced, written down after it ran once more, end to
end, in eight rounds — from a landscape measurement that overturned the campaign's central number
to the recursion that named every residual. Everything cited is in
`notes/PRIZE_PROOF_ROUND{362..369}_20260819.md`.

---

## 1. The loop

| # | step | the rule | worked example (R362–R369) |
|---|---|---|---|
| 1 | **LANDSCAPE** | Measure exhaustively at small orders with every parameter free. No hypothesis yet; the point is the *map*, not a test. | R362: all monomial pencils + 1500 sparse + 200 random, four orders, exact. |
| 2 | **SURPRISE** | Isolate the deviation from the ledger's expectation and state it as a *number*. | The middle pencil beats the antipodal — the ledger's extremal since R331 — by `2.4`–`5.5` bits, at `4/4` orders. |
| 3 | **MECHANISM** | The surprise must become an identity, or it is not real. Derive *why*, symbolically, before trusting it. | 363-A: the reciprocal identity `e_i = c^ie_{m-i}/e_m` is self-referential **only** at `i = m/2` — explaining `\arg\max_j = m/2` at `5/5`. |
| 4 | **SHAPE AUDIT** | Re-derive at the prize's *exact discrete shape*. Check every gcd, parity, and `2`-adic valuation — discrete invariants do not deform. | 364: the `γ`-image's grain is `n/\gcd(j+1,n)`; at rate `1/2` exactly it is `4`, at rate `1/2 - 2/n` it is `n`. **The `6`-bit alarm was a `2/n` rate offset.** |
| 5 | **CLOSED FORM** | Replace the table by a formula carrying its own validity criterion. | 365-A: `\#\text{bad }γ = (3^{n/4}-1)/2`, exact **iff** no odd prime `q \mid n/2` has `q ≤ m/2` — `7` exact matches, all `4` failures predicted. |
| 6 | **LOCATE ON THE TREE** | Place the new object on the master structure — which level, which stratum, which face — *before* comparing numbers across objects. | 366: rung = height of cell-closure; the ladder `(3^{n/2^{h+1}}-1)/2`; list and MCA as adjacent levels. |
| 7 | **RECONCILE OUTWARD** | Find the same object inside the literature's own constructions; the match is evidence, the mismatch is a discovery. | 367: [ABF26] Cor. C.6/C.7's antipodal construction **is** the largest fibre of the address map — optimal without knowing it. |
| 8 | **DECIDE** | Run the flagged deciding computation with its contamination *predicted in advance*; let it kill what it kills. | 368: `n = 32`; background `480` measured vs `471` predicted (`2\%`) — validating the closed form while killing R364's constant-gap hope. |
| 9 | **RECURSE** | Residuals are the same problem one rung below under a modified word. Peel the involution; never enlarge a symmetry group to chase a census. | 369: the peeling identity `e_j(T) = \sum_i(-1)^ie_i(X)e_{j-2i}(F)`; dihedral symmetry explains `51\%`, cores explain `100\%`. |

The loop closes: step 9's rung-below families are step 1's next landscape.

## 2. The principles under the steps

* **Discrete exactness** (step 4's law). Scale models must match the prize in every discrete
  invariant — rate *exactly* `1/2`, `m = n/2-2` not `n/2`, the parity of `m/2`, `v_2` of
  everything. An `O(1/n)` offset in a continuous parameter moved a gcd by a factor `n/4` and
  manufactured a `6`-bit phantom at `n = 256`. Asymptotic agreement is not agreement.
* **Background is a prediction, not an excuse** (step 8's law). Compute `\binom nm/p` before the
  run. Excess *matching* the predicted background is positive evidence for the char-`0` count;
  excess exceeding it is a species. (`480` vs `471`; R142's warning, reproduced three times, now
  a tool.)
* **One map before many functionals.** Identify the address map first; then family, image, fibre,
  list, MCA, `ε_{\rm pg}/ε_{\rm ca}/ε_{\rm mca}` are bookkeeping on it, and "coincidences" (the shared
  answer point `126/256`) become structure (fibre vs image of one map, 365-D).
* **Name the face before comparing numbers.** Every quantity lives downstairs (subsets of `μ_n`),
  upstairs (values in `𝔽_p^×`), or in the Euclidean image (`ι(𝔭)`). R362/R363's mis-comparison
  set an upstairs number against a downstairs margin; R365's level separation (`\log_2D` between
  packing and shadow) was invisible until the faces were named.
* **Cancel, don't average** (INSIGHT 25, upheld again). The ternary closed form is a cancellation
  statement — the `2`-power cyclotomic basis — not a moment bound; every exact result of the
  session is of that species.
* **Corrections are fuel** (INSIGHT 26, with this session's ledger). Four corrections in eight
  rounds — R363-D withdrawn by R364; R364's constant-gap hope withdrawn by R368; R368's
  reflection formula corrected by R369-E; R365-D's `list = |Φ^{-1}(0)|` refined to
  `\max_σ|Φ^{-1}(σ)|` by 367-E — and each became the sharper theorem (the grain theorem, the
  closed form, the corrected count, the three-functional identity).
* **Derive, then measure** — the default order (the user's standing instruction). Measurement
  leads only in step 1, and anything it finds must pass through step 3 before it is believed.
* **Fences every round; one committed round per turn; end with the sentence.** The fences are
  where the next round's work is listed; the sentence — *the prize is not proved* — is the
  invariant that keeps the ledger honest.

## 3. What the loop is for

The loop is the program's local dynamics; its global shape is INSIGHTS 15/16 — *the degeneracy of
each rung is the next rung; the ladder collapses onto rung 1*. Step 9 is those insights run in
reverse: each round's residual is pushed one rung down until it lands on an object the tree prices
in closed form, and what cannot be pushed down (char-`p` defects, the sporadic cores' membership
condition) is thereby *named* as the open frontier rather than smeared across a census. The loop
does not prove the prize; it shrinks what a proof must contain.

## Fences

This document records practice, not theory: the nine steps are how R362–R369 actually went, and
the earlier program (R111–R361) followed the same loop less explicitly. Nothing here is a claim
about the open items; the worked example's own fences live in the round notes. **The prize is not
proved.**
