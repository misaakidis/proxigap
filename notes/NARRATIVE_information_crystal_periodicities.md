# Information Crystal Periodicities

*2026-07-24. Part I section draft. Audience: information theory / coding / FRI–STARK.
Method: IT + mathematics; classical prior art cited; atlas contribution scoped honestly.
Companion: `periodic_table_meaning_and_lean.md` §0; `NARRATIVE_part_I_information_crystals.md` §2.*

---

## 0. Claim in one paragraph

Reed–Solomon codes on smooth domains `μ_n ⊂ F_p^×` (`n = 2^k`) have **information
properties that recur periodically in the host prime**. The period is classical: residue
class of `p` modulo `2^k` (equivalently Frobenius in the 2-power cyclotomic tower).
STARK engineering already exploits the noble classes under the names FFT-friendly /
2-adicity and circle. What we add is not a new clustering of primes, but an
**information-crystal atlas**: a split between **chemistry** (which transform and fold
laws you get — fixed by the class) and **mass** (`log p` — scales soundness margins);
a tower **fingerprint**; a placement of **exceptional** primes as in-column list anomalies;
an **isotope** reading of toy versus deployed fields; and a natural home for ensemble
conjectures (**C1**) stated **per column**. Periodicity is prior art; soundness chemistry
on that periodic skeleton is the section’s contribution.

---

## 1. Three senses of periodicity

| Sense | Statement | Status |
|-------|-----------|--------|
| **(i) Object** | The evaluation domain `μ_n` is cyclic of order `n` — sites have period `n` under dilation | Exact, standard |
| **(ii) Law** | Symmetry and transform properties of the code — NTT vs circle vs ECFFT, residue degree `f = ord_n(p)`, fold algebra — are exact functions of `p` with period `2^k` | `[THM]` classical (Dirichlet / Chebotarev for `ℚ(ζ_{2^k})`); load-bearing for parameter design |
| **(iii) Format** | The splitting chart laid out as a “periodic table” | Pedagogical alias only |

Sense **(ii)** is the information-theoretic content: the *channel family* attached to
`(μ_n, F_p)` — its structural blind spots, fold tower, and FFT chemistry — repeats when
`p` advances by multiples of the period. Field design is therefore not an unstructured
search over primes; it is navigation on a periodic parameter space.

**Formal name:** splitting chart of the 2-power cyclotomic tower.  
**Alias (once):** periodic table of information crystals — with an explicit prior-art
sentence on FFT-friendly design. Theorems and Lean say **splitting chart**.

---

## 2. Prior art (what people already knew)

For odd primes `p` and `n = 2^k`:

- `p` is unramified in `ℚ(ζ_n)` (only primes dividing `n` ramify).
- Residue degree `f = ord_n(p)`; complete splitting iff `p ≡ 1 \pmod n`.
- `Frob_p = (p \bmod n)` in `Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/nℤ)^×`; Chebotarev reduces to Dirichlet
  — each residue class has density `1/φ(n)`.

Crypto and STARK practice already named the operational consequence:

- **FFT-friendly / high 2-adicity:** large `v_2(p−1)` so a long `μ_{2^k}` lives in `F_p`
  (noble column `p ≡ 1` along the tower).
- **Circle STARKs:** exploit the `p ≡ −1` side when multiplicative 2-power subgroups are
  scarce in `F_p^×`.

We **cite** this. We do **not** claim discovery of periodic field design.

---

## 3. The atlas (what we add)

### 3.1 Chemistry versus mass

| Axis | Determined by | Controls |
|------|----------------|----------|
| **Chemistry** | Residue class of `p` mod `2^k` (chart cell) | Which transform: NTT (`p≡1`), circle (`p≡−1`), ECFFT (interior); fold/`f` spine; structural syndrome blindness of the same *kind* |
| **Mass** | `log p` | Melting margins: each FRI decimation buys `log p` rigidity `[THM, T1]`; capacity-like terms in the equivocation formula scale with field size |

Two primes in the same cell are the **same element** with different mass: identical
recipe, different security budget. Conflating “FFT-friendly” with “safe past Johnson”
mixes chemistry with mass. The atlas keeps them apart.

