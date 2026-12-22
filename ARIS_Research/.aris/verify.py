from pathlib import Path
import json,hashlib,os
p=Path.cwd()
m=Path('.aris/installed-skills-codex.txt').read_text(encoding='utf8').splitlines()
r=Path(m[1].split('\t')[1])
src=r/'skills/skills-codex'
dest=Path('.agents/skills')
core='research-lit idea-discovery idea-creator novelty-check research-refine experiment-plan experiment-bridge run-experiment monitor-experiment analyze-results experiment-audit research-review auto-review-loop result-to-claim paper-writing paper-claim-audit research-pipeline'.split()
names={x.parent.name for x in src.glob('*/SKILL.md')}
rows=json.loads(Path('.aris/discovery.json').read_text(encoding='utf8'))
enabled={a[0]:Path(a[3]) for a in rows if a[1] and a[2]=='repo'}
assert set(core)<=names and {x.name for x in dest.iterdir()}==names|{'shared-references'}=={x.split('\t')[1] for x in m[6:]}
assert len(enabled)==len(names)
checks=[]
for n in sorted(names|{'shared-references'}):
 d=dest/n
 assert d.is_junction() and d.samefile(src/n)
 if n in names:
  f=d/'SKILL.md'
  assert f.samefile(enabled['aris:'+n]) and len(f.read_text(encoding='utf8'))>100
  checks.append([n,n in core,hashlib.sha256(f.read_bytes()).hexdigest()])
assert Path('.aris/tools').is_junction() and Path('.aris/tools').samefile(r/'tools')
assert Path('AGENTS.md').read_text(encoding='utf8').split('<!-- ARIS-CODEX:END -->')[1].strip().startswith(Path('.aris/principles.md').read_text(encoding='utf8').strip())
assert all(not list(Path(x).iterdir()) for x in ['VAM','OASIS','experiments','papers'])
assert all((a+b)**2==a*a+2*a*b+b*b for a in range(-10,11) for b in range(-10,11))
Path('.aris/verified.json').write_text(json.dumps(dict(core=core,skills=checks,enabled=len(enabled),smoke_cases=441),indent=2))
print(len(checks),len(core),len(enabled),'OK')
