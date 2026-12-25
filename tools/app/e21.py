# a page shorter than the screen (an iPhone app that was opened lying): the document itself gets the height of the screen
sub("html.gap body{position:fixed;left:0;top:0;width:var(--sw);height:var(--sh);transform:translateZ(0)}","html.tall body{position:relative;width:var(--sw);height:var(--sh);transform:translateZ(0)}html.ov,html.ov body{overflow:visible}")
sub(":root{--sab:env(safe-area-inset-bottom,0px)}",":root{--sab:env(safe-area-inset-bottom,0px);--sat:env(safe-area-inset-top,0px)}")
sub("+(FP.cap?' · ліміт телефону':''));","+(FP.cap?' · ліміт телефону':'')+(SCR.g?' · '+(SCR.h-SCR.g)+'/'+SCR.h:''));")
