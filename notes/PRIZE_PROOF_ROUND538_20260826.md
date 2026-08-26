# PRIZE ROUND 538 — the meeting is integral or modular-only; freedom is horizon-only; and a reconciliation with `THE_RESIDUE.md`'s existing forms

**2026-08-26. Two banked items plus a correction of my own scoping.** The first is the build/verify
reading of the residue — the sharpest statement of it in the program's own idiom. The second is
the information accounting that derives `a^*` independently of the census. The third part is
housekeeping I should have done first: **checking `THE_RESIDUE.md` before claiming novelty.**

---

## 1. The meeting is integral or modular-only `[P — identification]`

Building runs leaves → root; verifying runs root → leaves; they meet at every rung. The residue
is a statement about **what kind of meeting**:

> ### For a **clean** build the meetings are **integral** — the verifier's descent reproduces the builder's numeral digit by digit, as an identity in `ℤ[ζ]`, with no reduction anywhere.
> ### For a **dirty** build the meetings are **modular-only** — builder and verifier agree after reduction mod `𝔭`, and would *not* agree over `ℤ`.
> ### **The residue is exactly the set of values whose meeting is modular-only.**

Two things follow immediately, and they explain measurements the program kept making:

- **Why the clean census is exactly `p`-independent** (B135: 255 / 8 / 25 at every prime tested) —
  a clean build never wraps, so its arithmetic never touches `p`.
- **Why every instrument is blind to the residue** (B131) — the determinant, the Bellman
  recursion, the fold, the slack law, the carry dichotomy are all descriptions of the *integral*
  meeting. A meeting that exists only after reduction is, by construction, invisible to them.

## 2. Freedom is horizon-only: `a^*−1 = n/\log_2|F|` `[P — accounting]`

The builder controls the leaves; every rung above is **forced** by the fold. And his leverage on
the *certificate* is exactly that choice — the codeword and the quotient in `g = u + V_S·h` are
entirely free and entirely invisible to `γ`. So:

> **freedom is horizon-only (`n` bits, chosen before `γ` is drawn); cost is per-rung (one field
> element per gap condition); and `a^*` is where the builder's bits run out:**
> ### `a^*−1 = n/\log_2|F| = 2^{20}/256 = 4096`, i.e. `a^* = 4097`, `δ^* ≈ 1 − ρ − 1/\log_2|F|`.

This agrees with the structured-census route (B135, `s^* = ⌈\log_2(cn/A)⌉ = 13`) and with the list
threshold (B139) — **three independent derivations of the same rung.** It is the only one of the
three that needs no census at all: a bit budget on one side, a bill on the other.

## 3. Reconciliation with `THE_RESIDUE.md` `[correction of my scoping]`

I proposed banking this session's residue work as new formulations. Checking the canonical file
first — which I should have done before proposing — shows **three of its existing forms are close
cousins**, and the honest accounting is:

| this session | already in `THE_RESIDUE.md` (2026-07-21) | genuinely new |
|---|---|---|
| TIV = ternary vector in `𝔭` | **(R6)** cyclotomic divisibility: `𝔭` divides every syndrome, `≠ 0` in char 0 | the Ring-SIS/SWIFFT **regime inversion** (we expand; hardness is the wrong tool) |
| the spectral parity split (odd ↦ carry, even ↦ descendant) | **(R8)** half-window odd-frequency lift uniqueness `[THM]` | the **generating-function derivation** (B136) and the carry dichotomy's proof via *even polynomial ⟹ antipodal roots* |
| ternary DFT vanishing on a frequency block | **(R5)** split-BCH low-weight codewords | — |
| accidents = norm divisibility | not present | **`|N(v)| ≤ w^{L/2}` by Parseval + AM-GM, attained; weight floor derived; equality = flatness** |
| the exponential-sum diagnosis | §5 excludes exponential sums for a *different* reason (degree `Θ(n)`, completed Weil vacuous) | the **small-subgroup** framing (`N = p^{1/32}` vs the `p^{1/4}` threshold) and the **smoothing-parameter** obstruction |
| build/verify meeting | not present | §1 above |
| `a^*−1 = n/\log_2|F|` | not present | §2 above |

**So the residue was already stated in three equivalent forms a month before this session.** What
this session adds is the *norm* mechanism (which derives the weight floor and explains flatness),
the *diagnosis* of why no general theorem is reachable, and the two items above. The July
formulations are not superseded; they are the same object, and (R8) in particular anticipates the
fold reading exactly.

**A caveat worth carrying forward.** (R8)'s note says the mod-`p` lift multiplicity "is measured
to match the counting heuristic to within a percent." B137's calibration finding says our
toy-scale accident counts are erratic against the same kind of heuristic (0 vs 21, 32 vs 3).
These are different quantities — lift multiplicity vs accident count — but the tension should be
resolved before either number is used in the paper.

## Fences

§1 is an identification, not a theorem; its value is that it explains two measured facts and one
structural blindness. §2 is arithmetic, and its agreement with two other routes is the check.
§3 is a correction of my own scoping and carries no new mathematics. **The prize is not proved.**
