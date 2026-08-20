# PROPOSAL — normalizing the `object` field

*Filed by the curator, 2026-07-30, task #153 duty 3. **Proposal only. No claim has been edited
and no registry entry added.** Nothing here executes until the orchestrator signs off, and
Stage 2 additionally needs the reasoner's sign-off row by row.*

---

## 0. Why this is worth doing

`SCHEMA.md` §3 calls the object registry *"the single highest-value axis in this corpus, because
its central difficulty is that one object has many faces and the faces are not all equivalent in
the same way."* Two generated views are keyed on `object` and nothing else:

- `views/ATLAS.md` — one table per object, rows are formulations, links typed `=` / `≡` / `≅` / `~`
- the `object_forms` MCP tool — *"all formulations of one object, flagging how many are mere LENSES"*

Both do their job only when two claims about the same thing carry the **same string**. The
LENS-counting discipline in §7.1 (*"five lenses on one theorem is one result; five components is
five results"*) is enforced entirely by that string matching.

It has drifted. The registry declares **8** objects; the 393 claims use **25 distinct
`object` values plus 2 nulls**.

---

## 1. The audit

### 1a. Registered and used — 200 claims (51%)

| object | claims |
|---|---|
| `Lambda_max` | 125 |
| `Exc` | 41 |
| `T` | 10 |
| `h_max` | 9 |
| `C` | 7 |
| `v_2` | 3 |
| `R_3` | 3 |
| `f` | 2 |

### 1b. De facto objects, never registered — 174 claims (44%)

These are real, stable, repeatedly-used object names. They behave exactly like registered objects
in every respect except that they have **no registry page, no gloss, and no LENS note**.

| value | claims | what it is |
|---|---|---|
| `delta_star` | 77 | the prize radius / occupancy-1 threshold — **the largest single object in the ledger** |
| `harith` | 30 | the conjecture itself; the object every recent round targets |
| `crystal` | 21 | the coset-union / code-crystal family |
| `prize` | 21 | the concrete 2^20 / 2^256 instance |
| `RigidPair` | 9 | the rigidity relation on PTE pairs |
| `eps_mca` | 7 | the MCA error parameter |
| `programme` | 5 | meta-claims about the research programme |
| `mca_error` | 4 | the MCA error quantity |

`delta_star` and `harith` together are **107 claims, 27% of the ledger, with no atlas page**.

### 1c. Sentence-valued singletons — 15 claims

Fifteen claims carry an English sentence in `object`. Every one of them is a `.THM`-style
formalization record whose author, reasonably, wanted to say what the theorem is about — but
`object` is a **registry key**, and `form` is the field designed to hold *"WHICH formulation of
that object this is"*.

The failure mode is silent and total: a sentence-valued key produces a one-row atlas section that
can never collide with another formulation, so the LENS/COMPONENT distinction the field exists to
draw **cannot fire on any of these 15 claims**.

<details>
<summary>The fifteen, with the claim that carries each</summary>

| current `object` value | claim |
|---|---|
| clock-shift pair on a finite-dimensional module over a field with a primitive n-th root, together with a factorization n = d*b | `STABILIZER.CRYSTAL.THM` |
| the row energy E(f, r) of a PTE pair difference on range n, as a function of the row index r | `ROWENERGY.COPRIME.THM` |
| the hypothesis quantifier of R15's orbit-rigidity criterion at n = 2^(v+1) and band width q | `RIGIDITY15.DYADIC.TIGHTENING.THM` |
| the composition of the archimedean row-energy criterion with R15's dyadically-tightened orbit-rigidity criterion | `DYADIC.ENERGY.AUDIT.THM` |
| the four modules of Proxigap/univ/ and their integration into the repository build | `UNIV.REVIEW.VERDICT` |
| the per-row exponent M in Multiplicity15.orbit_rigid_of_norm_lt_split, at band width q and dyadic row 2^l | `MULTIPLICITY15.DYADICMULT.THM` |
| the exponent of p dividing sepRes at a dyadic row, and the composed per-row audit criterion | `DYADIC.BAND.COUNT.THM` |
| supports of a function on ZMod N and of its discrete Fourier transform | `UNCERTAINTY.EQUALITY.THM` |
| the radial filtration of the fold network on functions on mu_n | `FOLDNETWORK.FILTRATION.THM` |
| the fold's action on the characters of mu_n and the invariant r/n | `ANGULAR.MOMENTUM.THM` |
| the degenerate-branch equator sum S_B = 2^B / C(B, B/2) at B = 128 | `SLIVER.RATIONAL.THM` |
| the degenerate-branch equator sum S_B = 2^B / C(B, B/2) as B grows | `SLIVER.WALLIS.LIMIT.THM` |
| the anchored ceiling chain from Anchored.card_fibre_le_choose_pred to RigidityBridge, and the prize margin | `A1.REPAIR.SPINE.AUDIT` |
| the S/T modular relations on C^n and the metaplectic anomaly scalar | `ST.MODULAR.CORRECTED.TAU` |
| the general (G, R, H) code crystal as a Lean type, with mu_n as an instance | `CODECRYSTAL.GRH.AXIOMATIZATION.THM` |

</details>

Note the two `SLIVER.*` rows: they carry **near-identical sentences differing only in "at B = 128"
versus "as B grows"**. Those two claims are about one object at two scales — precisely a
`SPECIALISATION` relation in §7.1's vocabulary — and the current encoding makes them look like two
unrelated objects.

### 1d. Short off-registry singletons — 2 claims

- `mcaBadFrac` (`MCA.IS.LINE.LIST.CHALLENGE`) — plausibly the same object family as `eps_mca` / `mca_error`
- `fold` (`FRI.FOLDING.IS.FOLDGAMMA.STRUCTURE.CHECKED.SOUNDNESS.IS.PROXIMITY.GAP`)

### 1e. Missing — 2 claims

`CENSUS.LAPTOP.PARTIAL.V567` and `BULK.ZERO.LOCUS.THM` carry no `object` at all.

---

## 2. Proposed remedy, in three stages of increasing judgment

### Stage 1 — register the eight de facto objects. *Mechanical; zero claim edits.*

Add registry entries for `delta_star`, `harith`, `crystal`, `prize`, `RigidPair`, `eps_mca`,
`programme`, `mca_error`, each with a `gloss` and the `note` field the existing eight use for
LENS warnings. **No claim is touched**; 174 claims gain an atlas page purely by the registry
catching up with usage.

This is the whole of the mechanical win: it moves atlas coverage from 51% to 95% and makes
`object_forms("harith")` and `object_forms("delta_star")` work for the first time.

**Risk: essentially none.** It records what the ledger already does.

**Prerequisite before writing the glosses:** `eps_mca` / `mca_error` / `mcaBadFrac` should be
checked for whether they are three names for one quantity or three genuinely different ones. If
they are one, this is a §4 terminology collision and belongs in `collisions`, not three registry
entries. That check is a content call and is **not** proposed as mechanical.

### Stage 2 — move the 15 sentences from `object` into `form`. *Needs reasoner sign-off, row by row.*

For each of the 15: pick the registered object it is really about, put that in `object`, and move
the existing sentence into `form` unchanged (or merge it with the `form` already present).

The `retarget` MCP tool exists for exactly this and will re-lint.

**Why this needs the reasoner and not the curator:** choosing which registered object a theorem is
*about* is a content judgment, and getting it wrong is worse than the status quo — a mis-keyed
claim pollutes another object's atlas page, whereas a sentence-keyed claim merely sits alone.
I have deliberately **not** drafted the mapping, because a curator-drafted mapping tends to get
approved wholesale.

The two `SLIVER.*` rows should be handled together, with an explicit `form_kind: SPECIALISATION`
on the `B = 128` one.

### Stage 3 — the two null-object claims, and a collisions pass. *Defer.*

Assign objects to `CENSUS.LAPTOP.PARTIAL.V567` and `BULK.ZERO.LOCUS.THM`, and re-run the §4
collision audit once Stage 1 has made the object set explicit. `collisions` currently has entries;
whether the newly-registered names introduce more is only checkable after Stage 1.

---

## 3. What this proposal explicitly does NOT recommend

- **Do not** rename any existing registered object. `Lambda_max`, `Exc` etc. are cited throughout
  the prose corpus and renaming them breaks citations for no gain.
- **Do not** collapse `prize` into `delta_star` or `harith` into `Lambda_max` on the theory that
  they are "the same thing". They are related by claims, and that relation belongs in **edges**,
  which are typed and linted, not in the object key, which is not.
- **Do not** enforce the registry with a lint rule yet. A lint rule that rejects off-registry
  objects would, today, fail 193 claims. Add it only after Stage 2, and even then as a warning
  first.

---

## Appendix — edge-density census (2026-07-30, same sweep)

Reported here because it is the same hygiene axis and the coordinator asked for it.

Of 393 claims, **214 are fully isolated** (no outgoing edges, no incoming edges). Breaking that
down changes how alarming it is:

| category | count | verdict |
|---|---|---|
| `REFUTED` claims | 21 | **isolated by design.** `SCHEMA.md` §2: refuted claims are removed from the atlas and spine entirely and survive only in the negative ledger. Correct as-is. |
| `.lean` homes (formalization records) | 35 | mostly should link to the domain claim they formalize; a real gap, low urgency |
| round-omnibus claims in `ROUTES.md` | 31 | the systemic gap — round claims are banked without edges. R89/R90/R91/R93/R94 and R85/R86 were linked in this sweep; R2, R6, R7, R8, R10, R11, R12, R15, R17, R18, R21, R22, R23, R26, R27, R28, R29, R30, R31, R38, R50, R72, R75, R78, R81, R82 remain |
| note-level claims | ~127 | long tail; most are genuinely local findings |

The four isolated `OPEN` claims (`KKH.C7.CEILING.TARGET`, `BACKUP.STATISTICAL.PRIME.TRANSFER`,
`BACKUP.TENSOR.EIGENCONFIG`, `DEEP.BIRTHDAY.PREFACTOR`) and two isolated `EMP` claims
(`NEG.G3.RESIDUAL`, `MILE.GAS.INDEX`) matter most, because `views/FRONTIER.md` is the "what is open
right now" view and an unlinked open obligation is invisible in the proof tree. They were **not**
linked in this sweep because each needs a content judgment.

One specific item for the reasoner, found while sweeping and **not acted on**: `MILE.GAS.INDEX`
banks a gas index `G = C(n,a)C(n-a,a) / (2 p^w)`, while `SPORADIC.COLLAPSE.IS.CAPACITY` (R13) banks
an annealed count `A = C(n,t)C(n-t,t) p^{-q}`. These look like **the same functional in different
notation** (`a`↔`t`, `w`↔`q`, plus a factor 2). If they are, that is a LENS pair that should be
linked or superseded, and `MILE.GAS.INDEX`'s `EMP` flag may be resolvable. If they are not, the
factor 2 is worth a sentence somewhere. Curator judgment stops here.

---

## Postscript — executed, and two lessons worth carrying

*Appended 2026-07-30 after Stages 1 and 2 were executed. Stage 1: six objects registered
(`delta_star`, `harith`, `crystal`, `prize`, `RigidPair`, `programme`), then `fold` and `eps_mca`.
Stage 2: all 15 rows retargeted, two of them only after a re-ruling. Coverage went 51% glossed
→ 100%, registry 8 → 16, off-registry values 19 → 0.*

**Lesson 1 — the registry is not the values in use.** The Stage-2 ruling asserted that `fold` was
"already in the registry". It was not: it was an off-registry singleton, and the assertion came from
reading `ledger.json`'s *object values* rather than its `objects` map. Those two sets were 19 values
apart at the time. **Any sweep that reasons about "which objects exist" must read `data["objects"]`,
never `Counter(c["object"] for c in claims)`** — the whole defect this document was written about is
precisely that the two had diverged. Recorded by the reasoner in ROUTES.md R97.2 and adopted here as
a standing check.

**Lesson 2 — object assignment is where letter-puns hide.** Two of the 15 rows were first assigned to
`f` because the *symbol* `f` appeared in them — in one case a generic function in `E(f,r)`, in the
other a variable name in "a function on `ZMod N`" — while the registered `f` is the residue degree
`ord_n(p)`. The corpus has an explicit discipline against this failure mode (R81, R88(d), R90 item 6,
R91 item 5a) and it still fired inside a careful row-by-row ruling. Both were caught by checking what
the *existing rows on that object* were about (`TYPE.F` and `T3.DELINEATION`, both residue-degree
claims) rather than by reading the mapping.

The general form: **before retargeting a claim onto an object, read that object's current rows.** If
the new row would not sit comfortably beside them, the match is on a name, not on a thing. The
cheaper error is always to hold — a sentence-keyed claim sits alone and harms nothing, a mis-keyed
claim pollutes a page other work depends on. Holding was the right call both times, and the reasoner
re-ruled both rows to `RigidPair` and `crystal` respectively.

**Lesson 3 — reader-facing changes must reach `statement`.** `ATLAS.md` renders `statement`, `form`
and `form_kind`; it does not render `note`. A fence lift, a status change or a retraction recorded
only in `note` is invisible in the view people actually read. This was caught once already, on the
overlap-ultrametricity claim, which was still displaying "PENDING ADJUDICATION" after R90 had ruled.
