#!/usr/bin/env python3
"""Minimal learning CLI. No network calls; no official judge automation."""
import argparse, collections, csv, json, os, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
CAT = ROOT/'catalog/tasks.csv'; LEDGER = ROOT/'progress/tasks.csv'
FIELDS = ['task_id','status','minutes','evidence','code_commit','review_ref']
STATES = {'not_started','in_progress','submitted','verified','revision_required'}
def load(path):
    with path.open(encoding='utf-8', newline='') as f: return list(csv.DictReader(f))
def catalog():
    rows = load(CAT); by_id = {r['task_id']:r for r in rows}
    assert len(rows)==len(by_id)==382, 'Catalog count or uniqueness error'
    assert {int(k[3:]) for k in by_id if k.startswith('PE-')}==set(range(1,101))
    assert collections.Counter(r['source'] for r in rows)=={'KR':31,'PE':100,'HR':16,'CT':60,'CS':60,'LC':75,'CF':40}
    assert sum(r['tier']=='main' for r in rows)==362
    assert {int(r['week']) for r in rows}==set(range(1,39))
    return by_id
def ledger(cat):
    rows=load(LEDGER); d={r['task_id']:r for r in rows}
    assert len(rows)==len(d)==len(cat) and d.keys()==cat.keys(), 'Ledger ID mismatch'
    for r in rows:
        assert r['status'] in STATES, 'Unknown status: '+r['task_id']
        assert not r['minutes'] or int(r['minutes'])>=0
        if r['status'] in {'submitted','verified'}:
            assert r['evidence'] and r['code_commit'] and r['minutes']!='', 'Missing evidence: '+r['task_id']
        if r['status']=='verified': assert r['review_ref'], 'Missing reviewer reference: '+r['task_id']
    return d
def folder(cat, tid):
    if tid not in cat: raise ValueError('Unknown task ID: '+tid)
    return ROOT/'tasks'/f"week-{int(cat[tid]['week']):02d}"/tid
def config(p):
    return json.loads((p/'task.json').read_text(encoding='utf-8'))
def init(cat,tid,mode):
    p=folder(cat,tid); p.mkdir(parents=True,exist_ok=False); (p/'tests').mkdir()
    (p/'task.json').write_text(json.dumps({'mode':mode,'ready':False},indent=2)+'\n',encoding='utf-8')
    (p/'README.md').write_text(f"# {tid}\n\n- Approach:\n- Complexity:\n- Edge cases:\n- Evidence:\n",encoding='utf-8')
    if mode=='program': (p/'main.c').write_text('int main(void)\n{\n    /* TODO: implement independently. */\n    return 0;\n}\n',encoding='utf-8')
    if mode=='function': (p/'solution.c').write_text('/* TODO: implement the required C function. */\n',encoding='utf-8')
    print(p.relative_to(ROOT))
def run(cmd, cwd, stdin=None, timeout=10):
    env=os.environ.copy(); env['ASAN_OPTIONS']='halt_on_error=1'; env['UBSAN_OPTIONS']='halt_on_error=1'
    return subprocess.run(cmd,cwd=cwd,input=stdin,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout,env=env)
def norm(data): return data.split() # token comparison; exact whitespace mode is optional

def test(p,cc,sanitize,compile_only=False):
    cfg=config(p); mode=cfg['mode']; assert mode in {'program','function','review'}
    if mode=='review': raise ValueError('Review-only task: instructor evidence required, no automated PASS')
    flags=['-std=c99','-Wall','-Wextra','-Wpedantic','-Werror','-pedantic-errors']
    flags+=['-O1','-g','-fsanitize=address,undefined','-fno-omit-frame-pointer','-fno-sanitize-recover=all'] if sanitize else ['-O2']
    with tempfile.TemporaryDirectory() as d:
        exe=str(pathlib.Path(d)/('test.exe' if os.name=='nt' else 'test'))
        src='main.c' if mode=='program' else 'solution.c'
        if compile_only and mode=='function': cmd=[cc,*flags,'-c',src,'-o',exe+'.o']
        else: cmd=[cc,*flags,src,*(['tests/test.c'] if mode=='function' else []),'-o',exe,'-lm']
        r=run(cmd,p,timeout=45)
        if r.returncode: raise ValueError('Compilation failed:\n'+r.stderr.decode(errors='replace'))
        if compile_only: print('COMPILED ONLY:',p.name); return
        if mode=='function':
            r=run([exe],p,b''); assert r.returncode==0,'Function test failed (exit '+str(r.returncode)+')'
            print('PASS',p.name,'function harness'); return
        cases=sorted((p/'tests').glob('*.in')); outs=sorted((p/'tests').glob('*.out'))
        assert cases and {x.stem for x in cases}=={x.stem for x in outs},'Missing/mismatched .in/.out cases'
        for case in cases:
            r=run([exe],p,case.read_bytes()); expected=case.with_suffix('.out').read_bytes()
            cmp=(lambda x:x.replace(b'\r\n',b'\n')) if cfg.get('exact_output',False) else norm
            assert r.returncode==0 and cmp(r.stdout)==cmp(expected), 'Test failed: '+case.name+' (exit '+str(r.returncode)+')'
        print('PASS',p.name,len(cases),'case(s)')
