# Bell-flavored soundness: the polarizer game, CHSH, and entangled-prover low-degree tests

*2026-07-22, research agent. Settles the OPEN question of `polarization_processing.md`
(final section) and `machine_quantum_capabilities.md` D. Companions:
`fiat_shamir_quench.md` (round-by-round soundness = the classical per-round bound),
`polarization_processing.md` (fold = polarizing beam splitter, exact), `pq_security_lens.md`,
`crystal_lessons_security.md`. Toy: `experiments/bell_soundness_game.py`. Canon terms per
`paper_terminology_policy.md` Amendments 4-6 (decimation step, layer, round, Crystalline).*

---

## 0. VERDICT -- read first

> **Single-prover reading: RE-DRESS of classical soundness.** The "polarizer at analyzer
> angle gamma" picture is exact optics (`polarization_processing.md` is right), but it does
> NOT yield a Bell inequality. One machine answering fold-consistency at angles gamma_1,
> gamma_2 is ONE system: its answers are deterministic functions of one shared local
> variable (the committed values `f(x), f(-x)`), i.e. a **local hidden-variable model**.
> Such a model can never violate any Bell inequality. The "CHSH correlator" built from
> two-angle consistency outcomes has classical bound exactly `|S| <= 2`, which the honest
> codeword *sits at* (a deterministic vertex) -- there is no Tsirelson `2sqrt2` excess to
> reach, because there is **no separation and no entanglement**. The per-round consistency
> check re-derives, in game form, exactly the **FRI / proximity-gap per-round soundness
> bound** (game value = folded agreement, and folding does not boost a far word) -- standard
> folding algebra, nothing new. **Nothing enters the paper from this reading beyond, at most,
> one sentence in the quantum remark.**

> **Split-prover reading: a GENUINE nonlocal game, and a real open/hard question -- but it
> is an ATTACK SURFACE, not a feature.** Split the prover into two non-communicating provers,
> each holding the commitment, each asked fold-consistency at an independent analyzer angle:
> this is *exactly* the oracularized 2-prover **low-degree test** (point-vs-plane, here
> point-vs-angle). Its classical value is a real nonlocal-game value (`< 1` for far words,
> computed below). The **entangled** value is `>=` classical and its analysis is the
> **Natarajan-Vidick low-individual-degree-test problem** [VERIFIED at source: Ji-Natarajan-
> Vidick-Wright-Yuen, arXiv:2009.12982]. The honest content of "Bell-flavored soundness" is
> the *hard* fact that **classical low-degree-test soundness proofs DO NOT transfer to
> entangled provers** -- a mistake in the earlier claimed quantum-sound low-degree test
> (arXiv:1302.1242) invalidated it, and the repair required a *different* test (low
> **individual** degree). So for a hypothetical split-prover Crystalline, entangled cheating
> provers are a live risk that classical soundness does not rule out. This is **sequel /
> future-work material**, referenced in the quantum remark, not a paper-body result.

> **Placement.** One sentence in the paper's quantum remark: "the single-machine polarizer
> reading of the decimation step is classically local (no Bell advantage); only a
> *split-prover* deployment enters nonlocal-game territory, where entangled-prover soundness
> of the underlying low-degree test is the governing (and delicate) question -- see
> Natarajan-Vidick." Everything else is corpus-internal.

**Tags:** Part 1-4 game values [MEASURED, toy]; single-prover LHV/no-violation [DERIV];
NV low-individual-degree-test quantum soundness + the 1302.1242 gap [VERIFIED at source];
MIP*=RE dependence on the low-degree test [VERIFIED at source]; oracularization = 2-prover
low-degree test [VERIFIED at source].

---

## 1. The polarizer game, formalized (a two-question consistency game)

**The object.** On `mu_n` every word splits as `f(x) = f_even(x^2) + x*f_odd(x^2)`; the
decimation step `mu_n -> mu_{n/2}` reads out the analyzer projection
`f_gamma(y) = f_even(y) + gamma*f_odd(y)` at angle `gamma` (`polarization_processing.md` 1,
EXACT). The two components are reconstructed from the centrosymmetry doublet `{x, -x}`:

```
f_even(x^2) = (f(x) + f(-x)) / 2
f_odd(x^2)  = (f(x) - f(-x)) / (2x)
f_gamma(x^2) = (f(x)+f(-x))/2 + gamma * (f(x)-f(-x))/(2x)
```

**The game G(gamma, x).**
- **Question** = analyzer angle `gamma in F_p` + a sample point `x in mu_n` (equivalently
  the doublet `{x,-x}` and its image `y = x^2 in mu_{n/2}`).
- **Answer** = the opened values `f(x), f(-x)` (from the committed word on `mu_n`) and
  `g(y)` (from the committed folded word on `mu_{n/2}`, claimed `= f_gamma`).
- **Predicate (win)** = `g(y) == (f(x)+f(-x))/2 + gamma*(f(x)-f(-x))/(2x)`.

Completeness (Part 1, `experiments/bell_soundness_game.py`, `F_17`, `mu_16`, RS rate 1/4):
an honest codeword passes at **every** angle and **every** point. Honest value = 1. [MEASURED]

---

## 2. Single-prover value = the per-round soundness bound (Part 2)

The cheating single prover commits a word `f` that is `delta`-far from RS (relative agreement
`a = 1 - delta` with the nearest codeword). After seeing `gamma` it commits the folded
codeword `g` nearest to the true `f_gamma` (best it can do, since `g` must itself stay
low-degree for the recursion / next layer). The consistency check at a random point passes
with probability = agreement of `f_gamma` with its nearest codeword. Hence

```
game value(f) = E_gamma [ agreement( f_gamma , nearest deg<k/2 codeword ) ].
```

Measured (`F_17`, `mu_16 -> mu_8`, `k=4 -> 2`), value vs committed agreement `a`:

| errors e | committed a | game value (E_gamma folded agreement) | max over gamma |
|---|---|---|---|
| 0 | 1.000 | **1.000** | 1.000 |
| 1 | 0.938 | 0.882 | 1.000 |
| 2 | 0.875 | 0.765 | 0.875 |
| 4 | 0.750 | 0.529 | 0.625 |
| 6 | 0.625 | 0.390 | 0.500 |
| 8 | 0.500 | 0.397 | 0.500 |

**Reading.** The game value tracks `a` and never *exceeds* it -- folding does **not** boost a
far word toward a codeword (the **proximity-gap / correlated-agreement** phenomenon, 680
CA/MCA, `map_680.md`). `e=0` saturates at 1 (honest). This is the FRI **per-round soundness**
(`fiat_shamir_quench.md` 1: the annealed per-round `eps_RBR`) re-expressed as a game value.
No inequality beyond standard folding algebra appears. [MEASURED, toy]

---

## 3. The CHSH question, single prover: NO Bell inequality (RE-DRESS) (Part 3)

The tempting picture: ask the same committed object fold-consistency at two analyzer angles
`gamma_1, gamma_2` (successive layers, or repeated rounds), build a CHSH combination
`S = <A_0 B_0> + <A_0 B_1> + <A_1 B_0> - <A_1 B_1>` of consistency outcomes, and hope the
honest strategy beats the classical bound (a Tsirelson-style separation would make soundness
device-independent).

**It cannot, and the reason is structural, not numerical.** CHSH's quantum advantage
(`2sqrt2 > 2`) requires **two space-like-separated provers** sharing entanglement, bound by
**no-signaling / monogamy**. Our prover is **one machine**. Its outcomes at `gamma_1` and
`gamma_2` are both deterministic functions of the *same* opened values `f(x), f(-x)` -- a
single shared hidden variable. Any single system's correlations admit a **local
hidden-variable model** and therefore satisfy **every** Bell inequality: `|S| <= 2`,
saturated at a local-deterministic vertex, with no path to `2sqrt2`.

Part 3 confirms this by enumerating the prover's local strategies: `max|S| = 2`; the honest
(all-consistent) strategy is the deterministic `+1` vertex; the Tsirelson value `2.828` is
**unreachable**. [DERIV + MEASURED]

