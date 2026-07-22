# The list→MCA (correlated-agreement) transfer in covered cells: REDUCED to one named lemma, with in-phase numeric evidence

*2026-07-22, deployment-facing analyst. Tag: **ledger**. Tests the assumption the
security-bit deltas of `deployed_field_design_and_ledger.md` §4.1 rest on: the transfer
"(norm-per-rung [THM]: list = Λ₀, pure condensate) ⟹ MCA at δ*" in covered cells.
Machinery read at source: `lines_above_johnson.md` (the dichotomy → line-decoding → ε_mca
bridge, B1–B10, §6½, §7.7), `FRI_TRANSFER.md` §3, `audit_norm_per_rung_PROMOTED.md` §1,
and ePrint 2026/680 §4 (Def 4.21 line-decoding, Thm 4.22 line-decoding ⟹ MCA, Thm 4.9/
4.12 the n/|F| CA floor, Thm 4.17 the KKH capacity failure) read via `scratchpad/680.txt`
[VERIFIED at source]. Numerics: `experiments/ca_transfer_probe.py` (new). No existing
file modified; no commit. Corpus discipline: 22+ corrections; small-n cells are
consistency evidence, NOT deployed-scale proof.*

---

## 0. Verdict

> **REDUCED to one named lemma — not obstructed, not fully discharged.** The
> norm-per-rung [THM] discharges the *fixed-word* input of the MCA bridge (the list
> challenge, `Λ_max = Λ₀`). The one remaining input is a **line** object — the cluster
> count `N̄` — which the fixed-word theorem does not directly bound. The transfer holds
> **iff** the classified condensate structure extends from the fixed word to the moving
> line (the **cluster-count lemma**, §3). At the past-Johnson in-phase cell `n=16, k=5,
> m=8, w=3, δ=½, p=10337`, the probe finds `N̄ = O(1)` and MCA bad-fraction `= O(n)/|F|`
> (the harmless Thm-4.9 floor) for every line tested — including the adversarial 680
> MCA-lower-bound template — while the same lines out of phase (`p=97`, gas alive) leak
> extra bad challenges from generic lines. **This narrows the ledger's dependency from
> "the full open MCA challenge" to "one clean, testable, evidence-supported lemma."**

---

## 1. The exact reduction (what the transfer actually needs)

680 poses **list** and **MCA** as *independent* grand challenges (§ MCA challenge vs list
challenge, and `lines_above_johnson.md` §6½). The connection is one-way, through
**line-decoding**:

- **[VERIFIED at source, 680 Def 4.21]** `C` is `(δ,α,β)` *line-decodable* if for every
  `f₁,f₂` and every `U:𝔽→C`, `Pr_γ[Δ(f₁+γf₂, U(γ)) ≤ δ] ≥ α` implies `∃ u₁,u₂ ∈ C` with
  `Pr_γ[U(γ)=u₁+γu₂] ≥ β`.
- **[VERIFIED at source, 680 Thm 4.22]** if `C` is `(δ,α,(n+1)/|𝔽|)`-line-decodable then
  `ε_mca(C,δ) ≤ α`.

The corpus bridge (`lines_above_johnson.md` Thm B3, machine-checked) makes the inputs
explicit:

```
    ε_mca(C, δ)  ≤  ( N̄ · ⌊n/(t+1)⌋  +  n · L̄  +  1 ) / |𝔽|,
```

with **two** inputs:
- **`L̄ = |Λ(C, δ+t/n)|`** — the list at (reduced) radius. **The norm-per-rung [THM]
  discharges this**: in a covered cell `Λ_max = Λ₀ = O(1)`, the campaign's contribution.
- **`N̄` = the cluster count** — `N_t = #{c ∈ C : ∃γ, spor_γ(c) ≥ t}`, the number of
  distinct codewords sporadically close to the *moving line*. **The theorem does not
  bound this**: `N̄` is a two-parameter (`γ`, syndrome) object, while the theorem is a
  one-parameter (fixed syndrome) statement. The corpus is explicit (`lines_above_johnson.md`
  §6½, B7): `N_t ≥` single-word list at reduced radius, and a poly *upper* bound on `N_t`
  is the **open §7 problem**. This is what "list ⟹ MCA loosely, one direction" costs:
  **exactly the cluster count.**

So the transfer's dependency is *not* the full open MCA challenge — it is the single
object `N̄`, and only its *covered-cell* behaviour.

## 2. Why the covered cell is the right place to attack `N̄`

Two corpus facts converge on the covered cell:

1. **The kernel is the condensate.** `lines_above_johnson.md` §7.7 proves (machine-checked
   harmless-product lemma) that `list ⟹ MCA` holds *off* the "domain-structured kernel",
   and that the residual kernel **is** the `Λ_max`/condensate object. The norm-per-rung
   [THM] classifies exactly that object in covered cells (`Λ₀`, coset-exchange = folding
   fibres).
