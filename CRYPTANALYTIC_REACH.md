# CRYPTANALYTIC REACH
### Does any of this threaten RSA? No. Here is exactly why, and what it does reach.

**2026-08-18, round 313.** Question: *so the main application is an alternative to Shor's algorithm
for e.g. RSA?*

> ### **No.** Nothing in this campaign factors anything, and the one quantum component we use is a *descendant* of Shor applied to a problem Shor cannot touch — not a replacement for it. The work sits on the **certification** side of lattice cryptography, not the attack side, and its real-world application is FRI soundness, not key recovery.

---

## 1. Why RSA is untouched — four independent reasons

**(a) There is nothing to factor.** RSA's hardness is `N = pq` with `p, q` hidden. Our `p` is
**prime, public, and given**. It is a hypothesis of the problem, not a secret. We never factor it, and
there is no composite anywhere in the chain.

**(b) There is nothing hidden.** Shor works because order-finding in `(ℤ/N)^\times` has a *hidden
period*. Our `α` has **known** order `256`, chosen by construction, and `p ≡ 1 \pmod{256}` means `p`
**splits completely** in `ℤ[ζ_{256}]` — the factorisation of `(p)` into `128` prime ideals is free and
explicit. A quantum period-finder has nothing to bite on: every period in sight is already written
down.

**(c) The direction is inverted.** Every result here proves a region is **empty** — `312-A`: no
ternary vector at `h = 32`; `I1`: `\|ε\|^2 ≥ p^{2/h}`; `312-B`: expected count `(3/4)^{128} =
2^{-53.1}`. Emptiness certificates are what *security proofs* consume. Breaking RSA requires
producing an object, and we have spent the campaign proving objects do not exist.

**(d) The levers need a number field, and RSA has none.** T1 (norm window), T2 (the fold), T3
(log-unit CVP), T4 (flatness) all require a Galois tower, a unit group and `d` complex embeddings.
`ℤ/N` has none of these.

---

## 2. Where Shor actually appears in our chain — and it is the opposite relationship

Algorithm P (R308) *uses* a quantum algorithm. Its lineage:

```
Shor 1994            period finding in Z, Z/N        -> factoring, discrete log
   |
Hallgren, EHKS 2014  hidden subgroup over R^r        -> unit group of a number field
   |
Biasse-Song 2016     quantum poly-time PIP + class group, arbitrary degree
   |
CDPR 2016            generator -> SHORT generator in prime-power cyclotomics
   |                 => quantum 2^~O(sqrt d) approx-SVP for PRINCIPAL ideals
   |
Algorithm P (R308)   the seam's low band is a Short-PIP; Lemma P makes the answer
                     unique up to the 2h torsion units (Amoroso-Dvornicich, 29% margin)
```

So the honest statement is: **we are a consumer of the Shor family, not a competitor to it.** And the
problem we consume it for — Short-PIP in a degree-128 cyclotomic — is one Shor's own algorithm cannot
address at all. Withdrawing the earlier "no quantum algorithm" claim (R307-F, corrected in R308) was
about *this*, not about factoring.

*Citations flagged, unverified this round: Shor; Eisenträger–Hallgren–Kitaev–Song; Biasse–Song;
Cramer–Ducas–Peikert–Regev; Amoroso–Dvornicich.*

---

## 3. The nearest factoring-adjacent things, and why each stops short

Worth naming, because each looks like a connection until you check it.

| adjacency | the resemblance | why it stops |
|---|---|---|
| **Coppersmith** (LLL small-root attacks on RSA) | a genuine *classical lattice* attack on RSA | its lattice is a coefficient lattice for polynomial roots — no field, no units, no tower. T1–T4 are all vacuous on it |
| **NFS uses number fields** — it is called the *Number Field* Sieve | relation collection = find `a-bα` with **small norm**, which is literally T1's quantity | NFS wants norms that are **smooth**, not small, in degree `5`–`6` with `2` unknowns. Our AM–GM defect over `128` embeddings has no meaning there |
| **NFS uses lattice sieving** | shared vocabulary | 2-dimensional sieving regions; nothing our levers act on |
| **SNFS and `Φ_n(b)`** | our universal prime `65537 = Φ_{32}(2) = F_4` is exactly the Cunningham shape SNFS exploits | SNFS has exploited `N = \prod_d Φ_d(b)` since 1988. We add nothing to it |
| **288-A: one ternary vector serves ≤ one admissible prime** | reads like a relation-counting statement | it is an injectivity *bound*, not a sieve. It rules relations out; NFS needs them produced |

