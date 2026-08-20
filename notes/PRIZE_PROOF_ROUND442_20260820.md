# PRIZE ROUND 442 — the five-criterion audit: consistency, coherence, non-vacuity, necessity, sufficiency

**2026-08-20. Audit round** over CHAIN.md as of revision (k) (A1–A18, B1–B54, C1–C19, Part D,
the M-chain, R6/R7). Four findings fixed in place; the open list made definitive (O1–O4); the
quantitative heart of M4 stated with numbers. Nothing here is new mathematics — it is the
chain examined against its own standards.

---

## 1. Consistency — four findings, all repaired this round

**F1 · B20's closed asymptotic was falsified by the chain's own measurements.** The exact
recursion `Ξ₁ = |ℱ^{(n/2)}|·C(h−m/2+1,2)·4` is verified on the nose (`240`, `70560`), but the
closed form `−(n/4)H(ρ)+2log₂(ρn)−½` silently replaced the level-down *family* by its *crystal*
— off by the level-down excess (predicts `0.7·Ξ₀` at `n=32` against measured `6.2·Ξ₀`).
**Fixed**: B20 restated as the exact recursion; exponential thinness stands; polynomial factors
must be taken from the recursion. *(Lesson: the same error shape as R440's — a simplification
valid at leading order quoted as exact.)*

**F2 · B47's gloss contradicted R438's data.** The whole-orbit multiplicities were attributed
to same-codeword events; measured: same-codeword rare (2/147), two-codeword dominant.
**Fixed** in place.

**F3 · B18 vs C18 scope tension.** The fixed point `a = 2` is rate-free dynamics; its
identification with the answer point is calibrated (band C10; rate `1/2` on the menu; answers
`{2,4,8,8}` at the menu). **Fixed**: scope clause added to B18.

**F4 · Part D's "open = B46 + K3" overcompressed.** It hid: the general-`Q` readout (B50's
readout is binomial-specific), the C2 `n/4` fence (still underived), the intermediate-rung
attack, the list-side assembly. **Fixed**: the definitive open list O1–O4 now closes Part D.

Minor (noted, not blocking): C7's amendment speaks the pre-B46 two-horn language — accurate but
one abstraction behind; the 11 header revisions and Part D's layered K-items should be
consolidated editorially (owed, revision (l) or the paper draft).

## 2. Coherence

One argument, one mechanism-family: subtraction/moves (A6, B25, B33, B53), symmetry (B7, B35,
B43), valuation/antichain (B27, B36, B42, B52), product formula (C4, A18), the Poisson-class
identity (MacWilliams/theta). The M-chain is the operative spine; the D-chain the classical
bridge; the A/B/C items the ledger. **Load-bearing vs auxiliary now classified**: B21 (Newton
valley), B24 (nested rungs), B37/B39 (worked t=2 cases, subsumed by B38+B49-corrected), B41
(anchors — absorbed into B48/B49) are true but auxiliary — the paper can trim them; everything
else on the M4 path is load-bearing.

## 3. Non-vacuity

Anchored on all sides: the attack is unconditional and attained (C6); stratum 0 is exactly
realised (B15) and its census exactly the enumerator; the band C10 is nonempty and holds one
2-power; the cliff (C13) is built in as a falsifier; the measured instance-scale image
(`15900 ≈ 2^{0.475}·crystal` at `n=32`) sits where the theorem needs it. **The one vacuity risk
named and priced**: qualitative M4 ("collisions = symmetries × ties") does *not* close the
budget. Numbers: family excess at `j*` grows `≈ +3.2` bits/doubling (`7× → 63×`), extrapolating
to `~2^{15.6}` at `n = 256` against a `2.85`-bit allowance; rotation fibres supply `2^6`; the
tie multiplicities must average `≳ 2^{6.75}` (at `n=32`: rotation `2^3`, ties `2^{2.5}` — needs
`+1.4` bits/doubling, consistent with the family growth but *not automatic*). Hence **O1 is
"M4-with-lists"** — the exact multiplicity lists are part of the statement, and M5's tag is
`[P-form given O1]`.

## 4. Necessity

Each axiom face powers a third of the chain (C19) and breaks a named step if dropped; the four
vacuity theorems (A15–A18) are what force the identity-only method — without them the chain
would be an unjustified stylistic choice; the two-sidedness is carried by C6; the per-instance
prime treatment is *forced* by C17 (no Galois rigidity at admissible primes), not chosen. The
open items are not decoration: O1 is the sole source of the census's upper half, O2 the sole
prime input, and the grid (A1–A3) makes exactly these two the difference between "at most" and
"exactly".

## 5. Sufficiency — the conditional cascade, stated once

```
[O1: M4-with-lists at general Q]  +  [O2: K3 + the n/4 threshold]
      ⟹  Theorem C at rate 1/2 at the named instance (both grand-challenge halves for MCA);
+ [O3: intermediate-rung attack]          ⟹  the full rate menu;
+ [O4: the list-side assembly]            ⟹  the second grand challenge.
```

Everything above the brackets is proved in the chain as scoped (`[P]`/`[P₀]` with the scope box,
`[M]` marked, corrections propagated in place — B9, B8, C7/K2, B49/B50, B20, B47 all carry
their notices). Statuses honest: no `[P]` item currently known to be contradicted by any other
item or measurement.

## 6. Owed

(i) Editorial consolidation (header revisions → a revision log; Part D's K-items → absorbed
into O1–O4's ledger); (ii) C7's amendment language upgraded to the collision-law vocabulary;
(iii) the machine-check queue stands (R440/R441).

## Fences

This audit examined every item touched since revision (a) and every measurement of R436–R438
against every standing claim; it does not re-verify pre-R431 inherited items beyond their
recorded checks. **The prize is not proved** — open: O1, O2, O3, O4.
