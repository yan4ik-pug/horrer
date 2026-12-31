"""Збирає людину: python3 person.py <тека> <ім'я>... Усе створено тут, без чужих моделей."""
import body as BD;from body import *;from bust import *;from PIL import ImageDraw
from mathutils.bvhtree import BVHTree as BV
lin=lambda c:np.where(np.asarray(c,float)<=.04045,np.asarray(c,float)/12.92,((np.asarray(c,float)+.055)/1.055)**2.4)
def ao(P,N,L,n=22,R=.35,k=.9):
    bv=BV.FromPolygons(np.concatenate([a for a,_ in L]).tolist(),np.concatenate([b+sum(len(q[0]) for q in L[:i]) for i,(_,b) in enumerate(L)]).tolist());r=np.random.default_rng(4);D=r.normal(size=(n,3));D/=np.linalg.norm(D,axis=1)[:,None];o=np.ones(len(P))
    for i in range(len(P)):
        p=Vector(P[i]+N[i]*.004);h=w=0
        for d in D:
            c=float(d@N[i]);d=d if c>0 else -d;c=abs(c)*(1+.6*d[1]);w+=c;q=bv.ray_cast(p,Vector(d),R)
            if q[0] is not None:h+=c*(1-q[3]/R)
        o[i]=1-k*h/w
    return o
def split(m,cut):
    """розрізати трикутники, що переходять через шов u"""
    uv=m['uv'];T=uv[m['i']][:,:,0];bad=(T.max(1)-T.min(1))>.5;P,I=m['p'],m['i'].copy();n=len(P);J=I[bad];lo=uv[J][:,:,0]<.5;a=J[lo];new=np.arange(len(a))+n;J=J.copy();J[lo]=new;I[bad]=J;r={k:np.concatenate([v,v[a]]) for k,v in m.items() if k!='i'};r['uv'][n:,0]+=1;r['i']=I;return r
def cyl(m,cx,y0,y1,ph=0):
    P=m['p'];m['uv']=np.stack([(np.arctan2(P[:,0]-cx,P[:,2]+.004)/(2*np.pi)+.5+ph)%1,(y1-P[:,1])/(y1-y0)],1);return split(m,0)
def cloth_tex(S,kind,col,seed=0):
    r=np.random.default_rng(seed);v,u=np.mgrid[0:S,0:S]/S;c=np.ones((S,S,3))*np.array(col,float);n=tnoise((S,S),30,r);f=tnoise((S,S),.7,r)
    if kind=='denim':
        fade=.55*G(u-.5,.10)*G(v-.36,.22)+.30*G(u-.5,.09)*G(v-.62,.08)+.05*n;c=c+(np.array([150,172,196])-c)*np.clip(fade,0,.6)[...,None];tw=np.sin((u+v)*S*1.9)*.05;c*=(1+tw+.07*f+.05*n)[...,None];st=np.array([176,128,70])
        for x in(.02,.965):c*=(1-.35*G(u-x,.0035))[...,None];c=np.where(((np.abs(u-x-.012)<.0016)&(v*S%6<4))[...,None],st*.8,c)
        c=np.where(((np.abs(v-.982)<.0016))[...,None],st*.7,c)
    else:c*=(1+.035*f+.03*n+.018*np.sin(u*S*2.1))[...,None]
    if kind=='tee':c*=(1-.16*G(v-.977,.0022))[...,None]
    if kind=='stripe':c=np.where((v*22%1<.32)[...,None],np.array([34,44,70.])*(1+.04*f)[...,None],c)
    return np.clip(c,0,255)
def sim(O,f):
    '''симуляція повільна, тож тримаємо готове у кеші, доки не зміниться body.py'''
    import pickle,hashlib;h=hashlib.md5(open(H_+'/body.py','rb').read()).hexdigest()[:8];p=f'{O}/sim{f}_{h}.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    BD.clean();B=body(f);J=trousers(f,B);r=(B,J,tshirt(f,[B,J]));pickle.dump(r,open(p,'wb'));return r
