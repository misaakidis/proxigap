# Part 3 — the instantiation: where we stand, and the elegant chain

**2026-08-20.** Companion to `PAPER_PART1_CHAINS` / `PAPER_PART2_CHAINS`, rewritten after
rounds 390–404. Part 3 instantiates the general theory at the prize's own instance and states
what is unconditional. The chain below is the one the paper should carry: **ten steps, each an
identity or a one-line inequality, no arithmetic estimates anywhere.**

---

## 0. Where we stand

| # | item | status |
|---|---|---|
| 1 | attacks at every rate (existential half) | **proved, unconditional** (R372) |
| 2 | pigeonhole collapse `ε_{pg} = ε_{ca}` | **proved, machine-checked** (R370) |
| 3 | translation, voted channel, vote cap | **proved** (390-A/B) |
| 4 | one witness ⟹ one stray pair | **proved** (392-A) |
| 5 | window determinant `=` Plücker sum; cylinders `=` vote | **proved** (396-A, 398-A) |
| 6 | vote stratum certifies `c = 0` only | **proved** (397-C) |
| 7 | strays live in member dust-lists (no window sums) | **proved** (398-B) |
| 8 | norm identity `e(x)e(-x) = P(x^2)`; the two cases | **proved** (402-A) |
| 9 | pair-free ⟹ adjacency automatic, values eliminated | **proved** (402-B) |
| 10 | coupling `=` base species over `𝔽^2`; one window one pair | **proved** (395-A/B) |
| 11 | rung halving with ceiling `a' = ⌈(a-g^\ast)/2⌉` | **proved** (396-C, 400) |
| 12 | two descents; raw closure `\binom{64}{33}`; total `2^{109.5} < 2^{127}` | **proved** (400) |
| 13 | weight floor `w ≥ p^{2/d}`; `N_0(p) = 0` for `p > (n/4)^{n/4}` | **proved** (404-D) |
| 14 | `N_0(p) ≤ 2^{26.5}` off `≤ 2^{182.5}` primes | **proved** (386, sparse box) |
| — | **Keystone (A): pair-free support census** | **OPEN** |
| — | **Keystone (B): case-B sporadicity** | **OPEN** |
| — | **named-prime dirt: `𝔭` has no ternary vector of weight `≤ n/4`** | **OPEN** (finite, certifiable) |
| — | routing bookkeeping composed level-uniformly | clerical |
| — | Lean: O2, kernel certificate | clerical |

Everything from the problem statement down to the three open items is proved, elementary, and
prime-free.

---

## 1. The chain

> **P0 — the instance.** `𝒞 = RS[𝔽, μ_n, κ]`, `n = 256`, `κ = 128`, `δ^\ast = (n/2 - 2)/n`,
> threshold `s = κ + 2`, allowance `ε^\ast|𝔽|`.

> **P1 — the radius is a cell count.** `δ^\ast = (n/2-2)/n` says exactly: *a word at the
> answer radius leaves at least two antipodal cells untouched.* [P2 §fold; 402-B]
> — the answer point is read on the tree, not on the metric; this is what makes the rest
> combinatorial.

> **P2 — the attack (existential half).** At each rate `2^{-t}` an explicit word realizes the
> radius, so capacity `≤ δ^\ast`. *Unconditional, every admissible field, every rate.*

> **P3 — one lemma (subtraction).** *Two objects certified by one witness differ by a codeword
> with more zeros than its degree allows; hence they coincide.* Instances: challenges, stray
> pairs, words, pairs over `𝔽^2`, ternary vectors mod `𝔭`. Alphabet-free, domain-free,
> characteristic-free — **the only lemma in the paper.**

> **P4 — the collapse.** `\binom ns < |𝔽|` ⟹ every close set certifies one challenge ⟹
> `ε_{pg} = ε_{ca}`: only correlated lines matter.

> **P5 — translation and the vote kill.** Translating by the certified codeword pair makes both
> words *dust* (weight `≤ n/2 - 2`). The window determinant is the Plücker sum
> `\sum (t'-t)κ_{t,t'}/(w'(t)w'(t'))`; its cylinders are exactly the vote classes
> (`κ ≡ 0`, two substitutions); and a vote window's certified codeword has `≥ s > κ-1` zeros,
> hence vanishes. **The vote stratum contributes only the `≤ n/2-2` voted challenges.**

> **P6 — the norm identity.** `\;e(x)\,e(-x) = P(x^2)\;`: the fold norm form is the word times
> its antipodal twist. Therefore `P ≡ 0` on `μ_{n/2}` **iff** the support is pair-free. Two
> cases, characterized — never enumerated.

> **P7 — Case B: fold twice and count.** `P ≢ 0` ⟹ `f^\ast + g^\ast ≤ κ - 1` and
> `2f^\ast + g^\ast ≥ s` ⟹ `f^\ast ≥ 3`: the folded pair is window-determined, and the fold is
> a linear isomorphism, so the count descends. The rung halves with a ceiling, so the descent
> may be repeated; **two descents suffice**, because `\binom{n/4}{κ/4+1}` is already far below
> the allowance while `\binom{n/2}{κ/2+1}` is not.

