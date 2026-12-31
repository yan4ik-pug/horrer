const P=T.P,G=T.SGN;T.bots.forEach(b=>{b.on=false;b.g.visible=false});P.x=43;P.y=1.5;P.z=-21;P.yaw=.35;P.pitch=-.62;T.setFreeze?.(0);
T.drClear();const L=[[6,-1],[0,-1],[4,-1],[1,-1],[-1,0],[-1,1],[-1,2],[-1,3]];L.forEach(([w,n],i)=>T.drNew(w,n,5,20,[41.4+(i%4)*.75,2.2,-22.9-(i>>2)*.8],[0,0,0]));await w(2500);await shot('gr');return [T.DRL.length,document.getElementById('drh').className,T.xGn()]