---

## 4. What the reach actually is

### 4.1 The real application: FRI soundness (this is the point of the prize)

The Ethereum Foundation Proximity Prize is not a cryptanalysis bounty. Proximity gaps control the
**soundness error of FRI**, which controls how many query rounds a STARK verifier must run. Proving
the gap at `δ^* = 126/256` (list) and `125/256` (MCA) tightens the soundness bound, which directly
reduces **proof size and verifier cost** for every STARK deployment. The output is a theorem that
makes existing systems provably cheaper — the defensive side, not the offensive one.

### 4.2 Certification, not attack

`312-D` is the campaign's most transferable cryptographic statement, and it is about *proving*
hardness rather than breaking it:

> for a certificate of **emptiness**, lattice geometry beats alphabet enumeration by `≈2^{30}` —
> and Algorithm S, though `2^{30}` dearer, is **arithmetic-only**: no floating point, no
> basis-quality assumption, every step an integer addition and a comparison.

That distinction matters for exactly one audience: anyone who needs a *machine-checkable* proof that
a lattice region is empty. Parameter justification, formal verification of a security claim, a
Lean-checkable bound — not key recovery.

### 4.3 The one genuinely offensive idea — **now tested, and refuted**

> **UPDATE (QUANTUM_ALGOS round 1, 2026-08-18).** `LATTICE_CHALLENGE_ATTEMPT.md` §A2 was run on real
> Ideal Lattice Challenge instances. Scoring by `Δ` **loses 6/6** to scoring by length, and
> `corr(Δ, \log\|v\|) = +0.011` — `Δ` is scale-invariant and cannot order candidates by length.
> Retracted as a search/pruning score; the *distinguisher* use below is a different claim and remains
> untested. See [`QUANTUM_ALGOS.md`](QUANTUM_ALGOS.md) §3.2 and
> [`IDEAL_LATTICE_CHALLENGE.md`](IDEAL_LATTICE_CHALLENGE.md) §6.


**T4 — score by flatness, not length.** An honest Gaussian LWE error is flat in the canonical
embedding (AM–GM defect at its random value, `\tfrac d2\log_2 e^γ`, measured `51.9` against a
predicted `53.3` at `d = 128`); a reduction artefact is not. One FFT per candidate turns that into a
distinguisher and a pruning score for **ring**-LWE / NTRU. It has never been run on any instance but
our own. `LATTICE_CHALLENGE_ATTEMPT.md` §A2 is the experiment that would confirm or kill it.

Even if T4 works, it is a **constant-factor** improvement to a scoring function. It does not change
an exponent, and it applies only to ring instances. Plain LWE, plain SIS, RSA and ECC are all
untouched.

### 4.4 Parameter hygiene

`T5`: ternary-secret SIS over `ℤ_q^h` has solutions in expectation iff `\log_2 q < h\log_2 3 =
1.585\,h`. The prize sits at `\log_2 q = 2h`, `26\%` above the line, giving `0.415\,h = 53.1` bits of
margin at `h = 128`. Elementary pigeonhole, but the **ratio** `\log_2 q/h` is a one-glance check
worth having in a parameter table.

---

## 5. The honest one-line summary

| claim | true? |
|---|---|
| an alternative to Shor | **no** — we *use* a Shor descendant (Biasse–Song) on a problem Shor cannot solve |
| a threat to RSA | **no** — no composite, no hidden order, wrong direction, no number field on RSA's side |
| a threat to ECC | **no** |
| a threat to plain LWE / plain SIS | **no** — every lever needs a ring |
| a threat to ring-LWE / NTRU | **not today.** One untested scoring idea (T4), worth a constant at best |
| a certification technique for structured lattices | **yes** — and arithmetic-only, which is its actual value |
| an improvement to STARK/FRI soundness | **that is the whole point of the prize** |

---

## Fences

- The lineage in §2 is stated from memory; none of the five citations was re-checked this round.
- §4.3's flatness distinguisher is a **proposal**, measured only on our own instance (R310). No
  external instance has been tested.
- §4.1 states the prize's purpose as the campaign has understood it from `LANDING.md`; the
  quantitative claim that a proof reduces verifier cost is the standard FRI-soundness argument and
  is **not** re-derived here.
- Nothing in this document is new mathematics. It is a positioning statement, written because
  "what does this break?" is a question that will recur and deserves a filed answer.

**The prize is not proved.** And when it is, nothing will be broken by it — that is not what it is for.
