sub("SKM.delete(m.userData.k);m.dispose()})}}","SKM.delete(m.userData.k);if(m.userData.gv)m.userData.gv.dispose();m.dispose()})}}")
# the sight of the «Вихор» in the view of a weapon in the menu
sub("const G=new THREE.Group(),G2=new THREE.Group();G2.add(o);G2.rotation.y=FLIPK[k]?Math.PI:0;","const G=new THREE.Group(),G2=new THREE.Group();G2.add(o);if(k=='m4')opticIn(G2,o,g,sc);G2.rotation.y=FLIPK[k]?Math.PI:0;")
sub("function buildGun(){","""// the same sight on the model in the menu: q is the model as it lies in the hands, o the one that is shown with the size sc
function opticIn(G,o,g,sc){const m=GMT.rifle2,b=g.boundingBox,s=m[1]/(b.max.x-b.min.x),q=new THREE.Mesh(g,o.material),k=sc/s;q.scale.setScalar(s);q.rotation.y=-Math.PI/2;q.position.set((b.min.z+b.max.z)/2*s,-m[3]*s,m[2]-b.max.x*s);const C=cutG('m4',g,q);if(C[1]){const w=new THREE.Mesh(C[1],o.material);w.scale.copy(o.scale);w.position.copy(o.position);G.add(w)}o.geometry=C[0];
 const n=gun.children.length,H=new THREE.Group(),t=q.position;optic(.185,-.052);gun.children.slice(n).forEach(c=>H.add(c));H.rotation.y=Math.PI/2;H.scale.setScalar(k);H.position.set(o.position.x-k*t.z,o.position.y-k*t.y,o.position.z+k*t.x);G.add(H)}
function buildGun(){""")
