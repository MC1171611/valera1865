import random,sys
from flag import *
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
U='/home/claude/valera1865/USFM/42MRKESrv1865.SFM'
g=greek('MR');d,iss=draft('a/ALL.txt',g);u=usfm(U);F=flags(d,g,'full')
gk=lambda w:w.split('/')[-1].translate(str.maketrans('abgdezhqiklmnxoprstufcywv','αβγδεζηθικλμνξοπρστυφχψως'))
S={} # settled by approved rules: not shown
for x in '''9:8 no;9:8 más;9:25 no;9:25 más;10:8 no;10:8 más;12:21 ni;12:21 tampoco;7:12 no;9:43 dos;9:45 dos;8:19 cinco mil,;8:20 cuatro mil,;11:4 dos caminos;;12:29 mandamiento;6:33 muchos,;6:2 que;10:45 tampoco;10:2 preguntaron:;10:14 venir,;11:4 dos caminos;'''.split(';'):
    if ' ' in x: S.setdefault(x.split(' ',1)[0],set()).add(x.split(' ',1)[1].rstrip(';'))
ONE={ # individual questions
'2:7 Decían:':"I found no Greek word for this in Robinson's text, so it has no number.",
'2:21 mismo':"The Greek is a pronoun, 'its' (846); the Spanish says 'mismo'. I put 846 there.",
'2:26 siendo':"The Greek is 'in the time of' (1909). I put it on 'siendo'.",
'3:20 ni aun':"'ni aun' carries both Greek negatives (3361, 3383).",
'4:36 también con':"The Greek only has 'with' (3326); 'también' has no Greek.",
'5:25 una':"The Greek is 'a certain' (5100), not the number one.",
'5:43 encargó estrechamente':"The Greek is 'charged them much' (1291, 4183).",
'6:2 tiene este':"The Greek has only 'to this one' (3778); 'tiene' has no number of its own.",
'6:31 venían,':"The Greek order is 'coming and going', but the Spanish says 'iban y venían'. I followed the meaning: iban 5217, venían 2064. If you prefer the order, swap them.",
'6:33 las':"The Greek says 'from all the cities' (3956, 3588). 'All' has no Spanish word, so 3956 stayed on 'las'.",
'6:55 como':"The Greek is 'where' (3699); the Spanish says 'como'.",
'7:5 Y':"The Greek is 'then, afterwards' (1899); the Spanish has only 'Y'.",
'8:12 que no':"The Greek is 'if' (1487), used in oaths to mean 'not'.",
'8:17 ¿No':"The Greek is 'not yet' (3768).",
'8:19 Y ellos':"The Greek is 'to him' (846); the Spanish does not have it. Should 846 stay here or be left out?",
'9:11 ¿Qué es lo que':"The Greek is one word, 'that/why' (3754).",
'9:42 mejor':"'mejor' stands for two Greek words, 'good' and 'rather' (2570, 3123).",
'10:44 cualquiera':"3739 and 302 together mean 'whoever'.",
'12:4 mas ellos':"The Greek is 'and that one' (2548), pointing back to the servant. The Spanish 'ellos' are the labradores.",
'12:22 a la postre':"The Greek is 'last of all' (2078, 3956).",
'12:25 no':"Greek 'neither … nor': 3777 on 'no' and again on 'ni'.",
'12:31 a él:':"Robinson reads 'this' (3778), but the Spanish 'a él' reads the same letters as 'to it' (846). Keep 3778 or change it to 846?",
'13:9 seréis llamados':"Here the two editions of the Greek differ: Scrivener 'brought' (71), Stephanus 'made to stand' (2476). I used 71.",
'14:2 porque no':"The Greek is one word, 'lest' (3379).",
'14:3 puro':"The Greek word (4101) is rare; 'pure' is one of its usual meanings.",
'14:5 bramaban contra':"One Greek verb (1690) covers both words.",
'14:68 te':"The Greek has 'you' (4771) as the subject: 'what you are saying'. I put it on 'te'.",
'14:72 comenzó':"The Greek word (1911) is hard here. 'comenzó' is one of the old ways to understand it.",
'15:41 estando aún él':"The Greek is 'when he was' (3753, 1510).",
'6:21 fiesta de':"One Greek word means 'birthday feast' (1077). I put it on 'fiesta de' and on 'nacimiento'.",'6:21 nacimiento,':"See the row above.",
'9:25 como':"One Greek word, 'seeing' (1492), is split in Spanish by 'Jesús'. I put it on 'como' and on 'vio'.",'9:25 vio':"See the row above.",
'15:27 su':"The Greek has 'his' (846) once, at the end. The Spanish has 'su' twice, so I put it on both.",
'11:29 Y':"The Greek has one 'and' (1161); I put it on 'Y' and on 'entonces'.",'11:29 entonces':"See 'Y' above.",
'8:23 y poniéndole las manos encima,':"Kept whole: one phrase in Greek and in Spanish (2007, 3588, 5495, 846).",
}
GR={
'"And" shown by another Spanish word':("The Greek has the simple word 'and' (2532 or 1161). I kept its number on the Spanish word that stands in its place.",
 '2:6 los cuales;3:16 al cual;4:26 más:;6:3 también;6:27 El cual;6:37 para;7:2 Los cuales;7:37 a;9:4 que;9:18 El cual;9:39 que;10:6 Que;10:34 \\add Los cuales\\add*;10:46 con;15:46 El cual;10:40 que'),
'"And" with no Spanish word':("This Greek 'and' (or a similar small word) has no Spanish word of its own. I kept its number on the word next to it.",
 '2:15 se sentaban también juntamente;2:21 Nadie;2:23 comenzaron;3:19 entregó;;4:36 y;6:2 que2;6:3 ¿No;6:30 lo que;7:28 pero;9:13 Elías;10:51 El;12:37 ¿de dónde;16:8 ni;16:19 Y'),
'Only the article in Greek':("The Greek has only the article (3588) where the Spanish has this word.",
 '2:12 su;3:16 A;6:11 el de;7:11 a su;7:12 por;7:13 con;8:37 por;8:38 de;10:19 a;10:21 tu;12:16 esta;13:20 aquellos;13:32 el mismo;14:35 aquella;2:2 al contorno'),
'Pronoun said twice in Spanish':("The Greek has this pronoun once and the Spanish says it twice. I put the number on both.",
 '9:37 me;9:37 a mí,;11:25 os;14:7 me'),
'Spanish word with no Greek':("I found no Greek word for this in Robinson's text, so it has no number.",
 '9:23 esto,;13:36 Porque;14:30 tú,;15:18 y decir:;15:29 de Dios,'),
'Small Greek word kept with its neighbour':("One of these Greek words has no Spanish word of its own. I kept its number on the word it belongs with.",
 '2:7 este;4:21 ¿Viene;4:25 le será quitado.;4:35 aquel;5:4 había sido atado;5:7 conjuro por;5:22 vino;5:23 Ven;5:28 Si \\add yo\\add* tocare tan solamente;6:10 En;6:10 cualquier;6:15 alguno;6:22 Herodías,;6:44 cinco mil;6:55 enfermos;7:17 entrándose,;7:17 dejada;7:25 cuya;7:34 dijo:;7:36 mandaba,;9:7 una voz;9:18 dientes,;9:20 se le;9:23 Si;9:47 al;9:47 del;10:33 He aquí,;11:11 tarde,;12:34 viendo;14:19 yo?;16:4 revuelta;;16:14 estando sentados a la mesa;'),
'Phrase kept whole':("The Spanish phrase and the Greek phrase match as a whole, but not word by word, so all the numbers are on one row.",
 '2:15 que estando Jesús a la mesa;2:19 son de bodas,;3:34 mirando al derredor;4:11 a los que están;4:22 haya de ser manifestado;;4:22 secreto,;4:22 que no;4:22 haya de venir;4:37 se llenaba.;5:26 peor,;6:25 prestamente;6:35 como ya fue el día muy entrado,;6:40 por partes, por ranchos,;6:51 estaban fuera de sí,;6:55 tierra de al derredor,;7:11 mío);7:11 a ti aprovechará;;7:15 pueda;8:1 como hubo una muy grande multitud;8:17 como Jesús \\add lo\\add* entendió,;10:5 dureza de vuestro corazón;10:8 serán hechos;10:17 llegose uno corriendo,;10:30 Que no;10:48 daba mayores voces:;12:40 que hacen largas oraciones.;15:5 ni aun con eso;16:9 como Jesús resucitó')}
