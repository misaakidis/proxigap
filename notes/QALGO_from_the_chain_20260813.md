# COULD THE CHAIN BECOME A QUANTUM ALGORITHM?
**2026-08-13.** Question: do the lemmas, identities, and geometries of the
elementary chain *specify* a new quantum algorithm, or only rename Grover/Shor?
Not a STARK break (`CRYPTO_QUANTUM_mixed`). This is the dual: take the
mathematics as a *spec*, and see what BQP object it is.

Short answer: **one identification, one modest query algorithm, one obstruction,
and several dead HSP rhymes.** The identification is the load-bearing one:
Proposition G is the Cooley–Tukey butterfly. It explains Shor’s QFT in our
language; it does not give a faster QFT. The obstruction is equally load-bearing:
the prize equations live in `𝔽_p`, the QFT lives in `ℂ`, and vanishing of one
is not vanishing of the other.

---

## 0. What a “new algorithm from the chain” would have to be

The chain consumes an explicit set `A ⊂ μ_n` or an explicit polynomial `P`, and
outputs a trichotomy (even / unpaired / mixed) plus inherited gaps. Classically
this is `O(n)` plus `O(h)` power sums. A quantum algorithm that uses the chain
must change the *input model* (oracle or state instead of a list) or the
*problem* (property testing, counting, hidden structure). Grover on `C(n,j)`
does not use the geometry. HSP on a public linear map does not either
(`quantum_Ew_attack_probe`).

---

## 1. Identification: Proposition G is a QFT butterfly  **[ELEM, not new BQP]**

Radix-2 Cooley–Tukey splits a DFT of length `n=2^b` into even and odd
frequencies:

```text
    Â(2k)   from   (f₀ + f_{n/2})ˆ ,
    Â(2k+1) from   (f₀ − f_{n/2})ˆ  (twiddle).
```

Proposition G is the same split on locators:

```text
    P(x)P(−x) = (±) G(x²),     p_k(G) = p_{2k}(A).
```

Even moments of `A` are all moments of the squared support — the even-frequency
half of the DFT, pushed along Kummer `x ↦ x²`. The even branch `G(y)=K(y²)` is
the case `f₀=f_{n/2}` (period `n/2`), i.e. the recursive call of Games-Chan /
of QFT on a half-size register. The unpaired branch is the twiddle branch
(`L≠R`). Mixed is a superposition of both butterflies on different coordinates.

**What this is.** A dictionary: the elementary chain *is* the control flow of
the radix-2 QFT, written in locators. Shor’s circuit already implements it.
**What this is not.** A faster QFT, a new period-finding trick, or a way to
test `Φ_h=0` over `𝔽_p` by running QFT. Same transform as `can_we_do_shor.md`;
same caveat: having the butterfly is not the speedup.

Lemma O (odd moments vanish ⇒ even polynomial) is the statement that a state
supported on odd frequencies under the involution `x↦−x` cannot be unpaired.
In the QFT circuit that is: if all odd bins are empty, the high bit of the
frequency register is `0`, i.e. the function was even. Again a name for a
butterfly identity.

---

## 2. Obstruction: `𝔽_p`-moments are not complex DFT bins  **[structural]**

`p_k(A)=∑_{α∈A} α^k ∈ 𝔽_p`. Quantum QFT on `ℤ/n` measures
`∑_{a∈A} e^{2πi ak/n} ∈ ℂ`. These agree only after embedding `μ_n ⊂ 𝔽_p` into
`ℂ`, and **`p_k=0` in `𝔽_p` does not imply the complex bin is zero** (a
multiple of `p` in the cyclotomic integers can be a nonzero complex number).
Conversely, Theorem A / Lam–Leung is exactly vanishing of *complex* / char-0
power sums, and that kernel is the crystal.

So:

- QFT`|A⟩` tests the **char-0** kernel. Measurement statistics supported on
  the annihilator of `μ_M` ⇔ `A` is a union of `μ_M`-cosets (up to sampling).
  That is a quantum tester for Theorem A, in the oracle/state model.
- It does **not** test the prize kernel `Φ_h=0` over `𝔽_p`. Residual locators
  at small `p` are exactly the configurations whose `𝔽_p`-moments vanish while
  the char-0 moments do not. QFT would *reject* them as non-crystal, which is
  correct in `ℂ` and the wrong question in `𝔽_p`.

This is why Shor does not solve S-B″, and why a “quantum Theorem A” is not a
quantum prize proof.

---

## 3. Algorithm that *does* use the chain: occupancy profile in the oracle model

