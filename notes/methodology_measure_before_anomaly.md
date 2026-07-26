# Verify the measure before declaring an anomaly

*2026-07-26. A methodology note prompted by asking what Mannheim's approach contributes.
Grep-verified: no Mannheim reference in the corpus; the single "conformal" hit
(`symmetry_class_computer.md:100`) is an unrelated polymer transducer. Tagged per
`RESEARCH_METHODOLOGY.md` PUN GUARD: **method transfers, content does not.***

---

## 1. The transferable method

Mannheim's Pais–Uhlenbeck work (with Bender) makes one methodological point worth importing.
The fourth-order oscillator appears to carry negative-norm ghost states. The resolution is not new
physics: the Hamiltonian is not Hermitian but PT-symmetric, and **in the inner product the theory
itself determines**, the states have positive norm. *The pathology was in the imposed measure,
not in the object.*

**That is a statement about method, and it is directly applicable here.** `[ANALOGY — method only]`

### This session instantiated it six times

| apparent anomaly | the imposed measure | what the object's own measure gave |
|---|---|---|
| `176×` "clustering confirmation" at `n=64` | per-rep rate | 3 Norm types resampled; effective `n` ≈ 3, not 800 |
| `n=16`'s exact `0/5408` "rejection" | arithmetic rate | a **size** artifact — one slot under the ceiling `6^{n/4}` |
| `K` normalization (wrong 3×) | inferred from `Exc` aggregates | direct orbit count under the explicit group — matched the corpus exactly |
| `7×` excess over `1/q` | unconditioned rate | `45×` conditioned on eligibility (`φ = 0.138`) |
| "extremes on Fermat primes" | raw `max Exc` | a `1/p²` bias toward the smallest window prime |
| window-exponent "on/off" | 30 primes per cell | dissolved at 400 — non-monotone background |

Six for six, the anomaly was in the statistic. **The object was never pathological; the measure
was.**

### The operational rule

> Before reporting that an object behaves anomalously, ask what measure the object supplies of
> itself — its orbits, its own group, its natural null — and re-measure in that. Only what
> survives is a finding.

Concretely, in this corpus: prefer **orbit counts under the explicit group** over rates; prefer
**Norm-type counts** over per-rep counts; prefer the **Poisson/birthday baseline** over `1/q`;
and **resample before believing a threshold**.

The second Mannheim plank — *impose the symmetry exactly and let it fix the object, rather than
adding ingredients* — is how Theorem N arrived: taking the characteristic-2 structure seriously
instead of approximating it, whereupon `v₂` became a root multiplicity and Lemma D became one
line.

---

## 2. "Conformal symmetry at 2" — what we actually have

`[NOT conformal. Scale covariance.]` The honest structure, and it is real:

- the fold `F : x ↦ x²` on `μ_n` is the scaling map of the tower — G4's *canonical RG flow*
  (`general_crystal_theorems_G1-G4.md` §G4, already tagged `[ANALOGY, exact]` there);
- **in characteristic 2 it is the Frobenius**: `f(x²) = f(x)²`, i.e. the fold acts as a *ring
  endomorphism*, not merely a map of sets;
- therefore the 2-adic coordinate is **exactly covariant of weight 2** under one RG step:

```text
v₂ ∘ F  =  2 · v₂           (Lemma D, c1_pi_newton_identity.md §2a/§2s)
```

"Weight 2 under the scaling map" is the closest this object comes to a conformal-weight statement,
and it is an **exact algebraic covariance** — no metric, no angles, no Weyl rescaling. Calling it
conformal symmetry would repeat the retracted `2^k`-fold pun
(`CORRECTION_only_math_certifies.md`, `point_group_placement.md`). The correct name is
**Frobenius equivariance at the prime 2**.

### Why this is the session's organising fact

The covariance holds **only at 2**. At an odd prime `ℓ` the fold is not the Frobenius and `v_ℓ`
does not double. So:

> **The coordinate on which the fold acts as a ring homomorphism is exactly the coordinate that
> closed. The coordinate on which it does not is exactly the one still open.**

`v₂` — five equivalent descriptions, all elementary, all `n`-independent. The odd part — a shared
primitive-divisor problem, with `𝔽₂`/automata methods **provably** unable to reach it
(`PROOF_PATH_conj_SA.md` §4b). The split is not accidental: it is the presence or absence of the
symmetry at that prime.

---

## 3. What does not transfer

Nothing from conformal gravity as *content*. No Weyl tensor, no fourth-order action, no
dark-matter substitute, no PT-symmetric Hamiltonian bears on `μ_n ⊂ F_p^×`. `[NO-BRIDGE]`

The one thing worth borrowing was already stated: **check the measure before believing the
anomaly.**
