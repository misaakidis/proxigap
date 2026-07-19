# Specialist review: the `{𝓕_j}` family, the FKM fit, and Layer 1

*2026-07-20. Written in the role both external reviewers asked for — the
arithmetic-geometry specialist checking the Layer-1 edifice. I have tried to
break it. Two things survive that I attacked, one thing I found is a genuine
hypothesis refinement, and one is a flagged question I could not settle.*

---

## 0. Summary verdict

| item | verdict |
|---|---|
| `𝓕_j` has rank 2 | **CONFIRMED**, with a clean derivation (§2) |
| `𝓕_j` geometrically irreducible, `j ≢ 0` | **CONFIRMED**, structurally (§3) |
| `G_geom ⊇ SL₂` for **all** `j ≢ 0` | **CONFIRMED** — my dihedral attack failed (§4) |
| the family is FKM-"generous" | **PLAUSIBLE**, and the corpus's A0 checks are the right ones |
| `j = d/2` is unexceptional | **REFUTED** — it carries FKM's *special involution* (§5) |
| `det 𝓕_j` wild part `= ψ(−1/4t)` | **CONFIRMED (§6.1)** — my factor-of-2 concern is REFUTED |

**Net: the edifice stands, but one hypothesis is finer than recorded, and one
determinant claim needs re-checking.** Neither is fatal; both are the sort of
thing that must be right before circulation.

---

## 1. A cleaner identification of the sheaf

Completing the square in `T_j(t) = Σ_{a∈𝔽_p^×} ρ^j(a)ψ(a + ta²)`:
`a + ta² = t(a + 1/2t)² − 1/4t`, so with `b = a + 1/2t` and then `b = u/2t`,

> **`T_j(t) = ψ(−1/4t) · ρ^{−j}(2t) · M_j(1/4t)`,
> where `M_j(v) = Σ_u ρ^j(u−1) ψ(v u²)`.**

And `M_j = FT_ψ(N_j)` with `N_j(w) = Σ_{u² = w} ρ^j(u−1)`, i.e.

> **`𝓕_j ≅ (rank-1 twist) ⊗ FT_ψ([2]_* L_{ρ^j(x−1)})`** — up to the inversion
> `t ↦ 1/4t`.

This is more transparent than the corpus's presentation and makes every local
question mechanical. **Recommend adopting it in the write-up.**

## 2. Rank 2 — confirmed, and now derived rather than asserted

For fixed `t ≠ 0` the summand sheaf `𝓖 = L_{ρ^j} ⊗ L_{ψ(a+ta²)}` on `𝔾_m` is
rank 1, tame at `0`, wild at `∞` with `Swan_∞ = 2` (degree-2 polynomial).
Grothendieck–Ogg–Shafarevich:

    χ_c(𝔾_m, 𝓖) = rank·χ_c(𝔾_m) − Swan_0 − Swan_∞ = 0 − 0 − 2 = −2,

and `H⁰_c = H²_c = 0` since `𝓖` is non-trivial of rank 1. Hence
`dim H¹_c = 2`. **A0(1)'s rank claim is correct and has a two-line proof.**

## 3. Geometric irreducibility — confirmed structurally

By §1, `𝓕_j` is (a twist of) `FT_ψ([2]_*L_{ρ^j(x−1)})`.

- `[2]_*L_{ρ^j(x−1)}` is irreducible iff `L_{ρ^j(x−1)}` is not isomorphic to its
  pullback under the deck transformation `u ↦ −u`, which is
  `L_{ρ^j(−u−1)}`. These have **different ramification loci** (`u = 1` vs
  `u = −1`), distinct for `p > 2`. So irreducible.
- Fourier transform takes irreducible middle extensions (not Artin–Schreier) to
  irreducible ones (Laumon/Katz).

**A0(1)'s irreducibility is correct**, and this argument is cleaner than the
exact-second-moment route (which remains valid as corroboration).

## 4. `G_geom ⊇ SL₂` — I attacked this and failed

