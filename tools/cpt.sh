#!/bin/bash
# copies the tools of the scratchpad into the repo
cd /home/user/horrer; S=/tmp/claude-0/s/820588600785/scratchpad
mkdir -p tools/voice; cp $S/vo/cut.py $S/vo/*.json $S/vo/raw*.mp3 tools/voice/
cp $S/bt/{art.js,mk.js,key.py,icon.py,av.py,pack.js,ins.py,site.py,splash.js,pwa.js,shot.js,three.min.js,pl.py} tools/app/; cp $S/bt/src/* tools/app/src/; cp $S/bt/e1[5-9].py $S/bt/e2*.py $S/bt/e3*.py $S/bt/e4[0-9].py $S/bt/e5[0-9].py $S/bt/e6[0-9].py $S/bt/fixk.py $S/bt/t2put.py $S/bt/{lav,mkpv}.py $S/bt/{trt,trc,trq,ressim,dshoot}.js $S/bt/{mkv,mke,map6off,map6on,art6}.sh $S/insk.js tools/app/
mkdir -p tools/wkt; cp $S/wkt/*.py tools/wkt/
cp $S/{reqs.js,bootprof.js,badmap.js,lastm.js,newsp.js,fx.py,qdoor.js,qinv.js,shim.js,shv.js,lodpop.js,rcal.js,shl.js,fgt.js,scr2.js,v5s.sh,mk.sh,nob.sh,ed.py,t118.js,err.js,mlt.js,mlh.js,mlb.js,hb.js,sim2.js,pr2.py,vt.js,buys.js,cmpf.py,scr.js,gw.js,nwt.js,cs1.js,putmap.sh,lay.js,v5.sh,v5b.sh,lanes5.sh,lanes5b.sh,alltests.sh,simall.sh,v6.sh,cpt.sh} tools/
cp $S/sk/{gk,cl,wa,wb,pnew,chk2,gz,pbig,models,bake,pt,expgeo,bgun,parts,wpack,dims,partbox,topy,pack,n120,n120a,n120b,n120d,packx,cfront,edn,dsheet,dsheet2,grid0}.py $S/sk/{nb,nw,pn,rowp,cmpr,cbox}.sh $S/sk/{photo,pv2,thumbs,gunpng,cbox}.js tools/skins/
cp $S/fp/{grips,grip2,gunsdf,hand,n10,nrows}.py $S/fp/n10.sh tools/gloves/; cp $S/fp/n/*.json tools/gloves/n10/
cp $S/mk/*.py $S/mk/*.sh $S/mk/DESIGN.md $S/mk/cell*.json tools/maps/ && rm -f tools/maps/_rf.py tools/maps/_tr.py && cp $S/v2/*.js $S/v2/{ins,put,grid}.py $S/n2/lod.mjs $S/cam5.js $S/film.js $S/brv.py $S/vt.js $S/lookat.py $S/walk.js $S/walkseq.js $S/poses.js $S/slide.js $S/twist.js $S/v5.sh $S/v5b.sh $S/qk/v3a.sh $S/qk/v3b.sh tools/maps/engine/
mkdir -p tools/look; cp $S/q5/*.js $S/q5/*.sh $S/q5/*.txt tools/look/
mkdir -p tools/look/gun; cp $S/q6/*.js $S/q6/*.py $S/q6/*.sh $S/q6/*.txt tools/look/gun/
mkdir -p tools/net; cp $S/net/*.js tools/net/
cp $S/kf/{kgeo,kmake,put,g3,g3pic,k2,k3,rows,arm,gap,gapfix}.py $S/kf/rows.json $S/{kn.js,ks.js,kfilm.js,kfs.sh,ki.sh,kbtn.js,hold3.js,tkn.js,twist.js} tools/knives/; cp $S/{menu,buy,netm}.js tools/menu/
git status --short | grep -v "^ M tools\|^?? tools" | head -20; git status --short | wc -l
