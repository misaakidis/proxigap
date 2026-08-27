# PRIZE ROUND 588 — THE ARITHMETIC DECODE OF THE PAIR, RUN DIGIT BY DIGIT: digit 1 KILLS the splits `(3,3), (2,3), (3,2)` mod 4 outright and pins four more classes; digit 2 delivers the first pins on the residue's own splits (`(0,2)`: `o_A` even; `(1,1)`: odd-counts agree at bit 1); the DIGIT–DEPTH CORRESPONDENCE — each doubling of the digit index reads ONE MORE BIT of the support, so the decode descends the children's own Merkle trees; and the TWO-PHASE structure: a Boolean window (digits `< h'`), then the sign window

**2026-08-27. Symbolic round, R587 continued — no experiments, by request.** R587 §8(a) asked for
digit 1 of the pair; this round computes digits 1 **and** 2 from the jet machine, in closed form,
with every computation double-checked against the rotation involution of R587 §3(a) (which must
exchange the two equations — it does, exactly modulo the previous digit's condition, at every
digit computed). The outcome is the first watertight instance of the requested picture: the pair,
decoded 2-adically, is a constraint stream that kills or pins mass classes one digit at a time,
and the classes it is slowest on are exactly the residue's. Setting: the merge frame (R586 §1);
the pair is `X₃ = Y₃ = 0` (R581 §3 = B172), on the core `m_A, m_B ≥ 3` (R587 §3(b)).

---

## 1. The jet machine `[P]`

For a child with points `ε_cζ'^{x_c}`, write `[x] := (1−ζ'^x)/q' = x − C(x,2)q' + C(x,3)q'² − …`
(binomial expansion of `ζ' = 1−q'`). Then the locator factors as a **deformation of the
Krawtchouk polynomial of the signs**:

> ### `F_A(t) = K_A(t)·∏_c (1 − q'·w_c(t))`, `K_A(t) = (1+t)^{a₊}(1−t)^{a₋}`, `w_c(t) = t·ε_c[x_c]/(1+tε_c)`.

Expanding to order `d` gives `e_j ≡ E_j − q'D_j + q'²G_j − … (mod 𝔮'^{d+1})` with **integer**
coefficients: `E_j = [t^j]K`, `D_j = Σ_T ε_T·S_T`, `G_j = Σ_T ε_T·C(S_T,2)`, … (`S_T` = the
address sum). The digit-`d` layer carries exactly the **binomial moments of order `≤ d`**. Closed
forms used below (derived by the geometric-series sort of R587 §4):

- `D_j = [t^{j−1}](1+t)^{a₊−1}(1−t)^{a₋−1}(M₁ − M₀t)`;
- mod 2: `E_j ≡ C(α,j)`, `D_j ≡ μ·C(α−1, j−1)` with `μ := M₀ = Σx_c (mod 2)` = the parity of the
  count `o_A` of **odd addresses**;
- mod 2: `G_j ≡ C(α−1,j−1)·τ_A + C(α−2,j−2)·σ_A`, where `τ_A := #\{c : x_c ≡ 2,3 (4)\} (mod 2)`
  and `σ_A := C(o_A,2) ≡ bit₁(o_A) (mod 2)` — **digit 2 reads the addresses mod 4.**

## 2. The extraction principle — every digit is an integer parity, by the antichain `[P]`

If `Z = Σ_{i≤d} q'^i I_i + O(𝔮'^{d+1})` with `I_i ∈ ℤ` and `Z = 0`, then for `d < h'` **every**
`I_i` is even: the term depths `h'·v₂(I_i) + i` cannot collide below `h'` (the strong antichain,
R585 §2), so `v(Σ) ≥ d+1` forces each term down individually. Hence the pair yields one
`𝔽₂`-condition per digit — and since `ε ≡ 1 (mod 2)`, **every condition in the window
`d < h'` is sign-blind: the whole first phase of the decode is a Boolean decode of the two
supports** (B160(iii)/R578, now with the exact mechanism).

## 3. Digit 1 — the kill/pin table `[P; rotation-checked]`

Substituting the jets into `X₃ = 0` and `ζ'·(ii)` and extracting digit 1 (bits `a₀a₁ = m_A`,
`b₀b₁ = m_B` mod 4; `μ, ν` = the two odd-count parities; all mod 2, on the digit-0 locus of
R587 §3(d)):

> ### `(i)₁: μ(1+a₀+a₁+b₁) + a₀b₁ + a₀ν(1+b₀) ≡ 0`  `(ii)₁: ν(1+a₁+b₀+b₁) + b₀b₁ + b₀μ(1+a₀) ≡ 0`

(The rotation `(A,B) ↦ (B, ζ'⁻¹A)`, under which `μ ↦ ν, ν ↦ μ + a₀`, exchanges `(i)₁ ↔ (ii)₁`
exactly modulo the digit-0 relation — the consistency check, verified.) The table over all
digit-0-surviving classes `(m_A, m_B) mod 4`:

