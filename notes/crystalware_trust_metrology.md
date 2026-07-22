# Trust metrology of crystalline networks — doubt propagation, attenuation, regeneration

*2026-07-22, trust-metrology agent. Fulfils the quantitative repeater-placement model that
`crystalware_network_architecture.md` §3/§L3 and §5 deferred to "the metrology agent by
agreement" (that is this note). Companions: `crystalware_transfer.md` §2 (doubt-as-noise,
recursion-as-repeater — the metaphor this note both grounds and FENCES),
`crystalware_network_architecture.md` (the five-layer stack; L3 network layer is where this
lives), `fiat_shamir_quench.md` §3 (the energy-barrier PROP `ε_FS ≤ B·ε_RBR`, used per quench
point), `quantum_core_audit.md` (min(core, shell); shell is the grinding lever). Canon terms per
`paper_terminology_policy.md` Amendments 4–6 (decimation step / layer / round; NO "rung";
Crystalline, Diamantane). Computable model: `experiments/trust_metrology.py` (python3, stdlib).

Tags: **[EXACT]** a closed-form identity, checked in code; **[COMPUTED]** a numeric result from
the model; **[VERIFIED source]** confirmed this session against the cited paper/abstract;
**[VERIFIED corpus]** re-used from an in-repo source-audit; **[ENGINEERING MODEL]** a design model
whose form is a free (but motivated) choice, not a theorem; **[DERIV]** a derivation from tagged
inputs; **[OPEN]** unsettled in the literature. Discipline note: this session's charge was to be
honest about model-vs-theorem and to retract overclaims — §1b and §2 below FENCE the transfer
note's "recursion regenerates certainty" as precise for representation size, NOT for soundness.*

---

## 0. HEADLINE — read this first

**The attenuation law is EXACT and it is the union bound.** Soundness error `ε` composes
**additively in the linear (ε) coordinate**: relaying/aggregating `k` certificates gives
`ε_total ≤ Σ_i ε_i`. In the natural unit — the **soundness bit** `λ = −log₂ ε` — this is the
crystalline "+3 dB" law: **`k` equal hops lose exactly `log₂ k` bits**; two equal hops cost `+1`
bit of doubt; a hop far stronger than the accumulator costs `≈ 0`. Composition in the bit domain
is a log-sum-exp (soft-min), *exactly* how optical power in dB adds. [EXACT, checked —
`trust_metrology.py` MODEL A: 1024 hops lose 10.000 bits = log₂1024]

**The single most important honest finding: recursion is a SIZE repeater, not a SOUNDNESS
repeater.** A recursive proof **re-attests** ("a valid-looking inner proof existed"); it does not
**re-examine** the original witness. Therefore it *cannot* scrub inherited soundness error — the
end-to-end error still carries the full union-bounded `Σ ε_i` of everything below it, and
recursion only **adds its own** `ε_rec`. What recursion resets is the **representation /
verification size**, from `O(chain length)` to `O(1)`. This FENCES `crystalware_transfer.md` §2:
the optical/digital-repeater metaphor ("regenerates certainty") is precise for the **packet's
size**, not for its **certainty** — an optical repeater re-decides each bit against a threshold
and genuinely removes noise; a proof repeater has no such threshold to re-decide truth. [DERIV +
COMPUTED — MODEL B0: forward-only and recurse-every-`s` carry the identical base term
`−log₂(T·ε₀)`; more recursion only lowers `λ_end` (adds noise) while lowering size.]

