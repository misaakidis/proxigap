# JUDGE VERDICT — `transformations_survey.md` (Track C: information-transformations survey)

*2026-07-23, adversarial judge (separate agent, not the author). Charge: attack in both
directions — overclaim hunt AND overcorrection hunt — plus ranking audit. At-source verification
done this session against ethereum.org/EIP-7594, eprint 2024/248, 2026/1055, 2026/1367 (abstract
HTML reachable; PDFs 403 behind Cloudflare, as the note disclosed), Springer/ACM Prony listings,
and the corpus notes it leans on. Tags per `RESEARCH_METHODOLOGY.md` §3.*

---

## VERDICT: **SOUND-WITH-CORRECTIONS**

The spine of the note is correct and well-verified: the **deployed-DAS negative** (KZG binding is
algebraic, reconstruction is below-unique-decoding MDS erasure, past-Johnson machinery irrelevant)
is accurate and is the note's highest-value content; the **pun kills** (regenerating codes,
Freivalds/PIT) are sound and not too fast; **Prony = syndrome decoding of the dual RS code** is
verified; the **streaming near-miss** verdict (seed-robustness is a different axis) is essentially
right. The tag-audit target `crystalware_network_coding.md` **exists and substantiates** what the
note cites. I independently re-verified the two load-bearing abstracts (2026/1055, 2026/1367)
**verbatim** — the note's quotations are honest.

**One MAJOR correction is required**, and it lands on the note's *single real positive*: the note
repeatedly attributes **past-Johnson** `Λ_max` spending to 2026/1055, but 2026/1055 reaches only
**beyond unique decoding up to the Johnson radius** (its MCA analysis is proven only to Johnson —
as the note's own §2 and the SoK's "MCA-past-capacity disproved" both say). The corpus's
distinctive past-**Johnson** covered-strip result is therefore the *next* frontier, not the
resource the cited deployed-track work already consumes. The note does not collapse — the
conditional bridge survives — but the positive is currently **overstated as realized** when it is
**conditional/frontier**. Four MINOR items round it out. None is fatal.

---

## FINDINGS

### 1. [MAJOR] Regime conflation: "beyond unique decoding" (2026/1055) ≠ "past Johnson" (the corpus's `Λ_max`). The note's one positive is overstated as already-realized.

This is the load-bearing finding. The note's single real positive (row #1; §1.2 "The positive";
the bridge box; tag-ledger line 5) asserts:

> "`Λ_max` on `μ_n` **past Johnson** is the **exact resource** that FRI-DAS-beyond-unique-decoding
> (2026/1055) **spends** to shrink commitments"
> "In that regime the resource consumed is **exactly the worst-case list size on `μ_n` past
> Johnson**."

At source, **2026/1055 does not operate past the Johnson radius.** Its abstract (re-verified
verbatim this session):

> "…extends the results of FRIDA **beyond the unique decoding radius**… we define a variant of the
> opening-consistency property… **opening-consistency with assign**… does not depend on the unique
> decoding radius… under **mutual correlated agreement**, the batched FRI protocol satisfies
> opening-consistency with assign. This… is enabled by a recent analysis of FRI by Garreta,
> Mohnblatt and Wagner (ePrint 2025/1993)."

"Beyond the **unique-decoding** radius" and "under **MCA**" place 2026/1055 in the interval
**(unique-decoding radius, Johnson radius]** — the *classical* list-decoding regime, where the list
is polynomially bounded **by the Johnson bound itself**, and where MCA is *proven*. It is **not**
past the Johnson radius. Two independent confirmations, both already in the note's own evidence:

- **The note's §2** states WHIR "runs with proximity parameters **up to the Johnson list-decoding
  bound**" and "carries an **MCA conjecture for the beyond-Johnson regime**." So the note knows MCA
  is proven only to Johnson and beyond-Johnson is conjectural — yet §1 spends past-Johnson `Λ_max`
  on an MCA-based (hence Johnson-bounded) protocol. **§1 contradicts §2.**
