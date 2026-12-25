"""surfaces of the steel works"""
import kit1
LF=['plaster','brick','slab','rivet','asph','gravel','plate','wood','glz','metal','corr','clink','gblk','conc','plain','atl']
TF_={'plaster':4.,'brick':2.,'slab':6.4,'rivet':2.,'asph':4.,'gravel':2.6,'plate':2.4,'wood':1.6,'glz':1.5,'metal':2.,'corr':2.,'clink':2.4,'gblk':1.,'conc':4.,'plain':2.,'atl':1.}
AL=dict(cont='corr',cloth='plain',pwood='wood',water='plain',ashlar='conc',rubble='gravel',pave='slab',tiles='glz',dirt='gravel',sand='gravel',snow='gravel',grass='gravel',rock='gravel')
def use():
    kit1.theme(LF,TF_,dict(brick='brickr',atl='atlf',metal='metalp',corr='corrp'),'cellf.json')
    import geo
    for a,b in AL.items(): geo.LI[a]=geo.LI[b];geo.TILE[a]=geo.TILE[b]
