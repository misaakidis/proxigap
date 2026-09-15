# Route C tried: norm-coherence up the Coleman tower — a sharp negative

*2026-09-15, on `main`. Harness `experiments/ns1003eb_coleman.py` (`PASS W1–W7`, 0.4 s). Written in
answer to `notes/HOW_TO_PROVE_SAFETY_20260914.md` §3.6, which ranked this "the only route that would
prove `(K1)` outright rather than family by family", and "the only one nobody has tried".*

**Verdict: it is not a new engine.** Re-posed correctly it is `M.parity_dichotomy` in Iwasawa
coordinates, it reproves the sub-octave case and stops exactly at the corner, and the family is not
norm-coherent. One theorem survives and is worth keeping (§4). My own §3.6 ranking was wrong about
this route and is retracted in §6.

## 1. Re-posing it correctly

NS1003 §60(e) withdrew the Coleman lead because the norm in §54's identity
`E_T(−Y²) = E_{T̃}(Y)E_{T̃}(−Y)` is taken in the **evaluation** variable `Y`, not in the tower
parameter `ζ−1`. That is right, and it is not the end of the question — Coleman's variable *is* the
tower parameter, so pose it there.

A finite set `T̃` of 2-adic integers and a layer `j` give **one** power series

> `F(X) = Σ_{|S|=j} ε_S (1+X)^{σ(S)} ∈ ℤ_2[[X]]`, `σ(S) = Σ_{s∈S}s`,

and since `ζ_{2^{m+1}} = 1 − π_m`,

> **`e_j(T̃ \bmod 2^{m+1}) = F(−π_m)` at every level `m`, exactly.** (W1)

That is Coleman's variable, and infinitely many records become one series. But `F` is not a new
object: its coefficients are the `N_i` of `M.binomial_form`. **The repository already had the
Coleman power series, under another name.** That identification is the one genuinely new thing here.

## 2. What the machinery gives

Weierstrass preparation: `F = 2^μ·P·U`, `P` distinguished of degree `λ`, with

`μ = min_i v₂(N_i)`, `λ = min\{i : v₂(N_i) = μ\}` — **invariants of the 2-adic set alone, not of the
level**. The record's valuation is the Newton polygon of `F` read at slope `−1/2^m`:

`v(e_j(T_m)) = min_i(2^m·v₂(N_i) + i)` — which is the banked `M.parity_dichotomy`, and when
`λ < 2^m` that minimum is attained **uniquely** at `i = λ` (any other `i` with `v₂(N_i) = μ` has
`i > λ`; any `i` with larger `v₂` contributes `≥ 2^m(μ+1) > 2^mμ + λ`). A unique minimiser is an odd
count, so the dichotomy's hypothesis is automatic and

> **`λ(F) < 2^m ⟹ v(e_j(T_m)) = μ·2^m + λ` exactly ⟹ `e_j(T_m) ≠ 0`.** (W3)

So **the corner is exactly `λ(F) ≥ 2^m`**, and for a fixed 2-adic set `v(e_j(T_m))` is **constant in
`m`** once `2^m > λ` — verified at `m = 3…9` (W4).

## 3. What kills it

> **`μ(F) = 0`, always.** A finite set of **distinct** integers has a **unique** maximal `j`-subset
> sum — the `j` largest elements — so the top coefficient `N_D = ±1` is odd. Hence `μ = 0` for every
> set, every layer, every section, and **every lift**. (W2, W7)

Three consequences, and they are fatal to the route as a source of new power:

1. **The Iwasawa `μ`-invariant is vacuous.** The `μ·2^m` growth term never occurs. The growth law
   degenerates to `v = λ`.
2. **The bound route C yields is `v ≤ λ = i_0 = min\{i : N_i \text{ odd}\}`** — which is
   `M.v_le_i0`, **already refuted** in the ledger. Its failure mode is the same one: an even
   minimiser count.
