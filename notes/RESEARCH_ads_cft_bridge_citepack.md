# AdS/CFT → information crystals: cite pack, capacity contrast, species map

*2026-07-25. Executes the high-yield holography search agenda. Companion:
`ads_cft_connection.md` (authoritative fence); `holography_connection.md` (optical image);
this note hardens primary cites and the capacity translation. Tags: [VERIFIED source],
[ANALOGY], [NO-BRIDGE], [NUMEROLOGY].*

---

## 0. Verdict

**Load-bearing bridge:** Reed–Solomon / MDS codes are the classical backbone of
minimal-support AME states = perfect tensors used in holographic QEC toys. Holography
uses the **MDS erasure / unique-decoding** half in the **large local-dimension** regime.
Part I studies the **same code family** on smooth domains **past Johnson** (list /
`Λ_max` / melting). Same crystal species, opposite side of the melting curve.

**Capacity translation:** holographic “capacity” ≈ area-law logical DOF + MDS erasure
rate; ours ≈ syndrome-channel equivocation `Λ_max` and FRI ledger
`λ ≈ t·log₂(1/(1−δ)) − log₂Λ_max`. Do not equate BH/RT capacity with `Λ_max`.

---

## 1. Cite pack (primary sources)

### 1.1 Chain (each link [VERIFIED source])

