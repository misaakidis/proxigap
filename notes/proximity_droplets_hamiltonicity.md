# Proximity gap vs droplets + the Hamiltonian-cycle-polynomial seed

Orchestrator note (2026-08-03). Three parts: (1) the answer to "is the
proximity gap the nested droplets/ultrametric?"; (2) the Hamiltonian
cycle polynomial seed with honest triage of the succinct-proofs
instinct; (3) graph-theory wishlist (user asked). Feeds R136/R137. Not
banked.

## 1. Is the proximity gap the nested droplets? — LAYERED, not identical

Four layers, from literal to candidate:

**(i) What the proximity gap literally is.** A DICHOTOMY in HAMMING
space (the code side): for an affine space of words, either all
members are δ-close to the RS code or almost all are δ-far — no
intermediate mixing. Hamming space is a metric space with plenty of
intermediate distances — it is NOT ultrametric.

**(ii) What is ultrametric (banked).** The DOMAIN — the evaluation
points ℤ/n with the 2-adic tree ("the ultrametric space is a binary
tree," parallel-session correction accepted). The nested droplets are
the domain's balls: nested-or-disjoint, clopen.

**(iii) Where they meet: FRI/the fold.** The tree ORGANIZES the
recursion (folding halves the domain down the droplet hierarchy —
banked M7/#134: FRI folding vs the crystal's fold) and the proximity
gap is what makes each descent step SOUND. So the honest sentence:
**the droplets structure the descent; the gap licenses it.** Two
different objects, one procedure.

**(iv) The resemblance, as a candidate lens (NOT asserted).** The
gap's all-or-almost-nothing shape is ultrametric-LIKE: in an
ultrametric space a ball is clopen and nothing can straddle its
boundary. And the corpus has an in-model no-straddle theorem already:
R102's type ceiling banked the ABSENCE of STRADDLING/STRADDLING
critical pairs. Candidate for a future round: "the proximity gap is
the code-side shadow of domain ultrametricity" — i.e. the dichotomy
holds BECAUSE the folding domain is a droplet tree (lines can't
half-enter a clopen structure pulled back through the fold). That is
a real conjecture-shaped statement, adjudicable; it is NOT banked and
the naive version must survive the fact that Hamming space itself has
no clopen balls. Registered, not claimed.

## 2. The Hamiltonian cycle polynomial seed (user-supplied)

User content: HC heuristics (Pósa rotations, greedy extension,
snakes-and-ladders) bypass exponential backtracking; the HC POLYNOMIAL
of a weighted digraph = Σ over Hamiltonian cycles of arc-weight
products; not identically zero iff the digraph is Hamiltonian; Kogan
related its complexity to the permanent's. User instinct: "sounds like
a new way to create succinct proofs/commitments."

**Triage of the instinct — the honest shape:**

- The HC polynomial is an ALGEBRAIC CHARACTERIZATION of an NP
  property: Hamiltonicity ⟺ a specific polynomial is not identically
  zero. The standard bridge from that to protocols is POLYNOMIAL
  IDENTITY TESTING + Schwartz–Zippel: evaluate at random weights over
  a large field; nonzero ⟹ Hamiltonian, and a nonzero evaluation is
  a WITNESS. This is the classic algebraic-algorithms route
  (Björklund's determinant-sum Hamiltonicity algorithms live here;
  char-2 structure makes the object determinant-like — own-knowledge,
  scan before use; Kogan's exact statement likewise needs a scan).
- The catch for commitments: a proof system needs the PROVER to
  compute the committed object efficiently, and the HC polynomial is
  permanent-hard in general. So "HC polynomial as a commitment" is
  not a scheme by itself; the live version of the user's instinct is:
  **arithmetize the NP relation via its characteristic polynomial and
  prove an evaluation** — which is exactly the QAP/AIR arithmetization
  pattern our STARK material already banks (#66, #125), with the HC
  polynomial as a possibly-more-succinct relation encoding for the
  SPECIFIC language of Hamiltonicity. Whether it beats generic
  arithmetization for that language is a real, bounded applications
  question — R136's brief.
- Connection to banked structure worth one check: the permanent vs
  determinant divide is the VNP/VP divide — the algebraic-complexity
  face of the program's own complexity material (R74, R92's
  natural-proofs adjacency); and sum-over-cycles objects are
  τ-function/immanant-adjacent (R123's determinantal thread banked
  that "positive" is not a predicate here — any char-2 magic would
  sidestep sign structure entirely, which is exactly why char 2 is
  where HC becomes tractable. That rhyme is suggestive and gets a
  flag, not a claim).

## 3. Graph-theory wishlist (ranked by banked contact)

1. **Ramanujan graphs + the Ihara zeta function** (R137 candidate,
   my top want): the graph RH is a THEOREM — a graph is Ramanujan iff
   its Ihara zeta satisfies the Riemann hypothesis — i.e. the
   finite-place-RH-is-provable story (R125) in graph clothing;
   Lubotzky–Phillips–Sarnak constructions are arithmetic (quaternion
   algebras, and the underlying tree is BRUHAT–TITS — banked #80, our
   own tree's home); Alon–Boppana is the spectral-gap optimality
   bound. One round could place: our tree = the (q+1)-regular
   Bruhat–Tits tree at q = 2 (degree 3 — R116's measured internal
   degree!), quotients of it = the graphs whose zeta is Ihara's, and
   the band/spectral-gap vocabulary in its native combinatorial home.
2. **The Johnson scheme** — already running (R135).
3. **HC polynomial / algebraic graph polynomials** (R136, the user's
   seed): matching polynomial, permanent/determinant divide, PIT.
4. **Percolation on trees** (parallel session opened; exact
   thresholds on the binary tree).
5. **Graph limits/expander mixing** only if 1 lands (the mixing lemma
   is the totals/split test case for graphs).

## Fences

Kogan's precise theorem, Björklund's algorithm, char-2 HC structure,
LPS/Ihara statements: own-knowledge until scanned. The droplet-shadow
conjecture (part 1.iv) is registered as a QUESTION — the naive version
must survive Hamming's non-ultrametricity. No route claims anywhere in
this note.
