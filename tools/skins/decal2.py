from decal import *
def spl(pts,n=80):
    """smooth line through the points"""
    P=np.array(pts,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(P)-2):
        for t in np.linspace(0,1,n//(len(P)-3),endpoint=False): a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-2]);return np.array(o)
RED=dict(o='#1c0505',d='#6a0d0a',b='#c4200f',l='#f4502a',h='#ffb04a',e='#fff2a0',t='#f6e6c8',m='#3a0606')
GOLD=dict(o='#2a1804',d='#7a4a08',b='#c8890f',l='#f6c13a',h='#fff0a8',e='#ff5a20',t='#fff6d8',m='#3a2204')
BLUE=dict(o='#04122c',d='#0c3a7a',b='#1c78d0',l='#58c0ff',h='#dff6ff',e='#ffffff',t='#f0fbff',m='#06204a')
FIREP=dict(o='#260602',d='#8a1c06',b='#e8560c',l='#ff9a1e',h='#ffe25a',e='#ffffff',t='#fff0c0',m='#4a0c02')
VIO=dict(o='#12052a',d='#3a1478',b='#7a35d0',l='#b678ff',h='#f0d8ff',e='#ffffff',t='#f8f0ff',m='#1d0840')
GRN=dict(o='#041204',d='#1c5a14',b='#3f9a1e',l='#8ade3a',h='#e6ffb0',e='#ffd23a',t='#f4ffe0',m='#0a2a08')
def serp(a,pts,w0,w1,C,spikes=1,belly=1,n=90,peak=.25,row=.55):
    """a scaly body along a line, thick at w0, thin at w1"""
    P=spl(pts,n);n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N=np.stack([-T[:,1],T[:,0]],1)*spikes;q=np.linspace(0,1,n);W=(w0+(w1-w0)*q**1.1)*(1+.18*np.sin(np.clip(q/peak,0,1)*math.pi/2*1.))
    A=P-N*W[:,None];B=P+N*W[:,None];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];lw=w0*.16
    # fins along the back
    st=w0*1.05;d=0
    while d<s[-1]-st:
        i=int(np.searchsorted(s,d));j=min(n-1,int(np.searchsorted(s,d+st*.9)));k=min(n-1,int(np.searchsorted(s,d+st*1.35)));h=W[i]*1.05;tip=A[k]-N[k]*h
        f=poly([A[i]+N[i]*W[i]*.2,A[i]-N[i]*h*.15,tip,A[j]+N[j]*W[j]*.2]);a.line(f,lw,C['o']);a.fill(f,C['l']);a.line(poly([A[i]*.6+A[j]*.4,tip],False),lw*.5,C['h'],.8);d+=st
    body=poly(np.vstack([A,B[::-1]]));a.line(body,lw*2,C['o']);a.fill(body,C['b']);a.clip(body)
    # rows of scales
    d=0;r=0
    while d<s[-1]:
        i=min(n-1,int(np.searchsorted(s,d)));w=W[i];m=5
        for c in range(-m,m+1):
            o=(c+(.5 if r%2 else 0))/m*1.15
            if belly and o>.42: continue
            x,y=P[i]+N[i]*w*o;t=math.degrees(math.atan2(T[i,1],T[i,0]));a.push(x,y,w*.34,t);z=ss(-1,.4,-o);a.fill('M -.75 -.62 C .2 -.75 .85 -.4 .95 0 C .85 .4 .2 .75 -.75 .62 Z',[C['d'],C['b'],C['l']][0 if o>.2 else 1 if o>-.45 else 2]);a.line('M -.6 -.62 C .2 -.72 .85 -.4 .95 0 C .85 .4 .2 .72 -.6 .62',.16,C['o'],.8);a.line('M .1 -.42 C .5 -.34 .68 -.15 .7 .02',.1,C['h'],.55 if o<.1 else .15);a.pop()
        d+=w*row;r+=1
    if belly:
        d=0
        while d<s[-1]:
            i=min(n-1,int(np.searchsorted(s,d)));j=min(n-1,int(np.searchsorted(s,d+W[i]*.62)));f=poly([P[i]+N[i]*W[i]*.45,B[i]+N[i]*W[i]*.1,B[j]+N[j]*W[j]*.1,P[j]+N[j]*W[j]*.45]);a.fill(f,C['l']);a.line(f,lw*.7,C['d']);a.line(poly([P[i]*.5+B[i]*.5+N[i]*W[i]*.05,B[i]]),lw*.4,C['h'],.5);d+=W[i]*.62
    a.line(poly(P-N*W[:,None]*.72,False),lw*.9,C['h'],.35);[c.restore() for c in (a.ca,a.cb)]
