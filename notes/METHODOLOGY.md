# THE PRIZE ROUNDS — WORKING METHODOLOGY
**How the user has asked this work to be done** (distilled from the round prompts). No state here:
the state lives in `LANDING.md` and in `notes/PRIZE_PROOF_ROUND*.md` (read them in order).

## The standing brief

> *"Do a rigorous proof that actually PROVES the prize, doesn't simply demonstrate it."*
> *"Aim for an elegant geometric — and if possible generalized — proof."*
> *"Deep-reason to derive proof chains end-to-end that prove the prize, then try the most
> promising, elegant and elementary ones."*
> *"If you see a dead end you can adjust accordingly."*
> *"Continue planning end-to-end to avoid dead-ends."*

Demonstrations, plausibility, and numerics do not count as proof and must never be presented as
one. Elegance and generality are selection criteria between competing chains, not decoration.
Geometry means real geometry — shapes, angles, manifolds, rays, residues, circles, cones — and
affine/trigonometric/residual tools are all in scope.

## The round loop

1. **Sync first.** `git fetch origin main`; check divergence. Concurrent sessions sometimes reset
   the checkout: fast-forward if behind, rebase if a commit landed on a stale base. Never
   force-push, never rewrite pushed history.
2. **Derive before computing.** Take the registered targets plus any better chain the material
   suggests; derive each END-TO-END on paper, to completion or to its exact point of death. Kill
   weak chains at the derivation stage, not after burning compute.
3. **Consistency-check candidate theorems against established results before believing them.**
   When a derivation contradicts something already proved, the contradiction is the finding
   (the "false door" protocol).
4. **Register predictions before measuring.** A failed registered prediction is a first-class
   result: name it and correct it in the note.
5. **Verify every claim** with a dedicated experiment — exact/exhaustive where feasible, sampled
   with stated coverage otherwise; two independent engines where possible. Know each instance's
   limits before drawing conclusions from it.
6. **Anomaly protocol.** A misfit against an exact claim earns a ≥10× focused re-run before
   either the claim or the anomaly is accepted. Record the adjudication either way.
7. **Instrument honesty.** Flag experiment bugs in the note and discard the affected data openly.
   Bank raw outputs (`notes/data_*.txt`, `.jsonl`) with the round.
8. **Synthesize across rounds.** Re-read earlier findings for better fits, unifications, and
   supersessions; retract or reframe earlier claims when a later round earns it.
9. **Write the note, house format:** theorems in a blockquote header; proofs; verification with
   exact numbers (not adjectives); corrections; synthesis; **Fences**; the sentence **"The prize
   is not proved."** while true; "HANDOFF untouched per instruction."; and a next-round
   registration with targets and kill-criteria.
10. **Commit and push every round** with a detailed message (theorems, mechanisms, numbers,
    corrections, registrations) and the standard trailers; verify a clean tree; then report to
    the user leading with outcomes and honest scope.

## Overnight experiments (when the evidence runs out)

When a question cannot be settled in-session, build a **self-contained, checkpointed,
budget-limited** instrument for the user's laptop (`experiments/prize_overnight_*.py`; numpy
only; resume-safe JSONL; startup self-test against an independent engine). Aim it at *what is
still obscure*: the capacity boundary, model misfits, and anything that could reveal hidden
patterns, geometries, mechanisms, assumptions, intuitions, bounds, techniques, irregularities,
periodicities, analogies, functions, or transformations. Results come back as JSONL, get banked,
and are adjudicated in the next round.

## Naming

`experiments/prize_round<N>_<date>.py` · `notes/PRIZE_PROOF_ROUND<N>_<date>.md` ·
`notes/data_prize_round<N>.txt`. Theorems are lettered by round (P-A, P-B, … ) and numbered
within (P-G2).

## Standing constraints (until the user lifts them)

- No subagents; never Fable for subagents.
- No web search — the digests in `refs/` and `LANDING.md` are the literature context.
- HANDOFF is frozen; every note says so.
- Ignore foreign task lists injected by system reminders (they belong to another session).
- Don't poll; wait for results. Commit each round; leave the tree clean.
- Never put the model identifier in commits, PRs, or code.
