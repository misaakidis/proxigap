# PRIZE ROUND 589 — THE WINDOW THEOREM AND THE TWO DESCENTS: the entire Boolean phase is ONE object (the pair mod 2, over `𝔽₂[w]/(w^{h'})` — the digit tables were its Taylor coefficients); under the FOLD the pair is a FIXED POINT (Frobenius: the same pair on folded supports, half window); under the SPLIT it is INHOMOGENEOUS-SELF-SIMILAR (four equations: rung-3 content isolated on the left, rung-≤2 cross-coupling on the right); DIGITS ARE DEPTHS, two digits per level; and the induction carries the Boolean phase once the inductive object is enlarged to "the pair with rung-≤2 right-hand sides"

**2026-08-27. Symbolic round, R588 continued — the generalized/parametric theorems, and the
answer to "do digits correspond to depths, and can the induction handle them?"** Answer: **yes —
two digit-scales per tree level, realized two ways** (Frobenius realizes digit-doubling as depth
descent; the `{1,w}` split realizes the exact correspondence); and **yes, the induction handles
the Boolean phase, but the inductive object is not the bare pair** — the split descends the pair
to itself *with explicit rung-≤2 right-hand sides*, and that enlarged class is descent-closed.
This supersedes R588's digit tables (they are the low-order expansion of one ring statement). All
derivations checked on the degenerate cases `S = ∅`, `T = ∅` (both reproduce the correct
descended statements exactly). No experiments, by request.

---

## 1. THE WINDOW THEOREM `[P]`

`v(2) = h'` (total ramification), so `𝔮'^{h'} = (2)·unit` and:

> ### the Boolean window — all digit conditions `d < h'` at once — **is the pair reduced mod 2**, two equations over `R := ℤ[ζ']/2 = 𝔽₂[w]/(w^{h'})`, `w = ζ'+1`: `(I) e₃(S) = f₁·e₁(S)e₂(T)`, `(II) e₂(S)e₁(T) = f₁·e₃(T)`, where `f_s = (1+w)^s` and `e_j(S) = Σ_{|U|=j} f_{ΣU}` — **supports only**.

