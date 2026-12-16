import csv
rows=list(csv.DictReader(open('coding_sheet_v4.csv')))
CAT={r['benchmark']:r['category'] for r in rows}
assert set(CAT)==set(r['benchmark'] for r in rows), set(r['benchmark'] for r in rows)^set(CAT)
sym={'Y':r'\checkmark','P':r'$\sim$','N':'--','NS':'?'}
cols=['romanized','code_mixed','surface_noise','update','forgetting','privacy','identity','stagewise','uncertainty','llm_judge']
out=[]
for r in sorted(rows,key=lambda r:(CAT[r['benchmark']],int(r['year']),r['benchmark'])):
    lang=r['languages'].replace(' (inferred)','$^{*}$').replace(' (+fragments)','$^{\\dagger}$').replace('+','/').replace('not stated','?')
    name=r['benchmark'].replace('Parallel EN-ES-HI-ZH memory benchmark','EN/ES/HI/ZH parallel set')
    out.append(f"{name}~\\cite{{{r['citekey']}}} & {CAT[r['benchmark']]} & {r['year']} & {lang} & "+' & '.join(sym[r[c]] for c in cols)+r' \\')
open('table_rows_v3.tex','w').write('\n'.join(out)+'\n')
import collections
for c in 'ABCDEF':
    m=[r for r in rows if CAT[r['benchmark']]==c]
    print(c,len(m),'nonEN',sum(r['non_english']=='Y' for r in m),'NS',sum(r['non_english']=='NS' for r in m))
