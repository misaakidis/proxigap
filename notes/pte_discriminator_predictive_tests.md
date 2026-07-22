# The PTE discriminator is predictive but the family is BOUNDED-p: fresh-band census finds zero persistence, the padding law is exact, 2657 verified, and no cheaper invariant exists

*2026-07-22, prediction agent. Charge: turn the verified postdiction
(`pte_bridge_and_pure_products.md`: family primes saturate Res(Φ₃₂,f_D) =
2^a·p^{⌈w/2⌉}, p sole odd factor) into three predictive tests. Companions:
`blockfree_census_B4.md` (incl. addendum, family {1217,1249,2113,2273,2657}),
`pte_bridge_and_pure_products.md`, `SESSION_2026-07-21_directions.md`. New file:
`experiments/pte_discriminator_predict.py` (reuses the census memmaps + the sympy
Res(Φ₃₂,·) path). Units: subset pairs; /32 for orbit-events. All numeric rows
[MEASURED]; n=32, w=4 only. Engineering note: resultants are ≤ 16⁸ ≈ 4.3×10⁹
(10-digit), factorint instant — every distinct orbit-event resultant factored.*

## 0. Headline

The resultant discriminator is genuinely PREDICTIVE (it flags 1217 as family-type
at m=8, one m before the m=10 census promotes it to super-null; it verifies the
untested 5th member 2657), but the conspiracy family is a BOUNDED-p phenomenon: it
does NOT persist into the fresh large-p band. The full census over p ≤ 20000 is
itself the honest discriminator search and returns an all-diagonal confusion
matrix with zero fresh colliders. The m=10 padding law is EXACT (measured), up to a
small, real residual of new-at-m=10 higher-support solutions. No arithmetic
invariant cheaper than the resultant separates the family.

## 1. Fresh-band prediction [MEASURED]

Full band = 146 primes ≡ 1 mod 32 in [97, 20000]; fresh = 100 primes in
(6000, 20000] (the LARGE-p side; tests persistence, not the gas bulk). Every fresh
prime is INERT at m=8 (0 pairs), and spot-inert at m=10 (p=6113 → 0; the m=10
census already dies at 3169). Confusion matrix (census collides/inert ×
discriminator monoprime/not): all 100 fresh primes in (inert, n/a); no violation.

MEANINGFUL, not trivial: the heights ceiling |N| ≤ (2k)^{n/4} = 16⁸ PERMITS a k=8
conspiracy prime up to √(16⁸/2^a) = 8192–11585 for the observed a ∈ {5,6}, i.e.
INTO the fresh band. Conspiracy primes are allowed in [6113, ~11585] and do not
occur. The confinement is arithmetic: no k ≤ 8 block-free ±1 config on μ₃₂ has
window-resultant odd part = p² for p ∈ (2273, 20000]. UNTESTED: k ≥ 11 configs
(m ≥ 12, deferred), which the ceiling permits to p ~ 10⁵.

## 2. The discriminator IS predictive within the band [MEASURED]

Among primes that collide, super-null (r ≥ 4, isolated tail) ⟹ pure-monoprime,
3/3 (1249, 2113, 2273), zero off-diagonal; composite/char-0/mixed primes are never
super-null. Family signatures, all v_p = 2 = ⌈w/2⌉:

| p | pairs (m=8) | events | r | example N |
|---|---|---|---|---|
| 1217 | 32 | 1 | 1.27 | 2¹³·1217² |
| 1249 | 608 | 19 | 26.7 | 2⁵·1249² (k=7) |
| 2113 | 32 | 1 | 11.5 | 2⁶·2113² |
| 2273 | 32 | 1 | 15.4 | 2⁵·2273² |
| 2657 | 0 (m=10-only) | 14 @ m=10 | — | 2^a·2657², k=9 |