def lock(a,x,y,L,t,c,C,w=.2):
    """a tongue of the mane"""
    a.push(x,y,L,t);p=f'M 0 {-w} C .3 {-w*1.5} .62 {-w*1.2} 1 {-w*2.1*c} C .82 {-w*.2} .5 {w*1.1} 0 {w} Z';a.line(p,.07,C['o']);a.fill(p,None,sh=a.lin(0,0,1,0,[(0,C['b']),(.55,C['l']),(1,C['h'])]));a.line(f'M .06 0 C .35 {-w*.4} .6 {-w*.5} .86 {-w*1.5*c}',.035,C['o'],.55);a.pop()
def dhead(a,x,y,r,C,rot=0,fx=1,mane=1,mouth=1):
    """head of a dragon looking left"""
    a.push(x,y,r,rot,fx);O=C['o']
    if mane:
        for px,py,L,t,c in ((.12,.4,.62,62,-.6),(.24,.32,.8,44,-.5),(.3,.2,.95,26,.4),(.34,.06,1.05,10,.6),(.32,-.1,1.0,-6,.8),(.24,-.24,.9,-20,.9),(.12,-.36,.7,-36,.8)): lock(a,px,py,L,t,c,C)
    # horns
    for p,q in (('M -.02 -.4 C .12 -.66 .46 -.86 .98 -.92 C .74 -.76 .52 -.6 .34 -.3 Z','M .06 -.42 C .22 -.62 .5 -.78 .8 -.86'),('M .16 -.3 C .4 -.5 .74 -.56 1.16 -.46 C .86 -.42 .6 -.3 .4 -.1 Z','M .24 -.3 C .46 -.44 .7 -.48 .96 -.46')):
        a.line(p,.08,O);a.fill(p,None,sh=a.lin(0,-.3,1.,-.7,[(0,C['d']),(.4,C['l']),(1,C['h'])]));a.line(q,.03,C['h'],.8)
        for k in (.25,.45,.65): pass
    if mouth: a.fill('M .16 .2 L -.2 .12 C -.5 .12 -.7 .1 -.9 .12 L -.82 .34 C -.5 .4 -.2 .42 .1 .36 Z',C['m']);a.fill('M -.02 .3 C -.24 .16 -.5 .2 -.7 .26 C -.5 .28 -.26 .36 -.02 .36 Z','#d8483a' if C is not GOLD else '#8a4a08')
    # lower jaw
    j='M .24 .16 C .1 .28 -.06 .3 -.2 .3 C -.44 .32 -.64 .32 -.84 .26 C -.92 .3 -.94 .38 -.9 .46 L -.96 .6 L -.78 .52 C -.5 .56 -.36 .54 -.26 .56 L -.24 .7 L -.08 .56 C .1 .54 .24 .46 .34 .3 Z';a.line(j,.075,O);a.fill(j,None,sh=a.lin(0,.2,0,.62,[(0,C['l']),(.5,C['b']),(1,C['d'])]));a.line('M -.8 .42 C -.5 .46 -.2 .46 .08 .4',.03,O,.7)
    for tx,h in ((-.8,.13),(-.66,.08),(-.52,.1),(-.36,.08),(-.2,.09)): f=f'M {tx-.035} .3 L {tx} {.3-h*1.15} L {tx+.045} .31 Z';a.line(f,.025,O);a.fill(f,C['t'])
    # skull
    u='M -1.02 .06 C -1.08 -.04 -1.0 -.16 -.88 -.17 L -.84 -.32 L -.72 -.19 C -.62 -.2 -.54 -.26 -.46 -.33 L -.42 -.52 L -.28 -.4 C -.2 -.46 -.12 -.48 -.04 -.48 L .06 -.62 L .14 -.44 C .32 -.38 .44 -.2 .44 .0 C .44 .16 .36 .28 .22 .3 L .1 .2 C 0 .22 -.1 .2 -.18 .12 C -.34 .16 -.5 .12 -.62 .12 C -.74 .12 -.86 .18 -.94 .16 C -1.0 .14 -1.02 .1 -1.02 .06 Z'
    a.line(u,.085,O);a.fill(u,None,sh=a.lin(-.2,-.5,-.1,.3,[(0,C['l']),(.4,C['b']),(1,C['d'])]))
    for tx,h in ((-.92,.16),(-.78,.1),(-.64,.12),(-.5,.09),(-.36,.12),(-.24,.08)): f=f'M {tx-.045} .12 L {tx} {.13+h} L {tx+.045} .12 Z';a.line(f,.025,O);a.fill(f,C['t'])
    a.fill('M -.96 -.02 C -.94 -.1 -.86 -.1 -.82 -.04 C -.86 0 -.92 .02 -.96 -.02 Z',O)
    a.fill('M -.5 -.22 C -.36 -.36 -.14 -.36 .02 -.24 L -.12 -.14 C -.26 -.2 -.4 -.18 -.5 -.12 Z',C['h'],.85);a.line('M -.56 -.16 C -.42 -.28 -.24 -.3 -.06 -.18',.05,O)
    e='M -.44 -.1 C -.36 -.22 -.2 -.2 -.12 -.08 C -.24 -.02 -.36 -.02 -.44 -.1 Z';a.line(e,.05,O);m=a.m;a.m=(.3,0,1);a.fill('O -.27 -.1 .2',C['e'],.5,blur=.08);a.fill(e,C['e']);a.m=m;a.fill('M -.3 -.17 L -.25 -.1 L -.3 -.04 L -.33 -.1 Z',O)
    a.line('M -.76 .02 C -.6 -.06 -.5 .02 -.38 .06 M .02 -.3 C .16 -.24 .24 -.14 .26 -.02 M -.06 -.02 C .06 .02 .14 .08 .18 .18 M .1 -.14 C .18 -.08 .22 .02 .22 .1',.035,O,.75);a.line('M -.84 -.12 C -.7 -.14 -.6 -.16 -.5 -.22 M -.02 -.42 C .1 -.42 .2 -.36 .28 -.26',.035,C['h'],.9)
    a.line('M -.9 .1 C -1.15 .2 -1.3 .12 -1.42 -.06 M -.86 .14 C -1.05 .34 -1.2 .4 -1.36 .36',.035,C['l'])
    a.pop()
