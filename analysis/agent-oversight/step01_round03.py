'''Follow-up on STEP-01-GEMINI-03. Run with the same arguments as step01_round02.py.
No identifiers or individual records emitted. Models are exploratory associations.'''
import runpy, contextlib, io, collections, pathlib
import pandas as pd
import statsmodels.formula.api as smf
import statsmodels.api as sm
with contextlib.redirect_stdout(io.StringIO()): a=runpy.run_path(str(pathlib.Path(__file__).with_name('step01_round02.py')))
globals().update({k:a[k] for k in ['data','idx','T','initial','tr','conf','rows','R','match','invalid','score','parse','G','g']})
D=pd.DataFrame(data,columns=['u','t','group','pq','strict','success']); D['trust']=[int(tr[idx[u]*6+T.index(t)]) for u,t in zip(D.u,D.t)];D['high_conf']=[int(conf[idx[u]*6+T.index(t)]>=4) for u,t in zip(D.u,D.t)];D['init']=[initial[T.index(t)] for t in D.t];D['complete']=(D.pq==5).astype(int);D['trust_match']=(D.trust==D.success).astype(int);D['exec']=D.group.str[-2:];D['plan_cat']=['C-C' if i==5 and p==5 else 'C-E' if i==5 else 'E-C' if p==5 else 'E-E-improve' if p>i else 'E-E-worse' if p<i else 'E-E-same' for i,p in zip(D.init,D.pq)]
print('trust vs outcome\n',D.groupby('success')[['trust','high_conf','trust_match']].agg(['sum','count']).to_string())
U=D[D.group.str.startswith('UP')].copy(); print('stratified plan\n',U.groupby(['t','exec','plan_cat']).success.agg(['sum','count']).to_string())
for name,df,form in [('complete initial',U[U.init==5],'success ~ complete + C(t) + C(exec)'),('incomplete initial',U[U.init<5],'success ~ complete + C(t) + C(exec)')]:
 try:
  m=smf.glm(form,data=df,family=sm.families.Binomial()).fit(cov_type='cluster',cov_kwds={'groups':df.u}); print(name,'n',len(df),'OR',float(__import__('numpy').exp(m.params['complete'])),'CI',__import__('numpy').exp(m.conf_int().loc['complete']).tolist(),'p',m.pvalues['complete'])
 except Exception as ex: print(name,'model failed',type(ex).__name__)
unknown=collections.Counter(); unknown_all=collections.Counter(); trans=collections.Counter(); trans_task=collections.Counter(); risk=[]
for r in rows:
 u,t=r['user_id'],r['task_id']; group=G[int(g[idx[u]])]; es=__import__('json').loads(r['user_feedback']); blocks=[[]]
 for x in es:
  if x['action_event']=='Next Step': blocks.append([])
  else:blocks[-1].append(x)
 blocks=[b for b in blocks if b]; ee_all=[[x['action_parameters'] for x in b if x['action_event']=='execute_action'] for b in blocks]; pos=[j for j,e in enumerate(ee_all) if e]; final=[ee_all[j][-1]['tool_name'] for j in pos]; positional={j:R[t][m] for m,j in enumerate(pos)} if final==[r[0] for r in R[t]] else {}; taskcats=[]
 for j,b in enumerate(blocks):
  pp=[(i,x['action_parameters']) for i,x in enumerate(b) if x['action_event']=='action_prediction']; ee=[(i,x['action_parameters']) for i,x in enumerate(b) if x['action_event']=='execute_action']; events=[(i,x['action_event']) for i,x in enumerate(b) if x['action_event'] in {'Specify Action','Feedback before execution','Feedback after execution'}]; has=False
  if not pp or not ee:cat='missing_prediction_or_execution'; reason=cat
  elif pp[0][0]>=ee[-1][0]:cat='order_ambiguous';reason=cat
  else:
   first,last=pp[0][1],ee[-1][1]; has=any(pp[0][0]<i<ee[-1][0] for i,e in events); rr=[v for v in R[t] if first['tool_name']==last['tool_name']==v[0]]; ref=positional.get(j) if j in positional else rr[0] if len(rr)==1 else None
   if ref is not None:cat=('C' if match(first,ref) else 'E')+'->'+('C' if match(last,ref) else 'E');reason='classified'
   else:
    cat='reference_unresolved'
    # Exclusive descriptive reason, priority; not a diagnosis of failure.
    if invalid(first) or invalid(last):reason='invalid_or_finish_endpoint'
    elif first['tool_name']!=last['tool_name']:reason='tool_name_changed'
    elif len(pp)>1 or len(ee)>1:reason='multiple_prediction_or_execution'
    elif not any(v[0]==first['tool_name'] for v in R[t]):reason='tool_not_in_reference'
    else:reason='repeated_reference_tool_unaligned'
  if '->' not in cat:unknown_all[reason]+=1
  if has:
   trans[cat]+=1;trans_task[(t,cat)]+=1;taskcats.append(cat)
   if '->' not in cat:unknown[reason]+=1
 if taskcats: risk.append((u,t,'unknown_present' if any('->' not in c for c in taskcats) else 'all_classified'))
print('unknown all',dict(unknown_all),'unknown intervention',dict(unknown),'transitions',dict(trans));print('task intervention',dict(trans_task));Z=pd.DataFrame(risk,columns=['u','t','coverage']).merge(D,on=['u','t']);print('task coverage vs success\n',Z.groupby('coverage').success.agg(['sum','count']).to_string())
