# Signed-weight operator attack on the Signed Rung Lemma (2026-07-20)

*Task from `lit_sweep21_signed_largesieve.md` Strand 1.1: Shkredov's weighted operator
`T^g_A(x,y)=g(x−y)A(x)A(y)` is Hermitian for any real even `g` — signed `g` is formally
allowed but never used for cancellation. Attempt the Signed Rung Lemma
(`signed_skewness_attack.md §4b`) via signed-weight / twisted-sum operators. Numerics:
`experiments/signed_Tg_rung.py`. Adversarial: locate exactly where sign-blindness bites.*

Setup: `Γ=μ_s`, `Γ'=μ_{s/2}` (index 2), `λ` = order-2 character of `Γ`, `1_{Γ'}=(1+λ)/2`.
```
P(t,w) = Σ_{a∈Γ}      e_p(ta+wa²)        (plain eigenvalue)
Q(t,w) = Σ_{a∈Γ} λ(a) e_p(ta+wa²)        (λ-twisted / SIGNED eigenvalue)
P'(t,w) = Σ_{a∈Γ'} e_p(ta+wa²) = (P+Q)/2.
```

---

## 1. The signed twist sum IS an exact signed spectral functional [THEOREM, verified]

Expanding `1_{Γ'}=(1+λ)/2` in `R_k(Γ')=(1/p²)Σ|P'|^{2k}`:
```
Σ_{S⊆[2k]} R_k^{λ_S}(Γ) = (1/p²) Σ_{t,w} |P+Q|^{2k} = 2^{2k} R_k(Γ'),
```
so the S≠∅ ("signed twist") part is the exact signed functional
> **`SIGNED_k := Σ_{S≠∅} R_k^{λ_S} = 2^{2k} R_k(Γ') − R_k(Γ) = (1/p²) Σ_{t,w} ( |P+Q|^{2k} − |P|^{2k} ).`**

The integrand `|P+Q|^{2k}−|P|^{2k}` takes both signs — this is genuinely a signed sum, not a
positive Schatten trace. Verified numerically (`signed_Tg_rung.py`, cross-check `[OK]` at all
primes). `Q` is the signed eigenvalue and **OSV bounds `|Q|` exactly as it bounds `|P|`**
(measured `max|Q| ≈ max|P| ≈ 0.5 s`).

### The dual eigenbasis (multiplicative characters) — the coordinator's `μ_χ`
For a **`Γ`-invariant** weight `g` (constant on multiplicative cosets `zΓ`), the operator
`K(x,y)=g(x−y)1_Γ(x)1_Γ(y)` on `ℓ²(Γ)` commutes with `Γ`-multiplication, so it is diagonalized
by the `s` **multiplicative characters** `χ∈Γ̂`, with eigenvalues (derivation: substitute `y=xz`,
use `g(x(1−z))=g(1−z)` since `x∈Γ`, `g` `Γ`-invariant)
```
μ_χ = Σ_{z∈Γ} g(1−z) χ(z).
```
These are **character sums** — the `W`-objects. So there are two dual spectral pictures:
- **additive**: eigenvalues `P(t,w), Q(t,w)` at additive frequencies `(t,w)`, bounded by **OSV**;
- **multiplicative**: eigenvalues `μ_χ = Σ_{z∈Γ}g(1−z)χ(z)`, bounded by **Bourgain P5 / Weil**
  (`χ` against a shifted subgroup `1−Γ`).

They are exchanged by the `s↔d` self-duality (`brainstorm E`). The rung residual can be written in
either; the sign question survives in both (below).

---

## 2. κ=2 — the exact control: the formalism reproduces `excess₂ ≡ 0`

At `κ=2` the constraints `(Σa, Σa²)` pin the pair as a multiset, so `R_2 = D_2 = 2s²−s` and
**`excess₂ ≡ 0` at every level**. The signed functional is then *purely diagonal*:
```
SIGNED_2 = 16 R_2(Γ') − R_2(Γ) = 16(2(s/2)²−(s/2)) − (2s²−s) = 6s² − 7s.
```
**Verified exactly** (`signed_Tg_rung.py`): `SIGNED_2 = 6s²−7s` to the integer at every prime
(`24128, 5920, 1424` for `s=64,32,16`), and `exc₂ = exc₂' = rung_resid = 0` identically. So the
formalism reproduces `excess₂=0`: the entire κ=2 signed functional equals the exactly-known
diagonal `Σ_{S≠∅}D_2^{λ_S} = 6s²−7s` — **no arithmetic residual, and nothing to cancel.** The
signed operator is exact and content-free at κ=2, exactly as required.

---

## 3. κ=3 — where the residual lives, and the sign-blindness verdict

