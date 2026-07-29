# HMSS vs the crystal — orchestrator's direct exploration (2026-07-29)

Direct read of arXiv:1605.07639v2 (HMSS) §3.1–3.3 + §1/§4.4 pointers,
following the scanner's #80 report. Everything here is CANDIDATE-EXACT or
observation — nothing banked; verification hooks listed at the end.
Quotes verified against the pdftotext extraction this session.

## 1. The p = 2 obstruction is a PARITY obstruction (missed in #80)

The scanner reported footnote 3 ("codes with p = 2 are not a part of this
family") but not the paper's stated reason, §3.3:

> "The pathologies of low primes come from the difficulty in demanding the
> tiling be hyperbolic and requiring perfect tensors; for instance, **the
> p = 2 case would require a 3 index perfect tensor, but all perfect
> tensors have an even number of indices by construction.**"

The valence-3 tree (p = 2) demands an odd-legged perfect tensor, which
cannot exist. **The obstruction that shuts p-adic holographic codes out of
p = 2 is a parity obstruction.** Given that our entire machinery is
parity-built (fold keeps the even sector, T*T = 2·P_even; blocks are exact
composite bosons (−1)^D = +1; crystal_fraction_never_integral at rate ½),
this is a pointed fact: the literature's obstruction and our object's
central structure are the same ℤ/2.

## 2. How the crystal evades it: the 2 is in the GEOMETRY, not the algebra

HMSS couple the code alphabet to the tree valence through the SAME q:
alphabet F_q, valence q+1, code [[q, 1, (q+1)/2]]_q from degree-(q−1)/2
polynomials (§3.1.2, verified; explicit q = 5 example in the text). At
q = 2 both sides break at once (parity above; (q+1)/2 non-integral; no
AME(4,2)).

Our object DECOUPLES the two roles of the prime:
- **Geometry**: the tree is binary — valence structure from the domain's
  2-adicity (μ_n, n = 2^20; the fold tower is the rooted truncated
  half-tree of T_2 per notes/bruhat_tits_holography_scan.md).
- **Algebra**: the alphabet is F_p with p odd (p ≡ 1 mod n, p ~ 2^256).

So the crystal realizes "p-adic holography at 2" by putting the 2 in the
radial/tree direction and keeping the vertex algebra odd — the
configuration HMSS's construction cannot express, since their q does both
jobs. The Schwarzschild identity q·log₂p = n is then the exact coupling
between the geometric side (n) and the algebraic side (log₂ p) — the
quantity their construction forces to be trivially tied is, in ours, a
tuned equality.

## 3. Our network type: rooted isometric TTN, not HaPPY — so no perfect
tensors are needed

HMSS need perfect tensors because HaPPY networks must error-correct in
all directions (bulk legs reconstructible from any majority of boundary
legs). Our fold cascade is a different network class: a **rooted tree
tensor network of isometries** — each level's map is T*/√2 (isometric
since T*T = 2·P_even), composing down the tower. Isometry cascades (TTN /
MERA-without-disentanglers) need no perfect tensors and have no parity
obstruction. HMSS say even for odd q "the exact way to combine these
ingredients remains a little unclear" (§3.1.2 end); the fold network is
fully explicit at 2.

## 4. The exact-height statement: HMSS §4.4's phenomenon IS our v₂
filtration (candidate-exact, formalizable)

HMSS (intro, §4.4 pointer): "boundary modes contribute … precisely to
zero above this height in the tree", tied to "renormalization-group
methods become exact in the context of hierarchical models."

In our finite setting this is not an analogy but a computation: the
pullback of a function on μ_{n/2^k} under the 2^k-power map has Fourier
support in 2^k·ℤ, so

> **the depth-k bulk sector, seen on the boundary, is exactly
> span{χ_r : v₂(r) ≥ k} — a boundary mode r dies at height v₂(r),
> exactly.**

The radial filtration of the fold network IS the v₂ filtration — i.e. the
13-shell column is the band's image under the exact-height map. Two sharp
corollaries if made precise:
- The crystal comb (Fourier support in D·ℤ, D = 2^13) lives at network
  depth ≥ 13 — **exactly one tree level deeper than the deepest band
  shell (l = 12 = log₂ q)**. The "radical deficit exactly 1" fact in
  network coordinates: the crystal sits one level beyond the band's reach.
- The band condition = "no support at depths 0..12 in the sector the
  network can see" — harith in network language: the only states passing
  the 13 shallow-depth checks with the required weight structure are the
  depth-≥13 (crystal) states.

## 5. Their perfect tensor is the τ = i object at each vertex (feeds R46)

[[q, 1, (q+1)/2]]_q is the rate-½ self-dual MDS RS code — the self-dual
point at alphabet q. AME(4,2) nonexistence = "the τ = i point is empty at
alphabet 2." Our crystal realizes the self-dual point through the domain
chain instead (rate ½, isodual, MacWilliams-fixed). Same fixed point, two
different realizations — one blocked at 2, one built from 2.

## Verification hooks

- **Formalizable (cheap, banked as a task)**: image of the k-fold
  co-isometry (T*/√2)^k = span{χ_r : 2^k | r}; boundary-mode death height
  = v₂(r). Near existing NormBound/Rigidity15 row machinery.
- **Reasoner (R43/R46)**: adjudicate §§2–5 (the decoupling claim, the
  network-class claim, the τ = i vertex reading); kill any part that is
  vocabulary.
- Not claimed: any transfer of HMSS's physics content to harith (the #80
  scan's negative stands).
