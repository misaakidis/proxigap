# (D) has a mechanism after all — the middle layer is self-conjugate, and that kills one of its two failure modes

*2026-09-12. Harness `experiments/ns1003dz_conjugation.py` (`PASS Z1–Z8`, 59 s). Nothing here is
banked in `corpus/`; it is a note. Two guesses of my own died on the way and are recorded in §7.*

`(D)` is the last stratum of `(K1)` on the wall-pair family. `THE_OCTAVE_CHAIN.md`'s **THE
CRYSTALLINE DESCENT** records it as *"`33 668` confirming sections and **no mechanism**"*, with the
obvious domination derivation retracted in place. This note supplies a mechanism for part of it,
**proves that the ties the earlier attempt was blocked on are forced rather than accidental**, and
leaves a residual that is different in kind from the one it replaces.

Three of the four lemmas are proofs. Where something is measured it says so.

## The statement

> **(D)** `v(e_j(T)) ≤ 2·v_h(e_{j'}(A)) + h/2`

at the middle layer `j = h/2 − 1` of the wall pair `V = [0,h) ∖ {0,d}`, `d = 2^a`, `h = 2^k`, with
`A` the even-class factor of the crystalline parity split and `j' = h/4 − 1`.

## 1. One symmetry generates everything here

`|V| = h − 2 = 2j`, so **complementation `S ↦ V∖S` is a bijection of the `j`-subsets** — at the
middle layer and at no other layer. With `Σ = Σ_{c∈V} c` and `E = ∏_{c∈V} ε_c`, pairing each `S`
with its complement gives, for every section,

> **(SD)** `conj(e_j(T)) = E·ζ^{−Σ}·e_j(T)`.

Exact identity, all sections, every `a` including `a = 1` (Z2, 921 sections). It is the reason the
ultrametric minimum is never unique.

## 2. (CP), the conjugation-parity rule

> **(CP)** Let `K = ℚ(ζ_{2h})`, `v` normalised by `v(1−ζ) = 1` (so `v(2) = h`). If `x ≠ 0` and
> `conj(x) = ζ^{−m}x`, then `v(x) ≡ m (mod 2)`.

*Proof.* (a) `K/K⁺` is totally ramified of degree 2 at the prime over 2 — `e(K/ℚ₂) = h` and
`e(K⁺/ℚ₂) = h/2` — so `v` is **even** on `K⁺`. (b) If `m = 2m'`, then `y = ζ^{−m'}x` has
`conj(y) = y`, so `y ∈ K⁺` and `v(x) = v(y)` is even. (c) `π = 1−ζ` has
`conj(π) = −ζ^{−1}π = ζ^{−(1−h)}π`, i.e. type `1−h`, **odd** because `h` is even; so if `m` is odd
then `x/π` has even type and `v(x) − 1` is even. ∎

Verified on 1800 elements of prescribed type at `h = 16, 32, 64` (Z1).

## 3. Three consequences

**(i) The middle-layer record always has even valuation.** By (SD) the type is
`m = Σ + h·[E = −1]`, and `h` is even, so `v(e_j(T)) ≡ Σ (mod 2)`. For the wall pair
`Σ = h(h−1)/2 − 2^a`, which is **even** for every `k ≥ 2`, `a ≥ 1`. So `v(e_j(T))` is even, for
every section, unconditionally.

**(ii) The tie in the ramification split never fires.** Write `ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ ζ·ℤ[ζ_h]` and
`e_j = β + ζα`. Then

> **(RS)** `v_{2h}(β + ζα) = 2·min(v_h α, v_h β) + [v_h α = v_h β]`.

*Proof.* Factor `π_h^{μ}`, `μ = min`. If one part is a unit and the other is not, the sum is a unit
and `v = 2μ`. If both are units they are both `≡ 1 (mod π_h)`, so
`β' + ζα' = (α'+β') − πα'` has `v(πα') = 1 < 2 ≤ v(α'+β')`, giving `v = 2μ + 1`. ∎ (2100 random
elements, Z4.)

Now `σ : ζ ↦ −ζ` sends the section `F` to `F Δ V_odd`, which leaves `E` unchanged because
`|V_odd| = h/2` is even. So `β = (e_j + σe_j)/2` and `ζα = (e_j − σe_j)/2` both inherit the type,
and (CP) **at conductor `h`** gives

| | parity of the `ℤ[ζ_h]`-valuation |
|---|---|
| `v_h(β)` | `≡ Σ/2 (mod 2)` |
| `v_h(α)` | `≡ Σ/2 + 1 (mod 2)` |

**Opposite, always.** Hence `v_h(α) ≠ v_h(β)`, the bracket in (RS) is identically zero, and

> `v(e_j(T)) = 2·min(v_h α, v_h β)`, exactly.

Measured: the bracket fired in **0 of 752** sections (Z4). The `α = 0` cases (2 of 921) make the
type argument vacuous but only help — `v_h(α) = ∞` cannot tie either.

