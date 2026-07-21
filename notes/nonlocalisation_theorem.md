# The constraints do not localise — and what degree it would take

*2026-07-21. Explains the local half of the pincer (`global_fourier_pincer.md` §4) by a proved
obstruction: the syndrome constraints cannot be localised to any small sub-domain. Extends to
quadratic consequences by the same argument. **The degree at which localisation becomes possible
is computable, and it points at a specific untried technique.***

---

## 1. The obstruction

A linear combination of the constraints is
`Σ_i c_i p_i = Σ_a f_c(a)·x_a` with `f_c(X) = Σ_{i≤w} c_i X^i`, of degree `≤ w`.

> **[THM] Every nonzero linear combination of the syndrome constraints is supported on at least
> `n − w = n(1−γ)` points.**
> *Proof.* Supported on `S` means `f_c` vanishes on the complement. A nonzero polynomial of degree
> `≤ w` has at most `w` roots, so `|S^c| ≤ w`. ∎

In particular, **no combination is supported on a single block**: that would need
`(B−1)d₀ ≤ w`, and `(B−1)d₀ ≥ 3d₀ > 3w`.

**[VERIFIED two ways]** — degree count at `(n,w) = (1024,128), (1024,102), (2^16,8192),
(2^20,52428)`: all **impossible**. Direct nullspace computation of `{c : c^⊤A` vanishes off block
`0\}` at `(16,2,97)` and `(32,3,193)`: **dimension 0** in both.

**Quadratic consequences fare no better.** If `f(a,b)` of bidegree `≤ (w,w)` vanishes whenever
`a` is outside block `j`, then for each such `a` the polynomial `f(a,·)` has degree `≤ w` and
`n > w` roots, so `f(a,·) ≡ 0`; each coefficient `f_i` then has `≤ w` degree and `(B−1)d₀ > w`
roots, so `f ≡ 0`. **[DERIV]**

## 2. What this explains

The constraint system is **maximally non-decomposable**: the problem cannot be split into pieces
smaller than `n(1−γ)` — essentially the whole domain.

That is exactly why block-local arguments waste a factor `1/γ`. The determinism bound
(`injectivity_inequality.md`) spends the *entire* constraint budget — `w log p ≈ 2n` bits at the
hard end — to pin down one block, i.e. `d₀ = 2γn` bits of object. The inefficiency is `1/γ`, and
§1 says it is **forced**: to learn about one block you must consume constraints that reference
almost the whole domain.

**Scope:** this rules out *linear* (and quadratic) localisation. Nonlinear combinatorial local
arguments do exist — the determinism bound is one — but §1 explains why they cannot be efficient.

## 3. The degree at which localisation becomes possible

Localising to a block needs a polynomial vanishing on the other `(B−1)d₀` points, hence degree
`≥ (B−1)d₀`. Products of `k` constraints reach degree `≈ kw`, so localisation requires

```
    k·w  ≳  (B−1)·d₀  ≈  (B−1)·2w        ⟹        k  ≳  2(B−1) .
```

With `B ∈ {4,…,10}` across the window, that is **`k ≈ 6 to 18`** — a small, explicit, finite
degree.

> **This is a Positivstellensatz / Lasserre–SOS statement.** The Delsarte LP already in the corpus
> is essentially the degree-2 level of that hierarchy. §1 says degree 2 (and 4) provably cannot
> localise, and computes the level at which it can: **`k ≈ 2(B−1) = 1/γ − 2`.**

**Does it pass the pincer criteria?**

- *Not equidistribution-routed*: SOS is a positivity argument, so it does not inherit the `√p`
  barrier. ✓
- *`γ`-dependence*: the required degree is `≈ 1/γ`, which at the hard end `γ ≍ 1/log n` means
  **degree `≈ log n`** — growing, but only logarithmically. That is far better than the `Θ(γn)`
  saving that killed the block-local arguments, and it is finite. **Partial pass.**

**Caveats, stated up front.** (i) The corpus's certified-dual work on the Delsarte LP found the
usable degree *increases with `n`* for `r ≥ 3` (`2e836e7`), which may be the same phenomenon
reappearing — this should be checked before investing. (ii) Degree-`log n` SOS on `n` variables is
computationally hopeless (`n^{log n}`), so this can only ever be a *proof* technique, never a
computation. (iii) I have not verified that localisation at degree `2(B−1)` actually yields a
bound — only that it is the level at which the obstruction of §1 lifts.

## 4. Net

- **[THM]** every nonzero linear combination of the constraints is supported on `≥ n(1−γ)` points;
  no combination is supported on a block. Verified by degree count and by nullspace.
- **[DERIV]** the same holds for quadratic consequences.
- **This is why local arguments waste `1/γ`** — non-decomposability is forced, not incidental.
- **[DERIV]** localisation becomes possible at degree `k ≈ 2(B−1) ≈ 1/γ`, i.e. the
  Lasserre/SOS hierarchy at level `≈ 1/γ` — `6–18` in the window, `≈ log n` at the hard end.
  Untried, does not route through equidistribution, and is the first candidate to partially pass
  both pincer criteria.

## 6. EXTERNAL STATUS (lit sweep #33, 2026-07-21)

**Locality is a *stated* hypothesis of the exact-count toolkit, not merely a convenience.**
Crutchfield et al., *Entropy* **24** (2022) paper-state that transfer-matrix methods succeed only
when the configuration measure **factors over contiguous blocks of finite size**, and fail when
long-range structure destroys that factorisation.

Since §1 proves every nonzero combination of our constraints is supported on `≥ n(1−γ)` points,
**our constraints violate that hypothesis.** Hence this theorem **excludes as a class** the
ice-model / dimer / vertex-model / transfer-matrix / Bethe-ansatz technology — Lieb's square ice,
Kasteleyn's Pfaffians, Baxter's six- and eight-vertex solutions, spin ice. Global Fourier-type
constraints are **[NOT FOUND]** anywhere in that literature.

This puts the theorem in the same status class as GV = Johnson and MacWilliams blindness: a
structural exclusion of a named external toolkit, not an internal observation.