**Problem `KUMMER-PROFILE`.** Oracle `O_f : |x⟩|b⟩ ↦ |x⟩|b ⊕ 1_A(x)⟩` for
unknown `A ⊂ ℤ/n`, `n=2^b`. Output, for each level `r=1,…,b`, the U′ type
of the fold by `s=n/2^r`: **even** / **unpaired** / **mixed**, and estimates
of unpaired size and chord count.

**Classical:** `Θ(n)` queries (read `1_A`).

**Quantum, using the trichotomy as spec.** At level `r` let

```text
    g_r(x) = 1_A(x) ∧ 1_A(x+s)     (a pair / chord at this 2-level),
    h_r(x) = 1_A(x) ⊕ 1_A(x+s)     (unpaired).
```

Each is an `O(1)`-query reduction of `O_f`. Brassard–Høyer–Tapp quantum
counting estimates `wt(g_r)` and `wt(h_r)` to relative error `ε` in
`Õ(√n / ε)` queries. Classify:

| `wt(h_r)` | `wt(g_r)` | U′ branch |
|---|---|---|
| `=0` | `>0` | even (E) — recurse on a transversal (Games-Chan left half) |
| `>0` | `=0` | unpaired (U) — Prop G: the image under `×2` is the next instance |
| `>0` | `>0` | mixed (M) — split `D` from `g_r`, leftover `C` from `h_r`, recurse on `C` |

`b=log n` levels: **`Õ(√n log n)` queries** for a constant-error profile.
Testing only “is level 1 unpaired?” is OR on `n/2` bits: `Θ(√n)` quantum vs
`Θ(n)` classical (tight).

This is not a new primitive. It is the elementary chain run as control flow
on quantum counting. It *does* use U′, mixed, and Proposition G, which
unstructured Grover on `C(n,j)` does not. It does not decide `Φ_h=0` over
`𝔽_p` (§2).

**Deutsch–Jozsa special case.** “Is `A` even at level 1?” is “is
`1_A(x) ⊕ 1_A(x+n/2)` identically zero?” — DJ / exact period-`n/2` test,
one query if promised even-or-far, Grover if not promised.

---

## 4. Promise problems the geometry *names*, and whether they are in BQP

| promise | classical | quantum | uses our lemmas? |
|---|---|---|---|
| **CRYSTAL** (`A` is a `μ_M`-union) | check constancy on cosets, `O(n)` | QFT sampler, oracle model, char-0 only (§2) | Theorem A |
| **KUMMER-PROFILE** | `Θ(n)` | `Õ(√n log n)` counting (§3) | U′, G |
| **HANKEL-01** (truncated moment Hankel rank `≤2`, support 0-1 on `μ_n`, size `≥h+1`) | Padé + test `x^n−1`; strip is the open cell | no extra samples; Prony still wants `∼2s` moments | one-chord |
| **ODD-FLAT** (unpaired, odd `p_1,…,p_{2m−1}=0`, `2m−1≥s`) | empty by Lemma O | nothing to find | Lemma O |
| **JET-HSP** (hidden shift on `J_h=1+t𝔽[t]/(t^{h+1})`) | — | `log: J_h ≅ 𝔾_a^h` (`p>h`), so **abelian HSP**; QFT on `𝔽_p^h`, not a new group | jet of `UNIFICATION` |
| **MIXED-KERNEL** (exists mixed `P` with gap `h` over `𝔽_p`) | NP; prize-scale open | QMA; no BQP algorithm from the chain | the last line |

HANKEL-01 is the one-chord strip as a computational problem. Quantum linear
algebra on an `h×h` Hankel (`h∼2^{12}`) is classically trivial. The hardness
is the 0-1 / cyclotomic-divisor constraint, which is not an HSP.

JET-HSP looks exotic and dies: the truncated logarithm is a group isomorphism
onto additive space, so Simon/QFT apply and do not see `μ_n`.

---

## 5. What does not become an algorithm

- **Partial `μ_4` invariance as HSP.** Mixed is not `f(x+n/4)=f(x)` everywhere.
  Noisy HSP does not, on present evidence, recover a large leftover `C`.
- **Dihedral / Kuperberg.** Mirror, not half-turn; no hidden reflection.
- **DQI.** Unique-decoding promise; strip is past unique decoding.
- **Quantum Prony.** Truncation is the definition of the strip; superposition
  does not unique-continue a short Hankel.
- **Gauss sums in BQP.** Estimates `|G(t)|`; large values are crystal modes,
  already public.
- **QAOA / heuristic search on mixed.** Not an algorithm.

---

## 6. If one were to write an algorithm paper from this

The only claim that is both true and uses the chain is:

