# THE PRIZE — ROUND 400 (analytic; the audit, and the last arm drops): **not yet — after 399 one arm remained open, the word-rung adjacency (`≤ 2^{121.6}` demanded) — and it closes the way everything else closed: drop, drop, count — the adjacent codewords inject through the fold into level-1 coset pairs (alphabet-blind one-window-one-pair, 395-A), the level-1 raw census misses by `2.5` bits (`\binom{128}{65} = 2^{124.15}` — **the corpus's crystal constant, revealed: the crystal was the level-1 window space all along**, which is why the ladder telescoped to exactly that number), so one more drop — available because the rung-halving law carries a ceiling, `a' = ⌈(a-g^\ast)/2⌉`, and `a = 1` persists on the pure-pair branch (refinement notice added to 396) — lands on level 2 where the RAW pigeonhole wins with `47` bits of room: `\binom{64}{33} = 2^{60.6} ≪ 2^{108}`; the assembled census is `\;\#\text{bad }γ ≤ 126 + 525·2^{100.44} + 42·\bigl[525·2^{49.7} + 2^{11.4}·2^{60.6}\bigr] = 2^{109.5} < 2^{127}\;` — margin `17.5` bits, every constant displayed, valid at every admissible prime and prime-free throughout — and YES, the answer to the third question is yes: every arrow in the chain is an instance of the CA proof — 331-A1 at the line, 393-B/395-A at the word and pair (subtraction is alphabet-blind), 399 at the dirt (the three places fill the slots), and the terminal step is literally the pigeonhole collapse's counting lemma — **the MCA proof is the CA lemma applied along the fold tree until the trivial census closes**; what remains is write-up-grade: no open question of unidentified difficulty stands anywhere in the universal half** — **(400-A, the audit)** proved: the line rung (398-C, domain-free), the coupling (395), the schedule (396 + today's ceiling), the cylinders (398-A), the dirt at every admissible prime (399, `N_0 ≤ 524`), the existential half (R372); owed before today: the sporadic adjacency; owed after today: only the fenced write-ups; **(400-B, the two drops)** adjacency → pairs: `c \mapsto (c_e, c_o)` is injective (Maschke) and the pair sits in the level-1 coupled coset, so `A_0 ≤ I_1`; `I_1 ≤ 525·\mathrm{ladder}_1 + B_1·I_2` (`\mathrm{ladder}_1 = (3^{32}+1)/2 = 2^{49.7}`, `B_1 = 21·127 = 2^{11.4}`: vote cap and norm-form roots at level 1); `I_2 ≤ \binom{64}{33} = 2^{60.6}` **raw** — one window, one pair, nothing else needed; the descent stops at level 2 and the `n = 8` base **retires from the census** (it remains only inside the scheduled bookkeeping); **(400-C, the number)** `\;2^{109.47} < 2^{127}\;` — the ladder term `525·(3^{64}+1)/2` dominates everything below it by `30+` bits; **(400-D, one proof, five instances)** the paper's architecture is now one sentence: *subtract, rigidify, count — at the line, the word, the pair, the dirt, and the base*

> **SUPERSEDED IN ROUND 417 (2026-08-20; audit F1/F3/F6, LANDING_DIGITAL §8).** The census
> constant `2^{100.44}` is the *antipodal* ladder; the `n = 32` exhaustive run confirms the
> extremal line tracks the **crystal** `\binom{n/2}{n/4-1} = 2^{124.15}`. The `17.5`-bit margin
> is withdrawn; the honest margin is `2.2`–`2.85` bits. The two-drop descent (with its coset/line
> currency mismatch F3 and the `B_1` level slip F6) is replaced by the two-branch assembly of
> R417. The crystal identification (`2^{124.15} = \binom{128}{65}`) stands and is central.

