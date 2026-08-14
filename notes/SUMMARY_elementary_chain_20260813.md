# SUMMARY — 2026-08-13 elementary chain, mixed cell, and what is still open
**2026-08-13.** Index of the day’s work on the bound side of the Proximity Prize.
The prize is **not proved**. Attack/ceiling (crystal staircase `L(δ)`) was already
largely closed; safety on the strip `(δ_B, r_E)` remains S-B″. This round rewrote
S-B″ as a polynomial chain, killed two candidate finishes, and split the remaining
cell until it is an explicit Padé / Hankel equation.

Entry point: `notes/PROOFCHAIN_elementary_20260813.md`.

---

## 0. The prize, in one line

T1: `ε_mca` is the number `N` of monic squarefree `P | x^n−1` with a gap of length
`h` under the leading term, up to `poly(n)/p`. Crystal `P(x)=Q(x^M)` is Theorem A,
count `C(n/M, j/M)`. Residual = the rest. Bound the rest, or the prize is open.

---

## 1. What was retracted or killed

| claim | status | where |
|---|---|---|
| Lemma K (residual unpaired size drops to 3) | **false**; size-3 is the easy residual (GV); the strip is large `s` | `PROOFCHAIN_ag`, elementary chain review |
| Polarisation: residual support on `o(n)` unpolarised bits | **killed at `n=16`**: `s/n=Θ(1)`, median `≈1/4`, *rises* with `p` | `CENSUS_lc_residual` |
| Stickelberger leftover of `d₁` is 2-smooth | **killed**: `d₁=1649=17×97` on a residual 7-set | `CENSUS`; annealed side already dead in `targetE_stickelberger_route` |
| Coppersmith / NTRU | **no**: smallness is x-adic, not p-adic | `INSPIRE` |
| Lemma LC as emptiness | **false** at `n=16` (`3600` residual at `(17,1)`) | `CENSUS` |
| Pigeonhole forces the kernel | **wrong object**; annealed `C(n,j)/p^h` is a character coefficient | `IDENTITIES_not_pigeonhole` |

Games-Chan `LC_2 ≥ n/2` on every residual: **holds** (already Proposition U′).

---

## 2. The elementary chain (what is proved or elementary)

```text
ε_mca
  ──T1──►    #{ P | x^n−1, gap h }                      [PROVEN]
  ──gcd──►   P = H(x²) P_U,  gcd(P_U, P_U(−x))=1        [ELEM]
  ──U′──►    deg P_U = 0 or ≥ 3                         [ELEM]
  ──deg 0──► recurse → crystal / Theorem A              [PROVEN]
  ──deg 3──► u+v+w=0 → O(n^{5/3})                       [GV/HBK]
  ──D2/D3──► minimals; excess O(1) → poly(n)            [PROVEN]
  ──G──►     P(x)P(−x)=G(x²), gap ⌊h/2⌋, deg G=deg P    [ELEM]
  ──U′(G)──► (U) unpaired log₂ h steps → empty on strip
             (E) even → Theorem A
             (M) mixed at first 2-collision             [OPEN]
```

**Proposition G** (`PROP_G_gap_halve`): squaring an unpaired locator halves the gap.
Unpaired iterated `⌊log₂ h⌋` times gives `s ≤ n/h < 256` against min weight
`h+1 ≈ 4113` at `r_E`. Empty. Even iterated is the crystal. Mixed remains.

**Coprime** (`COPRIME_for_the_prize`): unpaired = even-gap `T ⊂ μ_{n/2}` plus a
signing `ε` on `Φ_n`. One folded coset is D1-empty (`M≤h`). The strip is still mixed
`T` plus that signing; Theorem B’s range does not move.

---

## 3. Mixed, made explicit

`A = B ⊔ C`, `B = D ⊔ iD` (order-4 pairs), `C` unpaired at levels 1 and 2.

```text
    gcd(P(x), P(−x)) = 1,
    0 < deg gcd(P(x), P(ix)) < deg P,
    p_k(C) = −(1+i^k) p_k(D),     k=1,…,h.
```

