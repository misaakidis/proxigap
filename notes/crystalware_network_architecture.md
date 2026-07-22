# Crystalware networks — the internet of certainty machines

*2026-07-22, network-architecture agent. Companion to `crystalware_transfer.md` (the
five-layer transfer theory) and `crystalware_v2.md` (one chemistry, many phases). Answers
"what is the ARCHITECTURE of a network of crystalware machines?" — an OSI-style protocol
stack for certainty, mapped to the real deployed proof-network landscape, verified at
source. Canon terms per `paper_terminology_policy.md` (decimation step / layer / round /
melting curve; NO "rung"). Tags: [VERIFIED source] confirmed this session against the
cited page; [GROUNDED corpus] rests on an in-repo result; [DESIGN] a free engineering
choice the theory permits but does not fix; [OPEN] deferred or unresolved. The
quantitative repeater-placement model is deferred to the metrology agent by agreement and
is NOT computed here (§3).*

---

## 0. HEADLINE — read this first

**The certainty stack in five lines.** A crystalware network is one growing crystal, and
the OSI analogy is forced, not decorative, because *integrity is packet-carried*:

1. **Physical** — any untrusted pipe (gossip, blob, calldata, IPFS, or the 5D-silica time
   channel). The channel need not be trusted; doubt is its noise. **Theory fixes:** the
   pipe carries no security. **Free:** which pipe.
2. **Link** — chemistry compatibility = lattice matching. Same field family ⟹ **epitaxial
   link** (native recursion, cheap); different characteristic ⟹ **grain boundary**
   (transducer-taxed, the staircase theorem forbids a norm map). **Theory fixes:** the link
   *type* from the chemistry. **Free:** which base field to standardize (BabyBear).
3. **Network** — recursion is the repeater: it re-proves, re-condenses, and aggregates N
   packets into one constant-size root certificate (aggregation trees). Syndromes are
   linear ⟹ native linear network coding. **Theory fixes:** repeater = recursion, root is
   O(1). **Free / [OPEN]:** tree shape and repeater placement (deferred to metrology).
4. **Transport** — self-verifying + idempotent ⟹ **at-least-once is not a bug but the
   natural semantics.** Connectionless, unordered, no handshake, no dedup-for-correctness;
   TCP's entire reliability apparatus dissolves EXCEPT congestion control (compute is the
   real scarce resource). "UDP with self-proving payloads."
5. **Application** — DAS (the network as erasure code), rollups (recursion consumers),
   archives (the time channel: receivers who can ask no questions).

**The real-landscape verdict (§2), one table's worth:** every deployed STARK zkVM proves
in a small prime field `F_p` and is **epitaxial to itself** (in-field recursion is cheap)
but **pays a grain-boundary tax at the final mile** — wrapping the `F_p` STARK into a
Groth16/PLONK proof over the pairing curve **BN254**, because BN254 is the *only* curve
with EVM pairing precompiles (EIP-196/197, ~20× cheaper verification) [VERIFIED source].
SP1, RISC Zero, and zkSync's Boojum all pay it. Nebra UPA does **not** cross — it
aggregates Groth16 into Halo2 entirely inside the BN254 pairing world (epitaxial there),
amortizing a tax already paid upstream. Polygon's AggLayer pessimistic proof is generated
**in-chemistry** (SP1/Plonky3, BabyBear) and pays the boundary tax only at the L1 surface.
Aligned Layer's Verification-Layer mode does something categorically different: it verifies
natively and re-encodes the result as a **BLS-signed restaking attestation** — it *leaves
the certainty channel* and substitutes economic security, so it is not a crystal link at
all.

