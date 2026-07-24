# The exceptional set for a deployed field, FRI-avoidance, and the physical object

*2026-07-24 discussion. Answers three questions: (1) is the exceptional set known for a
given field? (2) can a FRI deployment avoid it? (3) what is the physical object now?*

---

## 1. Is the exceptional set known for the field? — YES, finite & computable for fixed (n,w,m)

The classified family {1217, 1249, 2113, 2273, 2657} is the exceptional set for the
**specific design** n=32, w=4, m=8, k≤8 (`f2_exceptional_check.py`). For a fixed design
it is:
- **Characterized:** p is exceptional iff a block-free m-subset PAIR of μ_n has equal
  first-w power sums mod p with a **monoprime resultant** odd(Res(Φ_n,f_D)) = p^{⌈w/2⌉}
  (the degeneracy condition; = a κ_j flipping super-Poisson, §5k/§5l).
- **Finite & enumerable:** bounded by the archimedean height ceiling |N| ≤ (2k)^{n/4}
  (T1). For n=32,k≤8: p ≤ (2^32)^{1/2} ≈ 11500 for f=1; f≥2 ceiling-forbidden above
  q≈256. So the exceptional primes are a FINITE, computable list up to the ceiling —
  the census produces them.

**Caveat.** "Known" = for the tested (n,w,m,k≤8). Larger m (k≥9) raises the ceiling and
is untested; a per-design census must cover the actual deployment's list order.

## 2. Can a FRI protocol avoid them? — YES, and better: verify soundness per-prime UNCONDITIONALLY

FRI needs a 2-power-smooth prime (2^r | p−1 for r folding rounds), so FRI-eligible
primes are exactly the μ_{2^r} domains — the same 2-smooth primes the exceptional set
lives in (all classified exceptionals are ≡1 mod 32). So they are NOT automatically
outside the eligible set; but they are SPARSE within it, and avoidable three ways:

1. **Per-prime verification (STRONGEST, unconditional).** For your chosen (p,n,w,m),
   directly run the finite census: compute/bound N̄ = max_z G(z). If N̄ = O(poly) (the
   fibre field is uniform for THIS p), soundness holds **unconditionally — no C1
   needed.** C1 is only required to skip the check for ALL smooth primes at once.
   The covered-strip theorem + census machinery is exactly this verifier.
2. **Avoid the classified set (conditional on C1).** Pick a smooth p ∉ {1217,…}; then
   self-averaging holds provided there are no UNclassified exceptions — i.e. conditional
   on C1. Weaker than (1) but cheaper.
3. **Abundance.** Non-exceptional smooth primes are the overwhelming majority (the
   exceptional set is measure-zero / ceiling-bounded), so a FRI field can always be
   chosen safe; deployments already pick 64/128-bit smooth primes far above the ceiling,
   where f=1 exceptionals are ceiling-forbidden.

**Net for deployment:** a FRI/STARK field is safe by construction — either verify N̄
for the specific field (unconditional soundness), or pick above the ceiling / off the
classified list. C1's role is to make the soundness hold uniformly WITHOUT per-field
checking; practically, the per-field check already gives unconditional soundness.
(`fri_deployment_benchmark.md`, `deployed_field_design_and_ledger.md` are the deploy
context.)

## 3. What is the physical object now? — a REPULSIVE (determinantal) GAS of syndrome occupations

All the physics threads converge on one object. G(z) = the occupation number of
syndrome-site z by the C(n,m) m-subsets = a **lattice gas**: C(n,m) "particles"
(subsets) distributed over N_z ≍ p² "sites" (syndromes), mean occupation λ = typical.

- **N̄ = max_z G(z) = the peak occupation** = the most-condensed site = the order
  parameter / ground-state extremal.
- **Self-averaging (C1) = NO CONDENSATION:** the gas stays uniform (max ≈ mean), the
  "liquid" phase. Failure = one site swallows a macroscopic fraction = **condensation**
  (Bose–Einstein-like) = the exceptional primes = a phase transition.
