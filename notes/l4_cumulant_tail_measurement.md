# L4 tail check — the high cumulants hide no heavy tail; N̄ ≤ Poisson-max is the robust statement

*2026-07-24, continuation of `syndrome_gas_behavior_probe.md` item 2 (L4). Do the
fibre-field cumulants beyond the Fano (κ_2) reveal a heavy right tail that would drive
condensation, or is the sub-Poisson property tail-wide? C1 [OPEN].*

## Measurement

Fibre field G(z), z≠0, dense regime. Cumulants κ_j(G) compared to an EMPIRICAL
Poisson(λ) sample of the SAME size N=p²−1 (comparing to the THEORETICAL Poisson κ_j=λ is
invalid — empirical high cumulants are extreme-value-dominated for both).

    ratio κ_j(fibre)/κ_j(Poisson-emp):   (24,12,73)  k2:0.34 k3:-0.03 k4:-1.5 k5:-3.3 k6:0.5
                                          (24,12,97)  k2:0.38 k3:1.01 k4:20.7 k5:-34  k6:14
                                          (20,10,61)  k2:0.29 k3:0.21 k4:1.4  k5:1.1  k6:-0.8

## Reading

- **κ_2 (Fano) = 0.29–0.38: solidly sub-Poisson** (robust, real).
- **κ_{≥4}: O(1) magnitude vs empirical Poisson, sign-fluctuating, NOISE-DOMINATED.** The
  p=97 k4=+20.7 is a spike where the Poisson-reference κ_4 is itself tiny/noisy — NOT a
  heavy tail. Individual high cumulants are not readable at N~5–9k samples; do not
  over-read them (the earlier "κ_j/λ huge" was the invalid theoretical-Poisson comparison).
- **The robust tail statement is the MAX directly:** N̄/Poisson-max = 0.82, 0.92, 0.93
  < 1 in every dense case. The extreme value — the quantity that controls condensation —
  is SUPPRESSED below the Poisson extreme value. This is the L4-relevant fact, and it is
  more robust than any single high cumulant.

## Verdict

L4 (sub-Poisson tail / no condensation) is SUPPORTED in-range via N̄ ≤ Poisson-max; the
high cumulants reveal no hidden heavy tail (they are noise-level relative to Poisson).
This closes the "do higher moments hide condensation?" question in-range: NO. The open
part is unchanged: prove N̄ ≤ Poisson-max (equivalently the sub-Poisson CGF, L4) UNIFORMLY
to depth ~log p, off Exc — the sheaf route (tr H¹_c), still Lemma X. In-range measurement
≠ asymptotic proof; enumeration caps this at n≤24, dense p≲100 (§5k obstacle). C1 [OPEN].