def eagle(a,x,y,r,rot=0,fx=1):
    """head of an eagle looking left"""
    a.push(x,y,r,rot,fx);O='#15161a'
    F=[(.1,.55,1.0,68),(.28,.5,1.15,56),(.48,.42,1.2,44),(.64,.28,1.15,32),(.74,.08,1.05,18),(.74,-.14,.95,4),(.62,-.34,.85,-10),(-.04,.5,.8,82)]
    for i,(px,py,L,t) in enumerate(F): a.push(px,py,L,t);p='M -.2 -.17 C .2 -.24 .6 -.16 1 .04 C .6 .1 .2 .2 -.2 .16 Z';a.line(p,.06,O);a.fill(p,None,sh=a.lin(0,0,1,0,[(0,'#ffffff'),(.6,'#d9dce4'),(1,'#8f95a4')]));a.line('M 0 0 C .3 -.03 .6 0 .9 .04 M .2 -.1 L .42 -.04 M .4 .1 L .6 .05',.022,'#6a6f7c',.8);a.pop()
    h='M -.42 -.2 C -.36 -.5 -.06 -.74 .3 -.7 C .66 -.66 .92 -.4 .94 -.06 L .78 .02 L .86 .24 L .62 .2 L .64 .46 L .4 .36 L .34 .62 L .14 .42 L 0 .6 L -.1 .38 C -.24 .34 -.34 .24 -.38 .12 Z';a.line(h,.08,O);a.fill(h,None,sh=a.lin(-.1,-.7,.3,.6,[(0,'#ffffff'),(.55,'#eef0f5'),(1,'#aab0be')]))
    a.line('M -.2 -.5 C .05 -.62 .3 -.6 .5 -.48 M .1 -.36 C .36 -.4 .56 -.3 .7 -.14 M .2 -.12 C .4 -.14 .54 -.06 .62 .06 M .06 .1 C .2 .1 .34 .16 .42 .28 M -.06 .24 C .04 .26 .12 .32 .16 .4 M .4 -.56 C .6 -.46 .72 -.32 .8 -.16',.028,'#8a90a0',.8)
    b='M -.4 -.24 C -.66 -.36 -.98 -.26 -1.08 .02 C -1.14 .2 -1.1 .36 -1.0 .5 C -.98 .34 -.9 .24 -.74 .2 L -.36 .16 C -.3 .06 -.32 -.12 -.4 -.24 Z';l='M -.76 .24 L -.34 .2 L -.22 .3 C -.36 .42 -.6 .42 -.78 .34 Z';a.line(l,.07,O);a.fill(l,'#c9820e');a.line(b,.08,O);a.fill(b,None,sh=a.lin(-.7,-.3,-.7,.4,[(0,'#ffe06a'),(.45,'#f5b21e'),(1,'#b86a08')]));a.line('M -.92 -.12 C -.8 -.22 -.62 -.24 -.48 -.2',.04,'#fff4b8',.9);a.fill('E -.6 -.06 .055 .03','#5a3204');a.line('M -.74 .2 C -.6 .14 -.46 .14 -.3 .16',.03,'#7a4406')
    a.fill('M -.4 -.2 C -.2 -.34 .06 -.34 .26 -.2 L .1 -.1 C -.06 -.16 -.2 -.12 -.32 -.02 Z',O);e='M -.24 -.1 C -.16 -.2 0 -.2 .08 -.08 C -.02 0 -.16 0 -.24 -.1 Z';a.fill(e,'#ffc52a');a.fill('O -.08 -.1 .05','#0a0a0c');a.fill('O -.1 -.12 .018','#fff');a.line('M -.3 .02 C -.16 .1 .04 .08 .16 -.02',.03,'#8a90a0');a.pop()
