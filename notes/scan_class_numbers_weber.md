# Scan: class numbers of 2-power cyclotomic fields + Weber's
# problem

Scanner follow-up (2026-08-04; delivered read-only, transcribed
by the orchestrator). Feeds R192(c). Every gap and sourcing
tension is the scanner's own flagging, preserved.

## 1. The h = 1 cutoff — RESOLVED, primary (OEIS A005848)

OEIS A005848 "Cyclotomic fields with class number 1," full list
verbatim: 1, 3, 4, 5, 7, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20,
21, 24, 25, 27, 28, 32, 33, 35, 36, 40, 44, 45, 48, 60, 84.
2-power conductors present: 4, 8, 16, 32; **64 absent — the
first 2-power conductor with h > 1 is n = 64 (v = 6)**.
Attribution on the OEIS page: Masley–Montgomery, "Cyclotomic
fields with unique factorization," J. reine angew. Math.
286/287 (1976) 248–256 (the 29-fields theorem); Washington,
Introduction to Cyclotomic Fields, p. 353.
- The numeric VALUE of h(ℚ(ζ_64)): UNRESOLVED this round
  (confirmed > 1 by absence; LMFDB blocked by captcha; no
  independent confirmation of any candidate value — none
  asserted).

## 2. Weber's class number problem — statement RESOLVED
##    (secondary), status PARTIALLY RESOLVED

- Statement: h⁺(ℚ(ζ_{2^v})) = 1 for ALL v — all real 2-power
  cyclotomic fields have class number 1. (Wikipedia page:
  ENCYCLOPEDIA-ABSENT — 404; the literature is rich, sourcing
  below is engine-synthesized secondary.)
- Status: Fukuda–Komatsu — no prime < 10^9 divides these class
  numbers (evidence, not proof). Van der Linden — h⁺ = 1
  UNCONDITIONAL at n = 128 (v = 7). n = 256: FLAGGED INTERNAL
  TENSION — one returned sentence says GRH-conditional (Van der
  Linden's original), another states it flatly; possibly a later
  unconditional strengthening; UNRESOLVED which is current —
  reported as-is, not smoothed. n = 512: GRH-conditional.
- Net: h⁺ = 1 unconditional through v = 7 at least;
  conditional/unclear at v = 8; conditional at v = 9;
  conjectured for all v.

## 3. The structural picture — RESOLVED BY COMBINATION

Combining §1 and §2: h = h⁺·h⁻ with h⁺(ζ_64) = 1 and
h(ζ_64) > 1 forces **h⁻(ζ_64) > 1: the relative (minus) part is
what fails first. The REAL subfield keeps unique factorization
(conjecturally forever — Weber) while the full ring loses it at
n = 64.** Not found as a single sentence in one source; the
combination is the scanner's, flagged as such.

## 4. h⁻ asymptotics for 2-power conductors — LITERATURE-THIN

A Kummer-type asymptotic exists for PRIME conductors
(log h_p⁻ = ((p+3)/4)log p + (p/2)log 2π + …) — explicitly not
the 2-power case. 2-power-specific: only a parity statement on
successive ratios (h_n⁻/h_{n−1}⁻ odd beyond a threshold) and
adjacent finiteness bounds; no closed-form growth rate surfaced.
Recorded LITERATURE-THIN-FOR-2-POWER, not absent.

## Summary lines

h=1 cutoff RESOLVED primary (first failure n=64) · h(ζ_64) value
UNRESOLVED · Weber statement RESOLVED · Weber status PARTIAL
(uncond. ≤ 128; 256 tension; 512 GRH) · real-keeps-UFD picture
RESOLVED-by-combination · h⁻ 2-power asymptotics
LITERATURE-THIN · Weber Wikipedia page ENCYCLOPEDIA-ABSENT.
