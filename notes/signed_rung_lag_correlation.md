# The signed rung as a half-period lag correlation of the banked F-array (2026-07-20)

*Task from `lit_sweep22_joint_PQ.md` (Item 1: joint `(𝓕,𝓕⊗L_λ)` is FOUND in the
COMPLETE world, incomplete `[NOT FOUND]`): push the signed rung into the complete-sum
world via the corpus's own twist decomposition, and ask whether the banked per-class +
reflection symmetries kill any part EXACTLY by reindexing. Builds on
`signed_Tg_rung_attack.md`, `a0_monodromy_family.md` (the `T_j`/`𝓕_j` family, inputs 1–5),
`theorem_G_tame.md`, `V_JD_alg_lemma.md` (the `2^κ`-reindexing precedent). Numerics:
`experiments/class_shift_lag.py`. κ=2 anchor first. Tags per discipline.*

Notation: `𝔽_p^×` cyclic of order `p−1 = n·d`, `n=|μ_n|=2^v≈√p`, `d=(p−1)/n`. `ρ` a fixed
generator of the character group. The banked **complete twisted quadratic sum**
```
S_k(t,u) = Σ_{a∈𝔽_p^×} ρ^k(a) e_p(ta+ua²)     (k ∈ ℤ/(p−1)),
```
whose t-line sheaf is `𝓕_k` (`a0_monodromy_family.md`); `F(J;J') := (1/p²)Σ_{t,u}
∏_i S_{k_i} · \overline{∏_i S_{k_i'}}` is the banked 6-fold class correlation
(`= ⟨𝓖_J,𝓖_{J'}⟩`, `𝓖_J=⊗𝓕_{k_i}`).

---

## 1. The exact class-coordinate (lag) formulation [DERIVED + verified]

