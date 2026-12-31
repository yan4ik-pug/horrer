# Люди: власні персонажі, зліплені воксельним ремешем, з вагами для скелета
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0]);from bl import *
SK,HR,TP,BT,SH=[((1,1,1),i) for i in(1,2,3,4,5)];DK=C(0x24272c)
AN=.62;SX,SY=.185,1.455;dx,dy=math.sin(AN),-math.cos(AN)
arm=lambda s,t,o=0:(s*(SX+dx*t),SY+dy*t,o)
BONES=[((0,.86,0),(0,1.0,0),.14),((0,1.06,0),(0,1.42,0),.13),((0,1.6,0),(0,1.76,0),.075)]
for s in(1,-1):BONES+=[(arm(s,.02),arm(s,.25),.05),(arm(s,.29),arm(s,.66),.042)]
for s in(1,-1):BONES+=[((s*.09,.84,0),(s*.09,.5,0),.08),((s*.09,.43,0),(s*.09,.05,.03),.06)]
def skin(P):
    D=[]
    for a,b,r in BONES:
        a,b=np.array(a),np.array(b);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);D.append(np.linalg.norm(P-a-t[:,None]*d,axis=1)/r)
    D=np.array(D).T
    for i,s in((3,1),(4,1),(5,-1),(6,-1),(7,1),(8,1),(9,-1),(10,-1)):D[P[:,0]*s<.0,i]+=9
    D[P[:,1]<1.52,2]+=6;D[P[:,1]>1.6,:2]+=3;D[P[:,1]>1.56,3:]+=6;w=1/(D+.05)**6;ix=np.argsort(-w,axis=1)[:,:4];q=np.take_along_axis(w,ix,1);q/=q.sum(1)[:,None];q=np.round(q*255);q[:,0]+=255-q.sum(1)
    return dict(si=b64(ix.astype('u1')),sw=b64(q.astype('u1')))
def torso(m,f,c,o=0,lo=.84,hi=1.62):
    T=[(.84,.10,.09,0),(.90,.155+.012*f,.115,-.005),(.96,.158+.018*f,.118+.008*f,-.01),(1.04,.142+.004*f,.10,-.002),(1.11,.136-.022*f,.09-.004*f,.004),(1.2,.146-.018*f,.10-.006*f,.004),(1.31,.166-.02*f,.112-.006*f,.004),(1.40,.172-.022*f,.108-.008*f,0),(1.46,.150-.018*f,.085,-.008),(1.505,.095,.066,-.012),(1.55,.058-.008*f,.058-.006*f,-.008),(1.62,.054-.008*f,.056-.006*f,.002)]
    m.tube([(0,y,z,a+o,b+o) for y,a,b,z in T if lo<=y<=hi],c,20)
    if hi>1.48:[m.tube([(s*.03,1.535,-.012,.04+o,.05+o),(s*.085,1.515,-.012,.045+o,.056+o),(s*.14,1.487,-.008,.052+o,.06+o),(s*.183,1.452,-.002,.056+o,.06+o),(s*.196,1.425,0,.045+o,.05+o)],c,12) for s in(1,-1)]
    if hi<1.4:pass
    elif f:[m.ball(s*.062,1.325,.07,.058+o,.055+o,.055+o,c) for s in(1,-1)]
    else:[m.ball(s*.07,1.36,.06,.075+o,.055+o,.045+o,c) for s in(1,-1)]
def arms(m,f,c,o=0,t0=-.02,t1=.52):
    k=1-.16*f;R=[(-.05,.05),(0,.062),(.07,.056),(.16,.049),(.25,.040),(.30,.042),(.36,.041),(.45,.032),(.52,.0255),(.56,.026)]
    for s in(1,-1):m.tube([(*arm(s,t),r*k+o,r*k*1.02+o) for t,r in R if t0-.04<=t<=t1],c,12)
