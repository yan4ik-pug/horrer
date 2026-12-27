# the eye gets used to the light
sub("function prbTick(dt){if(!GUNL.h)return;","function prbTick(dt){v2eye(dt);if(!GUNL.h)return;")
# the light of the map is measured with and without the deep relief: a computer that is too weak for it goes without
sub("function resCal(k){if(SET.q!=3||!BM.m)return;const p=resMax(),lo=Math.min(1.1,p);if(k==0){RCL_.a=resBench(lo);return}","""function resCal(k){if(!touch&&BM.m&&k==0)v2hq(SET.q>1);if(SET.q!=3||!BM.m)return;const p=resMax(),lo=Math.min(1.1,p);if(k==0){RCL_.a=resBench(lo);if(!touch&&RCL_.a>9.5){v2hq(0);RCL_.a=resBench(lo)}return}""")
sub("function applySet(){R.setPixelRatio(","function applySet(){if(SET.q!=3)v2hq(SET.q>1);R.setPixelRatio(")
