# PRIZE ROUND 502 — the parametric induction, set up and solved modulo the marked residues: the conditional answer theorem

**2026-08-25. Analytical only.** The closed system (B103) is solved by a two-half induction on the
(rung, length) lattice: the **family telescope** (exact, partition, union-free) carries safety;
the **copy chain + floor** carries the attack. The result is a conditional theorem with its
conditions enumerated — nothing hidden. One genuine gap survives, localized to an explicit
parameter band.

---

## 1. The system's induction variables

For length `N = n/2^b`, rung `a`, alive readout `k`: `ℱ(N,a)` (family count) and `β(N,a) =
\log_2\text{Bad}(N,a)` (census exponent), coupled by the clauses C1–C7 (B103). Write
`β_2(N) := β(N,2)` for the **base line** (rung 2), and `s(a) = ⌈\log_2 a⌉` for `a`'s bracket.

## 2. Safety: the family telescope `[induction; every clause proved-modulo-residues]`

**The telescope is exact and union-free** (configurations partition by carry word):

> `ℱ(N,a) = Σ_u \#\{U\text{-words}\}(u)\; ·\; ℱ^{\text{banded}(U)}(N/2, (a+u)/2)`.

**Domination of minimal strata.** Comparing `u` against `u_{\min}` at fixed level: each extra unit
of carry adds `≈ \log_2 N` bits of multiplicity but half a rung, i.e. `Δ/2` extra conditions **at
length `N/2`**, each cutting the banded family by `2^{−χ·N/2}` (the engine at `0`; `χ ≥ μ(1−μ)`,
its floor). Since `χ·N/2 ≫ \log_2 N` at every level of the regime, the sum is dominated by
`u ∈ \{u_{\min}, u_{\min}+2\}` up to a factor `\mathrm{poly}(N)`. Iterating `s` levels:

> ### `\log_2 ℱ(n, a) ≤ \log_2 ℱ\big(n/2^{\,s(a)−1},\, 2\big) + O(\log^2 n)` — the family is its own telescope, to polylog accuracy.

With `\text{Bad} ≤ ℱ` (fibre ≥ 1; the grain factor is a bonus), **safety at rung `a` holds
whenever the telescoped base family fits `A − O(\log^2 n)`.**

## 3. The attack: copies + floor `[proved-modulo-residues]`

`\text{Bad}(n, a) ⊇ (\text{unit})·\text{Bad}(2,\, n/2^{\,s(a)−1})` (exact copies, B85), and the
base census is floored by the staged engine: `β_2(N) ≥ f_c·N` with `f_c` the trie-floor constant
(`≥ ½` from the deep stages alone; `≈ 0.82` with all parity stages).

## 4. The conditional answer theorem

> ### **Theorem (parametric, conditional).** Let `n = 2^ν ≤ 2^{41}`, `ρ = 2^{−τ}`, `A = \log_2(ε^*|𝔽|)`. Define `s^* = \min\{s : β_2(n/2^{s−1}) ≤ A − C\log^2 n\}` and `a^* = 2^{s^*−1}+1`. Assume:
> **(R)** the engine's residue list (alive-bit/delay instantiation per level; banded slice uniformity; the wiring instantiation) — each finite and mechanical;
> **(G)** the positioning condition: `A` does not fall in the top `(1 − f_c/γ_{\text{base}})` fraction of its bracket (`≈ 18\%` of parameter positions at the current floor).
> Then
> ### `δ^*(𝒞) = 1 − ρ − a^*/n`:
> safety at `a^*` by §2 (the telescoped family fits), the attack at `a^*−1` by §3 (the copy's floor exceeds `A`), and every rung in between is decided by monotonicity (item 3). **Off (G), `δ^*` is pinned to one of two adjacent rungs.**

The bracket arithmetic of the attack: `a^*−1 = 2^{s^*−1}` sits one bracket up; its copy base has
length `n/2^{s^*−2}`, floor `f_c·n/2^{s^*−2} = (f_c/γ)·2·β_2\text{-scale} > A` exactly when (G)
holds — the floor constant is what pays, and its current value is why (G) has the width it has.

## 5. What survives, honestly — and it is short

1. **(R), the residue list**: per-level instantiations of proved mechanisms — alive bits (two
   Pascal entries per readout), delays (the column), banded slice uniformity (the nucleus bits),
   the wiring thresholds. Finite, mechanical, and each item verified at the checked lengths; owed
   as a written appendix, not as mathematics.
2. **The (G)-band**: on `≈ 18\%` of parameter positions the floor `f_c ≈ 0.82` is not tight
   enough for the attack one bracket up. Removing it = raising `f_c → γ_{\text{base}}` = **the
   count-digit ranks** — the P2 remnant, now needed *only on that band* (and checkable per menu
   instance: for the prize's four rates and `A = 127`, whether (G) holds is one evaluation each).
3. **Write-outs**: general words (banded category — same telescope), rates `τ > 1` (base-`2^τ`
   digits), the list/interleaved side (same system, more windows), (★), small-`n` sharpness off
   the deployed regime, Lean, paper.

## 6. What this round changes

The closed system is no longer "to be solved": it is solved **as an induction scheme**, with the
solution's validity resting on an enumerated, finite condition list — (R) mechanical, (G)
parameter-positional with an explicit width, and the width shrinkable by exactly one named
quantity (the floor constant). The prize theorem exists conditionally; its unconditional form is
(R)-instantiation plus either (G)-checking per menu instance or the floor upgrade.

## Fences

§2's domination uses the engine-at-0 cut on banded slices — proved at the checked ranks, residue
(R) parametrically; the polylog bookkeeping is standard and absorbed explicitly. §3 is exact
copies plus the floor with its marked status. §4 is conditional exactly as stated — no condition
is hidden, and (G)'s width is an honest function of the current floor constant. **The prize is
not proved unconditionally**; it is proved **modulo (R) and (G)**, with both conditions finite
and named.