GI={}
for t,(n,l) in GR.items():
    # semicolons may be part of the words: split only before a verse number
    for x in re.split(r';(?=\d+:\d+ )',l): GI[x.rstrip(';')]=(t,n)
z=lambda s:s.rstrip(';')
ONE={z(k):v for k,v in ONE.items()}
used=set();one=[];gr=[];rest=[]
def info(k,r): return (f"Mark {k[0]}:{k[1]}",r[0],', '.join(map(str,r[1])),' '.join(gk(g[k][i-1][0]) for i in r[4] if i))
for k,rows in d.items():
    if k[0]==1: continue
    for r in rows:
        key=z(f"{k[0]}:{k[1]} {r[0]}")
        if r[2]:
            if key in ONE: one.append(info(k,r)+(ONE[key],u[k],''));used.add(key);continue
            if key=='6:2 que' and 2532 in r[1]: key='6:2 que2'
            if key in GI: gr.append((GI[key][0],)+info(k,r)+(GI[key][1],u[k],''));used.add(key);continue
            assert z(r[0]) in S.get(f"{k[0]}:{k[1]}",()),('no note',key,r)
        if r[1]: rest.append((k[0],info(k,r)+(u[k],'')))
print('unmatched notes',(set(ONE)|set(GI))-used)
T="These are Mark's words translating what Jesus said. I left them unmarked, as in Matthew 27:46, where only 'Eli, Eli, lamma sabachthani' is marked. Should they be marked too?"
for k,t in {(5,41):'Joven, a ti digo, levántate.',(7,34):'Sé abierto.',(15,34):'Dios mío, Dios mío, ¿por qué me has desamparado?'}.items(): one.append((f"Mark {k[0]}:{k[1]}",t,'','(words of Jesus)',T,u[k],''))
gr.sort(key=lambda x:list(GR).index(x[0]))
random.seed(1865);samp=[]
for c in range(2,17):
    p=[x[1] for x in rest if x[0]==c]; samp+=[p[i] for i in sorted(random.sample(range(len(p)),8))]
