# Program: Sidon structure + fold descent + a prime-exclusion input

> **STATUS 2026-07-21, end of session: this program is REFUTED at every link that was open.**
> L3 proved (monotonicity). L4 proved false with matching bounds, and the Sidon route caps
> exactly at the KKH boundary. **L5 (fold descent) does not contract** — lift multiplicity
> matches the counting heuristic to within a percent; loss factor = number of rungs. **L6 is
> misdirected**, and now **refuted by construction**: Kambiré (*Proximity Gaps Fails Near
> Capacity over Prime Fields*, Apr 2026, `refs/2604.09724v1-1.pdf`) **constructs** bad primes
> `p ≡ 1 (mod n)` with `p < n^A` via quantitative Linnik, instantiating BCIKS Thm 7.1. So L6
> **cannot take the form "the exceptional prime set is empty"** — the set is provably non-empty
> and explicitly constructible. This independently corroborates our own measurement that the bad
> primes are the *small* ones. Also: at `m=4` the `p`-dependence of `N_sp` is pure density,
> the bad primes are the *small* ones, smallness is not a congruence class, and the extremal
> case `p = n+1` (e.g. `p = 65537`, a standard NTT modulus) is a legitimate challenge instance
> that cannot be excluded. The `3 | p−1` hypothesis is refuted (O/E `0.968`, 4816 orbits).
> Kept as a record of a coherent program and how it failed. See `SESSION_CLOSURES.md`.

*2026-07-21. Written in response to the working intuition that the proof leverages the
smooth-domain hypothesis specifically, combines several fields, and bottoms out in a
property of Sidon sets together with a property of primes. This note states that intuition
as a chain of precise claims, marks which links exist and which are open, and records what
each dispatched line of work is testing. Companion to `THE_RESIDUE.md` (formulations) and
`THE_ROOT.md` (why the barriers are all one fact).*

---

## 1. The chain

Let `n = 2^v`, `p ≡ 1 (mod n)`, `μ_n ≤ 𝔽_p^×`, `w = γn`, and

```
    P_w = { (x, x², …, x^w) : x ∈ μ_n }  ⊆  𝔽_p^w .
```

| # | link | status |
|---|---|---|
| L1 | `Λ_max(m,w)` = the `B_m` representation constant of `P_w` | **[THM]** — this is (R3), an exact restatement, not an analogy |
| L2 | `P_2` is a *perfect* Sidon set, `B_2[1]` | **[MEASURED]**, exhaustive |
| L3 | the `B_m` constant is monotone non-increasing in `w` | **open** — expected immediate by projection; being checked |
| L4 | `B_2[1] ⟹ B_m[poly]` for general Sidon sets | expected **FALSE**; a counterexample is being sought |
| L5 | the smooth-domain hypothesis supplies what general Sidon sets lack | **open — this is the load-bearing link** |
| L6 | a statement about primes excludes a residual bad set | **open**, form unknown |

L4 being false is not a setback; it is the point. It would show that any proof of (R) must
consume the hypothesis `μ_{2^v} ≤ 𝔽_p^×` specifically rather than "some Sidon set", which is
exactly the criterion of `THE_ROOT.md` §2. It also tells us *which* property to look for:
whatever the counterexample has that `P_w` does not.

## 2. What L5 should be: the fold

The corpus already identified the fold `a ↦ a²` as the unifying operation of the tower
(`Proxigap/WickLayer.lean`; `notes/` on ramifications). In the present coordinates it acts
directly on `P_w`:

```
    a ↦ a²  :  μ_{2^v} ↠ μ_{2^{v-1}},   x^j ↦ x^{2j},
```

so it carries `P_w` onto `P_{⌊w/2⌋}` at the next level down, two-to-one, and it selects
exactly the even-index power sums. A collision at level `v` with constraints `j = 1..w`
therefore *pushes forward* to a collision at level `v−1` with constraints `j = 1..⌊w/2⌋`,
on multisets rather than sets — the fibre of the fold has size two, so distinctness is not
preserved.

This is the self-similarity a general Sidon set does not have, and it is a genuine descent:
`γ` is preserved (both `n` and `w` halve), so the descent runs inside the open window rather
than escaping it. The obstruction is entirely the multiplicity bookkeeping — the loss at
each rung is the multiset diagonal, which is the same quantity that killed the earlier
master-divisibility conjecture. That failure is informative: it says the descent cannot be
run naively term-by-term, and the diagonal must be carried along rather than discarded.

**The concrete open question for L5:** does the fold descent contract? I.e. is there an
inequality of the shape `Λ_v ≤ C · Λ_{v-1} + (diagonal)` with `C` bounded, so that `v` rungs
give `poly(n)`? If `C` is bounded the residue closes by induction on the tower; if `C` grows
the descent is vacuous. This has not been attempted in this form.

## 3. What L6 should be

Our measurements say `N_sp` is small for every prime we can reach, but (R) is a statement
for *every* `p ≡ 1 (mod n)`, and worst-case is the whole content of the challenge. So the
plausible division of labour is: a combinatorial or descent argument handles all primes
outside an exceptional set, and an input about the distribution of primes shows the
exceptional set is empty or avoidable.

For that to be coherent we must first know whether bad primes exist at all, and if so what
distinguishes them arithmetically. The leading hypothesis is a cyclotomic one: the `m=4`
sporadic conic `b² + bc + c² + b + c + 1 = 0` is visibly built from `b² + b + 1 = Φ_3(b)`,
so primes with `3 | p − 1` — which carry cube roots of unity in `𝔽_p` — are the natural
candidate exceptional class. Note this is consistent with `THE_ROOT.md`: `n = 2^v` has no
cube roots of unity in characteristic zero (Conway–Jones), so a cube root appearing mod `p`
is precisely a characteristic-`p` phenomenon, i.e. precisely a sporadic.

If the exceptional set turns out to be a congruence class, the required input is a
statement about primes in that class — mild, and of a kind the literature supplies. If it
is instead something like "primes with `p − 1` having an unusually smooth or unusually
rough factorisation", the required input is stronger and would have to be assumed.

## 4. Honest assessment

L1 and L2 are secure. L3 is expected and cheap. L4 is expected to be a refutation, which is
useful but is not progress toward a bound. **L5 is the entire difficulty**, and the fold
descent is a specific, untried, and structurally motivated candidate for it — it is the only
mechanism in the corpus that uses the 2-power hypothesis rather than merely tolerating it.
L6 cannot even be formulated until we know the prime dependence of `N_sp` empirically.

The chain is therefore not a proof and should not be described as one. It is a decomposition
of the residue into one hard link and several checkable ones, with the hard link isolated.