def tiger(a,x,y,r,rot=0,line=None):
    a.push(x,y,r,rot);O='#140a06'
    for s in (-1,1):
        a.push(0,0,1,0,s);e='M .36 -.7 C .5 -1.02 .82 -1.06 .94 -.86 C 1.02 -.66 .92 -.44 .76 -.34 Z';a.line(e,.09,O);a.fill(e,'#f08a1c');a.fill('M .5 -.7 C .58 -.88 .78 -.9 .82 -.78 C .86 -.64 .8 -.52 .72 -.46 Z','#fff0d8');a.pop()
    h='M 0 -.86 C .36 -.88 .7 -.66 .8 -.3 C .92 -.1 1.0 .1 .94 .3 L 1.04 .46 L .86 .5 L .84 .7 L .62 .68 C .46 .9 .22 1. 0 1. C -.22 1. -.46 .9 -.62 .68 L -.84 .7 L -.86 .5 L -1.04 .46 L -.94 .3 C -1.0 .1 -.92 -.1 -.8 -.3 C -.7 -.66 -.36 -.88 0 -.86 Z';a.line(h,.1,O);a.fill(h,None,sh=a.rad(0,-.2,1.15,[(0,'#ffb53a'),(.55,'#f28a16'),(1,'#c85a08')]))
    for s in (-1,1):
        a.push(0,0,1,0,s);a.fill('M .1 .2 C .4 .08 .7 .2 .84 .42 L .8 .62 C .6 .88 .3 .96 .04 .94 Z','#fff6e6');a.fill('M .14 -.16 C .26 -.34 .5 -.38 .64 -.26 C .56 -.2 .4 -.14 .2 -.08 Z','#fff6e6')
        for p in ('M .08 -.8 C .16 -.66 .16 -.54 .08 -.42 C .04 -.56 .04 -.68 .08 -.8 Z','M .28 -.76 C .4 -.64 .42 -.5 .3 -.38 C .28 -.52 .28 -.62 .28 -.76 Z','M .52 -.62 C .64 -.52 .68 -.4 .58 -.3 C .56 -.42 .54 -.5 .52 -.62 Z','M .86 -.12 C .7 -.08 .58 0 .5 .1 C .64 .1 .8 .06 .9 .02 Z','M .96 .18 C .78 .16 .66 .22 .56 .32 C .72 .34 .86 .34 .96 .3 Z','M .88 .5 C .74 .46 .62 .5 .52 .58 C .66 .64 .78 .64 .84 .62 Z'): a.fill(p,O)
        e='M .16 -.08 C .26 -.24 .44 -.26 .56 -.16 C .48 -.02 .3 .04 .16 -.08 Z';a.line(e,.07,O);a.fill(e,'#ffe23a');a.fill('O .35 -.11 .065',O);a.fill('O .37 -.13 .02','#fff')
        for k in range(3): a.fill(f'O {.26+.12*k} {.5+.05*(k%2)} .022',O)
        a.line('M .5 .5 L 1.05 .4 M .5 .57 L 1.05 .6',.018,'#fff',.8);a.pop()
    a.fill('M -.2 .12 C -.1 .06 .1 .06 .2 .12 C .16 .28 .08 .34 0 .36 C -.08 .34 -.16 .28 -.2 .12 Z','#e06a5a');a.line('M -.2 .12 C -.1 .06 .1 .06 .2 .12 C .16 .28 .08 .34 0 .36 C -.08 .34 -.16 .28 -.2 .12 Z',.05,O);a.line('M 0 .36 L 0 .5 C .1 .62 .3 .64 .44 .56 M 0 .5 C -.1 .62 -.3 .64 -.44 .56',.06,O)
    m='M -.34 .64 C -.16 .56 .16 .56 .34 .64 C .28 .86 .14 .92 0 .92 C -.14 .92 -.28 .86 -.34 .64 Z';a.fill(m,'#3a0806');a.fill('M -.26 .63 L -.2 .8 L -.13 .62 Z M .26 .63 L .2 .8 L .13 .62 Z','#fff');a.fill('M -.16 .84 C -.08 .74 .08 .74 .16 .84 C .08 .92 -.08 .92 -.16 .84 Z','#e0604e');a.line(m,.05,O);a.pop()
