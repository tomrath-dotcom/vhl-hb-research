#!/usr/bin/env python3
# Derivation of the clone tables in this folder, from GSE214906 alone.
# Run top to bottom in one interpreter. scanpy 1.13.1, numpy, pandas, scipy.
# Set WORKDIR to a scratch directory (default: a gse214906 folder in the working directory); step 1 downloads the
# GEO series and the NCBI gene_info table into WORKDIR/.cache/geo.
#
# What the steps do:
#   1  fetch GSE214906_RAW.tar and Homo_sapiens.gene_info.gz
#   2  load the four 10x matrices, filter (min_genes 200, min_cells 3), normalise,
#      2000 HVG with batch_key sample, 30 PC, Leiden 1.0, seed 0; print a marker
#      table per cluster so the compartment labels in step 3 can be checked
#   3  label compartments from those markers; score chr3 dosage as the mean
#      expression of expressed chr3 genes over all expressed autosomal genes, z-scored
#      WITHIN each sample against that sample's endothelial and myeloid nuclei;
#      call chr3 loss at z < -1.5; define chr3-LOSS (tumour_id and pericyte clusters,
#      loss-called, S1285 + S1423) and chr3-INTACT (S1510 tumour_id, not loss-called)
#   4  binomially thin BOTH groups to 2,881 and to 4,937 UMI (seed 0; nuclei already
#      below a depth are left alone), count nuclei with at least one transcript per
#      gene, and test loss against intact by two-sided Fisher exact, no correction.
#      Writes clone_table_symmetric_2881_4937.tsv.
#
# The depth, the floor and the loss call are HERE, not in the tables. A reader who
# takes the tables without this file has our numbers and not our method.

# ---- step 1 (download; needs network)
import os
import subprocess, os, tarfile, glob
W=os.environ.get('WORKDIR', os.path.expanduser(os.environ.get("GSE214906_DIR", "gse214906"))); D=W+'/.cache/geo'; os.makedirs(D+'/raw',exist_ok=True)
for url,out in [('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE214nnn/GSE214906/suppl/GSE214906_RAW.tar',D+'/GSE214906_RAW.tar'),
                ('https://ftp.ncbi.nlm.nih.gov/gene/DATA/GENE_INFO/Mammalia/Homo_sapiens.gene_info.gz',D+'/Homo_sapiens.gene_info.gz')]:
    if not os.path.exists(out):
        r=subprocess.run(['curl','-sS','--max-time','900','-o',out,url],capture_output=True,text=True); print(r.returncode,r.stderr[:300])
with tarfile.open(D+'/GSE214906_RAW.tar') as t:
    print([m.name for m in t.getmembers()]); t.extractall(D+'/raw',filter='data')
print(sorted(os.listdir(D+'/raw')))

# ---- step 2 
import scanpy as sc, numpy as np, pandas as pd, glob, os
sc.settings.verbosity=0
W=os.environ.get('WORKDIR', os.path.expanduser(os.environ.get("GSE214906_DIR", "gse214906"))); D=W+'/.cache/geo'
ads=[]
for f in sorted(glob.glob(D+'/raw/*.h5')):
    s=os.path.basename(f).split('_')[1]; a=sc.read_10x_h5(f); a.var_names_make_unique()
    a.obs['sample']=s; a.obs_names=[s+'_'+x for x in a.obs_names]; ads.append(a)
ad=sc.concat(ads,join='outer'); ad.var_names_make_unique()
sc.pp.filter_cells(ad,min_genes=200); sc.pp.filter_genes(ad,min_cells=3)
ad.layers['counts']=ad.X.copy()
sc.pp.normalize_total(ad,target_sum=1e4); sc.pp.log1p(ad)
sc.pp.highly_variable_genes(ad,n_top_genes=2000,batch_key='sample')
b=ad[:,ad.var.highly_variable].copy(); sc.pp.scale(b,max_value=10); sc.tl.pca(b,random_state=0)
sc.pp.neighbors(b,random_state=0); sc.tl.leiden(b,resolution=1.0,random_state=0,flavor='igraph',n_iterations=2)
ad.obs['leiden']=b.obs['leiden'].values
print('SHAPE', ad.shape, ad.obs['sample'].value_counts().to_dict())
C=ad.layers['counts'].tocsc(); ad.obs['n_umi']=np.asarray(C.sum(1)).ravel()
mk=['PECAM1','VWF','FLT1','CDH5','ERG','CSF1R','C1QB','CD163','PTPRC','CD247','KLRD1','PDGFRB','RGS5','ACTA2','TBX5','TWIST2','EPAS1','INHA','CA9','GFAP','PLP1','MBP','RBFOX3']
def frac(g,mask):
    v=np.asarray(C[:,ad.var_names.get_loc(g)].todense()).ravel(); return 100*np.mean(v[mask]>0)
