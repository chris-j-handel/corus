import json,subprocess,sys
last=int(sys.argv[1]); p=17; seen=0
while True:
    r=subprocess.run(['gh','api',f'repos/chris-j-handel/corus/issues/933/comments?per_page=100&page={p}'],capture_output=True,text=True)
    if r.returncode: sys.exit('READ FAILED '+r.stderr)
    d=json.loads(r.stdout)
    for c in d:
        seen=max(seen,c['id'])
        if c['id']>last: print('='*8,c['id'],c['created_at'],len(c['body'])); print(c['body'])
    if len(d)<100: break
    p+=1
print('newest id in transcript:',seen,file=sys.stderr)
