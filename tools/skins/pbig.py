import sys;from pnew import *
for k in sys.argv[1:]: SK[k]=(k,NW[k]);make(k,f'o/{k}_b',2048,92);os.replace(f'o/{k}_b_m.jpg',f'o/{k}_b_m.jpg');print(k,flush=True)
