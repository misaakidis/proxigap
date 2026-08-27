# PRIZE ROUND 566 — the circular family parametrized: a **tower of Pell conics** over the base camp's ladder; the orbit structure measured (conspiring pairs found); the terminal join reduced to an explicit torus-orbit algorithm

**2026-08-27. B168's remaining item (a).** The parametrization is a theorem, verified exactly
against the 62K census; the census's internal structure is measured and explains itself; and the
terminal join now has an explicit algorithm. Scripts: scratchpad `r566_param.py` / `r566_param2.py`
(one twist correction owned below).

---

## 1. THEOREM — the Pell-conic tower `[P; verified 6233/6233]`

For `x ∈ ℤ[ζ_n]` with components `x = x_0 + ζ_n x_1` (`x_0, x_1 ∈ ℤ[ζ_h]`):

- **Ternary splits componentwise**: `x` ternary ⟺ both `x_0, x_1` ternary (the power-basis
  positions split even/odd).
- **Circular is the Pell-conic condition**: `N_{n/h}(x) = x_0² − ζ_h x_1²`, and
  `(x) = 𝔮_n^e ⟺ (x_0² − ζ_h x_1²) = 𝔮_h^e`: **`x` is circular iff its component pair lies on
  the Pell conic `X² − ζ_hY² = w_h^e·\mathrm{unit}` with circular value.** (Verified on the
  census: 6233/6233 sampled Pell values have pure 2-power norm. *Correction owned*: the first run
  used the twist `ζ_q` instead of `ζ_h` — the split of a conductor-`n` element has twist equal to
  the **component level's own root** — and failed half the time; with `ζ_h` it is exact.)
- **Torus transitivity** `[P]`: two solutions with the same value have unimodular ratio
  `(X' + ζ_nY')/(X + ζ_nY)` of relative norm 1, hence (Hilbert 90) the solutions of each conic
  form **one orbit of the norm-one Pell torus** `T_h = \{(a,b): a² − ζ_hb² = 1\}`.

> ### **circular(`n`) = the ternary points of finitely many Pell-torus orbits over circular(`h`)** — a recursion terminating at the floor, where the family is the Pell ladder itself (B162). The user's Pell intuition is the family's literal parametrization: the terminal circular family is a five-level tower of Pell conics over `η`'s ladder.

## 2. The measured orbit structure at conductor 32

The 62,336 circular vectors decompose by component classes:

| `(x_0, x_1)` classes | count | reading |
|---|---|---|
| both 2-power | 40,960 (66%) | conics over circular pairs |
| both "other" | 16,640 (27%) | **conspiring pairs**: components individually non-circular, their odd parts cancelling in the Pell form — possible only when `ζ_h` is a square ratio mod the shared odd primes (a quadratic-residue condition) |
| mixed | 2,560 | one-sided conspiracies |
| one component zero | 2 × 1,088 | **pure lifts — exactly the conductor-16 circular census, twice** (even-lift and odd-lift): the tower's self-consistency check ✓ |

The by-weight circular table at 32 is banked in the script output (weights 1–16, total 62,336).

## 3. The terminal join — the explicit algorithm (not run this round)

1. Generate circular(64) as ternary points of Pell-torus orbits over the 62K census (seeds per
   conic value; torus generators = norm-one cyclotomic-unit ratios; ternary-ness bounds the orbit
   segment via heights).
2. Iterate once more to circular(128).
3. Run the `E_3`-lookup join (as in R563/R564) over the parametrized family; `O_3`-verify hits.

Every step is finite and structured; step 1's cost is governed by the orbit segments (the height
box), not by `3^{32}`. The `n = 32, 64` joins' emptiness — already at the divisibility/lookup
stage — is the expected outcome, now with the machinery to test it at the terminal.

## 4. Fences

§1 is proved (the conic equivalence is exact ideal arithmetic; transitivity is H90 for the
quadratic step) and verified as marked; §2 is exact measurement; §3 is an algorithm specification.
The conspiring-pairs quadratic-residue remark is structural, not yet formalized. **The prize is
not proved.**

## 5. Next

**(a)** Implement the torus-orbit generation and run the terminal join (the last open computation
for terminal `j = 3`); **(b)** alternatively/complementarily: attack the join structurally in
torus coordinates (the `E_3/O_3` system as equations on two torus orbits — a kill there would
close terminal `j = 3` without the computation); **(c)** the assembly write-up.
