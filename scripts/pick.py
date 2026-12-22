import json,sys
state,profile,a,b,out=sys.argv[1:6]
for l in open(f'runs/states/{state}/out/{state}-routes.jsonl'):
    r=json.loads(l)
    if r['kind']=='near' and r['profile']==profile and r['from'][0]==a and r['to'][0]==b and r.get('changed'):
        f=lambda i,n:f"{n}: {r['km'][i]:.1f} km, {r['trail_km'][i]:.1f} km on the trail"
        json.dump({'a':r['a'],'b':r['b'],'upstream':r['lines'][0],'patch':r['lines'][1],'labels':[f(0,'Upstream'),f(1,'This PR')]},open(out,'w'))
        print(r['trail'],r['from'],r['to'],r['a'],r['b'],r['km'],r['min'],r['trail_km']); break
else: sys.exit('not found')
