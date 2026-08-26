# PRIZE ROUND 559 — the base-camp reduction: norms telescope as **iterated Pell forms**, every TIV pushes to a floor divisibility, and the floor has complete coordinates `(±ζ_8^a, η^m, w_8^e)` — the certificate's data is a **finite Pell box**

**2026-08-27. Horizon route, symbolic; executing B161's base-camp program.** The reduction is
built, verified end to end on six test elements (scratchpad `r559_basecamp.py`), and it produced
two emblems on its own: the ladder prime 17 surfacing as `η⁴ = 17 + 12\sqrt2`, and the
Fermat-factor prime 641 surfacing as the odd obstruction of a non-circular element.

---

## 1. The fold-Pell norm tower `[P]`

At every fold step the relative norm **is** the Pell form of the sheets:
`N_{2^k/2^{k−1}}(v_0 + ζ v_1) = v_0² − ζ_h v_1²` — this is B154's `N(s) = x² − ζ_hy²` re-read as
the norm tower's step, with the *next level's root as the form's "2"*. Iterating from conductor
`c` to the floor:

> ### `N_{c/8} = ` the composition of the fold-Pell forms down the tower — and since `𝔭 ∣ v ⟹ 𝔭_8 ∣ N_{c/8}(v)`: **every TIV at any conductor pushes to a floor divisibility of an iterated-Pell-form value.** (The classical Pell form `X² − 2Y²` is the last step's shadow in `ℚ(\sqrt2)`; the banked continued-fraction identity — det of the tower = ∏ carry locators — is the same tower on the transfer side.)

## 2. The floor decomposition — complete coordinates `[P; verified 6/6]`

Since `ℤ[ζ_8]^× = ⟨±ζ_8⟩ × ⟨η⟩` and `𝔮_8 = (w_8)` is principal, any floor element with 2-power
norm factors **exactly and uniquely** as

> `z = ±\,ζ_8^{a}\,η^{m}\,w_8^{e}` — the coordinates `(\text{sign}, a, m, e)`, with `m` — **the Pell index** — read off the archimedean size and then verified exactly.

Measured (norms `N_{32/8}`, exact):

| element | floor norm | coordinates |
|---|---|---|
| R553's counterexample `(1−ζ)(1+ζ²)` | `−w_8³` | `(+, 4, 0, 3)` — Pell index 0 |
| `1−ζ` | `−w_8` | `(+, 4, 0, 1)` |
| `1−ζ³` | `ζ_8^5·η·w_8` | index **1** — the ladder is climbed |
| `(1−ζ)(1−ζ^5)` | `ζ_8²·η·w_8²` | index 1 |
| the `η`-lift | `17 + 12\sqrt2 = η⁴` | `(+, 0, 4, 0)` — **the ladder prime 17 as the coefficient** |
| non-circular `1+ζ+ζ²+ζ^5` | — | **no decomposition: odd part `4·641`** — the Fermat-factor prime as the obstruction |

The last two rows are the theorem in miniature: **circular data lands on the Pell ladder; the
moment an element leaves the circular family, odd primes enter its floor norm — and those primes
are the certificate's subject matter.**

## 3. The Pell index is the residue's floor invariant — cocycle-free but height-boxed `[P]`

For the machine's units (`u_A = C_A/2` etc.), the floor coordinate `m_A` — the Pell index of
`N_{h/8}(u_A)` — is a single integer invariant of a residue solution. Two facts govern it:

- **The σ₃-cocycle cannot see it**: `σ_3(η) = −η^{−1}` makes `η` cancel in *pairs* under the
  `⟨σ_3⟩`-norm, so `N_3(u_A) = 1` constrains only the torsion part `(±ζ_8^a)` — the index is
  cocycle-free (the rank-1 unit lattice is the residue's one modulus).
- **Height boxes it**: `|σ(C_A/2)| ≤ 2m²`-scale at every embedding (explicit integral data — the
  B126 "positional arithmetic" genre), so `|m_A| = O\big(φ(h)\log m / \log η\big)` — **the
  certificate's Pell window is finite and explicit.**

## 4. The certificate, in base-camp form

At a split prime `p`, the floor data is: the order-8 point `g^{c/8}`, hence `\sqrt2 \bmod p` and
`η̄ = 1+\sqrt2 \bmod p`; the certificate's clauses become:

1. **order clause** — the 2-part of `\mathrm{ord}_p(η̄)` (Pell-rank arithmetic, B161; Proth-style
   one exponentiation);
2. **box clause** — the finite Pell box `\{±ζ_8^aη^mw_8^e\}` of §3 must avoid `𝔭_8` (literal
   Pell-number divisibilities: `𝔭_8 ∣ η^m − ξ` type conditions are `p ∣` combinations of
   `H_m, P_m`);
3. **odd-obstruction clause** — the small odd primes that appear in non-circular floor norms
   (the `641`-role) are exactly B156's small-support primes `p' ≤ m`: finitely many exact
   divisibility checks;
4. **non-degeneracy clause** — the mod-`p` Fermat quotient (B161(iii)), the mod-`p` face of the
   `Ψ_3`-ladder (B160).

> ### The user's conjecture is now an architecture: **the per-prime certificate = Pell-rank + a finite Pell box + finitely many small-prime checks + one Fermat-quotient nonvanishing** — every clause literal Pell/Proth arithmetic at the `ζ_8`-floor.

## 5. Fences

§1 is exact algebra (each step banked); §2's decomposition routine is verified on the six stated
elements — uniqueness rests on the classical unit/class facts of `ℚ(ζ_8)`; §3's height box is the
Parseval/height genre (exact integral statements); §4 is the architecture, with the semantic fine
print owed: the box clause's exact contents (which `(a, m, e)` arise from which residue strata)
is the remaining bookkeeping, and pushing forward loses information (a floor divisibility is
necessary, not sufficient — the certificate built this way is a *screen*; the exact per-prime
decision remains the conductor-256 computation). **The prize is not proved.**

## 6. Next

**(a)** Tabulate the box: which `(sign, a, m, e)` the machine's cofactors can produce at the
answer-point parameters (the height bound made explicit); **(b)** the Pell-divisibility form of
the box clause (`p ∣ αH_m + βP_m` tables); **(c)** then the residue's remaining instruments
(B160): the depth-`h` sign rung and the flatness rung.