**The one genuinely new contribution (§4):** not the stack (renamed OSI/Shannon), not the
aggregation layers (all deployed). It is the **chemistry-typed link classification as a
predictive design law** — grounded in the staircase theorem, it tells you *a priori* which
inter-prover link is free and which pays the transducer tax, and it identifies the
grain boundary as the attack locus (bridges), turning "minimize cross-characteristic
crossings" into a network-partition design rule. Its twin is the **network-as-crystal-
growth reading**: a single-chemistry backbone with passivated edges is literally epitaxy,
and the internet of certainty machines is one crystal whose only defects are its bridges.

---

## 1. THE PROTOCOL STACK — layer by layer

The organizing claim (`crystalware_transfer.md` §1): because verification is local and
cheap and runs at the receiver, **integrity travels with the packet, not the pipe.** This
single fact re-derives an OSI-like layering with the security responsibility inverted — no
layer below the packet needs to be trusted. For each layer: what the theory *fixes* (forced
by the transfer results) and what is *free* [DESIGN].

### L1 — Physical: any untrusted pipe

- **Fixed [GROUNDED corpus].** The channel carries no security guarantee and need not.
  Hostile routing is tolerated; store-and-forward through untrusted intermediaries and
  broadcast without per-link security are admissible (`crystalware_transfer.md` §1). The
  channel's characteristic impairment is **doubt** — soundness error, not bit-flips.
- **Free [DESIGN].** The medium: libp2p gossip, an Ethereum blob (EIP-4844), L1 calldata,
  an S3 bucket, a DA layer, or — the degenerate limit — **5D femtosecond silica**, the
  *time channel* to receivers who can ask no questions (`crystalware_transfer.md` §4).
  The time channel is exactly why packets must self-verify: the sender is gone.
- **Commodity note (`crystalware_transfer.md` §5).** This is the only layer where the
  classical **DATA** commodity (Shannon) lives. Everything above trades **CERTAINTY**.

### L2 — Link: chemistry compatibility (lattice matching)

- **Fixed [GROUNDED corpus].** The link type is *determined by the chemistry of the two
  endpoints*, not chosen:
  - **Same field family** (same characteristic, `F_p` with a shared or nested extension) ⟹
    **EPITAXIAL LINK**: the peer's verifier circuit natively re-checks the proof; recursion
    across machines is in-chemistry and cheap. *Protocol compatibility = lattice matching.*
  - **Different characteristic** ⟹ **GRAIN BOUNDARY**: the staircase theorem (no norm map
    across characteristics, `field_staircase` via `crystalware_transfer.md` §4) forces a
    **transducer** — bit-decomposition / re-encoding — expensive, and the classic attack
    locus.
- **Free [DESIGN].** *Which* base field the backbone standardizes on. The corpus's answer
  (`ethereum_crystal_spec.md` §2, `field_search_artifacts.md`): **BabyBear**
  (`2^31−2^27+1`), the unique ≤31-bit prime with `v₂ ≥ 27`, matching the ecosystem's
  converged practice (Plonky3) so the theory ratifies rather than fragments. The probe
  field `F_{p^5}=x^5−2` is grown *epitaxially* on the base (contains `F_p` as sublattice) —
  never a second chemistry (`crystalware_v2.md` principle 3).
- **The deliberate boundary.** Exactly one grain boundary is engineered on purpose: the
  **passivation surface** (`crystalware_v2.md` principle 4) where the world speaks bits /
  pairings. Pay the transduction tax **once, at the skin, never in the bulk.**

### L3 — Network: recursion routing and aggregation trees

- **Fixed [GROUNDED corpus].** **Recursion is the repeater** (`crystalware_transfer.md`
  §2): a proof-of-proofs re-proves and re-condenses, regenerating certainty the way a
  digital repeater regenerates signal, and — the network-relevant half — **aggregates many
  packets into one constant-size packet.** The root certificate is O(1) regardless of fan-
  in: this is what makes trees the natural topology. Doubt accumulates by union bound per
  hop/composition (§2); the repeater resets it.
