import os, subprocess, sys, json
from pathlib import Path
node=sys.argv[1]; n=int(sys.argv[2])
if n<2: raise ValueError('At least two runs required')
results=[]
for i in range(n):
    r=subprocess.run([sys.executable,'-m','pytest','-q',node],capture_output=True,text=True,env={**os.environ,'DEMO_RUN':str(i)})
    results.append({'run':i+1,'status':{0:'pass',1:'fail'}.get(r.returncode,'error')})
Path('results.json').write_text(json.dumps(results,indent=2))
