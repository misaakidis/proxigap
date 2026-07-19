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

## 6. State of the barrier (updated 2026-07-19)

The open kernel behind the AMBER band has been reduced, over this research
round, to **one elementary counting statement** (`../open_problem.md`, "current
sharpest form"): *solutions of `Σaᵢ = Σbᵢ, Σaᵢ² = Σbᵢ²` with six variables in
a subgroup of size ≈ √p number `(6+o(1))s³` — diagonal only.* What this means
for FRI:

- **Nothing changed about deployed soundness** — Johnson-band operation stays
  unconditionally proven; the barrier concerns rate *above* Johnson.
- **The barrier is no longer "amorphous rigidity".** Its per-class half is now
  a theorem with an absolute constant, uniform in the domain parameter (FKM +
  monodromy of the twist family, `notes/a0_closures.md`); what remains is one
  mixing/equidistribution statement whose growing parameter (`d ∼ √p`, i.e.
  the *co-index* of the FFT domain) sits on the favorable side of the known
  theory. Practically: the two-fluid AMBER estimate now rests on "everything
  proved except one named cancellation, measured to hold in the strongest
  form" — materially stronger evidence than a bare conjecture.
- **Detector-side (condensate-certified FRI, `direction_condensate_certified_fri.md`)**:
  the per-round case analysis (gas wing / near-even wing / detector-visible
  middle band) is unchanged and now sits on the same proven monodromy
  foundations; the depth-collapse detector core is machine-checked
  (`Proxigap/DepthCollapse.lean`), with deployment thresholding tracked as
  plan item B3.

## 7. Pointers in-repo

| Artifact | Use |
|---|---|
| [`writing.md`](../writing.md) | STARK-designer note: reserve, cliff, fold-invariant condensate, line-annealed conjecture |
| [`linter/`](../linter/) | Check proposed \((\mathbb F,n,\rho,\delta)\) against Lean + audited floors |
| [`audit_rsmca_unsafe.md`](audit_rsmca_unsafe.md) | KoalaBear / M31 list-row floors at \(n=2^{21}\) |
| [`core_object.md`](core_object.md) | Canonical max-fiber object behind the list/MCA pricing |
| [`literature.md`](literature.md) | Citation neighborhood of CA/MCA hubs |
