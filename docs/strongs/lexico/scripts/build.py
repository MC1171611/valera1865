from sel import *
from entries import E
import glob,sys
def nz(t): 
    t=re.sub(r'\\\+?[a-z]+\d?\*|\\\+?[a-z]+\d? ','',t).replace('¶','')
    return re.sub(r'\s+',' ',t).strip()
BK={'Mat':('41MAT','MT'),'Jua':('44JHN','JOH'),'Efe':('50EPH','EPH')}
TX={};RB={}
for k,(f,r) in BK.items():
    c=0;TX[k]={};RB[k]=rob(r);v=None
    for l in open(glob.glob(f'/home/claude/valera1865/USFM/{f}*')[0],encoding='utf-8-sig'):
        l=l.rstrip('\r\n')
        m=re.match(r'\\c (\d+)',l)
        if m: c=int(m[1]);v=None;continue
        m=re.match(r'\\v (\d+) (.*)',l)
        if m: v=int(m[1]);TX[k][c,v]=nz(m[2])
        elif re.match(r'\\[qp]\d? ',l) and v: TX[k][c,v]+=' '+nz(l)
DROP={(3004,3,9,'yo'),(2036,2,13,'yo'),(2064,17,10,'que'),(4160,6,3,'cuando'),(1325,7,7,'se'),(1325,13,12,'se'),(2147,2,8,'que'),(2980,17,5,'estando'),
 (4687,13,24,'simiente'),(1096,5,25,'acontezca que'),(630,19,9,'se casare con')}
REL={(2064,22,3,'quisieron'):'venir',(2309,22,3,'venir'):'querer'}
FIX={(630,19,9):'la despedida'}
bad=0; OUT=[]
for n in SEL:
    if n not in E: print('FALTA',n,S[n]['g']);bad+=1;continue
    g,d,v,nota=E[n]; gs=[x.rsplit('=',1) for x in g.split(';')]
    cnt=collections.Counter(); refs=collections.defaultdict(list)
    for c,vv,t,nums,_ in R:
        if n not in nums: continue
        p=clean(t).lower()
        if (n,c,vv,p) in DROP: continue
        for lab,rx in gs:
            if rx[0]=='@':
                if f'{c}:{vv}' in rx[1:].split(',') and p=='mal': break
            elif re.search(rx,p): break
        else: print('SIN GRUPO',n,p,c,vv);bad+=1;continue
        if (n,c,vv,p) in REL: lab=REL[n,c,vv,p]
        cnt[lab]+=1; refs[lab].append((c,vv,p))
    if n==630: cnt['despedir']+=1
    for l,_ in gs:
        if not cnt[l]: print('GRUPO VACIO',n,l);bad+=1
    # citas
    last=0
    for m in re.finditer(r'\(((?:Mat|Jua|Efe) \d+:\d+(?:-\d+)?(?:; (?:Mat|Jua|Efe) \d+:\d+)*)\)',d):
        rs=[(a,int(b),int(c)) for a,b,c in re.findall(r'(\w+) (\d+):(\d+)',m[1])]
        qs=re.findall(r'«([^»]*)»',d[last:m.start()]); last=m.end()
        for a,c,vv in rs:
            if (c,vv) not in TX[a]: print('NO EXISTE',n,a,c,vv);bad+=1;continue
            ok=(any(n in r[3] for r in R if (r[0],r[1])==(c,vv)) if a=='Mat' else any(w[1]==n for w in RB[a][c,vv]))
            if not ok: print('SIN NUMERO',n,S[n]['g'],a,c,vv,TX[a][c,vv][:90]);bad+=1
        if qs:
            q=qs[-1]
            if not any(q.lower() in TX[a].get((c,vv),'').lower() for a,c,vv in rs): print('CITA?',n,q,'|',[TX[a].get((c,vv)) for a,c,vv in rs]);bad+=1
            elif not any(q in TX[a].get((c,vv),'') or q[0].lower()+q[1:] in TX[a].get((c,vv),'') or q[0].upper()+q[1:] in TX[a].get((c,vv),'') for a,c,vv in rs): print('MAYUS',n,q);bad+=1
    P=collections.Counter(p for vv in MT.values() for a,b,p in vv if b==n)
    ty=P.most_common(1)[0][0] if P else 'V'
    gen=collections.Counter(p.split('-')[1][2] for p in P.elements() if p.startswith('N-') and len(p.split('-')[1])==3).most_common(1)
    OUT.append(dict(n=n,g=S[n]['g'],t=S[n]['t'],ty=ty[0] if not ty.startswith('HEB') else 'H',gen=gen[0][0] if gen else '',tot=sum(cnt.values()),cnt=cnt.most_common(),d=d,v=v,nota=nota,rv=sum(P.values()),en=(S[n]['der']+' '+S[n]['d']).strip()))
print('errores',bad,'entradas',len(OUT))
for o in OUT:
    if o['tot']!=o['rv'] : print(o['n'],o['g'],o['tot'],o['rv'],end='; ')
json.dump(OUT,open('out.json','w'),ensure_ascii=False)