- **The SoK 2026/1367** (re-verified verbatim): "the **mutual-correlated-agreement conjecture**
  behind the newest schemes, **disproved over large fields in late 2025**. Soundness up to the
  Johnson bound is unaffected." So the generic past-Johnson MCA route is *dead over large fields* —
  which is the opposite of "the resource 2026/1055 spends"; 2026/1055 survives *precisely because it
  stays at/under Johnson.*

The corpus's distinctive contribution is the **covered strip `(γ*, γ_J)`** where it proves
`Λ_max = Λ₀` **past the Johnson radius** (`it_lens_for_fri_starks.md` §2; `THE_FORMULA.md`; the
strip is `γ < γ_J`, i.e. `δ` beyond the Johnson radius). That regime is **not** what 2026/1055
consumes. 2026/1055 consumes the **up-to-Johnson list size**, which is *classical* (Johnson /
Guruswami–Sudan) and adds nothing new to price.

**Why it matters (not cosmetic).** The gap between "past unique decoding" and "past Johnson" is
exactly the gap between "classical, already covered by the Johnson bound" and "the corpus's novel
arithmetic." By naming the corpus's *novel* past-Johnson `Λ_max` as the resource a *cited, deployed-
track* paper already spends, the note claims its contribution is load-bearing for existing work when
it is load-bearing only for a **hypothetical future** FRI-DAS that pushes past Johnson. That future
system is not 2026/1055, and — per the SoK — the generic (large-field MCA) route there is disproved,
which is the *strongest possible motivation* for the corpus's smooth-`μ_n` arithmetic salvage but is
a **different, unbuilt** target.

**Exact fix.** Recast the positive as **conditional/frontier**, and correct the regime:

- Row #1 "what we ADD": *"`Λ_max` on `μ_n` past the **Johnson** radius is the resource a FRI-DAS
  pushed **past Johnson** would spend. 2026/1055 reaches **beyond unique decoding up to Johnson**
  (MCA-proven); the corpus's past-Johnson strip is the **next** frontier, not what 2026/1055 already
  consumes."*
- §1.2: replace "In that regime the resource consumed is exactly the worst-case list size on `μ_n`
  past Johnson" with: *"2026/1055 spends the classical **up-to-Johnson** list size (Johnson-bounded).
  Pushing the radius **past Johnson** — the corpus's covered strip — is a further step; and since the
  SoK (2026/1367) reports the generic large-field MCA route past capacity was disproved in late 2025,
  a smooth-`μ_n` **arithmetic** past-Johnson bound is exactly what such a step would require. That is
  the corpus's contribution as a **future** DAS input, not a cost of any current scheme."*
- Bridge box + tag-ledger line 5: same softening ("would spend", "next frontier"), and drop
  "**exact** resource … **spends**".

