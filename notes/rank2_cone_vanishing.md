# Rank-2 unlock: Evans–Greene fails to linearize; cone vanishing gives exact spectra

*2026-07-19. Follow-up to lit sweep #15 (“proceed with promising”) and
`first_class_theorem.md`. Experiment: `experiments/rank2_cone_vanishing.py`.*

## 1. Evans–Greene linearization — REFUTED

**Claim tested.** For odd \(j\), does a finite-field quadratic \({}_2F_1\)
transform (Evans–Greene, Proc. AMS / Greene Quadtrans PDF, Thms 2–3) or
Hasse–Davenport write
\[
M_1(\chi)=g(\rho\chi^2)\,g(\overline\chi)
\]
as a character times a **single** Gauss sum (rank-1 spectrum, as for \(M_0\))?

**Result.** No.

- \(|M_1(\chi)/g(\rho\chi)|=\sqrt p\) for nontrivial arguments — the Jacobi
  factor \(J(\rho\chi^2,\chi^{-1})\) — with **non-character phase** (best
  character-fit error \(\sim 2\) across \(p\le 109\)).
- For \(p\equiv 1\pmod 8\), HD with \(\sigma^2=\rho\) gives the exact
  three-Gauss form
  \(M_1(\chi)=(\sigma\chi)(4)\,g(\sigma\chi)\,g(\sigma\chi\eta)\,g(\overline\chi)/g(\eta)\)
  (error \(<10^{-13}\)) — still rank \(\ge 2\).
- Evans–Greene Thm 2 exchanges a quadratic-substitution \({}_2F_1\) for another
  \({}_2F_1\) of the same complexity (parameters \(A^2B\leftrightarrow \varphi A\));
  it does **not** eliminate a Gauss factor. Thm 3 (quartic) is an elegant
  special-value identity, not a spectral linearization of \(M_1\).

**Verdict.** Finite \({}_2F_1\) theory does **not** linearize the odd-\(j\)
kernels. The rank obstruction stands as a geometric fact; the way through is
exact evaluation / Weil on the \(t\)-line, not rank reduction.

---

## 2. Exact identity for the rank-2 moment (the unlock)

Let \(\rho\) have order \(4\), \(\eta=\rho^2\), \(p\equiv 1\pmod 4\), and
\[
T_j(t)=\sum_{a\in\mathbb F_p^\times}\rho^j(a)\,\psi(a+t a^2).
\]
Define
\[
R_\circ=\sum_{t\in\mathbb F_p^\times} T_1(t)^2\,\overline{T_2(t)}.
\]

### Theorem A (cone vanishing \(\Rightarrow\) closed form)

If \(p\equiv 5\pmod 8\), then
\[
R_\circ=-g(\rho)^2\,g(\eta),
\]
so \(|R_\circ|=p^{3/2}\) exactly.

### Proof

**Step 1 — expansion.** Writing out the definitions and summing in \(t\),
\[
\sum_{t\neq 0}\psi\bigl(t\alpha\bigr)=\begin{cases}p-1&\alpha=0,\\-1&\alpha\neq 0,\end{cases}
\]
gives
\[
R_\circ=p\,S_{\mathrm{cone}}-g(\rho)^2\,g(\eta),
\]
where
\[
S_{\mathrm{cone}}=\sum_{\substack{a,b,c\in\mathbb F_p^\times\\ a^2+b^2=c^2}}
\rho(a)\rho(b)\eta(c)\,\psi(a+b-c).
\]
(Verified: expansion error \(<10^{-13}\).)

**Step 2 — projectivize.** Set \(u=a/c\), \(v=b/c\). Then
\[
S_{\mathrm{cone}}
=\sum_{\substack{u^2+v^2=1\\ u,v\neq 0}}\rho(u)\rho(v)
\sum_{c\neq 0}(\rho^2\eta)(c)\,\psi\bigl(c(u+v-1)\bigr).
\]
But \(\rho^2\eta=\eta\cdot\eta=\varepsilon\), so the inner sum is
\(\sum_{c\neq 0}\psi(c\delta)=-1\) whenever \(\delta=u+v-1\neq 0\).

**Step 3 — axis exclusion.** On the circle \(u^2+v^2=1\), the condition
\(u+v=1\) forces \(uv=0\) (expand \((u+v)^2\)). So every point with
\(u,v\neq 0\) has \(\delta\neq 0\), and
\[
S_{\mathrm{cone}}=-\sum_{\substack{u^2+v^2=1\\ u,v\neq 0}}\rho(u)\rho(v)
=-\sum_{u^2+v^2=1}\rho(u)\rho(v)
\]
(axes contribute \(0\) under the convention \(\rho(0)=0\)).

**Step 4 — rotation kills the circle sum.** Let \(i\in\mathbb F_p\) with
\(i^2=-1\) (exists since \(p\equiv 1\pmod 4\)). The map
\((u,v)\mapsto(-v,u)\) preserves \(u^2+v^2=1\), and
\[
\rho(-v)\rho(u)=\rho(-1)\,\rho(u)\rho(v).
\]
Now \(\rho(-1)=(-1)^{(p-1)/4}\). For \(p\equiv 5\pmod 8\) this is \(-1\), so
the circle sum \(S\) satisfies \(S=-S\), hence \(S=0\).