rows=[]
for c in sorted(ad.obs.leiden.unique(),key=int):
    m=(ad.obs.leiden==c).values
    rows.append([c,m.sum(),int(np.median(ad.obs.n_umi[m]))]+[round(frac(g,m)) for g in mk]+[ad.obs['sample'][m].value_counts().idxmax()])
pd.set_option('display.width',300); pd.set_option('display.max_columns',60)
print(pd.DataFrame(rows,columns=['cl','n','medUMI']+mk+['topS']).to_string(index=False))
ad.write_h5ad(W+'/.cache/hb_rebuild.h5ad')

# ---- step 3 
import numpy as np, pandas as pd, scipy.sparse as sp
lab={**{c:'endothelial' for c in ['2','7','10','17']},**{c:'myeloid' for c in ['3','9']},'5':'leuko_c5',
     **{c:'lymphoid' for c in ['6','8']},'0':'pericyte','4':'tumour_id','13':'tumour_id','18':'tumour_id','1':'ambig'}
ad.obs['comp']=[lab.get(c,'glia_peri') for c in ad.obs.leiden]
gi=pd.read_csv(D+'/Homo_sapiens.gene_info.gz',sep='\t',usecols=['Symbol','chromosome']); chrom=dict(zip(gi.Symbol,gi.chromosome))
X=ad.X.tocsc(); expr=np.asarray((C>0).mean(0)).ravel()>0.05; genes=list(ad.var_names)
is3=np.array([chrom.get(g)=='3' for g in genes])&expr; auto=np.array([chrom.get(g) in [str(i) for i in range(1,23)] for g in genes])&expr
ad.obs['r3']=np.asarray(X[:,is3].mean(1)).ravel()/np.asarray(X[:,auto].mean(1)).ravel()
ref=ad.obs.comp.isin(['endothelial','myeloid'])
for s in ['S1285','S1423','S1510','S1581']:
    r=ad.obs[(ad.obs['sample']==s)&ref].r3; ad.obs.loc[ad.obs['sample']==s,'z3']=(ad.obs.loc[ad.obs['sample']==s,'r3']-r.mean())/r.std()
ad.obs['loss']=ad.obs.z3<-1.5
o=ad.obs; smp=o['sample'].values
LOSS=(o.comp.isin(['tumour_id','pericyte'])&o.loss&o['sample'].isin(['S1285','S1423'])).values
INTACT=(o.comp.isin(['tumour_id'])&~o.loss&(o['sample']=='S1510')).values
L1423=LOSS&(smp=='S1423'); L1285=LOSS&(smp=='S1285')
umi=o.n_umi.values
for nm,m in [('LOSS pooled',LOSS),('LOSS S1423',L1423),('LOSS S1285',L1285),('INTACT S1510',INTACT)]:
    print(f'{nm}: n={m.sum()} median UMI={int(np.median(umi[m]))}  comps={o.comp[m].value_counts().to_dict()}')
print('S1510 tumour_id called loss:',int((o.comp.isin(['tumour_id'])&o.loss&(o['sample']=='S1510')).sum()))
Cr=ad.layers['counts'].tocsr()
G=['CDKN2A','CDKN1A','BCL2L1','BCL2','MCL1','IL6','SERPINE1','STAT3','SOCS3','PGF','CCND1','MEG3','CD44','VIM','SLC8A1','CA12','MET','ADRB2','SSTR2','VEGFC','PDPN','TGFB1','PTGES','AARS1','MKI67']
G=[g for g in G if g in ad.var_names]; gi_=[ad.var_names.get_loc(g) for g in G]
def thin(m,target,seed):
    rng=np.random.default_rng(seed); M=Cr[m][:,:].tocsr().astype(np.int64).copy(); M=M.tocsr()
    tots=np.asarray(M.sum(1)).ravel()
    for i in range(M.shape[0]):
        if tots[i]>target:
            s,e=M.indptr[i],M.indptr[i+1]; M.data[s:e]=rng.binomial(M.data[s:e],target/tots[i])
    return M
