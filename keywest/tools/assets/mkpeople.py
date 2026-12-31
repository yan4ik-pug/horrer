"""python3 -I mkpeople.py <glb> <вихід> [які...]  — усі люди гри"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import people;from people import *
from PIL import ImageDraw,ImageFilter
from scipy.spatial import cKDTree
SRC,OUT=sys.argv[1:3]
# ім'я: (файл, зріст, що пропустити, донор скелета, варіанти)
P=dict(eric=('a46bc9f6',1.83,None,None,[dict(bot=(60,75,105)),dict(top=(196,120,84),bot=(150,135,108))]),nathan=('143a2b1e',1.82,None,None,[dict(top=(214,92,62)),dict(top=(52,92,86),bot=(140,124,98))]),manuel=('e65e0fef',1.8,None,None,[dict(top=(70,112,150)),dict(top=(228,196,96),bot=(60,64,72))]),
 guard=('1e330773',1.8,None,None,[]),coat=('cd710383',1.76,None,None,[]),hat=('e8052f59',1.74,None,None,[]),polo=('2f1c9360',1.78,None,'1e330773',[dict(top=(150,52,48),bot=(170,152,120))]),tank=('50c36a68',1.79,None,'1e330773',[dict(top=(226,120,90))]),cop=('5378137d',1.82,None,'1e330773',[]),swat=('511f270d',1.84,None,'a46bc9f6',[]),
 white=('c9ded091',1.77,None,None,[dict(top=(90,140,170),bot=(150,140,118))]),orange=('a76c754f',1.72,None,None,[dict(top=(70,130,110))]),denim=('2d8853e8',1.8,None,None,[]),grey=('6507aba4',1.84,None,None,[dict(top=(170,60,52))]),beach=('6b8009a6',1.77,None,None,[dict(bot=(190,64,50))]),worker=('ca5d218c',1.79,None,None,[]),jacket=('50357465',1.8,None,'1e330773',[]),
 carla=('acf520f4',1.72,None,None,[dict(top=(150,60,66)),dict(top=(214,200,170),bot=(70,84,110))]),sophia=('dc448c3b',1.7,None,None,[dict(top=(236,140,120)),dict(top=(96,150,160),bot=(214,204,186))]),claudia=('c659bd0a',1.76,None,None,[dict(top=(80,120,150)),dict(top=(222,170,80),bot=(62,70,90))]),
 leather=('05c240d8',1.72,None,None,[dict(top=(120,60,46),bot=(48,52,60))]),dress=('33d2126e',1.71,None,'1e330773',[]),agent=('386bf4aa',1.73,None,'1e330773',[dict(top=(190,170,140))]),debra=('208e5cf7',1.7,None,None,[]),sporty=('f346fbd5',1.71,None,None,[dict(top=(60,130,140),bot=(44,48,58))]),redhair=('0c3439ce',1.71,None,'1e330773',[]),crop=('4ed49854',1.7,None,None,[dict(top=(210,200,190))]))
class Fake:pass
def donor(path,dn):
    """перенести кістки й ваги з іншої людини на модель без скелета -> тимчасова структура"""
    D=Glb(f'{SRC}/{dn}.glb');J,ib,g,pt,pos=bindpos(D);M=basis(pos);dp=[];dw=[];ix={k:i for i,k in enumerate(BN)}
    for i,n in enumerate(D.N):
        if 'mesh' in n and 'skin' in n:
            sj=D.j['skins'][n['skin']]['joints']
            for q in D.prims(i):
                W=np.zeros((len(q['p']),16));w=q['w']/np.maximum(q['w'].sum(1,keepdims=True),1e-9)
                for k in range(q['j'].shape[1]):
                    r=[g[a] for a in sj];a=np.array([ix['ch' if x=='neck' else x] for x in r]);z=np.array([x=='neck' for x in r])[q['j'][:,k]];np.add.at(W,(np.arange(len(W)),a[q['j'][:,k]]),w[:,k]*(1-.5*z));W[:,3]+=w[:,k]*.5*z
                dp.append(q['p']@M.T);dw.append(W)
    dp=np.concatenate(dp);dw=np.concatenate(dw);B={k:M@v for k,v in pos.items()};lo,hi=dp.min(0),dp.max(0);s=1/(hi[1]-lo[1]);c=np.array([(B['th0'][0]+B['th1'][0])/2,lo[1],(B['th0'][2])]);dp=(dp-c)*s;B={k:(v-c)*s for k,v in B.items()}
    G=Glb(path);parts=[]
    for i,n in enumerate(G.N):
        if 'mesh' in n:
            m=G.W[i];Nn=np.linalg.inv(m[:3,:3]).T
            for q in G.prims(i):
                q['p']=q['p']@m[:3,:3].T+m[:3,3];q['n']=q['n']@Nn.T;q['n']/=np.linalg.norm(q['n'],axis=1,keepdims=True)+1e-9;q['nm']=G.j['materials'][q['mat']]['name'];parts.append(q)
    A=np.concatenate([q['p'] for q in parts]);s=np.ptp(A,axis=0);assert s[1]>=s[2],s
    h=A[:,1].max()-A[:,1].min();top=A[A[:,1]>A[:,1].min()+.9*h];ft=A[A[:,1]<A[:,1].min()+.04*h];hd=A[(A[:,1]>A[:,1].min()+.93*h)]
    c=np.array([(A[:,0].min()+A[:,0].max())/2,A[:,1].min(),np.median(A[:,2])]);A=(A-c)/h
    # розмах рук
    sp=np.ptp(A[:,0])/np.ptp(dp[:,0]);sx=abs(B['ua0'][0]);
    # висота рук: середина кистей
    def hand(X):t=X[X[:,0]>X[:,0].max()*.9];return t.mean(0)
    hy=hand(dp)-hand(A)
    def tod(X):
        Y=X.copy();a=np.maximum(abs(X[:,0])-sx,0);k=(np.ptp(dp[:,0])/2-sx)/max(np.ptp(A[:,0])/2-sx,1e-6);Y[:,0]=np.sign(X[:,0])*(np.minimum(abs(X[:,0]),sx)+a*k);f=np.clip(a/(np.ptp(A[:,0])/2-sx),0,1);Y[:,1]+=f*hy[1];Y[:,2]+=(X[:,1]*0)+f*hy[2]+(1-f)*(np.median(dp[:,2])-0);return Y
    def back(v):
        x=abs(v[0]);k=max(np.ptp(A[:,0])/2-sx,1e-6)/(np.ptp(dp[:,0])/2-sx);a=max(x-sx,0)*k;f=np.clip(a/(np.ptp(A[:,0])/2-sx),0,1);return np.array([np.sign(v[0])*(min(x,sx)+a),v[1]-f*hy[1],v[2]-f*hy[2]-(1-f)*np.median(dp[:,2])])
    t=cKDTree(dp);B2={k:back(v) for k,v in B.items()}
    for q in parts:
        q['p']=(q['p']-c)/h;d,i=t.query(tod(q['p']),k=8);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);q['W']=(dw[i]*w[...,None]).sum(1)
    return G,parts,B2
def go(k):
    f,H,skip,dn,vs=P[k];tx=1024 if k in('nathan','leather','sophia','grey') else 768
    N,F,im,al,info=None,None,None,None,None
    if dn:J_,N,F,im,al,info=via(f'{SRC}/{f}.glb',dn,H,tx)
    else:J_,N,F,im,al,info=person(f'{SRC}/{f}.glb',H,tx,9000 if tx==1024 else 7000,1200,skip)
    r=write(f'{OUT}/p_{k}.bin',dict(j={a:[round(float(x),4) for x in v] for a,v in J_.items()},al=int(al),v=len(vs)+1),dict(m=N,lo=F));sv(im,f'{OUT}/p_{k}0.webp',al)
    for i,v in enumerate(vs):sv(tint(im,N,v),f'{OUT}/p_{k}{i+1}.webp',al)
    json.dump(json.load(open(f'{SRC}/{f}.json')),open(f'{OUT}/p_{k}.cr.json','w'),ensure_ascii=False);print(k,r,info,'al' if al else '',{a:v.round(2).tolist() for a,v in J_.items() if a in('hips','head','ua0','ha0','sh0')},flush=True)
def sv(im,p,al):(im if al else im.convert('RGB')).save(p,quality=82,method=6)
def tint(im,m,v):
    S=im.size[0];lab=Image.new('L',(S,S),0);D=ImageDraw.Draw(lab);W=np.zeros((len(m['p']),16));np.add.at(W,(np.repeat(np.arange(len(W)),4),m['j'].reshape(-1)),m['w'].reshape(-1));top=W[:,[1,2,4,5,7,8]].sum(1);bot=W[:,[0,10,11,13,14]].sum(1);T=m['i'];a,b=top[T].mean(1),bot[T].mean(1);y=m['p'][T][:,:,1].mean(1)
    for t,x,z in zip(m['uv'][T],a,b):D.polygon([tuple(q*S) for q in t],fill=100 if x>.5 else 200 if z>.5 else 0,outline=100 if x>.5 else 200 if z>.5 else 0)
    L=np.asarray(lab);A=np.asarray(im).astype(float);o=A.copy();c=A[...,:3]/255;mx,mn=c.max(-1),c.min(-1);s=(mx-mn)/(mx+1e-6);r,g_,b_=c[...,0],c[...,1],c[...,2];hue=np.where(mx==r,(g_-b_)/(mx-mn+1e-6),9);skin=(hue>.12)&(hue<.85)&(s>.22)&(s<.72)&(mx>.2);sk=np.asarray(Image.fromarray((skin*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.5))).astype(float)/255
    lum=c@[.3,.59,.11]
    for key,l in(('top',100),('bot',200)):
        if key not in v:continue
        z=(L==l);
        if not z.any():continue
        w=z*(1-sk);ref=np.percentile(lum[(z)&(sk<.3)],75) if ((z)&(sk<.3)).any() else 1;n=np.clip(lum/ref,0,1.35)[...,None]**.9*np.array(v[key]);o[...,:3]=o[...,:3]*(1-w[...,None])+np.clip(n,0,255)*w[...,None]
    return Image.fromarray(np.clip(o,0,255).astype(np.uint8),im.mode)
def via(path,dn,H,tex):
    G,parts,B=donor(path,dn);d=canon(B);J2=fk(B,d);R=np.stack([d[k] for k in BN]);T=np.stack([J2[k]-d[k]@B[k] for k in BN])
    # підставити як готову особу
    L=[]
    for q in parts:
        W=q['W'];p=np.einsum('nk,kab,nb->na',W,R,q['p'])+W@T;n=np.einsum('nk,kab,nb->na',W,R,q['n']);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);L.append(dict(p=p,n=n,uv=q['uv'],i=q['i'],j=o,w=w/w.sum(1,keepdims=True),mat=q['mat']))
    return finish(G,L,J2,H,tex,7000,1200,None)
finish=people.finish
def moves():
    M={}
    for k,f,a in(('walk','143a2b1e',0),('idle','dc448c3b',0),('dance','e65e0fef',0),('run','31ea9ee9',3),('stand','31ea9ee9',0)):
        q,h,d=motion(f'{SRC}/{f}.glb',a,24 if k in('walk','run') else 48);M[k]=dict(d=round(float(d),3),n=len(q),q=np.round(q*32767).astype(int).reshape(-1).tolist(),h=[round(float(x),4) for x in h])
    # цикли: у «walk» може бути кілька кроків — рахуємо періоди за стегном
    json.dump(M,open(f'{OUT}/moves.json','w'),separators=(',',':'));print({k:(v['d'],v['n']) for k,v in M.items()})
if __name__=='__main__':
    if sys.argv[3:4]==['moves']:moves();sys.exit()
    for k in sys.argv[3:] or P:
        try:go(k)
        except Exception as e:import traceback;print(k,'ERR',repr(e)[:300],traceback.format_exc().splitlines()[-4:-1])