**Class support of `P` and `Q`.** `μ_n = {a : a^n=1}`; characters trivial on `μ_n` are
`ρ^k` with `n|k`, so `1_{μ_n}(a) = (1/d)Σ_{m=0}^{d−1} ρ^{nm}(a)`. The order-2 character
`λ` of `μ_n` is the restriction of `ρ^{n/2}` (check: `ρ^{n/2}(g^d)=ζ^{(p−1)/2}=−1=λ(g^d)`),
so `λ·1_{μ_n} = (1/d)Σ_m ρ^{n/2+nm}`. Hence
```
P(t,u) = (1/d) Σ_{m=0}^{d−1} S_{nm}(t,u),     Q(t,u) = (1/d) Σ_{m=0}^{d−1} S_{n/2+nm}(t,u).
```
> **`Q` is `P`'s class array shifted by `n/2` — half the class spacing `n`** (equivalently a
> half-integer step in the normalized class coordinate `m=k/n ∈ ℤ/d`, i.e. `P` on the "even",
> `Q` on the "odd" sites of the `(n/2)`-refined lattice of `2d` classes).
> **[Coordinator's "`d/2`" corrected to `n/2`.]** `λ = ρ^{(p−1)/2}|_{μ_n}` holds only when `d`
> is odd; `λ = ρ^{n/2}|_{μ_n}` is the general convention.

Verified (`class_shift_lag.py`): `|P − (1/d)Σ S_{nm}| , |Q − (1/d)Σ S_{n/2+nm}| ≲ 10^{−14}`.

**The signed rung as a lag correlation.** Since `R_3(μ_n)=(1/p²)Σ|P|^6 = (1/d^6)Σ_{J,J'∈(nℤ)³}
F(J;J')` and `R_3(μ_{n/2})=(1/(2d)^6)Σ_{J,J'∈((n/2)ℤ)³}F`,
```
SIGNED_3 = 2^6 R_3(μ_{n/2}) − R_3(μ_n)
         = (1/d^6) [ Σ_{J,J'∈((n/2)ℤ)³} F(J;J')  −  Σ_{J,J'∈(nℤ)³} F(J;J') ]
         = Σ_{∅≠T⊆[6]} Φ_T,    Φ_T := (1/d^6) Σ_{J,J'∈(nℤ)³} F( J,J' with the T-coords shifted by n/2 ).
```
> **The signed rung `⟺` the `F`-array's autocorrelation at half-period lag `n/2`:** each
> `Φ_T` correlates the 6-fold complete-sum array against itself with the coordinates in `T`
> lag-shifted by `n/2`, and `SIGNED_3` sums the `63` nontrivial lags. (`Φ_T` is exactly the
> twist count `R_3^{λ_S}` of `signed_Tg_rung_attack.md` in class coordinates.)

Verified (`class_shift_lag.py`): `SIGNED_3 = 64 R_3(μ_{n/2}) − R_3(μ_n)` to `10^{−11}`.

---

## 2. κ=2 anchor: the lag sum is a closed-form Gauss-sum expression (exact)

The banked **2-point ray identity** (`a0_monodromy_family.md` input 2) is *lag-stationary*:
```
Σ_t S_j \overline{S_{j'}}  depends on the lag j−j' only:  = p·ρ^j(−1)·ρ^{j'−j}(−2)·g(ρ^{j−j'}),
```
magnitude exactly `p^{3/2}` (a Gauss sum of the lag character). At κ=2 the 4-point
correlations `F_2(J;J')` are **Wick-exact** — they factor into these 2-point pieces (the pair
constraints force multiset pairing, `R_2=D_2`). So `SIGNED_2 = 16 R_2(μ_{n/2})−R_2(μ_n)` is a
**closed-form sum of the banked lag Gauss identities**, evaluating to the exact polynomial
```
SIGNED_2 = 6s² − 7s   (verified to the integer, signed_Tg_rung.py; excess₂ ≡ 0).
```
> **κ=2 verdict.** The lag correlation at κ=2 is *fully determined by the 2-point
> lag-stationary Gauss identities* — no residual, `excess₂=0` reproduced. The rung is closed at
> κ=2 precisely because everything is 2-point, and the 2-point F-array **is** lag-stationary.

---

## 3. What reindexing kills EXACTLY — and what it cannot

**(i) Reflection kills the imaginary part exactly.** `S_{−k}(t,u)=\overline{S_k(−t,−u)}`, so
```
F(−J;−J') = \overline{F(J;J')}   (verified 10^{−11}, class_shift_lag.py).
```
Crucially `−(n/2+nℤ)=n/2+nℤ`: **reflection preserves the odd/even class parity**, hence maps
each lag config `T` to itself and pairs `(J,J')↔(−J,−J')`. So every `Φ_T` is real, and
`SIGNED_3` is real. **Reindexing by reflection kills `Im F` exactly — but only *conjugates*
`F`; it never *negates* it, so the real part (the size) is untouched.**

**(ii) The conjugation involution adds nothing on the half-classes.** The FKM involution
`S_{−k}=ρ^k(−1)\overline{S_k(−t,\cdot)}` carries sign `ρ^{n/2}(−1)=i^{n}=+1` for `n≥4` (our
range), so on the shifted (odd) classes it *reinforces* reality with `+` sign — no negation.

**(iii) The diagonal (paired) part is killed exactly.** For paired configs `J'=perm(J)`, `F`
factors into the 2-point Gauss identities (§2), and their signed lag-sum is the exactly-known
diagonal polynomial `Σ_{T≠∅}D_3^{λ_T} = 42s³−135s²+124s`. **Reindexing + the exact 2-point
evaluation removes the entire diagonal contribution in closed form** — the analogue of what
`V_JD_alg_lemma.md` did for the `(ℤ/2)^κ`-symmetric pieces (those were diagonal-equal and
resummable; here the diagonal-paired `F`'s are the resummable part).

> **Reindexing verdict.** Exactly killed: **(a)** the imaginary part of the whole signed sum
> (reflection), and **(b)** the diagonal/paired part in closed form (2-point Gauss identities).
> **NOT killed:** the real part of the **non-paired (cross-`J`)** lag correlations — no banked
> symmetry negates `F`, so no further exact cancellation. This is the same "reality, not
> vanishing" wall, now located precisely at the cross-`J` lag terms.

---

## 4. The residual as a complete-sum statement — and does FKM/Goursat now apply?

**Residual (complete-sum form).**
```
SIGNED_3^{res} = (1/d^6) Σ_{ (J;J') non-paired, ≥1 odd (n/2-shifted) index } Re F(J;J').
```
Each `F(J;J')` is a complete `𝔽_p`-correlation of the tensor sheaves `𝓖_J = ⊗𝓕_{k_i}` and
`𝓖_{J'}`. A *lag* term shifts some indices by `n/2`, and — the key structural gift —
```
𝓕_{k+n/2} = 𝓕_k ⊗ L_{ρ^{n/2}} = 𝓕_k ⊗ L_λ   (the QUADRATIC twist).
```
So each lag-pair `(𝓖_J , 𝓖_{J+shift})` is a tensor pair of a sheaf and its **quadratic
twist**, and by the banked pairwise distinctness (`a0` input 2: `𝓕_k ≇ 𝓕_{k'}` for `k≢k'`,
hence `𝓕_k ≇ 𝓕_k⊗L_λ`) they are **twist-distinct — exactly the FKM/Goursat hypothesis**.

> **Per-pair: YES, FKM applies.** Each non-paired lag correlation `F(J;J')` is bounded by FKM
> sums-of-products / GKR Goursat, `|F(J;J')| ≪ p^{7/2}` (`= G_tame` / per-class Layer 1,
> banked). This is precisely `lit_sweep22` Item 1's *complete-world* joint-`(𝓕,𝓕⊗L_λ)`
> independence, now reached **per class pair** — the shift `n/2` converts each incomplete
> `(P,Q)` cross term into a complete twist pair the literature *does* handle.

**Per-sum: NO more than triangle (the wall persists).** Summing `|F|≪p^{7/2}` over the `~d^6`
class lattice reproduces the triangle bound (`= B2_weak`, one `d` too weak at `√p`). The lag
structure *would* give a genuine `L²`/Parseval gain **iff the 6-point `F`-array were
lag-stationary** the way the 2-point array is (§2). It is **not** for non-paired configs:
`F(J;J')` is not a function of the lag pattern alone (that is exactly the cross-`J`
content). So the sum inherits only triangle.

> **The sharpest residual statement (two equivalent forms):**
> **(A) 6-point lag-Parseval.** `Σ_{(J;J') non-paired} Re F(J; J+n/2·1_T)` admits an
> `L²`/spectral evaluation beyond triangle — i.e. the 6-point `F`-array is lag-stationary /
> Parseval-summable at half-period, extending the banked **2-point** ray identity (§2) to 6
> points. **[OPEN / NOT FOUND].**
> **(B) Conductor-scaling signed large sieve.** The family `{𝓖_J ⊗ 𝓖_{J+n/2·1_T}^∨}_J` of
> twist-distinct tensor pairs satisfies a large-sieve inequality **uniform in the conductor**
> at lag `n/2` (family size `~d^6` scales with the conductor). **[OPEN / NOT FOUND]** — this is
> `lit_sweep21/22`'s hole, now pinned to a *half-period-lag autocorrelation* of pairs each of
> which FKM already controls individually.

---

## 5. Net verdict

- **Exact lag form (verified):** `Q` = `P`'s class array shifted by `n/2`; `SIGNED_3` = the
  `F`-array's half-period-lag autocorrelation (`63` lag terms `Φ_T`).
- **κ=2:** closed by the 2-point lag-stationary Gauss identities; `excess₂≡0`, `SIGNED_2=6s²−7s`
  exact. The rung is 2-point-exact.
- **Reindexing kills exactly:** the imaginary part (reflection `F↦\overline F`, parity-preserving)
  and the diagonal/paired part (2-point Gauss closed form). It does **not** negate `F`, so the
  real cross-`J` residual survives — reality, not vanishing.
- **The residual is a complete-sum object the literature reaches PER PAIR:** the `n/2` shift
  makes each cross term a `(𝓕, 𝓕⊗L_λ)` quadratic-twist pair (banked twist-distinct), FKM/Goursat
  gives `≪p^{7/2}`. **But the SUM over the class lattice inherits only triangle** — the missing
  input is a **6-point lag-Parseval / conductor-uniform signed large sieve** (§4A/B), the same
  wall, now sharply posed as: *extend the banked 2-point lag-stationarity of the `S_k`-array to
  the 6-point `F`-array at half-period lag.*

This is progress of localization, not closure: the signed rung is now a **half-period
autocorrelation of complete-sum objects whose individual values and pairwise (twist-distinct)
monodromy are entirely banked** — the whole gap is the *summed* lag-Parseval identity, which κ=2
possesses (2-point) and κ=3 lacks (6-point). No banked symmetry supplies it (§3); it is the
conductor-scaling signed large sieve, and the lag/quadratic-twist structure is the most concrete
handle yet on why FKM's complete-world Goursat does not, by itself, sum.

### External statement worth a targeted check
A **6-point (or general `2k`-point) analogue of the FKM/Katz 2-point lag-stationary correlation**
for the twisted-quadratic sheaf family `{𝓕_k}` — i.e. an autocorrelation/Parseval identity for
`∏𝓕_{k_i}` at fixed lag, uniform in `d`. FKM sums-of-products bound each term; a *summed* identity
at fixed lag (Katz C&E predicts cross-orthogonality but is not packaged for the `d`-scaling class
lattice) is the precise [NOT FOUND]. Contacts (sweep #22): Katz, Kowalski, Michel, Fresán.
