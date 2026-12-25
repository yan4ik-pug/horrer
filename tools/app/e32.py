# marks on doors have the colour of the door; the warm-up mark is not cut away
sub("const bulOb=w=>BM.m?w<0?V2SF[4]:V2SF[BM.m.BX[w*12+9]]||V2SF[0]:w<0?g:walls[w];","const bulOb=w=>BM.m?w<0?V2SF[4]:w>=BM.m.nd?v2dob(w):V2SF[BM.m.BX[w*12+9]]||V2SF[0]:w<0?g:walls[w];")
sub("const K=v2mfit(x,y,z,nx,ny,nz,size*(c>14?.36:.5)),q6=","const K=y<-30?V2MK.fill(1):v2mfit(x,y,z,nx,ny,nz,size*(c>14?.36:.5)),q6=")
# a sharpness that was too much is not tried again for four minutes
sub("let frN=0,frT=0,DRlo=0,DRhi=0,DRch=0,DRlock=0,DRtry=null,LAGN=0;","let frN=0,frT=0,DRlo=0,DRhi=0,DRch=0,DRlock=0,DRtry=null,DRmx=9,DRmt=0,LAGN=0;")
sub("if(dynPR>cool+.01)n=cool;else if(!FP.cap&&since>2500){FP.cap=1;lpTip()}}","if(dynPR>cool+.01){n=cool;DRmx=dynPR;DRmt=now+24e4}else if(!FP.cap&&since>2500){FP.cap=1;DRmt=0;lpTip()}}")
sub("if(n<dynPR-.01)DRtry={p:dynPR,f:fps}}}}","if(n<dynPR-.01){DRtry={p:dynPR,f:fps};DRmx=dynPR;DRmt=now+24e4}}}}")
sub("DRhi=0;n=Math.min(resTop,dynPR+.15)}}","DRhi=0;n=Math.max(dynPR,Math.min(resTop,now<DRmt?DRmx-.1:9,dynPR+.15))}}")
