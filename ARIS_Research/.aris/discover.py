import json,subprocess,pathlib,shutil
p=pathlib.Path.cwd()
assert p.name=='ARIS_Research'
s=subprocess.Popen([shutil.which('codex'),'app-server','--listen','stdio://'],stdin=-1,stdout=-1,text=True,encoding='utf8')
def rpc(i,method,params):
    s.stdin.write(json.dumps(dict(id=i,method=method,params=params))+'\n')
    s.stdin.flush()
    for line in s.stdout:
        o=json.loads(line)
        if o.get('id')==i:
            if 'error' in o: raise Exception(o['error'])
            return o['result']
    raise Exception(s.poll())
try:
    rpc(1,'initialize',dict(clientInfo=dict(name='aris_check',version='1')))
    data=rpc(2,'skills/list',dict(cwds=[str(p)],forceReload=True))['data'][0]
    rows=[(a['name'],a['enabled'],a['scope'],a['path']) for a in data['skills']]
    print(len(rows),data.get('errors',[])[:2],rows[:2])
    (p/'.aris/discovery.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
finally:
    s.stdin.close()
    s.wait(timeout=10)
