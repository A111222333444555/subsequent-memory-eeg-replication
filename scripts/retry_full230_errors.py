import os,sys,json,time,pandas as pd,importlib.util as U, traceback
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from _config import DATA_DIR
spec=U.spec_from_file_location('apl',os.path.join(HERE,'analysis_peers_pilot.py')); m=U.module_from_spec(spec); spec.loader.exec_module(m)
jf=os.path.join(DATA_DIR,'full230_rows.jsonl'); rows={}
for line in open(jf,encoding='utf-8'):
 r=json.loads(line); rows[r['sub']]=r
errs=[r for r in rows.values() if 'error' in r]; print('errors',len(errs),[e['sub'] for e in errs])
for r in errs:
 sub=r['sub']
 if sub=='sub-LTP156': print('skip LTP156: all WORD sample=-1 invalid timing'); continue
 try:
  t=time.time(); q=m.process(sub,'ses-0'); q['retry_of_error']=True; rows[sub]=q; print('FIXED',sub,round(q.get('D_theta',0),3),round(time.time()-t,1),flush=True)
 except Exception as e: print('STILLERR',sub,repr(e)[:200]); traceback.print_exc()
open(jf,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows.values()))
pd.DataFrame(list(rows.values())).to_csv(os.path.join(DATA_DIR,'full230_results.csv'),index=False)
print('valid now',sum(1 for r in rows.values() if 'D_theta' in r),'errors',sum(1 for r in rows.values() if 'error' in r))