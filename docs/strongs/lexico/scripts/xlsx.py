from base import S
import json,csv,glob,re,unicodedata
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
O=json.load(open('out.json'))
L=json.load(open('/home/claude/concordancia-rv1865/public/datos/api/lemas.json')); N={}
for x in L: N.setdefault(x[0].lower(),x)
for x in L:
    if x[0] in('Dios','Cristo','Fariseo'): N[x[0].lower()]=x
D={}
for f in glob.glob('/home/claude/concordancia-rv1865/datos/definiciones_arcaicas_*_revisado.csv'):
    for r in csv.DictReader(open(f)): D[r['lema'].lower()]=r['definición']
MAN={'príncipe de los sacerdotes':['príncipe','sacerdote'],'sumo sacerdote':['sumo','sacerdote'],'hacerse, ser hecho':['hacer'],'«los que están de bodas»':['boda'],'de gran precio':['precio'],'asentarse, estar asentado':['asentar'],'sentarse, estar sentado':['sentar'],'dicho':['decir'],'ser oído':['oír'],'(unido a otro nombre)':[],'ignorar («no saber»)':['ignorar'],'consultar, haber o entrar en consejo (con 4824)':['consejo','consultar'],'«con» (teniendo)':['con'],'«sin» (no teniendo)':['sin'],'querer decir':['querer','decir'],'el mal (sustantivo)':['mal'],'haber menester':['menester'],'uno, alguno':['uno','alguno'],'de cierto':['cierto'],'ir detrás':['ir','detrás'],'estar enfermo (con 2560)':['enfermo'],'tener miedo, tener temor':['miedo','temor'],'sanar, ser sano':['sanar','sano'],'tener acepción (de persona)':['acepción'],'boda':['boda'],'estar, estar en pie':['estar','pie'],'echar, echar fuera':['echar','fuera']}
def heads(l):
    if l in MAN: return MAN[l]
    o=[]
    for w in re.split(r'[,\s]+',re.sub(r'\([^)]*\)','',l).strip()):
        k=w.lower()
        if k not in N: k=re.sub('se$','',k)
        if k not in o:o.append(k)
    return o
GEN={'M':'masculino','F':'femenino','N':'neutro'}
def pos(o):
    if o['n']==281: return 'palabra hebrea; adverbio'
    if o['n'] in(1342,2570,18,4190,5185,4183,3173,4413): return 'adjetivo'
    if o['ty']=='N': return 'sustantivo '+GEN.get(o['gen'],'?')
    return {'V':'verbo','A':'adjetivo'}[o['ty']]
rows=[]
for i,o in enumerate(O,1):
    hs=[];rev=[];un=[]
    for l,c in o['cnt']:
        for h in heads(l):
            if h not in N: un.append(h);continue
            if h not in hs: hs.append(h)
            if h in D and (h,D[h]) not in rev: rev.append((h,D[h]))
    if un: print('sin entrada',o['n'],un)
    rows.append(dict(num=i,strong=f"G{o['n']}",griego=o['g'],translit=o['t'],cat=pos(o),veces=o['tot'],
      trad='; '.join(f'{l} ({c})' for l,c in o['cnt']),defi=o['d'],vease='; '.join(f"{S[v]['g']} (G{v})" for v in o['v']),
      ok='',corr='',nota=o['nota'],rev='\n'.join(f'{a}: {b}' for a,b in rev),conc=', '.join(N[h][0] for h in hs),slugs=' '.join(N[h][1] for h in hs),en=o['en']))
