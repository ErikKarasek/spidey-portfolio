import json,sys,glob
U,L,T=sys.argv[1:4];import os
f=glob.glob(os.path.expanduser(f'~/Library/Developer/CoreSimulator/Devices/{U}/data/Containers/Data/Application/*/Library/Application Support/app.nexusgrind.mobile/RCTAsyncLocalStorage_V1'))[0]
m=json.load(open(f+'/manifest.json'));p='nexus-grind.mobile.';s=open(f'snap-{L}.json').read();d=json.loads(s)
for t in d['tasks']: print(t)
print([ (h.get('name') or h.get('title'),h.get('completedToday'),h.get('done')) for h in d['habits']])
m[p+'theme']=T;m[p+'language']=L;m[p+'profile-name']='Erik'
if len(s)>1000: open(f+'/'+__import__('hashlib').md5((p+'snapshot').encode()).hexdigest(),'w').write(s);m[p+'snapshot']=None
json.dump(m,open(f+'/manifest.json','w'))
