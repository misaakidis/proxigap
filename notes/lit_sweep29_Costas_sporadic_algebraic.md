# Lit sweep #29: Costas arrays — sporadics vs algebraic (Welch / Lempel–Golomb)

*2026-07-21. Ask.* Partial results toward “all Costas arrays of sufficiently large
order are algebraic (Welch / Lempel–Golomb)”? Bound on non-algebraic
(sporadic) count? Nonexistence in a parameter range? Symmetry ⇒ algebraic?
Welch count vs multiplicative-subgroup structure in \(\mathbb F_p\)?
Authors: Golomb, Taylor, Drakakis, Rickard, Beard.

---

## Decisive answer

**No theorem** asserts that all large Costas arrays are algebraic. What exists is:

1. a **conjecture** that sporadics (and unpredictably emergent arrays) eventually
   vanish;
2. **exhaustive computational nonexistence** of sporadics at orders \(n=28\) and
   \(n=29\) (first such orders after \(n\le5\));
3. **forward** structural properties of algebraic families (anti-reflective /
   single periodicity for Welch; a Golomb odd-char constraint), but **no**
   converse that forces a Costas array with a given symmetry to be algebraic
   (anti-reflective is explicitly insufficient);
4. an **exact** formula for the size of the Welch family in terms of
   \(\varphi(p-1)\) and the cyclic group \(\mathbb F_p^\times\) — this is the
   multiplicative-subgroup link; it does **not** bound the sporadic count.