def pct(M): return np.round(np.asarray((M[:,gi_]>0).mean(0)).ravel()*100,1)
raw=lambda m: Cr[m].tocsr()
res={}
res['raw: pooled loss']=pct(raw(LOSS)); res['raw: S1423 loss']=pct(raw(L1423)); res['raw: intact']=pct(raw(INTACT))
mL,mI,m1423=int(np.median(umi[LOSS])),int(np.median(umi[INTACT])),int(np.median(umi[L1423]))
for T in [2881, min(mL,mI)]:
    res[f'sym {T}: pooled loss']=pct(thin(LOSS,T,0)); res[f'sym {T}: intact']=pct(thin(INTACT,T,0))
# j3-style: S1423 loss native vs intact thinned to S1423 loss median
res[f'j3-style: S1423 loss NATIVE']=pct(raw(L1423)); res[f'j3-style: intact thinned to {m1423}']=pct(thin(INTACT,m1423,0))
res[f'sym {m1423}: S1423 loss']=pct(thin(L1423,m1423,0))
T=pd.DataFrame(res,index=G).T
pd.set_option('display.width',400); pd.set_option('display.max_columns',40)
print(T.to_string())
T.to_csv('clone_variants_rebuild.csv')

# ---- step 4 
from scipy.stats import fisher_exact
sp_rows=[]
for seed in range(10):
    a=pct(thin(LOSS,2881,seed)); b=pct(thin(INTACT,2881,seed)); sp_rows.append(np.r_[a,b])
S=np.array(sp_rows); nG=len(G)
spread=pd.DataFrame({'loss_min':S[:,:nG].min(0),'loss_max':S[:,:nG].max(0),'intact_min':S[:,nG:].min(0),'intact_max':S[:,nG:].max(0)},index=G)
print('seed 0-9 spread at 2,881 UMI:'); print(spread.T.to_string())
# full-panel table, symmetric thinning, both depths, all genes detected in >=1% of either group raw
out={}
keep=np.where((np.asarray((Cr[LOSS]>0).mean(0)).ravel()>=0.01)|(np.asarray((Cr[INTACT]>0).mean(0)).ravel()>=0.01))[0]
names=np.array(ad.var_names)[keep]
nL,nI=LOSS.sum(),INTACT.sum()
for T_ in [2881,4937]:
    A=thin(LOSS,T_,0)[:,keep]; B=thin(INTACT,T_,0)[:,keep]
    kA=np.asarray((A>0).sum(0)).ravel(); kB=np.asarray((B>0).sum(0)).ravel()
    p=[fisher_exact([[x,nL-x],[y,nI-y]])[1] for x,y in zip(kA,kB)]
    out[f'loss_pct_{T_}']=np.round(100*kA/nL,1); out[f'intact_pct_{T_}']=np.round(100*kB/nI,1); out[f'fisher_p_{T_}']=p
kAr=np.asarray((Cr[LOSS][:,keep]>0).sum(0)).ravel(); kBr=np.asarray((Cr[INTACT][:,keep]>0).sum(0)).ravel()
out['loss_pct_raw']=np.round(100*kAr/nL,1); out['intact_pct_raw']=np.round(100*kBr/nI,1)
F=pd.DataFrame(out,index=names); F.index.name='gene'
hdr=('# GSE214906 clone table, rebuilt 2026-12-22 with the 12-19 recipe (scanpy 1.13.1, min_genes 200, min_cells 3, 2000 HVG batch=sample, 30 PC, Leiden 1.0, seed 0).\n'
     f'# chr3-LOSS = tumour_id/pericyte clusters, chr3 dosage z<-1.5, S1285+S1423, n={nL} (median {int(np.median(umi[LOSS]))} UMI). chr3-INTACT = S1510 tumour_id, not loss-called, n={nI} (median {int(np.median(umi[INTACT]))} UMI).\n'
     '# BOTH groups binomially thinned (seed 0) to the stated depth; nuclei already below it left as they are. Fisher exact, two-sided, no multiple-testing correction. Intact n=63: a difference there is NOT SUPPORTED, never refuted, when it rests on the intact side alone.\n')
with open('clone_table_symmetric_2881_4937.tsv','w') as fh:
    fh.write(hdr); F.to_csv(fh,sep='\t')
print(F.shape); print(F.loc[[g for g in ['CDKN2A','BCL2L1','IL6','SERPINE1','STAT3','SOCS3','CA12','MET','AXL','ADRB1','ADRB2','ADRB3','SSTR2','PTGES','TGFB1','COL1A1','AARS1','CRBN','SLC7A11','LOX','FLT1','KDR','VEGFA','SLC16A1','SLC16A3'] if g in F.index]].to_string())

