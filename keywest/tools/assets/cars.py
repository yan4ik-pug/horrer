"""Машини: glb зі Sketchfab -> .bin гри. python3 -I cars.py <тека glb> <вихід> """
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from glb import *;from pack import *
import re,collections
SRC,OUT=sys.argv[1:3];os.makedirs(OUT,exist_ok=True)
# ім'я: файл, довжина м, [вузли], атлас
Z=dict(suv1='22015d18',suv2='74583036:civ',suv3='67beae18',sport1='6dd4ae19',sport2='3ab97705',sport3='b2261c47',sport4='a9832fee',sport5='c7f7365a:civ',pol1='61766c1e',pol2='dc816254',pol3='74583036',pol4='6a5c6c8a',sedan1='32ac0659',sedan2='d43bb748',pickup='fbf1767c',coupe='41b3a5c0',van1='09d718c9',truck1='663a0953',truck3='39195e55',taxi='7da68ec2',wagon='ff4cf295',old='892b2684',crossover='2866efdf',compact='25c6874d',ambul='2856dd3c')
def lin(c):return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
def srgb(a):return np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-9),1/2.4)-.055)
def tiles(G,mi,A,w,h,name=None,solid=True):
    m=G.j['materials'][mi];p=m.get('pbrMetallicRoughness',{});f=p.get('baseColorFactor',[1,1,1,1])
    if 'baseColorTexture' in p:b=G.image(p['baseColorTexture']['index']).convert('RGBA').resize((w,h),Image.LANCZOS)
    else:b=Image.new('RGBA',(w,h),(255,)*4)
    a=np.asarray(b).astype(float)/255
    if f[:3]!=[1,1,1]:a=a.copy();l=np.where(a[...,:3]<=.04045,a[...,:3]/12.92,((a[...,:3]+.055)/1.055)**2.4)*np.array(f[:3]);a[...,:3]=srgb(l)
    a=a.copy();a[...,3]=1 if m.get('alphaMode','OPAQUE')=='OPAQUE' else a[...,3]*f[3]
    rf,mf=p.get('roughnessFactor',1),p.get('metallicFactor',1);bd=name and re.search('body$|^urb$',name);rf,mf=(.2,.1) if bd else (rf,mf);o=np.zeros((h//2,w//2,3));o[...,0]=1;o[...,1]=rf;o[...,2]=mf
    t=p.get('metallicRoughnessTexture')
    if t and 'extensions' not in t and not bd:q=np.asarray(G.image(t['index']).convert('RGB').resize((w//2,h//2),Image.LANCZOS)).astype(float)/255;o[...,1]*=q[...,1];o[...,2]*=q[...,2]
    t=m.get('occlusionTexture')
    if t:o[...,0]=np.asarray(G.image(t['index']).convert('RGB').resize((w//2,h//2),Image.LANCZOS)).astype(float)[...,0]/255
    key=name or hashlib.md5(a.round(2).tobytes()).hexdigest()
    return A.tile(key,Image.fromarray((a*255).round().astype(np.uint8)),Image.fromarray((o*255).round().astype(np.uint8)),w,h)
def ao(G,mi,uv):
    t=G.j['materials'][mi].get('occlusionTexture')
    if not t:return np.ones(len(uv))
    a=np.asarray(G.image(t['index']).convert('L')).astype(float)/255;H,W=a.shape;u=uv%1;return a[np.minimum((u[:,1]*H).astype(int),H-1),np.minimum((u[:,0]*W).astype(int),W-1)]
def geo(G,i,M):
    m=M@G.W[i];N=np.linalg.inv(m[:3,:3]).T
    for d in G.prims(i):
        d=dict(d);d['p']=d['p']@m[:3,:3].T+m[:3,3];n=d['n']@N.T;d['n']=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
        if np.linalg.det(m[:3,:3])<0:d['i']=d['i'][:,::-1]
        d.pop('c',None);yield d
def inuv(d):
    """uv у межі 0..1"""
    t=d['uv'][d['i']];f=np.floor(t.mean(1)+1e-6);d=dict(p=d['p'][d['i']].reshape(-1,3),n=d['n'][d['i']].reshape(-1,3),uv=np.clip((t-f[:,None]).reshape(-1,2),0,1),i=np.arange(len(t)*3).reshape(-1,3),mat=d['mat']);return d
def put(d,r,c=None):
    n=len(d['p']);c=np.ones(n) if c is None else c;return dict(p=d['p'],n=d['n'],uv=d['uv']*[r[2],r[3]]+[r[0],r[1]],c=np.repeat(c[:,None],3,1),i=d['i'])
def ry(a):c,s=np.cos(a),np.sin(a);m=np.eye(4);m[0,0]=c;m[0,2]=s;m[2,0]=-s;m[2,2]=c;return m
def finish(k,L,wheels,nt,meta,credit):
    """L: {'paint':[..],'det':[..],'glass':[..]}; wheels: [(центр, сітка)]"""
    allp=np.concatenate([d['p'] for g in L.values() for d in g]+[w['p'] for _,w in wheels]);y0=min([w['p'][:,1].min() for _,w in wheels] or [allp[:,1].min()]);bz=np.concatenate([d['p'] for g in L.values() for d in g]);off=np.array([(np.percentile(bz[:,0],1)+np.percentile(bz[:,0],99))/2,y0,(bz[:,2].min()+bz[:,2].max())/2])
    for g in L.values():
        for d in g:d['p']=d['p']-off
    full={g:cat(v) for g,v in L.items()};ms={}
    P,D,GL=nt;ms['paint']=simp(full['paint'],P,.004) if full.get('paint') else None;ms['det']=simp(full['det'],D,.02 if meta.get('moto') else .012,.35,.6,2 if meta.get('moto') else 1) if full.get('det') else None;ms['glass']=simp(full['glass'],GL,.004) if full.get('glass') else None
    W=[];fl=None
    for c,w in wheels:W.append([round(float(x),3) for x in (c-off)])
    if wheels:
        c,w=max(wheels,key=lambda q:(q[0][0]-off[0])*1+(q[0][2]-off[2])*.1);w=dict(w);w['p']=w['p']-c;ms['wheel']=simp(w,2200 if meta.get('moto') else 900,.02 if meta.get('moto') else .01,.2,.5,2);r=float((w['p'][:,1].max()-w['p'][:,1].min())/2)
    else:r=.33
    # далека версія: без салону й днища, скло непрозоре
    ex=[d for d in L['det'] if not d.get('in')];ms['fdet']=cat([simp(dict(cat(ex)),3500 if meta.get('moto') else 1900,.09,.05,.5,3 if meta.get('moto') else 8) if ex else None,simp(full['glass'],120,.05,.1,.2,8,8) if full.get('glass') else None])
    if full.get('paint'):ms['fpaint']=simp(full['paint'],1000,.03,.1,0,1)
    if wheels:ms['fwheel']=simp(w,120,.2,.05,.5,8,8)
    b=np.concatenate([full[g]['p'] for g in full if full[g] is not None]);meta.update(w=W,r=round(r,3),l=round(float(b[:,2].max()-b[:,2].min()),2),wd=round(float(np.percentile(abs(b[:,0]),98)*2),2),h=round(float(b[:,1].max()),2))
    print(k,meta,*write(f'{OUT}/{k}.bin',meta,ms),flush=True);CR[k]=credit
CR={}
if __name__=='__main__':
    A=Atlas((2048,4096),0);H=re.compile(r'Wheel(s?Stock|Stamp|Race|Lift|Lifted|sStock|Custom|\w*)_(FL|FR|RL|RR)',re.I)
    for k,f in Z.items():
        f,_,civ=f.partition(':');path=f'{SRC}/{f}.glb'
        if not os.path.exists(path):print('нема',k);continue
        G=Glb(path);cr=json.load(open(f'{SRC}/{f}.json'));mats=G.j['materials'];ns=[i for i,n in enumerate(G.N) if 'mesh' in n]
        ce=lambda i:np.concatenate([d['p'] for d in geo(G,i,np.eye(4))]).mean(0)
        hl=[ce(i) for i in ns if re.search('headlight',G.N[i]['name'],re.I)];tl=[ce(i) for i in ns if re.search('taillight|reverse|brakelight',G.N[i]['name'],re.I)];v=np.mean(hl,0)-np.mean(tl,0);M=ry(-np.arctan2(v[0],v[2]))
        # округлити до чверті
        a=np.round(np.arctan2(v[0],v[2])/(np.pi/2))*np.pi/2;M=ry(-a)
        XM=np.mean([ce(i)@M[:3,:3].T for i in ns if 'bumper' in G.N[i]['name'].lower() or 'headlight' in G.N[i]['name'].lower()],0)[0];L=dict(paint=[],det=[],glass=[]);wh=collections.defaultdict(list);cal=[];col=None
        for i in ns:
            nm=G.N[i]['name']
            if re.search('caliper',nm,re.I):continue
            if civ and re.search('siren|lightbar|light_bar|police|bullbar|pushbar|ram_?bar|partition|cage|antenna|spotlight|cop',nm,re.I):continue
            for d in geo(G,i,M):
                mn=mats[d['mat']]['name'];d=inuv(d);lw=mn.lower();aov=ao(G,d['mat'],d['uv']) if 'body' in lw else None
                if 'body' in lw:
                    p=mats[d['mat']]['pbrMetallicRoughness']
                    if 'baseColorTexture' in p and not civ:r=tiles(G,d['mat'],A,512,512,k+'body' if f!='74583036' else 'urb');L['det'].append(put(d,r,.45+.55*aov))
                    else:col=col or p.get('baseColorFactor');L['paint'].append(put(d,(0,0,0,0),.4+.6*aov))
                    continue
                sz=(512,256) if 'plates' in lw or 'badge' in lw else (512,512);r=tiles(G,d['mat'],A,*sz,mn if not('Lights' in mn) else mn+str(mats[d['mat']]['pbrMetallicRoughness'].get('baseColorFactor',[1])[0])[:3]);q=put(d,r);w=H.search(nm);q['in']=1 if 'Interior' in mn and nm.lower().find('trim')<0 else 0
                if w and 'tire' in lw:wh[w[2][0].upper()+str(q['p'][:,0].mean()>XM)].append(q)
                elif 'Transp' in mn:L['glass'].append(q)
                else:L['det'].append(q)
        ws=[];
        for s,l in wh.items():w=cat(l);ws.append(((w['p'].min(0)+w['p'].max(0))/2,w))
        finish(k,L,ws,(7000,5200,900),dict(a=0,col=[round(float(x),4) for x in srgb(np.array((col or [.5,.5,.5])[:3]))]),cr)
    A.im.save(f'{OUT}/a0.webp',quality=84,method=6);A.orm.save(f'{OUT}/o0.webp',quality=80,method=6);A.im.save(f'{OUT}/a0.png');json.dump(CR,open(f'{OUT}/credits0.json','w'),ensure_ascii=False);print(len(A.t),'плиток',A.y+A.h,[k for k in A.t])
