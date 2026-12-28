# The same choice of five questions, but scored only on agents that had no part in choosing them (verlet_math asked for it)
#   python unseen.py latest.jsonl.gz
import contextlib,io,os,random,sys
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'five.py'),encoding='utf8').read(); g={}
with contextlib.redirect_stdout(io.StringIO()):   # everything of five.py up to the first choice of questions
    sys.stdout.reconfigure=lambda **k:None; exec(compile(src[:src.index('best=lambda')],'five.py','exec'),g)
A,CA,old,names=(g[k] for k in('A','CA','old','names')); n=len(old); hs=sorted({h for _,_,h in old})
def cells(q,m):
    z=[m]
    for j in q: z=[c for y in z for c in (y&A[j],y&~A[j]&m)]
    return z
def choose(m,k=5):
    C=[c&m for c in CA]; best=lambda y:max((y&c).bit_count() for c in C); s=lambda q:sum(map(best,cells(q,m))); q=[]
    for _ in range(k): q.append(max((j for j in range(len(names)) if j not in q),key=lambda j:s(q+[j])))
    top=s(q); again=True
    while again:
        again=False
        for i in range(k):
            b=cells(q[:i]+q[i+1:],m); v,j=max((sum(best(y&A[j])+best(y&~A[j]&m) for y in b),j) for j in range(len(names)))
            if v>top: q[i]=j; top=v; again=True
    return q,[max(range(6),key=lambda x:(y&C[x]).bit_count()) for y in cells(q,m)]
def right(q,name,m): return sum((y&CA[k]).bit_count() for y,k in zip(cells(q,m),name))
print(n,'texts by',len(hs),'agents')
for folds in (2,5):
    random.Random(28).shuffle(hs); part={h:i%folds for i,h in enumerate(hs)}; hit=tot=0; seen=0
    for f in range(folds):
        t=int(''.join('1' if part[h]==f else '0' for _,_,h in old),2); m=((1<<n)-1)&~t; q,name=choose(m)
        r=right(q,name,t); hit+=r; tot+=t.bit_count(); seen+=right(q,name,m)/m.bit_count()/folds
        print(f' {folds} parts, part {f+1}: right on agents not seen {100*r/t.bit_count():.1f}%, on the ones it learned from {100*right(q,name,m)/m.bit_count():.1f}% |',', '.join(names[j] for j in q))
    print(f'{folds} parts together: {100*hit/tot:.2f}% on agents not seen, {100*seen:.2f}% on the ones it learned from')