At κ=3, `SIGNED_3 = 64 R_3(Γ') − R_3(Γ) = [diagonal ≈ 42s³] + [excess residual]`. The diagonal
`Σ_{S≠∅}D_3^{λ_S}` is an exactly-known polynomial (`42s³−135s²+124s`); the arithmetic content is
the small residual `exc(Γ')·64 − exc(Γ)·(…)`. The rung wants `exc(Γ')=(1/8)exc(Γ)(1+O(1/log p))`.

**Measured cancellation in the additive `(t,w)` basis** (`signed_Tg_rung.py`, critical band):

| `s` | `p` | `ρ` | `SIGNED_3/ABS_3` | `SIGNED_2/ABS_2` | `max|P|/s` | `max|Q|/s` | `exc(Γ)` |
|---|---|---|---|---|---|---|---|
| 64 | 4289 | 0.98 | **0.925** | 0.861 | 0.49 | 0.49 | 0 |
| 64 | 7937 | 0.72 | 0.924 | 0.863 | 0.61 | 0.50 | 73728 |
| 32 | 1153 | 0.94 | 0.923 | 0.860 | 0.62 | 0.61 | 0 |
| 16 | 257 | 1.00 | 0.918 | 0.859 | 0.76 | 0.85 | 144 |

`ABS_k = (1/p²)Σ||P+Q|^{2k}−|P|^{2k}|` is the sign-blind triangle bound. **`SIGNED/ABS ≈ 0.92`**:
the additive-basis signed functional retains 92% of its triangle-bound mass — **almost no
`(t,w)`-cancellation**, because it is dominated by the one-sign diagonal (`42s³`). A magnitude
bound on the whole functional therefore "sees" only the diagonal and is blind to the residual.

**The two bases, and where each hides the content:**
- **Additive `(t,w)`:** signed functional is *diagonal-dominated* (ratio 0.92). Bounding
  `|integrand|` via OSV (`|P|,|Q| ≤ 0.5s`) recovers `≈` the diagonal `42s³`, useless for the
  `o(s³)` residual. The residual is a tiny difference of large one-sign terms — no cancellation
  to exploit here, but also no way to isolate it by magnitude.
- **Multiplicative / twist `(S)`:** *subtracting the exact diagonal* `D_3^{λ_S}`, the residual
  excess-twists `E^{λ_S}=R_3^{λ_S}−D_3^{λ_S}` are `Θ(exc)` and **do cancel** (`§Job 2`,
  `ladder_rung_census`: `max|E^{λ_S}|/exc` up to 1.0, signed sum small). This cancellation needs
  the **signs** of the eigenvalues, and OSV/Weil deliver only `|μ_χ|`.

> **Sign-blindness verdict.** The signed weight `Q`/`λ` genuinely *relocates* the sign
> information (unlike `R_k=tr((C*C)^k)`, a manifestly positive Schatten trace that is sign-blind
> by construction). **But it does not remove it.** Every route that feeds an OSV/Weil bound does
> so through a triangle inequality — `|Σ_χ μ_χ^k| ≤ Σ|μ_χ|^k`, or `|Σ_{t,w}(…)| ≤ Σ|…|` — and
> that single step discards exactly the cancellation the rung needs. The trace of an ODD-flavoured
> functional (`SIGNED_k`, or `Σ_χ μ_χ^{odd}` for signed `g`) is small only via the **sign
> distribution** of the eigenvalues (that `μ_χ` are balanced ±), a strictly finer input than
> their magnitudes. **OSV bounds magnitudes; the rung needs signs. The trace formula is
> sign-blind precisely at the magnitude-substitution step, in BOTH dual bases.**

---

## 4. The difference-kernel candidate `8(Γ'∘Γ') − (Γ∘Γ)`, and why it does not rescue OSV

