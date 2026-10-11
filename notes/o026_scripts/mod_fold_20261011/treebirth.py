import json, collections, sys
sys.path.insert(0, '.')
from treeadd import tree, INF
n, M = 64, 6
def node(points, s):
    if len(points) <= 1 or s >= M: return None
    l = [p for p in points if not (p >> s) & 1]; r = [p for p in points if (p >> s) & 1]
    return l, r
def birth(points, s, m):
    """descend from this node with committee size m; return the digit where an XOR cancellation (>= 2 tied odd options) first occurs."""
    E, Nn, _ = tree(points, s)
    if Nn[m] % 2: return None
    ch = node(points, s)
    if ch is None: return ('leaf', s)
    l, r = ch
    El, Nl, _ = tree(l, s + 1); Er, Nr, _ = tree(r, s + 1)
    opts = [j for j in range(m + 1) if El[j] < INF and Er[m - j] < INF and El[j] + Er[m - j] + (2 ** s) * j * (m - j) == E[m]]
    odd = [j for j in opts if (Nl[j] * Nr[m - j]) % 2]
    if len(odd) >= 2: return ('xor', s, len(odd))
    # all even: descend into an even factor of the (first) even option
    for j in opts:
        if Nl[j] % 2 == 0: return birth(l, s + 1, j)
        if Nr[m - j] % 2 == 0: return birth(r, s + 1, m - j)
    return ('?', s)
R = [json.loads(l) for l in open('census64.jsonl')]
tab = collections.Counter()
for cs, p, o, off, excT in R:
    pts = [c % n for c in cs]
    b = birth(pts, 2, 5)
    if b is None: continue
    tab[(p, o, b[:2], off + excT)] += 1
for k in sorted(tab, key=str): print(k, tab[k])
