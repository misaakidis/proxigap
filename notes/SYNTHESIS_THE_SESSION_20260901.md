# SYNTHESIS — THE SESSION (S155 → O008): the archimedean chart closed, the Boolean chart opened and then found to be `SAFETY.md` §§4–5 in costume, and — from the smallest object — **the Gaussian spine is a group and the ε certificate is a character of it**

**2026-09-01.** Successor to `SYNTHESIS_THE_BOOLEAN_LANE_20260901.md`, which
covers O001–O006 only and predates the audit that reframed the lane. **This note
is the session's single statement.** Operative documents unchanged: `SAFETY.md`
(normative), `SAFETY_CHAIN.md`, `SAFETY_2ADIC.md`, `THE_BOOLEAN_CHART.md` (the
lane's own, now bannered). Harnesses: `experiments/s155_*.py`,
`experiments/o00{1..6,8}_*.py`.

---

## 1. THE ARC

**S155** closed the archimedean chart — *darkness is a congruence, and a
congruence has no archimedean size.* **O001** opened the Boolean/ANF chart to
answer *"then which chart does the residual live in?"*. **O002–O006** built the
depth chart and reduced the mixed-member kill to two explicit bits with a proved
ceiling. **O007's audit** found that apparatus is `SAFETY.md` §§4–5 independently
re-derived, and refuted the residue family the approved plan rested on.
**O008** — following the user's *"always study the smallest object, see from
below where everything is clear"* — went to the smallest object in sight, the
spine equation itself, and found the structure the whole lane had been missing.

## 2. THE RESULT `[P + T]` — the spine is a group, the ε bit is a character

`SAFETY.md` §4 (S001) proves `B ∪ (B+h)` is a phase member at conductor `2h` ⟺
`σ₃(f) = f³` in `R_g = 𝔽₂[x]/(x^g−1)`, `f = e₁(B)`, and records the counts
4 / 24 / 240. It does **not** record what the solution set *is*.

> ### (i) `𝒦_g := \{f ∈ R_g^× : σ₃(f) = f³\}` is a **subgroup** of `R_g^×`.
> `σ₃` is a ring automorphism (3 is a unit mod `g`), so `L(f) = σ₃(f)·f^{−3}` is a
> group homomorphism and `𝒦_g = \ker L`. *(One line. Exhaustive closure verified
> at `g = 4, 8, 16`.)* `|𝒦_g| = 2^3, 2^5, 2^8, 2^{11}` at `g = 4, 8, 16, 32` `[M]`.

> ### (ii) The ε-certificate bit is a **character** of that group.
> For `f ∈ 𝒦_g` write `c(f) = f³ + σ₃(f) = (x^g{+}1)·R_f` in `𝔽₂[x]` — the division
> is exactly the spine condition. Then `b_0(f) := R_f(1)` **is** `SAFETY.md` §5's
> ε bit (verified), and **`b_0 : 𝒦_g → 𝔽₂` is a homomorphism**:
>
> `σ₃(f) = f³ + c(f)` ⟹ `c(fg) = f³c(g) + g³c(f) + c(f)c(g)`; divide by `(x^g{+}1)`
> and evaluate at `x = 1`, where `x^g{+}1` vanishes and `f(1) = g(1) = 1` (units
> have odd weight) ⟹ **`R_{fg}(1) = R_f(1) + R_g(1)`.**
>
> *(Proved. Verified on all `|𝒦_g|²` pairs: 64 / 1024 / 65536, zero failures.)*

> ### (iii) `c(x^b) = x^{3b} + x^{3b} = 0`, so the monomial subgroup `⟨x⟩ ≅ ℤ/g` lies in `\ker b_0`.

> ### (iv) Hence, whenever `b_0 ≢ 0`, it is **surjective**: the ε certificate kills **exactly half** of `𝒦_g`, and the packet stratum's ε-residue has size **`|𝒦_g|/2 − g`**.

| `h` | `\|𝒦_g\|` | census (spine, mass ≥ 6) | killed | residue | `\|𝒦_g\|/2 − g` |
|---|---|---|---|---|---|
| 8 | 8 | 4 | 4 | **0** | 0 |
| 16 | 32 | 24 | 16 | **8** | 8 |
| 32 | 256 | 240 | 128 | **112** | 112 |
| 64 | 2048 | 2016 | 1024 | **992** *(predicted)* | 992 |

The residue column reproduces, from group theory alone, the three numbers this
session had measured independently by enumeration; the `h = 64` row is a
prediction. The census column reproduces S001's 4/24/240 and S042's **2016**.

**Why this is the "smallest object" payoff:** the lane spent five rounds
enumerating members. The spine equation is one line, its solution set is a group,
and a three-line character computation gives the ε certificate's exact reach at
every conductor — no census required.

## 3. WHAT ELSE THE SESSION ADDED

`[T]` **S155's Parseval identity** `Σ_σ|σ(e₃)|² = h‖D‖²` and the **saturated
pinch** (the archimedean place priced at one Kronecker stratum) · **the
certificate ceiling** (O005): `[Z²]Ψ(e_u) = (u \bmod 2) + a_2 + b_2`, so every
**mixed** member has `d_S = 2` exactly — the depth ladder is two rungs on the
entire (MK) case · **`|P₁| = (m−4)P₂₂`** exactly over `ℤ`, a ℤ-refinement of
S145's mod-2 ring identity · the two bits as lattice counts on the block · the
two-bit chart's coverage, 32/40 at `h=16` and 192/240 at `h=32`, both exhaustive.

`[M]` **coset-evenness** `v(ē₁) ≥ h/4` — the *mass-uniform* strengthening of
`SAFETY.md` §1's clustering bound (which is `h/4` at mass 6 and decays above) ·
**the mass-8 law**: `m ≡ 6 \bmod 8` ⟹ killed; four test sets, zero violations.

`[X]` refuted in-round: S155's `w \bmod 4` law · O003's record-parametric floor ·
O003's kernel-formula generality · O007's residue family · O008's jump-set
formula for `|𝒦_g|` (predicted 2^13 at `g=32`, actual 2^11).

## 4. WHAT IT RE-DERIVED — the ledger, owed and paid

| this session | already banked |
|---|---|
| packet phase ⟺ `m_B³ = σ₃(m_B)`, counts 8/32/256 | **§4 Gaussian spine `[T]` (S001)** — 4/24/240 excluding monomials |
| Type-I cancellation; content = pair-collision `Q` | **S125 packet surgery** |
| `Q(x) = φ(x²)φ(x) − φ(x³)` | S046's `Ψ = e₂·id + e₁·\mathrm{Frob} + σ₃` |
| the rung-0 bit | **§5 ε certificate `[T]`** (verified identical, 40/40) |
| O004's `d_S` comparison | **§5 Depth certificate `[T]`** |
| O003's mechanism half | **§3, S038–S039** |
| 2016 spine members at `h=64` | **§7, S042** |

## 5. THE METHODOLOGICAL FINDING — the session's real bequest

Four corrections in one arc, one cause: **the audit was run after writing.** The
gate that fixed it — **audit → derive → falsify → pin scope** — was first run in
order at O007, which caught a duplication *before* publishing a claim, and again
at O008, where it separated a genuinely new theorem from S001's banked content.
The corpus's standing fence should be read as *run `SAFETY.md` §§1–5, 5½ first,
not last.*

## 6. WHERE SAFETY(3) STANDS

Unchanged: **(MK) on mixed members**. The depth chart is provably exhausted there
(§3's ceiling: two rungs) and reaches 80 %. §2 now says exactly how far the first
rung reaches on the packet stratum — **half, always** — so the residue is an
index-2 subgroup of `𝒦_g` modulo monomials, not a shapeless remainder.

Named next targets, neither touched by this lane: `SAFETY.md` §5's **pushdown**
(`[T at h=32]`, *"one half-size test kills all 656"*) and §7's **folded carry
law** `\mathrm{fold}(Q) ∉ \mathrm{im}(\mathrm{fold}(A))`. The obvious O-lane
question §2 opens: **is the second rung `b₁` also a class function on `𝒦_g`?** It
is *not* a homomorphism (measured), which is why the two rungs behave differently.

## 7. FENCES

§2(i)–(iii) are **proved**; `|𝒦_g|` itself is `[M]` (no formula — the natural
guess was refuted at `g=32`) and the `h=64` row is a **prediction**, not a
measurement. §3's `[M]` items carry their own scopes. Clearing the two bits is
**necessary** for darkness, never sufficient. The `h=32` non-packet middle masses
remain unenumerated.

> **FORWARD (O009, `notes/PRIZE_PROOF_O009_20260901.md`):** the minimal object is now
> described — `𝒦_g = ℤ/g × (ℤ/2)^{r}`, `r = 2(\log_2 g − 2)`; `b₀` is a linear form and
> **`b₁` is a quadratic form with symplectic polarization** (the Arf/Brown setting, now
> live); the certificates' residue is `g(2^{r−2}−1)` = 0, 8, 48, 480, 4032. §6's open
> question — *is `b₁` a class function?* — is answered: it is quadratic, not linear.

**Safety(3) is not proved; the prize is not proved.**
