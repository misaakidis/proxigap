# The quantifier collapses: one dangerous point, and on the reflective locus it is forbidden

*2026-09-17. Harness `experiments/ns1003ev_uniquedanger.py` (`PASS U1 … U6`). Analytic/symbolic
continuation of `GALERKIN_ENERGY_GATE_20260915` §6 and `ns1003eu`. Two new links, one of them a
proof. **`(K1)` is not proved.***

---

## 0. The setting, with everything upstream discharged

The free gate (`\binom{t}{j}` odd) and the energy gate leave **one** layer: `|T| = t` even,
`j = t/2`. Peel a point, `T = T' ⊔ \{s\}`, so `|T'| = 2J−1` is odd with `J = t/2`. Write

`x := e_J(T')`, `y := e_{J−1}(T')`, `σ := σ(T')`, `H := 2h`.

## 1. Duality, then the vanishing condition `[P]`

> **(U1)** `\overline{e_J(T')} = ζ^{−σ}\,e_{J−1}(T')`, i.e. **`y = ζ^{σ}\bar x`.**

*Proof.* `\overline{e_J} = Σ_{|S|=J}ζ^{−σ(S)}`; substitute `S' = T'∖S`, so `−σ(S) = σ(S')−σ(T')`. ∎
Verified **147 520/147 520**.

Hence `e_J(T) = x + ζ^s y = x + ζ^{s+σ}\bar x`, giving the whole problem in one line:

> **(U2)** `e_J(T) = 0` ⟺ **`x = ζ^m \bar x` with `m = s + σ + h`.**

So `T'` must be **self-conjugate**, and the rotation `m` is pinned by the extension point `s`.

## 2. The quantifier collapses `[P]`

`(U2)` is linear in `s`. Solving:

> ### (U3) The dangerous point is unique. For a self-conjugate `T'` with rotation `m`, the only extension point that can annihilate the record is
> ### `s^* = m − σ − h \pmod H`
> — **one point out of `H`.**

Verified **3552/3552**. The `(K1)` statement at this layer is no longer *"for all `T'`, for all
`s`"*; it is *"for each self-conjugate `T'`, one arithmetic value is not admissible."*

## 3. On the reflective locus, `s^*` is forbidden — a proof `[P]`

> **(U4)** Let `T' = a − T'` be reflection-invariant, `|T'|` odd. Then `T' ∪ \{s^*\}` is **not
> fold-injective**.

*Proof.*
**(a)** `2σ = Σ_{c}(c + (a−c)) = a|T'|`, and `|T'|` is odd, so **`a` is even**.
**(b)** `e_J(a−T') = ζ^{aJ}\overline{e_J(T')}`, so the rotation is **`m = aJ`**.
**(c)** The reflection `c ↦ a−c` on `ℤ/2^{k+1}` has exactly **two** fixed points, `a/2` and
`a/2 + h` — and they are **antipodal to each other**.
**(d)** `T'` is reflection-invariant of **odd** size and its non-fixed points pair up, so `T'`
contains an **odd** number of fixed points: exactly one.
**(e)** Substituting (a),(b) into `(U3)`: `s^*` is **the other fixed point**.
Therefore `s^* + h ∈ T'`, so `T' ∪ \{s^*\}` contains an antipodal pair. ∎

Every step checked on the full census: **3552/3552** for each of (a), (b), (d), (e).

> ### Why this is the right shape. Fold-injectivity is the hypothesis, and it is used **exactly once, at exactly the point where the danger is**. The two fixed points of the reflection are antipodal; `T'` must contain one; the dangerous point is the other. The hypothesis and the obstruction meet at the same antipodal pair.

## 4. What remains: `(DAP)`, weaker than `(RSC)`

Off the reflective locus the same statement is open:

> **(DAP)** `[C]` For every self-conjugate fold-injective `T'`, the dangerous point `s^*` is
> inadmissible — `s^* ∈ T' ∪ (T'+h)`.

Measured: **0 admissible in 3552 self-conjugate sets**, censuses `(h,|T'|) = (8;3,5,7)`, `(16;3,5)`.

`(DAP)` is **weaker than `(RSC)`** and is what is actually needed: `(RSC)` classifies a whole locus
(*self-conjugate ⟹ reflective*), while `(DAP)` only asks where **one** point lands. `(RSC) + §3 ⟹
(DAP) ⟹ (K1)` at the surviving layer. Attacking `(DAP)` directly is the cheaper target and is new
here.

**Also measured**: self-conjugate and reflective counts coincide *exactly* in every census
(192/192, 128/128, 448/448, 2688/2688) — `(RSC)` is a biconditional wherever tested.

## 5. `[X]` Correction to `ns1003eu` / `SELFCONJUGATE_IS_REAL_20260917.md`

That note reported the self-conjugate locus as *"up to a rotation, `x` is real or purely
imaginary"*. Two fixes, made here rather than left standing:

- **"Purely imaginary" is redundant.** `i = ζ^{h/2}`, so a purely imaginary element is already a
  rotation of a real one. The dichotomy in that harness was an artifact of the search order.
- **The ramified factor is not optional.** The correct general form is the one the note's §2 states,
  `x = ζ^b π^e β` with `β` real, together with **`m ≡ e ≡ v(x) (mod 2)`** — verified 3552/3552.
  *"Rotation × real"* holds **iff `e` is even**. `m` odd genuinely occurs: `π = 1−ζ` itself has
  `\barπ = ζ^{h−1}π`, i.e. `m = 1−h`, **odd** (checked). The locus measured in `ns1003eu` had `e`
  even throughout, which is why the simplification held there and only there.

The structure theorem and `(RSC-pal)` in that note are unaffected; its parenthetical "equivalently"
is what was too strong.

## Fence

§1's duality and §2's uniqueness are proofs and hold for every `h`, `T'`, `s` — no hypothesis, no
conductor bound. §3 is a proof, using only that `|T'|` is odd and `H` is a 2-power. §4 is `[C]`,
measured at `h ≤ 16` only, and this campaign's ledger holds three laws exhaustively true at `h ≤ 16`
and false later — treat it as a measurement. §5's correction is arithmetic. The structure theorem
quoted from `ns1003eu` is unconditional only up to conductor 256 (Weber).

**Nothing here proves `(K1)`, `(RSC)`, `(DAP)` or the prize. The prize is not proved.**
