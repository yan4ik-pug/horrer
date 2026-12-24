"""surfaces of the oasis"""
import kit1
LO=['plaster','zel','ashlar','pave','sand','rock','grass','roofg','terra','carv','wood','metal','cloth','water','plain','atl']
TO={'plaster':4.,'zel':1.8,'ashlar':3.2,'pave':3.2,'sand':4.,'rock':9.,'grass':2.4,'roofg':2.6,'terra':2.4,'carv':1.7,'wood':1.6,'metal':2.,'cloth':1.,'water':7.,'plain':2.,'atl':1.}
AL=dict(rubble='ashlar',brick='ashlar',adobe='plaster',conc='ashlar',dirt='sand',gravel='sand',corr='metal',pwood='wood',asph='pave',tiles='terra',plate='metal',slab='pave',cont='metal',snow='sand')
def use():
    kit1.theme(LO,TO,dict(atl='atlo'),'cello.json')
    import geo
    for a,b in AL.items(): geo.LI[a]=geo.LI[b];geo.TILE[a]=geo.TILE[b]