Bound \(\#\{\text{sporadic Costas of order }n\}\le\mathrm{poly}(n)\): **[NOT FOUND]**.

---

## Terminology (Taylor–Drakakis–Rickard)

| Class | Meaning |
|---|---|
| **Generated (G)** | Welch / Golomb algebraic constructions (and listed variants) |
| **Predictably emergent (PE)** | Systematic row/column deletions / expansions with a proved Costas guarantee |
| **Unpredictably emergent (UE)** | Heuristic transforms of algebraic arrays (incl. Rickard); must be checked |
| **Sporadic (S)** | Neither generated nor emergent — unexplained origin |

Cite. K. Taylor, K. Drakakis, S. Rickard, *Generated, emergent and sporadic Costas
arrays*, IMA Math. Signal Processing, 2008; refined in Drakakis–Iorio–Rickard,
AMC **5** (2011).

---

## 1. Conjecture: large order ⇒ only algebraic / PE

**Cite.** K. Drakakis, F. Iorio, S. Rickard, *The enumeration of Costas arrays of
order 28 and its consequences*, Adv. Math. Commun. **5** (2011), 69–86.

**Conjecture 1 (exact shape).** There exists \(N\in\mathbb N\) such that for all
\(n>N\), every Costas array of order \(n\) is either **G** or **PE**
(i.e. sporadic and UE eventually become extinct).

Same idea restated in Drakakis, *On the degrees of freedom of Costas permutations
and other constraints*, AMC **5** (2011), 435–…:

> There exists \(N\) such that no sporadic Costas array of order \(n\ge N\) exists.

**Status.** Open. Motivated by enumeration dynamics (sporadics dominate a “lobe”
\(7\lesssim n\lesssim25\), then collapse) and CFSG-style analogy in the order-28
paper — **not** a theorem.

**Open problem (Drakakis, arXiv:1102.5727, Problem 5).** Settle the status of
sporadic Costas arrays: finitely many? Or new general constructions?

---

## 2. Nonexistence / enumeration evidence

| Order | Sporadics? | Source |
|---|---|---|
| \(n\le5\) | None (all algebraic) | classical |
| \(6\le n\le26\) | Exist; often majority of \(C(n)\) | enumerations |
| \(n=27\) | **Exactly one** sporadic EC (Beard; Drakakis–Rickard–Beard et al., IEEE TIT 2008) | exhaustive |
| \(n=28\) | **Zero** — all 712 arrays G/emergent (\(672\) \(W_1\), rest Golomb variants) | Drakakis–Iorio–Rickard, AMC 2011 (~70 CPU-years) |
| \(n=29\) | **Zero** new/sporadic (16 arrays are Rickard-emergent, previously known) | Drakakis–Iorio–Rickard–Walsh, AMC 2011 (~367 CPU-years) |
| \(n\ge30\) | Exhaustive status **unknown**; Beard databases list **generated** arrays to order \(\sim1030\), not full enumerations | Beard IEEE DataPort |

**Exact statement (order 28).** “All arrays found are accounted for by the Golomb
and Welch construction methods, making 28 the first order (larger than 5) for
which no sporadic Costas arrays exist.”

This is **computational nonexistence at fixed \(n\)**, not a theorem for an
infinite parameter range. Existence of *any* Costas array remains open for
\(n=32,33\) (and other gaps).

---

## 3. Bounds on the number of sporadics

| Bound | What it says | Sporadic poly(\(n\))? |
|---|---|---|
| Trivial \(C(n)<n!\) | all Costas | No |
| Best published \(C(n)\) upper bounds (open problems §4.2; Blokhuis–Tiersma radar-array style) | still asymptotically \(C(n)/n!\not\to0\) only weakly improved | **No** dedicated sporadic bound |
| Degrees-of-freedom heuristics (Drakakis AMC 2011) | Costas constraints kill almost all permutations; supports extinction conjecture | Heuristic, not theorem |

**Theorem bounding \(\#S(n)\) by \(\mathrm{poly}(n)\) (or even \(o(C(n))\)):** **[NOT FOUND]**.

Drakakis (arXiv:1102.5727): “Virtually all published results concern algebraically
constructed Costas arrays. Almost nothing is known about sporadic Costas arrays.”

---

## 4. Structural theorems: symmetry ⇒ algebraic?

### Forward (algebraic ⇒ symmetry) — **FOUND**

- **Welch \(W_1\):** single periodicity (cyclic column shifts stay Welch); **anti-reflective
  (glide) symmetry** \(f(i)+f(i+(p-1)/2)=p\). Golomb–Taylor 1984; textbooks.
- **Golomb \(G_2\) odd characteristic:** Drakakis, *A structural constraint for Golomb
  Costas arrays*, IEEE TIT **56** (2010) — necessary identity analogous to
  anti-reflection.
- **When algebraic arrays are (matrix) symmetric:** Drakakis–Gow–O’Carroll, *On the
  symmetry of Welch- and Golomb-constructed Costas arrays*, Discrete Math. **309**
  (2009): Welch never symmetric for \(p>5\); Golomb symmetric iff Lempel
  (\(\alpha=\beta\)) or a rarer extension case (dense Golomb rulers).

### Converse (symmetry ⇒ algebraic) — **[NOT FOUND] / blocked**

Drakakis open-problems survey (inverse problems §6):

> Most publications prove “if in family \(F\) then property \(P\)”. There are very
> few, if any, of the form “if property \(P\) then in family \(F\)”.

Concrete:

- **Anti-reflective \(\not\Rightarrow\) Welch:** database contains **sporadic**
  anti-reflective arrays (explicitly stated).
- **Single periodicity \(\Rightarrow\) Welch?** No counterexample known; odd order
  cannot be singly periodic. Open whether single periodicity characterizes \(W_1\)
  (quoted as open from Golomb–Taylor / survey).

**Jedwab–Wodlinger** (*Structural properties of Costas arrays*, 2014): structural
constraints **inside** algebraic families (e.g. mirror pairs in Welch/Golomb) —
not a classification forcing arbitrary Costas arrays to be algebraic.

**Verdict.** No theorem “Costas + [symmetry] \(\Rightarrow\) Welch/Lempel–Golomb.”

---

## 5. Welch count and multiplicative subgroups in \(\mathbb F_p\)

**Construction (exact).** For prime \(p\), primitive root \(\alpha\in\mathbb F_p^\times\),
shift \(c\in\{0,\ldots,p-2\}\):
\[
f(i)\;=\;\alpha^{i+c}\bmod p\qquad(i=1,\ldots,p-1)
\]
is a Costas permutation of order \(n=p-1\) (exponential Welch). Logarithmic Welch =
transpose. Together: the \(W_1\) family.

**Count (exact).**
\[
\#\{W_1\text{-arrays of order }p-1\}\;=\;2(p-1)\,\varphi(p-1).
\]
(\(p-1\) choices of \(c\); \(\varphi(p-1)\) primitive roots; \(\times2\) for exp/log,
disjoint for \(p>5\).)

**Multiplicative-subgroup link — yes, definitional.**

- The ambient group is the **full multiplicative group** \(\mathbb F_p^\times\cong C_{p-1}\).
- The map \(i\mapsto\alpha^i\) is the discrete exponential isomorphism
  \(\mathbb Z/(p-1)\mathbb Z\to\mathbb F_p^\times\).
- The Costas property for Welch is the statement that this exponential / discrete-log
  permutation has distinct difference vectors — a theorem about the cyclic
  multiplicative group of the prime field.
- The **size** of the Welch family is governed by \(\varphi(p-1)\), i.e. the unit group
  of \(\mathbb Z/(p-1)\mathbb Z\) (how many generators of \(\mathbb F_p^\times\)).

**What this is not.** It does **not** give a bound on the number of *sporadic*
(non-Welch/non-Golomb) Costas arrays. For orders \(n=p-1\), the Welch family already
supplies \(2n\,\varphi(n)\) algebraic arrays; whether additional sporadics exist at
such orders is settled only for small enumerated \(n\) (e.g. \(n=28=29-1\): zero
sporadics; \(n=16,18,\ldots\): often many).

Subgroup variants (Costas on proper subgroups of \(\mathbb F_p^\times\), or
composite-order Welch-like maps): not the classical \(W_1\) count; no theorem found
that “sporadic density tracks subgroup index.”

---

## Headline table

| Question | Status | Citation anchor |
|---|---|---|
| All large Costas algebraic? | **Conjecture** (open) | Drakakis–Iorio–Rickard AMC 2011 Conj. 1 |
| Bound \(\#\)sporadics \(\le\mathrm{poly}(n)\)? | **[NOT FOUND]** | Open problems arXiv:1102.5727 §3.2.3 / §4.2 |
| Nonexistence in a range? | Exhaustive: no sporadics at \(n=28,29\); one at \(27\) | TIT 2008; AMC 2011×2 |
| Symmetry ⇒ algebraic? | Forward yes; converse **[NOT FOUND]** (anti-reflective fails) | DGO 2009; Drakakis TIT 2010; open problems §6 |
| Welch ↔ \(\mathbb F_p^\times\)? | **Yes** — construction + count \(2(p-1)\varphi(p-1)\) | Golomb–Taylor 1984; surveys |

---

## Programme relevance (if any)

Costas “sporadic vs algebraic extinction” is a **combinatorial analogy** to the
project’s char-\(0\) vs mod-\(p\) gas / sporadic orbits — same *language*, different
object. Do **not** cite Costas conjectures as evidence for \(\mathrm{poly}(n)\) gas
bounds; they are themselves open and only computationally supported to \(n=29\).

---

## Bibliography

1. S. Golomb, *Algebraic constructions for Costas arrays*, JCTA **37** (1984).
2. S. Golomb, H. Taylor, *Constructions and properties of Costas arrays*, Proc. IEEE
   **72** (1984).
3. K. Taylor, K. Drakakis, S. Rickard, *Generated, emergent and sporadic Costas
   arrays*, IMA 2008.
4. K. Drakakis, S. Rickard, J. Beard et al., *Results of the enumeration of Costas
   arrays of order 27*, IEEE TIT **54** (2008).
5. K. Drakakis, F. Iorio, S. Rickard, *Enumeration of Costas arrays of order 28…*,
   AMC **5** (2011), 69–86. **(Conjecture + zero sporadics at 28)**
6. K. Drakakis, F. Iorio, S. Rickard, J. Walsh, *Enumeration… order 29*, AMC **5**
   (2011), 547–553.
7. K. Drakakis, *Open problems in Costas arrays*, arXiv:1102.5727.
8. K. Drakakis, *Degrees of freedom of Costas permutations…*, AMC **5** (2011).
9. K. Drakakis, R. Gow, L. O’Carroll, *Symmetry of Welch- and Golomb-constructed
   Costas arrays*, Discrete Math. **309** (2009).
10. K. Drakakis, *A structural constraint for Golomb Costas arrays*, IEEE TIT **56**
    (2010).
11. J. Jedwab, J. Wodlinger, structural Costas paper (2014).
12. J.K. Beard, Costas database / enumeration to order 1030 (IEEE DataPort; generated,
    not full search past 29).