**Optimal relay placement (engineering).** Model a chain of `T` composition hops with per-hop
error `ε₀`; place a recursion node every `s` hops. Proving cost `= W·(T/s)`; verification cost
`= c_v·T·s/2` (the un-condensed segment ramps `1…s`). The interior optimum is the **fiber
amplifier-spacing √-law** `s* = √(2W/c_v)`, and **soundness is a floor that bounds `s` from
BELOW** (too many noisy amplifiers each add `ε_rec` and blow the budget). Result [COMPUTED,
`W=1, c_v=10⁻⁴ ⇒ s*≈141`]: in the **soundness-slack** regime the interior optimum is realized
(optimal spacing `s=128`, `λ_end=34.7 ≥ 30`); in the **soundness-binding** regime the floor
overrides and pushes to the fewest-amplifiers **corner** (`s=1024`, `λ_end=27.0` exactly at the
floor). The rule: **re-prove only as often as the verification-size budget forces you to, and
never so often that the accumulated `ε_rec` noise breaches the soundness floor.**

**Routing.** Doubt is additive **in the ε coordinate** (not in bits — bits are `−log₂ ε`, a
concave transform, so you must run shortest-path on ε, never on `λ`). With nonnegative additive
edge-doubt, **max-certainty routing = shortest path (Dijkstra)** is well-defined. **Recursion
nodes RESET accumulated doubt to `ε_rec`** — refuel stations — turning the problem into the
**gas-station problem** (Khuller–Malekian–Mestre, ESA 2007): the cheapest `s→t` route with a tank
is **poly-time**, `O(Δn²log n)` [VERIFIED source]. Our min-re-proof instance is a linear DP
[COMPUTED: 4 re-proofs suffice on the 10-edge example].

**Network grinding does NOT compound per node.** Per quench point the energy-barrier PROP
`ε_FS ≤ B·ε_RBR` (Block–Garreta) [VERIFIED corpus]. A false statement reaches the sink if the
adversary forges **any one** quench point ⇒ union bound: `ε_net ≤ Σ_i B_i·ε_RBR,i`. So the
network-wide erosion is **`log₂(Σ_i B_i)` bits — the log of the SUMMED budget — NOT `Σ_i log₂ B_i`**.
Splitting a fixed total budget across nodes buys the adversary nothing except **concentration at
the weakest** (largest `ε_RBR`) node. [COMPUTED: 4 nodes × `B=1024` ⇒ 12-bit erosion = log₂4096,
identical to spending the whole budget at one node; the naive per-node-log₂ sum would say 40.]

**Honest fence in one line.** Exact: the attenuation law (§1a). Literature-grounded but subtle:
recursive-composition error accounting (§1b) — clean for accumulation-based PCD, **HEURISTIC for
recursive Fiat–Shamir** (§1c, the genuine [OPEN]). Engineering model (free-form, motivated):
the repeater-placement cost model (§2). Grounded restatement: the network grinding budget (§4).

---

## 1. THE ATTENUATION LAW

### 1a. Sequential relaying / aggregation — the union bound [EXACT]

A certificate carries soundness error `ε` = the probability a cheating prover is accepted on a
false statement. When `k` certificates are **relayed or aggregated** so that the end verdict is
"all `k` hold," a cheating adversary wins if it defeats **any one**:

> **`ε_total ≤ Σ_{i=1}^{k} ε_i`** (union bound over the `k` bad events). [EXACT]

Define the **soundness bit** `λ_i = −log₂ ε_i`. Then chain composition is
`λ_end = −log₂(Σ_i 2^{−λ_i})` — a **log-sum-exp / soft-min**, algebraically identical to adding
optical powers expressed in dB. Immediate exact corollaries [checked, `trust_metrology.py`
MODEL A]:

- **`k` equal hops of `λ₀` bits lose exactly `log₂ k` bits:** `λ_end = λ₀ − log₂ k`. (1024 hops:
  −10.000 bits; 100 hops: −6.644; measured = predicted to machine precision.)
- **Two equal hops = `+1` bit of doubt** — the doubt channel's `+3 dB`.
- **Marginal ("dB addition") law:** adding a hop of `λ_new` to an accumulator at `λ_acc` costs
  `log₂(1 + 2^{λ_acc − λ_new})` bits. A hop *much stronger* than the accumulator
  (`λ_new ≫ λ_acc`) costs `≈ 0`; a hop *much weaker* dominates and the loss is `≈ λ_acc − λ_new`
  (the accumulator falls to the weak link). **Certainty routing is limited by its weakest hop**,
  logarithmically softened.