json.dump(rows,open('rows.json','w'),ensure_ascii=False)
print(sum(1 for r in rows if r['rev']),{r['cat'] for r in rows})
H=[('num','N.º',5),('strong','Número',9),('griego','Griego',15),('translit','Se lee',14),('cat','Categoría',13),('veces','Veces en Mateo',8),('trad','Cómo lo traduce la 1865 en Mateo',34),('defi','Definición (borrador)',70),('ok','¿Correcto? (s/n)',10),('corr','Definición corregida',45),('nota','Nota de Claude',30),('vease','Véase',24),('rev','Definición que usted ya revisó en la concordancia',36),('conc','Entradas de la concordancia',24),('en','Strong 1890 (inglés, dominio público)',50)]
wb=Workbook(); thin=Side(style='thin',color='D0D0D0'); B=Border(bottom=thin)
def sheet(ws,H,rs,lines=True):
    for j,(k,t,w) in enumerate(H,1):
        c=ws.cell(1,j,t);c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='33475B');c.alignment=Alignment(wrap_text=True,vertical='center')
        ws.column_dimensions[c.column_letter].width=w
        for i,r in enumerate(rs,2):
            d=ws.cell(i,j,r[k]);d.alignment=Alignment(wrap_text=True,vertical='top');d.border=B
            if k=='griego': d.font=Font(size=13)
            if k in('ok','corr'): d.fill=PatternFill('solid',fgColor='FFF9E0')
    for i,r in enumerate(rs,2):
        n=max(sum(-(-max(len(p),1)*1.1//w) for p in str(r[k]).split('\n')) for k,t,w in H)
        ws.row_dimensions[i].height=max(32,15*n+4)
    ws.row_dimensions[1].height=34; ws.page_setup.orientation='landscape'; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.print_title_rows='1:1'
MU=[3056,863,5590,2962,281,4863]
ws=wb.active; ws.title='Muestras'
ws.column_dimensions['A'].width=110
i=1
def put(t,**f):
    global i
    c=ws.cell(i,1,t);c.font=Font(**f);c.alignment=Alignment(wrap_text=True,vertical='top');ws.row_dimensions[i].height=(17 if f.get('size',11)<13 else 22)*max(1,-(-len(t)//112))+2;i+=1
put('Seis entradas como las vería el lector. Si quiere cambiar el formato, dígalo antes de revisar las 100.',italic=True); i+=1
for n in MU:
    r=next(x for x in rows if x['strong']==f'G{n}')
    put(f"{r['griego']}  ({r['translit']})   {r['strong']}   {r['cat']}",bold=True,size=14)
    put('En la Valera 1865 (Mateo): '+r['trad'],color='7A1F1F'); put(r['defi'])
    if r['vease']: put('Véase: '+r['vease'],color='555555')
    i+=1
ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
w2=wb.create_sheet('Lote 1'); sheet(w2,H,rows); w2.freeze_panes='D2'; w2.auto_filter.ref=w2.dimensions
dv=DataValidation(type='list',formula1='"s,n"',allow_blank=True); w2.add_data_validation(dv); dv.add(f'I2:I{len(rows)+1}')
w3=wb.create_sheet('Números por corregir')
T=[('Mat 5:25','acontezca que','G1096','quitar G1096','El griego tiene solo μήποτε (G3379), que ya está en «porque no».'),
('Mat 13:24','simiente','G4687','G4690','G4687 es el verbo sembrar; «simiente» es σπέρμα.'),
('Mat 19:9','se casare con / la despedida','G630 / G1060','G1060 / G630','Los dos números están cambiados de lugar.'),
('Mat 22:3','quisieron / venir','G2064 / G2309','G2309 / G2064','Los dos números están cambiados de lugar.')]
sheet(w3,[('a','Lugar',12),('b','Palabra en la 1865',30),('c','Número actual',18),('d','Número propuesto',20),('e','Motivo',60)],[dict(zip('abcde',t)) for t in T])
import os
os.makedirs('/mnt/project-files/strongs/lexico/',exist_ok=True)
wb.save('/mnt/project-files/strongs/lexico/lexico-griego-lote-1.xlsx')
with open('lexico_griego_1.csv','w',newline='') as f:
    K=[('strong','strong'),('griego','griego'),('translit','transliteración'),('cat','categoría gramatical'),('veces','veces en Mateo'),('trad','traducciones 1865 (Mateo)'),('defi','definición (borrador)'),('vease','véase'),('ok','correcto? (s/n)'),('corr','definición corregida'),('nota','nota'),('slugs','entradas concordancia (slug)')]
    w=csv.writer(f);w.writerow([b for a,b in K]);[w.writerow([r[a] for a,b in K]) for r in rows]
