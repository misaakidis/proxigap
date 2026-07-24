# Automata lens on prize-range C1 / syndrome gas

*2026-07-24. Addendum to `c1_directions_review.md`. C1 [OPEN].*

The C1 ladder has not used automata language. The object already *is* one;
making that explicit suggests proofs and tests that sit beside Newton / Fano.

---

## 1. The automaton that is already there  [DERIV]

Reading the elements of `Γ=μ_N` (or `μ_n`) one-by-one, the Pascal recurrence

    B_Γ(v,j) = B_Γ₀(v,j) + ψ(v g) B_Γ₀(v,j−1)

is exactly a **weighted finite automaton** (transfer-matrix product) with:

| piece | meaning |
|---|---|
| input alphabet | elements `g∈Γ` (or “take / skip” per root) |
| state | weight `j∈{0,…,m}` × (optional) additive sum in `F_p` |
| edge weight | `1` or `ψ(v·g)` |
| accept | coefficient of `t^m` = `B(v,m)` / fibre occupancy |

Equivalently, each root contributes a 2×2 transfer

    T_a(t) = [[1, 0], [0, 1]] + t ψ(·) · [[0,0],[1,0]] …
    more cleanly: local factor `(1 + t ψ(ua+va²))` = det/trace of a 2-state
    fermionic transfer (matches free-fermion framing in `c1_directions_review`).

So **K(j), A_c, η, M** are all statistics of one automaton family parameterized
by the dual character `(u,v)`.

The DP point-count proposed in the directions review *is* running this
automaton; complexity `O(n m p²)` is the standard state-product cost.

---

## 2. Why this helps (beyond renaming)

1. **Spectral gap / transfer-matrix bound.** Liquids ↔ the product
   `∏_a T_a` has no dominant eigenvalue alignment (cancellation). Condensate
   (★ alternating lock, FALSE coherent buildup) ↔ a near-rank-1 coherent
   product. This is the same as Lee–Yang / discrepancy (D2), but the
   proof toolkit becomes **Ruelle transfer operators / IFS** on the circle
   (roots on the unit circle = IFS of rotations).

2. **Orbit automaton.** Quotient by μ_n-scaling: states are cosets in
   `F_p^*/μ_n ≅ C_μ` (★: `C_6`). Multiplication-by-`k` in Newton’s `π_k=S(kv)`
   is a **deterministic walk on a cycle graph** — already banked as the
   coset walk. Automata language makes the small-μ casework a finite DFA
   analysis (μ=6 has 6 states).

3. **Myhill–Nerode for fibres.** Two prefixes `S,S'⊂μ_n` are equivalent for
   future subset-sums iff they induce the same residual generating function
   on the unused roots. The number of Nerode classes bounds the DP state;
   cyclicity of μ_n may force a small Nerode index off Exc — a possible
   structural liquid predicate.

4. **Automatic sequences along primes.** For fixed `(n,m)`, the map
   `p ↦ 1_{N̄(p)>poisMax(p)}` (or `p ↦ ⌊K_eff⌋`) along primes `p≡1 (mod n)`
   is a sequence on a sparse set. If it were *automatic* (or morphic) in the
   sense of Cobham / Allouche–Shallit, Exc_max would be ultimately periodic
   in the `p`-adic / base-`b` sense — almost certainly false, but a cheap
   negative test clarifies that Exc is arithmetic (Gauss-sum angles), not
   combinatorial-automatic.

5. **Krohn–Rhodes / wreath (corpus already has this framing).** Soft link:
   the full dual-plane automaton is a cascade of the cyclotomic DFA
   (`C_μ`) with the additive character automaton (`F_p`). Decomposition
   might separate Q (pure `v`) from M (mixed `(u,v)`) as different cascade
   factors — speculative [FRAMING], but matches the empirical Q vs M split.

---

## 3. Concrete tests / lemmas

| id | claim | type |
|---|---|---|
| (A1) | Implement G via the transfer/DP automaton; kill `C≤1.2e7` | infra (= directions #1) |
| (A2) | Spectral radius / coherence of `∏ T_a` predicts `K_eff` and separates ★ / SOFT_B / OK | test |
| (A3) | Nerode index of residual GFs on μ_n is `O(1)` on liquids, large on FALSE | test → lemma |
| (A4) | Small-μ Newton walk = analysis of the cycle DFA `C_μ` (already μ=6) | proof cleanup |
| (A5) | Quotient orbit-height process = automaton on `ν` states; Fano of its language = liquid predicate (D4) | test |

**(A2)** is the highest-leverage *new* automata-native test: define

    Coh(u,v) := |tr ∏_{a∈μ_n} U_a(u,v)| / n

(or an analogous transfer coherence), and check correlation with
`|A(u,v)|/√(Cp)` and with condensation. If Coh tracks L_max / M, the proof
target is a transfer-matrix gap away from Exc.

---

## 4. Relation to existing directions

| directions item | automata reading |
|---|---|
| DP census (#1) | run the automaton |
| Newton majorant (P1) | bound path weights in the automaton |
| Lee–Yang / discrepancy (D2) | IFS of rotations = automaton on the circle |
| Quotient-Fano (D4), orbit gas (D6) | DFA on `C_μ` / orbit alphabet |
| Free fermion (D5) | 2-state transfer per mode |

Automata do not replace Newton/Weil; they **organize** them as analysis of one
weighted automaton family, and suggest spectral / Nerode tests that the
moment ladder does not.

---

## 5. Status

| item | status |
|---|---|
| Pascal = weighted automaton | **[DERIV]** (rename of banked (P)) |
| DP = execute automaton | **[EMP]** — `c1_automata_formulas.py` |
| Coh / spectral gap test | **[EMP]** — see `c1_automata_formulas.md` |
| Nerode liquid predicate | **[OPEN]** |
| Cobham-automatic Exc | likely **[REFUTE]** — cheap check |

Formulas + census table: `notes/c1_automata_formulas.md`.

C1 [OPEN].
