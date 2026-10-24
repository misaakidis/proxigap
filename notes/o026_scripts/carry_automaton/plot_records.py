"""The record automaton: rows i = record index e_i(S), columns = exponent of x in F_2[x]/(x+1)^d (mod 2) or (Z/4)[x]/(x^d+1) (mod 4).
Rule: adding the point zeta^m to S maps row i -> row i + x^m * row (i-1)  (q-Pascal with velocity m).  ASCII for d = 16, PNG for d = 64."""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
def records_mod4(S, d, N):
    E = [np.zeros(d, dtype=np.int64)]; E[0][0] = 1
    for m in S:
        new = [E[0].copy()]
        for j in range(1, len(E)+1):
            prev = E[j-1]; sh = np.concatenate([-prev[d-m:], prev[:d-m]]) if m else prev.copy()
            new.append(((E[j] if j < len(E) else 0) + sh) & 3)
        E = new
    return np.array(E)                      # (|S|+1, d) mod 4
def ascii(M, title, mod):
    print(title)
    chars = {0: '.', 1: '#', 2: 'o', 3: '@'}
    for i, row in enumerate(M):
        print("%3d %s" % (i, "".join(chars[int(c) % mod] if mod == 4 else ('#' if c % 2 else '.') for c in row)))
N = 32; d = 16
full = records_mod4(list(range(d)), d, N)
ascii(full, "complete section Z/16, records mod 2 (row i = (x+1)^(16 - 2^v(i)): the ruler profile)", 2)
ascii(full, "complete section Z/16, records mod 4 ('.'=0 '#'=1 'o'=2 '@'=3): the carry digit", 4)
one = records_mod4([r for r in range(d) if r != 5], d, N)
ascii(one, "one defect at m = 5: f_i = sum_s x^(5(i-s)) P_s, the defect is a particle of velocity 5", 2)
two = records_mod4([r for r in range(d) if r not in (0, 6)], d, N)
ascii(two, "two defects {0, 6}: g_i = sum_s P_s H_(i-s)(x^6), two interacting particles", 2)
# PNG at d = 64
N = 128; d = 64
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
sets = [("complete section", list(range(d))), ("one defect m = 13", [r for r in range(d) if r != 13]), ("two defects {0, 20}", [r for r in range(d) if r not in (0, 20)])]
for col, (name, S) in enumerate(sets):
    M = records_mod4(S, d, N)
    axes[0, col].imshow(M % 2, cmap="binary", interpolation="nearest", aspect="auto"); axes[0, col].set_title(name + ": records mod 2 (fold digit)")
    axes[1, col].imshow(M, cmap="viridis", interpolation="nearest", aspect="auto"); axes[1, col].set_title(name + ": records mod 4 (fold + carry)")
    for ax in axes[:, col]: ax.set_xlabel("exponent of zeta"); ax.set_ylabel("record index i")
plt.tight_layout(); out = sys.argv[1] if len(sys.argv) > 1 else "record_automaton.png"; plt.savefig(out, dpi=110); print("saved", out)
