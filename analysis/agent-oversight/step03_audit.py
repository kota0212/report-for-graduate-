"""STEP 3 audit: task-level standardized descriptive RD, endpoint audit and sensitivity.
Same arguments as step01_round02.py. Aggregates only; exploratory, not causal.
"""
import collections as co, contextlib, io, json, pathlib, runpy
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import statsmodels.api as sm
from scipy.special import expit
with contextlib.redirect_stdout(io.StringIO()): a=runpy.run_path(str(pathlib.Path(__file__).with_name('step01_round02.py')))
globals().update({k:a[k] for k in ['data','idx','T','initial','tr','conf','rows','R','match','invalid','score','parse','G','g','F','O']})
D=pd.DataFrame(data,columns=['u','t','group','pq','strict','success']);D['init']=[initial[T.index(t)] for t in D.t];D['complete']=(D.pq==5).astype(int);D['exec']=D.group.str[-2:];D['trust']=[int(tr[idx[u]*6+T.index(t)]) for u,t in zip(D.u,D.t)];D['high_conf']=[int(conf[idx[u]*6+T.index(t)]>=4) for u,t in zip(D.u,D.t)]
U=D[D.group.str.startswith('UP')].copy()
# Standardized probabilities from the existing additive logistic model; delta method with cluster covariance.
from patsy import build_design_matrices
for label,df in [('initial_complete',U[U.init==5]),('initial_incomplete',U[U.init<5])]:
    m=smf.glm('success ~ complete + C(t) + C(exec)',data=df,family=sm.families.Binomial()).fit(cov_type='cluster',cov_kwds={'groups':df.u})
    design=m.model.data.design_info; cov=np.asarray(m.cov_params()); beta=np.asarray(m.params); estimates=[]; grads=[]
    for c in [0,1]:
        x=np.asarray(build_design_matrices([design],df.assign(complete=c))[0]); p=expit(x@beta); estimates.append(p.mean());grads.append((x*(p*(1-p))[:,None]).mean(axis=0))
    diff=estimates[1]-estimates[0];grad=grads[1]-grads[0];se=np.sqrt(grad@cov@grad);print('standardized',label,'p0,p1,RD,CI',*[round(x,5) for x in [*estimates,diff,diff-1.96*se,diff+1.96*se]])
    for (t,e),z in df.groupby(['t','exec']):
        print('stratum',label,T.index(t)+1,e,[(int(c),int(w.success.sum()),len(w)) for c,w in z.groupby('complete')])
    # Direct standardization only on strata with observed groups, fixed full-sample stratum weights; descriptive sensitivity.
    def direct(frame):
        cells=[]
        for k,w in frame.groupby(['t','exec']):
            if w.complete.nunique()!=2: continue
            v=w.groupby('complete').success.mean();cells.append((len(w),v[0],v[1]))
        den=sum(x[0] for x in cells);return den,*(sum(x[0]*x[j] for x in cells)/den for j in [1,2])
    print('direct common support',label,direct(df))
print('complete plan failures by task/group',D[D.complete==1].groupby(['t','group']).success.agg(['sum','count']).to_string())
# Endpoint audit; reproduce previous expanded classification exactly; new labels are sensitivity only.
unknown=co.Counter(); endpoint=co.Counter(); changed=co.Counter(); trans=co.Counter(); new=co.Counter(); modes=co.Counter(); bias=co.defaultdict(lambda:[0,0]); first=co.defaultdict(lambda:[0,0,0]); later=co.Counter(); meta={(r.u,r.t):r for r in D.itertuples()}; total=co.Counter()
def kind(x):
    if x['tool_name'] in F:return 'finish'
    if invalid(x):return 'invalid'
    return 'other'
def states(x,t):
    # broad endpoint membership, NOT step correctness; optional tools retained as ambiguous.
    if kind(x)=='finish':return '?'
    if kind(x)=='invalid':return 'E'
    if any(match(x,r) for r in R[t]):return 'C'
    if x['tool_name'] in O[T.index(t)]:return '?'
    return 'E'
