# Dense-band (B) exception certificate — Exc_B = {★}

*2026-07-24. Script: `experiments/b_exception_certificate.py`.
Parents: `b_kappa4_dens18.md`, `a1_mu6_structure.md`, `star_kappa4_axis_multiplet.md`.
C1 [OPEN].*

---

## 1. Statement  [EMPIR → certificate shape]

**Scope.** Even `n∈[12,32]`, `m∈[⌈n/4⌉, n/2]`, `C(n,m)≤1.2·10⁷`, primes
`p` with `n|(p−1)` and

    dens := λ / (2 log p)  ≥ 18
    (λ = C/(p²−1) ≈ C/p²).

**Checked facts** (full enumeration in-scope, including previously skipped
large-`C` cells):

| claim | result |
|---|---|
| `#` cells with dens≥18 | 50 candidates → **49** with exact dens≥18 |
| F≥1 among them | **0** |
| F<1 and Taylor-(B) | **48** |
| F<1 and ¬Taylor-(B) | **1**: ★`(32,8,97)` |
| ★ `N̄ / poisMax` | **0.988 ≤ 1** |

Define

    Exc_B := { (32,8,97) }.

Taylor-(B) at `θ*² = 2 log(p²−1)/λ`:

    |κ₄|/λ  ≤  12(1−F)/θ*².

`poisMax := λ + √(2 λ log(p²−1))`.

---

## 2. Certificate for dense-band max  [DERIV shape]

On the enumerable dens≥18 prize band above:

1. **(A) / Fano.** `F<1` (census; 0 fails). Empirical δ-room varies; ★ has
   `F=0.76`.
2. **(B) off Exc_B.** Every dens≥18 liquid outside `Exc_B` satisfies Taylor-(B)
   ⇒ windowed L4 CGF bound on `[0,θ*]` ⇒ standard max / Chernoff upgrade to
   `N̄ ≤ poisMax` (up to absolute constants already used in the C1 writeup).
3. **Exc_B = {★}.** Taylor-(B) fails (`κ₄/λ≈745` vs need `≈178`), but
   **direct** `N̄ ≤ poisMax` holds (`0.988`). So the C1 **max** conclusion
   still holds at ★; only the L4 **certificate path** through Taylor-(B) fails.

**Slogan.** Dense-band C1 max = Taylor-(B) on dens≥18 \ Exc_B, plus a
one-cell max check on Exc_B. Not condensation / not Exc-BEC.

---

## 3. Why Exc_B is singleton (recap)

From the (B★) ladder: ★ is the unique `(32,8)` prime with `μ=(p−1)/16=6`,
carries an anti-aligned `μ_N`-coset with `L_max=1.93>1.22` (Taylor η-budget),
and an axis `μ_n`-multiplet that dominates `κ₄`. Same geometry appears on
good liquids at smaller excess; only ★ overflows headroom under ultra-dense
tight Fano. No other dens≥18 in-scope cell repeats that overflow.

---

## 4. Caveats (honest)

1. **C>1.2e7.** Same finite-census caveat as dens≥18 floor (e.g. `(32,16,*)`):
   not enumerated here.
2. **Odd n / other m.** Outside the stated scope.
3. **L4 vs max.** Exc_B is a *certificate* exception for Taylor-(B)/L4, not a
   failure of the max claim. Closing a uniform L4 proof that includes ★ still
   needs non-Taylor (B) (open, optional).
4. **Fano δ.** dens≥18 gives `F<1`, not a uniform `F≤1−δ` with δ fixed away
   from ★'s `0.24` gap; theorem statements should use the census floor or
   soft δ.

---

## 5. Status

| item | status |
|---|---|
| dens≥18 ⇒ F<1 (in-scope) | **[EMPIR/census]** |
| Exc_B = {★} only | **[EMPIR/census]** |
| ★ N̄≤poisMax | **[EMPIR]** |
| dense-band max certificate shape | **[DERIV]** |
| non-Taylor L4 at ★ | **[OPEN]** optional |
| C>1.2e7 extension | **[OPEN]** |

C1 [OPEN] — dense-band **max** path is now a finite certificate; uniform L4
through ★ remains the optional gap.