**(iii) The ties among the terms are complementation orbits, with one fixed point.** Writing
`e_j(T) = Σ_u τ_u`, `τ_u = a_u b_{j−u}`, (SD) applied to `A` and `B` separately gives
`conj(τ_u) = ζ^{−m}τ_{u'}` with **`u' = h/2 − 2 − u`** — an involution whose **unique** fixed point
is `u = j' = h/4 − 1`, the descent index itself. Therefore `v(τ_u) = v(τ_{u'})`: the term
valuations pair up, and **a unique minimiser can only be `u = j'`** (0 counterexamples, Z5). By the
banked `M.parity_dichotomy` the minimiser count is odd exactly when `τ_{j'}` attains the minimum, so:

> **Proved branch.** If `τ_{j'}` attains the ultrametric minimum, then `v(e_j) = v(τ_{j'})` and
> **(D) holds with equality.**

`[M]` It never does, in **0 of 676** cells tested. So the proved branch is empty in practice and
the open branch carries all of (D). That is a real limitation and it is stated as one — but the
*structure* of the ties is now a theorem rather than the unexplained obstruction ns1003dk hit.

## 4. Why this stratum is the corner, symbolically

The fold norm is `Q(Y) = (1−Y^h)/((1−Y)(1−ξY))` with `ξ = ζ_h^d`, so `q_w = [w+1]_ξ` for `w < h`,
and at the middle layer `q_{h/2−1} = [h/2]_ξ = 0`, because `ξ` has order `2^{k−a}`, which divides
`h/2` for every `a ≥ 1`. **The fold says nothing at all here.** That is the corner in one line, and
it is why the norm route (`e_j² ≡ −q_{h/2−1} mod 2`) is vacuous on this stratum. Checked at 12
cells (Z6).

## 5. The residual, sharper than before

With §3(ii), (D) is *exactly* a two-sided alternative:

> **(D) ⟺ (Dα) `v_h(α) < v_h(T')` OR (Dβ) `v_h(β) ≤ v_h(T')`**, where `T' = a_{j'}b_{h/4}` and
> `v_h(T') = v_h(a_{j'}) + h/4` is **even** (`v_h(a_{j'})` even by §3(i) one conductor down).

Since `v_h(α)` is odd and `v_h(T')` even, (Dα) has no boundary case either. Both branches are
needed — each fails on its own:

| `h` | `a` | sections | (Dα) only | (Dβ) only | both | **neither** |
|---|---|---|---|---|---|---|
| 16 | 3 | 150 | 0 | 77 | 73 | **0** |
| 32 | 4 | 60 | 8 | 22 | 30 | **0** |
| 64 | 4 | 77 | 1 | 0 | 76 | **0** |
| 64 | 5 | 77 | 4 | 30 | 43 | **0** |

So (D) is **not** a domination statement in disguise, in either half. It is an alternative between
the two halves of the ramification split, and the earlier reading — that some single term dominates
— was wrong in a way this table makes precise rather than merely denies.

## 6. What is now proved and what is not

| | status |
|---|---|
| (CP) the conjugation-parity rule | **proved** (3 lines) |
| (SD) middle-layer self-duality | **proved** (complementation) |
| `v(e_j(T))` even, every section | **proved** |
| (RS) the ramification split, exact | **proved** (3 lines) |
| `v_h(α)`, `v_h(β)` opposite parities ⟹ no tie in (RS) | **proved** |
| term ties are the complementation orbits, `j'` the unique fixed point | **proved** |
| (D) when `τ_{j'}` attains the minimum | **proved**, with equality — but that case is empty |
| **(D) in general** | **still open**; now exactly (Dα) ∨ (Dβ) |

`(K1)` on the wall-pair family still rests on (D), and (D) is still not proved. What changed is
that the chain's *"no mechanism"* is no longer accurate: one of the two ways (D) could fail — the
tie in the split — is closed outright, and the ties in the terms are explained.

## 7. Two guesses of mine that died here

`[X]` **"The minimum over `β`'s terms is unique."** False — `0` of `16 384` exhaustively at
`h = 16`, `a = 3`. §3(iii) says why: the involution forbids a unique minimiser other than `j'`, and
`j'` never attains the minimum. I proposed this as the route to both (Dβ) and the parity of
`v_h(β)`; it is dead and neither conclusion survives from it.

`[X]` **"`v_h(a_u)` is even for every odd `u`."** False at `h = 64`, `a = 5`, where `u = 7` and
`u = 23` reach `49`. Only the **middle** index `u = j'` is forced even, and that by §3(i) applied
one conductor down — which is exactly the induction (D) was supposed to drive.

Also recorded: the norm route via `e_j² ≡ −q_{h/2−1} (mod 2)` is vacuous here, per §4. I pursued it
before computing `q_{h/2−1}`.

## Fence

(CP), (SD), (RS), the parity split and the term involution are proved above and verified in
`ns1003dz_conjugation.py` at `h = 16, 32, 64`; a background run confirms Z2–Z5 and (D) at `h = 128`,
the keystone conductor `256`, on `95` sections across `a = 2…6`. The emptiness of the proved branch
(`τ_{j'}` never minimal) and the residual table in §5 are **measured, not proved**. `M.parity_dichotomy`
and `M.merge_rule_min_plus_parity` are cited from the ledger at `PROVED` and used, not re-derived.
This touches `δ*` not at all, and it does not close `(D)` or `(K1)`. Nothing here is banked in
`corpus/`.

**The prize is not proved.**
