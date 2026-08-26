# HANDOFF — the rigidity route: where R483–R524 was heading, how we diverged, and how to follow it without counting

**2026-08-26.** Written for an agent picking up the *elegant* line of attack. It states the
destination the program was steering toward through R483–R517, the exact criterion that separates
that route from what replaced it, where and why we left it, what the rigidity route has actually
proved (including four results from this session), and the one correction that must be applied
before anything downstream is trusted.

> ### **SUPERSEDED IN PART (2026-08-26).** `notes/HANDOFF_THE_HORIZON_ROUTE_20260826.md` is the
> operative handoff: it carries the method rules, R499's isometry as the destination, and the
> R539–R543 results. **§8 of this document (its open list) is superseded there.** §§0–7 below remain
> valid and are the best account of the arc and of how the program diverged — read them first.

**Read this before `THE_PROOF.md`.** That document is now current on constants (R532–R538) but
carries a wrong slack coefficient — §7 below.

---

## 0. The destination, in the program's own words

`notes/PRIZE_PROOF_ROUND513_20260825.md` is the crystallization. Its one law:

> **Gap telescoping.** A witness is a locator with a **gap** (rung = gap + 1). The fold
> **preserves the gap and halves the mass** … Iterating, every witness telescopes until its mass
> meets its gap — **a corner** — and corners are rigid.

with **two corners** (root: `V = X^a + c`, a coset `t·μ_a`, value a torsor coordinate; horizon:
fully pair-free with a gap, **empty**), **one rigidity**
(`Res(A_U,B_U) = ±∏(u_i+u_j) ≠ 0`, the strong antichain), and the governing ambition:

> *All rungs are rigid because the same resultant is nonzero at every rung.*
> **No counting anywhere: the descent is linear algebra whose determinant is a theorem.**

R516 then evaluated it — census a **staircase**, telescope with the single eigenvalue `½`, answer in
two lines — and deliberately built it **not to depend on the base constant** (`c` inside a bracket
narrower than one staircase step). R517 closed the gate (the staircase is Lucas). At that point the
chain's own remaining list was **★ and writing**.

---

## 1. The criterion — what "no counting" actually means

It does **not** mean "produce no number." CHAIN_PAPER item 15's fourth vacuity theorem forbids that:

> **Digital blindness.** … `𝔮` carries no `p`: **no purely digital argument can bound `ε`.** The
> division of labour is forced — the digital half produces the numerator `L` in `ε ≤ L/|𝔽|`, the
> field the denominator.

and its consequence:

> The census must be **exact**, **algebraic**, and **structural** … *Below Johnson, distance beats
> counting; at capacity, only identities do.*

> ### **So the criterion is: the number comes from an IDENTITY, never an ESTIMATE.** Sort every round by that and the divergence becomes visible.

---

## 2. The arc R483–R524, in three phases

**Build (R483–R516).** Determinant (483) → parity law and renormalization (484–485) →
digits↔levels (486) → unique decodability as unique factorization, bad set as a 2-adic Cantor set
(493) → *"a smooth domain can only collide with itself"* (494) → the seam as **one Bellman
equation**, build/verify its two evaluation orders (500) → slack law (514) → step theorem for all
`(a,u)` (515) → **staircase, eigenvalue ½, two-line answer (516)**.

**Arrival (R517).** The gate is Lucas. Remaining: ★ and writing.

**Consolidation that became correction (R518–R527).** Distribution principle (518); base
(519, **wrong**); splices (521); audit (522, `ρ=½` edge retracted); ★ collapse (523); attack as two
monomials (524); the bridge (525, a genuine gain); **extremality retracted (527)** — *this is where
the safety half reopened.*

---

## 3. How we diverged

R527 reopened safety, and the recovery went **arithmetic** rather than back to rigidity. Sorting by
§1's criterion:

| round | content | verdict |
|---|---|---|
| R532 (B135) | `c = log₂3/2` exactly, `3^{N/2}` verified | **in the spirit** — an exact integer from `ker = (x^h+1)` |
| R533 (B136) | `∏(1−tz) = A(z)B(z²)`; carry dichotomy; `F` **derived** | **in the spirit** — one identity, closed the last fitted formula |
| R535 (B138) | `Bad = (base image) ∪ (free strata)` | **in the spirit** — structural |
| R534 (B137) | `\|N(v)\| ≤ w^{L/2}`, weight floor, flatness | borderline — an inequality, but Parseval + AM-GM, equality case is rigidity |
| **R537 (B140)** | **Gauss sums over `μ_N`, lattice smoothing scale, Poisson calibration, BKZ** | **the drift** — analytic *estimation*, and it concluded *"blocked for principled reasons"* |

> **Diagnosis.** R537 attacked an arithmetic question with analytic tools and got what those tools
> give: no theorem, a dichotomy. R513 would say — do not estimate it; find the identity that makes
> it exact, or the rigidity that makes it empty.