- **The symplectic κ_4 = −1 < 0 = a REPULSIVE interaction = ANTI-BUNCHING.** The USp(2)
  Sato–Tate statistics are DETERMINANTAL (RMT eigenvalue repulsion), so the fibre field
  inherits sub-Poisson / determinantal-point-process statistics: the syndromes REPEL,
  suppressing condensation. This is a **repulsive/fermionic gas**, not a free Bose gas.
- **Exceptional primes = condensation points** where the repulsion locally fails (a κ_j
  flips super-Poisson, bunching wins) and the gas condenses into one syndrome.
- **Capacity = the uniform (non-condensed) phase**: N̄ = typical(1+o(1)).

So the physical object is a **determinantal (repulsive) gas of syndrome occupations**;
C1 is the statement that its anti-bunching — inherited from the symplectic monodromy —
prevents condensation at every prime but a sparse classified set; the exceptional primes
are the condensation transitions; and the reward for no-condensation is list-decoding at
capacity. The order parameter is N̄/typical (1 = liquid/capacity, ≫1 = condensed/
exceptional). Every earlier physics face (Sato–Tate=thermal, sub-Gaussian=repulsion,
GOS=area law, two-place=Bekenstein) is a facet of this one gas.

C1 [OPEN]; physically = "the determinantal syndrome gas does not condense (except on the
classified set)."

## 4. MEASURED: the anti-bunching is real, but REGIME-DEPENDENT (2026-07-24, `draw_syndrome_gas.py`)

Pun-guard check before drawing: is the fibre field actually sub-Poisson (repulsive), or
was that an over-claim? Measured Fano factor F = Var(G)/Mean(G) over z≠0:

    DENSE (typical ≫ log p):     (24,12,73) F=0.34 · (24,12,97) 0.38 · (20,10,61) 0.29
                                  ⇒ SUB-POISSON (F≈0.3–0.4) = anti-bunching CONFIRMED.
    CROSSOVER (typical ~ log p): (24,12,241) F=1.41 · (20,10,101) 1.14 ⇒ super-Poisson.

So the determinantal/repulsive picture is CONFIRMED by data — but ONLY in the dense
regime (typical ≫ log p), which is exactly the C1 self-averaging regime. In the
finite-size crossover the field is super-Poisson (bunching). The anti-bunching appears
precisely where it matters (the dense asymptotic corner) and is the mechanism suppressing
N̄ toward typical. Honest caveats: (i) the sub-Poisson is measured in-range, not proven
asymptotically; (ii) the annealed κ_4<0 (§3 of symplectic_moment_formulas) is a DIFFERENT
object from this fibre-field Fano — they agree in sign in the dense regime but the
transfer annealed→fibre is not established; a first draw at a crossover case (F=1.14)
looked bunched and would have mislabeled the physics. The gas is genuinely sub-Poisson
only where typical ≫ log p. Figure: `experiments/syndrome_gas.png`.

## 5. Behavior probe (2026-07-24) — phase diagram + Exc + transfer

Full writeup: `syndrome_gas_behavior_probe.md` (`experiments/syndrome_gas_behavior.py`).

Headline measurements:
- **True liquid** needs dens=λ/(2log p) ≳ 6 (not ≳1.5): F≈0.3–0.4, R=N̄/λ≈1.1–1.3,
  and **N̄ ≤ Poisson-max** (ratio 0.82–0.93). C1-consistent in-range.
- **Exc at w=2 is not a clean condensation locus** — classified Exc sit in the sparse
  band and look like matched smooth controls; Exc condensation remains a **w=4** claim.
- **Annealed κ₄ ↛ fibre Fano** outside true liquid (κ₄≈−1 always; F>1 whenever dens≲4).
  Drop as a proof step.
- Nearest-neighbor `g2>0` everywhere ⇒ do **not** upgrade “sub-Poisson” to lattice DPP.

Ontology unchanged: literal object = `G(z)`; proof object = L4/sheaf; C1 [OPEN].

## 6. w=4 follow-up — Exc = forced-pair locus (2026-07-24)

`syndrome_gas_w4_exc_probe.md`: at census weight, Exc primes show `N̄=2` with
nonzero collisions; matched Ctrl are injective (`N̄=1`, zero collisions). Supports
Exc as the gas’s **collision locus** (Target-C dichotomy); rejects macroscopic BEC
wording. 2657 remains the off-pattern injective Exc.