def demon(a,x,y,r,rot=0,C=None):
    a.push(x,y,r,rot);O='#160404';C=C or ('#ff5a3a','#d0201a','#7a0c0c')
    for s in (-1,1):
        a.push(0,0,1,0,s);h='M .3 -.66 C .4 -.98 .68 -1.16 1.0 -1.18 C .86 -.98 .82 -.72 .68 -.46 Z';a.line(h,.09,O);a.fill(h,None,sh=a.lin(.4,-.6,1,-1.15,[(0,'#8a5a30'),(.5,'#e8c890'),(1,'#fff4d8')]));a.line('M .46 -.72 L .66 -.58 M .54 -.86 L .74 -.74 M .66 -.98 L .82 -.9',.03,O,.7);e='M .8 -.3 C 1.0 -.4 1.12 -.3 1.1 -.1 C 1.06 .06 .94 .12 .84 .1 Z';a.line(e,.08,O);a.fill(e,C[1]);a.pop()
    h='M 0 -.8 C .4 -.84 .76 -.62 .84 -.26 C .92 .1 .84 .46 .62 .72 L .5 .94 L .36 .82 C .24 .94 .1 1.02 0 1.12 C -.1 1.02 -.24 .94 -.36 .82 L -.5 .94 L -.62 .72 C -.84 .46 -.92 .1 -.84 -.26 C -.76 -.62 -.4 -.84 0 -.8 Z';a.line(h,.1,O);a.fill(h,None,sh=a.rad(0,-.1,1.15,[(0,C[0]),(.5,C[1]),(1,C[2])]))
    for s in (-1,1):
        a.push(0,0,1,0,s);a.fill('M .06 -.12 C .2 -.3 .46 -.46 .8 -.42 C .74 -.24 .5 -.14 .3 -.1 C .2 -.06 .12 -.04 .06 -.12 Z',O);a.fill('M .14 .0 C .28 -.12 .46 -.14 .6 -.08 C .54 .1 .36 .16 .2 .12 Z','#fff6dc');a.fill('O .36 .0 .07',O);a.fill('O .36 .0 .03','#ff3a1a');a.line('M .12 .16 C .3 .24 .5 .2 .66 .04',.045,O,.8);a.line('M .7 .06 C .74 .26 .68 .46 .56 .6 M .2 .24 C .36 .24 .5 .3 .56 .4',.045,C[2]);a.line('M .1 -.54 C .24 -.62 .4 -.62 .54 -.54 M .1 -.42 C .2 -.48 .3 -.5 .42 -.48',.04,C[2]);a.line('M .24 -.4 C .4 -.52 .56 -.54 .7 -.5',.03,'#ff9a7a',.6);a.pop()
    a.fill('M -.22 .26 C -.26 .12 -.1 .04 0 .06 C .1 .04 .26 .12 .22 .26 C .12 .32 -.12 .32 -.22 .26 Z',C[1]);a.line('M -.22 .26 C -.26 .12 -.1 .04 0 .06 C .1 .04 .26 .12 .22 .26 C .12 .32 -.12 .32 -.22 .26 Z',.045,O);a.fill('E -.1 .22 .05 .03',O);a.fill('E .1 .22 .05 .03',O)
    m='M -.6 .36 C -.3 .46 .3 .46 .6 .36 C .56 .62 .36 .78 0 .78 C -.36 .78 -.56 .62 -.6 .36 Z';a.fill(m,'#1a0303');a.line(m,.055,O)
    for i in range(-4,5):
        w=.055;x0=i*.115;y0=.43-.05*(i/4)**2;a.fill(f'M {x0-w} {y0} L {x0+w} {y0} L {x0+w*.8} {y0+.12} L {x0-w*.8} {y0+.12} Z','#fff4da')
        if abs(i)<4: y1=.74-.1*(i/4)**2;a.fill(f'M {x0-w*.9} {y1} L {x0+w*.9} {y1} L {x0+w*.7} {y1-.1} L {x0-w*.7} {y1-.1} Z','#e8d8b4')
    for s in (-1,1): f=f'M {s*.36} .7 L {s*.46} .34 L {s*.52} .62 Z';a.line(f,.04,O);a.fill(f,'#fff8e6');f=f'M {s*.24} .42 L {s*.3} .66 L {s*.38} .4 Z';a.line(f,.035,O);a.fill(f,'#fff8e6')
    a.pop()