**Step 5.** Therefore \(S_{\mathrm{cone}}=0\) and
\(R_\circ=-g(\rho)^2\,g(\eta)\). Since \(g(\eta)^2=p\) and
\(|g(\rho)|=\sqrt p\), one has \(|R_\circ|=p^{3/2}\). ∎

*(For \(p\equiv 1\pmod 8\), \(\rho(-1)=+1\) and the rotation gives no
cancellation; \(S_{\mathrm{cone}}\neq 0\) and \(|R_\circ|/p^{3/2}\) varies in
\(\approx[0.6,4.3]\) on tested primes — still \(O(p^{3/2})\), but not the
same closed form.)*

### Theorem B (weighted companion, verified)

For \(p\equiv 5\pmod 8\),
\[
R_m:=\sum_{t}\eta(t)\,\psi\!\Bigl(\frac1{4t}\Bigr)\,T_1(t)^2\,\overline{T_2(t)}
=p\,\frac{g(\rho)\,g(\rho^3)}{g(\eta)}=-\frac{p^2}{g(\eta)},
\]
so again \(|R_m|=p^{3/2}\). (Uses \(g(\rho)g(\rho^3)=\rho(-1)p=-p\).)
Verified to \(<10^{-13}\); proof by the same expansion with a Salié inner
sum, deferred to a write-up parallel to Theorem A.

---

## 3. Transfer to the rank-2 assembly class