def make(O,name,f,face,tone,hs,hc,ir,top,topc,bot,botc,S=1024,**kw):
    F=Face(f=f,seed=len(name)*7+f,**face);B,J,T=sim(O,f);H,A0,N0=build(F,tone,hs,hc,ir,S=S,**kw)
    A=Image.new('RGBA',(2*S,2*S),(128,128,128,255));A.paste(A0,(0,0));Nm=Image.new('RGB',(2*S,2*S),(128,128,255));Nm.paste(N0,(0,0));H['uv']=H['uv']*[1,.5]
    q=S//2;Tt=cloth_tex(S,top,topc,1);Jt=cloth_tex(S,bot,botc,2);A.paste(Image.fromarray(Tt.astype('uint8')),(0,S));A.paste(Image.fromarray(Jt.astype('uint8')),(S,S))
    r=np.random.default_rng(3);sk=np.ones((q//2,q//2,3))*np.array(SKINS.get(tone,tone))*(1+.03*tnoise((q//2,q//2),8,r)+.02*tnoise((q//2,q//2),1,r))[...,None];A.paste(Image.fromarray(np.clip(sk,0,255).astype('uint8')),(S+q,q));A.paste((255,255,255,255),(S+q+q//2,q,S+q+q//2+64,q+64))
    A.paste(A0.crop((S+q//2*0,q,S+256,q+256)),(S,q))
    tp=dict(p=T[0],i=tri(T[1]));jn=dict(p=J[0],i=tri(J[1]));P=B[0];bi=tri(B[1]);c=P[bi].mean(1);t=np.max([(c-np.array(arm(s,0)))@np.array([s*dx,dy,0]) for s in(1,-1)],0);keep=((np.abs(c[:,0])>.19)&(t>.12)&(c[:,1]>.6))|((c[:,1]>1.40)&(np.hypot(c[:,0]/.12,c[:,2]/.13)<1)&(c[:,1]<1.535))|(c[:,1]<.11);bd=pack.used(dict(p=P,i=bi[keep]));sh=Mdl();boots(sh);SP=np.array(sh.v);SI=[];SC=[]
    for fc,m_ in zip(sh.f,sh.m):
        for k in range(1,len(fc)-1):SI.append((fc[0],fc[k],fc[k+1]));SC.append(sh.pal[m_][0] if sh.pal[m_]!=SH else (.16,.17,.19))
    SI=np.array(SI);sm=dict(p=SP[SI.ravel()],i=np.arange(len(SI)*3).reshape(-1,3),c=np.repeat(np.array(SC),3,0))
    W=[(tp['p'],tp['i']),(jn['p'],jn['i']),(P,bi),(H['p'],H['i'][:16896])];L=[]
    for m,k in((tp,1),(jn,1),(bd,.8),(sm,.8)):pack.normals(m);a=ao(m['p'],m['n'],W if m is not bd else W[:2]+W[3:],k=k);m['c']=lin(m['c'] if 'c' in m else np.ones((len(a),3)))*(a**1.25)[:,None]
    tp=cyl(tp,0,.86,1.60);l=[]
    tp['uv']=np.clip(tp['uv'],0,1.12)*[.5/1.12,.5]+[0,.5]
    # штанини окремо: внутрішній шов між ногами
    X=jn['p'][jn['i']].mean(1)[:,0]
    for s in(1,-1):
        g=pack.used(dict(jn,i=jn['i'][X*s>=0]));g=cyl(g,s*.088,.03,1.03,-.25*s);g['uv']=np.clip(g['uv'],0,1.12)*[.5/1.12,.5]+[.5,.5];l.append(g)
    bd['uv']=np.stack([.75+.125*(.5+bd['p'][:,2]*1.5).clip(.05,.95),.25+.125*(bd['p'][:,1]*2%1).clip(.05,.95)],1);sm['uv']=np.tile([(S+q+q//2+32)/(2*S),(q+32)/(2*S)],(len(sm['p']),1))
    Hn=len(H['p']);H['c']=np.ones((Hn,3));k=np.arange(Hn)<89*97;H['c'][k]=(ao(H['p'][k],H['n'][k],W[:1]+[(H['p'],H['i'][16896:])],R=.10,k=.6)**1.1)[:,None]
    M=pack.cat([{k:m[k] for k in('p','n','uv','c','i')} for m in[H,tp]+l+[bd,sm]]);print(name,pack.write(f'{O}/h_{name}.bin',{},dict(m=M)));A.save(f'{O}/h_{name}.png');Nm.save(f'{O}/h_{name}n.png')
W_=dict(m1=(0,dict(),'light','short',(52,34,24),(88,116,128),'tee',(212,210,204),'denim',(58,78,112),dict(beard=.45)),f1=(1,dict(lips=1.1),'tan','long',(58,34,22),(92,60,36),'stripe',(226,222,212),'denim',(44,58,86),dict(makeup=0)),m2=(0,dict(nosew=1.25,lips=1.3,jaw=1.04),'dark','crop',(18,14,13),(48,30,20),'tee',(116,34,36),'cotton',(150,132,104),dict(beard=.25)))
if __name__=='__main__':
    for n in sys.argv[2:]:w=W_[n];make(sys.argv[1],n,*w[:-1],**w[-1])