| class | verdict at digit 1 |
|---|---|
| `(3,3)` | **DEAD** — `(i)₁` reads `1 ≡ 0`, no moments can help |
| `(2,3)`, `(3,2)` | **DEAD** — `(i)₁, (ii)₁` demand `μ = 0` and `μ = 1` (resp. `ν`) |
| `(0,0)`, `(2,2)` | pinned: `μ = ν = 0` (both odd-counts even) |
| `(1,0)` / `(0,1)` | pinned: `ν = 0` / `μ = 0` |
| `(0,2)`, `(2,0)`, `(1,1)` | **SILENT** — no condition |

Consequences: at parent mass `m ≡ 0 (4)`, the odd–odd splits died at digit 0 and the even–even
survivors are pinned; at odd `m`, half the classes are dead after two digits (B154 killed all of
odd `m` by the norm-difference identity — the decode is re-deriving that sieve internally); and at
the **residue mass `m ≡ 2 (4)`** the surviving splits are exactly `(0,2), (2,0), (1,1)` — on which
digits 0 *and* 1 say nothing. The coupling terms (`a₀ν(1+b₀)`, `b₀μ(1+a₀)`) vanish on every live
class: **at digit 1 the constraint has not yet coupled the children.**

## 4. Digit 2 — first pins on the residue's own splits `[P; rotation-checked]`

Digit-2 layer of `(i)`: `I₂ = G₃^A + G₁^A E₂^B + D₁^A D₂^B + E₁^A G₂^B + D₁^A E₂^B + E₁^A D₂^B`
(and the rotation image for `(ii)`). Evaluated on the three silent classes:

> ### class `(1,1)`: both equations give the **same** condition `σ_A + σ_B ≡ 0`, i.e. **`bit₁(o_A) = bit₁(o_B)` — the two children's odd-address counts agree at bit 1.**
> ### class `(0,2)`: `(i)₂: μ(ν+1) ≡ 0` and `(ii)₂: μν ≡ 0`, jointly **`μ = 0`** (`ν` free); class `(2,0)`: **`ν = 0`** by rotation.

So after three digits every surviving class is pinned and none is unconstrained; the first
genuinely **coupled** condition (children's data linked) appears at digit 2, in the `(1,1)` class —
the odd–odd residue split — and it couples precisely the mod-4 refinement of the two supports.

## 5. The digit–depth correspondence, and the two phases `[P for the correspondence; frame beyond]`

`C(x, i) mod 2` depends on `x` only through its bits up to position `⌊log₂ i⌋`, so the digit-`d`
condition reads the addresses mod `2^{⌈log₂(d+1)⌉+1}`:

> ### **each doubling of the digit index reads one more bit of the support — the arithmetic decode is a breadth-first descent of the children's own Merkle trees**, one support level per digit-doubling: digit 0 = masses, digit 1 = addresses mod 2, digits 2–3 = addresses mod 4, digits 4–7 = mod 8, …

reaching full support information around digit `h'`, which is exactly where the Boolean window
ends (§2) and the **sign phase** begins: from depth `h'` on, the conditions read the integers
`I_d` mod 4, where `M₁ = Σε_cx_c` finally separates from `M₀` (R587 §4) — the κ/Fermat-quotient
layer, B160. The decode has two phases: **Boolean (support) for `h'` digits, then signs.** The
prize-shaped termination statement — *the pair cannot hold through both phases* — is exactly what
B166/B167's finite certificates verify at conductors 32 and 64; this round proves its first three
digits unconditionally.

## 6. Why the residue is the slowest class — now a mechanism, not an observation

The residue's content is the sign word (the campaign's whole history); the Boolean window is
sign-blind (§2); so the residue **must** survive every digit the window can throw until the
support pins accumulate. Digits 0–1 are silent on its splits because their binomial coefficients
vanish there (the same vacuity pattern as R573 §4's Krawtchouk roots at the middles); digit 2 is
its first pin. The eigenline is not deep by accident: it sits in the kernel of the decode's first
phase by construction.

## 7. Fences

§1–§2 are proved. §3–§4 are hand computations from proved formulas; each table entry was checked
against the rotation involution (which exchanges the equations and must map each digit's condition
to the other's modulo the previous digit — it does, in every case computed); **numerical
confirmation is deferred at the user's request** and should be run when experiments resume. All
conditions are necessary-only (a digit of an exact equation); nothing here closes the pair: the
classes `(0,2), (2,0), (1,1)` survive with pins, and the sign phase is not touched. The window
arguments need `d < h'`, i.e. conductors `n' ≥ 8` for digit 2. Nothing here touches the per-prime
side or the assembly.

**The prize is not proved.**

## 8. Next

**(a)** The Boolean phase in closed form for all `d < h'`: the conjectured shape, from §5, is that
the accumulated conditions at digits `2^r..2^{r+1}−1` constrain the level-`r` split of the two
supports — if so, the whole Boolean phase is a single statement about the two support trees, and
its total strength is computable; **(b)** the first sign-window condition (depth `h'`) in closed
form against the pins — the decode's first chance to use `M₁`; **(c)** when experiments resume:
verify §3–§4's tables, and measure how many digits the live classes actually survive at small
conductors (B166/167 predict: finitely many).
