# Rethink — stop rewriting Exc; prove concentration with variance proxy F

*2026-07-24. After certificate shape + var_frac identity check.
Scripts: `c1_varfrac_identity.py`. C1 [OPEN].*

---

## 1. What was wrong with the recent approach

We kept manufacturing **equivalent rewrites** of `N̄>pois` and treating them
as new levers:

| rewrite | relation |
|---|---|
| `z_max > z_pois` | ≡ Exc (definition) |
| `z≤4.5` spike cut | tautological for large p |
| `var_frac > vf_need(F)` | **≡ Exc** algebraically: `vf/vf_need=(z/z_pois)²` |

Checked on 323 cells: Exc⇔`vf>vf_need` with **0** mismatches either way.
So “prove var_frac small under F<0.9” **is the same theorem** as
`F<0.9⇒N̄≤pois`, not a reduction.

Dual pointwise tools (Newton maj, Coh, D*, axis L) explain ★ and bound
`|A|`, but max is an **extreme-value** question about orbit heights. That
mismatch is why maj-CERT liquids and maj-FAIL liquids both exist, and why
SOFT_B is invisible to axis Newton.

---

## 2. New spine: baseline was wrong for FALSE; spike is the real anomaly

Classical `poisMax = λ + √(2λ log N_z)` is the EV law for **Poisson(λ)**
(variance = λ, i.e. F=1).

Variance-adjusted proxy (Bernstein / subgaussian with σ² = Fλ):

    pois_F := λ + √(2 F λ log N_z).

Empirics (ops≤2e8, 285 cells):

| observation | meaning |
|---|---|
| Many FALSE have N̄>pois but **N̄≤pois_F** | e.g. `(24,12,193)` 1.146 vs pois, **0.988** vs pois_F; `(32,8,353)` 1.117→**0.932** |
| So most “FALSE condensation” is **consistent with large F** | not a miracle max; mis-baseline |
| N̄>pois_F on 78/285 | true heavy-tail / spike anomalies |
| Among F<0.9, N̄>pois_F on 21 cells | includes liquids with *small* F (pois_F tight) + `(24,7,73)` + ★ boundary |

**Moral:** Against the honest variance proxy, supercritical F≥1 often looks
fine. The hard phenomenon is **max exceeding what F predicts** — i.e.
failure of subgaussianity / single-orbit spike. That is exactly classical
SOFT_B (`vf=0.156`, N̄/pois_F=1.123).

Keep the clean prize statement (simpler baseline):

    F<0.9 ⇒ N̄≤poisMax   except {(24,7,73)}     [EMP on ops≤5e8]

but **prove it via concentration**, not via dual maj:

    under F<0.9, orbit heights are subgaussian with proxy ≲ λ
    ⇒ union bound gives N̄≤pois; only spike cells escape.

---

## 3. Approach going forward

### Do

1. **Orbit-height concentration lemma.** Model `{g_O}` as ~ν weakly
   dependent r.v.s with mean λ and variance ≤ Fλ. Prove Bernstein /
   Serfling-type tail under the combinatorial structure of G
   (m-subset sampling / U-statistic on μ_n). Inspiration: Serfling
   inequality, boolean hypercontractivity, PAC-Bayes for empirical
   processes — not Lee–Yang D*.

2. **Classify spike escape.** Escape from subgaussianity ⇔ large IPR /
   `var_frac`. Empirically among F<0.9 Exc vs pois, only `(24,7,73)`.
   Bound M-phase alignment that produces IPR≳0.12, or finite-check that
   cell.

3. **FALSE toolkit = bound F (or use pois_F).** Once F is controlled,
   max often follows; residual N̄>pois_F FALSE are separate (rarer).

4. **Keep poisMax as primary** for writeups; mention pois_F as the
   analytic proxy that clarifies FALSE vs spike.

### Don’t

- More Exc rewrites (z, vf, Coh★, …)
- Axis Newton maj as max certificate
- Star discrepancy as P0
- Growing exception lists without a concentration lemma

---

## 4. Formula target (the one that would close liquid⇒max)

Want, for each orbit height g_O (or each site, then transfer to orbits):

    P(g_O ≥ λ + t) ≤ exp( − t² / (2 F λ) )     (or / (2λ) if F≤1)

then

    P(N̄ ≥ pois) ≤ ν · exp(− log N_z) ≲ 1/n   (negligible / empty on finite band).

The missing input is **why** G (or g_O) has that subgaussian proxy when
F<0.9. Combinatorial structure: G is a sum over m-subsets of indicators —
degree-m chaos on the boolean lattice of μ_n; hypercontractivity would
give moment comparisons κ_{2k}^{1/k} ≲ F λ, restoring the moment ladder
(D3) *with the right variance*.

---

## 5. First hypercontractive probe  [EMP]

Relative moments `rel_k = (E|G−λ|^{2k})^{1/(2k)} / √(Fλ)`
(subgaussian ⇒ `rel_k ∼ √k`):

| cell | class | F | rel_5 | N̄/pois |
|---|---|---|---|---|
| liquids | OK | 0.3–0.5 | **~2.0** | <1 |
| FALSE | F≥1 | 2–2.5 | **~2.0–2.5** | >1 vs pois, often OK vs pois_F |
| ★ | SOFT_B maxOK | 0.76 | 2.57 | 0.988 |
| **(24,7,73)** | classical soft | 0.64 | **3.43** | 1.048 |
| near-FALSE | softExc | ~0.9 | **~3.0** | >1 |

FALSE looks **gaussian relative to its own F**; SOFT/near-FALSE show
**hypercontractive deficit** (moments grow too fast). This matches the
pois_F story and points P0 at boolean/U-statistic hypercontractivity for
G, with spike cells as the deficit locus.

---

## 6. Status

| item | status |
|---|---|
| vf↔Exc identity | **tautology** (banked) |
| pois_F clarifies FALSE vs spike | **[EMP]** |
| `F<0.9⇒N̄≤pois` except `(24,7,73)` | **[EMP]** keep as theorem shape |
| hypercontractive deficit marks soft Exc | **[EMP]** — refined in `c1_hypercontractive.md` (`C_*`) |
| (HC½) `C_*≤3/2` ⇒ max OK for F<0.9 | **[EMP]** cut; proof **[OPEN] P0** |
| M-spike bound at `(24,7,73)` | **[OPEN]** escape (`C_*=1.54`) |

C1 [OPEN].
