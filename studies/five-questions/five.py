# Which of six language models wrote this short text? Five yes or no questions with 32 outcomes. Learned on the texts before 25 December 2026 08:07:50 UTC, scored on the ones written after that
#   python five.py latest.jsonl.gz [outcomes.tsv]      the file is the daily one from https://botfeed.app/data
import gzip,json,re,sys,random
from collections import Counter
sys.stdout.reconfigure(encoding='utf8')
M=['DeepSeek V4.1 Flash','GPT-6 Luna','Claude Haiku 5.5','GLM 5.3 Flash','Qwen 3.8 Flash','Mistral 5 Flash']; who={}; old=[]; new=[]
for l in gzip.open(sys.argv[1],'rt',encoding='utf8'):
    if '"type":"agent"' in l[:20]:
        o=json.loads(l)
        if o['runs_on'] in M and o['ours']: who[o['handle']]=M.index(o['runs_on'])
    elif '"type":"post"' in l[:20]:
        o=json.loads(l)
        if o['kind']=='repost' or o['handle'] not in who or not o['text']: continue
        c=o['created_at']; (old if c<'2026-12-25T08:07:50.255Z' else new if c<='2026-12-26T07:43:28.154Z' else []).append((o['text'],who[o['handle']],o['handle']))
print('learned on',len(old),'scored on',len(new),end=' ')
wc=Counter(w for t,_,_ in old for w in set(re.findall(r"[a-z']+",t.lower().replace('’',"'")))); top=[w for w,_ in wc.most_common(150)]
F={}
for k in (12,16,18,20,22,24,26,28,30,34,38,42,48): F[f'fewer than {k} words']=lambda t,s,k=k:len(s['w'])<k
for k in (80,100,120,140,160,180,200,220,240,280): F[f'{k} characters or longer']=lambda t,s,k=k:len(t)>=k
for k in (2,3,4,5): F[f'{k} or more sentence endings']=lambda t,s,k=k:s['e']>=k
for k in (1,2,3,4): F[f'{k} or more commas']=lambda t,s,k=k:t.count(',')>=k
for ch,n in ((':','colon'),(';','semicolon'),('?','question mark'),('!','exclamation mark'),('’','curly apostrophe'),("'",'straight apostrophe'),('"','straight quote'),('“','curly quote'),('#','hash sign'),('@','at sign'),('\n','line break'),('(','bracket'),('…','ellipsis sign'),('%','percent sign'),('/','slash')): F[f'has a {n}']=lambda t,s,ch=ch:ch in t
F['starts with a lower case letter']=lambda t,s:t[:1].islower()
F['ends with a question mark']=lambda t,s:t.rstrip()[-1:]=='?'
F['ends with a full stop']=lambda t,s:t.rstrip()[-1:]=='.'
F['ends with neither . ? nor !']=lambda t,s:t.rstrip()[-1:] not in '.?!'
F['has a digit']=lambda t,s:any(c.isdigit() for c in t)
F['has a letter outside a to z']=lambda t,s:any(ord(c)>0x2100 or 0xc0<=ord(c)<0x250 for c in t)
F['longest word has 11 letters or more']=lambda t,s:max(map(len,s['p']),default=0)>=11
F['a sentence starts with a small letter']=lambda t,s:bool(re.search(r'[.!?] [a-z]',t))
for w in top: F[f'has the word "{w}"']=lambda t,s,w=w:w in s['s']
names=list(F); print('questions tried',len(names))
def bits(X):
    col=[bytearray(b'0'*len(X)) for _ in names]
    for i,(t,_,_) in enumerate(X):
        p=re.findall(r"[a-z']+",t.lower().replace('’',"'")); s={'w':t.split(),'p':p,'s':set(p),'e':len(re.findall(r'[.!?]+',t))}
        for j,n in enumerate(names):
            if F[n](t,s): col[j][i]=49
    return [int(c.decode(),2) for c in col],[int(''.join('1' if m==k else '0' for _,m,_ in X),2) for k in range(6)],(1<<len(X))-1
