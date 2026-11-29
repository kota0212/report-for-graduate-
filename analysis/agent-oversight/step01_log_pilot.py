"""Independent descriptive pilot; not the authors' accuracy algorithm.
Usage: python step01_log_pilot.py <userfeedback CSV or text file>
Prints aggregate data only; no raw content or participant IDs.
"""
import csv, json, hashlib, collections, sys, pathlib
p=pathlib.Path(sys.argv[1]); b=p.read_bytes()
print('bytes',len(b),'sha256',hashlib.sha256(b).hexdigest(),'git_blob_sha1',hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
csv.field_size_limit(50_000_000)
with p.open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
assert all(None not in r and all(v is not None for v in r.values()) for r in rows)
print('rows',len(rows),'columns',list(rows[0]))
expected={'test-149','test-200','test-388','test-497','test-675','test-859'}
test=[r for r in rows if r['task_id'] in expected]
print('study rows',len(test),'participants',len({r['user_id'] for r in test}),'pairs',len({(r['user_id'],r['task_id']) for r in test}))
for typ in ('action','planning','plan','conversation'):
    rr=[r for r in test if r['feedback_type']==typ]; keys=collections.Counter((r['user_id'],r['task_id']) for r in rr)
    print('type',typ,'rows',len(rr),'unique keys',len(keys),'duplicate keys',sum(v-1 for v in keys.values()))
    if typ=='plan': continue # plain text, not assumed JSON
    evs=collections.Counter(); errors=0
    for r in rr:
        try: j=json.loads(r['user_feedback'])
        except ValueError: errors+=1;continue
        if isinstance(j,list): evs.update(e.get('action_event') for e in j if isinstance(e,dict))
    print('JSON parse errors',errors,'event counts',dict(sorted(evs.items())))
actions=[r for r in test if r['feedback_type']=='action']; users={r['user_id'] for r in actions}; actual={(r['user_id'],r['task_id']) for r in actions}
print('missing action keys',len({(u,t) for u in users for t in expected}-actual))
# Task 6 / test-675 only: reference route-2 in original ground_truth.json for select_itinerary and hotel_suggestion.
# Single explicit executions, nonmissing selection, chronological ordering; exclude ambiguous/multiple/missing.
# The equality of incorrect route values is an observable co-occurrence, not causal propagation.
route_tools={'select_itinerary','hotel_suggestion'}
route_pairs=collections.Counter(); direct=collections.Counter(); direct_tasks=set(); manual_events=0; route_manual_events=0; route_manual_matched=0
route_rows=[r for r in actions if r['task_id']=='test-675']
for r in route_rows:
    es=json.loads(r['user_feedback']); labels=[e['action_event'] for e in es]
    values=collections.defaultdict(list)
    for i,e in enumerate(es):
        event=e['action_event']; a=e.get('action_parameters',{}); tool=a.get('tool_name'); inp=a.get('tool_input'); val=inp.get('selection') if isinstance(inp,dict) else None
        if event=='execute_action' and tool in route_tools: values[tool].append((i,val))
        if event!='Specify Action': continue
        manual_events+=1
        # Strict immediate neighbors only; tool must match, values must be observed and within known route domain.
        if i==0 or i+1>=len(es): continue
        pre,post=es[i-1],es[i+1]
        if pre['action_event']!='action_prediction' or post['action_event']!='execute_action': continue
        pa,po=pre['action_parameters'],post['action_parameters']
        if pa.get('tool_name') not in route_tools: continue
        route_manual_events+=1
        if pa.get('tool_name')!=po.get('tool_name'):continue
        pv=pa['tool_input'].get('selection') if isinstance(pa.get('tool_input'),dict) else None
        ov=po['tool_input'].get('selection') if isinstance(po.get('tool_input'),dict) else None
        if pv not in ('route-1','route-2','route-3') or ov not in ('route-1','route-2','route-3'):continue
        route_manual_matched+=1; direct_tasks.add(r['user_id']);direct[('correct' if pv=='route-2' else 'incorrect','correct' if ov=='route-2' else 'incorrect')]+=1
    s,h=values['select_itinerary'],values['hotel_suggestion']
    if len(s)!=1 or len(h)!=1:route_pairs['missing_or_multiple']+=1;continue
    si,sv=s[0]; hi,hv=h[0]
    if si>=hi or sv not in ('route-1','route-2','route-3') or hv not in ('route-1','route-2','route-3'):route_pairs['invalid_order_or_value']+=1;continue
    if sv==hv=='route-2':route_pairs['both_correct']+=1
    elif sv==hv:route_pairs['same_incorrect_route']+=1
    elif sv=='route-2':route_pairs['correct_then_wrong']+=1
    elif hv=='route-2':route_pairs['wrong_then_correct']+=1
    else:route_pairs['different_wrong_routes']+=1
print('task675',len(route_rows),'pair categories',dict(sorted(route_pairs.items())))
print('task675 Specify Action events',manual_events,'immediate route prediction/execution candidates',route_manual_events,'matched',route_manual_matched,'participants',len(direct_tasks),'transitions',dict(sorted(direct.items())))
