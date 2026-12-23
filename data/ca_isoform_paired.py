# Carbonic-anhydrase isoform read, GSE214906, build of 2026-12-15, at a common depth of 2,000 UMI.
# Section C is a WITHIN-NUCLEUS PAIRED test of CA9 against CA12 in the same chr3-loss nuclei. The
# 2026-12-22 rebuild in the other files here is a BETWEEN-GROUP comparison, so it does not supersede this
# one: they answer different questions. Output: ca_isoform_paired_2026-12-15.txt.
# The h5ad is built from the GEO submission's own matrices; set HB_H5AD to its path. The compartment
# labels (obs.comp) and the chr3 dosage z (obs.z3) come from the annotation step described in
# derive_clone_table.py, not from this script.
import os
import scanpy as sc, numpy as np, pandas as pd, scipy.sparse as sp
rng=np.random.default_rng(0)
ad=sc.read_h5ad(os.environ.get('HB_H5AD', 'hb2.h5ad'))
C=ad.layers['counts'].tocsr()
ad.obs['n_umi']=np.asarray(C.sum(1)).ravel()
core=ad.obs['sample']!='S1581'
GEN=['CA9','CA12','CA2','CA4','CA14','CA13','EPAS1','HIF1A','VHL','ANGPTL4','HILPDA','SLC2A1','NDRG1','VEGFA','EGLN3','TBX5','PECAM1']
DEPTH=2000
def downsample(mat, depth, rng):
    out=mat.copy().astype(np.int64)
    keep=np.asarray(out.sum(1)).ravel()>=depth
    rows=[]
    for i in range(out.shape[0]):
        s=out.indptr[i]; e=out.indptr[i+1]
        d=out.data[s:e]; tot=d.sum()
        if tot<depth: rows.append(d*0); continue
        # multivariate hypergeometric via shuffled expansion
        p=rng.multivariate_hypergeometric(d.astype(int), depth)
        rows.append(p)
    out.data=np.concatenate(rows) if rows else out.data
    return out, keep
sub=C[core.values]
obs=ad.obs[core].copy()
D,keep=downsample(sub, DEPTH, rng)
print("nuclei total %d, with >=%d UMI: %d"%(sub.shape[0],DEPTH,keep.sum()))
D=D[keep]; obs=obs[keep]
idx={g:ad.var_names.get_loc(g) for g in GEN if g in ad.var_names}
missing=[g for g in GEN if g not in idx]
if missing: print("not in matrix:",missing)
Dc=D.tocsc()
def pct(g,m):
    v=np.asarray(Dc[:,idx[g]].todense()).ravel()[m]; return round(100*np.mean(v>0),1)
def mean_(g,m):
    v=np.asarray(Dc[:,idx[g]].todense()).ravel()[m]; return round(float(np.mean(v)),3)

print("\n=== A. MATCHED-DEPTH (%d UMI) %% OF NUCLEI EXPRESSING, BY COMPARTMENT (S1581 excluded) ==="%DEPTH)
rows=[]
for c in ['tumour_id','endothelial','pericyte','myeloid','lymphoid','glia_peri','ambig']:
    m=(obs.comp==c).values
    if m.sum()<10: continue
    rows.append([c,m.sum()]+[pct(g,m) for g in idx])
print(pd.DataFrame(rows,columns=['compartment','n']+list(idx)).to_string(index=False))

print("\n=== B. GENOTYPED TUMOUR NUCLEI, MATCHED DEPTH: chr3-loss vs chr3-intact ===")
t=(obs.comp=='tumour_id').values
loss=t&(obs.z3<-1.5).values; intact=t&(obs.z3>=-1.5).values
print("chr3-loss n=%d, chr3-intact n=%d"%(loss.sum(),intact.sum()))
rows=[]
for g in idx:
    rows.append([g,pct(g,loss),pct(g,intact),mean_(g,loss),mean_(g,intact)])
print(pd.DataFrame(rows,columns=['gene','pct_chr3loss','pct_chr3intact','mean_loss','mean_intact']).to_string(index=False))

print("\n=== C. CA9 vs CA12 WITHIN THE SAME chr3-LOSS TUMOUR NUCLEI (paired, matched depth) ===")
v9=np.asarray(Dc[:,idx['CA9']].todense()).ravel()[loss]
v12=np.asarray(Dc[:,idx['CA12']].todense()).ravel()[loss]
from scipy.stats import wilcoxon, binomtest
both=((v9>0)&(v12>0)).sum(); only9=((v9>0)&(v12==0)).sum(); only12=((v9==0)&(v12>0)).sum(); neither=((v9==0)&(v12==0)).sum()
print("CA9+ CA12+ %d | CA9+ only %d | CA12+ only %d | neither %d"%(both,only9,only12,neither))
bt=binomtest(only12, only9+only12, 0.5)
print("McNemar exact p (CA12-only vs CA9-only discordant pairs) = %.3g"%bt.pvalue)
print("CA9 %%=%.1f mean=%.3f  |  CA12 %%=%.1f mean=%.3f"%(100*np.mean(v9>0),v9.mean(),100*np.mean(v12>0),v12.mean()))

print("\n=== D. PER-SAMPLE SANITY (tumour_id, matched depth) ===")
rows=[]
for s in ['S1285','S1423','S1510']:
    m=t&(obs['sample']==s).values
    if m.sum()<5: continue
    rows.append([s,m.sum(),round(float(np.median(obs.n_umi[m])),0)]+[pct(g,m) for g in ['CA9','CA12','EPAS1','HIF1A','ANGPTL4']])
print(pd.DataFrame(rows,columns=['sample','n','median_raw_umi','CA9','CA12','EPAS1','HIF1A','ANGPTL4']).to_string(index=False))