> **Verdict for the single-prover reading: RE-DRESS.** The polarizer-at-two-angles
> correlation is classically saturated. "Consistency demanded at random analyzer angles"
> is the random-`gamma` per-round soundness of Section 2, dressed in optics language. No
> device-independent statement follows. `polarization_processing.md`'s own hedge ("likely a
> re-dress ... but worth one look") is confirmed: it is a re-dress.

---

## 4. The split-prover reading: a genuine nonlocal game (Part 4) -- and the real question

Now the interesting direction the task flags. **Split** the prover: two non-communicating
provers `P_point` and `P_fold`, each holding (a copy/share of) the commitment.
- `P_point` is queried a doublet `{x,-x}` and returns `f(x), f(-x)`.
- `P_fold` is queried `(gamma, y=x^2)` and returns `g(y)`.
- The verifier checks the same consistency predicate, at **independently random** angles.

This is precisely **oracularization**: the standard reduction turning a PCP / local
constraint system into a **2-prover game**, and the fold-consistency test is the fold
analogue of the canonical **point-vs-plane low-degree test** [VERIFIED at source: the classical
PCP low-degree test is oracularized into exactly this two-prover consistency game]. Now
no-signaling *does* bind -- the two provers cannot coordinate a shared inconsistent story --
so the classical value is a genuine nonlocal-game value:

| errors e | committed a | classical split-prover value |
|---|---|---|
| 0 | 1.000 | **1.000** |
| 2 | 0.875 | 0.875 |
| 4 | 0.750 | 0.750 |
| 8 | 0.500 | 0.500 |

Value `< 1` for far words, `= 1` for codewords: a real game gap (Part 4). [MEASURED, toy]

**Does the polarizer structure give a cleaner constant than the generic low-degree test?**
Not in any way this toy reveals: the classical split value is just the agreement `a`,
identical to the single-prover per-round agreement of Section 2 -- the doublet/angle geometry
buys no better *classical* constant than generic RS proximity. The polarizer language is a
re-parameterization of the same folding algebra on both the single- and (classical)
split-prover sides. The genuinely new content lives one level up, in the **entangled** value.

---

## 5. Device-independent / entangled-prover soundness: the real, hard content [VERIFIED at source]

The classical split value above is only an *upper bound witness* on the honest side. The
security question for a split-prover deployment is the **entangled value**: two provers
sharing quantum entanglement, `omega*(G) >= omega(G)`. Here is the state of the art.

- **Low-degree tests are the backbone of MIP / PCP** (MIP = NEXP, the PCP theorem) and, in
  their quantum-sound form, of **MIP\* = RE** (Ji-Natarajan-Vidick-Wright-Yuen, arXiv:2001.04383)
  [VERIFIED at source; and `machine_quantum_capabilities.md` D].
- **Classical soundness proofs do NOT transfer to entangled provers.** A mistake was
  discovered in the earlier claimed quantum-sound low-degree test (arXiv:1302.1242) that
  **invalidated the main result and its downstream uses** [VERIFIED at source, via
  arXiv:2009.12982 abstract]. Entangled provers are a genuinely different adversary: shared
  entanglement can, in general, let two provers pass consistency checks that no classical
  pair could, and ruling this out is *not* implied by the classical analysis.
- **The repair needed a different test.** Ji-Natarajan-Vidick-Wright-Yuen, *Quantum soundness
  of the classical low individual degree test* (arXiv:2009.12982, 2020), prove the two-player
  **low individual degree** test (not the plain low-degree test) is sound against quantum
  provers -- "provers who succeed with high probability must answer according to a low
  individual degree polynomial even if they share entanglement" -- and this is **sufficient to
  re-derive** the MIP\* bounds including MIP\* = RE [VERIFIED at source]. The lineage:
  Natarajan-Vidick FOCS'18 (quantum low-degree test / games-PCP for QMA, arXiv:1801.03821) ->
  NEEXP in MIP\* (arXiv:1904.05870) -> the low-individual-degree repair (2009.12982) -> MIP\*=RE.

> **This is the honest meaning of "Bell-flavored soundness."** Not a CHSH inequality the
> honest prover violates, but the deep, studied, hard fact that **proximity / low-degree
> testing may fail against entangled provers and needs a repaired test to remain sound**. It
> is a real Bell-flavored question because entanglement is exactly the resource that separates
> `omega` from `omega*`.