> **QUALIFIED IN THE WRITE-UP (2026-08-20, WRITEUP_MCA_20260820.md §§9–10).** With R399
> retracted, "at every admissible prime" downgrades to: at every admissible prime with
> `N_0(p) ≤ 2^{26.5}` — which is all but `≤ 2^{182.5}` of them (R386), all `p > 2^{1024}`
> (R388), and all ternary-generic fields. The structural chain of this round (the two drops,
> the raw closure at level 2, the crystal identification `2^{124.15} = \binom{128}{65}`, the
> ceiling) is unaffected; the census reads `(1+N_0(p))·2^{100.44}(1+o(1)) < 2^{127} \iff
> N_0(p) ≤ 2^{26.5}`. The ladder identification is isolated as the Keystone Lemma (write-up
> §8).

**2026-08-20.** Analytic; the descent arithmetic verified numerically (levels, caps, censuses,
total). Answers the three questions in order. Sources: 331-A1, 390-B, 392-A, 393-B/C, 395-A/B,
396-C (+ ceiling), 398-A/C, 399, R372, R365 (ladder counts).

---

## 1. 400-A — the audit: what stands, what stood open

```
PROVED (prime-free unless noted):
  existential half: both capacities <= 126/256, all admissible fields      (R372)
  pigeonhole collapse eps_pg = eps_ca                     (machine-checked, R370)
  line rung: bad gamma <= 126 + ladder(1+N_0) + 42*A_0    (398-C; domain-free)
  cylinders = vote, exactly; vote certifies c = 0         (398-A, 397-C)
  coupling: pairs cost one window                         (395-A/B)
  schedule: a' = ceil((a-g*)/2)                           (396-C + 400 ceiling)
  dirt: N_0(p) <= 524 at EVERY admissible prime           (399; p enters as p > 2^254 only)
OPEN BEFORE THIS ROUND:
  the sporadic adjacency A_0 <= 2^121.6                   (word rung)  <- closes today
```

So the direct answer: **MCA was not yet proved** — one arm remained. It drops.

## 2. 400-B — the two drops, and where the raw census wins

**Drop 1 (word → pair).** A sporadic adjacent codeword `c` has `e = w_γ - c` of weight
`≤ 126`; the fold sends `c \mapsto (c_e, c_o)` injectively into the level-1 coupled coset of
the folded pair (393-C, 395-A): `\;A_0 ≤ I_1`. The level-1 raw window census is

> `\;\binom{128}{65} = 2^{124.15}\;` — **the crystal constant of the corpus, identified**: the scheduled ladder telescoped to exactly `2^{124.15}` because the cell-closed stratum fills the level-1 window space; but the demand here is `≈ 2^{121.6}`: raw counting misses by `2.5` bits. One more drop is needed — and exactly one.

**The ceiling (refinement of 396-C, notice added).** `f^\ast ≥ ⌈(s-g^\ast)/2⌉` gives
`a' = ⌈(a-g^\ast)/2⌉`: from `a = 1` the pure-pair branch keeps `a = 1` at every level — the
certificate lemma (`|S| ≥ κ+1`) never dies on the main branch; singles spend the rung and
route to the caps, as before. The line arm survives *at least* `t` levels, indefinitely on
the pure-pair branch.