def record(cat, a):
    d=ledger(cat); r=d[a.id]
    r.update(status=a.status,minutes=str(a.minutes),evidence=a.evidence,code_commit=a.commit,review_ref=a.review_ref)
    assert a.minutes>=0
    if a.status in {'submitted','verified'}: assert a.evidence and a.commit
    if a.status=='verified': assert a.review_ref, 'Instructor review reference required'
    tmp=LEDGER.with_suffix('.tmp')
    with tmp.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(d.values())
    tmp.replace(LEDGER); print('Recorded (manual claim, not external verification):',a.id,a.status)
def main():
    p=argparse.ArgumentParser(); sp=p.add_subparsers(dest='cmd',required=True)
    q=sp.add_parser('list');q.add_argument('--week',type=int,required=True)
    q=sp.add_parser('init');q.add_argument('id');q.add_argument('--mode',choices=['program','function','review'],default='program')
    for name in ['test','ready','test-all','smoke']:
        q=sp.add_parser(name);q.add_argument('--cc',choices=['gcc','clang'],default='gcc');q.add_argument('--sanitize',action='store_true')
        if name in {'test','ready'}: q.add_argument('id')
        if name=='test': q.add_argument('--compile-only',action='store_true')
    sp.add_parser('validate');sp.add_parser('status')
    q=sp.add_parser('record');q.add_argument('id');q.add_argument('--status',choices=sorted(STATES),required=True);q.add_argument('--minutes',type=int,default=0);q.add_argument('--evidence',default='');q.add_argument('--commit',default='');q.add_argument('--review-ref',default='')
    a=p.parse_args(); cat=catalog(); d=ledger(cat)
    if a.cmd=='list':
        for r in cat.values():
            if int(r['week'])==a.week: print(r['task_id'],r['title'],r['url'])
    elif a.cmd=='init': init(cat,a.id,a.mode)
    elif a.cmd in {'test','ready'}:
        path=folder(cat,a.id);test(path,a.cc,a.sanitize,getattr(a,'compile_only',False))
        if a.cmd=='ready':
            cfg=config(path);cfg['ready']=True;(path/'task.json').write_text(json.dumps(cfg,indent=2)+'\n',encoding='utf-8')
    elif a.cmd=='smoke':
        for path in sorted((ROOT/'smoke').iterdir()): test(path,a.cc,a.sanitize)
    elif a.cmd=='test-all':
        checked=0
        for tid in cat:
            path=folder(cat,tid)
            if (path/'task.json').exists() and config(path).get('ready'):
                test(path,a.cc,a.sanitize);checked+=1
        print(f'Checked ready tasks: {checked}; not selected: {len(cat)-checked}. CI is not a completion gate.')
    elif a.cmd=='record': record(cat,a)
    elif a.cmd=='validate': print('PASS: 382 unique tasks; 362 main; PE 1–100; 38 weeks; ledger valid')
    elif a.cmd=='status':
        for phase in range(5):
            ids=[k for k,r in cat.items() if int(r['phase'])==phase and r['tier']=='main']; count=sum(d[k]['status']=='verified' for k in ids);print(f'Phase {phase}: {count}/{len(ids)} verified (manual review record)')
        print('Total:',sum(r['status']=='verified' for r in d.values()),'/382 verified')
        print('Main:',sum(d[k]['status']=='verified' for k,r in cat.items() if r['tier']=='main'),'/362 verified')
        print('Extension:',sum(d[k]['status']=='verified' for k,r in cat.items() if r['tier']=='extension'),'/20 verified')
if __name__=='__main__':
    try: main()
    except (ValueError,AssertionError,KeyError,OSError,subprocess.TimeoutExpired) as e:
        print('FAIL:',e,file=sys.stderr);sys.exit(1)
