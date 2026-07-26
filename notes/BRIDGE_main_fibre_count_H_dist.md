# Bridge: H_dist / M◦ meets the fibre-count and sixth-moment restatements

*2026-07-26. After merging `origin/main` (Theorem M, Formulas 7–12, Newton fibre count)
into the H_dist / obstruction thread. One page on what changes for the proof direction.*

---

## 1. What main added (the usable map)

| item | content | tag |
|---|---|---|
| **Theorem M** | `R₃ = p⁻² Σ \|S(u,v)\|⁶` with `S(u,v)=Σ_{x∈μ_n} e_p(ux+vx²)` | **[THM]** |
| **Cor M′** | Conj:SA ⟺ `Σ\|S\|⁶ = O(n³ p²)` (genuine equivalence) | **[THM]** |
| **Fibre count** | `Exc = 2 Σ_{A≠B, same (e₁,e₂)} o(A)o(B)` | **[THM]** |
| **k=2** | `Exc₂ = 0` unconditionally (no free `e₃`) | **[THM]** |
| **Formula 11** | `Exc = O(n²) + #{surviving fold-lifts}`; branch `A²=B²` is `O(n²)` via `Z₃≤n²` | **[THM]**+**[MEASURED]** |
| **Diagonal** | Formulas 7–8 close `W_perm` exactly; Conj:SA is purely off-diagonal | **[THM]** |
| **Prop D** | char-0 condensate empty ⇒ Exc is pure gas | **[THM]** |

Measured on full windows at `n=16,32`: **every colliding fibre has size exactly 2**
(`exc_as_a_newton_fibre_count.md` §3). That is the same phenomenon as our `h_max=2`.

---

## 2. How this sits with H_dist / M◦

Our thread proved:

```text
H° (N ≤ 12)  ⇒  R₃ ≤ 12 n³  ⇒  Exc ≤ 6n³+9n²−4n  ⇒  Conj:SA with C=7 .
```

Doubleton half of H is elementary; distinct half is H_dist; obstruction reduces H_dist
to **Lemma M◦** (`P⁺(M_n^◦)<n²` on pairwise-disjoint triangles). Unrestricted Lemma M
is **FALSE**.

Main’s fibre count says the same target without needing a uniform fibre bound:

```text
Conj:SA  ⟺  #{ colliding unordered pairs } = O(n³) ,
```

since each pair contributes a bounded weight `2o·o′ ≤ 72`. Birthday already predicts
`~n²` pairs; the slack is a factor `n`. So **H_dist is sufficient but not necessary**
for Conj:SA on this restatement: large fibres would still be fine if rare.

Formula 11 is a third equivalent packaging:

```text
Exc = O(n²)  +  #{surviving sign-lifts of level-(n/2) sum-collisions} .
```

The first term is unconditional. Conj:SA ⟺ the lift count is `O(n³)`.

---

## 3. Revised proof direction (priority order)

1. **Formula 11 lift bound (preferred for general `n`).** Bound surviving lifts of
   `μ_{n/2}` sum-collisions by `O(n³)`. Avoids Lemma M◦; reuses fold structure already
   banked. Same factor-`n` slack as the cosine route (`W_off`).

2. **H_dist / Lemma M◦ (still live, sharpens C=7).** Proves fibres have size `≤2`, which
   main measured and listed as the n=64 check. Gives the occupancy form of Conj:SA with
   an explicit constant. Gate remains M◦ after the unrestricted-M counterexample.

3. **Sixth-moment / Jacobi route (analytic parallel).** Cor M′ is the cleanest statement
   for literature transfer (OSV, HBK). Pointwise `|S|` bounds are measured false; need
   moment methods. Formula 12 factorises `E₃(μ_n)` but the extension to `S(u,v)` (twisted
   quadratic) is open.

4. **Do not chase:** unrestricted Lemma M; Ising/criticality framings that vary `n`
   instead of `γ=w/n` (superseded on main); fermionic twist (`Exc^χ=Exc`, empty);
   pointwise Gauss-sum `η≥1/4`; **definite-form / Gauss-circle geometry as a route to
   Theorem H** (`energy_shell_ellipse.md` §3.2 — `h_max` grows in the archimedean model,
   so the mechanism cannot give `h_max ≤ 2`).

**New geometric anchor.** `energy_shell_ellipse.md`: fixing `(e₁,e₂)` fixes the moment of
inertia `I`, the configuration sits on a circle (plane `ΣX=0` ∩ sphere), and each triple
gives three representations of `m = 6I` by the definite form `X²+3Y²`. Over `ℤ` this proves
`R₃ ≍ N³ log N` — Conj:SA's shape is the subgroup analogue of a theorem, asked one log
sharper. Mod `p` the shell becomes a torus of order `p − χ(−3)`; positivity is the only
thing lost, and its replacement is the density `n²/p ≍ 1`.

---

## 3b. Post-merge corrections `[MEASURED]`

Main's §5 quantisation ask was executed: **`Exc ∈ 9·2^ℤ` is FALSE at `n=64`**
(`p=14657 → 9·2⁸·5`, `p=15809 → 9·2⁸·7`). Do not build on the 2-adic reading.
What survives at `n=64` on all 49 window primes: the fibre-count identity (49/49),
every colliding fibre of size exactly 2, and `#fibres ≡ 0 (mod n/2)`. See
`BRAINSTORM_2026-07-26_postmerge.md` for the ranked directions and two new
attack exclusions (no sparse-spike route to the 6th moment; no geometric route to
Theorem H).

## 4. Immediate next checks

- Re-run fibre-size-2 + `Exc∈9·2^ℤ` at `n=64` (main’s §8 ask; we already have
  `h_max=2` on all 49 window primes via `verify_thmH_window.py`).
- Attack Formula 11 lifts: classify when a level-`n/2` sum-collision lifts under a
  sign pattern to a level-`n` `(e₁,e₂)`-collision.
- Keep M◦ non-extension as a side attack on the sharp `C=7` occupancy theorem.
