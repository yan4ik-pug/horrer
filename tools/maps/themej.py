"""surfaces of the jungle ruins"""
import kit1
LJ=['plaster','moss','later','relief','pavem','mud','grass','rock','bark','thatch','wood','metal','cloth','water','plain','atl']
TJ={'plaster':4.,'moss':3.6,'later':3.,'relief':2.,'pavem':4.,'mud':3.6,'grass':2.4,'rock':9.,'bark':2.2,'thatch':2.4,'wood':1.6,'metal':2.,'cloth':1.,'water':7.,'plain':2.,'atl':1.}
AL=dict(ashlar='moss',brick='later',rubble='later',adobe='plaster',conc='moss',pave='pavem',slab='pavem',tiles='pavem',terra='pavem',dirt='mud',sand='mud',gravel='mud',snow='grass',corr='metal',plate='metal',cont='metal',pwood='wood',asph='mud',carv='relief',zel='relief',roofg='thatch')
def use():
    kit1.theme(LJ,TJ,dict(atl='atlj'),'cellj.json')
    import geo
    for a,b in AL.items(): geo.LI[a]=geo.LI[b];geo.TILE[a]=geo.TILE[b]
