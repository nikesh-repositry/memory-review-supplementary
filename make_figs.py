import csv, collections
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
rows=list(csv.DictReader(open('coding_sheet_v4.csv'))); N=len(rows)
plt.rcParams.update({'font.family':'serif','font.size':7.5})
DARK,LIGHT,GREY='#2a5c8a','#9db8d3','#bdbdbd'
# ---- Fig coverage
dims=[('non_english','Any non-English data'),('parallel_multi','Parallel multilingual items'),('indic','Any Indic language'),
('romanized','Romanized / transliterated input'),('code_mixed','Code-mixed input'),('surface_noise','Surface-form noise'),
('update','Fact update / contradiction'),('forgetting','Forgetting / deletion'),('privacy','Privacy / user control'),
('identity','Identity / speaker disambiguation'),('stagewise','Stage-wise diagnostics'),('uncertainty','Any uncertainty reporting'),('llm_judge','LLM-as-judge scoring')]
full=[sum(r[d]=='Y' for r in rows) for d,_ in dims]; part=[sum(r[d]=='P' for r in rows) for d,_ in dims]; ns=[sum(r[d]=='NS' for r in rows) for d,_ in dims]
fig,ax=plt.subplots(figsize=(3.45,3.2)); y=list(range(len(dims)))[::-1]
ax.barh(y,full,height=0.62,color=DARK,label='Present',edgecolor='white',linewidth=0.8)
ax.barh(y,part,left=full,height=0.62,color=LIGHT,label='Partial',edgecolor='white',linewidth=0.8)
ax.barh(y,ns,left=[f+p for f,p in zip(full,part)],height=0.62,color=GREY,label='Not stated',edgecolor='white',linewidth=0.8)
for yi,f,p,n in zip(y,full,part,ns):
    lab=f"{f}"+(f"+{p}" if p else "")+(f" ({n}?)" if n else "")
    ax.text(f+p+n+0.3,yi,lab,va='center',fontsize=6.8,color='#222')
ax.set_yticks(y); ax.set_yticklabels([l for _,l in dims]); ax.set_xlim(0,N); ax.set_xticks([0,8,16,24,32])
ax.set_xlabel(f'Number of benchmarks (of {N})')
for s in ('top','right'): ax.spines[s].set_visible(False)
ax.grid(axis='x',color='#ddd',linewidth=0.5); ax.set_axisbelow(True); ax.legend(frameon=False,loc='lower center',bbox_to_anchor=(0.35,1.0),ncol=3,fontsize=6.6,handlelength=1.2,columnspacing=0.8)
plt.tight_layout(pad=0.3); plt.savefig('fig_coverage_v2.pdf'); plt.savefig('fig_coverage_v2.png',dpi=300); plt.close()
# ---- Fig timeline (year x language status)
years=sorted(set(int(r['year']) for r in rows))
def cnt(y,k): return sum(1 for r in rows if int(r['year'])==y and r['non_english']==k)
en=[cnt(y,'N') for y in years]; ne=[cnt(y,'Y') for y in years]; nst=[cnt(y,'NS') for y in years]
fig,ax=plt.subplots(figsize=(3.45,1.75)); x=range(len(years))
ax.bar(x,en,color=DARK,label='English only',edgecolor='white',linewidth=0.8,width=0.6)
ax.bar(x,ne,bottom=en,color=LIGHT,label='Includes non-English',edgecolor='white',linewidth=0.8,width=0.6)
ax.bar(x,nst,bottom=[a+b for a,b in zip(en,ne)],color=GREY,label='Language not stated',edgecolor='white',linewidth=0.8,width=0.6)
for i,(a,b,c) in enumerate(zip(en,ne,nst)): ax.text(i,a+b+c+0.3,str(a+b+c),ha='center',fontsize=6.8)
ax.set_xticks(list(x)); ax.set_xticklabels([str(y) for y in years]); ax.set_ylabel('Benchmarks'); ax.set_ylim(0,max(a+b+c for a,b,c in zip(en,ne,nst))+3)
for s in ('top','right'): ax.spines[s].set_visible(False)
ax.legend(frameon=False,fontsize=6.5,loc='upper left'); plt.tight_layout(pad=0.3)
plt.savefig('fig_timeline.pdf'); plt.savefig('fig_timeline.png',dpi=300); plt.close()
# ---- Fig flow
fig,ax=plt.subplots(figsize=(3.45,2.55)); ax.axis('off'); ax.set_xlim(0,10.15); ax.set_ylim(0,10)
def box(x,y,w,h,t,fc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.05,rounding_size=0.15',fc=fc,ec='#333',lw=0.7))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=6.2)
box(0.1,8.0,5.2,1.7,'Records from arXiv, ACL Anthology,\nICLR/NeurIPS/AAAI pages,\nsnowballing (counts not logged)')
box(0.1,5.2,5.2,1.7,'Works assessed for eligibility\nn = 48')
box(5.85,3.7,4.1,4.6,'Excluded, n = 16\nHarness or audit, no new\nbenchmark data: 3\nMultimodal / egocentric: 4\nTask or agent memory: 3\nNot cross-session: 3\nMethod paper: 1\nRetrieval only: 1\nFull text unavailable: 1')
box(0.1,2.4,5.2,1.7,'Included and coded\nn = 32 (13 dimensions)')
box(0.1,0.1,5.2,1.5,'Coded in first pass: 25\nAdded during second search pass: 7')
for y0,y1 in ((8.0,6.9),(5.2,4.1),(2.4,1.6)): ax.annotate('',xy=(2.7,y1),xytext=(2.7,y0),arrowprops=dict(arrowstyle='->',lw=0.7))
ax.annotate('',xy=(5.85,6.0),xytext=(5.3,6.0),arrowprops=dict(arrowstyle='->',lw=0.7))
plt.tight_layout(pad=0.2); plt.savefig('fig_flow.pdf'); plt.savefig('fig_flow.png',dpi=300); plt.close()
print(en,ne,nst)