Leading-indicator: 1217 is pure-monoprime at m=8 (r = 1.27, not yet super-null) and
becomes super-null at m=10 (r = 4.55). 5th member 2657: zero m=8 collisions, but
all 14 m=10 orbit-events monoprime (2^a·2657²), k=9 (support 18 > 16) — exactly
why it is m=10-only. Family now 5/5 monoprime-VERIFIED.

NUANCE correcting the postdiction: monoprime configs are not rare (449 hosts 5
monoprime + 2 composite; 577 hosts 3 monoprime + 1 char-0 N=0). Monoprime is
NECESSARY-not-sufficient; family = {monoprime config} ∧ {p above generic
gas-death}. Bulk contrast rows: 193 → composite-shared 2⁶·97·193²; 353 → N=0
(char-0 antipodal, not an arithmetic defect).

## 3. Padding law [MEASURED, promotes the addendum's DERIV]

Exact set comparison, padded block-free set vs regenerated m=10 collisions:

| | p=1249 | p=2273 |
|---|---|---|
| m=8 pairs (k-hist) | 608 (576 k7, 32 k8) | 32 (all k8) |
| distinct block-free padded m=10 | 29952 | 3840 |
| measured m=10 pairs | 30432 | 3872 |
| padded ∖ measured | 0 | 0 |
| new m=10 solutions | 480 = 15 orbit-events (k ≥ 9) | 32 = 1 orbit-event |

The padded part is EXACT (block-freeness removes zero paddings);
29952 = 576·C(17,2)/C(3,2) + 32·C(16,2)/C(2,2) = 26112 + 3840. The ~50× m8→m10
growth at 1249 is ~49.3× pure padding PLUS 15 genuinely new orbit-events — the
addendum's "same solutions padded" is confirmed but NOT the whole story. 2657's
entire family is such new-at-m10 (k=9) mass.

## 4. Invariant scan [MEASURED, negative]

No cheap invariant is constant on {1217, 1249, 2113, 2273} and disjoint from other
collision primes: v₂(p−1) ∈ {5,6} (confirms corpus: NOT it); ord₂(p) ∈
{44, 152, 156, 568}; ord₃(p) all distinct; p mod 64/128/3/5/7 all vary; (p−1)/32
primality both values. The resultant discriminator remains the SOLE known family
invariant — membership is an existence statement over configurations, not a
congruence/order condition on p.

## 5. Programme reading

The discriminator is predictive (leading-indicator + 2657) and its falsifiable
large-p prediction holds. But the family being BOUNDED-p (≤ 2273 at m=8, ≤ 3169 at
m=10) despite a heights ceiling reaching ~10⁴ is the counterexample-side signal:
any super-poly block-free family would need monoprime configs at unboundedly many
p, and the measured configuration arithmetic does not supply them at k ≤ 10. This
sharpens `condenser_lower_bound_verdict.md` §6: the sharpest lab shows the family
EXTINGUISHING, not amplifying. Strong evidence FOR the amended self-averaging
conjecture from its own laboratory. OPEN (cheap): k ≥ 11 (m ≥ 12) configs — the
one untested door.

## 6. Ledger

| # | claim | tag |
|---|---|---|
| 1 | fresh band (6000, 20000] entirely inert m=8, spot-inert m=10; family not persistent | [MEASURED] |
| 2 | full-band census = honest discriminator search; confusion matrix all-diagonal | [MEASURED] |
| 3 | heights ceiling permits conspiracy primes to ~8k–11.5k; absence is arithmetic | [DERIV/MEASURED] |
| 4 | super-null ⟹ pure-monoprime 3/3; composite/char-0 never super-null | [MEASURED] |
| 5 | 2657 verified monoprime (14 m=10 events, 2^a·2657², k=9) | [MEASURED, new] |
| 6 | monoprime necessary-not-sufficient; deep-gas primes host monoprime configs too | [MEASURED] |
| 7 | padding law EXACT + small new-solution residual (15 ev @1249, 1 @2273) | [MEASURED] |
| 8 | no cheap invariant separates the family; resultant is sole | [MEASURED, neg] |