un=[]
for k,why,i,w,n,v in [x for x in iss if x[1]=='greek unused' and x[0][0]>1]:
    un.append((f"Mark {k[0]}:{k[1]}",gk(w),n,{'S':'Only in the Stephanus edition','E':'Only in the Scrivener edition'}.get(v,'No Spanish word for it'),u[k],''))
wjr=[]
for k,rows in d.items():
    t=' '.join(r[0] for r in rows if r[3])
    if t and k[0]>1: wjr.append((f"Mark {k[0]}:{k[1]}",t,'Whole verse' if all(r[3] for r in rows if r[0]!='¶') else 'Part of the verse',''))
sp=[]
for k,v in F.items():
    if k[0]==1: continue
    for i,w,num,c,b,h,s in v: sp.append((f"Mark {k[0]}:{k[1]}",gk(w),num,d[k][c][0] if c is not None else '(none)',d[k][b][0],u[k],''))
wb=Workbook()
def ws(t,h,rows,w):
    s=wb.create_sheet(t);s.append(h)
    for r in rows: s.append(r)
    for c in s[1]: c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F3864')
    for i,x in enumerate(w,1): s.column_dimensions[L(i)].width=x
    for r in s.iter_rows():
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
    s.freeze_panes='A2';return s
wb.remove(wb.active);Y='Your correction (blank = OK)'
ws('1 Please check',['Verse','Spanish','Numbers','Greek','Note','Whole verse',Y],one,[12,26,14,24,60,60,28])
ws('2 Repeated patterns',['Pattern','Verse','Spanish','Numbers','Greek','Note','Whole verse',Y],gr,[26,12,28,18,26,48,60,28])
ws('3 Random sample',['Verse','Spanish','Numbers','Greek','Whole verse',Y],samp,[12,28,14,26,70,28])
ws('4 Greek without Spanish',['Verse','Greek','Number','Why','Whole verse',Y],un,[12,16,10,32,70,28])
ws('5 Words of Jesus',['Verse','Words marked','How much',Y],wjr,[12,100,20,28])
ws('6 Second pass',['Verse','Greek','Number','My row','The second pass chose','Whole verse',Y],sp,[12,18,10,28,28,70,28])
OWN={(1,12,2):(2117,'εὐθύς has its own entry; I used 2112, εὐθέως'),(1,28,6):(2117,'εὐθύς has its own entry; I used 2112, εὐθέως'),
(4,32,10):(3187,'"greater" has its own entry; I used 3173, "great"'),(9,34,12):(3187,'"greater" has its own entry; I used 3173, "great"'),(12,31,11):(3187,'"greater" has its own entry; I used 3173, "great"'),
(7,36,13):(4054,'"more" (adverb) has its own entry; I used 4053'),(12,40,13):(4055,'"more" (adjective) has its own entry; I used 4053'),(15,14,12):(4056,'"more exceedingly" has its own entry; I used 4057'),
(14,35,3):(3397,'"a little" has its own entry; I used 3398, "small"'),(14,70,7):(3397,'"a little" has its own entry; I used 3398, "small"')}
own=[]
for (c,v,i),(n,why) in OWN.items():
    r=[r for r in d[c,v] if i in r[4]][0];was=g[c,v][i-1][1];assert was!=n
    own.append((f'Mark {c}:{v}',r[0],', '.join(map(str,r[1])),', '.join(str(n if j==i else x) for j,x in zip(r[4],r[1])),gk(g[c,v][i-1][0]),why,u[c,v],''))
