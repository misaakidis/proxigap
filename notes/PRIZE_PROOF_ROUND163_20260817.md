# THE PRIZE — ROUND 163: how the LO route fits the disjointness framing — it is the effective finitary fragment of all three anchors at once, and it calibrates exactly where the frontier runs: between the last two rungs

**2026-08-17.** Answer to: how does the Littlewood–Offord route (R160) fit the three-anchor /
disjointness placement (R162)? Resolution of the apparent tension ("if the prize is
equi-difficult with three open programs, how is any route fundable?").

## 1. LO theory is a miniature of the disjointness picture

- **Forward Halász** = quantitative anti-concentration = the *mixing/average side*: the
  positive-entropy system's local-limit flatness, made finitary. It aligns with the provable
  column of every anchor (Hecke averages, 143-A, the annealed REM).
- **Inverse LO** (Tao–Vu, Nguyen–Vu: concentration ⟹ GAP structure) = the *rigidity side*:
  structure only via algebraic invariants — the finitary analogue of Rudolph/Ratner-type
  conclusions and of Laurent's torsion-coset confinement. Its extremal object is Sperner's
  middle layer = the crystal.
- **The certificate as dispersion input** = the finitary version of the entropy hypothesis that
  measure rigidity needs (Lindenstrauss's positive-entropy condition): the zero-entropy danger
  of the ergodic anchor *is* the zero-dispersion/GAP case of LO — and in our problem that case
  is handed to the cyclotomic units.

## 2. Why LO is effective where the anchors are not

The three anchors are stuck because their needed conclusions are **sharp** (pointwise at
zero slack). LO's theorems are **lossy** (`poly(n)` factors) — and lossiness is exactly what
makes them effective: Halász's constants are explicit, Nguyen–Vu's inverse theorems are
explicit, Amoroso–Dvornicich's height bound is explicit. The LO route is therefore not an
alternative to the trinity; it is the **intersection of their effective fragments**:

> Halász (the ergodic anchor's effective fragment: anti-concentration) handles the generic
> case; Nguyen–Vu (effective structure classification) reduces the exceptional case to GAPs;
> the cyclotomic-unit/height theory (the arithmetic anchor's effective fragment) resolves the
> GAPs. Each leg lands inside a *different* anchor's effective zone — the frontier is never
> crossed, only circumnavigated.

## 3. The calibration — where the frontier actually runs

The prize's ladder converts slack into feasibility, and the LO route's fit tells us precisely
where effective mathematics ends:

| target | slack over the extremal | regime | LO verdict |
|---|---|---|---|
| rung 4 (`δ = 124/256`, via 140-A′) | **122 bits** | lossy regime | `poly(n)` losses absorbed — **fundable now** |
| rung 3 (`δ = 125/256`, the answer) | **2.85 bits** | sharp regime | needs stability at `(1+ε)` precision — the frontier itself |

> **The effectivity frontier of all three fields passes between the prize's last two rungs —
> one lattice spacing, `1/n = 1/256`, wide.** The prize's designers placed `ε*` so that the
> answer sits on the far side of the frontier by exactly one loop; the second-last rung sits on
> the near side by 122 bits. This is the sharpest statement of the problem's calibration the
> session has produced: `δ = 124/256` is a theorem-in-waiting for current effective
> mathematics; `δ = 125/256` requires a sharp-constant (equality/stability) theorem, which is
> frontier territory in every one of the three fields simultaneously.

## 4. Consequence for the proof program

The disjointness framing does not compete with the LO route; it *explains its scope*: the LO
chain (161's Chain 1) is the correct vehicle up to the frontier, and the remaining step —
rung 3's sharp constant — is the same step in all three languages: sharp stability around the
Sperner extremal (combinatorics) = effective equidistribution at zero entropy (ergodic) =
effective torsion-coset counting at polynomial constants (arithmetic geometry). Whoever proves
any one of these at `(1 + 2^{−2.85}-grade)` precision proves the prize; and the prize, in turn,
is a clean minimal test case for all three.

## Fences

§1–2 are framing statements about named literatures (effectiveness claims: Halász's and
Nguyen–Vu's explicit constants and A–D's bound are standard; none re-derived here). §3's
"frontier between the rungs" is a synthesis judgment resting on: the 122-bit slack (proved
reduction, 140/141), the 2.85-bit margin (proved arithmetic), the LO losses (`poly(n)`,
literature-standard), and the session's measured closures of every sharper elementary method.
**No bound moved. The prize is not proved — and the width of what remains is now stated: one
lattice spacing, straddling the common frontier of three fields.**
