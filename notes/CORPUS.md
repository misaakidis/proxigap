# CORPUS — domain and research reading map

Index of notes, primers, verification code, and Lean modules for understanding the Proximity Prize arithmetic program (smooth-domain RS, \(\mu_s\), two-fluid / REM transfer, STARK-prime admissibility).

**Start here if new:** [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md) → [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md) → [minimal_reading_list.md](minimal_reading_list.md) → [proximity_prize_report.md](proximity_prize_report.md).

---

## 1. Primers (build intuition)

| File | Role |
|---|---|
| [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md) | Coding side from scratch: RS, smooth domains, \(\mu_s\), condensate/gas, energy identity, prize status |
| [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md) | Physics/math toolkit from first principles: probability → REM → two-fluid → cyclotomic bridge |
| [minimal_reading_list.md](minimal_reading_list.md) | Annotated external bibliography (Derrida, BCMN, Bovier–Kurkova, Lam–Leung, ABF/BCHKS/KKH, …) |

---

## 2. Research state (claims and lab record)

| File | Role |
|---|---|
| [proximity_prize_report.md](proximity_prize_report.md) | **Corrected claims only** — current state, two-fluid law, open problems, file map |
| [submission_stark_prime_admissibility.md](submission_stark_prime_admissibility.md) | **Submission draft** — empirical admissibility, §A theorems + A.5 / A.5.2 / Lemma A.5.2\* |
| [proximity_prize_session_archive.md](proximity_prize_session_archive.md) | Append-only lab notebook (derivations, retractions, chronology) |
| [proximity_prize_note.md](proximity_prize_note.md) | Earlier compact note (partially superseded by report) |
| [rs-list-decoding-smooth-domains-notes.md](rs-list-decoding-smooth-domains-notes.md) | Broader RS / smooth-domain list-decoding notes |
| [subset-sum-law.md](subset-sum-law.md) | Subset-sum / onset heuristics |

---

## 3. Computations and verification

| File | Role |
|---|---|
| [reproduce.py](reproduce.py) | Entropy tables, energies, vanishing sums, birthday (BabyBear), V₄/V₆, Poisson scans |
| [verify_avg_v4.py](verify_avg_v4.py) | Ensemble \(\mathbb{E}_p[T_{\mathrm{acc}}]\) vs \(s^4/p\); weight-6 excess vs \(s^6/p\) |
| [verify_birthday.py](verify_birthday.py) | Birthday + Garwood CIs; Goldilocks barrier; exact small-\(s\) coverage |
| [verify_A5_norms.py](verify_A5_norms.py) | Dyadic \(\Omega\)-mass of cyclotomic norms among \(p\equiv1\pmod s\) (A.5 probe; s=8,16,32) |
| [verify.py](verify.py) / [verify_plan.py](verify_plan.py) | Smaller verification / planning scripts |
| [explore.py](explore.py) | Exploratory scans |
| [proximity-visual.html](proximity-visual.html) | Visual explainer |

---

## 4. Lean formalization (`../Proxigap/`)

| Module | Role |
|---|---|
| [EnergyIdentity.lean](../Proxigap/EnergyIdentity.lean) | Mechanized \(E^+=3s^2-3s+24s\cdot V_4\) (0 `sorry`) |
| [KKH.lean](../Proxigap/KKH.lean) | KKH-related formalization |
| [Moments.lean](../Proxigap/Moments.lean) | Moment machinery |
| [Agreement.lean](../Proxigap/Agreement.lean) / [Protocol.lean](../Proxigap/Protocol.lean) / [Challenges.lean](../Proxigap/Challenges.lean) | Prize / protocol scaffolding |
| [Code.lean](../Proxigap/Code.lean), [Johnson.lean](../Proxigap/Johnson.lean), [Basic.lean](../Proxigap/Basic.lean), … | Supporting library |

Root import: [Proxigap.lean](../Proxigap.lean).

---

## 5. External primary sources (prize / coding)

Linked with commentary in [minimal_reading_list.md](minimal_reading_list.md). Short list:

- ABF — ePrint [2026/680](https://eprint.iacr.org/2026/680) (prize open problems)
- [proximityprize.org](https://proximityprize.org/)
- BCHKS — ePrint [2025/2055](https://eprint.iacr.org/2025/2055) (admissibility)
- KKH — ePrint [2026/782](https://eprint.iacr.org/2026/782) (near-capacity failure)
- Crites–Stewart — ePrint [2025/2046](https://eprint.iacr.org/2025/2046)
- Local PDF if present: [../2026-680.pdf](../2026-680.pdf)

---

## 6. Suggested reading paths

**Path A — understand the problem (½–1 day)**  
1. [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md)  
2. [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md) Parts I–IV  
3. [proximity_prize_report.md](proximity_prize_report.md) §§1–6  

**Path B — understand our contributions (1–2 days)**  
1. Path A  
2. [submission_stark_prime_admissibility.md](submission_stark_prime_admissibility.md) §§3–5, §A  
3. Skim [verify_avg_v4.py](verify_avg_v4.py) + [verify_birthday.py](verify_birthday.py)  
4. [EnergyIdentity.lean](../Proxigap/EnergyIdentity.lean)  

**Path C — research depth (ongoing)**  
1. [minimal_reading_list.md](minimal_reading_list.md) in order  
2. [proximity_prize_session_archive.md](proximity_prize_session_archive.md) §§14–15  
3. Conjecture A.5 attack sketch in submission §A.5.1–A.5.2 (finite-integer formulation; Pierce mismatch; large-sieve weaker target)  
4. [`verify_A5_norms.py`](verify_A5_norms.py) — small-\(s\) dyadic \(\Omega\)-mass probe (s=8,16,32; obs/Mertens)

---

## 7. Status tags (used across notes)

| Tag | Meaning |
|---|---|
| `[FACT-C]` | Exact computation in-repo |
| `[FACT-L]` | Literature fact |
| `[DERIV]` | Derived here |
| `[CONJ]` | Conjecture with stated evidence |
| `[OPEN]` | Open problem |
| `[THEOREM]` | Claimed proved in the submission draft |

---

*Last updated: corpus index for primers + research notes + verification + Lean.*
