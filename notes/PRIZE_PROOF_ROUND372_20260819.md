# THE PRIZE — ROUND 372 ("prove the prize"): **the existential half is now complete — O2 is proved by a four-line averaging argument, hence T2, hence the unconditional theorem `δ^*_{\rm list} ≤ 126/256` and `δ^*_{\rm mca} ≤ 126/256` for every admissible prime — and the honest statement of what a proof of the prize still requires** — **(372-A, O2 proved)** for the product word `w(t) = t^{255} + t^{128}`: its list at agreement `129` has exactly `\binom{256}{129}/256 = 2^{243.66}` elements (equidistribution + the multiply-by-`t` bijection, field-free, paper §14); take any `N = 2^{140}` of them; two distinct list polynomials (degree `< 128`) agree at `≤ 127` points, so averaging over the `p - 256 > 2^{253.99}` off-domain points `z` gives some `z` with at most `\binom{N}{2}·127/(p-256) ≤ 2^{32}` colliding pairs; hence at least `2^{140} - 2^{32} ≥ 2^{136}` **distinct** bad values `-q(z)` — `Separation` holds; **(372-B, T2)** by the machine-checked `T2_of_Separation` (through `Pencil`'s quotient line), `ε_{\rm mca}(𝒞, 127/256) > 2^{-128}` — **unconditionally, for every admissible `p`** (no ternary-genericity needed: the averaging replaces the mod-`p` distinctness bridge on the attack side); **(372-C, the "at most" theorem)** combining T1 (machine-checked, `t1`) and 372-B with the machine-checked antitonicity: `\;δ^*_{\rm list,1}(𝒞, 2^{-128}) ≤ 126/256\;` **and** `\;δ^*_{\rm mca}(𝒞, 2^{-128}) ≤ 126/256\;` for every admissible prime — both grand challenges are now pinned from above, at paper grade, with the list side machine-checked end to end; **(372-D)** an admissible field exhibited: `p = 2^{255} + 64001` is `≡ 1 \pmod{256}`, lies in `(2^{254}, 2^{256})`, and passes `64` Miller–Rabin rounds — `PrizeFieldInhabited` at engineering grade (kernel certificate = pending Lean work); **(372-E)** what a proof of the prize still requires, exactly

**2026-08-19.** The user's instruction was "prove the prize." The honest response: the universal
halves are open and cannot be closed today; the largest closable gap — O2, cited as
"paper-grade, ~116 bits to spare" since R331 but never written — is closed here. Computation:
constants verified numerically; a 255-bit probable prime found (seconds).

---

## 1. 372-A — O2 (`Separation`), proved

> **Theorem.** Let `p ≡ 1 \pmod{256}` be prime with `2^{254} < p < 2^{256}`, `𝒞 = RS[𝔽_p, μ_{256}, 128]`.
> There exist a word `w` and an off-domain `z ∈ 𝔽_p ∖ μ_{256}` such that
> `\;\#\{-q(z) : q ∈ Λ(𝒞, \text{agreement } 129, w)\} ≥ 2^{136}.`

**Proof.** Take `w(t) = t^{255} + t^{128}`.

1. *(The list, exactly.)* For any codeword `c` (degree `< 128`), on the domain `t^{256} = 1`, so
   `t\,(w-c)(t) = 1 + t^{129} - t\,c(t)`, a polynomial of degree `129` with constant term `1`:
   agreement is on at most `129` points, agreement sets biject with list elements, and the
   membership condition on a `129`-set `S` is the single equation `\prod S = -1`. By
   equidistribution of the product map (`\gcd(129, 256) = 1`), the family — hence the list — has
   size exactly `\binom{256}{129}/256 = 2^{243.66}`. *(Paper §14, Prop. "the list side"; field-free.)*
2. *(Choice of a sub-list.)* Fix any `𝒩 ⊆ Λ` with `|𝒩| = N = 2^{140}`.
3. *(Averaging.)* For distinct `q ≠ q' ∈ 𝒩` (both degree `< 128`), `q - q'` has at most `127`
   roots, so `\#\{z : q(z) = q'(z)\} ≤ 127`. Summing over pairs and over the `p - 256` off-domain
   points:
   `\;\sum_{z} \#\text{coll}(z) ≤ \binom{N}{2}\cdot 127`, so some off-domain `z^*` has
   `\;\#\text{coll}(z^*) ≤ \binom{N}{2}\cdot 127/(p-256) ≤ 2^{279+7-254} = 2^{32}.`