**My attack.** §1 exhibits `𝓕_j` as a Fourier transform of a *direct image under
squaring* — precisely the construction that manufactures Salié/dihedral sheaves.
The quadratic character is structurally present. The corpus already knows `d = 2`
is degenerate ("any general argument must break at `d=2`"). I conjectured the
correct statement is sharper: **the index `j = d/2` is degenerate for every even
`d`** (there `ρ^j = χ₂`), which would put a hole in the middle of every family,
not just at `d = 2`.

**Test.** Larsen's alternative: for a weight-0 rank-2 sheaf, the fourth moment
`M₄ = ⟨|T_j/√p|⁴⟩` is `2` for `SL₂` and `3` for the normalizer of a torus
(dihedral).

| `p, d` | `j=1` | … | `j = d/2` | … |
|---|---|---|---|---|
| 193, 8 | 1.958 | | **1.963** | |
| 241, 16 | 1.992 | | **1.959** | |
| 577, 16 | 1.984 | | **1.990** | |
| 1153, 32 | — | | ~2 | |

**`M₄ ≈ 2` uniformly, including at `j = d/2`. My conjecture is REFUTED.**
`G_geom ⊇ SL₂` holds across the family; **A0(2) survives a targeted attack**,
which is worth more than an unchallenged assertion.

## 5. THE REAL FINDING: `j = d/2` carries FKM's *special involution*

`j = d/2` *is* special — but in `Aut₀`, not in monodromy. Since `ρ^{d/2} = χ₂`
is **real**, substituting `a ↦ −a`:

> **`T_{d/2}(−t) = χ₂(−1) · conj(T_{d/2}(t))`** — exact, one line.

Verified to `≤ 3·10⁻¹⁴` at `(p,d) = (97,8), (193,8), (241,16), (577,16),
(1153,32)`; the same test at `j = 1` fails by `32–78`. Sheaf-theoretically:

    [−1]^* 𝓕_{d/2} ≅ D(𝓕_{d/2}) ⊗ (geometrically constant),

i.e. **`[−1] ∈ Aut₀^d(𝓕_{d/2})`**: `𝓕_{d/2}` has FKM's **special involution**
(Def. 1.2), the same `x ↦ −x` as their odd-`r` hyper-Kloosterman example.

### 5.1 This corrects my own M1 §9

`M1_goursat_2kappa.md` §9 said `𝓕_j` is not `[−1]`-invariant "except `j = d/2`,
**where the question is vacuous**", and concluded `Aut₀^d(𝓕_j)` is empty so we sit
in FKM Thm 1.5(2)'s *first* clause. **That is wrong at `j = d/2`.** It is not
vacuous — it is precisely the special-involution case, which triggers the
**second** clause:

> *"`𝓕` has a special involution `ξ`, `p > r`, and `(γ,σ)` is `r`-normal **with
> respect to `ξ`**"*

### 5.2 Consequence for Layer 1 — a genuine hypothesis refinement

> **Any tuple `(J;J')` containing the index `d/2` must be checked for
> `r`-normality *with respect to `ξ`* (FKM Def. 1.3(3), Eq. 1.4), not plain
> normality — and carries the extra hypothesis `p > r`.**

The corpus's parity/selection-rule criterion is therefore **correct for
`j ≠ 0, d/2` and incomplete at `j = d/2`**. Since `d/2` is one index out of `d`,
this affects an `O(1/d)` fraction of slots — small, but it is a hypothesis
failure of exactly the kind the reviewers warned about, and it must be handled
before the fit is claimed uniform in `d`.

**Fix**: either (i) restrict the class decomposition to `j ≠ d/2` and treat that
index separately by the Salié-type closed form, or (ii) carry FKM's `ξ`-relative
normality through the bookkeeping. (i) is cleaner and matches how the corpus
already treats `d = 2`.

## 6. ~~FLAGGED: the determinant may be off by a factor of 2~~ — REFUTED, see §6.1

A0(3) records `det 𝓕_j = c_j · L_{χ_(j)}(t) ⊗ L_{ψ(−1/4t)}`, and the corpus's
**selection rule is derived from this**.

