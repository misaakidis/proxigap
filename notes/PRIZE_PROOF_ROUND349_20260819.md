# THE PRIZE — ROUND 349 (synthesis): **the lattice problems our program touches, in three registers** — (A) **what the prize IS**: one instance of `ℓ_∞`-SVP (van Emde Boas's NP-hard norm) on a cyclotomic ideal lattice, equivalently *cube emptiness* `𝔭 ∩ \{0,\pm1\}^{128} = \{0\}`, equivalently **ternary Ring-SIS** in the deployed ring `ℤ[ζ_{256}]`, equivalently a **modular knapsack at density `0.502`** — and in every form the direction is **certify absence**, not find, which is why the entire attack toolkit (LLL/LO/CJLOSS at this density, BKZ, sieving) points the wrong way; (B) **what we give back**: `132-A` (cyclotomic ideal lattices are **semistable**, so RSD's hypothesis is verified for a natural family — the campaign's most citable lattice fact), `337-B` (**an unconditional `ℓ_∞` bound for the whole family**: `λ_1^{(∞)} ≥ 2` whenever `h\log_2 h < 2\log_2 p`, i.e. cleanliness up to `h ≈ 80` at `255`-bit primes), `338-A/340-A` (exact theta identities: `\|T\|_1 = \|\tilde T\|_1 = p`, `T\tilde T(λ) = 2^{-64}\tilde T(2λ)`, `\langle T,\tilde T\rangle = p2^{-64}`), `338-B` (**a proved no-go**: square-root cancellation fails for ternary-cube Weyl sums by `≥ 17` bits — the trivial quadruples `19^{64}` forbid it), and `114-A`'s first-shell cancellation `N_1(\tilde𝔭) = N_1(ℤ^h) = 2h`; (C) **what we borrow, and the one we refuse**: Amoroso–Dvornicich's height gap (the kissing ladder, dead at `w = 20`), CDPR's log-unit basis, BKZ+enumeration — and **Banaszczyk/smoothing, which would likely work and is declined by discipline**, since `(H)` is a smoothing-parameter statement for `𝔮𝔭` in disguise and `287-A`'s achievement was to be Banaszczyk-free

**2026-08-19.** Synthesis; no computation run. Instruction: what lattice problems does our
program touch? Supersedes nothing in `LATTICE_TRANSFER.md` (round 312 — the *transfer* ledger:
what we give to LWE/BDD/SIVP/CVP/SVP, and the verdict "nothing for generic lattices"); this round
adds the **post-337** material and the three-register organization. Tags: **[cited]**,
**[fresh]** = this round's identifications, elementary but unaudited.

---

## A. The problems the prize *is* — five names for one question

The object: `𝔭 = \{ε ∈ ℤ^{128} : \sum_i ε_iα^i ≡ 0 \pmod p\}`, a sublattice of `ℤ^{128}` of index
`p ≈ 2^{255}`, equal to the ideal `(p, ζ-α) ⊂ ℤ[ζ_{256}]` in the coefficient embedding.

| register | the question | note |
|---|---|---|
| **`ℓ_∞`-SVP** | is `λ_1^{(∞)}(𝔭) ≤ 1`? | **[fresh identification]** ternary = `\|ε\|_∞ ≤ 1`, so the campaign's certificate is exactly the infinity-norm shortest-vector decision — the norm for which SVP is **NP-hard** (van Emde Boas 1981) **[flagged]**, unlike `ℓ_2` |
| **cube emptiness** | is `𝔭 ∩ \{0,\pm1\}^{128} = \{0\}`? | the lattice-point-in-a-box problem; the *counting* version `\#(𝔭 ∩ C)` is the theta the gate sums |
| **ternary Ring-SIS** | `\mathbf a = (1,α,\dots,α^{127})`, `q = p`, solutions ternary, `β = 4` | the **deployed post-quantum ring**, in the *easy* direction (certify absence for one instance) — the self-reference of 301-A |
| **modular knapsack** | `\sum ε_iα^i ≡ 0 \bmod p`, `ε ∈ \{0,\pm1\}^{128}` | Lagarias–Odlyzko density `n/\log_2 p = 128/255 = 0.502` — **low density**, where lattice attacks provably *find* solutions (LO `< 0.6463`, CJLOSS `< 0.9408`) **[flagged]** |
| **theta / Gaussian mass** | `\sum_{ε ∈ 𝔮𝔭∖0,\ \text{tern}} 2^{-w(ε)} ≤ 0.918` | 287-B; and by 338-C its spike side is a **dual** small-value problem |

