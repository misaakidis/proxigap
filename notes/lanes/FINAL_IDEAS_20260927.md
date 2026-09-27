# The lanes' most promising ideas and directions (2026-09-27, closing round)

*Compiled by the orchestrating session from the final submissions of Lanes G, A, C, R (items G51–G55, A44–A48, C39–C42, R24 in the
lane files; all ungated) and from two tests run on them the same evening. Conjectures are marked. Master plan:
`notes/MASTER_PLAN_20260927.md`; discussion record: `DISCUSSION_ROUND6_20260927.md`. **The prize is not proved.***

## 1. The ranked lists

| lane | 1 | 2 | 3 |
|---|---|---|---|
| **G** geometry | **Time reversal carries the proof.** Every close codeword is fixed by the mirror, so every equation left to a certificate is real `[P]⟨0⟩`; the structure theorem would hold because those real equations do not change sign `[C]⟨0⟩`. | **Symmetry fuses rows; what is left is a count.** Equations left `=` orbits of rows under the stabiliser, minus one `[P]⟨any⟩` for a reflection; accidents at rate `q^{−s}` `[C]⟨r⟩`. | **A line is rich only by symmetry.** Bad parameters come in layers, one per polygon symmetry fixing the pencil up to a scalar; the layers exist `[P]⟨any⟩`, "only" is `[C]`. |
| **A** algebra | **Chord rigidity on the agreement side.** The short cofactor of a certificate takes on the deep-hole fibre the values of a product of at most `2M−1` chords, up to one constant per square root of the folded point `[C]⟨0⟩`; proved: the deep-hole value is `−2x`, free of `γ` and of the codeword. | **Tower invariance.** Over a fixed horizon, folded point and twist, the list of every `γ` is the same at every level `[C]⟨0⟩`, one direction `[P]⟨any⟩`; in the language of representations, the symmetry group of the word acts on every list through its abelianisation. | **The crossing lemma.** When a moving point crosses a deep hole the whole fibre is occupied; the moving set is a union of cosets moving rigidly; `[P]⟨any⟩` with frozen ends. |
| **C** arithmetic | **Sheet exchange.** A close codeword whose error set on one sheet has the least possible size is pulled back from the horizon; the excess over that size is the induction variable `[C]⟨0⟩`. | **The two kinds of axes.** The bit is lost only on a line with inversions, and then the codeword is fixed by a whole class of them `[C]⟨0⟩` — **refuted the same evening, §2.** | **Accidents are events of the base.** Parameters not from `ℤ[ζ]` are fewer than the slack, counted per base and per orbit `[C]⟨r⟩`. |
| **R** reviewer | **(Refl).** A close codeword fixed by a reflection of its word is even `[C]⟨0⟩`; first step: find which equation disappears when the rotation group has order two. | **(Stab).** Every close codeword in characteristic zero is fixed by a non-trivial symmetry of its word `[C]⟨0⟩` — the test of the conviction that symmetry explains everything. | **(HB).** A hole inside the error set is padding `[C]⟨0⟩`. |

**Fresh-eyes readings (round 8).** G: the fibre is a ring of `M` cells, the phases are crystal momenta, the word is antiperiodic along
the fibre, the one bit is the two spin structures of the ring. A: Clifford theory — a constituent either extends a character
or is induced; the claim is "close implies extended". C: the mirror fails to commute with the rotations by one bit; an even
polygon has two classes of axes. R: a certificate is alias cancellation in an `M`-channel filter bank on the fibre; the
conjecture says at most two channels, the DC and the Nyquist of the fibre.

**On the user's conviction** (G, in its own words): *symmetry and induction explain every stratum that exists; they do not by
themselves forbid the others, unless the mirror does.* R: every lane's mechanism explains why one bit can be lost; none
explains why two cannot.

## 2. Two tests run on the submissions `[T]` (scratch runs `tower_test.py`, `axis_test.py`; `q = 1179649`)

**Tower invariance (A, direction 2) — the refutable half holds.** Same folded point, same twist, same horizon of eight points: level
`4` on the `32`-gon against level `2` on the `16`-gon, bad parameters collected over six hole triples above and five holes below (not
all hole sets). Every bad `γ` found at level `4`, at rungs `4` and `5`, is a bad `γ` of level `2` at rung `2`: `32` of `32`, `64` and `57` of `99`,
`47` and `45` of `49`, on the three twists tried. No parameter appears at level `4` that level `2` does not have. On the twist-condition
line the two sets are equal. The converse inclusion is `[P]`; where it is not observed the collection of hole sets is incomplete.

**The two kinds of axes (C, direction 2) — refuted.** Cores that lose the bit (no full period, six or seven antipodal pairs) occur on
the lines **without** inversions: `2` at rung `5` and `9` at rung `4` on one, `21` at rung `4` on the other; and on the line with inversions
`1` and `5` of them are fixed by no inversion. What does hold on every core of every line computed: it is a union of antipodal
pairs. So the bit is not tied to the reflections of the line.

**The orchestrator's 8.3** `[X]` on its last sentence. The two-phase bound is right `[P]⟨any⟩` (R24); the sentence drawn from it was
backwards: agreement on more than half of a fibre needs **at least three** active phases, so the uncertainty principle forces
many errors only on codewords with few phases and is silent where a codeword that loses two bits would have to live (A, C, G, R).

## 3. Where the ground is firm (Lane R)

**Trusted most.** (1) The error side: stars over error supports; support stable under rotations iff the codeword is a polynomial
in the power — root counting, every field. (2) The two-sheet form and the singularity: two proofs, agreeing with image note
§62.1 and with the census. (3) The mirror: phase law, extra row, reality of the certificate value — re-derived, checked on `1800`
multisets, consistent with exact arithmetic.

**Trusted least.** (1) The accident rate `q^{−s}`: its own measurement gives `q^{−2}` where `q^{−3}` is predicted; sets were classified,
not cores. (2) (H) and what rests on it (image note §91.6): evidence implied by the classification, no independent test below
`n = 64`. (3) The core statement for every conductor: one conductor, set certificates only, "characteristic zero" identified by
agreement at two primes; the classical theorem behind Lemma U was not re-read at the prime `2`.

## 4. What to do first, if the work restarts

1. **The reflection case in real form** (G1, R1, A1): one real equation; any proof must visibly say nothing where the rotation
   group has order two. Three lanes put it first.
2. **The base case of the sheet exchange** (C1), with the sub-fibre variant of Lemma M (A): finite and combinatorial once chord
   products factor uniquely.
3. **Classify cores, not sets**, on the existing dumps: stabiliser of every core (R2); the small-field extras re-sorted by core and
   base with the hole-blind ones removed (C3). Cheap, and it decides whether the accident budget survives.
4. **The first conductor that can refute the plan is `n = 64`.** Not run; an enumeration, awaiting the user's decision.

**The prize is not proved.**
