"""Accessibility audit in headless Chromium through the agent-browser CLI.
Run the preview server first; npm ci installs the local-only axe dependency.
"""
from pathlib import Path
import json, subprocess, os
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.test-results';OUT.mkdir(exist_ok=True)
BASE=os.environ.get('AUDIT_URL','http://127.0.0.1:4173/').rstrip('/')+'/'
AXE=(ROOT/'node_modules/axe-core/axe.min.js').read_text()
def browser(*args,stdin=None):
    r=subprocess.run(['agent-browser','--session','taktvio-audit',*args],input=stdin,text=True,capture_output=True,timeout=55)
    if r.returncode: raise RuntimeError(r.stderr or r.stdout)
    return r.stdout.strip()
def evaluate(script):
    raw=browser('eval','--stdin',stdin=script)
    value=json.loads(raw)
    return json.loads(value) if isinstance(value,str) else value
script=AXE+'''
;(async()=>{
 const result=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}});
 return JSON.stringify({title:document.title,url:location.href,viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,
 violations:result.violations.map(v=>({id:v.id,impact:v.impact,description:v.description,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})),
 incomplete:result.incomplete.map(v=>({id:v.id,nodes:v.nodes.map(n=>n.target)})),passes:result.passes.length});
})()
'''
results=[]
for page in sorted((ROOT/'site').glob('*.html')):
    browser('open',BASE+page.name)
    browser('set','viewport','1440','1000')
    result=evaluate(script);results.append(result)
    print(f'{page.name}: {len(result["violations"])} violations, {len(result["incomplete"])} manual review rules, {result["passes"]} passes',flush=True)
    for v in result['violations']: print(json.dumps(v,ensure_ascii=False),flush=True)
# Mobile reflow on every page; browser checks may not detect CSS clipping visually.
for page in sorted((ROOT/'site').glob('*.html')):
    browser('open',BASE+page.name);browser('set','viewport','320','900')
    result=evaluate('JSON.stringify({page:location.pathname,width:innerWidth,scrollWidth:document.documentElement.scrollWidth})')
    if result['scrollWidth']>result['width']: print('REFLOW FAIL: '+json.dumps(result),flush=True)
    results.append({'mobile':result})
(OUT/'axe-report.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
failed=any(x.get('violations') for x in results) or any(x.get('mobile',{}).get('scrollWidth',0)>320 for x in results)
print('FAIL' if failed else 'PASS: axe rules and 320px page-level reflow')
browser('close')
raise SystemExit(1 if failed else 0)
