# AUDIT — is `THE_COMPLETE_CHAIN.md` a complete chain?

*2026-09-11. Read-only. No new mathematics; every claim below is a quotation, a line number, or a
statement about what the documents do and do not say. Prompted by a direct question ("the complete
chain — is it sufficient and necessary?") and by the discovery, while answering it, that the
document has not been reconciled with an audit written the day after it.*

**One-line answer.** Its *necessary* half is genuinely necessary and is the repository's strongest
structural asset. Its *sufficient* half is **not two hypotheses but at least four**, and the missing
one is the one its own successor document says is the real blocker. `THE_COMPLETE_CHAIN.md` is
**one day stale** and should not be read as the operative chain without this note beside it.

---

## (a) What the document claims

`THE_COMPLETE_CHAIN.md:3–6`:

> "*The Proximity Prize … as one theorem with two hypotheses. … every step either proved in this
> repository (with its section) or isolated as one of **exactly two open inputs**. … Written
> **2026-09-07**, after NS1003 §§29–35.*"

The two are `(K1)` (the `\barℚ` keystone: `e_j(T) ≠ 0` for fold-injective `T`, every `j`) and
`(K2)` (the modular keystone: `\#(L ∩ [−2,2]^h) ≤ ε^{−1}`), stated at `:104–112`.

## (b) The necessary half — sound, and worth restating

`(E0)` (`:32`, NS1001 §6, `[P]`) is an **equality**, not a bound:

> `ε_{\mathrm{mca}}(𝒞,\ 1−ρ−a/n) \;=\; \max_ℓ |\mathrm{Cert}_a(ℓ)|/|𝔽|`

There is no lossy step: no `\sqrt{}` loss as in [GCXK25], no union bound. Hence the prize **is** the
census of one linear form on the pierced family, two-sided by construction, and `(S)` (which `T`
pierce) together with `(C)` (how many distinct certificates) are necessary — not as a route but as a
restatement. `(C)` over `\barℚ` is **proved** in closed form (`:88–102`, Lam–Leung), and the attack
half is unconditional over `\barℚ` at all four rates. Nothing in this note touches any of that.

## (c) The restriction, in the document's own sentence

`THE_COMPLETE_CHAIN.md:52`:

> "By O026 §§116(e), 117(d), **for a cyclotomic line `X^mE_D`** at rung `a`, `T` pierces `ℓ ⟺ E_{T⊎D}`
> has `a−1` consecutive vanishing coefficients."

Every later step of §2 consumes that gap normal form. The document nowhere states what happens for a
line that is not of this shape, and §6's status table (`:515–530`) does not list the question.

## (d) Its successor already answered the question — one day later

`notes/AUDIT_THEPROOF_GENERAL_LINE_20260908.md` (2026-09-08, banked as NS1003 §75) audits
`THE_PROOF.md` **and** `THE_COMPLETE_CHAIN.md §§0–4` explicitly (`:4`). At `:63–66`:

> "The current chain sits at the same place: `THE_COMPLETE_CHAIN.md:53–55` derives the gap form only
> '**for a cyclotomic line `X^mE_D` at rung `a`**', with the gap at an arbitrary offset `g` … —
> which is *why* it needs `(K1)` at every `j`."

Two consequences, both of which change the chain's shape.

**1. The general-line bridge is a separate obligation, and it is not `(K1)`.** Audit `:168–180`:

> "**The statement needed** is *not* `(K1)`; it is B129(b)/B130's extremality clause: '**no
> codim-`(a−1)` linear section of the locator variety carries more admissible configurations than
> the coordinate one**' … and that is **retracted, on measurement**."

Verified at source. `CHAIN.md:2257–2261` states the clause; `CHAIN.md:2277–2281` retracts it with
explicit counterexamples — "`(16,4,4)`: winners at spreads `2` and `6` with count `9 >` the spread-`4`
count; `(32,25,3)`: winner spread `2`, count `65`", with the diagnosis "R526's evidence compared the
coordinate section against **random** sections, not other **structured** ones". Both failing points
are far from the deployed regime (`a/n = 0.25, 0.09` vs `4·10^{−3}`), so the deployed claim is
**unsupported, not falsified**. The surviving options are stated identically in `CHAIN.md:2284–2288`
and `THE_PROOF.md:410–414`: **(A)** extremality with the deployed regime as an explicit hypothesis
(`a/n → 0` + Lucas alignment), or **(B)** a **section-free** uniform bound — "how many configurations
can satisfy `a−1` independent conditions at all, regardless of which coordinates express them".
`THE_PROOF.md:405–417` is open item 3 and calls (B) "the right target". Neither is proved anywhere.

**2. Why `(K1)` is needed at *every* `j`, and at unbounded conductor.** The cyclotomic line places the
gap at an arbitrary offset `g`, so every coefficient index is in play. Audit `:207–211`: the current
chain "needs it at **unbounded** conductor (because it allows the gap anywhere), while THE_PROOF's
descent is claimed to bound the conductor to `256`." Statements of the form "`(K1)` at conductor
`≤ 256`" belong to THE_PROOF's descent, **not** to `THE_COMPLETE_CHAIN`'s.

## (e) Three internal inconsistencies

| where | says the open list is | count |
|---|---|---|
| `:3–6` headline | `(K1)`, `(K2)` | **2** |
| `:497` | "`(K1)`, `s' ≠ 1`, propagation" | **3**, and a *different* three |
| `:515–530` §6 table | `(K1)`, `(K2)`, propagation "untouched"; first branch "reduced to `s' ≠ 1`" | **3–4** |

None of the three includes the general-line residue of (d).

Separately, `:495–497` asserts "the named prime drops out of the safety half". **NS1003 §76 retracted
that** (`[X]`, 2026-09-08): the reduction of the free strata to base `e_1`-TIVs is derived for the
coordinate-section lines only, so §72's bound closes the named-prime residue on the structured family,
not on general lines. The sentence stands unmarked in `THE_COMPLETE_CHAIN.md`.

## (f) Verdict

| | |
|---|---|
| **Necessary** | `(E0)` ⟹ `(S)` + `(C)`. Exact, no slack. `(C)` over `\barℚ` proved. Sound. |
| **Sufficient** | `(K1)` + `(K2)` + propagation + `s' ≠ 1` + **the general-line bridge** ((A) or (B) of (d)). Four or five, not two. |
| **`(K1)` necessary?** | For the cyclotomic-line case, yes — it is the base of the fold descent (`L ↦ ⌊L/2⌋` grinds a gap of `a−1` down to length `1`, and a gap of length `1` is `e_j = 0`). For the prize, no: a section-free bound in the sense of (B) would not need it. |

**What this does not do.** It does not weaken `(E0)`, `(C)`, the attack half, `(O1)`, block rigidity's
affine branch, or anything banked in NS1003 §§29–126. It relocates one obligation and corrects a
count. **The prize is not proved.**

## (g) Recommended repairs (not performed here)

1. `THE_COMPLETE_CHAIN.md`: mark the headline as scoped to cyclotomic lines; add the general-line
   bridge to §6's table as an open input; mark `:495–497`'s named-prime sentence `[X]` per §76;
   reconcile the three open lists into one.
2. `PRIZE_GRAPH.md` §2: its ASCII graph still prints "(O1) … OPEN" while the file's own header and
   §4 say CLOSED (2026-09-05, ℤ-form).
3. `HANDOFF.md` is 2026-08-13 and predates the (O1)–(O6) scoreboard entirely.

All three misled a reader in the session that produced this note.