for r in rows:
    u,t=r['user_id'],r['task_id']; m=meta[u,t]; blocks=[[]]
    for x in json.loads(r['user_feedback']):
        if x['action_event']=='Next Step':blocks.append([])
        else:blocks[-1].append(x)
    blocks=[b for b in blocks if b]; ex=[[x['action_parameters'] for x in b if x['action_event']=='execute_action'] for b in blocks]; pos=[j for j,v in enumerate(ex) if v]
    positional={j:R[t][k] for k,j in enumerate(pos)} if [ex[j][-1]['tool_name'] for j in pos]==[v[0] for v in R[t]] else {}
    eligible=[]
    for j,b in enumerate(blocks):
        pp=[(i,x['action_parameters']) for i,x in enumerate(b) if x['action_event']=='action_prediction'];ee=[(i,x['action_parameters']) for i,x in enumerate(b) if x['action_event']=='execute_action'];ev=[(i,x['action_event']) for i,x in enumerate(b) if x['action_event'] in {'Specify Action','Feedback before execution','Feedback after execution'}]
        if not pp or not ee or pp[0][0]>=ee[-1][0]:continue
        window=sorted({v for i,v in ev if pp[0][0]<i<ee[-1][0]})
        if not window:continue
        mode='+'.join(window);f,z=pp[0][1],ee[-1][1];rr=[v for v in R[t] if f['tool_name']==z['tool_name']==v[0]];ref=positional.get(j) if j in positional else rr[0] if len(rr)==1 else None
        if ref is not None:cat=('C' if match(f,ref) else 'E')+'-'+('C' if match(z,ref) else 'E');reason='classified'
        else:
            cat='unknown'
            if invalid(f) or invalid(z):reason='invalid_or_finish';endpoint[(kind(f),kind(z))]+=1
            elif f['tool_name']!=z['tool_name']:reason='tool_changed';names={v[0] for v in R[t]};changed[(f['tool_name'] in names,z['tool_name'] in names)]+=1
            elif len(pp)>1 or len(ee)>1:reason='multiple'
            elif not any(v[0]==f['tool_name'] for v in R[t]):reason='outside_reference'
            else:reason='repeat_unaligned'
            unknown[reason]+=1
        trans[cat]+=1; modes[(mode,cat)]+=1; v=bias[(reason,T.index(t)+1)];v[0]+=1;v[1]+=m.success
        # Sensitivity: compare endpoint membership across required operations, not positional accuracy.
        aa,zz=states(f,t),states(z,t); nc=aa+'-'+zz if '?' not in [aa,zz] else 'unknown';new[nc]+=1
        eligible.append((j,cat,nc))
    # first eligible window rather than first classifiable window
    cat=eligible[0][1] if eligible else 'no_window';v=first[(m.success,cat)];v[0]+=1;v[1]+=m.trust;v[2]+=m.high_conf
    if eligible:
        j,cat,nc=eligible[0];later[(cat,m.success)]+=1
        # Following explicit executed endpoint membership; optional/finish are unknown; no claim of true downstream causal recovery.
        after=[states(ex[k][-1],t) for k in range(j+1,len(ex)) if ex[k]]
        total[(cat,'no_later_endpoint' if not after else 'later_E_present' if 'E' in after else 'later_unknown_present' if '?' in after else 'later_all_match_some_reference')]+=1
print('previous transition',dict(trans));assert sum(trans.values())==528 and trans['unknown']==245
print('unknown reasons',dict(unknown)); print('invalid/finish endpoint breakdown',dict(endpoint));assert sum(endpoint.values())==171
print('changed tool membership',dict(changed));assert sum(changed.values())==62
print('membership sensitivity',dict(new));print('modes',sorted(modes.items()));print('bias by reason task',sorted(bias.items()));print('first task cross outcome trust high_conf',sorted(first.items()));print('first task outcome',sorted(later.items()));print('later endpoint membership',sorted(total.items()))
