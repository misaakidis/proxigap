# THE PRIZE, RIGOROUSLY — ROUND 49: what a crystallographer would use to prove it
**2026-08-15.** Question posed: *what tools would the crystallographer use to prove?* Crystallography's
**proof** techniques are a different and much shorter list than its measurement techniques. There are
four. **Three are already deployed here and saturated; the fourth needs the integers, which the finite
field removes.** And the discipline's signature *experimental* move turns out to be a theorem we
already have.

---

## 1. The four proof techniques, and where each lands

### (1) Factorization over `ℤ` — Rosenblatt–Seymour

The one genuine classification theorem crystallography owns about *"which structures share this
data"*: homometric sets in `ℤ` are classified by factoring the Patterson polynomial —
`A = UV, B = UV*` — and the technique works because `ℤ[X]` has **rigid factorization**.

Our open case is a factorization question of exactly that kind: **does `X^s + aX + b` divide
`X^n − 1`?** So the tool points at the right object.

> **But over `F_p` with `n ∣ p−1`, `X^n − 1` splits into `n` distinct linear factors. Every subset of
> `μ_n` is a divisor. Factorization is completely free and the technique has nothing to bite on.**

This is R48's diagnosis in a second vocabulary: the tool needs `ℤ`, and `ℤ` is what the finite field
takes away.

### (2) Integrality of a trace — the crystallographic restriction

Only 2-, 3-, 4- and 6-fold axes are possible, because a lattice automorphism has integer trace and
`1 + 2cos θ ∈ ℤ`. **The analogue here is the norm of a cyclotomic integer, and it is already
deployed**: Theorem R-S (R31 §7c) is precisely `p^{d_ℓ} ∣ N_{K_ℓ}(G^{(ℓ)})` combined with AM–GM over
the conjugates.

R33 §1.2 measured the AM–GM step and found it **saturated** — `min S = 1.028` over every sporadic in
five cells, i.e. real configurations achieve the flat conjugate profile that makes the inequality
tight. **The tool is at its limit; there is no slack left in it.**

### (3) Cohomological enumeration — the 230 space groups

Fedorov, Schoenflies and Barlow enumerated the space groups as extensions of point groups by
lattices. The analogue is Theorem R-X (R32 §2): every band-vanishing configuration is a pullback from
a unique tower level, and it is a crystal iff `2^L > w`. **Deployed, complete, and verified 2700/2700.**

And it has the same limitation the original had. The 230 groups are a complete classification of
*periodic* point systems, and they did not rule out quasicrystals — which were simply outside the
quantifier. R-X classifies exactly the **symmetric** configurations, and says nothing about the
primitive stratum, which is where every open question sits.

### (4) Exhaustive finite reduction — Hales

The Kepler conjecture was settled by reducing to a finite case analysis and checking it by machine.
The analogue is R48's trinomial decision procedure, and this round runs it as widely as it goes:

| `n` | wavelengths | `w` tested | `(a,b)` pairs checked per row | trinomial splittings |
|---|---|---|---|---|
| 16 | **17 primes**, `p = 17 … 881` | 4, 5, 8, 9 | **3 887 825** | **0** |

**15.5 million coefficient pairs, zero counterexamples.** But the reduction is finite *per cell*: it
proves `(n,w,p)` one at a time and is not uniform in any of them. It gives certainty where it runs and
no theorem beyond.

## 2. The crystallographer's experimental instinct is already a theorem

Faced with an ambiguity a single dataset cannot resolve, a crystallographer does not look for a
cleverer inequality — **they collect at another wavelength.** Isomorphous replacement, and its modern
form, multi-wavelength anomalous dispersion.

Here the wavelength is the prime `p`, and that move is exactly the characteristic-zero / mod-`p`
separation this programme is built on:

> A configuration invisible at **every** `p` is a characteristic-zero solution, hence periodic —
> Theorem R-C. A configuration invisible at **one** `p` is an accident, and Theorem R-F says its
> primes form a **finite, computable line spectrum**, verified exactly at two cells including the
> gaps.

**So MAD, transported, is R-F.** §1(4)'s sweep is that experiment run as a proof procedure: seventeen
wavelengths, no configuration invisible at any of them. The instinct is right and it is already
formalised; what it does not do is bound the number of wavelengths at prize scale, where R-F's bound
`(4a)^{φ(n)/2}` is astronomically larger than the field.

## 3. The one shape not yet deployed

Bieberbach's theorem — Hilbert's 18th problem — says there are **finitely many crystallographic groups
in each dimension**. Its force is that the finiteness is *uniform in the lattice*, not a separate
bound for each one.

That is the shape the prize needs and does not have. R-F gives finiteness **in `p` at fixed
`(n,w,a)`**; R48 gives a decision procedure **per cell**; §1(4) gives certainty **per wavelength**.
What is missing is a statement uniform in `n` — and no argument in Rounds 31–48 has that shape.

**Registered, not claimed:** whether a Bieberbach-style rigidity argument — finiteness of *types*
rather than of instances — can be formulated for band-vanishing configurations. Nothing here suggests
it can; it is recorded because it is the only proof shape on the crystallographic list that has not
been tried, and because naming the missing shape is worth more than another measurement.

## 4. Summary

| crystallographic proof technique | analogue here | status |
|---|---|---|
| factorization over `ℤ` (Rosenblatt–Seymour) | `X^s + aX + b ∣ X^n − 1` | **needs `ℤ`** — free over `F_p`, no purchase |
| trace integrality (crystallographic restriction) | norms in `Z[ζ_n]`, Theorem R-S | **deployed, saturated** (`S = 1.028`) |
| cohomological enumeration (the 230 groups) | Theorem R-X | **deployed, complete** — and silent on the primitive stratum |
| exhaustive finite reduction (Hales) | R48's trinomial procedure | **deployed**, 15.5M pairs, 0 hits — per cell only |
| *multi-wavelength phasing (MAD)* | varying `p`; Theorem R-F | **already a theorem** |
| *Bieberbach finiteness, uniform in the lattice* | finiteness uniform in `n` | **not tried; the missing shape** |

**The prize is not proved.**

## 5. Fences

§1's four-way classification is my reading of which crystallographic results are theorems with
transportable proof techniques, not a survey; other classifications are possible. The
Rosenblatt–Seymour statement is used only for the *shape* of its argument and was not read at source
this session. §1(4)'s sweep is exhaustive over all `p²` coefficient pairs at each of 17 primes for
`n = 16`; the `n = 32` sweep was still running at the time of writing and is not reported. §2's
identification of MAD with R-F is an analogy of method — R-F is proved independently (R31 §5) and
gains nothing from the analogy. §3 is registration only: no Bieberbach-style argument is proposed,
and the claim is merely that none of Rounds 31–48 has the required uniformity. **The prize is not
proved.**
