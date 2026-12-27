# the finishing of the picture on computers: a switch in the settings, chosen by the measured time, off when the pace falls
sub("fps:false,aa:true,af:false,lh:false,invY:false,skl:false,","fps:false,fx:true,aa:true,af:false,lh:false,invY:false,skl:false,")
sub("['q','Графіка','c',['Низька','Середня','Висока','Авто']],\n","['q','Графіка','c',['Низька','Середня','Висока','Авто']],['fx','Ефекти: промені, сяйво, глибина в кутках','t'],\n")
sub("(touch?['ms','hold','fs']:","(touch?['ms','hold','fs','fx']:")
sub("skyD.position.copy(cam.position);R.autoClear=true;R.render(scene,cam);g.readPixels(","skyD.position.copy(cam.position);R.autoClear=true;drawWorld();g.readPixels(")
sub("function resCal(k){if(!touch&&BM.m&&k==0){v2hq(SET.q>1);v2pon(SET.q>0)}if(SET.q!=3||!BM.m)return;","function resCal(k){if(!touch&&BM.m&&k==0){v2hq(SET.q>1);v2pon(SET.q>0);v2fx(SET.q>1)}if(SET.q!=3||!BM.m)return;")
sub("if(k==0){RCL_.a=resBench(lo);if(!touch&&RCL_.a>9.5){v2hq(0);RCL_.a=resBench(lo)}return}","if(k==0){RCL_.a=resBench(lo);if(V2PP.on&&RCL_.a>7.6){v2fx(0);RCL_.a=resBench(lo)}V2PP.cal=V2PP.on||!SET.fx;if(!touch&&RCL_.a>9.5){v2hq(0);RCL_.a=resBench(lo)}return}")
sub("if(++DRlo>1&&since>2000&&now>DRlock){DRlo=0;if(DRtry","if(++DRlo>1&&since>2000&&now>DRlock){DRlo=0;if(V2PP.on){v2fx(0);V2PP.cal=0;DRch=now;return}if(DRtry")
sub("function applySet(){if(SET.q!=3){v2hq(SET.q>1);v2pon(SET.q>(touch?1:0))}","function applySet(){if(SET.q!=3){v2hq(SET.q>1);v2pon(SET.q>(touch?1:0));v2fx(SET.q>1)}else v2fx(V2PP.cal);")