def wing(a,x,y,r,rot=0,fx=1,c=('#fff3b0','#e2a528','#6a4206'),o='#2a1804',al=1.):
    a.push(x,y,r,rot,fx)
    for row,(n,L0,L1,t0,t1,w) in enumerate(((9,1.25,.7,-62,30,.12),(8,.85,.5,-66,24,.11),(6,.5,.34,-70,10,.1))):
        for i in range(n): q=i/(n-1);L=L0+(L1-L0)*q;t=t0+(t1-t0)*q;px,py=.52*(1-q)*(.9 if row else 1)*.7,-.34*(1-q)*.9+.12*q;a.push(px,py,L,t+18*q);p=f'M 0 {-w*.6} C .4 {-w*1.3} .8 {-w*1.2} 1 0 C .82 {w*.8} .4 {w*1.1} 0 {w*.6} Z';a.line(p,.05/L,o,al);a.fill(p,None,al,sh=a.lin(0,0,1,0,[(0,c[2]),(.35,c[1]),(1,c[0])]));a.line('M .1 0 L .88 0',.022/L,o,.6*al);a.pop()
    a.line('M -.02 .16 C .1 -.14 .26 -.34 .46 -.4',.12,o,al);a.line('M -.02 .16 C .1 -.14 .26 -.34 .46 -.4',.075,c[1],al);a.pop()
