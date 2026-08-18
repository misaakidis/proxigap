# THE PRIZE — ROUND 273 (analytic + literature): the Leech adaptation, priced — **the dimensional miracle is unavailable, but its 2-power analogue is ours by construction: `BW_{2^m}` is the `m`-fold tensor power of a butterfly over `ℤ[√2]`, i.e. the FRI fold with a `√2` twist**; four techniques transfer, and one of them is not an analogy but the literal tool (**Schrijver's Terwilliger SDP for constant-weight codes**, whose object *is* `A(256, 2a+2, 128+a)`); the magic-function route is **structurally forbidden for us** (our LP optimum is `40.95`, the truth is `12` — no LP certificate can ever go below its own optimum); and `𝔭̃` is measured to sit at `λ₁² ≈ 1.78` on a scale where `ℤ^128 = 1` and `BW_128 = 8`, i.e. **Leech-grade extremality technology is aimed at the wrong end of the scale**, while the *deep-hole* half of the Leech literature is aimed at exactly the right one

**2026-08-18.** Question: the close will come from the geometry of SDP — can we adapt the Leech
lattice and its techniques? Answer: **partly, and the useful part is not the part that is famous.**
Sources consulted this round: Leech and Barnes–Wall references (fetched), plus the corpus.

---

## 1. What "Leech and its techniques" actually is — four separable layers

Untangling the stack matters, because the layers transfer at completely different rates.

| layer | content | our dimension |
|---|---|---|
| **L1 — the object** | `Λ_24`: even, unimodular, no roots, min 4, kissing `196560`, `γ = 4` | dim 24 only |
| **L2 — the constructions** | Golay + Construction A; Lorentzian `w^⊥/w` in `II_{25,1}`; Turyn (3×`E_8`); Eisenstein/icosian/octonion; the **23 "holy constructions"** from the Niemeier lattices | *shape* transfers |
| **L3 — the certificates** | theta = modular form of weight `n/2` for `PSL(2,ℤ)`; LP sharp; Viazovska/CKMRV **magic functions** and **universal optimality** | needs a miracle |
| **L4 — the classification** | Conway–Parker–Sloane: covering radius `√2`, **deep holes classified — exactly 23 classes, one per Niemeier root system** | **transfers** |

The famous layer is L3. The layer we need is L4.

## 2. The correct analogue of Leech in dimension 128 — and it is already ours

Dimension 24 is not available and there is no point pretending otherwise: the magic functions exist
in dimensions 8 and 24 and (conjecturally) nowhere else. But the *structural role* Leech plays —
"the extremal lattice built by Construction A/D from the extremal code, whose automorphism group's
invariant ring is spanned by its own theta series" — has an exact analogue in every power-of-two
dimension: the **Barnes–Wall lattices**.

| Leech | Barnes–Wall |
|---|---|
| dimension 24 | dimension `2^m` — **including 128** |
| built from the **Golay code** (Construction A) | built from **Reed–Muller codes** (Construction D) |
| `Aut = Co_0`, order `≈ 8.3·10^{18}` | `Aut =` the real **Clifford group** `2^{1+2m}_+ . Ω^+_{2m}(2)` |
| theta ∈ modular forms for `PSL(2,ℤ)` (Δ, `E_{12}`) | theta ∈ the **Clifford group's invariant ring** (Nebe–Rains–Sloane) |
| `γ(Λ_24) = 4` | `γ(BW_{2^m}) = 2^{(m−1)/2}` — checked: `ℤ²→1`, `D_4→√2`, `E_8→2`, `BW_16→2√2`, **`BW_128 → 8`** |

And now the observation that makes this a *finding* rather than a table:

> ### `BW_{2^m}` is the `m`-fold tensor power of the `2×2` matrix `B = [[√2, 0], [1, 1]]` over `ℤ[√2]`, pushed to `ℤ`. That is a **radix-2 butterfly, tensored `m` times** — the same object as the FRI fold `c(x) = a(x²) + x·b(x²)`, with `√2` in place of the twiddle. And `ℤ[√2] = ℤ[ζ_8]^+` sits inside our own tower `ℤ[ζ_256]`.

