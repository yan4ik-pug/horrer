const J="T.scene.traverse(q=>{if(q.isSprite)q.visible=false});for(const b of T.bots){b.arms.traverse(c=>{if(c.userData.bg)c.visible=false});if(b.on){b.head.rotation.set(0,0,0)}}";
const A=JSON.parse(process.argv[2]);console.log(JSON.stringify(A.map(a=>({lay:1,c:[-.55,1.66,17.82,-16.8,0,13.5],js:J,b:[{k:8,x:0,z:16,r:176,a,w:1}]}))))