def hands(m,f):
    k=1-.12*f
    for s in(1,-1):
        P=lambda t,u,z:(arm(s,t)[0]-s*u*dy*0+s*u*math.cos(AN),arm(s,t)[1]+u*math.sin(AN),z)
        m.tube([(*P(.53,0,0),.018*k,.026*k),(*P(.57,0,.002),.018*k,.036*k),(*P(.615,-.003,.004),.016*k,.04*k),(*P(.635,-.006,.004),.012*k,.038*k)],SK,12)
        for i,l in enumerate((.06,.072,.068,.052)):z=(.03-i*.0195)*k+.002;m.tube([(*P(.625,-.004,z),.0095*k),(*P(.625+l*.55,-.012,z),.0088*k),(*P(.625+l,-.028,z),.007*k)],SK,7)
        m.tube([(*P(.555,0,.026*k),.013*k),(*P(.59,-.008,.05*k),.0105*k),(*P(.62,-.02,.058*k),.008*k)],SK,7)
def legs(m,f,c,o=0,y0=.1,y1=.93,fl=0):
    R=[(.93,.082,.095,0),(.86,.09+.004*f,.10,-.004),(.76,.083,.09,0),(.62,.068,.075,.004),(.50,.053,.058,.006),(.44,.05,.056,.002),(.36,.053,.06,-.012),(.28,.05,.057,-.016),(.17,.036,.041,-.01),(.09,.032,.038,-.008),(.06,.032,.04,-.006)]
    for s in(1,-1):m.tube([(s*(.09 if y<.8 else .085),y,z,(a+o+fl*max(0,.9-y)),(b+o+fl*max(0,.9-y))) for y,a,b,z in R if y0<=y<=y1],c,14)
def head(f):
    m=Mdl();j=1-.12*f
    m.ball(0,1.735,-.012,.077,.092,.094,SK,16);m.ball(0,1.695,.024,.067,.088,.07,SK,18);m.ball(0,1.658,.026,.057*j,.05,.056,SK,16);m.ball(0,1.624,.058,.024+.006*(1-f),.018,.024,SK,12)
    m.tube([(0,1.712,.086,.008),(0,1.69,.1,.0095),(0,1.671,.112,.013),(0,1.664,.1,.012)],SK,8);[m.ball(s*.0115,1.665,.099,.0085,.007,.009,SK,8) for s in(1,-1)]
    [m.ball(s*.036,1.676,.058,.024,.02,.02,SK,10) for s in(1,-1)];m.tube([(-.05,1.722,.064,.008),(-.025,1.727,.083,.01),(0,1.722,.087,.008),(.025,1.727,.083,.01),(.05,1.722,.064,.008)],SK,7)
    m.tube([(-.022,1.6445,.078,.003),(-.01,1.648,.088,.0065),(0,1.6465,.0905,.006),(.01,1.648,.088,.0065),(.022,1.6445,.078,.003)],SK,7);m.tube([(-.02,1.6435,.078,.003),(0,1.6365,.087,.0075),(.02,1.6435,.078,.003)],SK,7)
    [m.tube([(s*.074,1.70,-.004,.007,.004),(s*.084,1.713,-.016,.013,.005),(s*.085,1.69,-.018,.015,.006),(s*.078,1.662,-.006,.007,.005)],SK,7) for s in(1,-1)];m.tube([(0,1.54,-.008,.054-.008*f,.056-.006*f),(0,1.6,-.004,.05-.008*f,.053-.006*f),(0,1.66,-.0,.048,.05)],SK,14)
    k=remesh(m,.004,6,None,SK);V=np.array(k.v)
    for s in(1,-1):d=np.linalg.norm((V-[s*.031,1.697,.082])/[1.25,.8,1.6],axis=1);V[:,2]-=.0135*np.exp(-(d/.0125)**2)
    k.v=[tuple(p) for p in V];t=k.obj();t.modifiers.new('t','TRIANGULATE');q=t.modifiers.new('d','DECIMATE');q.ratio=min(1,(3000 if HQ else 1500)/(2*len(k.f)));k=modded(t,k.pal);k.m=[0]*len(k.f)
    lip=C(0xffffff,1);LP=((.9,.68,.64) if f else (.93,.8,.77),1);BS=((1,.95,.93),1);pl=[k.pid(LP),k.pid(BS)]
    for i,fc in enumerate(k.f):
        c=np.mean([k.v[a] for a in fc],axis=0)
        if abs(c[0])<.02 and 1.6345<c[1]<1.6515-abs(c[0])*.15 and c[2]>.074:k.m[i]=pl[0]
        elif (abs(abs(c[0])-.041)<.016 and abs(c[1]-1.672)<.013 and c[2]>.055) or(abs(c[0])<.013 and abs(c[1]-1.668)<.008 and c[2]>.1):k.m[i]=pl[1]
    e=Mdl()
    for s in(1,-1):
        X,Y,Zz=s*.031,1.697,.0665;F=lambda r:Matrix.Rotation(PI/2,4,'X')@Matrix.Rotation(0,4,'Y');rot=Matrix.Rotation(s*.12,4,'Y')@Matrix.Rotation(PI/2,4,'X')
        e.ball(X,Y,Zz,.0142,.0132,.0135,C(0xf3efe8),12);e.lathe(X+s*.0014,Y,Zz+.0122,[(.0066,0),(.0055,.0016)],C(0x4a3826),12,rot);e.lathe(X+s*.0014,Y,Zz+.0133,[(.0032,0),(.0024,.0012)],C(0x0c0c0e),10,rot)
        e.tube([(X+(t*.0155),Y+.0082*(1-t*t)-.0005,Zz+.0142-abs(t)**2*.0065,.0022,.0026) for t in np.linspace(-1,1,7)],C(0x2a1a14),5) ;e.tube([(X+(t*.0155),Y+.0106*(1-t*t*.8)-.0002,Zz+.0128-abs(t)**2*.0065,.0036,.0045) for t in np.linspace(-1,1,7)],SK,6);e.tube([(X+(t*.0150),Y-.0078*(1-t*t),Zz+.0125-abs(t)**2*.006,.0024,.003) for t in np.linspace(-1,1,7)],SK,5)
        e.tube([(s*(.013+.034*t),1.7175+.0065*math.sin(t*2.6),.0935-.021*t*t,.0032-.0014*t+.0008*(1-f),.0026) for t in np.linspace(0,1,7)],HR,5)
    k.join(e);return k