The loss is **mild** — logarithmic, not linear. A 40-bit certificate relayed through **a million**
hops still holds `40 − log₂10⁶ ≈ 20` bits. This is why self-verifying packets tolerate long
untrusted paths: doubt accumulates, but only as `log₂(hop count)`.

**Provenance.** The union bound is the standard soundness-composition tool throughout the IOP/SNARK
literature (e.g. FRI's total soundness = Σ of per-layer + query errors; `fiat_shamir_quench.md`).
Nothing new here — it is named and made metric-explicit (the ε-vs-λ coordinate distinction, which
§3 needs for routing).

### 1b. Recursive composition (re-proving) — the honest accumulated-error formula [DERIV, VERIFIED source]

Naively one hopes recursion (a proof-of-proofs, the verifier-inside-the-circuit) *regenerates*
certainty like an amplifier regenerates power. **It does not, and this is the load-bearing honest
correction.** A recursive proof `π_out` attests "I verified `π_in` and it accepted." If `π_in` was
a **false accept** (probability `ε_in`), `π_out` faithfully certifies that false acceptance.
Hence:

> **`ε_out ≤ ε_rec + ε_in`** — the outer proof's own error `ε_rec` PLUS the inherited inner error,
> which recursion **carries, never removes**. [DERIV]

Over a chain re-proven `r` times with base error `T·ε₀` accumulated across `T` hops:
`ε_end = T·ε₀ + r·ε_rec`. Re-proving **monotonically worsens** soundness (each repeater adds
`ε_rec`); it improves only **size** (the un-condensed segment, hence verification cost, is capped
at `s = T/r`). [COMPUTED, MODEL B0: forward-only `λ_end = 30.000` at max-size 1024; recurse-every-1
`λ_end = 20.000` at size 1 — same 30-bit base term throughout, soundness strictly traded *down*
for size.] This is the precise sense in which **"recursion regenerates certainty"
(`crystalware_transfer.md` §2) is an overclaim for soundness** and true only for representation.

**How the deployed literature accounts the error — verified at source this session:**

- **Valiant, IVC (TCC 2008).** First IVC via recursive SNARK composition; soundness rests on a
  **knowledge extractor**, under a **non-standard assumption** — a SNARK such that any size-`≤ λ·log T`
  attacker has an extractor of size `|A|·poly(λ)`. "Currently we do not know of any candidate SNARK
  construction with an explicit extractor, let alone a linear one." [VERIFIED source]
- **Bitansky–Canetti–Chiesa–Tromer, "Recursive composition and bootstrapping for SNARKs and PCD"
  (STOC 2013, ePrint 2012/095).** The foundational recursive-composition analysis. The extractor
  **grows per recursion level**, so a naive depth-`d` recursion has a `poly^d` extractor blow-up —
  recursion is sound for **bounded (shallow) depth**, and the paper builds "weak" PCD for shallow
  distributed computations first, then bootstraps. [VERIFIED source] Engineering consequence: the
  per-level additive `ε_rec` of the model above is the *soundness* face; the *extractor size* is the
  hidden cost that caps usable depth in the plain-SNARK regime.
- **Bünz–Chiesa–Mishra–Spooner, "Proof-Carrying Data from Accumulation Schemes" (TCC 2020, ePrint
  2020/499); Bünz–Chiesa–et al., "PCD without Succinct Arguments" (CRYPTO 2021).** The modern
  (Halo-lineage) route: **accumulation/folding** schemes give recursive composition **without**
  requiring the inner verifier to be sublinear, and **with rigorous soundness proofs** — removing
  the strong extractor requirement that constrained Valiant/BCCT. [VERIFIED source] For these, the
  additive `ε_rec + ε_in` accounting is the honest first-order model and is provably backed
  (in-model).

**Bottom line for §1b:** the additive law `ε_end = T·ε₀ + r·ε_rec` is the correct engineering
accounting and is *provably* backed for accumulation-based PCD; for plain-SNARK recursion it is the
soundness face of a picture whose other face (extractor blow-up) caps depth. Recursion **never
reduces** inherited soundness error.

### 1c. The KNOWN-SUBTLE part — recursive Fiat–Shamir / ROM soundness [OPEN, honest status]

Everything in §1b assumes the recursion's soundness *can be argued*. For **Fiat–Shamir-compiled
recursion** — the deployed STARK reality (Plonky2/3, the aggregation trees of
`crystalware_network_architecture.md` §2) — **the current honest status is HEURISTIC, and this is
the one genuine [OPEN] item. Do not state a clean bound here.**

- **The obstruction (verified this session).** In the plain random-oracle model you **cannot even
  write the recursive verifier**: the RO has *no compact description*, so no finite circuit can
  verify a hash-based/FS proof of a hash-based/FS proof. Recursive FS therefore only *exists* by
  instantiating the oracle with a **concrete hash inside the circuit** (Plonky2: Poseidon in a
  width-12 sponge) — and outside the ROM there is **no proof of its security**. [VERIFIED source]
  The blunt field summary: "anytime you see a recursive Fiat–Shamir proof we're basically tossing
  provable security out the window." [VERIFIED source]
- **The right soundness notion, and a real attack.** The property that would need to carry over is
  **state-restoration / round-by-round (RBR) soundness** (`fiat_shamir_quench.md` §2 rows 5–6;
  Holmgren 2019/1261: RBR ⟺ SR-soundness). Khovratovich–Rothblum–Soukhanov, "How to Prove False
  Statements" (ePrint 2025/118), **exhibits a real FS-of-GKR false proof** — a realized "glass"
  (metastable escapable state) exactly in the recursion-relevant setting. [VERIFIED corpus + source]
- **How deployment currently survives it.** Plonky2's audit states the mitigation explicitly: the
  system **ensures the depth of the circuit being proven is less than the depth of the Poseidon
  hash, thereby avoiding the recent Fiat–Shamir attack**, and its soundness "would need
  state-restoration soundness of the protocol analyzed" to be shown to carry over FS. [VERIFIED
  source] i.e. security is a **concrete-hash heuristic guarded by a circuit-depth < hash-depth
  side condition**, not a ROM/standard-model theorem.
