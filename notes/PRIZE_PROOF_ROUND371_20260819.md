# THE PRIZE — ROUND 371 (review + a structural question): **review round 5 of `terminal-lean` (two findings, both fixed) — and: the antipodes are *not* an ordered pair, provably, and the obstruction to ordering them is the tower's entire content** — **(371-A, review)** `Filtration`/`Obligations` re-read against [ABF26] §1 and Definition 4.3: the pg object, the ca conclusion, the `hno` subtlety (`¬PairAgreesOn` does **not** descend to subsets — the proof is immune, checked deliberately), and the kernel numeric all pass; two findings fixed — a docstring claiming "~127 bits" of pigeonhole room where the true rooms are `2.3`/`3.4` bits, and a missing fractional-form faithfulness lemma, now added (`certifiedSetFrac_eq`); build 3007 jobs, `0` sorries, `0` warnings, standard axioms; **(371-B, the question)** a domain pair `\{x, -x\}` admits **no equivariant orientation**: an orientation of every pair at once is a splitting of `\;1 \to \{\pm1\} \to μ_{2^k} \xrightarrow{\,x^2\,} μ_{2^{k-1}} \to 1`, and **this extension is nonsplit** for `k ≥ 2` (`ℤ/2^k` has an element of order `2^k`; `ℤ/2 × ℤ/2^{k-1}` does not) — the obstruction cocycle of any set-section is `\;c(a,b) = 2^{k-1}\cdot\mathrm{carry}(a,b)` — **the carry bit**, the same carry as the Pascal/Sierpiński structure; at odd `n` squaring is an automorphism and there are no antipodes at all (R117); **(371-C)** everything the campaign folds through is **pair-symmetric and therefore canonical**: `x \mapsto x^2`, the Joukowski coordinate `s = x + c/x`, FRI's odd part `f_o(x^2) = \tfrac{f(x)-f(-x)}{2x}` (invariant under `x \mapsto -x` because numerator and denominator flip together) — the campaign never chose an orientation, which is *why* its descents are well-defined; **(371-D)** the ternary coordinates `\{-1,0,+1\}^{P}` **are a gauge** — a per-pair orientation choice; all counts are gauge-invariant, the global gauge flip is `A \mapsto -A`, and it forces the `γ`-image to be **antipodally symmetric in `𝔽_p^×`** (`v \mapsto -v`; consistent with 364-B since `-1 ∈ μ_{n/2}`), which is why `(3^P-1)/2` is even (`3^P ≡ 1 \bmod 4` for even `P`); **(371-E)** where order *does* live: FRI implementations order each pair by the **address top bit** (`i` vs `i+n/2`) — a set-section, legitimate bookkeeping, never a homomorphism; [ABF26] C.7's "fix `α_0`" orients **one** pair, and the two choices give the two antipodal maximum fibres `\pm v` of equal size; the kissing number `N_1 = 2h` counts both members (it refuses the quotient) while the crystal's atoms are the `⟨-1⟩`-cosets (it takes it) — the campaign's recurring factor `2h` vs `h`; **(371-F)** the only genuinely **ordered** pair in the problem is the pencil's `(f_1, f_2)`: an affine chart on the projective line whose member "pure `f_2`" sits at `γ = ∞` and is counted by neither Definition 4.3 nor the Lean (faithful; chart swaps change the count by at most that one member, and `ε_{\rm mca}`'s max over lines is chart-free); **(371-G, pedantic correction)** R366-D's rung-1 entry should read `(3^{128}+1)/2` (the quotient size `130` is even, so `0` is attained) — immaterial to every conclusion

**2026-08-19.** Review + analysis; the only computation is the Lean rebuild. Parents: R370,
THE_FILTRATION.md, R365-A/B, R366-D/G, R369; `terminal-lean/REVIEW.md` round 5.

---

## 1. 371-A — review round 5 (summary; full text in `terminal-lean/REVIEW.md`)

**Passed deliberately**: the pg object is exactly `p(L)`'s support (dictionary + `S = agreeSet`);
the ca conclusion is the paper's own lines-form (span remark); the `hno` hypothesis is used only
on the *shared chosen* witness, so the non-monotonicity of `¬PairAgreesOn` under shrinking —
a genuine trap — does not bite (and correctly blocks the tempting claim `mcaBadCount ≤ C(n,s)`,
which is *not* provable by shrinking); the `decide` is kernel-checked (no `ofReduceBool`).

**Fixed**: **F1** — header overstated the pigeonhole room ("~127 bits"; the truth is `2.3` bits
at `s = 128`, `3.4` at `s = 130` — the `127` belongs to the allowance, a different comparison);
**F2** — added `certifiedSetFrac`/`certifiedSetFrac_eq`, the verbatim fractional bridge that
`MCA` already had. Rebuild clean; axioms standard-three throughout.

## 2. 371-B — no equivariant orientation exists [proved]

An "ordering of the antipodes" — a coherent choice of `+` member in every pair, respected by the
rotation — is precisely a group-theoretic splitting of

