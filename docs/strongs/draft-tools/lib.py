import re,openpyxl,unicodedata,collections
G='/tmp/gk/tr/parsed/%s.UTR'
def norm(form,num,parse):
    f=form
    if num==3004:
        if re.match(r'(eip)',f): return 2036
        if re.match(r'(er(w|ei|ou)|eirh)',f): return 2046
        if re.match(r'(erre|rhq)',f): return 4483
    if num==2046 and re.match(r'(erre|rhq)',f): return 4483
    if num==3708:
        if f=='idou': return 2400
        if f=='ide' or f=='idete' and 'AM' in parse: return 2396 if f=='ide' else 1492
        if re.match(r'(eid|id)',f): return 1492
        if re.match(r'(oy|of|wfq)',f): return 3700
    if num==2068 and re.match(r'(e?fag)',f): return 5315
    if num==4183:
        if '-C' in parse: return 4119
        if '-S' in parse: return 4118
    return num
# Robinson's file merges or mislabels these; the Strong's entry follows the Greek word and Mateo's own tagging
FIX={('MR',4,41,10):686,('MR',11,13,9):686,('MR',13,23,5):4280,('MR',14,41,10):3063,('MR',15,47,10):4226}
def greek(code):
    t=open(G%code,encoding='latin-1').read()
    out={}
    for m in re.finditer(r'(?ms)^\s?(\d+):(\d+)\s(.*?)(?=^\s?\d+:\d+\s|\Z)',t):
        toks=re.findall(r'\||\{[^}]*\}|[^\s|{}]+',re.sub(r'\(\d+:\d+\)','',m[3])); w=[];state='';i=0;pend=None
        bar=0
        for k in toks:
            if k=='|':
                bar=(bar+1)%3; continue
            v={0:'',1:'S',2:'E'}[bar]
            if k.startswith('{'):
                if w: w[-1][2]=k[1:-1]
            elif k.isdigit():
                n=int(k)
                if w and w[-1][1] is None:
                    # spelling variants share a number
                    j=len(w)-1
                    w[j][1]=n
                    if w[j][3]=='E' and v=='' and j and w[j-1][3]=='S' and w[j-1][1] is None:
                        w[j][0]=w[j-1][0]+'/'+w[j][0]; w[j][3]=''; del w[j-1]
            else: w.append([k,None,'',v])
        out[int(m[1]),int(m[2])]=[(a,norm(a.split('/')[-1],n or 0,p),p,v) for a,n,p,v in w]
    for (b,c,v,i),n in FIX.items():
        if b==code: a=out[c,v][i-1]; out[c,v][i-1]=(a[0],n)+a[2:]
    return out
def usfm(path):
    out={};c=0;v=None
    for l in open(path,encoding='utf-8-sig'):
        l=l.rstrip('\r\n')
        if l.startswith('\\c '): c=int(l.split()[1]);v=None
        elif l.startswith('\\v '):
            _,v,t=l.split(' ',2); v=int(v); out[c,v]=t
        elif v and re.match(r'\\(q\d?|p|m)\b',l):
            t=re.sub(r'^\\\w+\s*','',l)
            if t: out[c,v]+=' '+t
    return out
def sheet(path,name='MAT',exclude=()):
    ws=openpyxl.load_workbook(path,data_only=True)[name];c=v=0;out=collections.OrderedDict()
    for r in ws.iter_rows(min_row=2,values_only=True):
        if r[2]:
            if r[2].startswith('\\c '):c=int(r[2].split()[1])
            if r[2].startswith('\\v '):v=int(r[2].split()[1])
            continue
        if r[3] and c not in exclude: out.setdefault((c,v),[]).append((str(r[3]),[int(x) for x in r[4:8] if x is not None],bool(r[1])))
    return out
TEST=(8,17,28)
