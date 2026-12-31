# the rest of the speaker's words
sub("if(!voSay(win?'rwin':'rlose'))voice(","if(!SET.voice||!voSay(c==3?'defused':c==4?'blown':win?'rwin':'rlose'))voice(")
sub("drTick(dt);updDG(dt);","drTick(dt);voTick(dt);updDG(dt);")
