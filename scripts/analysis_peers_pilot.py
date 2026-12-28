# v1.1 pipeline on partial PEERS EDFs (pilot30); no outcome data used for preprocessing choices
import os,sys,io,json,time,numpy as np,pandas as pd,requests,mne
from mne.time_frequency import psd_array_welch
from _config import DATA_DIR, PEERS_EVENTS, PEERS_PARTIAL
import _peers_partial_lib as P
def process(sub,ses):
    ev=pd.read_csv(os.path.join(PEERS_EVENTS, sub+'.tsv'),sep='\t',low_memory=False)
    raw,news=P.load_partial(sub,ses,ev)
    ch=pd.read_csv(io.StringIO(requests.get(f'https://s3.amazonaws.com/openneuro.org/ds004395/{sub}/{ses}/eeg/{sub}_{ses}_task-ltpFR_channels.tsv',timeout=30).content.decode('utf-8-sig')),sep='\t')
    if set(ch.name)!=set(raw.ch_names):
        if raw.ch_names[-1]=='E129' and ch.name.iloc[-1]=='Cz': raw.rename_channels({'E129':'Cz'})
        else:
            import re as _re
            norm={o:_re.sub(r'^(?:EEG|EOG|ECG|EMG|MISC|TRIG)\s+','',o) for o in raw.ch_names}
            if set(norm.values())==set(ch.name): raw.rename_channels(norm)
            else: raise RuntimeError('channel names mismatch '+str(set(ch.name)^set(raw.ch_names)))
    if 'Cz' in raw.ch_names: raw.drop_channels(['Cz'])
    raw.set_channel_types({n:'eog' for n in ch.loc[ch.type=='EOG','name']}); raw.pick('eeg'); raw.load_data()
    raw.filter(.5,30,fir_design='firwin',verbose='ERROR'); raw.resample(250,verbose='ERROR'); raw.set_eeg_reference('average',verbose='ERROR')
    evarr=np.column_stack([np.round(news*.5).astype(int),np.zeros(len(news),int),np.ones(len(news),int)])
    ep=mne.Epochs(raw,events=evarr,tmin=-.5,tmax=1.5,baseline=(-.2,0),preload=True,verbose='ERROR')
    x=ep.get_data()*1e6; ptp=x.max(2)-x.min(2); fr=(ptp>150).mean(0); bad=fr>.5
    nbad=int(bad.sum()); bt=float(bad.mean()); x=x[:,~bad,:]; ptp=ptp[:,~bad]; drop=(ptp>150).mean(1)>.2; ndrop=int(drop.sum());
    if bt>.2 or drop.mean()>.5: return dict(sub=sub,ses=ses,excluded=True,nbad=nbad,ndrop=ndrop,bt=bt)
    x=x[~drop]; w=ev[ev.trial_type=='WORD'].reset_index(drop=True); w=w[~drop].reset_index(drop=True)
    rec={t:set(g.loc[g.trial_type=='REC_WORD','item_name'].dropna().astype(str)) for t,g in ev.groupby('trial')}
    y=np.array([int(str(w.item_name.iloc[i]) in rec.get(w.trial.iloc[i],set())) for i in range(len(w))])
    pm,fm=psd_array_welch(x[:,:,125:],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=128,n_per_seg=256,verbose=False)
    pb,fb=psd_array_welch(x[:,:,75:125],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=25,n_per_seg=50,verbose=False)
    out=dict(sub=sub,ses=ses,n_trials=int(len(y)),n_recalled=int(y.sum()),n_bad=nbad,n_drop=ndrop,bad_frac=bt)
    for band,lo,hi in [('theta',4,8),('alpha',8,13)]:
        a=np.log10(pm[:,:,(fm>=lo)&(fm<hi)].mean(2))-np.log10(pb[:,:,(fb>=lo)&(fb<hi)].mean(2)); F=a.mean(1)
        r=F[y==1]; m=F[y==0]; sp=np.sqrt(((len(r)-1)*r.var(ddof=1)+(len(m)-1)*m.var(ddof=1))/(len(r)+len(m)-2))
        out['D_'+band]=float((r.mean()-m.mean())/sp); out['meanR_'+band]=float(r.mean()); out['meanN_'+band]=float(m.mean())
    return out
if __name__=='__main__':
    L=[x.split('\t') for x in open(os.path.join(DATA_DIR,'pilot30_list.tsv'),encoding='utf-8').read().splitlines()[1:] if x.strip()]
    res=[]
    for i,(sub,ses) in enumerate(L):
        fp=os.path.join(PEERS_PARTIAL,f'{sub}_{ses}.edf')
        if not os.path.exists(fp): print(i,sub,'MISSING'); continue
        try: r=process(sub,ses); res.append(r); print(i,sub,round(r.get('D_theta',float('nan')),3),round(r.get('D_alpha',float('nan')),3),flush=True)
        except Exception as e: print('ERR',sub,repr(e),flush=True)
    pd.DataFrame(res).to_csv(os.path.join(DATA_DIR,'pilot30_results.csv'),index=False)
    print('N',len(res))