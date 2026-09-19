"""The obstruction in the second-digit system of ns1006am: a set C of directions with  sum_{c in C} row_c = 0  (every chirality bit occurs an even
number of times) but  sum_{c in C} b_c = 1.  We list, for each of the four shadow classes at h = 32, the obstructions of smallest size and describe them."""
import itertools, sys
h = 32
CLASSES = [(0, 1, 2, 4, 6, 8, 9, 10, 17, 20, 22, 25), (0, 1, 3, 5, 7, 8, 11, 16, 17, 23, 24, 29), (0, 1, 3, 5, 8, 9, 15, 16, 19, 21, 23, 24), (0, 1, 3, 7, 8, 11, 13, 16, 17, 21, 23, 24)]
def system(A):
    t = len(A); rows = []; b = []; info = []
    for c in range(h):
        pairs = [(i, j) for i in range(t) for j in range(i, t) if (A[i] + A[j]) % h == c]
        row = 0
        for i, j in pairs:
            if i != j: row ^= (1 << i) | (1 << j)
        carr = sum(1 for i, j in pairs if A[i] + A[j] >= h)
        rows.append(row); b.append((len(pairs) // 2 + carr) % 2); info.append((len(pairs), carr, [(A[i], A[j]) for i, j in pairs]))
    return rows, b, info
for A in CLASSES:
    rows, b, info = system(A); found = None
    for size in range(1, 7):
        for C in itertools.combinations(range(h), size):
            x = 0; s = 0
            for c in C: x ^= rows[c]; s ^= b[c]
            if x == 0 and s == 1: found = C; break
        if found: break
    print(f"A = {A}")
    print(f"   smallest obstruction: directions {found}")
    for c in found:
        R, carr, pairs = info[c]
        print(f"      direction {c:2d}: R = {R}, carrying pairs = {carr}, rhs = {b[c]}, pairs = {pairs}")
    # structure: is the obstruction invariant under c -> c + h/2 ?  under negation?
    print(f"      shifted by h/2: {tuple(sorted((c + h // 2) % h for c in found))};  all directions even: {all(c % 2 == 0 for c in found)}")
