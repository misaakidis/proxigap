# PRIZE ROUND 568 — Route B: the residue collapses to the **Ψ-ratio equation** (one shared element `R`), the Fermat quotient has a **word-linear logarithm** on sine-monomials, and the honest verdict: no unconditional kill — but three new filters for Route A

**2026-08-27. Route B attempted in earnest.** Products: the tightest equivalence yet, a new
homomorphism, and new valuation pins — all verified — but the structural kill did not land: every
reduction (mod 2, mod 3, valuations, sheet parities) is *self-consistent*, confirming that the
system's content is irreducibly global (R554/R557's doctrine). Verifications: scratchpad
`r568_routeB.py` (150 configs, all exact).

---

## 1. The Ψ-ratio theorem — the residue's tightest form `[P; verified]`

> ### `Ψ_3(x) − x·R = −E_3` and `Ψ_3(y) − ζ_h^{−1}y·R = −ζ_h^{−1}O_3` **identically** (`R := e_2(A) + ζ_he_2(B)`), so the eigenline residue is exactly: **`Ψ_3(x) = x·R` and `Ψ_3(y) = ζ_h^{−1}·y·R` with one shared element `R`** — the two sheets' Fermat quotients agree after normalizing by the encodings and twisting by theta: `Ψ_3(x)/x = ζ_h·Ψ_3(y)/y`.

(Equivalent to B160's `Φ(x) = ζ_hΦ(y)` via `Φ = −3Ψ_3/z`; the gain: `R`'s **moment-realization**
is now the second, separate condition — the additive world's irreducible entry point.)

## 2. The Fermat-quotient logarithm `[P; verified]`

> `Ψ_3(ab) = a³Ψ_3(b) + b³Ψ_3(a) − 3Ψ_3(a)Ψ_3(b)` (exact; verified), hence
> ### `L(z) := Ψ_3(z)/z³ \bmod 3` is a **homomorphism** on 3-clean elements — on circular sheets (sine-monomials, B168–169) `L` is **word-linear**: `L(x) = e·L(w) + Σ±L(s(c_i)) + L(\mathrm{torsion})`, computable per generator. The residue's mod-3 shadow is the congruence **`L(x)·x² ≡ ζ_h·L(y)·y² \pmod 3`** — B161's Wieferich/Fermat-quotient certificate layer appearing as a *structural* constraint on the terminal system.

## 3. New pins, and the self-consistency verdict

- **Even-mass circular sheets**: `x = w^{e}μ`, `e ≥ 1` gives `v(Ψ_3(x)) = v(x)` exactly (the
  unit-vs-deep digit split), forcing **`R` to be a `𝔮`-unit**; the sheet masses must then satisfy
  `(α, β) ≡ (0,2)` or `(2,0) \bmod 4` — which is *automatically consistent* with `m ≡ 2 (4)`.
- Every tested reduction — mod 2 (`x² ≡ D(x)` identically), mod 3 (`σ_3 ≡ \mathrm{Frob}_3`),
  valuations, parities — closes tautologically or lands on satisfiable congruences. **The
  ×2/×3-independence core does not yield to place-by-place reductions; it is a global statement,
  exactly as the doctrine says.** Route B, as a one-round unconditional kill: **not achieved.**

## 4. What Route B leaves for Route A

The terminal computation is now **triple-filtered**: candidate sheets must be (i) circular
(B168 — the Pell-conic tower), (ii) satisfy the Ψ-ratio integrality (`x ∣ Ψ_3(x)` with matching
quotients — a valuation condition on the tower), and (iii) satisfy the `L`-congruence mod 3
(word-linear — precomputable per torus orbit). Each filter is exact and cheap on the
parametrization; together they should shrink the terminal join by orders of magnitude relative
to B169's raw algorithm.

## 5. Fences

§§1–2 proved and verified; §3's pins proved as stated; the "no kill" verdict is empirical over
the reductions tried, not a vacuity theorem — a genuinely new global idea could still close
Route B. **The prize is not proved.**

## 6. Next

**(a)** Route A with the three filters (the terminal join, now much smaller); **(b)** in
parallel, the one global idea worth testing for Route B: the `L`-functional's image on the
ternary-realizable part of the torus orbits (finite mod-3 computation at the terminal — if the
image misses the required matchings, Route B closes after all); **(c)** the assembly write-up.
