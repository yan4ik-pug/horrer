import themeo;themeo.use()
from faco import *
import sys
L=["arcm(2.57,3.3,4.)","arcm(2.57,3.3,4.,col='one')","arcm(2.57,3.3,4.,col='one',ring=0)","arcend()","colm()","colm(4.4,.22)","kiosk(0)","stardome(4.2,3.6)","stardome(2.1,1.9,2,8)","squinch(4.2,4.2)","wfount()","kurna()","slabh()","pier(6.,2.6)","lpost()","lpost2()","chand()","throne()","carpet()","chest()","rugroll()","oven()","bread()","camel()","trough()","jugs()","pergola()","wrail()","ststone()","sign3('s_pal')","eave()","merl()","frieze()","winR()","winR(kind=1)","winR(kind=2)","mashr()","domeR(3.)","domeR(3.,kind='tile')","pyrroof()","towerM()","bowl()","lilyp()","reedp()","banan()","monstp()","citrus()","citrbig()","cypress()","hedge()","hedge(3.)","bougw()","bougt()","jarp()","bedp()","lampO()","lampfl()","cush()","divan()","teat()","books()","tentB()","spices()","noria()","feluc()","balus()","urn()","camelsad()","palm(6.,0)","gatef()","lfR(.7,2.03)","faceR(2.,2.8,.6)"]
for q in L:
    try: g=eval(q);g.fin();print(q,len(g.F),np.round(g.V.min(0),2).tolist(),np.round(g.V.max(0),2).tolist())
    except Exception as e: print(q,'ERR',repr(e)[:100])
