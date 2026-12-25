"""surfaces of the mountain fortress"""
import kit1
LC=['plaster','castle','ashlar','rubble','cobble','mud','grass','rock','rooft','oak','wood','metal','cloth','water','plain','atl']
TC={'plaster':4.,'castle':4.,'ashlar':3.,'rubble':3.,'cobble':3.2,'mud':3.6,'grass':2.4,'rock':9.,'rooft':3.,'oak':2.,'wood':1.6,'metal':2.,'cloth':1.,'water':7.,'plain':2.,'atl':1.}
AL=dict(brick='rubble',conc='castle',adobe='plaster',pave='cobble',slab='cobble',tiles='cobble',terra='cobble',dirt='mud',sand='mud',gravel='mud',asph='mud',snow='grass',corr='metal',plate='metal',cont='metal',pwood='wood',carv='ashlar',zel='ashlar',roofg='rooft',moss='castle',later='rubble',relief='ashlar',pavem='cobble',bark='wood',thatch='wood')
def use():
    kit1.theme(LC,TC,dict(atl='atlc'),'cellc.json')
    import geo
    for a,b in AL.items(): geo.LI[a]=geo.LI[b];geo.TILE[a]=geo.TILE[b]
