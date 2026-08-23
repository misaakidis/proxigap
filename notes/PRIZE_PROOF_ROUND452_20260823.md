# PRIZE ROUND 452 — the forcing: the collision cascade, the Lucas gate, and the reduction to one 𝔽₂-rank

**2026-08-23. Analytical + one confirming experiment.** Work on **the forcing** — the last piece
of mathematics (`CHAIN_PAPER.md` items 68–69). Four proved results, one sharp empirical
confirmation (782,388 collision pairs), and the residue reduced to a single finite
linear-algebra question over `𝔽₂`.

---

## 1. The collision cascade `[P]`

Let `T ≠ T′` collide at pencil `j` (both in the family, same certificate), `ε := 1_T − 1_{T′}`,
and `Δ(z) := E_T(z) − E_{T′}(z)`. Since `x^c = (1+u)^c = Σ_l C(c,l)u^l` **exactly** in `R`, write

> `e_j(T) − e_j(T′) = Σ_l Λ_l(j)·u^l`, `Λ_l(j) := Σ_{B⊆A_T,|B|=j} C(σ(B),l) − (\text{same for } T′)`,

with `σ(B)` the address sum. `Λ_0 = C(m,j) − C(m,j) = 0`: every coefficient of `Δ` lies in `𝔮`
(the digital theorem cancels the leading digit). Because `2` has `v_𝔮 = h`, the leading digit is
the first odd `Λ_l`; hence **a collision forces `Λ_l(j) ≡ Λ_l(j+1) ≡ 0 (mod 2)` for every
`l < h`** — `2h` exact parity conditions.

Expanding `C(σ(B),l)` (a degree-`l` polynomial in `σ(B)`) over subsets, each address-multiset
invariant of degree `t` is counted `C(m−t, j−t)` times, so

> ### `Λ_l(j) ≡ Σ_{t=1}^{\min(l,\,j)} C(m−t,\, j−t)·Δν_{l,t} \pmod 2`

with `Δν_{l,t}` the integer differences of the configurations' degree-`t` address invariants.
Equivalently, the level-`L` digit polynomial of `Δ` is `Σ_{t≤L} Δν_t·z^t(1+z)^{m−t}` over `𝔽₂`.
**The binomial rows `C(m−t, j−t)` are the cascade's gate.** — *Mechanism: the move expansion in
the second infinitesimal (addresses), read digitwise.*

## 2. Level 1, and the forcing theorem `[P + M]`

At `l = 1` only `t = 1` contributes, with `Δν_{1,1} = Σ_c ε_c·c =: Δσ` — the **address-sum
difference**:

> `δ₁(z) = Δσ·z(1+z)^{m−1}`, whence **`Δσ·C(m−1,j−1) ≡ Δσ·C(m−1,j) ≡ 0 (mod 2)`.**

So **wherever the gate `C(m−1,j−1)` is odd, every collision has even address-sum difference.** At
rate `1/2` (`m−1 = 2^{k−1}−3`, bits `{0} ∪ {2,…,k−2}`) the gate is odd exactly for
`j ≡ 1 (mod 4)` — the pinned quarter.

`[M]` **Confirmed exhaustively at `n = 32`** over all cross-orbit collision pairs of every odd
pencil:

| pencil | gate at `t=1` | pairs | with **odd** `Δσ` |
|---|---|---|---|
| `j = 1, 5, 9, 13` (`≡1 mod 4`) | **open** | 25,952 | **0** |
| `j = 3, 11` (`≡3 mod 4`) | closed | 49,056 | 10,502 |
| `j = 7` (the crystal pencil) | closed | 707,380 | 286,936 (39%) |

Zero violations where the theorem applies; ~39% odd where it does not — the gate is exactly the
dividing line, not a tendency.

## 3. The gate at the crystal pencil `[P + M]`

Since `C(m−t,j−t) = 0` for `t > j`, the cascade sees only `t ≤ j`. At the crystal pencil
`j* = m/2 = 2^{k−2}−1` the rows are **even for every `t < j*` and odd at `t = j*`** — verified at
`n = 16, 32, 64, 128`. Consequences:

- **The cascade is silent until level `j*`**, then reads `Λ_l ≡ Δν_{l,j*}`: *one condition per
  level, on the degree-`j*` invariant.* This is the anchor-transport obstruction in digit form —
  now quantified rather than merely named, and it is precisely why the middle pencil is the hard
  case (item 55: it is the root certificate, the longest path).
- At the pinned pencils the gate opens at `t = 1` and the conditions start immediately — which is
  why those families are exactly the torsion locus.

## 4. Termination: the product formula caps the cascade `[P]`

`𝔮` is the unique prime above 2 and is Galois-stable, so `v_𝔮(σα) = v_𝔮(α)` for every `σ`, giving
`v_2(N(α)) = v_𝔮(α)`; and `α := ε(x) = Σ_c ε_c x^c` has `|σ(α)| ≤ w(ε)` at every archimedean
place. Hence for `α ≠ 0`:

> **`v_𝔮(ε(x)) ≤ h·log₂ w(ε)`** — the cascade cannot run deeper than that without `ε(x) = 0`
> exactly.

And `ε(x) = 0` is a ternary vanishing sum of roots of unity, classified (kernel `(x^h+1)`): `ε` is
**antipodally symmetric**, i.e. fold-constant — the first step of the tower, after which the
difference descends (item 32) and the argument repeats one level down. *This is the forcing's
skeleton: cascade → gate → cap → exact vanishing → classification → descent.*

## 5. The residue: one `𝔽₂`-rank `[O — the forcing's remaining content]`

Collecting §1–§4, the forcing is exactly:

> **Is the map `ε ↦ (Λ_l(j), Λ_l(j+1))_{l<h}` over `𝔽₂` injective modulo the tower's symmetries?**

Counting: `2h ≈ n` conditions against `≤ 2m ≈ n` sign unknowns — **overdetermined at parity**,
with the rotation orbit as the expected kernel. The conditions are not independent (the gate
zeroes most rows), so the content is the **rank** of an explicit Lucas-structured matrix — finite,
elementary, and computable at small `n`. At the crystal pencil the rank question concentrates on
the degree-`j*` invariants, one per level.

## 6. The elementary restatement (no rings)

By item 25 applied to the difference, the collision says the two configurations' `j`-subset-sum
counts differ *antipodally balanced* at `j` and `j+1`:

> **Forcing, stated elementarily.** *If two `m`-subsets `A, A′ ⊆ ℤ/2^k` satisfy
> `N_σ(A,j) − N_σ(A′,j) = N_{σ+h}(A,j) − N_{σ+h}(A′,j)` for all `σ`, and the same at `j+1`, then
> `A′ = A + t` for some `t` (or `A′` is one of the listed symmetry images of `A`).*

A statement about subset-sum counts in a cyclic 2-group — checkable by anyone, with the digit
cascade as its engine.

## 7. Owed

(i) The rank of §5 at `n = 16, 32` (compute directly; the prediction is corank = the symmetry
orbit); (ii) the crystal pencil's degree-`j*` invariant sequence written explicitly (levels
`j*…h`); (iii) whether the gate's silence below `j*` is a theorem for all `k` (measured at four
sizes; the pattern `first odd t = j*` looks provable by Kummer on `(m−t, j−t)`).

## Fences

§1–§4 are proved; §2's empirical table is exhaustive at `n = 32` and confirms the theorem's exact
boundary. §3's gate pattern is proved per size by computation and conjectured in general (owed
(iii)). §5 is the honest residue: the forcing is now one finite rank question, not an open-ended
search. **The prize is not proved.**