The only way OSV *could* suffice is a **signed `g`** designed so that (i) `tr(K_g^{(k)})` equals the
rung residual `exc(Γ')−(1/8)exc(Γ)`, and (ii) its eigenvalues `μ_χ` are **individually small**
(magnitude `≤ (residual)^{1/k}`), reducing the signed rung *algebraically* to an OSV magnitude
bound. The natural candidate is the difference kernel `g = 8·(1_{Γ'}∘1_{Γ'}) − (1_Γ∘1_Γ)` (the
`8=2³` matching the diagonal's `1/8` scaling). **Measurement rules it out:** the corresponding
signed functional is diagonal-dominated (`SIGNED/ABS≈0.92`, §3), i.e. its "eigenvalues" are *not*
individually small — the difference does not annihilate the diagonal mode, it only rescales it, so
`max|μ_χ^{diff}|` stays `Θ(s^{3/2})`-large. The naive difference kernel therefore leaves a residual
whose bound via `|μ_χ^{diff}|` is the diagonal `42s³`, not the `o(s³)` rung target.

The reason is structural: `Γ'` and `Γ` characters differ by `λ` (`χ, χλ` restrict equally to `Γ'`),
so the rung residual is a `λ`-DIFFERENCE `μ_{χλ}−μ_χ = Σ_z g(1−z)χ(z)(λ(z)−1)` — a `Q`-type
twisted sum, whose *magnitude* is `Θ(exc)` (it does not shrink) and whose *smallness after summing*
is again pure sign cancellation. Any fixed `g` inherits this.

---

## 5. Sharpest spectral statement that would close the rung

Two equivalent forms, both **[OPEN]**, both strictly beyond OSV/positive-operator reach:

> **(A) Balanced-eigenvalue (magnitude) form — the "designed signed kernel".** *Exhibit* a real
> even `Γ`-invariant signed weight `g` with `tr(K_g^{(3)}) = exc(Γ')−(1/8)exc(Γ)` whose
> multiplicative eigenvalues satisfy `max_{χ∈Γ̂} |μ_χ| = o((exc/s /log p)^{1/3})` — provable by
> OSV/Weil. This would make OSV sufficient. **Open question: does such a `g` exist?** The naive
> `8(Γ'∘Γ')−(Γ∘Γ)` fails (§4); existence of *any* is the (now sharply-posed) `[NOT FOUND]` object.

> **(B) Signed almost-orthogonality form — the twist correlation bound.** Directly:
> `Σ_{t,w} [ P^{3-i}Q^i \overline{P}^{3-j}\overline{Q}^j − (diagonal) ] = o(exc·p²/log p)` for each
> `(i,j)≠(0,0)`, i.e. the plain sum `P` and its `λ`-twist `Q` are **almost orthogonal in joint
> phase** over the `(t,w)`-plane, to relative accuracy `1/log p`. This is a bound on the *joint
> sign/phase distribution* of `(P,Q)`, strictly finer than `max|P|, max|Q|` (which are equal and
> OSV-bounded). It is the signed large sieve for the `λ`-twist family — `lit_sweep21`'s confirmed
> `[NOT FOUND]`.

**Check against Shkredov's operator method (the annulus extension).** Shkredov/OSV prove
`R_3=(1+o(1))N_3` for `s>p^{2/3}` via the *positive* operator `C*C` and pointwise `max|P|` — a
Schatten-norm (`ℓ²`, sign-blind) argument. It has **no signed analogue in its own machinery**: the
bootstrap bounds `Σ|B̂(ξ)|^6` by pulling out `max|B̂|²`, an operation that is monotone in
magnitudes and cannot produce a `(1±1/log p)` *signed* ratio. So the method that closes the anchor
(`N_3` fluid) is structurally incapable of the rung (`E_arith` fluid): confirming
`signed_skewness_attack.md §4b` — the rung survives *because* it is the one place a signed input is
mandatory.

---

## 6. Net verdict

- **κ=2 exact:** the signed formalism reproduces `excess₂≡0` — `SIGNED_2 = 6s²−7s` is pure
  diagonal, verified to the integer. The operator is exact and content-free at κ=2.
- **κ=3 structure:** `SIGNED_3 = ` exact diagonal (`42s³`) `+` `o(s³)` residual. In the additive
  basis the functional is diagonal-dominated (`SIGNED/ABS≈0.92`, near-zero `(t,w)`-cancellation);
  in the twist basis the diagonal-subtracted residual cancels (`Θ(exc)` twists summing small).
- **Spectrum:** `max|P|≈max|Q|≈0.5s` (both OSV-bounded); the excess correlates with a `|P|`-spike
  (bad prime 7937: `max|P|=0.61s`, `exc=0.28s³`), i.e. the residual localizes on **few** large
  eigenvalues, not a spread — but their *contribution* is signed and OSV bounds only their size.
- **Sign-blindness:** the signed-weight operator relocates but does not remove the sign-blindness;
  every OSV/Weil bound enters via a magnitude triangle inequality that discards the cancellation,
  in both dual bases. The difference kernel `8(Γ'∘Γ')−(Γ∘Γ)` does not rescue it (eigenvalues not
  individually small).
- **Frontier:** the rung is closed only by a *signed* input — either a designed signed kernel with
  provably-balanced eigenvalues (§5A) or a `P`/`Q` joint-phase almost-orthogonality bound (§5B),
  the `lit_sweep21` `[NOT FOUND]`. The `s↔d` self-duality means it can be attacked from the
  additive (OSV) side or the multiplicative (P5) side, but the magnitude-vs-sign gap is the same on
  both.