So the Barnes–Wall tower is not an analogy for the fold: **it is the fold, read on the lattice side
of the same 2-power cyclotomic tower the campaign has been working in since R136.** The corpus's
chain-ring flag (R186), the dyadic/bit-reversal geometry, the `(1−ζ)`-chain (R196-B) and Craig-type
ideal lattices are all one substrate with the BW tower.

## 3. Where `𝔭̃` actually sits — and why L3 aims at the wrong end

Put the three lattices on one axis (covolume 1, so `λ₁²` is the Hermite invariant):

```
   ℤ^128            𝔭̃                                                     BW_128
   λ₁² = 1       λ₁² ≈ 1.78  (= e^γ, R170/R181)                          λ₁² = 8
   |----------------|------------------------------------------------------|
   the stability    the prize's lattice: barely above the floor            the 2-power
   floor (RSD's                                                            extremal
   extremal)
```

> ### The prize's lattice is a **cold, `ℤⁿ`-like** lattice sitting one `e^γ` above the stability floor. Leech/BW technology exists to prove that the *hottest* packer is optimal; RSD and our gate are statements about the *worst* one. **Every L3 technique is calibrated to the other end of this axis.**

This retro-explains R181's finding that `ℤⁿ` is the worst stable packer and R190-A's proof that the
cube is a strict local maximum at every `t`: the campaign has already imported the correct piece of
the extremality toolbox (Voronoi/eutaxy local optimality), and it imported it at the correct end.

## 4. The magic-function route is not merely hard — it is forbidden

Levenshtein / Cohn–Kumar: **the LP bound is attained exactly at sharp configurations** (tight
spherical designs — `E_8`'s 240 vectors are a tight 7-design, `Λ_24`'s 196560 a tight 11-design).
The Viazovska programme's entire content is *constructing the function that certifies a bound
already known to be attainable.*

Our measured state (R271–R272), at model scale:

```
truth 12   <   best design family 28   <   MILP dual 40   <   Delsarte LP 40.95   <   packing 44
```

> ### An LP certificate cannot return a value below the LP's own optimum. Ours is `40.95` and the truth is `12` — a factor `3.4`. **No magic function exists for our configuration, at any level of ingenuity, because our extremal is as far from a sharp configuration as the measurements allow.** This is a theorem about the method, not a difficulty.

The corollary is the useful one: **only a strictly-stronger-than-LP certificate can move**, and in
the classical toolbox there is exactly one — semidefinite programming. Which is the user's thesis,
and it is correct as far as it goes; §5 says how far.

## 5. The four things that do transfer

### (T1) Schrijver's Terwilliger SDP — not an analogy, the literal tool

Our object, from R272/`SHAPES_OF_THE_PRIZE.md` §5.2, is a **binary constant-weight code**
`A(n, 2a+2, k+a)`. Schrijver's 2005 SDP (*New code upper bounds from the Terwilliger algebra and
semidefinite programming*) block-diagonalizes the Terwilliger algebra of the Hamming **and Johnson**
schemes and produces upper bounds on `A(n,d)` and `A(n,d,w)` that **strictly beat Delsarte** in
precisely the regime where the LP is loose. That is our regime, and our scheme (R271's exact
18-class orbit scheme with the `±` structure) is the signed refinement of it.

Level 1 is already spent: `θ′ = ` Delsarte `= 40.95` by Schrijver's identity for scheme-class
graphs (R272 §1) — no information. **Level 2 is the queued item and it has never been run.**

**And it is runnable here without an SDP package.** No solver is installed (`cvxpy`, `scs`,
`clarabel`, `mosek`, `picos`: all absent; `scipy 1.17.1` and `numpy 2.4.6` present). But a
Terwilliger SDP after block-diagonalization is a handful of small PSD blocks, and the classical
**cutting-plane loop** solves it with what is installed:

```
repeat:  x ← linprog(current linear relaxation)          # scipy.optimize.linprog
         for each block M_i(x):  λ, v ← eigh(M_i(x))     # numpy.linalg.eigh
         if min λ ≥ −tol: stop
         add the cut  ⟨v vᵀ, M_i(·)⟩ ≥ 0                 # one linear inequality
```

This converges to the SDP value from above, every iterate is a **valid upper bound**, and it needs
the scheme's **triple intersection numbers** — computable from R271's exact orbit decomposition.
That is the concrete next experiment, and it is the only classical instrument that can go below
`40.95`.