Note also that R513's remaining item (**step 4**, horizon-side telescoping) and R538's remaining
item (norm divisibility at a named prime) are **different problems**. Step 4 was never shown to
fail; it was overtaken.

---

## 4. The boundary that cannot be argued away

CHAIN_PAPER Part II's preamble:

> A `[P₀]` item is **not automatically true mod `p`** — `e_j(T)` may be a `𝔮`-unit and still lie in
> `𝔭`; **Part V pays exactly that price.**

> ### Rigidity owns the **characteristic-zero** half in full. It cannot dissolve ★, because `ℤ[ζ] → 𝔽_p` is one-way.

Do not spend rounds trying. The honest target for this route is: *close the char-0 residue by
rigidity, leaving ★ as the single, isolated, arithmetic obligation.*

---

## 5. What the rigidity route has proved (this session — all four are new)

**(R1) The `j = 1` pencil, closed with no Lucas.** `e_1(T) = Σ_{t∈T}t`, and every antipodal pair
contributes `ζ^c + ζ^{c+h} = 0`, so `e_1(T) = e_1(U)` — **the paired part is invisible to `e_1`.**
Since `ker(ℤ[x]/(x^n−1) ↠ ℤ[ζ_n]) = (x^h+1)`, a vanishing sum of distinct domain points is exactly a
union of antipodal pairs, so `e_1(T) = 0 ⟹ U = ∅`: **pinned.** Then `A ≡ 1`, the locator *is*
`B(z²)`, odd `e`'s vanish identically, even ones read `e_i(D) = 0` — *the same window at index 1,
one level down.* By induction the `j = 1` pencil is pinned at **every** level, so its witnesses are
exactly the coset unions. (This re-proves `τ(1) ⟹ max t = 0` by antichain instead of B71's
"descend then Lucas".)

**(R2) The `t = 2` theorem — B70's measurement becomes forced.** With `|U| = 4` pair-free,
`B(y) = −(ε₁ + ε₃y)`, and reciprocity gives `ε₃ = ε₄·σ_{−1}(ε₁)` with `ε₄ = ∏α_i ∈ μ_n` a unit. The
rung-2 condition at `j = 2i+1` is `ε₁g_i + ε₃g_{i−1} = 0`, i.e.
`ε₁g_i = −ε₄σ_{−1}(ε₁)g_{i−1}`. Since `U` is pair-free and nonempty, `ε₁ ≠ 0` (antichain), so taking
norms:
> ### `\|N(g_i)\| = \|N(g_{i−1})\|` — and at the bottom window (`i = 1`, `g₀ = 1`) **`e₁` of the level-down configuration is a unit.**

*Three ingredients, all rigidity: reciprocity, the antichain, norms.* **Verification is already
banked**: B70 at `n = 32`, `t = 2` gives `j = 3 → 6,528, all with e₁ a unit, 0 exceptions`. And the
split is predicted exactly — `G` is self-inversive so `\|N(g_r)\| = \|N(g_{p−r})\|` with `p = |P̄| = 5`;
`j = 7 ↔ i = 3` pairs `g₃` with `g₂` and `3+2 = 5 = p`, so the condition is **automatic** (B70:
"no constraint", 299,648), while `j = 3 ↔ i = 1` pairs `g₁` with `g₀`, `1+0 ≠ 5`, a **genuine cut**.
The digital half agrees and is needed: `|P̄| = 5` odd ⟹ `e₁(P̄) ≡ C(5,1) ≡ 1 mod 𝔮`, a `𝔮`-unit.
*Digital says it can be a unit; rigidity says it must be.*

**(R3) The `t = 3` boundary — rigidity is provably exhausted, and we know why.** `B` has exactly `t`
coefficients `ε₁,…,ε_{2t−1}`, and reciprocity pairs `ε_r ↔ ε_{2t−r}`:
> ### `t` even ⟹ every coefficient pairs with a **different** one — the relation is a constraint. `t` odd ⟹ `ε_t` pairs with **itself** — a free (twisted-)real direction, and the relation degenerates.

