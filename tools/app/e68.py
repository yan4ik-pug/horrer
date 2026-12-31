# no help with aiming at all
i=s.index(" if(SET.aa&&touch&&");j=s.index(" if(SET.af&&touch)",i);s=s[:i]+s[j:]
sub("['aa','Допомога в прицілюванні','t'],","");sub("'ms sens aimSens fov aa af hold invY'","'ms sens aimSens fov af hold invY'");sub("'bs','bo','aa','af'","'bs','bo','af'");sub("aa:true,","")
