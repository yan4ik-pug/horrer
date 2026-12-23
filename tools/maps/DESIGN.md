# New big maps (v2): decisions
- tools: scratchpad/mk (copy to repo tools/maps at commits). tn.py noise/blocks helpers, tx1.py/tx2.py textures (colour+height), sheet.py preview -> qk/_x.jpg
- textures -> repo t2/{name}.webp : left half colour, right half height, 1024x(2048). GPU: one TEXTURE_2D_ARRAY rgba, a=height, filled through a framebuffer
- map file -> repo m/{i}.json = {h:header, d:base64(deflate(binary))} (no .bin: files that cannot be reviewed would close the public page), m/{i}l.jpg (R sun, G mask of 2nd layer, B dirt/AO, 4:4:4), m/{i}g.jpg GI
- one mesh + one shader for the whole map, chunks = index ranges drawn in onAfterRender with gl.drawElements; PVS per 4x4 m cell
- solid = height field of building zones minus air boxes (areas); surfaces from a non-uniform voxel grid; ramps/stairs = wedge
- colliders: boxes with angle + ramps; nav grid .5 m with floor heights, waypoint graph with all-pairs next hop