At `t = 3`, `ε₃ = ωσ_{−1}(ε₃)`, and the norm move collapses to a tautology (given
`ε₃ = −ε₁g₁`, the derived relation `ε₁g₁ = ε₅σ_{−1}(g₁)` *is* `ε₃`'s self-conjugacy — circular).
The first digit does not kill it either: `C(6,1) = 6` and `C(6,3) = 20` are both even, so
`ε₁ ≡ h₁`, `ε₃ ≡ h₃ (mod 𝔮)`, and the valuation budget `ord(ε₃) − ord(ε₁) = d₂+d₃` is matchable.
**So from `t = 3` the kill is genuinely digital and needs the second digit or deeper** — exactly
B71's *"all pencil-separation lives from digit 2 onward."*

**(R4) A pencil-free ceiling from the slack law alone.** A free step sends `m ↦ (m−u)/2` with the
descendant at rung `⌈a/2⌉` (B136), so `σ′ = (σ−u)/2 = σ/2 − t`. Termination is `σ′ ≥ 0` (corner) or
`σ′ < 0` (**overshoot — empty**). Hence
> ### `t ≤ σ/2 = (m−a)/2` — a ceiling on the carry grade with **no pencil dependence and no binomial**.

At `n = 32`, rate ½, rung 2 (`m = 14`, `σ = 12`) this reads `t ≤ 6`, and B69's exhaustive maximum
over all pencils is **exactly 6**, attained at the equator `j = 7`. At equality `σ′ = 0`, so the
corner theorem applies and the descendant is a coset.

---

## 6. The division of labour, now sharp

| bound | source | `n=32`, `a=2` |
|---|---|---|
| `t ≤ (m−a)/2` | **slack law + overshoot** — rigidity, pencil-free | 6 |
| `t ≤ 2^{τ(j)} − 2` | **Lucas cascade** (B69/B71) — digital, pencil-dependent | 0 / 2 / 6 |

> **The equator is the pencil where the digital ceiling rises to meet the rigidity ceiling** — the
> index on which Lucas imposes nothing beyond what the slack law already forces. Every other pencil
> is cut below it, digitally.

**Consequence for anyone hoping to eliminate the cascade: you cannot.** For `j ≠` equator the
rigidity bound is simply not tight, and (R3) says why the norm move stops at `t = 2`. Rigidity sets
the envelope; the cascade carves inside it. Plan accordingly.

---

## 7. *** CORRECTION — `THE_PROOF.md`'s slack law double-counts the carry ***

§7 states `σ′ = σ/2 − u` with §6 defining `u = |U|` (equivalently §6's `σ′ = σ/2 − a − 2F`).
Test at `n = 32`, rate ½, rung 2 (`σ = 12`): that law gives `σ′ < 0` for `|U| > 6`, i.e. **predicted
`max t = 3`**. B69's exhaustive measurement is **`max t = 6`** (`j = 7`). A factor of two.

> ### The consistent law is `σ′ = (σ − u)/2 = σ/2 − t`, `t = |U|/2` — which reproduces B69's ceiling at every pencil. Directly: `m′ = (m−u)/2`, `a′ = ⌈a/2⌉`, so `σ′ = (m−u)/2 − ⌈a/2⌉`, agreeing for even `a`.

The carry is charged twice — once through `F`, again through `u`. **The dichotomy `u = 0` or
`u ≥ a` (B136) is unaffected; only the slack coefficient is wrong.** But the slack law is what the
staircase rests on, and §9's "free steps land corner-early, so their contributions are `O(1)` in the
exponent per bracket" was derived at the wrong decay rate (`σ/2 − t` decays *slower* than
`σ/2 − u`). **Re-derive the staircase exponent before quoting any census constant.**

---

## 8. The open items, in rigidity terms

1. **Re-derive the staircase under the corrected slack law** (§7). Highest priority — it is a fix to
   a load-bearing law, and `O(1)`-dust-per-bracket is currently unsupported.
2. **The horizon corner** — CHAIN_PAPER item 49b's open middle:
   > `T` pair-free ⟹ `e_j(T) ≠ 0` for every **odd** `j`.
   Ends are proved (`e_1` by the antichain, `e_{m−1}` by reciprocity, item 28); the middle is open.
   Equivalently on the Pell equation `P(y)² − y·Q(y)² = E_{T²}(y)` with `E_{T²}` squarefree and
   `gcd(P,Q) = 1`: **`Q` has no vanishing coefficient in the prescribed window.** *This is where the
   telescope deposits everything it does not kill.* Smallest open instance: `e₃(U) ≠ 0` for
   pair-free `|U| = 6`.
3. **The `t` even strata** — (R3) says the norm move survives whenever the carry polynomial has no
   self-paired middle. `t = 4` is the next test of whether (R2) extends or `t = 2` was special.
4. **★**, separately and arithmetically (§4). Not this route's problem.

---

## 9. Fences — what not to redo

- **Do not attack a stratum where `σ′ > 0`.** It is mid-descent and no terminal rigidity applies.
  That is why the head-on `t = 3` attempt failed before any algebra was done.
- **Do not try to eliminate Lucas.** §6.
- **Do not re-derive `c`.** It is `log₂3/2` exactly (B135), and R516's architecture makes the answer
  independent of it for any `c ∈ (0.5, 1.0]`.
- **Do not trust `THE_PROOF.md` §7/§9's decay rate** until §7 above is applied.
- **Grep the ~200 notes before claiming novelty.** `e_1(T) = 0 ⟺ T = −T` is banked (R366-G, R368);
  the depth law is banked (B69/B71). (R1)–(R4) were checked against them before being written here.

**The prize is not proved.** This route's honest claim is narrower and cleaner than R513 hoped:
**rigidity owns the envelope and both corners; the cascade owns the interior; and the char-0
residue is one elementary statement about pair-free configurations.**