Turned around, this *strengthens* the note: the SoK disproof is a citation the note should be
*using* to motivate the arithmetic route, not one that quietly undercuts a "2026/1055 spends it"
framing. Severity MAJOR (not FATAL): the structural conditional ("past-Johnson FRI-DAS ⟹ spends
`Λ_max`") is true and the frontier is live (Deep-FRIDA, FRIVail chase smaller commitments); only the
"already realized by the cited work" framing is wrong.

### 2. [MINOR] §1.1 KZG bullet "there is **no 'distance to the code' question at all**" overstates — DAS sampling/reconstruction soundness *does* rest on the code's (MDS) distance.

The KZG-binding bullet is right that there is **no list / proximity object** (the committed object
is a polynomial by construction). But it phrases this as "no code-distance object at all," which is
too strong: **DAS sampling soundness and reconstruction both rest on the erasure code's MDS
distance** — the reason "any ≥50% of cells reconstruct" and the reason a sampler that hits random
cells rejects unavailable data is the code's *distance/rate* (a unique-decoding / erasure fact). The
note's *reconstruction* bullet correctly says "MDS erasure interpolation," so the note already knows
this; only the *binding* bullet's absolute phrasing is loose. **Fix:** change "no 'distance to the
code' question at all" → "**no list / proximity object** (the MDS *distance* still underlies
sampling and reconstruction — it is a unique-decoding/erasure fact, never a list one)." Keeps the
negative intact, removes the overreach. (I checked the sampling-soundness argument itself, per the
charge: for KZG it is a counting/union bound over the available fraction plus binding — **no
proximity-gap or list component anywhere.** The note's negative is correct; only the "no distance at
all" wording needs tightening.)

### 3. [MINOR] Prony §3.2 / row #3 "spark/coherence theory **never provides it**" — the above-threshold "for-all ambiguity count" *is* the RS list-decoding list size, which is extensively studied; only its **smooth-domain past-Johnson value** is the corpus's.

Narrowly, "spark/coherence never provides the above-threshold count" is **true** (spark = the
uniqueness threshold; coherence = a stability radius; neither counts solutions above threshold). No
overclaim there. But the note frames `Λ_max` = "the number of `≤w'`-sparse explanations sharing the
same `2w` power sums" as a quantity the literature lacks — and via the note's *own* identity (Prony =
syndrome decoding of the dual RS code), that count **is** the number of RS codewords in a Hamming
ball = the **RS list-decoding list size**, an object studied for decades (Johnson, Guruswami–Sudan,
and the corpus's own past-Johnson work). The body already concedes this ("the *object* … is
standard-adjacent; the *smooth-domain worst-case bound* is ours") and flags prior art [OPEN] — good.
The risk is only that the **summary table's** confident "never provides it" reads as "no prior art
for the count." **Fix (honesty-preserving, not a kill):** in row #3 and §3.2, state plainly that the
above-threshold count *is* the RS list size (well-studied); spark/coherence simply are not the tools
that give it; the corpus's contribution is the **smooth-`μ_n` past-Johnson VALUE** `Λ_max = Λ₀`, not
the existence of the quantity. My own prior-art pass (list-Prony / sub-Nyquist ambiguity over `F_p`)
found the standard "Prony = dual-RS syndrome decoding" framing but **no** paper computing the
worst-case count on roots-of-unity past Johnson — so the note's [OPEN] tag is honestly placed; keep
it.

### 4. [MINOR] Robust-streaming §4 — the "sidesteps rather than answers" verdict is right, but it discards a genuine (tradeoff) bridge and slightly over-identifies our object with l0-sampling.

The core verdict is correct: Hardt–Woodruff / Ben-Eliezer robustness is **seed-recovery under an
adaptive adversary**, a different axis from our input-ambiguity count, and a seedless deterministic
map has nothing to learn. But two refinements are owed:

- **A real bridge was discarded.** A deterministic *for-all* sketch is not free — it costs the
  `2w`-measurement lower bound (the note's own "spark = `2w+1` rows" fact; the corpus's
  `k_max = ⌊W/w⌋` melting-curve law). That **deterministic-recovery lower bound is exactly the price
  randomized streaming pays randomization to avoid** (buying sublinear/for-each at the cost of the
  seed-attackable robustness Hardt–Woodruff exploits). So the link is not null: our map sits at the
  *"expensive but robust"* corner robust-streaming is trying **not** to pay for. "Sidesteps"
  undersells this. **Fix:** add one sentence naming the deterministic-recovery lower bound (`≥ 2w`
  for `w`-sparse for-all recovery) as the genuine tradeoff bridge — it also ties `§4` back to the
  corpus's `k_max` law.
- **Scope our object precisely.** Our syndrome is the **`s`-sparse-recovery inner primitive** of
  l0-sampling, not the whole l0-sampler — the sampler wraps it in **randomized level-subsampling**,
  and *that* randomized outer layer is what the adaptive adversary attacks. Saying "l0-sampling =
  our decoder" slightly overstates. This actually **reinforces** the "different adversary" verdict
  (the attacked randomness lives in a layer we don't have). **Fix:** "our decoder = the s-sparse
  *inner* primitive of l0-sampling; the randomized level-subsampling that carries the seed the
  adversary attacks is the outer layer, absent in our seedless map." Both refinements strengthen,
  not overturn, §4.

### 5. [MINOR] Provenance inflation in the verification disclaimer — the `crystalware_network_coding.md` backstop is itself abstract-level, not deep-PDF.

The header disclaimer says the deeper technical claims "inherit the corpus's prior **at-source**
reading (`crystalware_network_coding.md`, which verified 2024/248, 2026/1055, EIP-7594 at source)",
implying a deeper (PDF-level) provenance. But `crystalware_network_coding.md`'s own ledger reads
"[VERIFIED at source: **2026/1055 abstract**]" — it verified the same papers at **abstract** level.
So the backstop is abstract-deep, not PDF-deep; the note should not imply otherwise. **Substance is
fine** — I independently re-verified 2026/1055 and 2026/1367 **verbatim** this session (findings
above), so the claims hold — but the *provenance wording* should read "inherits crystalware's prior
**abstract-level** reading; PDFs remain 403 this session." Upgrade the two relevant tags to
**[VERIFIED source: abstract — independently re-confirmed 2026-07-23]**.

---

## WHAT SURVIVED THE ATTACK (credit where due)

- **Tag audit PASSES.** `crystalware_network_coding.md` exists (357 lines) and substantiates every
  claim the survey attributes to it (`E_w` linear / RLNC, `k_max=⌊W/w⌋`, FRIDA/PeerDAS split, the
  `Λ_max`/2026/1055 tie). No fabricated backstop.
- **Deployed-DAS negative — correct and high-value.** KZG binding is algebraic (no list/proximity
  object); reconstruction is below-unique-decoding MDS erasure; the sampling-soundness argument is a
  counting bound over the available fraction, **not** a proximity/list argument. The loudest possible
  overclaim ("our RS list work secures Ethereum DAS") is correctly killed. This is the note's best
  content.
- **Abstracts verbatim-verified.** 2026/1055 ("opening-consistency with assign", "does not depend on
  the unique decoding radius", "smaller commitments", "under mutual correlated agreement") and
  2026/1367 ("MCA conjecture … disproved over large fields in late 2025", "Johnson … unaffected …
  repricing is modest", "load-bearing and least-consistently-reported dimension") — the note's
  quotations are honest and exact.
- **Kills are sound, not too fast.** Regenerating codes (MDS + subpacketization + interference
  alignment; no `f=ord_n(p)` / smooth-domain / past-Johnson contact; repair is within unique
  decoding) and Freivalds/PIT (Schwartz–Zippel per-point = the extension-field channel-floor term the
  arithmetic machinery explicitly does not govern) are correctly fenced as puns. PoR/PDP correctly
  folded into #1's negative.
- **Prony = syndrome decoding of the dual RS code** — verified against multiple sources; the melting
  curve = the `2w`-power-sum unique-recovery threshold is a correct identification.

## RANKING AUDIT

The `(groundedness × stakes)` order (DAS > PC-family > Prony > streaming > network coding > kills)
is **internally consistent** with the note's findings. #1 remains defensible as top even after
Finding 1: the *negative* (deployed DAS) is genuinely high-stakes and high-value, and the *positive*,
though downgraded to conditional/frontier, is still the one place the machinery could bite in a
production-track system. No reordering required — but the row-#1 "what we ADD" cell must carry the
Finding-1 correction so the ranking is not read as endorsing a realized-today positive.

## ONE-LINE SEVERITY TALLY

1 MAJOR (regime conflation past-Johnson vs beyond-unique-decoding in the sole positive), 4 MINOR
(KZG "no distance at all" wording; Prony count = RS list size framing; robust-streaming discarded
tradeoff bridge + l0-sampling over-identification; provenance-level of the crystalware backstop). No
FATAL. Verdict **SOUND-WITH-CORRECTIONS** — fix Finding 1 before the positive is quoted anywhere.