**Honest prior on its yield.** The kissing-number record in the dimension our phenomenology matches:
LP `46` (Odlyzko–Sloane 1979) → SDP `45` (Bachoc–Vallentin 2008) → SDP `44` (Machado–Oliveira 2018)
against a truth of `≥ 40` — **three decades of SDP moved two units and did not close.** In dimension
4 the same technology (Musin) *did* close it exactly. So SDP is worth running and might own the
**design half (`≤ 0.65` bits)** entirely; it has no visible mechanism for the **landing half
(`≥ 1.22` bits)**, which is arithmetic. *(Grades from the kissing literature; verify the exact
attributions before citing.)*

### (T2) Deep-hole classification — the half of the Leech literature aimed at our end

Conway–Parker–Sloane: the covering radius of `Λ_24` is exactly `√2`, and **the deep holes are
classified — exactly 23 classes, in bijection with the Niemeier lattices with roots**, each hole's
vertex set forming an extended Dynkin diagram.

That is the same *kind* of theorem as the prize's remaining downstairs statement. Our list-size
maximizer is a deep hole of the RS ball packing (`SHAPES` §13: mean multiplicity `2^{−513}`, one
word at `2^{243}`), and the campaign's standing sufficient condition **S3** is literally
"Conway–Parker–Sloane for this packing":

> **S3** (GEOMETRIC_PRIZE §7): every excess-decomposition form is boundary-degenerate or
> cover-pulled — *the deep holes are exactly two families.*

