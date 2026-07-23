# Is it fair to call a zkVM a "holographic Turing-universal machine"?

*2026-07-23, machine-algebra thread, answering the user. Citation pass by a verification
agent (strings patched per its verdicts). Corpus priors that already weighed this phrase:
8eae24e ("holographic-Turing leads to the compute-certify hybrid — not a new device"),
crystallic_computation_model.md ("what is new in the model, honestly: nothing" —
universality is inherited), hologram_memory_or_processor.md (a hologram remembers by
symmetry and computes only by breaking it), holography_connection.md (BFLS pedigree).*

## 0. Verdict in one paragraph

FAIR AS LINEAGE, with fine print — and word by word it grades differently.
"HOLOGRAPHIC" is the strongest word: it is not our metaphor but the literature's own —
PCPs were born under the name holographic/transparent proofs (BFLS 1991;
Polishchuk–Spielman 1994), and modern SNARKs made it a TERM OF ART (Marlin's algebraic
holographic proofs; Fractal's holographic IOPs: the verifier reads the computation's
DESCRIPTION only through an encoding). A zkVM even realizes the stored-program principle
holographically: the program itself is committed and the verifier only ever diffracts
it. "TURING-UNIVERSAL" is fair for the MODEL (a universal ISA; Cairo literally titles
itself Turing-complete) but carries three honest asymmetries: each proof certifies a
BOUNDED run; unbounded computation needs recursion/IVC whose recursive Fiat–Shamir
soundness is OPEN (canon: doubt accumulates, log₂k bits over k hops); and only HALTED
runs get certificates — it is a machine for certifying completed computation, not for
deciding. "MACHINE" (singular) is the flattening word: a zkVM is two organs — a von
Neumann compute half and a certifying half — and the name hides the organ that makes it
new. And "zk" itself is often a misnomer (validity/succinctness without zero-knowledge).
The corpus already ruled on the phrase once: holographic-Turing names a LINEAGE, and its
genuine open content is the compute–certify hybrid, not a new device class.

## 1. "Holographic" — the strongest word [VERIFIED lit]

- **Founding pedigree** [terminology history verified]: BFLS (Babai–Fortnow–Levin–
  Szegedy, "Checking Computations in Polylogarithmic Time," STOC 1991, 21–31) called
  the format "TRANSPARENT proofs," using "HOLOGRAPHIC proofs" as their own in-paper
  synonym (Babai's 1993 STACS survey is literally titled "Transparent (holographic)
  proofs"); Polishchuk–Spielman put it in a title ("Nearly-linear size holographic
  proofs," STOC 1994, 194–203). No individual coiner is attributable — do not credit
  Levin specifically (unconfirmed). A proof written so a few random grains reveal the
  whole: the corpus's hologram dictionary is the literature's own founding image.
  (Refines the HANDOFF §6 line — "holographic proofs = original name for PCPs" —
  to: original SYNONYM, primary name "transparent.")
- **Term of art, precisely where zkVMs live**: Marlin (Chiesa–Hu–Maller–Mishra–Vesely–
  Ward, EUROCRYPT 2020) formalizes ALGEBRAIC HOLOGRAPHIC PROOFS; Fractal
  (Chiesa–Ojha–Spooner, EUROCRYPT 2020) builds recursion FROM HOLOGRAPHY — holographic
  IOPs, in which an indexer encodes the computation's description and the verifier
  queries only the encoding, giving verification sublinear in the circuit. "Holography"
  here is a defined property, not a vibe.
- **The stored-program twist (the deepest justification)** [VERIFIED instances]: in a
  zkVM the PROGRAM is itself committed and the verifier never reads it — RISC Zero's
  Image ID (a Merkle commitment to the initial memory image; `receipt.verify(image_id)`
  checks the seal against the digest, never the program bytes), Cairo's program hash
  (Goldberg–Papini–Riabzev, ePrint 2021/1063), Jolt's bytecode commitment (Arun–Setty–
  Thaler, ePrint 2023/1217). The verifier checks executions against an ENCODING of the
  code. Von Neumann's code=data survives certification in exactly
  holographic form: code and data are both committed columns of the same crystal, and
  the examiner diffracts both. (This is a MACHINE-level fact and does not touch the
  earlier NO-BRIDGE, which was about crystal-symmetry carriers for universal
  application.)
