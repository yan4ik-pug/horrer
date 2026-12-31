"""Люди: різні скелети -> один скелет гри (16 кісток), однакова поза, текстура 1024/768, рухи з motion capture."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from glb import *;from pack import *
import re
from scipy.spatial.transform import Rotation as Ro
BN=['hips','torso','ch','head','ua0','fa0','ha0','ua1','fa1','ha1','th0','sh0','ft0','th1','sh1','ft1']
PA=dict(hips=None,torso='hips',ch='torso',head='ch',ua0='ch',fa0='ua0',ha0='fa0',ua1='ch',fa1='ua1',ha1='fa1',th0='hips',sh0='th0',ft0='sh0',th1='hips',sh1='th1',ft1='sh1')
AN=.62
def role(n):
    """назва кістки -> (роль, бік)"""
    n=n.split(':')[-1];n=re.sub(r'^rp_\w+?_\d+_(\w+?ing|rigged|posed)_','',n,flags=re.I);s=n.lower()
    L=bool(re.match('left|l_|l[A-Z]',n) or re.search(r'(_l_|_l$|\.l|_l\d|left)',s));R=bool(re.search(r'(_r_|_r$|\.r|_r\d|right)',s) or re.match('r_',s));sd=0 if L else 1 if R else None
    for p,r in((r'eye|jaw|mouth|brow|lid|tongue|teeth|hair|_end|thumb|index|middle|ring|pinky|finger|twist|share|breast|toe|ball|pole|ik',None),(r'(upleg|upperleg|thigh|hip_?joint)','th'),(r'(lowerleg|calf|shin|knee|(left|right)leg)','sh'),(r'(foot|ankle)','ft'),(r'(forearm|lowerarm|elbow)','fa'),(r'hand|wrist','ha'),(r'(clavicle|collar|shoulder)','cl'),(r'(upperarm|(left|right)arm)','ua'),(r'(hips?|pelvis)','hips'),(r'spine_?0?3|spine_?0?2|chest|spine2','ch'),(r'spine','torso'),(r'neck','neck'),(r'head','head')):
        if re.search(p,s):return (r,sd)
    return (None,None)
def rig(G,sk=0):
    J=[];
    for s in G.j['skins']:
        for a in s['joints']:
            if a not in J:J.append(a)
    ib={}
    for s in G.j['skins']:
        for a,m in zip(s['joints'],G.acc(s['inverseBindMatrices'])):ib.setdefault(a,np.array(m,float).reshape(4,4).T)
    bad={a for a,m in ib.items() if np.allclose(m,np.eye(4),atol=1e-4)}
    if 2<len(bad)<len(ib)-3: # кістки без ваг не мають прив'язки: беремо від нащадка чи предка
        def kid(i):
            for c in G.N[i].get('children',[]):
                if c in ib and c not in bad:return c
            for c in G.N[i].get('children',[]):
                r=kid(c)
                if r is not None:return r
        for a in bad:
            c=kid(a)
            if c is None:
                c=G.par.get(a)
                while c is not None and (c not in ib or c in bad):c=G.par.get(c)
            if c is not None:ib[a]=np.linalg.inv(np.linalg.inv(ib[c])@np.linalg.inv(G.W[c])@G.W[a])
    g={};pt={}
    def f(i):
        if i in g:return g[i]
        r,s=role(G.N[i].get('name',''));p=G.par.get(i);q=f(p) if p is not None and p in ib else 'hips'
        if r is None or (r in('th','sh','ft','fa','ha','ua') and s is None):k=q
        elif r=='cl':k='ch'
        elif r=='neck':k='neck'
        elif r in('hips','torso','ch','head'):k=r
        else:k=r+str(s)
        # перший у ланцюзі визначає суглоб
        if r is not None and not(r=='cl'):pt.setdefault(k,i)
        g[i]=k;return k
    for i in J:f(i)
    return J,ib,g,pt
def frame(a,b):
    """найкоротший поворот a->b"""
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=np.dot(a,b);K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def canon(B):
    """B: положення суглобів у прив'язці (уже y вгору, обличчям +z). Повороти до пози гри."""
    d={};C=np.eye(3)
    for k in('hips','torso','ch','head','neck'):d[k]=C
    for s in(0,1):
        x=1 if s==0 else -1;t=np.array([x*np.sin(AN),-np.cos(AN),0]);e=B.get(f'ha{s}');
        d[f'ua{s}']=frame(B[f'fa{s}']-B[f'ua{s}'],t);d[f'fa{s}']=frame(B[f'ha{s}']-B[f'fa{s}'],t);d[f'ha{s}']=d[f'fa{s}']
        d[f'th{s}']=frame(B[f'sh{s}']-B[f'th{s}'],np.array([0,-1.,0]));d[f'sh{s}']=frame(B[f'ft{s}']-B[f'sh{s}'],np.array([0,-1.,0]));d[f'ft{s}']=C
    return d
def fk(B,d):
    """нові положення суглобів"""
    P={'hips':B['hips'].copy()}
    for k in BN[1:]:p=PA[k];P[k]=P[p]+d[p]@(B[k]-B[p])
    return P