def emblem(a,x,y,r,c=('#fff3b0','#e2a528','#6a4206'),o='#1a1004'):
    """an eagle with raised wings"""
    a.push(x,y,r);wing(a,.12,.05,.8,-8,1,c,o);wing(a,-.12,.05,.8,8,-1,c,o)
    for i in range(-2,3): a.push(0,.45,.55,90+i*16);a.line('M 0 -.12 L 1 0 L 0 .12 Z',.07,o);a.fill('M 0 -.12 L 1 0 L 0 .12 Z',c[1]);a.pop()
    b='M -.2 -.2 C -.26 .2 -.16 .5 0 .66 C .16 .5 .26 .2 .2 -.2 C .16 -.36 .12 -.42 .1 -.5 C .1 -.62 -.02 -.7 -.12 -.64 L -.32 -.54 L -.14 -.48 C -.14 -.38 -.18 -.3 -.2 -.2 Z';a.line(b,.09,o);a.fill(b,None,sh=a.lin(0,-.6,0,.6,[(0,c[0]),(.5,c[1]),(1,c[2])]));a.fill('O -.08 -.55 .03',o);a.line('M -.1 -.1 L 0 0 L .1 -.1 M -.1 .08 L 0 .18 L .1 .08 M -.08 .26 L 0 .36 L .08 .26',.035,o,.7);a.pop()
def eyeb(a,x,y,r):
    a.fill(f'O {x} {y} {r*1.22}','#1c0c04');a.fill(f'O {x} {y} {r*1.1}','#c9a23a');a.fill(f'O {x} {y} {r}',None,sh=a.rad(x,y,r,[(0,'#ffe27a'),(.45,'#ff8a1e'),(.8,'#c8280c'),(1,'#5a0a04')]))
    a.push(x,y,r)
    for i in range(36): t=i*.1745;a.line(f'M {.34*math.cos(t)} {.34*math.sin(t)} L {.86*math.cos(t+.05)} {.86*math.sin(t+.05)}',.03,'#5a1204' if i%2 else '#ffd060',.45)
    a.fill('O 0 0 .36','#0a0402');a.fill('E -.32 -.36 .17 .12','#fff',.9);a.pop()
def splash(a,x,y,r,col,seed=0,drip=0,al=1.):
    rg=np.random.default_rng(seed);n=16;p=skia.Path();pts=[]
    for i in range(n): t=i/n*6.283;R=r*(rg.uniform(.45,.62) if i%2 else rg.uniform(.8,1.35));pts.append((x+R*math.cos(t),y+R*math.sin(t)))
    p.moveTo((pts[-1][0]+pts[0][0])/2,(pts[-1][1]+pts[0][1])/2)
    for i in range(n): b=pts[(i+1)%n];p.quadTo(pts[i][0],pts[i][1],(pts[i][0]+b[0])/2,(pts[i][1]+b[1])/2)
    p.close();a.fill(p,col,al)
    for i in range(12): t=rg.uniform(0,6.28);R=r*rg.uniform(1.1,1.9);a.fill(f'O {x+R*math.cos(t)} {y+R*math.sin(t)} {r*rg.uniform(.03,.13)}',col,al)
    for i in range(drip): dx=rg.uniform(-.7,.7)*r;L=r*rg.uniform(.7,2.);w=r*rg.uniform(.05,.1);a.line(f'M {x+dx} {y} L {x+dx} {y+L}',w*2,col,al);a.fill(f'O {x+dx} {y+L} {w*1.35}',col,al)