**Implication for a split-prover Crystalline.** If one ever deployed Crystalline as a
*two-prover* system (two devices each holding the committed crystal, quizzed at independent
analyzer angles), entangled cheating provers are a **live attack surface** that the classical
per-round / proximity-gap soundness (`fiat_shamir_quench.md`, Section 2 here) does **not**
cover. One would need the fold-consistency test to be shown quantum-sound in the
Natarajan-Vidick sense -- an open, delicate problem for the specific `mu_n`/doublet test, not
a corollary of anything in the corpus. **This is a risk, not a capability** -- the inverse of
the optimistic framing in `machine_quantum_capabilities.md` D. (The genuinely *positive*
quantum item stays elsewhere: `machine_quantum_capabilities.md` B, device-independent
*randomness* from Bell tests feeding the challenge reservoir -- that uses nonlocality as an
entropy source and is unrelated to prover soundness.)

---

## 6. What enters where

| destination | content |
|---|---|
| **Paper body** | nothing new. |
| **Quantum remark (one sentence)** | the single-machine polarizer reading of the decimation step is classically local (no Bell advantage); only a *split-prover* deployment is a nonlocal game, where entangled-prover soundness of the underlying low-degree test (Natarajan-Vidick) is the governing, delicate question. |
| **Sequel / future work** | quantum (entangled-prover) soundness of the `mu_n` doublet fold-consistency test as a low-individual-degree-style test; whether the centrosymmetry doublet admits a clean quantum-sound formulation. |
| **Corpus (this note)** | full derivation; RE-DRESS ruling; the split-prover risk flag correcting `machine_quantum_capabilities.md` D's optimistic tone. |

---

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | honest codeword saturates the polarizer/fold-consistency check at all angles (value 1) | [MEASURED, toy] |
| 2 | single-prover game value = E_gamma folded agreement <= committed a; folding does not boost a far word (per-round soundness / proximity gap in game form) | [MEASURED, toy] |
| 3 | single prover = one system = LHV model; CHSH `|S|<=2` saturated at a deterministic vertex, Tsirelson `2sqrt2` unreachable -> RE-DRESS | [DERIV + MEASURED] |
| 4 | split (2-prover) fold-consistency = oracularized point-vs-angle low-degree test; classical value `= a < 1` for far words -> genuine nonlocal game | [MEASURED, toy] + [VERIFIED at source: oracularization] |
| 5 | classical low-degree-test soundness does NOT transfer to entangled provers; 1302.1242 mistake invalidated the earlier claim | [VERIFIED at source: arXiv:2009.12982 abstract] |
| 6 | repaired test = two-player low INDIVIDUAL degree test is quantum-sound (JNVWY 2020), sufficient to re-derive MIP\* bounds incl. MIP\*=RE | [VERIFIED at source: arXiv:2009.12982] |
| 7 | low-degree tests underpin MIP=NEXP, PCP, and (quantum-sound form) MIP\*=RE | [VERIFIED at source: arXiv:2001.04383; classical PCP standard] |
| 8 | split-prover Crystalline: entangled provers are a live attack surface uncovered by classical soundness (corrects `machine_quantum_capabilities.md` D optimism) | [DERIV] |

## Sources (this session)
- Ji, Natarajan, Vidick, Wright, Yuen, *Quantum soundness of the classical low individual
  degree test*, arXiv:2009.12982 (2020). [VERIFIED at source: abstract]
- Ji, Natarajan, Vidick, Wright, Yuen, *MIP\* = RE*, arXiv:2001.04383. [VERIFIED at source]
- Natarajan, Vidick, *Low-degree testing for quantum states, and a quantum entangled games
  PCP for QMA*, arXiv:1801.03821 (FOCS'18). [VERIFIED at source, via search]
- Natarajan, Wright, *NEEXP in MIP\**, arXiv:1904.05870. [VERIFIED at source, via search]
- Oracularization = 2-prover low-degree (point-vs-plane) test: classical PCP standard.
  [VERIFIED at source, via search]
- Toy game values: `experiments/bell_soundness_game.py` (F_17, mu_16). [MEASURED]
