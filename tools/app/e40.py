# without a rifle the pistol is not taken twice
sub("let slotL=1;function swap(to){if(!P.alive)return;const n=to==null?(slot+1)%3:to;if(n!==slot)slotL=slot;slot=n;setW();upd()}","let slotL=1;const slotC=()=>prim===sec&&!slot?1:slot,slotN=d=>{let n=slotC();do n=(n+d+3)%3;while(!n&&prim===sec);return n};\nfunction swap(to){if(!P.alive)return;const c=slotC();let n=to??slotN(1);if(!n&&prim===sec)n=1;if(n===c&&to!=null)return;if(n!==c)slotL=c;slot=n;setW();upd()}")
sub("if(c=='KeyQ')swap(slotL);{const n=['Digit1','Digit2','Digit3'].indexOf(c);if(n>=0&&n!==slot)swap(n)}","if(c=='KeyQ')swap(slotL===slotC()?slotN(1):slotL);{const n=['Digit1','Digit2','Digit3'].indexOf(c);if(n>=0)swap(n)}")
sub("plock.w=t;swap((slot+(e.deltaY>0?1:2))%3)}","plock.w=t;swap(slotN(e.deltaY>0?1:-1))}")
