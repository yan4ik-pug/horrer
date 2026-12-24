#!/bin/bash
# geometry, unwrap and paint of the given new weapons, four at a time (p = paint only)
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
if [ "$1" = p ]; then shift; printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'python3 pnew.py {} 2>&1 | grep -v Fontconfig | grep .'
else printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'python3 bake.py {} && python3 expgeo.py {} && python3 pnew.py {} 2>&1 | grep -v Fontconfig | grep .'; fi