The corpus even has its own **holy constructions theorem** already proved: R177-B, *exactly `1+n`
degree-2 Möbius pullback structures* (the fold plus `n` Joukowski/Chebyshev involutions, all the
same size, all pure), the deck-transformation classification forced by the dihedral stabiliser of
`μ_n`. That is the structural twin of Leech's 23 constructions, and it was proved without knowing
it. **What is missing is CPS's rigidity step**: in dim 24 the classification works because the
covering radius equals `√2` *exactly*, which forces each hole's vertices onto an extended Dynkin
diagram. Our exact-extremality analogue is available and unexploited: **at rung 1 the attacker
attains exactly `(1−ρ)` of the packing bound** (R273's companion identity, `C(n−k,a)/n`) — an exact
saturation, which is the hypothesis a rigidity argument wants.

> ### **Proposed direction 273-A.** Run the CPS argument shape on the rung-1 saturation: a family attaining `C(n,k+1)/n = (1−ρ)·` (packing bound) is *forced* to be a product-class of `μ_n`; then classify the rung-2 near-saturating families the way CPS classifies holes. This is the first route the campaign has had to **S3 with a named precedent** rather than as a wish.

### (T3) Clifford-invariant theta rings — a finite certificate for (G2)

Nebe–Rains–Sloane (*The invariants of the Clifford groups*): the invariant ring of the real Clifford
group `𝒞_m` is **spanned by the genus-`m` weight enumerators / theta series of `BW_{2^m}`** — the
exact analogue of "the invariants of `PSL(2,ℤ)` are spanned by theta series of even unimodular
lattices", which is what makes `Θ_{Λ_24} = E_{12} − (65520/691)Δ` a *closed form* and hence a
computable object.

Our gate (G2) is **one theta value at one point with 2.85 bits of slack**. If `Θ_{𝔭̃}` can be placed
inside — or sandwiched within — a finite-dimensional invariant ring of the 2-power tower, the value
is determined by finitely many coefficients and the gate becomes a finite computation. **That is
exactly schema 226-E** (truncation + AD-floored tail), now with a named ambient ring instead of an
ad-hoc truncation.

**The obstruction, stated honestly.** `Aut(𝔭̃)` contains multiplication by `ζ_256` and complex
conjugation — order `512`-grade, dihedral. The Clifford group is vastly larger, so the invariant-ring
theorem does not apply to `𝔭̃` directly. The live question is whether the `(1−ζ)`-chain lets one
**sandwich** `𝔭̃` between two Clifford-invariant lattices of the tower with a controlled index, so
that theta monotonicity in the chain gives the value. Unpriced; this is the one genuinely new
upstairs idea this round produces. *(Verify the NRS statement before citing.)*

### (T4) Universal optimality, with the sign pattern reversed

CKMRV prove `Λ_24` **minimizes `Θ_Λ(t)` at every `t`** among configurations of its density —
identical in *shape* to RSD's "stable ⟹ `Θ ≤ Θ_{ℤⁿ}`", with the extremum at the other end. The
technology is Poisson summation against a function with prescribed sign conditions, built by Fourier
interpolation from quasimodular forms.

What transfers: the *architecture* — a summation-formula certificate carrying the Gaussian
fluctuation measure natively. That is precisely what R269–R270 identified as the only kind of bound
that can cross a vacuum term (the **saddle-LP**, Law 12's stated escape hatch: "a bound carrying the
Gaussian fluctuation measure natively, so the condensate prefactor appears on both sides").
What does not transfer: the interpolation basis, which is a dimension-8-and-24 miracle.

> **The pairing worth remembering:** Law 12 says the vacuum can only be cancelled vacuum-against-vacuum; CKMRV is the one place in mathematics where that has actually been done, in two dimensions, by explicitly constructing both vacua. It is the correct model for the finish and the wrong dimension for the method.

## 6. Verdict, and the ledger

```
The user's thesis (SDP closes it):  CORRECT for the design half (<= 0.65 bits) and it is the
                                    ONLY classical instrument that can go below the LP's 40.95;
                                    NO mechanism for the landing half (>= 1.22 bits, arithmetic).
Leech L3 (magic functions):         FORBIDDEN for us (LP optimum 40.95 vs truth 12) and aimed at
                                    the wrong end of the Hermite axis (BW_128 = 8 vs our 1.78).
Leech L4 (deep holes, CPS):         THE TRANSFERABLE HALF. S3 is CPS for this packing; R177-B is
                                    already the holy-constructions theorem; the missing piece is
                                    CPS's exact-saturation rigidity, and rung 1 saturates exactly.
Leech L2 (BW / Reed-Muller):        OURS BY CONSTRUCTION - BW_{2^m} is the tensored butterfly over
                                    Z[sqrt 2]; the lattice side of the FRI fold. Opens (T3).
Next experiments, in order:         (1) triple intersection numbers of R271's scheme;
                                    (2) Terwilliger level-2 SDP by cutting planes (scipy only);
                                    (3) the 273-A rigidity attempt at rung-1 exact saturation;
                                    (4) price the Clifford-sandwich for (G2).
```

## Fences

§2's `γ(BW_{2^m}) = 2^{(m−1)/2}` is checked against the four known small cases (`ℤ²`, `D_4`, `E_8`,
`BW_16 = Λ_16` with min 4 and disc `2^8`); the extrapolation to `BW_128 = 8` is that formula, not a
looked-up value. The tensor-butterfly construction and `Aut(BW_16) = 2^{1+8}·PSO_8^+(𝔽_2)` are from
the fetched reference; the identification of that construction with the FRI fold is this round's, and
it is an identification of *shape* (both are `m`-fold tensor powers of a `2×2` radix-2 matrix), not a
claimed isometry. §4's "no magic function" is exact as stated — an LP certificate is bounded below by
its LP's optimum — and the `40.95` is R271's computed value on the exact 18-class scheme at **model
scale**; the model-to-prize caveat stands. §5's kissing-literature grades (`46 → 45 → 44` vs `≥ 40`)
and the Nebe–Rains–Sloane and Conway–Parker–Sloane statements are quoted from memory and are
**flagged for citation checking** before any of them enters a writeup. `λ₁²(𝔭̃) ≈ e^γ = 1.78` is
R170's measurement with R181's identification, not a theorem for the prize's specific prime. No
computation was run this round beyond checking which solvers are installed.

**The prize is not proved.** But the question asked has a sharp answer: the celebrated half of the
Leech technology is unavailable to us *for a reason we can state exactly* — our configuration is not
sharp and our lattice is not hot — while the unglamorous half, deep-hole classification, is aimed
precisely at the statement the campaign has been calling S3 for a hundred rounds, and the 2-power
tower hands us Barnes–Wall as the Leech of our own dimension, built out of the very butterfly the
protocol folds with.
