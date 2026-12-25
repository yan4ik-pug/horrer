# buttons of the game never collapse into the corner: their places are measured with the "dead" class off, and a hidden button keeps the place from the style sheet
sub("const c=$('ctl'),pd=c.style.display;c.style.visibility='hidden';c.style.display='block';const lay=SET.lay||{},Z=c.getBoundingClientRect();",
    "const c=$('ctl'),pd=c.style.display,bc=document.body.classList,dead=bc.contains('pdead');bc.remove('pdead');c.style.visibility='hidden';c.style.display='block';const lay=SET.lay||{},Z=c.getBoundingClientRect();")
sub("e.style.display='grid';const r=e.getBoundingClientRect();\n","e.style.display='grid';const r=e.getBoundingClientRect();if(!(r.width>0&&Z.width>0&&Z.height>0)){e.style.display=dd;return}\n")
sub(" c.style.display=pd;c.style.visibility=''}"," c.style.display=pd;c.style.visibility='';if(dead)bc.add('pdead')}")
sub("$('editBtn').onclick=()=>{editing=true;","$('editBtn').onclick=()=>{editing=true;document.body.classList.remove('pdead');")
# the counter of kills belongs to one match
sub("function startMatch(){","function startMatch(){kills=0;")
