"""surfaces of the harbour, the base and the factory"""
import kit1
LP=['plaster', 'brick', 'slab', 'cont', 'asph', 'gravel', 'plate', 'wood', 'pwood', 'metal', 'corr', 'cloth', 'water', 'conc', 'plain', 'atl']
TP={'plaster': 4.0, 'brick': 2.0, 'slab': 6.0, 'cont': 2.0, 'asph': 4.0, 'gravel': 2.6, 'plate': 2.4, 'wood': 1.6, 'pwood': 1.6, 'metal': 2.0, 'corr': 2.0, 'cloth': 1.0, 'water': 9.0, 'conc': 4.0, 'plain': 2.0, 'atl': 1.0}
def use(): kit1.theme(LP,TP,dict(brick='brickr',atl='atlp',metal='metalp',corr='corrp'),'cellp.json')
