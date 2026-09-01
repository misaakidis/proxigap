# SYNTHESIS — THE ONE OCTAVE (O008 → O016)

> **SUBORDINATE TO `THE_BOOLEAN_CHART.md`** — the O lane's canonical document,
> current through O018. Where this note and the chart disagree, **the chart wins**.
> This note is kept as the running statement for its own arc.


**2026-09-01, O lane.** This is the lane's **single statement** for rounds
O008–O016. It supersedes nothing normative; `notes/SYNTHESIS_THE_SESSION_20260901.md`
(S155 → O008) remains the statement for the earlier arc, and this note continues
it. The running notes O008–O016 are subordinate to this one.

**Safety(3) is not proved. The prize is not proved.** What changed in this arc is
the *shape* of the open question: it stopped being a census and became a finite
symbolic statement.

---

## 0. THE ARC IN ONE PARAGRAPH

O008–O011 described the packet stratum's minimal object — the spine group `𝒦_g`,
its two kill bits, and TIV as the symplectic plane of the kill form — and ended
in a **negative**: the quadratic refinement is singular, so there is no Arf
invariant and the Gauss-sum route is closed. O012–O014 changed instrument, moved
to the **dual** side, and found that every certificate the campaign has is one
object: a coset-sum functional, i.e. **one fold plus one transposition**. The
growing ladder O012 measured turned out to be an artefact of using a single probe;
with the twist allowed, the certificate is **constant-depth**, and O014 writes it
in closed form.

## 1. WHAT IS ESTABLISHED

**The minimal object and its two bits** (O008–O009 `[T]/[M]`).
`𝒦_g = {f ∈ R_g^× : σ₃(f) = f³} = ⟨x⟩ × E_g`, `E_g` elementary abelian of rank
`2(κ−2)` for `g ≥ 8` (`g = 4` exceptional, rank 1). `b₀` is a character; `b₁` is
quadratic with alternating polarization. Census residues 0, 8, 48, 480, 4032 —
reproducing S041's banked count from structure.

**The collapse** (O010 `[T]`). The block-fold `π` sends the whole spine census
onto the monomials in **one step**; Frobenius is not a section. The RG reading is
exact: the flow reaches its trivial fixed point immediately.

**TIV is the symplectic plane** (O011 `[M]`). `rank β = 2` and `|rad β| = |𝒦_g|/4`
at every conductor — κ-independent. `β(x, f) = b₀(f) + b₀(1)`: **`SAFETY.md` §5's
ε certificate is the symplectic pairing against the one-step rotation.** The
partner is the universal `y = 1 + z^{g−1}`; `rad β ∩ ⟨x⟩ = ⟨x²⟩`. The plane class
is σ₃-invariant and Frobenius-trivial. S111's charge vectors
`1 + z^{g−2^{j+1}} + z^{g−2^j}` are literally elements of `𝒦_g`, at the predicted
depths, and the ladder's `2(κ−2)` filtration jumps are S121's `κ−2` doublets.

**The certificate is a 1×1 or 2×2 minor, and it is a coset sum** (O012 `[M]`).
The Farkas witness never needs weight above 2 in folded coordinates. S089's
*"safety ⟺ some gap minor has odd matching parity"* gains a **size bound**;
S013's *"the exit invariant is quadratic"* gets its sharp reading — the quadratic
**is** the 2×2 minor.

**One fold, one transposition** (O013 `[M]`, O014 `[T]`). In char 2 on a 2-power
cycle there are no frequencies: `R_h = 𝔽₂[z]/(z^h)` is local with a unique
filtration, **depth replaces frequency**, and there are exactly two operations —
`fold` (truncation, down an octave) and `× z^d` (transposition). With both,

> ### **(ONE OCTAVE)** For every phase member there is a `d < h/2` such that `fold(z^d·A)` has a zero row where `fold(z^d·t)` is 1.
> 4/4, 40/40, **656/656** (the full census, O016), 32/32 at `h = 8, 16, 32, 64`;
> **exactly one fold**, κ-independent.

**The closed form** (O014 `[T]`).
`[x̄^s] fold(z^d Ψ(e_u)) = Σ_{j⊆d}( ē₂[s−u−j] + ē₁[s−2u−j] ) + [(s−3u) mod g ⊑ d]`,
and `[x̄^s] fold(z^d t) = Σ_{j⊆d} t̄[s−j]`. Verified exact on every column, every
twist, every member in scope.

## 2. THE THREE LAWS THAT MAKE IT A MECHANISM

1. **The octave is the kernel** `[T]`. `z̄^{h/2} = 1 + x̄^{h/2} = 0` in `R_{h/2}`,
   so `d ≥ h/2` folds everything to zero. The transposition range is exactly one
   octave — proved, not fitted.
