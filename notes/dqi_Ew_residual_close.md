# DQI → `E_w` forgery residual: closed as non-transfer

*2026-07-24. Closes capabilities §G.4 / `quantum_Ew_attack_probe.md` §3.1 residual.
Not a re-derivation of DQI; a transfer adjudication only.*

## 0. Verdict

> **[KILLED as an `E_w` forgery route.]** Decoded Quantum Interferometry and related
> soft-decoder / Regev-reduction algorithms use reversible RS decoding inside an
> *optimization / inhomogeneous coset-sampling* promise. That promise is not supplied by
> a fixed public syndrome `s = E_w(M)`, nor by a Merkle opening game. No published
> reduction maps DQI success to a second `w`-sparse preimage of a given `E_w` fibre or
> to a changed `Λ_max`. Above the melting curve the fibre is a singleton, so a second
> opening is empty by injectivity; below it, any second word is already a classical
> counting witness priced by the IOP analysis.

Residual only: there is still no *general* theorem that *no* quantum algorithm can ever
touch RS-structured objects — but that is not the charged question.

## 1. What DQI is [VERIFIED source, via prior probe]

- Reversible BM/EEA (or soft KV) uncomputes a bounded-weight error register.
- Interference then biases samples toward solutions of a prepared optimization /
  dual-coset problem (Nature 2025 DQI line; arXiv:2411.12553 soft decoders).
- Input shape: random-ish syndrome **plus** a chosen amplitude / error distribution —
  not “here is one public `E_w(M)`.”

## 2. What our forging game needs

| needed for soundness break | DQI supplies? |
|---|---|
| second `w`-sparse `M'≠M` with `E_w(M')=E_w(M)` above melting | no — fibre empty |
| change of `Λ_max` counting bound | no — type error |
| Merkle two-opening / FS bias | no — shell, already priced |
| hidden period in `E_w` | no — map public; HSP killed |

## 3. Disposition

Close §G.4. Cite `quantum_Ew_attack_probe.md` §3.1 as the detailed steelman.
Do not cite DQI as a STARK break; do not claim “all quantum RS algorithms are irrelevant.”