2. **In-phase kills the gas.** The cluster count tracks the annealed benchmark
   `A(t) = C(n,t)|𝔽|^{k+1−t}` (`lines_above_johnson.md` §5, F1). A covered cell is by
   definition above the norm-per-rung threshold, which is above the gas-death / saturation
   scale (`gas_death_capacity_law.md`: ratio `(1+log₂n)/(2H) ≈ 3`), so `A(t) ≪ 1` there —
   the *sporadic* (gas) contribution to `N̄` is annealed away.

The one thing neither fact proves: that the *structured* part of `N̄` (the condensate,
which is NOT annealed) stays `O(poly n)` across the whole line. That is the lemma.

## 3. THE MISSING LEMMA (precise)

> **Lemma (cluster-count / CA-transfer in covered cells).** Let `C = RS[𝔽,μ_n,k]` sit in
> the norm-per-rung covered strip at radius `δ*` (so `Λ_max = Λ₀ = O(1)`, every fixed-word
> list is a single coset-exchange class). Then for every line `{f₁+γf₂}` the cluster count
> `N̄ ≤ poly(n)` — equivalently, by Thm B3 + 680 Thm 4.22,
> `ε_mca(C, δ*) ≤ O(n·Λ₀)/|𝔽| = poly(n)/|𝔽|`.

This is the **line-analogue of the fixed-word rigidity**. The theorem proves the odd-class
norm dichotomy at a single syndrome `z`; the lemma asks that the same rigidity hold
*uniformly across the γ-line* — that the difference words `(f₁+γf₂) − c` for the close
codewords be simultaneously coset-classified as `γ` varies. It is the corpus's own open §7
cluster conjecture, **specialized to covered cells**, where its annealed side is `≪1`.

## 4. Numeric evidence (`experiments/ca_transfer_probe.py`)

Cell: `C = RS[F_p, μ_16, k=5]`, agreement `m=8`, `δ=½`, `w=3`. `ρ=0.3125`, Johnson
`δ_J=0.441` → `δ=0.5` is **past Johnson**; `d₀=4`, `B=4`, condensate `Λ₀=C(4,2)=6`. The
norm-per-rung threshold is `≈2^13.3`, so `p=10337` is **in-phase** (theorem applies) and
`p=97` is the **control** (gas alive). Method: every close codeword has agreement `≥m>k`,
hence is `interpolate(g_γ|T)=a_T+γb_T` — a *line inside the code* — for some `k`-subset `T`;
enumerate all `C(16,5)` candidates, aggregate the (sparse) close-γ events, and test each
close codeword's agreement set `S` for line-sharedness (`f₂|_S` degree `<k`). Exact, no
sampling.

| line | in-phase p(L) / maxList / **N̄** / bad-frac | control p(L) / maxList / N̄ / bad-frac |
|---|---|---|---|
| random (far) | 0 / 0 / **0** / 0 | 0.031 / 1 / 3 / **0.031** |
| condensate (far) | 0 / 0 / **0** / 0 | 0.041 / 1 / 4 / **0.041** |
| fri_fold | 0 / 0 / **0** / 0 | 0.010 / 1 / 1 / 0.010 |
| nearcode_rand | 0 / 1 / **1** / 0.0001 | 0.052 / 1 / 5 / **0.052** |
| nearcode_coset | 1.0 / 1 / **8** / 0.0008 | 1.0 / 2 / 8 / 0.082 |
| **adv_680** (MCA lower-bound template) | 1.0 / **2** / **9** / **0.0016** | 1.0 / 2 / 9 / 0.165 |

Readings:

1. **Fixed-word THM confirmed in-phase.** max list `≤ 2 = Λ₀-scale` on every line — the
   list is condensate-classified, `Λ_max = Λ₀`. (Control: also small here because `n=16`
   is tiny, but the *bad-fraction* separates cleanly.)
2. **The cluster count stays `O(1)` in-phase.** `N̄ = 8–9` on the adversarial lines — the
   condensate/persistent scale, NOT a blow-up. All persistent codewords are collinear
   code-lines `a_T+γb_T` and are MCA-**good** by construction (`persOK=True`, all cells).
3. **MCA bad-fraction is the harmless `O(n)/|𝔽|` floor in-phase.** bad *count* `= 8–16 =
   O(n)` (this is exactly 680 Thm 4.9's `n/|𝔽|` CA floor and the §Cor-3.8 lower-bound
   construction, which is *polynomial* — precisely what MCA tolerates). Divided by the
   large in-phase `|𝔽|`, bad-fraction `≈ 0.001`; divided by the small control `|𝔽|`, the
   same count reads `0.08–0.16`.
