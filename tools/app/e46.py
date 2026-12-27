# the world is drawn with the shadows of people; the player's own body throws one too
sub("R.autoClear=true;skyD.position.copy(cam.position);R.render(scene,cam);if(WARM.g)warmEnd(0);","R.autoClear=true;skyD.position.copy(cam.position);drawWorld();if(WARM.g)warmEnd(0);")
sub("}});updSh();bots.forEach(","}});meTick(dt);updSh();bots.forEach(")
