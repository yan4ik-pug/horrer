"""Збирає людину: python3 person.py <тека> <ім'я>... Усе створено тут, без чужих моделей."""
import base64,body as BD;from body import *;skin_=skin;from bust import *;from PIL import ImageDraw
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
def sim(O,f,sh=0):
    """симуляція повільна, тож тримаємо готове у кеші, доки не зміниться body.py"""
    import pickle,hashlib;h=hashlib.md5(open(H_+'/body.py','rb').read()).hexdigest()[:8];p=f'{O}/sim{f}{sh}_{h}.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    BD.clean();B=body(f);J=trousers(f,B,lo=.53 if sh else .045,ease=.018 if sh else .012);r=(B,J,tshirt(f,[B,J]));pickle.dump(r,open(p,'wb'));return r
def weights(P,only=None):
    w=skin_(np.asarray(P,float));n=len(P);j=np.frombuffer(base64.b64decode(w['si']),'u1').reshape(n,4).copy();q=np.frombuffer(base64.b64decode(w['sw']),'u1').reshape(n,4)/255.
    if only is not None:j[only]=0;j[only,0]=2;q=q.copy();q[only]=[1,0,0,0]
    return j,q/q.sum(1)[:,None]
def deco(im,S,kind,name):
    """малюнок на сорочці: ґудзики, комір, значок; u=.5 — середина грудей"""
    d=ImageDraw.Draw(im);X=lambda x:x/1.12*S;Y=lambda y:(1.60-y)/.74/1.12*S
    if kind=='cop':
        d.line([(X(.5),Y(1.44)),(X(.5),Y(.87))],fill=(16,20,32),width=2)
        for i in range(7):d.ellipse([X(.5)-2,Y(1.42-i*.08)-2,X(.5)+2,Y(1.42-i*.08)+2],fill=(150,146,130))
        for s in(-1,1):x=X(.5+s*.085);d.rectangle([x-S*.038,Y(1.33),x+S*.038,Y(1.22)],outline=(18,23,38),width=2);d.line([(x-S*.038,Y(1.30)),(x+S*.038,Y(1.30))],fill=(18,23,38),width=2)
        x,y=X(.585),Y(1.365);r=S*.020;d.polygon([(x+r*(1 if k%2 else .6)*np.sin(k*np.pi/7),y-r*(1 if k%2 else .6)*np.cos(k*np.pi/7)) for k in range(14)],fill=(206,172,84),outline=(120,92,36))
        from PIL import ImageFont;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(S*.042)) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else None
        if f:
            t=Image.new('L',(int(S*.32),int(S*.07)),0);q=ImageDraw.Draw(t);q.text((t.width/2,t.height/2),'ПОЛІЦІЯ',fill=255,font=f,anchor='mm')
            im.paste((226,228,226),(int(X(1.0)-t.width/2),int(Y(1.36))),t);im.paste((226,228,226),(int(X(0)-t.width/2),int(Y(1.36))),t)
    return im
