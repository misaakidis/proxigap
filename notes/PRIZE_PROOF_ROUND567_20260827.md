# PRIZE ROUND 567 — the terminal join in **final closed form**: two equations in two ternary vectors (`D`, `σ₃`, and the theta twist); the shallow layer is tautological; the two closing routes stated exactly

**2026-08-27. The terminal `j = 3` question, fully reduced.** The decode-layer identities
(`p_2(A) = D(x)` with `D` the address-doubling substitution; `e_2 = (x² − D(x))/2`; Newton
`6e_3 = x³ − 3xD(x) + 2σ_3(x)`) convert the component system into equations in the encodings
alone. Verified exact, 200/200 (scratchpad `r567_system.py`).

---

## 1. THE TERMINAL SYSTEM `[P; verified]`

For pair-free sheets with ternary encodings `x, y` at conductor `h` (terminal: `h = 128`):

> ### **(I)** `x³ − 3x·D(x) + 2σ_3(x) = −3ζ_h·x·(y² − D(y))`
> ### **(II)** `y³ − 3y·D(y) + 2σ_3(y) = −3ζ_h^{−1}·y·(x² − D(x))`
> with `(I) = 6E_3` and `(II) = 6ζ_h^{−1}O_3` **identically** — the eigenline residue at any conductor **is** this pair of equations, and the terminal `j = 3` cell is closed iff they have no solution in ternary vectors of the residue masses.

All three laws of the sine calculus appear, once each: `D` is the ×2 substitution (L2's additive
shadow), `σ_3` is the ×3 dynamics (L3), and ternary-ness is the archimedean face (L1's height
side). The system is the ×2/×3-independence question (B157) in two variables.

**The shallow layer is tautological, again**: mod 2, `x² ≡ D(x)` identically (the freshman
collapse), so both equations reduce to `0 ≡ 0` — all content is global, as R557 proved for the
ladder and R554's doctrine demands. On the residue, solutions must additionally have both
encodings **circular** (B168), hence lie on the Pell-conic tower (B169).

## 2. The two closing routes

- **Route A (computation)**: the torus-orbit algorithm of B169 — generate circular(64) and
  circular(128) as height-boxed Pell-torus orbit segments (log-lattice enumeration at unit ranks
  7 and 15, norm-equation seeds per conic value), then the `E_3`-lookup join. Finite and
  specified; a substantial implementation, **not executed this round**.
- **Route B (structure)**: kill (I)–(II) on the circular family directly — the encodings are
  `w^e·(\text{cyclotomic unit})`, so both sides become sine-monomial expressions and the system
  asks whether the ×2 substitution `D` can track the ×3 twist `σ_3` on sine-monomials while
  staying ternary at mass ≥ 10; the small masses' failures (B166/B167: zero solutions at `n = 32,
  64` — the joins already **ran and closed** at those conductors) suggest a provable
  obstruction.

## 3. Status of the odd program after this round

| conductor | `j = 3` status |
|---|---|
| ≤ 16 | closed (capacity/B148-era) |
| 32 | **closed, all masses** (B166) |
| 64 | **closed, all masses** (B167) |
| 128, 256 (terminal) | reduced to §1's system on the Pell-conic tower; routes A/B |

Everything else in the odd program (`m` sieves, ambiguity, 3-only law, circular classification)
is proved; the general-`j` machines (B155) route every higher odd cell into the same shape.

## 4. Fences

§1's identities are exact and verified; the "closed iff" statement uses the banked equivalences
(R549's components, B153's small-sheet kills, R551's ambiguity) — all `[P]`. §2's Route B is a
direction, not a result. **The prize is not proved.**

## 5. Next

**(a)** Route B first (the structural kill on sine-monomials — cheapest if it lands);
**(b)** else Route A's implementation; **(c)** the assembly write-up, which is independent and
now the program's longest pole.
