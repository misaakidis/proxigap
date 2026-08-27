# PRIZE ROUND 596 — THE BINARY DICTIONARY: a record dies ⟺ the word is a COMMON WALSH ZERO of the support's CARRY FUNCTIONS on every cell-sum fiber; the cancellation graph is bipartite by the fold sign and its vertex-parity obstruction re-proves the HORIZON (odd fibers admit no balanced function — sign-blind by construction); all rigidity beyond parity is carried by THE CARRY, whose Merkle recursion is binary addition itself; and the BENT-function target

**2026-08-27. Symbolic round, reframed per instruction: bipartite graphs + strong anti-chain +
cosets + binary math, at the horizon where helpful — and no `e_j` anywhere.** A pair-free
configuration is a pair `(S, w)`: a support `S ⊆ ℤ/h` and a binary word `w : S → 𝔽₂` (the
monodromy of the antipodal double cover). Everything below is stated in `(S, w, carry, Walsh)`
terms; the symmetric-function apparatus does not appear. All derivations are exact; the horizon
re-proof was checked against B185 (same conclusion, same parity, new packaging).

---

## 1. THE DICTIONARY `[P]`

Lift cells to `[0, h)`. For a `j`-subset `T ⊆ S` define the **carry** `κ(T) := ⌊Σ_ℤ T / h⌋ mod 2`
— how many times the running cell-sum wraps, mod 2 — and the **fiber** of `r ∈ ℤ/h` as
`\{T ⊆ S : |T| = j, Σ T ≡ r (mod h)\}` (a coset fiber of the cell-sum character). Folding sends
the term of `T` to the sign `(−1)^{κ(T) + ⟨w, 1_T⟩}`. Hence, with the **fiber transform**
`W_r(w) := Σ_{T ∈ fiber_r} (−1)^{κ(T)}·(−1)^{⟨w, 1_T⟩}`:

> ### **record `j` dies at `(S, w)` ⟺ `W_r(w) = 0` for every `r` — the word is a COMMON WALSH ZERO of the `h` signed-carry fiber functions.** Rigidity ⟺ for every pair-free support, the fibers' spectra have **no common zero** in the word space.

The Boolean phase is the fiber-size layer (`W_r(w) ≡ |fiber_r| mod 2`): all fibers even ⟺ the
support is in `𝔅`. The first sign layer (R590's `[LIN]`) is the *linear* part of the spectrum,
and its inhomogeneous term is identified: **`K_r` is the zeroth Walsh coefficient of the carry**
on `fiber_r`. The nonlinearity of the whole problem sits in one place:

> ### **all rigidity beyond parity is carried by the carry.**

## 2. The bipartite reading, and the horizon re-proved `[P]`

The cancellation graph (terms as vertices, cancellable pairs as edges) is **bipartite by the
fold sign**, and death is a perfect matching — which, per class, is exactly the balance
`W_r(w) = 0`. The coarsest matching obstruction is vertex parity, and it lives on the **base**
of the antipodal double cover (fiber sizes do not see `w`):

> ### an **odd fiber** admits no balanced `±1`-assignment at all — no word can kill it. At the horizon (`S = ℤ/h`) the `0`-fiber is odd (negation involution + all-ones, R583), so **the horizon is rigid at every record — re-proved as a vertex-parity obstruction, sign-blind by construction**: oddness lives on the base, below the monodromy.

Also graph-structural, from the anti-chain: **single-swap edges never exist** (a one-element
move shifting the sum by `h` needs the antipode, excluded by pair-freeness) — every cancellation
is a global rearrangement; the graph has no local edges. Interior mass is exactly where all
fibers can be even (`𝔅`), vertex parity goes silent, and the obstruction must move from fiber
**sizes** to fiber **spectra** — the hierarchy in one sentence.

## 3. The carry's Merkle recursion is binary addition `[P]`

Splitting cells by parity (`c = 2c'` or `2c'+1`), `Σ_ℤ T = 2·(Σ' halves) + |T_{odd}|`, so the
parent's carry is the child sums' carry chain one bit up:

> ### `κ` recurses down the split tree as **the carry chain of binary addition** — the parent's carry bit is computed from the children's partial sums exactly as a binary adder computes it. The Merkle tree of the program *is* an adder tree; the fold sign is its top carry bit.

Two symmetries fall out: negation of the support conjugates the spectra (the palindrome, B147);
translation rotates fibers and shifts `w` affinely (the affine orbit structure, R584 §4) — both
now one-line facts about adders.

## 4. The sharpest binary target: BENT fibers `[direction]`

Rigidity needs, per support, **one** fiber whose signed-carry function has no Walsh zero at any
admissible word. A Boolean function with *no* zeros in its spectrum is exactly a **bent-type**
function (flat or never-vanishing spectrum). So the program's remaining content, in pure binary
terms:

> ### for every pair-free support outside the horizon, is some cell-sum fiber's carry function **bent-like on the word space** — spectrum never vanishing? On `𝔅` (all fiber sizes even) this is precisely the sign phase; on the closed-form family (R590 §1) the fibers are explicit and the question is finite-dimensional per conductor.

Carry functions are classical objects of Boolean-function theory with highly structured spectra;
this is the first formulation of the campaign's endgame as a standard question of that theory —
with the caveat that the spectra here are over Johnson-slice fibers, not the full cube.

## 5. Fences

§1–§3 are proved as stated (the dictionary is a rewriting; the horizon re-proof reuses R583's
involution for the oddness and adds only the packaging; the adder recursion is arithmetic). §4
is a direction with a named risk: "bent-like on a fiber" is nonstandard (restricted domain,
restricted word space), and no bentness is claimed — only the equivalence "rigidity ⟺ no common
spectral zero" is proved. The seam/one-bracket conjecture is untouched this round except by
reformulation. No experiments were run. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** Compute the carry spectra on the closed-form family's fibers (R590 §1) — the fibers
have three explicit strata (horizon-triples, mixed, completions), the carry of each stratum is
an explicit staircase bit, and the common-zero question at the first conductor beyond the
certificates (`h = 64`) is a closed-form check; **(b)** the adder recursion (§3) as an induction:
a common zero at the parent constrains the children's spectra through one carry bit — write the
descent and look for the spectral invariant that leaves; **(c)** Tutte-type witnesses beyond
vertex parity for the bipartite cancellation graph — the graph's odd components under the scale
filtration.
