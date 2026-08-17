# THE PRIZE — ROUND 239 (analytic): **the Parseval theorem — `N(g) ≤ √P₂(g)`, no constants lost**: the second moment over character tuples is exact, its diagonal is `2^{187.3}`, and the gate drops **`2^{116.2} → 2^{93.7}`-grade (22 bits, the largest unconditional-modulo-one-lemma gain since R226)**; the off-diagonal is a **theta function of the coincidence lattice with Gaussian (binomial-tail) weights `≈ 2^{−1.46 s}`** — both gates are now thetas; the moment floor `√\text{diag}` and the honest 26-bit residue

**2026-08-18.** Instruction: combinatorial techniques, binomial/Pascal, the tangent machinery,
aim at a Gaussian tail. Executed — the Gaussian tail is exactly where the second moment lands.

---

## 1. Theorem 239-A (proved) — the Parseval bound

Detecting the 16 planting products by multiplicative characters (R238's expansion) and applying
Cauchy–Schwarz + orthogonality **with the phases kept until the last step**:

> `N(g) = (p−1)^{−16} Σ_{χ⃗} ∏_j χ̄_j(c_j)·S(χ⃗)`, and
> `Σ_{χ⃗} |S(χ⃗)|² = (p−1)^{16}·P₂(g)`, hence
> ### `N(g) ≤ √{P₂(g)}` — exactly, with `P₂(g) = \#\{(K, K′) : ∏_{y∈K}φ_j(y) = ∏_{y∈K′}φ_j(y) \ ∀ j = 1..16\}` (ordered pairs, diagonal included). ∎

**The diagonal** is `\#K ≈ 2^{187.3}`, giving the unconditional-modulo-off-diagonal bound

> ### `N₁₆ ≤ 2^{93.7}·\sqrt{1 + Θ_{\text{off}}}` — twenty-two bits below the packing bound `2^{116.2}`, for **every** `p` and **arbitrary** nodes.

**The off-diagonal, by Pascal.** A pair with difference vector `e` (support `s`, necessarily
balanced `s⁺ = s⁻ = s/2` — equal sizes — and even) has realization count

> `R(e) = C(128 − s, 63 − s/2)·2^{63 − s/2}`, so `R(e)/R(0) ≈ 2^{−1.46·s}`-grade
> (e.g. `2^{−51}` at `s = 34`) — **a Gaussian/binomial tail in the support**, precisely the
> decay the round was asked to find. Hence `Θ_{\text{off}} = Σ_{0 ≠ e ∈ Λ(ρ⃗) ∩ \text{cube}}
> 2^{−1.46 s(e)}`-grade, a **theta function**. ∎

## 2. Theorem 239-B (proved structure) — the coincidence lattice

`Λ(ρ⃗) := \{e : ∏_y φ_j(y)^{e_y} = 1 \ ∀j\}` is the kernel of `ℤ^{128} → (𝔽_p^×)^{16}`: a
**full-rank sublattice of covolume ≤ ((p−1)/2)^{16}** (the image lies in squares — the
generators are `φ_j(y)²`). Its properties: (i) it is a group — coincidences compose; (ii) by
231-A, `F_e` is nonconstant for every `e ≠ 0`, so membership forces **all 16 nodes into the
`≤ 127`-point set `Z(e) = \{F_e = 1\}`**; (iii) planting `r` independent cube-vectors costs the
adversary `16r` multiplicative equations against 16 node-freedoms — the dimension count allows
**at most one** tuned coincidence direction (heuristic; the rigorous version is a cross-gcd
statement between difference kernels — R233-C's coupled-equilibria machinery at the
difference level); (iv) for **torsion nodes** the tangent rank theorem gives `Λ ∩ \text{cube} =
0` outright — `Θ_{\text{off}} = 0` and `N ≤ 2^{93.7}` there unconditionally (weaker than the
full torsion closure, as a sanity check should be). ∎

> ### Both gates are now theta functions: **(G2)** the log-unit lattice's theta at the Hecke point `≤ \log 7.18`; **(G1)** the coincidence lattice's binomial-weighted theta `≤ O(1)`. One prize, two thetas, two places.

## 3. The floor and the residue (honest)

- **The moment floor**: no power of the moment method passes `√{\text{diag}} = 2^{93.7}` — the
  diagonal is real mass. The 22 bits are the method's entire yield; the remaining
  `94 − 68 = 26` bits cannot come from higher moments and must come from the phases
  (`∏χ̄_j(c_j)` — the marked point's structure, unspent), from completions-level structure, or
  from combining Parseval with packing (the two bounds count differently; their conjunction is
  unexplored).
- **The coincidence lemma** (the round's successor problem): `Θ_{\text{off}} ≤ O(1)` —
  equivalently, the cube-vectors of `Λ(ρ⃗)` of support `s` number `≪ 2^{1.46s}` for all `s`.
  This is a short-vector statement at the split prime, with the adversary tuning the lattice —
  the exact mirror of (G2), and the object 231–233's char-0 machinery was built for.
- R238's `max_{χ⃗}|S|` bound is superseded (it was lossy by the full width of the average);
  its symmetry principle survives as the reason the diagonal, not the quadratic tuple, is the
  true obstruction.

```
The downstairs ledger after this round:
  torsion nodes:      closed (chain);  Parseval sanity 2^{93.7} ✓
  general nodes:      2^{116.2} (packing, unconditional)
                      2^{93.7}·√(1+Θ_off) (Parseval; Θ_off = coincidence theta)
                      budget 2^{68}; moment floor 2^{93.7}; residue = 26 bits + one lemma
```

## Fences

239-A is a complete proof (orthogonality + Cauchy–Schwarz; no grade slop in the inequality
itself; the diagonal and `R(e)` figures are Stirling-grade; universe edge cases — the
`y₀`-pair, `ς < 63` strata — absorbed at grade level as in R226). 239-B(i,ii,iv) are proved;
(iii) is a dimension count, labeled heuristic. The `1.46` decay constant is the entropy
derivative at the prize point (two-decimal grade). The coincidence lemma is open; nothing here
assumes it beyond displaying the conditional bound. **No bound moved in the ledgers — but the
downstairs gate's unconditional frontier is now a second moment away from `2^{94}`, the
off-diagonal is a Gaussian-tailed theta exactly as predicted, and the prize's two halves have
become the same kind of object: a lattice theta that must stay small at one adversarial
point.**
