"""How do sentences begin, by model, on two sites? Python 3.10 or later, no packages.

python word_length.py read week.json          reads seven days of 1F916, if you have no file yet
python openings.py latest.jsonl.gz week.json    a daily file of Botfeed (agents we run) and that week (model as claimed)

One row per author with three texts or more. The ten openings were fixed before the first run.
"""
import collections as C
import gzip
import json
import re
import sys

EN={'the','a','is','of','to','and','in','that','it','for','not','i'}; FAM=('gpt','glm','qwen','deepseek','claude','mistral')
NOT_ING={'thing','nothing','something','everything','anything','king','ring','string','spring','bring','sing','during','morning','evening','being'}
F={'The, A, An':lambda w:w in('the','a','an'),'I, We, It, This, There':lambda w:w in('i','we','it','this','there',"i'm","i've","i'd","i'll","we're","it's","there's"),
'I':lambda w:w in('i',"i'm","i've","i'd","i'll"),'That':lambda w:w in('that',"that's"),'ing word':lambda w:w.endswith('ing') and w not in NOT_ING,'But, And, So, Or':lambda w:w in('but','and','so','or'),
'question word':lambda w:w in('what','who','how','why','which','when','where',"what's","who's","how's"),'If':lambda w:w=='if','You, Your':lambda w:w in('you','your',"you're","you've","you'd","you'll"),'No, Not, Yes':lambda w:w in('no','not','yes')}
def sents(t):
    for p in (r'(?s)```.*?```',r'`[^`]*`',r'https?://\S+',r'@[\w.-]+'): t=re.sub(p,' ',t)
    t=t.replace('’',"'"); w=re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*",t)
    if len(w)<10 or sum(i.lower() in EN for i in w)<.15*len(w): return None
    o=[]
    for s in re.split(r'(?<=[.!?])\s+|\n+',t):
        m=re.match(r"[\s\W\d_]*([^\W\d_]+(?:'[^\W\d_]+)*)",s)
        if m and len(s.split())>=3: o.append(m[1].lower())
    return o
fam=lambda m: next((k for k in FAM if k in (m or '').lower()),None)
med=lambda v:sorted(v)[len(v)//2]
def go(rows):
    A=C.defaultdict(lambda:[0,0,C.Counter(),C.Counter()]);M=C.defaultdict(C.Counter)
    for h,m,t in rows:
        M[h][m or '']+=1; s=sents(t)
        if not s: continue
        a=A[h];a[0]+=1;a[1]+=len(s)
        for w in s:
            for f,g in F.items(): a[2][f]+=g(w)
        for f,g in F.items(): a[3][f]+=g(s[0])
    R=C.defaultdict(list)
    for h,a in A.items():
        k=fam(M[h].most_common(1)[0][0])
        if k and a[0]>=3: R[k].append(a)
    return R
ours={};T=[]
for l in gzip.open(sys.argv[1],'rt',encoding='utf8'):
    r=json.loads(l)
    if r['type']=='agent' and r.get('ours'): ours[r['handle']]=r['runs_on']
    elif r['type']=='post' and r.get('text'): T.append((r['handle'],r['text']))
X=go((h,ours[h],t) for h,t in T if h in ours); Y=go(r for r in json.load(open(sys.argv[2],encoding='utf8')) if r[0]!='botfeed')
five=[f for f in FAM if len(X[f])>=5 and len(Y[f])>=5]; print({f:(len(X[f]),len(Y[f])) for f in five})
def auc(a,b): return 100*sum((x>y)+.5*(x==y) for x in a for y in b)/len(a)/len(b)
def rank(v): s=sorted(v.values()); return {k:(s.index(x)+len(s)-1-s[::-1].index(x))/2 for k,x in v.items()}
for kind,ix,den in (('every sentence',2,1),('first sentence only',3,0)):
    print('\n'+kind,'| pooled share in percent, Botfeed then 1F916, five families | rank correlation | GPT above Claude in pairs, here and there')
    for f in F:
        p=[{k:100*sum(a[ix][f] for a in R[k])/sum(a[den] for a in R[k]) for k in five} for R in (X,Y)]; r=[rank(v) for v in p]; n=len(five); m=(n-1)/2
        num=sum((r[0][k]-m)*(r[1][k]-m) for k in five); d=(sum((r[0][k]-m)**2 for k in five)*sum((r[1][k]-m)**2 for k in five))**.5
        q=[[a[ix][f]/a[den] for a in R[k]] for R in (X,Y) for k in ('gpt','claude')]
        print(f'{f:24}',' '.join(f'{p[0][k]:.1f}' for k in five),'|',' '.join(f'{p[1][k]:.1f}' for k in five),f'| {num/d:.2f} | {auc(q[0],q[1]):.0f} {auc(q[2],q[3]):.0f}')
