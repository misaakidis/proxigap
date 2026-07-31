# Task #197 item 2 -- the B6 audit: species = orbit

**Verdict: B6 SURVIVES IN FULL** (upgraded from R128's PARTIAL — the missing kill-test is now run).

R128 banked B6's mechanism ("a species IS an orbit" — R106: shells = orbits — is the right
shape, genuinely cheaper than any classical account) but flagged: *"the kill-test — does any
banked excitation distinction cut WITHIN an orbit — needs the R50 dictionary audited row by
row, and this round did not do it."* This closes that gap.

## R50 rows checked

- **Mass ladder** (R50.3, survives): species label `m(r) = gcd(r,n)` for band-row character `r`.
- **Hadron/confinement** (R50.4, mechanism survives, number corrected): species label = the
  block-alignment profile of a configuration (which `D|n` it is a union of `mu_D`-cosets for).
- **Photon candidate (i)** (R50, killed row — checked for completeness, not counted toward the
  verdict since the species no longer exists in the surviving model): "a Galois multiplet
  (2048 states)" — already described as an orbit in the original dictionary text.
- Fermions, Higgs, neutrino-as-propagating-lepton: killed/vocab rows in R50 — excluded, since
  there is no surviving distinction left to check for orbit-cutting.

## A proof, not just a check

`is_block_config(A, n, D)` is an exact `AGL(1, Z/n)`-invariant for **every** `D|n`:

- **Translation** (`x -> x+k`) permutes `D`-cosets among themselves — it only relabels which
  coset index `j` a given coset carries; the residue-mod-`B` partition itself (`B=n/D`) is
  translation-invariant.
- **Unit multiplication** (`x -> ux`, `gcd(u,n)=1`) maps each `D`-coset bijectively into a
  single other `D`-coset: since `gcd(u,n)=1` implies `gcd(u,D)=1`, `u` is invertible mod `D`,
  so it permutes the within-coset offsets while every element of the coset lands in the same
  new residue class mod `B`.

Hence the **whole** block-alignment profile — and everything built from it, including
minimal-singlet-size — is exactly orbit-constant, independent of `n` or scale. This holds
before any computation is run.

**Mass ladder is even more immediate**: R106 (item 1a) already proves it by construction —
"the H-orbits on `N-hat` are EXACTLY the 2-adic valuation levels `{m : v2(m)=l}`". Mass
shell `l` *is* the orbit label; it cannot cut within an orbit because it IS the orbit.

## Exhaustive verification

| species | n | scope | orbits | violations |
|---------|---|-------|--------|------------|
| mass ladder | 16 | all characters | (collapses to shells) | **0** |
| mass ladder | 32 | all characters | (collapses to shells) | **0** |
| confinement | 16 | **all** 65,536 subsets (fully exhaustive) | 693 | **0** |
| confinement | 32 | all subsets of size t=0..4 (41,449, exhaustive within scope) | 125 | **0** |

Zero violations in every case, matching the proof exactly.

## Headline

**Species = orbit stands as a theorem for every currently-live excitation in the model's
dictionary.** Mass is orbit-constant tautologically (it IS the H-orbit label). Block-
alignment/confinement is orbit-constant provably (a short structural argument, not just an
empirical finding) — translation permutes cosets, unit multiplication permutes cosets, so
the whole profile is an exact AGL-invariant for every divisor simultaneously, at every n.
The exhaustive computational sweep at n=16 (fully exhaustive) and n=32 (exhaustive within a
feasible subset family) finds zero violations, confirming the proof rather than merely being
consistent with it.

## Files

- `experiments/b6_species_orbit_audit.py` — the script (proof stated in docstring, exhaustive union-find orbit sweep)
- `experiments/results_b6_species_orbit_audit.json` — full data
