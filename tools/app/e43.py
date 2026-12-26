# the gun lags behind the view the same way at 60 and at 144 pictures a second
sub("const kk=Math.min(1,dt*9);SW.x+=(Math.max(-.05,Math.min(.05,dyw*.9))-SW.x)*kk;SW.y+=(Math.max(-.04,Math.min(.04,-dpt*.7))-SW.y)*kk;","const kk=Math.min(1,dt*9),pf=dt>.001?Math.min(4,1/60/dt):1;SW.x+=(Math.max(-.05,Math.min(.05,dyw*pf*.9))-SW.x)*kk;SW.y+=(Math.max(-.04,Math.min(.04,-dpt*pf*.7))-SW.y)*kk;")