> **Theorem (query).** In the oracle model for `1_A` on `ℤ/2^b`, the Kummer
> occupancy profile (U′ type and sizes at each fold level) can be estimated
> to constant error with `Õ(√n log n)` quantum queries, by quantum counting
> on the pair/unpaired indicators of Proposition U′ and recursion along
> Proposition G. Classically `Θ(n)` queries are necessary in the worst case.

Plus the dictionary: the same recursion is Cooley–Tukey, and QFT tests the
char-0 crystal, not `Φ_h` over `𝔽_p`.

That is a property-testing / query-complexity note, not a cryptanalytic one
and not a prize proof. It does not put MIXED-KERNEL or HANKEL-01 in BQP.

---

## 7. Verdict

The geometries are the radix-2 tower and a truncated catalecticant. The first
already *is* the QFT circuit; making it a quantum algorithm is running Shor’s
subroutine on a public indicator. The second is underdetermined Prony; quantum
does not add moments. The only new *problem* the chain specifies that quantum
actually improves is KUMMER-PROFILE in the oracle model (square-root queries).
The prize kernel stays a counting question over `𝔽_p`, outside that model.

---

## 8. Addendum: “what about SPV?”

The string `SPV` is not a named object in the corpus. Three nearby readings
actually touch the chain. None of them is a new BQP primitive from the lemmas.

### 8.1 SVP (shortest vector; one-letter transposition)

Residual locators are `{0,1}`-vectors in the q-ary lattice

```text
    Λ^⊥(H) = { x ∈ ℤ^n : Hx ≡ 0 (mod p) },
```

`H` the `h × n` Vandermonde on `μ_n`. That is a structured SIS / shortest-codeword
instance, not unique-SVP.

| SVP ingredient | here |
|---|---|
| unique shortest vector | **false** — the crystal is a whole sublattice of shorts (Theorem A) |
| Regev: DHSP → unique-SVP | no hidden reflection (`CRYPTO_QUANTUM` §2.3) |
| quantum sieving / Grover-enumeration | unstructured √-speedup on `C(n,j)`; mixed is a *search restriction*, not a reduction |
| DRT / QDP (Debris–Remaud–Tillich; Chailloux–Tillich) | shortest codeword in a *random* code, or QDP with a noise superposition |
| JSW+24 / CT25 on RS | Regev + BM/KV decoder ⇒ surjective dual-RS decoding, OPI, RS-`ISIS_∞` |

The last line is the only SVP-adjacent quantum algorithm that *uses RS structure*.
It still misses the Boolean kernel:

- OPI / surjective dual-RS asks for *some* close dual word to a target in `𝔽_p^n`
  (rate-distortion). The prize asks for `{0,1}`-words in a *fixed* fibre `Φ_h=0`.
- Unique-decoding / injective BM is the decoder those reductions consume. The
  strip has `|C|≥h+1`, past designed distance.
- Output is an `𝔽_p`-vector, not a cyclotomic divisor. Forcing 0-1 coordinates
  after the fact is the same HANKEL-01 cell, classically open.

So: the mixed cell *is* a named SVP/SIS stratum, and the crystal *is* the known
short sublattice. That is a classical description of the lattice. It does not
give a quantum SVP algorithm, and existing quantum RS-SVP (DQI/QDP/OPI) still
does not sample the 0-1 fibre.

### 8.2 Simon’s problem (variant)

U′ at one fold *is* Simon on `ℤ/2` with hidden shift `s=n/2^r`:

- even (`L=R`) = Simon’s 2-to-1 promise, period `s`;
- unpaired (`g_r≡0`) = injective, no hidden `s`;
- mixed = the promise **fails** (period on `B`, not on `C`).

Simon's exponential query gap needs the global 2-to-1 promise. Mixed is exactly
the case where that promise is false. What remains is KUMMER-PROFILE: quantum
counting, `Õ(√n)` per level, not Simon. The chain uses Simon as a *classifier*,
not as a period-finder that outputs a residual locator.

### 8.3 Simplified Payment Verification (light client)

Ethereum reading: succinct verification / DAS / light clients
(`ethereum_crystal_spec`). The chain does not specify a new SPV protocol.

- IOP soundness is a count `ε_mca`; a quantum verifier does not change it.
- Shell (Merkle, FS) is already Grover-priced (`pq_security_lens`).
- Diamantane-as-DAS was already the light-client primitive; mixed/Hankel is a
  kernel description, not a reconstruction algorithm (BM still fails on the
  strip, which is the opposite of a new light-client decoder).

A STARK *is* an SPV-class object (succinct integrity). The lemmas refine who
the cheating prover is, classically. They do not yield a quantum light client
and do not yield a quantum break of one.