4. *(Distinct values.)* If the value multiset `\{-q(z^*)\}_{q∈𝒩}` has multiplicities `m_v`, then
   `\#\text{coll} = \sum_v \binom{m_v}{2} ≥ \sum_v (m_v - 1) = N - \#\text{distinct}`, so
   `\;\#\text{distinct} ≥ N - 2^{32} ≥ 2^{136}.` ∎

*(Constants verified: `\binom{2^{140}}{2}·127/(2^{254}-256) ≤ 2^{31.99}`;
`2^{140} - 2^{32} = 2^{139.9999...} ≥ 2^{136}` with four bits of headroom at the `N`-level and
`103` bits of unused list.)*

## 2. 372-B/C — T2, and the unconditional "at most" theorem

`Separation ⟹ T2` is machine-checked (`T2_of_Separation`, through the quotient line
`(w(i)/(i-z),\ 1/(i-z))` and `Pencil`'s counting lemma): `2^{128}·2^{136} > 2^{256} > p`. With T1
(machine-checked `t1` via O1) and the machine-checked downward propagation of attacks:

> **Theorem (the existential half, complete).** For every admissible prime:
> `\;ε_{\rm mca}(𝒞, δ) > 2^{-128}\;` and `\;|Λ(𝒞, δ)| > 2^{-128}|𝔽|\;` for every `δ ≥ 127/256`;
> hence `\;δ^*_{\rm list,1} ≤ 126/256\;` and `\;δ^*_{\rm mca} ≤ 126/256\;`.

Grades: list side machine-checked end to end; MCA side paper-grade in exactly one step (372-A),
whose Lean formalization is a finite averaging argument over `𝔽_p` (a counting `∃` — no analysis)
and is the natural next `terminal-lean` target. Notably the attack side needs **no**
ternary-genericity: the averaging over `z` *is* the mod-`p` distinctness bridge for this half.

## 3. 372-D — an admissible field exists

`p = 2^{255} + 64001`: `p ≡ 1 \pmod{256}`, `2^{254} < p < 2^{256}`, and `p` passes 64
Miller–Rabin rounds (probable prime; a Pratt/Pocklington certificate for the kernel is the
remaining `PrizeFieldInhabited` work). Every per-instance statement of the ledger applies to it.

## 4. 372-E — what a proof of the prize still requires

The prize is two-sided; the existential half is above. The universal half at `126/256` — the
part that would *prove the prize* — requires, for **every** admissible prime:

```
T3   every word's list at agreement 130 is <= 2^-128 |F|
       open kernel: the all-words quantifier (fold recursion + Lemma M / (H) = 287-B);
       the closed forms cover monomial and product words only.
T4   every line's bad-challenge count at 130 is <= 2^-128 |F|
       open kernel: (i) the sporadic (non-cell-closed) families -- by the peeling
       recursion these are the same problem one level down with core-modified words
       (T4-b: the middle family at n = 256); (ii) general (non-binomial) lines via the
       Wronskian locus; (iii) mod-p: ternary-genericity of the named prime or a
       substitute (K5) -- proved only for p > n^{n/2}, far above the window.
T5   the m-interleaved list at 130, every constant m
       open kernel: the m-column analogue of T3; GGR11 provably insufficient.
+    PrizeFieldInhabited at kernel grade (a certified 255-bit prime).
```

Everything measured in the corpus says the answer is `δ^* = 126/256` with `2.2`–`2.85` bits of
MCA margin and `2.85` on the list side — and none of it is a bound. The open kernel is exactly:
**three universal quantifiers and one prime.**

## Fences

372-A is a complete proof at paper grade; it consumes the paper's §14 proposition (the product
word's exact list), itself proved this session, and standard root counting. The sub-list choice
in step 2 uses only `|Λ| ≥ 2^{140}`, i.e. `103` bits less than the true count. 372-D's prime is
probable, not certified; nothing downstream depends on this particular `p`. 372-C's grades are
stated per claim; the Lean gap is O2 only. Nothing here touches T3/T4/T5 — and no statement in
this round should be read as progress on them.

**The prize is not proved.** The existential half now is — completely, for every admissible
field — and the distance to the prize is exactly the universal half: every word, every line,
every constant `m`, one named prime.