def make(O,name,f,sh,face,tone,hs,hc,ir,top,topc,bot,botc,S=768,**kw):
    F=Face(f=f,**{'seed':sum(map(ord,name))%97,**face});B,J,T=sim(O,f,sh);H,A0,_=build(F,tone,hs,hc,ir,S=1024,**kw);A0=A0.resize((2*S,S),Image.LANCZOS);q_=np.asarray(A0).copy();q_[:,:S,:3]=(q_[:,:S,:3]*.86).astype('uint8');A0=Image.fromarray(q_)
    A=Image.new('RGBA',(2*S,2*S),(128,128,128,255));A.paste(A0,(0,0));H['uv']=H['uv']*[1,.5];q=S//2
    A.paste(deco(Image.fromarray(cloth_tex(S,'tee' if top=='cop' else top,topc,1).astype('uint8')),S,top,name),(0,S));A.paste(Image.fromarray(cloth_tex(S,bot,botc,2).astype('uint8')),(S,S))
    r=np.random.default_rng(3);sk=np.ones((q//2,q//2,3))*np.array(SKINS.get(tone,tone))*.86*(1+.03*tnoise((q//2,q//2),8,r)+.02*tnoise((q//2,q//2),1,r))[...,None];A.paste(Image.fromarray(np.clip(sk,0,255).astype('uint8')),(S+q,q));A.paste((255,255,255,255),(S+q+q//2,q,S+q+q//2+64,q+64))
    tp=dict(p=T[0],i=tri(T[1]));jn=dict(p=J[0],i=tri(J[1]));P=B[0].copy();bi=tri(B[1]);rb=np.hypot(P[:,0],P[:,2]);tb=np.arctan2(P[:,0],P[:,2]);Rh=F.base(tb,np.clip(P[:,1],1.486,1.56));kn=ss(1.470,1.506,P[:,1])*(np.abs(P[:,0])<.16)*(1-ss(.085,.120,rb));q_=np.minimum(rb,rb*(1-kn)+(Rh-.0022)*kn)/np.maximum(rb,1e-6);P[:,0]*=q_;P[:,2]*=q_;c=P[bi].mean(1);t=np.max([(c-np.array(arm(s,0)))@np.array([s*dx,dy,0]) for s in(1,-1)],0);keep=((np.abs(c[:,0])>.19)&(t>.12)&(c[:,1]>.6))|((c[:,1]>1.36)&(np.hypot(c[:,0]/.125,c[:,2]/.14)<1)&(c[:,1]<1.56))|(c[:,1]<(.60 if sh else .11))&(np.abs(c[:,0])<.22);bd=pack.used(dict(p=P,i=bi[keep&~((np.abs(c[:,0])>.19)&(t>.530)&(c[:,1]>.6))]));HD=[hand(s,f) for s in(1,-1)];hd=pack.cat([dict(p=np.array(h.v),i=tri(h.f)) for h in HD]);SH_=Mdl();boots(SH_);SP=np.array(SH_.v);SI=[];SC=[];shc=(.86,.86,.84) if sh or f else (.10,.10,.11)
    for fc,m_ in zip(SH_.f,SH_.m):
        for k in range(1,len(fc)-1):SI.append((fc[0],fc[k],fc[k+1]));SC.append((.9,.9,.87) if SH_.pal[m_]!=SH else shc)
    SI=np.array(SI);sm=dict(p=SP[SI.ravel()],i=np.arange(len(SI)*3).reshape(-1,3),c=np.repeat(np.array(SC),3,0));nf=16896
    W=[(tp['p'],tp['i']),(jn['p'],jn['i']),(P,bi),(H['p'],H['i'][:nf])]
    # спершу спрощуємо, потім рахуємо затінення — так швидше
    def lod(m,n,err=.02):
        if 'n' not in m:pack.normals(m)
        return pack.simp(m,n,err)
    tp=cyl(tp,0,.86,1.60);tp['uv']=np.clip(tp['uv'],0,1.12)*[.5/1.12,.5/1.12]+[0,.5];X=jn['p'][jn['i']].mean(1)[:,0];l=[]
    for s in(1,-1):g=pack.used(dict(jn,i=jn['i'][X*s>=0]));g=cyl(g,s*.088,.03,1.03,-.25*s);g['uv']=np.clip(g['uv'],0,1.12)*[.5/1.12,.5/1.12]+[.5,.5];l.append(g)
    for q_ in(bd,hd):q_['uv']=np.stack([.75+.125*(.5+q_['p'][:,2]*1.5+q_['p'][:,0]*.4).clip(.05,.95),.25+.125*(q_['p'][:,1]/1.6).clip(.05,.95)],1)
    tk=np.max([(hd['p']-np.array(arm(s,0)))@np.array([s*dx,dy,0]) for s in(1,-1)],0);rd=ss(.59,.64,tk)[:,None];hd['c']=1-rd*np.array([0,.09,.10]);bd['c']=np.ones((len(bd['p']),3))
    sm['uv']=np.tile([(S+q+q//2+32)/(2*S),(q+32)/(2*S)],(len(sm['p']),1))
    eye=np.arange(len(H['i']));face_=pack.used(dict(H,i=H['i'][:nf]));ne=nf+2*2*16*7;ey=pack.used(dict(H,i=H['i'][nf:ne]));rest=H['i'][ne:];nr=2*11*30*2;er=pack.used(dict(H,i=rest[:nr]));hr=pack.used(dict(H,i=rest[nr:])) if hs else None
    out={}
    for key,N in(('m',(9500,400,900,None,2600,1100,2900,900)),('lo',(1100,120,90,1700,420,180,240,160))):
        L=[];kinds=[face_,ey,er,hr,tp]+l+[bd,sm];N=N[:5]+(N[5],N[5])+N[6:]
        for i,(m,n) in enumerate(zip(kinds,N)):
            if m is None:continue
            m={k:v for k,v in m.items()}
            if i==8 and key=='lo':pass
            col=m.pop('c',None)
            if i==8:m['c']=col;pack.normals(m)
            if i==7:m['c']=col;h_=dict(hd);m=pack.cat([{k:q[k] for k in('p','n','uv','c','i')} for q in(lod(m,n if key=='m' else 120,.02 if key=='m' else .2),lod(h_,4200 if key=='m' else 130,.02 if key=='m' else .2))])
            else:m=lod(m,n,.02 if key=='m' else .2) if n else m
            if key=='lo' and i==3:m=pack.used(dict(m,i=m['i']))
            occ=W[:1] if i<4 else W
            a=ao(m['p'],m['n'],occ,k=.55 if i<4 else 1 if i<7 else .75,n=16);c0=np.array(m['c'] if 'c' in m else np.ones((len(a),3)))
            m['c']=c0*(a**.62)[:,None];m['j'],m['w']=weights(m['p'],None if i>3 else (np.ones(len(a),bool) if i else m['p'][:,1]>1.56));L.append({k:m[k] for k in('p','n','uv','c','j','w','i')})
        out[key]=pack.cat(L)
    print(name,pack.write(f'{O}/h_{name}.bin',dict(f=f),out),flush=True);A.save(f'{O}/h_{name}.webp',quality=86,method=5)
G_=(224,222,216);JN=(92,112,146)
W_=dict(mara=(1,1,dict(lips=1.05,cheek=1.05),'tan','pony',(74,36,25),(84,104,70),'tee',G_,'denim',JN,{}),
 leo=(0,0,dict(jaw=1.03),'light','short',(52,34,24),(88,116,128),'tee',G_,'denim',JN,dict(beard=.5)),
 cop=(0,0,dict(jaw=1.05),'fair','crop',(58,40,28),(80,96,104),'cop',(46,56,84),'cotton',(38,44,62),dict(beard=.12)),
 cop2=(1,0,{},'brown','bun',(24,17,14),(60,38,24),'cop',(46,56,84),'cotton',(38,44,62),{}),
 thug=(0,0,dict(nose=1.08,jaw=1.06,fat=.3),'olive','crop',(20,16,14),(58,38,24),'tee',(60,60,64),'cotton',(62,62,68),dict(beard=.8)),
 m1=(0,1,dict(nosew=1.25,lips=1.3,jaw=1.04),'dark','crop',(18,14,13),(48,30,20),'tee',G_,'cotton',(196,186,164),dict(beard=.25)),
 m2=(0,0,dict(age=.95,fat=.5,long=.95),'fair','slick',(138,134,128),(104,124,136),'tee',G_,'cotton',(196,186,164),dict(beard=.35)),
 m3=(0,1,dict(nose=.95,wide=1.0),'tan','curly',(38,26,18),(76,52,32),'stripe',G_,'cotton',(196,186,164),{}),
 f1=(1,0,dict(lips=1.1),'light','long',(74,46,28),(92,60,36),'stripe',G_,'denim',JN,{}),
 f2=(1,1,dict(nose=.92,eyey=.001),'fair','bob',(142,104,64),(104,132,110),'tee',G_,'denim',JN,dict(fre=.5)),
 f3=(1,0,dict(lips=1.35,nosew=1.2),'dark','bun',(20,15,13),(52,32,20),'tee',G_,'cotton',(196,186,164),{}),
 f4=(1,0,dict(age=.8,fat=.3),'olive','bob',(120,112,106),(70,58,40),'tee',G_,'cotton',(196,186,164),{}))
if __name__=='__main__':
    for n in sys.argv[2:]:
        if n.startswith('sim'):sim(sys.argv[1],int(n[3]),int(n[4]));continue
        w=W_[n];make(sys.argv[1],n,*w[:-1],**w[-1])
