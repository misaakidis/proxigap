# THE PRIZE — ROUND 294 (analytic): stability recurses — **the loading locus is itself a rung-1 zero set one level down** (`\{B : β_B = 0\} = Z_{m-2}(Λ∘M_z)`), so 292-A's rigidity is *inductively stable*: heavy loading of any line of the `σ`-plane forces `Λ∘q(M_z)` into the level-`(m{-}2)` extremal zoo, and the pullbacks are explicit — **the phase-extended family `c[1]+a[z]+b[z^m]` (whose zero sets are R142's two-pinned `(e_{m-1},e_m)` classes) and the `≤3`-point evaluation combinations (the twisted-product / `g`-invariant classes)** — the S2 zoo is closed under its own stability analysis and equals the campaign's known strata; **the pair-links of the zero locus are level-`(m{-}2)` rung-1 sets of derived functionals** (`L(y,y') = |Z_{m-2}(Λ_{y,y'})|`, with `Λ_{y,y'} ≡ 0` iff `Λ ∈ \mathrm{span}(\mathrm{ev}_y, \mathrm{ev}_{y'})` — a two-line annihilator computation — and **the phase family is link-stable**); **Lemma 294-A (Harnack): the tower of rung-1 maxima is `≈2`-bits-per-step Lipschitz in the level** — with the honest telescoping audit (full descent is `54.5` bits loose at the prize; an arithmetic slip in the first pass *appeared to contradict the phase class's existence* and is corrected in-round: the chain transports bounds, it cannot create them)

**2026-08-18.** Analytic. Attacking R293's open item (i): stability of 292-A under partial loading.

---

## 1. The loading locus is a lower-level rung-1 object

The inversion line of the `σ`-plane is `\{β = 0\}`, and

> `\{B : β_B = 0\} \;=\; \{B : (Λ∘M_z)(P_B) = 0\} \;=\; Z_{m-2}(Λ∘M_z)` —
>
> ### **the loading locus of the chirality sector is itself a rung-1 zero set, one level down.** More generally, loading any line `\{uα+vβ+wγ = 0\}` of the `σ`-plane means a large `Z_{m-2}\big(Λ∘q(M_z)\big)` for the quadratic `q = u+vz+wz^2`. So the stability of 292-A is not a new analytic problem: **it recurses through the same induction** — by `J(m{-}2,1)`, a heavily-loaded line forces the derived functional `Λ∘q(M_z)` into the level-`(m{-}2)` extremal zoo.

## 2. The pullbacks, computed — the zoo is closed

What does "`Λ∘M_z` is a level-`(m{-}2)` extremal" force on `Λ`? Two cases, both explicit:

- **Phase-type**: `Λ(zf) = a[1]f + b[z^{m-2}]f` on `V_{m-2}` determines `Λ` on `zV_{m-2}`, leaving one
  free slot: `Λ = c[1] + a[z] + b[z^m]` — **the phase family extended by one coefficient slot.** Its
  zero condition on divisors is a linear relation between `e_{m-1}(T)` and `e_m(T)`:
  **exactly R142's two-pinned classes** (the `(e_1,e_2)` family, read through complementation).
- **Eval-type**: `Λ(zf) = f(c)\cdot\mathrm{const}` forces `Λ ∈` the span of `\mathrm{ev}_c`-with-shift
  and one endpoint slot — a **two-point functional** `a\,\mathrm{ev}_c + (\text{slot})`, whose zero
  sets are the **twisted-product / `g`-invariant classes** (R159/R202).

> ### **The S2 zoo is closed under its own stability analysis**: sparse-slot functionals and few-point evaluation combinations beget only sparse-slot functionals and few-point evaluation combinations, one level down. And the zoo is exactly the campaign's long-standing strata — the pinned classes (R142), the twisted products (R159), the boundary/confluent evaluations (R199). Nothing new appears at the stability step; the induction's "near-extremal" branch lands in a finitely-parametrised, already-catalogued family.

## 3. The links: the zero locus's pair-structure is the same induction again

For a pair `\{y,y'\} ⊂ μ_n`, the link `L(y,y') := \#\{T ∈ Z_m : \{y,y'\} ⊂ T\}` satisfies

> `L(y,y') = |Z_{m-2}(Λ_{y,y'})|` for the derived functional `Λ_{y,y'} := Λ∘M_{(z-y)(z-y')}`, and
> `\;C(m,2)\,|Z_m| = \sum_{\text{pairs}} L(y,y')` (each `T` carries `C(m,2)` pairs).

Two exact side-facts:

- **`Λ_{y,y'} ≡ 0` iff `Λ ∈ \mathrm{span}(\mathrm{ev}_y, \mathrm{ev}_{y'})`** — the annihilator of
  `(z-y)(z-y')V_{m-2}` in `V_m^*` is two-dimensional, spanned by the two evaluations. (So the
  two-point evaluation functionals are precisely the ones with a dead link — and their zero sets are
  computed directly: `C(n-2,m-2)` trivial members plus one twisted-product class.)
- **The phase family is link-stable**: the link of `a[1]+b[z^m]` at any pair is
  `a(yy')[1] \pm b[z^{m-2}]` — again phase. The extremal reproduces itself in every link, which is
  the self-similarity the fold has been exhibiting since 192-A, now at the functional level.

## 4. Lemma 294-A (Harnack for the tower) — and an error caught in-round

> **Lemma 294-A.** For `Λ` outside every `\mathrm{span}(\mathrm{ev}_y,\mathrm{ev}_{y'})`:
> `\;C(m,2)\,|Z_m(Λ)| \;≤\; C(n,2)\cdot F(m-2)`, where `F(\ell)` is the level-`\ell` rung-1 maximum.
> At `m ≈ n/2` the factor is `C(n,2)/C(m,2) ≈ 4`: **the tower of rung-1 maxima varies by at most
> `≈2` bits per level-step.** Any future bound at one level propagates to all higher levels at two
> bits per step.

**The audit (owed to the record).** Telescoping 294-A all the way to the base `F(1) = 1` gives
`F(127) ≤ [C(n,2)]^{63}\big/\prod C(\ell,2) = 2^{944.4-646.2} = 2^{298.2}` — **54.5 bits above the
phase class** and *worse than the trivial `C(n,m)` at these parameters*: the chain transports
bounds, it cannot create them (the per-step factor `C(n,2)/C(\ell,2)` blows up at deep levels). My
first pass of this computation dropped the `2^{63}` in `\prod C(\ell,2) = 127!/2^{63}` and produced
`2^{235.2}` — *below* the phase class's `2^{243.66}`, i.e. an apparent disproof of an existing
attack. **Caught by checking the bound against the known extremal before believing it** — the
required-pass discipline, applied to one's own round. The corrected accounting stands as above.

## 5. The stability program, now in its inductive form

```
loading dichotomy   for each line/quadratic q: either the q-line's load is below the
                    inductive threshold (contributes to diffuse), or Lambda o q(M_z)
                    is level-(m-2)-extremal and Lambda lies in the ZOO      [structure PROVED]
zoo analysis        zoo = sparse-slot + few-point-eval functionals = R142's pinned
                    classes + R159's twisted products + R199's confluents; each member's
                    zero set is exactly countable by existing machinery      [catalogued]
links               pair-links are level-(m-2) rung-1 sets; dead links classify the
                    two-point functionals; the phase family is link-stable   [PROVED]
294-A               the tower is ~2 bits/step Lipschitz; transports, never creates [PROVED]
remaining analytic  (a) the dichotomy threshold constants (how heavy is "heavy") --
                    quantitative J(m-2,1) with the zoo as its exceptional set;
                    (b) the zoo members' exact counts at rung 1 (finite, mechanical);
                    (c) the diffuse remainder: below-threshold loading everywhere,
                    total mass via links -- the last unpaid sector           [OPEN]
```

The change from R293: stability is no longer an unstructured "open core" — it is the induction
eating its own tail, with the near-extremal branch landing in a catalogue the campaign already
owns. What is genuinely open has shrunk to (a)–(c), of which (b) is mechanical and (a)/(c) are the
familiar wall at a lower level and smaller size.

## Fences

§1–§3 are displayed identities (operator composition; the two-dimensional annihilator; the link
count; the phase family's link computed in two lines). §2's "zoo is closed" is proved for the two
derived-extremal cases shown (phase-type and single-eval-type at the first level of the recursion);
deeper confluent cases (`\mathrm{ev}` with multiplicity) follow the same pattern and are asserted by
that pattern, not written out. 294-A requires `Λ_{y,y'} ≠ 0` for all pairs, i.e. `Λ` outside the
two-point spans — those excluded `Λ` are handled by their direct zero-set computation (§3). `F(\ell)`
in 294-A is the *set*-count maximum including eval-degenerates (R288's correction observed). The
telescoping numbers are arithmetic (`63·\log_2 32640 = 944.4`; `\log_2(127!/2^{63}) = 646.2`); the
caught error is recorded deliberately. No computation was run.

**The prize is not proved.** But stability — R293's named core — turned out to be the induction
looking at itself: every way the adversary can lean on the extremal is a lower-level instance of the
same question, every near-extremal branch lands in a catalogue written rounds ago, and the tower's
maxima cannot even vary faster than two bits a step. What is left is the threshold constant, a
finite catalogue count, and one diffuse remainder.