**Drop 2 (pair → pair, one level down).** `I_1 ≤ 525·\mathrm{ladder}_1 + B_1 · I_2` with
`\mathrm{ladder}_1 = (3^{32}+1)/2 = 2^{49.7}` (R365's law at `n = 128`), `N_0`-at-level-1
`≤ 524` (399 gets *easier* down the tower: the box shrinks to `|N| ≤ 64^{32} = 2^{192}`,
differences `≤ 2^{256}`, threshold `V^\ast = 2` — a single shared cell already collapses),
and `B_1 = 21·127 = 2^{11.4}` (level-1 vote cap `⌊63/3⌋`, norm-form roots). Then:

> ### `\;I_2 ≤ \binom{64}{33} = 2^{60.6}\;` — **raw**: one window determines one pair (`s_2 = 33 ≥ κ_2 = 32`), and the window space at level 2 sits `47` bits inside the running demand `≈ 2^{108}`. The descent stops. The `n = 8` base retires from the census.

## 3. 400-C — the assembled number

> ### `\;\#\{\text{bad }γ\}\;≤\;126 \;+\; \underbrace{525·\tfrac{3^{64}+1}{2}}_{2^{109.47}} \;+\; 42·\Bigl[\underbrace{525·\tfrac{3^{32}+1}{2}}_{2^{58.7}} + \underbrace{2^{11.4}·\binom{64}{33}}_{2^{72.0}}\Bigr] \;=\; 2^{109.47}\bigl(1 + 2^{-32}\bigr)\;<\;2^{127} = ε^\ast|𝔽|`

Margin **`17.5` bits**, every constant displayed, at every admissible prime, prime-free
throughout (`p` appears once, as `p > 2^{254}` inside 399's box). The dominant term is the
ladder times the dirt allowance — the census theorem's shape, now with both factors proved.

## 4. 400-D — yes: point to the CA proof

| arrow | instance of the template |
|---|---|
| line rung: one window, one stray pair | 392-A = 331-A1 lifted (subtract, `> 127` zeros) |
| word/pair rung: one window, one pair | 393-B/395-A (subtraction is alphabet-blind) |
| vote kill: `c = 0` | rigidity slot (`≥ 130 > 127` zeros) |
| dirt: one pattern, one dirt | 399 (subtract at `p`, rigidify at `𝔮, ∞`, count on the tree) |
| terminal census: `\binom{64}{33} <` demand | the pigeonhole collapse's own counting slot |

**The MCA proof is the CA lemma applied along the fold tree until the trivial census closes.**
The rung budget `a` is what pays for the descent; the smooth domain is what provides the tree;
the field appears only through its size. That is the paper's architecture, in one sentence.

## 5. Status

```
400-A  AUDIT: everything proved except the adjacency arm (open before this round).
400-B  PROVED (chain): A_0 <= I_1 <= 525*2^49.7 + 2^11.4 * I_2;  I_2 <= C(64,33) raw.
       Ceiling refinement: a' = ceil((a-g*)/2); a = 1 persists on pure-pair branch.
       Crystal identified: 2^124.15 = C(128,65) = the level-1 window space.
400-C  NUMBER: bad gamma <= 2^109.47 < 2^127; margin 17.5 bits; prime-free.
400-D  ARCHITECTURE: five arrows, one template; the paper's one-sentence proof scheme.
OWED   Write-up grade only: (i) the ladder identification for general lines (scheduled
       strays/pairs are ladder-classified -- the standing census architecture, the keystone
       exposition item); (ii) level-uniform B-cap bookkeeping without double counting;
       (iii) R387's morphism in cell-local form + T -> D_T injectivity (399's fences);
       (iv) O2-Lean, kernel certificate.
```

## Fences

400-B/C compose proved reductions with two quoted inputs that are exposition-grade but real:
the **ladder identification** (that every non-vote, non-sporadic stray/pair at each level is
ladder-classified with R365's counts — the standing census architecture since R365/385; it is
the keystone of the write-up and has never been contradicted by any measurement, but it is
quoted here, not re-proved) and the **level-uniform bookkeeping** (the `B`-caps compose
without double counting across branches — elementary, to be written once). 399's two fences
carry over (cell-local morphism; injectivity). The `2.5`-bit failure of raw counting at level
1 is exact arithmetic, as is its rescue at level 2. No experiments run (the script is
arithmetic verification of displayed constants).

**The prize is not proved.** But for the first time the ledger owes no quantity whose size is
unknown: the census closes at `2^{109.47}` against an allowance of `2^{127}`, at every
admissible prime, by one lemma applied five times down a tree — and what stands between this
and the theorem is the writing, the two fenced ledger items, and the Lean.