def hair(st,f):
    m=Mdl()
    if st=='bald':return None
    n,q=(44,22) if HQ else (30,13);V=[];F=[];lo={'short':1.70,'long':1.64,'pony':1.70,'buzz':1.71,'bob':1.63,'curly':1.68}[st];tk={'short':.016,'long':.02,'pony':.011,'buzz':.004,'bob':.024,'curly':.03}[st]
    for j in range(q+1):
        a=PI*.72*j/q
        for i in range(n):
            b=2*PI*i/n;d=np.array([math.sin(a)*math.sin(b),math.cos(a),math.sin(a)*math.cos(b)]);p=np.array([0,1.735,-.012])+d*[.077,.092,.094];fr=max(0,math.cos(b));hl=1.768+.012*math.sin(b*2+.6) if st!='bob' else 1.758;side_=1.0 if abs(math.sin(b))>.75 else 0
            low=lo+(hl-lo)*min(1,max(0,(math.cos(b)-.12)/.35));t=tk+.0035*math.sin(b*17+a*5)*(st not in('buzz',))+.002*math.sin(b*31)
            if st in('short',):t+=.012*fr*math.cos(a)
            if st=='curly':t+=.009*math.sin(b*9)*math.sin(a*11)
            k=min(1,max(0,(p[1]-low)/.018));p=p+d*[1,1,1]*(t*k-.014*(1-k));V.append(tuple(p))
    for j in range(q):
        for i in range(n):F.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    m.raw(V,F,HR)
    if st in('long','bob'):
        L=1.46 if st=='long' else 1.6
        for i in range(17):
            b=PI*.42+(PI*1.16)*i/16;x,z=math.sin(b),math.cos(b);r=1+.04*math.sin(i*2.1);m.tube([(x*.082*r,1.755,-.012+z*.094*r,.016,.012),(x*.09*r,1.69,-.016+z*.104*r,.019,.014),(x*.087*r,(1.69+L)/2,-.024+z*.105*r,.019,.013),(x*.074*r,L+.02*math.sin(i*1.7),-.03+z*.1*r,.007,.006)],HR,6)
    if st=='pony':
        m.tube([(0,1.775,-.1,.02),(0,1.785,-.125,.016)],C(0xe9604a),8)
        for i in range(7):a=i*.9;o=.013;m.tube([(math.cos(a)*o,1.78+math.sin(a)*o,-.122,.014),(math.cos(a)*o*1.7,1.755+math.sin(a)*o,-.165,.018),(math.cos(a)*o*1.9,1.67,-.178+math.sin(a)*o,.017),(math.cos(a)*o*1.5,1.57+.01*(i%3),-.158+math.sin(a)*o,.012),(math.cos(a)*o*.5,1.505+.012*(i%3),-.142,.004)],HR,6)
    return m