> ### **[fresh] The direction is everything.** Every standard instrument in this list — LLL, LO/CJLOSS
> at our density, BKZ, sieving, the Ideal Lattice Challenge's whole toolkit — is built to **find**
> a short/ternary vector when one exists. We must **certify that none does**, for one named
> instance, where the heuristic count is `3^{128}/p = 2^{-52.1}` (i.e. there is almost certainly
> nothing to find). *Exclusion is not search run backwards*: it needs either a proof (the AM–GM
> certificate, which reaches only `\|ε\|^2 ≥ 15.83` at the root — §B), or an exhaustive
> enumeration with a proof-grade GSO (`2^{28.63}` nodes at `W = 16`, inert for the mass — R329),
> or the mass statement `(H)`.

## B. What we give back — the ledger of exportable facts

| result | statement | why it is of independent interest |
|---|---|---|
| **132-A** | for any fractional ideal `I` of `ℚ(ζ_N)`, `ι(I)` is **semistable**; hence `p^{-1/128}𝔭` is a *stable* covolume-1 lattice | **verifies RSD's hypothesis for a natural family.** The Regev–Stephens-Davidowitz conjecture (`ℤ^n` maximizes Gaussian mass among stable lattices; proved to rank 32 unimodular by Kominers) applies verbatim to cyclotomic ideal lattices because of this. Non-example included: real quadratic ideal lattices are *unstable* — the roots of unity do real work |
| **337-B** | `λ_1^{(∞)}(L_h) ≥ 2` — no nonzero ternary vector — whenever `h\log_2 h < 2\log_2 p` (AM–GM: `\|ε\|^2 ≥ p^{2/h}` vs `\|ε\|^2 ≤ h`) | **[fresh as a lattice statement]** an *unconditional* `ℓ_∞` lower bound for the entire family of cyclotomic relation lattices, with an explicit horizon (`h ≈ 80` at `255`-bit primes). It also *replaces* three exhaustive computations (`h ≤ 32`, R311/R312) with a two-line proof |
| **338-A, 340-A** | `\|T\|_1 = \|\tilde T\|_1 = p` **exactly**; `T(λ)\tilde T(λ) = 2^{-64}\tilde T(2λ)`; `\langle T,\tilde T\rangle = p\,2^{-64}` | exact identities for weighted ternary Weyl products over a multiplicative orbit — the `\|·\|_1` ones are *equivalent* to cleanliness, so they are theta identities with arithmetic content |
| **338-B** | `\max_{λ≠0}\|T_1(λ)\| ≥ 19^{16} = 2^{68} ≫ 3^{32}` | **a proved no-go**: square-root cancellation is **false** for ternary-cube Weyl sums, at every admissible prime, because the cube's own coordinatewise quadruples force `\sum_λ T_1^4 ≥ p·19^{64}`. Worth knowing to anyone who would conjecture such a bound |
| **114-A** | `\#\{r ∈ 𝔭 : \|r\|^2 = 16\} ≤ 512`; and `N_1(\tilde𝔭) = N_1(ℤ^h) = 2h` | kissing numbers of ideal lattices are **torsion orbits** (via the Amoroso–Dvornicich height gap), and the first shell **cancels** against `ℤ^h` — the reason kissing-number technology certifies exactly the shell that drops out |
| **Lemma P** (R308) | shortest-in-a-norm-class is unique up to torsion, `29\%` margin | a sharpening of the CDPR picture inside a norm class |

## C. What we borrow — and the one we refuse

- **Amoroso–Dvornicich** (height gap in `ℚ(ζ_N)`): powers the kissing bounds; the ladder it
  supports **dies at `w = 20`**, where the margin `0.234` crosses `\frac{\log 5}{12} = 0.134`
  (338-D).