def basis(pos):
    """матриця, що ставить людину: y вгору, обличчям у +z (ліве плече +x)"""
    up=pos['head']-(pos['th0']+pos['th1'])/2;up/=np.linalg.norm(up);a=np.eye(3)[np.argmax(abs(up))]*np.sign(up[np.argmax(abs(up))]);l=pos['th0']-pos['th1'];l=l-a*np.dot(l,a);q=np.argmax(abs(l));l=np.eye(3)[q]*np.sign(l[q]);return np.stack([l,a,np.cross(l,a)])
def bindpos(G):
    J,ib,g,pt=rig(G);pos={k:np.linalg.inv(ib[i])[:3,3] for k,i in pt.items()};
    if 'ch' not in pos:pos['ch']=pos['torso']*.5+pos['neck' if 'neck' in pos else 'head']*.5
    if 'torso' not in pos:pos['torso']=pos['hips']*.6+pos['ch']*.4
    return J,ib,g,pt,pos
def person(path,H=1.76,tex=1024,near=9000,far=1300,skip=None,recolor=None,only=None,fix=None):
    G=Glb(path);J,ib,g,pt,pos=bindpos(G);miss=[k for k in BN if k not in pos]
    if miss:raise Exception('нема '+str(miss)+str([G.N[i].get('name') for i in J][:70]))
    M=basis(pos);B={k:M@v for k,v in pos.items()};d=canon(B);P=fk(B,d);nk=B.get('neck')
    T={k:(d[k],P[k]-d[k]@B[k]) for k in BN};T['neck']=T['ch'];ix={k:i for i,k in enumerate(BN)}
    L=[];ims=[];jset={}
    for i,n in enumerate(G.N):
        if 'mesh' not in n or 'skin' not in n:continue
        sj=G.j['skins'][n['skin']]['joints'];sib=G.acc(G.j['skins'][n['skin']]['inverseBindMatrices'])
        for q in G.prims(i):
            mt=G.j['materials'][q['mat']];nm=mt['name'];tag=nm+'|'+n.get('name','')
            if skip and re.search(skip,tag,re.I):continue
            # до спільної прив'язки: якщо обернені матриці скінів різні
            p=q['p'];gi=np.array([ix['ch' if g[a]=='neck' else g[a]] for a in sj]);isn=np.array([g[a]=='neck' for a in sj]);w=q['w'];w=w/np.maximum(w.sum(1,keepdims=True),1e-9);j=q['j'];W=np.zeros((len(p),len(BN)))
            for k in range(j.shape[1]):np.add.at(W,(np.arange(len(p)),gi[j[:,k]]),w[:,k]*(1-.5*isn[j[:,k]]));np.add.at(W,(np.arange(len(p)),np.full(len(p),ix['head'])),w[:,k]*.5*isn[j[:,k]])
            Rel=[np.linalg.inv(ib[a])@np.array(m,float).reshape(4,4).T for a,m in zip(sj,sib)]
            if max(abs(r-np.eye(4)).max() for r in Rel)>1e-2:
                r=np.stack(Rel);ph=np.c_[p,np.ones(len(p))];p=sum(w[:,k:k+1]*np.einsum('nab,nb->na',r[j[:,k]],ph)[:,:3] for k in range(j.shape[1]))
                nn=sum(w[:,k:k+1]*np.einsum('nab,nb->na',r[j[:,k]][:,:3,:3],q['n']) for k in range(j.shape[1]))
            else:nn=q['n']
            p=p@M.T;nn=nn@M.T;Rs=np.stack([T[k][0] for k in BN]);Ts=np.stack([T[k][1] for k in BN]);p2=np.einsum('nk,kab,nb->na',W,Rs,p)+W@Ts;n2=np.einsum('nk,kab,nb->na',W,Rs,nn);n2/=np.linalg.norm(n2,axis=1,keepdims=True)+1e-9
            o=np.argsort(-W,1)[:,:4];ww=np.take_along_axis(W,o,1);ww/=ww.sum(1,keepdims=True)+1e-12;ii=q['i']
            if np.linalg.det(M)<0:ii=ii[:,::-1]
            L.append(dict(p=p2,n=n2,uv=q['uv'],j=o,w=ww,i=ii,mat=q['mat']))
    return finish(G,L,P,H,tex,near,far,recolor)
