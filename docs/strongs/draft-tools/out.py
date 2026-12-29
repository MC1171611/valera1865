import random
from flag import *
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
g=greek('MR');d,_=draft('a/MR.txt',g);F=flags(d,g,'full');u=usfm('/home/claude/valera1865/USFM/42MRKESrv1865.SFM')
gk=lambda w:w.split('/')[-1].translate(str.maketrans('abgdezhqiklmnxoprstufcywv','αβγδεζηθικλμνξοπρστυφχψως'))
N={ # my own doubts: (verse, text): question
(4,'Bautizaba'):"Greek says 'was baptizing' with two verbs (1096, 907). Both numbers on one row, as in 'enseñaba' (1:22).",
(5,'eran todos bautizados'):"'todos' (3956) sits inside 'eran bautizados' (907), so I kept the phrase whole under your rule.",
(11,'ti'):"The Greek here is 'in whom' (3739), not 'you' (4771). I kept the number of the Greek word.",
(14,'después que'):"3588 has no Spanish word of its own; it belongs to 'after' in the Greek (3326, 3588).",
(23,'el cual'):"The Greek has 'and' (2532), not a relative pronoun.",
(24,'tenemos nosotros que ver'):"Greek 'what to us and to you'. Tagged like Matthew 8:29: 'and' (2532) goes with 'tenemos', and 4771 with 'contigo'.",
(24,'contigo,'):"See the row above.",
(31,'la tomó'):"In the Greek, 'her' (846) goes with 'raised', so I put it on 'y la levantó'. This 'la' has no Greek word.",
(31,'de'):"'de' stands for the Greek article (3588) of 'mano'.",
(31,'y la'):"See 'la tomó' above.",
(35,'muy'):"The Greek has one 'very' (3029), but the Spanish says 'muy' twice. I put it on 'muy de mañana'.",
(35,'aún muy oscuro,'):"See the row above. This row has only 1773.",
(40,'hincada la rodilla,'):"846 ('to him') has no Spanish word, so I kept it with the verb.",
(40,'dice:'):"'and' (2532) and 'that' (3754) have no Spanish words, so I kept them with 'dice'.",
(44,'no'):"Greek has two words for 'no one, nothing'. I put 3367 on 'no', 'a nadie' and 'nada', as you did in Matthew 8:4.",
(45,'grandemente'):"4183 could go with 'publicar' or 'divulgar'. The Spanish puts it with 'divulgar'.",
(45,'ya'):"'ya … no' is one Greek word (3371), split by 'Jesús'. I put the number on both parts.",
(45,'Jesús'):"The Greek only says 'he' (846); the name is not there.",
(45,'no'):"See 'ya' above."}
fl={}
for k,v in F.items():
    for i,w,num,c,b,h,s in v:
        if c is not None: fl.setdefault((k[1],c),[]).append(f"Second pass put {num} on '{d[k][b][0]}'. I checked the Greek order and kept mine.")
rev=[];rest=[];used=set()
for k,rows in d.items():
    for r,row in enumerate(rows):
        key=(k[1],row[0]);q=N.get(key)
        info=(f"Mark {k[0]}:{k[1]}",row[0],', '.join(map(str,row[1])),' '.join(gk(g[k][i-1][0]) for i in row[4]))
        if q: used.add(key)
        assert not(row[2] and not q),key
        if q or (k[1],r) in fl: rev.append(('Doubt' if q else 'Second pass disagreed',)+info+(' '.join([q] if q else fl[k[1],r]),u[k],''))
        elif row[1]: rest.append(info+(u[k],''))
assert used==set(N),set(N)-used
rev.sort(key=lambda x:x[0]!='Doubt')
random.seed(1865);idx=sorted(random.sample(range(len(rest)),40));samp=[rest[i] for i in idx]
wb=Workbook()
def ws(t,h,rows,w):
    s=wb.create_sheet(t);s.append(h)
    for r in rows: s.append(r)
    for c in s[1]: c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F3864')
    for i,x in enumerate(w,1): s.column_dimensions[L(i)].width=x
    for r in s.iter_rows():
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
    s.freeze_panes='A2';return s
wb.remove(wb.active)
ws('1 Review',['Why','Verse','Spanish','Numbers','Greek','Note','Whole verse','Your correction (blank = OK)'],rev,[22,11,26,14,24,60,60,28])
ws('2 Random sample',['Verse','Spanish','Numbers','Greek','Whole verse','Your correction (blank = OK)'],samp,[11,26,14,24,70,28])
out=[(None,None,'\\c 1',None)]
for k,rows in d.items():
    out.append((None,None,f'\\v {k[1]}',None))
    for r in rows:
        assert len(r[1])<=4; out.append((None,True if r[3] else None,None,r[0],*r[1]))
out=[(i,)+x[1:] for i,x in enumerate(out,1)]
ws('MRK 1 draft',['Line','WJ','USFM','WPL','Strongs','Strongs','Strongs','Strongs'],out,[7,7,9,30,10,10,10,10])
os.makedirs('/mnt/project-files/strongs/mark/',exist_ok=True)
p='/mnt/project-files/strongs/mark/MRK-01-review.xlsx';wb.save(p)
x=openpyxl.load_workbook(p);t={};v=0
for r in x['MRK 1 draft'].iter_rows(min_row=3,values_only=True):
    if r[2]: v=int(r[2].split()[1])
    else: t.setdefault(v,[]).append(r[3])
    assert all(n is None or 0<n<=5624 for n in r[4:8])
print(all(' '.join(t[v])==u[1,v] for v in range(1,46)),len(t),C(r[0] for r in rev),len(samp),len(rest))
for r in samp: print(*r[:4],sep=' | ')