- **Fixed [GROUNDED corpus].** **In-network combining is native**: syndromes are linear, so
  sums of syndromes are syndromes (`crystalware_transfer.md` §3). Intermediate nodes may
  linearly combine packets *without understanding them* — the channel natively supports
  linear network coding; DAS-style reconstruction makes the swarm itself an erasure code.
  Supersolid deltas travel as O(log n) increments.
- **Free / [OPEN].** Aggregation **tree shape** (fan-in per node, depth), batch size, and
  **repeater placement** — the where-do-recursion-nodes-sit question. The quantitative
  placement model (cost of a decimation step vs. transport cost vs. doubt budget per hop)
  is **deferred to the metrology agent** and deliberately not computed here, to avoid a
  double authority. The qualitative rule the *architecture* fixes: repeaters go wherever
  either (a) fan-in must be collapsed to hold the root at O(1), or (b) accumulated doubt
  approaches the soundness budget and must be regenerated.

### L4 — Transport: certificate-delivery semantics (what survives of TCP)

This is the layer where "integrity is packet-carried" pays its cleanest dividend. Because
each packet is **self-verifying** (carries its own certificate) and **idempotent** (a valid
certificate is valid on every arrival; re-delivering it changes nothing), the classical TCP
reliability machine is largely *unnecessary*, and what remains is forced.

| TCP concept | Fate in a certainty transport | Why [GROUNDED corpus] |
|---|---|---|
| Integrity checksum | **Subsumed.** The certificate IS the checksum, but cryptographically strong and adversarial-complete. The 16-bit TCP checksum is redundant. | integrity travels with the packet (§1) |
| Delivery guarantee | **At-least-once, and that is harmless.** Idempotence means duplicates are free; no exactly-once machinery needed for correctness. | packets idempotent + self-verifying |
| Ordering / sequence numbers | **Dropped for integrity.** Each packet self-verifies independently; order matters only for *application* state sequencing (L5), not for the trust channel. | local verification, no cross-packet dependence |
| Deduplication | **Not needed for correctness** (idempotent); retained only as a cost/DoS optimization. | idempotence |
| Handshake / connection state | **Dissolves.** Public-coin, no trusted setup (§0) ⟹ no key exchange; connectionless like UDP. | no secrets anywhere (§0) |
| ACKs | **Optional.** Receiver needs no ACK for integrity; ACKs survive only for liveness/incentive accounting. | receiver-side verification |
| Retransmission | **Simplified.** Any copy from any path suffices; no per-connection retransmit buffer. | any valid copy is the whole payload |
| Flow / congestion control | **SURVIVES intact.** The real scarce resource is prover/verifier compute and DA bandwidth — congestion is physical and must be managed. | compute is the true bottleneck |

- **The clean result [DESIGN, derived].** Certainty transport is **connectionless,
  unordered, idempotent, at-least-once, integrity-carried — "UDP with self-proving
  payloads" — with congestion control retained.** This is not a menu choice; once integrity
  is packet-carried, this profile is *forced* and the TCP apparatus is revealed as machinery
  for a threat model (a lossy, non-self-verifying channel) that no longer obtains.

### L5 — Application: DAS, rollups, archives

- **DAS [GROUNDED corpus].** Data-availability sampling is the network *as* an erasure code
  (`crystalware_transfer.md` §3). The corpus's post-quantum DAS primitive is the
  **Diamantane supersolid** (`ethereum_crystal_spec.md` §6): rigid committed syndrome
  lattice (sampling soundness) + frictionless O(log n) updates (blob churn) + it *is* an
  erasure decoder — replacing KZG's role without pairings or trusted setup.
- **Rollups [DESIGN].** Recursion consumers: a rollup is an application that posts a root
  certificate to a settlement layer. Whether it is epitaxial or grain-boundary to that
  layer is an L2 fact (§2), not an L5 choice.
- **Archives [GROUNDED corpus].** The **time channel** — 5D silica, transfer to receivers
  who can ask no questions; certainty is the only commodity that survives the sender
  (`crystalware_transfer.md` §4). The archive is the extreme test of self-verification.
