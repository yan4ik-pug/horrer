sub("multiplyScalar(GL2&&V2SU.smP.value.z>.5?1.06:.04+1.02*f);","multiplyScalar(GL2&&V2SU.smP.value.z>.5?GS.k[0]:.04+1.02*f);")
sub("const a=.42+.24*f;if(GL2)gsLit();","const a=GS.k[1]+GS.k[2]*f;if(GL2)gsLit();")
sub("WU.cC.value.setRGB(.96,.98,1).multiplyScalar(.36);","WU.cC.value.setRGB(.96,.98,1).multiplyScalar(GS.k[3]);")
