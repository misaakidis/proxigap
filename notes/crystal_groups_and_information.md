# Crystal groups and information properties (the honest explanation)

*2026-07-22, orchestrator. "Crystal group" has TWO senses; they share the word "symmetry"
but are different objects with different mechanisms (pun guard). Sense A = PHYSICAL point
group -> response tensors (analogy layer, Nye). Sense B = ALGEBRAIC symmetry of mu_n ->
CODING/soundness properties (the contribution). Tags per admissibility.*

## Sense A: PHYSICAL crystal groups -> physical (device) properties [ANALOGY, Nye]
- The 32 crystallographic POINT GROUPS classify real crystals by SPATIAL symmetry.
- Neumann's principle: a physical response property (a TENSOR) must be invariant under the
  group => the character formula n_G(W) = (1/|G|) sum_R chi_W(R) gives how many independent
  components survive (symmetry_tensor_map.md). n_G>0 <=> the crystal can do it.
- This licenses TRANSDUCER "information" functions: piezo -> transduce/clock, electro-optic
  -> modulate, pyro -> sense, gyration -> route. ONLY tensor-mediated functions; COMPUTE
  (band structure), CERTIFY (an algorithm), general STORE are NOT tensors and fall outside.
- Status: textbook (Nye 1957); the analogy ledger of the SEQUEL. NOT our contribution.

## Sense B: ALGEBRAIC crystal groups -> INFORMATION properties [the real content]
Our "crystal" is mu_n = the n-th roots of unity in F_p^x = a CYCLIC group C_n (n a power of
2, n | p-1). Its relevant SYMMETRIES and the information properties they govern:
1. THE CYCLIC / SMOOTH STRUCTURE (order n = 2^k): gives the roots of unity => the NTT/FFT
   and the FOLD (norm map mu_n -> mu_{n/2}) => the decimation tower => norm rigidity => the
   MELTING CURVE, Lambda_max (worst-case list size), the PROXIMITY GAPS. The code's whole
   soundness geometry comes from this group structure.
2. THE FROBENIUS / GALOIS ACTION (x -> x^p): its ORDER is the residue degree f = ord_n(p)
   in (Z/n)^x. This governs the LIST-DECODING GAIN (delineation): f = 1 <=> n | p-1 <=>
   X^n-1 splits completely into linear factors over F_p <=> trivial Frobenius <=> FFT-
   friendly, the EXTREMAL case (THE ROOT). f is the "missing log n". So an arithmetic
   property of the crystal group (the order of Frobenius) sets an information property (the
   provable list bound).
3. THE ANTIPODE -1 in mu_n (a Z_2 subgroup, since n even): CENTROSYMMETRY => the SELECTION
   RULE => soundness by NONEXISTENCE of odd cross-response channels (character orthogonality
   forbids them). Symmetry forbids an attack channel.
So the algebraic crystal group's data — cyclic order 2^k, Frobenius order f = ord_n(p), the
-1 involution — DETERMINES the code's information/soundness properties (transform, list
bound, gaps, forbidden channels). THIS is the paper.

## The honest relationship (same word, different mechanisms)
- Both are "SYMMETRY DETERMINES WHAT IS POSSIBLE." But Sense A is a SPATIAL point group in
  R^3 acting on RESPONSE TENSORS (Nye); Sense B is the AUTOMORPHISM/GALOIS group of an
  ALGEBRAIC object in F_p acting on a CODE. Different groups, different objects, different
  mechanisms.
- THE ONE GENUINE RHYME: "symmetry forbids a response" appears in both — Neumann physically
  (centrosymmetric => piezo tensor vanishes) and the selection rule algebraically
  (-1 in mu_n => odd cross-response forbidden by character orthogonality). A real rhyme,
  NOT an identity: one is a tensor vanishing, the other is orthogonality of characters. Do
  NOT transfer a fact from one to the other (that was the retracted 2^k pun).
- Placement: Sense A -> analogy ledger / sequel. Sense B -> the paper's core.

## One line
A physical crystal's group (point group) fixes its physical response tensors, hence its
transducer device functions (Nye, analogy); OUR crystal's group (the cyclic + Frobenius +
antipode structure of mu_n) fixes its CODING properties — the transform, the worst-case
list size, the proximity gaps, and which attack channels are forbidden — and THAT is the
contribution. Same word "symmetry", two different groups governing two different kinds of
property.
