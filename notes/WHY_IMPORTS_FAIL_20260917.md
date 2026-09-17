# Why structure-theory imports fail: three of them, one cause

*2026-09-17. Harness `experiments/ns1003fb_noimports.py` (`PASS N1 … N3`). A negative, proved. Its
value is that it closes a class rather than an instance — three imports, one fact. `(K1)`, `(KS)`
and the prize are not proved.*

---

## 0. Repo check first

- **`(KS)`** is the corpus's own *"single highest-leverage open statement"*
  (`HANDOFF_NS1003:809`), and it is **already written semilinearly**: *"the `σ_3`-**semilinear**
  butterfly system pins `N_V = e_1(V)\overline{e_1(V)}`"*. `THE_SYNTHESIS` §618: it needs **a descent
  with a monovariant**.
- **One monovariant is already closed negative** — `THE_SYNTHESIS:767`: *"`[X]` `(KS)` from S142's
  mass quantization — closed, negative. It is a genuine monovariant, but a **conductor** induction
  for **`j = 3` alone** (the cube cocycle `c(f) = f³+σ₃(f)`), inside the **mod-2 shadow**, with **no
  archimedean ingredient**."* So a working monovariant must be `j`-indexed, all `j`, and reach past
  mod 2.
- *(And `c(f) = f³ + σ₃(f)` is exactly the `C` of `THE_CORNER_LAYER` — more already-worked ground.)*
- `φ`-module / Frobenius module: **0 hits**; Dieudonné 2; isocrystal 1. The 26 "F-crystal" hits are
  683 `crystalline` + 22 `half-crystal[line]` — the campaign's own word, not Dieudonné's.

## 1. The fact

In `K = ℚ(ζ_H)`, `H = 2^{k+1}`: **2 is totally ramified and `K` is CM.**

> `[K:ℚ] = φ(H) = h`, `v(2) = h`, so **`e = h = [K:ℚ]`, `f = 1`**, residue field `𝔽_2`, and complex
> conjugation `κ ∈ \mathrm{Gal}(K/ℚ)`.

Verified `k = 2…6`.

## 2. Three imports, killed

**N1 — no place-based separation** (`ns1003es`). `κ` lies in the decomposition group of **every**
place: at archimedean places it *is* the local conjugation; at the ramified prime
`\overlineπ = −ζ^{−1}π` is an associate. So every instrument factoring through `|·|_w` is constant
on conjugation-symmetric data. **147 520/147 520.**

**N2 — no quaternionic structure, hence no spinors.** A semilinear `J(x) = λ\bar x` has
`J² = N_{K/K⁺}(λ) = λ\barλ`, which at every real place of `K⁺` is `|τ(λ)|² > 0` — **totally
positive**. So `J² = −1` is impossible: **only the real branch exists**. Quaternionic/symplectic
structures are what produce spinorial phenomena, so the corpus's banked *"the model has **NO
FERMIONS**"* (R50, task #93), reached by auditing a particle dictionary row by row, has a **one-line
cause**.

**N3 — no Frobenius, hence no `φ`-modules and no slopes.** Total ramification makes the residue
extension trivial, so **Frobenius `x ↦ x²` is the identity on `𝔽_2`** and inertia is the whole
decomposition group. **`σ_3` is an element of inertia, not a lift of Frobenius.** A `φ`-module needs
a Frobenius; there is none. So Dieudonné–Manin slopes and the slope-filtration machinery are
**vacuous** here.

> ### N3 is the one that costs something. `(KS)` asks for a **monovariant**, and **slopes are the canonical monovariant of a semilinear operator**. They are unavailable, and not by accident — the arithmetic forbids them.

## 3. The pattern

Every import that supplies a canonical invariant needs one of:

| import | needs | status |
|---|---|---|
| valuations, heights, energies | a place separating `x` from `\bar x` | **N1** — none exists |
| spinors, Clifford, Majorana | a quaternionic twist | **N2** — none exists |
| `φ`-modules, slopes, isocrystals | an unramified direction (Frobenius) | **N3** — none exists |

**Total ramification plus CM removes all three at once.** What survives is exactly what `ns1003es`
identified as the sighted face: **combinatorial instruments** — counts, Lam–Leung, Kummer carries —
because they need none of the above. The Klein gate (`ns1003ex`) is the one result in this chain
built entirely from them, and it is also the only one that is unconditional at every conductor.

## 4. A terminology correction

`κ` is **semilinear**, not *antilinear* — antilinear is the `ℂ`-specific case of the same notion
(Wikipedia, *Antilinear map*: *"the class of semilinear maps generalizes the class of antilinear maps
by generalizing the field"*). An earlier note of mine reported *"antilinear: 0 hits — the one absent
term"* and implied the viewpoint was new. **It is not**: `semilinear` has 17 hits and is the language
`(KS)` is already stated in. The absence was a wrong-word search.

## Fence

§1 is standard (`ℚ(ζ_{2^m})/ℚ` totally ramified at 2). §2's N2 is a proof plus a search over small
`λ` at `k = 2,3,4`; N3 is a proof; N1 is cited from `ns1003es`. §3's table is a **reading**, not a
theorem — it claims these three imports fail for these reasons, not that no import can ever work.

**The prize is not proved.**
