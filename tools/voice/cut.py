# cuts the recorded lines and puts them into one file for each voice: python3 vo/cut.py  -> snd/vN.mp3 and vo/table.json
import numpy as np,json,subprocess,os,sys
S=os.path.dirname(os.path.abspath(__file__));SR=44100;OUT='/home/user/horrer/snd';os.makedirs(OUT,exist_ok=True)
SOL='see see2 contact rel rel2 he smoke flash fire duck kill kill2 hurt help dead plant defuse clear go hold nice go2'.split()
ANN='start win lose rwin rlose planted eplant defused blown adef edef ten last final head knife k2 k3 k4 k5 ace rank on'.split()
tab=json.load(open(S+'/table.json')) if os.path.exists(S+'/table.json') else {}
for i in (0,1,2):
    if not os.path.exists(f'{S}/raw{i}.mp3'): continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{S}/raw{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    g=[];cur=None
    for w in json.load(open(f'{S}/{i}.json')):
        t=w['text']
        if t.startswith('['): cur=None
        elif t.endswith(']'): cur=None
        else:
            if cur is None: cur=[w['start'],w['end'],[]];g.append(cur)
            cur[1]=w['end'];cur[2].append(t)
    N=ANN if i==0 else SOL;assert len(g)==len(N),(i,len(g),len(N))
    out=[np.zeros(SR//10,np.float32)];pos=.1;T={}
    for k,(b,e,tx) in zip(N,g):
        lo=max(0,int((b-.22)*SR));hi=min(len(a),int((e+.35)*SR));x=a[lo:hi].copy()
        h=441;en=np.sqrt(np.convolve(x**2,np.ones(h)/h,'same'));on=np.where(en>en.max()*.03)[0];x=x[max(0,on[0]-SR//100):on[-1]+SR//20]
        r=np.sqrt(np.mean(x[np.abs(x)>np.abs(x).max()*.05]**2));x=np.tanh(x*(.24/r)*1.0)*.95
        f=SR//200;x[:f]*=np.linspace(0,1,f);x[-f*4:]*=np.linspace(1,0,f*4)
        T[k]=[round(pos,3),round(len(x)/SR,3)];out+=[x,np.zeros(int(.12*SR),np.float32)];pos+=len(x)/SR+int(.12*SR)/SR
        print(i,k,' '.join(tx),T[k])
    p=np.concatenate(out).astype(np.float32).tobytes()
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-map_metadata','-1','-b:a','80k',f'{OUT}/v{i}.mp3'],input=p,check=True);tab[str(i)]=T
json.dump(tab,open(S+'/table.json','w'),separators=(',',':'))
