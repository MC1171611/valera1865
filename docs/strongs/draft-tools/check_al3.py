# independent statistical alignment, whole NT, NO hand tags at all
import sys,glob,math,pickle,re,collections,unicodedata
sys.path.insert(0,'/tmp/w')
import lib
def greek(p):
  return {f'{a}:{b}':[(n,w,q,{'':0,'S':1,'E':2}[v]) for w,n,q,v in t] for (a,b),t in lib.greek(p).items()}
DD='/home/claude/valera1865/USFM/'
MAP=dict(zip('MT MR LU JOH AC RO 1CO 2CO GA EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JO 2JO 3JO JUDE RE'.split(),range(41,68)))
def usfm(p):
  o={};c=v=None
  for l in open(p,encoding='utf-8-sig'):
    l=l.rstrip()
    if l.startswith('\\c '): c=l.split()[1];v=None
    elif l.startswith('\\v '): _,v,t=(l.split(' ',2)+[''])[:3];o[f'{c}:{v}']=t
    elif v and re.match(r'\\(q\d?|p|m)\b',l): o[f'{c}:{v}']+=' '+re.sub(r'^\\\w+\s*','',l)
  return o
def clean(t):
  t=re.sub(r'\\add (.*?)\\add\*',lambda m:' ' if m.start()==0 or t[m.start()-1]==' ' else m[0],t)
  return re.findall(r'[a-záéíóúüñ]+',re.sub(r'\\\w+\*?|¶|\[.*?\]','',t).lower())
def st(w):
  w=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c)); return w[:5] if len(w)>5 else w
if __name__=='__main__':
  P=[]
  for b,n in MAP.items():
    u=usfm(glob.glob(DD+'%d*'%n)[0]);g=greek(b)
    for k in g:
      if k in u and g[k]: P.append(([t[0] for t in g[k] if t[3]!=2],[st(x) for x in clean(u[k])]))
  print(len(P))
  def em(P,rev):
    t=collections.defaultdict(lambda:1e-2)
    for it in range(8):
      c=collections.defaultdict(float);T=collections.defaultdict(float)
      for a,b in P:
        s,g=(b,a) if rev else (a,b);la,lb=len(s),len(g)
        if not la or not lb: continue
        for j,y in enumerate(g):
          q=[t[x,y]*math.exp(-6*abs(i/la-j/lb)) for i,x in enumerate(s)];q0=t[0,y]*.1;z=sum(q)+q0
          for x,p in zip(s,q): c[x,y]+=p/z;T[x]+=p/z
          c[0,y]+=q0/z;T[0]+=q0/z
      t=collections.defaultdict(lambda:1e-7,{k:v/(T[k[0]]+1) for k,v in c.items() if v>1e-4})
    return dict(t)
  r=sys.argv[1]=='1';pickle.dump(em(P,r),open(f'm{int(r)}.pkl','wb'))
