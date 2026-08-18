# THE PRIZE — ROUND 315 (computed): **the findings adjusted for factoring — the lattice adjusts perfectly and the objective does not**: with `(p,α) \to (N,m)` our relation lattice **is** the NFS base-`m` polynomial-selection lattice (315-A, verified: every LLL row satisfies `f(m) ≡ 0 \bmod N`), and it buys **exactly nothing** — LLL returns `\max|c_i|` equal to base-`m`'s to `0.00` bits at six parameter sets, because `λ_1 = \det^{1/(d+1)} = m` is achieved in closed form by writing `N` in base `m`; and the reason no adjustment can help is a **sign** (315-B): every lever we built **minimises** the AM–GM defect `Δ`, and factoring — NFS relation collection and polynomial selection alike — needs `Δ` **maximised**, so the road of increasing degree is already built (`d=2` = CFRAC, `d=5,6` = NFS at `L_N[1/3]`, `d≥3` general = circular) and its optimum is fixed by the very anti-flatness tradeoff `Δ` measures

**2026-08-18.** Instruction: you don't have to use our ideal lattice, take our findings and adjust
them as needed. Ring, degree, modulus, alphabet and transform size were all treated as free.

---

## 1. 315-A — the third incarnation of the same matrix

| | modulus | root | dim | short vector means |
|---|---|---|---|---|
| the prize | `p ≈ 2^{255}` | `α` of order 256 | 128 | a ternary relation that must **not** exist |
| Ideal Lattice Challenge (312-E) | `\det ≈ 2^{10d}` | root of `Φ_n` | `d` | the challenge answer |
| **NFS polynomial selection** | `N` | `m ≈ N^{1/(d+1)}` | `d+1` | `f` with `f(m) ≡ 0 \bmod N`, small coefficients |

`experiments/prize_round315_nfs_polyselect_20260818.py`:

| `\log_2N` | `d` | `\log_2 m` | base-`m` | LLL | gain | `f(m)≡0`? |
|---|---|---|---|---|---|---|
| 96 | 3 | 23.79 | 23.79 | 23.79 | **0.00** | ✓ |
| 96 | 5 | 15.98 | 15.98 | 15.98 | **0.00** | ✓ |
| 128 | 5 | 21.30 | 21.30 | 21.30 | **0.00** | ✓ |
| 159 | 5 | 26.43 | 26.43 | 26.43 | **0.00** | ✓ |
| 192 | 5 | 32.00 | 32.00 | 32.00 | **0.00** | ✓ |
| 192 | 7 | 23.92 | 23.92 | 23.92 | **0.00** | ✓ |

All three columns coincide: **T1's floor is achieved in closed form** by writing `N` in base `m`.
The exact opposite of the prize, where the question is whether the floor `p^{2/h} = 16` is *not*
achieved and 108 bits of realizability stand in the way. This is why real polynomial selection
optimises root properties and skewness rather than coefficient size.

## 2. 315-B — the sign

`Δ(v) = \tfrac d2\log_2\|v\|^2 - \log_2|N(v)| ≥ 0`, zero at flatness.

- **We minimise it.** T1's window, T3's *shortest = flattest*, T4's hill-climb, and the prize
  condition `|N(D_ε)| ≥ p` at `\|ε\|^2 = 16` are all demands for flatness.
- **Factoring maximises it.** NFS wants `|N(a-bα)|` *small* for a given size — maximal anti-flatness
  — in both relation collection and polynomial selection.

> ### **315-B.** Same functional, opposite extremum. Adjusting the ring cannot change a sign.

And the degree axis is fully occupied: `d=2` imaginary = Cornacchia/Euler (needs `\sqrt{\cdot}\bmod N`,
circular); `d=2` real = **CFRAC**, `L_N[1/2,\sqrt2]`, a real algorithm; `d=5,6` = **NFS**,
`L_N[1/3]`; `d≥3` general norm equations take the factorisation as *input*; `d=128` gives
`\|v\|^2 ≥ 2^{32}` for a 2048-bit `N` and a fold-MITM cost of `2^{1280}`. The optimum `d=5`–`6` is
the crossing point of the anti-flatness tradeoff itself.

## 3. What survives

- **`Δ` as a polynomial-selection score**, against Murphy's E. Live, cheap, well-baselined by
  CADO-NFS — and **expected to lose**, because E already contains the size term and adds the root
  term `Δ` cannot see. Worth writing down either way. **Not run.**
- **314-A restated**: Shor = quantum order-finding (the odd part `m`, where all entanglement is)
  + classical Miller extraction (the 2-part). Our law says the split of the work matches the split
  of the period exactly. A decomposition of a known algorithm, not a new one.
- Nothing else. `T2`, `T5`, the character-sum counter and the fold-MITM all need a small alphabet and
  a linear relation; factoring supplies neither, and its one linear-algebra step is polynomial
  already.

## 4. Graveyard (313–315)

de-entangling period finding → Griffiths–Niu, standard. Fold on `ℤ[ζ_n]/(N)` → Bach–Shallit, needs
`Φ_k(p)` smooth, `Φ_{256}(p)` is 131 000 bits. Class group / Hallgren → a peer of Shor. SNFS via
`Φ_n(2)` → since 1988. MITM on digits → not a knapsack. Two norm representations → sound, but every
degree is circular or already an algorithm. LLL on the polyselect lattice → **0.00 bits** (§1).
Character-sum counting → `O(N)` against trial division's `O(\sqrt N)`. Coppersmith → no field.

## Fences

- 315-A is measured at `96`–`192` bits, `d ≤ 7`; the conclusion follows from
  `\det^{1/(d+1)} = m` and the measurement confirms an argument rather than standing alone.
- **315-B is a sign observation, not a theorem.** Strong heuristic; not a proof that no adjustment
  helps.
- §3's `Δ`-vs-Murphy's-E test has not been run.
- Citations flagged, none verified this round: Kleinjung; Bai–Bouvier–Kruppa–Zimmermann; Murphy;
  Morrison–Brillhart; Cornacchia; Simon; Fieker–Jurk–Pohst; Miller 1976; Bach–Shallit; Hallgren.
- Nothing here factors anything or weakens RSA. No subagents, no workflows, no ledger claims.

**The prize is not proved.** The adjustment asked for has an answer: **the lattice was willing, the
objective was not.**
