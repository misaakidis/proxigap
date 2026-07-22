# RESEARCH METHODOLOGY

*2026-07-22. How this work was actually conducted. The method is the reason a wildly
generative, interdisciplinary exploration produced a NARROW, DEFENSIBLE contribution rather
than a pile of plausible-sounding overclaims. Reusable; candidate paper appendix.*

## 0. The one-sentence method
Generate freely across the whole of mathematics and physics; then run every idea through an
adversarial VERIFICATION MILL that tags it, checks it at source, and RETRACTS it if it fails
— treating the dictionary of analogies as a HYPOTHESIS GENERATOR, never as a result.

## 1. The core loop: GENERATE -> VERIFY -> TAG -> CORRECT
1. GENERATE: creative interdisciplinary brainstorming (crystallography, information theory,
   number theory, cryptography, condensed matter, optics, complexity). Human supplies
   creative prompts and named targets; the orchestrator does HIGH-LEVEL synthesis and
   direction-finding, and spawns depth on demand.
2. VERIFY: every substantive claim is checked — at SOURCE (primary literature), by
   COMPUTATION (python validators, machine-checked chains), or by ADVERSARIAL agents told to
   REFUTE it. Nothing enters the corpus as fact on plausibility alone.
3. TAG: every statement carries an epistemic label (sec 3). Untagged prose is not allowed
   near the paper.
4. CORRECT: when verification kills a claim, the RETRACTION is written as a first-class
   output (sec 6), so the error cannot silently persist or recur.

## 2. Multi-agent orchestration
- OPUS SUBAGENTS for depth (read papers, run experiments, derive), reused to retain context;
  the orchestrator stays at altitude and delegates.
- WORKFLOWS for structured fan-out: GENERATE (N lenses in parallel) -> SYNTHESIZE (merge/
  dedup/rank) -> JUDGE (independent adversarial skeptics: NOVELTY/prior-art, GROUNDING,
  TRACTABILITY) -> DELIVER (a written, tagged, ranked note). The judges are prompted to be
  RUTHLESS and are separate agents from the generators (no self-grading).
- Pattern for a claimed connection: spawn independent SKEPTICS each told to refute; keep the
  claim only if it survives majority refutation and at-source checks.

## 3. The epistemic tagging system (the discipline's core)
Every claim is one of: [THM] (proved), [MEASURED]/[COMPUTED] (numeric, machine-checked),
[VERIFIED source] (confirmed against primary literature), [GROUNDED] (rests on a corpus
theorem/measurement), [ANALOGY] (a real structural parallel, no mechanism claimed),
[HEURISTIC] (suggestive, no support yet), [PLAUSIBLE-NOVEL] (candidate, prior-art pending),
[OPEN] (unresolved), [MISNOMER]/[REFUTED]/[DEAD-END] (retracted). The tag travels with the
claim into every note and into the paper's scoping.

## 4. The admissibility rule (analogy vs contribution)
A vivid analogy is admissible ONLY as pedagogy/framing unless a theorem or measurement stands
under it. The physical/crystal/optical dictionary is CONNECTIVE TISSUE, never the result. The
paper's CONTRIBUTION is kept strictly to the algebraic soundness mathematics; everything
physical is fenced to an Appendix analogy ledger (tagged) or a sequel.

## 5. The PUN GUARD (the most productive single rule)
Do NOT transfer a fact between two things that share only a WORD. A shared name (e.g.
"symmetry", "crystal", "tensor", "hologram", "2^k-fold", "period-doubling") is not a shared
mechanism. Each use is named separately; a claim that rides the coincidence of vocabulary is
a PUN, not a theorem. Most retractions (sec 6) were caught by this rule.

## 6. Corrections as first-class outputs (the retraction ledger)
When a claim fails, write a dated CORRECTION note stating what was wrong, WHY (usually a pun
or an analog!=exact confusion), and the true statement. Retractions this session (see
HANDOFF sec 4 + CORRECTION_only_math_certifies.md): supersolid, photorefractive-keeper,
only-math-certifies (2^k pun), time-crystal misnomer, instant-LLM, "graphene processor",
recursion-regenerates-certainty. Each retraction SHARPENED a real boundary. The retractions
are part of the honest record, not hidden.

## 7. Dead-end handling
Impossibilities/closed channels are recorded as NEUTRAL STRUCTURAL LEMMAS (facts about the
object), never as a "ways we failed" catalogue. In the paper they live in an appendix as
structural lemmas.

## 8. Scope discipline (contribution / framing / sequel)
Continuously re-anchor: what is the actual contribution vs beautiful framing vs sequel? A
periodic re-anchoring pass (notes/what_do_we_contribute.md) prevented the framing from
inflating into a claimed result. Prior-art checks (search, at source) decide whether a
framing is novel; if the ingredient-maps already exist, we claim only the COMPOSITION, and
only if verified.

## 9. Tooling discipline
- Commit + push every deliverable incrementally (restart-safety: containers here restart
  every ~1-2h and kill long jobs). Long computations write incremental JSON and resume.
- One authoritative TERMINOLOGY policy (paper_terminology_policy.md), amended, binding;
  naming decisions are the human's.
- A HANDOFF note + this methodology so the work survives context loss.

## 10. Division of labor (human + orchestrator + agents)
- HUMAN: creative direction, naming, scope calls, the "is this really ours?" checks.
- ORCHESTRATOR: high-level synthesis, direction-finding, spawning/coordinating agents,
  writing the honest ledger, resisting its own overclaims (and being corrected when it
  fails to).
- AGENTS (Opus): depth — read/compute/derive/refute — each returning a tagged, sourced,
  front-loaded verdict.
The human's skeptical prompts ("people have used this crystal — what do WE contribute?",
"is that a pun?") were the highest-value verification signal; the method institutionalizes
that skepticism as standing adversarial agents.

## The result of the method
A months-scale interdisciplinary exploration compressed into one campaign, yielding: a narrow
defensible mathematical contribution (proximity-gap bounds past Johnson + C1 + two artifacts),
a handful of EXACT cross-field bridges, a fully tagged analogy ledger, an explicit retraction
ledger, and a clean paper-vs-sequel scope — with every claim carrying its epistemic status.