> **P8 — Case A: the values disappear.** Pair-free support ⟹ zeros `= κ + f^\ast`, so
> *adjacency is automatic* (`f^\ast ≥ 2` is the answer radius, P1), and the word is determined
> by its support inside the coset: **the census becomes a census of supports** — the ternary
> cube cut by `f^\ast` consistency conditions. In characteristic `0` its solutions are the
> reflection/antipodal families, of cardinality `(3^{n/4}+1)/2`. **[Keystone]**

> **P9 — the field enters exactly once.** A support is a ternary vector
> `α = \sum_c ε_cζ^{a_c}`; the canonical embedding of a `2`-power cyclotomic field is
> orthogonal on the power basis, so `\|α\|^2_{\rm can} = d\,w`, and AM–GM against
> `p ≤ |N(α)|` gives the **weight floor `\;w ≥ p^{2/d}`**. Hence `N_0(p) = 0` whenever
> `p > (n/4)^{n/4}`, and `N_0(p) ≤ 2^{26.5}` off an explicit thin set otherwise.

> **P10 — the assembly.**
> `\;\#\{\text{bad }γ\} ≤ \underbrace{(n/2-2)}_{\text{P5}} + \underbrace{(1+N_0)\tfrac{3^{n/4}+1}{2}}_{\text{P8+P9}} + \underbrace{42\bigl[(1+N_0)\tfrac{3^{n/8}+1}{2} + 21κ\binom{n/4}{κ/4+1}\bigr]}_{\text{P7}} \;<\; ε^\ast|𝔽|.`
> At the prize: `2^{109.5} < 2^{127}`, margin `17.5` bits.

> **Theorem.** With P8's classification and P9's floor, `δ^\ast_{\rm mca} = δ^\ast_{\rm list} = (n/2-2)/n` exactly, at every rate of the menu.

---

## 2. Why the chain is elementary

Four tools, and nothing else:

1. **subtraction** (P3) — degree beats zeros;
2. **the fold** (P1, P6, P7) — a linear isomorphism halving domain, dimension and rung;
3. **two identities** — the Plücker sum (P5) and the norm form (P6) — which *characterize* the
   two exceptional species instead of enumerating them;
4. **one inequality with an identity behind it** (P9) — orthogonality plus AM–GM.

No estimates, no analytic number theory, no character sums. The three places of the cyclotomic
field appear as three jobs: `𝔮` builds the tree (the fold), `∞` supplies the box (P9), `p` asks
the question.

## 3. The three statements Part 3 should carry

* **Theorem A (unconditional, all rates).** Capacity `≤ (n/2-2)/n` for every admissible field.
* **Theorem B (unconditional above the floor).** For `p > (n/4)^{n/4}`, the universal half holds
  modulo the Keystone alone — no dirt, no exceptional set.
* **Theorem C (the instance).** At the prize, `\#\{\text{bad }γ\} ≤ 2^{109.5} < 2^{127}`, hence
  `δ^\ast_{\rm mca} = 126/256`, modulo the Keystone and the named-prime floor — the latter a
  finite lattice certificate (`λ_1(𝔭)` in the canonical embedding against `\sqrt{d\,n/4}`).

## 4. What remains to close the prize

```
(1) Keystone (A): the pair-free support census -- prime-free, no field values.
(2) Keystone (B): case-B words are sporadic  -- prime-free, hard degree constraints.
(3) Named-prime dirt: p has no ternary vector of weight <= n/4.  Finite and certifiable;
    unconditional above (n/4)^{n/4}; thin exceptional set otherwise.  NOT closable by
    boxes at the prize's own p (128-bit deficit -- a barrier, quantified).
(4) Bookkeeping: two routing branches composed once, level-uniformly.
(5) Lean: O2; the kernel certificate.
```

(1) and (2) are one classification each — the completeness half of statements whose existence
half the corpus proved. (3) is a computation. (4)–(5) are clerical. **Nothing else is open.**

## Fences

The chain's steps carry the statuses of §0: P1–P7 and P9–P10 are proved as displayed; P8 is
the Keystone and is assumed. The `\binom{n/4}{κ/4+1}` closure of P7 is verified at the prize's
numbers and asserted rate-uniformly. Theorem B's "modulo the Keystone alone" uses P9's floor
at `w = n/4`, i.e. it covers cores of weight up to the ladder's own; heavier configurations
are covered by the same floor with their own `w`. Theorem C's certificate is specified, not
computed.

**The prize is not proved.** But Part 3 now has a chain a reader can hold in one hand: the
radius is a cell count, one lemma runs the whole reduction, two identities name the only
exceptional species, the fold does the descending, and the field is asked exactly one question
— whether its prime ideal contains a short ternary vector.
