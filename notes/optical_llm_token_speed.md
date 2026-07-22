# One token per LED blink? Optical weight-glass + crystal certifier

*2026-07-22, orchestrator. Dialogue capture; honest physics/engineering. Real tech cited:
diffractive optical NNs (Lin et al., Science 2018), photonic tensor cores / MZI meshes,
Freivalds 1977 (randomized matrix-product verification). Tags per admissibility rule.*

## What "shining through the weight glass" actually is [VERIFIED tech]

A trained weight matrix etched as a phase mask / diffractive layer computes its
matrix-vector product AS LIGHT PASSES THROUGH — passively, at the speed of light through
the slab (~ps-ns per layer). This is real: D2NN, photonic tensor cores, MZI meshes. The
LINEAR layers of an LLM (MLP projections, embeddings) are exactly this. So the premise is
sound: the bulk FLOPs of a forward pass can be done at light speed in a static glass.

## Why one token is NOT one blink — three walls [physics]

1. NONLINEARITY between layers (activations): optics is ~linear; you need a nonlinear
   element per layer. Weak optical nonlinearity or an O/E/O (optical->electronic->optical)
   hop — the latter reintroduces electronic latency and dominates. THE bottleneck.
2. ATTENTION IS DYNAMIC: a glass slab holds STATIC weights (great for MLP), but attention
   computes DATA-DEPENDENT weights (Q Kt, softmax). A fixed slab cannot do QKt; it needs
   reconfigurable modulators = electronic speed, not slab speed. LLMs are not pure
   feedforward matmul.
3. AUTOREGRESSION is sequential: token N+1 needs token N — the KV-cache update, the
   softmax/argmax SAMPLE over the vocabulary, and re-injection form a feedback LOOP. Token
   rate is governed by LOOP latency (O/E conversion + sampling + E/O), not by the ps
   optical pass. Plus analog optics ~8-bit precision (borderline for 4-8bit inference,
   never exact).

Verdict on speed: the optical FORWARD PASS (linear part) can approach light speed; a full
TOKEN is bounded by nonlinearity + attention reconfiguration + the sample-and-feedback
loop + data movement (modulators/detectors). Current photonic accelerators are fast but
end-to-end token latency is ns-us, electronic-glue-bound — not "one blink" for a full
model.

## Where the crystal fits — and the fundamental tension

The crystal CERTIFIES; it does not compute the LLM. But the fast path is ANALOG (inexact)
and the crystal proves EXACT F_p arithmetic. So: the fast optical token is UNCERTIFIABLE
as-is, and the certifiable token is a slow digital re-execution. Fast and certified are
DIFFERENT tokens. This is the "where physics stops being the math" boundary at its
sharpest.

## The elegant bridge: the crystal spot-checks light with light [the real idea]

Do NOT re-run the optical matmul in the crystal. FREIVALDS-CHECK it: to verify C = A B,
pick random r and check A(B r) = C r — O(n^2) not O(n^3), one-sided error. Over F_p this
is EXACT and is LITERALLY our motif: shine a random character r at the computation and
check one projection — the same "sample a random analyzer angle" the verifier already
does. So the architecture:
- GLASS (weight slab) computes the token at light speed (approximately).
- CRYSTAL Freivalds-checks each layer against a random probe, cheaply, and the checks
  themselves are the thing Crystalline proves.
The honest catch: analog optics is inexact, so the check is a TOLERANCE test (approximate
correctness), not exact equality — certifying "the optical slab computed within epsilon of
the claimed matrix," which is a soundness statement about ANALOG compute. Making that
rigorous (a proof system for approximate/analog linear algebra) is OPEN and is the genuine
research target here [OPEN, sequel]. Exact certification requires the digital shadow.

## Honest headline

The weight glass can compute a token at nearly light speed; the crystal cannot certify
that analog token exactly — only Freivalds-check it approximately. "One token per LED
blink, certified" is not available today; "one token per blink, computed" is approachable
for the feedforward parts; and the beautiful middle — optically computed, crystal-
spot-checked with random light — is a real, unclaimed research direction. The crystal's
native trick (verify by a random projection) is exactly the cheap optical-compute
verifier, which is why the pairing is not arbitrary.