### 3.2 Tower fingerprint `(ε, t)`

At a single level one records `f = ord_{2^k}(p)`. The atlas tracks the **trajectory** of
`f` (and related invariants) as `k` increases — a closed-form fingerprint `(ε, t)` of
how the host sits in the whole 2-power tower. This answers: when domain size or
recursion climbs the tower, does the host’s chemistry stay noble, twist to circle, or
exit to ECFFT?

### 3.3 Exceptionals as in-column anomalies

Some primes are atypical for worst-case list size / proximity — **exceptionals**.
They are not a new Frobenius column and are not explained by class-group folklore
`[NO-BRIDGE]`. They sit **inside** an ordinary chemistry column and fail on
**equivocation / `Λ_max`**, not on “can I run an NTT?”

Operational reading: a parameter linter needs an exceptional list **per column**.
Good chemistry ≠ automatic list-safety.

### 3.4 Isotopes

**Light isotope:** `p = 17` with `n = 8` — complete split, NTT chemistry, tiny mass.  
**Heavy isotope:** BabyBear-class fields — same noble-column chemistry, large mass.

The minimal holographic machine on `(8, 17)` probes the **kind** of host used in
deployment; scaling mass upgrades the soundness ledger without changing transform
chemistry. Toy and production are isotopes, not different species.

### 3.5 Ensemble laws per column

Arithmetic self-averaging (**C1**, conjecture) — quenched `Λ_max` tracks annealed —
is naturally stated on a **Dirichlet class** (one chart column), where chemistry is
fixed and only mass and sparse exceptionals vary. Averaging over all primes muddies
columns. If C1 holds in a column, field design may use annealed margins; if not,
security is per-prime.

---

## 4. Information-theoretic reading

Fix agreement / rate parameters. The adversarial source and syndrome channel `E_w`
depend on the pair `(μ_n, F_p)`.

- **Periodic law (ii):** the *structural* channel (fold algebra, `μ_d`-coset blindness,
  NTT vs circle) is constant on residue classes.
- **Mass:** the *numerical* equivocation bound and the `log p` rigidity per FRI layer
  scale with the field.
- **IT fence (unchanged):** generic entropy inequalities still cannot upper-bound
  `Λ_max`; periodicity organizes *which arithmetic* you must do, it does not replace
  arithmetic with Shannon packing.

Thus periodicity is how **parameter space** of a structured code family is organized
for information-theoretic security analysis — a periodic family of channels, not a
single IID channel.

---

## 5. How this informs FRI / STARK

| Atlas item | Payoff |
|------------|--------|
| Chemistry vs mass | Choose column for prover/FFT architecture; choose `log p` for layer rigidity and `Λ_max` budget |
| Fingerprint `(ε,t)` | Predict chemistry under domain growth / recursion |
| Exceptionals | Blacklist or special-case inside an otherwise noble column |
| Isotopes | Validate chemistry on light hosts; deploy on heavy mass |
| C1 per column | When annealed security transfers across a column |

**Security ledger (unchanged shape, periodic hosts):**
`λ ≈ t · log₂(1/(1−δ)) − log₂Λ_max`, with each fold buying `log p` rigidity and
`Λ_max` governed by arithmetic on a host whose **kind** is periodic in `p`.

---

## 6. What this section is not

- Not a new Mendeleev law for primes.
- Not a claim that FFT-friendly design was unknown.
- Not a class-group explanation of columns or exceptionals.
- Not a materials or Bott-periodicity analogy as a theorem
  (`[NO-BRIDGE]` to tenfold-way periodicity).

---

## 7. Close

*The domains FRI already uses sit in a periodic parameter space. That periodicity is
classical. Information crystals inherit it as a law of host chemistry. Our contribution
is to read the periodic skeleton as a soundness atlas: chemistry versus mass,
fingerprints up the tower, exceptionals in-column, isotopes between toy and deployment,
and ensemble conjectures stated where chemistry is constant — so that field design for
list and proximity is chart navigation, not folklore.*