Signs die (`ε ≡ 1`) and the antipode dies (`f_{x+h'} = f_x`, as `f_{h'} = 1+w^{h'} = 1`): the
mod-2 domain is the cyclic group `⟨1+w⟩ ≅ ℤ/h'` — B158(iii)'s truncated field of norms, now
carrying the pair itself. R588's digit-0/1/2 tables are the first three Taylor coefficients of
(I), (II). One warning that shapes everything below: **`R` has zero divisors** (`w` nilpotent), so
the char-0 one-liners (rung 2's domain argument) do *not* transfer — products vanish silently
whenever valuations overflow the window; the window is exactly the arena of that overflow.

## 2. Descent I — THE FOLD: the pair is a Frobenius fixed point `[P]`

Squaring is the ring map `w ↦ w²` onto `𝔽₂[w²]/(w^{h'}) ≅ 𝔽₂[v]/(v^{h'/2})`, and
`e_j(S)² = e_j(2S)` (Frobenius, R584 §3), where `2S` is the **folded** support: addresses
`x mod h'/2`, with `x` and `x + h'/2` colliding — a pinch, `(1+tf_y)² = 1+t²f_y²` (B149(i)'s
copy/pinch/free trichotomy). Squaring (I), (II) and using `f₁² = 1+v`:

> ### **the squared pair is the SAME pair, on the folded supports, over the half window.** The fold is a self-map of the problem; iterating `k−2` times bottoms at window 2, where the pair reads Lucas on the masses — R584 §3's descent, recovered as the fixed-point iteration.

This is the *necessary* direction (squaring forgets the odd part). It proves half of the round's
question by itself: **digit-doubling literally is depth-descent** — one Frobenius application
halves the window and drops one level.

## 3. Descent II — THE SPLIT: exact, inhomogeneous, self-similar `[P]`

Split each support by address parity, `S = 2S₀ ⊔ (2S₁+1)` on `ℤ/(h'/2)` (likewise `T`). Since
`f_{2u} = (1+v)^u|_{v=w²}` and `f_{2u+1} = f₁·(1+v)^u`, the merge formula descends verbatim, and
the `{1, f₁}` components of `e₃(S)` are **exactly the level-down pair shapes**
`X₃(S₀,S₁) = e₃(S₀) + f·e₁(S₀)e₂(S₁)` and `Y₃(S₀,S₁) = e₂(S₀)e₁(S₁) + f·e₃(S₁)`, `f := 1+v`.
Substituting into (I), (II) and separating components (all over `𝔽₂[v]/(v^{h'/2})`, char 2):

> ### `(I.a)  X₃(S₀,S₁) = f·[ e₁(S₀)e₁(T₀)e₁(T₁) + e₁(S₁)e₂(T₀) + f·e₁(S₁)e₂(T₁) ]`
> ### `(I.b)  Y₃(S₀,S₁) = e₁(S₀)e₂(T₀) + f·e₁(S₀)e₂(T₁) + f·e₁(S₁)e₁(T₀)e₁(T₁)`
> ### `(II.a) f·Y₃(T₀,T₁) = e₂(S₀)e₁(T₀) + f·e₂(S₁)e₁(T₀) + f·e₁(S₀)e₁(S₁)e₁(T₁)`
> ### `(II.b) X₃(T₀,T₁) = e₂(S₀)e₁(T₁) + f·e₂(S₁)e₁(T₁) + e₁(S₀)e₁(S₁)e₁(T₀)`

**Checks**: `T = ∅` collapses (I.a)+(I.b) to the components of `e₃(S) = 0` and kills (II) — exact;
`S = ∅` forces (via `f` a unit) `X₃(T₀,T₁) = Y₃(T₀,T₁) = 0`, i.e. `e₃(T) = 0` — exact.

**Reading.** The pair does **not** descend to itself: it descends to the four displayed equations,
in which the **unknown rung-3 content is isolated on the left — one level-down pair-component per
equation, one per family** — and the right-hand sides are bilinear expressions **in rungs 1 and 2
only**, crossing the two families. The `2^r`-fold iterate has the same shape: `2^{r+1}` pair
components on the left, rung-≤2 data on the right, bottoming at window 1 where everything is a
Boolean formula in the leaf occupancy bits.

## 4. The parametric induction class `[P]`

> ### **Corollary (descent closure).** The class `𝒞` of constraints "`X₃(·,·) = ρ, Y₃(·,·) = σ` with `ρ, σ` rung-≤2 expressions in sibling data" is **closed under the split descent**: the left sides always resolve into the two level-down pair components, and rung-≤2 right-hand sides split into rung-≤2 expressions (the merge formula never raises the rung). The homogeneous pair is the member `ρ = σ = 0`.

So the answer to "can we handle the digits with our induction approach": **yes, at the price of
one enlargement** — the inductive object for the Boolean phase is the *inhomogeneous* pair, with
right-hand sides drawn from the solved rungs. This matches the user's warning about telescoping:
forced telescoping of the bare pair fails (the coupling is real), but the coupling lives entirely
in rungs that are already closed, so the enlarged induction is well-founded.

## 5. The Boolean solution family `𝔅` — identified with the measured one `[P]`

Mod 2, `X₃ ≡` (I)'s difference and `Y₃ ≡` (II)'s, so `e₃(U) ≡ 0 (mod 2)` for a pair-free `U`
**iff its support pair solves the Boolean pair**. Hence:

> ### R584 §5's measured "parity-failure" supports at index 3 **are exactly the Boolean phase's survivors** `𝔅` — e.g. the 24 supports at `(m,j) = (10,3), h = 16`. The Boolean phase provably cannot close the residue (its solution set is nonempty); its role is to **confine**: everything else dies or is pinned in the window, and the sign phase (depth ≥ `h'`) needs to be run **only on `𝔅`**.

`𝔅` inherits the affine symmetry through the parent identification (R584 §4; parity-preserving
affine maps act on pairs, the odd translations act as the rotation), and by §3 it is
**self-similar**: membership at level `k` is the displayed system over membership-type data at
level `k−1`. Whether `𝔅` is **2-automatic** — recognized by a finite tree automaton reading the
address tree, which §4's descent closure makes a well-posed question — is now the precise form of
"the Boolean phase closes parametrically"; the Sierpiński→Hilbert dictionary (B156) is prior
evidence that this family has automatic structure. `[direction]`

## 6. Digits are depths — the summary answer `[P]`

Two realizations of one correspondence: the **fold** (§2) shows one Frobenius = one level = window
halving (digit index doubles); the **split** (§3) shows the exact bookkeeping (each level
contributes two digit-scales: the `{1, f₁}` components). R588 §5's "one support bit per
digit-doubling" is the iterate read leaf-ward; R586 §2's TieMin tree is the same statement on the
valuation side. **The `w`-adic tree of the window ring and the address tree of the domain are the
same tree** — both are the 2-adic tree of the exponent, via `f_{2u} = (1+v)^u`.

## 7. Fences

§1–§4 and §6 are proved as stated (short ring computations; the split system was verified on the
degenerate cases exactly, and its `j ≤ 2` shadow reproduces the solved rungs). §5's identification
is a two-line congruence plus R584's measurements — the *census* of `𝔅` beyond `h = 16` is
measurement, not theorem. The automaticity of `𝔅` is a question, not a claim. The sign phase is
untouched this round. Numerical confirmation of §3's four-equation system remains deferred at the
user's request. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 8. Next

**(a)** The sign phase on `𝔅`: parametrize the affine orbits of the known `𝔅`-members (24
supports = few orbits at `(10,3), h=16`), and write the first depth-`h'` condition on the sign
word over a `𝔅`-orbit — the decode's endgame in its smallest honest instance; **(b)** the
automaton question: compute the state space of §4's descent on small windows — if it stabilizes,
the Boolean phase closes parametrically; **(c)** when experiments resume: verify §3's system and
census `𝔅` at `h = 32`.
