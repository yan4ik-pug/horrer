# a computer without a real graphics card starts with fewer points
sub("if(a>=1e3)n=Math.min(p,1.2);else if(b<=G)n=p;","if(a>=1e3)n=touch?Math.min(p,1.2):.6;else if(b<=G)n=p;")
sub("Math.sqrt(Math.max(2.5,G-c)/s):p;n=Math.max(1.2,Math.min(p,n))}","Math.sqrt(Math.max(2.5,G-c)/s):p;n=Math.max(touch?1.2:.7,Math.min(p,n))}")
