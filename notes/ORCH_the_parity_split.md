# Cashing in the Runge–Lenz remark: the parity split, and the falsifier as a broken conservation law

*My own work. Two rounds ago I wrote that beating `C(127,64)` would be "an accidental degeneracy in
the hydrogen/Runge–Lenz sense". That was a remark, not a result. This cashes it in.
Script: `experiments/orch_parity_split.py`; the theorem is verified exhaustively at `n′ = 8, 16`.*

## 1. The one structure the analogy actually supplies

The domain's automorphism group is dihedral (computed last round), with centre the involution
`ι : α ↦ −α`. On Fourier modes `ι` acts by `(−1)^k`, so it splits mode space into its eigenspaces:

  **`−1` eigenspace = the odd modes `k`.   `+1` eigenspace = the even modes `k`.**

A *full* antipodal pair `{ζ^j, −ζ^j}` contributes `ζ^{kj}(1 + (−1)^k)` to mode `k`: **zero on every
odd mode, `2ζ^{kj}` on every even one.** So the free data of a level set — which pairs are full —
is invisible to the odd modes and is the whole content of the even ones.

> ### THEOREM (parity split).
> On subsets of `μ_{n′}` of fixed size, fixing the single `k = 1` Fourier mode
> **freezes all `n′/2` odd modes simultaneously**, and the degeneracy lives entirely in the even
> modes, where the configuration is completely free.

*Proof.* Fixing `k = 1` fixes the singly-occupied-pair data `(T, ε)` (the basis argument of the
comb reduction). Full and empty pairs contribute `0` to every odd mode, so every odd mode is a
function of `(T, ε)` alone, hence frozen. Full pairs are unconstrained otherwise. ∎

**Verified exhaustively**: at `(n′,m) = (8,5), (16,9), (16,7), (16,8)`, every odd mode is constant
on the largest level set and some even mode varies — in all four cases.

## 2. The dictionary, and it is derived rather than decorative

| Kepler | here |
|---|---|
| angular momentum `L`, fixing the **orbital plane** | the odd modes — the `−1` eigenspace of `ι`; the level set lies in the affine subspace where they are all fixed |
| **orbital elements** (`a, e, i, Ω, ω`) — constants of the motion | the odd modes: `n′/2` conserved quantities, and **only one of them was imposed** |
| the **anomaly** — the coordinate along the orbit | which pairs are full: the free `+1`-eigenspace data |
| **momentum hodograph** — in momentum space the orbit is a *circle* | the even-mode locus is `2 ×` the Fourier image of a `64`-subset of `127` pairs against `μ_{128}` — **the same comb problem one octave down**, faithfully (the map is injective, being a Fourier transform) |
| **Laplace–Runge–Lenz vector** — the extra conserved quantity | **there is none in characteristic zero** — see §3 |

The hodograph line is the one worth pausing on. Hamilton's theorem says Kepler momentum-space
orbits are circles, and Fock used exactly that to make the hidden `SO(4)` manifest. Here the
corresponding statement is that the free part of a level set, seen in momentum (= syndrome) space,
is **a scaled copy of the original comb at half the size** — the self-similarity of the object,
appearing in the dual variable.

## 3. The honest verdict on Runge–Lenz: the analogy inverts

In hydrogen the LRL vector is an *extra* conserved quantity, and it produces *extra degeneracy*
(`n²` instead of `2ℓ+1`) via a hidden `SO(4) ⊃ SO(3)`.

Here we do have extra conservation — **one imposed condition freezes `n′/2` quantities, so `n′/2 − 1`
are conserved "accidentally"** — but it buys **rigidity, not degeneracy**. The degeneracy sits in
the complementary eigenspace and comes from combinatorial freedom, not from a larger symmetry group
acting on a level.

> **So: we have the conservation without the accidental degeneracy. The comb is not Kepler.** The
> remark I made two rounds ago is hereby made precise and, in its literal form, retracted: in
> characteristic zero there is no LRL vector here, because the relation module is exactly the
> antipodal span and nothing acts beyond it.

(The degeneracy `C(127,64)` *is* homogeneous — `S_127/(S_64 × S_63)`, the symmetric group permuting
the pairs. But `S_127` is not geometric: it does not come from `Dih(μ_{256})`, order 512. It is a
symmetry of the relation module's direct-sum structure, not of the comb.)

## 4. The falsifier, restated as a broken conservation law

This gives the sharpest formulation of the open question so far.

The parity split is a **characteristic-zero** theorem: it uses that `{ζ^0,…,ζ^{127}}` is a `Z`-basis.
Modulo `p`, `ζ` is a single field element and the relation space jumps from rank `128` over `Z` to
dimension `255` over `F_p`. So mod `p` the implication *"`k=1` fixed ⟹ all odd modes fixed"* is no
longer forced.

> **THE FALSIFIER IS A SUBSET-LEVEL BREAKDOWN OF THE ODD-MODE FREEZING.** A family beating
> `C(127,64)` is exactly a set of configurations that agree in the `k = 1` mode mod `p` but **move
> an odd mode** — a motion that violates the accidental conservation law while respecting the
> imposed one.

Physically: **the falsifier is a precession.** The char-0 orbit is closed — one constant of motion
drags all the others with it. A sporadic is the mod-`p` failure of closure.

That is the same object as before (a non-antipodal mod-`p` zero-sum), but stated as a property that
is directly testable on a candidate family: compute its odd modes and see whether they move.

## 5. Standing

**BIT-GAIN 0.0000.** A structure theorem about level sets, not a bound on `Λ_max`; `δ*` unmoved.

Owned: the **parity split theorem** with its exhaustive verification; a derived rather than
decorative Kepler dictionary, in which the hodograph corresponds to the comb's self-similarity in
the dual variable; the **retraction in its literal form** of my own Runge–Lenz remark, with the
correct replacement (conservation without accidental degeneracy); and a testable restatement of the
falsifier as a broken conservation law.

**Not done:** whether the odd-mode freezing actually breaks mod `p` for some 0/1 configuration is
the same unresolved question as before, now with a sharper test attached. The ideal-norm ledger
built earlier this session is the machinery for it.