3. **So route C proves `(K1)` exactly where the sub-octave argument already did** — outside the
   corner — and says nothing inside it. `ns1003dp_binomial.py`'s B7 is the same theorem.

`μ ≥ 1` would require every `j`-subset-sum **value** to have even multiplicity (the `(1+X)^σ` have
distinct degrees, so they are independent over `𝔽_2`). The unique maximum forbids it outright.

## 4. And the family is not norm-coherent

Tested directly (W6): `N_{K_{m+1}/K_m}(e_j(T_{m+1})) ≠ e_j(T_m)` in **every** case, at every level
tested. The correct identity is different in kind — with `σ : ζ ↦ −ζ` sending the section `F` to
`F Δ (\text{odd classes})`,

> **`N(e_j(T_F)) = e_j(T_F)·e_j(T_{F Δ \text{odd}})`** — a product of two records at the **same**
> level, not the record one level down. (W6, holds in all cells)

So there is no norm-coherent sequence and no Coleman power series in his sense. The `F` of §1 is a
**specialisation** series, a strictly weaker object, and Coleman's interpolation theorem — which is
about norm-coherent *unit* sequences — has nothing to act on. The scope caveat the literature ledger
recorded (`L.coleman_norm_operator`: "does not apply to our records, which are generically not
units") is confirmed for a second, independent reason.

**A trap worth naming.** The valuations *do* match: `v(x_{m+1}) = v(x_m)` in every case. That looks
like coherence and is not — both equal `λ`, and it is level-independence (§2), nothing more.

## 5. What survives

One theorem, and it is worth keeping:

> **`μ(F) = 0` identically**, so the corner is exactly `λ(F) ≥ 2^m`, and **any future attempt to get
> growth out of an Iwasawa `μ`-invariant is dead on arrival.**

It also settles, cleanly, why `§58`'s law `v = 5h/2 − 6` is not of Iwasawa shape `μp^a + λa + ν` —
the ledger recorded the fact without the reason. The reason is not incoherence: it is that `μ = 0`
forces `v = λ` for a **fixed** set, while the wall-pair family's class set **grows with the
conductor**, so `λ` grows with it. The law is a statement about `λ(h)`, not about Iwasawa invariants
of one series.

## 6. Retraction

`[X]` `notes/HOW_TO_PROVE_SAFETY_20260914.md` §3.6 ranked route C as "the only route that would
prove `(K1)` outright rather than family by family". **That was wrong**, and I am retracting it
rather than softening it. Correctly posed, route C is `M.parity_dichotomy` in different coordinates:
it has the same reach, the same corner, and the same failure mode. The ranking should read: **(A)
extend the exact law — live, frontier `(D)`; (B) make the parity engine fire inside the corner —
structurally obstructed; (C) Coleman/Iwasawa — tried, equivalent to the engine we already have.**

That leaves the inventory of upper-bound engines at **one**, not two, and the honest statement of
where `(K1)` stands is a little worse than it looked on 2026-09-14.

## Fence

W1–W7 are verified in `ns1003eb_coleman.py` at `m = 3…9` on seven 2-adic sets, with and without
sections. §2's implication and §3's `μ = 0` are **proofs**, given above and checked; §4's
non-coherence is measured on 15 cells and the replacement identity is proved (it is `σ(e_j(T_F)) =
e_j(T_{F Δ odd})`, already used in `ns1003dz_conjugation.py`). Only `1` of the `49` cells in W3 sat
in the corner, so the corner side of §2 is thin as a measurement — but the implication it rests on
is proved, not sampled. `M.parity_dichotomy`, `M.binomial_form`, `M.v_le_i0` (refuted) and
`L.coleman_norm_operator` are cited from the ledger, not re-derived. Nothing here proves or
disproves `(K1)`, `(K2)`, `(D)` or `(2D)`; nothing touches `δ*`; nothing is banked in `corpus/`.

**The prize is not proved.**
