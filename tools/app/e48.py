# a round begins with the face to the way, not to a wall
sub("P.x=q.x;P.y=q.y;P.z=q.z;P.yaw=Math.atan2(P.x,P.z);return}const PS=","P.x=q.x;P.y=q.y;P.z=q.z;P.yaw=v2face(q);return}const PS=")
sub("b.g.position.set(q.x,q.y,q.z);b.g.rotation.y=Math.atan2(q.x,q.z)};","b.g.position.set(q.x,q.y,q.z);b.g.rotation.y=v2face(q)};")
sub("P.z=pl[0].z;P.yaw=Math.atan2(P.x,P.z);let a=1,e=0;","P.z=pl[0].z;P.yaw=v2face(pl[0]);let a=1,e=0;")