- **Commodity note.** **SECRECY is not this stack's job** (§5). The signature combined mode
  is **zero-knowledge = certainty WITHOUT data**: an L5 application may withhold the witness
  while certifying the statement. No classical stack has this mode.

---

## 2. THE DEPLOYED LANDSCAPE — classified by link type [VERIFIED source]

The real proof-network topology, verified this session, read through the epitaxial /
grain-boundary lens. The universal fact first, then the per-system table.

**The universal grain boundary (the final-mile tax).** Every deployed STARK/FRI proving
system computes over a **small prime field `F_p`** (BabyBear, Goldilocks, Mersenne31) and,
to be verified on Ethereum, is **wrapped into a Groth16 or PLONK proof over the pairing
curve BN254**. BN254 is the *only* elliptic curve with enshrined EVM pairing precompiles
(EIP-196 / EIP-197), giving roughly a **20× verification speedup** for Groth16/PLONK
[VERIFIED source]; a Groth16 proof is 2×G₁ + 1×G₂ = 256 bytes and verifies in a fixed
handful of pairings. The STARK's field and BN254's scalar field have **different
characteristic** — so the wrap is precisely a **grain-boundary crossing INTO the pairing
world**, and by the staircase theorem there is no norm map to make it free: it is done by a
transducer circuit (re-proving the FRI verifier, Poseidon re-encoded over the BN254 base)
[VERIFIED source: RISC Zero notes it is "much more efficient to verify a STARK produced with
Poseidon over the BN254 base field"]. **This is the classic final-mile tax, and the STARK
provers pay it because the EVM gave pairings a precompile and never gave FRI one.**

| System | Native chemistry [VERIFIED source] | Aggregation / final step | Link type | Pays grain-boundary tax? |
|---|---|---|---|---|
| **SP1** (Succinct) | STARK over **BabyBear** (`F_p`), Plonky3 stack, FRI | in-field STARK recursion collapses the trace, then **Groth16 or PLONK (KZG) wrap over BN254**, ~300k gas on-chain | recursion **epitaxial**; final wrap **grain boundary** | **YES** — final mile into BN254 |
| **RISC Zero** | zk-STARK (DEEP-ALI FRI) over a small prime field (**BabyBear**-class) | three-layer recursion circuit, then **Groth16 wrap over BN254** (a "lift" re-proves with Poseidon-over-BN254 first) | recursion **epitaxial**; final wrap **grain boundary** | **YES** |
| **zkSync Boojum** | STARK over **Goldilocks** (`2^64−2^32+1`), FRI + PLONK-ish constraints, GPU | STARK recursion → **Groth16 SNARK wrap** for on-chain | recursion **epitaxial**; final wrap **grain boundary** | **YES** |
| **Plonky2 / Plonky3 recursion** | Goldilocks / BabyBear STARK | native in-field recursion (the aggregation-tree engine other systems build on) | **EPITAXIAL** (the exemplar) | only at whatever final EVM wrap the consumer adds |
| **Polygon AggLayer** (pessimistic proof) | **SP1 / Plonky3, BabyBear** `F_p` [VERIFIED source] | pessimistic proof generated **in-chemistry**; verified at the L1 unified-bridge surface | generation **epitaxial**; L1 verify **grain boundary at the surface only** | **YES, but once, at the skin** — exactly the v2 one-passivation rule |
| **Nebra UPA** | inputs are **Groth16 proofs over BN254**; aggregates into a **Halo2 (KZG) proof over BN254** | universal Groth16-verifier circuit in Halo2, batch 32, ~10× gas savings | **EPITAXIAL within the pairing world** (BN254→BN254, same characteristic) | **NO new crossing** — amortizes a tax already paid upstream |
| **Aligned Layer** — Aggregation Service | any proof system → single aggregated proof for on-chain | proof aggregation, inherits EigenLayer security | crystal path; boundary **at the surface** | at the surface (like AggLayer) |
| **Aligned Layer** — Verification Layer | any proof (SP1, RISC0, Cairo, Kimchi, Jolt, Halo2), verified **natively in Rust on bare metal** | 52 restaked operators attest with **aggregated BLS signatures**; posted if ⅔ agree | **NOT a crystal link** — the certificate is discarded and replaced by an economic attestation | **N/A — leaves the certainty channel** (see below) |
| **Based / native rollups** (EIP-8079) | EVM execution | L1 re-executes (or, on the ZK path, an **EXECUTE precompile** verifies natively) | **EPITAXIAL to L1** — L1 *is* the verifier; no separate proof network | **NO** — no wrap, no bridge, no second chemistry |

**Readings.**

- **Who is epitaxial.** Plonky2/Plonky3 recursion is the epitaxial exemplar — same field in,
  same field out, cheap. Nebra UPA is epitaxial *within the pairing chemistry* (a second,
  separate crystal made of BN254 atoms). AggLayer's pessimistic proof and Aligned's
  Aggregation Service are epitaxial in the bulk and pay the boundary only at the L1 skin.
  Native rollups are the purest case: they have **no grain boundary at all** because they
  do not run a foreign proof network — L1 verification is the native lattice.
- **Who pays the grain-boundary tax, and why.** Every STARK zkVM that settles on Ethereum
  (SP1, RISC Zero, Boojum, and AggLayer at its surface) pays the STARK-`F_p` → Groth16-BN254
  crossing. **They pay it because the EVM privileges the pairing world with a precompile and
  starves FRI of one** — the tax is an artifact of the *host chemistry's* passivation
  choice, not of the prover. This is the corpus's "pay the transduction tax once, at the
  surface" (`crystalware_v2.md` principle 4) observed in the wild: the well-run systems push
  the single boundary all the way to the L1 skin and keep the recursive interior in-field.
- **Aligned's Verification Layer is the instructive non-crystal.** It does not carry the
  certificate to the receiver; it *consumes* it locally and emits a BLS multisig — swapping
  the **certainty** commodity for **economic security** (restaked stake). Against our
  taxonomy (`crystalware_transfer.md` §5) this is a *different channel*: fast and cheap, but
  it re-introduces a trusted quorum, exactly the property the self-verifying packet was
  meant to remove. Useful, but it is not the internet of certainty machines — it is a bridge
  back to consensus.

---

## 3. TOPOLOGY THEORY — trees, backbones, and the grain-boundary partition rule

- **Aggregation trees give constant-size roots [GROUNDED corpus].** Because recursion
  produces an O(1) certificate for any fan-in (§L3), the natural topology is a **tree**:
  leaves are raw packets, internal nodes are repeaters (decimation steps in the network
  sense — each collapses its children into one packet), the root is a single constant-size
  certificate posted once. Depth trades latency for width; the root cost is invariant. This
  is what Nebra (batch 32 → 1), SP1 (recursive layers → 1 wrap), and every proof-market
  aggregator physically build.
- **Star vs. mesh vs. relay [DESIGN].**
  - **Star** (all leaves → one aggregator): minimal depth, single repeater, but the
    aggregator is a throughput and liveness chokepoint. Nebra/AggLayer are star-shaped at
    the settlement point.
  - **Tree/relay** (staged repeaters): distributes the aggregation load; the natural shape
    when fan-in exceeds one node's budget or when geography/latency argues for local
    pre-aggregation before a backbone hop.
  - **Mesh** (peers recursively verify peers): maximal resilience, admissible *only* on an
    epitaxial fabric — every mesh edge must be same-chemistry or it silently accretes
    transducer cost on every link. Mesh is the reward for standardizing the base field.
- **Single-chemistry backbone with passivated edges [GROUNDED corpus + DESIGN].** The
  architecture the theory recommends: one field family (BabyBear/Plonky3) as the **backbone
  lattice**, all interior recursion epitaxial, and **exactly one passivated surface** at
  each edge where the network meets a foreign world (the EVM's BN254 skin, a boolean
  Merkle-root skin). This is `crystalware_v2.md` principle 4 lifted from chip to network:
  in-chemistry glass (Poseidon commitments) in the bulk, boolean/pairing passivation only at
  the world-facing skin.
- **Repeater placement [OPEN — deferred].** *Where* along a path a repeater must sit — the
  trade of decimation-step cost against transport cost against the per-hop doubt budget — is
  a quantitative question and is **handed to the metrology agent**; this note fixes only the
  qualitative trigger (collapse fan-in to hold O(1), or regenerate before doubt hits the
  soundness budget) and explicitly does **not** compute the crossover, to keep a single
  authority for the number.
- **The grain-boundary-attacks thesis as a partition rule [GROUNDED corpus].** In materials
  the grain boundary is the mechanical weak line and the corrosion front; in this network it
  is **the bridge**, and bridges are the field's dominant loss locus. The design rule falls
  out of the classification: **treat every grain boundary as a network partition** — a point
  where the self-verifying guarantee does not cross for free and where an adversary
  concentrates. Concretely: (i) minimize the *number* of cross-characteristic crossings
  (one passivated skin, not a bridge per pair); (ii) never let a crossing sit in the bulk
  where doubt has already accumulated; (iii) where a boundary is unavoidable, *certify the
  boundary itself* rather than trust it. Polygon's **pessimistic proof is exactly this rule
  deployed**: it assumes every connected chain is hostile and proves the bridge's
  conservation law (no chain withdraws more than it deposited) [VERIFIED source] — a
  passivation layer *at* the grain boundary, converting a trusted bridge into a certified
  one. The thesis: **the internet of certainty machines should have as few grain boundaries
  as physics allows, and every remaining one should be a proof, not a promise.**

---

## 4. WHAT IS GENUINELY NEW vs. RENAMED — the honest section

**Renamed / imported (no new mechanism).**
- The **OSI/Shannon layering itself** is an organizing analogy. Physical/link/network/
  transport/application, "repeater," "channel noise," "network coding" are all classical
  terms applied to a new channel. The mapping is apt and (for transport) even forced, but it
  invents no mechanism.
- **The transfer-theory vocabulary** (`crystalware_transfer.md`) — self-verifying packet,
  doubt-as-noise, recursion-as-repeater, the three commodities — *names* things; the naming
  is a lens, not a discovery.
- **Every deployed aggregation layer already exists.** Proof aggregation (Nebra, Aligned),
  recursive STARK proving (SP1, RISC0, Boojum, Plonky2/3), STARK→SNARK wrapping, pessimistic
  proofs, native rollups — all are shipped engineering, verified at source in §2. This note
  classifies them; it did not build them.

**Genuinely new (the contribution).**
1. **The chemistry-typed link classification as a predictive design law.** Deployed teams
   discover the final-mile tax *empirically, per system* ("our STARK is expensive to verify
   on-chain, so we wrap it"). The corpus's link taxonomy — **epitaxial (same characteristic,
   native recursion) vs. grain boundary (cross-characteristic, transducer-taxed)** —
   **grounded in the staircase theorem** (no norm map across characteristics), turns this
   into an *a priori* law: given two provers' chemistries you can state, before building
   anything, whether their link is free or taxed, and *where* the tax lands. No deployed
   framework carries this as a unifying principle; each rediscovers it locally. The
   classification's predictive payoff is §2's table filling itself in from one theorem.
2. **The grain-boundary-as-partition design rule.** Reading bridges (the field's dominant
   attack surface) as the *same object* as a materials grain boundary — and deriving
   "minimize crossings, certify the unavoidable ones, keep them out of the doubt-laden bulk"
   as a network-partition rule — is a genuine reframing that AggLayer's pessimistic proof
   independently validates but does not theorize.
3. **The network-as-crystal-growth reading.** A single-chemistry backbone with passivated
   edges *is* epitaxy; the internet of certainty machines is one crystal whose only defects
   are its bridges. This lifts `crystalware_v2.md`'s one-passivation-surface principle from
   the chip to the network intact.
4. **(Minor, derived) The forced transport profile.** That "connectionless, unordered,
   idempotent, at-least-once, congestion-controlled" is *forced* — not chosen — the moment
   integrity is packet-carried, with TCP's reliability apparatus revealed as machinery for a
   superseded threat model, is a small clean derivation rather than a borrowed fact.

**Verdict.** The stack is renamed OSI; the systems are deployed; the **one genuinely new
thing is the chemistry-typed link classification (staircase-grounded) and its network reading
— a predictive law for where certainty flows freely and where it pays a tax, with the
grain boundary named as both the cost locus and the attack locus.**

---

## 5. Source ledger (this session)

| claim | tag |
|---|---|
| Nebra UPA aggregates Groth16 (BN254) → one Halo2 proof, batch 32, ~10× gas savings, circuit-agnostic Halo2 verifier | [VERIFIED source: docs.nebra.one; blog.nebra.one/upa_gas] |
| Aligned Layer = EigenLayer AVS; Verification Layer verifies natively + aggregated BLS signatures (52 operators, ⅔ quorum); separate Aggregation Service for on-chain | [VERIFIED source: docs.alignedlayer.com; blog.alignedlayer.com] |
| Polygon AggLayer pessimistic proofs live mainnet (v0.2, Feb 2025); assume every chain hostile; conservation law on the unified bridge; generated by **SP1/Plonky3** | [VERIFIED source: polygon.technology blog; docs.agglayer.dev; succinct.xyz case study] |
| SP1 = RISC-V zkVM on Plonky3/BabyBear; recursive STARK layers → Groth16/PLONK wrap over BN254, ~300k gas | [VERIFIED source: blog.succinct.xyz; l2beat zk-catalog] |
| RISC Zero = zk-STARK (DEEP-ALI FRI) small prime field → three-layer recursion → Groth16 wrap over BN254; Poseidon-over-BN254 lift more efficient to verify | [VERIFIED source: dev.risczero.com; l2beat] |
| zkSync Boojum = STARK over Goldilocks + FRI, GPU; not directly on-chain-verifiable, final Groth16 SNARK wrap | [VERIFIED source; corpus-consistent] |
| BN254 is the ONLY curve with EVM pairing precompiles (EIP-196/197); ~20× Groth16/PLONK verify speedup; proof = 256 bytes | [VERIFIED source: EIP-197; hackmd BN254; succinct precompiles blog] |
| Native rollups (EIP-8079): reuse L1 state-transition verification via an EXECUTE precompile; no separate proof network | [VERIFIED source: eips.ethereum.org/EIPS/eip-8079; nethermind] |
| epitaxial vs grain-boundary link types; staircase theorem (no norm map across characteristics); one passivation surface | [GROUNDED corpus: crystalware_transfer.md §4, crystalware_v2.md princ. 3–4, field_staircase] |
| recursion = repeater + aggregator (O(1) root); syndromes linear ⟹ native network coding; DAS = network as erasure code | [GROUNDED corpus: crystalware_transfer.md §2–3] |
| self-verifying + idempotent ⟹ at-least-once harmless; TCP apparatus dissolves except congestion control | [DESIGN, derived from crystalware_transfer.md §1] |
| BabyBear base + F_{p^5}=x^5−2 probe; Diamantane supersolid as PQ DAS primitive | [GROUNDED corpus: ethereum_crystal_spec.md §2,§6; field_search_artifacts.md] |
| repeater placement quantitative model | [OPEN — deferred to metrology agent by agreement] |