- **CDPR / Biasse–Song** (cyclotomic-unit log-embedding): the log-unit lattice reduction, a CVP
  one dimension-order down (R308/R311's Algorithm S, T3 in `LATTICE_TRANSFER`).
- **BKZ + Fincke–Pohst**: the enumeration certificate, `2^{28.63}` nodes at `W = 16` — **float
  GSO, so a computation and not yet a proof** (HANDOFF §11).
- **Banaszczyk / the smoothing parameter — declined.** By 338-C the spike set of `T` is the
  near-zero set of the *dual* level-64 lattice, so `(H)` **is a smoothing-parameter statement for
  `𝔮𝔭` in disguise** — `η_ε(L)` small ⟺ dual has no short vectors ⟺ theta flat. The campaign
  keeps it off the critical path because 287-A's achievement was to be **Banaszczyk-free**
  (R303 §1); it remains the standing backup that "would likely work for a theta bound"
  (HANDOFF §6). **[fresh: naming `(H)` as a smoothing statement]**

## D. What we do *not* touch [cited: LATTICE_TRANSFER, R312]

Generic **SVP** (Goldstein–Mayer / the SVP Challenge), plain **LWE** (the Darmstadt LWE
Challenge), generic **SIVP**, generic **CVP/BDD**: **nothing transfers.** All four of our levers
— the norm window, the fold, the log-unit reduction, the flatness objective — are supplied by
the *ring*, and a generic lattice has no ring, no norm, no units. The Ideal Lattice Challenge is
the only posted challenge our structure fits, and R312/`IDEAL_LATTICE_CHALLENGE.md` measured
that we have **no edge on its Hall of Fame** (the log-unit route's approximation factor
`2^{\tilde O(\sqrt d)}` is hopeless against the posted `δ = 1.0069`). One asymmetry worth
repeating: **our lattice is a `ℤ^h`-cousin, not a Leech** (Hermite axis: `ℤ^h = 1 < \tilde𝔭 ≈
e^γ ≪ BW_{128} = 8`), so extremal/magic-function technology was never going to apply.

## E. Status

```
IS          l_infty-SVP / cube emptiness / ternary Ring-SIS / density-0.502 modular knapsack /
            theta -- one named instance, and always in the CERTIFY-ABSENCE direction
GIVE        132-A (RSD hypothesis verified for ideal lattices); 337-B (unconditional l_infty
            bound for the family, horizon h log h < 2 log p); 338-A/340-A (exact theta
            identities); 338-B (proved no-go for sqrt-cancellation of ternary Weyl sums);
            114-A (kissing = torsion orbits; first shell cancels z^h)
BORROW      Amoroso-Dvornicich (ladder dead at w=20); CDPR log-unit CVP; BKZ+FP (float GSO,
            not yet proof-grade)
REFUSE      Banaszczyk/smoothing -- and (H) IS a smoothing statement for q*p; declined by the
            Banaszczyk-free discipline, retained as the standing backup
DON'T       generic SVP, LWE, SIVP, CVP/BDD: nothing transfers (R312); no edge on the Ideal
TOUCH       Lattice Challenge Hall of Fame
OPEN        (H)/287-B; T3; T4; T5; PrizeFieldInhabited
```

## Fences

§A's `ℓ_∞`-SVP identification is definitional (ternary ⟺ `\|·\|_∞ ≤ 1`); the van Emde Boas
NP-hardness attribution and the LO/CJLOSS density thresholds are **flagged** (from memory, not
re-verified), and the knapsack density is the LO *analogue* for `\{0,\pm1\}` coefficients, not
the literal `\{0,1\}` definition. §B's 132-A, 114-A, Lemma P rows are cited to their rounds with
their own fences (132-A verified numerically on 12 lattices, 0 violations); 337-B inherits its
ternary-only scope and the height-2 residual stratum; 338-B's `19^{64}` counts only
coordinatewise quadruples (so the no-go is conservative). §C's smoothing identification is a
naming of 338-C's transference, not a proof that `(H)` and a smoothing bound are equivalent — the
transference is one-directional as proved. §D is R312's verdict, unchanged. No computation was
run; every number is either cited or hand arithmetic (`128/255 = 0.502`, `19^{16} = 2^{67.97}`,
`3^{128}/p = 2^{-52.1}`).

**The prize is not proved.** But its lattice identity is now stated in one place: it is
infinity-norm SVP on one cyclotomic ideal lattice, asked in the direction nobody builds tools
for — and what the campaign has to give the lattice world in exchange is a stability theorem, an
unconditional infinity-norm bound for the whole family, four exact theta identities, and one
proof that a natural cancellation conjecture is false.