- One fence from our own round: a hologram REMEMBERS by symmetry; it does not compute.
  "Holographic" honestly names the examiner/protection side of the zkVM — the proof
  format and the committed state — not the processor. Which is the right emphasis: that
  side IS what is new.

## 2. "Turing-universal" — fair for the model, three asymmetries [VERIFIED lit + canon]

- The model is universal: a zkVM simulates a universal ISA (Cairo's own title claims
  Turing-completeness; per verification pass). Universality is INHERITED from the
  simulated architecture — canon's honesty clause stands: nothing new in the model.
- Asymmetry 1 — boundedness per proof: one proof certifies one trace of bounded length
  (the temporal lattice has finitely many sites). "Universal" runs need chunking.
- Asymmetry 2 — unboundedness = recursion: incrementally verifiable computation
  (Valiant, TCC 2008) and proof-carrying data (Chiesa–Tromer, ICS 2010) are the honest
  formal home of "certify arbitrarily long computation." Canon's caveat travels with
  it: recursion compacts SIZE; doubt only accumulates (log₂k over k hops); recursive
  Fiat–Shamir soundness is genuinely open.
- Asymmetry 3 — halting: certificates exist only for completed runs ("ran T steps,
  output y"). The machine certifies executions; it decides nothing. No tension with
  universality, but "Turing" must not be heard as "solves what Turing machines cannot."

## 3. "Machine", and "zk" [canon + verification pass]

- "Machine" (singular) flattens the anatomy: organs i–iv (von Neumann's) plus v–vi
  (vitreous + certifying — ours). The certifying organ is precisely what earns the
  adjective "holographic"; a name that fuses the halves hides the novelty it names.
- "zk" is frequently a misnomer [VERIFIED acknowledgments]: "Most zkVMs are not
  actually zero knowledge — unless an expensive 'wrapping' procedure is applied …
  this misuse of terminology is becoming a real problem" (a16z crypto, "Putting the zk
  in zkVM," 2024); StarkWare advocates "validity rollup" over "zk-rollup" for the same
  reason. If the phrase is used in the paper, drop "zk" or say validity-proved VM.

## 4. Ruling for the paper

- Fair to say: **"zkVMs are the modern holographic-proof machines: Turing-universal in
  the simulated architecture, holographic in the examiner"** — with the three
  asymmetries footnoted and "zk" flagged. The phrase names a LINEAGE (BFLS → IOP →
  zkVM), and that lineage is real and citable.
- Not fair to say without fine print: "a holographic Turing-universal machine" as a NEW
  device class (8eae24e stands: the genuine open content behind the phrase is the
  compute–certify hybrid); or any reading in which "holographic" implies the hologram
  computes (it certifies), or "universal" implies unbounded certified runs at no
  soundness cost (recursion is open), or "zk" implies hiding (often absent).
- Canon fit: this is another vote that "Holographic" honestly names the MACHINE'S NEW
  ORGANS — consistent with the title-evidence package (hologram_memory_or_processor.md
  §4); the decision remains the user's.

## References introduced by this note (all agent-verified)

Babai–Fortnow–Levin–Szegedy, STOC 1991, 21–31 [transparent ("holographic") proofs] ·
Babai, STACS 1993 survey "Transparent (holographic) proofs" · Polishchuk–Spielman,
"Nearly-linear size holographic proofs," STOC 1994, 194–203 · Chiesa–Hu–Maller–Mishra–
Vesely–Ward, "Marlin," EUROCRYPT 2020, ePrint 2019/1047 [algebraic holographic proofs:
verifier has oracle access to an encoding of its input] · Chiesa–Ojha–Spooner,
"Fractal: Post-Quantum and Transparent Recursive Proofs from Holography," EUROCRYPT
2020, ePrint 2019/1076 [holographic IOPs; holography ⇔ preprocessing; recursion] ·
Valiant, TCC 2008, LNCS 4948 [IVC; Test-of-Time 2019] · Chiesa–Tromer, ICS 2010,
310–331 [PCD] · Goldberg–Papini–Riabzev, "Cairo – a Turing-complete STARK-friendly CPU
architecture," ePrint 2021/1063 · Arun–Setty–Thaler, "Jolt," ePrint 2023/1217 [bytecode
commitment] · RISC Zero docs [Image ID = Merkle commitment to the boot image] · a16z
crypto, "Putting the zk in zkVM" (2024) + StarkWare "validity rollup" [zk-misnomer].