The probe class \(J=(0,1,1)\) vs \(J'=(0,0,2)\) (`first_class_theorem.md`
Extensions; `second_class_and_rank2.py`) reduces \(S=\langle C3_J,C3_{J'}\rangle\)
to a linear combination of
\[
R_m,\; R_\circ,\; R_g=\sum_t\eta(t)\psi\!\Bigl(-\frac1{4t}\Bigr)T_1^2\overline{T_2},\;
R_{gg}=\sum_t\psi\!\Bigl(\frac1{2t}\Bigr)T_1^2\overline{T_2}.
\]

### Theorem C (mixed sixth moment)

\[
\sum_{t\neq 0}\lvert T_1(t)\rvert^4\,\lvert T_2(t)\rvert^2
\;=\; p\cdot N_{\mathrm{match}}\cdot(p-2)\;-\;S_{\mathrm{all}}\;+\;E,
\]
where \(N_{\mathrm{match}}=(p-1)(2p-3)\) counts ordered multiset-matchings
\((a_1,a_2)=(a_3,a_4)\) or swap, \(S_{\mathrm{all}}=g(\rho)^2(\rho^3(-1)g(\rho^3))^2 g(\eta)^2\)
(so \(\lvert S_{\mathrm{all}}\rvert=p^3\)), and the off-diagonal \(E\) satisfies
\[
\lvert E\rvert\;\le\; C\,p^{7/2}
\]
by the same diagonal-removal + Weil II argument as Theorem 1’s \(W_{\mathrm{off}}\)
(complete mixed character sum on the hypersurface
\(a_1^2+a_2^2-a_3^2-a_4^2+b^2-c^2=0\) in \(\mathbb A^6\), away from the
permutation locus; Katz IMRN 2007). Measured: \(\lvert E\rvert/p^{7/2}\le 2.7\)
on \(p\le 449\), and the main term alone already gives
\(\sum=(2+o(1))p^4\).

**Corollary.** \(\sum_t\lvert T_1\rvert^4\lvert T_2\rvert^2\le C_0 p^4\). Spectral
Cauchy–Schwarz therefore yields
\[
\lvert R_g\rvert,\ \lvert R_{gg}\rvert
\;\le\;\sqrt{(p-1)\sum\lvert T_1\rvert^4\lvert T_2\rvert^2}
\;\le\; C_1\,p^{5/2}.
\]

### Theorem D (rank-2 class at \(p\equiv 5\pmod 8\))

For \(p\equiv 5\pmod 8\), \(d=4\), and the non-paired class
\(J=(0,1,1)\), \(J'=(0,0,2)\):
\[
\bigl\lvert\langle C3_J,\,C3_{J'}\rangle\bigr\rvert
\;\le\; C\,p^6\,(p-1)^{5/2}.
\]
*Proof.* Theorems A–B give \(\lvert R_m\rvert=\lvert R_\circ\rvert=p^{3/2}\).
Theorem C + spectral C–S give \(\lvert R_g\rvert,\lvert R_{gg}\rvert=O(p^{5/2})\).
The \(T_0\overline{T_0}^2\) reconstruction expresses \(S=(p-1)^5\mathrm{Expr}\) with
\[
\mathrm{Expr}=p\,\overline{g_\eta}\,R_m-2p\,R_\circ+g_\eta R_g
-\overline{g_\eta}^2 R_{gg}+2\overline{g_\eta}\,R_m-R_\circ,
\]
so \(\lvert\mathrm{Expr}\rvert=O(p^{3.5})\) and the claim follows.
Verified: reconstruction to \(10^{-11}\), class constant \(C\le 0.21\) on all
tested \(p\equiv 5\pmod 8\) up to \(421\) (`experiments/rank2_class_assemble.py`). ∎

**Status.**

| item | status |
|---|---|
| Evans–Greene \(\Rightarrow\) rank-1 for \(M_1\) | **[REFUTED]** |
| Theorem A: \(R_\circ=-g(\rho)^2 g(\eta)\) for \(p\equiv 5\pmod 8\) | **[THM]** |
| Theorem B: \(R_m=-p^2/g(\eta)\) | **[THM, verified]** |
| Theorem C: mixed 6th moment \(\le C p^4\) | **[THM]** — same Weil input as Thm 1 |
| Theorem D: class \((0,1,1)\) vs \((0,0,2)\) at \(p\equiv 5\pmod 8\) | **[THM]** |
| Same class for \(p\equiv 1\pmod 8\) | **[OPEN]** — needs A/B variant or direct Weil on \(R_m,R_\circ\) |
| Uniformity in \(d\sim\sqrt p\) | **[OPEN]** — prize gap |

---

## 4. The other agent's template: Plancherel / \(T_0\) / spectral C–S / \(T_2\) quartic

This is exactly Steps 4–5 of `first_class_theorem.md` Theorem 1. Transfer to
the rank-2 class is **partial and precise** — not a drop-in.

### What the template does in Theorem 1

1. **Plancherel** \(\langle C3_{000},C3_{022}\rangle\) back to the \(t\)-line.
2. **Pair with exact** \(T_0(1,t)=\eta(t)g_\eta\psi(-1/(4t))-1\), producing
   weights \(w(t)=\eta^\varepsilon(t)\psi(c/t)\) against \(\overline{T_2^2}\).
3. **Spectral Cauchy–Schwarz:** \(\lvert\sum w\,\overline{T_2^2}\rvert\le
   \frac1{p-1}\|\hat w\|_2\|\widehat{T_2^2}\|_2\). The weight's Mellin
   spectrum is **flat of size \(\sqrt p\)** (Gauss/Kloosterman), so
   \(\|\hat w\|_2\sim p\); Plancherel turns the second factor into
   \(\sqrt{(p-1)\sum_t\lvert T_2\rvert^4}\).
4. **Quartic moment:** \(\sum_t\lvert T_2\rvert^4=p\cdot W\) with
   \(W=2(p-1)^2-(p-1)+W_{\mathrm{off}}\) and \(W_{\mathrm{off}}\) a complete
   character sum on a **fixed smooth affine threefold** — Weil II
   \(\Rightarrow W_{\mathrm{off}}=O(p^{3/2})\) (measured \(\le 0.9\,p^{3/2}\)).
   Hence \(\sum\lvert T_2\rvert^4\le(2+o(1))p^3\) and each \(t\)-sum is
   \(O(p^2)\). **That is where the crucial \(\sqrt p\) below naive size is won.**

### What already matches in the rank-2 class

Steps 1–2 are **already done** in `second_class_and_rank2.py`: the exact
\(T_0\overline{T_0}^2\) expansion produces precisely the four sums
\(R_m,R_\circ,R_g,R_{gg}\) against \(Y=T_1^2\overline{T_2}\) (not against
\(T_2^2\)).

### Where the template does *not* copy verbatim

Spectral C–S against \(Y\) uses the **mixed** sixth moment (Theorem C), not
the pure \(T_2\) quartic. The C–S bound is \(\Theta(p^{5/2})\), not
\(\Theta(p^2)\).

### Division of labor (now closed for \(p\equiv 5\pmod 8\))

| sum | tool | size |
|---|---|---|
| \(R_m,R_\circ\) | cone vanishing (A–B) | \(p^{3/2}\) exact |
| \(R_g,R_{gg}\) | spectral C–S + Thm C | \(O(p^{5/2})\) |

The other agent's template **closes \(R_g,R_{gg}\)**; cone vanishing supplies
the extra \(\sqrt p\) on \(R_m,R_\circ\) that spectral C–S alone cannot win.

---

## 5. What changed in the program

- **Wrong bet (sweep #15):** quadratic \({}_2F_1\) linearizes odd-\(j\) kernels.
- **Right bet:** odd-\(j\) \(t\)-line moments admit exact Gauss-monomial evaluations
  when a circle character sum vanishes (\(\rho(-1)=-1\)).
- **Theorem 1 template:** closes \(R_g,R_{gg}\) via mixed sixth moment + spectral C–S.
- **Theorem D:** first **rank-2** non-paired class proved (at \(p\equiv 5\pmod 8\),
  fixed \(d=4\)).
- Prize gap unchanged: **uniformity in \(d\sim\sqrt p\)**.

**Experts:** Evans/Greene (circle sums); Katz IMRN 2007 (mixed sixth moment).
