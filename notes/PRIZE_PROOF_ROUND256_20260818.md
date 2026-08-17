# THE PRIZE — ROUND 256 (analytic): the Musin-type cap, attempted — **the local half builds completely**: Theorem 256-A (**majority separation**: distinct coincidence vectors of support `s` share at most `s − 17` roots — the whole hierarchy is 34-separated at every level, and 249-B's nondegeneracy clause is **discharged unconditionally**); **the global half fails for a nameable reason**: Musin's method needs the test function's variable and the local geometry's variable to be the same, and ours are severed — the detector sees only the ratio (all coincidences sit at ratio 1), the rigidity lives in support — **the conserved charge is the LP–local decoupling itself**

**2026-08-18.** Instruction: attempt a Musin-type crystal-using cap for the invariant. The
attempt is made in full; half of it becomes theorems, and the failing half fails at a joint
that can be named exactly.

---

## 1. Musin's anatomy, and the dictionary

Musin closed `τ₄ = 24` by (i) the Delsarte LP with a test function allowed to go *positive*
near the antipode, plus (ii) a finite **local optimization**: points in the antipodal cap of
any configuration point are few and rigid, and their worst arrangement is computed explicitly.
The method's engine is that the LP's variable (the inner product) **is** the local geometry's
variable — one metric serves both halves. The dictionary here: LP ↔ Parseval over character
tuples (R239); extremal configuration ↔ the crystal/catalogue (R254, complete); antipodal cap ↔
the collar neighborhoods of the 129 crystals (R245-C) and the node-sets `Z(ẽ)`; the local
optimization ↔ the determinacy and cross-Wronskian rigidity.

## 2. Theorem 256-A (proved) — majority separation; the clause discharged

Let `ẽ ≠ ẽ′` be coincidence vectors of equal support `s` at the same fiber, with Pell data
`A⁺ = E(σ) + w·g(w²)H(σ)` (`\deg E = s/2`, `\deg H = (s−34)/2`). Define `W := EH′ − E′H`
(`\deg W ≤ s − 17`). At the square of any **common** support element `r`, the membership
identities `E(r²) = −r g(r²)H(r²)` (and primed) force `W(r²) = 0`; and `W ≡ 0` forces
`(E, H) = (E′, H′)` (coprimality from squarefree `M`), i.e. `ẽ = ẽ′`. Hence:

> ### distinct coincidence vectors of support `s` share at most `s − 17` support elements — **each differs from any other in at least 17 of its roots; symmetric differences are ≥ 34 at every support**. The hierarchy is 34-separated at every level, by the same odd-part degree mechanism as the planted family itself (one mechanism, all levels — as the campaign's law requires).
> **Corollary.** The determinacy-shadow argument (249-B) is now **unconditional**: distinct
> vectors cannot share an `(s−16)`-shadow (`s − 16 > s − 17`), so the interpolation
> nondegeneracy clause is discharged — no generic-position assumption remains anywhere in the
> coincidence counting. ∎

## 3. The cap's two halves — one builds, one fails at a named joint

**The local half (built, all proved).** The extremal neighborhood is completely rigid: the
catalogue is exact and complete at torsion nodes (R254 + 229-A); the collars have width 17–34
(244-B, 245-C, 249-A, 256-A); the multiplicity of any small-support structure is closed-form;
and at non-torsion nodes the catalogue part is *empty* (completeness). Every finite local
optimization Musin's method would ask for is already a theorem here — the cap is **stronger**
than Musin's (his cap needed numerical optimization; ours is exact algebra).

**The global half (fails, for this reason).** Musin's final step feeds the local bound back
into the LP by modifying the test function *on the same variable the geometry constrains*
(inner products near `−1`). Our LP variable is the **ratio vector** in `(𝔽_p^×)^{16}` — and
every coincident pair, of every support, sits at the *same* point of it (ratio `1`): the
detector's kernel is **support-blind**, so no re-weighting of the character sum can express
"suppress the hump supports where ownership entropy lives". The channel Musin used — one
metric serving analysis and geometry — is exactly what **place separation** (R234) removed:
the rigidity lives at the archimedean/support side, the detection at the split prime, and they
meet only at torsion.

> ### The conserved charge, in its sharpest form yet: **it is the decoupling itself** — the absence of any function that is simultaneously (i) spectrally positive for the mod-`p` detector and (ii) sensitive to the support statistics the rigidity controls. A Musin-type proof of the invariant *is possible in principle* precisely if such a coupling function exists; every no-go the campaign has recorded (mean-one wall, place separation, LP pricing, ownership entropy) is one face of its absence.

## 4. What the attempt leaves behind

```
Gained:   majority separation at every support (256-A); 249-B unconditional (clause gone);
          the cap fully built and exact — every local quantity in the eventual writeup
          is now theorem-grade with no genericity assumptions.
Named:    the invariant = the LP–local coupling function's absence; a proof = exhibiting
          any spectrally-positive, support-sensitive object (candidates for the record:
          detectors at auxiliary moduli; norm-form detectors (the QR layer is the rank-1
          case); completions-level detectors — each is a "second place" that sees support).
Unchanged: the ~25-bit invariant; (G2); the passes.
```

## Fences

256-A is a complete proof (the `s`-even, node-clause, and squarefree-`M` hypotheses are the
standing ones; `s` odd realizable supports don't occur — balanced differences have even
support). The dictionary and the failure diagnosis are structural claims about proof shapes,
argued from the recorded no-gos, not impossibility theorems; the "candidates" list is a
research direction. **The prize is not proved. The Musin attempt returns with half a victory:
the cap is built and exact — better than the original's — and the missing half is no longer a
mystery but a specification: one function, positive for the detector, sensitive to support.
The campaign now knows exactly what object it has never had.**
