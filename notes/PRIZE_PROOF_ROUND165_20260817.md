# THE PRIZE — ROUND 165: the compression lemma REFUTED by measurement — lists are global in the word, compression is local, and the mismatch is categorical; the sharp-constant goal migrates entirely to increment-space (LO) stability

**2026-08-17.** Asked to prove the compression lemma along the bit-reversal order (R164's named
form of Chain 4's missing step). The honest outcome: the lemma's atomic form is **false**, the
measurement is unambiguous, and the failure has a structural reason that redirects the
sharp-constant program to its correct home.

## 1. The measurement

The atomic move: one-pair symmetrization `σ_j` (kill the odd part at pair `j`, keeping the even
part). Defect `Δ_j = ` weighted list after − before, at `n = 16`, rung-1 analog (the only rung
with nonempty lists at this scale):

| word type | defect landscape |
|---|---|
| the R125 extremal (angular; weighted list 65.38, 715 elements) | **all 8 defects in `[−48.9, −47.4]`** — symmetrization destroys ~74% of the mass per move |
| radial-error words (both slots of 3 pairs corrupted; 40 words) | **260 negative vs 60 positive** defects |
| half-pair-error words (one slot of 6 pairs; 40 words) | 160 / 160 split |

**No word class shows monotone improvement; even radial-type words generically lose.** The
compression lemma `Δ_j ≥ 0` (or any per-move potential built from it) is refuted — not merely
at the boundary strata (R161's counterexample) but *everywhere measurable*.

## 2. The categorical reason

Isoperimetric compression (Harper, Bollobás–Leader) works because the objects are **set
families** and a compression moves *one set at a time* — a local move touching one member. Here
the configuration is the **word**, and every list element constrains the word at `≥ 131`
positions: *any* local change to `w` interacts with *every* element's global constraint. The
measured signs are exactly this: a generic list element uses the actual pair values of `w` at
its half-pairs, so a one-pair change breaks all elements using that pair while creating few.

> **Lists are global in the word; compression is local in the word. The mismatch is
> categorical, not technical** — there is no order along which local moves on `w` can be
> monotone, because the objects being counted are not local in `w`. The Sierpiński/bit-reversal
> order remains the right description of the extremal *cells* (R164's initial-segment fact
> stands), but no compression *toward* them exists in word space.

## 3. Where the sharp-constant goal now uniquely lives

Chain 4 (symmetrization/equality) is **closed as a compression proof**. The equality/stability
*goal* — the only route to the exact 2.85-bit constant — survives, and the refutation clarifies
its correct category: the Littlewood–Offord frame (R160), where the combinatorics lives on the
**increments** (the fixed data `{αⁱ}` — the domain itself), not on the word. There:

- the word enters only as the *fiber point* `λ`;
- the extremal structure (the `±` pairing of increments) is a property of the fixed increment
  multiset, not of any word — so nothing needs to be "moved toward" it;
- stability is the Nguyen–Vu-type question: *which fibers of a fixed increment system are
  near-maximal* — an increment-space statement immune to §2's obstruction, because the
  increments never change.

The sharp-constant program is therefore now single-tracked: **inverse Littlewood–Offord
stability for the fixed torsion increment system, at `(1 + 2^{−2.85})`-grade precision** — with
the frontier calibration of R163 unchanged (rung 4 first, by lossy Halász; rung 3 by the sharp
stability).

## 4. What survives from R164

The initial-segment fact (crystal cells = bit-reversal initial segments) stands and retains
value as the *description* of the extremal geometry — it identifies what the LO stability must
single out, even though no word-space process converges to it. The Hölder-√ rhyme stands as a
rhyme.

## 5. Fences

The measurement: one prime, `n = 16`, rung-1 analog (the only populated rung at this scale), 80
random words plus the extremal, all 8 atomic moves each — the refutation needs only these
counterexamples and they are unambiguous. The categorical argument (§2) is a reason, not a
theorem — a cleverer non-local "compression" (moving `w` along list-preserving fibers) is not
excluded, but such moves are exactly the covariant directions, which preserve rather than
increase symmetry (R148's covariance), so no candidate remains. **No bound moved; a route
closed with measurement and reason; the sharp-constant program is now single-tracked. The
prize is not proved.**
