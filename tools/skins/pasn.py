"""«Яструб» as it comes from the shop: desert body, black metal, engraved letters, glass with a cold shine"""
from defs import *
import skia
L=1.1012;Y0=-.18007611;YS=.081
TF={k:skia.Typeface(n,s) for k,(n,s) in dict(b=('Inter',skia.FontStyle(800,5,skia.FontStyle.kUpright_Slant)),m=('JetBrains Mono',skia.FontStyle(700,5,skia.FontStyle.kUpright_Slant)),x=('Inter Display',skia.FontStyle(900,5,skia.FontStyle.kUpright_Slant))).items()}
def txt(a,s,x,y,h,col,al=1.,f='b',sp=0.,mid=False,lw=0):
    """letters as outlines: h = height of a capital letter"""
    F=skia.Font(TF[f],100.);F.setEdging(skia.Font.Edging.kAntiAlias);g=F.textToGlyphs(s);W=F.getWidths(g);k=h/F.getMetrics().fCapHeight;t=sum(W)+sp*100*(len(s)-1);o=-t/2 if mid else 0;P=skia.Path()
    for q,w_ in zip(g,W):
        p=F.getPath(q)
        if p is not None: P.addPath(p,skia.Matrix().setTranslate(o,0))
        o+=w_+sp*100
    P.transform(skia.Matrix().setScale(k,k));P.offset(x,y);(a.line(P,lw,col,al) if lw else a.fill(P,col,al));return t*k
