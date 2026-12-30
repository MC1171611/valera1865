import openpyxl,re,collections,unicodedata
def load(sheet='MAT'):
    wb=openpyxl.load_workbook('/home/claude/valera1865/docs/strongs/RV1865.wpl.xlsx',data_only=True)
    out=[];c=v=None
    for r in wb[sheet].iter_rows(min_row=2,values_only=True):
        u=str(r[2] or '');
        m=re.match(r'\\c (\d+)',u); 
        if m: c=int(m[1]);v=0
        m=re.match(r'\\v (\d+)',u)
        if m: v=int(m[1])
        if r[3] is not None and c:
            out.append((c,v,str(r[3]),[int(x) for x in r[4:] if x is not None],bool(r[1])))
    return out
def clean(t):
    t=re.sub(r'\\\+?\w+\*?','',t)
    return re.sub(r'\s+',' ',re.sub(r'[¿?¡!.,;:()\[\]¶—]','',t)).strip()