def finish(G,L,P,H,tex,near,far,recolor):
    A=np.concatenate([q['p'] for q in L]);y0,y1=A[:,1].min(),A[:,1].max();s=H/(y1-y0);cx=(P['th0']+P['th1'])/2;o=np.array([cx[0],y0,cx[2]])
    for q in L:q['p']=(q['p']-o)*s
    P={k:(v-o)*s for k,v in P.items()}
    # атлас матеріалів
    ms=sorted({q['mat'] for q in L},key=lambda m:-sum(np.linalg.norm(np.cross(*(q['p'][q['i']][:,1:]-q['p'][q['i']][:,:1]).transpose(1,0,2)),axis=1).sum() for q in L if q['mat']==m))
    im=Image.new('RGBA',(tex,tex),(127,127,127,255));n=len(ms);h=tex//2
    slots=[(0,0,tex,tex)] if n==1 else [(0,0,h,tex),(h,0,h,tex)] if n==2 else [(0,0,h,h),(h,0,h,h),(0,h,h,h),(h,h,h,h)] if n<=4 else [(0,0,h,h),(h,0,h,h),(0,h,h,h)]+[(h+(k%2)*h//2,h+(k//2)*h//2,h//2,h//2) for k in range(4)] if n<=7 else None
    if slots is None:slots=[(0,0,h,h),(h,0,h,h),(0,h,h,h)]+[(h+(k%4)*h//4,h+(k//4)*h//4,h//4,h//4) for k in range(16)]
    alpha=False
    for q in L:q['uv']=q['uv'].copy()
    for m,(x,y,w,hh) in zip(ms,slots):
        mt=G.j['materials'][m];pb=mt.get('pbrMetallicRoughness',{});ex=mt.get('extensions',{}).get('KHR_materials_pbrSpecularGlossiness',{});t=pb.get('baseColorTexture') or ex.get('diffuseTexture');f=pb.get('baseColorFactor') or ex.get('diffuseFactor') or [1]*4
        a=G.image(t['index']).convert('RGBA').resize((w,hh),Image.LANCZOS) if t else Image.new('RGBA',(w,hh),(255,)*4);a=np.asarray(a).astype(float)/255
        if min(f[:3])<.99:a=a*[*[ (x**(1/2.2)) for x in f[:3]],1]
        if recolor:a=recolor(mt['name'],a) if recolor(mt['name'],a) is not None else a
        if mt.get('alphaMode','OPAQUE')=='OPAQUE':a=a.copy();a[...,3]=1
        else:alpha=alpha or a[...,3].min()<.4
        im.paste(Image.fromarray((np.clip(a,0,1)*255).round().astype(np.uint8)),(x,y))
        for q in L:
            if q['mat']==m:
                u=q['uv'];tt=u[q['i']];fl=np.floor(tt.mean((1))+1e-6)
                if fl.any():
                    q.update({k:q[k][q['i']].reshape(-1,q[k].shape[1]) for k in('p','n','uv','j','w')});q['i']=np.arange(len(q['p'])).reshape(-1,3);q['uv']=(tt-fl[:,None]).reshape(-1,2)
                q['uv']=np.clip(q['uv'],0.003,.997)*[w/tex,hh/tex]+[x/tex,y/tex]
    for q in L:q.pop('mat')
    m=cat(L);N=simp(m,near,.01,.25,1.2);F=simp(m,far,.06,.05,.8)
    if len(F['i'])>far*1.6:F=simp(m,far,.12,.02,.4,1,8)
    return P,N,F,im,alpha,(len(m['i']),n)
def motion(path,k=0,n=32):
    """локальні повороти кісток гри з анімації; повертає [n][16][4], підйом таза"""
    G=Glb(path);J,ib,g,pt,pos=bindpos(G);Ws,dur=G.anim(k,np.arange(n)/n);out=[];hy=[]
    w0={k2:i for k2,i in pt.items()};M=basis(pos);B={a:M@v for a,v in pos.items()};C=canon(B)
    # світ кадру: вирівняти за віссю вгору й напрямком руху за середнім тазом
    R0={}
    head=np.mean([W[w0['head']][:3,3]-W[w0['hips']][:3,3] for W in Ws],0);side=np.mean([W[w0['th0']][:3,3]-W[w0['th1']][:3,3] for W in Ws],0);u=np.eye(3)[1] if abs(head[1])>.7*np.linalg.norm(head) else head/np.linalg.norm(head);l=side-u*np.dot(side,u);l/=np.linalg.norm(l);E=np.stack([l,u,np.cross(l,u)]);sc=np.linalg.norm(head)
    Q={k2:np.eye(3) for k2 in BN}
    for s in(0,1):
        for a in('ua','fa','ha'):Q[f'{a}{s}']=Ro.from_euler('z',(1 if s==0 else -1)*AN).as_matrix()
    for W in Ws:
        wr={}
        for b in BN:
            i=w0.get(b) if b in w0 else w0['torso' if b=='ch' else 'hips'];a=W[i][:3,:3]@ib[i][:3,:3];uu,_,vv=np.linalg.svd(a);D=E@(uu@vv)@M.T;wr[b]=D@C[b].T@Q[b]
        fr=[]
        for b in BN:p=PA[b];fr.append(mq(wr[p].T@wr[b] if p else wr[b]))
        out.append(fr);hy.append(float(np.dot(W[w0['hips']][:3,3],u)))
    out=np.array(out);hy=np.array(hy)
    for b in range(16):
        for t in range(1,n):
            if np.dot(out[t,b],out[t-1,b])<0:out[t,b]*=-1
    return out,(hy-hy.max())/sc,dur