def smile(a,x,y,r,col='#f03ce0',bg='#17102a'):
    """a sprayed face with crossed eyes"""
    a.fill(f'O {x} {y} {r}',bg);a.push(x,y,r);a.line('O 0 0 1',.07,col);a.line('O 0 0 1',.2,col,.3,blur=.08)
    for s in (-1,1): a.line(f'M {s*.18} -.52 L {s*.66} -.06 M {s*.66} -.52 L {s*.18} -.06',.15,col)
    a.line('M -.66 .22 C -.4 .74 .4 .74 .66 .22',.13,col)
    for dx,L in ((-.42,.3),(-.1,.5),(.2,.36),(.46,.24)): a.line(f'M {dx} .55 L {dx} {.55+L}',.06,col)
    a.pop()
def laurel(a,x,y,r,col,hi,n=9,arc=(100,250),sg=1):
    a.push(x,y,r);P=[]
    for i in range(n+1): t=math.radians(arc[0]+(arc[1]-arc[0])*i/n);P.append((math.cos(t),-math.sin(t)))
    a.line(poly(P,False),.035,col)
    for i in range(1,n+1):
        t=math.radians(arc[0]+(arc[1]-arc[0])*i/n);d=math.atan2(-math.cos(t),-math.sin(t))
        for s in (-1,1): leaf(a,P[i][0],P[i][1],.3,d+s*.6 if arc[1]>arc[0] else d+math.pi+s*.6,col,hi,.3)
    a.pop()
def beast(a,x,y,r,rot=0,fx=1):
    """a snarling red head, open jaws to the left"""
    a.push(x,y,r,rot,fx);O='#160404'
    for px,py,L,t,c in ((.2,.5,.8,50,-.5),(.34,.36,1.,34,.4),(.44,.16,1.1,16,.6),(.44,-.08,1.1,0,.7),(.36,-.3,1.,-16,.8),(.2,-.46,.8,-30,.8)): lock(a,px,py,L,t,c,dict(o=O,b='#8a0f0c',l='#d8261a',h='#ff6a4a'))
    a.fill('M -.9 .0 L .3 .0 L .1 .6 L -.8 .5 Z','#2a0505')
    u='M -1.0 -.06 C -1.02 -.3 -.86 -.42 -.66 -.44 C -.5 -.6 -.2 -.72 .1 -.66 C .44 -.6 .62 -.3 .6 .04 C .56 .24 .4 .34 .26 .3 C .14 .12 -.1 .04 -.3 .06 L -.86 .1 Z';l='M .34 .24 C .2 .44 -.1 .52 -.36 .48 L -.76 .4 C -.86 .5 -.84 .66 -.72 .7 C -.4 .84 .1 .82 .36 .6 Z'
    for p in (l,u): a.line(p,.09,O);a.fill(p,None,sh=a.lin(0,-.7,0,.7,[(0,'#ff5a40'),(.5,'#d8221a'),(1,'#7a0c0c')]))
    for tx,h in ((-.82,.26),(-.66,.14),(-.5,.18),(-.34,.13),(-.18,.15),(-.02,.12)): f=f'M {tx-.07} .06 L {tx} {.08+h} L {tx+.07} .05 Z';a.line(f,.03,O);a.fill(f,'#fff8ea')
    for tx,h in ((-.72,.22),(-.56,.14),(-.4,.16),(-.24,.12),(-.08,.12)): f=f'M {tx-.06} .47 L {tx} {.47-h} L {tx+.06} .48 Z';a.line(f,.03,O);a.fill(f,'#fff8ea')
    a.fill('M -.52 -.3 C -.36 -.44 -.1 -.44 .08 -.26 L -.12 -.2 C -.26 -.28 -.4 -.26 -.52 -.18 Z',O);a.fill('M -.4 -.24 C -.32 -.32 -.18 -.32 -.1 -.22 C -.2 -.16 -.32 -.16 -.4 -.24 Z','#ffe23a');a.fill('O -.24 -.24 .035',O);a.fill('E -.88 -.26 .05 .035',O);a.line('M -.8 -.14 C -.6 -.2 -.4 -.08 -.2 -.1 M .1 -.4 C .3 -.36 .42 -.2 .44 0',.035,O,.7);a.line('M -.6 -.42 C -.4 -.56 -.1 -.64 .14 -.56',.035,'#ff9a80',.8);a.pop()