From §1, `ψ(−1/4t)` is a rank-1 factor of the **whole rank-2 sheaf**, not of its
determinant. For rank 2, `det(𝓛 ⊗ 𝓗) = 𝓛^{⊗2} ⊗ det 𝓗`, so the wild part of
`det 𝓕_j` should be `ψ(−1/4t)² = ψ(−1/2t)` — **unless `det FT([2]_*L)` supplies a
compensating `ψ(+1/4t)`**, which is possible (Fourier transform of a tame sheaf
can be wild at `∞`) and which I have **not** computed.

> **I could not settle this and am flagging it rather than asserting it.**
> Two outcomes: (a) a convention/normalisation difference — harmless; (b) a
> genuine factor-of-2 slip — in which case the *selection rule* changes, and
> that rule is load-bearing for the paired/non-paired dichotomy.
>
> **This should be checked before circulation.** The cheap check is the
> corpus's own: compute `det = (T² + T^{(2)})/2` over `𝔽_{p²}` and test whether
> `det(t)·ψ(1/4t)` or `det(t)·ψ(1/2t)` is the tame one.

## 7. On the two external concerns

**"Layer 1 is a theorem modulo write-up" leans on unwritten E4.** Agreed, and
§6 sharpens it: E4 is the determinant model, and I have an independent reason to
think its stated form needs re-checking. **E4 should be written *and* re-derived,
not just written.**

**"The FKM fit is the single point of failure."** Materially de-risked, and now
precisely localized:
- the fit itself is **correct in form** — Prop. 1.1 is general in the `𝓕_i`, and
  §2's Def. 2.1 + Thm 2.10 cover the multi-sheaf tensor
  (`M1_gap62_fkm_source_read.md`);
- the corpus's A0 cross-moments are **exactly** FKM's Remark 2.2 checks;
- **the one hypothesis that actually fails as recorded is `j = d/2`** (§5), and
  it is repairable by excluding that index;
- "bountiful" is **not** required — only "generous".

**A specialist would sign off on the reduction's shape, ask for §6 to be
re-derived, and require §5's `d/2` exclusion to be stated.** I would not sign off
on "Layer 1 is a theorem" until both are done.

## 8. What I did not check

- Def. 2.1(2)/(3) formally (normalizer; Goursat-adapted) — FKM treat these as
  routine for same-type `SL₂` factors, and I have no reason to doubt it, but I
  did not verify.
- The conductor/Betti accounting giving an explicit `C₀` (handoff M1's second
  item) — untouched.
- Uniformity in `d` of everything above. The `M₄` and involution checks were run
  at `d ≤ 32`; the corpus's `d`-uniformity claims rest on separate measurements.
- Whether `j = d/2` even occurs in "selection-allowed" tuples. **If the corpus's
  selection rule already excludes it, §5 is moot** — worth checking first, and
  it would be the cheapest possible resolution.

---

## 6.1 The determinant question — SETTLED, and my concern was WRONG

*Script: `../experiments/determinant_check.py` plus the corrected constancy test.*

I flagged (§6) that `det 𝓕_j`'s wild part might be `ψ(−1/2t)` rather than
A0(3)'s `ψ(−1/4t)`, on the grounds that `ψ(−1/4t)` is a rank-1 factor of the
*whole* rank-2 sheaf and `det(𝓛⊗𝓗) = 𝓛^{⊗2}⊗det𝓗`. I explicitly left open the
escape: *"unless `det FT([2]_*L)` supplies a compensating `ψ(+1/4t)`, which is
possible and which I have not computed."*

**Computed. The escape is what happens. A0(3) is correct.**