def P_asn(w):
    r,s=blank(w);X=lambda x:1-x/L;V=lambda y:w.h-(y-Y0)/L;xm=w.p[:,0]*L;ym=w.p[:,1]*L+Y0;zm=w.p[:,2]*L;m=w.cls('P');setm(r,s,m,poly_(w,m,'#8d7a58',.56,1,.10));m=w.cls('Q');setm(r,s,m,poly_(w,m,'#34363a',.5,2,.16));m=w.cls('A');setm(r,s,m,poly_(w,m,'#6d5c40',.6,3,.16))
    # the metal under the paint is a little uneven
    k=fbm(w.p,16,8,3);r*=(.95+.10*k)[:,None]
    side=np.abs(w.n[:,2])>.55;D_=1/L
    def eng(a,f):
        a.mat(.7,.1,0);f(a,'#1a1510',.92);
    def left(a):
        x=X;y=V
        # slot of the handle
        a.mat(.5,.6,0);a.line(poly([(x(.4700),y(.0150)),(x(.3980),y(.0150))],False),.0062*D_,'#c2ab82',.5);a.line(poly([(x(.4700),y(.0152)),(x(.3980),y(.0152))],False),.0052*D_,'#0b0b0c')
        # grooves of the body
        for dy,c,al in ((.0005,'#d8c49a',.45),(0,'#2a2115',.85)): a.mat(.7,0,0);a.line(poly([(x(.5130),y(-.0145-dy)),(x(.4100),y(-.0145-dy)),(x(.3990),y(-.0050-dy)),(x(.2900),y(-.0050-dy))],False),.0010*D_,c,al,cap=False)
        a.mat(.72,.05,0);txt(a,'ЯСТРУБ',x(.3860),y(.0020),.0088*D_,'#1c160e',.95,'x',.05);txt(a,'7,62×51',x(.3265),y(.0068),.0036*D_,'#1c160e',.85,'m',.02);txt(a,'СНАЙПЕРСЬКА',x(.3265),y(.0020),.0025*D_,'#1c160e',.8,'m',.0)
        for i in range(3): q=x(.3965)+i*0;h=.0088*D_;a.fill(poly([(x(.4080)+i*.0036*D_,y(.0108)),(x(.4080)+(i*.0036+.0022)*D_,y(.0108)),(x(.4080)+(i*.0036+.0022-.0032)*D_,y(.0020)),(x(.4080)+(i*.0036-.0032)*D_,y(.0020))]),'#1c160e',.95 if i<2 else .6)
        low(a,x,y);mag(a,x,y)
    def low(a,x,y):
        a.mat(.6,0,0);txt(a,'№ 0417-А',x(.4660),y(-.0580),.0036*D_,'#c9ccd2',.8,'m',.02);txt(a,'КАЛ. 7,62',x(.4660),y(-.0635),.0030*D_,'#c9ccd2',.55,'m',.02)
        a.fill(f'O {x(.3375)} {y(-.0315)} {.0013*D_}','#f2f2f2');a.fill(f'O {x(.3180)} {y(-.0405)} {.0013*D_}','#e8341c');a.line(poly([(x(.4840),y(-.0230)),(x(.3990),y(-.0230))],False),.0008*D_,'#101113',.9)
        a.line(poly([(x(.3920),y(-.0500)),(x(.4760),y(-.0500))],False),.0008*D_,'#101113',.8)
    def mag(a,x,y):
        # little windows with cartridges
        for i,t in enumerate((.52,.63,.74,.85)):
            cx,cy=.4335-.0245+.0095*t*t,-.0250-.1360*t;a.mat(.5,.3,0);a.fill(f'O {x(cx)} {y(cy)} {.0033*D_}','#0a0a0a');a.mat(.24,1,0);a.fill(f'O {x(cx)} {y(cy)} {.0024*D_}','#d2a04a');a.fill(f'O {x(cx)-.0006*D_} {y(cy)-.0007*D_} {.0008*D_}','#fff0c0',.8);a.mat(.6,0,0);txt(a,str(5*(i+1)),x(cx-.0046),y(cy-.0013),.0026*D_,'#e8e2d2',.85,'m')
    def right(a):
        x=X;y=V
        for dy,c,al in ((.0005,'#d8c49a',.45),(0,'#2a2115',.85)): a.mat(.7,0,0);a.line(poly([(x(.5130),y(-.0145-dy)),(x(.2900),y(-.0145-dy))],False),.0010*D_,c,al,cap=False)
        def t_(s_,X_,Y_,h,c,al,f): a.push(x(X_),y(Y_),1,0,-1);txt(a,s_,0,0,h*D_,c,al,f,.04);a.pop()
        a.mat(.72,.05,0);t_('ЯСТРУБ',.4480,.0030,.0088,'#1c160e',.95,'x');t_('7,62×51',.4482,-.0030,.0034,'#1c160e',.85,'m');low2(a,x,y,t_);mag(a,x,y)
    def low2(a,x,y,t_):
        a.mat(.6,0,0);t_('№ 0417-А',.4080,-.0580,.0036,'#c9ccd2',.8,'m');a.fill(f'O {x(.3375)} {y(-.0315)} {.0013*D_}','#f2f2f2');a.fill(f'O {x(.3180)} {y(-.0405)} {.0013*D_}','#e8341c')
    for f,q in ((left,w.left&side),(right,~w.left&side)):
        a=w.art(3000);f(a);A,B=a.get(w.u,w.v);A=A*q[:,None];B=B*q[:,None];r,s=over(r,s,(A,B))
    # joints of the fore-end
    for x0,wd in ((.5262,.0011),(.8605,.0009)): t=np.clip(1-np.abs(xm-x0)/wd,0,1)*w.cls('P');r*=(1-.6*t)[:,None]
    def fin(w,o,S_):
        th=np.arctan2(zm,ym-YS);K=w.cls('K');M=w.cls('M');G=w.cls('G');R_=w.cls('R');sc=(np.hypot(zm,ym-YS)<.0285)&(xm>.25)&(xm<.612)&(ym>.052)
        n=fbm(w.p,260,31,2);n2=fbm(w.p,420,37,2)
        # soft parts: a pebbled face
        ck=K&(xm>.07)&(xm<.23)&(ym>.024)&(ym<.052);gp=K&(ym<-.052)&(xm<.320)&(xm>.25)
        for q in (ck,):
            v=vor(w.p[q],250,3);d=ss(.0,.5,v[:,1]-v[:,0]);o[q]=hx('#212226')*(.62+.62*d[:,None]);S_[q]=np.stack([.82-.18*d,np.full(q.sum(),.02),np.zeros(q.sum())],1)
        if gp.any():
            a_=(xm+ym*.29)[gp];b_=ym[gp];c=.0031;i=np.floor(b_/(c*.866));f_=np.abs(((a_/c+(i%2)*.5)%1)-.5)*2;g_=np.abs((b_/(c*.866))%1-.5)*2;d=np.clip(1-np.hypot(f_,g_),0,1);e=np.abs(w.n[gp][:,2])>.45;h=(b_>-.129)&(b_<-.060);t=np.where(e&h,ss(.0,.5,d),.5);o[gp]=hx('#1f2023')*(.55+.8*t[:,None]);S_[gp]=np.stack([.80-.22*t,np.full(gp.sum(),.02),np.zeros(gp.sum())],1)
        # butt pad: ribs
        if R_.any():
            q=R_&(xm<.02);t=np.abs((ym[q]/.0072)%1-.5)*2;o[q]=hx('#19191b')*(.35+1.*ss(.1,.5,t)[:,None]);S_[q]=np.stack([np.full(q.sum(),.86),np.zeros(q.sum()),np.zeros(q.sum())],1)
        # the sight: satin black, ring with marks
        q=sc&K;o[q]=hx('#1c1d21')*(.9+.24*n[q,None]);S_[q]=np.stack([.36+.12*n[q],np.full(q.sum(),.35),np.zeros(q.sum())],1)
        deg=np.degrees(th)
        for c,x0,x1,wd in ((15,.3115,.3142,1.1),(60,.3092,.3142,1.5)): t=(np.abs((deg+c/2)%c-c/2)<wd)&(xm>x0)&(xm<x1)&K&sc;o[t]=[.86,.87,.88];S_[t]=[.5,0,0]
        t=(np.abs(xm-.5535)<.0011)&K&sc;o[t]=hx('#b8862c');S_[t]=[.28,1,0]
        # turrets: marks on the rims
        for ax in ('y','l','r'):
            if ax=='y': d=ym-YS;ph=np.degrees(np.arctan2(zm,xm-.4325));rr=np.hypot(zm,xm-.4325)
            else: d=(-zm if ax=='l' else zm);ph=np.degrees(np.arctan2(ym-YS,xm-.4325));rr=np.hypot(ym-YS,xm-.4325)
            t=M&(rr<.0146)&(rr>.0122)&(d>.0162)&(d<.0194)&(np.abs((ph+6)%12-6)<1.7);o[t]=[.86,.87,.88];S_[t]=[.5,0,0];t=K&(rr<.0125)&(d>.0365)&(d<.0378)&(np.abs((ph+6)%12-6)>-1)&False;o[t]=[.8,.8,.8]
            t=K&(rr<.0088)&(rr>.0066)&(d>.0340)&(np.abs(((ph+200)%360)-180)<140);o[t]=[.80,.81,.83];S_[t]=[.5,0,0];t=K&(rr<.0022)&(d>.0340);o[t]=hx('#5a5d63');S_[t]=[.3,1,0]
        # glass
        if G.any():
            q=np.hypot(zm,ym-YS)[G];e=xm[G]<.4;rad=q/np.where(e,.0166,.0232);c=ramp(np.clip(rad,0,1),[(0,'#0a1526'),(.45,'#12305c'),(.78,'#3a3a94'),(1,'#7a3f98')]);t=ss(.30,.0,np.abs(rad-.62))*ss(20,60,deg[G]*-1)*ss(150,110,deg[G]*-1);c=c+(1-c)*(t*.35)[:,None];o[G]=c;S_[G]=np.stack([np.full(len(q),.07),np.full(len(q),.75),np.full(len(q),.05)],1)
        # heat on the end of the barrel
        b=M&(xm>.93)&(xm<1.030)&(np.abs(ym)<.012);t=ss(.95,1.025,xm)*b;o=mix(o,ramp(np.clip((xm-.93)/.10,0,1),[(0,'#2c2f35'),(.45,'#4a3b30'),(.75,'#3b3350'),(1,'#2a3c56')]),t*.55)
        # numbers of the rail slots
        t=M&(ym>.0388)&(np.abs(zm)<.0035)&(xm<.86);j=np.floor((xm-.2920)/.0100).astype(int);t&=(j%5==0)&(np.abs(zm)<.0011);o[t]=[.7,.71,.73]
        return o,S_
    return r,s,dict(ac='#6d5c40',acm=0.,pc='PQA',wear=.22,edge=.5,grime=.09,fin=fin)
DW['asn']=P_asn
if __name__=='__main__':
    SK['asn']=('asn',P_asn);t=time.time();make('asn','o/asn',1024);print(round(time.time()-t,1),'s',os.path.getsize('o/asn.jpg')//1024,'+',os.path.getsize('o/asn_m.jpg')//1024,'KB')
