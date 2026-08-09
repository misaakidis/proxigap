# The odd-mode freezing breaks mod p — with a one-line proof — and what "dynamics" the prize
# gap actually has

*My own work. Script: `experiments/orch_odd_mode_freezing.py`. The theorem in §1 is proved and
then verified across 15 primes and >40,000 relations.*

## 1. The registered test, answered: the freezing always breaks

Last round's parity split was a characteristic-zero theorem. The registered question was whether
it survives mod `p`. **It does not, and it cannot.**

Let `n′` be a power of 2, `h = n′/2 = φ(n′)`. For `d ∈ {−1,0,1}^{n′}` put `e_j = d_j − d_{j+h}`.
Since `ζ^{k(j+h)} = −ζ^{kj}` for **odd** `k`, every odd mode is a polynomial evaluation:

  `d̂(k) = Σ_{j<h} e_j ζ^{kj} = E(ζ^k)`,  `E(X) = Σ_{j<h} e_j X^j`.

`d` is a characteristic-zero relation exactly when `e = 0` (a union of antipodal pairs).

> **THEOREM.** If `e ≠ 0` and `d̂(1) ≡ 0 (mod p)`, then `d̂(k) ≢ 0 (mod p)` for some odd `k`.
>
> *Proof.* For `n′` a 2-power the odd `k` are exactly those coprime to `n′`, so `{ζ^k : k odd}` is
> the full set of `φ(n′)` primitive `n′`-th roots mod `p`. If every odd mode vanished, `E` would
> vanish at all of them, so `Φ_{n′} | E` in `F_p[X]`. But `deg E < h = deg Φ_{n′}`, forcing
> `E ≡ 0 (mod p)`; since `|e_j| ≤ 2 < p`, `e = 0`. Contradiction. ∎

**Verified**: at `n′ = 16`, over 15 primes `p ≡ 1 mod 16` from 17 to 673, every non-antipodal
relation with `d̂(1) ≡ 0` — 40,736 of them in total — moves at least one odd mode. **Zero
exceptions.**

> **The parity split is purely characteristic-zero, with no mod-`p` residue. Every sporadic
> necessarily moves an odd mode.**

**What this costs the prize.** I had hoped the freezing might survive and supply extra rigidity
protecting `δ* = 520192/2^20`. It does not. Sporadics are *loud* — they announce themselves in the
odd modes — but loudness is a detection handle, not a protection, and codeword-ness at the prize
depends only on the `k = 1` mode of the label comb. **So this removes a hoped-for defence and
leaves my lowered confidence where it was.**

## 2. The dynamics question, answered by separating identity from costume

### What is real

**(a) Moments — an identity, not an analogy.** The band conditions *are* power sums. The prize is
a truncated moment problem; this is banked (R162) and is not a metaphor.

**(b) Eigen-decomposition — derived, and used.** Modes are eigenvectors of the rotation action, and
the parity split *is* the eigendecomposition of the central involution: odd modes are its `−1`
eigenspace, even modes its `+1`.

**(c) Free fermions with zero-energy pairing — the honest physical content.** Write the level
function as `H(S) = Σ_{α∈S} α`. Every term depends on **one** mode; occupancy is `0/1`; the
particle number `|S|` is fixed. That is exactly a **free-fermion Hamiltonian** on the comb, with
single-particle energies the roots of unity themselves.

- an antipodal pair `{α, −α}` is a **zero-energy pair** — occupying both costs nothing;
- `C(127,64)` is the **entropy of the pair condensate**: any 64 of the 127 available pairs may be
  occupied without moving the energy;
- a **sporadic** is an accidental zero-energy configuration that is *not* a pair — an unpaired zero
  mode existing only mod `p`.

(Related vocabulary is already in the corpus — condensate, BCS, occupation number — so this is a
sharpening of banked language, not a new frame.)

**(d) Conserved quantities.** The odd modes, per §1 — but see the correction below.

**(e) Discrete dynamics — exactly one, and it is priced.** The fold `x ↦ x²`. Banked, and banked
with its kill: every point is preperiodic, so the dynamical system is trivial.

### What is not real, each with a reason rather than a shrug

**Gravity, or any interaction between points — provably absent.** `H` has **no two-body term**. All
the difficulty comes from the *constraint* (`0/1` occupancy at fixed particle number), not from any
force between modes. There is no potential, no attraction, nothing to curve.

**Curvature — absent for the banked reason.** Curvature needs an inner product; `F_p` has neither
inner product nor order. This is `THE_RESIDUE` §5's standing exclusion and it applies verbatim.

**Velocity, trajectory, ellipse — absent.** There is no time parameter. The "orbital elements" of
last round are constants of a *static* level set, not of a motion; nothing traverses an orbit. The
only flow is the fold, and it is trivial.

**Tensors beyond the Vandermonde.** The syndrome map is a single `q × n` Vandermonde matrix. There
is no higher-order tensor structure to exploit; the corpus's Lasserre/tensor attempt (#23) is
already closed.

### The synthesis

> **The prize gap is not dynamical. It is a free, constrained, entropic problem: the degeneracy of
> a free-fermion energy level at fixed particle number.** All the content is in the constraint and
> the counting; none is in interaction, motion, or geometry.

That is why every dynamical tool has failed here — and it is a better answer than "we tried and it
didn't work." There is no dynamics to exploit, and the bit budget says the same thing in the other
currency: 138.3 bits is an *entropy* allowance, and what must be bounded is a degeneracy.

## 3. Standing

**BIT-GAIN 0.0000.** §1 is a theorem about relations, not a bound on `Λ_max`; §2 is a
classification of framings, not a result.

Owned: the registered test **answered with a proof and 40,736 confirming instances**; the explicit
statement that this **removes a hoped-for defence** of my own prediction rather than supporting it;
and a dynamics audit that separates three real structures (moments, eigendecomposition,
free-fermion pairing) from four costumes (gravity, curvature, velocity, higher tensors), each
killed with a reason.

**Unchanged and still open:** whether ≈5 independent non-antipodal mod-`p` zero-sums exist among
256th roots of unity. §1 confirms such relations exist in abundance at `n′ = 16`; whether enough of
them exist at `n′ = 256` **with the required subset size**, where the annealed count is `Θ(1)`, is
the whole remaining question.
