# Ethereum ↔ Proxigap: FRI/RS prover PCS only

*2026-07-18. Scope: systems whose **prover polynomial commitment / proximity layer** is Reed–Solomon + FRI (or STIR/WHIR/Basefold-style hash PCS over smooth RS). Pure KZG/Halo2 zkEVMs are out of scope.*

Parent: [CORPUS.md](CORPUS.md). Citation map: [literature.md](literature.md). Designer note: [`../writing.md`](../writing.md). Parameter tool: [`../linter/README.md`](../linter/README.md).

---

## 1. Dependency (one diagram)

```text
zkEVM / zkVM execution trace (AIR, PIL, RISC-V, zkASM, …)
        ↓
commit evaluations on smooth ℒ ⊂ 𝔽  (|ℒ|=2^v FFT domain)
        ↓
FRI / STIR / WHIR / Basefold fold rounds
        ←── soundness priced by CA / MCA / |Λ| / proximity gaps
        ↓
(optional) SNARK wrap for cheap L1 verify  ←── not Proxigap’s object
```

Proxigap targets the **middle arrow**: for \(\mathrm{RS}[\mathbb F,\mathcal L,k]\) on smooth \(\mathcal L=\mu_{2^v}\), how large \(\delta\) can be before list size or \(\varepsilon_{\mathrm{mca}}\) blows a \(2^{-128}\)-style budget. That is the EF [Proximity Prize](https://proximityprize.org/) / ABF [2026/680](https://eprint.iacr.org/2026/680) stack.

A typical FRI soundness term is of the form \(|\Lambda|/|\mathbb F|\) (or an MCA error per fold). So \(\delta^*\), rate \(\rho\), blowup, and query count are **proving-cost / claimed-security** knobs—not EVM semantics.

---

## 2. Who is in scope (FRI/RS PCS)

| System | Role on Ethereum | FRI/RS note |
|---|---|---|
| Polygon zkProver | zkEVM state transition | eSTARK / PIL-STARK → recursive STARK → Fflonk wrap; gaps hit **inner** STARK |
| zkSync Boojum | zkEVM | FRI-based STARK family |
| Starknet / Cairo / Stwo | L2 + proving stack | Plain RS / circle FRI (M31); production “STARK L2” |
| Plonky2 / Plonky3 pipelines | Recursive STARKs; used by rollups / aggregation | Smooth small fields (BabyBear, KoalaBear, …) |
| SP1, RISC Zero, OpenVM | zkVMs proving Ethereum-relevant workloads; EthProofs cohort | Explicit FRI; RISC Zero exposes conjectured vs proven proximity modes in `soundness.rs` |
| leanVM / WHIR line | Aggregation / lean Ethereum research | MCA-native soundness analyses |

**Out of scope for this note:** Scroll / Taiko / PSE-style **pure KZG** zkEVMs (PCS is pairing-based; no RS proximity gap). Hybrids (e.g. Linea hash/tensor inner + KZG outer): only the **hash/RS inner** inherits Proxigap; the wrap does not.

---

## 3. Why EF cares (FRI/RS only)

1. **Capacity conjectures died (late 2025–26).** Crites–Stewart [2025/2046](https://eprint.iacr.org/2025/2046), KKH [2026/782](https://eprint.iacr.org/2026/782), Diamond–Gruen [2025/2010](https://eprint.iacr.org/2025/2010) falsify up-to-capacity CA/MCA for (families of) RS. Crites–Stewart: nearly all EthProofs zkVMs assumed those conjectures.
2. **Proven floor was Johnson.** BCIKS / BCHKS give proximity gaps / MCA up to \(J(\delta_{\min})\). Deployments that priced \(\delta\) near \(1-\rho\) were optimistic.
3. **Patches exist, with cost.** Half-threshold CA ≈2× queries ([858](https://eprint.iacr.org/2026/858)); action–orbit ([861](https://eprint.iacr.org/2026/861)); interleaved/folded RS (ABF alternatives). None replace a sharp smooth-domain \(\delta^*\).
4. **Prize = zkVM foundations.** [proximityprize.org](https://proximityprize.org/) states the goal as foundations of modern zkVMs; challenges are MCA + list size on **smooth** RS at rates \(\{1/2,1/4,1/8,1/16\}\).

---

## 4. Design knobs Proxigap moves (FRI/RS)

| Knob | What changes |
|---|---|
| Proximity \(\delta\) | Past Johnson: open kernel. Smooth domains: audited **unsafe floor** (list budget fails) + conjectured reserve \(\Theta(1/\log n)\) below capacity (KKH necessity; Proxigap cliff story). |
| Field / domain | Exactly production FFT primes: KoalaBear \(n=2^{21}\), BabyBear, Goldilocks, M31 circle. Fenzi–Sanso [2025/2197](https://eprint.iacr.org/2025/2197): small-field extension lists cut ~10 soundness bits. |
| Rate \(\rho\) / blowup | Higher \(\rho\) → tighter Johnson → more queries or larger proofs if staying proven-safe. |
| Fold structure | Proxigap: **condensate survives FRI folds; gas is killed by fold randomness** (`rung_theorem`, descent roadmap). Protocol-native weakening (line-annealed) is open — see `writing.md` §6. |
| Parameter lint | `linter/stark_lint.py`: GREEN (unique / Johnson), AMBER (kernel), RED (audited list-floor fail). |

---

## 5. What Proxigap is *not* (even for FRI/RS zkEVMs)

- Not an EVM opcode / state-transition / gas-schedule change.
- Not a new IOPP: FRI (etc.) stays.
- Not a substitute for the optional SNARK wrap’s pairing assumptions.

---

## 6. State of the barrier (final update, 2026-07-19)

**The excess dictionary (use this mental model).** For
`𝒞 = RS[𝔽, ℒ, k]`, `ℒ = μ_n` smooth, rate `ρ`, radius `δ`: write the
**excess** `w = (1−δ−ρ)·n` — how far the agreement `m = (1−δ)n` sits above
the dimension `k`. Then the entire proven/open frontier reads off `w`
(`layer1_all_k_680.md` §1):

| band (in `w`) | radius | status |
|---|---|---|
| `δ < 1−√ρ` (Johnson) | any `w` | **proved unconditionally** — deployed soundness lives here; every batching arity [Lean] |
| `w = O(1)` | `δ = 1−ρ−O(1/n)`, capacity-approaching | **proved** (tilted Halász): worst-case list = average × poly. *Caution: the average `A` itself is exponential here — this is a structure theorem, not a bigger safe band* |
| `w = 2` slice (the analytic template) | — | **everything proved except ONE mixing statement**: per-class bounds at every moment order, `d`-uniform, absolute constants (`FKM + monodromy`, `a0_closures.md`, `layer1_all_k_680.md`); the boxed κ-uniform mixing ask (`../monodromy_w2_problem.md`) is the entire remainder |
| `w = Θ(n)` | `δ = 1−ρ−Θ(1)`, the above-Johnson bulk — **where the rate gains live** | open; the two-layer architecture + measured flat constants are the transfer evidence; also the new record `R₃ = 6s³ + O(s^{18/5})` on the seed |
| `δ ≥` audited floor | — | **provably broken** [audited, replayed] |

**Band readout, now in the linter (P3 done).** `stark_lint.py` prints the
excess `w = m − k`, the ratio `w/n = capacity − δ`, and `log2` of the **average
fiber** `A = C(n,m)/p^w`. The sign of `log2 A` is the band edge:

- `log2 A < 0` — **diagonal side**: no accidental power-sum coincidences are
  forced; this is where (V) predicts the list challenge holds `[OPEN]`.
- `log2 A > 0` — **gas side**: the average fiber already exceeds 1 and the
  pigeonhole floor mints a certificate `[audited]`.

The edge sits at `capacity − δ_× = H₂(1−δ_×)/log₂ q` (a fixed point; the
familiar `H₂(ρ)/log₂ q` reserve is its first-order form, ~9% off at ρ = 1/8).
**That edge is exactly `unsafe_floor_agreement(budget_bits=0, ext=0)`** — the
moment side and the list-budget side are one inequality, verified `diff = 0`
against the shipping code (`../notes/dictionary_m_w_delta_rho.md` §7).

**What Ethereum can consume today (no conjectures):**

1. **Parameter certification** — `linter/stark_lint.py` GREEN/AMBER/RED with
   every verdict traceable (Lean theorem or audited row). GREEN-Johnson now
   also covers every interleaving arity; budgets must be priced at max over
   intermediate fields.
2. **Per-round soundness pieces, proved**: the gas-half theorem (per-round
   bad-challenge fraction with the cluster count as explicit input) and the
   near-even domain-halving transfer with *sharp* constant `4w/n`
   (`m1_gas_half_theorem.md`); the rung identity and the fold-persistence
   signature — a subgroup-supported error folds with relative weight exactly
   `s/m` — as a **regression-test oracle**: inject condensate errors (F97
   certified break instances in-repo) and check the predicted persistence.
3. **Depth-collapse fact, machine-checked** (`Proxigap/DepthCollapse.lean`):
   deg-≤m-coset words have challenge-independent twice-folded distance.
   *Honest caveat from B3*: the binary variance detector is **not deployable
   on toy evidence** (generic words can sample zero variance at small n);
   until a large-`n` concentration analysis is done, the certified side-check
   is the **enumerative** one — test against the explicitly enumerable
   condensate list, which needs no threshold.
4. **Domain/prime hygiene, theorem-backed**: pure 2-power domains (mixed
   radix has provably larger list floors); per-field gas-emptiness census
   below the accident onset `s_m(p) = Θ((m!p)^{1/(m−1)})` — a finite
   computation upgrading AMBER to per-field conditional certificates;
   challenge-grinding resistance is a soundness parameter (the exceptional
   generator set is `q^{−s}`-sparse).

**What changes if the mixing statement falls.** (V) at `w = 2` closes; the
architecture transfers to `w = Θ(n)`; smooth-domain RS list decoding moves
from Johnson toward capacity — for Ethereum's FRI/STIR/WHIR stacks this is
**fewer queries / smaller proofs at the same 2⁻¹²⁸ security**, on exactly
the production FFT domains (BabyBear/KoalaBear/Goldilocks). The statement is
posed, in the experts' formalism, with all supporting data, in
`../monodromy_w2_problem.md` — circulation-ready. Conversely, a mixing
*counterexample* would locate the true list radius and harden the current
floors into a ceiling; either outcome ends the AMBER band's ambiguity.

## 7. Pointers in-repo

| Artifact | Use |
|---|---|
| [`writing.md`](../writing.md) | STARK-designer note: reserve, cliff, fold-invariant condensate, line-annealed conjecture |
| [`linter/`](../linter/) | Check proposed \((\mathbb F,n,\rho,\delta)\) against Lean + audited floors |
| [`audit_rsmca_unsafe.md`](audit_rsmca_unsafe.md) | KoalaBear / M31 list-row floors at \(n=2^{21}\) |
| [`core_object.md`](core_object.md) | Canonical max-fiber object behind the list/MCA pricing |
| [`literature.md`](literature.md) | Citation neighborhood of CA/MCA hubs |
