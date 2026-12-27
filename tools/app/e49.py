# the author's program watches a match: the picture is taken right after it is drawn (work of the other chat)
sub("frame(now);skelTick();FP.cpu+=performance.now()-c;paceTick(now)}","frame(now);skelTick();eyeDraw(c);FP.cpu+=performance.now()-c;paceTick(now)}")
