# Vacuum uniqueness (harith) — and where the crystal sits among cosmological models

*(2026-07-29, orchestrator. Companion diagram below renders in Mermaid.)*

## What vacuum uniqueness says

The vacuum sector is the set of zero-energy states. Over characteristic
zero this is a **theorem** (univ/Vacuum): zero energy forces a block
union — the vacuum is exactly the crystal, and it is unique as a
classified family. Over the working field **F_p** the same statement is
**harith** — the program's one open axiom, equivalent to the prize
(Λ_max < 2^128). In each aspect it reads:

| aspect | vacuum uniqueness says |
|---|---|
| coding | the decoding-list bound: no configuration has an oversized fibre |
| physics | no competing ground state — the representation is RIGID (the anti-landscape bet) |
| wormholes | no configuration has more than 2^128 mouths |
| HSP | the promise's forward half holds |
| moduli | the theory selects a point, not a polytope |

A failure of harith = a **second vacuum**: a gas (sporadic) state whose
fibre reaches crystal size — a state the low observables cannot
distinguish from the crystal, i.e. a degenerate ground state the
formalism cannot see past.

## How it is tested (all lanes live)

1. **The census is literally a vacuum-degeneracy scan.** Every cell
   measures whether any sporadic fibre approaches crystal size. 26/26
   cells so far: no degeneracy, with the anchored classification exact.
   Each new cell (v7 tail, running on the user's laptop) is a fresh
   trial.
2. **Adversarial search at the knife-edge** (task #56, running):
   actively tries to BUILD the second vacuum by maximizing fibres over
   configurations. Polynomial excess supports uniqueness; exponential
   excess is a candidate refutation.
3. **The descended falsifier** (R38.6, specced): can kill the radial
   proof-frame at small scale — cheap, decisive for the frame though
   not for harith itself.
4. **Proof routes** (the mathematical lane): the 13-shell audit is the
   honest restatement but provably insufficient as an estimate route
   (overshoot 12 bits; refinements capped at 1) — a proof requires the
   cancellation mechanism invisible to mass arguments. Any proof =
   confirmation; any counterexample construction = refutation.
5. **Physical shadow** (indirect, type-level): a chain system with a
   degenerate vacuum would nucleate domain walls between the two ground
   states; the model predicts chain platforms show NO such
   false-vacuum bubble structure. (Modest: this tests the type, not
   the token.)

## The position diagram

```mermaid
flowchart TB
    subgraph OBS["OBSERVATIONS"]
        CMB["CMB + flatness + structure"]
        LAM["Λ ≈ 10⁻¹²² , S_dS ≈ 10¹²²"]
        NULLS["Lorentz-dispersion nulls"]
    end

    subgraph DYN["COSMOLOGICAL / DYNAMICAL MODELS (Layer 2-1)"]
        LCDM["ΛCDM + inflation<br/>(fits data; free parameters)"]
        STR["String landscape<br/>~10⁵⁰⁰ vacua — uniqueness abandoned"]
        LQC["Loop quantum cosmology<br/>(bounce; area quanta)"]
        CYC["Cyclic / ekpyrotic"]
        CA["Digital / CA universes<br/>('t Hooft, Wolfram — existence gap)"]
    end

    subgraph FOUND["FOUNDATION PROGRAMS (probability shell)"]
        GPT["Hardy / CDP<br/>(why quantum — no arithmetic)"]
        CR["Connes-Rovelli thermal time<br/>(KMS bridge OPEN at β = 1/log p)"]
    end

    subgraph L0["LAYER 0 — THE CRYSTAL TYPE (constraint layer)"]
        CT["(G,R,H) chain crystals<br/>machine-checked skeleton"]
        HAR["ONE open axiom: harith<br/>= VACUUM UNIQUENESS<br/>(the anti-landscape bet)"]
        FAL["live falsifiers: census, #56,<br/>ε-biased, H-experiments"]
    end

    CMB --> LCDM
    LAM --> LCDM
    NULLS -->|"discriminator H6"| CT
    LCDM -.->|"dressing interface<br/>(values: Layer 1's job)"| CT
    STR ==>|"mod-8 anomaly arithmetic<br/>(the PROVEN touchpoint)"| CT
    STR x--x|"OPPOSITE BET:<br/>landscape vs uniqueness"| HAR
    LQC -.->|"discreteness, area quanta<br/>(kinship, no shared theorem)"| CT
    CA ==>|"cogwheel = A1+A3 instance<br/>(existence gap ↔ our uniqueness gap)"| CT
    GPT -.->|"complementary shells"| CT
    CR ==>|"named open bridge:<br/>KMS at 1/log p"| CT
    CT --- HAR
    HAR --- FAL
    CYC -.-> LCDM

    style L0 fill:#1a237e,color:#fff
    style HAR fill:#b71c1c,color:#fff
    style STR fill:#4a148c,color:#fff
    style CA fill:#004d40,color:#fff
```

Legend: **bold edges** = proven or precisely-named connections (mod-8
touchpoint; cogwheel instance; KMS bridge); dotted = kinship without a
shared theorem; the x--x edge = the direct opposition — the string
landscape gave up vacuum uniqueness, the crystal made it the single
open axiom. The crystal layer sits under the dynamical models as their
constraint theory (structure, never values), with its keystone exposed
and its falsifiers running.
