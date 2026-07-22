# In-network combining is native network coding — made rigorous

*2026-07-22, research agent. Tag: **grounding**. Makes rigorous the IN-NETWORK COMBINING
claim of `crystalware_transfer.md` §3 ("syndromes are linear, so the network can combine
packets it doesn't understand — network coding natively"). Foundations verified at source;
the headroom tradeoff is computed (`experiments/network_coding_headroom.py`); the pollution
verdict is pinned to the exact object that is homomorphic and the exact object that is not.
Sequel to `crystalware_transfer.md`; companion to `it_lens_for_fri_starks.md` and
`FRI_TRANSFER.md`. Canon terms per `paper_terminology_policy.md`.*

---

## 0. VERDICT — read this first

**The claim is correct, and sharper than stated, with one honest limit that §3 did not
name.**

1. **The combining primitive is exact and free.** `E_w` (the syndrome / partial-DFT map
   `v ↦ (S_1,…,S_{2w})`, `S_s = Σ_i v_i ω^{is}`) is **`F_p`-linear**, so `E_w(a v + b v') =
   a E_w(v) + b E_w(v')` — *sum of syndromes is the syndrome of the sum*, to the last bit
   (verified exactly over 200 random trials, `network_coding_headroom.py` (A)). A packet's
   syndrome is a field vector; an intermediate node combines packets it cannot read by
   combining these vectors. This is **random linear network coding (RLNC) verbatim**, with
   the syndrome coordinates as the coded symbols.

2. **The honest limit §3 omitted — combining SPENDS melting-curve headroom.** The
   combination of `k` packets is a linear map on the 2w syndrome coordinates (free at any
   depth: regime 1, the pure erasure-code use). But if the combined packet must itself
   remain a **decodable Diamantane packet** (regime 2 — recover a *sparse* support), the
   combined support is the union `∪ M_j`, of weight up to `kw`, and Berlekamp–Massey
   decodes `≤ w` locations from `2w` power sums. So with a fixed window budget `W`:

   > **`k_max = ⌊W / w⌋`** — combining `k` disjoint weight-`w` packets multiplies effective
   > weight by `k`; decodability holds iff `k·w ≤ W`.

   Measured (`network_coding_headroom.py` (B), `W=64`, `w=8`): a **sharp cliff** — 100%
   decode at `k=8` (union weight 63.6/64), **0% at `k=9`** (union 71.5 > 64). Combining is
   free as linear algebra on syndromes; it costs headroom *linearly* only when the
   combination must stay sparse-decodable. This is the genuine departure from ideal RLNC
   (dimension-preserving on full symbols): our symbols are *sparse-coded*, so the syndrome
   survives combining but its **decodability** degrades as `1/k`.

3. **Pollution verdict — the syndrome IS a homomorphic MAC; the Merkle casing is NOT.**
   Pollution attacks are *the* classic network-coding problem; the defenses (homomorphic
   hashing KFM'04, subspace signatures BFKW PKC'09, homomorphic MACs Agrawal–Boneh'09) all
   *construct* a keyed authenticator valid on the whole legitimate subspace. **Our syndrome
   is that authenticator, for free and keyless:** a forwarded combination whose syndrome
   `≠ Σ_j γ_j S^{(j)}` is caught by one field-vector equality — the linear-relation
   integrity that BFKW needed cryptography for is built into the packet. **But the Merkle
   root is not homomorphic** (`MerkleRoot(af+bg)` is unrelated to the roots of `f,g`; SHA-256
   is collision-resistant, not linear). So **re-certification is forced at exactly one
   place: the commitment boundary.** Combining is free within the algebra (syndrome,
   RS-evaluation, low-degree — all `F_p`-linear) and forced-recompute at the hash boundary
   (a fresh Merkle tree over the combined codeword). The one reprieve: under **batching**,
   CA/MCA gives *one* low-degree certificate for the random combination that certifies every
   component (§3), so re-proof is forced only when a node must emit a new *self-standing*
   committed packet, not when the check is the batched-proximity test itself.

4. **FRIDA/PeerDAS alignment — our §3 "DAS as distributed erasure code" IS FRIDA.** FRI-based
   DAS is a published, named object: **FRIDA** (Hall-Andersen–Simkin–Wagner, CRYPTO 2024,
   ePrint 2024/248). PeerDAS (EIP-7594, deployed on Ethereum) is the KZG-anchored 1D-RS
   design; FRIDA / FRIVail are the FRI / FRI-Binius transparent alternatives. Crystalline =
   a FRI prover on `μ_n`, so the swarm-holds-samples / reconstruction-is-decoding sentence of
   §3 is the FRIDA construction exactly. **What our corpus adds:** FRIDA (2024/248) is
   analyzed at the *unique-decoding* radius; ePrint **2026/1055** ("Extending FRIDA Beyond
   Unique Decoding for Free") pushes it to *list decoding* under **MCA** — and worst-case
   list size on `μ_n` past Johnson (`Λ_max`, arithmetic self-averaging) is precisely the
   quantity that extension consumes. Our Λ_max results are the DAS-past-Johnson input.

**Theorem-grade:** items 1, the `k_max=⌊W/w⌋` law, syndrome-as-homomorphic-MAC, batched-FRI
= in-network combining with CA/MCA soundness. **Design:** identifying the stack with
FRIDA/PeerDAS; the transparent-pollution-proof framing; regeneration at the Merkle boundary.
**Breaks / honest limits:** combining spends headroom `1/k` in regime 2; Merkle casing forces
re-certification; the syndrome MAC authenticates only the *relation*, not binding to a
committed object; chosen-coefficient adversaries can force cancellation; DAS soundness past
Johnson inherits the whole `Λ_max` open problem.

---

## 1. Foundations, verified at source

Linear network coding is a settled theory; the crystalware claim rides on three theorems and
one rateless cousin.

- **Max-flow/min-cut for multicast (coding beats routing).** Ahlswede, Cai, Li, Yeung,
  *Network Information Flow*, IEEE Trans. IT **46**(4):1204–1216, 2000. A single source
  multicasting to a set of sinks can achieve rate = `min_t maxflow(s→t)` **simultaneously to
  all sinks**, and in general *only* by coding at intermediate nodes — treating the message
  as a routable/replicable fluid is strictly suboptimal (the butterfly network). This is the
  theorem that makes "intermediate nodes combine" not just allowed but necessary.
  [VERIFIED at source]

- **Linear codes suffice.** S.-Y. R. Li, R. W. Yeung, N. Cai, *Linear Network Coding*, IEEE
  Trans. IT **49**(2):371–381, 2003. For single-source multicast the multicast capacity is
  achieved by **linear** codes over a sufficiently large finite field — each node's output is
  an `F_q`-linear combination of its inputs. (Koetter–Médard, *An Algebraic Approach to
  Network Coding*, IEEE/ACM ToN 11(5):782–795, 2003, gives the algebraic/generic-linear
  framework.) [VERIFIED at source]

- **Random linear network coding (RLNC).** T. Ho, M. Médard, R. Koetter, D. R. Karger,
  M. Effros, J. Shi, B. Leong, *A Random Linear Network Coding Approach to Multicast*, IEEE
  Trans. IT **52**(10):4413–4430, 2006 (IT/ComSoc Joint Paper Award). Each node picks its
  linear coefficients **independently and uniformly at random** over `F_q`; the receiver
  inverts the aggregate transfer matrix. Multicast capacity is achieved with probability
  `≥ (1 − d/q)^η` (`d` receivers, `η` coding edges) — decoding succeeds w.h.p. for large
  field, no coordination. This is the decentralized form the swarm actually uses. [VERIFIED
  at source: theorem/award; exact `(1−d/q)^η` constant RECALLED, standard.]

- **The rateless cousin — fountain/raptor codes.** M. Luby, *LT Codes*, FOCS 2002 (rateless:
  a `k`-symbol source generates unboundedly many coded symbols, any `≈k(1+ε)` recover it,
  `O(k log k)` work). A. Shokrollahi, *Raptor Codes*, IEEE Trans. IT **52**(6):2551–2567,
  2006 (linear-time encode/decode, vanishing overhead). Fountain codes are the endpoint of
  the same idea: coded symbols are random `F_2`-combinations of source symbols; the code is
  the erasure code the *network* forms, not one the source fixes. This is the exact template
  for "the swarm collectively holds what no node holds." [VERIFIED at source: existence,
  authorship, rateless property; degree-distribution detail RECALLED.]

**The one structural fact carried into §2.** In all four, the coded object lives in the
**row space** (a linear subspace) of the source symbols, and a receiver decodes by linear
algebra. Everything crystalware needs is that its packets already live in such a subspace —
which they do, because `E_w` is linear.

---

## 2. The claim made precise

### (a) `E_w` is linear; the combined object is a multiset sum; headroom is spent

**What `E_w` is.** From `rust/diamantane/src/compress.rs`, the syndrome of a support `M ⊂ μ_n`
is `E_w(M) = (S_1,…,S_{2w})`, `S_s = Σ_{i∈M} (ω^i)^s`. Read as a map on the indicator/weight
vector `v ∈ F_p^n`, this is

```
    E_w : F_p^n → F_p^{2w},   (E_w v)_s = Σ_{i} v_i ω^{is}   =   (V v)_s ,
```

a **partial Vandermonde / partial DFT** `V` with `V_{s,i} = ω^{is}`, `s=1..2w`. It is
manifestly `F_p`-linear. Hence

> **`E_w(a v + b v') = a E_w(v) + b E_w(v')`** — sum of syndromes = syndrome of sum.
> (Verified exact, `network_coding_headroom.py` (A): 200 random trials, zero mismatch.)

**What the combined object MEANS.** A packet is the `0/1` indicator of a set `M_j`. The sum
of two indicators is a `{0,1,2}`-valued vector — the **multiset sum** `M ⊎ M'`. A random
linear combination `Σ_j γ_j 1_{M_j}` (RLNC over `F_p`) is the `F_p`-weighted vector supported
on `∪_j M_j`, with value at `i` equal to `Σ_{j : i∈M_j} γ_j`.

**When `w`-sparsity survives, and when it breaks.** Two failure modes, cleanly separated:

- *Support growth (the melting-curve cost).* `supp(Σ γ_j 1_{M_j}) = ∪_j M_j` has weight up to
  `Σ|M_j| = kw`, with equality iff the supports are disjoint. Diamantane sends `2w` power
  sums, and Berlekamp–Massey pins down at most `w` distinct locations from them. So the
  combination is **sparse-decodable iff `|∪ M_j| ≤ W`** (window budget `W` = half the syndrome
  length). This is the melting-curve budget of `crystalware_transfer.md`, spent by combining.

- *Cancellation (measure-zero for honest RLNC, adversarial otherwise).* A shared position `i`
  drops out iff its combined value `Σ_{j∋i} γ_j = 0` in `F_p` — probability `~1/p` per shared
  position for random `γ` (`network_coding_headroom.py` measured **zero** drops across the
  sweep; forced example in (C'): coeffs `a, −a` on a shared site silently erase it,
  probability `2^{-30}` at BabyBear). Honest RLNC never cancels; a **chosen-coefficient
  Byzantine node can** — relevant to §3.

**The tradeoff, quantified.** Fixed window `W`, packet weight `w`:

| combining degree `k` | mean `|∪ M_j|` | decode success | note |
|---|---|---|---|
| 8 | 63.6 / 64 | **100%** | at budget |
| 9 | 71.5 / 64 | **0%** | over budget — sharp cliff |

`W=64, w=8` → `k_max = ⌊W/w⌋ = 8`, confirmed by full encode→combine→decode roundtrip. The
law is exact because BM unique decoding is exact:

> **[THM, elementary] Regime 2 (combination must stay sparse-decodable):
> `k_max = ⌊W/w⌋`.** In-network combining of sparse-coded packets multiplies effective weight
> by the combining degree; decodability degrades as `1/k`. Overlap between supports only helps
> (shrinks the union); cancellation is negligible for random coefficients.

**Two regimes, both real.** *Regime 1* (the pure erasure-code / DAS use): treat each syndrome
vector `S^{(j)} ∈ F_p^{2w}` as *the* coded symbol; a receiver collecting `2w` independent
combinations inverts the coefficient matrix and recovers all originals — textbook RLNC,
**dimension-preserving, lossless at any depth**. *Regime 2* (a combination must itself be a
valid sparse Diamantane packet): the `k_max=⌊W/w⌋` law binds. §3's "network is an erasure code"
is regime 1; the honest limit §3 omitted is regime 2. State both; do not conflate them.

### (b) Random linear combining = the FRI batching step, exactly

The batching every FRI/STARK proof already performs: given `m` codewords `f_1,…,f_m` on `μ_n`,
draw `γ_1,…,γ_m` (or powers `γ^{j}`) from the transcript and run **one** proximity test on

```
    f  =  Σ_j γ_j f_j .
```

Crystalline does exactly this — it "emits a Diamantane syndrome per layer" and folds a
`γ`-combination (`rust/crystalline`, `polarization_processing.md` §1: the fold is a
`γ`-oriented projection). **The batching coefficients `γ_j` are the RLNC coefficients; the
batched codeword is the linear combination an intermediate node forms.** So:

> **in-network combining ≡ FRI batching**, and its soundness is **correlated agreement (CA) /
> mutual correlated agreement (MCA)**: if the random combination `f` is `δ`-close to RS, then
> every component `f_j` agrees with an RS codeword on a **common** `(1−δ)n`-point set
> (`map_680.md`/GG25; MCA = the mutual, shared-agreement-set form, `polarization_processing.md`
> §2: the no-cross-talk theorem). [VERIFIED, corpus: `map_680.md`, `it_lens_for_fri_starks.md`]

This is not analogy; ePrint **2026/1055** proves the **batched FRI protocol satisfies the DAS
"opening-consistency" property under MCA** — the in-network-combining operation is literally
the object that turns FRI into a DAS erasure-code commitment. [VERIFIED at source: 2026/1055
abstract]

### (c) DAS as distributed erasure code — this is FRIDA, and PeerDAS is the deployed cousin

`crystalware_transfer.md` §3: "DAS-style distributed reconstruction makes the network itself
an erasure code: the swarm collectively holds what no node holds." Precisely:

- **PeerDAS** (EIP-7594, deployed on Ethereum) — data → **1D Reed–Solomon** extension
  (`≈2×` blow-up), split into cells, **KZG** cell commitments/proofs; nodes custody cell
  subnets; a sampler downloads `~1/8` and checks against the commitment; reconstruction = RS
  decode from any `≥50%` of cells. [VERIFIED at source: EIP-7594 / ethereum.org]
- **FRIDA** (Hall-Andersen–Simkin–Wagner, CRYPTO 2024, ePrint **2024/248**) — *any* IOPP
  meeting a **consistency criterion** becomes an erasure-code commitment, hence a DAS scheme;
  **FRI satisfies it**. The load-bearing property: *if a commitment passes the FRI proximity
  test, every additional position that passes the query phase lies on the closest codeword* —
  a local proximity/list-decoding statement. This is the **transparent (KZG-free)** DAS; it
  beats KZG-based DAS asymptotically and concretely. [VERIFIED at source: 2024/248]
- **Security lineage:** Wagner, *Proving the Security of PeerDAS without the AGM* (ePrint
  2025/1683); FRIVail (FRI-Binius DAS, ePrint 2025/2292). [VERIFIED at source: listings]

**Crystalline is a FRI prover on `μ_n`, so our stack is FRIDA's.** The alignment is exact at
the object level; the value we add is the *arithmetic* one — FRIDA (2024/248) is analyzed at
unique decoding, 2026/1055 extends it to list decoding under MCA, and **worst-case list size
`Λ_max` on smooth `μ_n` past Johnson** (`it_lens_for_fri_starks.md` §2; arithmetic
self-averaging) is exactly the quantity a FRIDA-beyond-unique-decoding accounting spends. Our
`Λ_max = Λ₀`-in-the-covered-strip result is a DAS-past-Johnson input, not a competitor.

---

## 3. What our theorems add: a transparent, pollution-proof network code — up to the Merkle boundary

**The classic problem.** In RLNC a malicious intermediate node mounts a **pollution attack**:
it forwards a vector *outside* the source's row space (injects error), and because the
receiver decodes by inverting the aggregate coefficient matrix, one bad packet corrupts every
downstream decode. The cryptographic fixes all build a **homomorphic authenticator** valid on
the whole legitimate subspace: homomorphic hashing (Krohn–Freedman–Mazières, IEEE S&P 2004),
**subspace signatures** (Boneh–Freeman–Katz–Waters, *Signing a Linear Subspace*, PKC 2009),
homomorphic **MACs** (Agrawal–Boneh, ACNS 2009), secure network coding over the integers
(Gennaro–Katz–Krawczyk–Rabin, PKC 2010). Each needs a key and a setup. [VERIFIED at source:
BFKW PKC'09; KFM S&P'04 listings]

**Which crystalware object is homomorphic — the precise dissection.**

| layer | object | homomorphic? | consequence for combining |
|---|---|---|---|
| algebra | **syndrome `E_w(M)`** (partial DFT) | **YES** — `F_p`-linear | combines for free; **is a keyless homomorphic MAC** |
| algebra | RS evaluation, low-degree property | YES — `F_p`-linear | combines under batching; CA/MCA gives **one** proof for the batch |
| commitment | **Merkle root** (SHA-256 casing) | **NO** — collision-resistant, not linear | **re-commitment forced**: rebuild the tree over the combination |

> **The syndrome IS the pollution defense BFKW had to construct.** Given claimed per-packet
> syndromes `S^{(j)}` and claimed coefficients `γ_j`, anyone checks the forwarded combination's
> syndrome equals `Σ_j γ_j S^{(j)}` — one field-vector equality, **no key, no trusted setup**.
> A polluting node whose vector's syndrome misses this relation is caught. This is the
> transfer note's thesis (§1: integrity travels with the packet, not the pipe) discharged for
> the network-coding integrity problem specifically.

**Where combining forces re-certification — located exactly.** The syndrome authenticates only
the **linear relation** among the claimed objects; it does not by itself bind a packet to a
committed codeword (a node could claim a different, internally consistent `(M_j, S^{(j)})`).
The binding is the **Merkle casing / Crystalline certificate**, and the Merkle root does not
combine: `MerkleRoot(Σ γ_j f_j)` cannot be derived from the `MerkleRoot(f_j)`. Therefore

> **combining is free within the algebra and forced-recompute at the hash boundary.** A node
> that must emit a *new self-standing certified packet* for the combination must (i) rebuild a
> Merkle tree over the combined codeword — `O(n)` hashing — and (ii) if it wants a low-degree
> certificate for *that specific committed object* rather than relying on the batch, re-run
> FRI. This is the transfer note's **regeneration/repeater step** (§2: "recursion re-proves
> and re-condenses") triggered precisely at the Merkle boundary.

**The MCA reprieve (why re-proof is often unnecessary).** If the verification target is the
**batched-proximity check** — one certificate on the random combination, certifying all
components — then CA/MCA (§2b; 2026/1055) means you do **not** re-prove per combination: that
is the entire point of batching, and it is the soundness guarantee generic RLNC lacks. Generic
RLNC needs an *external* homomorphic-signature scheme to authenticate combinations; batched
FRI has an *internal* proximity certificate for the combination, whose soundness is MCA. So:

> **The no-cross-talk / MCA theorem gives combined-packet networks a soundness guarantee
> generic RLNC does not have natively** — the combination carries its own proof-of-membership
> in the code (via batching), where RLNC combinations carry only a keyed subspace signature.
> Re-certification is forced only for the *fresh-commitment* use (a node minting a new
> standalone packet), not for the *batched-check* use.

**One caveat the syndrome MAC does not cover.** Cancellation (§2a): a chosen-coefficient
adversary can drive a shared position's combined value to `0`, silently erasing a location the
syndrome then cannot see. This is measure-zero (`~1/p`) for honest random RLNC but available to
a Byzantine node choosing coefficients. It is detectable only by re-deriving the combined
coefficient from the (homomorphic) per-packet syndromes — i.e. it lives on the same relation
the syndrome MAC checks, so it is caught by the *same* mechanism, provided the per-packet
syndromes are themselves committed. This closes the loop back to the Merkle boundary.

---

## 4. Verdict: theorem / design / breaks, and placement

**Theorem-grade (state as results).**
- `E_w` linear ⇒ sum of syndromes = syndrome of sum; the syndrome is a keyless homomorphic MAC
  authenticating any `F_p`-linear combination [THM, elementary + `network_coding_headroom.py`].
- Regime-1 RLNC on syndrome symbols is lossless and dimension-preserving at any depth [THM,
  standard linear algebra].
- Regime-2 melting-curve headroom law **`k_max = ⌊W/w⌋`** [THM, elementary; BM unique decoding;
  measured cliff].
- In-network combining ≡ FRI batching; soundness is CA/MCA [VERIFIED, corpus + 2026/1055].

**Design (state as framing).**
- Crystalware stack = FRIDA (FRI-based DAS); PeerDAS is the deployed KZG cousin; the swarm =
  the erasure code (§2c).
- The transparent pollution-proof network code (§3): syndrome replaces BFKW's keyed subspace
  signature at the relation layer.
- Regeneration at the Merkle boundary as the repeater step of the transfer note.

**Breaks / honest limits (state plainly).**
- Combining is **not** free in regime 2 — it spends melting-curve headroom `1/k`; deep
  combining is impossible without a fresh, larger-window re-commitment.
- The Merkle casing is not homomorphic — re-certification is forced at the commitment boundary;
  only batching (MCA) avoids per-combination re-proof, and only for the batched-check use.
- The syndrome MAC authenticates the *relation*, not the *binding*; without committed
  per-packet syndromes a Byzantine node can claim a consistent but different decomposition, or
  force cancellation.
- DAS reconstruction soundness past Johnson inherits the entire `Λ_max` open problem
  (`it_lens_for_fri_starks.md` §2): no IT-only argument prices it. No free lunch.

**Placement.** A **sequel note**, grounding `crystalware_transfer.md` §3 the way
`it_lens_for_fri_starks.md` grounds the entropy picture. In the paper's arc it is a **Part-III
application remark** (Crystalline as a transparent DAS erasure-code commitment) plus one honest
paragraph on the combining-degree/decodability tradeoff; it is not a new theorem chapter. The
one genuinely new bridge worth a sentence in the DAS literature: **`Λ_max` on `μ_n` is the
resource FRIDA-beyond-unique-decoding (2026/1055) spends** — our arithmetic result meets their
compiler at the list-decoding radius.

---

## 5. Ledger

| claim | tag |
|---|---|
| `E_w` is `F_p`-linear (partial Vandermonde/DFT); sum of syndromes = syndrome of sum, exact | [THM, elementary + `network_coding_headroom.py` (A)] |
| Combined object = multiset sum / `F_p`-weighted union; sparse-decodable iff `|∪M_j| ≤ W` | [THM, elementary] |
| Headroom law `k_max = ⌊W/w⌋`; sharp cliff k=8→9 at W=64,w=8; cancellation `~1/p` | [THM + measured, `network_coding_headroom.py` (B),(C')] |
| Two regimes: syndrome-symbol RLNC lossless at any depth; sparse-packet combining costs `1/k` | [DERIV] |
| In-network combining ≡ FRI batching; soundness = CA/MCA; batched FRI = DAS-consistency under MCA | [VERIFIED, corpus `map_680.md` + at source: ePrint 2026/1055] |
| Ahlswede–Cai–Li–Yeung 2000 max-flow/min-cut multicast; coding necessary | [VERIFIED at source] |
| Li–Yeung–Cai 2003 linear codes suffice for multicast capacity | [VERIFIED at source] |
| Ho et al. 2006 RLNC achieves capacity w.h.p. over large field | [VERIFIED at source; exact `(1−d/q)^η` RECALLED] |
| Fountain/raptor (Luby LT FOCS'02; Shokrollahi Raptor IT'06) = rateless network erasure code | [VERIFIED at source: existence/property] |
| FRIDA (2024/248) = FRI-based DAS; consistency criterion ⇒ erasure-code commitment; unique-decoding analysis | [VERIFIED at source] |
| Extending FRIDA beyond unique decoding (2026/1055) = list decoding under MCA | [VERIFIED at source] |
| PeerDAS (EIP-7594) = deployed 1D-RS + KZG DAS; our stack is the FRI cousin | [VERIFIED at source] |
| Syndrome IS a keyless homomorphic MAC; Merkle root is NOT homomorphic; re-cert forced at commitment boundary | [DERIV; homomorphic-signature lineage VERIFIED at source: BFKW PKC'09, KFM S&P'04] |
| MCA gives combined packets an internal proximity certificate generic RLNC lacks | [DERIV from CA/MCA] |
| DAS soundness past Johnson inherits `Λ_max` open problem; IT-blind | [VERIFIED, corpus `it_lens_for_fri_starks.md`] |
