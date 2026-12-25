# steps on map 6: gravel of the scrap yard, lawns
sub(":STK[mapI];",":mapI==6&&BM.m?(p.x<-28&&p.z>6&&p.z<38.4?'stSand':p.x>25.4&&p.z>40&&p.y>.1?'stGrass':'stHard'):STK[mapI];")