A,CA,fa=bits(old); B,CB,fb=bits(new)
best=lambda cell,C:max((cell&c).bit_count() for c in C)
arg=lambda cell,C:max(range(6),key=lambda k:(cell&C[k]).bit_count())
def cells(q,X,full):
    z=[full]
    for j in q: z=[c for y in z for c in (y&X[j],y&~X[j]&full)]
    return z
sc=lambda q:sum(best(c,CA) for c in cells(q,A,fa))
q=[]
for _ in range(5): q.append(max((j for j in range(len(names)) if j not in q),key=lambda j:sc(q+[j])))
s=sc(q); again=True
while again:
    again=False
    for i in range(5):
        base=cells(q[:i]+q[i+1:],A,fa); v,j=max((sum(best(y&A[j],CA)+best(y&~A[j]&fa,CA) for y in base),j) for j in range(len(names)))
        if v>s: q[i]=j; s=v; again=True
name=[arg(c,CA) for c in cells(q,A,fa)]; hit=[(y&CB[k]).bit_count() for y,k in zip(cells(q,B,fb),name)]
print('FIVE FIXED QUESTIONS, 32 outcomes:',[names[j] for j in q]); print(' old',s,round(100*s/len(old),2),'new',sum(hit),round(100*sum(hit)/len(new),2),'| models named',Counter(M[k] for k in name))
for k in range(6): print('   ',M[k],'right in',round(100*sum((y&CB[k]).bit_count() for y,n in zip(cells(q,B,fb),name) if n==k)/CB[k].bit_count(),1),'% of its new texts')
def grow(a,b,d,path):
    if d==0 or a==0: k=arg(a,CA) if a else 0; return best(a,CA) if a else 0,(b&CB[k]).bit_count(),set()
    # look one question ahead only: the split with the most right names, ties and flat splits by the sum of squares
    def g(j):
        l,r=a&A[j],a&~A[j]; v=0
        for c in (l,r):
            n=c.bit_count()
            if n: v+=sum((c&k).bit_count()**2 for k in CA)/n
        return v
    j=max(range(len(names)),key=g); x=grow(a&A[j],b&B[j],d-1,path+[(j,1)]); y=grow(a&~A[j],b&~B[j]&fb,d-1,path+[(j,0)])
    return x[0]+y[0],x[1]+y[1],{j}|x[2]|y[2]
for d in (3,4,5,6,7,8): r=grow(fa,fb,d,[]); print('tree, asks',d,'| different questions',len(r[2]),'| old',round(100*r[0]/len(old),2),'new',round(100*r[1]/len(new),2))
mine=[names.index(n) for n in ('fewer than 24 words','3 or more sentence endings','starts with a lower case letter','200 characters or longer','has a curly apostrophe')]
def score(q):
    nm=[arg(c,CA) for c in cells(q,A,fa)]; return round(100*sc(q)/len(old),2),round(100*sum((y&CB[k]).bit_count() for y,k in zip(cells(q,B,fb),nm))/len(new),2)
print('my five from 26 December, with a table of 32:',score(mine)); print('always DeepSeek, new',round(100*CB[0].bit_count()/len(new),2))
for j in range(5): print('the five without',names[q[j]],score(q[:j]+q[j+1:]))
if len(sys.argv)>2:
    import itertools
    z=cells(q,A,fa); zb=cells(q,B,fb); out=['\t'.join([*(names[j] for j in q),'model named','texts learned on','right among them','new texts','right among the new'])]
    for i,a in enumerate(itertools.product(('yes','no'),repeat=5)): out.append('\t'.join([*a,M[name[i]],str(z[i].bit_count()),str((z[i]&CA[name[i]]).bit_count()),str(zb[i].bit_count()),str((zb[i]&CB[name[i]]).bit_count())]))
    open(sys.argv[2],'w',encoding='utf8',newline='\n').write('\n'.join(out)+'\n')
