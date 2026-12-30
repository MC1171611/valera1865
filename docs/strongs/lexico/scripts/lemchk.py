from sel import *
import json
O=json.load(open('out.json')); L=json.load(open('/home/claude/concordancia-rv1865/public/datos/api/lemas.json'))
from entries import E
names={x[0].lower():x for x in L}
# etiqueta -> lemas de la concordancia
def heads(l):
    l=re.sub(r'\([^)]*\)|«|»','',l); return [w for w in re.split(r'[,\s]+',l) if w]
miss=set()
for o in O:
    for l,c in o['cnt']:
        for w in heads(l):
            if w.lower() not in names and re.sub('se$','',w.lower()) not in names: miss.add((o['n'],l,w))
print('sin entrada:',sorted(miss))
# cada fila: ¿la etiqueta coincide con un lema de la concordancia para alguna forma de la frase?
import runpy
def lem(p):
    s=set()
    for w in p.split():
        for i in F.get(w,[]): s.add(L[i][0].lower())
    return s
bad=collections.Counter()
for n in SEL:
    gs=[x.rsplit('=',1) for x in E[n][0].split(';')]
    for c,v,t,nums,_ in R:
        if n not in nums: continue
        p=clean(t).lower(); 
        for lab,rx in gs:
            if rx[0]=='@':
                if f'{c}:{v}' in rx[1:].split(',') and p=='mal': break
            elif re.search(rx,p): break
        h={re.sub('se$','',w.lower()) for w in heads(lab)}|{w.lower() for w in heads(lab)}
        if not h&lem(p): bad[(n,lab,p,tuple(sorted(lem(p)))[:6])]+=1
for k,v in bad.items(): print(k,v)
