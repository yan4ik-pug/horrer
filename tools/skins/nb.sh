#!/bin/bash
# bake several weapons, four at a time: nb.sh plz gdk …
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'python3 bake.py {} && python3 expgeo.py {}'