| # | Link | Source |
|---|------|--------|
| 1 | Perfect tensor ⟺ AME (max entanglement across balanced cuts); encoding isometry of quantum MDS-style erasure code | HaPPY: Pastawski–Yoshida–Harlow–Preskill, arXiv:1503.06237 / JHEP 06 (2015) 149 |
| 2 | AME existence / secret-sharing applications | Helwig–Cui, arXiv:1306.2536; Helwig–Cui–Latorre–Riera–Lo, PRA 86, 052335 (2012) |
| 3 | AME ↔ combinatorial designs / multiunitary matrices | Goyeneche–Alsina–Latorre–Riera–Życzkowski, PRA 92, 032316 (2015), arXiv:1506.08857 |
| 4 | AME of **minimal support** ⟺ classical **MDS** codes of distance `⌈n/2⌉+1` | Bernal, arXiv:1603.06082 (Thm 1); also Helwig–Cui; Goyeneche et al. |
| 5 | Sufficient construction: prime-power `d ≥ n−1` ⇒ AME(n,d) minimal support via **linear MDS / GRS** | Bernal Thm 3 citing Helwig–Cui and Goyeneche–Życzkowski; Roth, *Introduction to Coding Theory* |
| 6 | MDS → AME cluster / perfect-tensor cousins (catalog) | Error Correction Zoo `/c/mds` cousin “Perfect-tensor code”; `/c/ame` |
| 7 | Optimal QECC from AME | Raissi–Gogolin–Riera–Acín, J. Phys. A 51, 075301 (2018), arXiv:1701.03359 |
| 8 | OAQEC holography: price, uberholography, curvature | Pastawski–Preskill, PRX 7, 021022 (2017), arXiv:1612.00017 |
| 9 | HTN codes (correlators / soft complementary recovery) | Steinberg–Jahn–et al., Nat. Commun. (2023), [s41467-023-42743-z](https://www.nature.com/articles/s41467-023-42743-z) |
| 10 | Domain cousin: polynomial / Galois-qudit RS on evaluation points in `F_p` | Aharonov–Ben-Or, quant-ph/9906129; Zoo `/c/galois_polynomial`, `/c/polynomial` |

### 1.2 Regime identity (why this is *our* field)

Minimal-support AME via GRS needs **large local dimension** (`d ≥ n−1` prime power in the
sufficient theorem). That is the **large-alphabet / domain-limited** regime — holography’s
perfect tiles live where classical MDS erasure is clean. Our melting / list theory begins
where that clean story fails (smooth `μ_n`, past Johnson).

**Fence:** qubit HaPPY pentagon `[[5,1,3]]` and three-qutrit `[[3,1,2]]₃` are **not** RS
constructions (RS needs `q > n` for standard evaluation). RS/GRS is the **large-`q` route**
to perfect tensors, not every holographic seed.

### 1.3 Paper sentence (ready to paste)

> The Reed–Solomon/MDS codes studied here are, in a different guise, the classical backbone
> of holographic quantum-error-correcting codes: perfect tensors (absolutely maximally
> entangled states) used in AdS/CFT toy models are constructed from MDS — canonically
> Reed–Solomon — codes [Helwig–Cui 2013; Goyeneche et al. 2015; PYHP/HaPPY 2015; Bernal 2016;
> Raissi et al. 2018]. Those constructions use the maximum-distance (erasure /
> unique-decoding) property in the large-field regime; the present work concerns the same
> codes in the list-decoding regime beyond it.

---

## 2. Capacity contrast (one page)

| Capacity notion | Holographic codes | Information crystal / Part I |
|-----------------|-------------------|------------------------------|
| Rate | `k/n` bulk↔boundary isometry; MDS Singleton | RS rate `ρ`; Singleton `d = n−k+1` on the clean side |
| Erasure capacity | “Any large region reconstructs” (perfect / AME) | Unique decoding radius; LDE hologram image |
| Geometric / BH | `k ≲ Area` (e.g. FCC sheet selection [ANALOGY]) | **Not used** — no Planck area in FRI |
| Reconstruction price | Min boundary support of logical algebra [PRX] | Local⇒global probe support [ANALOGY for HM] |
| RT / min-cut entropy | Area of discrete RT surface | **[NUMEROLOGY]** vs `Λ_max` |
| Residual uncertainty after damage | Softened in HTN; HaPPY often kills small correlators | **`Λ_max`** = worst-case list size (load-bearing) |
| Operational security | QEC distance / price | `λ ≈ t·log₂(1/(1−δ)) − log₂Λ_max` |

**Translation rule:** import **MDS erasure capacity** as shared vocabulary for the
*above-melting* half; never import BH/RT as bounds on `Λ_max` or FRI queries.

---

## 3. Species map under `(L, I)`

| Object | `L` | `I` | Certify / Part I? |
|--------|-----|-----|-------------------|
| **Code crystal** (type specimen) | `μ_n ⊂ F_p^×` | RS, fold, list/proximity | **Yes** |
| HaPPY / HTN holographic code | Hyperbolic tiling vertices | Perfect / hyperinvariant tensors → bulk↔boundary QEC | Geometric–QEC species; shared MDS DNA only |
| FCC full / sheet CSS (Kulkarni) | FCC lattice edges | Stabilizer / toric sheets; BH selection | Flat-lattice QEC; [ANALOGY] selection principle |
| Aharonov–Ben-Or polynomial code | Evaluation points in `F_p` | Quantum CSS RS | Domain cousin; QHM sequel |
| Optical hologram | Continuous / discrete aperture | Delocalized transform encoding | [ANALOGY] for LDE + ghosts = list |

Acceptance test: holography species satisfy lattice + symmetry-organized encoding +
probeability, but their `I` is **quantum erasure / isometry**, not classical
adversarial list decoding on smooth domains.

---

## 4. Fences (do not search further for transfer)

| Tempting map | Tag |
|--------------|-----|
| RT area ↔ `log Λ_max` | [NUMEROLOGY] |
| Entanglement wedge ↔ ghost list | [NO-BRIDGE] erasure ≠ error |
| Complexity = volume ↔ SNARK | [NO-BRIDGE] |
| BH bound ↔ FRI query count | [NO-BRIDGE] |
| FCC space group ↔ Chebotarev column | [NO-BRIDGE] |

**Correction flag for `holography_connection.md` §4:** do not describe Part I as “how many
bulk reconstructions a corrupted boundary admits” attached to the AdS wedge — that mixes
erasure with error/list. Keep optical ghosts for *our* list decoding; keep AdS as RS/MDS
backbone + complementary regime.

---

## 5. Done / next (narrow)

**Done this pass:** cite pack; capacity table; species map; paper sentence.

---

## 6. Worked example: GRS→AME vs deployed melting strip

*Computed 2026-07-25. Bernal sufficient thm + corpus `γ*`; not a new theorem.*

### 6.1 Tiny holography side — AME(4,5) from MDS RS

**Sufficient thm:** prime-power `d ≥ n−1`, `n≥4` ⇒ AME(`n`,`d`) of minimal support
(via linear MDS / GRS).

Take `d = 5`, `n = 4` (since `5 ≥ 4−1`). Equivalent classical code: MDS
`[4, 2, 3]_5` — Reed–Solomon evaluations of degree-`<2` polynomials at
`{1,2,3,4} ⊂ F_5`.

| check | value |
|-------|-------|
| `#codewords` | `5² = 25` |
| min distance | `3` (MDS Singleton) |
| AME condition | minimal-support AME(4,5) exists [Bernal Thm 1+3] |

Same recipe scales: e.g. `d=17`, `n≤18` ⇒ AME parties up to `p+1` on the toy field
`p=17` — holography’s perfect-tensor budget is **alphabet-large vs #legs**, not
“FFT-friendly.”

### 6.2 Code-crystal side — same fields, FRI parameters

Rate `ρ = 1/2`. Johnson gap `γ_J = (1−ρ) − (1−√ρ) ≈ 0.207`.
Norm-per-rung threshold `γ* = (1+log₂ N)/(2 log₂ p)`. Proved frozen strip =
`(γ*, γ_J)` when nonempty (`Λ_max = Λ₀`).

| Host | `p` | Domain `N` | `p > N` (eval MDS) | `γ*` | Strip `(γ*,γ_J)` |
|------|-----|------------|--------------------|------|------------------|
| Toy isotope | 17 | 8 | yes | 0.489 | **empty** |
| BabyBear | `≈2^{31}` | `2^{20}` | yes | 0.340 | **empty** |
| Goldilocks | `≈2^{64}` | `2^{16}` | yes | 0.133 | **(0.133, 0.207)** |
| Goldilocks | `≈2^{64}` | `2^{20}` | yes | 0.164 | **(0.164, 0.207)** |
| Goldilocks | `≈2^{64}` | `2^{24}` | yes | 0.195 | **(0.195, 0.207)** |

All rows are deep in the **classical MDS evaluation** regime (`p > N`). Only
Goldilocks (large **scale**) opens a proved past-Johnson strip. BabyBear is
holography-friendly as an alphabet (`p ≫ N`) yet has **no** frozen strip at
deployed `N` — type/column can be noble while scale fails the melting ledger.

### 6.3 What the comparison shows

```text
holography GRS→AME:   need  d_local  ≳  n_parties     (MDS erasure clean)
FRI melting strip:    need  log p    ≳  log N        (γ* < γ_J)
both:                 need  p > N                     (evaluation domain fits)
```

- **Shared:** large field vs domain size — the clean MDS / unique-decoding half.  
- **Ours beyond holography:** even when MDS eval holds, **list/`Λ_max` past Johnson**
  still needs scale (`log p`) for a *proved* strip; Chebotarev **type** picks NTT vs
  circle, not the strip.  
- **Toy reading:** `(N,p)=(8,17)` is an honest light isotope for **type** and for
  MDS/AME existence at small party counts; it is **not** a miniature of Goldilocks’
  frozen strip (empty `γ*` gap).

### 6.4 One sentence for the atlas

*Holographic perfect tensors live where RS is MDS-clean (`d ≳ n`); FRI soundness past
Johnson lives where the same RS host is also heavy enough that `γ* < γ_J` — Goldilocks
yes, BabyBear and `p=17` no, at standard rates.*

