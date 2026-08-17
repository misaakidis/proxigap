# THE PRIZE — ROUND 195: what the norm article was pointing at — **Theorem 195-A** (dual-norm exclusion: no vector is soft on both sides), **Theorem 195-C** (the field-norm floor: **stability is automatic**), and the Floor Lemma resolves into **the discreteness of the unit lattice** — the constant is the regulator

**2026-08-17.** Prompted by *Norm (mathematics)*. Two of the article's central notions — the
**dual norm** and the **(field) norm** — supply, in two lines each, the structure the Floor Lemma
needed. Analytic round; one 10-second verification
(`Q − |N|^{1/m} ≥ 0` to `7·10^{−9}`, equality approached at `h = 4`).

## 1. Theorem 195-A (proved) — dual-norm exclusion

By Cauchy–Schwarz on `(√(c_k q_k}), (√(q_k/c_k))`:

> ### `Q_c(x)·Q_{1/c}(x) ≥ (Σ_k q_k(x))² = ‖x‖⁴` — for every `x`, every `c`.

**Corollaries.** (i) **No vector is soft for both `c` and `1/c`**: `Q_c(x) < ‖x‖² ⟹
Q_{1/c}(x) > ‖x‖²` — the floor layers of a dual pair are disjoint, and 191-B's bookkeeping
splits cleanly. (ii) A `c`-floor vector of flat norm `w` has **dual cost ≥ w²** — floor vectors
are maximally stiff on the dual side. (iii) Equality iff `c` is constant on the support of the
profile.

## 2. Theorem 195-C (proved) — the field-norm floor: stability is automatic

The mode energies of an integer vector multiply to the **field norm**:
`∏_{k=0}^{m−1}|x̂(k)|² = |N_{K/ℚ}(x(ζ))| ≥ 1` (a nonzero algebraic integer; `x(ζ) ≠ 0` because
`deg x < h` and `Φ_{2h}` is irreducible). Hence `∏_k q_k(x) = (2/h)^m·|N| ≥ (2/h)^m`, and AM–GM
with `∏c_k = 1` gives, using `m·(2/h) = 1` exactly:

> ### `Q_c(x) ≥ m·(∏ c_k q_k)^{1/m} = |N_{K/ℚ}(x(ζ))|^{1/m} ≥ 1` — for **every** dispersion with `∏c = 1` and **every** `x ≠ 0`.

**Consequences, each collapsing an earlier open edge:**

1. **The dispersion problem has no stability constraint** — `λ₁(G(c)) ≥ 1` holds automatically
   on the whole covolume-1 torus. The "stable region", its walls, its deep vertices: the
   `λ₁`-constraint was never binding. (`m·2/h = 1` is exact — the constant 1 in the stability
   floor *is* the identity `m = h/2`.)
2. **R191's measured `λ₁`-self-duality (0/10,800 failures) is now a theorem** — both sides are
   automatic.
3. **Equality analysis** = AM–GM equality + `|N| = 1`: `x(ζ)` must be a **unit** *and* its
   `c`-twisted profile flat. 188-A (wall ⟹ cube), the AM–GM certificate, and the
   equality case are all this one line read three ways.

## 3. The floor layer is the unit lattice (the Floor Lemma, resolved in structure)

`Q_c(x) ≤ 1 + ε` now forces, by 195-C, `|N(x(ζ))| ≤ (1+ε)^m ≈ e^{εm}`. At the budget's
`ε = 1/πt′`, `m = 64`: `|N| ≤ 84`. And the campaign already proved (R115-A) that **every ideal of
`ℤ[ζ_{256}]` of norm `< 257` is a power of the ramified prime `𝔮₂`**. So:

> ### The floor layer consists of exactly two populations: **(a)** elements generating `𝔮₂^e`, `e ≤ 6` — the fold's own ramified chain — and **(b) units whose `c`-twisted log-profile lies within `O(√ε)` of flat** (the AM–GM near-equality), i.e. **points of the log-unit lattice inside an `O(√ε)`-ball around `−log c` on the log-unit torus.**

The Floor Lemma's count is therefore **the discreteness of the log-unit lattice**: an
`O(√ε)`-ball contains `≤ 1 + (C√ε)^{63}/Reg` unit points — **the final constant of the chain is
the regulator of `ℚ(ζ_{256})`** — and the worst dispersions `c` are precisely those sitting *at*
a unit-lattice point of the log-unit torus, which is where the adversarial optimizer went
(R194's extremals: on the wall, log-ratio `→ 0⁻`).

## 4. The chain, updated (all elementary; one link left)

```
189-A  ideal lattice = free field on ℤ/h                 [linear algebra]     ✓
195-C  stability automatic; floor forced to |N| ≤ e^{εm} [AM–GM + |N| ≥ 1]    ✓ NEW
191-A  WLOG cold, t′ = 4.6                               [Poisson + duality]  ✓ (now unconditional: no stability hypothesis to dualise)
193-A  log-ratio ≤ πt·E[Q₁ − Q_c]                        [Gibbs entropy]      ✓
194-B  localizes to the floor layer                      [one identity]       ✓
195-A  the dual pair's floors are disjoint               [Cauchy–Schwarz]     ✓ NEW
FLOOR′ Σ_{floor} ‖x‖² ≤ 8h²  =  (ramified chain: ≤ h·2^6-grade, explicit)
        + (units in an O(√ε)-ball: count by 1/Reg, flat norm by the profile)   [one link open]
188-A/195-C=  equality only at unit+flat = the cube      [orbit + Hadamard]   ✓
```

What remains of FLOOR′ is bookkeeping-shaped, not mystery-shaped: (i) AM–GM **stability** (near-
equality ⟹ near-flat profile, with the standard quadratic form of the AM–GM defect); (ii) the
per-unit flat norm `w(u) ≈ h·e^{‖log c‖_∞}`-grade bound against the `e^{−πtv}` suppression;
(iii) the ramified-chain term, finite and explicit. Every ingredient is classical and effective —
**the ineffectivity that haunted every prior route (Hochman, Schmidt, RSD's constant) is gone
from this chain**: `|N| ≥ 1` is absolute, and the regulator is a computable number.

## 5. What dissolved this round

- The stability polytope, its walls and deep vertices (R190 §1, R194 §4's framing): **vacuous** —
  the true feasible set is the whole covolume-1 torus, and the floor is arithmetic (units), not
  polyhedral.
- The "Diophantine approximation to the fixed frame" reading of R194 §4: superseded by the exact
  statement — the approximants *are* the bounded-norm elements, classified by R115-A.
- The last hint of arithmetic-vs-geometric tension: the only arithmetic inputs left are
  `|N| ≥ 1` (one line) and the regulator (one number). The rest is CS, AM–GM, Poisson, Gibbs.

## Fences

195-A and 195-C are complete proofs (two lines each; 195-C verified numerically, equality
approached to `7·10^{−9}`). §3's classification uses R115-A (proved in the corpus) and the AM–GM
near-equality step, whose quantitative form (near-flat profile within `O(√ε)`) is standard but
**not yet written out here**; the unit-ball count and the per-unit norm bound are stated, not
proved — FLOOR′ remains the one open link, now with named classical ingredients. Principality
(189-A) still assumed for the dispersion frame. **No bound moved. The prize is not proved — but
stability turned out to be a theorem, the floor turned out to be the unit group, and the chain's
last constant is the regulator.**