own.append(('All of these','','','','','This is the same question as in the Mateo list ("Strong\'s own entry"). One answer settles both books.','','Use the own entry? (y/n)'))
ws("7 Strong's own entries",['Verse','Spanish','Now','Proposed','Greek','Why','Whole verse','Your answer'],own,[12,26,14,14,20,48,60,28])
o=[]
for k,rows in d.items():
    if k[1]==1: o.append((None,f'\\c {k[0]}',None))
    o.append((None,f'\\v {k[1]}',None))
    for r in rows:
        assert len(r[1])<=4,(k,r); o.append((True if r[3] else None,None,r[0],*r[1]))
o=[(i,)+x for i,x in enumerate(o,1)]
s=ws('MRK draft',['Line','WJ','USFM','WPL','Strongs','Strongs','Strongs','Strongs'],o,[7,7,9,30,10,10,10,10])
for r in s.iter_rows(min_row=2,min_col=4,max_col=4):
    if isinstance(r[0].value,str): r[0].data_type='s'
p='/mnt/project-files/strongs/mark/MRK-02-16-review.xlsx';wb.save(p)
x=openpyxl.load_workbook(p);t={};c=v=0
for r in x['MRK draft'].iter_rows(min_row=2,values_only=True):
    if r[2]:
        a,b=r[2].split()
        if a=='\\c': c=int(b)
        else: v=int(b)
    else: t.setdefault((c,v),[]).append(r[3])
    assert all(n is None or 0<n<=5624 for n in r[4:8])
print('rebuilds',all(' '.join(t[k])==u[k] for k in u) and set(t)==set(u),len(t))
print({q.title:q.max_row-1 for q in x})
print('rows 2-16',sum(len(v) for k,v in d.items() if k[0]>1),'greek',sum(len(g[k]) for k in d if k[0]>1),'verses',sum(k[0]>1 for k in d))
for r in samp: print(*r[:4],sep=' | ')
print(*[(a,b) for a,_,b,_ in wjr if b!='Whole verse'],sep=' ')