2. **The tritone identity** `[T, prior art]`. `(1 + x^{h/4})² = 1 + x^{h/2} = ker(fold)`.
   With `i := x^{h/4}`, `1+x^{h/4} = 1+i` is the ramified prime of `ℤ[i]` and this
   is `(1+i)² = 2i` mod 2. **The fold is the octave, the quarter twist is the
   tritone, two tritones make an octave** — so there are exactly two twist classes
   and never three. (The Lucas identity itself is ROUND664's.)
3. **The resonance law** `[M]`. The untwisted probe fires ⟺ `v(e₁(S)) = h/2` —
   **656/656 on the full census** (O016). On-resonance couples directly;
   off-resonance needs the transposition. **The "hard" members were detuned, not
   deeper.** *(O016 correction: this is a binary split of a FOUR-valued invariant;
   O003's `v(e₁) ∈ {h/4, h/2}` is refuted at `h = 32`.)*

## 3. THE NEGATIVES — four of them, and they did the most work

| | |
|---|---|
| **The Arf route is closed on this stratum** (O011) | `b₁` has a non-zero quasilinear part on `rad β` from `g = 16` up, so it is a **singular** form of type `(1,s)`: no Arf invariant, and the Gauss-sum/Milgram non-vanishing template does not apply. This answers `SAFETY.md` §2's banked open task in the negative, and is the **second** Arf-type program to come back degenerate after S068. |
| **Depth separation at the deep end is refuted** (O012) | 44/44. The inequality was backwards; the separation is at the shallow end and is the ε certificate. |
| **The echo does not recurse** (O013) | The folded system is not a smaller member's system: 0/40. So (ONE OCTAVE) is not self-reproducing. **This is explanatory of the corpus, not in tension with it** — S144 and S152 route their octave inductions through mono-parity lifts and the minority-parity count precisely because the fold does not preserve the system type. |
| **The second octave is strictly worse** (O014) | 40/40 → 32/40 at `h = 16`, and the 8 lost are exactly the off-resonance class. Descending further does not help; it erases. |

## 4. THE CORRECTIONS THIS ARC OWES

Stated plainly, all made in conversation and caught before or at banking:

- The **deep-end** reading of S111's confinement (O012 §1) — refuted 44/44.
- *"Pair-freeness kills the depth–weight law's equality case"* — **false**; that
  law's cosets live in the shadow `ℤ/h` where antipodal pairs are already
  collapsed.
- *"The ladder is empty at the base"* — `r_4 = 1`, not 0 (O009 already had it).
- An in-round **Arf = 0** reading, computed from representatives before checking
  that `b₁` descends. It does not descend; withdrawn.
- The `κ−3` stopping-time law (O012 §5) — not wrong in scope, but **superseded**:
  it was the same question asked with one probe.
- **O003's `v(e₁) ∈ {h/4, h/2}`** — refuted on the full `h = 32` census (O016);
  the resonance law that cited it survives 656/656, its *framing* does not.
- The §7 citation in O012–O014 — sound, but **only after one fold** (O015).

## 5. WHAT IS OPEN, PRECISELY

> **(ONE OCTAVE, closed form)** For every phase member there are `s` and `d < h/2`
> with `Σ_{j⊆d}( ē₂[s−u−j] + ē₁[s−2u−j] ) + [(s−3u) mod g ⊑ d] = 0` for every
> `u ∈ S`, and `Σ_{j⊆d} t̄[s−j] = 1`.

`m−1` independent conditions (O014 C1, via S111's dependency lemma) on `g`
coordinates, tuned by the resonance law. **This is the whole of safety(3) on the
measured habitat with no search in it** — and it is the first time in this lane
the target has been a computation rather than a census.

Beyond it, unchanged: the non-packet stratum of (MK), and `SAFETY.md` §7's folded
carry law as the campaign's named central target — of which (ONE OCTAVE) is now
the twisted, closed-form refinement.

## 6. SCOPE — the fence, now one octave higher (O015–O016)

`h = 8, 16` are the **full** phase census (4, 40). **`h = 32` is now the FULL
656-member census** — O016 generates it from the parity decomposition in under a
minute (`2¹⁶+2¹⁶` work, not `2³²`), verified six ways including the corpus's
banked `γ ∈ im(A) = 272/656` reproduced to the member. Every claim above re-runs
on all 656. `h = 64` remains the mass-62 family (**32 members**): the fence moved
up an octave, it did not disappear.

**Two corrections from O015–O016.** (i) `SAFETY.md` §1½ carries **two** targets —
`γ+Q` (darkness, this lane's `t`) and `Q` (§7's folded carry law); they coincide
**only after one fold**, via the banked *"after one fold γ is gone"*, and the
(ONE OCTAVE) firing sets are identical for both. (ii) **O003's `v(e₁) ∈ {h/4, h/2}`
is refuted** on the full census (`{2:256, 4:64, 8:96, 16:240}`); the resonance law
survives 656/656 but is a **binary split of a four-valued invariant**, not two
tuning classes. The spine results (O008–O011) are the **packet
stratum only**. Everything marked `[M]` is measured at four or five conductors and
**not proved**. Nothing in this arc exhibits or excludes a dark member at any
conductor.

**Safety(3) is not proved. The prize is not proved.**
