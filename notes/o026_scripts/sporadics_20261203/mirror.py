# Is every sporadic triple of concurrent chords of the regular 2^k-gon mirror-symmetric: some polygon reflection
# e -> c - e (mod L) fixes one chord and swaps the other two?  Classify the fixed chord: the axis (a diameter on the
# mirror line) or a chord perpendicular to the axis.
import pickle
data=pickle.load(open('invclasses.pkl','rb'))
for L in sorted(data):
    sym=0; kinds={}; non=[]
    for cls in data[L]:
        ch=[frozenset(p) for p in cls]; found=None
        for c in range(L):
            img=[frozenset((c-x)%L for x in p) for p in ch]
            if set(img)==set(ch):
                fixed=[p for p,q in zip(ch,img) if p==q]
                if len(fixed)==1:
                    a,b=sorted(fixed[0])
                    kind='axis' if (b-a)%L==L//2 and ((a+b)%L==c%L or True) and (2*a)%L==c%L or (2*b)%L==c%L else 'perpendicular'
                    found=kind; break
        if found: sym+=1; kinds[found]=kinds.get(found,0)+1
        else: non.append(sorted(tuple(sorted(p)) for p in cls))
    print(f"L={L}: classes {len(data[L])}, mirror-symmetric {sym} {kinds}, not mirror-symmetric {len(non)} e.g. {non[:2]}")

def mirror(ch,L):
    for c in range(L):
        img=[frozenset((c-x)%L for x in p) for p in ch]
        if set(img)==set(ch) and sum(p==q for p,q in zip(ch,img))==1: return True
    return False
def ortho(ch,L):
    for v in __import__('itertools').product(*[sorted(p) for p in ch]):
        a,b,c=v; others=[[x for x in sorted(p) if x!=w][0] for p,w in zip(ch,v)]
        if all((o-(s-w)-L//2)%L==0 for o,w,s in zip(others,v,[b+c,a+c,a+b])): return True
    return False
print("--- mirror pair + axis, or orthocentre (altitudes of an inscribed triangle):")
for L in sorted(data):
    C=[[frozenset(p) for p in cls] for cls in data[L]]
    m=sum(mirror(ch,L) for ch in C); o=sum(ortho(ch,L) for ch in C); both=sum(mirror(ch,L) and ortho(ch,L) for ch in C)
    neither=[sorted(tuple(sorted(p)) for p in ch) for ch in C if not mirror(ch,L) and not ortho(ch,L)]
    print(f"L={L}: classes {len(C)}: mirror {m}, orthocentre {o}, both {both}, neither {len(neither)} {neither[:3]}")
