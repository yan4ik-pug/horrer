"""surfaces of the winter base"""
import kit1
LB=['plaster','brick','slab','snow','asph','rock','plate','wood','pwood','metal','corr','cloth','cont','conc','plain','atl']
TB={'plaster':4.,'brick':2.,'slab':6.4,'snow':4.5,'asph':4.,'rock':8.,'plate':2.4,'wood':1.6,'pwood':1.6,'metal':2.,'corr':2.,'cloth':1.,'cont':2.,'conc':4.,'plain':2.,'atl':1.}
def use(): kit1.theme(LB,TB,dict(brick='brickw',atl='atlb',metal='metalp',corr='corrp'),'cellb.json')
