"""numbers of the ten weapons for the tables of the page"""
import json,numpy as np
D={};[D.update(json.load(open(f'/home/user/horrer/d/{n}.json'))['BGD']) for n in (10,11)]
X0=dict(plz=.393,gdk=.357,srn=.418,obr=.192,jlo=.096,sps=.418,srj=.356,trn=.328,isk=.0805,rys=.397)
G={'plz':((.081,.0245),(.3275,-.080)),'gdk':((.086,.0160),(.3035,-.079)),'srn':((.060,.0045),(.3725,-.080)),'obr':((.074,.0790),(.1100,-.030)),'jlo':((.087,.0140),(.0525,-.075)),'sps':((.087,.0185),(.3680,-.072)),'srj':((.077,.0145),(.2950,-.076)),'trn':((.084,.0070),(.2475,-.064)),'isk':((.056,.0122),(.0435,-.061)),'rys':((.060,.0190),(.3080,-.078))}
LH={'plz':(.650,-.004),'gdk':(.612,-.026),'srn':(.4885,-.088),'obr':(.352,-.010),'sps':(.548,0),'srj':(.528,-.012),'trn':(.462,-.024),'rys':(.600,-.030)}
LEN={'plz':.80,'gdk':.72,'srn':.52,'obr':.47,'jlo':.34,'sps':.68,'srj':.60,'trn':.54,'isk':.27,'rys':.95}
for k,d in D.items():
    mn,mx=np.array(d['mn']),np.array(d['mx']);L=mx[0]-mn[0];s=LEN[k]/L;c=(mn+mx)/2;(uy,ux),(qx,qy)=G[k];gy=(qy-c[1])*s;gz=(c[0]-qx)*s
    r=[round(float(gy),3),round(float(gz),3),round(ux/uy,2)]
    if k in LH: lx,ly=LH[k];r+=[round(float((ly-c[1])*s),3),round(float((c[0]-lx)*s),3)]
    print(k,'len',round(float(L),3),'s',round(float(s),3),'h',round(float(mx[1]-mn[1]),3),'mn',np.round(mn,3),'mx',np.round(mx,3),'grip+left',r,'axis y',round(float(-c[1]*s),3))
