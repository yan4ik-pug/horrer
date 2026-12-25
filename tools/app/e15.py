# map 3 «Оаза» in the page: steps on paving and on sand
sub("const STK=['stSand','stHard','stSand','stSand','stGrass','stSand','stHard'];","const STK=['stSand','stHard','stSand','stSand','stGrass','stSand','stHard'],stk=p=>mapI==3&&BM.m&&p.z<45&&(p.x>-35||p.z<41)?'stHard':STK[mapI];")
sub("k=k||(BM.m?(pos?STK[mapI]:V2K==1?'stGrass':V2K==2?'stMetal':v2ceil(P.x,P.z,.1,P.y+1.8)<P.y+7?'stHard':STK[mapI]):y>.3?'stHard':STK[mapI]);","k=k||(BM.m?(pos?stk(pos):V2K==1?'stGrass':V2K==2?'stMetal':v2ceil(P.x,P.z,.1,P.y+1.8)<P.y+7?'stHard':stk(P)):y>.3?'stHard':STK[mapI]);")
