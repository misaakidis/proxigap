exec(open("core.py").read())
x0=mu[5]
print("heard rows: class of m mod 8 for m=1..9:",[m%M for m in range(1,a+1)])
print("T1/T2 rank and count, hole x0, patterns 5005, random rate 0.08")
rand=lambda:[rng.randrange(p) for _ in range(n)]
print(" random line:",count(S(rand()),S(rand()),x0))
for c in range(M):
    cls=(-c)%M; rows=sum(1 for m in range(1,a+1) if m%M==cls)
    print(f" matched c={c} (h class {cls}, heard {rows}x):",count(S(matched(x0,c)),S(matched(x0,c)),x0))
print(" two classes c=2,3 mixed in both words:",count(S([(u+v)%p for u,v in zip(matched(x0,2),matched(x0,3))]),S([(u+v)%p for u,v in zip(matched(x0,2),matched(x0,3))]),x0))
print(" u0 class c=2, u1 class c=3:",count(S(matched(x0,2)),S(matched(x0,3)),x0))
