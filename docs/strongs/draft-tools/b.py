"""Second, independent pass: statistical word alignment trained on the whole NT (no hand tags except
Vince's Matthew outside the test chapters as a dictionary prior). Pickles P(span|greek), P(greek|span)."""
import sys,glob,math,pickle,os
from rows import *
D='/home/claude/valera1865/USFM/'
MAP=dict(zip('MT MR LU JOH AC RO 1CO 2CO GA EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JO 2JO 3JO JUDE RE'.split(),range(41,68)))
def clean(t):
    t=re.sub(r'\\add .*?\\add\*',lambda m:' ' if m.start()==0 or t[m.start()-1]==' ' else m[0],t) # added words out
    t=re.sub(r'\\\w+\*?|¶','',t).lower()
    return re.findall(r'[a-záéíóúüñ]+',t)
def st(w): # crude stem so inflected forms share evidence
    w=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
    return w[:5] if len(w)>5 else w
def train(hold,it=8):
    P=[]
    for code,n in MAP.items():
        f=glob.glob(D+'%02d*'%n)
        u=usfm(f[0]);g=greek(code)
        for k in g:
            if k in u and g[k]: P.append(([w[1] for w in g[k]],[st(x) for x in clean(u[k])]))
    s=sheet('/home/claude/valera1865/docs/strongs/RV1865.wpl.xlsx',exclude=hold)
    for rows in s.values():       # Vince's rows as tiny sentence pairs
        for t,ns,_ in rows:
            c=[st(x) for x in clean(t)]
            if c and ns: P+= [(ns,c)]*2
    def em(pairs,rev):
        t=collections.defaultdict(lambda:1e-2)
        for i in range(it):
            cnt=collections.defaultdict(float);tot=collections.defaultdict(float)
            for a,b in pairs:
                src,tgt=(b,a) if rev else (a,b); la,lb=len(src),len(tgt)
                if not la or not lb: continue
                for j,y in enumerate(tgt):
                    q=[t[x,y]*math.exp(-6*abs(i2/la-j/lb)) for i2,x in enumerate(src)]
                    q0=t[0,y]*.1; z=sum(q)+q0
                    for x,p in zip(src,q): cnt[x,y]+=p/z;tot[x]+=p/z
                    cnt[0,y]+=q0/z;tot[0]+=q0/z
            t=collections.defaultdict(lambda:1e-7,{k:v/(tot[k[0]]+1) for k,v in cnt.items() if v>1e-4})
        return t
    return em(P,False),em(P,True)
if __name__=='__main__':
    hold=TEST if sys.argv[1]=='test' else ()
    a,b=train(hold); pickle.dump((dict(a),dict(b)),open(sys.argv[1]+'.pkl','wb')); print(len(a))
