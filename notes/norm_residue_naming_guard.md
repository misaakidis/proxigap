# "Norm residue": not C1, and do not adopt the phrase (naming guard)

*2026-07-22, machine-algebra thread, answering the user's question: "shall we adopt norm
residue that was proven — is it the arithmetic self-averaging conjecture?" Three distinct
objects hide under the phrase; keeping them separate is exactly the corpus's tag
discipline. Recommendation at the end is a CANDIDATE amendment for
paper_terminology_policy.md — for the user/orchestrator to ratify, not enacted here.*

## The three objects

1. **The Norm Residue Isomorphism Theorem** (the proven Bloch–Kato conjecture): the norm
   residue map from Milnor K-theory to Galois cohomology, K^M_n(k)/ℓ → H^n(Gal_k, μ_ℓ^⊗n),
   is an isomorphism. Proven by Voevodsky–Rost (Voevodsky, Annals 174, 2011, with Weibel's
   patch; Milnor case ℓ=2 in 2003; Merkurjev–Suslin n=2 in 1982). [VERIFIED lit, standard
   history — stated from knowledge, not re-fetched this session.] This is motivic/Galois
   cohomology of fields. **It has NO bridge to our statistics-over-the-prime-ensemble
   claims.** The overlap with our work is two WORDS — "norm" (our fold = field norm) and
   "residue" (our residue degree f) — i.e. the same pun class as the retired "cyclotomic
   rigidity" (Mochizuki/anabelian collision, paper_terminology_policy.md). [PUN GUARD /
   NO-BRIDGE]

2. **Our norm rigidity theorem** [THM, proven, already adopted]: each decimation step
   (fold μ_m → μ_{m/2} = the field norm map, G4) contributes a full factor log p; gives
   char-0 rigidity past Johnson inside the prize box.

3. **Our delineation theorem** [THM, proven, already adopted — the spine candidate]: the
   "missing log n" = the residue degree f = ord_n(p); f = 1 ⟺ n | p−1 ⟺ complete
   splitting ⟺ FFT-friendly. (f is literally the residue degree of p in Q(ζ_n)/Q — the
   order of Frobenius at p.)

The phrase "norm residue" reads as a portmanteau of (2) + (3) — two SEPARATE proven
theorems of ours, both already in the paper's core. Fusing their names manufactures a
collision with (1) for free. Nothing to adopt: (2) and (3) are in; (1) is unrelated.

## Relation to C1 (arithmetic self-averaging)

None of (1)–(3) is C1, and none of them proves it.

- (2) and (3) are **per-prime, worst-case theorems**: they hold for every admissible
  prime individually.
- **C1 is the cross-prime statistical layer above them** [CONJECTURE, amended]: over the
  prime ensemble, quenched = annealed up to poly(n), primes interchangeable up to the
  classified sparse family of exceptional primes with bounded effect ("no glass phase").
- Adopting proven per-prime theorems does not discharge the ensemble conjecture; and C1
  is not an input to (2)/(3). The tags stay as they are: (2),(3) [THM]; C1 [CONJECTURE].

The one honestly adjacent PROVEN tool for C1's annealed layer is Dirichlet/Chebotarev
equidistribution of Frobenius: it gives the ensemble's marginal distribution of f. For
n = 2^k it says the FFT-friendly class is THIN — density of {p : f(p) = 1} = 1/φ(2^k) =
2^{-(k-1)} [EXACT, standard Dirichlet]. That grounds "the deployed primes are drawn from
a sparse Chebotarev class" (one grounded sentence, if wanted), but it says NOTHING about
worst-case list sizes — it is far weaker than C1 and is evidence-adjacent machinery, not
a proof route.

## Recommendation (candidate Amendment 7, user to ratify)

Never use the phrase "norm residue" in the paper or notes-canon. It collides with the
Norm Residue Isomorphism Theorem — a canonical, heavily loaded term in arithmetic — the
same failure mode that retired "cyclotomic rigidity". Keep the two canon terms separate:
**norm rigidity theorem** (the fold/decimation result) and **residue degree f** (the
delineation quantity). If a session note ever claims a proven result under the name
"norm residue", re-derive which of (1)/(2)/(3) it actually is before citing it.
