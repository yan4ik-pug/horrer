sub("n=s>1e-4&&G>c?Math.sqrt((G-c)/s):1.2;n=Math.max(1.2,Math.min(p,n))}","n=s>1e-4?Math.sqrt(Math.max(2.5,G-c)/s):p;n=Math.max(1.2,Math.min(p,n))}")