`k≡2 (mod 4)` vanishes automatically. Odd moments of `G_U` vanish as far as `h`
reaches. **Lemma O:** an unpaired cyclotomic divisor cannot have all odd power
sums (up to degree) zero. Hence `|C| > h/2` for large `h`. Small leftovers are a
`h=1` phenomenon (112 singletons of 320 mixed at `p=17`); they die when the odd
jet appears. Convolution does **not** hide a GV triangle next to pairs (`h≥6`).

---

## 4. One chord, then Hankel rank 2

`|D|=1` is D1-tight: `|C|≥h−1`. Excess 1–2 closed by D1/D3. The strip is
`|C|≥h+1` with `p_k(C)=−(1+i^k)d^k` (a 2-term exponential). Newton over `ℚ(i)`:
`e_{4k+3}=0` (sizes 3, 7, … impossible once `h` sees them). `|D|=1` dies as `p`
grows (144 / 16 / 0 at `p=17,97,193`, `n=16`).

Polynomial form: `P_C = Q_d + f`, top `h` coefficients of `P_C` obey the
order-2 recurrence of `q=(x−d)(x−id)`, `deg f` = excess. The truncated moment
Hankel of `C` has **rank ≤ 2** — that *is* the catalecticant generators of the
rational normal curve. Prony uniqueness fails because the window is shorter
than `|C|`.

The only platonic on `μ_n` is a regular `M`-gon. Mixed one-chord is **one edge
of the square**; the opposite edge is the odd-moment twin of `C`; completing the
square is the forbidden antipodal fold. 3D platonic solids do not live on the
circle.

---

## 5. Shapes: how RS and the smooth domain kiss

Domain owns `0` (`n`-torsion, fat point at `p=2`). Code owns `∞` (jets,
osculation of order `h`). One Vandermonde, two truncations. Half-turn iterates
(Kummer); mirror `α↦α^{-1}` does not (Chebyshev, image not a group). The tube
is the Hamming shadow of `ker H_h`. Mixed is a kiss that splits at the first
deeper half-turn.

---

## 6. Experiments (`n=16`, exhaustive)

| script | what it measured |
|---|---|
| `experiments/lc_residual_20260813.py` | GC, unpaired fraction, Stickelberger leftover |
| `experiments/gap_halve_20260813.py` | Prop G; U′ on `G` as unp/even/mix |
| `experiments/mixed_odd_moments_20260813.py` | Fourier identity; `|C|` hist; `p₁(G_U)≠0` at `h=1` |
| `experiments/mixed_one_chord_20260813.py` | `|D|×|C|`; Newton of one chord; collision depth of `C` |

---

## 7. Note map

| file | role |
|---|---|
| `PROOFCHAIN_elementary_20260813.md` | the chain |
| `PROP_G_gap_halve_20260813.md` | squaring halves the gap |
| `MIXED_odd_moments_20260813.md` | Fourier, Lemma O, leftover large |
| `MIXED_one_chord_20260813.md` | few chords = Padé |
| `BRAIN_poly_tensor_platonic_20260813.md` | `P_C=Q_d+f`, Hankel rank 2, the square |
| `SHAPES_kiss_20260813.md` | RS vs domain, symmetries, kiss |
| `CENSUS_lc_residual_20260813.md` | GC / polarisation / Stickelberger |
| `INSPIRE_five_fields_20260813.md` | five imports; two finishes killed |
| `IDENTITIES_not_pigeonhole_20260813.md` | kernel is a coefficient |
| `PROOFCHAIN_ag_20260813.md` | AG arrows; Lemma K retracted |
| `AG_MACHINERY_20260813.md` / `CHAIN_entropy_energy_geometry_20260813.md` | schemes / occupancy (not the last line) |
| `LITREVIEW_20260813_stepanov_novelty.md` | literature (already committed) |
| `THINK_ag_rs_proximity_gap_20260813.md` | AG route is a new theorem past curves (already committed) |

---

## 8. What is still open

The last line, split:

```text
  mixed, |D|=1, |C|≥h+1:   P_C = Q_d + f,  Hankel(p_•(C)) rank ≤ 2 on the h-window
  mixed, |D| bounded:      same, rank ≤ 2|D|
  mixed, |D| large:        two large fragments cancelling on k ≢ 2 (mod 4)
```

Stepanov on `Q_d+f` (one variable, perturbation degree = excess) is the attempt
that is not a restatement. It is not carried out. Many-chord is closer to original
S-B″. The prize remains open.