def shoe(m,kind=0):
    for s in(1,-1):
        X=s*.092;U=remesh(Mdl().tube([(X,.05,-.085,.02,.02),(X,.062,-.06,.036,.045),(X,.066,-.01,.038,.05),(X,.052,.06,.042,.038),(X,.042,.12,.043,.028),(X,.036,.16,.032,.02),(X,.034,.178,.012,.01)],SH,14).tube([(X,.05,-.03,.036,.045),(X,.115 if kind<2 else .2,-.02,.041,.05)],SH,12),.0095,2,420,SH);m.join(U)
        m.tube([(X,.012,-.088,.018,.012),(X,.012,-.06,.039,.013),(X,.012,.04,.043,.013),(X,.012,.12,.045,.013),(X,.012,.168,.03,.012),(X,.013,.184,.01,.01)],C(0xf4f1ea) if kind==0 else DK,12)
        if kind==0:[m.box(X,.083-.012*k,.03+.02*k,.05,.006,.008,C(0xffffff),0,rx=.5) for k in range(4)]
def person(name,f,top,bot,hst,sk=0,cap=0,belt=0):
    body=Mdl();torso(body,f,SK);arms(body,f,SK);legs(body,f,SK,0,.0);hands(body,f);B=remesh(body,.0085,3,4200 if HQ else 2300,SK);cl=[]
    def cloth(fn,c,vox=.011,tr=900):
        q=Mdl();fn(q);cl.append(remesh(q,vox,3,tr,c));return cl[-1]
    def tq(m):
        lo=.93 if belt else .97;hi=1.47 if top=='tank' else 1.51;torso(m,f,TP,.013 if top!='jacket' else .024,lo,hi)
        if not belt:m.tube([(0,1.08,.002,.155+.004*f,.112),(0,1.0,-.004,.172+.012*f,.128),(0,.90 if top!='tank' else .93,-.006,.19+.016*f,.148)],TP,20)
        if top=='tank':[m.tube([(s*.085,1.41,.07,.03,.022),(s*.095,1.5,-.0,.026,.018),(s*.085,1.41,-.075,.03,.022)],TP,8) for s in(1,-1)]
        elif top=='tee' or top=='shirt':arms(m,f,TP,.013+.004*(top=='shirt'),-.02,.17)
        else:arms(m,f,TP,.017,-.02,.52);m.tube([(math.sin(a)*.085,1.515+.012*math.cos(a)*-1,-.005+math.cos(a)*.08,.022,.02) for a in np.linspace(0,2*PI,17)],TP,8,False)
        if top=='shirt':m.tube([(math.sin(a)*.075,1.515-.03*max(0,math.cos(a)),-.004+math.cos(a)*.075,.014,.018) for a in np.linspace(.35,2*PI-.35,15)],TP,7)
    def bq(m):
        o=.013;torso(m,f,BT,o,.84,.98);m.tube([(0,1.0,-.004,.152+.01*f,.112),(0,.93,-.006,.17+.012*f,.128)],BT,18)
        if bot=='skirt':m.tube([(0,.98,-.006,.165,.12),(0,.86,-.004,.19,.15),(0,.66,0,.205,.17),(0,.52,.004,.225,.19)],BT,22)
        else:legs(m,f,BT,o,.60 if bot=='shorts' else .1,.93,.02 if bot=='shorts' else .008)
    T=cloth(tq,TP);Bo=cloth(bq,BT,.012,1000);X=Mdl()
    for g,Q in((T,B),(Bo,B),(T,Bo)): # прибираємо те, що під одягом
        bv=BVHTree.FromPolygons(g.v,g.f);keep=[]
        for i,fc in enumerate(Q.f):
            ins=0
            for a in fc:
                p=Vector(Q.v[a]);h=bv.find_nearest(p)
                if h[0] is not None and (p-h[0]).dot(h[1])<(.007 if Q is B else -.004):ins+=1
            if ins<len(fc):keep.append(i)
        Q.f=[Q.f[i] for i in keep];Q.m=[0]*len(keep)
    if top=='shirt' and not belt:
        bv=BVHTree.FromPolygons(T.v,T.f)
        for k in range(6):h=bv.ray_cast(Vector((0,1.0+k*.085,1)),Vector((0,0,-1)));X.ball(0,h[0].y,h[0].z+.001,.006,.006,.003,C(0xf7f3ea),6) if h[0] else 0
        for i in range(26): # візерунок
            a=i*2.4;h=bv.ray_cast(Vector((math.sin(a)*2,.95+(i*.137)%.48,math.cos(a)*2)),Vector((-math.sin(a),0,-math.cos(a))))
            if h[0]:
                n=h[1];u=Vector((0,1,0)).cross(n).normalized();w=n.cross(u);P=[h[0]+n*.0015]+[h[0]+n*.0015+(u*math.cos(t)+w*math.sin(t))*.022*(1+.35*math.cos(5*t)) for t in np.linspace(0,2*PI,11)[:-1]];X.raw([p[:] for p in P],[(0,j+1,(j+1)%10+1) for j in range(10)],C([0xfff1d0,0xffd35c][i%2]))
    if belt:
        X.tube([(math.sin(a)*.184,.985,-.006+math.cos(a)*.136,.008,.022) for a in np.linspace(0,2*PI,29)],DK,6,False);X.box(0,.965,.132,.05,.04,.012,C(0xd0b060),.004);X.box(.18,.86,.0,.045,.14,.07,DK,.012);X.box(-.17,.92,.05,.045,.09,.05,DK,.01)
        bv=BVHTree.FromPolygons(T.v,T.f);h=bv.ray_cast(Vector((.07,1.36,1)),Vector((0,0,-1)));X.lathe(.07,1.36,h[0].z+.001,[(.022,0),(.018,.006)],C(0xe3c25a),7,Matrix.Rotation(PI/2,4,'X'))
    if cap:
        CP=C(0xffffff,3) if cap==1 else C(0x1d2c40);X.lathe(0,1.765,-.01,[(.1,0),(.102,.02),(.092,.055),(.06,.085),(.012,.097)],CP,18,sz=1.12)
        v=[];F=[]
        for i in range(11):a=-1.15+2.3*i/10;x,z=math.sin(a),math.cos(a);v+=[(x*.098,1.772,-.01+z*.108),(x*.108,1.762-.012*z,.0+z*.185),(x*.108,1.756-.012*z,.0+z*.185),(x*.098,1.764,-.01+z*.108)]
        for i in range(10):
            for a in range(4):b=(a+1)%4;F.append((i*4+a,i*4+4+a,i*4+4+b,i*4+b))
        X.raw(v,F,CP if cap==1 else DK)
    M=Mdl();M.join(B);[M.join(g) for g in cl];M.join(head(f));h=hair(hst,f)
    if h:M.join(h)
    shoe(M,sk);M.join(X);export(name,M,ang=100,ao=.5,extra=skin)
HQ=0
W=dict(mara=(1,'tank','shorts','pony'),w1=(1,'tee','skirt','long'),w2=(1,'shirt','pants','bob'),m1=(0,'shirt','shorts','short'),m2=(0,'tee','pants','curly'),thug=(0,'jacket','pants','buzz',1,1),cop=(0,'shirt','pants','short',1,2,1))
for n in sys.argv[2].split(','):HQ=n=='mara';person(n,*W[n])
save(sys.argv[1],'PPL')