4. **The gas contribution is killed in-phase.** Generic lines (random / condensate /
   nearcode_rand) leak `3–5` bad challenges out of phase (`p=97`) but **zero** in-phase
   (`p=10337`). This is the theorem doing its job on the sporadic sector — the exact
   in-phase/out-of-phase fingerprint.

So at this cell the lemma **holds**: `N̄=O(1)`, `ε_mca = O(n)/|𝔽|`, and the only bad
challenges in-phase are the polynomial structured floor (harmless). Nothing blows up.

**Honest scope [corpus discipline]:** `n=16` is a *consistency* cell (the audit's own MITM
scale), not deployed-scale evidence. It cannot distinguish `N̄=O(1)` from `N̄=poly(n)` — both
suffice for the transfer — and it cannot rule out a super-polynomial `N̄` emerging only at
large `n`. What it *does* establish: (a) the fixed-word THM regime holds (list `=Λ₀`); (b)
the structured bad-fraction is the known harmless `n/|𝔽|` floor, not a blow-up; (c) the gas
sector is measurably killed in-phase. All three are consistent with the lemma and
inconsistent with an obstruction at this scale.

## 5. Consequence for the ledger

`deployed_field_design_and_ledger.md` §4.1 flagged its 26-queries / +15.5-bits Goldilocks
numbers as "conditional on the list→proximity-gap transfer, the single highest-value open
protocol task." This note **sharpens that conditionality**:

- The dependency is no longer "the full open MCA challenge." It is **one named lemma** (§3)
  — the cluster-count / line-rigidity extension of the norm-per-rung [THM] — for which the
  fixed-word half is already a [THM] and the line half has in-phase numeric support.
- The lemma is **falsifiable and scale-testable**: a covered cell at larger `n` (e.g. the
  `~2^128` native field of `deployed_..._ledger.md` §3.3c at `n=2^12–2^16`, or a mid-size
  prime) with a super-polynomial `N̄` would kill it; the probe generalizes directly.
- Until the lemma is proved at scale, the ledger numbers remain **conditional** — but on a
  *specific, reduced, evidence-supported* statement, which is a materially stronger footing
  than "conditional on the grand MCA challenge." Per `security_bits_ledger.md` discipline:
  still **0 unconditional deployed bits today**; the path to unconditional is now one lemma,
  not the whole prize.

## 6. Ledger of claims

| claim | tag |
|---|---|
| MCA reduces to line-decoding (Thm 4.22) → bridge B3 needs inputs `L̄` and `N̄` | [VERIFIED at source: 680 Def 4.21/Thm 4.22] + [corpus THM: B3] |
| norm-per-rung [THM] discharges `L̄=Λ₀`; the residual is the line object `N̄` | [DERIV from THM + corpus §6½/§7] |
| the kernel of `list⟹MCA` is the condensate; covered cell classifies it | [corpus THM: §7.7 harmless-product, machine-checked] |
| missing lemma = cluster-count / line-rigidity in covered cells (§3) | [DERIV — the precise reduced dependency] |
| in-phase `n=16,k=5,m=8,w=3,p=10337`: maxList≤2, `N̄=O(1)`, bad-frac `O(n)/\|𝔽\|`; gas killed vs `p=97` control | [MEASURED, exhaustive, `ca_transfer_probe.py`] |
| structured bad floor = 680 Thm 4.9 `n/\|𝔽\|`, polynomial, harmless | [VERIFIED at source + MEASURED] |
| `n=16` is a consistency cell, not deployed-scale evidence | [corpus discipline] |
| ledger dependency narrowed from grand MCA challenge to one named lemma | [DERIV] |

## 7. Caveats and followups

- **Prove the lemma, or test it at scale.** The decisive next step is the probe at a
  covered cell with larger `n` (native `~2^128` field, `n=2^12–2^16`) — a super-polynomial
  `N̄` there falsifies the transfer; continued `O(poly n)` strengthens it toward proof. The
  probe (`ca_transfer_probe.py`) generalizes with only a parameter change (cost grows as
  `C(n,k)·(events)`).
- **The reduced-radius subtlety.** `L̄` is the list at `δ+t/n`, which for large `t` may
  exit the covered strip; the bridge's `t` must be chosen so `δ+t/n` stays covered. At
  constant gap this is a constant-`t` choice; worth pinning in a proof.
- **FRI lines vs arbitrary lines.** MCA quantifies over *all* lines; deployed FRI uses the
  *fold* lines (`f₁=r_e, f₂=r_o`), where `FRI_TRANSFER.md` §3 + `lines_above_johnson.md`
  Thm 2 give the sharper "persistent sector = antipodal locus = folding fibre, destroyed by
  β-mixing." A fold-line-only version of the lemma may be strictly easier and is all
  deployed FRI needs — a worthwhile narrower target.
- **Not touched (other agents):** SOS/SDP, PTE height bounds, gcd/subspace triage.
