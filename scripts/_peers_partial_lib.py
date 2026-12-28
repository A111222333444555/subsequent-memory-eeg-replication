import os,io,struct,numpy as np,requests,mne,pandas as pd
from pathlib import Path
from _config import PEERS_PARTIAL
S3='https://s3.amazonaws.com/openneuro.org/'
def get_header(ds,sub,ses):
    u=S3+f'{ds}/{sub}/{ses}/eeg/{sub}_{ses}_task-ltpFR_eeg.edf'
    r=requests.get(u,headers={'Range':'bytes=0-255'},timeout=60); r.raise_for_status(); h=r.content; ns=int(h[252:256]); hdrlen=int(h[184:192]); nrec=int(h[236:244]);
    r2=requests.get(u,headers={'Range':f'bytes=256-{hdrlen-1}'},timeout=60); r2.raise_for_status(); head=h+r2.content
    off=256+216*ns; nsamp=np.array([int(head[off+i*8:off+(i+1)*8]) for i in range(ns)])
    return u,head,ns,nrec,nsamp,hdrlen
def select_records(samples, merge_gap=2, pad=2):
    s=set()
    for smp in samples:
        smp=int(smp); s.update(range((smp-250)//500, (smp+749)//500+1))
    ss=sorted(s); runs=[]; a=b=ss[0]
    for r in ss[1:]:
        if r<=b+1+merge_gap: b=max(b,r)
        else: runs.append([a,b]); a=b=r
    runs.append([a,b])
    out=set()
    for a,b in runs:
        out.update(range(a-pad if a-pad>=0 else 0, b+pad+1))
    return sorted(out)
def download_partial(sub,ses,ev,ds='ds004395',outdir=PEERS_PARTIAL):
    os.makedirs(outdir,exist_ok=True); outp=os.path.join(outdir,f'{sub}_{ses}.edf')
    if os.path.exists(outp): return outp
    u,head,ns,nrec,nsamp,hdrlen=get_header(ds,sub,ses)
    words=ev.loc[ev.trial_type=='WORD','sample'].astype(float).round().astype(int).values
    recs=select_records(words); print(sub,'records',len(recs),'of',nrec,'%',round(len(recs)/nrec*100,1),flush=True)
    hdr=bytearray(head); hdr[236:244]=str(len(recs)).ljust(8).encode()
    recsize=int(nsamp.sum()*2); dataoff=hdrlen; tmp=outp+'.tmp'; s=requests.Session(); m=0
    with open(tmp,'wb') as fo:
        fo.write(hdr)
        i=0
        while i<len(recs):
            j=i
            while j+1<len(recs) and recs[j+1]==recs[j]+1: j+=1
            st=dataoff+recs[i]*recsize; en=dataoff+(recs[j]+1)*recsize-1
            for att in range(3):
                try:
                    r=s.get(u,headers={'Range':f'bytes={st}-{en}'},timeout=120); r.raise_for_status(); break
                except Exception as e: print('retry',att,str(e)[:80])
            fo.write(r.content); m+=len(r.content); i=j+1
    os.replace(tmp,outp); print(sub,'bytes',os.path.getsize(outp),'MB',round(m/1e6,1),flush=True); return outp
def load_partial(sub,ses,ev,outdir=PEERS_PARTIAL):
    outp=os.path.join(outdir,f'{sub}_{ses}.edf'); raw=mne.io.read_raw_edf(outp,preload=False,verbose='ERROR')
    # need map WORD samples to new timeline; rank of record among selected records
    # read header rec list from local? reconstruct from original sample mapping via select_records
    words=ev.loc[ev.trial_type=='WORD','sample'].astype(float).round().astype(int).values; recs=select_records(words); ridx={r:i for i,r in enumerate(recs)}
    news=np.array([ridx[s//500]*500 + s%500 for s in words]); return raw,news