- **Recent formalization attempts exist but do not close it in the plain ROM** (e.g. the
  "open-and-sign ROM" line, ePrint 2025/1663; "recursion over public-coin IPs / faster hash
  verification," 2022/1072). Status: **active, unsettled.** [OPEN]

**Fence:** for **recursive Fiat–Shamir**, treat `ε_rec` as a **heuristic** parameter (concrete-hash
assumption + depth side-condition), *not* a proven bound. For **accumulation-based PCD** (§1b),
`ε_rec` is provably backed in-model. The attenuation law §1a is unconditional; the recursion terms
inherit whichever status their compiler has.

---

## 2. THE REPEATER MODEL — optimal relay placement [ENGINEERING MODEL]

The optical-fiber transfer: a fiber has loss `α` dB/km and periodic amplifiers that restore power
but each add noise (a noise figure). The crystalline analogue, **corrected per §1b**: certificates
lose **verification-size budget** per forwarded hop (the un-condensed representation grows), and a
recursion node restores that budget to `O(1)` but costs proving work `W` and adds soundness noise
`ε_rec`. (The amplifier restores *size*, not *truth* — the corrected metaphor.)

**Setup.** Chain of `T` composition hops, per-hop base error `ε₀ = 2^{−λ₀}`; recursion every `s`
hops ⇒ `r = T/s` proofs. Two honest cost terms:

| term | form | prefers | why |
|---|---|---|---|
| proving | `W · (T/s)` | **large `s`** (few amplifiers) | one recursion proof per repeater |
| verification | `c_v · T · s / 2` | **small `s`** (frequent re-condense) | un-condensed segment size ramps `1…s`, averaged over `T` |

`total(s) = W·T/s + c_v·T·s/2` is convex with **interior optimum the √-law**

> **`s* = √(2W/c_v)`** — the classic optical amplifier-spacing law (span-loss vs amplifier-count).
> [EXACT for this cost model]

**Soundness is a FLOOR, and it binds from below.** `ε_end(s) = T·ε₀ + (T/s)·ε_rec ≤ 2^{−λ_target}`
gives `s ≥ s_min = T·ε_rec / (2^{−λ_target} − T·ε₀)`. Because more repeaters only *add* noise
(§1b), soundness always prefers **larger** `s`; the optimization is **minimize `total(s)` subject
to `s ≥ s_min`** (and base attenuation `T·ε₀` must already fit the budget or no spacing helps).

**Two regimes, both computed** [`trust_metrology.py` MODEL B, `W=1, c_v=10⁻⁴ ⇒ s*≈141`]:

| regime | params | `s_min` | optimal `s` | `λ_end` | reading |
|---|---|---|---|---|---|
| **slack** | `T=1024, λ₀=45, λ_rec=40, λ_tgt=30` | 1.03 | **128** (≈`s*`) | 34.68 | interior √-law optimum realized; soundness has head-room |
| **binding** | `T=4096, λ₀=40, λ_rec=30, λ_tgt=27` | 1024 | **1024** (corner) | 27.00 | floor overrides the cost optimum; use the *fewest* amplifiers that clear the base attenuation |

**The placement rule (engineering).** Re-prove at the **√-law spacing `s* = √(2W/c_v)`** *if* it
clears the soundness floor; otherwise re-prove as **rarely** as the floor permits (large `s`,
few noisy amplifiers). Equivalently: **recursion is driven by the size/verification budget, and
capped by the soundness budget** — never the reverse. This is the quantitative content
`crystalware_network_architecture.md` §3 deferred: repeaters sit where (a) fan-in/size must be
collapsed to hold the root `O(1)`, bounded from the other side by (b) the accumulated `ε_rec` noise
approaching the soundness floor.

*Caveat on the cost-model form* [ENGINEERING MODEL]: the `c_v·T·s/2` verification term (linear
segment ramp) and one-proof-per-repeater proving term are motivated but **free** modeling choices;
different aggregation-tree shapes give different exponents. What is **not** free: the √-law is exact
*for this* convex cost, the union-bound soundness floor is exact (§1a), and the sign of every
comparative-static (soundness ↑ with `s`, verification ↑ with `s`, proving ↓ with `s`) is forced.

---

## 3. DOUBT-DISTANCE ROUTING with reset stations [EXACT additivity + VERIFIED source reduction]

**The metric.** Define **doubt-distance** of a path = accumulated soundness error in the **ε
(linear) coordinate**, `d(path) = Σ_{edges} ε_edge`. This is nonnegative and **additive along
paths** (union bound, §1a), so **max-certainty routing = shortest path** and Dijkstra is
well-defined on ε-weighted edges. [EXACT]

> **Coordinate warning (load-bearing):** doubt is additive in **ε**, but soundness **bits**
> `λ = −log₂ ε` are **NOT additive** (log is concave). You must run shortest-path on `ε`, then
> convert the optimal `Σε` to bits at the end. Routing on `λ` directly is wrong. [EXACT]

**Reset stations.** A recursion node **resets** accumulated doubt from whatever it has grown to
back down to `ε_rec` (the recursion floor), at cost `W`. A path with reset stations is thus a
**shortest path with refuel stations** — precisely the **gas-station problem**:

> **Khuller–Malekian–Mestre, "To Fill or not to Fill: The Gas Station Problem" (ESA 2007; ACM
> Trans. Algorithms 7(3), 2011).** A vehicle with a fixed **tank** buys fuel at vertices; the
> cheapest `s→t` route is **solvable in polynomial time**, `O(Δn²log n)` — surprisingly *not*
> NP-complete (harder variants — fixed #stops, TSP tours — are NP-hard). [VERIFIED source]

Dictionary: **tank = doubt budget `ε_target`**; **fuel consumed on an edge = doubt `ε_edge` added**;
**refuel = re-prove (reset to `ε_rec`)**; **cheapest route = fewest re-proofs = least proving
work.** Our instance (uniform re-proof cost `W`, reset-to-floor rather than fill-to-max) is the
min-stops face, solved exactly by a linear DP [COMPUTED, `trust_metrology.py` MODEL C: 10 edges of
25–27 bits, tank `λ_target=24` ⇒ only **2 hops** fit before a forced re-proof; **4 re-proofs**
suffice end-to-end, final `λ = 24.4`]. The general min-*cost* `s→t` version inherits KMM's
poly-time guarantee.

**Reading.** Certainty routing is genuinely a shortest-path problem (additive doubt), and adding
recursion stations keeps it **tractable** (gas-station poly-time), not NP-hard — the network can
compute where to re-prove efficiently. The refuel framing also re-derives §2's floor: you *must*
refuel before the tank empties (doubt hits `ε_target`), and you *pay* `ε_rec + W` each time.

---

## 4. NETWORK-WIDE GRINDING — does it compound? [COMPUTED, grounded in the corpus PROP]

Per quench point (each FS-compiled hop is a quench, `fiat_shamir_quench.md`), the **energy-barrier
PROP** bounds a `B`-budget grinder: `ε_FS(hop) ≤ B·ε_RBR(hop)` (Block–Garreta ASIACRYPT'23), i.e.
grinding with budget `B` erodes `log₂ B` bits. [VERIFIED corpus]

**The network question.** An adversary grinds at `m` quench points with budgets `B_1,…,B_m`. A
single false statement reaches the sink if the adversary forges the FS challenge at **any one**
node (the recursive proofs above it faithfully re-attest the forgery, §1b). Union bound over nodes:

> **`ε_net ≤ Σ_{i=1}^{m} B_i · ε_RBR,i`.** [DERIV]

**Homogeneous** (`ε_RBR,i = ε`, `B_i = B`): `ε_net ≤ m·B·ε`, so the **network-wide erosion is
`log₂(Σ_i B_i) = log₂(mB)` bits** — the log of the **summed** budget. [COMPUTED, MODEL D: `m=4`,
`B=1024`, `λ_RBR=40` ⇒ erosion **12.0 bits** `= log₂4096`, `λ_net = 28`.]

> **Grinding does NOT compound multiplicatively across nodes.** The naive "sum the per-node
> `log₂ B_i`" would give `4×10 = 40` bits of erosion — **wrong** by construction. The correct budget
> is `log₂(Σ B_i)`: splitting a fixed total across `m` nodes is **identical** to spending it all at
> one node (12 bits either way, homogeneous). [COMPUTED]

**Heterogeneous:** `ε_net` is **dominated by the weakest** (largest `ε_RBR`) node. The adversary's
optimal play is to **concentrate its whole budget at the weakest quench point**. [COMPUTED, MODEL
D: `λ_RBR = [30,40,45,50]`, total budget 4096 ⇒ spread-evenly `λ_net = 20.0` vs
concentrate-at-weakest `λ_net = 18.0` — the adversary gains 2 bits by concentrating.]

**The network grinding budget, stated.**

> **`λ_net = −log₂(Σ_i B_i·ε_RBR,i) ≈ min_i λ_RBR,i − log₂(Σ_i B_i)`.** The network's soundness
> against grinding is set by the **weakest quench point's RBR soundness**, minus the log of the
> **total** re-roll budget across all nodes. **Defense:** harden the weakest hop (raise its
> `λ_RBR`) or raise its grinding proof-of-work `ζ` (each `ζ` bit replaces `B → B/2^ζ`,
> `fiat_shamir_quench.md` §3). Distributing quench points does **not** dilute the adversary's
> budget; only per-node hardening does. [DERIV + COMPUTED]

This sits in the **shell** (hash/FS/grinding), exactly the lever `quantum_core_audit.md` identifies
as the priced-not-broken surface; the arithmetic core (Λ_max) takes no grinding discount because it
is a **count**, not a search.

---

## 5. VERDICT, honest fence, and placement

### What is exact / grounded / model

| result | status | where |
|---|---|---|
| Attenuation law: `ε_total ≤ Σ ε_i`; `k` equal hops lose `log₂ k` bits; ε-additive, λ = log-sum-exp | **[EXACT]**, unconditional | §1a |
| Recursion carries inherited error, adds `ε_rec`, resets SIZE not soundness (`ε_out ≤ ε_rec + ε_in`) | **[DERIV]**, provably backed for accumulation-PCD | §1b |
| Recursive-composition literature accounting (Valiant / BCCT depth cap / accumulation-PCD) | **[VERIFIED source]** | §1b |
| **Recursive Fiat–Shamir soundness** | **[OPEN]** — HEURISTIC (concrete-hash + depth side-condition); no ROM proof; KRS attack real | §1c |
| Optimal relay placement: `s* = √(2W/c_v)`; soundness floor binds from below | **[ENGINEERING MODEL]** (√-law exact for the convex cost; cost-form is a modeling choice) | §2 |
| Doubt-distance additive in ε ⇒ shortest-path routing; reset = gas station (poly-time) | **[EXACT]** additivity + **[VERIFIED source]** KMM reduction | §3 |
| Network grinding budget `= log₂(Σ B_i)`, dominated by weakest node; does NOT compound per node | **[COMPUTED]**, grounded in the Block–Garreta PROP | §4 |

### The one honest [OPEN]

**Recursive Fiat–Shamir has no clean provable soundness bound** (§1c). Deployed recursion
(Plonky2/3, the STARK aggregation trees) relies on a concrete-hash-as-RO heuristic plus a
circuit-depth < hash-depth side condition to dodge the KRS attack. Accumulation-based PCD (§1b) is
the provably-cleaner route. The metrology above treats `ε_rec` as heuristic in the FS regime and
proven in the accumulation regime, and never asserts a bound the literature does not have.

### Placement

- **Part II network-section subsection (proposed): "Trust metrology — attenuation, repeaters,
  and routing of certainty."** Contents: the union-bound attenuation law (`k` hops → `−log₂ k`
  bits) as the L3 channel-loss law; the **recursion-is-a-size-repeater** correction (fence the
  transfer metaphor); the √-law relay-placement result with the slack/binding table; the
  gas-station routing reduction; the network grinding budget `log₂(Σ B_i)`. This is the
  quantitative model `crystalware_network_architecture.md` §3/§5 deferred here.

- **One paper-body sentence (systems section only; nothing enters the core theorems):** *"Composed
  certificates attenuate by the union bound — `k` equally-sound hops lose exactly `log₂ k`
  soundness bits — and recursion regenerates a packet's* representation size *to `O(1)` but not its
  soundness, which is monotone non-improving along any chain; optimal recursion spacing follows the
  optical amplifier √-law `s*=√(2W/c_v)` under a soundness floor that bounds spacing from below."*

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| Union bound `ε_total ≤ Σε_i`; `k` equal hops lose `log₂ k` bits; ε-additive / λ = log-sum-exp (dB addition) | [EXACT — `trust_metrology.py` MODEL A] |
| Recursion re-attests not re-examines ⇒ `ε_out ≤ ε_rec + ε_in`; resets size not soundness | [DERIV + COMPUTED — MODEL B0] |
| Valiant IVC (TCC 2008): knowledge-extractor, non-standard assumption, no explicit-extractor SNARK known | [VERIFIED source: link.springer / eprint discussions] |
| BCCT (STOC 2013, ePrint 2012/095): recursive composition; extractor grows per level ⇒ bounded/shallow depth, weak-PCD then bootstrap | [VERIFIED source] |
| Bünz–Chiesa–Mishra–Spooner PCD from accumulation (TCC 2020, ePrint 2020/499) + PCD without succinct arguments (CRYPTO 2021): recursion w/o sublinear verifier, rigorous soundness | [VERIFIED source] |
| Recursive FS: no compact RO description ⇒ no recursive verifier in ROM; concrete-hash instantiation is heuristic; "provable security out the window" | [VERIFIED source: cryptographyengineering; Plonky2 audit] |
| Plonky2: Poseidon-as-RO heuristic; soundness needs state-restoration analysis; circuit-depth < hash-depth avoids the recent FS (KRS) attack | [VERIFIED source: Least Authority Plonky2 audit] |
| KRS "How to Prove False Statements" (ePrint 2025/118): realized FS-of-GKR false proof | [VERIFIED corpus + source] |
| Recursive-FS/IVC formalization still unsettled (open-and-sign ROM 2025/1663; recursion over public-coin IPs 2022/1072) | [OPEN — VERIFIED titles at source] |
| √-law relay spacing `s* = √(2W/c_v)`; soundness floor binds from below; slack (s=128) vs binding (s=1024) regimes | [ENGINEERING MODEL + COMPUTED — MODEL B] |
| Doubt additive in ε ⇒ shortest-path; NOT additive in bits (route on ε) | [EXACT] |
| Gas-station problem (Khuller–Malekian–Mestre, ESA 2007 / ACM TALG 2011): cheapest `s→t` with tank poly-time `O(Δn²log n)` | [VERIFIED source: cs.umd.edu/projects/gas] |
| Block–Garreta energy-barrier PROP `ε_FS ≤ B·ε_RBR` per quench point | [VERIFIED corpus: fiat_shamir_quench.md] |
| Network grinding erosion `= log₂(Σ_i B_i)` (NOT `Σ log₂ B_i`); dominated by weakest node; concentrate-at-weakest optimal | [COMPUTED — MODEL D] |

## Sources (this session, verified)
- L. Valiant, *Incrementally Verifiable Computation, or Proofs of Knowledge Imply Time/Space Efficiency*, TCC 2008. [VERIFIED]
- Bitansky–Canetti–Chiesa–Tromer, *Recursive Composition and Bootstrapping for SNARKs and Proof-Carrying Data*, STOC 2013 = ePrint 2012/095. [VERIFIED]
- Bünz–Chiesa–Mishra–Spooner, *Proof-Carrying Data from Accumulation Schemes*, TCC 2020 = ePrint 2020/499; *Proof-Carrying Data Without Succinct Arguments*, CRYPTO 2021. [VERIFIED]
- Khovratovich–Rothblum–Soukhanov, *How to Prove False Statements: Practical Attacks on Fiat–Shamir*, ePrint 2025/118. [VERIFIED corpus + source]
- Polygon Zero / Least Authority, *Plonky2 Security Audit Report* (Dec 2022); *Plonky2: Fast Recursive Arguments with PLONK and FRI* (draft). [VERIFIED — concrete-hash heuristic, depth side-condition]
- Khuller–Malekian–Mestre, *To Fill or not to Fill: The Gas Station Problem*, ESA 2007; ACM Trans. Algorithms 7(3), 2011. [VERIFIED]
- Block–Garreta et al., *Fiat–Shamir Security of FRI and Related SNARKs*, ASIACRYPT'23 = ePrint 2023/1071 (via `fiat_shamir_quench.md`). [VERIFIED corpus]
- (unsettled/formalization) ePrint 2025/1663 (open-and-sign ROM IVC); ePrint 2022/1072 (recursion over public-coin IPs). [titles VERIFIED at source]
