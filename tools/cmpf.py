# compares the files of the live artifact (saved answer of list_files) with the repo: python3 cmpf.py [answer.txt]
import json,sys,os,hashlib,glob,subprocess
R='/home/user/horrer';A=sys.argv[1] if len(sys.argv)>1 else max(glob.glob('/root/.claude/projects/-home-user-horrer/*/tool-results/mcp-claude-artifacts-toolu_*.txt'),key=os.path.getmtime)
s=open(A).read();d=json.loads(s[s.index('{'):s.rindex('}')+1]);F={f['path']:f for f in d['files']};print({k:v for k,v in d.items() if k not in('files','version_note','public_saves')},len(F))
h=lambda b:hashlib.sha256(b).hexdigest();df=[];mi=[]
for p,f in F.items():
    q=os.path.join(R,p)
    if not os.path.exists(q): mi.append(p);continue
    if 'sha256' in f and h(open(q,'rb').read())!=f['sha256']: df.append(p)
print('differ',df,'\nnot in repo',mi)
SK=('fonts/','tools/','bk/','lm_old','.git');loc=[os.path.relpath(os.path.join(a,b),R) for a,_,c in os.walk(R) for b in c if '/.git' not in a]
print('only in repo',sorted(q for q in loc if q not in F and not q.startswith(SK) and not q.startswith('app/s_'))[:60])
i=F.get('index.html',{}).get('sha256');print('live index =',i and i[:12],'commit:',[c for c in subprocess.run(['git','-C',R,'log','--format=%h','-8'],capture_output=True,text=True).stdout.split() if h(subprocess.run(['git','-C',R,'show',c+':index.html'],capture_output=True).stdout)==i])