> `\;1 \;\to\; \{\pm1\} \;\to\; μ_{2^k} \;\xrightarrow{\;x\,\mapsto\,x^2\;}\; μ_{2^{k-1}} \;\to\; 1.`

For `k ≥ 2` it does not split: `ℤ/2^k` contains an element of order `2^k` and `ℤ/2 × ℤ/2^{k-1}`
does not. Any *set*-section exists — e.g. exponents `\{0, …, 2^{k-1}-1\}`, the address top bit —
but its failure to be a homomorphism is measured by the cocycle

> `\;c(a, b) \;=\; σ(a) + σ(b) - σ(a+b) \;=\; 2^{k-1}\cdot \mathrm{carry}(a,b)\;` — **the carry out of the top bit**,

the nontrivial class of `H^2(ℤ/2^{k-1}, ℤ/2)`. So the obstruction to ordering the antipodes *is*
the carry — the same carry whose triangle is Sierpiński and whose propagation R346 identified as
the fold-shift computation. **If the extension split, the tower would be a product** — folding
would decouple, the address rows would be independent, and the carry structure (hence the whole
nontrivial content of the two-power tower) would vanish. At odd `n`, squaring is an automorphism,
the sequence degenerates, and there is nothing to order — R117's "no involution, no crystal" is
the same fact from the other side.

## 3. 371-C/D/E/F — the ledger of ordered and unordered

| object | ordered? | why it matters |
|---|---|---|
| domain pair `\{x,-x\}` | **no, and un-orderable** (371-B) | all descents must be pair-symmetric |
| `x^2`, `s = x + c/x`, FRI's `f_o` | pair-symmetric | descend canonically — no gauge was ever chosen |
| ternary digits `\{-1,0,+1\}` | **gauge** (orientation per pair) | coordinates only; counts invariant; global flip `= A \mapsto -A` ⟹ the `γ`-image is `\pm`-symmetric in `𝔽_p^×` |
| FRI address bit `i` vs `i+n/2` | set-section | legitimate bookkeeping; never a homomorphism (371-B) |
| C.7's "`fix α_0`" | orients one pair | the two choices are the two antipodal max fibres, equal size |
| kissing `N_1 = 2h` vs crystal atoms | counts both / quotients | the recurring `2h` vs `h` factor, named |
| pencil `(f_1, f_2)` | **yes** (affine chart) | `γ = ∞` member excluded by Def 4.3 and by the Lean — faithful; `ε_{\rm mca}` chart-free via the max |
| Lean `PairAgreesOn f₁ f₂` | ordered `∧`, symmetric content | matches the paper; no fix needed |

**The check that matters**: 365-A's injection ("distinct cores, distinct sums") and 369-A's
peeling both use the pair only through pair-symmetric data (the set `F`, the squares `X`) — no
hidden gauge dependence anywhere in the closed forms. The one place a choice enters — writing the
image as half the ternary *cube* — is presentation, not substance.

## 4. Status

```
371-A  review round 5: two findings (F1 numeric docstring, F2 missing faithfulness lemma),
       both fixed; hno non-monotonicity trap checked and immune; kernel decide audited.
371-B  PROVED: no equivariant orientation of the antipodes — the two-power extension is
       nonsplit; obstruction cocycle = the carry; splits (trivially) exactly at odd n.
371-C  every campaign descent is pair-symmetric, hence canonical.
371-D  ternary coordinates are a gauge; counts gauge-invariant; gamma-image +-symmetric.
371-E  order lives only in bookkeeping (address bit; C.7's alpha_0) and in refusing the
       quotient (kissing 2h vs crystal h).
371-F  the pencil (f1, f2) is the problem's one truly ordered pair: an affine chart with
       gamma = infinity excluded -- faithful in the paper and in the Lean.
371-G  R366-D rung-1 entry: (3^128+1)/2, not -1 (0 is attained; quotient size even).
OPEN   unchanged: T3/T4/T5, O2, (H)/287-B, char-p, sporadic cores, PrizeFieldInhabited.
```

## Fences

371-B is elementary group theory stated for the exact tower the prize uses; "the obstruction is
the carry" is the standard identification of the 2-cocycle of the cyclic extension with the
addition carry, written here for the chosen set-section (any two sections differ by a
coboundary — the class, not the cocycle, is canonical). The claim "if it split the tower would
be trivial" is a structural reading, not a theorem about the challenges. 371-F's
chart-dependence bound ("at most the member at infinity") is for parametrized lines as both the
paper and the Lean define them; families other than lines were not examined. The review covers
`Filtration` and the `Obligations` delta only; rounds 1–4 stand for the rest.

**The prize is not proved.** But the question has a clean answer: the antipodes cannot be
ordered — not by convention but by the nonsplitness of the two-power extension — and the carry
that obstructs the ordering is the same carry that makes the tower worth climbing. Everything
the campaign has proved descends because it never pretended otherwise; the one ordered pair in
the problem is the pencil, and its order is an affine chart with one member at infinity,
excluded by everyone consistently.
