# THE PICTURE PROOF: the whole prize in eight drawable scenes
**2026-08-14.** Instruction: aim for a geometry proof in *shapes* — angles, manifolds, rays,
residues, circles, inflated cones — drawable without math. Delivered: eight scenes, drawn in
`figures/picture_proof.svg` (generator `experiments/picture_proof_svg_20260814.py`), each one a
proved statement of this program or of the literature in LANDING — except the last, which **is**
the prize. The story reads in two minutes; the table at the end pins every shape to its theorem.
No web search this round; sources are LANDING.md and this repo's notes. HANDOFF untouched.

---

## The story, scene by scene

**Scene 1 — a circle that sings low notes.** Draw a circle with `n` beads on it: the smooth domain
is literally a circle, the beads its roots of unity. A codeword is a tune played on the beads that
uses **only the low notes** — the first `k` harmonics. Belonging to the code is *silence*: the top
of the spectrum is empty. And reading one note is **one walk around the circle** — a residue. So
membership, the most algebraic-looking thing in the problem, is a picture: walk the circle `s`
times, hear nothing, you are inside.
*(= smooth domain `ℒ = μ_n`; RS = degree `< k`; the dual criterion "first `s` weighted moments
vanish = `s` consecutive Fourier coefficients" of `BC_FROM_DEFINITIONS`; syndrome = residue.)*

**Scene 2 — forgiveness fans out flat blades.** The code is a thin bright band through an enormous
room. "Close to the code" does not inflate it into a round tube — it fans out **flat blades**, one
blade per pattern of forgiven positions, all hinged along the band. Each blade's thickness is the
code's share of the room *plus* the forgiven share. One room, two spenders — **that is the whole
reason rate and distance are inverse**: they eat the same dimensions from opposite ends.
*(= the arrangement `V_T = 𝒞 ⊕ Coord_T`, `dim = k+t`; the join identity; `ρ + δ* ≈ 1`.)*

**Scene 3 — a straying ray punctures each blade once.** The suspect object is a **ray** (the line
`f₁+γf₂`). Where it crosses a blade cleanly — a transversal puncture — that crossing is a bad
slope. But a ray that touches the same blade **twice** does not cross it: it *lies inside it*, and
lying inside is innocence (the pair is jointly explained). So each blade contributes at most one
puncture, and the whole prize is: **how many punctures can one ray collect?**
*(= the two-point principle, proved; MCA-badness = transversality.)*

**Scene 4 — angles keep the suspects apart.** Agreement between two words is a **cosine**: high
agreement = small angle. Below a certain radius, all candidate codewords hugging the ray would
have to sit at impossibly small mutual angles — and you cannot pack many nearly-parallel arrows in
one cone. That packing argument is the known safe shore, and it stops at a specific angle — the
**Johnson angle** — where the calculus reaches its own fixed point.
*(= the Johnson bound, literature [BCIKS20, BCHKS25]; the `a² = m₂n` fixed point of
`PRIZE_REFRAME`.)*

**Scene 5 — the worst ray is a pencil of rays.** Here is the exact shape of the most punishing
line, drawable on graph paper. Put one dot per forgiven spot; draw the **ray from the origin
through each dot**; the bad slopes *are* the slopes of those rays — nothing more. Count them: one
per dot, dots = forgiveness + 1. That is not an estimate; it is the entire answer in its regime,
and the drawing is the proof.
*(= Theorems I/II: bad slopes of a localized pair are the coordinate ratios `−u(x)/v(x)`, attained;
Theorem VII: cliques ≤ `t+1` up to capacity.)*

**Scene 6 — blades inflate; pairs go blind at half-way.** As forgiveness grows the blades thicken.
Take any **two** blades and look at what they span together: at first a thin wedge, still
informative. But at exactly **half the budget**, two blades together span the *entire room* — and
an argument that reasons about a pair of blades is then reasoning about "everything", i.e. about
nothing. Every pair-based tool this program built hit this same wall, and the wall is a shape: the
span saturating the room.
*(= the saturation barrier, `V_{T∪T'} = 𝔽^n` once `2δ > 1−ρ`, proved in `FLAT_LATTICE`; explains
the radius-doubling, the list-containment barrier and the `(1−ρ)/2` caps at once.)*

**Scene 7 — foam: the true edge is where the urchins tile.** Around each codeword, its
neighbourhood is a **spiky ball** — an urchin, spines flat along coordinate directions (in a huge
alphabet, balls are unions of flats, not round). Inflate all urchins together as forgiveness grows.
The true threshold `δ*` is the radius where the urchins first **tile the room** — foam with no gaps.
Beyond it every ray, however honest, is trapped inside some spine: unsafe, provably. And the edge
is a **cliff, not a slope**: one grid step of forgiveness changes the trapped fraction by a factor
of `2²⁵⁵`. The room is divided: code's share + forgiveness share = everything, minus one **hair of
width 1/255** — the toll the adversary pays for *choosing which* spots to forgive.
*(= `δ* =` the `q`-ary Gilbert–Varshamov radius, `DELTA_STAR_SANDWICH`, corroborated by [CS25]'s
`1−H_q(ρ)`; the unsafe side, Theorem 1/Cho26; the 255-bit quantization cliff.)*

**Scene 8 — THE PRIZE: the flat sea and the resonant spike.** Between the Johnson shore (scene 4)
and the foam edge (scene 7) lies the open water. Its **average** is dead flat: a typical ray
collects *no* punctures at all — the sea at mean height zero. But rare rays **resonate with the
circle** — their spectra beat in time with the beads — and rise as thin spikes. Every spike ever
measured is tiny; the prize's waterline (`2¹²⁷` punctures) is drawn far overhead, `~2¹⁰⁶` above the
tallest observed spike. **The entire prize is one question: can any resonant spike reach the
waterline?** No averaging can answer it — a flat sea says nothing about its tallest wave — and the
spike's engine is the circle itself: sums of roots of unity.
*(= the union-bound barrier; WEAK-BC with its 106 bits of headroom; the torsion-aligned extremizers
and chord-saturated pencils; [Kam26]'s roots-of-unity failure mechanism at `O(1/log n)` below
capacity — the spike exists; the open question is its height.)*

## Why this is a *proof-shaped* picture and not an illustration

The scenes compose: 1 defines the stage, 2 the obstacle course, 3 the score, 4–5 bound the score on
the shore and for the sharpest known shape, 6 explains why the middle resisted every pairwise tool,
7 fixes the far edge exactly, and 8 states the one remaining gap as a single visual question
(spike height vs waterline). Nothing in the drawing is decorative; deleting any scene breaks the
chain. What the picture cannot do — honestly — is *close* scene 8: that is precisely the prize, and
the drawing makes its shape unmistakable: **a maximum-versus-mean question about resonance on a
circle, invisible to averages, decided by how loudly roots of unity can conspire.**

## The dictionary

| shape | rigorous counterpart | status |
|---|---|---|
| circle with beads | smooth domain `μ_n` | given |
| low notes / silence | RS degree `< k`; `s` vanishing weighted moments | proved (dual criterion) |
| walk around = read a note | syndrome = Fourier coefficient = residue | proved |
| blade | flat `V_T = 𝒞⊕Coord_T`, dim `k+t` | proved |
| blades hinged on one band | join identity `V_A+V_B = V_{A∪B}` | proved |
| room shared from two ends | `ρ + δ* ≈ 1` (dimension partition) | proved |
| puncture; touch-twice-fall-in | bad slope; two-point principle | proved |
| angle cone; Johnson angle | agreement calculus; Johnson bound | literature |
| pencil of rays through dots | exact extremizer, `B = t+1` | proved |
| two blades spanning the room | saturation barrier at `2δ = 1−ρ` | proved |
| urchins tiling; the hair 1/255 | `δ*` = q-ary GV; toll `H₂(ρ)/log₂q` | proved + [CS25] |
| the cliff | integer surplus; 255 bits/step | proved |
| flat sea | `E[B] ≈ 0` at threshold; union-bound barrier | proved |
| resonant spike | torsion lines; roots-of-unity construction | measured + [Kam26] |
| waterline `2¹²⁷` | WEAK-BC / `ε* = 2^{−128}` | **open** |

## Fences

Every "proved" row cites this repo's notes of today or the season's banked results; "literature"
rows are LANDING's; the two bracketed papers are yesterday's fetches, still flagged for source
verification, and the picture does not depend on them (scene 8's spike is independently *measured*
in our census). The drawing is a faithful map of the argument's logical structure, not a
replacement for the proofs; scene 8 is open and drawn as open. **The prize is not proved.**
HANDOFF untouched per instruction.