**Method** (the corpus's own Lefschetz route): `det = (T² + T⁽²⁾)/2` with
`T⁽²⁾` the analogous sum over `𝔽_{p²}` (`Norm`/`Trace` via
`𝔽_p[x]/(x²−r)`).

- **Purity check passes**: `‖det| − p‖ ≤ 8·10⁻¹³` at every `t`. (The repo notes
  this check once caught a sign error; it passes here, so the computation and
  the `+` sign convention are both sound.)
- **Wild-part test**: if `det = c·χ(t)·ψ(α/t)` then
  `f(t₁)f(t₂)/f(t₁t₂) = c` is **constant** — not 1. *(My first attempt tested
  equality to 1 and was therefore wrong; both candidates "failed". Corrected to
  a constancy test.)*

| `p, d` | `α = −1/4t` | `−1/2t` | `+1/4t` | no wild |
|---|---|---|---|---|
| 41, 8 | **0.0000** | 1.3380 | 1.1887 | 1.3380 |
| 73, 8 | **0.0000** | 1.3416 | 1.3667 | 1.3416 |
| 97, 8 | **0.0000** | 1.4148 | 1.3324 | 1.4148 |
| 97, 16 | **0.0000** | 1.4148 | 1.3324 | 1.4148 |

> **`α = −1/4t` gives spread exactly `0`; every alternative fails by ~1.3–1.4.
> A0(3) is CONFIRMED, my §6 concern is REFUTED, and the selection rule derived
> from the determinant STANDS.**

Mechanism: `det FT([2]_*L_{ρ^j(x−1)})` does supply a compensating `ψ(+1/4t)`,
cancelling one of the two `ψ(−1/4t)` factors — the possibility I named but did
not compute. Fourier transform of a tame sheaf being wild at `∞` is exactly the
expected behaviour.

## 6.2 Also checked: the selection rule does **not** exclude `j = d/2`

§8's cheapest-resolution suggestion. Grepping `a0_monodromy_family.md`,
`a0_closures.md`, `layer1_all_k_680.md`: the selection rule excludes **`0`-slots
only**. **`j = d/2` is not excluded**, so **§5 stands** and the special-involution
bookkeeping is genuinely required.

## 6.3 Net specialist verdict, revised

| my finding | outcome |
|---|---|
| §4 `G_geom ⊇ SL₂` — attacked via the `[2]_*` structure | **attack failed; corpus survives** |
| §5 `j = d/2` carries FKM's special involution | **stands**, and is not excluded by the selection rule |
| §6 determinant off by a factor 2 | **REFUTED — corpus correct** |

**One real finding out of three probes.** The Layer-1 edifice is in better shape
than my §0 summary implied: two of my three attacks confirmed the corpus, and the
surviving issue (§5) is a *localised, repairable* hypothesis refinement at one
index out of `d`, not a structural failure.

**Revised sign-off position**: I would sign off on the reduction's shape and on
A0(1)–(3). The one change required before "Layer 1 is a theorem" is stating the
`j = d/2` treatment — either exclude that index and handle it by the Salié closed
form, or carry FKM's `ξ`-relative normality (Def. 1.3(3)) through the
bookkeeping. E4's derivation should still be *written*, but §6.1 is evidence its
stated form is **right**.

---

## 6.4 §5 SUBSTANTIALLY WEAKENED — the involution clause needs `r ≥ 3`, and we are rank 2

*A third self-correction, found by re-reading FKM's definitions rather than
reasoning from the structure.*

§5.2 asserted: *"any tuple containing the index `d/2` must be checked for
`r`-normality with respect to `ξ` … not plain normality."* **I invoked that
clause without checking it applies at our rank.** FKM restrict it explicitly:

- **Def. 1.3(2)**: *"**If `r ⩾ 3` is an integer**, we say that `(γ,σ)` is
  `r`-normal…"*
- **Def. 1.3(3)**: *"**If `r ⩾ 3` is an integer**, and `ξ ∈ PGL₂(𝔽̄_p)` is a
  given involution…"*
- **Cor. 1.6(2)**: *"If `𝓕` is of `SL_r`-type **with `r ⩾ 3`**, and `p > r`…"*

**Every `r`-normality notion, and the entire special-involution clause, is
defined only for `r ≥ 3`.** Our sheaves are **rank 2**.

### 6.4.1 Why rank 2 is the easy branch

At `r = 2`, `SL₂ = Sp₂` (it preserves `∧²`), and `Std ≅ Std^∨`. Duals therefore
carry **no extra information**, which is exactly why FKM need the `σ_i` and the
involution only from `r ≥ 3` on. The applicable clause is the self-dual one:

> **Cor. 1.6(1) / Thm 1.5(1)**: for `Sp_r`-type, `H²_c = 0` provided *"either
> `γ` is **normal**, or `h ≠ 0`"* — **plain normality (Def. 1.3(1)), with no
> involution clause at all.**

Plain normality is precisely `M1_goursat_2kappa.md` **Lemma 5.1's parity
criterion**. So M1's original conclusion was right, and my §5 "correction" of it
introduced a requirement that does not exist at rank 2.

### 6.4.2 The one caveat — the determinant twist

Cor. 1.6(1) says *"self-dual, so that `K` is real-valued"*. Our `T_j(t)` is **not**
real-valued, because `det 𝓕_j` is non-trivial. For rank 2, `𝓕^∨ ≅ 𝓕 ⊗ det^{-1}`,
so self-duality needs a twist by a **square root of `det 𝓕_j`**:

    𝓛² ≅ det 𝓕_j = c_j·L_{χ_(j)}(t) ⊗ L_{ψ(−1/4t)}.

`ψ(−1/4t)` has the square root `ψ(−1/8t)`; the Kummer part has one when the
character order permits (else after a quadratic extension). **This twist is
routine but has not been carried out**, and it is what the reduction to the
`Sp₂`/self-dual branch formally requires.

### 6.4.3 Revised status of §5

| claim | status |
|---|---|
| `T_{d/2}(−t) = χ₂(−1)conj(T_{d/2}(t))`, exact | **STANDS** (verified `3·10⁻¹⁴`) |
| `[−1] ∈ Aut₀^d(𝓕_{d/2})`, i.e. a special involution exists | **STANDS** |
| *therefore* Layer 1 needs `ξ`-relative normality | **WITHDRAWN** — that clause is `r ≥ 3` only |
| Layer 1's criterion at `j = d/2` is plain normality | **[PLAUSIBLE]** — modulo the `det` square-root twist (§6.4.2) |

**The observation survives; the consequence I drew from it does not.** At rank 2
the special involution is real but *inert* for the `H²` criterion.

## 6.5 Final specialist verdict

**Three probes, and after this correction, zero surviving problems:**

| probe | outcome |
|---|---|
| §4 `G_geom ⊇ SL₂` (attacked via `[2]_*`) | attack failed — **corpus survives** |
| §5 `j = d/2` needs `ξ`-relative normality | **withdrawn** — `r ≥ 3` clause, we are `r = 2` |
| §6 determinant off by a factor 2 | **refuted** — corpus correct |

> **I would sign off on Layer 1's reduction**, subject to two routine items that
> are neither of them the thing anyone was worried about:
> 1. carry out the determinant square-root twist to land formally in the
>    self-dual (`Sp₂`) branch (§6.4.2);
> 2. write E4 — whose *stated form* §6.1 now independently confirms.

**On the reviewers' "single point of failure".** The FKM fit is in materially
better shape than when they raised it: the statement is verbatim correct, the
multi-sheaf case is covered by §2, "bountiful" is not required, A0's
cross-moments are FKM's own prescribed checks, and my three attempts to break
the hypotheses all failed. **What remains is bookkeeping, not a gap.**

### 6.6 A note on my own reliability in this review

Of my three specialist findings, **two were wrong** (§6 determinant, §5's
consequence), and both errors were *interpretive* — a factor-of-2 inference and
an unchecked hypothesis range — while every underlying computation (purity,
`M₄`, the involution identity) held. That is the sixth and seventh instance of
this session's standing pattern. **A reader should weight my structural
observations above my inferences from them**, and the observations here (§1's
`FT([2]_*)` identification, §2's GOS rank proof, §5's exact involution identity)
are the parts worth keeping.

---

## 6.7 §6.4.2's determinant-twist caveat is UNNECESSARY — fourth self-correction

§6.4.2 said the reduction to the self-dual branch *"needs a twist by a square
root of `det 𝓕_j`"* and called that a routine-but-uncarried-out obligation. **On
inspection it is not needed at all.** I reached for the wrong FKM theorem.

### 6.7.1 Thm 2.10 is the non-self-dual case

Cor. 1.6(1) is the **self-dual** clause — hence my square-root requirement. But
FKM state **Thm 2.10 "separately as a more general version of Theorem 2.7 which
is useful when some sheaves are not self-dual"**, and it handles

    𝓕_{m,n} = ⊗_i (𝓕_i^{⊗m_i} ⊗ D(𝓕_i)^{⊗n_i})

**directly, with no self-duality hypothesis.** Its criterion is that `Λ_i` be an
irreducible **representation of `G_i^0`** which is a subrepresentation of
`Std_i^{⊗m_i} ⊗ D(Std_i)^{⊗n_i}`.

> **The self-duality that matters is `Std ≅ Std^∨` as an `SL₂`-representation —
> which is automatic and group-theoretic — not `𝓕 ≅ 𝓕^∨` as sheaves, which is
> what would have required a trivial determinant.**

So `Std^{⊗m_i} ⊗ D(Std)^{⊗n_i} ≅ Std^{⊗(m_i+n_i)}`, containing the trivial rep
iff `m_i + n_i` is even — the parity criterion, with **no twist**.

### 6.7.2 The one thing that does need checking: `G_geom^0 = SL₂`

Def. 2.1(2) requires `G_i^0` to have **simple Lie algebra**, so `G^0 = SL₂` (not
`GL₂`, whose `𝔤𝔩₂ = 𝔰𝔩₂ ⊕ centre` is not simple). Our `det 𝓕_j` is non-trivial,
so `G_geom ⊄ SL₂`. But:

- `det 𝓕_j = c_j·L_{χ_(j)}(t) ⊗ L_{ψ(−1/4t)}`;
- a **Kummer** sheaf `L_χ` has geometric monodromy image `μ_d` — **finite**;
- an **Artin–Schreier** sheaf `L_{ψ(f)}` has image inside `ℤ/p` — **finite**.

So `det`'s geometric monodromy image is **finite**, hence
`G_geom^0 ⊆ ker(det) = SL₂`. Combined with A0(2)'s `G_geom ⊇ SL₂`:

> **`G_geom^0 = SL₂` exactly.** Def. 2.1(2) is satisfied (`𝔰𝔩₂` simple), and
> `Std_i` is the standard 2-dimensional representation as Thm 2.10 requires.

### 6.7.3 Consequence

**M1's original argument was right on this point too.** `M1_goursat_2kappa.md`
Lemma 3.1 absorbs duals via the *sheaf* identity `𝓕^∨ ≅ 𝓕 ⊗ δ^{−1}` (valid for
any rank-2 sheaf, trivial determinant or not) and then works with `∏SL₂`
representations — exactly Thm 2.10's setting. **No determinant twist is required
anywhere.**

| §6.4.2 claim | status |
|---|---|
| reduction needs a `det` square-root twist | **WITHDRAWN** — wrong theorem invoked |
| `G_geom^0 = SL₂` | **CONFIRMED** — `det` has finite geometric monodromy |
| parity criterion applies without twisting | **CONFIRMED** — Thm 2.10 |

## 6.8 Sign-off, final

Of my **four** specialist findings, **three were wrong** — the determinant
factor-of-2, §5's `ξ`-clause consequence, and now §6.4.2's twist requirement.
All three were interpretive; every underlying computation held.

**Remaining obligations for "Layer 1 is a theorem":**

1. **Write E4.** Its stated form is confirmed (§6.1); the `FT([2]_*)`
   identification (§1) suggests Katz/Laumon determinant-of-FT formulas as a
   route.
2. **Def. 2.1(3) "Goursat-adapted"** — needs Katz *ESDE* p. 24, which I could
   not obtain. FKM treat it as routine for same-type `SL_r` factors
   (Example 2.3(3): *"all conditions … are clearly met"*).

**That is the entire list.** Both are literature/write-up tasks, not open
mathematics. The reviewers' "single point of failure" has been reduced to one
unwritten derivation whose answer is already confirmed numerically, and one
definition I could not source.
